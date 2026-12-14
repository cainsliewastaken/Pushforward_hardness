#!/usr/bin/env python
"""d4_m1.py -- task D4.m1 (contract bs_optimizer/theory/inbox/D4.m1.md): per-tensor gains on the memory AND on the reading.
Imported by d4_onestep.py only when YD4M1=1; it adds arms and records after the A0-A3 arm loop and changes nothing in A0-A3.

Objects (contract Theory T1-T4, Method; all for Phi_1 on D, oracle, one step, CE).  Step d(alpha, gamma) = -G~+(D(alpha) m- +
D(gamma) nu), alpha = c a, gamma = c g in T1's letters.  Solved in (alpha, gamma) = c* (a, g), which is the contract's system
with c* taken out: M' = [[Gmm, Gmx], [Gmx^T, M_full]], r' = [x.(G~+ m-), x.(G~+ x~) - ncorr] (r = c* r', M = c*^2 M');
D(phi) = phi.r' - 1/2 phi^T M' phi.  The second block is T1's r_g formed directly.  T3's form n + h + c* sum_k Gmx[k, .] is the
same vector by algebra (check ii): d4_onestep forms n = (Pi x~).(G~+ x~) - ncorr and h with Pi m- = x - Pi x~ (Pi x = x,
Lemma 4.11; only Pi x~ is a MINRES estimate), so the estimate cancels in n + h.  The x solve's residual r_x does not enter;
max_i |(G~+ x~)_i.r_x,i| / max_i |r_g,i| is recorded (what r_g would move by if Pi x were taken as x - r_x).  Gmm, Gmx: Grams on D of
G~+ m- and G~+ x~; M_full = Q_P - Q_C + Q_Sigma (noise-corrected, A3's own).  Batch b's arm uses Q_Sigma with b left out (as A3); D(phi) and the printed gains
use the full-data M'.
  A4   phi = M'^-1 r'                          (two gains per tensor, scale inside)
  A5   alpha = gamma                           (the reading alone)
  A6   alpha = c*, gamma = M_full^-1 (n + h)   (weight 1 at c*, T4)
  A6s  alpha = s 1, gamma free                 (weight 1 at its own scale; the comparator of the reading rule)
  A2s  s_2 (1, g*_I of the batch)              s_2 = c* (-mean_b xd) / (mean_b dGd) from A2's arm records
  A3s  s_3 (1, A3's batch gain)                likewise from A3's
  one-block: A4's system restricted to one a and one g over all tensors (a record; the PREDICT key 'alpha').
"""
import json
import math
import os

import torch

F64 = torch.float64
NEW = ("A4", "A5", "A6", "A6s", "A2s", "A3s")
OLD = ("A0", "A1", "A2", "A3")
WHAT = {"A4": "two gains per tensor", "A5": "reading alone (a = g)", "A6": "weight 1 at c*", "A6s": "weight 1 at own scale s",
        "A2s": "A2's step at its batch line scale", "A3s": "A3's step at its batch line scale"}
CONTRASTS = (("A4", "A6s"), ("A5", "A6s"), ("A4", "A6"), ("A6", "A6s"), ("A4", "A5"), ("A4", "A2s"), ("A5", "A2s"),
             ("A3s", "A2s"))
# check (i): run d4_onestep_ce_r26's results (the decreases A0-A3 must reproduce)
REF = ("hn_logs/bso_D4/onestep_r26/results.json", "2429893ce8b0cead83fe5961e2de1065")
TOL_I, TOL_II, TOL_III = 1e-4, 1e-4, 1e-9


def num(v):
    v = float(v)
    return "%.6g" % v if math.isfinite(v) else "undefined"


def vec(t):
    return " ".join(num(v) for v in t)


def quad(M, v):
    return float(v @ M @ v)


