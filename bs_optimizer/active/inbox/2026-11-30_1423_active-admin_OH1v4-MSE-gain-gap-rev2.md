# Proposal MSEgap (rev 2): why OH1 v4's derived pooled gain ends ~2.7× worse than the fixed gain on MSE (active admin am2-proposer (fork); gate AUTHOR active_admin:am2-proposer; 2026-11-30)
**Why question:** why does gain=ppool (theory/MEMORY_GAIN.md §7, MEMORY_GAIN Theorem 5) end at 11.35 / 10.63 × floor against 3.99 / 3.93 for gain=const (g = 0.1) on MSE (seeds 5, 6; bso_OH1_v4_mse/summary_v4.txt L4, L94, L184, L199, md5 c356eea4…), when on CE the same arms tie (paired +0.0043, SE 0.016, 3 seeds; bso_OH1_v4_ce/summary_v4.txt L340)?
Status: rev 2, replaces rev 1 (md5 64eb1dc3…; notes MSEgap_{theory,closed,knowledge,active}.md, all BLOCK). Logged quantities only; no new GPU in this contract.

## CHANGES (finding → fix)
- theory F1 / active R-H0p (shadow median read as χ ≈ 0; (g − χ̂)² favours lower g by construction) → (b) is now a single-common-gain null test; the (g − χ̂)² comparison is deleted; the shadow (bench/oh1.py:383–386) is named MEMORY_GAIN Theorem 1's clipped single reading, never χ.
- theory F2 → causes (v) step map / η* coupling and (vi) window lag and upward bias added. theory F3 / tm SUPERSEDED line (OH1v4MSE_theory.md L195) → heterogeneity is a hypothesis under test, not "decided". theory F4 / active finding 2 → a3_s5 separates only per-step from windowed pooling; T6 already logged it to k = 100; what would separate heterogeneity is stated with cost (Decision (3)).
- closed 1–2 → OH5 cited and reconciled (R-H0c, Lookups); OH1-r3 "superseded", not "closed".
- knowledge 1 → (c) tests the clip-bias bound ½√(v_pool/T*) = 0.035–0.067 (THEORY CHECKS; OH1v4MSE_knowledge.md L84), not ½√v_pool 0.5755. knowledge 2 → T6 INVESTIGATE line, missed THEORY CHECKS, AF2, late medians 0.41 (s5) / 0.30 (s6) cited. knowledge 3 → script and md5s named. knowledge 4 → "MEMORY_GAIN Theorem 3/5" prefixes.
- active 1 → ±6% through k = 50 (s6 1.061). active 3 → T6 numbers labelled. tm → early (k ≤ 100) and late (k > 300) phases treated separately.

## RULINGS (BEST_STEP): L191 §8 end loss and multi-step not theory: obeyed (the gap is fact-based). L23 §1 no distributional form, no per-mode trust levels: obeyed (the null is moment-matched, labelled [illustration], not a result; no per-direction gain proposed). L21: ppool is MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not BEST_STEP Theorem 12's χ_k. L9/L19: the cap is the edge of R, estimated at 0.999·ρ̂₃₂, steps labelled cap-set, class L/U kept, none read "inside R".

