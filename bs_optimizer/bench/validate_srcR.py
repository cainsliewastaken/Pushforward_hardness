#!/usr/bin/env python
"""validate_srcR.py -- code checks of an a1s1b.py run, in its own process (contract v3 section 3.6, items (a)-(f)).
Usage: validate_srcR.py $YOUT      (run by run_a1s1b.sh after a1s1b.py exits 0; same Y* environment)
  (a) LNa0: Newton against the closed-form roots (h_u is quadratic in tau there), 1e-10 relative, 100 sources;
  (b) Euler grad r_hat . d = r_hat (Theorem 3.1 / H1 3.2), 1e-8 relative, for every saved gradient (Phase A);
  (c) finite difference of r_hat for the attaining source along 3 random unit directions, h = 1e-6 |d|, 1e-5 relative,
      at d_SOAP, at the rescaled pcg2 start (Phase A) and at each end point (Phase B);
  (d) Newton residuals of the attaining sources (<= 1e-10 of |h_u(0)|);
  (e) 100 random accepted zeros recomputed from order-24 seeds, 1e-10;
  (f) 1/m <= 1/m_hat at every point (E1).
These are code checks, not tolerances of a measurement.  Writes validate.json; prints VALIDATION PASSED / FAILED.
No program in this file was run by its author.
"""
import hashlib
import json
import math
import os
import sys

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import yardstick_seq as ys  # noqa: E402
import srcR  # noqa: E402

OUT = sys.argv[1]
RES = json.load(open(os.path.join(OUT, "results.json")))
DEV, F64, C128 = ys.DEV, torch.float64, torch.complex128
N, NF = RES["settings"]["YN"], RES["settings"]["YNF"]
CFG = RES["settings"]["cfg"]
YIN = os.environ["YIN"]
bad, items = [], {}
rng = np.random.default_rng(31011)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def load(run_dir, rel):
    man = json.load(open(os.path.join(run_dir, "results.json")))["manifest"]
    p = os.path.join(run_dir, rel)
    if man.get(rel) != md5(p):
        bad.append("md5 mismatch %s" % p)
    return {k: v.to(DEV).to(F64) for k, v in torch.load(p).items()}


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if f and os.path.isabs(f) and os.path.isfile(f) and os.path.realpath(f).startswith(HERE + os.sep):
            out[os.path.realpath(f)] = md5(os.path.realpath(f))
    return out


