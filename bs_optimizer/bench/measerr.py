"""measerr.py -- the shared E12 rules (theory/ESTIMATORS.md E12, merged 80d187e, with tm5's corrections C1-C4).

Staged as held/D3/code_r33/bench_measerr.py; installed as bs_optimizer/bench/measerr.py.  Imported by d3_scale.py (D3 rev 3.6,
93809a46) and, once installed, by d1_scale.py (D1 rev 2.6, whose inline copy "E12 rules (inline)" this module replaces with the same
function names and the same outputs).  No rule here is a contract's own: every threshold is a parameter the CALLER passes (r_max,
the floor, the SE factor), with E12's defaults where E12 states one.  Nothing here is about more than one step (BEST_STEP §8 L191).

What each function is (E12 section in brackets):
  se(v)                 SE of a mean over iid units = sample sd / sqrt(n)  [(a)4: unbiased for Var(mean) for iid units]
  resolve(Dn)           resolvability first: resolvable / resolved negative / unresolved  [(d)]
  point(Z)              one paired contrast, side of 0 at k SE: >0.5 / <0.5 / indeterminate  [(a)1; (e) convention]
  not_resolved_negative(N)  mean(N) > -k SE(N): the "no clear harm" screen  [(a), (d)]; tolerates harm below ~k SE per state
  band(Zf, eta, se_eta, cap, r_max)  the band rule for an estimated step size  [(c)1(i), (c)2, (c)3 with C2, C3, (c)4, (c)5]
  five_point_max(...)   max(Z(a), Z(b), Z(c), T_R, T_L) on scalars (used by the unit test's tent check)  [(c)3]
  crossed(z)            a B x |F| crossed table: two-term SE^2, MS_e, unbiased SE^2  [(b), C1]
  T_OVER_Z              C4's convention table (t/z factors), printed only  [(e)]
"Z" throughout is the per-unit contrast vector over the scoring set F (one entry per sequence), e.g. Z_i = N_i - 0.5 Dn_i (E12 (a)1).
"""
import math

import torch

E12 = "theory/ESTIMATORS.md E12 (merged 80d187e; C1-C4)"
K_SE = 2.0                       # E12 (e): "2 SE", a per-state, per-comparison convention; no family-wise claim
DN_FLOOR = 1e-4                  # E12 (d) default floor (nats), knowledge/soap/FACTS.md KG1; a contract parameter
TWO_SE = "2 SE per state, E12 (e) convention; no family-wise error claim"
# E12 (e) C4: t_{q,nu} / z_q under a normal-units reading (scipy values quoted in E12); printed as a convention, never a probability
T_OVER_Z = {"t0.95/z0.95": {2: 1.78, 3: 1.43, 7: 1.15}, "t0.975/z0.975": {2: 2.20, 3: 1.62, 7: 1.21},
            "P(|t|>2)": {2: 0.184, 3: 0.139, 7: 0.086}}


def _d(v):
    return v.double().flatten()


def se(v):
    """E12 (a)4: SE of the mean over iid units = sd (n - 1 divisor) / sqrt(n)."""
    v = _d(v)
    return float(v.std(unbiased=True) / math.sqrt(v.numel()))


def mse(v):
    """[mean, SE] of a per-unit vector."""
    return [float(_d(v).mean()), se(v)]


def resolve(Dn, floor=DN_FLOOR, k=K_SE):
    """E12 (d): resolvability first.  resolvable: mean > 0, mean >= k SE and mean >= floor; resolved negative: mean < 0 and
    -mean >= k SE (its own reported outcome; it does not count); else unresolved."""
    m, s = float(_d(Dn).mean()), se(Dn)
    if m > 0 and m >= k * s and m >= floor:
        st = "resolvable"
    elif m < 0 and -m >= k * s:
        st = "resolved negative"
    else:
        st = "unresolved"
    return {"status": st, "mean": m, "se": s, "floor": floor, "k": k, "e12": "E12 (d)"}


