# LSORD rev 1: per-step contrast of the order-1 and order-k line scales at saved states (answers R23 (a) per step)

Proposer: active role (dispatcher job 20261214-000106_LSORD_draft_97f4). Unsigned draft for audit; nothing has been run. It replaces the propose_next request that was in this file (commit history keeps it).

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
So every order here is a truncation, a design choice of the scale rule, never the best step; the run reads one step and says nothing about end loss.

## Decision (R-H00)
- Next decision this changes: whether designs keep the order-1 line scale or raise it to order 2 (or 4, 8), by Proposition 5.13's test.
- Precision: per state, the sign at 2 SE of Δ_k − (1+δ_k)·Δ_1 (Δ_k = one-step decrease on the scoring set at the order-k scale; δ_k = extra step cost of order k as a fraction).
- Effort: medium, because it needs one new harness script and its code audit; the run is about 35 minutes of login-node GPU, no allocation.
- Stop: the per-state verdicts below. A several-step chain is not part of this contract.

## Needed? (R-H0)
- R-H0a theory: PARTLY. Proposition 5.13 (THEORY L519) gives the rule; the shortfall E[h(s1) − h(sk)] it needs is listed open (§9, O4-a, L646). Theorem 2.6 (L175) gives the order-k model. So the contrast is a measurement.
- R-H0b knowledge: PARTLY. DF49, DF50 are end losses over 600 steps (INDEX L97, L98): MSE order 2 ends below jvp at seeds 5–7, CE has no consistent order. DF24 (INDEX L72) has, at MSE k = 60, 100, 300, 500 with the same memory rules, the order-1 scale and the real-loss line optimum, both capped: equal and cap-set at k = 60, 100 for u_c; at k = 300, 500 the real-loss optimum decreases u_c more (−0.0113 vs −0.0108; −0.0023 vs −0.0012; `bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json`, dirs/uc dh_ii vs dh_i). It does not answer this contract: one scale batch per state, the optimum is read on a 256-sequence pool (not on the scale's batch, so order and batch noise are mixed), no paired SE between the two, no finite order k ≥ 2, only the pool cap, MSE only.
- R-H0b products: reused: the MSEgap_B states `bso_MSEgap_B/mse_s5_gapB_states/state_k{60,100,300,500}.pt` with `pools.pt` (ASSETS; DF24); the BESTGAIN CE states `bso_BESTGAIN/states_ce/a2/state_k{60,100}.pt` and `a1/state_k300.pt` (ASSETS "State files on disk"). Made: per-batch scales, caps and per-sequence decreases (new `bso_LSORD/`). No replay.
- R-H0c closed: not tried. OH1 is closed (owner, 2026-12-13; closed/INDEX L16), with the scope "this task only, no research avenue" and no revive condition; its order-k arms were end-loss grid arms (DF54, confounded), not a per-step order contrast, so nothing closed is rerun. P1 rev 6.2 (the order question, "is it the cap?") never ran and P1 rev 12.2 does not compare orders (DF49).

## Lookups
- Theory: Theorem 2.4; Theorem 2.6 [exact inside ρ(u); squared error; the order-3+ CE loss series has its own radius, open]; Proposition 5.11, 5.13, 5.13a; §8(a), (b), (d); §6 (cap = edge of R; classification). CE's order-k line model is a truncation with no radius guarantee, labelled. No new mathematics.
- Facts: DF24, DF49, DF50, DF54 (confounded), F21 (MSE batch-only root test overstates up to 75.84×; CE within 2×), F19 (order 1 → 2 series error at SOAP's step, CE; not a scale contrast), F16/F17 (a line-optimal step per step can raise the end loss: why no end-loss reading is made here). All preliminary.
- Tried before: as R-H0c. Movement history: LSORD and R23 have no entry in STATUS.json; no loop.

## What is compared
- Code of the arms in question (`bench/oh1.py` at 8b899a1, OH1 v2): both arms read a fresh batch. jvp: num = −a1, a1 = r0·z1/N (raw residual; no filter, no shrink), den = uᵀGu (Gauss–Newton) on the same batch, η1 = num/den (0 if den ≤ 0), c = 1. line: minimiser on [0, top] of the batch loss of the output series Σ_{j≤k} η^j z_j (`line_min`, no correction terms under xfit). top = 0.999·ρ̂.
- Two code differences other than order, both counted: (i) jvp can take η1 < 0, the line search cannot (fraction of batches with η1 < 0 reported); (ii) v2's cap was one-sided and carried for 9 of 10 steps; the carry is not reproducible at a saved state and is not tested.

### States and directions
| loss | states | direction (primary) | secondary readout |
|---|---|---|---|
| MSE | k = 60, 100, 300, 500 (MSEgap_B) | u_c (fixed gain 0.1, v2's memory rule) | u1 (pooled gain) |
| CE | a2 k = 60, 100; a1 k = 300 | u_taken (a2: fixed gain; a1: pooled, labelled) | — |

The states are OH1 v4 trajectories, not OH1 v2's (v2 saved none): a stand-in for R23's arms' states, chosen because the decision is about current designs. Seed 5 only: every reading preliminary.

### Arms, per state, direction and scale batch b
- 64 fresh scale batches of 32 sequences (seeds 71000–71063), drawn independently of u (the states' own xe is used only for check E1: for u1 it fed the pooled gain).
- Scales: η1 (jvp), η_k for k ∈ {2, 4, 8} (line). k = 2 decides; 4 and 8 are tested by the same rule with their own δ_k.
- Two caps, both root-test estimates, never R, applied two-sided for η1:
  - C-des (decides): what current designs use: ρ̂32 on pool (256, `pools.pt`) ∪ batch on MSE; ρ̂32 on the batch on CE (F21).
  - C-arm (attribution of R23 (a)): ρ̂24 on the batch only, as v2's refresh steps.
- A C-arm step above the C-des estimate is counted "left R or unclassified". No step is called inside R.
- Scoring set F: 2048 fresh sequences per loss (seed 71900), real loss, float64; per-sequence Δ_k(b,s) = L_s(θ) − L_s(θ + η_k(b)·u). Series coefficients in float64. F and the batches are checked by content hash against the states' xsep sets and the cap pool.

## Checks (all must pass; otherwise INVESTIGATE, no verdict)
- E1: on the saved xe, η* and ρ̂ of the saved direction reproduce the stored values (MSEgap: u1 ρ̂24, ρ̂32, η*; BESTGAIN: the U check ≤ 1e-6 relative, and step_log η*) to 1e-3 relative.
- E2: MSE: the line search at k = 1 equals max(η1, 0) under the same cap to 1e-3 relative (on MSE the loss of z0 + ηz1 is the Gauss–Newton quadratic).
- E3: every scale, cap and loss finite.

## Decision rule
Per state and k, C-des, primary direction. SE over batches and F sequences by §8(b) (two-term). Z = mean[Δ_k − (1+δ)Δ_1]; D = mean[Δ_k − Δ_1].
- δ is read twice: δ = 0 (designs that already compute the K = 32 series for the cap every step: the coefficients to order k come at no extra matrix product, 5.13a) and δ = δ_k (designs that carry the cap, as v2): δ_2 = 0.18 (measured v2 flop ratio 4.58/3.88 − 1, DF49), δ_4 = 0.45, δ_8 = 1.07 (δ_2 plus the added series flops of 5.13a over 3.88 × 4.14 F). Disclosed constants; if 0.13 (series count only) in place of 0.18 changes a k = 2 verdict, that verdict is "indeterminate".
- "raise": Z ≥ 2 SE and D ≥ 2 SE, with Δ_k resolved positive. "keep": Z ≤ −2 SE, or all batches give identical scales (cap-set) with δ > 0. Else "indeterminate". If Δ_1 is not resolved positive (§8(d)), "raise" needs D and Δ_k resolved positive; otherwise "indeterminate".
- Per loss: raise to k if at least half of its states say "raise" and none has D ≤ −2 SE; keep order 1 if no state says "raise"; otherwise "state-dependent": reported, designs stay at order 1, and any further test is a later contract.
- Secondary (no decision): the same numbers under C-arm and for u1. Reading for R23 (a): order 2 ahead under C-arm but not C-des → per step, the order-2 model limits an overstated cap; ahead under both → order itself; under neither → one step does not explain the v2 end losses, and R23 (a) stays open.
- Not covered: R23 (b) (the step against published SOAP) stays REQUESTED.

Also printed, no decision: cap-set fraction per arm; η1 < 0 fraction; batch spread of η_k; |η_k − η1|/|η1|.

## Predictions
Owner: the theory role, written in its gate note before the run as `PREDICT: label | metric | range` lines for, per loss: the k = 2 verdict under C-des, the sign of D under C-arm at MSE k = 300 and 500, and the cap-set fraction at MSE k = 60. No run starts without them.

## Code
New `bench/lsord_onestep.py` and `bench/run_lsord.sh`: state loading as `mse_gap_onestep.py` onestep and `bestgain_grid.py` (direction and U check); `root_R`, `pool_norms`, `line_min`, `resid0` from `oh1.py` unchanged; output in a new folder `$SCRATCH/hn_logs/bso_LSORD/` (refused if it exists). Code audit: R-H1b trace of num, den, line objective and cap.

## Cost and runs
Per state and direction: 64 series of order 32 on 32 sequences, one pool series, and at most 9 loss forwards of F per batch. Estimated, not timed: MSE 20 min (8 state-directions), CE 15 min, smoke 5 min on CPU (1 state, 2 batches, F 64; checks E1–E3 only). Login-node GPU through `bench/runq.sh`, lane 0, ≤ 6000 MiB; no Slurm.

Runs, in order, from `bs_optimizer/bench/`:
- `lsord_smoke` (CPU, 5 min): `env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=8 bash run_lsord.sh smoke`
- `lsord_mse` (login GPU, 20 min, ≤ 6000 MiB): `bash run_lsord.sh mse`
- `lsord_ce` (login GPU, 15 min, ≤ 6000 MiB): `bash run_lsord.sh ce`

## Done means
The three checks pass; a table per state (scales, caps, Δ_k, Z, D, SEs, fractions); the verdict per loss by the rule; SCORED lines against the theory's PREDICT lines; a knowledge fact and ASSETS row.
