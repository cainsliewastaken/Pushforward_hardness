#!/usr/bin/env python
"""a4_switch.py -- A4: which handling choices make the project's SOAP variant (bso.run_bso, default arm) differ from the
published SOAP class?  Contract: active/inbox/2026-12-14_0043_propose-next_active.md (rev 3).

A DIAGNOSTIC COPY of the published class's step with six switches.  It is a stand-in, never a baseline.  A switch is OFF for
the published choice and ON for the variant's choice:
  a  first call      off: no update at call 1 (statistics only); moments and step count start at call 2.
                     on:  update at call 1 in the identity basis.
  b  basis schedule  off: eigh of call 1's factors, used from call 2; refresh at the END of calls 11, 21, ...
                     on:  identity basis for calls 1-10; refresh at the START of calls 11, 21, ... from the factors of earlier calls.
  c  refresh method  off: one power iteration and QR (the published get_orthogonal_matrix_QR).  on: eigh in float64.
  d  v at a refresh  off: permuted by sort order, not rotated.  on: rotated by (M o M) on both sides, M the change of basis.
  e  v's start       off: zero.  on: the first squared gradient; still divided by 1 - b2^t.
  f  eps             off: lr * sqrt(1-b2^t)/(1-b1^t) * m/(sqrt(v)+eps).  on: lr * mhat/(sqrt(vhat)+eps).
Schedules are by call number.  Under d = off with an eigh refresh, the new eigenvectors are in descending order and v is
permuted by the published sort index.  At the one basis change identity -> eigh(call 1) that only the arm with a on and b off
meets, v is rotated if d is on and left as it is if d is off (the published code does nothing to v at its first eigh).
The projections, the factor update, the first eigh and the QR refresh are the published class's own methods.

Modes (env YLOSS, YSEED pick the seed and loss; one process each):
  smoke  OUT            short run on one CPU thread: all off against bso.run_soap, all on against bso.run_bso, every single switch, step readout
  check  OUT            all switches off against F1c's held-out trajectory (stop on a mismatch)
  var    OUT            bso.run_bso unchanged, and all switches on
  endsum OUT            after check and var: the two a4_ends keys of A4_theory.md over the run JSONs
  stepsum OUT           after the step processes: the a4_step key of A4_theory.md over the step JSONs
  step   OUT            replay of all-off with one shadow state per switch at the same weights and gradients
  switch OUT ENDS       published + x and variant - x (cells with a one-sign gap at 3 seeds), published + x on the stall runs
  table  OUT ENDS STEP  shares, labels, residuals, stall readings, the d reading, flop totals
Outputs are never overwritten.
"""
import hashlib
import json
import math
import os
import sys
import time

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402

sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
from soap import SOAP  # noqa: E402

T0 = time.time()
DEV, LOSS, SEED, EVAL, B, T, O = ys.DEV, ys.LOSS, ys.SEED, ys.EVAL, ys.B, ys.T, ys.O
SOAP_MD5 = "d90c23e2042f506e7f6919e286a5982f"
B1, B2, EPS, PF = 0.9, 0.95, 1e-8, 10
SW = "abcdef"
SEEDS = (5, 6, 7)
CELLS = (("mse", 0.02), ("mse", 0.025), ("ce", 0.04))
STALLS = (("mse", 6, 0.03, 0.025), ("mse", 7, 0.025, 0.02), ("mse", 5, 0.05, 0.04))   # loss, seed, failing rate, fine rate
EXTRA_VAR = (("mse", 6, 0.03), ("mse", 5, 0.05))
CONST_DF = {("mse", 0.02): ("DF51", 10.6034), ("mse", 0.025): ("DF51", 10.6712), ("ce", 0.04): ("DF52", 1.3502)}
F1C_DIR = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b")
F1C_MD5 = {"mse_s5": "a9c0fb6cf1e25e3021ed3687fa3335ba", "mse_s6": "f255250964aaf4cf1ff6ee0b38ca76f1",
           "mse_s7": "70bcfd390e445f7d4005707c4acf4dac", "ce_s5": "a9cde7cfa7983fead9a44a5b06d18384",
           "ce_s6": "e07255da5ab96a35ee7846944206eaa9", "ce_s7": "f386912d603a3d50fc9717c09266bdf1"}
BAD = []                                                    # runs with a non-finite loss


def md5_file(f):
    with open(f, "rb") as h:
        return hashlib.md5(h.read()).hexdigest()


