#!/usr/bin/env python
"""a1tasym_hi.py -- A1-T-asym higher-order confirming measurement (contract v2 section 5; derivation
theory/inbox/2026-11-28_2200_worker_A1-T-asym-derivation.md section 9).  MEASURE-ONLY.  Run by run_a1tasym_hi.sh.

7 points, 8 root tests along the saved 1a directions at theta_150 (float64): d_soap on D and F; start_lbmin, start_pcg2,
run_zero_chk1, run_d_soap_chk1, run_lbmin_chk1 on D.  One series per test to order YKMAX; every lower order from prefixes.
Checks: (i) the first 33 entries equal the saved 1a order-32 vector (rel 1e-12); (ii) non-dyadic scaling s = 1.1, 3 on the first
chunk of D along d_soap: |n_k(s d) / (s^k n_k(d)) - 1| <= 1e-9 (orders beyond the first violation are excluded from every fit);
(iii) rho_hat by E1 (rootR) and E2 at orders 24, 32, 48, 64, 96, 128.  Scored blind predictions: rule PR from YPRED.
Env (required): YOUT YIN YKMAX YPRED; optional YCHUNK (256), YSMOKE (0).  Mode --verify-inputs: md5 of the pilot tensors/
inputs against the pilot manifest (exit 0 / 3), nothing computed.
Smoke (YSMOKE=1): d_soap on D at order 32 (check i) and one chunk at YKMAX (time, peak memory); projects the full run.
  exit 5 if the projection exceeds 900 s; exit 6 if the peak GPU memory exceeds 60 GB (contract v2 section 5; note 6).
Every number: 1 seed (5), 1 state, preliminary.  Default dtype is left at float32 so the data draws equal the pilot's.
"""
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
T0 = time.time()
E = os.environ.get
IN = E("YIN")
TENSORS = ["theta_150", "d_soap", "start_lbmin", "start_pcg2", "run_zero_chk1", "run_d_soap_chk1", "run_lbmin_chk1"]
TESTS = [("d_soap", "D"), ("d_soap", "F"), ("start_lbmin", "D"), ("start_pcg2", "D"),
         ("run_zero_chk1", "D"), ("run_d_soap_chk1", "D"), ("run_lbmin_chk1", "D")]
TENSOR_OF = {"d_soap": "d_soap", "start_lbmin": "start_lbmin", "start_pcg2": "start_pcg2", "run_zero_chk1": "run_zero_chk1",
             "run_d_soap_chk1": "run_d_soap_chk1", "run_lbmin_chk1": "run_lbmin_chk1"}
ORDERS = [24, 32, 48, 64, 96, 128]
TOL_REPRO, TOL_SCALE, SCALES = 1e-12, 1e-9, (1.1, 3.0)
SEED_D, SEED_F, N_D, N_F = 31001, 31002, 1024, 2048
PROJ_MAX_S, MEM_MAX_GB = 900.0, 60.0


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def verify_inputs():
    man = json.load(open(os.path.join(IN, "results.json")))["manifest"]
    bad = []
    for t in TENSORS:
        rel = "tensors/%s.pt" % t
        got = md5(os.path.join(IN, rel))
        log("input %s md5 %s manifest %s" % (rel, got, man.get(rel)))
        if got != man.get(rel):
            bad.append(rel)
    for pt, st in TESTS:
        rel = "coeffs/%s_%s_K32_norms.npy" % (pt, st)
        got = md5(os.path.join(IN, rel))
        log("input %s md5 %s manifest %s" % (rel, got, man.get(rel)))
        if got != man.get(rel):
            bad.append(rel)
    log("VERIFY INPUTS %s %s" % ("OK" if not bad else "FAILED", bad or ""))
    return 0 if not bad else 3


if __name__ == "__main__" and "--verify-inputs" in sys.argv:
    sys.exit(verify_inputs())

for _v in ("YOUT", "YIN", "YKMAX", "YPRED"):
    if _v not in os.environ:
        sys.exit("a1tasym_hi.py: %s must be set" % _v)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import rootR  # noqa: E402
import a1tasym_check as ac  # noqa: E402

F64, DEV = torch.float64, ys.DEV
OUT, KMAX = E("YOUT"), int(E("YKMAX"))
CHUNK, SMOKE = int(E("YCHUNK", "256")), E("YSMOKE", "0") == "1"
os.makedirs(os.path.join(OUT, "coeffs"), exist_ok=True)
RES = {"labels": "1 seed (5), 1 state (theta_150), preliminary", "smoke": SMOKE, "settings": {"YKMAX": KMAX, "YCHUNK": CHUNK},
       "default_dtype": str(torch.get_default_dtype()), "series_dtype": "float64", "tests": {}, "flags": [], "timing": {}}


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if not f or not os.path.isabs(f) or not os.path.isfile(f):
            continue
        rp = os.path.realpath(f)
        if rp.startswith(HERE + os.sep):
            out[rp] = md5(rp)
    return out


