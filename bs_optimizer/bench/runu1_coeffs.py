#!/usr/bin/env python
"""runu1_coeffs.py -- RUN.u1 (contract theory/inbox/RUN.u1.md, md5 241859ed648fc78f09791ac84d4971cd): which term of the batch's
order-2 line model moves the scale on the pooled-gain direction u1 (MSE), and the sign of the same correction on a large set.

  runu1_coeffs.py STATES_DIR PARENT_PT OUT_DIR     (env: YDEV, YLOSS=mse, YSEED=5; RUNU1_SMOKE=1 for the CPU smoke)
    STATES_DIR = bso_MSEgap_B/mse_s5_gapB_states ; PARENT_PT = bso_LSORD/mse/lsord_mse.pt (eta_1, eta_2, eta_jvp, caps; C-des)

Objects (order 2 is a truncation and a design choice of the scale rule; nothing here is the best step or R; caps are the parent's
root-test ESTIMATES):
  z_j       Taylor coefficients (j = 0..2) of the outputs along u1 (series.taylor, float64)
  a_j, b_jl with r0 = the batch residual at theta and N = batch x positions: a_j = r0.z_j / N, b_jl = z_j.z_l / N (Theorem 2.6)
  identity  phi_2 - phi_1 = eta^2 a_2 + eta^3 b_12 + eta^4 b_22 / 2, derivative eta S(eta), S = 2 a_2 + 3 b_12 eta + 2 b_22 eta^2
  t1, t2, t3 = 2 a_2, 3 b_12 eta_1, 2 b_22 eta_1^2 ; phi_2'(eta_1) = a_1 + b_11 eta_1 + eta_1 S(eta_1)
  S_F       S with a_2, b_12, b_22 summed over all of F = 2048 sequences (seed 71900; a stand-in for the full data), read at the
            batch's eta_1.  It is the correction's sign, not F's own eta_2 - eta_1.
  changed   k = 60: batches with eta_2 < eta_1 ; k = 500: eta_2 > eta_1 ; k = 100, 300: eta_2 != eta_1 (readout only)
  deciding  per changed batch, the largest |t_i| among the terms with S's sign
  AGREE     fraction of changed batches with sign(S_F(eta_1)) = sign(S(eta_1)) ; 0.9 / 0.5 are conventions of this readout
Checks (any failure: INVESTIGATE, exit 8, nothing read): C1 oh1.line_min on the recomputed series (stored cap, LSORD's end-point and
same-step rules) returns the stored eta_1, eta_2 to 1e-5 x cap, every batch and state ; C2 the loss on F at theta + eta_1(batch 0) u1
reproduces the stored mean decrease to 1e-6 relative ; C3 every coefficient finite, PARENT_PT and state md5s as stated.
All checks of all states run before anything is printed from the readout.
RUNU1_SMOKE=1 (CPU only): first state, 2 batches, F 64, C3 only (CPU draws differ from the run's CUDA draws, so C1 and C2 are
computed and printed but not judged), no metric key.
"""
import json
import os
import statistics
import sys
import time

import torch

import lsord_onestep as L          # load_states, per_seq_loss, line_scale, TF32Off, constants; imports oh1 (device pin)
oh1, ys, series = L.oh1, L.ys, L.series
DEV, LOSS, B = L.DEV, L.LOSS, L.B
SMOKE = os.environ.get("RUNU1_SMOKE", "") == "1"
NB, NF = (2, 64) if SMOKE else (L.NB, L.NF)
PARENT_MD5 = "be6b7aff1df042f01b402faa5153959a"
DIRN = "u1"
RESOLVED = {60: -1, 500: 1}        # sign of eta_2 - eta_1 that defines the changed set
A_MIN, B_MAX = 0.9, 0.5
C1_TOL, C2_TOL = 1e-5, 1e-6
NAMES = ("a1", "a2", "b11", "b12", "b22")