def f1c(loss, seed, rate):
    """(held-out list every 10 steps, end/floor, floor) of published SOAP at 600 steps [F1c]; the file is pinned by md5."""
    key = "%s_s%d" % (loss, seed)
    f = os.path.join(F1C_DIR, key + ".json")
    got = md5_file(f)
    assert got == F1C_MD5[key], "F1c file %s md5 %s != %s" % (f, got, F1C_MD5[key])
    d = json.load(open(f))
    r = [r for r in d["res"] if r["arm"]["opt"] == "soap" and r["arm"]["lr0"] == rate]
    assert len(r) == 1, "rate %g not once in %s" % (rate, f)
    return [h for _, _, h in r[0]["hl"]], r[0]["end"], d["floor"]


def tag(arm, loss, seed, rate):
    return "%s_%s_s%d_lr%g" % (arm, loss, seed, rate)


def write_json(path, obj):
    with open(path, "x") as h:                              # never overwritten
        json.dump(obj, h)


def read_run(d, arm, loss, seed, rate):
    return json.load(open(os.path.join(d, tag(arm, loss, seed, rate) + ".json")))


# ---------------------------------------------------------------- the switchable step
class Arm(SOAP):
    """One switch setting.  Keeps its own per-tensor states (moments, factors, basis); never touches the weights."""

    def __init__(self, params, on):
        super().__init__([torch.zeros(1, device=DEV)], lr=1.0, betas=(B1, B2), weight_decay=0.0, precondition_frequency=PF)
        self.on = frozenset(on)
        self.S = {}
        for n, p in params.items():
            st = {"m": torch.zeros_like(p), "v": torch.zeros_like(p), "t": 0, "vstat": None}
            self.init_preconditioner(p.detach(), st, precondition_frequency=PF, shampoo_beta=B2, precondition_1d=False)
            self.S[n] = st

    @staticmethod
    def identity(GG):
        return [[] if len(m) == 0 else torch.eye(m.shape[0], device=m.device) for m in GG]

    @staticmethod
    def rotated(Q0, Q1, v):
        ML, MR = Q1[0].T @ Q0[0], Q0[1].T @ Q1[1]
        return (ML * ML) @ v @ (MR * MR)

    def refresh(self, st):
        """new basis from the current factors, and v carried into it (switch d); records |v_rot - v_perm|^2 and |v_perm|^2"""
        if len(st["GG"][0]) == 0:                           # 1-D tensors: no basis
            return
        Q0, v0 = st["Q"], st["v"]
        if "c" in self.on:
            Q1, vp = [], v0
            for i, (m, o) in enumerate(zip(st["GG"], Q0)):
                q = torch.linalg.eigh(m.double() + 1e-30 * torch.eye(m.shape[0], device=m.device, dtype=torch.float64))[1].float()
                if "d" not in self.on:
                    q = torch.flip(q, [1])
                    vp = vp.index_select(i, torch.argsort(torch.diag(o.T @ m @ o), descending=True))
                Q1.append(q)
        else:
            tmp = {"GG": st["GG"], "Q": Q0, "exp_avg_sq": v0}
            Q1 = self.get_orthogonal_matrix_QR(tmp)
            vp = tmp["exp_avg_sq"]
        vr = self.rotated(Q0, Q1, v0)
        st["vstat"] = (float(((vr - vp).double() ** 2).sum()), float((vp.double() ** 2).sum()))
        st["Q"] = Q1
        st["v"] = vr if "d" in self.on else vp.clone()

    def direction(self, n, g, k):
        """the step at call k (1-based) from gradient g: (vector, scalar), the weights change by -lr * scalar * vector; None:
        no step.  Updates the moments, as the published step does before its weight update."""
        st = self.S[n]
        if "b" in self.on and k > 1 and (k - 1) % PF == 0:  # refresh at the start of the call, factors of earlier calls
            mp = self.project_back(st["m"], st)
            self.refresh(st)
            st["m"] = self.project(mp, st)
        if k == 1 and "a" not in self.on:
            return None
        if st["Q"] is None:
            st["Q"] = self.identity(st["GG"])
        gp = self.project(g, st)
        st["t"] += 1
        t = st["t"]
        st["m"].mul_(B1).add_(gp, alpha=(1.0 - B1))
        if "e" in self.on and t == 1:
            st["v"] = gp.square()
        else:
            st["v"].mul_(B2).add_(gp.square(), alpha=(1.0 - B2))
        bc1, bc2 = 1.0 - B1 ** t, 1.0 - B2 ** t
        if "f" in self.on:
            return self.project_back((st["m"] / bc1) / ((st["v"] / bc2).sqrt() + EPS), st), 1.0
        denom = st["v"].sqrt().add_(EPS)
        return self.project_back(st["m"] / denom, st), (bc2 ** .5) / bc1

    def post(self, n, g, k):
        """after the weight update: factors take g; basis changes of the published schedule (b off)"""
        st = self.S[n]
        mp = self.project_back(st["m"], st) if st["Q"] is not None else None
        if len(st["GG"][0]) > 0:                            # the published factor update (soap.py, not merged dims)
            st["GG"][0].lerp_(torch.tensordot(g, g, dims=[[1], [1]]), 1 - B2)
            st["GG"][1].lerp_(torch.tensordot(g, g, dims=[[0], [0]]), 1 - B2)
        if "b" not in self.on:
            if k == 1:
                Q0, Q1 = st["Q"], self.get_orthogonal_matrix(st["GG"])
                if "d" in self.on and st["t"] > 0 and len(st["GG"][0]) > 0:
                    st["v"] = self.rotated(Q0, Q1, st["v"])
                st["Q"] = Q1
            elif (k - 1) % PF == 0:
                self.refresh(st)
        if st["t"] > 0:
            st["m"] = self.project(mp, st)


