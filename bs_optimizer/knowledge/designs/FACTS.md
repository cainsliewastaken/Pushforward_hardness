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

*Pointer (knowledge_admin:km3, 2026-12-01, appended; the text above is unchanged):* the design-fact submission r2 cited above is superseded by r3, `active/inbox/2026-12-01_1345_active-admin-am4_BESTGAIN-grid-design-fact-r3.md` (md5 b1e26f279976ff461eee482063dbbcce); cite r3.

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

## DF16. T6BIAS jackknife check: the raw ratio estimator's small-window bias is negative and small at every phase, while the logged bias b is positive (measured; run t6bias_jack_tm5)

**Labels:** CE seeds 5 and 6, MSE seed 5; OH1 v4 arm 1 (ppool) logs only, no training; CPU; single-problem, **preliminary**; gains are weight-basis stand-ins, never Theorem 12's χ_k. A feasibility check for T6BIAS, not a design result.
- Jackknife bias of the raw ratio, median by phase k ≤ 52 / 52–100 / 100–300 / > 300: CE s5 −0.0014 / −0.0005 / −0.0003 / −0.0001; CE s6 −0.0030 / −0.0009 / −0.0007 / −0.0002; MSE s5 −0.0084 / −0.0048 / −0.0024 / −0.0014 (jack_out.txt L1–L12).
- The logged b medians in the same phases are positive: CE s5 +0.0021 / +0.0006 / +0.0004 / +0.0001; CE s6 +0.0066 / +0.0012 / +0.0008 / +0.0003; MSE s5 +0.0259 / +0.0151 / +0.0071 / +0.0022 (same lines).

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/jack_out.txt` d55201a9635ff9e71d221f65308512a7 (12 lines, re-read), script jack.py 51096dd7d494427d77d21f77a03b0fe0; inputs `bso_OH1_v4_ce/ce_s5_a1.json` 9827064c…, `ce_s6_a1.json` 63248db7…, `bso_OH1_v4_mse/mse_s5_a1.json` a0bf2041…. Ledger: RUNS.md L479.

**Scored:** n.a. (theory feasibility check; no prediction). Used by T6BIAS rev 1.3–1.5 (jackknife medians).

**Status:** the sign difference between the estimator's own bias and the logged b is T6BIAS's comparator question: **explained** on CE (DF15, the comparator, resolved one-sided); **open** on MSE (DF13; `knowledge/SUMMARY.md` R17, REQUESTED).

## DF17. T6BIAS bootstrap (probe 13): on synthetic windows the clip alone carries a large bias at low χ, and the jackknife-plus-b correction does not see it; on the logs the full estimator's bootstrap bias is small (measured; run t6bias_boot13_tm5)

**Labels:** (A) synthetic iid windows (a model, not the bench); (B) CE seed 5 and MSE seed 5 logs, k ≤ 100, arm 1 only; CPU; preliminary; stand-in gains.
- (A) At χ = 0.05 the clipped estimator's true bias is +0.0473 (T = 3), +0.0355 (T = 5), +0.0219 (T = 10), +0.0090 (T = 26), while the unclipped (gw) bias is −0.0001 to −0.0014 and mean(jk + beff) is −0.00003 to −0.00090; at χ = 0.3 every bias is below 0.0023 in size (boot13_out.txt L2–L13).
- (B) Bootstrap bias of the full estimator, median: CE s5 k ≤ 52 −0.0001, 52–100 −0.0002; MSE s5 k ≤ 52 −0.0017, 52–100 −0.0003 (q90 +0.1375 in the MSE 52–100 phase) (L15–L18).

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS13_check/boot13_out.txt` caf41177a3c320774518fe3702f21b04 (18 lines, re-read), script boot13.py c09acba5f1d7b67aecf864b211c67e90; inputs ce_s5_a1.json 9827064c…, mse_s5_a1.json a0bf2041…. Ledger: RUNS.md L480.

**Scored:** n.a. (theory feasibility check). Cited by T6BIAS rev 1.4 (as probe13).

**Status: explained** within its model: the low-χ bias is the clip's (max(0, ·) of a noisy ratio near 0), which a linear correction cannot remove; DF18 measures how much the bootstrap recovers.

