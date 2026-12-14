#!/usr/bin/env python
"""e9ru1_mem.py -- E9R.u1 (contract theory/inbox/E9R.u1.md, md5 7b1521196bc33240d55b27c57a2fd072).  MEASURE-ONLY.
Why does SOAP's memory carry a larger null-space share than Muon's?  Two replays of calls 1..501 on the tiny bench (published
SOAP, published Muon; GPU) save theta_{t-1} and g_t of the Muon block group mu; the analysis (CPU float64) splits
s = |N_{theta_k} p| / |a| into five factors at k = 150 and 500.

Notation (contract, "The identity") [exact, any linear memory]: a = sum_{t<=k+1} c_t g_t, p = a - c_{k+1} g_{k+1},
N_theta = I - P_inf(theta) (E9R's direct solve, e9r_rounds.py Limit, taken by ast), n_t = N_{theta_k} g_t, T = sum_{t<=k} c_t |g_t|,
d_t = |theta_k - theta_{t-1}| / |theta_k| (q, k, v, o), Dbar = sum c|g| d / T, Gamma = (sum c|n| / T) / Dbar,
C_n = |sum c n| / sum c|n|, C_g = |p| / T, lambda = |p| / |a|;  s = Dbar * Gamma * C_n / C_g * lambda.
  SOAP: c_t = 0.1 * 0.9^(k+1-t) for 2 <= t <= k+1 (soap.py skips the first step), c_1 = 0.
  Muon: c_t = 0.9025 * 0.05 * 0.95^(k-t) for t <= k, c_{k+1} = 0.0975.

End: "E9RU1 OK" (exit 0), or "E9RU1 INVESTIGATE: <why>" (exit 9, no end state).  Real mode needs YDEV=cuda.
--smoke (CPU allowed): states (50, 60), no saved state or DF66 value is compared (the replay's own optimizer state stands in for the
saved m and buffer in Verification 2); every key carries the prefix SMOKE_; no number is usable.
"""
import argparse
import ast
import hashlib
import json
import math
import os
import subprocess
import sys
import time

T0 = time.time()
HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.environ.get("YBENCH", HERE)                      # staged copy: the bench modules (in the repo HERE is bench)
CONTRACT = "theory/inbox/E9R.u1.md 7b1521196bc33240d55b27c57a2fd072"
LABEL = "1 seed (5), CE, two states, single problem (synthetic teacher-sequence bench), preliminary"
PINS = {"e9r_rounds.py": "36cef7cb9dc64849226f6f9b4e9ee940", "d1_scale.py": "ac3bb8cf6418ce6e54a7c594b70a87ba"}
SOAP_DIR_REL = "swin_long24/code/optimizer/bench/third_party/soap"
SOAP_MD5 = "d90c23e2042f506e7f6919e286a5982f"
MUON_STATE0_MD5 = "e39cac94d13b22f4faaa24ce9c048b90"        # D1's run at k = 0 (not in d1_scale.MUON_STATES)
LR, KSCH = 0.025, 600                                       # SOAP arm: a1late.py's YLR, YK defaults (F20)
SOAP_B1, SOAP_B2, SOAP_PF = 0.9, 0.95, 10
MUON_B = 0.95                                               # muon.py muon_update beta (L35-36)
STATES_REAL, STATES_SMOKE = (150, 500), (50, 60)
CHECK_OFF = (1, -9, -49)                                    # Verification 4: t = k+1, k-9, k-49
ARMS = ("SOAP", "Muon")
FACTORS = ("Dbar", "Gamma", "C_n", "1/C_g", "lambda")
DF66_SOAP_S = {150: 0.102, 500: 0.0315}                     # Verification 3
DF66_MUON_BUF = {150: 0.0932, 500: 0.0235}
REPRO_MAX, TOL_C, TOL_DF66, TOL_NULL, TOL_PROD, TOL_SPLIT = 1e-5, 1e-3, 0.01, 1e-8, 1e-10, 0.01
GAP_LINE, CARRY_LINE = 0.1, 0.5                             # contract, Stop condition (chosen criteria)

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("--out", required=True)
ap.add_argument("--smoke", action="store_true")
ARGS = ap.parse_args()
SMOKE = ARGS.smoke
if os.environ.get("YLOSS") != "ce" or os.environ.get("YSEED") != "5":
    sys.exit("e9ru1_mem.py: YLOSS=ce and YSEED=5 are required")
