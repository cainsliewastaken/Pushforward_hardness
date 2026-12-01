# BGPRIOR rev 1 — is the carried prior m⁻, not the gain target, what flips the sign between BESTGAIN's shared-prior grids and the arms' own runs? (active admin as proposer, active_admin:am4 (expert fork), 2026-12-01)
Status: rev 1, unsigned draft for the four-admin audit and the code audit. It carries the theory admin's test request `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (tm5; WHY-OPEN for bestgain_grid_mse and bestgain_grid_ce at BESTGAIN_theory.md L395–396; it also routes the oh1v4mse_{a1,a2,paired}_s{5,6} WHY-OPENs, OH1v4MSE_theory.md). It is a new task label rather than a BESTGAIN revision. Rule: CHARTER §7 L140 ("A miss means the theory is lacking: it writes an `active/` task to find out why") with SWARM_SETUP §0c L48 ("The active admin turns a request into a contract"). The question differs from BESTGAIN's (prior vs gain target), which is a STRUCTURAL change in any case (CHARTER L410). Precedents: P7i2 for P7's miss, MSEgap for OH1v4_MSE's miss.

**Why question.** At BESTGAIN's shared prior (seed 5, 8 batches), ppool's ĝ beats the fixed g = 0.1 at every state, and the per-step best gain is ≥ 0.45 (MSE) or at the grid top g = 1 (CE) (SCORED L387–388). On the arms' own runs the sign reverses: msegap_B k=60/100 favours fixed (−1.06/−1.80), OHCE CE k=100 favours fixed (+0.0352, SE 0.0097, 3/3 seeds), and so do OH1 v4 MSE end/floor (+7.36/+6.69). Which per-step quantity differs between the two readings?

## Decision (R-H00)
- DECISION: whether the memory design's next item (D4, D6, DERIV S2) is (a) the gain (BESTGAIN's (a)/(b)/(c)) or (b) the prior m⁻ (its transport/memory form). The request's L12 states the same decision.
- Precision: the SIGN of the prior's alignment α per state and arm, resolved at 2 SE over F's sequences. For a2's grid, the argmin of J̄(g) to BESTGAIN's bracket rule (±0.05 or "unresolved"), and the sign of J̄(0.1) at 2 SE. Sizes are needed only to a factor of 2.
- Expected effort: small. Part 1 is CPU, seconds to minutes. Part 2 is ≈ 3 min of login GPU on installed code. Part 3 (conditional) is ≈ 16 min of login GPU. New code: one read-only script and one wrapper.
- Stop condition: the α table (2 states × 2 arms, CE), the a2 grid table (k=60, 100), and decision (a) or (b) per the rule below. Part 3 runs only if parts 1–2 support (b).

## Per-step causes, in order (CHARTER L426), and the test that separates each
1. **Estimator (leading): the carried prior m⁻.** Part 1 reads α = ḡ_F·G̃⁺m⁻ (u(0) = −G̃⁺m⁻), which isolates m⁻ with g out of the step. Part 2 runs the same gain grid at the arm whose prior was built by g = 0.1.
2. **Target: g†_step at the design's own scale and cap (BESTGAIN BG4).** Part 2 reads g†_step at a2's state. If a2's argmin is also at the top (≥ 0.95), the prior does not set the target, and the cause stays with the target or the code.
3. **Readout.** Part 1 reads α on F (2048 sequences, seed 31021) next to the existing per-batch xsep readings (η̂*(u(0)) signs). If F and xsep agree in sign, the readout is not the cause. msegap_B/OHCE scored 1 batch on a 1024 pool; that difference is not tested here and is named as the residual.
4. **Code.** The code auditor traces how oh1.py (d627076d) and bestgain_grid.py (109620eb) handle η̂* < 0. The existing a1 grid at g = 0 has a negative η̂* on 7/8 (k=60) and 8/8 (k=100) batches, and J̄(0) at k=100 = −0.00388 < J̄(0.1) = +0.00025, so the negative scale reverses u and the step goes downhill. The trace states the sign convention and whether the cap bounds |η|. This is a code-audit item before part 2, not a run.
- **Path effect (last).** Part 2 compares a2's state with a1's. θ differs as well as m⁻, so a2-vs-a1 differences are read as "prior or path", never "prior" alone. The clean per-step separation is a swap: a2's m⁻ at a1's θ. That needs new code and is NOT in this revision (open for theory, below).