def point(Z, k=K_SE):
    """E12 (a)1: one paired contrast over F; '>0.5' if mean >= k SE, '<0.5' if mean <= -k SE, else indeterminate.
    (For a resolvable Dn, R > c <=> mean(Z) > 0 exactly; the side labels assume the caller's c = 0.5 contrast.)"""
    m, s = float(_d(Z).mean()), se(Z)
    if s == 0.0:                                                          # cam r33 S4: strict when SE = 0 (E12 (a)1: R > c <=> mean Z > 0)
        side = ">0.5" if m > 0 else ("<0.5" if m < 0 else "indeterminate (mean Z = 0, SE = 0)")
    else:
        side = ">0.5" if m >= k * s else ("<0.5" if m <= -k * s else "indeterminate (|mean Z| < %g SE)" % k)
    return {"side": side, "Z": [m, s]}


def not_resolved_negative(N, k=K_SE):
    """E12 (a), (d): mean(N) > -k SE(N).  A screen for clear harm, not a certificate of no harm: it passes a per-state harm
    below about k SE(N) (E12 (e) convention)."""
    m, s = float(_d(N).mean()), se(N)
    return {"pass": m > -k * s, "mean": m, "se": s, "k": k,
            "label": "not resolved negative: mean(N) > -%g SE(N) (E12 (a),(d)); tolerates per-state harm below ~%g SE" % (k, k)}


def five_point_max(Za, Zb, Zc, hL, hR):
    """E12 (c)3 on scalars: the bound max(Z(a), Z(b), Z(c), T_R, T_L) of the band maximum (exact for concave, convex or monotone)."""
    TR = Zb + (Zb - Za) * hR / hL
    TL = Zb + (Zb - Zc) * hL / hR
    return max(Za, Zb, Zc, TR, TL)