def solve_sub(solve, Mp, rp, B):
    """maximiser of phi.r' - 1/2 phi^T M' phi over phi = B z"""
    z = solve(B.T @ Mp @ B, B.T @ rp)[0].detach().cpu().to(F64)
    return B @ z, z


def bases(nT):
    one, I, O = torch.ones(nT, 1, dtype=F64), torch.eye(nT, dtype=F64), torch.zeros(nT, 1, dtype=F64)
    B5 = torch.cat([I, I], 0)                                                                   # alpha = gamma
    Bs = torch.cat([torch.cat([one, torch.zeros(nT, nT, dtype=F64)], 1), torch.cat([O, I], 1)], 0)  # alpha = s 1
    B1 = torch.cat([torch.cat([one, O], 1), torch.cat([O, one], 1)], 0)                          # one a, one g
    return B5, Bs, B1


def gains(solve, Mp, rp, nh, cst, nT):
    """the full phi = (alpha, gamma) of A4, A5, A6, A6s for one M' (full-data or a batch's leave-one-out)"""
    B5, Bs, _ = bases(nT)
    gg = Mp[nT:, nT:]
    A4 = solve(Mp, rp)[0].detach().cpu().to(F64)
    A5, _ = solve_sub(solve, Mp, rp, B5)
    A6 = torch.cat([torch.full((nT,), cst, dtype=F64), solve(gg, nh)[0].detach().cpu().to(F64)])
    A6s, z = solve_sub(solve, Mp, rp, Bs)
    return {"A4": A4, "A5": A5, "A6": A6, "A6s": A6s}, float(z[0])


def reference(smoke):
    """the r26 results (pinned by md5); a smoke takes YD4M1REF (a results.json of the same tiny states) or nothing"""
    if smoke:
        p = os.environ.get("YD4M1REF", "")
        return (p, json.load(open(p))) if p else (None, None)
    p = os.path.join(os.environ["SCRATCH"], REF[0])
    return p, REF[1]


