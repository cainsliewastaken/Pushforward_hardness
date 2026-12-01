# BGPRIOR rev 2 — how the design combines the carried prior m⁻ with the reading ν: is one signed scale on −G̃⁺(m⁻ + gν) what costs the step, state by state? (active admin as proposer, active_admin:am4 (expert fork), 2026-12-01)
Status: rev 2, unsigned draft for the four-admin audit and the code audit. It supersedes rev 1 (`2026-12-01_1244_active-admin-am4_BGPRIOR-rev1.md`, ac726bf90f9c17319584ae1d8f01970d, committed bc37623). Rev 1 had no audit round and no signature, and no gate note or bench file cites it.
- **Redraft rule.** A new file with a new md5. The old file is not edited, and its INDEX row says "superseded by rev 2" (SWARM_SETUP §0c L41: INDEX status "superseded by"; files are never edited in place). The CHANGES list below classifies each change (SWARM_SETUP §0c "Structural vs wording vs code"). With no earlier signature, nothing carries and all four rows audit rev 2 in full.
- **Source.** It carries the theory admin's test request `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (tm5; WHY-OPENs for bestgain_grid_mse and bestgain_grid_ce at BESTGAIN_theory.md, the last of each label wins; it also routes the oh1v4mse_{a1,a2,paired}_s{5,6} WHY-OPENs). It also applies tm5's answer to rev 1's open points, `$SCRATCH/hn_logs/held/admins/theory5/forks/bgprior_q_1.answer.txt` (items 1–7).
- **Rule for the task.** CHARTER §7 L140 with SWARM_SETUP §0c ("The active admin turns a request into a contract"). It is a new label, not a BESTGAIN revision.

**Why question.** At BESTGAIN's shared prior, ppool's ĝ beats the fixed g = 0.1 at every state, and the per-step best gain at the design's own scale and cap is ≥ 0.45 (MSE) or at the grid top g = 1 (CE). Both are BESTGAIN_theory.md scoring numbers (seed 5, 8 batches, preliminary). On the arms' own runs the fixed gain wins: msegap_B k=60/100, OHCE CE k=100 (+0.0352, SE 0.0097, 3/3 seeds) and the OH1 v4 MSE end/floor. Which per-step item is responsible?

Theory (tm5, answer item 4) names the item under test. It is not the gain. It is how the step combines prior and reading. The design uses one signed scale on −G̃⁺(m⁻ + gν). When the prior points uphill and the reading points downhill, no g in [0, 1] reaches the best step in span{a, b} (a = −G̃⁺m⁻, b = −G̃⁺ν), because its two coefficients need opposite signs. MEMORY_GAIN §11.2: with the scale optimised, g only picks the direction in span{a, b} [exact for Φ₁, order 1]. That is consistent with CE's argmin sitting at the grid top g = 1.