## Existing data (searched: bso_BESTGAIN/, BESTGAIN_theory.md, RUNS rows L516–519; cited, not re-measured)
- a1 (ppool) at g = 0, xsep per batch (grid_ce/grid_k60.json 80b971fb, grid_k100.json 0c6d4514; key i.info["0.000000"].es):
  - η̂*(u(0)) < 0 on 7/8 batches at k=60 and 8/8 at k=100 (6/8 at k=300);
  - J̄(0) = +7.8e-5 (k=60) and −0.00388 (k=100);
  - J̄(0.1) = +5.3e-5 and +2.46e-4;
  - a1's ĝ (per-tensor mean) is 0.317 (k=60) and 0.259 (k=100).
  So for a1, part 1's batch fraction is ANSWERED from saved output; no run.
- a2 (const 0.1) states exist: states_ce/a2/state_k60.pt c8c9f7ab and state_k100.pt 23636c3f, REPLAY OK (SCORED L386). Each holds θ, m_minus, nu, lam, Q, u_taken and diagG; window and sig2q are None (const arm). Nothing at a2 has been read: α, the batch fraction and the grid are NOT measured.
- α on F is not saved for either arm (the json holds den0, es, r32 and J, not ḡ_F·u). Part 1 computes it.

## Method
- **Part 1 — bgprior_align (CPU only, login node, read-only, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, 4 threads).**
  - Inputs: states_ce/a{1,2}/state_k{60,100}.pt (a1 md5s 68035a05, d6130093).
  - Per (arm, k):
    - ḡ_F, the gradient of the CE loss on F (2048 sequences, seed 31021, TF32 off as in BESTGAIN);
    - u(0) = −G̃⁺m⁻, formed by bestgain_grid.py's own u_of (imported, not copied) from the saved Q, λ and m_minus;
    - α = ḡ_F·G̃⁺m⁻ (= −ḡ_F·u(0)), with a per-sequence paired SE;
    - cos_G = α / √((ḡ_F·G̃⁺ḡ_F)(m⁻·G̃⁺m⁻)).
  - The per-batch fraction with η̂*(u(0)) < 0 is read from the existing a1 json and from part 2's a2 json (no new code for it).
  - Pass marker `ALIGN OK`; stop markers INVESTIGATE, non-finite.
  - Check: u(0.1) from saved nu reproduces u_taken at a2 (bestgain_grid.py's U CHECK form) to ≤ 1e-6 relative.
- **Part 2 — bgprior_grid_ce_a2 (login GPU).** bestgain_grid.py (109620eb, installed, UNCHANGED) on states_ce/a2 at k = 60, 100 (argv ks "60,100"; run_bestgain.sh hard-codes 60,100,300 and pins BESTGAIN's contract, so it cannot be used). Same F, batches 41000–41007 and their xsep sets, and BESTGAIN's (i) grid with its 3-pass refinement. At a2 the "ghat" readout is a2's own gain (0.1 on every tensor), so it duplicates g = 0.1. J̄ at a1's ĝ vector on a2's m⁻ (request item 2) is NOT computed: unchanged code cannot take an external gain vector (BG_* overrides are refused under GATE, bestgain_grid.py L463). Pass marker `GRID OK`; stop markers INVESTIGATE, non-finite.
- **Part 3 — conditional, only if parts 1–2 support (b).**
  - bgprior_replay_mse_a2: bestgain_save.py (109dd186, unchanged) replays OH1 v4 MSE arm 2 (mse_s5_a2.json d9fc47f0), seed 5, K 600, stop at 100, save at 100. Pass marker `REPLAY OK` plus `SAVE OK`.
  - bgprior_grid_mse_a2: bestgain_grid.py unchanged at k = 100. Pass marker `GRID OK`.
  - A new PLAN step after part 2's scoring. If parts 1–2 do not support (b), it is not run and the label is recorded "not run: (a)".
- **Rule for the decision:**
  - (b) is supported if a1's α < 0 and a2's α > 0 at both k (resolved, 2 SE), AND at a2 J̄(0.1) < 0 (resolved) with argmin ≤ 0.47 at ≥ 1 of the 2 states.
  - (a) stands if a2's α also < 0, or a2's argmin is ≥ 0.95 at both states.
  - Anything else is "indeterminate": no part 3; report to theory.
- Seeds and batches: seed 5 trajectories (saved); F seed 31021 (2048 sequences); batches 41000–41007 with their xsep sets (as BESTGAIN; disjoint from every estimation set).

## Predictions (written before any run; theory's from the request, proposer's marked; theory admin adds its own in BGPRIOR_theory.md)
- Part 1, theory (request L9, fact-based, 60%): α ≤ 0 or near 0 for a1 at k=60/100, and α > 0 for a2.
- Part 1, proposer: a1 α < 0 resolved at both k, 80% (fact-based: xsep η̂* < 0 on 7/8 and 8/8 batches); a1 cos_G in [−0.3, 0], 50%; a2 α > 0 resolved at both k, 55%; a2 batch fraction with η̂*(u(0)) < 0 ≤ 2/8 at both k, 50%.
- Part 2, theory (request L10): cause supported if min_g J̄ at a2 < a1's (a1: −0.0173 at k=60, −0.0165 at k=100) and argmin ≤ 0.47.
- Part 2, proposer: a2 J̄(0.1) < 0 resolved at both k, 65%; argmin ≤ 0.47 at ≥ 1 state, 45%; argmin ≥ 0.95 at both, 30%.
- Machine-readable lines (scored by script; pass if the measured value is in range):
  - PREDICT: bgprior_align | alpha_a1_k60 | (-inf, 0)
  - PREDICT: bgprior_align | alpha_a1_k100 | (-inf, 0)
  - PREDICT: bgprior_align | alpha_a2_k60 | (0, inf)
  - PREDICT: bgprior_align | alpha_a2_k100 | (0, inf)
  - PREDICT: bgprior_grid_ce_a2 | J01_k60 | (-inf, 0)
  - PREDICT: bgprior_grid_ce_a2 | J01_k100 | (-inf, 0)
  - PREDICT: bgprior_grid_ce_a2 | argmin_k100 | [0, 0.47]

## RUN PLAN (drafted with the contract; commands are filled at code audit)
| label | node class | command (draft) | wall | GPU memory | shared GPU? |
|---|---|---|---|---|---|
| bgprior_align_smoke | CPU (any node, incl. login05) | `env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh align <STATES_CE> <OUT>` (cut F) | < 1 min | — | n/a |
| bgprior_align | CPU (any node) | same, no smoke flag | ≈ 1–3 min (4 states × ≈ 200 F ≈ 800 F ≈ 1.2e11 flops) | — | n/a |
| bgprior_grid_ce_a2_smoke | CPU | `env CUDA_VISIBLE_DEVICES= YDEV=cpu BG_WRAP_SMOKE=1 ./run_bgprior.sh grid_ce_a2 …` | < 2 min | — | n/a |
| bgprior_grid_ce_a2 | swarm's GPU login node (never login05), runq + gate BGPRIOR | `GATE=BGPRIOR RUNQ_LOCK=<lane> YDEV=cuda YLOSS=ce YSEED=5 ./runq.sh bgprior_grid_ce_a2 ./run_bgprior.sh grid_ce_a2 $SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2 $SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2` | ≈ 2–3 min (grid_ce: 178 s for 3 states, 78024 F; 2 states ≈ 5.2e4 F ≈ 7.9e12 flops) | ≥ 4096 MiB free (wrapper check; grid_ce used ≈ 3.6–4 GB) | yes: small and short; may run beside other jobs (CHARTER L441) |
| bgprior_replay_mse_a2 (cond.) | same GPU node | `… ./run_bgprior.sh replay_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2` | ≈ 5 min (100 steps; arm 1 logged 3.09 s/step) | ≥ 4096 MiB | prefer an unloaded GPU: > 5 min and GPU-bound, so a busy GPU would slow it (L441) |
| bgprior_grid_mse_a2 (cond.) | same GPU node | `… ./run_bgprior.sh grid_mse_a2 …/states_mse_a2 …/grid_mse_a2` | ≈ 11 min (grid_mse: 1291 s for 2 states) | ≥ 4096 MiB | as above |

- PLAN: bgprior_align > bgprior_grid_ce_a2 > [scoring] > bgprior_replay_mse_a2 > bgprior_grid_mse_a2
- PASSMARKs:
  - bgprior_align: `ALIGN OK`
  - bgprior_grid_ce_a2: `GRID OK`
  - bgprior_replay_mse_a2: `REPLAY OK`
  - bgprior_grid_mse_a2: `GRID OK`
- Stop markers: INVESTIGATE, non-finite, refusal.
- Every label runs `bench/check_repro.sh` REPRO OK on the GPU node first (GPU labels), and a login-CPU smoke of its exact command, scored before the GPU run.
- Total GPU: ≈ 3 min unconditional, plus ≈ 16 min conditional (theory's request wrote ≈ 5 min for part 3; the logged walls give ≈ 16). Each label is well under 1 h, so the login-GPU class rule applies (CHARTER L415): RUN NOTICE to the coordinator, no per-run yes.

## New code (for the code auditor: review size small)
- `bench/bgprior_align.py`, new, read-only, ≈ 100 lines. It imports bestgain_grid.py's u_of / F construction and yardstick_seq/bso, and prints its md5 and those of oh1.py and bestgain_grid.py.
- `bench/run_bgprior.sh`, new wrapper on wrap_common (no copy of an old wrapper; SWARM_SETUP §2c). Modes: align, grid_ce_a2 (ks 60,100), replay_mse_a2 (pin d9fc47f0), grid_mse_a2 (ks 100). It pins THIS contract's md5.
- bestgain_grid.py and bestgain_save.py are unchanged (md5 109620eb, 109dd186). The code audit also confirms bestgain_grid.py runs on a const-arm state (window None: BG2 prints "n/a"; the CPU smoke checks it).

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Given:
  - MEMORY_GAIN §11.2 (E[α] → 0, the prior G̃⁺-orthogonal to the gradient, is where the forms break);
  - BESTGAIN BG1 (per-step, conditional expectation only);
  - O4 (η* sign follows −ḡ·u).
  Not given: the sign of α at these states for each arm, and whether a const-built prior moves g†_step. These are computations at saved states and a measurement (part 2).
- R-H0b: PARTLY_MEASURED. The a1 batch fractions and J̄(0) are in the existing jsons (cited above, not re-measured). α on F is not measured for either arm; nothing at a2 is measured. Search: bso_BESTGAIN/, RUNS L516–519, BESTGAIN/OHCE/MSEgap theory notes.
- R-H0c: NOT_DONE_BEFORE. OH1/OH5 are on hold and not touched; BESTGAIN is this task's parent, and its scored runs are reused, not repeated; MSEgap B compared arms on their own trajectories (not at a fixed state with the prior read).
- So the task is: a computation at saved states (part 1) and a short measurement the theory does not decide (part 2, conditional part 3).

## Lookups
- Theory relied on: BEST_STEP Th 9, 10, §8 L191 (end losses fact-based), L23 (moments only; no per-direction gain proposed); MEMORY_GAIN §11.2, §10.3; DESIGN M3, O4; ESTIMATORS E10–E12. New mathematics: none.
- Facts and logs: BESTGAIN SCORED L385–388; grid_ce/grid_k{60,100}.json; msegap_B_s5 (MSEgap_theory.md L858–872); OHCE k=100 (OHCE_theory.md L195–196); OH1 v4 MSE paired (OH1v4MSE_theory.md). All are 1 seed: preliminary.
- Tried before: BESTGAIN M1 (shared prior, a1 only); MSEgap B (own trajectories). Different here: a2's own prior read at the same F and batches, and α isolated at g = 0.
- Movement history: new item (from BESTGAIN's WHY-OPEN); stuck loop: no.

## Labels
Seed 5, 1 bench, CE 2 states × 2 arms (MSE conditional, 1 state), 8 batches: preliminary. a1-vs-a2 contrasts are "prior or path" (θ differs). Cap-set evaluations are labelled as in BESTGAIN.

## Open for theory / coordinator (not decided here)
1. Request item 2's J̄(ĝ_a1-vector) at a2's m⁻ needs new grid code; this revision drops it. Theory should say whether the decision needs it.
2. The swap test (a2's m⁻ at a1's θ) is the only per-step separation of prior from path. It needs new code (≈ part 1's script plus grid). Theory should say whether it replaces part 3.
3. Part 3's cost is ≈ 16 min from logged walls, not ≈ 5 min.