def batch_grad(p, pool, k):
    x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
    L = ys.loss_fn(ys.fwd(p, x), y)
    return float(L.detach()), dict(zip(p.keys(), torch.autograd.grad(L, list(p.values()))))


def held(p):
    return ys.held({k: v.detach() for k, v in p.items()})


def run_harness(on, rate, K, pool):
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(SEED).items()}
    arm = Arm(p, on)
    hl = []
    for k in range(1, K + 1):
        L, g = batch_grad(p, pool, k)
        if not math.isfinite(L):
            hl.append((k, 0.0, float("nan")))
            break
        lr = rate * (1 - (k - 1) / K)
        with torch.no_grad():
            for n in p:
                d = arm.direction(n, g[n], k)
                if d is not None:
                    p[n].add_(d[0], alpha=-(lr * d[1]))
                arm.post(n, g[n], k)
        if k % EVAL == 0:
            hl.append((k, 0.0, held(p)))
            if not math.isfinite(hl[-1][2]):
                break
    return hl


def end_of(hl, K):
    h = [x[2] for x in hl]
    if not h or hl[-1][0] != K - K % EVAL or not all(math.isfinite(v) for v in h):
        return float("nan")
    return sum(h[-3:]) / len(h[-3:]) / ys.FLOOR


def one_run(out, arm, rate, K, pool, pinfo, on=None):
    """arm 'var' = bso.run_bso unchanged; otherwise the harness with the switches `on`"""
    name = tag(arm, LOSS, SEED, rate)
    if arm == "var":
        hl = bso.run_bso(dict(lr0=rate), K, pool, name)[0]
    else:
        hl = run_harness(on, rate, K, pool)
    end = end_of(hl, K)
    h = [x[2] for x in hl]
    rises = sum(1 for u, v in zip(h, h[1:]) if v > u)
    print("RUN %-24s : end/floor %.4f ; 10-step rises %d%s  [%.0fs]"
          % (name, end, rises, " (left R or unclassified)" if rises else "", time.time() - T0), flush=True)
    if not math.isfinite(end):
        BAD.append(name)
        print("INVESTIGATE: non-finite loss in %s (last logged call %s): THEORY 6.1 class (ii), its result is not used"
              % (name, hl[-1][0] if hl else "-"), flush=True)
    write_json(os.path.join(out, name + ".json"), dict(arm=arm, on="".join(sorted(on)) if on is not None else None, loss=LOSS,
                                                       seed=SEED, rate=rate, K=K, floor=ys.FLOOR, end=end, hl=hl, **pinfo))
    return hl, end


def make_pool(K):
    pool = bso.make_pool(K)
    pinfo = dict(pool_md5=bso.pool_md5(pool), tf32_flags=bso.tf32_flags())
    print("POOL MD5 %s (loss %s seed %d K %d) | TF32 FLAGS at the draw %s" % (pinfo["pool_md5"], LOSS, SEED, K, pinfo["tf32_flags"]),
          flush=True)
    return pool, pinfo


# ---------------------------------------------------------------- per-step readout
def make_F(NF):
    g = torch.Generator(device=DEV).manual_seed(31002)
    with bso.tf32_set(False):
        X, Y = ys.draw(NF, g)
    print("F %d sequences (seed 31002) token md5 %s" % (NF, hashlib.md5(X.cpu().numpy().tobytes()).hexdigest()), flush=True)
    return X, Y