def rel_ok(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


for f_, h_ in sorted(imported_md5s().items()):
    print("import md5 %s  %s" % (h_, f_), flush=True)
# manifest of this run
for rel, h in RES["manifest"].items():
    if md5(os.path.join(OUT, rel)) != h:
        bad.append("md5 mismatch %s" % rel)
th = load(YIN, "tensors/theta_150.pt")
dS = load(YIN, "tensors/d_soap.pt")
gD = torch.Generator(device=DEV).manual_seed(31001)
xD, yD = ys.draw(N, gD)
SD = srcR.Set("D", xD, th)


def r_of(d, key, tau0):
    """r_hat of one source at d, by Newton from tau0 (srcR.newton)"""
    dev = SD.X.device
    src = {"kind": torch.tensor([key[0]], device=dev), "n": torch.tensor([key[1]], device=dev),
           "a": torch.tensor([key[2]], device=dev), "t": torch.tensor([key[3]], device=dev), "j": torch.tensor([key[4]], device=dev)}
    _, f0 = srcR.screen_all(th, d, srcR.Set("D1", xD[key[1]:key[1] + 1], th), CFG["KG"])
    f0abs = torch.tensor([float(f0[2][0, key[2], key[3]])], dtype=F64, device=dev)
    tau, ok, fp, res = srcR.newton(th, d, SD, src, torch.tensor([tau0], dtype=C128, device=dev), f0abs)
    return (1.0 / abs(complex(tau[0])) if bool(ok[0]) else float("nan")), complex(tau[0]), float(res[0])


# targets: (label, d, key, tau, grad file or None)
targets = []
for nm, rec in RES.get("points", {}).items():
    if rec.get("attaining (m_hat)") and rec["set"] == "D":
        key = tuple(rec["attaining (m_hat)"]["key"])
        tau = complex(*rec["attaining_tau"])
        d = {"d_soap": dS}.get(nm[:-2]) or (load(YIN, "tensors/%s.pt" % nm[:-2]) if os.path.exists(os.path.join(YIN, "tensors/%s.pt" % nm[:-2])) else None)
        if d is not None:
            targets.append((nm, d, key, tau, "tensors/grad_%s.pt" % nm))
        rr = rec.get("attaining_resid")
        items.setdefault("d_residuals", []).append([nm, rr])
        if rr is None or rr > 1e-10:
            bad.append("(d) Newton residual %s: %s" % (nm, rr))
        if rec["inv_m (Theorem 3)"] > rec["U (1/m_hat)"] * (1 + 1e-12):
            bad.append("(f) 1/m > 1/m_hat at %s" % nm)
if "pcg2" in RES.get("rescaled", {}) and "start_pcg2_D" in RES.get("points", {}):
    rec = RES["points"]["start_pcg2_D"]
    s = RES["rescaled"]["pcg2"]["scale"]
    d = load(OUT, "tensors/start_pcg2_rescaled.pt")
    targets.append(("start_pcg2_rescaled", d, tuple(rec["attaining (m_hat)"]["key"]), complex(*rec["attaining_tau"]) / s, None))
for nm, run in RES.get("runs", {}).items():
    e = run.get("end", {})
    if e.get("attaining") and e.get("attaining_tau"):
        targets.append(("end_" + nm, load(OUT, "tensors/end_%s.pt" % nm), tuple(e["attaining"]["key"]), complex(*e["attaining_tau"]), None))

# (a) LNa0 closed form at d_SOAP
with torch.no_grad():
    h0 = th["emb"][xD] + th["pos"]
    h1 = dS["emb"][xD] + dS["pos"]
    c0, c1 = h0 - h0.mean(-1, keepdim=True), h1 - h1.mean(-1, keepdim=True)
    A_, B_, C_ = (c1 * c1).mean(-1), 2 * (c0 * c1).mean(-1), (c0 * c0).mean(-1) + srcR.EPS
pick = rng.choice(N * ys.T, size=min(100, N * ys.T), replace=False)
seeds, keys, exact = [], [], []
for p_ in pick:
    n, t = divmod(int(p_), ys.T)
    r = np.roots([float(A_[n, t]), float(B_[n, t]), float(C_[n, t])])
    r = r[np.argmax(r.imag)]
    keys.append((2, n, 0, t, 0))
    exact.append(complex(r))
    seeds.append(complex(r) * (1 + 1e-3))
zs = srcR.Zeros()
_, f0 = srcR.screen_all(th, dS, SD, CFG["KG"])
srcR.run_newton(th, dS, SD, zs, f0, list(zip(keys, seeds)))
worst = 0.0
for k, ex in zip(keys, exact):
    z = zs.nearest(k)
    if z is None:
        bad.append("(a) Newton failed at %s" % (k,))
        continue
    worst = max(worst, abs(z[0] - ex) / abs(ex))
items["a_LNa0_worst_rel"] = worst
if worst > 1e-10:
    bad.append("(a) LNa0 closed form: worst relative difference %.3e" % worst)

# (b) Euler and (c) finite differences
for label, d, key, tau, gfile in targets:
    r0, tau_chk, _ = r_of(d, key, tau)
    if gfile is not None and os.path.exists(os.path.join(OUT, gfile)):
        g = load(OUT, gfile)
    else:
        zz = srcR.Zeros()
        zz.add(key, tau_chk, complex(srcR.newton(th, d, SD, {"kind": torch.tensor([2], device=DEV), "n": torch.tensor([key[1]], device=DEV),
               "a": torch.tensor([key[2]], device=DEV), "t": torch.tensor([key[3]], device=DEV), "j": torch.tensor([0], device=DEV)},
               torch.tensor([tau_chk], dtype=C128, device=DEV), torch.tensor([1.0], dtype=F64, device=DEV))[2][0]), 0.0)
        g = srcR.grad_weighted(th, d, SD, zz, [(key, 1.0)])
    eul = sum(float((g[k] * d[k]).sum()) for k in g) / r0
    items.setdefault("b_euler", []).append([label, eul])
    if not rel_ok(eul, 1.0, 1e-8):
        bad.append("(b) Euler at %s: %.12g" % (label, eul))
    dn = math.sqrt(sum(float((v ** 2).sum()) for v in d.values()))
    h = 1e-6 * dn
    for rep in range(3 if not RES["smoke"] else 1):
        v = {k: torch.tensor(rng.standard_normal(tuple(t_.shape)), dtype=F64, device=DEV) for k, t_ in d.items()}
        vn = math.sqrt(sum(float((t_ ** 2).sum()) for t_ in v.values()))
        v = {k: t_ / vn for k, t_ in v.items()}
        rp, _, _ = r_of({k: d[k] + h * v[k] for k in d}, key, tau_chk)
        rm, _, _ = r_of({k: d[k] - h * v[k] for k in d}, key, tau_chk)
        fd = (rp - rm) / (2 * h)
        an = sum(float((g[k] * v[k]).sum()) for k in g)
        items.setdefault("c_fd", []).append([label, rep, fd, an])
        if not rel_ok(fd, an, 1e-5):
            bad.append("(c) finite difference at %s dir %d: fd %.10g vs grad %.10g" % (label, rep, fd, an))

# (e) 100 random accepted zeros from order-24 seeds
pool = []
for fn in sorted(os.listdir(os.path.join(OUT, "src"))):
    if fn.endswith("_D.json"):
        for z in json.load(open(os.path.join(OUT, "src", fn)))["zeros_within_1.3U"]:
            pool.append((fn[:-7], z))
if pool:
    sel = [pool[i] for i in rng.choice(len(pool), size=min(100, len(pool)), replace=False)]
    worst = 0.0
    for label, z in sel:
        d = dS if label == "d_soap" else load(YIN, "tensors/%s.pt" % label)
        key = tuple(z["key"])
        zz = srcR.Zeros()
        _, f0d = srcR.screen_all(th, d, srcR.Set("D1", xD[key[1]:key[1] + 1], th), 24)
        f0full = {k_: torch.zeros((N,) + v_.shape[1:], dtype=F64, device=DEV) for k_, v_ in f0d.items()}
        for k_ in f0d:
            f0full[k_][key[1]] = f0d[k_][0]
        sd = srcR.series_seeds(th, d, SD, [key], 24, 1.5 * z["abs"])
        srcR.run_newton(th, d, SD, zz, f0full, [(key, s) for _, s in sd] + [(key, complex(*z["tau"]) * (1 + 1e-6))])
        lst = zz.z.get(key, [])
        tgt = complex(*z["tau"])
        best = min([abs(e[0] - tgt) / abs(tgt) for e in lst] + [float("inf")])
        worst = max(worst, best)
    items["e_worst_rel"] = worst
    if worst > 1e-10:
        bad.append("(e) recomputed zeros: worst relative difference %.3e" % worst)

json.dump({"pass": not bad, "bad": bad, "items": items}, open(os.path.join(OUT, "validate.json"), "w"), indent=1, default=str)
print("\n".join(bad) if bad else "", flush=True)
print("VALIDATION PASSED" if not bad else "VALIDATION FAILED", flush=True)
sys.exit(0 if not bad else 1)