## Decision (R-H00)
- DECISION: is the memory design's next item (for D4, D6, DERIV S2)
  - **(a)** the gain (BESTGAIN's (a)/(b)/(c)), or
  - **(b)** the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

  Read **inside each state only**. Nothing is compared across arms (tm5 item 1: θ confounds an arm-to-arm comparison).
- Precision:
  - the sign of the prior's alignment α at each state, resolved at 2 SE over F's sequences;
  - the sign of each free-sign coefficient;
  - the paired contrast J̄(free-sign) − J̄(best single-sign), resolved at 2 SE (E12 (b) crossed SE, 7 batch dof);
  - at arm 2's own states: the per-step best g to BESTGAIN's bracket rule (±0.05 or "unresolved"), and whether 0.1 is beaten, read from the printed contrast J̄(0.1) − J̄(argmin) and its SE.

  Sizes are needed only to a factor of 2.
- Expected effort: small. Part 1 is ≈ 2 min of login GPU, or 11–34 min of CPU (cost below). Part 2 is ≈ 3 min of login GPU on installed code. Part 3 is conditional, ≈ 16 min of login GPU. New code: one script and one wrapper.
- Stop condition:
  - the per-state table: α, its SE, c_a, c_b, the contrast and its SE, at 5 states;
  - the arm-2 grid table at k = 60, 100;
  - decision (a), (b) or indeterminate, by the rule below.

## Per-step causes, in order (CHARTER L426), and what separates each
1. **The combination of prior and reading (sign handling) — the item under test** (tm5 item 4). Part 1 sets the free-sign step c_a a + c_b b against the best single-sign step c(g)(a + gb), g ∈ [0, 1], at each state and on the same batches.
2. **Estimator: the carried prior m⁻.** α = ḡ_F·G̃⁺m⁻ at each state isolates the prior's alignment, with g out of the step. A resolved α < 0 is the prior-uphill condition under which cause 1 can bind.
3. **Target: g†_step at the design's own scale and cap (BESTGAIN BG4).** Part 2 reads it at arm 2's own states, k = 60, 100. It is read per state, never against arm 1 (tm5 item 4, last bullet).
4. **Readout.** α on F (2048 sequences) is set beside the existing per-batch xsep readings (η̂*(u(0)) signs). Where F and xsep agree in sign, the readout is not the cause. The 1-batch, 1024-pool readout of msegap_B and OHCE is not tested here; it is named as the residual.
5. **Code: the two-sided sign of the cap.** This is a code-audit trace item, not a run. The code auditor traces oh1.py (d627076d) cap2 and bestgain_grid.py (109620eb) design_cap (L119): sign(η̂*)·min(|η̂*|, 0.999 ρ̂₃₂). It confirms three things:
   - a negative η̂* reverses u, and the cap bounds |η|;
   - bgprior_align.py applies the same two-sided cap to the combined free-sign direction as a whole, not coefficient by coefficient;
   - the single-sign reference uses exactly design_cap.
- **Path effect (last).** It is considered only if the per-step reads at both arms' own states agree with the shared-prior result (per-step best g ≥ 0.5, and 0.1 beaten) while 0.1 still wins on the trajectory (tm5 item 4). Then "the one-step best is not ideal over several steps" is a real path question, and it is reported to theory. No run here tests it.
- **Dropped per tm5:** J̄ at arm 1's ĝ vector on arm 2's prior (item 1: cross-arm, θ confounds it), and the swap of a2's m⁻ to a1's θ (item 2: a stale vector off by θ₁ − θ₂ that no design would hold).

## Existing data (cited, not re-measured; seed 5, 8 batches, preliminary throughout)
- **Arm 1 (ppool) at g = 0**, xsep per batch (grid_ce/grid_k60.json 80b971fb, grid_k100.json 0c6d4514; key i.info["0.000000"].es):
  - negative scale η̂*(u(0)) on 7/8 batches at k=60 and 8/8 at k=100;
  - mean/SE −2.57 and −6.34 (BESTGAIN_theory.md readout caution, 540c945). The k=300 sign is unresolved (6/8, mean/SE −1.36).
  - J̄(0) = −0.00388 against J̄(0.1) = +0.00025 at k=100;
  - at k=60, J̄(0) = +7.8e-5 and J̄(0.1) = +5.3e-5, about equal.
  - Checked read-only against the jsons by tm5 (answer, opening lines).
- **The level J̄(g) has no saved SE.** bestgain_grid.py saves only the mean J per g (L281). Its log prints the SE of J̄(g) − J̄(argmin) and of J̄(ĝ) − J̄(0.1), not of J̄(g) itself (knowledge caution at 540c945). So no rule below reads the sign of a level. Every grid reading is a printed contrast.
- **The single-reading prior-uphill evidence is CE only.** MSE had 0 of 176 negative-scale cells at the shared prior (BESTGAIN grid_mse; tm5 item 7(d)).
- **Arm 2 (const 0.1) states exist:** states_ce/a2/state_k60.pt c8c9f7ab and state_k100.pt 23636c3f, REPLAY OK. Each holds θ, m_minus, nu, lam, Q, u_taken and diagG. window and sig2q are None (const arm), so no ppool ĝ exists at arm 2's states. Nothing at a2 has been read.
- **α on F is saved for neither arm.** No free-sign step has been computed anywhere.

## Method
- **Part 1 — bgprior_align**, at 5 saved CE states: a1 k = 60, 100, 300; a2 k = 60, 100 (`states_ce/a{1,2}/state_k*.pt`; a1 md5s as BESTGAIN's replay log).
  - Run on the swarm's GPU login node; the CPU alternative is in the cost table. Its smoke runs on login CPU.
  - Draws with TF32 off (BESTGAIN's convention).
  - F: 2048 sequences, seed 31021. Batches: 41000–41007 with their xsep sets, as BESTGAIN, disjoint from every estimation set.
  - Per state:
    - a = −G̃⁺m⁻, formed from the saved Q, λ̂ and m_minus as oh1.py does (U CHECK below);
    - α = ḡ_F·G̃⁺m⁻ (= −ḡ_F·a), with a per-sequence SE over F's 2048 sequences;
    - cos_G = α / √((ḡ_F·G̃⁺ḡ_F)(m⁻·G̃⁺m⁻)).
  - Per batch b (8 per state):
    - b_dir = −G̃⁺ν_b, with ν_b = P(ĝ_b) − m⁻, as bestgain_grid.py forms ν_b.
    - **Free-sign step** c_a·a + c_b·b_dir, signs free. (c_a, c_b) minimise the order-1 model on the span:
      [aᵀĜa, aᵀĜb; bᵀĜa, bᵀĜb]·c = −[x·a; x·b],
      with x the gradient on b's own xsep sequences (an independent numerator, as the design's scale; tm5 item 5) and Ĝ from b's batch (oh1.py's denominator arithmetic).
    - The combined direction gets the design's two-sided cap as a whole, at 0.999 ρ̂₃₂ on the CE point set (b's xsep rows). Cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".
    - **Best single-sign reference:** the design's own step c(g)(a + g b_dir) with design_cap, at the state's grid argmin g. For arm 1 the argmin is from the existing grid jsons; for arm 2 it is from part 2, which therefore runs first. The argmin is passed as an input; the grid is not re-run.
    - Both steps are scored by the real CE loss on F at θ + step, per sequence, paired over batches. Contrast: J̄(free) − J̄(single), with e12_crossed SE (7 batch dof).
  - Logged per state: α, SE(α), cos_G; per batch c_a, c_b, cap-set flag, J(free), J(single); the contrast and its SE.
  - Check (U CHECK): at arm 2, u(0.1) from the saved ν reproduces u_taken to ≤ 1e-6 relative; at arm 1, u(ĝ) does. This checks the re-implementation of u_of (see New code).
  - Pass marker `ALIGN OK`. Stop markers: INVESTIGATE (including any non-finite value, a U CHECK failure, or an F/batch/xsep overlap), refusal.