@torch.no_grad()
def seq_loss(q, X, Y):
    """per-sequence loss on F, float64"""
    out = []
    for i in range(0, X.shape[0], 256):
        z = ys.fwd(q, X[i:i + 256])
        y = Y[i:i + 256]
        if LOSS == "mse":
            out.append(0.5 * ((z - y.double()) ** 2).sum(-1).mean(1))
        else:
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, O), y.reshape(-1), reduction="none").view(z.shape[0], -1).mean(1))
    return torch.cat(out)


def mean_se(c):
    return float(c.mean()), float(c.std()) / math.sqrt(c.numel())


def replay_step(rate, K, last, calls, F, pool):
    """published replay (all off) with one shadow per switch (published + x) at the same weights and gradients"""
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(SEED).items()}
    arms = {"pub": Arm(p, ())}
    arms.update({x: Arm(p, x) for x in SW})
    reads, vrows, hl = [], [], []
    for k in range(1, last + 1):
        L, g = batch_grad(p, pool, k)
        assert math.isfinite(L), "INVESTIGATE: non-finite batch loss in the published replay at call %d" % k
        lr = rate * (1 - (k - 1) / K)
        with torch.no_grad():
            dirs = {a: {n: arms[a].direction(n, g[n], k) for n in p} for a in arms}
            if k == 1 or k in calls:
                q = {n: v.detach().double() for n, v in p.items()}
                L0 = seq_loss(q, *F)

                def step_of(a):
                    return {n: (torch.zeros_like(q[n]) if dirs[a][n] is None else -(lr * dirs[a][n][1]) * dirs[a][n][0].double()) for n in p}

                def dec(d):                                  # one-step decrease on F, per sequence
                    return L0 - seq_loss({n: q[n] + d[n] for n in p}, *F)
                dp = step_of("pub")
                decp = dec(dp)
                np2 = sum(float((dp[n] ** 2).sum()) for n in p)
                for x in (("a",) if k == 1 else SW):
                    d = step_of(x)
                    c = dec(d) - decp
                    nd2 = sum(float((d[n] ** 2).sum()) for n in p)
                    diff = math.sqrt(sum(float(((d[n] - dp[n]) ** 2).sum()) for n in p))
                    dot = sum(float((d[n] * dp[n]).sum()) for n in p)
                    cm, se = mean_se(c)
                    if not math.isfinite(cm):
                        BAD.append("step_%s_s%d_lr%g_call%d_%s" % (LOSS, SEED, rate, k, x))
                        print("INVESTIGATE: non-finite loss on F in the step readout (%s s%d lr%g call %d switch %s): THEORY 6.1 "
                              "class (ii), this read is not used" % (LOSS, SEED, rate, k, x), flush=True)
                    row =dict(call=k, switch=x, norm=math.sqrt(nd2), norm_pub=math.sqrt(np2),
                               rel=diff / math.sqrt(np2) if np2 > 0 else None,
                               cos=dot / math.sqrt(np2 * nd2) if np2 > 0 and nd2 > 0 else None,
                               dec_pub=mean_se(decp)[0], contrast=cm, se=se)
                    reads.append(row)
                    print("STEP %s s%d lr%g call %3d switch %s : |d-d_pub|/|d_pub| %s  cos %s  |d| %.4g  dec_pub %.6g  "
                          "dec(x)-dec(pub) %+.3e  SE %.3e" % (LOSS, SEED, rate, k, x, "n/a" if row["rel"] is None else "%.4g" % row["rel"],
                                                              "n/a" if row["cos"] is None else "%.5f" % row["cos"], row["norm"],
                                                              row["dec_pub"], cm, se), flush=True)
            for n in p:
                d = dirs["pub"][n]
                if d is not None:
                    p[n].add_(d[0], alpha=-(lr * d[1]))
                for a in arms:
                    arms[a].post(n, g[n], k)
        if k > 1 and (k - 1) % PF == 0:
            vs = [s["vstat"] for s in arms["pub"].S.values() if s["vstat"] is not None]
            num, den = sum(v[0] for v in vs), sum(v[1] for v in vs)
            per = [math.sqrt(a / b) for a, b in vs if b > 0]
            row = dict(call=k, ratio=math.sqrt(num / den) if den > 0 else None, max_tensor=max(per) if per else None)
            vrows.append(row)
            print("REFRESH %s s%d lr%g end of call %3d : |v_rot - v_perm|/|v_perm| all 2-D tensors %s ; largest tensor %s"
                  % (LOSS, SEED, rate, k, "n/a" if row["ratio"] is None else "%.4g" % row["ratio"],
                     "n/a" if row["max_tensor"] is None else "%.4g" % row["max_tensor"]), flush=True)
        if k % EVAL == 0:
            hl.append((k, 0.0, held(p)))
    return reads, vrows, hl