def sums(p64, u64, x, y):
    """-> (raw sums of the five coefficients, N = sequences x positions, the order-2 output series)"""
    with torch.no_grad():
        zs, _ = series.taylor(p64, u64, x, 2)
    r0 = oh1.resid0(zs[0], y)
    z1, z2 = zs[1], zs[2]
    s = dict(a1=(r0 * z1).sum(), a2=(r0 * z2).sum(), b11=(z1 * z1).sum(), b12=(z1 * z2).sum(), b22=(z2 * z2).sum())
    return {n: float(v) for n, v in s.items()}, zs[0].shape[0] * zs[0].shape[1], zs


def run_state(st, P, bats, XF, YF):
    """coefficients per batch and on F, checks C1-C3 at one state"""
    k, names = st["k"], st["names"]
    p64 = {nm: st["theta"][nm].double() for nm in names}
    u64 = {nm: st["dirs"][DIRN][nm].double() for nm in names}
    R = P["raw"]["k%d_%s" % (k, DIRN)]
    eta1, eta2, etaj = (list(R["eta"]["Cdes"][a][:NB]) for a in ("L1", "L2", "jvp"))
    top = list(R["top"]["Cdes"][:NB])
    C = {n: [] for n in NAMES}
    worst, bad = 0.0, []
    for b, (xb, yb) in enumerate(bats):
        s, N, zs = sums(p64, u64, xb, yb)
        for n in NAMES:
            C[n].append(L.fin(s[n] / N, "%s k=%d b=%d" % (n, k, b)))
        e1 = L.line_scale(zs, yb, 1, top[b])
        e2 = L.line_scale(zs, yb, 2, top[b])
        if abs(e2 - e1) <= L.SNAP * top[b]:
            e2 = e1
        d = max(abs(e1 - eta1[b]), abs(e2 - eta2[b])) / top[b]
        worst = max(worst, d)
        if not d <= C1_TOL:
            bad.append((b, e1, eta1[b], e2, eta2[b]))
    print("C1 k=%d: recomputed eta_1, eta_2 against stored on %d batches: max |diff| / cap %.3g%s"
          % (k, NB, worst, " (smoke: other draws, not judged)" if SMOKE else ""), flush=True)
    if bad and not SMOKE:
        L.stop("C1 k=%d: %d batches not reproduced; first (b, eta_1, stored, eta_2, stored) = %s" % (k, len(bad), bad[0]))
    L0 = L.per_seq_loss(p64, XF, YF)
    L1 = L.per_seq_loss({nm: p64[nm] + eta1[0] * u64[nm] for nm in names}, XF, YF)
    got = L.fin(float((L0 - L1).mean()), "decrease on F k=%d" % k)
    stored = float(R["D"]["Cdes"]["L1"][0][:NF].mean())
    print("C2 k=%d: mean decrease on F at batch 0's eta_1 %.10g stored %.10g (rel %.3g)%s"
          % (k, got, stored, L.rel(got, stored), " (smoke: other draws, not judged)" if SMOKE else ""), flush=True)
    if not SMOKE and not L.rel(got, stored) <= C2_TOL:
        L.stop("C2 k=%d: the stored mean decrease on F is not reproduced" % k)
    tot, ntot = {n: 0.0 for n in NAMES}, 0
    for c0 in range(0, NF, B):
        s, N, _ = sums(p64, u64, XF[c0:c0 + B], YF[c0:c0 + B])
        ntot += N
        for n in NAMES:
            tot[n] += s[n]
    CF = {n: L.fin(tot[n] / ntot, "%s^F k=%d" % (n, k)) for n in NAMES}
    print("C3 k=%d: %d batch and %d F coefficients finite" % (k, NB * len(NAMES), len(NAMES)), flush=True)
    return dict(k=k, batch=C, F=CF, eta1=eta1, eta2=eta2, eta_jvp=etaj, top=top)


def sign(x):
    return (x > 0) - (x < 0)