if os.path.exists(ARGS.out):
    sys.exit("e9ru1_mem.py: %s exists (never overwritten)" % ARGS.out)
sys.path.insert(0, BENCH)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402

if os.environ.get("YDEV") != ys.DEV:
    sys.exit("e9ru1_mem.py: YDEV=%s but the device picked is %s" % (os.environ.get("YDEV"), ys.DEV))
if not SMOKE and ys.DEV != "cuda":
    sys.exit("e9ru1_mem.py: the run replays on the GPU (YDEV=cuda); CPU only with --smoke")
torch.set_num_threads(min(4, torch.get_num_threads()))      # shared login node
F64 = torch.float64
DEV = ys.DEV
SD = os.path.join(os.environ["SCRATCH"], "hn_logs")
STATES = STATES_SMOKE if SMOKE else STATES_REAL
NCALL = max(STATES) + 1
os.makedirs(ARGS.out)
LOGF = open(os.path.join(ARGS.out, "log.txt"), "w")
RES = {"contract": CONTRACT, "labels": LABEL, "smoke": SMOKE, "complete": False, "stop": [], "inputs": {}, "pinf": {},
       "checks": {}, "rows": {}, "end_state": None,
       "settings": {"states": list(STATES), "calls": NCALL, "lr_soap": LR, "K": KSCH, "torch": torch.__version__,
                    "threads": torch.get_num_threads(), "device": DEV}}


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
    with open(os.path.join(ARGS.out, "results.json.tmp"), "w") as fh:
        json.dump(RES, fh, indent=1, default=str)
    os.replace(os.path.join(ARGS.out, "results.json.tmp"), os.path.join(ARGS.out, "results.json"))


def halt(why):
    RES["stop"].append(why)
    dump()
    key("E9RU1 INVESTIGATE: %s" % why)
    sys.exit(9)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def load_pinned(rel, want):
    p = os.path.join(SD, rel)
    got = md5(p)
    if got != want:
        halt("input md5 %s: %s != pinned %s" % (rel, got, want))
    RES["inputs"][rel] = got
    return torch.load(p, map_location="cpu")


def extract(name, funcs, consts, ns):
    """the named top-level functions, classes and assignments of bench/<name>, verbatim by ast, executed in ns (module not run)"""
    path = os.path.join(BENCH, name)
    got = md5(path)
    if got != PINS[name]:
        halt("%s md5 %s != %s" % (name, got, PINS[name]))
    RES["inputs"]["bench/" + name] = got
    log("%s md5 %s: taken verbatim: %s" % (name, got, " ".join(funcs + consts)))
    with open(path) as f:
        body = ast.parse(f.read()).body
    keep, seen = [], []
    for n in body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in funcs:
            keep.append(n)
            seen.append(n.name)
        elif isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and n.targets[0].id in consts:
            keep.append(n)
            seen.append(n.targets[0].id)
    if sorted(seen) != sorted(funcs + consts):
        halt("%s: expected each of %s once, found %s" % (name, funcs + consts, seen))
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    return ns


# the analysis is on the CPU: DEV = "cpu" in the extracted namespaces (to64 moves to DEV)
D1 = extract("d1_scale.py", ["lin_proj", "_sylv", "make_project", "mask", "to64"],
             ["POOL_MD5", "MUON_DIR", "MUON_STATES", "SOAP_FILES", "ARM", "K_RUN"],
             {"torch": torch, "F64": F64, "ys": ys, "DEV": "cpu", "os": os})