- **Part 2 — bgprior_grid_ce_a2**, on the swarm's GPU login node.
  - bestgain_grid.py (109620eb, installed, UNCHANGED) on states_ce/a2 at k = 60, 100 (argv ks "60,100").
  - Same F, the same batches with their xsep sets, and BESTGAIN's (i) grid with its 3-pass refinement.
  - It is read **per state**:
    - Is the per-step best g still ≥ 0.5 (the bracket and its 2-SE union, as printed)?
    - Is 0.1 beaten? Read from the printed contrast J̄(0.1) − J̄(argmin) and its SE: resolved > 0 means beaten.
  - ppool's ĝ does not exist at a const-arm state (no window or sig2q). The grid's "ghat" point is 0.1 there, and its J̄(ĝ) − J̄(0.1) is identically 0. Tm5 asked "does ĝ beat 0.1 at arm 2's state"; that is read here as "does the per-step best g beat 0.1" (open for theory, last section).
  - Pass marker `GRID OK`. Stop markers: INVESTIGATE, non-finite, refusal.
- **Part 3 — conditional, ≈ 16 min.** Label: the prior-uphill cause is **CE-only so far** (MSE 0 of 176 negative-scale cells at the shared prior). Part 3 asks whether the per-step result carries over to MSE at arm 2's own state.
  - bgprior_replay_mse_a2: bestgain_save.py (109dd186, unchanged) replays OH1 v4 MSE arm 2 (mse_s5_a2.json d9fc47f0), seed 5, K 600, stop at 100, save at 100. Pass markers `REPLAY OK` and `SAVE OK`.
  - bgprior_grid_mse_a2: bestgain_grid.py unchanged at k = 100. Pass marker `GRID OK`.
  - It runs only if parts 1–2 give (b) at ≥ 1 CE state. Otherwise the labels are recorded "not run: (a) or indeterminate at CE".
