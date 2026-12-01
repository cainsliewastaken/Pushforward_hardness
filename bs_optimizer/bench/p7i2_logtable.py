#!/usr/bin/env python
"""p7i2_logtable.py -- P7i2 rev 1.4, Method step 1 (contract md5 76185804e19107e0f14aac2bcd3a6da7): the log table, no compute.
Read-only over p7r5_item2's out/results.json (md5 31fc66ff91b8599772bb9f80f53b77d4) and item2.log (md5 c018254fe0709906f45f21cf3e953e95):
per (k, L): converged, iterations, stop, true residual at the final iterate, phi (h1_check's Phi_1 fall-rate ratio; flag >= 0.5,
a disclosed constant), the (H1) |u| ratio (h1_check's |u| growth-rate ratio; not the norm of u), true |u| (norm of the final
iterate), the NaN rho-hat_32 of the final iterate's corner (pre-RHOFIX readout; never read as R), r(kept, cap 32), and the
CG-iterate e-hat (E11 on unconverged iterates: iterates, not u_L(delta)).  1 seed, CE, preliminary.
Usage: python3 p7i2_logtable.py <p7r5_item2 dir> <out dir>   (plain python3; no torch)
Prints the table and P7I2 LOGTABLE OK, or ABORT on an md5 mismatch.
"""
import hashlib
import json
import math
import os
import sys

RJ, LG = "31fc66ff91b8599772bb9f80f53b77d4", "c018254fe0709906f45f21cf3e953e95"


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    src, out = sys.argv[1], sys.argv[2]
    rj, lg = os.path.join(src, "out", "results.json"), os.path.join(src, "item2.log")
    for p, w in ((rj, RJ), (lg, LG)):
        if md5(p) != w:
            sys.exit("ABORT: %s md5 %s is not %s" % (p, md5(p), w))
    r = json.load(open(rj))["item2"]
    rows = []
    for k in sorted(r, key=int):
        for L in sorted(r[k]["lags"], key=int):
            v = r[k]["lags"][L]
            s = v["solve"]
            fin = str(s["iterations"])
            kp = s["kept"][fin]
            sc = v.get("scored", {}).get("final", {})
            rho = (sc.get("rho_u") or {}).get("rho32")
            rho_nan = rho is None or (isinstance(rho, float) and math.isnan(rho))
            rk = v.get("r_kept_c32") or {}
            eh = (v.get("e_hat") or {}).get("final", {}).get("e_hat")
            rows.append({"k": int(k), "L": int(L), "converged": s["converged"], "iterations": s["iterations"], "stop": s["stop"],
                         "true_residual": kp["true_residual"], "phi": s["h1"].get("phi_rate_ratio"),
                         "H1_u_ratio": s["h1"].get("norm_rate_ratio"), "true_norm_u": kp["norm_u"], "rho32_nan": rho_nan,
                         "r_kept_c32": rk.get("r"), "cg_iterate_e_hat": eh,
                         "not_resolved_because": v.get("not_resolved_because")})
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "logtable.json"), "w") as f:
        json.dump({"source": {"results.json": [rj, RJ], "item2.log": [lg, LG]}, "rows": rows,
                   "labels": "1 seed, CE, preliminary; phi and the |u| ratio are h1_check's rate ratios; rho32_nan = the "
                             "pre-RHOFIX readout at the cap, never read as R; e-hat of CG iterates, not of u_L(delta)"}, f, indent=1)
    fmt = lambda x: ("%.4g" % x) if isinstance(x, float) else str(x)  # noqa: E731
    hdr = ["k", "L", "converged", "iterations", "stop", "true_residual", "phi", "H1_u_ratio", "true_norm_u", "rho32_nan",
           "r_kept_c32", "cg_iterate_e_hat"]
    lines = ["\t".join(hdr)] + ["\t".join(fmt(x[h]) for h in hdr) for x in rows]
    open(os.path.join(out, "logtable.tsv"), "w").write("\n".join(lines) + "\n")
    print("Rows: one per (state k, lag L) of p7r5_item2's lagged CG solves; columns as named in the header (phi, H1_u_ratio: "
          "h1_check rate ratios; true_norm_u: norm of the final iterate; rho32_nan: pre-RHOFIX readout).")
    print("\n".join(lines))
    print("P7I2 LOGTABLE OK (%d rows; %s)" % (len(rows), os.path.join(out, "logtable.json")))


if __name__ == "__main__":
    main()