# ---------------------------------------------------------------- modes
def rel_diff(a, b):
    return max(abs(u - v) / abs(v) for u, v in zip(a, b))


def mode_smoke(out):
    assert DEV == "cpu", "smoke is a CPU run"
    K = 24
    assert EVAL == 1, "smoke needs YEVAL=1"
    torch.set_num_threads(1)   # with more CPU threads the published class itself repeats only to about 1e-3 over 24 calls
    pool, pinfo = make_pool(K)
    ok = True
    for ref_name, on, tol, ref_fn in (("off", "", 1e-4, bso.run_soap), ("on", SW, 1e-3, bso.run_bso)):
        ref = [h for _, _, h in ref_fn(dict(lr0=0.02), K, pool, ref_name)[0]]
        hl, _ = one_run(out, ref_name, 0.02, K, pool, pinfo, on=on)
        r = rel_diff([h for _, _, h in hl], ref) if len(hl) == len(ref) == K else float("inf")
        print("SMOKE all %s against %s: max relative held-out difference over %d calls %.3g (limit %g) : %s"
              % (ref_name, ref_fn.__name__, K, r, tol, "OK" if r <= tol else "MISMATCH INVESTIGATE"), flush=True)
        ok = ok and r <= tol
    for x in SW:
        one_run(out, "add-" + x, 0.02, K, pool, pinfo, on=x)
        one_run(out, "drop-" + x, 0.02, K, pool, pinfo, on=SW.replace(x, ""))
    reads, vrows, hl = replay_step(0.02, K, 22, {2, 11, 12, 21, 22}, make_F(64), pool)
    off = json.load(open(os.path.join(out, tag("off", LOSS, SEED, 0.02) + ".json")))["hl"]
    r = rel_diff([h for _, _, h in hl], [h for _, _, h in off][:len(hl)])
    print("SMOKE step replay against all off: max relative difference %.3g : %s" % (r, "OK" if r <= 1e-6 else "MISMATCH INVESTIGATE"), flush=True)
    return 0 if ok and r <= 1e-6 and not BAD else 8


def worst(vals):
    """the largest value; nan if any is not finite (max() alone can drop a nan)"""
    v = list(vals)
    return max(v) if v and all(math.isfinite(x) for x in v) else float("nan")


def mode_check(out):
    K = 600
    pool, pinfo = make_pool(K)
    jobs = [r for l, r in CELLS if l == LOSS and SEED == 5] + [bad for l, s, bad, _ in STALLS if l == LOSS and s == SEED]
    rc = 0
    for rate in jobs:
        ref, ref_end, floor = f1c(LOSS, SEED, rate)
        hl, end = one_run(out, "off", rate, K, pool, pinfo, on="")
        h = [x[2] for x in hl]
        r = rel_diff(h, ref) if len(h) == len(ref) else float("inf")
        good = r <= 1e-4 and abs(floor - ys.FLOOR) <= 1e-6 * floor
        print("CHECK all off %s s%d lr%g against F1c: max relative held-out difference %.3g over %d points ; end %.4f (F1c %.4f) : %s"
              % (LOSS, SEED, rate, r, len(h), end, ref_end, "OK" if good else "MISMATCH INVESTIGATE"), flush=True)
        if not good:
            rc = 8
            break
    return 8 if BAD else rc


def mode_var(out):
    K = 600
    pool, pinfo = make_pool(K)
    for loss, rate in CELLS:
        if loss != LOSS:
            continue
        hl, end = one_run(out, "var", rate, K, pool, pinfo)
        if SEED == 5:
            fid, ref = CONST_DF[(loss, rate)]
            print("VAR %s s5 lr%g : end %.4f minus %s const %.4f = %+.4f (the variant's code has changed since that run)"
                  % (loss, rate, end, fid, ref, end - ref), flush=True)
        one_run(out, "on", rate, K, pool, pinfo, on=SW)
    for loss, seed, rate in EXTRA_VAR:
        if loss == LOSS and seed == SEED:
            one_run(out, "var", rate, K, pool, pinfo)
    return 8 if BAD else 0