E9 = extract("e9r_rounds.py", ["cell", "add", "norm", "rel", "pair_columns", "Limit"], ["CUT", "FLOOR_FLAG"],
             {"torch": torch, "math": math, "F64": F64, "ys": ys, "D1": D1, "mask": D1["mask"], "lin_proj": D1["lin_proj"],
              "log": log, "RES": RES, "__name__": "e9r_extract"})
Limit = E9["Limit"]


# ------------------------------------------------------------------------------------------------ vectors over mu
def flat(t, names):
    return torch.cat([t[n].detach().reshape(-1) for n in names])


def unflat(v, names, shapes):
    out, i = {}, 0
    for n, s in zip(names, shapes):
        m = math.prod(s)
        out[n] = v[i:i + m].reshape(s).clone()
        i += m
    assert i == v.numel(), "flat vector does not match the block"
    return out


def nrm(v):
    return float(torch.linalg.vector_norm(v))


def weights(arm, k):
    """c_t, t = 1..k+1 (index t-1), contract "The identity" """
    t = torch.arange(1, k + 2, dtype=F64)
    if arm == "SOAP":
        c = (1 - SOAP_B1) * SOAP_B1 ** (k + 1 - t)
        c[0] = 0.0
    else:
        beta = MUON_B
        c = beta * beta * (1 - beta) * beta ** (k - t)
        c[k] = (1 - beta) * (1 + beta)
    return c


# ------------------------------------------------------------------------------------------------ replays
def full_cpu(p):
    return {n: v.detach().cpu().clone() for n, v in p.items()}


class Recorder:
    """theta_{t-1}, g_t of mu and the batch of every call; full theta_{t-1} at the Verification 4 calls"""
    def __init__(self, mk):
        self.mk = mk
        self.keep_full = {k + off for k in STATES for off in CHECK_OFF}
        self.theta, self.g, self.x, self.y, self.full, self.live = [], [], [], [], {}, {}

    def pre(self, t, p, x, y):
        """before opt.step() (muon_update changes p.grad in place)"""
        self.theta.append(flat(p, self.mk).cpu().clone())
        self.g.append(flat({n: p[n].grad for n in self.mk}, self.mk).cpu().clone())
        self.x.append(x.cpu().to(torch.int16))
        self.y.append(y.cpu().to(torch.int16))
        if t in self.keep_full:
            self.full[t] = full_cpu(p)

    def done(self, path, names, shapes):
        d = {"names": names, "shapes": shapes, "calls": len(self.g), "theta_mu": torch.stack(self.theta), "g_mu": torch.stack(self.g),
             "x": torch.stack(self.x), "y": torch.stack(self.y), "theta_full_before_call": self.full, "live_memory": self.live}
        torch.save(d, path)
        log("saved %s md5 %s (row t-1: theta_{t-1}, g_t, batch of call t)" % (path, md5(path)))
        return d


def batch(pool, t):
    return pool[0][(t - 1) * ys.B:t * ys.B], pool[1][(t - 1) * ys.B:t * ys.B]


def replay_soap(pool, SOAP, mk):
    """a1late.py replay()'s loop: published soap.py, rate LR*(1-(t-1)/KSCH), betas (0.9, 0.95), precondition_frequency 10,
    TF32 as at process start (not changed here)"""
    p = {n: v.clone().requires_grad_(True) for n, v in ys.init(ys.SEED).items()}
    opt = SOAP(list(p.values()), lr=LR, betas=(SOAP_B1, SOAP_B2), weight_decay=0.0, precondition_frequency=SOAP_PF)
    log("SOAP replay: TF32 FLAGS %s" % bso.tf32_flags())
    rec = Recorder(mk)
    for t in range(1, NCALL + 1):
        x, y = batch(pool, t)
        for gr in opt.param_groups:
            gr["lr"] = LR * (1 - (t - 1) / KSCH)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        rec.pre(t, p, x, y)
        k = t - 1
        if k in STATES:                                     # record: m used by call k+1, raw, as soap.py builds it (a1s3 L144)
            live = {}
            with torch.no_grad():
                for n in mk:
                    st = opt.state[p[n]]
                    gp = opt.project(p[n].grad, st)
                    ea = st["exp_avg"] * SOAP_B1 + gp * (1 - SOAP_B1)
                    live[n] = opt.project_back(ea, st)
            rec.live[k] = flat(live, mk).cpu().clone()
        opt.step()
    return rec


