# A1 stage 1b: blind predictions v3 (worker, 2026-11-28; for contract v3)

**Pinning.** This file replaces `2026-11-28_2400_worker_A1-stage1b-predictions.md` (md5 c3228b8a…, frozen at ed26a2b, kept unchanged). v2's P2, P4 and P6 are scored as written there (theory audit B4). This file is pinned by md5: the main agent commits it at HEAD before any run, and `run_a1s1b.sh` aborts unless it is committed at HEAD, unchanged, with md5 equal to `YPREDMD5`. Nothing in it was computed.

**What changed from v2:**
- P2's basis is corrected (knowledge K1): v2's 2.40 was the order-24 value on D; order 32 gave 2.32 under v2's own factor.
- P2, P4, P6, P2b, P3a and P9 are re-derived under H1 v3 a3–a6. They use the Lemma E0 bias factors of rootR's fit: decaying ×1.050/×1.032 at orders 24/32, growing ×1.029/×1.022.
- P11's basis now reads "outside the root-test estimate".
- P17 adds flops.

**Labels and symbols.** Everything is 1 seed (5), 1 state (CE $\theta_{150}$, published SOAP, rate 0.025), preliminary.
- $m$: Theorem 3's maximum over all sources;
- $\hat m$: H1 v3's maximum over the LayerNorm sources (`theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v3.md`).

R is computed as $\{\hat m<1\}$. Root-test values are estimates and are never called R.

The rows are the predicted quantities. The columns give the prediction, with its range or probability, and its basis.

| # | Quantity | Prediction | Basis |
|---|---|---|---|
| P1 | sources on $D$ | 12 812 288 (12 582 912 tanh, 65 536 softmax rows of which 2 048 have no zero, 163 840 LayerNorm) | the code [exact] |
| P2 | $1/\hat m$ at $d_{\rm SOAP}$ on $D$ / on $F$ | 2.35 (2.22–2.42) / 2.35 (2.22–2.42) | 1a estimates on D 2.560 (order 24) and 2.447 (order 32), on F 2.618 / 2.451; ÷ the E0 decaying factors 1.050 / 1.032, giving 2.438 / 2.371 on D and 2.493 / 2.375 on F. The two orders disagree, so the corrected order-32 value is an upper bound |
| P2b | $(1/\hat m)/(1/m)$ at every 1a point | 1.000 (75%); otherwise ≤1.05 | H1 v3 §4: a created LNf zero lies inward of its pole, so Theorem 3's disc contains it |
| P3a | the source attaining $\hat m$ at $d_{\rm SOAP}$ | an LNf zero created next to a tanh1 pole (80%); another created LNf zero (12%); an inner LN (8%) | H1 v3; F10 linearised rates (estimates): tanh1 0.396, tanh0 0.258, smx1 0.247 |
| P3b | the source attaining $m$ at $d_{\rm SOAP}$ | the same LNf zero (75%); otherwise a tanh1 pole (25%) | P2b |
| P4 | $1/\hat m$ at the pcg2 start | 0.815 (0.79–0.83) | 0.8389 / 0.8394 ÷ the growing factors 1.029 / 1.022 = 0.815 / 0.821 |
| P5 | $1/\hat m$ at the `lbmin` start | 0.89 (0.84–0.92). $\hat m>1$ (95%): outside R if G′ holds at its attaining source | 1.0125 / 0.9184 ÷ 1.029 / 1.022 = 0.984 / 0.899; the 9% drift means competing sources |
| P6 | $1/\hat m$ at the three check-1 points | 0.197 (0.19–0.20) | 0.207–0.210 / 0.201–0.204 ÷ the growing factors |
| P7a | residue test at an attaining tanh/softmax source | removable (98%) | H1 v3 Corollary |
| P7b | G′ at an attaining LNf source | genuine (98%) | H1 v3 E2 (${\rm head}\cdot\bar h\ne0$) |
| P7c | monodromy at an attaining inner LN | non-trivial, so a singularity within $(1+\varepsilon)|\hat\tau|$ (90%) | H1 v3 conjecture; N-b1 reading |
| P8 | exact-side checks (validation (a)–(f), certified counts with the sampling rule, branch rule, $1/\hat m\ge1/m$) | all pass (85%) | l2bar checks to 1e-9 (BEST_STEP §9) |
| P9 | Darboux-predicted against saved root test | order 32: within 3% at $d_{\rm SOAP}$ (60%), within 1% (30%). Order 24 worse than order 32 at most points (70%). pcg2 within 3% (65%). `lbmin` and check-1 within 5% (60%). The dropped-share bound is below 0.1 at $d_{\rm SOAP}$ for $k\ge16$ (60%) | H1 v3 §4 (a3–a6) |
| P10 | the edge (on $\hat m$) active at all 4 end points | 90% | 1a branch (b); BEST_STEP §9 transformer |
| P11 | lowest $L_D$ found (the "candidate for $d^*$") | 2.70 (2.55–2.85), a decrease of 0.34 nats | 1a starts: pcg2 2.879, outside the root-test estimate, and `lbmin` 2.831, undetermined by it (F12) |
| P12 | $L_F$ there | 2.965 (2.90–3.05), a decrease of 0.08 (0.0–0.15) | F11/F12: decreases on D exceed those on F by 73–95% |
| P13 | D stands for the data (contract v3 §11) | fails (95%) | F11/F12 |
| P14 | E3 passes | at 2 or more of 4 starts (55%) | BEST_STEP §9 |
| P15 | spread of end $L_D$ across starts | 0.02–0.15 nats | 1a run-off; ties |
| P16 | $\|\nabla_{\rm head,hb}L_D\|$ at E3-passing points | at most 1e-4 relative (80%) | E3 |
| P17 | cost | smoke: under 5 min, about 3e12 flops. Phase A: 20 min (10–40), about 2e14 flops. Phase B: 2.2 h (1–5), about 1.6e15 flops | contract v3 §9 |

**Outcomes and what each changes next.**
- **O1:** G′, E1, and E2 or E3 hold at the lowest end point. The name is "lowest KKT point found (candidate for $d^*$; 4 starts)" if D stands for the data, otherwise "candidate for $d^*$ on D (stand-in)". Next: the stage-2 contract, or the owner decides on $N=2048$.
- **O2:** an inner-LN monodromy test is inconclusive. The name is "lowest found in $\{\hat m<1\}$ (stand-in; a subset of R)", and the case goes to the theory admin.
- **O3:** an exact-side check fails. Phase B does not run, and the bug is found first.
- **O4:** E3 fails at every start. The name is "lowest found (stand-in)", and next is a solver change.
- **O5:** an interior stationary point is found. It is compared with the edge points under the naming rule.
- **O6:** the root test disagrees with its Darboux prediction while the exact-side checks pass. This is recorded as a property of the estimator. It does not block, and no estimator study is opened (C9).
