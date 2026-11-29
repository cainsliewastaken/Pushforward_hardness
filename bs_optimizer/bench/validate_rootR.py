#!/usr/bin/env python
"""validate_rootR.py -- validation of the radii of an a1s1a.py run, in its own process (contract v5 "The root test", V4-A).
Usage: validate_rootR.py $YOUT     (run by run_a1s1a.sh after a1s1a.py exits 0)
  1. md5 of every coeffs/ file against results.json's manifest;
  2. BEFORE importing tf_check.py: rootR.radius_from_norms on every saved norm vector (prefix of length order+1 for each saved
     rho_hat [C1]) and rootR.radius on the full array, under the run's default dtype;
  3. import tf_check.py (md5 pinned by the wrapper);
  4. tf_check.radius on the full array and on each saved norm vector, passed as a (K, 1) array;
  5. agreement to 1e-10 relative (inf with inf) of radius with the rho_hat SAVED BY THE RUN and with step 2;
  6. full-array norm vector vs the saved norm vector of that point: 1e-12 relative [C2].
Prints VALIDATION PASSED or VALIDATION FAILED; exit code 0 / 1.  No radius of the run is accepted unless it passes.
"""
import hashlib
import json
import math
import os
import sys

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
TF_DIR = os.path.realpath(os.path.expanduser("~/Pushforward_hardness/best_step/verification"))
TOL_R, TOL_NK = 1e-10, 1e-12
OUT = sys.argv[1]
RES = json.load(open(os.path.join(OUT, "results.json")))
bad = []


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def agree(a, b, tol):
    if math.isinf(a) or math.isinf(b):
        return math.isinf(a) and math.isinf(b)
    return abs(a - b) <= tol * max(abs(a), abs(b))


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if not f or not os.path.isabs(f) or not os.path.isfile(f):   # skip relative or missing __file__ (e.g. torch "_ops.py")
            continue
        rp = os.path.realpath(f)                                      # real paths: /global/homes is a symlink to /global/u2
        if rp.startswith(HERE + os.sep) or rp.startswith(TF_DIR + os.sep):
            out[rp] = md5(rp)
    return out


print("default dtype here %s; run's default dtype %s" % (torch.get_default_dtype(), RES["settings"]["default_dtype"]), flush=True)
if str(torch.get_default_dtype()) != RES["settings"]["default_dtype"]:
    bad.append("default dtype differs from the run's before tf_check import")
# 1. md5s
for rel, h in RES["manifest"].items():
    if rel.startswith("coeffs") and md5(os.path.join(OUT, rel)) != h:
        bad.append("md5 mismatch %s" % rel)
print("1. md5 of %d coeffs files checked" % sum(1 for r in RES["manifest"] if r.startswith("coeffs")), flush=True)

# 2. rootR before tf_check is imported
sys.path.insert(0, HERE)
import rootR  # noqa: E402

items = []   # (record, order, saved rho, norm vector prefix)
for rec in RES["records"]:
    nk = np.load(os.path.join(OUT, "coeffs", rec["norms_file"]))
    if len(nk) != rec["len"]:
        bad.append("%s: norm vector length %d, record says %d" % (rec["norms_file"], len(nk), rec["len"]))
    for key, saved in rec["rho"].items():
        order = int(key[3:])
        pre = nk[:order + 1]
        r2 = rootR.radius_from_norms(torch.tensor(pre))
        items.append((rec, order, float(saved), pre, r2))
        if not agree(r2, float(saved), TOL_R):
            bad.append("step 2: rootR %s order %d: %.17g vs saved %.17g" % (rec["norms_file"], order, r2, float(saved)))
full_recs = [r for r in RES["records"] if r.get("full_file")]
full_r2 = {}
for rec in full_recs:
    c = np.load(os.path.join(OUT, "coeffs", rec["full_file"]), mmap_mode="r")
    for key in rec["rho"]:
        order = int(key[3:])
        full_r2[(rec["full_file"], order)] = rootR.radius(torch.from_numpy(np.ascontiguousarray(c[:order + 1])))
print("2. rootR recomputed %d saved radii and %d full-array radii (dtype %s)" % (len(items), len(full_r2), torch.get_default_dtype()), flush=True)

# 3. tf_check (sets float64 as default at import; nothing above depends on it any more)
sys.path.insert(0, TF_DIR)
import tf_check  # noqa: E402
print("3. tf_check imported from %s (md5 %s)" % (tf_check.__file__, md5(tf_check.__file__)), flush=True)

# 4-5. radius on norm vectors (as (K,1)) and on the full array, against the saved rho_hat and step 2
for rec, order, saved, pre, r2 in items:
    r4 = tf_check.radius(np.asarray(pre, dtype=np.float64).reshape(-1, 1))
    if not (agree(r4, saved, TOL_R) and agree(r4, r2, TOL_R)):
        bad.append("step 5: radius %s order %d: %.17g, saved %.17g, rootR %.17g" % (rec["norms_file"], order, r4, saved, r2))
for rec in full_recs:
    c = np.load(os.path.join(OUT, "coeffs", rec["full_file"]), mmap_mode="r")
    nk_saved = np.load(os.path.join(OUT, "coeffs", rec["norms_file"]))
    nk_full = np.sqrt((np.asarray(c, dtype=np.float64).reshape(c.shape[0], -1) ** 2).sum(1))
    rel = np.max(np.abs(nk_full - nk_saved) / np.maximum(np.abs(nk_saved), 1e-300))
    print("6. %s: full-array vs saved norms, max relative difference %.3e (tolerance %.0e)" % (rec["full_file"], rel, TOL_NK), flush=True)
    if not rel <= TOL_NK:
        bad.append("step 6: %s norms differ by %.3e" % (rec["full_file"], rel))
    for key, saved in rec["rho"].items():
        order = int(key[3:])
        r4 = tf_check.radius(np.asarray(c[:order + 1], dtype=np.float64))
        if not (agree(r4, float(saved), TOL_R) and agree(r4, full_r2[(rec["full_file"], order)], TOL_R)):
            bad.append("step 5 (full): %s order %d: radius %.17g saved %.17g rootR %.17g" % (rec["full_file"], order, r4, float(saved), full_r2[(rec["full_file"], order)]))
print("4-5. %d norm-vector radii and %d full-array radii compared at %.0e relative" % (len(items), len(full_r2), TOL_R), flush=True)
for f_, h_ in sorted(imported_md5s().items()):
    print("import md5 %s  %s" % (h_, f_), flush=True)
print("VALIDATION FAILED:\n  " + "\n  ".join(bad) if bad else "VALIDATION PASSED", flush=True)
sys.exit(1 if bad else 0)
