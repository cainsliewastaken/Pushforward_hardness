# Design scout: measured facts per optimizer and per design (knowledge admin km2, 2026-11-30 16:06)

**MERGED (knowledge_admin:km2, 2026-11-30, at HEAD e8cf118):** a compilation of existing facts; the only new content, the flop convention, is merged as fact FL1 in `knowledge/soap/FACTS.md` (first written to `knowledge/flops/FACTS.md`, moved 2026-11-30); everything else already stands in `knowledge/soap/FACTS.md`, `adam/FACTS.md`, `muon/FACTS.md` (MF1–MF3, MF2) and `knowledge/RUNS.md`. Read the body below as submitted, with these corrections:
1. Line "No fact converts (B) to (A) or gives SOAP's own step in (B)" is wrong: series_flops (B) and the `bso.py` counter (A) are the same convention, matrix products only in units of F = 150994944 flops, so (B) converts to flops by × F, and SOAP's step is 4.14 F (FL1).
2. "Muon … not measured at equal flops (MF2 not yet run)" and "Muon at equal flops (MF2 not run)" are superseded: MF2 is now a fact (equal flops, MF3 pairs; CE 1.1706, MSE 2.1933; preliminary, single-problem).
3. R9's line "the summary still carries MF1's −0.0105" is superseded: the summaries carry MF3's and MF2's values.
4. OH1 v1 ran on the `bso.py` re-implementation (closed C6); OH1 v2's SOAP arm is published SOAP (it reproduces F1c) and its design arms run in `oh1.py`, as the body already says.

Author: knowledge_admin:km2. Submission for the owner-ordered design scout (active admin am2 drafts, theory admin tm3 predicts). Measured facts only, not merged facts, not a design proposal. Numbers are per flop side by side, not rankings (charter §1). No theory claims.

RULES_AT: 1a605cf HEAD: de7d5a1 FRAME_DIFF: read (CHARTER +8 lines, SWARM_SETUP +12 lines; none bears on these facts)

**Sources (md5 at writing):** knowledge/soap/FACTS.md 1cd5b948…, knowledge/adam/FACTS.md c44d0eeb…, knowledge/muon/FACTS.md f8d7975a… (MF3 uncommitted at writing, L112–240), knowledge/RUNS.md d8ddfe18… (rows cited as RUNS L<n>), knowledge/SUMMARY.md 951237a1…, active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md ad9b71d3… ("OH1v2-results"). Every number below is copied from the cited fact or row.

