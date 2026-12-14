#!/usr/bin/env python
"""mop_diag.py -- A1.u2 (contract bs_optimizer/theory/inbox/A1.u2.md, md5 1ef52b25e772daa76cf6324838f5a631).  Is the undamped
diagonal / Kronecker operators' shortfall against identity due to their 32-sequence statistics?  Arms: identity; diag32, kron32
(statistics from set O, the parent mop_ce); diagL, kronL (the same builders, statistics from set L, 1024 sequences).  No SOAP
arm, no CG, no damped arm.  Same states, sets, g^_b, scale and cap rule and scoring points as mop.py, which is imported and not
changed.  Every arm is a stand-in operator with a calibrated order-1-moment scale and a root-test cap estimate, not the best step
and not R.  set L is a larger BATCH ESTIMATE of the class's statistics, not the exact G.  CE, 1 seed, 4 states, one step.

Modes:  run OUT  |  smoke OUT  (1 state, 1 scored + 2 calibration batches, 64 F, L = 64).  env: YDEV, YLOSS=ce, YSEED=5.
Stop lines: 'STATE MD5 MISMATCH' (exit 1), 'OVERLAP' (exit 3), 'INVESTIGATE' / 'NONFINITE' (exit 8).  Pass: 'MOPD DONE'.

Choices the contract leaves to the code (all records; none enters an arm or the reading rule):
 - 'entries that hold 99% of ||u_diag-32||^2': per state, u^2 summed over the scored batches, the largest entries first.
 - 'tensor mean': the mean of D_L over all entries of that tensor.
The arm loop (scale, cap, band, scoring) is copied from mop.read_state, which has no hook for a different arm list.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = HERE if os.path.exists(os.path.join(HERE, "yardstick_seq.py")) else os.path.expanduser(
    "~/Pushforward_hardness/bs_optimizer/bench")
sys.path.insert(0, BENCH)
import mop  # noqa: E402  (checks YDEV, switches TF32 off)
import torch  # noqa: E402

ys, sg, series, rootR, bso = mop.ys, mop.sg, mop.series, mop.rootR, mop.bso
DEV, F64, EPS64, log = mop.DEV, mop.F64, mop.EPS64, mop.log

CONTRACT_MD5 = "1ef52b25e772daa76cf6324838f5a631"
MOP_MD5 = "6677345579743e9d581f0153073b33a5"
PARENT_RESULTS = "hn_logs/bso_Mop/ce/out/results.json"
PARENT_MD5 = "5c681eea010ed3906d0bfeffd50eda0c"
SEED_L, SEED_SV_L = 31061, 4248       # set L and its sampled-output generator
CHUNK = 32
FULL = dict(mop.FULL, nl=1024)
SMOKE_CFG = dict(mop.SMOKE_CFG, nl=64)
CLASSES = {"diag": ("diag32", "diagL"), "kron": ("kron32", "kronL")}
ARMS = ["identity", "diag32", "kron32", "diagL", "kronL"]
PARENT_ARM = {"identity": "identity", "diag32": "diag", "kron32": "kron"}
QS = (0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0)
SMALL = 1e-4                          # describes only (entries with D_L < SMALL x tensor mean); no arm uses it
MASS = 0.99
LABEL = "CE, 1 seed, 4 states, one step, preliminary; stand-in operators, batch-estimated statistics"
CAP_LABEL = "cap-set (estimate; left R or unclassified)"


# ------------------------------------------------------------------------------------------------ set statistics
def set_stats(th, x, gen, chunk=CHUNK):
    """D, D of each half, A, B as means over the sequences of x, accumulated in chunks (V_s from mop.seq_grads, one generator
    carried across the chunks)"""
    n = x.shape[0]
    if n % (2 * chunk):
        mop.investigate("set of %d sequences does not split into halves of whole chunks of %d" % (n, chunk))
    half = n // 2
    S2, SA, SB = [{}, {}], {}, {}
    for i in range(0, n, chunk):
        V = mop.seq_grads(th, x[i:i + chunk], gen)
        h = int(i >= half)
        for k, v in V.items():
            s = (v ** 2).sum(0)
            S2[h][k] = S2[h][k] + s if k in S2[h] else s
            if v.dim() == 3:
                a = (v @ v.transpose(1, 2)).sum(0)
                b = (v.transpose(1, 2) @ v).sum(0)
                SA[k] = SA[k] + a if k in SA else a
                SB[k] = SB[k] + b if k in SB else b
    D = {k: (S2[0][k] + S2[1][k]) / n for k in S2[0]}
    D1 = {k: S2[0][k] / half for k in D}
    D2 = {k: S2[1][k] / half for k in D}
    return D, D1, D2, {k: SA[k] / n for k in SA}, {k: SB[k] / n for k in SB}


def keep_of(D):
    """mop.build_diag's numerical-rank rule and counts, from D"""
    keep = {k: D[k] > max(D[k].shape) * EPS64 * float(D[k].max()) for k in D}
    return keep, {k: int((~keep[k]).sum()) for k in D}