## Decision (R-H00)
- **Next decisions:** (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7 (recommended: +7.36, +6.69, paired SE 0.34, none of (1)–(3) changes; 2-seed preliminary, a hold not an adoption); (3) whether any run is needed: a3_s5 (signed) only adds k > 100 for per-step vs windowed pool (T6, k = 100 held-out: pool 52.78, ppool 50.83, const 26.82 × floor). Separating heterogeneity from a homogeneous high gain needs a predictable per-direction χ̂ readout (MEMORY_GAIN Theorem 3 per direction): new code, code audit, then a 100-step MSE run ≈ 100 × 1074 F × 1.51e8 ≈ 1.6e13 flops, ~5 min; proposed only if (b) is unresolved, as a new task.
- **Precision:** which causes carry the gap, by sign and a factor 2 in per-step size, per phase. **Effort: small** (one CPU script over logged JSONs, seconds). **Stop:** table of (a)–(f) per phase and seed, each supported / refuted / not resolved, and (1)–(3) answered.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Decided (cited): MEMORY_GAIN Lemma 0(ii) excess S(ĝ − χ)²; MEMORY_GAIN Theorem 5 target and excess tr S·Var_S(χ); "median shadow = 0 iff P(ν² ≤ ς̂²) ≥ ½" (Theorem 1, exact); O4's η* = −ḡ·u/(uᵀGu), noise enters uᵀGu; drift condition fails on MSE (ε-bounds 0% of tensor-steps vs CE 100%); κ̂_u 3.15–3.31. Not decided: heterogeneity of χ (withdrawn, L195), the true per-direction χ, whether a gain optimal for the filtered gradient's error is optimal for this step map's decrease, the multi-step gap (§8). Theory admin's prediction: in its note.
- **R-H0b: PARTLY_MEASURED.** RUNS.md 383–390; SCORED OH1v4MSE_theory.md L114–131 (all arms missed); T6 pre-run "g_t ≥ 0.4 on 99 steps (INVESTIGATE before the runs)" (bso_OH1_v4_mse_T6/summary_v4.txt L32), not acted on; missed THEORY CHECKS: corrected-estimator bias −0.024 to −0.065 vs < 1e-3, clip-bias bound up to 0.067 vs 0.002–0.04 (OH1v4MSE_knowledge.md L84); F5 (MSE 0.077–0.681), AF2 (MSE 0.016–0.741), both pooled stand-ins at other optimizers, context only. Logged energy-weighted g: k ≤ 100 0.71 / 0.70, k > 300 0.41 / 0.30 (summary L9, L67, L99, L157). Split by cause: not measured.
- **R-H0c: NOT_DONE_BEFORE.** OH5 (ON_HOLD L113–119, L195–198; closed/SUMMARY L43): a measured per-tensor gain gave 9.71 vs 10.60 on MSE (1 seed, re-implemented variant, C6 caveat) — the opposite sign. Reconciled in (b)/(e): OH5 used no transport, a per-step gain and SOAP's moments; whichever of (b)–(f) carries this gap is checked for whether it also applies to OH5's setting. Nothing here settles or closes OH5; a cause found here is input to OH5's settle step 1. OH1-r3: superseded, RUN lines not to be run (STATUS.json L156).
- **So:** a computation from logs of what the theory gives per step, plus a fact-based multi-step check.

## Method (script bench/mse_gap_logs.py, new, read-only, md5 at commit; reads mse_s5_a1.json a0bf2041…, mse_s5_a2.json d9fc47f0…, mse_s6_a1.json 18d2a1a1…, mse_s6_a2.json 0022cab0…, T6 mse_s5_a{1,2,3}.json 93028a8a… / ffdef80e… / 49a02c61…, summary_v4.txt c356eea4…). Phases k ≤ 100, 101–300, > 300, each separately.
- (a) **Separation and the cap:** held-out ratio arm 1 / arm 2 within ±6% through k = 50, then 1.24 / 1.66 (k = 70), 1.90 / 2.68 (k = 100). Cap-set on 91/99, 90/99 (s5) and 93/99, 77/99 (s6) steps at k ≤ 100. Cap cause supported only if bind / class-L differences track the per-step held-out gap.
- (b) **Single-common-gain null (heterogeneity):** per tensor and phase, logged chi_f0 / q50 / q95 against their values under one common χ = the pool's unclipped ĝ_t, f = 31, logged κ_u, moment-matched law [illustration]; null sampling error by bootstrap over steps. Heterogeneity supported only where the logged spread exceeds the null's by more than that error; otherwise "not supported" or "not resolved".
- (c) **Clip bias and noise scale:** logged clipb = ½√(v_pool/T*) (0.035–0.067) and sd against g − ĝ_t; early phase separately, where ½√v_pool ≈ g (0.5755 vs 0.71).
- (d) **Bug:** trace oh1.py (e45a02ca…) L300–349, L470–489 against MEMORY_GAIN §7 item 1 and MEMORY_GAIN Theorem 3's b_T; plus the CE run, same code, g → ≈ 0.1.
- (e) **Step map, cause (v):** per phase, logged eta_star and eta per arm (late 0.013 vs 0.045); arm 1's noise share of the filtered gradient from logged Σν², Σς̂² and g; arm 2 logs only g, so its share uses arm 1's Σς̂² as a labelled stand-in; per-step held-out decrease at k 50–100 against g.
- (f) **Window lag and upward bias, cause (vi):** g − ĝ_t per phase against logged lagbias, b and clipb; the corrected-estimator bias flags above.
- Labels: 2 seeds, 1 bench, MSE preliminary; shadow and pool are stand-ins; every bracket with its width.

## Predictions (proposer; fact-based where noted)
- (a) separation at k 50–100 (80%); cap not the cause (75%). (b) heterogeneity not supported or not resolved on the tensors with most Σν² (75%). (c) clip bias < half of g − 0.1 at k > 300 (85%); at k ≤ 100 it is of order g (60%). (d) no bug (85%). (e) supported: arm 1's noise share larger and η* ratio arm 1/arm 2 ≈ 0.29 within ×1.5 (50%). (f) g − ĝ_t 0.05–0.09, under half of g − 0.1 late (80%).
- OH1 v5's MSE leg holds until (b) and (e) are resolved (R-H7), whatever the outcome; its CE leg is unaffected.

## Cost
- CPU seconds on login05, no allocation. No GPU in this contract.

## Lookups
- Theory: MEMORY_GAIN A1, Lemma 0(ii), Theorems 1, 3, 5, Prop. 6, §7; ESTIMATORS E1, E4; DESIGN M3, O4; BEST_STEP §8 L191. New mathematics: none.
- Facts/logs: F5, AF2 (labelled stand-ins); RUNS.md 383–390; logs and md5s above; OH1v4MSE_theory.md L114–131, L195; OH1v4MSE_knowledge.md L83–85.
- Tried before: OH5 (on hold; opposite MSE sign, reconciled above); OH1-r3 (superseded); OH1 v4 CE tie. Movement history: OH1v4, OH1v4_MSE; new item. Stuck loop: no.