def one_state(X):
    """X: the objects of d4_onestep.one_state for this k (a dict).  Returns the record rec['m1']."""
    k, names, NB, cst, c, log, Stop = X["k"], X["names"], X["NB"], X["cst"], X["c"], X["log"], X["Stop"]
    nT = len(names)
    cpu = lambda t: t.detach().to("cpu", F64).clone()  # noqa: E731
    Gmm, Gmx, Y, C = cpu(X["Gmm"]), cpu(X["Gmx"]), cpu(X["Y"]), cpu(X["C"])
    QP, QSf = cpu(X["QP"]), cpu(X["QS_full"])
    QSl = [cpu(q) for q in X["QS_loo"]]
    xd_m, xd_b = cpu(X["xd_m"]), cpu(X["xd_b"])
    nvec, ncorr, h = cpu(X["nvec"]), cpu(X["ncorr"]), cpu(X["h_full"])
    gI, gIl = cpu(X["gI_full"]), cpu(X["gI_loo"])
    g3l = [cpu(g) for g in X["g3s"]]
    g1 = cpu(X["g1_full"])
    Am, ARs, th64 = X["Am"], X["ARs"], X["th64"]
    arms, perseq, L0c = X["arms"], X["perseq"], X["L0s"].to("cpu", F64)[None, :]
    inv = []                                                                                    # column-0 INVESTIGATE lines

    # ---- check (i): A0-A3 reproduce the reference run's decreases
    path, ref = reference(X["smoke"])
    chk_i = {"reference": path, "rel": None}
    if path:
        if not X["smoke"]:
            got = X["md5f"](path)
            if got != ref:
                raise Stop(2, "INVESTIGATE: k=%d D4.m1 check (i): %s md5 %s is not %s" % (k, path, got, ref))
            ref = json.load(open(path))
        sm = ref["states"][str(k)]["summary"]
        rel = {}
        for a in OLD:
            here = sum(r["dec"] for r in arms[a]) / NB
            rel[a] = abs(here - sm[a]["dec_mean"]) / max(abs(sm[a]["dec_mean"]), 1e-300)
        chk_i["rel"] = rel
        log("k=%d: D4.m1 CHECK (i) A0-A3 decreases vs %s, relative: %s (needs <= %g)"
            % (k, path, ", ".join("%s %.3g" % (a, v) for a, v in rel.items()), TOL_I))
        if not all(v <= TOL_I for v in rel.values()):
            raise Stop(2, "INVESTIGATE: k=%d D4.m1 check (i) failed (A0-A3 do not reproduce the reference; code fault, nothing "
                          "is read)" % k)
    else:
        log("k=%d: D4.m1 CHECK (i) not applicable (smoke without a reference)" % k)

    # ---- T1's system and check (ii)
    nh = nvec + h
    rg = X["x_dot_Axt"].detach().to("cpu", F64) - ncorr                                        # r_g / c*  (T1, direct)
    rg_t3 = nh + cst * Gmx.sum(0)                                                               # T3's form of the same
    resid = X["rx_dot_Axt"].detach().to("cpu", F64)                                             # (G~+ x~)_i . r_x,i
    rg_big = rg.abs().max().clamp_min(1e-300)
    rp = torch.cat([xd_m, rg])
    block = lambda gg: torch.cat([torch.cat([Gmm, Gmx], 1), torch.cat([Gmx.T, gg], 1)], 0)      # noqa: E731
    Mf = QP + QSf
    Mp = block(Mf)
    g3_here = X["solve"](cst * cst * Mf, cst * nvec)[0].detach().cpu().to(F64)                  # M_gg^-1 (c* n) = M_full^-1 n / c*
    chk_ii = {"rg_rel": float((rg_t3 - rg).abs().max() / rg_big),
              "a3_gain_rel": float((g3_here - g1 / cst).norm() / (g1 / cst).norm().clamp_min(1e-300)),
              "rx_term_rel": float(resid.abs().max() / rg_big), "rx_term": resid.tolist()}
    log("k=%d: D4.m1 CHECK (ii) r_g = c* (n + h + c* sum_k Gmx) vs c* (x.G~+x~ - noise correction) rel %.3g; M_full^-1 n/c* "
        "vs A3's gain rel %.3g (each needs <= %g); record: x-solve residual term max |G~+x~ . r_x| / max |r_g| %.3g"
        % (k, chk_ii["rg_rel"], chk_ii["a3_gain_rel"], TOL_II, chk_ii["rx_term_rel"]))
    if not (chk_ii["rg_rel"] <= TOL_II and chk_ii["a3_gain_rel"] <= TOL_II):
        raise Stop(2, "INVESTIGATE: k=%d D4.m1 check (ii) failed (code fault, nothing is read)" % k)

    # ---- full-data gains, scales, D(phi)
    mineig = lambda M: float(torch.linalg.eigvalsh(0.5 * (M + M.T)).min())                      # noqa: E731
    ev_full = mineig(Mp)
    ev_loo = [mineig(block(QP + q)) for q in QSl]
    ev_min = min([ev_full] + ev_loo)
    if not ev_min > 0:
        inv.append("INVESTIGATE k=%d: D4.m1 M (two gains) not positive definite (smallest eigenvalue full-data %.4g, over "
                   "batches %.4g)" % (k, ev_full, min(ev_loo)))
    full, s6 = gains(X["solve"], Mp, rp, nh, cst, nT)
    line = {}                                                                                   # A2s, A3s: batch line scales
    for a, src in (("A2s", "A2"), ("A3s", "A3")):
        mdGd = sum(r["dGd"] for r in arms[src]) / NB
        mxd = sum(r["phi1"] - 0.5 * r["dGd"] for r in arms[src]) / NB
        line[a] = cst * (-mxd) / mdGd if mdGd > 0 else float("nan")
    ones = torch.ones(nT, dtype=F64)
    full["A2s"] = line["A2s"] * torch.cat([ones, gI])
    full["A3s"] = line["A3s"] * torch.cat([ones, g1 / cst])
    old = {"A0": torch.cat([c * ones, c * X["G_SOAP"] * ones]), "A1": torch.cat([c * ones, c * gI]),
           "A2": torch.cat([cst * ones, cst * gI]), "A3": torch.cat([cst * ones, g1])}
    Dv = lambda p: float(p @ rp) - 0.5 * quad(Mp, p)                                            # noqa: E731
    D = {a: Dv(p) for a, p in list(old.items()) + list(full.items())}
    pairs = (("A4", "A5"), ("A4", "A6s"), ("A6s", "A6"), ("A6s", "A2s"), ("A6s", "A3s"))
    if ev_full > 0:
        bad = ["D(%s) %.10g < D(%s) %.10g" % (p, D[p], q, D[q]) for p, q in pairs
               if not D[p] >= D[q] - TOL_III * max(abs(D[p]), abs(D[q]), 1e-6)]
        chk_iii = "failed: %s" % bad if bad else "yes"
    else:
        bad, chk_iii = [], "not applicable (M not positive definite)"
    log("k=%d: D4.m1 CHECK (iii) D(A4) >= D(A5), D(A6s); D(A6s) >= D(A6), D(A2s), D(A3s): %s" % (k, chk_iii))
    if bad:
        raise Stop(2, "INVESTIGATE: k=%d D4.m1 check (iii) failed (code fault, nothing is read): %s" % (k, bad))

    # ---- arms per batch
    new = {a: [] for a in NEW}
    perl = torch.empty(len(NEW), NB, L0c.shape[1], dtype=F64)
    loo = {a: [] for a in NEW}
    s6_b, nonfin = [], []
    for b in range(NB):
        g_b, s_b = gains(X["solve"], block(QP + QSl[b]), rp, nh, cst, nT)
        s6_b.append(s_b)
        g_b["A2s"] = line["A2s"] * torch.cat([ones, gIl[b]])
        g_b["A3s"] = line["A3s"] * torch.cat([ones, g3l[b]])
        for i_a, a in enumerate(NEW):
            al, ga = g_b[a][:nT], g_b[a][nT:]
            u = al - ga
            xd = -(float(u @ xd_m) + float(ga @ xd_b[b]))
            dGd = quad(Gmm, u) + 2 * float(ga @ Y[b] @ u) + quad(C[b], ga)
            phi = xd + 0.5 * dGd
            d = {n: -(float(u[i]) * Am[n] + float(ga[i]) * ARs[b][n]) for i, n in enumerate(names)}
            rl = X["rlin"](th64, d, X["sets"]["B"][b][0])
            Ls = X["seq_ce"]({n: th64[n] + d[n] for n in names}, *X["sets"]["A"])
            perl[i_a, b] = Ls.to(F64).cpu()
            r_ = {"b": b, "dec": float(L0c.mean()) - float(Ls.mean()), "phi1": phi, "dGd": dGd, "r_lin": rl}
            if X["dense"] and b == 0:
                pd_ = X["dotd"](X["x"], d) + 0.5 * X["dotd"](d, X["Gv"](d))
                r_["phi1_direct_rel"] = abs(pd_ - phi) / max(abs(pd_), 1e-300)
            nonfin += ["%s b=%d %s=%r (r_lin %s)" % (a, b, kk, vv, rl) for kk, vv in r_.items() if not math.isfinite(vv)]
            new[a].append(r_)
            loo[a].append(g_b[a])
        if nonfin:
            raise Stop(3, "NONFINITE %d: k=%d D4.m1 %s ; class (E10 item 5): left R or unclassified unless shown inside, then a "
                          "software or arithmetic fault" % (len(nonfin), k, nonfin[:4]))
    for a, s_ in [("A6s", s6)] + [(a, line[a]) for a in ("A2s", "A3s")]:
        if not s_ > 0:
            inv.append("INVESTIGATE k=%d: D4.m1 arm %s's scale %s is not positive" % (k, a, num(s_)))
    if min(s6_b) <= 0:
        inv.append("INVESTIGATE k=%d: D4.m1 arm A6s's scale is not positive on %d batches (min %.4g)"
                   % (k, sum(s_ <= 0 for s_ in s6_b), min(s6_b)))

    # ---- summaries and E12 paired contrasts
    allL = {a: perseq[i] for i, a in enumerate(OLD)}
    allL.update({a: perl[i] for i, a in enumerate(NEW)})
    allr = dict(arms)
    allr.update(new)
    sm = {}
    for a in OLD + NEW:
        e = X["e12"](L0c - allL[a])
        sm[a] = {"dec_mean": e["mean"], "e12": e, "phi1_mean": sum(r["phi1"] for r in allr[a]) / NB, "D": D[a],
                 "inside_r_lin_estimate": sum(1 for r in allr[a] if r["r_lin"] < 1), "r_lin_max": max(r["r_lin"] for r in allr[a]),
                 "H3_violations": sum(1 for r in allr[a] if not r["dGd"] > 0)}
    con = {"%s-%s" % (p, q): X["e12"](allL[q] - allL[p]) for p, q in CONTRASTS}                  # decrease(p) - decrease(q)

    # ---- records (Method 7)
    _, _, B1 = bases(nT)
    p1, z1 = solve_sub(X["solve"], Mp, rp, B1)
    one = {"alpha": float(z1[0]), "gamma": float(z1[1]), "ratio": float((z1[0] - z1[1]) / z1[1]), "D": Dv(p1)}
    a4a, a4g = full["A4"][:nT], full["A4"][nT:]
    ratio = (a4a - a4g) / a4g
    loo_mean = {a: torch.stack(loo[a]).mean(0) for a in NEW}
    for i, n in enumerate(names):
        print("  %-6s A4 alpha %s gamma %s (alpha-gamma)/gamma %s | LOO mean alpha %s gamma %s | A5 gamma %s | A6 gamma %s | A6s "
              "gamma %s" % (n, num(a4a[i]), num(a4g[i]), num(ratio[i]), num(loo_mean["A4"][i]), num(loo_mean["A4"][nT + i]),
                            num(full["A5"][nT + i]), num(full["A6"][nT + i]), num(full["A6s"][nT + i])), flush=True)
    log("k=%d: D4.m1 scales: c* %s; A6s s %s (batches %s to %s); A2s %s; A3s %s; one-block two gains alpha %s gamma %s; M "
        "smallest eigenvalue full-data %.4g, over batches %.4g" % (k, num(cst), num(s6), num(min(s6_b)), num(max(s6_b)),
                                                                   num(line["A2s"]), num(line["A3s"]), num(one["alpha"]),
                                                                   num(one["gamma"]), ev_full, min(ev_loo)))
    log("k=%d: D4.m1 D (expected Phi_1 decrease on D at full-data gains): %s; one-block %s"
        % (k, ", ".join("%s %.6g" % (a, D[a]) for a in OLD + NEW), num(one["D"])))
    for a in OLD + NEW:
        s_ = sm[a]
        print("  %-4s dec %.6g (E12 crossed SE %.2g) | Phi_1 change, batch mean %.6g | (H3) d^T G d <= 0: %d | inside the r_lin "
              "estimate %d/%d (max r_lin %.3g)%s" % (a, s_["dec_mean"], s_["e12"]["se"], s_["phi1_mean"], s_["H3_violations"],
                                                      s_["inside_r_lin_estimate"], NB, s_["r_lin_max"],
                                                      " [%s]" % WHAT[a] if a in WHAT else ""), flush=True)
    for nm, e in con.items():
        p, q = nm.split("-")
        print("  D4.m1 contrast %-8s decrease(%s) - decrease(%s) %.6g (E12 crossed SE %.3g)" % (nm, p, q, e["mean"], e["se"]),
              flush=True)
    for ln in inv:
        print(ln, flush=True)

    dense = None
    if X["dense"]:
        dense = dense_check(X, full, D, ncorr, nT)
        dense["phi1_direct_rel_max"] = max(new[a][0]["phi1_direct_rel"] for a in NEW)
        log("DENSE CHECK D4.m1 (smoke): D of A2, A3 and the new arms by direct G-products vs the Gram formula max rel %.3g; Phi_1 of the new arms' "
            "explicit steps (b = 0) max rel %.3g" % (dense["D_rel_max"], dense["phi1_direct_rel_max"]))

    ppath = os.path.join(X["outdir"], "perseq_m1_k%d.pt" % k)
    torch.save({"perseq": perl, "arms": list(NEW), "L0s": L0c[0]}, ppath)
    return {"check_i": chk_i, "check_ii": chk_ii, "check_iii": chk_iii, "arms": new, "summary": sm, "contrasts": con,
            "D": D, "one_block": one, "M_min_eig_full": ev_full, "M_min_eig_batches": min(ev_loo),
            "gains_full": {a: {"alpha": p[:nT].tolist(), "gamma": p[nT:].tolist()} for a, p in full.items()},
            "gains_loo_mean": {a: {"alpha": p[:nT].tolist(), "gamma": p[nT:].tolist()} for a, p in loo_mean.items()},
            "A4_ratio": ratio.tolist(), "scales": {"cstar": cst, "A6s": s6, "A6s_batches": s6_b, "A2s": line["A2s"],
                                                   "A3s": line["A3s"]},
            "investigate": inv, "dense": dense, "names": names, "NB": NB,
            "perseq_file": {"path": ppath, "md5": X["md5f"](ppath)}}