def readout(r):
    """per batch t1..t3, S, S_F, phi_2'(eta_1) and the state's table"""
    k, C, CF = r["k"], r["batch"], r["F"]
    nb = len(r["eta1"])
    t = {n: [] for n in ("t1", "t2", "t3", "S", "S_F", "dphi2", "dphi1")}
    for b in range(nb):
        e = r["eta1"][b]
        t1, t2, t3 = 2 * C["a2"][b], 3 * C["b12"][b] * e, 2 * C["b22"][b] * e * e
        S = t1 + t2 + t3
        d1 = C["a1"][b] + C["b11"][b] * e
        for n, v in (("t1", t1), ("t2", t2), ("t3", t3), ("S", S), ("S_F", 2 * CF["a2"] + 3 * CF["b12"] * e + 2 * CF["b22"] * e * e),
                     ("dphi1", d1), ("dphi2", d1 + e * S)):
            t[n].append(v)
    move = [sign(r["eta2"][b] - r["eta1"][b]) for b in range(nb)]
    want = RESOLVED.get(k)
    ch = [b for b in range(nb) if (move[b] == want if want is not None else move[b] != 0)]
    T = dict(k=k, resolved=want is not None, n_changed=len(ch), n_shorter=move.count(-1), n_longer=move.count(1), n_same=move.count(0),
             sign_agrees_slope=sum(move[b] == -sign(t["dphi2"][b]) for b in ch))
    count, ratios, s0 = dict(t1=0, t2=0, t3=0), dict(t1=[], t2=[], t3=[]), 0
    for b in ch:
        S = t["S"][b]
        if S == 0:
            s0 += 1
            continue
        same = [n for n in ("t1", "t2", "t3") if sign(t[n][b]) == sign(S)]
        count[max(same, key=lambda n: abs(t[n][b]))] += 1
        for n in ratios:
            ratios[n].append(t[n][b] / S)
    T.update(deciding=count, S_zero=s0, median_ratio={n: statistics.median(v) if v else None for n, v in ratios.items()},
             t1frac=count["t1"] / len(ch) if ch else None,
             t3share=statistics.median([abs(x) for x in ratios["t3"]]) if ratios["t3"] else None,
             agree=sum(sign(t["S_F"][b]) == sign(t["S"][b]) for b in ch) / len(ch) if ch else None,
             F={n: CF[n] for n in NAMES},
             batch_mean={n: statistics.fmean(C[n]) for n in NAMES},
             batch_sd={n: statistics.stdev(C[n]) for n in NAMES})
    return T, t


