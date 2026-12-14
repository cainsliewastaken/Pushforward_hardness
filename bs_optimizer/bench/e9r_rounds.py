#!/usr/bin/env python
"""e9r_rounds.py -- E9R (contract active/inbox/2026-12-14_E9R.md, md5 137c7da16cf97b1633e34942b2129e7a).  MEASURE-ONLY, CPU,
float64, no replay, no solve: distance of the installed r-round E9 projection P_r a from its limit P_inf a.

make_project (d1_scale.py for P_mu, a1late.py for P_full) alternates two orthogonal projections [truncation: r rounds; installed
r = 6].  P_inf, the projection onto the complement of the span of both constraint sets (von Neumann) [exact], is solved directly
for P_mu: per block and pair (q,k), (v,o) a dense SVD of [mean directions, symmetry tangent directions]; w1, w2 carry mean removal
only.  Stated parameter: singular values <= CUT * sigma_max are cut (smallest kept and largest cut printed).
e_r = |P_r a - P_inf a| / |P_inf a|, r in ROUNDS.
Stand-in (g term of the Muon rows only): g_sub = CE gradient at theta_k on one CPU-drawn batch of 32 sequences (seed 31101);
D1's GPU batch k+1 is not reproduced by a CPU draw.
Exit 0 with "E9R OK"; exit 9 with "E9R INVESTIGATE: ..." when a Verification check of the contract fails.
--smoke: all pinned inputs are loaded and checked, but every saved vector is replaced by a random one and only theta_150 is used:
no number is usable and no contract key is printed.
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
CONTRACT = "active/inbox/2026-12-14_E9R.md 137c7da16cf97b1633e34942b2129e7a"
LABEL = "1 seed (5), CE, two states, single problem (synthetic teacher-sequence bench), preliminary"
PINS = {"a1late.py": "479e1284a7a3a8e0ce45e271c6fba8cc", "d1_scale.py": "ac3bb8cf6418ce6e54a7c594b70a87ba"}
# F20's control vectors (contract, Needed? products; full md5s of the files whose prefixes it names)
CTRL_FILES = {150: {"g_D": ("bso_A1s3_r1/s150/tensors/g_D.pt", "5ce01f4ca0c0d6bfa16daa64a4d3bbcf"),
                    "corner_d": ("bso_A1s3_r1/s150/tensors/corner_d.pt", "fc4ac1ed7985143daaedb3d519df052f")},
              500: {"g_D": ("bso_A1s3_r1/s500/tensors/g_D.pt", "10cef64c6f4ece07df4918452cf74e15"),
                    "corner_d": ("bso_A1s3_r1/s500/tensors/corner_d.pt", "44f522246897cffb58c62fe77fefee3f")}}
STATES = (150, 500)
ROUNDS = (1, 2, 6, 12, 50, 200)
CUT = 1e-10                                                 # contract, Method
FLOOR_FLAG = 1e-6                                           # audit theory.3: below this e_r may have a floor (_sylv's cut); record
F23_VALUE, F23_TOL = 2.68e-3, 0.01                          # contract, Verification
TOL_REF, TOL_MONO, TOL_CTRL, TOL_GNULL = 1e-10, 1e-12, 1e-6, 1e-6
E6_LINE, RATIO_LINE = 0.01, 0.5                             # contract, Stop condition
SEED_GSUB, N_GSUB, SEED_SMOKE = 31101, 32, 7                # contract, Method (SEED_SMOKE: smoke only)

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("--out", required=True)
ap.add_argument("--smoke", action="store_true")
ARGS = ap.parse_args()
if os.environ.get("YLOSS") != "ce" or os.environ.get("YSEED") != "5":
    sys.exit("e9r_rounds.py: YLOSS=ce and YSEED=5 are required")
if os.path.exists(ARGS.out):
    sys.exit("e9r_rounds.py: %s exists (never overwritten)" % ARGS.out)
sys.path.insert(0, BENCH)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402

if ys.DEV != "cpu" or os.environ.get("YDEV", "cpu") != "cpu":
    sys.exit("e9r_rounds.py: CPU only (CUDA_VISIBLE_DEVICES=); device %s, YDEV %s" % (ys.DEV, os.environ.get("YDEV")))
F64 = torch.float64
SD = os.path.join(os.environ["SCRATCH"], "hn_logs")
SMOKE = ARGS.smoke
os.makedirs(ARGS.out)
LOGF = open(os.path.join(ARGS.out, "log.txt"), "w")
RES = {"contract": CONTRACT, "labels": LABEL, "smoke": SMOKE, "complete": False, "stop": [], "inputs": {}, "rows": {},
       "pinf": {}, "settings": {"rounds": list(ROUNDS), "svd_cut": CUT, "g_sub_seed": SEED_GSUB, "g_sub_n": N_GSUB,
                                "torch": torch.__version__, "threads": torch.get_num_threads()}}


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
    key("E9R INVESTIGATE: %s" % why)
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
    """the named top-level functions and assignments of bench/<name>, verbatim by ast, executed in ns (the module is not run)"""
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
        if isinstance(n, ast.FunctionDef) and n.name in funcs:
            keep.append(n)
            seen.append(n.name)
        elif isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and n.targets[0].id in consts:
            keep.append(n)
            seen.append(n.targets[0].id)
    if sorted(seen) != sorted(funcs + consts):
        halt("%s: expected each of %s once, found %s" % (name, funcs + consts, seen))
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    return ns


D1 = extract("d1_scale.py", ["lin_proj", "_sylv", "make_project", "mask", "to64"],
             ["MUON_DIR", "MUON_STATES", "SOAP_FILES", "ARM", "K_RUN"], {"torch": torch, "F64": F64, "ys": ys, "DEV": ys.DEV, "os": os})
A1 = extract("a1late.py", ["lin_proj", "_sylv", "make_project", "to64"], [], {"torch": torch, "F64": F64, "ys": ys})
mask, to64, lin_proj = D1["mask"], D1["to64"], D1["lin_proj"]


def cell(fn, name):
    """a free variable of an installed closure (the projector's own nl_null)"""
    return dict(zip(fn.__code__.co_freevars, (c.cell_contents for c in fn.__closure__)))[name]


def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def norm(a):
    return math.sqrt(sum(float((v * v).sum()) for v in a.values()))


def rel(a, b, n):
    return norm(add(a, b, -1.0)) / n


# ------------------------------------------------------------------------------------------------ the limit, solved directly
def pair_columns(th, b, pair):
    """[mean directions | symmetry tangent directions] of one (block, pair) in the coordinates (vec X, vec Y), row-major.
    (q,k): lin_proj removes the mean over axis 1 of q and of k; tangent (M q, -M^T k).
    (v,o): lin_proj removes the mean over axis 1 of v and over axis 0 of o; tangent (M v, -o M)."""
    X, Y = (th["b%d.%s" % (b, s)] for s in pair)
    d = X.shape[0]
    assert X.shape == (d, d) and Y.shape == (d, d), "square blocks expected"
    n = d * d
    A = torch.zeros(2 * n, 2 * d + n, dtype=F64)
    for i in range(d):                                      # mean directions
        A[i * d:(i + 1) * d, i] = 1.0                       # row i of X
        if pair == "qk":
            A[n + i * d:n + (i + 1) * d, d + i] = 1.0       # row i of Y = k
        else:
            A[n + i:2 * n:d, d + i] = 1.0                   # column i of Y = o
    col = 2 * d
    for i in range(d):                                      # tangent directions, M = e_i e_j^T
        for j in range(d):
            A[i * d:(i + 1) * d, col] = X[j, :]             # row i of M X is row j of X
            if pair == "qk":
                A[n + j * d:n + (j + 1) * d, col] = -Y[i, :]        # row j of -M^T k is -row i of k
            else:
                A[n + j:2 * n:d, col] = -Y[:, i]                    # column j of -o M is -column i of o
            col += 1
    return A


class Limit:
    """P_inf of P_mu at theta, and the installed P_mu of the same theta"""
    def __init__(self, tag, th, keep):
        want = {"b%d.%s" % (b, s) for b in range(ys.NB) for s in ("q", "k", "v", "o", "w1", "w2")}
        assert set(keep) == want, "block mu differs: %s" % sorted(set(keep) ^ want)
        self.th, self.keep = th, set(keep)
        self.P = D1["make_project"](th, scale_term=False, keep=self.keep)
        self.nl_null = cell(self.P, "nl_null")
        self.U, stats = {}, {}
        gen = torch.Generator().manual_seed(1)
        for b in range(ys.NB):
            for pair in ("qk", "vo"):
                A = pair_columns(th, b, pair)
                U, S, _ = torch.linalg.svd(A, full_matrices=False)
                smax = float(S[0])
                kept = S > CUT * smax
                self.U[(b, pair)] = U[:, kept].clone()
                st = {"columns": int(A.shape[1]), "kept": int(kept.sum()), "smallest_kept_over_max": float(S[kept].min()) / smax,
                      "largest_cut_over_max": float(S[~kept].max()) / smax if bool((~kept).any()) else None}
                st.update(self.span_record(th, b, pair, A, gen))
                stats["b%d.%s" % (b, pair)] = st
                log("PINF %s b%d %s: kept %d of %d, smallest kept/max %.3g, largest cut/max %s | record: mean dirs |lin_proj d|/|d| %.2g, "
                    "tangent dirs |nl_null t - t|/|t| %.2g%s" % (
                        tag, b, pair, st["kept"], st["columns"], st["smallest_kept_over_max"],
                        "none" if st["largest_cut_over_max"] is None else "%.3g" % st["largest_cut_over_max"],
                        st["mean_dirs_residual"], st["tangent_dirs_residual"],
                        " | FLOOR FLAG: e_r may have a floor from _sylv's cut" if st["smallest_kept_over_max"] < FLOOR_FLAG else ""))
        RES["pinf"][tag] = stats

    def span_record(self, th, b, pair, A, gen):
        """record only: a random combination of each column group, pushed through the installed operators"""
        d = th["b%d.q" % b].shape[0]
        out = []
        for cols in (A[:, :2 * d], A[:, 2 * d:]):
            v = cols @ torch.randn(cols.shape[1], dtype=F64, generator=gen)
            t = {k: torch.zeros_like(w) for k, w in th.items()}
            for h, s in enumerate(pair):
                t["b%d.%s" % (b, s)] = v[h * d * d:(h + 1) * d * d].reshape(d, d).clone()
            out.append(t)
        mean_t, tan_t = out
        return {"mean_dirs_residual": norm(lin_proj(mean_t)) / norm(mean_t),
                "tangent_dirs_residual": rel(mask(self.nl_null(tan_t), self.keep), tan_t, norm(tan_t))}

    def __call__(self, a):
        x = {k: torch.zeros_like(v) for k, v in a.items()}
        for b in range(ys.NB):
            x["b%d.w1" % b] = a["b%d.w1" % b] - a["b%d.w1" % b].mean(1, keepdim=True)
            x["b%d.w2" % b] = a["b%d.w2" % b] - a["b%d.w2" % b].mean(0, keepdim=True)
            for pair in ("qk", "vo"):
                names = ["b%d.%s" % (b, s) for s in pair]
                v = torch.cat([a[n].reshape(-1) for n in names])
                U = self.U[(b, pair)]
                v = v - U @ (U.T @ v)
                m = a[names[0]].numel()
                x[names[0]] = v[:m].reshape(a[names[0]].shape).clone()
                x[names[1]] = v[m:].reshape(a[names[1]].shape).clone()
        return x


def row(name, lim, a_full, decides):
    """e_r of a = the right-hand side masked to mu, with the reference checks of the contract"""
    a = mask(a_full, lim.keep)
    x = lim(a)
    na, nx = norm(a), norm(x)
    e = {r: rel(lim.P(a, rounds=r), x, nx) for r in ROUNDS}
    res_lin = rel(x, lin_proj(x), na)
    res_nl = norm(mask(lim.nl_null(x), lim.keep)) / na
    rises = [ROUNDS[i + 1] for i in range(len(ROUNDS) - 1) if e[ROUNDS[i + 1]] > e[ROUNDS[i]] + TOL_MONO]
    finite = all(math.isfinite(v) for v in list(e.values()) + [res_lin, res_nl, na, nx])
    ref_ok = finite and res_lin <= TOL_REF and res_nl <= TOL_REF and not rises
    rec = {"decides": decides, "norm_a": na, "norm_Pinf_a": nx, "removed_by_Pinf": rel(a, x, na), "e": {str(r): v for r, v in e.items()},
           "res_lin_proj": res_lin, "res_nl_null": res_nl, "e_rises_at": rises, "ref_ok": ref_ok,
           "record_Pinf_P6_minus_Pinf": rel(lim(lim.P(a, rounds=6)), x, nx)}
    RES["rows"][name] = rec
    log("ROW %s%s | |a| %.4g |a - Pinf a|/|a| %.3g | %s | ref: lin_proj %.2g nl_null %.2g %s | record |Pinf P6 a - Pinf a| %.2g" % (
        name, " (decides)" if decides else "", na, rec["removed_by_Pinf"], " ".join("e%d %.6g" % (r, e[r]) for r in ROUNDS),
        res_lin, res_nl, "OK" if ref_ok else "FAIL", rec["record_Pinf_P6_minus_Pinf"]))
    dump()
    return rec


# ------------------------------------------------------------------------------------------------ inputs
def soap_inputs(k):
    f = D1["SOAP_FILES"][k]
    th = to64(load_pinned(*f["theta"]))
    m = to64(load_pinned(*f["m"]))
    m = {n: m[n] for n in th}
    ctrl = {}
    for nm, pin in CTRL_FILES[k].items():
        v = to64(load_pinned(*pin))
        ctrl[nm] = {n: v[n] for n in th}
    return th, m, ctrl


def muon_inputs(k):
    st = load_pinned(os.path.join(D1["MUON_DIR"], "state_%05d.pt" % k), D1["MUON_STATES"][k])
    assert st["k"] == k and st["arm"] == D1["ARM"] and st["K"] == D1["K_RUN"] and st["loss"] == "ce" and st["seed"] == 5, "state metadata"
    th = to64(st["params"])
    mk, _ = bso.muon_split(th)
    buf = {n: torch.zeros_like(v) for n, v in th.items()}
    for n in mk:
        buf[n] = st["momentum_buffer"][n].to(F64)
    return th, mk, buf


def g_sub_at(th, x, y):
    q = {n: v.detach().clone().requires_grad_(True) for n, v in th.items()}
    g = torch.autograd.grad(ys.loss_fn(ys.fwd(q, x), y), list(q.values()))
    return dict(zip(q.keys(), (v.detach() for v in g)))


def randomised(t, gen):
    return {n: torch.randn(v.shape, dtype=F64, generator=gen) * (float(v.norm()) / math.sqrt(v.numel())) for n, v in t.items()}


def provenance():
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = {n: md5(m.__file__) for n, m in (("e9r_rounds", sys.modules[__name__]), ("yardstick_seq", ys), ("bso", bso))}
    return {"commit": head or "unknown", "md5": mods}


# ------------------------------------------------------------------------------------------------ main
def main():
    RES["provenance"] = provenance()
    log("E9R %s | %s | commit %s%s" % (CONTRACT, LABEL, RES["provenance"]["commit"], "  [SMOKE: not usable]" if SMOKE else ""))
    states = (150,) if SMOKE else STATES
    gen_s = torch.Generator().manual_seed(SEED_SMOKE)
    soap = {k: soap_inputs(k) for k in STATES}
    muon = {k: muon_inputs(k) for k in STATES}
    if SMOKE:                                               # no saved vector enters any printed number
        soap = {k: (th, randomised(m, gen_s), {n: randomised(v, gen_s) for n, v in c.items()}) for k, (th, m, c) in soap.items()}
        muon = {k: (th, mk, {n: (v if n not in mk else randomised({n: v}, gen_s)[n]) for n, v in b.items()})
                for k, (th, mk, b) in muon.items()}
    mk_all, _ = bso.muon_split(soap[150][0])

    # Verification 1: F23's second-application value (P_full, a1late), before any number is read
    th, m, _ = soap[150]
    P_full = A1["make_project"](th)
    pm = P_full(m)
    f23 = rel(P_full(pm), pm, norm(pm))
    RES["f23"] = {"value": f23, "want": F23_VALUE, "rel_tol": F23_TOL}
    log("F23 reproduction: |P6 P6 m - P6 m|/|P6 m| = %.6g (want %.3g within %g%%)" % (f23, F23_VALUE, 100 * F23_TOL))
    if not SMOKE and not abs(f23 / F23_VALUE - 1.0) <= F23_TOL:
        halt("F23 second-application value not reproduced; no number is read")

    g = torch.Generator().manual_seed(SEED_GSUB)
    x, y = ys.draw(N_GSUB, g)
    decision, ctrl, gnull = [], [], {}
    for k in states:
        th, m, c = soap[k]
        lim = Limit("SOAP theta_%d" % k, th, mk_all)
        name = "SOAP_m_%d" % k
        row(name, lim, m, True)
        decision.append(name)
        for nm, v in c.items():
            if SMOKE:                                       # a random control in the range of P_inf, so the end-state path runs
                v = lim(mask(v, lim.keep))
            name = "ctrl_%s_%d" % (nm, k)
            row(name, lim, v, False)
            ctrl.append(name)
        th, mk, buf = muon[k]
        lim = Limit("Muon theta_%d" % k, th, mk)
        gs = g_sub_at(th, x, y)
        gm = mask(gs, lim.keep)
        gnull[k] = rel(gm, lim(gm), norm(gm))
        log("GNULL Muon theta_%d: |g_sub - Pinf g_sub|/|g_sub| = %.3g (limit %g)" % (k, gnull[k], TOL_GNULL))
        name = "Muon_a_%d" % k
        row(name, lim, {n: 0.9025 * buf[n] + 0.0975 * gs[n] for n in th}, True)
        decision.append(name)
        row("Muon_bufonly_%d" % k, lim, {n: 0.9025 * buf[n] for n in th}, False)
    RES["g_null"] = {str(k): v for k, v in gnull.items()}
    RES["seconds"] = time.time() - T0

    # Verification 2: reference checks, per row
    bad = [n for n, r in RES["rows"].items() if not r["ref_ok"]]
    if bad:
        halt("reference check failed on %s; no end state" % " ".join(bad))
    rows = RES["rows"]
    ctrl_max = max(rows[n]["e"]["1"] for n in ctrl)
    gnull_ok = all(v <= TOL_GNULL for v in gnull.values())
    r150 = rows["SOAP_m_150"]["e"]
    ratio150 = r150["12"] / r150["6"] if r150["6"] > 0 else float("nan")
    RES["summary"] = {"E9R_M150_E6": r150["6"], "E9R_M150_RATIO": ratio150, "E9R_CTRL_E1_MAX": ctrl_max}
    key("E9R_M150_E6 = %.6g" % r150["6"])
    key("E9R_M150_RATIO = %.6g" % ratio150)
    key("E9R_CTRL_E1_MAX = %.6g" % ctrl_max)
    if not gnull_ok:
        halt("g_sub not orthogonal to the nulls (%s); no Muon row is read; no end state" % RES["g_null"])
    top = max(decision, key=lambda n: rows[n]["e"]["6"])
    emax = rows[top]["e"]["6"]
    RES["summary"].update({"E9R_MU_E6_MAX": emax, "argmax_row": top})
    key("E9R_MU_E6_MAX = %.6g" % emax)
    if not ctrl_max <= TOL_CTRL:
        halt("control rows g_D / corner_d: e_1 above %g; no end state" % TOL_CTRL)
    if emax <= E6_LINE:
        end = "(a) max e_6 <= 0.01: D1 keeps 6 rounds"
    else:
        ratio = rows[top]["e"]["12"] / emax
        end = "(b) max e_6 > 0.01 (row %s): D1 is revised before d1_ehat" % top
        if ratio > RATIO_LINE:
            end += "; e_12/e_6 = %.3g > 0.5 at that row: raising the count is not the remedy, the revision asks for a direct projection" % ratio
    RES["end_state"] = "not read (smoke)" if SMOKE else end
    RES["complete"] = True
    dump()
    key("E9R END STATE: %s" % RES["end_state"])
    log("done in %.1f s%s" % (time.time() - T0, "  SMOKE: not usable" if SMOKE else ""))
    key("E9R OK")


if __name__ == "__main__":
    main()
