#!/usr/bin/env python
"""d4_ownscale.py -- D4MSE.m1 (contract bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md): D4MSE's arms A2 (pooled gain g*_I)
and A3 (curvature-weighted coupled gain), each also at its OWN batch line scale s_b on set D; real loss on set A.

  d4_ownscale.py REPLAY ONESTEP OUT
      REPLAY  the D4MSE replay directory (results.json manifest, states/state_k<k>.pt)
      ONESTEP the D4MSE one-step directory (results.json: per batch and arm g, phi1, dGd, dec, r_lin; c*, sets, jk)
      OUT     new directory

Objects (contract "Object"):
  d_b(s) = -s G~+ [(1 - g_b) m- + g_b x^_b], g_b = results.json states[k].arms[X][b].g (per tensor, as D4MSE formed them);
           G~+ and m- rebuilt from the state with d4_onestep.py's operator (one_state L1112-L1117, repeated verbatim below).
  s_b,X  = c* . (-mean_b xd_b) / (mean_b dGd_b), xd_b = phi1_b - 1/2 dGd_b, from arm X's records (theory/THEORY.md L518-L528):
           x.d_b(s) = (s/c*) xd_b and d_b(s)^T G d_b(s) = (s/c*)^2 dGd_b.  No product with G is formed here.
  arms   A2, A3 at c* (check), A2s, A3s at s_b,A2 and s_b,A3.
Check (contract Method 4, R-H1b): every per-batch decrease of A2 and A3 at c* equals results.json's `dec` within
max(1e-6 nat, 1e-4 relative) at every state; otherwise a column-0 INVESTIGATE line, exit 2, and nothing is read.
Rule (Method 6): per state D_n = A2s's decrease (E12 crossed SE; resolved: >= 2 SE and >= 1e-4 [placeholder], printed with and
without the floor); z' = (loss_A2s - loss_A3s) - 0.2 (L0 - loss_A2s); '5W ahead' if >= 2 SE, 'not ahead' if <= -2 SE, else
indeterminate.  The side is read twice, with SE(z') and with sqrt(SE(z')^2 + Var_jk at c*) (results.json jk; a proxy, not proved
to be an upper bound); a state where the two differ is indeterminate.  The E12 SE is conditional on D (targets, gains, s_b).
r_lin(s_b) = r_lin(c*) . s_b/c* (linearised rates are homogeneous in the step); a batch with r_lin(s_b) >= 1 is 'left R or
unclassified', counted, never dropped.
Env: as d4_onestep.py (YDEV required, YLOSS=mse, YSEED=5; smoke: YD4SMOKE=1 with the tiny-model variables).
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import d4_onestep as d4  # noqa: E402  (checks YDEV, the device and, outside a smoke, the contract's model constants)
import torch  # noqa: E402

ys, sg, soap_rot, DEV, F64, log = d4.ys, d4.sg, d4.soap_rot, d4.DEV, d4.F64, d4.log
if not d4.MSE:
    sys.exit("d4_ownscale.py: D4MSE.m1 is squared error: YLOSS must be mse")

ARMS = (("A2", "A2"), ("A3", "A3"), ("A2s", "A2"), ("A3s", "A3"))       # (arm here, D4MSE arm whose gains it has)
DEC_ABS, DEC_REL = 1e-6, 1e-4                                            # contract Method 4
RULE_STATES = tuple(d4.STATES) if d4.SMOKE else d4.RULE_STATES           # smoke: the tiny states exercise the rule's path
LABEL = ("1 seed (5), squared error, single problem (synthetic bench), 4 states of one trajectory (3 late), oracle-quantity "
         "one-step readings, preliminary; nothing about training, the best step or R; no ranking of optimizers is read")


def build_sets():
    """D4MSE's A and 64 batches, redrawn as d4_onestep.py cmd_onestep draws them (TF32 off); returns (sets, info)"""
    torch.backends.cuda.matmul.allow_tf32 = False
    with d4.tf32_off():
        A = ys.draw(d4.NA, torch.Generator(device=DEV).manual_seed(d4.SEED_A))
    B, bm = [], hashlib.md5()
    with d4.tf32_off():
        for b in range(d4.NB):
            xb, yb = ys.draw(d4.BSZ, torch.Generator(device=DEV).manual_seed(d4.SEED_B0 + b))
            B.append((xb, yb))
            bm.update(d4.md5t(xb).encode())
            bm.update(d4.md5t(yb).encode())
    return {"A": A, "B": B}, {"A": {"x_md5": d4.md5t(A[0]), "y_md5": d4.md5t(A[1])}, "batches": {"md5_of_md5s": bm.hexdigest()}}