def replay_muon(pool, mk_all):
    """d1_scale.py replay()'s loop from state_00000 (bso.muon_build / muon_set_lr, ARM, K = 600), TF32 on (the setting that
    wrote D1's states)"""
    arm, K = D1["ARM"], D1["K_RUN"]
    st = load_pinned(os.path.join(D1["MUON_DIR"], "state_00000.pt"), MUON_STATE0_MD5)
    assert st["k"] == 0 and st["arm"] == arm and st["K"] == K and st["loss"] == "ce" and st["seed"] == 5, "state metadata"
    assert not st["momentum_buffer"] and not st["exp_avg"] and not st["exp_avg_sq"], "state_00000 holds an optimizer state"
    mu = bso.import_muon()
    p = {n: v.to(DEV).clone().requires_grad_(True) for n, v in st["params"].items()}
    opt, mk, ak = bso.muon_build(p, arm, mu)
    assert sorted(mk) == sorted(mk_all), "block mu differs"
    rec = Recorder(mk_all)
    with bso.tf32_set(True):
        log("Muon replay: TF32 FLAGS %s" % bso.tf32_flags())
        for t in range(1, NCALL + 1):
            x, y = batch(pool, t)
            bso.muon_set_lr(opt, arm, t, K)
            opt.zero_grad()
            ys.loss_fn(ys.fwd(p, x), y).backward()
            rec.pre(t, p, x, y)
            k = t - 1
            if k in STATES:                                 # record: 0.9025 * momentum_buffer before call k+1
                rec.live[k] = MUON_B * MUON_B * flat({n: opt.state[p[n]]["momentum_buffer"] for n in mk_all}, mk_all).cpu().clone()
            opt.step()
    return rec


# ------------------------------------------------------------------------------------------------ saved references
def saved_states():
    """the pinned saved states at STATES_REAL: theta (all tensors), SOAP's m, Muon's 0.9025 * buffer (mu)"""
    out = {}
    for k in STATES_REAL:
        f = D1["SOAP_FILES"][k]
        th = load_pinned(*f["theta"])
        m = load_pinned(*f["m"])
        st = load_pinned(os.path.join(D1["MUON_DIR"], "state_%05d.pt" % k), D1["MUON_STATES"][k])
        assert st["k"] == k and st["arm"] == D1["ARM"] and st["K"] == D1["K_RUN"] and st["loss"] == "ce" and st["seed"] == 5, "state metadata"
        out[k] = {"SOAP_theta": th, "SOAP_m": m, "Muon_theta": st["params"], "Muon_buf": st["momentum_buffer"]}
    return out


def grad64(theta, x, y):
    """float64 CPU batch gradient at theta (all tensors)"""
    mask_dev = ys.MASK
    ys.MASK = mask_dev.cpu()
    try:
        q = {n: v.cpu().to(F64).requires_grad_(True) for n, v in theta.items()}
        g = torch.autograd.grad(ys.loss_fn(ys.fwd(q, x.long()), y.long()), list(q.values()))
    finally:
        ys.MASK = mask_dev
    return dict(zip(q.keys(), (v.detach() for v in g)))


def null_part(lim, names, shapes, v):
    """N_theta v = v - P_inf(theta) v, flat float64"""
    return v - flat(lim(unflat(v, names, shapes)), names)