def dense_check(X, full, D, ncorr, nT):
    """SMOKE: D(phi) of each arm from explicit vectors and direct G-products on D (no per-tensor Gram):
    x.G~+(alpha m- + gamma x~) - gamma.ncorr - 1/2 d^T G d + 1/2 Q_C(gamma) - 1/2 Q_Sigma(gamma)"""
    names, ARs, AEs, Am, Axt, dotd, Gv, x = X["names"], X["ARs"], X["AEs"], X["Am"], X["Axt"], X["dotd"], X["Gv"], X["x"]
    NB = X["NB"]
    nE = len(AEs)
    bar = {n: sum(r[n] for r in ARs) / NB for n in names}
    scale = lambda g, v: {n: float(g[i]) * v[n] for i, n in enumerate(names)}                   # noqa: E731
    q = lambda v: dotd(v, Gv(v))                                                                # noqa: E731
    rel = {}
    ones = torch.ones(nT, dtype=F64)
    old = {"A2": torch.cat([X["cst"] * ones, X["cst"] * X["gI_full"].detach().cpu()]),
           "A3": torch.cat([X["cst"] * ones, X["g1_full"].detach().cpu()])}
    for a, p in list(old.items()) + list(full.items()):
        al, ga = p[:nT], p[nT:]
        dbar = {n: -(float(al[i]) * Am[n] + float(ga[i]) * Axt[n]) for i, n in enumerate(names)}
        qc = sum(q(scale(ga, e)) for e in AEs) / (nE * (nE - 1))
        qs = sum(q(scale(ga, {n: r[n] - bar[n] for n in names})) for r in ARs) / (NB - 1)
        dd = -dotd(x, dbar) - float(ga @ ncorr) - 0.5 * q(dbar) + 0.5 * qc - 0.5 * qs
        rel[a] = abs(dd - D[a]) / max(abs(dd), abs(D[a]), 1e-300)
    return {"D_rel": rel, "D_rel_max": max(rel.values())}