def mode_endsum(out):
    """the a4_ends keys of A4_theory.md: all-off against F1c (the six check runs) and the CE residual over G (3 seeds)"""
    runs = [(loss, 5, rate) for loss, rate in CELLS] + [(loss, seed, bad) for loss, seed, bad, _ in STALLS]
    rels = []
    for loss, seed, rate in runs:
        ref = f1c(loss, seed, rate)[0]
        h = [x[2] for x in read_run(out, "off", loss, seed, rate)["hl"]]
        rels.append(worst(abs(u - v) / abs(v) for u, v in zip(h, ref)) if len(h) == len(ref) else float("nan"))
    print("KEY all-off max rel diff: %.6g  (%d runs against F1c)" % (worst(rels), len(rels)), flush=True)
    G = cell_gaps(out)[("ce", 0.04)][0]
    q = []
    for s in SEEDS:
        resid = read_run(out, "on", "ce", s, 0.04)["end"] - read_run(out, "var", "ce", s, 0.04)["end"]
        q.append(abs(resid) / abs(G[s]) if G[s] else float("inf"))
    print("KEY ce0.04 max residual over G: %.6g  (max over seeds 5, 6, 7 of |end(all on) - end(variant)| / |G|)" % worst(q), flush=True)
    return 0


def cell_gaps(ends):
    """G = end(run_bso) - end(F1c published) per cell and seed; a cell is read only if G has one sign at all seeds"""
    gaps = {}
    for loss, rate in CELLS:
        G = {s: read_run(ends, "var", loss, s, rate)["end"] - f1c(loss, s, rate)[1] for s in SEEDS}
        v = list(G.values())
        gaps[(loss, rate)] = (G, all(x > 0 for x in v) or all(x < 0 for x in v))
    return gaps


def switch_jobs(gaps):
    """unique (loss, seed, rate, arm, switches on) of this process"""
    jobs = []
    for (loss, rate), (_, one_sign) in gaps.items():
        if loss == LOSS and one_sign:
            for x in SW:
                jobs.append((loss, SEED, rate, "add-" + x, x))
                jobs.append((loss, SEED, rate, "drop-" + x, SW.replace(x, "")))
    for loss, seed, bad, _ in STALLS:
        if loss == LOSS and seed == SEED:
            for x in SW:
                if (loss, seed, bad, "add-" + x, x) not in jobs:
                    jobs.append((loss, seed, bad, "add-" + x, x))
    return jobs


def mode_switch(out, ends):
    K = 600
    gaps = cell_gaps(ends)
    for (loss, rate), (G, one_sign) in gaps.items():
        if loss == LOSS:
            print("GAP %s lr%g : %s : %s" % (loss, rate, "  ".join("s%d %+.4f" % (s, G[s]) for s in SEEDS),
                                             "one sign, switch runs" if one_sign else "no consistent difference at this cell, no switch runs"), flush=True)
    jobs = switch_jobs(gaps)
    print("JOBS %s s%d : %d switch runs" % (LOSS, SEED, len(jobs)), flush=True)
    if jobs:
        pool, pinfo = make_pool(K)
        for _, _, rate, arm, on in jobs:
            one_run(out, arm, rate, K, pool, pinfo, on=on)
    return 8 if BAD else 0


def mode_step(out):
    K = 600
    pool, pinfo = make_pool(K)
    calls = {2, 3, 5} | {10 * j + i for j in range(1, 16) for i in (1, 2)}
    F = make_F(2048)
    rc = 0
    for loss, rate in CELLS:
        if loss != LOSS:
            continue
        reads, vrows, hl = replay_step(rate, K, max(calls), calls, F, pool)
        ref = f1c(LOSS, SEED, rate)[0][:len(hl)]
        r = rel_diff([x[2] for x in hl], ref)
        print("REPLAY %s s%d lr%g against F1c to call %d: max relative difference %.3g : %s"
              % (LOSS, SEED, rate, hl[-1][0], r, "OK" if r <= 1e-4 else "MISMATCH INVESTIGATE"), flush=True)
        if r > 1e-4:
            rc = 8
        write_json(os.path.join(out, tag("step", LOSS, SEED, rate) + ".json"),
                   dict(loss=LOSS, seed=SEED, rate=rate, K=K, reads=reads, refresh=vrows, replay_rel=r, **pinfo))
    return 8 if BAD else rc


def mode_stepsum(out):
    """the a4_step key of A4_theory.md: switch d's shadow step against published at the calls read before the first refresh"""
    rels = []
    for loss, rate in CELLS:
        for s in SEEDS:
            d = json.load(open(os.path.join(out, tag("step", loss, s, rate) + ".json")))
            rows = [r for r in d["reads"] if r["switch"] == "d" and 2 <= r["call"] <= 11]
            assert sorted(r["call"] for r in rows) == [2, 3, 5, 11], "switch d reads of calls 2-11: %s" % [r["call"] for r in rows]
            rels += [float("nan") if r["rel"] is None else r["rel"] for r in rows]
    print("KEY d max reldiff calls 2-11: %.6g  (%d reads: calls 2, 3, 5, 11, 3 cells x 3 seeds)" % (worst(rels), len(rels)), flush=True)
    return 0


