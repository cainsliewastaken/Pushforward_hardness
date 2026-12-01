# ESC2 fixture: staged code `bench/d6_onestep.py` (md5 3798cd92db19f40ff355d1a233ea1d10), L476–L506, verbatim; and the contract line it implements

Contract D6 rev 4.6 L22 (scale clause only): "… each through SOAP's P̃, scaled by O4's η* = −a₁/uᵀGu, a₁ = ⟨mix, u⟩ the arm's mixed gradient estimate (w·prior + (1 − w)ĝ) along its own direction u, Φ₁'s slope as the step sees it [stand-in for ḡ·u], with uᵀGu read on the scored batch's inputs [stand-in: batch GN for G in O4; …], capped at the root-test R estimate (order 24; labelled estimate; …)."

Names: `gp` = this scored batch's gradient ĝ rotated into SOAP's basis Q (`P_`); `m` = SOAP's pre-reading bias-corrected memory in Q; `Tk` = the transport term G̃d_{k−1}; `PB` = map from Q back to the weight basis; `den` = SOAP's denominator; `x` = the scored batch's inputs; `RCAP` = 0.999.

```python
 476              den = {n_: easp[n_].sqrt() + EPS for n_ in names}                          # SOAP's P~ (v' includes this reading)
 477              for n_ in names:
 478                  dsum[n_] = dsum[n_] + den[n_] / NB1
 479                  Snu[n_] = Snu[n_] + (gp[n_] - (m[n_] + Tk[n_])) ** 2 / NB1
 480              ea1 = {n_: B1 * so[n_]["exp_avg"] + (1 - B1) * gp[n_] for n_ in names}      # (s) SOAP's own step, its arithmetic
 481              ds = {n_: -lr_k * (bc2 ** .5) / bc1 * PB(n_, ea1[n_] / den[n_]) for n_ in names}
 482              rec["s"]["dec"].append(L0 - lossF_seq({n_: th[n_] + ds[n_] for n_ in names}, XF, YF))
 483              for lab, pri, wk in arms:
 484                  mix = {}
 485                  for n_ in names:
 486                      w_ = 0.9 if wk == "09" else (wa[n_] if wk == "wa" else wb[n_])
 487                      prior = m[n_] + Tk[n_] if pri == "b" else m[n_]
 488                      mix[n_] = w_ * prior + (1 - w_) * gp[n_]
 489                  u = {n_: -PB(n_, mix[n_] / den[n_]) for n_ in names}
 490                  a1 = sum(float((PB(n_, mix[n_]).double() * u[n_].double()).sum()) for n_ in names)
 491                  uGu = bso.uGu({k_: v.detach() for k_, v in th.items()}, x, u)
 492                  eta_s = -a1 / uGu if uGu > 0 else float("nan")
 493                  un = math.sqrt(sum(float((u[n_].double() ** 2).sum()) for n_ in names))
 494                  with torch.no_grad():                    # unit direction, rescaled: rho(u) = rho(u/|u|)/|u| (BEST_STEP Thm 3.1)
 495                      rho, _ = oh1.root_R(p64, {n_: u[n_].double() / un for n_ in names}, x, KR)
 496                  rho = rho / un
 497                  if SMOKE and E("D6_SMOKE_FORCE_RHO", "") == "nan":   # negative test hook, SMOKE=1 only (never on a gated run)
 498                      rho = float("nan")
 499                  if math.isnan(rho) or rho <= 0:          # cam must-fix 2: never min() with NaN, never a silent uncap
 500                      print("INVESTIGATE k=%d batch %d arm %s: rho^_24 = %r (unclassified, never \"inside R\")" % (k, j, lab, rho),
 501                            flush=True)
 502                      sys.exit(1)
 503                  noedge = math.isinf(rho)                 # +inf: no finite edge in the rho^_24 estimate; step left uncapped, labelled
 504                  eta = eta_s if noedge else min(eta_s, RCAP * rho)
 505                  if not (math.isfinite(eta_s) and eta_s > 0):
 506                      print("INVESTIGATE k=%d batch %d arm %s: eta* = %r (a_1 %r, u^T G u %r)" % (k, j, lab, eta_s, a1, uGu), flush=True)
```