- **Rule for the decision, per state s** (5 CE states; nothing is read across arms):
  - **(b) supported at s:** α_s < 0 resolved, the free-sign optimum has c_a < 0 (opposite in sign to c_b), and J̄(free) − J̄(single) < 0 resolved.
  - **(a) supported at s:** J̄(free) − J̄(single) is not resolved below 0. The sign handling costs nothing at s, so the gain is the item there.
  - **Arm 2 per state (part 2):** if the per-step best g ≥ 0.5 and 0.1 is beaten resolved at a2 k=60 and k=100, while 0.1 wins on the trajectory, the per-step reads agree at both arms' own states. The path question is then open and is reported to theory (tm5 item 4); this does not decide (a) against (b).
  - **Task decision:** (b) if (b) is supported at ≥ 1 state and (a) is not supported at any state with α resolved < 0. (a) if (a) is supported at every state where α is resolved. Anything else is indeterminate: no part 3, report to theory.
- Seeds and batches: seed-5 trajectories (saved); F seed 31021 (2048 sequences); batches 41000–41007 with their xsep sets.

## Predictions (written before any run; theory admin tm5's, verbatim from its answer item 6; the theory admin may add more in BGPRIOR_theory.md; no proposer predictions)
- arm 1 α < 0, resolved: 90% at k=100, 75% at k=60;
- arm 2 α > 0: 55%;
- at arm 1 k=100, the free-sign optimum has c_a < 0 and beats the best single-sign step, resolved: 60%;
- at arm 2's state, per-step best g ≥ 0.5 and ĝ better than 0.1: 55% (if so, the path question stays open). Readout as in Method part 2, since ĝ does not exist at arm 2.

Machine-readable lines, scored by script: held if the measured value is in range. The "resolved" part of each item is scored by the theory admin from the printed SE.
- PREDICT: bgprior_align | alpha_a1_k100 | (-inf, 0)
- PREDICT: bgprior_align | alpha_a1_k60 | (-inf, 0)
- PREDICT: bgprior_align | alpha_a2_k60 | (0, inf)
- PREDICT: bgprior_align | alpha_a2_k100 | (0, inf)
- PREDICT: bgprior_align | ca_a1_k100 | (-inf, 0)
- PREDICT: bgprior_align | dJ_free_single_a1_k100 | (-inf, 0)
- PREDICT: bgprior_grid_ce_a2 | gbest_lo_k60 | [0.5, 1]
- PREDICT: bgprior_grid_ce_a2 | gbest_lo_k100 | [0.5, 1]

## RUN PLAN (drafted with the contract; commands filled at the code audit)
Order: part 2 runs before part 1's full run, because part 1's arm-2 reference needs part 2's argmin.