def band(Zf, eta, se_eta, cap, r_max, k=K_SE, shapef=None, spacing_tol=1e-12):
    """E12 (c): the band rule for an estimated step size eta (SE se_eta from a set independent of F).
    Zf(s) -> the per-unit contrast vector over F at step size s.  cap: the applied cap (math.inf if none).  r_max: the CALLER's
    E12 (c)1(i) limit sqrt(p) (p = the contract's relative precision on eta); passed in, never defaulted here.
    Order: eta <= 0 or non-finite -> indeterminate; r_eta > r_max -> indeterminate (c)1(i); band a, b, c = eta -/+ 2 SE_eta
    clipped to [0, cap] and flagged; b at the cap -> indeterminate (c)4 (cap kink); a spacing -> 0 at a clip -> indeterminate C3;
    else above by (c)2 (Z(a), Z(b), Z(c) each >= k SE), below by (c)3's five-point rule (Z(a), Z(b), Z(c), T_R, T_L each
    <= -k SE, each its own per-unit contrast with its own SE, C2), else indeterminate.  t2 (c)5 printed, never a decision term."""
    out = {"eta": eta, "se_eta": se_eta, "r_max": r_max, "k": k, "e12": E12,
           "r_eta": (se_eta / abs(eta)) if (eta and math.isfinite(eta)) else float("inf")}
    if not (math.isfinite(eta) and eta > 0 and math.isfinite(se_eta) and se_eta >= 0):
        out["side"] = "indeterminate (eta <= 0 or non-finite, or SE_eta non-finite)"
        out["reason"] = "eta"
        return out
    if out["r_eta"] > r_max:
        out["side"] = "indeterminate (r_eta %.3g > r_max %.3f, E12 (c)1(i))" % (out["r_eta"], r_max)
        out["reason"] = "r_eta"
        return out
    a, b, c = eta - 2 * se_eta, eta, eta + 2 * se_eta
    lo_clip, hi_clip = a < 0, math.isfinite(cap) and c > cap
    a, c = max(a, 0.0), (min(c, cap) if math.isfinite(cap) else c)
    out.update({"band": [a, b, c], "clipped_low": lo_clip, "clipped_at_cap": hi_clip,
                "c_cap_set": bool(hi_clip), "clip_label": ("c at the cap: cap-set point, left R or unclassified (E12 (c)4)"
                                                           if hi_clip else "")})
    if math.isfinite(cap) and b >= cap:
        out["side"] = "indeterminate (band centre at the cap: cap kink, E12 (c)4)"
        out["reason"] = "cap kink"
        return out
    hL, hR = b - a, c - b
    out["weights"] = {"h_L": hL, "h_R": hR, "T_R": "Z(b)+(Z(b)-Z(a)) h_R/h_L", "T_L": "Z(b)+(Z(b)-Z(c)) h_L/h_R"}
    if hL <= spacing_tol * b or hR <= spacing_tol * b:
        out["side"] = "indeterminate (band spacing -> 0 at a clip, E12 C3)"
        out["reason"] = "spacing"
        return out
    Za, Zb, Zc = _d(Zf(a)), _d(Zf(b)), _d(Zf(c))
    TR = Zb + (Zb - Za) * (hR / hL)
    TL = Zb + (Zb - Zc) * (hL / hR)
    st = {n: mse(v) for n, v in (("Z(a)", Za), ("Z(b)", Zb), ("Z(c)", Zc), ("T_R", TR), ("T_L", TL))}
    out["five"] = st
    above = all(st[n][0] >= k * st[n][1] for n in ("Z(a)", "Z(b)", "Z(c)"))
    below = all(m <= -k * s for m, s in st.values())
    if above:
        out["side"], out["reason"] = ">0.5", "above: Z(a), Z(b), Z(c) each >= %g SE (E12 (c)2; exact if Z concave or monotone)" % k
    elif below:
        out["side"], out["reason"] = "<0.5", ("below: Z(a), Z(b), Z(c), T_R, T_L each <= -%g SE (E12 (c)3; exact if Z concave, "
                                              "convex or monotone)" % k)
    else:
        failed = [n for n, (m, s) in st.items() if not (m >= k * s or m <= -k * s)]
        out["side"] = "indeterminate (band not cleared at %g SE)" % k
        out["reason"] = "not cleared: %s inside +-%g SE" % (",".join(failed) or "mixed signs", k)
    if hi_clip or lo_clip:
        out["t2"] = "n/a (clipped)"
    else:                                     # E12 (c)5: 1/2 N'' SE_eta^2 = 1/8 (Z(c) + Z(a) - 2 Z(b)) on the symmetric band
        t2 = (Zc + Za - 2 * Zb) / 8.0
        out["t2"] = [float(t2.mean()), se(t2), "1/8 (dL_F(c) + dL_F(a) - 2 dL_F(b)) per unit = 1/2 N'' SE_eta^2 [truncation: second "
                     "order], signed (sign of N''); printed, not a decision term (E12 (c)5)"]
    if shapef is not None and out["side"] == "<0.5":
        out["shape_on_A"] = shapef(a, b, c)
    return out


def crossed(z):
    """E12 (b), C1: z is a B x |F| table (batches x sequences), both drawn iid and independently.  Returns the two-term SE^2
    = Var_i(batch means)/B + Var_s(sequence means)/|F| (conservative by exactly sigma_e^2/(B|F|) in expectation), the two-way
    residual mean square MS_e (E MS_e = sigma_e^2), and the unbiased SE^2 - MS_e/(B|F|)."""
    z = z.double()
    Bn, Fn = z.shape
    mu = z.mean()
    rb, cb = z.mean(1), z.mean(0)
    two = float(rb.var(unbiased=True) / Bn + cb.var(unbiased=True) / Fn)
    res = z - rb[:, None] - cb[None, :] + mu
    mse_ = float((res ** 2).sum() / ((Bn - 1) * (Fn - 1)))
    unb = two - mse_ / (Bn * Fn)
    return {"mean": float(mu), "se2_two_term": two, "se_two_term": math.sqrt(two), "ms_e": mse_, "se2_unbiased": unb,
            "se_unbiased": math.sqrt(unb) if unb >= 0 else float("nan"), "B": Bn, "F": Fn,
            "label": "E12 (b): two-term SE^2 conservative by sigma_e^2/(B|F|); unbiased = two-term - MS_e/(B|F|)"}