def kron_from_AB(A, B):
    """mop.build_kron after its two means (same rank rule)"""
    out = {}
    for k in A:
        a, Ua = torch.linalg.eigh(A[k])
        b, Ub = torch.linalg.eigh(B[k])
        ka = a > A[k].shape[0] * EPS64 * float(a.max())
        kb = b > B[k].shape[0] * EPS64 * float(b.max())
        out[k] = dict(a=a, Ua=Ua, ka=ka, b=b, Ub=Ub, kb=kb, trA=float(torch.diagonal(A[k]).sum()), rankA=int(ka.sum()),
                      rankB=int(kb.sum()), shape=(A[k].shape[0], B[k].shape[0]))
    return out


def ranks(kf):
    return {n: (f["rankA"], f["rankB"], f["shape"]) for n, f in kf.items()}


# ------------------------------------------------------------------------------------------------ records on D
def flat(d, names):
    return torch.cat([d[n].reshape(-1) for n in names])


def pooled_sq(us, names):
    """sum over the batches of u^2, flattened"""
    return sum(flat(u, names) ** 2 for u in us)


def quantiles(v):
    if v.numel() == 0:
        return None
    return [float(q) for q in torch.quantile(v, torch.tensor(QS, dtype=F64, device=v.device))]


def diag_records(names, D32, DL, DL1, DL2, u32, uL):
    """u32, uL: the diag32 / diagL directions of the scored batches"""
    d32, dl, d1, d2 = (flat(d, names) for d in (D32, DL, DL1, DL2))
    mean_l = torch.cat([DL[n].mean().expand(DL[n].numel()) for n in names])
    tid = torch.cat([torch.full((DL[n].numel(),), i, dtype=torch.long, device=dl.device) for i, n in enumerate(names)])
    w = pooled_sq(u32, names)
    total = float(w.sum())
    if not (total > 0 and math.isfinite(total)):
        mop.investigate("||u_diag-32||^2 = %r" % total)
    srt, order = torch.sort(w, descending=True, stable=True)
    m = min(int(torch.searchsorted(torch.cumsum(srt, 0), MASS * total)) + 1, w.numel())
    idx = order[:m]
    ratio = dl[idx] / d32[idx]
    hv = d2[idx] > 0
    split = lambda mask: {names[i]: int(c) for i, c in enumerate(torch.bincount(tid[mask], minlength=len(names))) if c}  # noqa
    mask99 = torch.zeros_like(w, dtype=torch.bool)
    mask99[idx] = True
    wl = pooled_sq(uL, names)
    tl = float(wl.sum())
    small = dl < SMALL * mean_l
    by_t = torch.zeros(len(names), dtype=F64, device=wl.device).scatter_add_(0, tid, wl)
    return {"mass_entries": m, "entries": int(w.numel()), "mass_split": split(mask99),
            "med_DL_over_D32": float(torch.quantile(ratio, 0.5)),
            "q": list(QS), "q_DL_over_D32": quantiles(ratio), "q_DL_over_mean": quantiles(dl[idx] / mean_l[idx]),
            "q_DL1_over_DL2": quantiles(d1[idx][hv] / d2[idx][hv]), "half2_zero": int((~hv).sum()),
            "diagL_small_share_u2": float(wl[small].sum()) / tl if tl > 0 else None, "diagL_small_split": split(small),
            "diagL_u2_by_tensor": {n: (float(by_t[i]) / tl if tl > 0 else None) for i, n in enumerate(names)}}