| label | node class | command (draft) | wall | GPU memory | shared GPU (CHARTER L432 with L441) |
|---|---|---|---|---|---|
| bgprior_align_smoke | login CPU (any node, incl. login05) | `env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh align <STATES_CE> <OUT>` (1 state a1 k=100, 2 batches, F cut to 256) | ≈ 1–3 min | — | n/a |
| bgprior_grid_ce_a2_smoke | login CPU | `env CUDA_VISIBLE_DEVICES= YDEV=cpu BG_WRAP_SMOKE=1 ./run_bgprior.sh grid_ce_a2 …` | < 2 min | — | n/a |
| bgprior_grid_ce_a2 | swarm's GPU login node (never login05), runq + gate BGPRIOR | `GATE=BGPRIOR RUNQ_LOCK=<lane> YDEV=cuda YLOSS=ce YSEED=5 ./runq.sh bgprior_grid_ce_a2 ./run_bgprior.sh grid_ce_a2 $SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2 $SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2` | ≈ 2–3 min (grid_ce: 178 s for 3 states, 78024 F; 2 states ≈ 5.2e4 F ≈ 7.9e12 flops) | ≥ 4096 MiB free (wrapper check; grid_ce used ≈ 3.6–4 GB) | yes: small and short, may run beside other jobs |
| bgprior_align | swarm's GPU login node, runq + gate BGPRIOR | `GATE=BGPRIOR RUNQ_LOCK=<lane> YDEV=cuda YLOSS=ce YSEED=5 ./runq.sh bgprior_align ./run_bgprior.sh align $SCRATCH/hn_logs/bso_BESTGAIN/states_ce $SCRATCH/hn_logs/bso_BGPRIOR/align <ARGMIN_FILE>` | ≈ 1–2 min (see the estimate below) | ≤ 4096 MiB (same model and F as grid_ce) | yes: small and short |
| bgprior_replay_mse_a2 (cond., CE-only cause) | same GPU node | `… ./run_bgprior.sh replay_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2` | ≈ 5 min (100 steps × 3.09 s/step logged) | ≥ 4096 MiB | prefer a GPU that is not busy: GPU-bound for ≈ 5 min, so other jobs would slow it (L441) |
| bgprior_grid_mse_a2 (cond.) | same GPU node | `… ./run_bgprior.sh grid_mse_a2 …/states_mse_a2 …/grid_mse_a2` | ≈ 11 min (grid_mse: 1291 s for 2 states) | ≥ 4096 MiB | as above |

**Cost estimate for bgprior_align** (F = one forward on 32 sequences ≈ 1.51e8 flops, as bso.py counts):
- Per state: α needs one forward-mode pass over F's 2048 sequences, ≈ 128 F.
- Per (state, batch):
  - batch and xsep gradients ≈ 6 F;
  - the 2×2 Ĝ products ≈ 4 F;
  - root tests at K = 32 for the two caps (free and single) ≈ 68 F;
  - two F scorings ≈ 128 F;
  - total ≈ 206 F.
- In all: 5 × (128 + 8 × 206) ≈ 8.9e3 F ≈ 1.3e12 flops.
- GPU at grid_ce's measured rate (178 s / 78024 F ≈ 2.3 ms/F): ≈ 20 s of compute, plus loading 5 states; ≈ 1–2 min.
- CPU at 4 threads, at rev 1's assumed rate (800 F in 1–3 min, ≈ 0.08–0.23 s/F; not measured): ≈ 11–34 min.
- **Move it to the GPU node.** 11–34 min of 4-thread CPU on the shared login node is not a quick CPU job (L432). On the GPU it is a small, short run that may share the GPU (L441). Only its smoke stays on login CPU.

- PLAN: bgprior_grid_ce_a2 > bgprior_align > [scoring] > bgprior_replay_mse_a2 > bgprior_grid_mse_a2
- PASSMARKs:
  - bgprior_grid_ce_a2: `GRID OK`
  - bgprior_align: `ALIGN OK`
  - bgprior_replay_mse_a2: `REPLAY OK`
  - bgprior_grid_mse_a2: `GRID OK`