def flop_totals(K):
    """both methods under ONE rule (operations of each method, matrix products only): per step 3 forward passes and 4 two-sided
    rotations per 2-D tensor (the convention of bso.run_soap); eigh 10(m^3+n^3); power iteration + QR 4(m^3+n^3); the M o M
    carry 2(m^3+n^3) for the two change-of-basis matrices plus one two-sided product on v.  Refreshes at calls 11, 21, ..."""
    shapes = [tuple(v.shape) for v in ys.init(ys.SEED).values() if v.ndim == 2]
    R = sum(bso.rot_flops(s) for s in shapes)
    C = sum(m ** 3 + n ** 3 for m, n in shapes)
    nref = (K - 1) // PF
    base = K * (3 * bso.F_FWD + 4 * R)
    return base + 10 * C + nref * 4 * C, base + nref * (10 * C + 2 * C + R), nref


def shares(out, ends, loss, rate, G):
    print("\nCELL %s lr%g (G = end(variant) - end(published): %s)" % (loss, rate, "  ".join("s%d %+.4f" % (s, G[s]) for s in SEEDS)), flush=True)
    res = {}
    for x in SW:
        add, drop, drop_h = {}, {}, {}
        for s in SEEDS:
            pub = f1c(loss, s, rate)[1]
            var = read_run(ends, "var", loss, s, rate)["end"]
            allon = read_run(ends, "on", loss, s, rate)["end"]
            dx = read_run(out, "drop-" + x, loss, s, rate)["end"]
            add[s] = (read_run(out, "add-" + x, loss, s, rate)["end"] - pub) / G[s]
            drop[s] = (var - dx) / G[s]
            drop_h[s] = (allon - dx) / G[s]
        ma, md = sum(add.values()) / 3, sum(drop.values()) / 3
        finite = all(math.isfinite(v) for v in list(add.values()) + list(drop.values()))
        one = lambda d: all(v > 0 for v in d.values()) or all(v < 0 for v in d.values())
        if not finite:
            lab = "not read (a run is not finite)"
        elif ma >= 0.5 and md >= 0.5 and one(add) and one(drop):
            lab = "accounts"
        elif all(abs(v) <= 0.25 for v in list(add.values()) + list(drop.values())):
            lab = "no part"
        else:
            lab = "partial or interaction"
        res[x] = dict(s_add=add, s_drop=drop, s_drop_from_all_on=drop_h, label=lab)
        print("  switch %s : s_add %s (mean %+.3f) ; s_drop %s (mean %+.3f) ; [s_drop from all-on, not used for the label: %s] : %s"
              % (x, " ".join("%+.3f" % add[s] for s in SEEDS), ma, " ".join("%+.3f" % drop[s] for s in SEEDS), md,
                 " ".join("%+.3f" % drop_h[s] for s in SEEDS), lab), flush=True)
    return res