# ------------------------------------------------------------------------------------------------ the reading rule
def flags_of(res_by_state, a):
    """the parent's two conditions (mop.summarise), for the class arm and the identity arm"""
    f = []
    for n in (a, "identity"):
        for k, res in res_by_state.items():
            s = res[n]
            if not s["scale"]["se_over_s"] <= mop.SE_RATIO_MAX:
                f.append("SE_s/s_P > %.2f (%s, k=%s)" % (mop.SE_RATIO_MAX, n, k))
            if s["shape_viol"]:
                f.append("shape hypothesis contradicted (%s, k=%s, %d rays)" % (n, k, s["shape_viol"]))
    return f


def read_class(avg, x32, xl, f32, fl, t):
    """letter 'E' / 'C' / 'unresolved' and the two comparisons with identity (per step only; costs are not compared)"""
    ref = avg["identity"]
    v32 = mop.compare(ref, avg[x32], f32, 1.0, t, soap_costs=(1.0, 1.0))
    vl = mop.compare(ref, avg[xl], fl, 1.0, t, soap_costs=(1.0, 1.0))
    s32, sl = v32["per_step"], vl["per_step"]
    paired = mop.resolved_pos(avg[xl]["lo"] - avg[x32]["hi"])
    if s32 == "below" and sl == "below":
        letter = "C"
    elif s32 == "below" and not fl and sl not in ("below", "not read") and paired:
        letter = "E"
    else:
        letter = "unresolved"
    return letter, {"per_step_32": s32, "per_step_L": sl, "flags_32": f32, "flags_L": fl, "paired_L_minus_32_resolved": paired,
                    "rec_32": v32["step_rec"], "rec_L": vl["step_rec"],
                    "identity_resolved_positive": v32["soap_resolved_positive"]}


