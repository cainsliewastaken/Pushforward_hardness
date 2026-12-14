#!/usr/bin/env python
"""q1r1u3_mem.py -- q1.r1.u3 (contract bs_optimizer/theory/inbox/q1.r1.u3.md, md5 ce7be0a26cc03fb9592cb0520c8a6ce1).  MEASURE-ONLY.

Why is the share of SOAP's m outside range(G_D) larger in the failing MSE run (rate 0.03) than in the fine run (0.025)?
Two replays of calls 1..97 (published soap.py; q1r1_parts.py replay()'s loop and F1c gate) keep g_t and theta_{t-1}; the
analysis (CPU float64) splits s_p = |N_theta p| / |m| into five factors at the read calls.

At read call k: theta = theta_{k-1}; c_t = 0.1 * 0.9^(k-t), 2 <= t <= k (soap.py takes no gradient from call 1); m = sum c_t g_t,
p = m - 0.1 g_k; N_theta = I - P_inf(theta); n_t = N_theta g_t, t < k; T = sum_{t<k} c_t |g_t|; d_t = |theta - theta_{t-1}| / |theta|.
  Dbar = sum c|g|d / T, Gamma = (sum c|n| / T) / Dbar, C_n = |sum c n| / sum c|n|, C_g = |p| / T, lambda = |p| / |m|,
  s_p = Dbar * Gamma * (C_n / C_g) * lambda                                                [exact identity of the definitions]
delta_f = ln f(rate 0.03) - ln f(rate 0.025); a factor carries if delta_f > max(Delta_p, Delta_S) / 2 (contract's chosen line).

P_inf (contract, Method) [exact; no round count]: (i) lin_proj (mean directions); (ii) minus the q/k and v/o tangent part, by the
Sylvester solve of make_project's nl_null built at theta~ = lin_proj(theta), its LayerNorm term taken out again; (iii) minus the
rank-one LayerNorm direction z_perp = (i)-(ii) of theta_S.  lin_proj, _sylv, make_project, soap_parts, to64 are taken verbatim by
ast from q1r1_parts.py (md5 pinned; the module itself is not run).

Usage (in bs_optimizer/bench):  env YLOSS=mse YSEED=6 YDEV=cpu|cuda ... python -u q1r1u3_mem.py [--smoke] --out DIR
--smoke: CPU allowed; calls 1..22, read calls 12 15 17 20 22, end state from 12, 17, 22; no F1c or DF68 comparison, no end state
reported, every key line carries the prefix SMOKE_; no number is usable.
End: "Q1R1U3 OK" (exit 0; smoke "Q1R1U3 SMOKE OK") or "Q1R1U3 INVESTIGATE: <why>" (exit 9, no end state).
Env: YLOSS=mse, YSEED=6, YDEV (required); YBENCH (bench modules; default this file's directory).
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
CONTRACT = "theory/inbox/q1.r1.u3.md ce7be0a26cc03fb9592cb0520c8a6ce1"
LABEL = ("1 seed (6), MSE, published SOAP rates 0.025 (fine) and 0.03 (failing), calls up to 97, single problem (synthetic "
         "teacher-sequence bench), preliminary; per state only")
PARTS_MD5 = "08d00e330905c9ba1e2d3db11f290a84"                    # bench/q1r1_parts.py
SOAP_MD5 = "d90c23e2042f506e7f6919e286a5982f"
REF_MD5 = "f255250964aaf4cf1ff6ee0b38ca76f1"                      # F1c json, seed 6
DF68_MD5 = "e2ce23455da2f4e7edee009258877378"                     # q1r1_s6_gpu results.json
FINE, FAIL = 0.025, 0.03
RATES = (FINE, FAIL)
K_SCHED = 600                                                     # lr(t) = rate * (1 - (t-1)/600)
B1 = 0.9
READ_REAL, END_REAL = (22, 37, 52, 77, 97), (22, 52, 97)
READ_SMOKE, END_SMOKE = (12, 15, 17, 20, 22), (12, 17, 22)
FACTORS = ("Dbar", "Gamma", "C_n", "1/C_g", "lambda")
GATE_REL, TOL_M, TOL_DF68, TOL_RES, TOL_ROT, TOL_PROD, TOL_SPLIT = 1e-4, 1e-2, 0.01, 1e-10, 0.05, 1e-10, 0.01


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--smoke", action="store_true")
    return ap.parse_args()


for _v in ("YLOSS", "YSEED", "YDEV"):
    if _v not in os.environ:
        sys.exit("q1r1u3_mem.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "6":
    sys.exit("q1r1u3_mem.py: YLOSS=mse and YSEED=6 only")

sys.path.insert(0, BENCH)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402
import stepgap as sg  # noqa: E402
from diag import soap_rot  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("q1r1u3_mem.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))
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
        sys.exit("q1r1u3_mem.py: q1r1_parts.py md5 %s != %s" % (got, PARTS_MD5))
    with open(path) as f:
        body = ast.parse(f.read()).body
    keep = [n for n in body if isinstance(n, ast.FunctionDef) and n.name in funcs]
    if sorted(n.name for n in keep) != sorted(funcs):
        sys.exit("q1r1u3_mem.py: q1r1_parts.py does not hold each of %s once" % (funcs,))
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    return ns


Q1 = extract(["lin_proj", "_sylv", "make_project", "to64", "soap_parts"],
             {"torch": torch, "F64": F64, "ys": ys, "sg": sg, "soap_rot": soap_rot, "BETA1": B1, "BETA2": 0.95, "EPS": 1e-8})
lin_proj, make_project, to64, soap_parts = (Q1[n] for n in ("lin_proj", "make_project", "to64", "soap_parts"))

RES = {"contract": CONTRACT, "labels": LABEL, "task": "q1.r1.u3", "complete": False, "stop": [], "replay": {}, "rows": {},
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
    key("Q1R1U3 INVESTIGATE: %s" % why)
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
def analyse(data, reads, df68):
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
            want = df68.get((lr0, k))
            if want is not None:                                # Verification 3: the 6-round share of m_S (q1r1_parts)
                md = unflat(m_S, names, shapes)
                P6 = make_project(unflat(theta, names, shapes))(md)
                s6 = norm({kk: md[kk] - P6[kk] for kk in md}) / norm(md)
                rec["df68"] = {"s6": s6, "q1r1": want, "rel": abs(s6 / want - 1.0)}
        rows[k] = rec
        RES["rows"]["%g_%d" % (lr0, k)] = rec
        dump()
        log("ROW rate %g call %d | s_p %.6g s %.6g s(m_S) %.6g | %s | eps %.3g rot %.3g prod %.2g LN-part %.3g |N dS|/|dS| %.3g%s"
            % (lr0, k, s_p, s, rec["s_mS"], " ".join("%s %.6g" % (f, rec["factors"][f]) for f in FACTORS), rec["eps_m"],
               rec["rot_remainder"], rec["rel_product"], rec["s_LN_direction"], rec["NdS_over_dS"],
               " | DF68 s6 %.6g against %.6g" % (rec["df68"]["s6"], rec["df68"]["q1r1"]) if "df68" in rec else ""))
    return rows


# ------------------------------------------------------------------------------------------------ reading rule
def carriers(delta, dp, dS):
    return [f for f in FACTORS if delta[f] > max(dp, dS) / 2]


def end_state(C):
    """contract, Stop condition: exactly one end state; C: list (in call order) of carrier lists"""
    sets = [tuple(c) for c in C]
    if all(len(c) == 0 for c in sets):
        return "(d) C is empty at all three calls"
    if len(set(sets)) != 1:
        return "(c) C differs between calls"
    if len(sets[0]) == 1:
        return "(a) the same single factor at all three calls: %s" % sets[0][0]
    return "(b) the same set of factors at all three calls: %s" % " ".join(sets[0])


def reading_selftest():
    assert end_state([["Dbar"]] * 3).startswith("(a)") and end_state([["Dbar", "Gamma"]] * 3).startswith("(b)")
    assert end_state([["Dbar"], ["Gamma"], ["Dbar"]]).startswith("(c)") and end_state([[], ["Gamma"], []]).startswith("(c)")
    assert end_state([[], [], []]).startswith("(d)")
    d = {"Dbar": 0.6, "Gamma": 0.4, "C_n": 0.0, "1/C_g": -0.1, "lambda": 0.0}
    assert carriers(d, 0.9, 1.0) == ["Dbar"] and carriers(d, 0.9, 1.4) == []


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
        sys.exit("q1r1u3_mem.py: the run replays on the GPU (YDEV=cuda); CPU only with --smoke")
    if os.path.exists(OUT) and (not os.path.isdir(OUT) or os.listdir(OUT)):
        sys.exit("q1r1u3_mem.py: %s exists and is not empty (never written into)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "log.txt"), "w")
    torch.set_num_threads(min(4, torch.get_num_threads()))          # shared login node
    reads, ends = (READ_SMOKE, END_SMOKE) if SMOKE else (READ_REAL, END_REAL)
    reading_selftest()
    RES["provenance"] = provenance()
    RES["settings"] = {"smoke": SMOKE, "reads": list(reads), "end_calls": list(ends), "rates": list(RATES), "device": DEV,
                       "torch": torch.__version__, "gpu": torch.cuda.get_device_name(0) if DEV == "cuda" else None,
                       "threads": torch.get_num_threads()}
    log("q1.r1.u3 %s | %s | device %s | %s%s" % (CONTRACT, LABEL, DEV, RES["provenance"], "  [SMOKE: not usable]" if SMOKE else ""))

    soap_path = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap/soap.py")
    if md5(soap_path) != SOAP_MD5:
        halt("soap.py md5 != %s (not the published file)" % SOAP_MD5)
    sys.path.insert(0, os.path.dirname(os.path.realpath(soap_path)))
    from soap import SOAP

    refh, df68 = {}, {}
    if not SMOKE:
        ref = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/mse_s6.json")
        old = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1/s6/results.json")
        for path, want in ((ref, REF_MD5), (old, DF68_MD5)):
            if md5(path) != want:
                halt("input md5 of %s != %s" % (path, want))
        with open(ref) as f:
            refh = {float(x["arm"]["lr0"]): {int(s): h for s, _, h in x["hl"]} for x in json.load(f)["res"]
                    if x["arm"].get("opt") == "soap"}
        with open(old) as f:
            df68 = {(s["rate"], s["k"]): s["m_outside_range_share"] for s in json.load(f)["states"]}
        need = {(r, k) for r in RATES for k in ends} | {(FINE, 37)}
        if set(df68) != need:
            halt("q1r1 results.json holds states %s, expected DF68's seven" % sorted(df68))

    pool = bso.make_pool(K_SCHED)                                   # as bso.main: drawn first, from ys.gs
    data = {r: replay(SOAP, r, pool, refh, reads) for r in RATES}
    del pool
    dump()

    # Verification 1: the F1c gate; no number is read if it fails
    if not SMOKE:
        worst = max(RES["replay"][str(r)]["gate"]["max_rel"] for r in RATES)
        n = [RES["replay"][str(r)]["gate"]["checked"] for r in RATES]
        key("Q1R1U3_REPRO_MAX = %.6g" % worst)
        if not (min(n) == max(reads) // ys.EVAL and worst <= GATE_REL):
            halt("F1c gate fails (checks %s, max relative %.3g > %g); no number is read" % (n, worst, GATE_REL))

    torch.backends.cuda.matmul.allow_tf32 = False
    rows = {r: analyse(data[r], reads, df68) for r in RATES}

    fails = []
    for r in RATES:
        for k in reads:
            x = rows[r][k]
            tag = "rate %g call %d" % (r, k)
            if not x["eps_m"] <= TOL_M:
                fails.append("V2 %s eps %.3g" % (tag, x["eps_m"]))
            if "df68" in x and not x["df68"]["rel"] <= TOL_DF68:
                fails.append("V3 DF68 %s %.6g != %.6g" % (tag, x["df68"]["s6"], x["df68"]["q1r1"]))
            if not x["rot_remainder"] <= TOL_ROT:
                fails.append("V4 %s %.3g" % (tag, x["rot_remainder"]))
            if not x["rel_product"] <= TOL_PROD:
                fails.append("V5 product %s %.3g" % (tag, x["rel_product"]))
            if not x["rel_sp_vs_s"] <= TOL_SPLIT:
                fails.append("V5 s_p against s %s %.3g" % (tag, x["rel_sp_vs_s"]))
            if not all(math.isfinite(v) and v > 0 for v in [x["s_p"], x["s"], x["s_mS"]] + list(x["factors"].values())):
                fails.append("non-finite or non-positive factor %s" % tag)
    if not SMOKE:
        n68 = sum("df68" in rows[r][k] for r in RATES for k in reads)
        if n68 != 7:
            fails.append("V3 compared %d of DF68's 7 values" % n68)
    res_lin, res_nl = Null.worst["lin"], Null.worst["nl"]
    RES["checks"] = {"projector_residual_lin": res_lin, "projector_residual_nl": res_nl, "fails": fails}
    log("projector residuals over every direct projection: |x - lin_proj x|/|a| %.3g, |nl_null x|/|a| %.3g (limit %g)"
        % (res_lin, res_nl, TOL_RES))
    if not (res_lin <= TOL_RES and res_nl <= TOL_RES):
        fails.append("V3 projector residual lin %.3g nl %.3g" % (res_lin, res_nl))
    dump()
    if fails:
        halt("verification failed (%s); no end state" % "; ".join(fails))

    C = []
    for k in reads:
        F, G = rows[FINE][k], rows[FAIL][k]
        delta = {f: math.log(G["factors"][f] / F["factors"][f]) for f in FACTORS}
        dp, dS = math.log(G["s_p"] / F["s_p"]), math.log(G["s_mS"] / F["s_mS"])
        if not abs(sum(delta.values()) - dp) <= 1e-8:
            halt("the five log ratios do not sum to Delta_p at call %d" % k)
        car = carriers(delta, dp, dS)
        RES["gaps"][str(k)] = {"Delta_p": dp, "Delta_S": dS, "delta": delta, "carry": car, "decides": k in ends,
                               "eps": {str(FINE): F["eps_m"], str(FAIL): G["eps_m"]}}
        key("Q1R1U3 call %d%s: Delta_p %.6g Delta_S %.6g | eps fine %.3g fail %.3g | %s | carry: %s" % (
            k, "" if k in ends else " (record only)", dp, dS, F["eps_m"], G["eps_m"],
            " ".join("d_%s %.6g" % (f, delta[f]) for f in FACTORS), " ".join(car) if car else "none"))
        if k in ends:
            C.append(car)
    for k in ends:
        key("Q1R1U3_DLND_%d = %.6g" % (k, RES["gaps"][str(k)]["delta"]["Dbar"]))
    mid = ends[1]                                                   # call 52
    key("Q1R1U3_DLNLAM_%d = %.6g" % (mid, RES["gaps"][str(mid)]["delta"]["lambda"]))
    RES["end_state"] = "not read (smoke)" if SMOKE else end_state(C)
    RES["seconds"] = time.time() - T0
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated 4000)" % RES["peak_GPU_MiB"])
    RES["complete"] = True
    dump()
    key("Q1R1U3 END STATE: %s" % RES["end_state"])
    log("done in %.1f s%s" % (time.time() - T0, "  SMOKE: not usable" if SMOKE else ""))
    print("Q1R1U3 SMOKE OK" if SMOKE else "Q1R1U3 OK", flush=True)
    LOGF.write("Q1R1U3 SMOKE OK\n" if SMOKE else "Q1R1U3 OK\n")
    LOGF.close()


if __name__ == "__main__":
    main()
