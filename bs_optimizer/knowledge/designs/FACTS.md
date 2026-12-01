# Our designs and design-task runs: recorded outcomes (knowledge admin)

**Why this file.** Owner, 2026-12-01 (CHARTER §6 L82, §8 L171, appendix "Knowledge records every result; open results get tasks"): "knowledge was also wrong to not record the outcome of this experiment. That is a result. its supposed to be recording everything." The knowledge admin records the outcome of every run as a fact in `knowledge/`, our own designs included, in addition to the design-fact submission to `active/inbox/` that §6 still asks for. This file holds those outcomes: runs of our designs (OH1 v4 arms, BESTGAIN, D-series, P7/P7i2, S5COMMON) and of design tasks run on published-optimizer states. From 2026-12-01 it also holds, each recorded as the kind it is, CPU model simulations behind a design (labelled "model simulation, not bench data") and the theory admin's findings (diagnoses and routings, code-trace and contract rulings, predictions written before a run, merge records, recorded gaps), since "Everything new is a knowledge fact" (owner, 2026-12-01, via the coordinator); a prediction is recorded as a prediction with its date, never as a result. Facts about a published optimizer itself stay in `soap/`, `adam/`, `muon/`.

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

**Score and theory's reading (appended 2026-12-01 by the knowledge merge fork merge_13; DF28's text above is unchanged).**
- **Scored: held.** `SCORED: tb_smoke_ce | … | held | mechanics, replay and provenance as specified; the flag and the ray state are judged below and stop nothing` (`active/gates/notes/Tb_theory.md` L225 at HEAD 5f11cfc; the file last changed at 2e0cee9).
- **The rise of the loss at s = 1 is an overshoot, not an uphill direction** (Tb_theory.md L232): Muon's own direction is downhill at its line optimum (d's s_line 0.514 on A, dec_F +0.0191, q05 0.0123; d_μ and d_a are each downhill at their optima, +0.0132 and +0.0167). Muon's s = 1 is about 1.94 times d's line optimum (d_a's s = 1 about 1.90 times its optimum, d_μ's 0.65 times), so the aux part overshoots and the full step lands near or past the far side of the line minimum; the negative interaction (−0.0207, resolved) says the two groups' parts are not additive at s = 1. At state 150 a single step that raises the loss on fresh data is expected: MF3's own held-out loss also rises from step 150 to 160 (2.8675 → 2.8705, ce_s5_l0.04.json hl). Unresolved at smoke size (F 128, q95 +0.0003).
- **It is not the BESTGAIN / BGPRIOR uphill-prior finding** (Tb_theory.md L232): that finding is about our design's carried memory m⁻ (η̂*(u(0)) < 0, DF1); here Muon's own direction is downhill.
- **share_μ and interaction/dec carry no meaning** (Tb_theory.md L234): they are ratios over dec(d) = −0.0132, a denominator that is unresolved and crosses zero inside its bootstrap interval (−0.026, +0.0003); their intervals span about [−4, +6]. The readable quantities are the numerators: dec(d_μ) +0.0120 (resolved), dec(d_a) −0.0046 (unresolved), interaction −0.0207 (resolved).
- **Rays** (Tb_theory.md L233): the restricted CG walks into the near-null tail of the restricted G_D (r_μ's norm 83.7 → 418.6 while ρ̂₃₂ along it is 0.02–0.04), so 250 iterations at full size are likely to stay unconverged (70%); the s_line(d_a) reading owed to the P6_aux WHY-OPENs does not use the rays (smoke value 0.526, at the edge of the [0.5, 2] reading rule).
- **Theory's gaps G1–G3 went to active** (Tb_theory.md L244–L246): G1, the share map can only give (c) if dec(d) at s = 1 is ≤ 0 or unresolved at full size, and a revision mapping the readable numerators to the decision is STRUCTURAL (decide after tb_ce / tb_mse); G2, whether to raise the iteration count or project out the restricted near-null tail; G3, a sampling SE for s_line, owed if the full-size value lands in the edge band.
- **Correction of the title's implication.** Read the title's "Muon's s = 1 step raised the loss on the smoke F, so the shares are not parts of a decrease" with this line: the rise is an overshoot of a downhill direction taken at about 1.94 times its line optimum (unresolved at smoke size), not an uphill step, and the shares carry no meaning because their denominator crosses zero.
- **Status:** open as before (smoke only; the full-size stages measure it), now with theory's reading; the gaps are active's (G1–G3).

*Merged 2026-12-01 by the knowledge merge fork merge_13 (knowledge_admin:km3) from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/theory_11.md` (md5 bee391665582d06684824940b91404d5; staged at HEAD 378b6dc, sources checked by the staging fork, three numbers spot-checked at merge). Provisional ids theory_11-1 … theory_11-10 = DF29–DF38, in order.*

## DF29. BESTGAIN rev 1.5 scoring (theory diagnosis): the earlier cause of the OH1 v4 MSE gain misses, "ppool's target sits above the per-step loss-optimal gain", is contradicted at a shared prior; six oh1v4mse WHY-OPENs re-routed to the prior m⁻ (theory finding; commit a46c90c)

**Labels:** a theory R-H2b diagnosis and routing, not a run. The numbers it rests on are DF1/DF2's (seed 5, 8 batches per state, F 2048 seed 31021, single-problem, **preliminary**; gains are weight-basis stand-ins, never Theorem 12's χ_k; cap-set at 0.999·ρ̂₃₂, an estimate).
- **Contradicted statement.** The cause recorded for oh1v4mse_a1_s5/_s6, oh1v4mse_a2_s5/_s6 and oh1v4mse_paired_s5/_s6 (OH1v4MSE_theory.md L225–L228, L232–L237): "ppool targets Thm 5's tr P/tr S, not the per-step loss-optimal gain with c(g) and the cap", i.e. ppool too high; for the paired labels "the 5W+c target explains about half (0.468 to 0.225 vs 0.1 at k=300, estimate)" (L236).
- **What contradicts it** (BESTGAIN_theory.md L399, re-read): at a shared prior m⁻, the per-step loss-optimal gain at the design's own c(g) and cap is 0.52–0.72 (MSE k = 100, unresolved) and 0.45–0.55 (k = 300), "at or above ĝ's per-tensor values", and J̄(ĝ) − J̄(0.1) = −0.658 (SE 0.065) and −0.0171 (SE 0.0020): the derived gain beats 0.1 [DF2].
- **R-H2b as written** (OH1v4MSE_theory.md "Routing update after BESTGAIN rev 1.5", L239–L246): (i) target not supported as the cause; (ii) estimator: the prior m⁻ each arm carries (arm-specific on the runs, shared in BESTGAIN) is the leading candidate; (iii) readout: msegap_B's 1 batch on 1024 sequences, secondary; (iv) code: BESTGAIN's replays exact, no bug.
- **New routing:** six WHY-OPEN lines (OH1v4MSE_theory.md L241–L246), TEST `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (since contracted as BGPRIOR; DF33). These replace L225–L228 and L232–L237 as the routing of those labels.
- **For the record in the same section** (BESTGAIN_theory.md L401): MSEgap msegap_B_s5_etastar_late/_k60 and OHCE ohce_readout_k100_sign/_resolved named the same mechanism; their re-routing is DF32.
- The section's line for knowledge (L402) carries "CE J̄(0.1) ≥ 0"; that sign is a readout (readout caution 540c945, staged by new_10; DF1).

**Sources** (read at 378b6dc): `bs_optimizer/active/gates/notes/BESTGAIN_theory.md` (blob md5 aaf372414b0392d0bd0ca4e6117f7608) L398–L402; `bs_optimizer/active/gates/notes/OH1v4MSE_theory.md` (196e0b29a621a9876b885c300571fba9) L225–L237 (old routing), L239–L246 (new routing). Commit a46c90c (2026-12-01 12:41).

**Scored:** n.a. (a diagnosis). The grid labels themselves are scored missed (BESTGAIN_theory.md L387–L388; DF1, DF2).

**Status: open.** The replacement cause (the prior m⁻) is a WHY-OPEN under test: BGPRIOR (one-step, DF33/-6) and the several-step request (DF36); `knowledge/SUMMARY.md` R14, REQUESTED.

## DF30. P3 (gain-estimator derivation): the three missed prediction lines are explained in theory/MEMORY_GAIN.md and routed MISS-ROUTED, no task (theory diagnosis; commit c3f9577)

**Labels:** a derivation task (P3 rev 2.2, merged as `theory/MEMORY_GAIN.md`); no run, no bench code. The gate parses the seven "SCORED: P3 derivation" lines (P3_theory.md L147–L153) as one label P3; three missed (L150–L152), so P3 was an unrouted miss.
- **L150** (t5: "item 3 names a second dropped term", 55%): missed, the named candidates (rotation, σ² drift) were not the term. The term the derivation found is the pool's estimation floor v_pool (MEMORY_GAIN.md L259, Proposition 6 [exact inequality; first order]; scored at L377: "missed on both named candidates. The term found is the estimation floor v_pool").
- **L151** (t3: item-1 Gaussian table): missed, the predicted values came from a Gaussian innovation model, which BEST_STEP L23 excludes. Distribution-free result (MEMORY_GAIN Theorem 1): the values depend on the law; "The Gaussian values (0.637 / 0.484) are not universal. The sparse law gives w = 0.34 and E χ̂ = 0.53" (MEMORY_GAIN.md L160; scored L363 "held only as an [illustration: Gaussian]"). ESTIMATORS E3 is relabelled [model].
- **L152** (t3: T ≳ 130): missed, a Gaussian moment (E|X| = sd·√(2/π) gives 131). Distribution-free sufficient horizon, any law with a finite 4th moment [first order], at ε = 0.05: **206 (31 dof) or 400 (halves)** per direction (MEMORY_GAIN.md L223–L226, Theorem 3(iii); L226: "[illustration: Gaussian] … 255 / 131, which are rev 1's numbers. These are not results."; scored L366).
- Path effects not invoked: all three are one-step derivation statements.
- Routing: `MISS-ROUTED: P3 | no task: the three missed lines L150–L152 are explained in bs_optimizer/theory/MEMORY_GAIN.md …` (P3_theory.md L162).
- Knowledge cross-reference: the same law-dependence is the ledger's p3_sim2 row (`knowledge/RUNS.md`, within-batch w 0.3227–0.4899 at χ = 0 across 5 laws) and its flag "no single-law constant (e.g. P15-type 0.151 correction) carries to the bench".

**Sources** (read at 378b6dc): `bs_optimizer/active/gates/notes/P3_theory.md` (65253de0150f60d8abe754b5c1e667c2) L147–L153, L155–L162; `bs_optimizer/theory/MEMORY_GAIN.md` (d6947c13b1c1d385f17f16c7f23f59c0) L160, L223–L226, L259, L363, L366, L377. Commit c3f9577 (2026-12-01 12:37).

**Scored:** P3 derivation: held at L147–L149, L153; missed at L150–L152 (as above).

**Status: explained** (the three misses are answered exactly by the merged derivation; no decision reads the Gaussian guesses).

## DF31. P7i2 code_r17: theory's R-H1b theory-to-code trace PASSES (theory code-trace ruling; commit 59558f5)

**Labels:** a theory row code trace on installed code, not a run. Installed md5s verified by theory at HEAD 129d33c: `bench/p7i2.py` ac5c5f836b2ae075dc02d095fe2aea3b, `bench/run_p7i2.sh` 1cdfdcd487b53b4e8209fd9e6cb41c3f; `p7i2_cg.py` 5fc66628 unchanged; contract rev 1.7 (76289b27), theory row carried (P7i2_active.md L185, CARRIED roles=theory).
- Traced, each "Agrees": ḡ (p7i2.py L227–L229, checked against item 2's |P(IK)| and the replay target L_D = 2.6399560149, REPLAY MISMATCH stops); G_k, G_{k−L} on set D (L243, L310; the CE GN stand-in on D); ḡ_L with E9's projection (L246, L308–L309); δ = τ·λ_max(G_{k−L}) by 30-step power iteration, a lower bound (L314, L347); u_L(δ) by damped CG to recursive residual ≤ 1e-4 (L350; a stand-in, CHARTER L393 label); d, the L = 0 undamped reference to residual 0.05, cap 2000 (L48, L250–L252); ê(L, τ) = (Φ₁(η*u) − Φ₁(d))/(−Φ₁(d)) via a1late.ehat_of (E11's ê_c against the inexact reference d, so ê ≤ the true value; the bias printed separately); admission ê(0, τ) ≤ 0.05 (only withholds); resolution and the convergence detector (L405–L427, L515–L529); the τ-spread (not an error bound); 0.2 as a label only; raw q with "class not interpretable"; non-finite → INVESTIGATE exit 8, never rewritten.
- Independence flag (item 9′): the admission baseline and every ê(L) share d and ḡ, and t3 uses t6's d — stated in the contract, by design: note only.
- WORDING (non-blocking): resolved_solve keys on the recursive-residual tol stop; a true residual above tol is only flagged (at tol 1e-4 against ±0.05 it cannot move a reading); the MISS-ROUTED text in a READING OUTCOME line is abbreviated.
- Verdict line (P7i2_theory.md L456): "R-H1b trace PASS for code_r17 … no mismatch, no must. No theory re-sign is required."
- Gate state recorded with it (read-only, 129d33c): task-start and the p7i2_solve_k500 run check REFUSED (active R-H00 runs= mismatch; USES changed since the code SIGN's tree; code SIGN on the older contract md5), to clear with active's rev 1.7 RUN lines and cam's re-sign.

**Sources** (read at 378b6dc): `bs_optimizer/active/gates/notes/P7i2_theory.md` (cc0ea2ce37acbe66ab9a7db5c0c56715) L435–L458 (verdict L456). Commit 59558f5 (2026-12-01 12:49).

**Scored:** n.a. (a trace). The run it gates (p7i2_solve_k400_t6/_t3) carries theory's PREDICT line from the call-41 judgement (staged by new_10).

**Status: explained** (a ruling; no open quantity).

## DF32. MSEgap and OHCE: the earlier cause of four labels ("the derived gain sits too high / ppool's target above the per-step optimum") is contradicted at a shared prior; re-routed to the prior m⁻ (theory diagnosis; commit f6abfec)

**Labels:** theory R-H2b diagnoses and routing, not runs; the numbers are DF1/DF2's (seed 5, 8 batches per state, F 2048, **preliminary**; cap-set at 0.999·ρ̂₃₂, an estimate).
- **MSEgap, msegap_B_s5_etastar_late and msegap_B_s5_lineopt.** Contradicted cause (MSEgap_theory.md L867–L872): a per-step target that leaves out c(g) and the cap, so the derived gain sits too high. At a shared prior the per-step best gain is 0.62 at MSE k = 100 (union [0.52, 0.72], unresolved, cap-set cells 81/176) and in [0.45, 0.55] at k = 300, and ĝ beats 0.1 at both (−0.658, SE 0.065; −0.0171, SE 0.0020). In msegap_B, u_c (shadow const memory) and u1 differ in their prior m⁻ as well as in g. R-H2b: (i) target not supported; (ii) estimator, the prior m⁻ each arm carries, is the leading candidate, but on MSE it is a candidate only by the arms' difference in m⁻: at the shared MSE prior no cell had a negative scale (0 of 176), the "prior points uphill" evidence is CE-only; (iii) readout secondary (one batch per state, 1024 pool, SE conditional on that batch); (iv) code: BESTGAIN's replay exact. New WHY-OPEN lines L885–L886, TEST the prior-why request.
- **Correction for msegap_B_s5_etastar_k60** (held; no routing line owed; MSEgap_theory.md L887): the explanation at L872 (radius of u(g) smaller under the derived gain while the step is cap-bound) is not supported at MSE k = 100, where ĝ beat 0.1 with 81/176 cells cap-set; BESTGAIN saved no MSE k = 60 state, so k = 60 is **untested**; its cause is open under the prior test (step 3).
- **OHCE, ohce_readout_k100_sign and ohce_readout_k100_resolved.** Contradicted cause (OHCE_theory.md L200, L210–L211): ppool's target above the per-step loss-optimal gain, so 0.1 is closer. At arm 1's CE states at a shared m⁻ the per-step best gain is at the grid's top g = 1 (censored) and ĝ beats 0.1 at k = 60/100/300 (−0.00792 SE 0.00076; −0.00304 SE 0.00066; −0.000132 SE 2.6e-5), the opposite of OHCE's own-trajectory k = 100 result (fixed better by +0.0352, SE 0.0097, 3/3 seeds). "The fixed-gain step raises the F loss in expectation at that prior" is not established (its sign is a readout). R-H2b: (i) target not supported as the lead; (ii) estimator: the carried prior, uphill on fresh data resolved at CE k = 60 and 100 (7/8, 8/8 batches, mean/SE −2.6, −6.3), a readout at k = 300; arm 2's own prior untested; (iii) readout unchanged (the cap-set share differs between arms: a caveat, not a cause); (iv) code: replays of ce_s5_a1, ce_s5_a2 exact. The T6BIAS share (OHCE L201, L206) is unchanged. New WHY-OPEN lines L222–L223.

**Sources** (read at 378b6dc): `bs_optimizer/active/gates/notes/MSEgap_theory.md` (e51c9845d3fa6629af9f40063554f25f) L867–L872 (old cause), L876–L888 (new section; WHY-OPEN L885–L886; correction L887); `bs_optimizer/active/gates/notes/OHCE_theory.md` (490f96905a62b61604c4b3d1bd8f78c4) L200, L210–L211 (old), L213–L223 (new). Commit f6abfec.

**Scored:** n.a. (diagnoses). msegap_B_s5_etastar_k60 stays held.

**Status: open.** TEST: the prior-why request, contracted as BGPRIOR (DF33); `knowledge/SUMMARY.md` R14, REQUESTED. The MSE k = 60 mechanism has no saved state: `active/inbox/2026-12-01_1301_theory-admin_followup-requests.md` entry 1 (DF38), REQUESTED.

## DF33. BGPRIOR (one-step tests of the prior m⁻): theory's rulings on rev 2 (BLOCK, M1–M6) and rev 3 (BLOCK, M7; M1–M6 met) (theory contract rulings; commits 4f2eb73, 378b6dc)

**Labels:** theory-row audit rulings on a contract, not results. Recorded as rulings; no verdict of knowledge's own is given here.
- **Decision the contract serves** (rev 2 L11, unchanged in rev 3): is the memory design's next item (for D4, D6, DERIV S2) (a) the gain, or (b) the sign handling of prior and reading — one signed scale on −G̃⁺(m⁻ + gν) against two coefficients of free sign?
- **Theory statement it rests on:** MEMORY_GAIN §11.2 [exact for Φ₁, order 1]: with the scale optimised, g only picks the direction in span{a, b} (a = −G̃⁺m⁻, b = −G̃⁺ν); with g ∈ [0, 1] and one scale the reachable set is {c_a·c_b ≥ 0, |c_b| ≤ |c_a|}, so the design family misses the opposite-sign half of the span and the same-sign part with g > 1.
- **Rev 2** (contract `active/inbox/2026-12-01_1249_active-admin-am4_BGPRIOR-rev2.md`, md5 291720e447a355ccd58ac036f3597720): R-H0a PARTLY_ANSWERED; ROW FAIL (R-H0p, R-H1, R-H2a); BLOCK on six STRUCTURAL musts: M1 same-split same-sign reference step (the grid argmin, selected on F, is self-selected on the scoring set; item 9′ judged an issue) and a design-family readout; M2 Ĝ by JVP on the same xsep sequences (the contract misstated oh1.py's denominator) plus a SCALE CHECK against the grid json at g ∈ {0, 0.1, 1.0}; M3 sign rule (c_a < 0 on ≥ 6 of 8 batches; cond > 1e8 indeterminate; (a) only when the 2-SE interval lies above −δ_s, δ_s = max(1e-4, 0.1·|J̄(same-sign)|), disclosed convention); M4 "0.1 beaten" read from prespecified contrasts J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) (the argmin contrast is ≥ 0 by construction, biased toward "beaten"); M5 path question only after conditions (i)–(iv) (CHARTER L426) with an owner table; M6 MSE arm-1 states k = 100, 300 read unconditionally.
- **Rev 3** (contract `active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md`, md5 99d99ab2387df3cd878f52ee4ced36fe): M1–M6 met (cost re-done: unconditional ≈ 12–14 min, conditional ≈ 16 min; MSE ≈ 1.14e5 F, CE ≈ 4.7e4 F, arithmetic checked); ROW FAIL (R-H0p) on one new STRUCTURAL must **M7**: the owner table and the path conditions must be read **per loss** ("A CE (b) says nothing about MSE, and vice versa"), and part 3 (the MSE arm-2 replay) must also run when (a) is supported at every resolved MSE state, otherwise MSE arm 2 is never read and the oh1v4mse WHY-OPENs are left with no follow-up. Wording W1 (machine-readable lines not in node/FORMAT.md form; the counting PREDICT lines are in the note), W2 (bgprior_align.py must print each metric key).

**Sources** (read at 378b6dc): `bs_optimizer/active/gates/notes/BGPRIOR_theory.md` (e2cf9bda6caa3743dad0c092f50f2a06) L1–L5, L15–L43 (rev 2 premise, findings), L53–L67 (rev 2 row and SIGN lines), L69–L95 (rev 3 musts, M7, wording), L123–L135 (rev 3 row and SIGN lines). Commits 4f2eb73 (12:57), 378b6dc (13:06).

**Scored:** n.a. (contract rulings).

**Status: open** (BGPRIOR not signed at 378b6dc; rev 4 owed on M7). It is the TEST of the prior WHY-OPENs (DF29, DF32); `knowledge/SUMMARY.md` R14 (one-step part).

## DF34. BGPRIOR: theory's predictions written before any run (predictions, dated 2026-12-01; not results)

**Labels:** **predictions**, written 2026-12-01 in the rev 2 note (L45–L51) and transcribed as column-0 PREDICT lines in the rev 3 section (L97–L121), before any BGPRIOR run. Seed 5, 8 batches, preliminary; "fact-based" where marked (sizes from BESTGAIN's grids and the readout caution); the shape of the reachable set from §11.2 [exact, order 1].
- α (one-step, fixed θ): arm 1 CE k = 100 α < 0 resolved 90%; k = 60 70%; k = 300 resolved either sign 40%. Arm 2 CE k = 60, 100: α > 0 resolved 45%, unresolved 35%, α < 0 resolved 20%. MSE arm 1 k = 100, 300: α > 0 or unresolved 80% (0 of 176 negative-scale cells).
- Free-sign optimum at arm 1 CE k = 100: c_a < 0 and c_b > 0 on ≥ 6/8 batches 65%; J̄(free) − J̄(same-sign) resolved < 0 50%; J̄(same-sign) − J̄(family) resolved < 0 (the g > 1 part) 45%.
- Task decision: (b) 50%, (a) 15%, indeterminate 35%; (b) at any MSE state 15%. Arm 2 per-step best g ≥ 0.5 (readout) 50%; 0.1 beaten by M4's contrasts 40%. Path question opened 10%.
- PREDICT lines (BGPRIOR_theory.md L99–L121), e.g. `bgprior_align | alpha_a1_k100 | -inf 0`, `bgprior_align_mse | alpha_a1_k100 | 0 inf`, `bgprior_align_mse | d01_10_a1_k100 | 0.47 0.485` and `d01_05_a1_k100 | 0.64 0.67`. The last two are labelled by theory itself as a KNOWN READOUT / NEAR-READOUT of grid_mse/grid_k100.json (J(0.1) − J(1.0) = 0.47740 on the same state, batches and F), "not counted as held predictions in any prediction tally".

**Sources** (read at 378b6dc): `bs_optimizer/active/gates/notes/BGPRIOR_theory.md` (e2cf9bda6caa3743dad0c092f50f2a06) L45–L51, L97–L121.

**Scored:** pending (no BGPRIOR run at 378b6dc); to be scored by node/predict_score.py from the column-0 PREDICT lines and by the theory admin.

**Status: open** (predictions awaiting their runs).

## DF35. OH1 v4's logged trajectories: where the arm-1 (ppool) − arm-2 (fixed 0.1) held-out gap opens on MSE and how early the fixed gain leads on CE (measured from saved logs; read by theory 2026-12-01, re-read here)

**Labels:** held-out ÷ floor, arm 1 − arm 2 (positive = fixed gain lower), from the saved runs' `res[0].hl` (held-out every 10 steps on 512 sequences); MSE floor 1.28, seeds 5 and 6; CE floors 1.8415 / 1.7430 / 1.8213, seeds 5 / 6 / 7; one run per (seed, arm); single-problem, **preliminary**; no training here (CPU json read). Cross-arm differences are the quantity to explain; θ differs between arms, so they decide no per-step cause.

| MSE step | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 100 | 150 | 300 | 600 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| seed 5 | +4.16 | +0.06 | −3.59 | −1.82 | +2.19 | +8.88 | +15.54 | +22.85 | +24.01 | +10.45 | +7.92 | +7.33 |
| seed 6 | −1.14 | +0.70 | +0.84 | −1.96 | +5.48 | +21.79 | +35.67 | +43.76 | +36.04 | +12.51 | +7.07 | +6.68 |

| CE step | 10 | 50 | 100 | 600 |
|---|---|---|---|---|
| seed 5 | +0.1094 | +0.0246 | +0.0181 | −0.0247 |
| seed 6 | +0.0487 | +0.0403 | +0.0517 | +0.0326 |
| seed 7 | +0.0298 | +0.0413 | +0.0357 | +0.0034 |

- **MSE:** within ±4.2 to step 40, at loss levels near 100 × floor; the gap opens between steps 50 and 80 and peaks at steps 80–100 (seed 5 +24.01 at 100, seed 6 +43.76 at 80), then closes to about +7 by step 300. Arm levels: seed 5 arm 1 50.8 → 23.8 and arm 2 26.8 → 13.3 from step 100 to 150; seed 6 arm 1 57.5 → 24.1, arm 2 21.5 → 11.5.
- **CE:** the fixed-gain lead is present from step 10 at all three seeds (+0.0298 to +0.1094); at step 600 it is −0.0247 / +0.0326 / +0.0034 (sign varies by seed; R10).
- Theory's request quotes the MSE step-600 seed-5 value as +7.34; the hl value at step 600 is 7.33 (step 600 alone; the end/floor over the last 3 evaluations is 11.3533 − 3.9891 = 7.3642, DF / RUNS.md L387, L389). A rounding/definition difference, not a conflict.
- The arms share θ_0, m⁻ = 0 and the pools (POOLS hashlist md5s equal in both arms' logs, as theory states; the batch-order identity across arms is to be checked by the several-step contract's replay test, not assumed).

**Sources** (re-read 2026-12-01 by this fork, python json read on login05 CPU): `$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s5_a1.json` a0bf2041cd0c170d2de88d482634c52c, `mse_s5_a2.json` d9fc47f09453a96ba667dbbb1d802de3, `mse_s6_a1.json` 18d2a1a16840bfcb454a011b365f0909, `mse_s6_a2.json` 0022cab0bdbaffe5001a07a370c56742; `$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s5_a1.json` 9827064c9ab612698a0f51db3d497da9, `ce_s5_a2.json` 2f8618a891582a1c0181b7f4e6efee4e, `ce_s6_a1.json` 63248db7891f5c748cdc7e492d1c0af6, `ce_s6_a2.json` ada9d5365ca82c52918913d6226ecfff, `ce_s7_a1.json` b9d3ca82f34649a7934c9342bc95c226, `ce_s7_a2.json` 9fee4404b32b526343e25fd47ea244f0 (key res[0].hl). Theory's reading: `bs_optimizer/active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md` (blob 85e6e6e723fc23288dacaaac9cbbff51) L10–L43, commit 3f98726. Ledger rows: RUNS.md L370–L379 (CE), L387–L390 (MSE).

**Scored:** n.a. (a read of saved logs).

**Status: open.** Why the gap opens at steps 50–80 on MSE and the fixed gain leads from step 10 on CE, while at a shared prior the derived gain wins one step: `knowledge/SUMMARY.md` R14, REQUESTED; theory's several-step request (DF36) answers R14's uncovered part (contract by active, in parallel with BGPRIOR).

## DF36. Several-step BESTGAIN test request: theory's design rules and numeric predictions written before any run (request + predictions, dated 2026-12-01; not results; commit 3f98726)

**Labels:** a **test request** for the active proposer (not a contract) and **predictions** written before any run (seed 5; held-out ÷ floor; sign arm − A1, positive = 0.1 lower). Labels in the request: [replay] reproduction of logged values; [fact] fact-based from the logs (DF35); [derived] from a theory statement.
- **The test as requested:** start θ_0 (the only truly shared start), K = 100 steps on both losses, the design's own step (OH1 v4 arm code path; SOAP never the fitter); arms A1 fixed 0.1, A2 ppool ĝ, A3 greedy g†_t on a 9-point grid chosen on xsep (never F), A4 free-sign (two coefficients fitted on xsep, cap on the combined direction); identical batch stream; replay check A1/A2 against mse_s5_a{2,1}.json and ce_s5_a{2,1}.json (≤ 1e-6 rel) as a stop; readouts at t = 10…100 at each arm's own state, 8 batches (41000–41007), F 2048 seed 31021: α on F, paired F contrasts vs 0.1 with E12 (b) SE, cross-arm per-sequence differences, ‖θ_t(Ai) − θ_t(A1)‖, ‖m⁻_t(Ai) − m⁻_t(A1)‖. Cost estimate (theory's): about 2–2.5 h of login GPU, class medium, MSE readouts the largest item (≈ 80 min at 8 batches, ≈ 40 at 4).
- **Predictions, MSE:** A2 − A1 at step 10 +4.16 and at K = 100 +24.01 (95%, [replay]); A3 − A1 at step 10 within ±5 (65%); at K positive (70%), +10 to +40 (55%); |A3 − A2| < 10 at K (60%); A4 − A1 at K positive (60%); within-state J̄(g†_t) − J̄(0.1) < 0 resolved at ≥ 7 of 10 readouts at A2's/A3's states (75%), at A1's states (60%). Pattern: path 50%, per-step 40%, indeterminate 10%.
- **Predictions, CE:** A2 − A1 at step 10 +0.1094 and at K +0.0181 (95%, [replay]); A3 − A1 at step 10 +0.05 to +0.2 (65%), at K +0.01 to +0.06 (60%); A4 − A1 at step 10 negative (55%), at K negative (50%); A4 − A3 within-state < 0 resolved at ≥ 5 of 10 (60%); α on F < 0 at A2's states at ≥ 5 of 10 (60%). Pattern: per-step (sign item) 55%, path 30%, indeterminate 15%.
- **What each outcome means** (as written): per-step sign item (CE, A4 ≤ A1 < A3) → BGPRIOR's (b) confirmed over steps; per-step estimator/readout (selection gap, α uphill, replay failure) → fixed per step; path effect (within-state contrasts favour the large gain at ≥ 7/10 readouts, every per-step cause ruled out in writing, A3 − A1 still grows) → first case against CHARTER L426's "this has never been the case", to the owner and to theory as new mathematics outside BEST_STEP §8 L191; indeterminate → seed 6 on the undecided loss.
- **Corrections to theory's earlier owner answer, section 5** (request L189–L196): the fitter was the exact GN step (wrong object), the start k = 100 with K = 50 (misses the 50–80 window), cross-arm reading rules (θ-confounded), levels without SE, no sign arm, vague predictions, and an ordering after the one-step tests (withdrawn: parallel, owner 2026-12-01).

**Sources** (read at 378b6dc): `bs_optimizer/active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md` (85e6e6e723fc23288dacaaac9cbbff51), test L64–L100, predictions L101–L164, cost and stops L165–L187, corrections L188–L196, open items L197–L203. Commit 3f98726.

**Scored:** pending (no run; contract by active owed, CHARTER appendix "Tests run in parallel").

**Status: open.** It is the follow-up of R14's uncovered (several-step) part; R15 may be folded in (R14–R16 request).

## DF37. theory/PERFLOP.md §R1, §R2 (records merged 2026-12-01): what was merged, and the reading not merged because BESTGAIN contradicts it (record of a theory merge; commit 6f4cf25)

**Labels:** records merged into theory/, marked by theory "not theory": facts with their labels and design guidance citing existing statements; end-loss and per-flop-over-training numbers are fact-based (BEST_STEP §8 L191). The three source files moved unchanged to `theory/inbox/merged/`.
- **§R1 merged (MSEgap arm A, 1 seed, MSE, preliminary):** arm A replays arm 1's gain level as a predictable block schedule (logged g equals the schedule over 11980 tensor-steps); end/floor at k = 600 arm A 11.6658, arm 1 (ppool) 11.3533, arm 2 (const 0.1) 3.9891; reading merged: the MSE end-loss gap goes with the gain's level, not with ppool's per-step estimation noise. Caveats: one 1024-pool check over 2× (k = 150); 28 early steps in class (i) (left the root-test estimate). (These are the ledger's msegap_A_s5_try3 numbers, RUNS.md L454, and the knowledge fact `active/inbox/2026-11-30_1731_knowledge-admin-km2_MSEgap-armA-result.md`.)
- **§R1 not merged (contradicted):** "the pooled target tr P/tr S under the S-weight is the suspect, consistent with 5W §4(b)" — superseded by BESTGAIN rev 1.5 (MSE k = 100 J̄(ĝ) − J̄(0.1) = −0.658, SE 0.065; k = 300 −0.0171, SE 0.0020): the per-step gain target does not account for the gap; leading per-step cause routed: the prior m⁻ (open). "A level that sets the prior over many steps is a multi-step effect (L191); it stays a fact-based reading until that test is scored." A6 stands.
- **§R2 merged (design-scout guidance; not theory):** R2.1, eleven choices the theory already decides (pointers checked), with item 3 narrowed: with a gain-dependent scale the per-step target is §11's g° (BG1′), not 5W's fixed-c form; item 8 adds the independent-numerator rule (self-projection overshot 5.7–17.6× at D3's CE states). R2.2 candidates side by side, no ranking; two readings superseded ("only M-c is the order-1 loss target" narrowed; the MSE 5W §4(b) hypothesis not supported at a shared prior). R2.3 cost per step (matrix-product flops, F = 1.51e8): SOAP 4.14 F, Adam 0.724×, Muon 0.830× SOAP, extra items per step. R2.4 owner questions as of 2026-12-01.
- **Knowledge flag on R2.3 (numbers against a fact):** R2.3 gives OH1 v4's cost as "248–253 F per step on CE ≈ 60× SOAP …, 1073–1081 F on MSE ≈ 260×". FL1 (`knowledge/soap/FACTS.md` FL1 §5, km3 label 2026-11-30) records 248.9–253.4 F (CE) and 1081.1–1085.6 F (MSE) as totals **including diagnostics**, with the design-only step about 119.5 F (CE, ≈ 29× SOAP) and about 969.9 F (MSE, ≈ 234×). R2.3 does not say "incl. diagnostics", and its MSE lower end 1073 matches no FL1 number. To theory (wording or a correction of R2.3).

**Sources** (read at 378b6dc): `bs_optimizer/theory/PERFLOP.md` (007db3b886eb56ce0457f92686b043b5) L309–L340 (§R1 L312–L316, §R2 L318–L342, R2.3 L338); `knowledge/soap/FACTS.md` FL1 §5. Commit 6f4cf25 (2026-12-01 13:03).

**Scored:** n.a. (a merge record).

**Status:** §R1's merged reading: fact-based, open as to cause (R14, REQUESTED; prior-why TEST). §R2: guidance, no open quantity, except the R2.3 cost label (flagged to theory).

## DF38. Theory's follow-up requests: fourteen recorded gaps in understanding with no contracted or assigned follow-up, and one contradicted statement (recorded gaps; commit 4ec59ad)

**Labels:** a request file for the active proposer (not a contract); method (L3): every WHY-OPEN (43 lines, 22 labels), every missed SCORED label (65, gate parse), theory/*.md and BEST_STEP statements against today's results, and every "pending / owed / untested / not saved / would settle"; counted as covered: a live contract with an INDEX row or an assignment, or a MISS-ROUTED whose cited place explains the miss (spot-checked). Each entry is a gap (open quantity) with theory's cheapest test, a fact-based prediction where given, and the decision it bears on. Predictions inside are predictions (dated 2026-12-01), not results.

| # | Gap (as recorded) | Theory's cheapest follow-up | Prediction (2026-12-01) | Decision |
|---|---|---|---|---|
| 1 | msegap_B_s5_etastar_k60: the held k = 60 mechanism (radius along û(g) 2.4–3.8× smaller under the derived gain, cap-bound; MEMORY_GAIN §11.3/§11.5) is unproven; its only route was BESTGAIN rev 1 (superseded); no MSE k = 60 state saved | add a k = 60 save to BGPRIOR part 3's MSE replay (arms a1, a2) and run bestgain_grid at k = 60 (≈ 5–10 min) | both arms cap-set; per-step best g below k = 100's 0.62 (55%) | cap (§11.3) or prior (BGPRIOR) account of early MSE |
| 2 | MEMORY_GAIN §11.5 readings (L538, L541) contradicted at a shared prior (contradicted statement; staged by new_10) | theory desk scope note in §11.5 (no run); replacement cause tested by BGPRIOR (+ entry 1) | — | what D4/D6/DERIV S2 may cite |
| 3 | BESTGAIN second seed: the s6 trigger fired at CE k = 100; no s6 label proposed | replay CE arm 1 seed 6 to k = 60/100, grid at k = 60, 100 (≈ 3 min + 178 s) | argmin at g = 1 at CE k = 100 (65%); η̂*(u(0)) < 0 on ≥ 6/8 batches (60%) | adoption precondition of g†_step |
| 4 | level SE of J̄(g) not saved (bestgain_grid.py L281 saves the mean only); "J̄(0.1) ≥ 0" carried as a readout | code round saving the per-batch J table, rerun grid_ce s5 (178 s) | J̄(0.1) at CE k = 100 resolved > 0 at 2 SE (55%) | whether "the fixed-gain step raises the F loss" may be cited |
| 5 | oh1v4_T6_bias / oh1v4mse_T6_bias: routes point at tasks ended "provisionally the comparator" (CE) and "not resolved, dof 1" (MSE); new seeds needed, none assigned; MEMORY_GAIN Thm 3(ii) corrected-estimator bias (< 1e-3 predicted) is cited by DERIV S3 | 100-step T6-type CE runs at seeds 6, 7 with per-run bootstrap (≈ 75 s each); MSE ≥ 300 steps (≈ 15 min each) | CE corrected bias < 3e-3 two-sided at ≥ 2 of 3 seeds (60%) | whether DERIV S3's χ̂ bias statement stands |
| 6 | E9 code-trace spot-check pending since 2026-11-29 (m's 2e-2 component along G's exact null directions rests on one sub-auditor measurement) | CPU on saved F20 θ_150 tensors, minutes | reproduced to 2 digits (80%) | E9 label pending → checked |
| 7 | E6 isotropy / PERFLOP O2-a: the noise-to-signal ratio r in the step's metric and its isotropy unmeasured with the right weight | R_W = tr(WΣ_ς)/tr(WS), W = I and G̃⁺, on saved BESTGAIN/MSEgap states | R_W at W = G̃⁺ above R_I on MSE (55%) | DERIV S4's E6 horizon, PERFLOP O2-a |
| 8 | ACCOUNTS (4) (the M4 "gain should decay" account) never re-assessed against OH1 v4 CE or BESTGAIN | theory desk note (no run) | — | keep or retire M4's decay account |
| 9 | D6's F at TF32 on may not be the same token set as D3/D4/F20's F | hash F (seed 31002) under both flags (< 1 min GPU) | — | whether D6 rev 4.8 enters DERIV beside D3/D4 |
| 10 | replays without a pool-md5 check (tb_split, d3_scale, d4_onestep cmd_replay, …) | MACHINERY/code round adding the assertion | — | whether Tb/D3/D4 replay readings are trusted |
| 11 | S5COMMON overlap counts not printed (only a stop marker) | wording + code: print overlap counts every run | — | S5COMMON readout validity |
| 12 | R-H1b trace of the d1_scale.py change owed; no assignment for D1 rev 2.7's code round | assign cam's code round, then a tm5 R-H1b fork | — | D1's gate |
| 13 | Tb's s_line(d_a) reading for the P6_aux WHY-OPENs: covered by Tb rev 2.2, but STATUS.json and ASSIGNMENTS still say "runs wait for MF3" though MF3 is settled | queue Tb's run; update STATUS/ASSIGNMENTS | — | Tb's run |
| 14 | wording: D1 RUN PLAN L106 "1e-6 rel" vs the code's 1e-6 abs; P7i2 resolved_solve on the recursive residual only | next revision / RUN-line note | — | none (wording) |

- **Routing still to correct** (L20, recorded by theory): WHY-OPEN TEST cells naming the request 2026-12-01_1227 rather than its contract BGPRIOR (BESTGAIN_theory.md :395, :396, :422; OH1v4MSE_theory.md :241–246; MSEgap_theory.md :885–886; OHCE_theory.md :222–223); MSEgap_theory.md :872 (k60) names only superseded BESTGAIN rev 1; T6BIAS_theory.md :280 names a request whose task ended unresolved.
- **Knowledge cross-reads:** entry 9 is answered in part by knowledge's TF32 label block (RUNS.md, item (a)): D6's F and batches are drawn at TF32 on and are "not the same F as F18–F20, D3 or D4; compare only within D6", from the code reading and the D1 pool diagnostic (pool md5 718b0b1b… vs 18eb45c8… by flag); the F hash itself is not measured. Entry 10: the D3, D6 and S5COMMON replays matched F20's states at max rel 0 (DF7, DF8, DF11, DF12), so those recorded replays did use F1c's (TF32-on) pool; the gap is the missing assertion for future replays.

**Sources** (read at 378b6dc): `bs_optimizer/active/inbox/2026-12-01_1301_theory-admin_followup-requests.md` (b3ff8f87f22df38f9259273b595d6323) L1–L20. Commit 4ec59ad.

**Scored:** n.a. (recorded gaps).

**Status: open** (each entry). Cover: REQUESTED by this file for entries 1–12 and 14 (a theory request of record in active/inbox; the active admin answers each); entry 13 COVERED: Tb (rev 2.2, signed; record stale). Per-entry bullets below (SUMMARY BULLETS, R-S2).

*Merged 2026-12-01 by the knowledge merge fork merge_13 (knowledge_admin:km3) from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/facts_7.md` (md5 68f7745ba48d00fd880db32cdabb474b; staged at HEAD 378b6dc, sources checked by the staging fork, three numbers spot-checked at merge). Provisional ids facts_7-1 … facts_7-5 = DF39–DF43, in order.*

## DF39. OH1 v4 MSE, 600 steps, seeds 5 and 6: the fixed gain (arm 2) ends at about 3.9–4.0 × floor and the derived gain (arm 1, ppool) at about 10.6–11.4 × floor; paired arm 1 − arm 2 +7.029 (SE 0.3355, 1 dof), beyond 2 paired SE at both seeds (measured; runs oh1v4mse_a1_s5, oh1v4mse_a1_s6, oh1v4mse_a2_s5, oh1v4mse_a2_s6)

**Labels:** seeds 5 and 6, one run per (arm, seed) cell; MSE only; single-problem; **preliminary** (2 seeds). OH1 v4_MSE rev 2 (base OH1 v4 rev 3.1): arm 1 = gain ppool (the derived per-tensor pooled gain, a weight-basis stand-in, never Theorem 12's χ_k), arm 2 = gain const 0.1 (the β₁ = 0.9 control); same cap rule in both arms (capset = pool: cap at 0.999·ρ̂₃₂ of the 256-sequence pool plus the xsep set, an estimate of the edge of R, never R); no step is read as "inside R" ("unclassified" = inside the root-test estimates at K = 24/32). End/floor = mean of the last 3 held-out evaluations ÷ 1.28. Interim and conditional on SOAP's memory constants, lamavg = pi1, gne 2, jsub 32, the 0.999 guard and the root-test estimate (summary_v4.txt L1 label). End losses are measurements; BEST_STEP §8 (L191) gives no end-loss statement. No ranking against published optimizers.

| arm (gain), seed | end/floor | held-out at k = 600 | cap-set steps (order 32), of 600 | by phase k ≤ 100 / 100–300 / > 300 | class L / U | batch ÷ pool ρ̂₃₂ at k ≤ 100: median, max, share > 2 | share > 2 at k > 300 | gain used (energy-weighted) median by phase | wall |
|---|---|---|---|---|---|---|---|---|---|
| 1 (ppool), 5 | 11.3533 | 14.4750 | 102 | 91 / 11 / 0 | 40 / 560 | 1.517, 26.61, 0.263 | 0.017 | 0.7127 / 0.626 / 0.4102 | 1913 s |
| 1 (ppool), 6 | 10.6270 | 13.5419 | 95 | 93 / 2 / 0 | 36 / 564 | 2.533, 34.39, 0.556 | 0.000 | 0.6999 / 0.6024 / 0.2995 | 1924 s |
| 2 (const 0.1), 5 | 3.9891 | 5.0863 | 92 | 90 / 2 / 0 | 34 / 566 | 1.443, 8.491, 0.182 | 0.040 | 0.1005 / 0.1 / 0.1 | 1883 s |
| 2 (const 0.1), 6 | 3.9337 | 4.9952 | 77 | 77 / 0 / 0 | 21 / 579 | 1.352, 5.431, 0.232 | 0.023 | 0.1005 / 0.1 / 0.1 | 1867 s |

- **Paired arm 1 − arm 2 end/floor:** +7.3643 (seed 5), +6.6933 (seed 6); mean 7.029, SE 0.3355 (1 dof); verdict printed by the summary "(c) arm 1 above arm 2 by more than 2 paired SE: a finding to explain" (mse summary_v4.txt L214).
- Every run: non-finite none; held-out upward moves (rises) none; 600 steps (json info). The 256-sequence cap pool was within 2× of the 1024-sequence pool at all 12 CAPSET checks in every run (logs L30; ratios 0.92–1.51 at k = 350–600 in the logs' L24–L29).
- The cap binds almost only early: at k ≤ 100 on 77–93 of 99 steps, at k > 300 on 0 steps, in every run.
- The derived gain stays far above 0.1 all run: its late (k > 300) median is 0.4102 / 0.2995, against arm 2's fixed 0.1.
- Flops (logged, matrix products only) 9.835e13 (arm 1) and 9.795e13 (arm 2) per run; the logged F/step 1085.6 / 1081.1 includes diagnostics; the design-only step is about 969.9 / 965.4 F (computed from the code, FL1 item 5).

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s5_a1.json` a0bf2041cd0c170d2de88d482634c52c, `mse_s6_a1.json` 18d2a1a16840bfcb454a011b365f0909, `mse_s5_a2.json` d9fc47f09453a96ba667dbbb1d802de3, `mse_s6_a2.json` 0022cab0bdbaffe5001a07a370c56742 (keys res[0].end, hl, info.{capped, nonfinite, rises, seconds, steps}; end/floor recomputed from hl's last 3 points = res[0].end in every file); logs `mse_s5_a1.log` b9fe572c1088ce4e4d437423dded72b0, `mse_s6_a1.log` c8431063b9e305f9aba02a31cafd7e35, `mse_s5_a2.log` 44d574c31acca66266fc8020cb981a85, `mse_s6_a2.log` 61259cea33cba7d572bea200d333fee2 (CAPSET order-32 phase lines L13/L15/L17, checks L24–L30, DONE L31); `$SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt` c356eea40f7d259b421d5666f96d33e0 (arm headers L4/L94/L184/L199; phase lines L6/L35/L64, L96/L125/L154, L186/L190/L194, L201/L205/L209; gain lines L9/L38/L67, L99/L128/L157, L189/L193/L197, L204/L208/L212; PAIRED L214); node logs `$SCRATCH/hn_logs/node/oh1v4mse_a1_s5.log` 36e6f777f4504a2027632a755f2274bd, `oh1v4mse_a1_s6.log` 628a37d905903e8d770e4a1f27008f57, `oh1v4mse_a2_s5.log` c96b0890e373daf27efd5398736a2e18, `oh1v4mse_a2_s6.log` 634903071c578416ec452283d184de0d. Run provenance (REPRO OK 1.3642 on nid200373, PROVENANCE UNCHANGED, ALLDONE, code md5s) as in `knowledge/RUNS.md` L387–L390. Ledger: `knowledge/RUNS.md` L387–L390, correction block L458ff (F/step incl. diagnostics).

**Scored:** all four missed (`active/gates/notes/OH1v4MSE_theory.md` L126–L129: arm 1 end losses above the fact-based bands 4.5–7.5 / 3.5–8, arm 2 below 5–8; late bind 0 against 0.2–0.6; held: finiteness, early bind, the pool check); paired oh1v4mse_paired_s5 / _s6 missed (L130–L131: branch (c), "a finding to explain").

**Status: open.** WHY-OPEN (OH1v4MSE_theory.md L241–L246, the latest at HEAD; L252–L257 in the working tree name `active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md` as the TEST): the prior m⁻ each arm carries, not the gain target, is the leading per-step cause; at a shared prior the derived gain beats 0.1 (DF2). The earlier target reading (L232–L237, TEST BESTGAIN rev 1.5) is superseded by those lines. The contrast between the shared-prior one-step reading and these own-trajectory end losses is `knowledge/SUMMARY.md` R14, REQUESTED. The early-phase gain at its clip floor (k ≤ 100) is MISS-ROUTED to the MSE gain-gap task (OH1v4MSE_theory.md L189).

## DF40. P7 item 2 at CE θ_150, θ_400, θ_500, θ_550: the lagged-kernel order-1 direction's lag error e(L) grows by orders of magnitude with the lag, the full-information reference ray sits at the cap at all four states, and the one-step ratios to it are small (0.0049–0.26) (measured; run p7_item2)

**Labels:** seed 5, 1 seed; CE only; states k = 150, 400, 500, 550 replayed from published SOAP (rate 0.025; F1c / F20 trajectory; pins θ and d_SOAP 0.0 at k = 150 and 500); N 1024, NA 1024, NF 2048 (scoring set F), CG 250; single-problem; **preliminary**. Every direction is scaled to its line optimum s_A on set A inside the root-test estimate (cap at 0.999·ρ̂₃₂ or ρ̂₂₄, an estimate, never R; `hi` = s_A at the cap). (o) = −G_{k−L}⁺ḡ is a **[stand-in: kernel lag L]** (CHARTER L393), with G a CE Gauss–Newton stand-in solved by CG (250 iterations; residuals below); ḡ = (m-K) at every state; (ref) = the full-information order-1 ray (the F20 corner-d object), a stand-in, never d*. e(L) = O3 excess ÷ the L = 0 order-1 decrease. Ratios are to (ref)'s dec_F, cap32: a **readout only** under E12 (one draw of F, no SE over F's sequences beyond the printed bootstrap sd).

| k | r0 | r1 | m-T | m-K | o L=0 | o L=5 | o L=10 | o L=30 | o L=100 | (ref) dec_F (boot sd), m32 | e(L) at L = 5 / 10 / 30 / 100 | L chosen (largest with e < 0.2) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 150 | 0.0049 | 0.0283 | 0.19 | 0.2609 | 0.0948 | 0.2051 | 0.2281 | 0.1702 | 0.1686 | 6.6640e-02 (7.67e-04), 0.9764 hi | 3.4819 / 36.3528 / 429.0591 / 9770.5295 | 0 |
| 400 | 0.0228 | 0.0257 | 0.131 | 0.1509 | 0.0732 | 0.0878 | 0.0936 | 0.079 | 0.0617 | 3.3716e-02 (6.04e-04), 0.9831 hi | 0.2343 / 1.2583 / 30.8594 / 374.9117 | 0 |
| 500 | 0.0377 | 0.0425 | 0.0283 | 0.0886 | 0.0625 | 0.0701 | 0.0776 | 0.0711 | 0.0326 | 2.3141e-02 (5.90e-04), 0.9857 hi | 0.0369 / 0.1798 / 2.2982 / 88.6112 | 10 |
| 550 | 0.0359 | 0.0706 | 0.0402 | 0.0589 | 0.0357 | 0.0364 | 0.0375 | 0.0442 | 0.0224 | 1.9851e-02 (5.52e-04), 0.9865 hi | 0.0100 / 0.0369 / 0.4439 / 20.8169 | 10 |

- **F20 reproduced at full N:** corner a 0.0018832 at k = 150 and 0.00098395 at k = 500, rel 0.0 (log L18, L58); (ref) at k = 150 dec_F 0.066640 at s_A 0.07318 against F20 corner d 0.06659 at 0.0732.
- **(ref) sits at the cap at all four states** (m32 0.9764–0.9865, `hi`): its decrease is set by the cap estimate (edge-bound, E8).
- **(o) at L ≤ 5 is at the cap at θ_150 and θ_400** (m32 0.97–0.99, `hi`; at θ_400 also L = 10, m32 0.9827); at θ_500 and θ_550 (o) is interior (m32 0.67 / 0.46 at L = 0).
- **The lagged directions' dec_F is not monotone in L and often rises with L** (k = 150: ratio 0.0948 at L = 0, 0.2281 at L = 10) while e(L) rises by orders of magnitude: e(L) (order 1, unscaled direction) and the line-optimum decrease measure different things.
- **CG residual after 250 iterations** for (o): 0.13 / 0.13 / 0.21 / 0.12 at L = 0 (k = 150 / 400 / 500 / 550), up to 2.03 at L = 100 (k = 150); (ref) 0.055–0.14. So e(L) and the (o) decreases carry solver error (cf. F20 corner c, E9).
- Non-finite 0; flags none; complete; series_flops 1.63e14; 937 s.

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_P7_item2/item2.log` 0fef0d09515ae592fe84a51e46bc6aeb (pin checks L12, L55; F20 checks L18, L58; ratio lines L35, L54, L75, L94; DONE L95); `bso_P7_item2/out/results.json` 3c2cd0b7536d76dcc74e6ca4fa82f8d4 (keys item2.<k>.L.per_lag.<L>.{e, cg_residual_last, order1_decrease_L0}, item2.<k>.L.L_chosen, item2.<k>.dirs.*.cg_residuals); node log `$SCRATCH/hn_logs/node/p7_item2.log` 58a575f273f8ac901c18bc58d5724e51. Run provenance (REPRO OK 1.3642 on nid003861, PINS OK, PROVENANCE UNCHANGED, A1LATE OK) as in `knowledge/RUNS.md` L382. Contract P7 rev 3 item 2.

**Scored:** missed (`active/gates/notes/P7_theory.md` L245: the theory parts and three fact-based parts held; "(o) edge-bound late" missed with R-H2b cause (1) not ruled out (CG iterate with residual 0.12–0.21 is a stand-in for −G_k⁺ḡ); the L = 30 reuse and best-(m) parts within one sd of their bands (not resolved); both proposer parts missed).

**Status: open, COVERED: P7i2.** MISS-ROUTED (P7_theory.md L727): "superseded by p7r5_item2 and the P7i2 why-task (same lagged-solve question)"; the lag-error decision at θ_500 is DF5 (P7i2, not delivered), covered by P7i2 rev 1.7.

## DF41. P7 item 1 at CE k = 50, 150, 300, 500 along published SOAP: the drift of the kernel's action and of the Gauss–Newton stand-in over Δ steps falls about 6.5–7.3× from k = 50 to 500, and the plug-in gain horizon T_avg is 7.4–14.6 steps (measured; run p7_item1)

**Labels:** seed 5, 1 seed; CE only; published-SOAP states replayed at rate 0.025 (F1c / F20 trajectory) at k = 50, 150, 300, 500; N 1024, NA 1024, NF 2048, CG 250; single-problem; **preliminary**. K = the kernel's action, G = a CE Gauss–Newton stand-in; drifts are relative changes between θ_k and θ_{k+Δ} measured with random probes ("rand") and Lanczos vectors ("lz"); m32 = 1/ρ̂₃₂ along the Δ-step displacement (an estimate, never R). (e): g_next (trS-weighted), T_avg (the plug-in fixed point, trS-weighted T*) and the "F5-type current-reading pool" are weight-basis stand-ins, never Theorem 12's χ_k (on CE BEST_STEP §8 L189 gives no per-mode form); the F5-type value is one current reading per state with a per-direction clip, a different object from F5 (RUNS.md L380).

| k | K drift rand / lz at Δ = 1 | G drift rand / lz at Δ = 1 | m32 at Δ = 1 / 10 / 100 | K drift rand at Δ = 100 | g_next | T_avg | F5-type pool |
|---|---|---|---|---|---|---|---|
| 50 | 0.09681 / 0.07292 | 0.135 / 0.1053 | 0.6495 / 4.489 / 9.932 | 1.007 | 0.2528 | 7.398 | 0.3380 |
| 150 | 0.06377 / 0.0525 | 0.08184 / 0.05936 | 0.4087 / 2.85 / 6.565 | 0.7767 | 0.1716 | 10.62 | 0.2272 |
| 300 | 0.04267 / 0.03268 | 0.05353 / 0.03844 | 0.2578 / 1.522 / 3.664 | 0.5645 | 0.1708 | 14.56 | 0.0761 |
| 500 | 0.01488 / 0.01101 | 0.01843 / 0.01272 | 0.1136 / 0.6526 / 1.244 | 0.227 | 0.0878 | 14.46 | 0.0840 |

- Fall from k = 50 to 500 at Δ = 1: G drift 0.135 → 0.01843 (7.3×, rand), 0.1053 → 0.01272 (8.3×, Lanczos); K drift 0.09681 → 0.01488 (6.5×, rand).
- Drift grows with Δ at every state (e.g. k = 150: K rand 0.06377 / 0.2535 / 0.415 / 0.6538 / 0.7767 at Δ = 1 / 5 / 10 / 30 / 100).
- m32 at k = 150, Δ = 1 is 0.4087, equal to F10/F18's 1/ρ̂₃₂ along SOAP's step at θ_150 (consistency).
- SOAP's basis rotation is exactly 0 between refreshes at every (k, Δ) (results.json rotation_zero_between_refreshes_check, as scored).
- Complete; flags none; series_flops 5.51e13; 394 s.

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_P7_item1/item1.log` 72a9f24a5356a4bc213f19e1ff0f5f39 (k = 50 L13–L20, k = 150 L21–L26, k = 300 L27–L32, k = 500 L33–L38, DONE L39); `bso_P7_item1/out/results.json` af7cf6bc91d581c87fd849ba0fd47850; node log `$SCRATCH/hn_logs/node/p7_item1.log` 392572df0873f575a00b3137718edc41. Run provenance (REPRO OK 1.3642, PROVENANCE UNCHANGED, A1LATE OK) as in `knowledge/RUNS.md` L380. Contract P7 rev 3 item 1.

**Scored:** held (`active/gates/notes/P7_theory.md` L201: t6's δ_G fall, m and rotation held; T upper bound not measurable (not logged); theory parts held; the proposer's T* (14.5 against 30–200) and "δ_K falls faster than δ_G" (6.5× against 7.3×) missed; "Not a theory miss: fact-based, 1 seed").

**Status: explained** as scored (a measurement of drift and plug-in horizons; the two missed proposer parts are fact-based guesses, R-H2b at L201). No P7 MISS-ROUTED or WHY-OPEN line names p7_item1. Not a contradiction of F5 (different object; k = 50 is outside F5's step range; RUNS.md L380).

## DF42. OH1 v4 CE, 600 steps, seeds 5, 6, 7: derived gain (arm 1, ppool) against fixed gain (arm 2, 0.1) ties at the end, paired mean +0.0043 (SE 0.0163, 2 dof), with the sign changing across seeds; arm 3 (per-step pool) at seed 5 1.3681 (measured; runs oh1v4_ce_a1_s5, a2_s5, a3_s5, a1_s6, a2_s6, a1_s7, a2_s7)

**Labels:** seeds 5, 6, 7 for arms 1 and 2, seed 5 only for arm 3; one run per (arm, seed) cell; CE only; single-problem; **preliminary**. OH1 v4 rev 3.1, CE leg: arm 1 = gain ppool (derived per-tensor pooled gain), arm 2 = gain const 0.1 (β₁ = 0.9 control), arm 3 = per-step pool (r3 arm 9's estimator); all gains are weight-basis stand-ins, never Theorem 12's χ_k (CE: no per-mode form, BEST_STEP §8 L189). Same cap rule in all arms (cap-set at 0.999·ρ̂₃₂ on the batch, a fresh root-test estimate every step, an estimate of the edge of R, never R). End/floor = mean of the last 3 held-out evaluations ÷ the seed's floor (1.8415 / 1.7430 / 1.8213). Interim and conditional on the label of summary_v4.txt L1. End losses are measurements (BEST_STEP §8 L191). No ranking against published optimizers.

| arm (gain), seed | end/floor | held-out at k = 600 | cap-set steps (order 32), of 600 | bind32 by phase k ≤ 100 / 100–300 / > 300 | class L / U | gain used (energy-weighted) median by phase | wall |
|---|---|---|---|---|---|---|---|
| 1 (ppool), 5 | 1.3359 | 2.4506 | 27 | 0.273 / 0.000 / 0.000 | 7 / 593 | 0.3271 / 0.1376 / 0.09552 | 446 s |
| 1 (ppool), 6 | 1.3146 | 2.2856 | 19 | 0.192 / 0.000 / 0.000 | 5 / 595 | 0.502 / 0.1864 / 0.1196 | 447 s |
| 1 (ppool), 7 | 1.3308 | 2.4217 | 15 | 0.141 / 0.005 / 0.000 | 3 / 597 | 0.4064 / 0.1496 / 0.09486 | 439 s |
| 2 (const 0.1), 5 | 1.3588 | 2.4961 | 46 | 0.394 / 0.020 / 0.010 | 15 / 585 | 0.1005 / 0.1 / 0.1 | 400 s |
| 2 (const 0.1), 6 | 1.2813 | 2.2287 | 27 | 0.263 / 0.005 / 0.000 | 8 / 592 | 0.1005 / 0.1 / 0.1 | 398 s |
| 2 (const 0.1), 7 | 1.3282 | 2.4155 | 33 | 0.323 / 0.005 / 0.000 | 6 / 594 | 0.1005 / 0.1 / 0.1 | 413 s |
| 3 (per-step pool), 5 | 1.3681 | 2.5120 | 25 | 0.253 / 0.000 / 0.000 | 8 / 592 | 0.2664 / 0.1458 / 0.1193 | 410 s |

- **Paired arm 1 − arm 2 end/floor:** −0.0229 (seed 5), +0.0333 (seed 6), +0.0026 (seed 7); mean +0.004346, SE 0.01626 (2 dof); summary verdict "(b) within 2 paired SE: the end loss does not resolve the gain choice at this design" (CE summary_v4.txt L340). The seed-to-seed sd of the paired difference is 0.028 (OH1v4_theory.md L233).
- Seed 5 only: arm 1 − arm 3 = −0.0322; per-step energy-weighted gain arm 3 − arm 1 median −0.03495 (k ≤ 100), +0.001726 (100–300), +0.02111 (> 300) (summary L334–L338; confound: arm 3 reads its noise from two halves, arm 1 from the 31-dof xsep reading).
- The cap binds almost only in the first 100 steps, and more often in arm 2 than in arm 1 at every seed (k ≤ 100: 0.394 / 0.263 / 0.323 against 0.273 / 0.192 / 0.141).
- The derived gain levels off at about 0.1 late (k > 300 medians 0.0955 / 0.1196 / 0.0949) instead of decaying (scored as DESIGN M4's second case, OH1v4_theory.md L219).
- Every run: non-finite none; rises none; 600 steps. Flops (logged) 2.296e13 (arm 1), 2.255e13 (arm 2), 2.259e13 (arm 3) per run; the logged F/step 253.4 / 248.9 / 249.4 includes diagnostics; the design-only step is 119.5 F (arm 1) and 115.0 F (arm 2) (CE summary L5, L275; FL1 item 5).

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s5_a1.json` 9827064c9ab612698a0f51db3d497da9, `ce_s5_a2.json` 2f8618a891582a1c0181b7f4e6efee4e, `ce_s5_a3.json` e30274da58d971d2d3062440f21225e0, `ce_s6_a1.json` 63248db7891f5c748cdc7e492d1c0af6, `ce_s6_a2.json` ada9d5365ca82c52918913d6226ecfff, `ce_s7_a1.json` b9d3ca82f34649a7934c9342bc95c226, `ce_s7_a2.json` 9fee4404b32b526343e25fd47ea244f0 (keys as DF39; end recomputed = res[0].end in every file); logs `ce_s5_a1.log` ba37cece4bb059621bc194e07db88982, `ce_s5_a2.log` 18c29e84f8ad7d00989d4d4fb616637c, `ce_s5_a3.log` d10e9aaf2c51c1fefe49f2167a5c2fdd, `ce_s6_a1.log` 405cabf603958239645f1c17de08fbf1, `ce_s6_a2.log` d5a9b7a171537f660c29b624b79b4e52, `ce_s7_a1.log` e174c16cf07b7a1b689e05e0f1a8bdac, `ce_s7_a2.log` f386550b86b2b5a06083c16698d26580; `$SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt` 8db039df937caf9d2a5ff9d837103161 (arm headers L4, L94, L184, L274, L289, L304, L319; phase lines and gain lines under each; arm 3 − arm 1 L334–L338; PAIRED L340); node logs `$SCRATCH/hn_logs/node/oh1v4_ce_a1_s5.log` e8fcdbaaeb00b5f1d21924eefd4365bc, `oh1v4_ce_a2_s5.log` 554ea85c0bf8d268b2892d58652e36a8, `oh1v4_ce_a3_s5.log` bfc41e2fc8e6cab0abc43380a8bc4af7, `oh1v4_ce_a1_s6.log` 9334210a60b880ad804903b1e3829b52, `oh1v4_ce_a2_s6.log` e0b92f205b3b42846aa8d5dd160a57a1, `oh1v4_ce_a1_s7.log` 7355dfe9e3634b893464e12e2bc19224, `oh1v4_ce_a2_s7.log` a2fc50b561a6163b4262caaf409f6521. Run provenance as in `knowledge/RUNS.md` L370–L379. Ledger: RUNS.md L370–L374, L378–L379, correction block L458ff; the 3-seed early readout of the same runs is ohce_readout (RUNS.md L464).

**Scored** (`active/gates/notes/OH1v4_theory.md`): per run all held (L223 a1_s5_end, L224 a2_s5, L225 a3_s5, L228 a1_s6, L229 a2_s6, L231 a1_s7, L232 a2_s7; L227 a1_s5 composite held, with its T* and N̂_eff parts missed, L221–L222); paired: s5 missed (L226), s6 missed (L230), s7 held (L233: 3-seed branch (b), "a fact-based tie that does not resolve the gain choice").

**Status: open.** Why the paired difference changes sign across seeds: `knowledge/SUMMARY.md` R10, REQUESTED (answered "not needed now" with a revive trigger, `active/inbox/2026-11-30_1612_active-admin-am2_R10-R11-answer.md`). Why the fixed gain leads early on these runs (ohce_readout, k = 100) and the derived gain wins at a shared prior: R13 → R14, REQUESTED. The paired s5/s6 misses are MISS-ROUTED to the 3-seed reading and to OHCE → BESTGAIN rev 1.5 (OH1v4_theory.md L270–L271); T* and N̂_eff misses MISS-ROUTED, no task (L268–L269: plug-in inputs, fact-based bands, "no decision reads it").

## DF43. P7 item 3 at CE θ_150 and θ_500: re-evaluating K seen batches raises the one-step decrease with K but far less than fresh data does, and per flop K = 1 is chosen at both states (measured; run p7_item3)

**Labels:** seed 5, 1 seed; CE only; states θ_150 and θ_500 of published SOAP (rate 0.025; pins θ and d_SOAP 0.0); N 1024, NA 1024, NF 2048, CG 250; single-problem; **preliminary**. I_K_w = an equal-weight memory of K seen batches re-evaluated at θ_k (P4 folded in), weightings w0–w3; fresh_i = one fresh batch each; S4096 = 4096 fresh sequences; b = corner b (SOAP's P on g_D). Every corner is at its line optimum s_A on set A inside the root-test estimate (cap at 0.999·ρ̂₃₂, an estimate, never R; `hi` = at the cap); scored on F 2048. Decreases are one-draw values with a bootstrap sd over F's sequences; ratios between them are readouts only (E12).

| state | I_K_w0 dec_F at K = 1 / 2 / 4 / 8 / 16 / 32 | I_32 best weighting dec_F | fresh single batches dec_F range (16 batches) | S4096 dec_F (boot sd) | corner b dec_F (= F20) | K choice (cap32) |
|---|---|---|---|---|---|---|
| θ_150 | 1.7387e-02 / 2.5955e-02 / 3.3634e-02 / 3.9537e-02 / 3.8901e-02 / 4.9563e-02 | 7.0323e-02 (w3) | 1.8955e-02 – 2.5870e-02 | 7.2018e-02 (1.47e-03) | 6.8956e-02 (F20 0.0689557, rel 0.0) | 1 |
| θ_500 | 2.0514e-03 / 3.3948e-03 / 4.6181e-03 / 4.9030e-03 / 4.9642e-03 / 6.6241e-03 | 1.6264e-02 (w3) | 9.6843e-04 – 3.0615e-03 | 2.1471e-02 (8.30e-04) | 1.7085e-02 (F20 0.0170854, rel 0.0) | 1 |

- **dec_F rises with K at both states** (w0: θ_500 2.05e-3 → 6.62e-3 from K = 1 to 32, flat at K = 8–16; θ_150 1.74e-2 → 4.96e-2), but **seen batches give far less than the same amount of fresh data**: at θ_500 the 4096-sequence fresh corner lowers F by 2.147e-2 against 6.62e-3 for I_32_w0.
- **K = 1 is chosen at both states** by the rule "per flop, with the re-evaluation cost of seen batches" ((K − 1)·3F); at θ_500 "not resolved" between K = 1 and 2 (P7_theory.md L192). This is a statement about re-evaluation cost, not about memory built from stored gradients.
- **At θ_150 every I_K corner with K ≥ 8 sits at the cap** (`hi`, m32 0.97–0.998): those decreases are set by the cap estimate (E8). At θ_500 the I_K corners are interior (m32 0.05–0.68).
- One θ_500 corner (I_4_w2) has dec_F −3.6003e-07 (boot sd 6.68e-05): no resolved sign.
- Non-finite none; flags none; complete; series_flops 1.19e14; 390 s.

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_P7_item3/item3.log` b4fd06f195136862d09b73261804ac21 (θ_150 L12–L67: I_K L15–L45, fresh L46–L61, S4096 L62, b L64, F20 check L66, K choice L67; θ_500 L68–L120: I_K L69–L98, fresh L99–L114, S4096 L115, b L117, F20 check L119, K choice L120; DONE L121); `bso_P7_item3/out/results.json` c34ff5b53204abf645236a63cc4ec135; node log `$SCRATCH/hn_logs/node/p7_item3.log` c75879cb5c4f58f3a130003d4d6661a2. Run provenance as in `knowledge/RUNS.md` L369 (nid003861 via runq, gate=P7). Contract P7 rev 3 item 3.

**Scored:** held (`active/gates/notes/P7_theory.md` L199: K, r, θ_500 dec(1)/a and transport held; the curve shape and θ_150 dec(1)/a missed); detail lines L192–L197 (p7_item3_K held; _shape missed; _r held, fresh-law r ≈ 12; _dec1_500 held 2.1; _dec1_150 missed 9.2 against 2–8; _transport held, displacements inside the estimate for K ≤ 2 at θ_150 and K ≤ 8 at θ_500).

**Status: open.** Why seen batches re-evaluated at θ_k give so much less than fresh data (the imprint model, unaudited, overstated the seen-batch loss; ESTIMATORS E5's size stays [open]): MISS-ROUTED, no task (P7_theory.md L730–L731, "reopen if a design relies on seen-batch reuse"). Under the owner's 2026-12-01 ruling an open result with no follow-up is improperly closed, so it is REQUESTED: R21 (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R21.md`).

**Correction for the ledger (append only, for the merge fork):** RUNS.md L369 gives "fresh single batches about 1.5–3.1e-3 (boot sd 1.9–3.3e-4)" at θ_500; item3.log L99–L114 give 9.6843e-04 to 3.0615e-03 (boot sd 1.87e-04 to 3.38e-04, consistent with the row's rounded sd range). Three of 16 values (fresh_0 1.0567e-03, fresh_8 9.6843e-04, fresh_10 1.2340e-03) lie below 1.5e-3.

*Merged 2026-12-01 by the knowledge merge fork merge_13 (knowledge_admin:km3) from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/facts_8.md` (md5 fb18af7d7879b4dafb498f4a29b86762; staged at HEAD 378b6dc, sources checked by the staging fork, three numbers spot-checked at merge). Provisional ids facts_8-1 … facts_8-5 = DF44–DF48, in order.*

## DF44. P3 distribution-free checks (model simulation, not bench data): the clipped single-reading gain's effective weight at χ = 0 depends on the law of the per-point readings (within-batch 0.3227–0.4899 over five laws), and the predictable window ratio's bias matches its moment formula except for the infinite-4th-moment law at χ = 0.3 (measured on a CPU model; run p3_sim2)

**Labels:** a **CPU Monte Carlo of a model**, not bench data and not a run of any optimizer on the bench: finite populations of per-point values from five laws (gauss, laplace, t3, sparse, skewed), readings drawn without replacement; `pi1_update` and the kurtosis helper are taken from `bench/bso.py` (md5 567a977a… printed, log L2) by ast. No seed set of the bench applies. Gains are model quantities (χ is the model's true gain); none is BEST_STEP Theorem 12's χ_k measured on the bench. Single model, no SE printed beside the MC means; read the third decimal as MC noise (the "identity" column reproduces w to ≤ 0.005).
- **G1, single reading, χ = 0, clipped effective weight w:** halves 0.6354 (gauss), 0.6311 (laplace), 0.6001 (t3), **0.3405 (sparse)**, 0.6311 (skewed); within-batch (31 dof) 0.4899 / 0.4889 / 0.4624 / **0.3227** / 0.4883 (log L6–L23). The identity w = (χ + E|D|/S)/2 holds in every row to ≤ 0.005; the unclipped w equals χ to ±0.008 (e.g. gauss χ=0.3 halves 0.3036, L8).
- **G1, χ = 0.3:** halves w 0.7005 / 0.6985 / 0.6785 / 0.5251 / 0.7049; within 0.5982 / 0.6007 / 0.5870 / 0.5150 / 0.6094 (L8–L25).
- **G2, predictable window ratio (T past steps), raw bias against the moment formula −(1−χ)[(k_ν−1) − c]/T:** agrees in every row (e.g. gauss χ=0 −0.02052 vs −0.02010) except **t3 at χ = 0.3: −0.03069 against −0.06810** (k_ν 10.89, sample kurtosis unstable; L37); corrected bias ≤ 0.012 in absolute value in every row (t3 χ=0.3 −0.01218); clip bias at χ ≈ 0 within the bound sd/2 in every law (e.g. gauss +0.0573 ≤ 0.0753) (L30–L37).
- **G3, `pi1` verbatim, χ = 0, 4096 directions, 300 steps:** mean χ̂ steps 150–300 0.362 (laplace), 0.367 (skewed), 0.358 (t3), **0.074 (sparse**, κ = 0 at every direction: median κ s2/n2 0.0000) (L41–L44).
- Wall 468 s, login05 CPU, no GPU (L46).

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/held/P3/p3_sim2_output.txt` e0c8e238b99f4fe7bc9edb9bd2452d62 (46 lines, all read); script `$SCRATCH/hn_logs/held/P3/p3_sim2.py` 7fb84ed29b195b902af9bf2d98ba7c14. Audit that read it: `$SCRATCH/hn_logs/held/theory_admin6/P3_derivation_audit.md` 3cc84fa51adfcc7c3aa60a1a3d9c0275 L3, L37. Merged statements it checks: `theory/MEMORY_GAIN.md` (tables at L151–L156, L210–L217). Ledger: `knowledge/RUNS.md` L357.

**Scored:** the P3 derivation's predictions it tests: `active/gates/notes/P3_theory.md` L147 (t5 unclipped w = χ: held), L149 (item-2 bias: held), L150 (item 3 names a second dropped term: missed), L151 (t3 Gaussian table: missed as a general result, "sparse law 0.34"), L152 (T ≳ 130: missed; 206 / 400 distribution-free). P3 is one gate label; MISS-ROUTED at P3_theory.md L162 (explained in MEMORY_GAIN.md, no task).

**Status: explained** (P3_theory.md L162: the law dependence is MEMORY_GAIN Theorem 1; the t3 row at χ = 0.3 is the stated failure of the finite-4th-moment hypothesis, MEMORY_GAIN.md L217). Consequence recorded by the ledger (RUNS.md L357, k5): no single-law constant (for example a 0.151-type correction from the Gaussian model) carries to the bench.

## DF45. P3 Gaussian-model checks (model simulation, not bench data): exact formulas for the clipped single-reading gain match Monte Carlo; `pi1` verbatim sits at mean χ̂ 0.363–0.373 when every true gain is 0; in a χ-mixture the single-reading clipped gain has excess 0.4890 against 0.0161–0.0488 for the pooled, shrunk, zero and fixed-0.1 gains (measured on a CPU model; run p3_sim)

**Labels:** a **CPU Monte Carlo of the Gaussian innovation model** (ESTIMATORS E3, [model]; BEST_STEP §1 L23: no distributional form is part of the theory, so nothing here is a theory result), not bench data. `bso.pi1_update` used verbatim (bso.py 567a977a…, log L2). No bench seed or state.
- **A, single reading at χ = 0 (closed form / MC 2e6):** E χ̂ 0.3634 / 0.3633, w 0.6366 / 0.6368 (halves); 0.1585 / 0.1585, w 0.4916 / 0.4920 (31 dof); 0.1507 / 0.1506, w 0.4839 / 0.4839 (exact ς²) (L6, L11, L16). Unclipped: w equals χ (e.g. halves χ=0.3: 0.2804 / 0.2977 / 0.2998 at n 1e4 / 1e6 / 4e6) and the excess has no finite mean (grows with n) (L27–L31).
- **B, `pi1` verbatim, constant moments, 600 steps, χ = 0 everywhere:** mean χ̂ steps 300–600 0.366 (N 64), 0.364 (4096), 0.363 (82144), w 0.636–0.639 (L35–L38); χ-mixture (80% 0 / 15% 0.3 / 5% 0.9, mean true χ 0.089): mean χ̂ 0.387, w 0.660 (L39).
- **C, predictable window gain (T past readings):** unbiased unclipped; clip bias at χ = 0 matches √((1+1/f)/(πT)) (e.g. f=1, T=130: +0.0700 vs 0.0700); T_min for clip bias ≤ 0.05 at χ = 0: 255 (f=1), 131 (f=31) (L44–L58). EMA form at T = 30, χ = 0: E χ̂ 0.1175, w 0.1175 (predictable) against w 0.1689 with the current reading included (L63).
- **D, drift:** window mean lags χ_t by (T+1)/2 steps, bias +0.0024 / +0.0062 / +0.0190 at T 20 / 60 / 150 (L70–L72).
- **E, pool:** common-gain optimum g 0.1100 (formula 0.1101); per-step pool at χ = 0, N 256, logS sd 2: E ĝ 0.1019 (formula 0.1279) (L76–L82).
- **F, excess MSE of the update in the χ-mixture (N 4096, T 60, S-weighted mean χ 0.083, 200 draws):** single-reading clipped (pi1 as run) **0.4890**; per-direction predictable clipped 0.0280; pool predictable 0.0351; pool per-step (code's gain=pool) 0.0488; shrink to pool 0.0161; zero gain 0.0414; const 0.1 0.0351 (L90–L96).
- Wall 198.9 s, login05 CPU (L1, L98).

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/held/P3/p3_sim_output.txt` b597811faccecb76e26175fe91a197f1 (98 lines, all read); script `$SCRATCH/hn_logs/held/P3/p3_sim.py` 5a1437cee9ac3bdd460fd19528139c0c. Ledger: `knowledge/RUNS.md` L356.

**Scored:** `active/gates/notes/P3_theory.md` L151 (t3: item-1 Gaussian table, missed as a general result) and L152 (T ≳ 130, missed: 131 is the Gaussian case); MISS-ROUTED at L162.

**Status: explained** as a model (P3_theory.md L162; MEMORY_GAIN Theorem 1 and Prop. 2 give the distribution-free statements; DF44 shows the law dependence). Comparison with the bench (RUNS.md L356, k5): the model's pi1 χ̂ at χ = 0 (0.36–0.37) sits below the bench's logged pi1 χ̂ 0.41–0.58 (DF48) and above F5's pooled 0.046–0.224; different objects (model vs bench, pi1 vs pooled), no contradiction with a fact. The F section's ranking (shrink-to-pool lowest) is a model ranking in one mixture, not a bench result.

## DF46. OH1-r3 diagnostic arm 9 (gain = pool, per-step pooled ratio): end/floor 1.3741 at CE seed 5, against 1.4971 for the same design with the per-direction clipped gain; the logged pooled gain falls below 0.15 at 24 of 50 checkpoints after k = 100 (min 0.033) (measured; run OH1r3_diag_a9_s5)

**Labels:** CE, seed 5, 1 seed, 600 steps; single-problem; **preliminary**. Design OH1-r3 (`bench/oh1.py` 14479047485b9a949d81a3a9d996a0f4 driven by `bench/run_oh1.sh` 7dfd0455…, importing `bench/bso.py` 567a977a…), arm = arm 1 of step 1 (basis samp, prec gn, trans gnd, eta jvp, xfit 1, xsep 1, gne 2, lean 1, edge none) with **gain = pool** (the per-step pooled ratio 1 − Σς̂²/Σν², ESTIMATORS E4; a weight-basis stand-in, never Theorem 12's χ_k). No cap set (edge none; capped 0/600); no ρ̂ in this run. η is O4's logged scale.
- **End/floor 1.3741** (json `res[0].end` 1.374137; log ARM line), flops 8.05e11, state 4P, 52 s (8.4 s per 100 steps).
- Logged pooled gain (60 checkpoints, every 10 steps): run mean **0.1723**, range 0.033–0.367; 0.367 at k = 10, 0.267 at k = 100, 0.270 at k = 300, 0.153 at k = 600; **24 of the 50 checkpoints with k > 100 below 0.15**, minimum 0.033 at k = 570 (0.036 at k = 450, 0.043 at k = 420).
- η at k = 100: 0.01275; at k = 600: 0.00707; η < 0 at 7 of 60 checkpoints (min −0.0033).
- Side by side (same seed, same harness, same commit family; one arm field differs): arm 1 with gain = pi1 1.4971 (DF48); arm 10 (xsep = 0) 1.4987 (DF47). OH1 v2's fixed-gain jvp + xfit arm at seed 5: 1.3321 (`knowledge/RUNS.md` L137, a different contract and settings, not like for like).

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_OH1_v3_ce/ce_s5_a9.json` ee4f972ea49aafbd4f9e1295ebed989a (keys res[0].end, res[0].diag[k].chi/eta, res[0].info), `ce_s5_a9.log` c68aba8854e691d892c8bfb6c4adafb0 (ARM line); `provenance_a9_s5.txt`: host nid003973, start 2026-11-29T15:20:46, git b37e3dd, PROVENANCE UNCHANGED, pinned contract `active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md` md5 f0da5b78… (rev 6.4); reproduction gate log `check_repro_2026-11-29_152017_nid003973.log` 2dd2834d… (ARM 1.3642; no REPRO OK line in the provenance file; a log shared by two starts, RUNS.md flags section); `completion_a9_s5.txt` ALLDONE. Ledger: RUNS.md L348.

**Scored:** `active/gates/notes/OH1r3_theory.md` L136: end prediction 1.345 (1.33–1.37) — **missed** narrowly; L155 (χ): run mean 0.1–0.25 and η 0.01–0.02 at k = 100 — **held** (0.172, 0.0128), k = 100 χ 0.02 above the band. MISS-ROUTED (OH1r3_theory.md, group G-OH1r3-diag): the late pooled-gain gap is carried by OH1 v4 and BESTGAIN.

**Correction to records (not a change of numbers):** "the pooled χ stays 0.15–0.27 after k = 100" (`active/ON_HOLD_2026-11-28.md` L50, OH1r3_theory.md L136, `theory/ACCOUNTS.md` L44 and L48 item 3, `theory/MEMORY_GAIN.md` L265) does not match the json: 24 of 50 checkpoints after k = 100 are below 0.15, down to 0.033. RUNS.md L348 already flags it (its "25 of 50" counts k ≥ 110 with a different boundary; recount here: k > 100, 24). For the theory admin.

**Status: open.** Why the pooled gain ends 0.042 above OH1 v2's fixed-gain arm (an end-loss gap, opening after k ≈ 100; facts-based) is not established. theory/ACCOUNTS.md (4) re-assessment (2026-12-01) retired the M4-decay reading and attributes it, as a facts-based hypothesis (1 seed, unvalidated), to the per-step pool's estimator floor (MEMORY_GAIN Prop. 6); the open prior-m⁻ question is BGPRIOR's. No task tests the floor attribution: REQUESTED: R22 (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R22.md`).

## DF47. OH1-r3 diagnostic arm 10 (xsep = 0: the scale read on the training batch instead of separate sequences): end/floor 1.4987 at CE seed 5, within the twin spread of arm 1's 1.4971 (measured; run OH1r3_diag_a10_s5)

**Labels:** CE, seed 5, 1 seed, 600 steps; single-problem; **preliminary**. OH1-r3 arm 1 (gain = pi1, the per-direction clipped single-reading gain, ESTIMATORS E3 [model]; a stand-in, never Theorem 12's χ_k) with **xsep = 0**; harness as DF46 (same oh1.py 14479047…, run_oh1.sh 7dfd0455…, commit b37e3dd). Edge none; capped 0/600.
- **End/floor 1.4987** (json 1.498721; log ARM line), flops 8.05e11, state 6P, 45 s.
- Logged pi1 mean χ̂ 0.428–0.485 (0.485 at k = 10, 0.463 at k = 100, 0.451 at k = 600); η at k = 100 0.00253; η < 0 at 3 of 60 checkpoints (min −0.00114).
- Arm 10 − arm 1 (seed 5, _r2): +0.0016, below the step-1 twin spread σ_r 0.0030 (DF48).

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_OH1_v3_ce/ce_s5_a10.json` 66d453148b6f79fefae59701c9c3f051, `ce_s5_a10.log` 8605025248a1578e020b063fe296fc75; `provenance_a10_s5.txt` (nid003973, start 2026-11-29T15:20:46, git b37e3dd, PROVENANCE UNCHANGED, contract rev 6.4 f0da5b78…); reproduction gate log `check_repro_2026-11-29_152017_nid003973.log` (shared with arm 9; no REPRO OK line in the provenance file); `completion_a10_s5.txt` 40f91832…. Ledger: RUNS.md L346.

**Scored:** OH1r3_theory.md L137: 1.490 (1.45–1.52) — **held** ("xsep has no effect; equals arm 1 within σ_r").

**Status: explained** (the scale reading's data source is not the cause of the step-1 miss; held as predicted).

## DF48. OH1-r3 step 1 at CE, 3 seeds: with the per-direction clipped single-reading gain (pi1) every arm ends at 1.44–1.50 end/floor, about 0.125 above published SOAP per step at every seed; the cost-cut arm and the lean twins change the end by less than the seed-pair spread (measured; runs OH1r3_s1_a{1,2,7,8}_s5_r2, OH1r3_s1_a{1,2,7,8}_s6, OH1r3_s1_a{1,2,7,8}_s7)

**Labels:** CE, seeds 5, 6, 7, one run per (arm, seed), 600 steps; single-problem; **preliminary** for any explanation. Design OH1-r3 (`bench/oh1.py` 14479047…, `bench/run_oh1.sh` 9a81e3a1…, importing `bench/bso.py` 567a977a…; `soap.py` d90c23e2… pinned); every arm uses **gain = pi1**, the per-direction clipped single-reading gain (ESTIMATORS E3 [model]; a stand-in for DESIGN M3's χ, never Theorem 12's χ_k). Edge none, capped 0/600 in all twelve runs; no ρ̂ is used. End losses are measurements; BEST_STEP §8 L191 gives no end-loss statement.
- Arms (json `res[0].arm`): **arm 1** basis samp, prec gn, trans gnd, eta jvp, xfit 1, xsep 1, gne 2, lean 1; **arm 2** = arm 1 with gne 4, jsub 8 (the cost cut); **arm 7** = arm 1 with lean 0; **arm 8** = arm 2 with lean 0 (arms 7, 8: the lean twins).

| arm | seed 5 (_r2) | seed 6 | seed 7 | mean | minus SOAP F1c 0.025 per seed (1.3604 / 1.3168 / 1.3486) | flops per run |
|---|---|---|---|---|---|---|
| 1 | 1.4971 | 1.4476 | 1.4597 | 1.4681 | +0.1367 / +0.1308 / +0.1111 (mean +0.1262, se 0.0077) | 8.05e11 |
| 2 | 1.4933 | 1.4406 | 1.4679 | 1.4673 | +0.1329 / +0.1238 / +0.1193 (mean +0.1254, se 0.0040) | 5.45e11 |
| 7 | 1.4944 | 1.4522 | 1.4634 | 1.4700 | +0.1340 / +0.1354 / +0.1148 | 8.47e11 |
| 8 | 1.4977 | 1.4427 | 1.4625 | 1.4676 | +0.1373 / +0.1259 / +0.1139 | 5.87e11 |

- Ends: json `res[0].end` (to 6 decimals: s5 1.497139 / 1.493328 / 1.494369 / 1.497724; s6 1.447561 / 1.440643 / 1.452244 / 1.442693; s7 1.459737 / 1.467930 / 1.463353 / 1.462506), equal to each log's ARM line at 4 decimals. The SOAP column is F1c's per-seed end at rate 0.025 (side by side per step, not equal flops; not a ranking).
- **Lean twins** (arm 7 − arm 1, arm 8 − arm 2): −0.0028 / +0.0047 / +0.0036 and +0.0044 / +0.0020 / −0.0054 (s5 / s6 / s7); σ_r over the 6 pairs (difference sd / √2) **0.0030**.
- **Cost-cut arm** (arm 2 − arm 1): −0.0038 / −0.0069 / +0.0082, mean −0.0008, se 0.0046 (2 dof); flops 5.45e11 against 8.05e11 (0.68×).
- Logged pi1 mean χ̂ (60 checkpoints per run): arm 1 0.412–0.491 (s5), 0.448–0.584 (s6), 0.420–0.489 (s7); over all twelve runs 0.412–0.584, the maxima at k = 10; after k = 100 0.412–0.518. O4's η < 0 at 1–9 of 60 checkpoints in every run (min −0.004354, arm 8 seed 5).
- **First attempts at seed 5** (RUNS.md L300–L306, rc=4 PROVENANCE CHANGED, a bench commit 5cef8c9→c429151 mid-run; files in `bso_OH1_v3_ce/failed_provchange_1506/`): ends 1.497139 / 1.493328 / 1.494369 / 1.497724 for arms 1 / 2 / 7 / 8, equal to the _r2 reruns to 6 decimals; measurements with a provenance flag, not new numbers.
- Side by side (not like for like: a different contract and settings, gain const): OH1 v2's jvp + xfit arm 1.3321 / 1.2900 / 1.3016 at seeds 5 / 6 / 7 (RUNS.md L137, L194, L195); arm 1 − that arm +0.165 / +0.158 / +0.158.

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_OH1_v3_ce/ce_s{5,6,7}_a{1,2,7,8}.json` — s5: a1 3b549edea5072a52d36c88a1e2af713c, a2 18311d67d1cf3b924464d9c5d3b02ff4, a7 18a701b292ddc246738e946183e1e88a, a8 3599ee7aff28bba1cc56eae24e105687; s6: a1 8277fd05732f10d01582b5d816749bf5, a2 b3e3c0b83a4c837cd1ed97e491e20d0c, a7 28d5510f538082939bc2bb963c581601, a8 f904cebf559150f1e473c381cfc586de; s7: a1 48d0ec17ea67bc0a49af6b77b09b85ec, a2 f384b9f76358ebf800b1634f76392134, a7 9c3cebecc512ca76b2149634bb4df9d1, a8 99288a37fef6295d2ead13c8af4b7a42; logs `ce_s{5,6,7}_a{1,2,7,8}.log` (s5 a1 581838ae…, a2 3979001c…, a7 a718871e…, a8 977fb221…; s6 a1 11a5a54d…, a2 dd028718…, a7 84e2480e…, a8 76614ff0…; s7 a1 46ab1761…, a2 845075c0…, a7 a64af63c…, a8 85d10032…). Provenance `provenance_a{1,2,7,8}_s{5,6,7}.txt`: host nid003973, lanes 1–4, git 94f1d63 (seeds 5, 7) and c429151 (seed 6), PROVENANCE UNCHANGED in each; pinned contract `active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md` 4de83f9c…; reproduction gate logs `check_repro_2026-11-29_1506{37,42,54,57}_nid003973.log` (ARM 1.3642; no REPRO OK line in the provenance files). Ledger: RUNS.md L312–L336.

**Scored** (`active/gates/notes/OH1r3_theory.md`): arm 1 and arm 2 at every seed **missed** (L120–L121, L124–L127; rescored first attempts L150–L151: predicted 1.337 / 1.352 at seed 5, SOAP − 0.007 to − 0.042 at seeds 6, 7); twins **held** (L122–L123, L128–L131, L152–L153); σ_r **held** (L132: 0.005 predicted, 0.0030); arm 2 − arm 1 **missed** (L133: +0.015 ± 0.010 predicted). All routed: MISS-ROUTED group G-OH1r3-pi1 and "OH1r3_s1" (OH1r3_theory.md "Miss triage" and "Routing fix" sections), no task, superseded by OH1 v4.

**Status: explained** by theory's routing — the estimator: pi1, the per-direction clipped single-reading gain, puts batch noise into u and shrinks O4's η (OH1r3_theory.md G-OH1r3-pi1; theory/ACCOUNTS.md (4); MEMORY_GAIN Theorem 1 and Prop. 2). The design moved to the predictable pooled gain (OH1 v4). Caveat kept from ACCOUNTS (4): the true χ along OH1 is not known, so the size of pi1's effect rests on the like-for-like arm 9 (DF46, 1 seed) and on MEMORY_GAIN's bounds, not on a measurement of χ. The cost-cut effect of arm 2 is not measured (both arms carry pi1's noise). Not an optimizer ranking: the SOAP column places our design only.

*Merged 2026-12-01 by the knowledge merge fork merge_13 (knowledge_admin:km3) from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/facts_9.md` (md5 07edf91753627ae55b073192aabff41c; staged at HEAD 378b6dc, sources checked by the staging fork, three numbers spot-checked at merge). Provisional ids facts_9-1 … facts_9-6 = DF49–DF54, in order.*

## DF49. OH1 v2 on published SOAP, MSE, seeds 5, 6, 7: the jvp and order-2 line arms end below published SOAP per step at every seed (3.6367–7.5699 against 9.2698–12.3312 end ÷ floor), none reaches SOAP's end within SOAP's flops, and the order-2 line scale ends below the order-1 jvp scale at every seed (measured; runs oh1_v2_mse_s5, oh1_v2_mse_s6, oh1_v2_mse_s7)

**Labels:** MSE; seeds 5, 6, 7, one run per (arm, seed); 600 steps; single-problem; **preliminary** (one run per cell; MSE seed spread is large, F1c). Ungated, no prior theory prediction (retroactive active audit R-H00/R-H8 FAIL; ON_HOLD L46). Our design (`bench/oh1.py`) against **published SOAP** (soap.py d90c23e2…) at F1c's tuned MSE rate 0.015 (itself preliminary). Design constants disclosed, not derived: gain=const (1 − β₁ = 0.1), rint 10, gne 2, xfit 1 (the scale is read on the next pool batch, oh1.py L73). The cap is the **root-test estimate** of the edge of R at order 24, fresh every 10 steps and carried in between (never R); the carried estimate was 0.35–2.83× the fresh one in the v2 debug (`dbg_oh1_v2a/v2.log`, per `active/gates/notes/P1_knowledge.md` L211, L396; the "0.4–2.6" in the merged results file is a misquote). No step is read as "inside R". Columns (`bench/test_oh1.py summary`): end = end ÷ floor (mean of the last 3 held-out evaluations ÷ 1.28); @Fsoap = held-out ÷ floor at SOAP's total flops (3.75e11); F→soap = flops to reach SOAP's end ÷ SOAP's flops (inf = never); flops = total ÷ SOAP's; cap = steps at the cap of 600.

| Arm (settings beyond the common ones) | end s5 / s6 / s7 | @Fsoap s5 / s6 / s7 | F→soap | flops | cap |
|---|---|---|---|---|---|
| published SOAP, rate 0.015 | 12.3312 / 9.2698 / 11.0251 | 12.3072 / 9.2496 / 11.0062 | 0.98 | 1.00 | 0 |
| 1: eta=jvp | 5.2880 / 7.5699 / 5.6717 | 23.0247 / 22.0220 / 16.0514 | 1.49 / 2.46 / 1.55 | 3.88 | 328 / 217 / 100 |
| 2: eta=jvp, beyond=real | 10.1750 / 12.2223 / 3.9863 | 30.2185 / 34.3541 / 14.2902 | 2.18 / inf / 1.21 | 4.06 / 5.04 / 4.13 | 90 / 577 / 127 |
| 3: eta=line, k=2 | 4.3353 / 3.6367 / 4.9297 | 25.0708 / 13.6129 / 18.1510 | 1.53 / 1.30 / 1.68 | 4.58 | 198 / 87 / 92 |
| 4: eta=jvp, decay=1 | 6.2797 / 11.1753 / 6.9086 | 19.9609 / 47.7213 / 15.0193 | 1.42 / inf / 1.42 | 3.88 | 135 / 302 / 90 |

(Common settings of arms 1–4: basis=samp prec=gn trans=gnd gne=2 rint=10 gain=const xfit=1; `provenance.txt` "arms:" line.)
- **Per step:** arms 1 and 3 end below SOAP at every seed (SOAP's end is 1.22–2.84× theirs); arms 2 and 4 end below SOAP at seeds 5 and 7 and above it at seed 6 (12.2223 and 11.1753 against 9.2698); the order-2 line arm (3) ends below the order-1 jvp arm (1) at every seed, by 0.9527 / 3.9332 / 0.7420 (computed here from the table).
- **Per flop:** at SOAP's flop budget every design arm is above SOAP's end at every seed (@Fsoap 13.61–47.72 against 9.25–12.31); the arms that reach SOAP's end need 1.21–2.46× SOAP's flops.
- The SOAP arm reproduces F1c's seed values 12.3312 / 9.2698 / 11.0251 at 4 decimals.
- No end is non-finite. Arm 2 (beyond=real) sits at the cap on 577 of 600 steps at seed 6.

**Sources** (re-read 2026-12-01): `$SCRATCH/hn_logs/bso_OH1_v2_mse_s5/summary.txt` 63792a9f1f248eb4c4861b4dd9ee835f L3–L9, `bso_OH1_v2_mse_s6/summary.txt` 5fcbd043fea26396264414f46c4244ac L3–L9, `bso_OH1_v2_mse_s7/summary.txt` eddd857cef1c891dc1e976d10212171d L3–L9; the per-arm jsons `mse_s{5,6,7}_a{0..4}.json` (key `res[0].end`, equal to the summaries at 4 decimals); `provenance.txt` ac22ce52… / fc41e9b3… / 03d319c5… (host nid001397, commit 8b899a1, clean tree, `PROVENANCE UNCHANGED`, completion `ALLDONE`; no `REPRO OK` line in the provenance; the cited check_repro logs `check_repro_2026-11-29_134814_nid001397.log` and `_134828_nid001397.log` show 1.3642; the second is shared by two lanes, RUNS.md Flags "Reproduction gates"); node logs `node/oh1_v2_mse_s5.log` e930d482…, `_s6.log` 10c8d8d7…, `_s7.log` 66c5f590…. Code: `oh1.py` 79edf8741b29820ebd54e6da97f3db39, `run_oh1.sh` e5453687c3f23569f4974310ba2e6201, `test_oh1.py` b91e6a56…, `bso.py` 567a977a…, `rootR.py` 2b5086e0…, `soap.py` d90c23e2…. Merged results submission `active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md` (ad9b71d342b561b63cd0e5a28037905f) L22–L34. Ledger: `knowledge/RUNS.md` L196–L198.

**Scored:** no theory SCORED line (ungated; no prediction in force). The worker's fact-based guesses are scored in `active/ON_HOLD_2026-11-28.md` L46 (CE s5 only).

**Status: open.** (i) Why the order-2 line scale beats the order-1 jvp scale on MSE at every seed: the explanation task P1 (rev 6.2, "is it the cap?") never ran and was rewritten into P1 rev 12.2 (cheap R estimates, F21), which does not answer it; REQUESTED: R23 (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R23.md`). (ii) Why the jvp and line arms end 1.22–2.84× below published SOAP per step on MSE while losing per flop: SOAP's MSE failure regime is R1 (REQUESTED); the design side is part of the same new request. OH1 status: active as OH1 v4 (ON_HOLD L35ff).

## DF50. OH1 v2 on published SOAP, CE, seeds 5, 6, 7: the jvp and order-2 line arms end 0.02–0.05 below published SOAP per step at 3.88–4.58× its flops; at SOAP's flop budget every design arm is above SOAP (measured; runs oh1_v2 (seed 5), oh1_v2_ce_s6_r3, oh1_v2_ce_s7_r3)

**Labels:** CE; seeds 5, 6, 7, one run per (arm, seed); 600 steps; single-problem; **preliminary**. Ungated, no prior theory prediction (as DF49). Published SOAP at F1c's tuned CE rate 0.025. Arms, columns, cap (root-test estimate at order 24, carried; never R) and constants as DF49. Floors 1.8415 / 1.7430 / 1.8213 (seeds 5 / 6 / 7). Seeds 6, 7 are the `_r3` reruns; the first attempts `bso_OH1_v2_ce_s6`, `_s7` have no summary and no END block and are not used (RUNS.md L175–L176, L182–L183).

| Arm | end s5 / s6 / s7 | @Fsoap s5 / s6 / s7 | F→soap | flops | cap |
|---|---|---|---|---|---|
| published SOAP, rate 0.025 | 1.3604 / 1.3168 / 1.3486 | 1.3595 / 1.3160 / 1.3478 | 0.98 | 1.00 | 0 |
| 1: eta=jvp | 1.3321 / 1.2900 / 1.3016 | 1.6000 / 1.5270 / 1.5660 | 3.36 / 3.04 / 2.91 | 3.88 | 37 / 40 / 43 |
| 2: eta=jvp, beyond=real | 1.3863 / 1.3400 / 1.3455 | 1.6750 / 1.5826 / 1.6160 | inf / inf / 4.07 | 4.53 / 4.25 / 4.20 | 326 / 185 / 161 |
| 3: eta=line, k=2 | 1.3309 / 1.2964 / 1.3281 | 1.6467 / 1.5649 / 1.6052 | 3.90 / 3.74 / 3.97 | 4.58 | 41 / 33 / 60 |
| 4: eta=jvp, decay=1 | 1.3712 / 1.3180 / 1.3371 | 1.5940 / 1.5211 / 1.5597 | inf / inf / 3.23 | 3.88 | 40 / 32 / 36 |

- Per step, arms 1 and 3 end below SOAP at every seed (by 0.0204–0.0470); arms 2 and 4 end above SOAP at seeds 5 and 6 and below it at seed 7.
- On CE, arm 3 against arm 1: −0.0012 / +0.0064 / +0.0265 (no consistent sign, unlike MSE).
- The SOAP arm reproduces F1c's seed values at 4 decimals (F1c's reproduction note).

**Sources:** `$SCRATCH/hn_logs/bso_OH1_v2_ce/summary.txt` 4a500d7876cc3f770cb5225c0a9b4fa7 L3–L9 (host nid200345, commit 5b3ebbe, `run_oh1.sh` ad444bfc4dded4ef1a28b2784636646c), `bso_OH1_v2_ce_s6_r3/summary.txt` 848067aea37964135f3bfc922dc8a885, `bso_OH1_v2_ce_s7_r3/summary.txt` 07d8aaa8dc903941fcbc3e142af94132 (commit 8b899a1, `run_oh1.sh` e5453687…); jsons `ce_s{5,6,7}_a{0..4}.json` (`res[0].end`, equal at 4 decimals); `provenance.txt` 5b32ef9a… / f87661371… / bfbb2bcd… (clean tree, `PROVENANCE UNCHANGED`, `ALLDONE`; no `REPRO OK` line; check_repro logs `check_repro_2026-11-29_123355_nid200345.log`, `_134811_nid001005.log`, `_134814_nid001397.log` show 1.3642); node logs `node/oh1_v2.log` f085ec69…, `node/oh1_v2_ce_s6_r3.log` 2d0def33…, `node/oh1_v2_ce_s7_r3.log` f3877235…. Code as DF49 (`oh1.py` 79edf874… in all three). Merged submission ad9b71d3… L11–L20. Ledger: RUNS.md L137, L194, L195.

**Scored:** no theory SCORED line. Worker's CE s5 guesses (arms 1–3 1.34–1.38, arm 4 1.33–1.37) scored in ON_HOLD L46: arms 1 and 3 missed low, arm 2 above.

**Status: open** (the per-step and per-flop numbers are measured; why the jvp and line arms end below SOAP per step on CE by 0.02–0.05 is part of R23 (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R23.md`), which compares the two losses). OH1 is active as OH1 v4.

## DF51. The `bso.py` SOAP re-implementation ("variant") and its measured-gain and transport arms, MSE, rates 0.015–0.03, seed 5: the pooled measured gain ends below the fixed gain at all four rates, and transport + pooled gain is far lower at 0.025–0.03 (measured; run bso_controls_mse)

**Labels:** MSE; **seed 5 only, one run per cell, no SE: preliminary**; single-problem; 600 steps; **re-implementation era: the variant is not published SOAP and not a baseline (closed/README.md C6); no row here is a comparison with published SOAP's tuned behaviour**. Arms: published SOAP (`opt=soap`); the variant `basis=true prec=sqrtv eta=sched` with `gain=const` (fixed 0.1), `gain=pool` (the pooled weight-basis measured gain, ESTIMATORS E4, a stand-in, never Theorem 12's χ_k), and `gain=pool trans=gnd lamsrc=gn gne=10` (transport, order 1, the OH2 transport bug present: transport added to the uncorrected first moment, ON_HOLD L115). Flops per 600 steps: published SOAP 3.753e11, variant 4.780e11, transport arm 5.441e11 (json `hl` last entry). Floor 1.28. Code md5 not recorded at run time (before runq.sh and provenance blocks).

| Rate | published SOAP | variant, gain const | variant, gain pool | variant, pool + transport | pool − const | (pool + transport) − pool |
|---|---|---|---|---|---|---|
| 0.015 | 12.3312 | 11.6768 | 10.2110 | 10.3224 | −1.4658 | +0.1114 |
| 0.02 | 14.5319 | 10.6034 | 9.7136 | 9.7268 | −0.8898 | +0.0132 |
| 0.025 | 23.2068 | 10.6712 | 10.4167 | 9.6965 | −0.2545 | −0.7202 |
| 0.03 | 10.9529 | 16.9228 | 15.1999 | 10.2483 | −1.7229 | −4.9516 |

- The pooled measured gain ends below the fixed gain at all four rates (one seed, no SE). Its logged pooled gain at 10% / 50% / 100% of the run is in `diag` (e.g. rate 0.02: 0.807 / 0.567 / 0.0696 in the soapT log, DF53).
- The published SOAP cells equal F1c's seed-5 values at 4 decimals (12.3312, 14.5319, 23.2068, 10.9529).
- The rows contradict the closed admin's notes on OH3/OH5 (ON_HOLD L217, "neither arm had a rate sweep"; L238, "No rate sweep for the gain arm"): both gain arms have four MSE rates here (RUNS.md L49 flag).
- Differences are computed here from the json `end` values (full precision, rounded to 4 decimals).

**Sources:** `$SCRATCH/hn_logs/bso_controls_mse.json` 07358f80e286731d4bf2bbed34060743 (keys floor 1.28, P 82144, F 150994944, `res[i].arm`, `res[i].end`, `res[i].hl`, 16 arms, no non-finite held-out); no `.log` saved. Driver `controls.sh` (md5 not recorded). Ledger: RUNS.md L49. Cited by F1 (source ᶜ), ON_HOLD OH3 (L122ff), OH5 (L147ff), closed C6.

**Scored:** none (pre-gate, no prediction).

**Status: open.** Why the pooled measured gain helps on the variant on MSE (and the size of the effect): OH5, on hold, settle condition "that account first (charter stage 3), then published SOAP at 3 seeds" (ON_HOLD L162). COVERED: OH5. Why transport + gain helps at the higher rates while transport with the fixed gain blows up (DF53): OH3 (on hold, settle "as OH2", ON_HOLD L133). COVERED: OH3. Why the variant differs from published SOAP: C6/C11, REQUESTED R6. Contrast with OH1 v4 (the derived gain ends far above the fixed gain on its own MSE trajectories, RUNS.md L387–L390): R14 (REQUESTED) — see the R-S2 section.

## DF52. The same re-implementation arms on CE, rates 0.03–0.06, seed 5: the pooled measured gain is at the fixed gain at rate 0.03 and above it at 0.04–0.06; every variant arm ends below published SOAP at each rate (measured; run bso_controls_ce)

**Labels:** as DF51 (seed 5 only, one run per cell, no SE, preliminary; single-problem; re-implementation era, C6; pooled gain a stand-in; transport arm with the OH2 bug; code md5 not recorded). Floor 1.8415.

| Rate | published SOAP | variant, gain const | variant, gain pool | variant, pool + transport | pool − const | (pool + transport) − pool |
|---|---|---|---|---|---|---|
| 0.03 | 1.3680 | 1.3459 | 1.3453 | 1.3535 | −0.0005 | +0.0082 |
| 0.04 | 1.4699 | 1.3502 | 1.3751 | 1.3678 | +0.0249 | −0.0073 |
| 0.05 | 1.4719 | 1.4640 | 1.4971 | 1.3920 | +0.0331 | −0.1051 |
| 0.06 | 1.8007 | 1.4807 | 1.5212 | 1.4996 | +0.0405 | −0.0216 |

- On CE the pooled measured gain is not better than the fixed gain at any rate measured (−0.0005 at 0.03, then +0.0249 to +0.0405), against MSE where it is better at all four (DF51). One seed; no SE.
- Published SOAP at 0.03 and 0.04 equals F1c's seed-5 values (1.3680, 1.4699); 0.05 and 0.06 are F1's cells (1.4719, 1.8007), not rerun in F1c.
- The variant's best CE cell is gain const at 0.03 (1.3459); C6 records the variant against published SOAP per rate.

**Sources:** `$SCRATCH/hn_logs/bso_controls_ce.json` ac2b605380c1133fda3dafa874956e7f (16 arms, keys as DF51, no non-finite held-out); no `.log`. Ledger: RUNS.md L48 (with the OH3/OH5 "no rate sweep" contradiction flag). Cited by F1 (ᶜ), OH3, OH5, C6.

**Scored:** none.

**Status: open.** The CE-against-MSE sign difference of the pooled gain's effect on the variant: OH5 (COVERED, on hold; settle condition ON_HOLD L162 asks for the account first). Variant against published SOAP: REQUESTED R6.

## DF53. Transport added to the re-implementation's first moment (`soapT.sh`, with the OH2 bug), CE 0.02 / 0.04 and MSE 0.01 / 0.02, seed 5: with the fixed gain it blows up at CE 0.04 and at both MSE rates; with the pooled gain it does not (measured; runs bso_soapT_ce_0.02, bso_soapT_ce_0.04, bso_soapT_mse_0.01, bso_soapT_mse_0.02)

**Labels:** seed 5 only, one run per cell, preliminary; single-problem; 600 steps; re-implementation era (C6); **transport with the known bug** (added to the uncorrected first moment, up to 10× too large early; ON_HOLD L115), order 1, `lamsrc=gn gne=10`; pooled gain a stand-in. Flops 4.78e11 (no transport) and 5.44e11 (transport arms). Code md5 not recorded.

| Loss, rate | variant (const, no transport) | const + transport | pool + transport |
|---|---|---|---|
| CE 0.02 | 1.3652 | 1.3663 | 1.3695 |
| CE 0.04 | 1.3502 | **2.8349** | 1.3678 |
| MSE 0.01 | 11.7736 | **90.2778** | 11.2620 |
| MSE 0.02 | 10.6034 | **62.5602** | 9.7268 |

- **Finite blow-ups, not NaN:** every held-out value is finite (60 evaluations per arm); the const + transport arms end 2.1×, 7.7× and 5.9× above the no-transport arm at CE 0.04, MSE 0.01, MSE 0.02.
- **Divergence class: undetermined** (RUNS.md L45–L47 and the Divergences section L419ff, ESTIMATORS E10 item 5): no per-step scale or ρ̂ was logged; the known transport bug makes (ii-b) or (i) likely; a bugged run does not test the theory.
- Logged gain at 10% / 50% / 100% of the run (`closed/logs/soapT_transport_test.log`): const arms 0.1 throughout; pool + transport CE 0.02: 0.47 / 0.348 / 0.0898; CE 0.04: 0.489 / 0.23 / 0.0728; MSE 0.01: 0.524 / 0.803 / 0.0774; MSE 0.02: 0.807 / 0.567 / 0.0696.
- Exact duplicates across files (deterministic, same seed): the variant at CE 0.02 equals grid arm 0 (1.3652230205674416, DF54); at MSE 0.01 equals grid arm 20 (11.77357162038485); at CE 0.04 and MSE 0.02 the variant and pool + transport cells equal the controls files' cells (DF51, DF52).

**Sources:** `$SCRATCH/hn_logs/bso_soapT_ce_0.02.json` eb2931c7eb6e71ff63553c84fbcd6bbe, `bso_soapT_ce_0.04.json` 5360ada6e4e425bf2c636d025beb1ea8, `bso_soapT_mse_0.01.json` 7b55c83b30505023feff71145c16c9a1, `bso_soapT_mse_0.02.json` 8d23afb5ffe60cd5ba1b06e98f731b5d (`res[i].end`, `res[i].hl`); log `bs_optimizer/closed/logs/soapT_transport_test.log` ecf81e84c566a5c1270373dd9b121b18 (ARM lines, `ALLDONE`). Driver `bench/soapT.sh` (md5 not recorded at run time). Ledger: RUNS.md L44–L47.

**Scored:** none.

**Status: open.** Why transport with the fixed β₁ blows up: OH2, on hold; settle condition "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds" (ON_HOLD L119; the first two parts met by OH1 v2–v4's trans=gnd arms, the third missing, ON_HOLD OH2 cross-reference). COVERED: OH2. Why the pooled gain removes the blow-up: OH3 (COVERED, on hold, "as OH2").

## DF54. The OH1 grid of 2026-11-28 on the re-implementation, CE (and one MSE baseline), seed 5: 19 arms recorded; 15 CE arms end finite (1.3451–2.4066 end ÷ floor) and the MSE baseline arm 20 at 11.7736; 3 CE arms end NaN (arms 14, 16, 19, class undetermined); at the variant's flop budget every finite design arm is at 1.5682–2.3402 against the variant's 1.3644 (measured; runs bso_slurm/arm0–13, 15, 20 and arms 14, 16, 19)

**Labels:** seed 5 only, one run per arm, preliminary; single-problem; 600 steps (K 600, B 32); CE except arm 20 (MSE). **Re-implementation era (C6): arm 0 and arm 20 are the variant at rate 0.02 / 0.01, not published SOAP**; no row is a comparison with published SOAP. Design arms (`bso.py`, `eta=line` or `eta=jvp`, no rate) use the clipped single-reading per-direction gain pi1 (ESTIMATORS E3 stand-in, never χ_k) unless the arm says otherwise, the `gain=const` arms carry the transport bug (ON_HOLD L25, "a transport bug in the gain=const arms"), the `jvp` arms had no cap from R, and their scale numerator is the self-memory O4 form (`bench/bso.py` L363–L367; ON_HOLD L33: the NaN endings and the missing cap "are conditional on the scale's numerator and are not evidence about the design or the theory"). The line arms are capped at the linearised (order-1) source-rate estimate of the edge of R (an estimate, never R). Code md5 not recorded at run time (Slurm job 62179422, nid200312, before runq.sh); `closed/C1_bench_snapshot/bso.py` (bf2dcad0a49f878e51479a27ebbea202) is the earlier login-node start's code, not shown to be the code that ran. Columns: end = end ÷ floor (log ARM line; json `res[0].end`); flops = total at the last held-out evaluation; @F0 = held-out ÷ floor at the last evaluation whose flops ≤ the variant's 4.780e11 (computed here from json `hl`; ON_HOLD L18's "1.56–2.34" from `bench/analyze.py` agrees); χ = the logged gain at 10% / 50% / 100% of the run.

| Arm | settings | end | flops | @F0 (step) | χ at 10 / 50 / 100% | state |
|---|---|---|---|---|---|---|
| 0 | variant lr0 0.02 (CE) | 1.3652 | 4.78e11 | 1.3644 (600) | 0.1 / 0.1 / 0.1 | 2P |
| 1 | samp gn pi1 gnd line (derived default) | 1.3961 | 1.79e12 | 1.6229 (160) | 0.502 / 0.441 / 0.417 | 5P |
| 2 | true emp pi1 gnd line | 1.7389 | 1.54e12 | 2.3402 (180) | 0.433 / 0.428 / 0.445 | 5P |
| 3 | true gn pi1 gnd line | 1.4024 | 1.76e12 | 1.6559 (160) | 0.508 / 0.477 / 0.421 | 5P |
| 4 | samp emp pi1 gnd line | 1.7628 | 1.74e12 | 2.3124 (160) | 0.425 / 0.448 / 0.447 | 5P |
| 5 | samp gn pi1 trans=none line | 2.4066 | 1.74e12 | 1.6288 (160) | 0.504 / 0.425 / 0.35 | 4P |
| 6 | samp gn pi1 trans=exact line | 1.3872 | 2.01e12 | 1.6633 (140) | 0.405 / 0.37 / 0.333 | 5P |
| 7 | samp gn gain=const gnd line | 1.3600 | 1.79e12 | 1.6078 (160) | 0.1 / 0.1 / 0.1 | 3P |
| 8 | samp gn gain=pool gnd line | 1.3600 | 1.79e12 | 1.6184 (160) | 0.323 / 0.192 / 0.128 | 3P |
| 9 | samp gn gain=ema gnd line | 1.3733 | 1.79e12 | 1.6356 (160) | 0.329 / 0.214 / 0.179 | 5P |
| 10 | samp gn pi1 lamavg=ema gnd line | **1.3451** | 1.79e12 | 1.5712 (160) | 0.51 / 0.461 / 0.4 | 5P |
| 11 | samp gn pi1 gnd line c=0.5 | 1.4194 | 1.79e12 | 1.6883 (160) | 0.439 / 0.401 / 0.365 | 5P |
| 12 | samp gn pi1 gnd line k=2 | 1.3997 | 1.35e12 | 1.5682 (210) | 0.502 / 0.451 / 0.393 | 5P |
| 13 | samp gn pi1 gnd line k=8 | 1.4864 | 2.75e12 | 1.7467 (100) | 0.502 / 0.457 / 0.297 | 5P |
| 14 | samp gn pi1 gnd jvp c=1 | **nan** (held-out nan at step 284) | 4.91e11 | 9.0489 (270) | 0.622 / 0.479 / 0.387 | 5P |
| 15 | samp gn pi1 gnd jvp c=0.5 | 1.6396 | 1.04e12 | 1.5694 (270) | 0.561 / 0.393 / 0.377 | 5P |
| 16 | samp gn pi1 gnd jvp c=2 | **nan** (held-out nan at step 170) | 2.94e11 | — (nan at 170) | 0.662 / 0.526 / 0.596 | 5P |
| 19 | samp gncap pi1 gnd jvp | **nan** (held-out nan at step 62) | 1.40e11 | — (nan at 62) | 0.578 / 0.625 / 0.623 | 6P |
| 20 | variant lr0 0.01 (MSE) | 11.7736 | 4.78e11 | 11.7544 (600) | 0.1 / 0.1 / 0.1 | 2P |

(Settings abbreviate the json `arm` dict: basis, prec, gain, trans, eta, plus the extra key; "samp/true" = basis, "gn/emp/gncap" = prec, "gnd" = trans=gnd. The k=4 default line order is the unlabelled line arms'.)
- **The NaN arms rise before they fail:** arm 14's held-out ÷ floor is 1.648 at its minimum (step 230), 9.049 at 270 and 176.74 at 280, then NaN at 284; arm 19 is 4.87 at step 10, 2.94e6 at 30, 4.01e6 at 40–60, NaN at 62; arm 16 is 1.807 at 150, 1.913 at 160, NaN at 170. **Divergence class: undetermined** for all three (RUNS.md L34, L35, L39 and the Divergences section L419ff: no per-step scale or ρ̂ logged; most likely (i), uncapped scale; (ii-b) not excluded; not (ii-c)). Conditional on the self-memory numerator (ON_HOLD L33).
- **Within the grid (one seed, confounded by pi1 and the transport bug):** trans=none ends at 2.4066 against 1.3961 with trans=gnd; prec=emp ends at 1.7389 / 1.7628 against 1.4024 / 1.3961 with prec=gn; line order k=8 ends at 1.4864 against 1.3961 (k=4) and 1.3997 (k=2); const and pool gains both end at 1.3600, pi1 at 1.3961; the λ-average arm 10 is the lowest end (1.3451).
- **Per flop:** every finite design arm costs 2.18–5.75× the variant's flops and sits at 1.5682–2.3402 at the variant's budget, against the variant's 1.3644 there.
- Arm 0 equals soapT's CE 0.02 variant cell and arm 20 the MSE 0.01 cell exactly (DF53).
- Arms 17, 18, 23, 24 did not finish (cancelled; RUNS.md L37–L41), and the MSE design arms of the grid did not run: not recordable outcomes (listed in the report).

**Sources:** `$SCRATCH/hn_logs/bso_slurm/arm{0..16,19,20}.json` and `.log` (md5s: arm0 d081b4f5…/ca55985…, arm1 5f97b71e…/47dac9ca…, arm2 f776451b…/97347ed3…, arm3 3cacc415…/e396b0cb…, arm4 ffc94507…/5fe501f2…, arm5 b834f3db…/5945a825…, arm6 8cf343d5…/dd721ea3…, arm7 b7cf344d…/729c67a7…, arm8 c333fec3…/13e64749…, arm9 8e145222…/112fa41e…, arm10 39d05d41…/aad2417e…, arm11 7d3e2282…/10f6f9da…, arm12 1dbcd251…/7b5250f1…, arm13 985da6b6…/eb973d68…, arm14 490fdc86…/f8c3b9e8…, arm15 df48a1ed…/10abd43d…, arm16 c86b330f…/4f3f329a…, arm19 750d4ef0…/8a19ab23…, arm20 b64ef1b5…/47622f48…; json first, log second); each log's SETTINGS line gives loss, seed 5, T 32, V 256, D 48, blocks 2, B 32, K 600, 82144 weights, floor; `launcher.host` login40. Per-flop reading cross-checked against `bench/analyze.py` (ffc1a020…) as cited in ON_HOLD L18. Ledger: RUNS.md L12–L26, L34–L36, L39; Divergences section L419ff.

**Scored:** none (no prediction; pre-gate).

**Status: open.** The grid as a whole: OH1, whose settle condition ("a corrected version, built on published SOAP, judged first by charter stage 3 … then accuracy per flop at 3 seeds, both losses", ON_HOLD L31) is being worked by OH1 v2–v4 (OH1 active). COVERED: OH1. The NaN arms: classified undetermined and conditional on the self-memory numerator (ON_HOLD L33), whose effect D3/D6 measured (DF6, DF9, DF10 in knowledge/designs/FACTS.md). The line-order result (k=8 above k=4 and k=2) joins R23, the order-of-scale request.