# ------------------------------------------------------------------------------------------------ one state
def read_state(k, S, sets, cfg, out):
    names, _, th, st, Q = mop.state_ops(S)
    xF, yF = sets["F"]
    xA, yA = sets["A"]
    xc = sets["cap"][0]
    project = mop.make_project(th)
    # ---- set O (the parent's operators, mop.build_*) and set L (chunked, the same builders' rules)
    V = mop.seq_grads(th, sets["O"][0], torch.Generator(device=DEV).manual_seed(mop.SEED_SV))
    D32, keep32, z32 = mop.build_diag(V)
    kf32 = mop.build_kron(V)
    del V
    DL, DL1, DL2, A, B = set_stats(th, sets["L"][0], torch.Generator(device=DEV).manual_seed(SEED_SV_L))
    keepL, zL = keep_of(DL)
    kfL = kron_from_AB(A, B)
    log("k=%d set O (%d, generator %d): zeroed %s; set L (%d, generator %d): zeroed %s; Kronecker ranks of L (A/size, B/size) %s"
        % (k, cfg["no"], mop.SEED_SV, {n: v for n, v in z32.items() if v} or "none", cfg["nl"], SEED_SV_L,
           {n: v for n, v in zL.items() if v} or "none",
           {n: "%d/%d %d/%d" % (f["rankA"], f["shape"][0], f["rankB"], f["shape"][1]) for n, f in kfL.items()}))

    def directions(batch, tag):
        gb = sg.grad_on(th, *batch)
        m, _, _ = mop.soap_memory(st, Q, gb)
        ghat = project(m)
        if not mop.finite_tree(ghat):
            mop.nonfinite("%s: common gradient estimate" % tag)
        u = {"identity": ghat, "diag32": mop.apply_diag(ghat, D32, keep32), "kron32": mop.apply_kron(ghat, kf32, D32, keep32),
             "diagL": mop.apply_diag(ghat, DL, keepL), "kronL": mop.apply_kron(ghat, kfL, DL, keepL)}
        for a in ARMS:
            if not mop.finite_tree(u[a]):
                mop.nonfinite("%s: direction of %s" % (tag, a))
        return u

    cal = [directions(b, "k=%d calibration batch %d" % (k, j)) for j, b in enumerate(sets["cal"])]
    scored = [directions(b, "k=%d scored batch %d" % (k, j)) for j, b in enumerate(sets["b"])]
    rec = diag_records(names, D32, DL, DL1, DL2, [u["diag32"] for u in scored], [u["diagL"] for u in scored])
    log("k=%d D record (%d of %d entries hold %.0f%% of ||u_diag-32||^2; quantiles %s): D_L/D_32 %s ; D_L/tensor mean %s ; "
        "D_L1/D_L2 %s (half 2 zero: %d) ; tensor split %s" % (
            k, rec["mass_entries"], rec["entries"], 100 * MASS, list(QS), rec["q_DL_over_D32"], rec["q_DL_over_mean"],
            rec["q_DL1_over_DL2"], rec["half2_zero"], rec["mass_split"]))
    log("k=%d diagL record: share of ||u||^2 in entries with D_L < %.0e x tensor mean %s ; those entries by tensor %s ; ||u||^2 "
        "share by tensor (> 1%%) %s" % (k, SMALL, rec["diagL_small_share_u2"], rec["diagL_small_split"],
                                        {n: round(v, 4) for n, v in rec["diagL_u2_by_tensor"].items() if v and v > 0.01}))
    # ---- scale, cap, scoring: mop.read_state's arm loop
    L0A = mop.seq_losses(th, xA, yA)
    L0F = mop.seq_losses(th, xF, yF)
    res, pers, dirs_out = {}, {}, {}
    for a in ARMS:
        uc = [u[a] for u in cal]
        caps, rh = [], []
        for j, u in enumerate(uc):
            c, r32, r24 = mop.cap_of(th, u, xc, "k=%d %s calibration %d" % (k, a, j))
            caps.append(c)
            rh.append((r32, r24))
        dd = {"u%d" % j: u for j, u in enumerate(uc)}
        fm = mop.forms(th, xA, yA, dd, [(x, x) for x in dd], list(dd))
        num = [float(fm[("g", "u%d" % j)].mean()) for j in range(len(uc))]
        den = [float(fm[("b", "u%d" % j, "u%d" % j)].mean()) for j in range(len(uc))]
        cache = {}

        def dl(j, s, uc=uc, cache=cache):
            if (j, s) not in cache:
                v = float((L0A - mop.seq_losses(mop.axpy(th, uc[j], s), xA, yA)).mean())
                if not math.isfinite(v):
                    mop.nonfinite("k=%d %s calibration %d step %.6g on A" % (k, a, j, s))
                cache[(j, s)] = v
            return cache[(j, s)]
        sc = mop.scale_rule(num, den, caps, dl)
        s_P, se = sc["s_P"], sc["se"]
        ratio = (se / s_P) if s_P > 0 else (0.0 if se == 0 else float("inf"))
        sc.update(se_over_s=ratio, caps=caps, rho=rh, num=num, den=den, cal_capset=sum(c < s_P for c in caps),
                  cal_backward=sum(x <= 0 for x in num))
        nb, nf = len(scored), xF.shape[0]
        dec = torch.empty(nb, nf, dtype=F64)
        pts = {n: torch.empty(nb, nf, dtype=F64) for n in ("a", "m", "c", "T_R", "T_L")}
        capset, viol, applied, rhos = 0, 0, [], []
        for j, us in enumerate(scored):
            u = us[a]
            cap, r32, r24 = mop.cap_of(th, u, xc, "k=%d %s scored %d" % (k, a, j))
            rhos.append((r32, r24))
            ap, m_, cp, b_ = mop.band(s_P, se, cap)
            capset += int(cap < s_P)
            cacheF = {0.0: torch.zeros(nf, dtype=F64)}

            def lf(s, u=u, cacheF=cacheF):
                if s not in cacheF:
                    v = L0F - mop.seq_losses(mop.axpy(th, u, s), xF, yF)
                    if not bool(torch.isfinite(v).all()):
                        mop.nonfinite("k=%d %s scored %d step %.6g on F" % (k, a, j, s))
                    cacheF[s] = v
                return cacheF[s]
            dec[j] = lf(b_)
            applied.append({"a": ap, "m": m_, "c": cp, "b": b_, "cap": cap})
            q = mop.band_points(lf(ap), lf(m_), lf(cp))
            for n in pts:
                pts[n][j] = q[n]
            viol += int(float(q["m"].mean()) < min(float(q["a"].mean()), float(q["c"].mean())))
        lo, hi = mop.lo_hi(pts)
        res[a] = {"scale": sc, "applied": applied, "rho_scored": rhos, "scored_capset": capset, "dec_mean": float(dec.mean()),
                  "dec_se": mop.e12(dec)["se"], "shape_viol": viol, "lo_point": lo, "hi_point": hi,
                  "lo_mean": float(pts[lo].mean()), "hi_mean": float(pts[hi].mean())}
        pers[a] = {"dec": dec, "lo": pts[lo].clone(), "hi": pts[hi].clone(), "points": pts}
        dirs_out[a] = {"cal": [{n: v.float().cpu() for n, v in u[a].items()} for u in cal],
                       "scored": [{n: v.float().cpu() for n, v in u[a].items()} for u in scored]}
        log("k=%d %-8s s0 %.5g s_P %.5g (%s; SE_s %.3g, SE_s/s_P %.3g; calibration batches with g.u <= 0: %d/%d) | dL_F %.6g "
            "(SE %.3g) lo(%s) %.6g hi(%s) %.6g | %s: scored %d/%d, calibration %d/%d" % (
                k, a, sc["s0"], s_P, sc["status"], se, ratio, sc["cal_backward"], len(uc), res[a]["dec_mean"], res[a]["dec_se"],
                lo, res[a]["lo_mean"], hi, res[a]["hi_mean"], CAP_LABEL, capset, nb, sc["cal_capset"], len(uc)))
    # ---- saved products
    cpu = lambda d: {n: v.cpu() for n, v in d.items()}  # noqa: E731
    kcpu = lambda kf: {n: {q: (v.cpu() if torch.is_tensor(v) else v) for q, v in f.items()} for n, f in kf.items()}  # noqa
    saved = {"perseq_k%d.pt" % k: {"L0F": L0F, "arms": pers}, "directions_k%d.pt" % k: dirs_out,
             "stats_k%d.pt" % k: {"D32": cpu(D32), "DL": cpu(DL), "DL1": cpu(DL1), "DL2": cpu(DL2), "kron32": kcpu(kf32),
                                  "kronL": kcpu(kfL)}}
    for fn, obj in saved.items():
        p = os.path.join(out, fn)
        torch.save(obj, p)
        log("k=%d saved %s md5 %s" % (k, p, mop.md5f(p)))
    info = {"arms": res, "D_record": rec, "zeroed_32": z32, "zeroed_L": zL, "kron_ranks_32": ranks(kf32),
            "kron_ranks_L": ranks(kfL)}
    return info, pers