def set_mismatch(info, rec):
    """the md5s of A and of the batches against D4MSE's results.json `sets`: list of differences"""
    out = []
    for nm, key in (("A", "x_md5"), ("A", "y_md5"), ("batches", "md5_of_md5s")):
        if info[nm][key] != rec[nm][key]:
            out.append("%s.%s got %s want %s" % (nm, key, info[nm][key], rec[nm][key]))
    return out


def state_parts(S):
    """theta (float64), G~+ and m- from a saved state: d4_onestep.py one_state L1106-L1117, verbatim in substance"""
    names = S["names"]
    th64 = d4.to64({n: S["theta"][n].to(DEV) for n in names})
    st = {n: S["state"][n] for n in names}
    Q64 = {n: [q.to(DEV).to(F64) if len(q) else [] for q in st[n]["Q"]] for n in names}
    den = {n: st[n]["exp_avg_sq"].to(DEV).to(F64).sqrt() + 1e-8 for n in names}

    def Aop(v):
        return {n: sg.soap_back(soap_rot(v[n], Q64[n]) / den[n], Q64[n]) for n in names}
    m = {n: sg.soap_back(st[n]["exp_avg"].to(DEV).to(F64), Q64[n]) for n in names}
    return names, th64, Aop, m


def step(names, s, g, Am, AR):
    """d_b(s) = -s [(1 - g) G~+ m- + g G~+ x^_b], g per tensor (d4_onestep.py one_state L1380)"""
    return {n: -s * ((1 - g[i]) * Am[n] + g[i] * AR[n]) for i, n in enumerate(names)}


def own_scale(rows, cst):
    """rows = results.json states[k].arms[X].  Returns r = s_b/c*, s_b, and Phi_1 on D (batch mean) at s_b and at c*"""
    nb = len(rows)
    xd = sum(r["phi1"] - 0.5 * r["dGd"] for r in rows) / nb
    dGd = sum(r["dGd"] for r in rows) / nb
    r = -xd / dGd if dGd > 0 else float("nan")
    return {"r": r, "s_b": r * cst, "mean_xd_cstar": xd, "mean_dGd_cstar": dGd,
            "phi1_s_b": r * xd + 0.5 * r * r * dGd, "phi1_cstar": xd + 0.5 * dGd}


def rlin_count(rows, r):
    """r_lin(s_b) = r_lin(c*) . s_b/c*: (batches with r_lin < 1, largest)"""
    v = [r * row["r_lin"] for row in rows]
    return sum(1 for a in v if a < 1), max(v), [b for b, a in enumerate(v) if not a < 1]


def state_verdict(L0, L, var_jk, m_min_eig):
    """L0 (NA,), L (4, NB, NA) in ARMS order: the decreases, the paired contrasts and the rule of Method 6 for one state"""
    e = d4.e12_crossed
    L0c = L0[None, :]
    LA2, LA3, LA2s, LA3s = L[0], L[1], L[2], L[3]
    dec = {"A2": e(L0c - LA2), "A3": e(L0c - LA3), "A2s": e(L0c - LA2s), "A3s": e(L0c - LA3s)}
    con = {"A3s_minus_A2s": e(LA2s - LA3s), "A2s_minus_A2": e(LA2 - LA2s), "A3s_minus_A3": e(LA3 - LA3s)}
    res, res_nf = d4.e12_resolve(dec["A2s"]), d4.e12_resolve(dec["A2s"], 0.0)
    zp = e((LA2s - LA3s) - d4.RULE_FRAC * (L0c - LA2s))
    se_p = math.sqrt(zp["se"] ** 2 + var_jk)
    side1 = d4.e12_side(zp)
    side2 = d4.e12_side({"mean": zp["mean"], "se": se_p})
    side = side1 if side1 == side2 else "indeterminate"
    if not (m_min_eig > 0):
        side = d4.NPD_SIDE
    return {"dec": dec, "contrast": con, "resolvability": res, "resolvability_without_floor": res_nf, "zprime": zp,
            "var_jk_cstar": var_jk, "se_proxy": se_p, "side_se": side1, "side_proxy": side2, "side": side,
            "state_outcome": d4.state_reading(res, side, res_nf)}


