# Our designs and design-task runs: recorded outcomes (knowledge admin)

**Why this file.** Owner, 2026-12-01 (CHARTER §6 L82, §8 L171, appendix "Knowledge records every result; open results get tasks"): "knowledge was also wrong to not record the outcome of this experiment. That is a result. its supposed to be recording everything." The knowledge admin records the outcome of every run as a fact in `knowledge/`, our own designs included, in addition to the design-fact submission to `active/inbox/` that §6 still asks for. This file holds those outcomes: runs of our designs (OH1 v4 arms, BESTGAIN, D-series, P7/P7i2, S5COMMON) and of design tasks run on published-optimizer states. Facts about a published optimizer itself stay in `soap/`, `adam/`, `muon/`.

**Single-problem** (CHARTER appendix, "Do not optimize for one problem"): every fact here is for the synthetic teacher-sequence bench `bench/yardstick_seq.py` (md5 4e4526aa…; CE and MSE are two losses on it). Flops: fact FL1 in `knowledge/soap/FACTS.md`.

**Ids.** DF1, DF2, … (design facts), never reused. Facts are recorded newest run first. Each fact gives the measured outcome, the labels, the sources (file:line and md5, re-read by the knowledge admin from the json or log before writing), the theory admin's SCORED verdict where one exists, and the status of its explanation (**explained** / **open**, with the COVERED or REQUESTED mark of `knowledge/SUMMARY.md`). A measured outcome is a fact even when its explanation is open. Interpretations are marked as such.

**Common labels.** R is never computed here: every ρ̂ is a root-test estimate at the order named (an estimate, never R); "cap-set" means the step sits at 0.999 of that estimate; no step is read as "inside R". Gains (ppool, pool, ĝ) are weight-basis stand-ins, never BEST_STEP Theorem 12's χ_k. End losses are measurements; BEST_STEP §8 (L191) gives no end-loss statement. SE conventions are E12's (theory/ESTIMATORS.md); a one-step comparison without an SE is a readout only.

## DF1. BESTGAIN rev 1.5, CE: one scalar gain g on every tensor at three saved OH1 v4 arm-1 states; the derived ĝ lowers the one-step loss more than g = 0.1 at all three, and the per-step best g is censored at the grid's top g = 1 (measured; run bestgain_grid_ce)

**Labels:** seed 5, 1 seed; 8 batches per state (seeds 41000–41007); scoring set F 2048 (seed 31021); single-problem; **preliminary**. States: OH1 v4 CE arm 1 (gain = ppool, the derived gain) at k = 60, 100, 300, replayed exactly (DF3). Both gains share the arm's carried prior m⁻ at the state, with the design's scale and cap; the cap is at 0.999 of ρ̂₃₂, an estimate of the edge of R. J̄(g) = mean change of the F loss over the 8 batches for one step at gain g (negative = the loss decreases); SE: E12 (b) crossed SE, 7 dof, 2-SE convention.

| k | argmin g | bracket; 2-SE union | resolved | J̄(0) | J̄(0.1) | J̄(ĝ) | J̄(1) | J̄(ĝ) − J̄(0.1) (SE) | (ii) vertex (SE) | cells η̂* < 0 | cap-set cells |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 1.0 | [0.95, 1.0]; [0.95, 1.0] | no | +7.8e-5 | +5.3e-5 | −0.00786 | −0.01734 | −0.00792 (0.00076) | 0.612 (0.015) | 13 of 120 | 23 of 120 |
| 100 | 1.0 | [0.95, 1.0]; [0.95, 1.0] | yes | −0.00388 | +2.46e-4 | −0.00279 | −0.01648 | −0.00304 (0.00066) | 0.477 (0.011) | 25 of 120 | 0 of 120 |
| 300 | 1.0 | [0.95, 1.0]; [0.8, 1.0] | no | +6.24e-4 | +1.51e-4 | +1.9e-5 | −0.00498 | −0.000132 (2.6e-5) | 1.113 (0.044) | 13 of 120 | 0 of 120 |