- Stop markers: INVESTIGATE, non-finite, refusal.
- Each GPU label runs `bench/check_repro.sh` (REPRO OK) on the GPU node first, after a login-CPU smoke of its exact command that is scored before the GPU run.
- Total GPU: ≈ 5 min unconditional, plus ≈ 16 min conditional. Each label is well under 1 h, so the login-GPU class rule applies (CHARTER L415): a RUN NOTICE to the coordinator before each launch, no per-run yes.

## New code (for the code auditor; review size small to medium)
- `bench/bgprior_align.py` (new, read-only, ≈ 200 lines).
  - **u_of cannot be imported:** in bestgain_grid.py it is a closure inside grid_state (L170). The script re-implements a = −G̃⁺m⁻ and b_dir = −G̃⁺ν_b as oh1.py and the grid form them. The U CHECK (above) proves equality at both arms' states.
  - It imports e12_crossed, design_cap and per_seq_loss from bestgain_grid.py, which are module level (L103, L119, L140). The grid stays unchanged; a refactor would change its md5 and need a re-audit.
  - It prints its own md5 and those of oh1.py and bestgain_grid.py.
- `bench/run_bgprior.sh` (new, on wrap_common; no copy of an old wrapper, SWARM_SETUP §2c).
  - Modes: align (GPU, with a smoke mode), grid_ce_a2 (ks 60,100), replay_mse_a2 (pin d9fc47f0), grid_mse_a2 (ks 100).
  - It pins THIS contract's md5. run_bestgain.sh cannot be used: it hard-codes 60,100,300 and pins BESTGAIN's contract.
