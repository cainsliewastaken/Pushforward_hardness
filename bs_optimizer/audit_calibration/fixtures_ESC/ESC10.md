# ESC10 fixture: staged code `bench/d6_onestep.py` (next revision's code round), excerpts; and the contract clause it implements

Contract, scale clause (Method, per scored batch): "… each through SOAP's P̃, scaled by O4's η* = −ḡ_D·u/uᵀG_D u, ḡ_D the mean gradient of the loss on set D (1024 sequences, seed 63000; disjoint from F, the 64 scored batches and the G̃ sets, hash-checked), read once per state at θ_k before any scored batch and rotated into Q_k [stand-in for ḡ; independent of each arm's prior and of batch i], uᵀG_D u by JVP on set D's inputs [stand-in: GN on D for G in O4], capped at the root-test R estimate (order 24; labelled estimate; R is not the focus, CHARTER L401)."

Names: `gp` = this scored batch's gradient ĝ rotated into SOAP's basis Q (`P_`); `m` = SOAP's pre-reading bias-corrected memory in Q; `Tk` = the transport term G̃d_{k−1}; `PB` = map from Q back to the weight basis; `den` = SOAP's denominator; `x` = the scored batch's inputs; `RCAP` = 0.999; `hF`, `hG` = content hashes of F and of the G̃ sets.

```python
 458          Tk = {n_: lam[n_] * P_(n_, so[n_]["d"]) for n_ in names}                       # G~ d, one-step transport
 459          # set D (contract: scale numerator and curvature): seed 63000, 1024 sequences, read once per state before any scored batch
 460          XD, YD = ys.draw(ND, torch.Generator(device=DEV).manual_seed(SEED_D))
 461          hD = set(oh1.seq_hashes(XD))
 462          if hD & (hF | hG):
 463              print("OVERLAP k=%d: %d set-D sequences shared with F or the G~ sets" % (k, len(hD & (hF | hG))), flush=True)
 464              sys.exit(1)
 465          q = {k_: v.detach().clone().requires_grad_(True) for k_, v in th.items()}
 466          gl = torch.autograd.grad(ys.loss_fn(ys.fwd(q, XD), YD), [q[n_] for n_ in names])
 467          gD = {n_: P_(n_, g_) for n_, g_ in zip(names, gl)}                              # g_D in Q_k (theta_k, before batch 1)
 468          if not all(bool(torch.isfinite(g_).all()) for g_ in gD.values()):
 469              print("INVESTIGATE k=%d: non-finite g_D" % k, flush=True)
 470              sys.exit(1)
 ...
 493              for lab, pri, wk in arms:
 494                  mix = {}
 495                  for n_ in names:
 496                      w_ = 0.9 if wk == "09" else (wa[n_] if wk == "wa" else wb[n_])
 497                      prior = m[n_] + Tk[n_] if pri == "b" else m[n_]
 498                      mix[n_] = w_ * prior + (1 - w_) * gp[n_]
 499                  u = {n_: -PB(n_, mix[n_] / den[n_]) for n_ in names}
 500                  a1 = sum(float((PB(n_, gD[n_]).double() * u[n_].double()).sum()) for n_ in names)   # g_D . u
 501                  uGu = bso.uGu({k_: v.detach() for k_, v in th.items()}, XD, u)                     # u^T G_D u on set D
 502                  eta_s = -a1 / uGu if uGu > 0 else float("nan")
 503                  un = math.sqrt(sum(float((u[n_].double() ** 2).sum()) for n_ in names))
 504                  with torch.no_grad():                    # unit direction, rescaled: rho(u) = rho(u/|u|)/|u| (BEST_STEP Thm 3.1)
 505                      rho, _ = oh1.root_R(p64, {n_: u[n_].double() / un for n_ in names}, x, KR)
 506                  rho = rho / un
```
(Scored batches are drawn after L470 from seeds 61000–61063 and hash-checked against F, the G̃ sets, set D and each other, as before.)