- **ĝ beats g = 0.1 at all three states**, each difference beyond 2 SE ("ghat better" in every json).
- **The per-step best gain is censored at 1, not located:** the argmin is the grid's top g = 1 at all three states; the grid does not extend past 1.
- **Sign of J̄(0.1): a readout, not a resolved sign.** Theory's corrected sentence (`active/gates/notes/BESTGAIN_theory.md` section "Readout caution (knowledge, 2026-12-01)", L420): "at CE the fixed-gain step's expected change of the F loss is near zero (point means +5e-5 to +2.5e-4, SE not saved), and the derived gain is better at all three states." The per-batch J at g = 0.1 was not saved, so its own SE is unknown.
- **The carried prior's direction u(0) (g = 0), η̂* over the 8 batches** (json `i.info["0.000000"].es`, recomputed here): mean −2.42e-3 / −8.61e-3 / −2.84e-3, SE 9.42e-4 / 1.36e-3 / 2.09e-3, mean/SE −2.57 / −6.34 / −1.36, negative in 7 / 8 / 6 of 8 batches at k = 60 / 100 / 300: **resolved negative (the prior points uphill on fresh data) at k = 60 and k = 100 only**; at k = 300 a readout.
- (ii) quadratic fit excluded g = 0.7 and 1.0 at k = 60 and k = 100, none at k = 300. BG2 (diagonal G/S in SOAP's basis, a stand-in) g† 26.1 / 13.0 / 28.3, "agree: no" at every state; no decision reads it.
- S6 TRIGGER fired at k = 100 (grid log L71: the (i) bracket and the (ii) vertex differ by more than 0.1); `s6_trigger` is null at k = 60 and 300 (not evaluated at unresolved states).
- U CHECK u(ĝ, saved ν) against the taken u: max |diff| 0 at every state; den ≤ 0 cells 0.
- Flops 1.18e13 (78024 F), wall 178 s.

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_BESTGAIN/grid_ce/grid_k60.json` 80b971fb058bc016db3c00d5131c4c11, `grid_k100.json` 0c6d45145900aa451227e904d372a978, `grid_k300.json` 2ac9f3282a8313c2500cc9fe89842dd5 (keys i.argmin, i.bracket, i.union, i.unresolved, i.J, i.sign, i.info, cap2, ii.fit, ii.bg2, s6_trigger); node log `$SCRATCH/hn_logs/node/bestgain_grid_ce.log` 32437c1e0019864e19960598a0ca62ed L57–L80 (cap-set cells L61/L68/L76, S6 L71, FLOPS L79, GRID OK L80); `grid_ce_wrap/grid.log` 07286242…, `provenance_grid_ce.txt` e884fc5c…. Code: `bench/bestgain_grid.py` 109620eb…. Contract `active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md` (runs pinned rev 1.4, 823d8b5f). Ledger: `knowledge/RUNS.md` L519 and the knowledge read block L521.

**Scored:** missed (`active/gates/notes/BESTGAIN_theory.md` L388: "ĝ is the closer gain at k=60, 100 and the best gain is about 1, not near either").

**Status: open.** WHY-OPEN (BESTGAIN_theory.md L422, last line wins): the carried prior m⁻ points uphill on fresh data at CE k = 60/100, so the per-step best gain goes to the grid's top; TEST `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (one-step tests). The contrast with the arms' own trajectories (DF2) is `knowledge/SUMMARY.md` R14, REQUESTED. Design-fact submission: `active/inbox/2026-12-01_1251_active-admin-am4_BESTGAIN-grid-design-fact-r2.md`.

## DF2. BESTGAIN rev 1.5, MSE: one scalar gain g at two saved OH1 v4 arm-1 states; the derived ĝ lowers the one-step loss more than g = 0.1 at both, and the per-step best g is about 0.5–0.6 (measured; run bestgain_grid_mse)

**Labels:** as DF1 (seed 5, 1 seed, 8 batches per state, F 2048 seed 31021, single-problem, **preliminary**; shared prior m⁻; cap at 0.999·ρ̂₃₂, an estimate). States: OH1 v4 MSE arm 1 (gain = ppool) at k = 100 and 300, replayed exactly (DF4); the cap set is the pool.

| k | argmin g | bracket; 2-SE union | resolved | J̄(0) | J̄(0.1) | J̄(ĝ) | J̄(argmin) | J̄(1) | J̄(ĝ) − J̄(0.1) (SE) | (ii) vertex (SE) | cap-set cells |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 | 0.62 | [0.595, 0.645]; [0.52, 0.72] | no | −0.1258 | −0.2740 | −0.9323 | −1.0057 | −0.7514 | −0.6583 (0.0648) | 0.762 (0.033) | 81 of 176 |
| 300 | 0.525 | [0.5, 0.55]; [0.45, 0.55] | yes (g†_step in [0.45, 0.55]) | −0.003397 | −0.009495 | −0.02661 | −0.02799 | −0.02342 | −0.01712 (0.00201) | 0.426 (0.017) | 0 of 152 |

- ĝ beats g = 0.1 at both states, beyond 2 SE ("ghat better").
- (ii) fit at k = 100 excluded g = 0, 0.05, 0.1 and 1.0 (curvature a 1.14, SE 0.093); at k = 300 none.
- η̂* < 0 cells 0 and den ≤ 0 cells 0 at both states. BG2 (stand-in) g† 36.4 / 12.26, "agree: no".
- Flops 5.23e13 (346288 F), wall 1291 s.

**Sources:** `$SCRATCH/hn_logs/bso_BESTGAIN/grid_mse/grid_k100.json` 2bae1e85cc71fa482bb162b95b3ca28a, `grid_k300.json` 9cf1e80cec610a55059181a1adea6187; node log `$SCRATCH/hn_logs/node/bestgain_grid_mse.log` 5094e66835b7464cac1085c4265d2769 L58–L73 (cap-set L62/L69, FLOPS L72); `grid_mse_wrap/grid.log` 3a69dd8e…, `provenance_grid_mse.txt` b0ba41a5…. Ledger: `knowledge/RUNS.md` L518, read block L521.

**Scored:** missed (BESTGAIN_theory.md L387: "both decision readouts at k=100 reversed (ĝ better, best gain about 0.6); k=300 sign and curvature held, bracket above the band, nothing excluded"). MISS-ROUTED (L397) covers the BG2 part only (diagonal stand-in, error of order 1/c).

**Status: open.** WHY-OPEN (L395): the prior m⁻, not the gain target, sets the sign; TEST as DF1. On the arms' own MSE trajectories the fixed gain ends lower (RUNS.md L387–L390) and is better in MSEgap B's one-step readings at k = 60/100 (RUNS.md L468): `knowledge/SUMMARY.md` R14, REQUESTED.

## DF3. BESTGAIN rev 1.5, CE replay: OH1 v4 arms 1 and 2 reproduced exactly from their logs, and five states saved (measured; run bestgain_replay_ce)

**Labels:** seed 5; CE; a state replay, the reproduction outcome only. Arm 1 = ppool, arm 2 = const 0.1.
- Arm 1 to k = 300: 30 held-out points against `bso_OH1_v4_ce/ce_s5_a1.json` (9827064c…): worst relative difference 0, per-step η/η̂*/ρ̂ 1.08e-15, differences > 1e-06: 0; REPLAY OK. Hooks exact (memory = m⁻ + g ν, max diff 0; u as logged, max |diff| 0).
- Arm 2 to k = 100: 10 held-out points against `ce_s5_a2.json` (2f8618a8…): worst relative 0, 8.72e-16; REPLAY OK. Hook memory check max diff 1.18e-07 / 1.63e-07 (relative).
- Saved states (logged η̂* = η; ρ̂₃₂; class): a1 k = 60 68035a056ae92f34cad4a7cdae2b02a1 (0.0076686; 0.01666; U), k = 100 d6130093471b1bd96ba3f732da5674d7 (0.01157; 0.020957; U), k = 300 a0c09d810c13beae23e1c70cf1abaaab (0.0031741; 0.069808; U); a2 k = 60 c8c9f7ab9951922186bd94518a6b80ce (0.02593; 0.026366; L), k = 100 23636c3f2788f5d5cef367d36bfaff24 (0.016162; 0.02591; U). Capped 0 at every saved state.

**Sources:** node log `$SCRATCH/hn_logs/node/bestgain_replay_ce.log` 7d91239d0d7a2ffbc03033a427a12c20 L58–L87 (REPLAY L65–L66, L79–L80; SAVE L67–L69, L81–L82; BESTGAIN OK L87); `bso_BESTGAIN/states_ce_wrap/` provenance_replay_ce.txt eb9a7df1…, save_a1.log aa688759…, save_a2.log 30b0b86e…. Ledger: RUNS.md L517, read block L521.

**Scored:** held (BESTGAIN_theory.md L386). **Status: explained** (an exact reproduction).

## DF4. BESTGAIN rev 1.5, MSE replay: OH1 v4 MSE arm 1 reproduced exactly to k = 300, two states saved (measured; run bestgain_replay_mse)

**Labels:** seed 5; MSE; arm 1 (ppool); a state replay.
- 30 held-out points k ≤ 300 against `bso_OH1_v4_mse/mse_s5_a1.json` (a0bf2041…): worst relative 0, per-step η/η̂*/ρ̂ 1.71e-15, differences > 1e-06: 0; REPLAY OK. Hooks exact (max diff 0).
- Saved: k = 100 95b5fd92066f2b96dbb299c59090e35a (η̂* = η 0.0075057, ρ̂₂₄ 0.012215, ρ̂₃₂ 0.012527, class U), k = 300 95fad7bd5d810257b7ee28a0bfc5522e (0.018492, 0.094388, 0.091286, U); capped 0 at both. Training stream 19200 rows, 19200 unique.

**Sources:** node log `$SCRATCH/hn_logs/node/bestgain_replay_mse.log` 75e2b189b3e9500499ad0f4526feb288 L59–L75; `bso_BESTGAIN/states_mse_wrap/` provenance_replay_mse.txt 041da8a4…, save.log bc93f98f…. Ledger: RUNS.md L516, read block L521.

**Scored:** held (BESTGAIN_theory.md L385). **Status: explained.**

## DF5. P7i2 at CE θ_500: the lag error ê of a lagged operator solve grows with the lag, and the contract's side-of-0.2 decision was not delivered (measured; run p7i2_solve_k500)

**Labels:** seed 5, 1 state (k = 500 on published SOAP's CE trajectory, rate 0.025), single-problem, **preliminary and descriptive** (P7i2 rev 1.5). ê is an estimate of the lag error; the lagged operator is a labelled stand-in (CHARTER L393). No ρ̂ is computed (r(F,c32) is a correlation readout).
- Solves to tolerance ~1e-4, none capped, every leg resolved. At τ = 1e-6: ê = 0.0008430959320752901 (L = 0, 2324 iterations), 0.1254536329230441 (L = 5, 2508), 0.5552342023428534 (L = 10, 2530), 0.9302367013592233 (L = 30, 2693); f_δ 0.005465 / 0.006328 / 0.008305 / 0.01491. At τ = 1e-4: ê = 0.3050420837427306 (L = 0), 0.3188932945141142 (L = 5), 0.35337094251056334 (L = 10), 0.4928594561115935 (L = 30).
- Re-reads at tol/10 move ê by 2.7941660551533253e-07 (L = 0) and 3.322254608084663e-05 (L = 10); detector PASS.
- SIDE unresolved at L = 5, 10, 30: every τ = 1e-4 side is excluded by W12 (ê(0, τ) = 0.305 > 0.05). CLASS near-null spectrum, q 0.0596 / 0.07683 / 0.1331.
- P7I2 DONE 2399 s, G-product flops 1.95e+14; NONFINITE 0.

**Sources:** node log `$SCRATCH/hn_logs/node/p7i2_solve_k500.log` abe63a6b997d0cdd938e76ebf86f944f L35–L54; `bso_P7i2/solve_k500/solve.log` a5b1f3109b87148d01e23513980e745b, `provenance.txt` 7a452df1de77398e31e3fd61a371d45b. Contract rev 1.4 (76185804…). Ledger: RUNS.md L512 and the read block after it.

**Scored** (`active/gates/notes/P7i2_theory.md`): f0, fgrows, ehat_L10, sameside10, proj, cost held (L345–L350); side missed (L351: "the decision quantity was not delivered").

**Status: open** (cause named). WHY-OPEN (L428, L433): the two-τ agreement rule plus W12 made the side undecidable whenever ê(0, 1e-4) > 0.05; TEST `active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md`. COVERED: P7i2.

## DF6. D6 why-test at CE θ_150 and θ_500: with an independent numerator the arms' scale leaves the cap and every arm lowers the F loss; with the self-memory numerator every arm is cap-set and raises it (measured; run d6_test_etaD)

**Labels:** 4 batches (61000–61003), 2 states, seed 5, CE, single-problem, **preliminary**; login05 CPU, not a gated run; read-only on DF7's saved states. Cap 0.999·ρ̂₂₄ (unit-direction estimate). F 2048, seed 31002, drawn on CPU (a CPU stream: the same set as neither GPU stream). η_self = −⟨mix, u⟩ / uᵀGu (d6_onestep.py L489–L492, the self-memory O4 numerator); η_D = −g_D·u / uᵀGu with g_D on D (1024 sequences, seed 63000). No SE (4 batches): E12 status not determined.

| state | arm | η_self | η_D | η_self/η_D | capped self / D | dec_self (capped) | dec_D |
|---|---|---|---|---|---|---|---|
| 150 | a09 | 0.0744 | 0.0089 | 8.4 | 4/4 / 0/4 | −0.02380 | +0.00249 |
| 150 | awa | 0.0575 | 0.0126 | 4.6 | 4/4 / 0/4 | −0.01149 | +0.00805 |
| 150 | b09 | 0.0745 | 0.0098 | 7.7 | 4/4 / 0/4 | −0.02187 | +0.00286 |
| 150 | bwb | 0.0577 | 0.0131 | 4.4 | 4/4 / 0/4 | −0.01079 | +0.00831 |
| 500 | a09 | 0.0667 | 0.0050 | 13.6 | 4/4 / 0/4 | −0.05092 | +0.00093 |
| 500 | awa | 0.0655 | 0.0051 | 13.2 | 4/4 / 0/4 | −0.04459 | +0.00101 |
| 500 | b09 | 0.0669 | 0.0051 | 13.5 | 4/4 / 0/4 | −0.05050 | +0.00095 |
| 500 | bwb | 0.0658 | 0.0051 | 13.1 | 4/4 / 0/4 | −0.04493 | +0.00101 |

(dec = mean over F of L₀ − L(θ + η u), positive = the loss decreases; means over the 4 batches.)
- Transport pairs at η_D (b − a, same batch and F), positive at 4/4 batches in every pair: k = 150 bwb − awa mean +0.000250 (~3% of dec_a), b09 − a09 mean +0.000366 (~15%); k = 500 bwb − awa +0.000006 (~0.6%), b09 − a09 +0.000012 (~1.3%).
- Per cell (not only arm means) the capped η_self step raises L_F in 31 of 32 batch-arm cells (RUNS.md L505).

**Sources:** `$SCRATCH/hn_logs/held/D6/test_etaD/TEST_RESULT.md` 47761eca870fcdfc92b27675e48dd4e5 (table and transport line), `result_nb4.json` c07a2a002e4ec5d9f9bbb69ea83106eb, `result_nb4.log` 9950a6b27e134728e49dd4309519fbdb, `test_etaD.py` 787cc8383851d975f3108c2c58f2bcdf (imports `bench/d6_onestep.py` 3798cd92…). Ledger: RUNS.md L505.

**Scored:** held (`active/gates/notes/D6_theory.md` L656). **Status: explained** for the scale (cause confirmed, MISS-ROUTED L657: self-projection numerator → cap; D6 rev 4.7 adopts the ḡ_D numerator). The transport readings at η_D are preliminary readouts (no SE); the 64-batch readout with crossed SE is D6 rev 4.7/4.8.

## DF7. D6 replay of published SOAP CE seed 5: F1c's trajectory reproduced and F20's θ_150 and θ_500 matched exactly; two states saved with D6's shadow readings (measured; run d6_replay_ce_s5, the exit-0 attempt)

**Labels:** seed 5, CE, published SOAP rate 0.025, K 600; a state replay; single-problem.
- REPLAY OK k = 10, 20; STATE MATCHES F20 k = 150 and k = 500, max rel 0.00e+00.
- STATE SAVED k = 150 md5 5cdec3c8e22cdb2cd93a933d38d86dd5 (shadow readings 148; g_a median 0.161, range [0.102, 0.399]; g_b median 0.159); k = 500 md5 67f6af5b753ed3e6d8d4902bdd52e6dd (shadow readings 201; g_a median 0.120, range [0.074, 0.242]; g_b median 0.119). ALLDONE replay 157 s; D6 OK.
- The k = 500 file differs in md5 from S5COMMON's (DF8, e5fc3049…) while both match F20's θ_500 at max rel 0: the files carry different shadow readings (201 against 200), not different weights.

**Sources:** node log `$SCRATCH/hn_logs/node/d6_replay_ce_s5.log` 5d307b83f5607d8586f606967142d148 L35–L43; `bso_D6/d6_replay_ce_s5/states/replay.json` 5d8e90822f9eea178a7466a539b79b20. Ledger: RUNS.md L504 (L477 is the failed attempt, exit 6, not a result).

**Scored:** held (`active/gates/notes/D6_theory.md` L599). **Status: explained.**

## DF8. S5COMMON replay of published SOAP CE seed 5: F1c's trajectory reproduced, F20's states matched exactly, four states saved with shadow gain readings (measured; run s5c_replay_ce_s5, the exit-0 attempt)

**Labels:** seed 5, CE, published SOAP rate 0.025, K 600; 4 states; single-problem; a state replay. Trained at the image default (TF32 on), as F1c (RUNS.md TF32 label block (b)).
- REPLAY OK k = 10, 20; STATE MATCHES F20 k = 150 and k = 500, max rel 0.00e+00 (reference md5 OK).
- STATE SAVED (md5; shadow readings; g_a median and range): k = 150 5cdec3c8e22cdb2cd93a933d38d86dd5 (148; 0.161 [0.102, 0.399]); k = 300 ce8098602bb46a914919a7dd4d81d90f (150; 0.156 [0.058, 0.382]); k = 500 e5fc3049803e01c81a104c6176cd5674 (200; 0.102 [0.070, 0.271]); k = 550 2458422d398713503f5bdca2caeb74a1 (50; 0.095 [0.051, 0.169]). T2CLIP 2/20, 3/20, 10/20, 7/20. ALLDONE replay 489 s.

**Sources:** `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/replay.log` 487897ccba1b3d2d17ea70c5fdd11470 L15–L24; node log `node/s5c_replay_ce_s5.log` 441be88efc819117d026184d05f3266c; `provenance_replay.txt` 59827bfc…, `states/replay.json` c6ebf3f5…. Ledger: RUNS.md L503 (L501, the killed exit-143 attempt, is not a result).

**Scored:** held (`active/gates/notes/S5COMMON_theory.md` L190). **Status: explained.**

## DF9. D6 one-step at CE θ_150 and θ_500, 64 batches: every arm is cap-set on most batches and raises the F loss at the self-memory scale; branch (C) at both weightings (measured; run d6_onestep_ce_s5)

**Labels:** seed 5, 2 states, CE, single-problem, **preliminary**; 64 batches; F 2048 (seed 31002), drawn at TF32 on (GPU): **not the same F as F18–F20, D3 or D4; compare only within D6** (RUNS.md TF32 label block (a)). G̃ from 4 readings (seeds 62000–); cap 0.999·ρ̂₂₄ (unit-direction estimate; "may have left R"). **Conditional on the scale's numerator:** η* uses the self-memory O4 numerator ⟨mix, u⟩ (d6_onestep.py L489–L492), so the decreases are capped-step readouts.
- Cap-set counts of 64 (a09 / awa / b09 / bwb): k = 150 64 / 60 / 64 / 60; k = 500 53 / 56 / 52 / 56.
- One-step dec (positive = decrease): k = 150 s 0.001201, a09 −0.034311, awa −0.015714, b09 −0.031398, bwb −0.01506; k = 500 s 0.00080618, a09 −0.060467, awa −0.058455, b09 −0.059934, bwb −0.058741.
- At (w_a, w_b): dec_a −0.01571 (SE 0.0017) at k = 150, −0.05845 (SE 0.0025) at k = 500; Z^A > 0 by 2 SE (0.00144, SE 0.00015; 0.002637, SE 0.00015); Z^B not < 0 by 2 SE (0.000811, SE 0.00011; 0.0002988, SE 7.5e-05).
- BRANCH CE (C) at (w_a, w_b) and at w = 0.9, C/C/C at 90/95/99%; "depends on T" not resolved (rescale check FAILS).
- Gains: g_a median 0.161 [0.102, 0.399] (k = 150), 0.120 [0.074, 0.242] (k = 500); |g_a − g_b| median 0.003 / 0.002, max 0.051 / 0.020. Guard share min 1.0000 / 0.9968, holds at 90/95/99% at both. Share ηλ̃p̃ > 1: 0.0066 / 0.0105. ONESTEP DONE 235 s.

**Sources:** `$SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5/onestep.log` 4d5ceab4d8079840886a040b804f0143 L3–L22; node log `node/d6_onestep_ce_s5.log` 71da3ef64452ec438a36e5e3bc1662eb. Contract rev 4.6 (0f3c2395…). Ledger: RUNS.md L502 and the knowledge read block after L505.

**Scored** (`active/gates/notes/D6_theory.md`): branch held via the dec_a precondition (L600, L699); gains, T*, guard held (L601–L603); S-energy missed (L604, MISS-ROUTED L609: proposer's facts-based range, read at capped η); "depends on T" held as "not resolved" (L605).

**Status: explained** for the sign (the self-projection numerator inflates the scale to the cap where the arms raise L_F; confirmed by DF6, MISS-ROUTED L657). The transport question is unanswered by this run; it is D6 rev 4.7/4.8 (COVERED: D6).

## DF10. D3 one-step at six states along published SOAP CE: O4's scale with the batch numerator (η*_B) is cap-set at every state and its step raises the F loss at every state; the set-D stand-in scale lowers it (measured; run d3_onestep)

**Labels:** seed 5, CE, published SOAP rate 0.025, 6 states (k = 105, 150, 305, 500, 545, 585), single-problem, **preliminary**; TF32 off; cap ρ̂₃₂ is a batch-k32 estimate (F21, estimate-relative), never R; η*_D is the set-D Φ₁ stand-in, never d*. cos(m, g_D) at these states is fact F22 (`knowledge/soap/FACTS.md`); this fact records the rest of the run's outcome.

| k | cap ρ̂₃₂ | s_A | Dn (SE) | status | η*_B raw → cap | η*_B Z (SE) | η*_D | η*_D side |
|---|---|---|---|---|---|---|---|---|
| 105 | 1.776 | 0.9476 | 2.045e-04 (2.92e-05) | resolvable | 3.716 → 1.776 | −8.297e-03 (4.45e-04) | 0.7245 | >0.5 |
| 150 | 1.942 | 0.4727 | 1.542e-03 (2.69e-04) | resolvable | 3.676 → 1.942 | −1.299e-02 (6.12e-04) | 0.479 | >0.5 |
| 305 | 4.735 | 0.5257 | 4.052e-04 (1.56e-04) | resolvable | 6.264 → 4.735 | −4.650e-02 (1.30e-03) | 0.4136 | indeterminate |
| 500 | 11.07 | 1.683 | 1.427e-04 (7.99e-05) | unresolved | 16.62 → 11.07 | none (state unresolved) | 1.305 | none |
| 545 | 25.46 | 2.417 | 5.439e-04 (9.55e-05) | resolvable | 27.01 → 25.46 | −6.891e-02 (1.63e-03) | 2.964 | >0.5 |
| 585 | 88.26 | 15.7 | 8.812e-04 (2.63e-04) | resolvable | 103.4 → 88.26 | −5.435e-02 (1.42e-03) | 14.17 | >0.5 |

- η*_B and η*_m are cap-set at every state; the η*_B step's dL_F is negative (the loss rises) at every state, and guard (a) (N(η*_B) not resolved negative) is not passed at any state; η*_m is indeterminate (cap kink, E12 (c)4) wherever resolvable.
- BRANCH TAKEN: step 6, (u) undecided (no rule met, including indeterminate states). Flops 1.834e+04 F (2.77e+12 flops), wall 31 s.

**Sources:** `$SCRATCH/hn_logs/bso_D3/d3_onestep/d3.log` 0ab992b2e93e98a08118a19e8d12e148 L22–L76; node log `node/d3_onestep.log` 41d7ff699acbcd12ebeb862ae027d985; `res/results.json` 1bc30d3d…, `provenance.txt` 60e8ca03…. Contract rev 3.6 (93809a46…). Ledger: RUNS.md L493, read block L494.

**Scored** (`active/gates/notes/D3_theory.md`): d3_onestep held (L470); etaB_150 and etaB_500 missed (L471–L472: raw 3.676 and 16.62, 4–15× above the proposer's bands); res500, res585 held (L473–L474); sA585cap missed (L475); branch held (L476); reta held (L477).

**Status: explained.** MISS-ROUTED L480–L481: η*_m/η*_D = m·u / g_D·u = 5.7–17.6, the self-projection numerator (a design using O4 must put an independent gradient estimate in the numerator); L482: the s_A cap guess was along another direction. Design fact: `active/inbox/2026-11-30_1920_knowledge-admin-km3_D3-onestep-fact.md`.

## DF11. D3 states: F20's θ_150 and θ_500 replayed bit-exact on F1c's trajectory, and four new states saved (measured; run d3_states)

**Labels:** seed 5, CE, published SOAP rate 0.025; a state replay; single-problem.
- PIN 150 OK and PIN 500 OK: θ_150, θ_500 and d_SOAP replayed bit-exact against `bso_A1s1a_pilot` (results.json b4d03042…) and `bso_A1s3_r1/state500` (results.json 670007d8…).
- STATE 105 / 305 / 545 / 585 OK, saved with SOAP's step: θ_105 e13229ae3f29be548d40873a795f7c31 (held 3.23471, lr 0.02063), θ_305 fd47804d808f0984fb737807fefe1f24 (2.75480, lr 0.01229), θ_545 5e6510edda15318b01416253b5a0bd01 (2.5234, lr 0.002292), θ_585 2f2bb1c6d3a7fb98dd242c9d8a61f744 (2.5057, lr 0.000625). D3 STATES OK.

**Sources:** node log `$SCRATCH/hn_logs/node/d3_states.log` 093344469027891efe48fa0fec2b7f2c L19–L30. Ledger: RUNS.md L492, read block L494.

**Scored:** held (`active/gates/notes/D3_theory.md` L469). **Status: explained.**

## DF12. D3 reproduction: F20's corner a at θ_150 reproduced to rel 0 with TF32 off (measured; run d3_repro)

**Labels:** seed 5, CE, 1 state; a reproduction check of a recorded fact (F20), TF32 off.
- ρ̂₃₂ 2.44651786712 here and in F20, rel 0.00e+00; ρ̂₂₄ 2.5602763333495195; s_A 0.5265592099738092; dec_F 0.0018832488678390824 (F20's corner a, 0.001883). D3 REPRO OK (≤ 1e-06 relative).
- Side by side (informational): D3's own batch-k32 cap estimate at this state 1.94186 against F20's D-based ρ̂₃₂ 2.44652.

**Sources:** node log `$SCRATCH/hn_logs/node/d3_repro.log` f7ab39617c97ef1ee1e3efda04106221 L19–L37. Ledger: RUNS.md L491, read block L494.

**Scored:** held (`active/gates/notes/D3_theory.md` L465). **Status: explained.**

## DF13. T6BIASMSE check at k ≤ 100: the MSE comparator test of OH1 v4's gain readout is not resolved, and the recomputed seed-6 bias_lw does not reproduce the logged value (measured; run t6biasmse_check_k100)

**Labels:** MSE, OH1 v4 arm 1 (ppool), seeds 5 and 6, from saved logs (no training), k ∈ (1, 100]; dof 1; single-problem, **preliminary**; gains are weight-basis stand-ins, never Theorem 12's χ_k.
- d = bias_lw − m. Matched median: seeds −0.0171 / −0.04327, mean −0.03019, SE 0.01308; two-sided (1 dof) m − 12.71·SE −0.19641 against 0.003: not resolved. Matched S-weighted: seeds +0.00722 / −0.01589 (opposite signs), mean −0.00433, SE 0.01155. As the note: seeds −0.01296 / −0.0365, mean −0.02473, SE 0.01177.
- m_med −0.00624 / −0.00724 (mean −0.00674, SE 0.00050). Recomputed blw_med −0.02335 / −0.0505 against the logged bias_lw −0.02395 / −0.0648 (`bso_OH1_v4_mse/summary_v4.txt` c356eea4… L34/L124): the seed-6 gap is unexplained.
- With KMAX = 52 the script reproduces t6bias_match_mse_tm5 (DF14) exactly.

**Sources:** `$SCRATCH/hn_logs/held/T6BIASMSE/check_k100/out_k100.txt` 0b3e080bc13a31e15ce683832ab53b61 (all lines), `out_k52.txt` 9846b8a3…, `match_mse_k100.py` a6f28764…; inputs `bso_OH1_v4_mse/mse_s{5,6}_a1.json` (a0bf2041… / 18d2a1a1…). Ledger: RUNS.md L490.

**Scored:** n.a. (a theory check); T6BIASMSE result note (2026-11-30_1844) routed MISS-ROUTED, no task.

**Status: open.** Why the recomputed seed-6 bias_lw (−0.0505) differs from the logged one (−0.0648): no task (theory: no reader). `knowledge/SUMMARY.md` R17, REQUESTED.

## DF14. T6BIAS MSE recheck at k ≤ 52 (measured; run t6bias_match_mse_tm5)

**Labels:** MSE, arm 1, seeds 5 and 6, from saved logs; **k ∈ (1, 52]** (match_mse.py L18/L25), not the summary's k ≤ 100; dof 1; preliminary; stand-in gains.
- Per-tensor S-weighted d: seeds 0.12848 / 0.13301, mean +0.13075, SE 0.00226 (one-sided m − 6.31·SE +0.11647; two-sided m − 12.71·SE +0.10202 against 0.003).
- As the note: mean +0.08403, SE 0.03821 (one-sided −0.15720, two-sided −0.40141). Matched median: seeds 0.11399 / 0.03492, mean +0.07446, SE 0.03954 (−0.17517, −0.42788).

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS_res_check/match_mse_out.txt` 53a3a2bfd92840075fc0c464a5d23f56 (4 lines); script match_mse.py 881c13e9…. Ledger: RUNS.md L489.

**Scored:** n.a. (theory check). Theory did not use these numbers: the k ≤ 52 phase did not reproduce the logged MSE bias_lw sign (`active/gates/notes/T6BIAS_theory.md` L279); followed by DF13. **Status: explained** (phase mismatch); the remaining reproduction gap is DF13's.

## DF15. T6BIAS CE recheck at k ≤ 100: the comparator difference d between the logged bias and the estimator's bias is positive at all three seeds, beyond 2.92 SE one-sided (measured; run t6bias_match_tm5)

**Labels:** CE, OH1 v4 arm 1 (ppool), seeds 5, 6, 7, from saved logs, k ∈ (1, 100], 20 tensors per seed; preliminary; stand-in gains.
- As the note (median bias_lw − S-weighted m): seeds 0.01733 / 0.03808 / 0.03628, mean +0.03056, SE 0.00664; one-sided m − 2.92·SE +0.01118, two-sided m − 4.30·SE +0.00200 (against 0.003).
- Matched S-weighted: mean +0.02922, SE 0.00683 (+0.00928; −0.00017). Matched median: mean +0.03101, SE 0.00662 (+0.01168; +0.00252).
- Per seed: blw_med 0.01616 / 0.03551 / 0.03499; m_med −0.00168 / −0.00328 / −0.00141 (mean −0.00212, SE 0.00058).

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS_res_check/match_out.txt` 7bd98f9d84ee4981a5351a251a17482a; script match.py 65dcd5df…; inputs `bso_OH1_v4_ce/ce_s{5,6,7}_a1.json`. Ledger: RUNS.md L488.

**Scored:** n.a. (theory check), cited by `active/gates/notes/T6BIAS_theory.md` L276 ("S7: RESOLVED (CE)", one-sided). **Status: explained** (the CE miss is the comparator, not the estimator, by the one-sided rule fixed in advance).