## DF18. T6BIAS bootstrap (probe 14): the bootstrap recovers the true bias at χ ≥ 0.3 but only 0.18–0.44 of it at χ = 0.05; on the logs the CE readout's bootstrap bias meets outcome A, and the MSE early-phase bias is −0.016 (measured; run t6bias_boot14_tm5)

**Labels:** (A) synthetic (model); (B) CE seeds 5, 6, 7 and MSE seeds 5, 6, arm 1, from logs; CPU; dof 2 (CE) / 1 (MSE); preliminary; stand-in gains.
- (A) Ratio of mean bootstrap bias to true bias at χ = 0.05: 0.20 / 0.25 / 0.35 (ρ = 0, T = 3 / 5 / 10) and 0.18 / 0.22 / 0.44 (ρ = 0.5); true bias +0.0198 to +0.0469 there. At χ ∈ {0.30, 0.95} the largest gap between bootstrap mean and true bias is 0.0022 (ρ = 0.5, T = 5, χ = 0.30: true +0.0012, boot −0.0010) — the basis of T6BIAS's 0.003 floor (boot14_out.txt L1–L19).
- (B) S-weighted bootstrap bias, k ≤ 100: CE seeds −0.00118 / −0.00264 / −0.00133, mean −0.00172, SE 0.00047, m + t·SE −0.00036 < 0.022 → outcome A (L34). MSE k ≤ 52: −0.01616 / −0.01659, mean −0.01637, SE 0.00021 (L35); MSE k 52–100: −0.00328 / −0.01121, mean −0.00724, SE 0.00396 (L36).

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/boot14_out.txt` on disk 66c737630f047e4e157bd64c0463933b (its own L38 line a1435bda… predates its final write), script boot14.py abff0c0d065522923bc2435f42803dd7; inputs ce_s{5,6,7}_a1.json 9827064c… / 63248db7… / b9d3ca82…, mse_s{5,6}_a1.json a0bf2041… / 18d2a1a1…. Ledger: RUNS.md L481.

**Scored:** n.a. (theory check); its outcome rule is T6BIAS rev 1.3–1.5's (A if m + t·SE < 0.022).

**Status: explained** (A: a property of the bootstrap at a clipped, low-χ estimator, DF17; B: the CE readout bias is small, outcome A). The MSE early-phase −0.016 enters DF13's open comparison (R17).

## DF19. T6BIAS clip weight: the clip touches at most 0.8% of the S-weight on CE and MSE seed 5, but 12.4% (r > 0.9) at MSE seed 6 (measured; run t6bias_clipfrac_tm5)

**Labels:** CE seeds 5, 6, 7 and MSE seeds 5, 6, arm 1 logs, k ≤ 100; CPU; preliminary; stand-in gains.
- S-weight of windows with r < 0.1 / r > 0.9: CE s5 0.003 / 0.000, s6 0.000 / 0.000, s7 0.007 / 0.000; MSE s5 0.008 / 0.013, s6 0.000 / 0.124. Window length T median 21 / 16 / 21 (CE), 36 / 28 (MSE); minimum 3 everywhere (clipfrac_out.txt L1–L5).
- T6BIAS rev 1.5's "clip S-weight ≤ 0.7%" holds for CE (r < 0.1, largest s7 0.007) only; MSE seed 6 has 0.124 at r > 0.9.

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/clipfrac_out.txt` e5063d45e97bfd9bc23256fa552e511a (5 lines, re-read), script clipfrac.py d9a9f869dd953f31e91e812c3e9757bd; inputs as DF18. Ledger: RUNS.md L482.

**Scored:** n.a. (theory feasibility check).

**Status: open** for MSE seed 6. *Interpretation (knowledge, unverified):* seed 6 is also the seed whose recomputed bias_lw does not reproduce the logged value (DF13); a 12.4% upper-clip weight is one per-step readout difference between the two seeds that the recomputation's row selection could treat differently. Added to R17's evidence (`knowledge/SUMMARY.md` R17, REQUESTED).

## DF20. D4 reproduction: F20's θ_150 and SOAP's step reproduced exactly on F1c's trajectory, four states saved (measured; run d4_repro_ce)

