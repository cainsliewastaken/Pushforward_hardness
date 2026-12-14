#!/usr/bin/env python
"""q1r1u2u2u1_mem.py -- q1.r1.u2.u2.u1 (contract bs_optimizer/theory/inbox/q1.r1.u2.u2.u1.md, md5 2b27e0f5009f5d65626d9f3edeaf82a3).
MEASURE-ONLY.

Why does the order of the failing against the fine run in the removed share of SOAP's m change at seed 7?
This is bench/q1r1u3_mem.py (md5 058e44fc2be9374ebd98d430555baac4) on seed 7, rates 0.02 (fine) and 0.025 (failing): the replay,
the direct null projector, the five factors and the checks are that script's.  Seed 6's rows are read from q1.r1.u3's saved
results.json; nothing of seed 6 is recomputed.

At read call k: s_p = Dbar * Gamma * (C_n / C_g) * lambda [exact identity, q1.r1.u3].  With delta_f(seed) = ln f(failing) -
ln f(fine), X_f = delta_f(7) - delta_f(6) and Sum_f X_f = Delta_p(7) - Delta_p(6) [exact].
Reading (contract): label KEEP (1) if delta_Gamma(7) >= delta_Gamma(6)/2 (a chosen line) at all of calls 22, 52, 97, else SEED6 (0).
C_k = the factors with X_f < (Delta_p(7) - Delta_p(6))/2 (a chosen criterion), empty where that difference is not below zero;
end states (a)-(d) from C at 22, 52, 97; they answer the why only and set no label.

Usage (in bs_optimizer/bench):  env YLOSS=mse YSEED=7 YDEV=cpu|cuda ... python -u q1r1u2u2u1_mem.py [--smoke] --out DIR
--smoke: CPU allowed; calls 1..22, read calls 12 15 17 20 22; no F1c or q1.r1 comparison; the seed-7 rows are paired with seed 6's
rows at calls 22 37 52 77 97 to run the reading's code path only; every key line carries the prefix SMOKE_; no number is usable.
End: "Q1R1U2U2U1 OK" (exit 0; smoke "Q1R1U2U2U1 SMOKE OK") or "Q1R1U2U2U1 INVESTIGATE: <why>" (exit 9, nothing is read).
Env: YLOSS=mse, YSEED=7, YDEV (required); YBENCH (bench modules; default this file's directory).
"""
import argparse
import ast
import copy
import hashlib
import json
import math
import os
import subprocess
import sys
import time

T0 = time.time()
HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
CONTRACT = "theory/inbox/q1.r1.u2.u2.u1.md 2b27e0f5009f5d65626d9f3edeaf82a3"
LABEL = ("1 seed (7), MSE, published SOAP rates 0.02 (fine) and 0.025 (failing), calls up to 97, single problem (synthetic "
         "teacher-sequence bench), preliminary; per state only; compared with q1.r1.u3's saved seed 6 rows (rates 0.025, 0.03)")
PARTS_MD5 = "08d00e330905c9ba1e2d3db11f290a84"                    # bench/q1r1_parts.py
SOAP_MD5 = "d90c23e2042f506e7f6919e286a5982f"
REF_MD5 = "70bcfd390e445f7d4005707c4acf4dac"                      # F1c json, seed 7
Q1R1_MD5 = "c74f48027befe037991ec04fc72d8f62"                     # q1.r1 bso_q1r1/s7/results.json
S6_MD5 = "f5f1cd9db3b4a52e11b5c5a75b3ba2a9"                       # q1.r1.u3 bso_q1r1u3/s6/results.json
FINE, FAIL = 0.02, 0.025
FINE6, FAIL6 = 0.025, 0.03                                        # seed 6, saved
RATES = (FINE, FAIL)
K_SCHED = 600                                                     # lr(t) = rate * (1 - (t-1)/600)
B1 = 0.9
READ_REAL, END_REAL = (22, 37, 52, 77, 97), (22, 52, 97)
READ_SMOKE, END_SMOKE = (12, 15, 17, 20, 22), (12, 17, 22)
PAIR_SMOKE = dict(zip(READ_SMOKE, READ_REAL))                     # smoke only: seed-6 call each smoke call is paired with
FACTORS = ("Dbar", "Gamma", "C_n", "1/C_g", "lambda")
GATE_REL, TOL_M, TOL_Q1R1, TOL_RES, TOL_ROT, TOL_PROD, TOL_SPLIT, TOL_X = 1e-4, 1e-2, 0.01, 1e-10, 0.05, 1e-10, 0.01, 1e-8


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--smoke", action="store_true")
    return ap.parse_args()