# ------------------------------------------------------------------------------------------------ the run
def draw_all(cfg):
    """the parent's sets (mop.draw_sets, with its overlap check) and set L, checked against every one of them"""
    S, shared = mop.draw_sets(cfg)
    S["L"] = mop.draw(cfg["nl"], SEED_L)
    H = {"scored": set().union(*[mop.seq_hashes(x) for x, _ in S["b"]]),
         "calibration": set().union(*[mop.seq_hashes(x) for x, _ in S["cal"]])}
    for n in ("F", "A", "cap", "O"):
        H[n] = mop.seq_hashes(S[n][0])
    H["train"], H["held"] = set(), set()
    for on in (True, False):
        with bso.tf32_set(on):
            H["train"] |= mop.seq_hashes(bso.make_pool(cfg["pool_k"])[0])
            H["held"] |= mop.seq_hashes(ys.draw(ys.HO, torch.Generator(device=DEV).manual_seed(77 + ys.SEED))[0])
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    hl = mop.seq_hashes(S["L"][0])
    sl = {"%s_L" % n: len(h & hl) for n, h in H.items()}
    log("SETS: L %d (seed %d, sampled-output generator %d); shared-sequence counts with L %s" % (cfg["nl"], SEED_L, SEED_SV_L, sl))
    if any(sl.values()):
        raise mop.Stop("OVERLAP", str({k: v for k, v in sl.items() if v}), 3)
    shared.update(sl)
    return S, shared