def load_t(name):
    d = torch.load(os.path.join(IN, "tensors", name + ".pt"))
    return {k: v.to(DEV).to(F64) for k, v in d.items()}


def series_norms(th, u, x, k, chunks=None):
    """per-order 2-norms (orders 0..k) over x and per-(sequence, position) squared norms, float64"""
    sq = torch.zeros(k + 1, dtype=F64, device=DEV)
    per = []
    with torch.no_grad():
        for n_, i in enumerate(range(0, x.shape[0], CHUNK)):
            if chunks is not None and n_ >= chunks:
                break
            zs, _ = series.taylor(th, u, x[i:i + CHUNK], k)
            st = torch.stack([z.to(F64).pow(2).sum(-1) for z in zs])          # (k+1, chunk, T)
            sq += st.sum((1, 2))
            per.append(st.cpu())
            del zs, st
    return sq.sqrt().cpu().numpy(), torch.cat(per, 1).numpy()


def rhos(nk, kok):
    out = {}
    for K in ORDERS:
        if K <= min(kok, len(nk) - 1):
            out[str(K)] = {"E1": ac.rho_E1(nk[:K + 1]), "E2": ac.rho_E2(nk[:K + 1])}
    return out


def main():
    RES["imports_start"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    th = load_t("theta_150")
    gD = torch.Generator(device=DEV).manual_seed(SEED_D)
    xD, _ = ys.draw(N_D, gD)
    xF = None
    if not SMOKE:
        gF = torch.Generator(device=DEV).manual_seed(SEED_F)
        xF, _ = ys.draw(N_F, gF)
    log("data drawn: D %d (seed %d)%s; KMAX %d chunk %d smoke %s" % (N_D, SEED_D, "" if SMOKE else ", F %d (seed %d)" % (N_F, SEED_F),
        KMAX, CHUNK, SMOKE))
    preds = ac.all_predictions(ac.read_pred_inputs(E("YPRED")))
    RES["predictions"] = preds
    RES["pred_file_md5"] = md5(E("YPRED"))

    def repro(pt, st, nk):
        ref = np.load(os.path.join(IN, "coeffs", "%s_%s_K32_norms.npy" % (pt, st)))
        d = float(np.max(np.abs(nk[:33] - ref) / np.maximum(np.abs(ref), 1e-300)))
        if d > TOL_REPRO:
            RES["flags"].append("check (i) failed %s/%s: %.3e" % (pt, st, d))
        return d

    if SMOKE:
        d = load_t("d_soap")
        t = time.time(); nk32, _ = series_norms(th, d, xD, 32); t32 = time.time() - t
        RES["smoke_repro_d_soap_D"] = repro("d_soap", "D", nk32)
        t = time.time(); _, _ = series_norms(th, d, xD, KMAX, chunks=1); tch = time.time() - t
        peak = torch.cuda.max_memory_allocated() / 1e9 if DEV == "cuda" else float("nan")
        nch_D, nch_F = math.ceil(N_D / CHUNK), math.ceil(N_F / CHUNK)
        proj = tch * (6 * nch_D + nch_F + 1 + 2 * len(SCALES)) + 30
        RES["timing"].update({"order32_full_D_s": t32, "orderKMAX_one_chunk_s": tch, "projected_full_run_s": proj})
        RES["peak_gpu_GB"] = peak
        log("SMOKE: check (i) d_soap/D %.3e; one chunk at order %d: %.1f s; projected full run %.0f s; peak GPU %.2f GB" % (
            RES["smoke_repro_d_soap_D"], KMAX, tch, proj, peak))
        rc = 0
        if proj > PROJ_MAX_S:
            RES["flags"].append("STOP: projected %.0f s > %.0f s" % (proj, PROJ_MAX_S)); rc = 5
        if peak > MEM_MAX_GB:
            RES["flags"].append("STOP: peak %.1f GB > %.0f GB: halve YCHUNK and repeat the smoke" % (peak, MEM_MAX_GB)); rc = 6
        finish(rc)
        return

    # check (ii): non-dyadic scaling on the first chunk of D along d_soap
    d = load_t("d_soap")
    t = time.time()
    n1, _ = series_norms(th, d, xD, KMAX, chunks=1)
    kok, dev = KMAX, {}
    for s in SCALES:
        ns, _ = series_norms(th, {k: s * v for k, v in d.items()}, xD, KMAX, chunks=1)
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.abs(ns / (s ** np.arange(KMAX + 1) * n1) - 1)
        r = np.where(np.isfinite(r), r, np.inf)
        dev[str(s)] = r.tolist()
        badk = np.nonzero(r > TOL_SCALE)[0]
        if len(badk):
            kok = min(kok, int(badk[0]) - 1)
        log("check (ii) s=%g: max |n_k(sd)/(s^k n_k(d)) - 1| = %.3e (first k over %.0e: %s)" % (
            s, float(np.max(r)), TOL_SCALE, int(badk[0]) if len(badk) else "none"))
    RES["scaling_check"] = {"deviation": dev, "orders_used_up_to": kok, "tolerance": TOL_SCALE}
    RES["timing"]["scaling_check_s"] = time.time() - t
    if kok < KMAX:
        RES["flags"].append("orders above %d excluded from every fit (check ii)" % kok)

    hits_E1, hits_E2, n_E2 = 0, 0, 0
    for pt, st in TESTS:
        u = load_t(TENSOR_OF[pt])
        x = xD if st == "D" else xF
        t = time.time()
        nk, per = series_norms(th, u, x, KMAX)
        dt = time.time() - t
        fn = "%s_%s_K%d_norms.npy" % (pt, st, KMAX)
        np.save(os.path.join(OUT, "coeffs", fn), nk)
        np.save(os.path.join(OUT, "coeffs", "%s_%s_K%d_seqpos_sq.npy" % (pt, st, KMAX)), per)
        rc_i = repro(pt, st, nk)
        rr = rhos(nk, kok)
        prof = [ac.rho_E1(nk[:K + 1]) for K in range(32, min(kok, KMAX) + 1)]
        nonincr = all(prof[i + 1] <= prof[i] * (1 + 1e-3) for i in range(len(prof) - 1))
        kmax_used = max(int(K) for K in rr)
        stab = {K: {m: rr[K][m] / rr[str(kmax_used)][m] - 1 for m in ("E1", "E2")} for K in rr}
        key = "%s/%s" % (pt, st)
        pr = preds.get(key)
        score = {}
        if pr:
            for K in pr["E1"]:
                if K in rr:
                    e1 = abs(math.log(pr["E1"][K] / rr[K]["E1"]))
                    score[K] = {"E1_ln_err": e1, "E1_hit": e1 <= 0.01}
                    hits_E1 += e1 <= 0.01
                    if pr["scored_E2"]:
                        e2 = abs(math.log(pr["E2"][K] / rr[K]["E2"])) if np.isfinite(rr[K]["E2"]) else float("inf")
                        score[K].update({"E2_ln_err": e2, "E2_hit": e2 <= 0.01})
                        hits_E2 += e2 <= 0.01
                        n_E2 += 1
        RES["tests"][key] = {"norms_file": fn, "seconds": dt, "check_i_rel": rc_i, "rho": rr, "rho_E1_K32_to_max": prof,
                             "E1_nonincreasing_32_to_max": nonincr, "stability_vs_max_order": stab, "score": score}
        log("%-22s [%.1fs] check(i) %.2e  %s  nonincr %s" % (key, dt, rc_i, " ".join(
            "%s:E1 %.5g E2 %.5g" % (K, v["E1"], v["E2"]) for K, v in rr.items()), nonincr))
    RES["blind_score"] = {"E2_hits": hits_E2, "E2_of": n_E2, "E2_pass": hits_E2 >= 18 and n_E2 == 24,
                          "E1_hits": hits_E1, "E1_of": 28}
    log("BLIND SCORE: E2 %d of %d (pass at 18 of 24: %s); E1 %d of 28 (reported)" % (
        hits_E2, n_E2, RES["blind_score"]["E2_pass"], hits_E1))
    if DEV == "cuda":
        RES["peak_gpu_GB"] = torch.cuda.max_memory_allocated() / 1e9
    finish(0)


def finish(rc):
    RES["imports_end"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_end"].items()):
        log("import md5 %s  %s" % (h_, f_))
    if RES["imports_end"] != RES["imports_start"]:
        RES["flags"].append("IMPORTS CHANGED during the run"); rc = rc or 7
    RES["manifest"] = {os.path.join("coeffs", f_): md5(os.path.join(OUT, "coeffs", f_))
                       for f_ in sorted(os.listdir(os.path.join(OUT, "coeffs")))}
    RES["seconds"] = time.time() - T0
    json.dump(RES, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=str)
    log("flags: %s" % (RES["flags"] or "none"))
    log("DONE %.0fs exit %d" % (RES["seconds"], rc))
    sys.exit(rc)


if __name__ == "__main__":
    main()