# ------------------------------------------------------------------------------------------------ analysis
def analyse(arm, k, d, names, shapes, buf_name="p"):
    """one (arm, state): the five factors, s, and the Verification 4 and 5 numbers"""
    theta_k = d["theta_full_before_call"][k + 1]
    lim = Limit("%s theta_%d" % (arm, k), D1["to64"](theta_k), names)
    G = d["g_mu"][:k + 1].to(F64)
    TH = d["theta_mu"][:k + 1].to(F64)
    assert torch.equal(TH[k], flat(theta_k, names).to(F64)), "row k of theta_mu is not theta_k"
    c = weights(arm, k)
    a = c @ G
    p = c[:k] @ G[:k]
    Na, Np = null_part(lim, names, shapes, a), null_part(lim, names, shapes, p)
    n = torch.stack([null_part(lim, names, shapes, G[i]) for i in range(k)])
    cp = c[:k]
    gn = torch.linalg.vector_norm(G[:k], dim=1)
    nn = torch.linalg.vector_norm(n, dim=1)
    qkvo = torch.cat([torch.full((math.prod(s),), nm.split(".")[-1] in ("q", "k", "v", "o"), dtype=torch.bool)
                      for nm, s in zip(names, shapes)])
    dt = torch.linalg.vector_norm(TH[k, qkvo] - TH[:k][:, qkvo], dim=1) / torch.linalg.vector_norm(TH[k, qkvo])
    T = float((cp * gn).sum())
    Dbar = float((cp * gn * dt).sum()) / T
    Gam = float((cp * nn).sum()) / T / Dbar
    Cn = nrm(cp @ n) / float((cp * nn).sum())
    Cg = nrm(p) / T
    lam = nrm(p) / nrm(a)
    s = nrm(Np) / nrm(a)
    prod = Dbar * Gam * Cn / Cg * lam
    s_na = nrm(Na) / nrm(a)
    rec = {"s": s, "s_Na": s_na, "Np_over_p": nrm(Np) / nrm(p), "product": prod, "norm_a": nrm(a), "norm_p": nrm(p), "T": T,
           "factors": dict(zip(FACTORS, (Dbar, Gam, Cn, 1.0 / Cg, lam))),
           "s_qkvo": nrm(Np[qkvo]) / nrm(a[qkvo]), "rel_product_vs_s": abs(prod - s) / s, "rel_Na_vs_Np": abs(s_na - s) / s,
           "age": [int(k - i) for i in range(k)],           # age k+1-t of row i = t-1
           "d_t": dt.tolist(), "n_over_g": (nn / gn).tolist()}
    v4 = {}
    for off in CHECK_OFF:
        t = k + off
        th = d["theta_full_before_call"][t]
        lt = lim if off == 1 else Limit("%s theta_%d" % (arm, t - 1), D1["to64"](th), names)
        g64 = flat(grad64(th, d["x"][t - 1], d["y"][t - 1]), names)
        g32 = d["g_mu"][t - 1].to(F64)
        v4[str(t)] = {"float64": nrm(null_part(lt, names, shapes, g64)) / nrm(g64),
                      "replay_float32": nrm(null_part(lt, names, shapes, g32)) / nrm(g32)}
        log("V4 %s k=%d t=%d: |N g|/|g| float64 %.3g (limit %g), the replay's own gradient %.3g (record)" %
            (arm, k, t, v4[str(t)]["float64"], TOL_NULL, v4[str(t)]["replay_float32"]))
    rec["null_of_gradient"] = v4
    log("ROW %s k=%d | s %.6g (|Na|/|a| %.6g, |Np|/|p| %.6g, qkvo %.6g) | %s | product-s %.2g" % (
        arm, k, s, s_na, rec["Np_over_p"], rec["s_qkvo"],
        " ".join("%s %.6g" % (f, rec["factors"][f]) for f in FACTORS), rec["rel_product_vs_s"]))
    RES["rows"]["%s_%d" % (arm, k)] = rec
    dump()
    return rec, a, p


def provenance():
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = {n: md5(f) for n, f in (("e9ru1_mem", os.path.realpath(__file__)), ("yardstick_seq", ys.__file__), ("bso", bso.__file__))}
    return {"commit": head or "unknown", "md5": mods}