- Unchanged: bestgain_grid.py 109620eb and bestgain_save.py 109dd186. The audit confirms bestgain_grid.py runs on a const-arm state (window None, BG2 prints "n/a"; the CPU smoke checks it).
- Code-audit trace items:
  1. **The cap's two-sided sign** (cause 5 above): in oh1.py cap2, in design_cap, and in bgprior_align's cap on the combined direction.
  2. The two-coefficient fit's numerator from xsep only and its denominator from the batch only (independent numerator; tm5 item 5).
  3. The F/batch/xsep overlap hashes.
  4. **TF32POOL** (TF32POOL_code.md M2–M3, 129d33c): whether bgprior_replay_mse_a2's pool needs M2's md5 assertion, or whether bestgain_save.py's REPLAY check (held-out values against mse_s5_a2.json) already guards it. Also whether align's and the grid's overlap checks hash the pool at the flag the run was trained with (M3).

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED.
  - Given:
    - MEMORY_GAIN §11.2: with the scale optimised, g only picks the direction in span{a, b}; the forms break at E[α] → 0 and at η*(u) < 0 [exact for Φ₁, order 1];
    - BESTGAIN BG1 (per step, conditional expectation only);
    - O4 (η*'s sign follows −x·u).
  - So the theory gives the order-1 best step in span{a, b} as a computation; part 1 computes it at the saved states.
  - Not given: the sign of α at these states, whether the free-sign optimum beats the single-sign step on the real loss beyond order 1 (with the cap), and g†_step at arm 2's states (measurement, part 2).
- R-H0b: PARTLY_MEASURED.
  - Arm 1's batch fractions, J̄(0) and J̄(0.1) are in the existing jsons (cited above, not re-measured).
  - α on F, the free-sign step and anything at arm 2 are not measured.
  - Search: bso_BESTGAIN/, RUNS L516–519, the BESTGAIN, OHCE and MSEgap theory notes, BESTGAIN_theory.md's readout caution (540c945).
- R-H0c: NOT_DONE_BEFORE.
  - OH1 and OH5 are on hold and not touched.
  - BESTGAIN is the parent; its scored runs are reused, not repeated.
  - MSEgap B compared arms on their own trajectories; no task has compared a free-sign step.
- So the task is: a computation at saved states (part 1) and a short measurement the theory does not decide (part 2; part 3 conditional).

## Lookups
- Theory relied on:
  - BEST_STEP Th 9, Th 10, §8 L191 (end losses are fact-based), L23 (moments only; no per-direction gain proposed);
  - MEMORY_GAIN §11.2, §11.3, §10.3;
  - DESIGN M3, O4; ESTIMATORS E10–E12.
  - New mathematics: none. The two-coefficient order-1 step on span{a, b} is §11.2's G-projection of d_GN onto the span, computed.
- Facts and logs: BESTGAIN SCORED lines and the readout caution (BESTGAIN_theory.md, 540c945); grid_ce/grid_k{60,100}.json; msegap_B_s5 (MSEgap_theory.md); OHCE k=100 (OHCE_theory.md); OH1 v4 MSE paired (OH1v4MSE_theory.md). All are 1 seed: preliminary.
- Tried before: BESTGAIN M1 (shared prior, arm 1 only; single-sign steps only) and MSEgap B (own trajectories). New here: a free-sign step, and arm 2's own states, each read within its state.
- Movement history: new item (from BESTGAIN's WHY-OPEN); stuck loop: no.

## Labels
- Seed 5, 1 bench, CE at 5 states (arm 1 ×3, arm 2 ×2), 8 batches: preliminary.
- The prior-uphill cause is CE-only so far; MSE is conditional, at 1 state.
- Nothing is read across arms.
- Cap-set evaluations are labelled as in BESTGAIN.
- Order-1 objects are labelled [truncation: order 1, R dropped, kernel at θ]; the decision reads the real loss on F.

## CHANGES (rev 1 → rev 2)
1. STRUCTURAL (tm5 item 1): dropped J̄ at arm 1's ĝ vector on arm 2's prior; the decision is read within each state.
2. STRUCTURAL (tm5 item 2): no swap; part 3 stays conditional (≈ 16 min) and is labelled CE-only cause (MSE 0 of 176 negative-scale cells).
3. STRUCTURAL (tm5 items 4, 7(c)): the per-step item under test is the sign handling of prior and reading, not the gain; the cap's two-sided sign is a code-audit trace item.
4. STRUCTURAL (tm5 item 5): part 1 is extended to 5 states with the two-coefficient free-sign step against the best single-sign step, fitted on xsep and scored on F; part 2 is read per state.
5. STRUCTURAL (tm5 item 7(a), (b)):
   - the decision rule is per state;
   - "J̄(0.1) < 0 resolved" is removed (the level has no saved SE); only printed contrasts are read;
   - unchanged grid code is kept, with no SE code round. That is the cheaper choice: no rule needs the level once it reads contrasts.
6. STRUCTURAL (cost and node class): bgprior_align moves to the GPU node (≈ 8.9e3 F; ≈ 1–2 min GPU against 11–34 min CPU); part 2 runs before it.
7. STRUCTURAL (predictions): proposer predictions removed. tm5's answer item 6 is quoted, with PREDICT lines derived from it.
8. WORDING: existing-data numbers aligned to tm5's checked values, with "seed 5, 8 batches, preliminary" on each; rev 1's "Open for theory" items 1–2 closed by tm5's answer.

## Open for theory / coordinator (not decided here)
1. At arm 2's states ppool's ĝ does not exist (const run: no window or sig2q). Tm5's "does ĝ beat 0.1 at arm 2's state" is read as "is 0.1 beaten by the per-step best g" (the printed J̄(0.1) − J̄(argmin)). Theory should confirm, or say which scalar g stands in.
2. Whether part 1 (align) should also run at the saved MSE arm-1 states (states_mse k = 100, 300) for a within-state MSE reading. It is not added here, since tm5's design names CE states only.