for _v in ("YLOSS", "YSEED", "YDEV"):
    if _v not in os.environ:
        sys.exit("q1r1u2u2u1_mem.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "7":
    sys.exit("q1r1u2u2u1_mem.py: YLOSS=mse and YSEED=7 only")

sys.path.insert(0, BENCH)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402
import stepgap as sg  # noqa: E402
from diag import soap_rot  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("q1r1u2u2u1_mem.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))
F64 = torch.float64
DEV = ys.DEV


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def extract(funcs, ns):
    """the named top-level functions of bench/q1r1_parts.py, verbatim by ast, executed in ns"""
    path = os.path.join(BENCH, "q1r1_parts.py")
    got = md5(path)
    if got != PARTS_MD5:
        sys.exit("q1r1u2u2u1_mem.py: q1r1_parts.py md5 %s != %s" % (got, PARTS_MD5))
    with open(path) as f:
        body = ast.parse(f.read()).body
    keep = [n for n in body if isinstance(n, ast.FunctionDef) and n.name in funcs]
    if sorted(n.name for n in keep) != sorted(funcs):
        sys.exit("q1r1u2u2u1_mem.py: q1r1_parts.py does not hold each of %s once" % (funcs,))
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    return ns


Q1 = extract(["lin_proj", "_sylv", "make_project", "to64", "soap_parts"],
             {"torch": torch, "F64": F64, "ys": ys, "sg": sg, "soap_rot": soap_rot, "BETA1": B1, "BETA2": 0.95, "EPS": 1e-8})
lin_proj, make_project, to64, soap_parts = (Q1[n] for n in ("lin_proj", "make_project", "to64", "soap_parts"))

RES = {"contract": CONTRACT, "labels": LABEL, "task": "q1.r1.u2.u2.u1", "complete": False, "stop": [], "replay": {}, "rows": {},
       "checks": {}, "gaps": {}, "end_state": None}
OUT, SMOKE, LOGF = None, False, None


def log(s):
    line = "[%7.1fs] %s" % (time.time() - T0, s)
    print(line, flush=True)
    LOGF.write(line + "\n")
    LOGF.flush()


def key(s):
    """a summary line: column 0, no time stamp (node/predict_score.py takes the last number after the key)"""
    s = ("SMOKE_" if SMOKE else "") + s
    print(s, flush=True)
    LOGF.write(s + "\n")
    LOGF.flush()


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def halt(why):
    RES["stop"].append(why)
    dump()
    key("Q1R1U2U2U1 INVESTIGATE: %s" % why)
    sys.exit(9)


# ------------------------------------------------------------------------------------------------ vectors
def dot(a, b):
    return float(sum((a[k] * b[k]).sum() for k in a))


def norm(a):
    return math.sqrt(dot(a, a))


def nrm(v):
    return float(torch.linalg.vector_norm(v))


def flat(t, names):
    return torch.cat([t[n].detach().reshape(-1) for n in names])


def unflat(v, names, shapes):
    out, i = {}, 0
    for n, s in zip(names, shapes):
        m = math.prod(s)
        out[n] = v[i:i + m].reshape(s).clone()
        i += m
    assert i == v.numel(), "flat vector does not match the weights"
    return out


# ------------------------------------------------------------------------------------------------ the direct null projector
def cell(f, name):
    return dict(zip(f.__code__.co_freevars, (c.cell_contents for c in f.__closure__)))[name]


class Null:
    """N_theta a = a - P_inf(theta) a on flat float64 vectors (all weights); keeps the worst residual of Verification 3"""
    worst = {"lin": 0.0, "nl": 0.0}

    def __init__(self, theta_flat, names, shapes):
        self.names, self.shapes = names, shapes
        th = unflat(theta_flat.to(F64), names, shapes)
        self.S = [k for k in names if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
        self.tc = lin_proj(th)
        self.nl_c = cell(make_project(self.tc), "nl_null")          # tangents at the centred blocks (+ a LayerNorm term)
        self.nl_th = cell(make_project(th), "nl_null")              # at theta itself: the check only
        self.den = sum(float((self.tc[k] ** 2).sum()) for k in self.S)
        z = {k: th[k].clone() if k in self.S else torch.zeros_like(th[k]) for k in names}
        self.zp = self.pl(z)
        self.zz = dot(self.zp, self.zp)

    def pl(self, a):
        """(i) + (ii): the complement of the mean directions and the tangents"""
        r = lin_proj(a)
        t = self.nl_c(r)
        c = sum(float((r[k] * self.tc[k]).sum()) for k in self.S) / self.den     # nl_null's own LayerNorm coefficient
        return {k: r[k] - (t[k] - c * self.tc[k] if k in self.S else t[k]) for k in r}

    def __call__(self, v, ln_part=False):
        a = unflat(v, self.names, self.shapes)
        r = self.pl(a)
        coef = dot(r, self.zp) / self.zz
        x = {k: r[k] - coef * self.zp[k] for k in r}
        na = norm(a)
        lin, nl = lin_proj(x), self.nl_th(x)
        Null.worst["lin"] = max(Null.worst["lin"], norm({k: x[k] - lin[k] for k in x}) / na)
        Null.worst["nl"] = max(Null.worst["nl"], norm(nl) / na)
        out = v - flat(x, self.names)
        return (out, abs(coef) * math.sqrt(self.zz)) if ln_part else out


# ------------------------------------------------------------------------------------------------ replay (q1r1_parts.replay)
def replay(SOAP, lr0, pool, refh, reads):
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    shapes = [tuple(p[n].shape) for n in names]
    opt = SOAP(list(p.values()), lr=lr0, betas=(B1, 0.95), weight_decay=0.0, precondition_frequency=10)
    tf32 = bool(torch.backends.cuda.matmul.allow_tf32)
    log("replay rate %g: TF32 %s" % (lr0, bso.tf32_flags()))
    top = max(reads)
    TH, G, at = [], [], {}
    gate = {"checked": 0, "max_rel": 0.0, "compared": not SMOKE}
    RES["replay"][str(lr0)] = {"lr0": lr0, "gate": gate, "tf32": tf32}
    for k in range(1, top + 1):
        x, y = pool[0][(k - 1) * ys.B:k * ys.B], pool[1][(k - 1) * ys.B:k * ys.B]
        for g in opt.param_groups:
            g["lr"] = lr0 * (1 - (k - 1) / K_SCHED)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        TH.append(flat(p, names).cpu().clone())                                           # theta_{k-1}
        G.append(flat({n: p[n].grad for n in names}, names).cpu().clone())                # g_k (row of call 1 is not used)
        if k in reads:
            pre = {n: copy.deepcopy(opt.state[p[n]]) for n in names}
            gB = {n: p[n].grad.detach().clone() for n in names}
            m_S, _, step, _, _, _, _ = soap_parts(pre, gB, opt.param_groups[0]["lr"], tf32)
            at[k] = {"m_S": flat(m_S, names).cpu().clone(), "step": flat(step, names).cpu().clone()}
        opt.step()
        if k in reads:
            at[k]["dS"] = flat(p, names).cpu().to(F64) - TH[-1].to(F64)
            if not bool(torch.isfinite(at[k]["dS"]).all()):
                halt("non-finite step at rate %g call %d" % (lr0, k))
        if k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({n: v.detach() for n, v in p.items()})
            if not SMOKE:
                ref = refh.get(lr0, {}).get(k)
                rel = abs(h - ref) / abs(ref) if ref else float("inf")
                if not math.isfinite(rel):
                    rel = float("inf")
                gate["checked"] += 1
                gate["max_rel"] = max(gate["max_rel"], rel)
                log("rate %g step %d held %.6f ref %s rel %.3g" % (lr0, k, h, ref, rel))
            else:
                log("rate %g step %d held %.6f (not compared: smoke)" % (lr0, k, h))
    data = {"rate": lr0, "names": names, "shapes": shapes, "theta": torch.stack(TH), "g": torch.stack(G), "read": at}
    path = os.path.join(OUT, "replay_r%g.pt" % lr0)
    torch.save(data, path)
    log("saved %s md5 %s (row t-1: theta_{t-1}, g_t of call t)" % (path, md5(path)))
    return data


# ------------------------------------------------------------------------------------------------ analysis of one rate
def analyse(data, reads, six):
    names, shapes, lr0 = data["names"], data["shapes"], data["rate"]
    TH, G = data["theta"].to(F64), data["g"].to(F64)
    qkvo = torch.cat([torch.full((math.prod(s),), n.split(".")[-1] in ("q", "k", "v", "o"), dtype=torch.bool)
                      for n, s in zip(names, shapes)])
    top = max(reads)
    own = {}                                                    # N_{theta_{t-1}} g_t, t = 2..top-1
    for t in range(2, top):
        own[t] = Null(TH[t - 1], names, shapes)(G[t - 1])
    log("rate %g: N at each call's own weights done (t = 2..%d)" % (lr0, top - 1))
    rows = {}
    for k in reads:
        theta = TH[k - 1]
        N = Null(theta, names, shapes)
        past = list(range(2, k))
        c = torch.tensor([(1 - B1) * B1 ** (k - t) for t in past], dtype=F64)
        Gp = torch.stack([G[t - 1] for t in past])
        p = c @ Gp
        m = p + (1 - B1) * G[k - 1]
        m_S = data["read"][k]["m_S"].to(F64)
        dS = data["read"][k]["dS"]
        n = torch.stack([N(G[t - 1]) for t in past])
        gn = torch.linalg.vector_norm(Gp, dim=1)
        nn = torch.linalg.vector_norm(n, dim=1)
        TT = TH[[t - 1 for t in past]]
        dt = torch.linalg.vector_norm(theta - TT, dim=1) / nrm(theta)
        dt_q = torch.linalg.vector_norm(theta[qkvo] - TT[:, qkvo], dim=1) / nrm(theta[qkvo])
        Np = N(p)
        Nm, ln_m = N(m, ln_part=True)
        NmS = N(m_S)
        NdS = N(dS)
        scn = c @ n
        T = float((c * gn).sum())
        Dbar = float((c * gn * dt).sum()) / T
        Gam = float((c * nn).sum()) / T / Dbar
        Cn = nrm(scn) / float((c * nn).sum())
        Cg = nrm(p) / T
        lam = nrm(p) / nrm(m)
        s_p = nrm(Np) / nrm(m)
        prod = Dbar * Gam * Cn / Cg * lam
        s = nrm(Nm) / nrm(m)
        rec = {"rate": lr0, "k": k, "s_p": s_p, "s": s, "s_mS": nrm(NmS) / nrm(m_S), "product": prod,
               "factors": dict(zip(FACTORS, (Dbar, Gam, Cn, 1.0 / Cg, lam))), "T": T, "norm_m": nrm(m), "norm_p": nrm(p),
               "eps_m": nrm(m - m_S) / nrm(m_S),
               "rot_remainder": nrm(c @ torch.stack([own[t] for t in past])) / nrm(scn),
               "rel_product": abs(prod - s_p) / s_p, "rel_sp_vs_s": abs(s_p - s) / s,
               "s_LN_direction": ln_m / nrm(m), "NdS_over_dS": nrm(NdS) / nrm(dS),
               "Dbar_qkvo_weights": float((c * gn * dt_q).sum()) / T,
               "soap_step_rebuild_rel": nrm(data["read"][k]["step"].to(F64) - dS) / nrm(dS),
               "age": [k - t for t in past], "d_t": dt.tolist(), "d_t_qkvo": dt_q.tolist(), "n_over_g": (nn / gn).tolist()}
        if not SMOKE:
            want = six.get((lr0, k))
            if want is not None:                                # Verification 2: the 6-round share of m_S (q1r1_parts)
                md = unflat(m_S, names, shapes)
                P6 = make_project(unflat(theta, names, shapes))(md)
                s6 = norm({kk: md[kk] - P6[kk] for kk in md}) / norm(md)
                rec["q1r1"] = {"s6": s6, "q1r1": want, "rel": abs(s6 / want - 1.0)}
        rows[k] = rec
        RES["rows"]["%g_%d" % (lr0, k)] = rec
        dump()
        log("ROW rate %g call %d | s_p %.6g s %.6g s(m_S) %.6g | %s | eps %.3g rot %.3g prod %.2g LN-part %.3g |N dS|/|dS| %.3g%s"
            % (lr0, k, s_p, s, rec["s_mS"], " ".join("%s %.6g" % (f, rec["factors"][f]) for f in FACTORS), rec["eps_m"],
               rec["rot_remainder"], rec["rel_product"], rec["s_LN_direction"], rec["NdS_over_dS"],
               " | q1.r1 s6 %.6g against %.6g" % (rec["q1r1"]["s6"], rec["q1r1"]["q1r1"]) if "q1r1" in rec else ""))
    return rows


# ------------------------------------------------------------------------------------------------ reading rule
def carriers(X, D):
    """X: f -> delta_f(7) - delta_f(6); D = Delta_p(7) - Delta_p(6).  Empty where D is not below zero."""
    return [f for f in FACTORS if X[f] < D / 2] if D < 0 else []


def end_state(C):
    """contract, Reading rule: exactly one end state; C: list (in call order) of carrier lists"""
    sets = [tuple(c) for c in C]
    if all(len(c) == 0 for c in sets):
        return "(d) C is empty at all three calls"
    if len(set(sets)) != 1:
        return "(c) C differs between calls"
    if len(sets[0]) == 1:
        return "(a) the same single factor at all three calls: %s" % sets[0][0]
    return "(b) the same set of factors at all three calls: %s" % " ".join(sets[0])


def keep_label(g7, g6):
    """contract, Label rule: 1 = KEEP (Gamma marked at every one of the calls given), 0 = SEED6"""
    return int(len(g7) == 3 and all(x >= y / 2 for x, y in zip(g7, g6)))


def reading_selftest():
    assert end_state([["Dbar"]] * 3).startswith("(a)") and end_state([["Dbar", "Gamma"]] * 3).startswith("(b)")
    assert end_state([["Dbar"], ["Gamma"], ["Dbar"]]).startswith("(c)") and end_state([[], ["Gamma"], []]).startswith("(c)")
    assert end_state([[], [], []]).startswith("(d)")
    X = {"Dbar": -0.6, "Gamma": -0.4, "C_n": 0.0, "1/C_g": 0.1, "lambda": 0.0}
    assert carriers(X, -0.9) == ["Dbar"] and carriers(X, -1.4) == [] and carriers(X, 0.0) == [] and carriers(X, 0.5) == []
    g6 = [1.045, 1.551, 1.274]
    assert keep_label([0.53, 0.78, 0.64], g6) == 1 and keep_label([0.52, 0.78, 0.64], g6) == 0
    assert keep_label([2.0, 2.0, -0.1], g6) == 0


def seed_compare(rows, six, reads, ends):
    """prints per call delta_Gamma(7) and its line, every delta_f(7), X_f, C_k and the records, then the keys, the label and the
    end state.  six: q1.r1.u3's results.json (seed 6).  In the smoke the calls are paired by PAIR_SMOKE (code path only)."""
    C, g7, g6, dg, xg = [], [], [], {}, {}
    for k in reads:
        k6 = PAIR_SMOKE[k] if SMOKE else k
        F, G = rows[FINE][k], rows[FAIL][k]
        F6, G6 = six["rows"]["%g_%d" % (FINE6, k6)], six["rows"]["%g_%d" % (FAIL6, k6)]
        d7 = {f: math.log(G["factors"][f] / F["factors"][f]) for f in FACTORS}
        d6 = six["gaps"][str(k6)]["delta"]
        dp7, dS7 = math.log(G["s_p"] / F["s_p"]), math.log(G["s_mS"] / F["s_mS"])
        dp6 = math.log(G6["s_p"] / F6["s_p"])
        if not (abs(sum(d7.values()) - dp7) <= TOL_X and abs(dp6 - six["gaps"][str(k6)]["Delta_p"]) <= TOL_X):
            halt("the five log ratios do not sum to Delta_p, or seed 6's saved rows and gaps differ, at call %d" % k)
        X = {f: d7[f] - d6[f] for f in FACTORS}
        D = dp7 - dp6
        if not abs(sum(X.values()) - D) <= TOL_X:
            halt("Sum_f X_f - (Delta_p(7) - Delta_p(6)) = %.3g at call %d" % (sum(X.values()) - D, k))
        car = carriers(X, D)
        rec_fine = {f: math.log(F["factors"][f] / F6["factors"][f]) for f in FACTORS}
        rec_fail = {f: math.log(G["factors"][f] / G6["factors"][f]) for f in FACTORS}
        same = {f: math.log(G["factors"][f] / F6["factors"][f]) for f in FACTORS}       # rate 0.025: fail on 7, fine on 6
        RES["gaps"][str(k)] = {"seed6_call": k6, "Delta_p7": dp7, "Delta_S7": dS7, "Delta_p6": dp6, "D": D, "delta7": d7,
                               "delta6": d6, "X": X, "carry": car, "decides": k in ends, "lnf7_minus_lnf6_fine": rec_fine,
                               "lnf7_minus_lnf6_fail": rec_fail, "lnf7_minus_lnf6_rate0.025": same,
                               "eps": {str(FINE): F["eps_m"], str(FAIL): G["eps_m"]}}
        key("Q1R1U2U2U1 call %d%s: Delta_p(7) %.6g Delta_p(6) %.6g Delta_S(7) %.6g diff %.6g | delta_Gamma(7) %.6g line %.6g | "
            "%s | %s | C: %s%s" % (
                k, "" if k in ends else " (record only)", dp7, dp6, dS7, D, d7["Gamma"], d6["Gamma"] / 2,
                " ".join("d7_%s %.6g" % (f, d7[f]) for f in FACTORS), " ".join("X_%s %.6g" % (f, X[f]) for f in FACTORS),
                " ".join(car) if car else "empty",
                "" if dp7 < 0 else " | order not reversed at the limit projection"))
        for name, rec in (("fine runs", rec_fine), ("failing runs", rec_fail), ("rate 0.025 (7 failing, 6 fine)", same)):
            key("Q1R1U2U2U1 call %d record ln f(7) - ln f(6), %s: %s" % (
                k, name, " ".join("%s %.6g" % (f, rec[f]) for f in FACTORS)))
        if k in ends:
            C.append(car)
            g7.append(d7["Gamma"])
            g6.append(d6["Gamma"])
            dg[k], xg[k] = d7["Gamma"], X["Gamma"]
    for k in ends:
        key("Q1R1U2U2U1_DGAM7_%d = %.6g" % (k, dg[k]))
    for k in ends:
        key("Q1R1U2U2U1_XGAM_%d = %.6g" % (k, xg[k]))
    label = keep_label(g7, g6)
    RES["label_keep"] = "not read (smoke)" if SMOKE else label
    key("Q1R1U2U2U1_KEEP = %d" % label)
    RES["end_state"] = "not read (smoke)" if SMOKE else end_state(C)
    key("Q1R1U2U2U1 END STATE: %s" % RES["end_state"])


# ------------------------------------------------------------------------------------------------ main
def provenance():
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = {os.path.basename(f): md5(f) for f in (os.path.realpath(__file__), ys.__file__, bso.__file__, sg.__file__,
                                                  sys.modules["diag"].__file__, os.path.join(BENCH, "q1r1_parts.py"))}
    return {"commit": head or "unknown", "md5": mods}


def main():
    global OUT, SMOKE, LOGF
    a = parse_args()
    OUT, SMOKE = a.out, a.smoke
    if not SMOKE and DEV != "cuda":
        sys.exit("q1r1u2u2u1_mem.py: the run replays on the GPU (YDEV=cuda); CPU only with --smoke")
    if os.path.exists(OUT) and (not os.path.isdir(OUT) or os.listdir(OUT)):
        sys.exit("q1r1u2u2u1_mem.py: %s exists and is not empty (never written into)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "log.txt"), "w")
    torch.set_num_threads(min(4, torch.get_num_threads()))          # shared login node
    reads, ends = (READ_SMOKE, END_SMOKE) if SMOKE else (READ_REAL, END_REAL)
    reading_selftest()
    RES["provenance"] = provenance()
    RES["settings"] = {"smoke": SMOKE, "reads": list(reads), "end_calls": list(ends), "rates": list(RATES), "device": DEV,
                       "torch": torch.__version__, "gpu": torch.cuda.get_device_name(0) if DEV == "cuda" else None,
                       "threads": torch.get_num_threads()}
    log("q1.r1.u2.u2.u1 %s | %s | device %s | %s%s" % (CONTRACT, LABEL, DEV, RES["provenance"], "  [SMOKE: not usable]" if SMOKE else ""))

    soap_path = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap/soap.py")
    if md5(soap_path) != SOAP_MD5:
        halt("soap.py md5 != %s (not the published file)" % SOAP_MD5)
    sys.path.insert(0, os.path.dirname(os.path.realpath(soap_path)))
    from soap import SOAP

    s6 = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1u3/s6/results.json")      # read in the smoke too
    if md5(s6) != S6_MD5:
        halt("input md5 of %s != %s" % (s6, S6_MD5))
    with open(s6) as f:
        six = json.load(f)
    need6 = {"%g_%d" % (r, k) for r in (FINE6, FAIL6) for k in READ_REAL}
    if not (six["complete"] and not six["stop"] and need6 <= set(six["rows"]) and {str(k) for k in READ_REAL} <= set(six["gaps"])):
        halt("q1.r1.u3's seed 6 results.json is not the complete run over calls %s at rates 0.025, 0.03" % (READ_REAL,))

    refh, q1six = {}, {}
    if not SMOKE:
        ref = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/mse_s7.json")
        old = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1/s7/results.json")
        for path, want in ((ref, REF_MD5), (old, Q1R1_MD5)):
            if md5(path) != want:
                halt("input md5 of %s != %s" % (path, want))
        with open(ref) as f:
            refh = {float(x["arm"]["lr0"]): {int(s): h for s, _, h in x["hl"]} for x in json.load(f)["res"]
                    if x["arm"].get("opt") == "soap"}
        with open(old) as f:
            q1six = {(s["rate"], s["k"]): s["m_outside_range_share"] for s in json.load(f)["states"]}
        need = {(r, k) for r in RATES for k in reads}
        if set(q1six) != need:
            halt("q1r1 results.json holds states %s, expected the ten of seed 7" % sorted(q1six))

    pool = bso.make_pool(K_SCHED)                                   # as bso.main: drawn first, from ys.gs
    data = {r: replay(SOAP, r, pool, refh, reads) for r in RATES}
    del pool
    dump()

    # Verification 1: the F1c gate; no number is read if it fails
    if not SMOKE:
        worst = max(RES["replay"][str(r)]["gate"]["max_rel"] for r in RATES)
        n = [RES["replay"][str(r)]["gate"]["checked"] for r in RATES]
        key("Q1R1U2U2U1_REPRO_MAX = %.6g" % worst)
        if not (min(n) == max(reads) // ys.EVAL and worst <= GATE_REL):
            halt("F1c gate fails (checks %s, max relative %.3g > %g); no number is read" % (n, worst, GATE_REL))

    torch.backends.cuda.matmul.allow_tf32 = False
    rows = {r: analyse(data[r], reads, q1six) for r in RATES}

    fails = []
    for r in RATES:
        for k in reads:
            x = rows[r][k]
            tag = "rate %g call %d" % (r, k)
            if not x["eps_m"] <= TOL_M:
                fails.append("V2 eps %s %.3g" % (tag, x["eps_m"]))
            if "q1r1" in x and not x["q1r1"]["rel"] <= TOL_Q1R1:
                fails.append("V2 q1.r1 %s %.6g != %.6g" % (tag, x["q1r1"]["s6"], x["q1r1"]["q1r1"]))
            if not x["rot_remainder"] <= TOL_ROT:
                fails.append("V2 rot %s %.3g" % (tag, x["rot_remainder"]))
            if not x["rel_product"] <= TOL_PROD:
                fails.append("V2 product %s %.3g" % (tag, x["rel_product"]))
            if not x["rel_sp_vs_s"] <= TOL_SPLIT:
                fails.append("V2 s_p against s %s %.3g" % (tag, x["rel_sp_vs_s"]))
            if not all(math.isfinite(v) and v > 0 for v in [x["s_p"], x["s"], x["s_mS"]] + list(x["factors"].values())):
                fails.append("non-finite or non-positive factor %s" % tag)
    if not SMOKE:
        n10 = sum("q1r1" in rows[r][k] for r in RATES for k in reads)
        if n10 != 10:
            fails.append("V2 compared %d of q1.r1's 10 values" % n10)
    res_lin, res_nl = Null.worst["lin"], Null.worst["nl"]
    RES["checks"] = {"projector_residual_lin": res_lin, "projector_residual_nl": res_nl, "fails": fails}
    log("projector residuals over every direct projection: |x - lin_proj x|/|a| %.3g, |nl_null x|/|a| %.3g (limit %g)"
        % (res_lin, res_nl, TOL_RES))
    if not (res_lin <= TOL_RES and res_nl <= TOL_RES):
        fails.append("V2 projector residual lin %.3g nl %.3g" % (res_lin, res_nl))
    dump()
    if fails:
        halt("verification failed (%s); no end state" % "; ".join(fails))

    seed_compare(rows, six, reads, ends)
    RES["seconds"] = time.time() - T0
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated 4000)" % RES["peak_GPU_MiB"])
    RES["complete"] = True
    dump()
    log("done in %.1f s%s" % (time.time() - T0, "  SMOKE: not usable" if SMOKE else ""))
    print("Q1R1U2U2U1 SMOKE OK" if SMOKE else "Q1R1U2U2U1 OK", flush=True)
    LOGF.write("Q1R1U2U2U1 SMOKE OK\n" if SMOKE else "Q1R1U2U2U1 OK\n")
    LOGF.close()


if __name__ == "__main__":
    main()