def outcome_of(states, rule_states):
    """contract 'What each outcome changes': counts over the late states"""
    nahead = sum(states[str(k)]["state_outcome"] == "5W ahead" for k in rule_states)
    nnot = sum(states[str(k)]["state_outcome"] == "not ahead" for k in rule_states)
    if nahead >= 2:
        o = "5W ahead at >= 2 of the late states: a squared-error design question for the weighted target; no training run"
    elif nnot >= 2:
        o = ("not ahead at >= 2 of the late states: the pooled target stays the next derived design's default on squared error, "
             "at each arm's own scale; the weighted target is not closed")
    else:
        o = "undecided (recorded with the per-state numbers)"
    return {"n_5W_ahead": nahead, "n_not_ahead": nnot, "outcome": o, "late_states": list(rule_states)}


def stop(out, R, msg):
    print(msg, flush=True)
    R["stop"] = msg
    d4.write_json(os.path.join(out, "results.json"), R)
    log("stopped (exit 2); nothing is read; record in %s" % os.path.join(out, "results.json"))
    sys.exit(2)


def run(rdir, odir, out):
    if os.path.exists(os.path.join(out, "results.json")):
        sys.exit("d4_ownscale.py: %s already holds a results.json; use a new OUT" % out)
    os.makedirs(out, exist_ok=True)
    rj_r = json.load(open(os.path.join(rdir, "results.json")))
    rj_o = json.load(open(os.path.join(odir, "results.json")))
    mode = "smoke" if d4.SMOKE else "full"
    if rj_r.get("mode") != mode or rj_o.get("mode") != mode or not rj_o.get("complete"):
        sys.exit("d4_ownscale.py: the replay and one-step records must be complete and of mode %s" % mode)
    if rj_o.get("states_results_md5") != d4.md5f(os.path.join(rdir, "results.json")):
        sys.exit("d4_ownscale.py: %s was not run on the replay %s" % (odir, rdir))
    if sorted(int(k) for k in rj_o["states"]) != d4.STATES:
        sys.exit("d4_ownscale.py: recorded states %s, need %s" % (sorted(rj_o["states"]), d4.STATES))
    for f, want in rj_r["manifest"].items():
        if d4.md5f(os.path.join(rdir, f)) != want:
            sys.exit("d4_ownscale.py: %s md5 is not the manifest's %s" % (f, want))
    R = {"script": "d4_ownscale.py", "labels": LABEL, "mode": mode, "contract_md5": os.environ.get("YCONMD5", ""),
         "replay_dir": rdir, "onestep_dir": odir, "onestep_results_md5": d4.md5f(os.path.join(odir, "results.json")),
         "torch": torch.__version__, "device": DEV, "complete": False}
    log("D4MSE.m1: records %s (md5 %s); %s" % (os.path.join(odir, "results.json"), R["onestep_results_md5"], LABEL))
    sets, info = build_sets()
    R["sets"] = info
    bad = set_mismatch(info, rj_o["sets"])
    if bad:
        stop(out, R, "POOL MD5 MISMATCH: redrawn sets differ from D4MSE's: %s INVESTIGATE" % "; ".join(bad))
    log("SETS OK: A x %s y %s; batches md5-of-md5s %s (as D4MSE)"
        % (info["A"]["x_md5"], info["A"]["y_md5"], info["batches"]["md5_of_md5s"]))
    xA, yA = sets["A"]
    data, check = {}, {}
    # ---- every state is computed and checked before anything is read (Method 4)
    for k in d4.STATES:
        rec = rj_o["states"][str(k)]
        cst = rec["cstar"]["cstar"]
        S = torch.load(os.path.join(rdir, "states", "state_k%d.pt" % k), map_location=DEV)
        names, th64, Aop, m = state_parts(S)
        if names != rec["targets"]["names"]:
            stop(out, R, "INVESTIGATE: k=%d tensor names differ from the records'" % k)
        scale = {X: own_scale(rec["arms"][X], cst) for X in ("A2", "A3")}
        for X, sc in scale.items():
            if not (d4.finite(sc["r"]) and sc["r"] > 0):
                stop(out, R, "INVESTIGATE: k=%d s_b of %s is not a positive finite scale (s_b/c* %r)" % (k, X, sc["r"]))
        Am = Aop(m)
        L0s = d4.seq_ce(th64, xA, yA).to(F64).cpu()
        L0 = float(L0s.mean())
        perseq = torch.empty(len(ARMS), d4.NB, d4.NA, dtype=F64)
        worst_abs, worst_rel, nbad = 0.0, 0.0, []
        for b in range(d4.NB):
            AR = Aop(sg.grad_on(th64, *sets["B"][b]))
            d4.FL["grad"] += 3 * d4.FT * d4.BSZ
            for i, (tag, X) in enumerate(ARMS):
                s = cst if tag == X else scale[X]["s_b"]
                row = rec["arms"][X][b]
                if row["b"] != b:
                    stop(out, R, "INVESTIGATE: k=%d arm %s record %d is batch %r" % (k, X, b, row["b"]))
                d = step(names, s, row["g"], Am, AR)
                Ls = d4.seq_ce({n: th64[n] + d[n] for n in names}, xA, yA).to(F64).cpu()
                perseq[i, b] = Ls
                if tag == X:                                             # the c* arms: Method 4
                    diff = abs((L0 - float(Ls.mean())) - row["dec"])
                    rel = diff / abs(row["dec"]) if row["dec"] != 0 else float("inf")
                    worst_abs, worst_rel = max(worst_abs, diff), max(worst_rel, min(rel, 1e300))
                    if not diff <= max(DEC_ABS, DEC_REL * abs(row["dec"])):
                        nbad.append((X, b, L0 - float(Ls.mean()), row["dec"]))
        nnf = int((~torch.isfinite(perseq)).sum())
        check[str(k)] = {"max_abs_diff": worst_abs, "max_rel_diff": worst_rel, "n_outside": len(nbad), "first": nbad[:4],
                         "L0": L0, "L0_recorded": rec["L0_A"]}
        R["check"] = check
        if nbad:
            stop(out, R, "INVESTIGATE: k=%d %d of %d per-batch decreases at c* differ from D4MSE's `dec` beyond max(%g, %g rel); "
                         "first (arm, batch, got, recorded) %s" % (k, len(nbad), 2 * d4.NB, DEC_ABS, DEC_REL, nbad[:4]))
        if nnf:
            stop(out, R, "NONFINITE %d: k=%d per-sequence losses (r_lin(c*) in the records; class: left R or unclassified unless "
                         "shown inside)" % (nnf, k))
        log("CHECK1 k=%d: the %d per-batch decreases of A2 and A3 at c* reproduce D4MSE's (max |diff| %.3g, max rel %.3g) -> ok"
            % (k, 2 * d4.NB, worst_abs, worst_rel))
        data[k] = {"L0s": L0s, "perseq": perseq, "scale": scale, "cstar": cst}
    log("CHECK1 passed at %d of %d states: reading" % (len(data), len(d4.STATES)))
    R["states"] = {}
    for k in d4.STATES:
        rec, D = rj_o["states"][str(k)], data[k]
        v = state_verdict(D["L0s"], D["perseq"], rec["jk"]["Delta"]["var"], rec["targets"]["M_min_eigenvalue"])
        sc, cst = D["scale"], D["cstar"]
        rl = {X: rlin_count(rec["arms"][X], sc[X]["r"]) for X in ("A2", "A3")}
        inrule = k in RULE_STATES
        capset = bool(rec["cstar"]["cap_set"])                   # the c* arms of a capped state (CHARTER: labelled)
        v.update({"in_rule": inrule, "cstar": cst, "cstar_cap_set": capset, "scale": sc,
                  "r_lin_s_b": {X: {"inside": rl[X][0], "left_R_or_unclassified": d4.NB - rl[X][0], "max": rl[X][1],
                                      "batches_left_R_or_unclassified": rl[X][2]}
                                for X in rl}})
        pf = os.path.join(out, "perseq_k%d.pt" % k)
        torch.save({"k": k, "perseq": D["perseq"], "L0s": D["L0s"], "order": "arm (A2, A3, A2s, A3s) x batch x sequence of A"}, pf)
        v["perseq_file"] = {"path": pf, "md5": d4.md5f(pf)}
        R["states"][str(k)] = v
        tail = "" if inrule else " (reported, not in the rule)"
        for X in ("A2", "A3"):
            log("SCALE k=%d %s: s_b %.6g, s_b/c* %.4f (c* %.6g%s); Phi_1 on D at s_b %.6g, at c* %.6g (arithmetic on the records); "
                "r_lin(s_b) < 1 in %d of %d batches, largest %.3g; %d batches left R or unclassified"
                % (k, X, sc[X]["s_b"], sc[X]["r"], cst, (", " + d4.CAPLAB) if capset else "", sc[X]["phi1_s_b"], sc[X]["phi1_cstar"], rl[X][0], d4.NB, rl[X][1],
                   d4.NB - rl[X][0]))
        for X in ("A2", "A3", "A2s", "A3s"):
            q = v["dec"][X]
            print("  %s_DEC k=%d: %.6g (E12 crossed SE %.3g)" % (X.upper(), k, q["mean"], q["se"]), flush=True)
        for nm, q in v["contrast"].items():
            print("  %s k=%d: %.6g (E12 crossed SE %.3g = batch %.3g (+) sequence %.3g; conditional on D)"
                  % (nm.upper(), k, q["mean"], q["se"], q["se_batch_part"], q["se_seq_part"]), flush=True)
        log("RULE k=%d%s: A2s's decrease %.6g (SE %.3g): with floor 1e-4 [placeholder] %s, without floor %s; z' mean %.6g, SE(z') "
            "%.3g -> %s; with Var_jk at c* (%.4g) SE %.3g -> %s; state: %s; batches left R or unclassified at s_b: A2 %d, A3 %d of %d"
            % (k, tail, v["dec"]["A2s"]["mean"], v["dec"]["A2s"]["se"], v["resolvability"], v["resolvability_without_floor"],
               v["zprime"]["mean"], v["zprime"]["se"], v["side_se"], v["var_jk_cstar"], v["se_proxy"], v["side_proxy"],
               v["state_outcome"], d4.NB - rl["A2"][0], d4.NB - rl["A3"][0], d4.NB))
    R["rule"] = outcome_of(R["states"], [k for k in RULE_STATES if k in d4.STATES])
    k5 = 500 if 500 in d4.STATES else d4.STATES[-1]
    q = R["states"][str(k5)]["dec"]["A2s"]
    log("K500: A2's decrease at its own scale s_b at k=%d: %.6g (SE %.3g) -> %s" % (k5, q["mean"], q["se"],
                                                                               R["states"][str(k5)]["resolvability"]))
    log("RULE OUTCOME (late states: %d '5W ahead', %d 'not ahead', of %d): %s [%s; the decision is the active role's]"
        % (R["rule"]["n_5W_ahead"], R["rule"]["n_not_ahead"], len(R["rule"]["late_states"]), R["rule"]["outcome"], LABEL))
    R["flops"] = d4.flops_out()
    R["complete"] = True
    d4.write_json(os.path.join(out, "results.json"), R)
    log("FLOPS %.4g (%.0f F); peak GPU memory allocated by torch %s MiB; results %s md5 %s"
        % (R["flops"]["total_flops"], R["flops"]["total_F"],
           d4.fmt(torch.cuda.max_memory_allocated() / 2 ** 20) if DEV == "cuda" else "(cpu: not measured)",
           os.path.join(out, "results.json"), d4.md5f(os.path.join(out, "results.json"))))
    print("D4OWN SCRIPT DONE", flush=True)
    return 0


def main():
    a = sys.argv[1:]
    log("d4_ownscale.py md5 %s ; mode %s ; device %s ; states %s" % (d4.md5f(os.path.realpath(__file__)),
                                                                     "smoke" if d4.SMOKE else "full", DEV, d4.STATES))
    for mod in [d4, ys, d4.series, d4.rootR, sg, sg.bso, sys.modules["diag"], sys.modules["soap"]]:
        log("import md5 %s  %s" % (d4.md5f(mod.__file__), os.path.realpath(mod.__file__)))
    if len(a) != 3:
        sys.exit(__doc__)
    return run(*a)


if __name__ == "__main__":
    sys.exit(main())