def end_state(gap, delta):
    """contract, Stop condition: exactly one end state, tested in order"""
    cls = {k: "present" if gap[k] >= GAP_LINE else "reversed" if gap[k] <= -GAP_LINE else "none" for k in STATES}
    carry = {k: [f for f in FACTORS if gap[k] != 0.0 and delta[k][f] / gap[k] > CARRY_LINE] for k in STATES}
    C = [f for f in FACTORS if all(f in carry[k] for k in STATES)]
    k1, k2 = STATES
    names = " ".join(C) if C else "none"
    if cls[k1] == "none" and cls[k2] == "none":
        end = "(d) no gap"
    elif cls[k1] != cls[k2]:
        end = "(e) gap differs between states: theta_%d %s, theta_%d %s" % (k1, cls[k1], k2, cls[k2])
    elif cls[k1] == "reversed":
        end = "(f) gap reversed at both states; C: %s" % names
    elif len(C) == 1:
        end = "(a) one factor: %s" % C[0]
    elif C:
        end = "(b) several factors: %s" % names
    else:
        end = "(c) no factor at both states"
    return end, cls, carry, C


# ------------------------------------------------------------------------------------------------ main
def main():
    RES["provenance"] = provenance()
    log("E9R.u1 %s | %s | commit %s%s" % (CONTRACT, LABEL, RES["provenance"]["commit"], "  [SMOKE: not usable]" if SMOKE else ""))
    path = os.path.join(os.environ["SCRATCH"], SOAP_DIR_REL, "soap.py")
    if md5(path) != SOAP_MD5:
        halt("soap.py md5 != %s (not the published file)" % SOAP_MD5)
    RES["inputs"][SOAP_DIR_REL + "/soap.py"] = SOAP_MD5
    sys.path.insert(0, os.path.dirname(os.path.realpath(path)))
    from soap import SOAP

    saved = saved_states()                                   # md5 checks before any compute (also in smoke)
    if SMOKE:
        pool = bso.make_pool(NCALL)
    else:
        pool, info = bso.make_pool_at(600, True, D1["POOL_MD5"])
        RES["pool"] = info

    init = ys.init(ys.SEED)
    mk, _ = bso.muon_split(init)
    shapes = [tuple(init[n].shape) for n in mk]
    data = {}
    for arm in ARMS:
        rec = replay_soap(pool, SOAP, mk) if arm == "SOAP" else replay_muon(pool, mk)
        data[arm] = rec.done(os.path.join(ARGS.out, "replay_%s.pt" % arm.lower()), mk, shapes)
        log("%s replay done: %d calls" % (arm, data[arm]["calls"]))

    # Verification 1: the replays' theta_150, theta_500 against the saved states; no number is read if it fails
    if not SMOKE:
        v1 = {}
        for arm in ARMS:
            for k in STATES:
                sv = saved[k]["%s_theta" % arm]
                th = data[arm]["theta_full_before_call"][k + 1]
                v1["%s_%d" % (arm, k)] = math.sqrt(sum(float((th[n].double() - sv[n].double()).pow(2).sum()) for n in th)
                                                   / sum(float(sv[n].double().pow(2).sum()) for n in th))
        RES["checks"]["v1_theta_rel"] = v1
        log("V1 replay vs saved theta (relative L2, all tensors): %s" % " ".join("%s %.3g" % kv for kv in sorted(v1.items())))
        worst = max(v1.values())
        key("E9RU1_REPRO_MAX = %.6g" % worst)
        if not (all(math.isfinite(v) for v in v1.values()) and worst <= REPRO_MAX):
            halt("replay does not reproduce the saved states (max relative %.3g > %g); no number is read" % (worst, REPRO_MAX))

    fails, rows = [], {}
    for k in STATES:
        for arm in ARMS:
            rec, a, p = analyse(arm, k, data[arm], mk, shapes)
            rows[(arm, k)] = rec
            tag = "%s k=%d" % (arm, k)
            # Verification 2: the weights c_t against the optimizer's own memory
            have = a if arm == "SOAP" else p
            if SMOKE:
                want = data[arm]["live_memory"][k].to(F64)
            elif arm == "SOAP":
                want = flat({n: saved[k]["SOAP_m"][n] for n in mk}, mk).to(F64)
            else:
                want = MUON_B * MUON_B * flat({n: saved[k]["Muon_buf"][n] for n in mk}, mk).to(F64)
            v2 = nrm(have - want) / nrm(want)
            rec["v2_memory_rel"] = v2
            log("V2 %s: |sum c g - saved memory|/|saved| = %.3g (limit %g)" % (tag, v2, TOL_C))
            if not v2 <= TOL_C:
                fails.append("V2 %s %.3g" % (tag, v2))
            # Verification 3: DF66's numbers
            if not SMOKE:
                got, want3 = (rec["s"], DF66_SOAP_S[k]) if arm == "SOAP" else (rec["Np_over_p"], DF66_MUON_BUF[k])
                rec["v3"] = {"got": got, "DF66": want3}
                log("V3 %s: %.6g against DF66 %g (within %g%%)" % (tag, got, want3, 100 * TOL_DF66))
                if not abs(got / want3 - 1.0) <= TOL_DF66:
                    fails.append("V3 %s %.6g != %g" % (tag, got, want3))
            # Verification 4 and 5
            for t, v in rec["null_of_gradient"].items():
                if not v["float64"] <= TOL_NULL:
                    fails.append("V4 %s t=%s %.3g" % (tag, t, v["float64"]))
            if not rec["rel_product_vs_s"] <= TOL_PROD:
                fails.append("V5 product %s %.3g" % (tag, rec["rel_product_vs_s"]))
            if not rec["rel_Na_vs_Np"] <= TOL_SPLIT:
                fails.append("V5 |Na| vs |Np| %s %.3g" % (tag, rec["rel_Na_vs_Np"]))
            if not all(math.isfinite(v) and v > 0 for v in [rec["s"]] + list(rec["factors"].values())):
                fails.append("non-finite or non-positive factor %s" % tag)
    dump()
    if fails:
        halt("verification failed (%s); no end state" % "; ".join(fails))

    gap, delta = {}, {}
    for k in STATES:
        S, M = rows[("SOAP", k)], rows[("Muon", k)]
        gap[k] = math.log(S["s"] / M["s"])
        delta[k] = {f: math.log(S["factors"][f]) - math.log(M["factors"][f]) for f in FACTORS}
        if not abs(sum(delta[k].values()) - gap[k]) <= 1e-9:
            halt("the five log differences do not sum to the gap at theta_%d" % k)
    end, cls, carry, C = end_state(gap, delta)
    RES["summary"] = {"gap": gap, "delta": delta, "class": cls, "carriers": carry, "C": C}
    for k in STATES:
        key("E9RU1 theta_%d: gap ln(s_SOAP/s_Muon) = %.6g (%s); s SOAP %.6g Muon %.6g" % (
            k, gap[k], cls[k], rows[("SOAP", k)]["s"], rows[("Muon", k)]["s"]))
        key("E9RU1 theta_%d: log differences SOAP - Muon: %s" % (k, "; ".join("%s %.6g" % (f, delta[k][f]) for f in FACTORS)))
        key("E9RU1 theta_%d: factors that carry: %s" % (k, " ".join(carry[k]) if carry[k] else "none"))
    for k in STATES:
        key("E9RU1_LAMBDA_MU_%d = %.6g" % (k, rows[("Muon", k)]["factors"]["lambda"]))
        key("E9RU1_DLND_%d = %.6g" % (k, delta[k]["Dbar"]))
    RES["end_state"] = "not read (smoke)" if SMOKE else end
    RES["seconds"] = time.time() - T0
    RES["complete"] = True
    dump()
    key("E9RU1 END STATE: %s" % RES["end_state"])
    log("done in %.1f s%s" % (time.time() - T0, "  SMOKE: not usable" if SMOKE else ""))
    key("E9RU1 OK")


if __name__ == "__main__":
    main()