def reading(rows, NB):
    """the contract's reading rule.  rows: per late state {k, c46 (mean, se), c54 (A5 - A4: mean, se), in4, in6s, pd}.
    A state whose full-data M is not positive definite counts for no side (Method 7, as D4's M2: A4's gains there are not a
    maximiser); fewer than 2 states left reads 'N', indeterminate.
    A: A4 - A6s > 0 beyond 2 SE with A4 and A6s inside the r_lin estimate on most batches, at >= 2 states.  Else C if A4 or
    A6s is outside on most batches at so many states that fewer than 2 are left to read; else B."""
    readable = [r for r in rows if r["pd"]]
    inside = [r for r in readable if r["in4"] > NB / 2 and r["in6s"] > NB / 2]
    hit = [r for r in inside if r["c46"][0] > 2 * r["c46"][1]]
    out = {"late_states": [r["k"] for r in rows], "not_pd": [r["k"] for r in rows if not r["pd"]],
           "inside": [r["k"] for r in inside], "resolved_above": [r["k"] for r in hit],
           "resolved_below": [r["k"] for r in inside if r["c46"][0] < -2 * r["c46"][1]], "equal_to_gains": None}
    if len(readable) < 2:
        out["outcome"] = "N"
    elif len(hit) >= 2:
        out["outcome"] = "A"
        out["equal_to_gains"] = bool(all(r["c54"][0] > -2 * r["c54"][1] for r in hit))       # A5 - A4 within 2 SE or above
    else:
        out["outcome"] = "B" if len(inside) >= 2 else "C"
    return out