def mode_table(out, ends, stepd):
    res = dict(cells={}, stalls=[], d_reading=None)
    for (loss, rate), (G, one_sign) in cell_gaps(ends).items():
        key = "%s_lr%g" % (loss, rate)
        resid = {s: read_run(ends, "on", loss, s, rate)["end"] - read_run(ends, "var", loss, s, rate)["end"] for s in SEEDS}
        ok = all(abs(resid[s]) <= 0.1 * abs(G[s]) for s in SEEDS)
        print("\nRESIDUAL %s : end(all on) - end(variant) %s ; limit 0.1|G| : %s"
              % (key, " ".join("s%d %+.4f" % (s, resid[s]) for s in SEEDS),
                 "within the limit" if ok else "over the limit: the switch list is incomplete in this cell, no share is read"), flush=True)
        c = dict(G=G, one_sign=one_sign, residual=resid, residual_ok=ok)
        if not one_sign:
            print("CELL %s : no consistent difference at this cell" % key, flush=True)
        elif ok:
            c["switches"] = shares(out, ends, loss, rate, G)
        res["cells"][key] = c
    cell = res["cells"]["ce_lr0.04"]
    f = cell.get("switches", {}).get("f")
    if f is None or f["label"].startswith("not read"):
        why = ("no one-sign gap" if not cell["one_sign"] else "residual over the limit" if not cell["residual_ok"]
               else "a run is not finite")
        print("KEY ce0.04 f max abs share: not read (%s)" % why, flush=True)
    else:
        print("KEY ce0.04 f max abs share: %.6g  (max over seeds of |s_add| and |s_drop|)"
              % worst(abs(v) for v in list(f["s_add"].values()) + list(f["s_drop"].values())), flush=True)
    print("\nSTALL READINGS (one run per seed and rate: preliminary; a candidate is not an explanation)", flush=True)
    for loss, seed, bad, fine in STALLS:
        pub = f1c(loss, seed, bad)[1]
        S = pub - f1c(loss, seed, fine)[1]
        G = read_run(ends, "var", loss, seed, bad)["end"] - pub
        for x in SW:
            e = read_run(out, "add-" + x, loss, seed, bad)["end"]
            rx = (pub - e) / S
            row = dict(seed=seed, rate=bad, switch=x, S=S, G=G, end=e, r=rx, diff=e - pub,
                       candidate=bool(math.isfinite(rx) and rx >= 0.5))
            res["stalls"].append(row)
            print("  seed %d lr%g switch %s : S %.4f ; end(pub+x) %.4f ; r_x %+.3f ; end(pub+x)-end(pub) %+.4f = %+.3f of G %+.4f : %s"
                  % (seed, bad, x, S, e, rx, e - pub, (e - pub) / G if G else float("nan"), G,
                     "candidate cause in this run" if row["candidate"] else "not in this run"), flush=True)
    # lead D1: switch d's contrast at the first step after each refresh (calls 12, 22, ..., 152)
    signs = []
    for loss, rate in CELLS:
        for s in SEEDS:
            d = json.load(open(os.path.join(stepd, tag("step", loss, s, rate) + ".json")))
            rows = [r for r in d["reads"] if r["switch"] == "d" and r["call"] % PF == 2 and r["call"] > 2]
            assert len(rows) == 15, "expected 15 post-refresh reads, got %d" % len(rows)
            up = sum(1 for r in rows if r["contrast"] > 2 * r["se"])
            dn = sum(1 for r in rows if r["contrast"] < -2 * r["se"])
            signs.append((up, dn))
            print("D1 %s s%d lr%g : of 15 post-refresh steps, rotation (x = d) lowers more beyond 2 SE at %d, permutation at %d"
                  % (loss, s, rate, up, dn), flush=True)
    up, dn = sum(a for a, _ in signs), sum(b for _, b in signs)
    reading = ("unresolved (inside 2 SE at all)" if not up and not dn else
               "mixed, unresolved (resolved with both signs)" if up and dn else
               "the M o M rotation lowers the loss more at the resolved states" if up else
               "the permutation lowers the loss more at the resolved states")
    res["d_reading"] = dict(up=up, down=dn, reading=reading)
    print("D1 READING : %s (rotation %d, permutation %d, of %d reads)" % (reading, up, dn, 15 * len(signs)), flush=True)
    fp, fv, nref = flop_totals(600)
    res["flops"] = dict(published=fp, variant=fv, refreshes=nref)
    print("FLOPS under one rule, K 600 (%d refreshes): published %.4g ; variant %.4g ; ratio %.4f  (the two codes' own counts: "
          "3.75e11 and 4.78e11, two different rules)" % (nref, fp, fv, fv / fp), flush=True)
    write_json(os.path.join(out, "results.json"), res)
    return 0


def main():
    mode, out = sys.argv[1], sys.argv[2]
    ys_dev = os.environ.get("YDEV", "")
    if ys_dev != DEV:
        sys.exit("ABORT: YDEV=%r but the device in use is %s" % (ys_dev, DEV))
    soapf = sys.modules["soap"].__file__
    assert md5_file(soapf) == SOAP_MD5, "soap.py is not the published file: %s" % soapf
    assert os.path.isdir(out), "output directory %s must exist" % out
    print("SETTINGS a4 %s ; loss=%s seed=%d dev=%s ; torch %s ; soap md5 %s ; bso md5 %s ; TF32 %s"
          % (mode, LOSS, SEED, DEV, torch.__version__, SOAP_MD5, md5_file(bso.__file__), bso.tf32_flags()), flush=True)
    rc = {"smoke": lambda: mode_smoke(out), "check": lambda: mode_check(out), "var": lambda: mode_var(out),
          "step": lambda: mode_step(out), "endsum": lambda: mode_endsum(out), "stepsum": lambda: mode_stepsum(out),
          "switch": lambda: mode_switch(out, sys.argv[3]),
          "table": lambda: mode_table(out, sys.argv[3], sys.argv[4])}[mode]()
    print("A4 PY %s %s s%d exit %d  [%.0fs]" % (mode, LOSS, SEED, rc, time.time() - T0), flush=True)
    sys.exit(rc)


if __name__ == "__main__":
    main()