**Labels:** published SOAP (soap.py d90c23e2…, unmodified), CE, seed 5, rate 0.025, replayed at the image default (TF32 on, the setting F1c and F20 were trained at; RUNS.md TF32 label block (b)); a state replay, not a comparison; 1 seed, single-problem.
- D4 REPRO OK; PINS OK. Held-out at k = 150 3.050064564 and k = 500 2.550559759, equal to F1c's logged values; θ_150 pin 9fd7c960… md5_ok, max |diff| 0 for θ and d_SOAP (repro_r22.log L13–L18; `node/d4_repro_ce.log` L39, L41).
- SOAP's call rebuilt from each saved state: rel 2.83e-06 (k = 150), 4.4e-06 (300), 1.31e-05 (500), 2.62e-05 (550) (repro_r22.log L13–L16).
- Saved states (results.json manifest; md5sum agrees, RUNS.md read block L485): state_k150 fcae3116e772a67c7e8d130ba9830d76, k300 99d55941901e7af792616b4cadb29aaf, k500 366d11c86e94ecb6b1be96ed4a571e8b, k550 cc35f86585ccef124b320ce4389975a5.

**Sources:** `$SCRATCH/hn_logs/bso_D4/repro_r22.log` 7b2e455c3cba2d2aae02963cabd28386 (re-read L13–L18); `node/d4_repro_ce.log` 84f1c1ec934297ba73dafa1c982ffba9; `bso_D4/repro_r22/results.json` 4b6c066e28b0db71ebe3a80eddea4504; code run_d4.sh baabf9bb…, d4_onestep.py adc97393…; contract rev 2.2 (2c432af8…); host login03, A100-PCIE-40GB. Ledger: RUNS.md L476 and the read block L485.

**Scored:** held (`active/gates/notes/D4_theory.md` L385). **Status: explained.**

## DF21. D4 one-step at CE θ_150: STOPPED by the designed INVESTIGATE before any arm was compared; at the stop the oracle x on D is not resolved at the contract's 10%, and the carried prior points against x (measured; a stopped run; run d4_onestep_ce)

**Labels:** **a stopped run** (designed stop marker; exit 2, recorded by the wrapper as exit = 6); 1 seed, 1 state (CE θ_150 of published SOAP, rate 0.025), single-problem, preliminary; D 1024 sequences drawn at TF32 off (seed 31001); no arm compared, no late state reached. The readings are what the run printed before its stop.
- At k = 150: c 0.0187457; |x| 0.1572, |m⁻| 0.07717, |x̃| 0.1835, cos(m⁻, x) −0.1229; x half-split 0.3338·|x̃| (stop > 0.1: fired); G half-split 0.0548 (stop > 0.2: inside); A0 on the training batch against SOAP's own step rel 0.0672 (onestep_r22.log L13).
- MINRES on G_D (1024 rows): x̃ solve 250 iterations, recursion residual 0.0764 / 0.0527 / 0.0434 at 64 / 128 / 250; range residual |(I − Π)x̃|/|x̃| 0.04343; normal-equation residual 0.000642; x solve |r_x|/|x| 0.005975 (L14). "INVESTIGATE: k=150 x half-split error 0.3338 > 0.1 |x~|" (L15), stopped at 78.1 s (L16).

**Sources:** `$SCRATCH/hn_logs/bso_D4/onestep_r22.log` c3c27760ad7801247afa82b7c2fd9261 (re-read L10–L16); `node/d4_onestep_ce.log` eab4e951cd9e8537d17cfcec69f34add (L42/L44, same lines); partial `bso_D4/onestep_r22/results.json`. Ledger: RUNS.md L478 and the read block L486.