TEXT = {"A": "A: the next design carries per-tensor derived weights on m-; next question, a predictable estimator of them",
        "B": "B: no per-tensor weight on m- is adopted; m- keeps weight 1 (one common scale)",
        "C": "C: not read; the step length, not the memory's form, is what was tested; next: the same arms under D4's cap",
        "N": "indeterminate: M not positive definite at so many states that fewer than 2 are left to read (none of A, B, C)"}


def outcome(states, late, log):
    """after every state passed its checks: the reading rule and the PREDICT keys, each on its own line, number last"""
    rows = []
    for k in late:
        m = states[str(k)]["m1"]
        con, sm = m["contrasts"], m["summary"]
        rows.append({"k": k, "c46": (con["A4-A6s"]["mean"], con["A4-A6s"]["se"]),
                     "c54": (-con["A4-A5"]["mean"], con["A4-A5"]["se"]), "in4": sm["A4"]["inside_r_lin_estimate"],
                     "in6s": sm["A6s"]["inside_r_lin_estimate"], "pd": m["M_min_eig_full"] > 0})
    out = reading(rows, states[str(late[0])]["m1"]["NB"])
    for k in sorted(int(s) for s in states):
        m = states[str(k)]["m1"]
        print("d42s_k%d = %.10g" % (k, m["contrasts"]["A4-A2s"]["mean"]), flush=True)
        print("d52s_k%d = %.10g" % (k, m["contrasts"]["A5-A2s"]["mean"]), flush=True)
        print("d46s_k%d = %.10g" % (k, m["contrasts"]["A4-A6s"]["mean"]), flush=True)
        print("alpha_k%d = %.10g" % (k, m["one_block"]["ratio"]), flush=True)
    log("D4.m1 OUTCOME %s; late states %s, M not positive definite at %s, A4 and A6s inside the r_lin estimate on most batches at %s, A4 - A6s above 2 SE at %s, "
        "below -2 SE at %s%s [oracle gains, 1 seed, CE, single-problem, preliminary; one step; nothing about a predictable gain "
        "or training]" % (TEXT[out["outcome"]], out["late_states"], out["not_pd"], out["inside"], out["resolved_above"], out["resolved_below"],
                          "" if out["equal_to_gains"] is None else "; A5 - A4 within 2 SE or above there (weights can equal the "
                          "gains): %s" % ("yes" if out["equal_to_gains"] else "no")))
    return out