def show(T, metrics):
    k = T["k"]
    print("STATE k=%d dir %s (%s): n changed %d ; eta_2 < eta_1 %d, > %d, same %d ; sign(eta_2 - eta_1) = -sign(phi_2'(eta_1)) on %d "
          "of the changed" % (k, DIRN, "resolved state" if T["resolved"] else "readout only", T["n_changed"], T["n_shorter"],
                              T["n_longer"], T["n_same"], T["sign_agrees_slope"]))
    med = T["median_ratio"]
    print("  deciding term over the changed batches: t1 %d t2 %d t3 %d (S = 0: %d) ; median t_i/S: %s"
          % (T["deciding"]["t1"], T["deciding"]["t2"], T["deciding"]["t3"], T["S_zero"],
             " ".join("%s %s" % (n, "none" if v is None else "%.4g" % v) for n, v in med.items())))
    print("  F against the batches: " + " ; ".join("%s^F %.6g (batch mean %.6g, sd %.4g)" % (n, T["F"][n], T["batch_mean"][n],
                                                                                             T["batch_sd"][n])
                                                  for n in ("a2", "b12", "b22")), flush=True)
    if not metrics:
        return
    if not T["n_changed"]:
        print("  no changed batch: no fraction is read at this state")
        return
    if k == 500:
        print("T1FRAC k=500: %.6g" % T["t1frac"])
        if T["t3share"] is not None:
            print("T3SHARE k=500: %.6g" % T["t3share"])
    print("AGREE k=%d: %.6g" % (k, T["agree"]))
    if T["resolved"]:
        v = "A (the large set's correction has the batch's sign)" if T["agree"] >= A_MIN else \
            "B (the sign is the batch sample's)" if T["agree"] <= B_MAX else "mixed (changes no decision)"
        print("READING k=%d (readout conventions %.1f / %.1f): %s" % (k, A_MIN, B_MAX, v))


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sdir, parent, odir = sys.argv[1:]
    if L.SMOKE:
        sys.exit("runu1_coeffs.py: STOP: LSORD_SMOKE must be unset (it changes the imported constants)")
    if SMOKE and DEV != "cpu":
        sys.exit("runu1_coeffs.py: STOP: RUNU1_SMOKE=1 is for the CPU smoke only (YDEV=cpu)")
    if ys.SEED != 5 or B != 32 or oh1.T != 32 or LOSS != "mse":
        sys.exit("runu1_coeffs.py: STOP: the contract's setting is YLOSS=mse, YSEED=5, B=32, T=32")
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("runu1_coeffs.py: STOP: %s exists and is not empty; never overwritten" % odir)
    torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))
    t0 = time.time()
    print("PROVENANCE runu1_coeffs.py md5 %s ; lsord_onestep.py md5 %s ; oh1.py md5 %s ; series.py md5 %s" % (
        L.md5f(os.path.abspath(__file__)), L.md5f(L.__file__), L.md5f(oh1.__file__), L.md5f(series.__file__)))
    print("CONFIG loss %s seed %d device %s ; batches %d x %d (seeds %d..) ; F %d (seed %d) ; line order 2 ; smoke %s"
          % (LOSS, ys.SEED, DEV, NB, B, L.SEED_B0, NF, L.SEED_F, SMOKE), flush=True)
    if L.md5f(parent) != PARENT_MD5:
        L.stop("C3 %s md5 is not %s" % (parent, PARENT_MD5))
    P = torch.load(parent, map_location="cpu", weights_only=False)
    meta = P["meta"]
    if (meta["loss"], meta["seed"], meta["smoke"], meta["batches"], meta["F"]) != ("mse", 5, False, L.NB, L.NF):
        L.stop("C3 parent run has another setting: %s" % {n: meta[n] for n in ("loss", "seed", "smoke", "batches", "F")})
    states = L.load_states(sdir)[:1 if SMOKE else None]
    for st in states:
        print("STATE FILE %s md5 %s" % (st["file"], st["md5"]))
        if st["md5"] != meta["states"].get(st["file"]):
            L.stop("C3 state %s is not the parent run's file" % st["file"])
    with L.TF32Off():
        XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(L.SEED_F))
        bats = [ys.draw(B, torch.Generator(device=DEV).manual_seed(L.SEED_B0 + j)) for j in range(NB)]
    res = [run_state(st, P, bats, XF, YF) for st in states]        # every check of every state before any readout
    os.makedirs(odir, exist_ok=True)
    tables, per = [], {}
    for r in res:
        T, t = readout(r)
        show(T, not SMOKE)
        tables.append(T)
        per[r["k"]] = dict(r, **t)
    out = dict(meta=dict(loss=LOSS, seed=ys.SEED, smoke=SMOKE, batches=NB, F=NF, dir=DIRN, parent_md5=PARENT_MD5,
                         states={st["file"]: st["md5"] for st in states}, code=L.md5f(os.path.abspath(__file__)),
                         labels="seed 5 only: preliminary ; post hoc direction choice ; caps are root-test ESTIMATES, never R ; "
                                "order 2 is a truncation of the scale rule ; one step only ; F is a stand-in for the full data"))
    pt = os.path.join(odir, "runu1_%s.pt" % LOSS)
    torch.save(dict(out, states=per), pt)
    with open(os.path.join(odir, "runu1_%s.json" % LOSS), "w") as fh:
        json.dump(dict(out, tables=tables), fh)
    print("SAVE %s md5 %s ; wall %.0fs" % (pt, L.md5f(pt), time.time() - t0))
    print("RUNU1 OK %s: %d states%s ; 1 seed, preliminary" % (LOSS, len(states), " (smoke: C3 only, no reading)" if SMOKE else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