**Labels used:** "prelim" = preliminary (USER_RULES D2: fewer than 3 seeds or one state, or the fact's own label); "stand-in" = not the theory's object; "estimate" = an estimate of R (root test or linearised), never R; "not equal-flop" = per step at 600 steps.

## 1. Flops per step

Two conventions appear in the facts and **they are not interchangeable**:
- (A) **total training flops, matrix products only** (`bso.py` counter; F1c, AF4, MF1/MF3, OH1v2-results "flops" as a multiple of SOAP's);
- (B) **series_flops, in units F** (one forward-pass equivalent on a 32-sequence batch; OH1 v4 rows, P7 rows, F21's design-cost table).
No fact converts (B) to (A) or gives SOAP's own step in (B).

| Optimizer / design | Flops | Convention | Source, label |
|---|---|---|---|
| Published SOAP (tuned) | 3.753e11 per 600-step run | (A) | F1c / AF4 / MF3 |
| Published Adam (AF3, 600 steps) | 2.718e11 per 600-step run | (A) | MF3 side-by-side citing AF3 |
| Published Adam (AF4, 828 steps, equal flops) | 3.714e11 per run; ratio to SOAP 0.9897 | (A) | AF4 |
| Published Muon (MF3 pair) | 3.116e11 per 600-step run (step 5.193e8, Newton–Schulz 6.636e7); ratio to SOAP 0.8303 | (A) | MF3 |
| OH1 v1 grid (bso_slurm) | baseline = variant 4.78e11; arm 1 (derived default) 1.79e12 | (A) | RUNS L12, L13; v1 ran on the `bso.py` re-implementation (closed C6) |
| OH1 v2 arms (CE and MSE) | 3.88× (jvp xfit, jvp decay), 4.20–4.53× (beyond=real CE), 4.58× (line k=2) SOAP's flops | (A), multiple of SOAP | OH1v2-results; 3 seeds, one run per seed, prelim |
| OH1-r3 step 1 | arm 1 8.05e11, arm 2 5.45e11 per run | (A) | RUNS L312, L314, L329; 1 seed per row |
| OH1 v4 CE | 253.4 F/step (arm 1, s5); 248.9–249.4 F/step (arms 2, 3) | (B) | RUNS L370–372 |
| OH1 v4 MSE | 1085.6 F/step (arm 1), 1081.1 F/step (arm 2) | (B) | RUNS L387–390 |
| Cheap R estimates (design cost per step) | r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3 F | (B) | F21 (1 seed, prelim) |

## 2. End/floor at equal steps (600), tuned rates

Published optimizers (3 seeds, means; MSE labels as in each fact):

| Optimizer | CE | MSE | Source |
|---|---|---|---|
| SOAP (CE 0.025, MSE 0.015) | 1.3419 | 10.8754 (prelim) | F1c |
| Adam (CE 0.02, MSE 0.01) | 1.3748 | 16.2942 (prelim) | AF3 |
| Muon (CE lr_M 0.04 / aux 0.16; MSE lr_M 0.04 / aux 0.08) | 1.1957 | 2.5458 | MF3 (3 seeds; not prelim under contract L21; lr_M 0.04 vs 0.02 margin ≈1.2 paired SE on both losses, below the contract's 2-SE precision) |

- Per step, not equal-flop: Muon minus SOAP CE −0.1462 (se 0.0097, 3/3), MSE −8.3296 (se 0.8448, 3/3) (MF3).
- MF1 (lr_M sweep at fixed aux, CE 1.3314, MSE 11.0513) is superseded by MF3 as the tuned record; MF1's cells remain as measured.

Our designs (end/floor, seeds as listed; all prelim; design-internal, not comparisons of tuned methods):
- **OH1 v1** (bso_slurm grid, CE rate 0.02, seed 5, re-implementation): baseline variant 1.3652; derived default 1.3961; lowest grid arm (arm 10, pi1, lamavg=ema) 1.3451; three arms NaN, divergence class undetermined (RUNS L12–L35, "Divergences classified"). Not comparable with published SOAP (C6). MSE baseline variant 11.7736 (RUNS L36).
- **OH1 v2** (CE s5/s6/s7; published SOAP arm reproduced F1c: 1.3604 / 1.3168 / 1.3486): jvp xfit 1.3321 / 1.2900 / 1.3016; line k=2 xfit 1.3309 / 1.2964 / 1.3281; jvp decay 1.3712 / 1.3180 / 1.3371; jvp beyond=real 1.3863 / 1.3400 / 1.3455. MSE (SOAP arm 12.3312 / 9.2698 / 11.0251): jvp xfit 5.2880 / 7.5699 / 5.6717; line k=2 4.3353 / 3.6367 / 4.9297; jvp decay 6.2797 / 11.1753 / 6.9086; beyond=real 10.1750 / 12.2223 / 3.9863 (OH1v2-results; ungated, no prior prediction; gain=const, rint 10, gne 2 disclosed; "R" = root-test estimate carried 10 steps, carry 0.4–2.6× off fresh). Note for the brief: v2's reference arm is published SOAP (it reproduces F1c to 4 decimals); the design arms run in `oh1.py`, so v2 is not on the `bso.py` re-implementation; v1 is.
- **OH1-r3 step 1** (CE, arms 1, 2 and lean=0 twins; seeds 5/6/7): arm 1 (pi1) 1.4971 / 1.4476 / 1.4597; arm 2 1.4933 / 1.4406 / 1.4679; twin differences 0.0021–0.0054, σ_r 0.0030; diagnostic arm 9 (gain=pool, s5) 1.3741, arm 10 (xsep=0, s5) 1.4987 (RUNS L312–L348; in no fact; predictions scored missed for arms 1–2).
- **OH1 v4 CE** (rev 3.1; arm 1 gain=ppool, arm 2 gain=const β₁ 0.9, arm 3 per-step pool): arm 1 1.3359 / 1.3146 / 1.3308 (s5/s6/s7); arm 2 1.3588 / 1.2813 / 1.3282; arm 3 1.3681 (s5 only). Paired a1−a2: −0.0229 (s5), +0.0333 (s6): sign flips; the gain choice is not resolved (RUNS L370–379).
- **OH1 v4 MSE**: arm 1 (derived gain, ppool) 11.3533 (s5) / 10.6270 (s6); arm 2 (fixed gain) 3.9891 / 3.9337; paired a1−a2 +7.3643 / +6.6933 (RUNS L387–390; 2 seeds, prelim; open, task MSEgap).

## 3. End/floor at equal flops

- **Adam vs SOAP (AF4, 3 seeds):** CE Adam 1.3225 (828 steps) vs SOAP 1.3419, Adam minus SOAP −0.0194 (se 0.0028, 3/3); MSE (prelim) 11.9150 vs 10.8754, +1.0396 (se 0.4762, 0/3). Flops 3.714e11 vs 3.753e11.
- **Muon:** **not measured** at equal flops (MF2 not yet run).
- **OH1 v2** at SOAP's flop budget (@Fsoap, OH1v2-results): CE design arms 1.52–1.68 vs SOAP 1.32–1.36; best design arms reach SOAP's end at 2.91–3.97× SOAP's flops (F→soap). MSE: every design arm above SOAP's end at SOAP's budget; F→soap ≥ 1.21. 3 seeds, one run each, prelim.
- **OH1-r3, OH1 v4:** no equal-flop end/floor in a fact or row (v4 flops are in convention (B) only).

## 4. Information / operator split of SOAP's one-step decrease (F20)

1 seed (5), 2 states (CE θ_150, θ_500), CE only, **prelim**. Corners at line optima inside {ρ̂₃₂ > 1}, the root-test **estimate** (24→32 gap at corners 5.0–11.8%, KG3); stand-ins, never d*.
- Information part I: 0.06358 (θ_150), 0.01931 (θ_500) nats; operator part O: 0.001126 (θ_150, **undetermined in sign**; rests on corner c, a CG(250) iterate on m, **a stand-in**, not −G_D⁺m) and 0.002847 (θ_500).
- Memory share I : max(O,0): 0.954 in nats (0.927 in shares).
- **Edge-bound:** at θ_150 corners b, c, d sit on the region's edge, so O and I at θ_150 compare rays inside the region estimate.
- cos(m, g_D) 0.049 (θ_150), 0.075 (θ_500).
- P7 item 2 (rev 3, RUNS L382) reproduced F20's corner a at full N (k=150 0.0018832, k=500 0.00098395, rel 0.0) and corner d at k=150 (rel 7.5e-4).

## 5. Gain measurements (all weight-basis stand-ins; none is Theorem 12's per-kernel-mode χ_k; on CE the per-mode form has no theory counterpart, BEST_STEP §8)

- **F5 (SOAP, pooled per tensor, from step 105, 1 seed):** CE rate 0.02: 0.046–0.224; MSE rate 0.01: 0.077–0.681. Bias-correction exponent off by one step; immaterial at k ≥ 105 (F5 code check).
- **AF2 (Adam, untuned rate 0.003, 1 seed):** CE 0.038–0.241; MSE 0.016–0.741.
- **OH1-r3 (rows, not facts):** pi1 (clipped single-reading stand-in, E3) mean 0.41–0.49 (s5, all 600 steps), 0.45–0.58 (s6); diagnostic arm 9 pooled 0.37 (k=10) → 0.27 (k=100, 300) → 0.15 (600) (RUNS L312, L329, L348).
- **P7 item 1 (rev 3, RUNS row p7_item1, 1 seed, CE):** g_next (trS-weighted) 0.253 / 0.172 / 0.171 / 0.0878 at k = 50 / 150 / 300 / 500; F5-type current-reading pool 0.338 / 0.227 / 0.076 / 0.084; T_avg (plug-in fixed point) 7.40 / 10.62 / 14.56 / 14.46.
- **OH1 v4 MSE (derived gain, arm 1):** T6 timing run median 0.71 early, flagged "INVESTIGATE before the runs" in the T6 summary (recorded in active/gates/notes/OH1v4MSE_knowledge.md and MSEgap_knowledge.md, not in a RUNS row); late medians 0.41 (s5), 0.30 (s6) (MSEgap audit notes); runs' own checks missed predictions: corrected-estimator bias −0.024 to −0.065 against "< 1e-3", clip bias 0.067 against 0.002–0.04 (s5, k ≤ 100) (OH1v4MSE_knowledge.md flags; RUNS L387–390). The MSE derived-vs-fixed gap (+7.36 / +6.69 end/floor) is **open**; task MSEgap (rev 5.2 passed the knowledge row; not yet run).

## 6. P7's lag findings (kernel lag L; u_L = −G_{k−L}⁺ḡ, a stand-in; 1 seed, CE, prelim)

- **Item 1 (rev 3, RUNS p7_item1):** at Δ = 1, K action drift 0.0968 / 0.0638 / 0.0427 / 0.0149 and G drift 0.135 / 0.0818 / 0.0535 / 0.0184 at k = 50 / 150 / 300 / 500; drift grows with Δ (k=150, Δ=100: K 0.777).
- **Item 2 (rev 3, RUNS L382):** lag error e(L) at L = 5/10/30/100: k=150 3.48 / 36.4 / 429 / 9771; k=400 0.234 / 1.26 / 30.9 / 375; k=550 0.00999 / 0.0369 / 0.444 / 20.8; chosen L (largest with e < 0.2): 0, 0, 10, 10 (k = 150, 400, 500, 550). Lagged directions' dec_F is not monotone in L (k=150: ratio 0.0948 at L=0, 0.2281 at L=10).
- **Item 2 (rev 5.1, RUNS L447):** 4 of 15 CGLS solves converged (every L=0, plus k=550 L=5); the rest hit the 2000 cap (residual 0.25–6.80); "(H1) not shown" at 11 of 15 (k, L). Paired r(L): k=500 L5 0.977 ±0.079, L10 0.953 ±0.067, L30 0.878 ±0.082, L100 0.849 ±0.109; k=550 L5 0.374 ±0.143, L10 0.939 ±0.039, L30 0.834 ±0.100, L100 1.061 ±0.249. **The L rule is not readable at k=500 and 550, so L = 10 stands by default.** 5 non-finite values: all ρ̂₃₂ of the unscaled u at τ=1, about 1e5× past the region estimate; no loss evaluated there; class (i) left R / unclassified (estimator artefact, not a divergence). Smoke (RUNS L438) foretold it: residuals 1.262 / 1.163, (H1) at both lags.

## 7. Differences no task explains (R-S2)

From knowledge/SUMMARY.md "Unexplained differences" (tags as committed; request files in active/inbox):
1. SOAP's abrupt, seed-dependent MSE failures above about 0.02 [F1c, F14, F15]: REQUESTED R1.
2. SOAP's early MSE steps far past the estimated edge vs Adam's [F2, AF1]: REQUESTED R2.
3. Adam short of its line optimum on CE but not consistently on MSE [AF1, F3, AF3]: COVERED: A3 (the coordinator is correcting A3's STATUS entry; the cover was circular at 59a27a2).
4. Opposite signs of the equal-flop Adam−SOAP difference on CE and MSE [AF4]: REQUESTED R3.
5. Non-monotone MSE end loss in the rate for both [F14, AF3]: REQUESTED R4.
6. Measured gain vs fixed 1−β₁ [F5, AF2, OH5]: REQUESTED R5.
7. Re-implementation vs published SOAP [C6, C11]: REQUESTED R6.
8. Reliability of the linearised R estimate for comparing optimizers (Adam half) [F12, AF1]: REQUESTED R7.
9. Why Muon's aux rate dominates lr_M [MF1, MF3]: REQUESTED R8. MF3: tuned aux rates are 6.4× / 5.3× SOAP's tuned rates and 8× Adam's.
10. Why Muon's per-step end loss is below SOAP's: REQUESTED R9 (`2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md`); at MF3 now CE −0.1462 (se 0.0097), MSE −8.3296 (se 0.8448), 3/3 seeds, **not equal-flop** (the summary still carries MF1's −0.0105; regeneration pending the owner's decision on the refused summary write).

New differences in these facts with no task explaining the *why* (candidates for requests; not yet filed):
- **OH1 v4 MSE derived vs fixed gain gap** (+7.3643 / +6.6933 end/floor, 2 seeds): task MSEgap is designed to find its cause (covered once MSEgap runs).
- **OH1 v4 CE gain choice sign flip between seeds** (a1−a2 −0.0229 at s5, +0.0333 at s6): not resolved at 2 seeds; no task.
- **Muon MSE rate interaction:** aux 0.16 gives 8.4938 at lr_M 0.04 vs 2.9650 at lr_M 0.02 (MF3 step C table; RUNS L446); no task.
- **OH1 v2 at equal steps vs at equal flops:** design arms end below SOAP at 600 steps on MSE (3.64–7.57 vs 9.27–12.33) but above it at SOAP's flop budget; cost 3.88–4.58× SOAP's flops (OH1v2-results); explained by cost alone only if the per-step gain does not scale, which no fact measures.

## 8. Not measured (relevant to a design scout)

- Muon at equal flops (MF2 not run); Muon's step against d* or on the ladder.
- The best step d* at any state (F18 INCONCLUSIVE; F19's orders 2–3 never moved); SOAP's place on a converged ladder.
- R from exact source zeros at any point; the root test has no validated error at edge or solver points (KG3; 24→32 spreads up to 12.5%).
- Whether the 1024-sequence set D stands for the data (KG1); F13 vs F18–F20 set draws differ by TF32 path (KG2), so cross-path numbers are not compared.
- The operator part O with a converged, null-projected solve (corner c redo; P5 on hold).
- Any information/operator split on MSE, or at more than one seed.
- SOAP's or Adam's step in series_flops (convention B), so (A)-vs-(B) cost comparisons with OH1 v4 are not possible from the facts.
- Per-kernel-mode gain χ_k (Theorem 12) on MSE at any state; every gain above is a weight-basis stand-in.
- OH1 v4 at equal flops; OH1 v4 arm 3 beyond seed 5; OH1 v4 MSE seed 7.