def summarise(R, allp, cfg):
    sk = cfg["states"]
    nb = cfg["nb"]
    t = mop.t_quantile(mop.FAMILY_ALPHA / 2, max(nb - 1, 1))
    log("TEST: t = %.4f (two-sided Student-t, level %.2f/2, %d dof); two-term SE" % (t, mop.FAMILY_ALPHA, max(nb - 1, 1)))
    avg = {a: {q: sum(allp[k][a][q] for k in sk) / len(sk) for q in ("dec", "lo", "hi")} for a in ARMS}
    by_state = {k: R["states"][str(k)]["arms"] for k in sk}
    R["t"], R["means"], R["classes"] = t, {}, {}
    for a in ARMS:
        e = mop.e12(avg[a]["dec"])
        R["means"][a] = e
        print("ARM %-8s state-mean dL_F %.6g (SE %.3g)%s; per state %s" % (
            a, e["mean"], e["se"], " resolved positive" if mop.resolved_pos(avg[a]["dec"]) else "",
            {k: "%.6g" % by_state[k][a]["dec_mean"] for k in sk}), flush=True)
    nbelow = 0
    for x, (x32, xl) in CLASSES.items():
        letter, r = read_class(avg, x32, xl, flags_of(by_state, x32), flags_of(by_state, xl), t)
        d_id, d_32 = mop.e12(avg[xl]["dec"] - avg["identity"]["dec"]), mop.e12(avg[xl]["dec"] - avg[x32]["dec"])
        band = mop.e12(avg[xl]["lo"] - avg[x32]["hi"])
        r.update(letter=letter, L_minus_identity=d_id, L_minus_32=d_32, L_lo_minus_32_hi=band)
        R["classes"][x] = r
        nbelow += int(r["per_step_L"] == "below")
        print("CLASS %-4s %s against identity: %s ; %s against identity: %s ; %s - identity %.6g (SE %.3g) ; %s - %s %.6g (SE "
              "%.3g), band rule (lo - hi) %.6g (SE %.3g) %s" % (
                  x, x32, r["per_step_32"], xl, r["per_step_L"], xl, d_id["mean"], d_id["se"], xl, x32, d_32["mean"], d_32["se"],
                  band["mean"], band["se"], "resolved positive" if r["paired_L_minus_32_resolved"] else "not resolved"), flush=True)
        for a, f in ((x32, r["flags_32"]), (xl, r["flags_L"])):
            if f:
                print("  flags %s: %s" % (a, "; ".join(f)), flush=True)
    for x, r in R["classes"].items():
        print("MOPD_OUTCOME %s: (%s) -- %s%s" % (x, r["letter"], LABEL,
                                                  " [SMOKE: not an outcome]" if R["mode"] == "smoke" else ""), flush=True)
    return nbelow


def repro_max(R, parent, states):
    """largest relative difference of identity, diag32, kron32 state dL_F against mop_ce, over non-zero parent values"""
    worst = 0.0
    for k in states:
        for a, pa in PARENT_ARM.items():
            p = float(parent["states"][str(k)]["arms"][pa]["dec_mean"])
            if p == 0.0:
                continue
            new = R["states"][str(k)]["arms"][a]["dec_mean"]
            rel = abs(new - p) / abs(p)
            log("REPRO k=%d %s: dL_F %.9g, mop_ce %.9g, relative difference %.3g" % (k, a, new, p, rel))
            worst = max(worst, rel)
    return worst