**Scored:** missed (`active/gates/notes/D4_theory.md` L299: the oracle x on D is not resolved at the 10% the contract set; no arm prediction tested). MISS-ROUTED to D4 rev 2.3 (L304: a stop derived from L9's precision, |D| ≈ 1.14e4 or a noise-corrected P̂), with TEST (L305: x on 8 disjoint groups of 128 from D, noise against |D|).

**Status: open**, routed: why x is not resolved at |D| = 1024 is D4 rev 2.3's test (D4_theory.md L305). The sign cos(m⁻, x) −0.1229 at θ_150 is the same reading as BESTGAIN's uphill prior on OH1 v4 states (DF1); theory cites it in the prior-why request (R14's cover, in part).

## DF22. BESTGAIN feasibility (t12feas): the loss-weighted per-state gain target on MSE is 0.659 / 0.569 / 0.225 at k = 60 / 100 / 300, with a bootstrap spread over directions of 0.003–0.005 (measured; run t12feas)

**Labels:** MSE, seed 5, MSEgap arm B's saved states k = 60, 100, 300 (arm 1's trajectory), one step's readings per state; CPU, read-only; a feasibility check, not a design result; preliminary; the target is a one-step plug-in, diagonal in SOAP's basis, a weight-basis stand-in, never Theorem 12's χ_k; the spread is over directions at one batch (no batch or seed spread).
- gW = Σw(ν² − ς̂²)/Σwν², w = 1/λ̂: k = 60 0.659 (n 79870, bootstrap sd 0.003), k = 100 0.569 (n 80405, sd 0.004), k = 300 0.225 (n 79326, sd 0.005). With λ̂ floored at its q.01 / .05 / .2 quantile: 0.659 / 0.659 / 0.664; 0.570 / 0.572 / 0.583; 0.226 / 0.230 / 0.239. Neff(w·ν²) 6856.5 / 7604.6 / 18044.6; top-0.1% share 0.06 / 0.06 / 0.02 (t12feas_out.txt, 3 lines).

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/BESTGAIN_audit/t12feas_out.txt` 41676325c3ca25894f37fdbc3c98b5bb (re-read), t12feas.py cb80128084c6d1408155f81bb16a542f; inputs `bso_MSEgap_B/mse_s5_gapB_states/state_k{60,100,300}.pt` 8ae25825… / 6526b2ff… / e6b5a969…. Ledger: RUNS.md L474.

**Scored:** n.a. (feasibility). Used by `active/gates/notes/BESTGAIN_theory.md` L31 (T1: 0.225 moves by < 0.01).

**Status: explained** as a measurement (the target can be read to ±0.005 at one state). Agrees with DF23 (0.569, 0.225). Why the gain that minimises the loss differs from 0.1 is R14's open question.

## DF23. Gain-target check (gaincheck) on MSE: the derived ppool gain tracks Theorem 5's one-step target, and the loss-weighted target (5W) is about half of ppool at k = 300 (0.225 against 0.468), still above 0.1 (measured; run gaincheck_tm5)

**Labels:** MSE, seed 5, MSEgap arm B's saved states k = 60, 100, 300; CPU, read-only; preliminary; every gain is a one-step plug-in in SOAP's basis (diagonal, order 1, R dropped), a weight-basis stand-in, never Theorem 12's χ_k; G ≈ α·G̃ is a proxy (one scalar per state). CE control: not computable (no per-direction CE state saved).
- S-weighted pooled over tensors (RESULT.md table): k = 60 (cap-set, η*/c 1.65): ppool used 0.656, one-step gI 0.827, gW 0.659, g*_{G̃,c} proxy 1.087 (cap-set: the open case, not read); k = 100 (η*/c 1): 0.819 / 0.856 / 0.569 / 0.569; k = 300 (η*/c 1): 0.468 / 0.389 / 0.225 / 0.225.
- Per-direction S-weighted corr(1/λ, χ_q) ≈ 0 (|r| < 0.07).
- tm5's own scoring of PREDICTION.md (RESULT.md): 1 missed (ppool 0.468 against 0.3–0.4; a different estimator of the same quantity), 2 held on 5 of 7 large tensors, 3 held (0.225 in 0.10–0.25), 4 held, 5 not measurable.

**Sources:** `$SCRATCH/hn_logs/held/masters/theory5/gaincheck/RESULT.md` e04064579375c8cb57dbc586973eaa1a (re-read), gaincheck_out.txt 1e16754589255fa58a94c544aabf3241, gaincheck.py b7893d006332e811297c52f0080f1c27, PREDICTION.md 312508c4d15cc01574ef1dc957568b64. Ledger: RUNS.md L469.

**Scored:** no SCORED line in a gate note (tm5 scored its own predictions in RESULT.md, above); cited by `active/gates/notes/OHCE_theory.md` L205 (MISS-ROUTED target of ohce_readout_k100_sign) and `MSEgap_theory.md` L864.

**Status: open.** Not settled (RESULT.md): whether the remaining factor of about 2 (0.225 → 0.1) is G ≠ αG̃, one-step noise, or neither; nothing on CE. Since then BESTGAIN measured the per-step best gain at a shared prior at 0.45–0.72 on MSE (DF2). The contrast with the arms' own runs is `knowledge/SUMMARY.md` R14 (absorbs R12), REQUESTED.

## DF24. MSEgap arm B, one step at four shared MSE states: the fixed gain's shadow step decreases the loss more early (k = 60, 100), the derived gain's step decreases it more late (k = 300, 500) (measured; run msegap_B_s5_try3)

**Labels:** MSE, seed 5, arm 1's replayed trajectory (ppool), states k = 60, 100, 300, 500; paired u_c − u1 on the 1024 pool, u_c = read-only fixed-gain 0.1 shadow with its own memory, u1 = arm 1's ppool direction; negative = u_c decreases more; SE per sequence (E12 (b)'s batch component not included); 1 seed, single-problem, preliminary; gains are weight-basis stand-ins.
- (i) at O4's η* / (ii) at the real-loss line optimum: k = 60 −1.0626 (SE 0.027) / −1.0624 (SE 0.027); k = 100 −1.8044 (SE 0.013) / −1.7758 (SE 0.014); k = 300 +0.015621 (SE 0.0017) / +0.015948 (SE 0.0015); k = 500 +0.0092863 (SE 0.0011) / +0.0079818 (SE 0.00085) (`node/msegap_B_s5.log` L86–L92). Every difference ≥ 2 SE; (i) and (ii) agree in sign at every state.
- REPLAY OK: 50 held-out points k ≤ 500 equal mse_s5_a1.json (worst rel 0); u1 reproduces the logged ρ̂²⁴ / ρ̂³² / η* / η at every state (L84–L91). Replay end/floor 11.8995 at k = 500 (summary_gap_s5.txt L2), not a new arm.

**Sources:** `$SCRATCH/hn_logs/node/msegap_B_s5.log` d2bcd78e10f8e71f184a47c606cdc3a4 (re-read L84–L92); `bso_MSEgap_B/mse_s5_gapB.log` 01cbeb07…, `mse_s5_gapB_onestep/onestep.json` 24bb13f09d86b68d4d1141191e80d7d9, `summary_gap_s5.txt` a5576223a438c4772ca7f2053871b477; states state_k60/100/300/500.pt 8ae25825… / 6526b2ff… / e6b5a969… / e67f6e93…; contract rev 5.2 (090e6bf1…). Ledger: RUNS.md L468 (L450–L453: the earlier stopped and refused attempts).

**Scored:** `active/gates/notes/MSEgap_theory.md` L858 msegap_B_s5_etastar_k60 held; L859 msegap_B_s5_etastar_late missed; L860 msegap_B_s5_lineopt missed; L861 msegap_B_s5_theory_i missed (not measurable by design). Routed: WHY-OPEN L885–L886 and L894–L895 to the prior-why test (BGPRIOR rev 3).

**Status: open.** Why the sign flips between early and late states, and why the fixed gain wins where each gain carries its own memory but loses at a shared prior (DF1, DF2): `knowledge/SUMMARY.md` R14, REQUESTED (theory's BGPRIOR covers the one-step part).

## DF25. OHCE readout of OH1 v4 CE, 3 seeds: the fixed gain is lower early (k = 100, resolved), and the gap closes by the end (measured; run ohce_readout)

**Labels:** CE, seeds 5, 6, 7, OH1 v4's saved runs, no training; CPU; paired arm 1 (ppool) − arm 2 (const 0.1) held-out ÷ floor; 3-seed convention |t| > 2.92; single-problem, preliminary; "gain" is the pooled weight-basis estimator (CE has no per-mode form, BEST_STEP §8 L189).
- k = 100: +0.0181 / +0.0517 / +0.0357, mean +0.0352, SE 0.0097, t +3.63, resolved, arm 2 lower at 3/3; k = 300: −0.0117 / +0.0329 / +0.0153, mean +0.0122, SE 0.0130, t +0.94; k = 600: −0.0247 / +0.0326 / +0.0034, mean +0.0038, SE 0.0166; end: −0.0229 / +0.0333 / +0.0026, mean +0.0043, SE 0.0163 (ohce_readout.log L34–L37).
- Late gain gap d_g (k > 300) 0.0207 / 0.0308 / 0.0221; hb-type late ḡ 0.1580 / 0.1511 / 0.1542. Flops: arm 1 119.5 + diagnostics 133.9 = 253.4 F/step, arm 2 115.0 + 133.9 = 248.9 F/step (= FL1 item 5). Cap-set share k ≤ 100 (arm 1 / arm 2): 0.270 / 0.390, 0.190 / 0.260, 0.140 / 0.320 (RUNS.md L464; OHCE_RESULT.md).

**Sources:** `$SCRATCH/hn_logs/held/OHCE/ohce_readout.log` c3749dac4cfdddb638bbb7bb271ca2ee (re-read L34–L37), OHCE_RESULT.md 338296cc5112c05ae246e0ab18087125, ohce_results.json ac60e5335ff6a1f86e33d7cb69c6c684, ohce_readout.py cf297bc9aa2e910772c92687f72eac6a; inputs `bso_OH1_v4_ce/ce_s{5,6,7}_a{1,2}.json`; contract OHCE rev 1.3 (c6d7683e…). Ledger: RUNS.md L464.

**Scored:** `active/gates/notes/OHCE_theory.md` L192–L198: flops held, dg_late held, hb_late held, k100_sign missed, k100_resolved missed, k300_resolved held, outcome held ((ii), the modal outcome, weakly). Routed: WHY-OPEN L222–L223 to the prior-why test.

**Status: open.** Why the fixed gain leads early on CE (and then the lead closes): `knowledge/SUMMARY.md` R14 (absorbs R13), REQUESTED; the paired end difference's sign change across seeds is R10, REQUESTED.

## DF26. MSEgap arm A: replaying arm 1's gain levels as a fixed schedule ends with arm 1, not with the fixed gain (end/floor 11.6658 against 11.3533 and 3.9891) (measured; run msegap_A_s5_try3)

**Labels:** MSE, seed 5, 600 steps; arm A = arm 1's per-tensor 50-step-block median gain replayed as a fixed schedule (gain = sched); 1 seed, single-problem, preliminary; end losses are fact-based (BEST_STEP §8 L191); gains are weight-basis stand-ins.
- End/floor (mean of held-out k 580 / 590 / 600): arm A 11.6658; arm 1 (ppool) 11.3533; arm 2 (const 0.1) 3.9891 (summary_gap_s5.txt). A − arm 1 = +0.3125; A − arm 2 = +7.6767. Contract seed-5 rule (≥ 9 "with arm 1", ≤ 6 "with arm 2"): "with arm 1".
- Schedule check: "logged g == schedule exactly: yes" (11980 tensor-steps); non-finite none; rises 0 (RUNS.md L454).

**Sources:** `$SCRATCH/hn_logs/bso_MSEgap_A/summary_gap_s5.txt` 2126798876891a2f3481da7feb39f379 (re-read), `mse_s5_gapA.json` 037444868997095ca2f883bcfe837405, `mse_s5_gapA_schedcheck.txt` 7ebaf9f0…, `provenance_a1_s5.txt` 365d01ff…; `node/msegap_A_s5.log` 4e36bffa03f16f5892438b8832de9979; contract rev 5.2 (090e6bf1…); reference jsons mse_s5_a1.json a0bf2041…, mse_s5_a2.json d9fc47f0…. Ledger: RUNS.md L454 (L450, L452: the aborted and stopped attempts).

**Scored:** held (`active/gates/notes/MSEgap_theory.md` L840: the modal branch "with arm 1"; the schedule computation exact).

**Status: explained** at its own question: on MSE seed 5 the gap between the arms is carried by the gain's level, not by ppool's per-step estimation noise (MSEgap_theory.md L842). Why that level loses on the arms' own runs while the derived gain wins at a shared prior (DF2): R14, REQUESTED.

## DF27. P7 rev 5.1 item 2: lagged operator solves mostly fail to converge, no lag's r(L) is resolved, and the design lag falls back to L = 10 (measured; run p7r5_item2)

**Labels:** CE, published SOAP rate 0.025, seed 5, states k = 500, 550 (rule) and 400 (reported); lags L 0 / 5 / 10 / 30 / 100; N 1024, NA 1024, NF 2048, CGLS target 0.05, cap 2000; u_L = −G_{k−L}⁺ḡ, a stand-in (kernel lag L); every ρ̂ a root-test estimate, never R; 1 seed, 1 state per k, single-problem, preliminary.
- Solves: 4 of 15 converge (every L = 0, k = 550 L = 5 at 898 iterations); the rest hit the cap, final true residual 0.25–6.80 (item2.log, e.g. L30, L64, L164). "(H1) not shown" at 11 of 15.
- Paired r(L), final iterate, cap 32 (cap 24 where 32 is missing): k = 500 L5 0.977 (± 0.079), L10 0.953 (± 0.067), L30 0.878 (c24), L100 0.849 (c24); k = 550 L5 0.374 (± 0.143; the one converged lagged solve, not resolved: half-width 0.143 > 0.10), L10 0.939 (± 0.039), L30 0.834 (± 0.100), L100 1.061 (c24); k = 400 L5 0.618, L10 0.716, L30 0.885 (c24), L100 0.900 (c24) (RUNS.md L447; item2.log L73, L107, L250, L284, L374).
- Rule (largest lag with q95(r) < 0.2 among resolved lags): not readable at k = 500 and 550, so the fallback L = 10 is printed. NONFINITE 5: ρ̂₃₂ of the unscaled final u_L at τ = 1 (|u| 4.9e5–1.5e6), investigated (`active/gates/notes/P7_theory.md` L696).

**Sources:** `$SCRATCH/hn_logs/bso_P7r5_item2/item2.log` c018254fe0709906f45f21cf3e953e95 (re-read), `out/results.json` 31fc66ff91b8599772bb9f80f53b77d4, provenance.txt 21729a5c…; `node/p7r5_item2.log`; contract rev 5.1 (eb711c53…). Ledger: RUNS.md L447.

**Scored:** missed (`active/gates/notes/P7_theory.md` L704: every modal outcome missed). WHY-OPEN L728, L735 to P7i2 (lag-convergence why, rev 1.7); DF5 is P7i2's first run.

**Status: open**, COVERED: P7i2 (`knowledge/SUMMARY.md`, the P7i2 bullet).

## DF28. Tb smoke, CE: published Muon's step at state 150 split by parameter group, at smoke sizes; Muon's s = 1 step raised the loss on the smoke F, so the shares are not parts of a decrease, and both restricted rays were unconverged (measured, SMOKE; run tb_smoke_ce)

**What a smoke may be read for.** Contract rev 2.2 (`active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md`, md5 8d32940b…) L46: the smoke of the exact command is a pre-run check, "printing the group norms of d, the s = 1 shares, the bind flags and the solves' residuals at 64 and 250", with the replay check and the group-mask precondition. So the checks below are its result. **Every number here is a smoke number at smoke sizes (N 64, NA 64, NF 128, smoke=True), not a T-b measurement; none answers T-b's decision or R8.**

**Labels.** Published Muon (`SingleDeviceMuonWithAuxAdam`, muon.py 94073fa1…), CE, seed 5, K 600, MF3 pair lr_M 0.04, aux 0.16; one state (150); 1 seed; single-problem; smoke; preliminary. Replay at the image default (TF32 on); sets D 31001, F 31002, A 31021 drawn TF32 off (node log L43). Every ρ̂ is a root-test estimate (order 32, also 24), never R. Rays r_μ, r_a are order-1, block-restricted stand-ins (CG iterates), never d*.

**Checks (passed).**
- Replay: REPRODUCES at steps 10, 20 against MF3's json (k=10 4.821674346923828, k=20 4.053144454956055, abs diff 0.0); other steps max |diff| 0.0; saved states 150/300/500 diff 0.0; "flags none", replay report flags [] (replay.log L8–L9; node log L51–L52, L68).
- Groups: Muon group = the 12 hidden 2-D block matrices; aux = emb, pos, b0.c1, b0.c2, b1.c1, b1.c2, head, hb (numel 55296 / 26848); call-1 values equal init by name: True (node log L47; results.json `groups`).
- Group norms at state 150: |d| 5.89091, |d_μ| 0.769783, |d_a| 5.8404; |d_μ + d_a − d|/|d| = 0 (identity_check 0.0) (s150.log L12).
- Ray operator checks: output outside group 0, input masked True; symmetry 1.7e-16 (μ) / 5.6e-16 (a); |PGv − PGPv|/|PGv| 0.202 (μ) / 0.869 (a) (s150.log L14–L15).
- NONFINITE 0; nonfinite_paths []; complete True; import subset check exit 0; PROVENANCE UNCHANGED (doc-only commits since start: 2); TB OK (node log L67–L71).

**Readings at s = 1 on F (128 smoke sequences, seed 31002; bootstrap 200, q05–q95) — smoke numbers** (results.json `s1`):
- dec(d) −0.013199329804343251 (boot sd 0.0079, q05–q95 [−0.02604, 0.000316]); dec(d_μ) +0.01204220055645792 (sd 0.0020); dec(d_a) −0.004560274731110588 (sd 0.0066); interaction −0.020681255629690583 (sd 0.0003).
- share_μ −0.9123 ([−4.3842, 3.4573]); share_a 0.3455 ([−1.0254, 2.2547]); interaction/dec(d) 1.5668 ([−4.7119, 6.0724]); precision_20pct_met False for all three.
- FLAG (new): `dec(d) <= 0 on F at s = 1` — the code's label "shares are not parts of a decrease". At smoke size the bootstrap interval of dec(d) reaches +0.000316, so the sign is not resolved there.
- s = 1 inside the estimate (1 < 0.999·ρ̂₃₂): d, d_μ, d_a all True (ρ̂₃₂ 3.508 / 7.171 / 5.268).

**Line optima and rays — smoke numbers** (s150.log L14–L32):
- Rays UNCONVERGED (new): r_μ residual 0.249 at 64 → 0.166 at 250, order-1 decrease change 0.53; r_a 0.367 → 0.171, change 0.452 (contract L33: >20% → "against an unconverged ray").
- Line on A, scored on F: d s_line 0.5144, dec_F 1.9074e-02; d_μ 1.543, 1.3177e-02; d_a 0.5263, 1.6712e-02; r_μ 0.02204, 1.2004e-02, **cap-set** (bind True, m 0.9876; "cap-set, E8: ray length inside the estimate, not operator quality"); r_a 0.03061, 2.9648e-02, not cap-set. The rays' s = 1 lies outside the estimate (ρ̂₃₂ 0.02206 / 0.04497), the parts' s = 1 inside.
- Fractions: μ 1.0977 ([0.6169, 1.8779]), a 0.5637 ([0.3632, 0.7985]); readable for (a): False for both (unconverged rays; r_μ also cap-set).
- Cost: 8.32e11 flops this smoke (contract estimate 1.61e13 per state at full sizes; the code projects 1.32e13).

**Sources (md5 recomputed).** Node log `$SCRATCH/hn_logs/node/tb_smoke_ce.log` 37bf8cbe79f2543a1c25a7ffd7d048e2; `tb_smoke_ce_repro.log` 875d2bfda37a40b03731a5cfb680fb74; check_repro `check_repro_2026-12-01_210501_1092821_AOuu_login06.log` (REPRO OK 1.3642); `$SCRATCH/hn_logs/bso_Tb/smoke_ce/provenance.txt` 464d1a01c66c188693b215a39ea2679d; `replay.log` 84c6a7b87eb1b80e849039fac99222d1; `replay/results.json` 8e64ebbcf47c9873323653e925ee56e5; `s150.log` 186d3dc56bcfb19628ffee83de8de152; `s150/results.json` 1499ba8de6a9ba3b512a9effcd0549b2. Code: run_tb.sh 27e78cf3…, tb_split.py d7d41ec6…, bso.py 6e264a04…, rootR.py 9cdfc153…, stepgap.py 8d397113…, series.py 3ee90f93…, yardstick_seq.py 4e4526aa…, a1s1b_red.py 19f707c2… (s150.log L3–L10). Host login06, done.txt L213 (runq) / L214 (login_run), exit 0, gate Tb; HEAD b4772b74 → 378b6dce. RUNS.md row tb_smoke_ce (L549) and its knowledge read block.

**Score.** pending (no `SCORED: tb_smoke_ce` line in `active/gates/notes/Tb_theory.md` at fc7dea3).

**Status: open.** Smoke only. New and recorded: Muon's s = 1 step did not lower the smoke-F loss at state 150 (flag; unresolved at smoke size), and both restricted rays were unconverged at 250 iterations (as Tb_theory.md L42 warned for block-restricted solves). Whether either holds at full sizes is what the real Tb runs measure; until then neither is explained. Interpretation: none.