def run(mode, out):
    cfg = SMOKE_CFG if mode == "smoke" else FULL
    if ys.LOSS != "ce":
        sys.exit("mop_diag.py: CE only")
    if (ys.SEED, ys.T, ys.V, ys.D, ys.NB, ys.B) != (5, 32, 256, 48, 2, 32):
        sys.exit("mop_diag.py: the states need seed 5 and the bench model")
    if mode == "run" and DEV != "cuda":
        sys.exit("mop_diag.py: run mode needs the GPU")
    if os.path.exists(out) and os.listdir(out):
        sys.exit("mop_diag.py: %s exists and is not empty; never overwritten" % out)
    os.makedirs(out, exist_ok=True)
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    import soap
    if mop.md5f(soap.__file__) != mop.SOAP_MD5:
        mop.investigate("soap.py md5 %s is not %s" % (mop.md5f(soap.__file__), mop.SOAP_MD5))
    if mop.md5f(mop.__file__) != MOP_MD5:
        mop.investigate("mop.py md5 %s is not the contract's %s" % (mop.md5f(mop.__file__), MOP_MD5))
    pf = os.path.join(os.environ["SCRATCH"], PARENT_RESULTS)
    if mop.md5f(pf) != PARENT_MD5:
        mop.investigate("mop_ce results.json md5 %s is not %s" % (mop.md5f(pf), PARENT_MD5))
    with open(pf) as fh:
        parent = json.load(fh)
    log("mop_diag.py md5 %s ; mode %s ; device %s ; torch %s ; TF32 %s ; cfg %s" % (
        mop.md5f(os.path.realpath(__file__)), mode, DEV, torch.__version__, torch.backends.cuda.matmul.allow_tf32, cfg))
    for m in (mop, ys, series, rootR, sg, bso, sys.modules["diag"], soap):
        log("import md5 %s  %s" % (mop.md5f(m.__file__), os.path.realpath(m.__file__)))
    log("LABEL: %s%s" % (LABEL, " [SMOKE: cut sizes, no value is read]" if mode == "smoke" else ""))
    states = {k: mop.load_state(k) for k in cfg["states"]}
    sets, shared = draw_all(cfg)
    rebuild = {k: mop.rebuild_check(k, states[k], sets["b"][0]) for k in cfg["states"]}
    R = {"script": "mop_diag.py", "self_md5": mop.md5f(os.path.realpath(__file__)), "contract_md5": CONTRACT_MD5, "mode": mode,
         "cfg": cfg, "label": LABEL, "shared": shared, "rebuild": rebuild, "states": {}}
    rj = os.path.join(out, "results.json")

    def dump():
        with open(rj, "w") as fh:
            json.dump(R, fh, indent=1, default=str)
    allp = {}
    for k in cfg["states"]:
        R["states"][str(k)], allp[k] = read_state(k, states[k], sets, cfg, out)
        dump()
    nbelow = summarise(R, allp, cfg)
    nback = sum(R["states"][str(k)]["arms"][xl]["scale"]["s_P"] == 0 for k in cfg["states"] for _, xl in CLASSES.values())
    med = sum(R["states"][str(k)]["D_record"]["med_DL_over_D32"] for k in cfg["states"]) / len(cfg["states"])
    R.update(dratio_med=med, nback_L=nback, nbelow_L=nbelow)
    if mode == "run":
        R["repro_max"] = repro_max(R, parent, cfg["states"])
    dump()
    log("results %s md5 %s" % (rj, mop.md5f(rj)))
    print("MOPD_DRATIO_MED: %.6g" % med, flush=True)
    if mode == "run":
        print("MOPD_REPRO_MAX: %.6g" % R["repro_max"], flush=True)
    else:
        print("REPRO against mop_ce: not read (smoke: cut sizes)", flush=True)
    print("MOPD_NBACK_L: %d" % nback, flush=True)
    print("MOPD_NBELOW_L: %d" % nbelow, flush=True)
    print("MOPD DONE", flush=True)


def main():
    a = sys.argv[1:]
    if len(a) != 2 or a[0] not in ("run", "smoke"):
        sys.exit(__doc__)
    try:
        run(a[0], a[1])
    except mop.Stop as e:
        print(str(e), flush=True)
        return e.rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
