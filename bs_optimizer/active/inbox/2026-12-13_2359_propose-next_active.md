# LSORD rev 3: per-step contrast of the order-1 and order-k line scales at saved states (answers R23 (a) per step)

Proposer: active role (dispatcher job 20261214-000106_LSORD_draft_97f4; rev 2 job 20261214-004120_LSORD_revise_046d; rev 3 job 20261214-045745_LSORD_revise_4d55). Unsigned draft for audit; `lsord_smoke` and `lsord_mse` have run (under rev 2), `lsord_ce` has not. It replaces the propose_next request that was in this file (commit history keeps it).

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
So every order here is a truncation, a design choice of the scale rule, never the best step; the run reads one step and says nothing about end loss.

## Decision (R-H00)
- Next decision this changes: whether designs on cross-entropy keep the order-1 line scale or raise it to order 2 (or 4, 8), by Proposition 5.13's test. MSE is read (keep order 1, DF69; rev 3 section).
- Precision: per state, the sign at 2 SE of Δ_k − (1+δ_k)·Δ_1 (Δ_k = one-step decrease on the scoring set at the order-k line scale, Δ_1 = the same at the order-1 line scale; δ_k = extra step cost of order k over order 1 as a fraction).
- Effort: small, because the harness exists and is audited; what is left is a two-line wrapper change and one run of about 20 minutes of login-node GPU, no allocation.
- Stop: the per-state verdicts below. A several-step chain is not part of this contract.

## Needed? (R-H0)
- R-H0a theory: PARTLY. Proposition 5.13 (THEORY L691) gives the rule; the shortfall E[h(s1) − h(sk)] it needs is listed open (§9, O4-a, L903). Theorem 2.6 (L177) gives the order-k model. So the contrast is a measurement.
- R-H0b knowledge: PARTLY. MSE: measured per step at the four states by `lsord_mse` (DF69, INDEX L117). CE: not measured. DF49, DF50 are end losses over 600 steps (INDEX L97, L98): MSE order 2 ends below jvp at seeds 5–7, CE has no consistent order. DF24 (INDEX L72) has, at MSE k = 60, 100, 300, 500 with the same memory rules, the order-1 scale and the real-loss line optimum, both capped: equal and cap-set at k = 60, 100 for u_c; at k = 300, 500 the real-loss optimum decreases u_c more (−0.0113 vs −0.0108; −0.0023 vs −0.0012; `bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json`, dirs/uc dh_ii vs dh_i). It does not answer this contract: one scale batch per state, the optimum is read on a 256-sequence pool (not on the scale's batch, so order and batch noise are mixed), no paired SE between the two, no finite order k ≥ 2, only the pool cap, MSE only.
- R-H0b products: reused: `bso_LSORD/mse/` (lsord_mse's saved output); the MSEgap_B states `bso_MSEgap_B/mse_s5_gapB_states/state_k{60,100,300,500}.pt` with `pools.pt` (ASSETS; DF24); the BESTGAIN CE states `bso_BESTGAIN/states_ce/a2/state_k{60,100}.pt` and `a1/state_k300.pt` (ASSETS "State files on disk"). Made: per-batch scales, caps and per-sequence decreases on CE (new `bso_LSORD/ce/`). No replay.
- R-H0c closed: not tried. OH1 is closed (owner, 2026-12-13; closed/INDEX L16), with the scope "this task only, no research avenue" and no revive condition; its order-k arms were end-loss grid arms (DF54, confounded), not a per-step order contrast, so nothing closed is rerun. P1 rev 6.2 (the order question, "is it the cap?") never ran and P1 rev 12.2 does not compare orders (DF49).

## Rev 3: `lsord_mse` exit 5 and what stands
- Cause: the wrapper's provenance scope was all of `bs_optimizer/bench`. During the run (13edff0 to 16ac3d0) 8 install commits of other tasks changed other files there, so `wc_end` printed `PROVENANCE CHANGED` and returned 5 (`bso_LSORD/mse_wrap/provenance.txt` L271–L272). `lsord_onestep.py` itself exited 0 with `LSORD OK` (`node/lsord_mse.log`).
- The files the run lists and executes (the wrapper's `WC_FILES`) and the rev 2 contract have no commit and no diff between 13edff0 and 16ac3d0; `soap.py` and the states are md5-pinned. E1 and E2 pass, no INVESTIGATE line.
- So `lsord_mse` is not rerun. Its saved output (`$SCRATCH/hn_logs/bso_LSORD/mse/`, `lsord_mse.json` md5 9a972385, `lsord_mse.pt` md5 be6b7aff) answers the MSE question under the rule below: **keep order 1** for k = 2, 4, 8 at δ = 0 and δ = δ_k (DF69, scored by the theory role; 1 seed, preliminary). This revision changes no scale, state, threshold or rule.
- Wrapper fix (needs code, before `lsord_ce`): in `run_lsord.sh`, `WC_SCOPE` = the contract and the files named in `WC_FILES`, each as `bs_optimizer/bench/<name>`, in place of all of `bs_optimizer/bench`; `CONMD5` = this revision's md5. A commit to one of the run's own files still gives exit 5. `wrap_common.sh` and `lsord_onestep.py` are not changed.

## Lookups
- Theory: Theorem 2.4; Theorem 2.6 [exact inside ρ(u); squared error; the order-3+ CE loss series has its own radius, open]; Proposition 5.11, 5.13, 5.13a; §8(a), (b), (d); §6 (cap = edge of R; classification). CE's order-k line model is a truncation with no radius guarantee, labelled. No new mathematics.
- Facts: DF24, DF49, DF50, DF54 (confounded), F21 (MSE batch-only root test overstates up to 75.84×; CE within 2×), F19 (order 1 → 2 series error at SOAP's step, CE; not a scale contrast), F16/F17 (a line-optimal step per step can raise the end loss: why no end-loss reading is made here). All preliminary.
- Tried before: as R-H0c. Movement history: LSORD and R23 have no entry in STATUS.json; no loop.

## What is compared
- Code of the arms in question (`bench/oh1.py` at 8b899a1, OH1 v2): both arms read a fresh batch. jvp: num = −a1, a1 = r0·z1/N (raw residual; no filter, no shrink), den = uᵀGu (Gauss–Newton, L1043 at HEAD) on the same batch, η1 = num/den (0 if den ≤ 0), c = 1. line: minimiser on [0, top] of the batch loss of the output series Σ_{j≤k} η^j z_j (`line_min`, L648; no correction terms under xfit). top = 0.999·ρ̂.
- jvp against line at order k differs in more than the order: (i) on CE the loss model: jvp minimises the Gauss–Newton quadratic (L1043), line_min the exact softmax cross-entropy of the truncated outputs (L629); on MSE the two objectives are the same; (ii) jvp can take η1 < 0, the line search cannot (fraction of batches with η1 < 0 reported); (iii) v2's cap was one-sided and carried for 9 of 10 steps; the carry is not reproducible at a saved state and is not tested.
- So the order is decided between line arms only: order k against the line arm at k = 1 (scale η_L1), same code, same loss, same cap, same batch. On CE the k = 1 arm needs loss evaluations only: no matrix products beyond the jvp's series (THEORY L574, L689). jvp against line k = 1 is reported separately (on CE: the loss model and the sign of η), with no decision.

### States and directions
| loss | states | direction (primary) | secondary readout |
|---|---|---|---|
| MSE | k = 60, 100, 300, 500 (MSEgap_B) | u_c (fixed gain 0.1, v2's memory rule) | u1 (pooled gain) |
| CE | a2 k = 60, 100; a1 k = 300 | u_taken (a2: fixed gain; a1: pooled, labelled) | — |

The states are OH1 v4 trajectories, not OH1 v2's (v2 saved none): a stand-in for R23's arms' states, chosen because the decision is about current designs. Seed 5 only: every reading preliminary.

### Arms, per state, direction and scale batch b
- 64 fresh scale batches of 32 sequences (seeds 71000–71063), drawn independently of u (the states' own xe is used only for check E1: for u1 it fed the pooled gain).
- Scales: η1 (jvp, reported only), η_L1 (line, k = 1: the order-1 arm of the decision), η_k for k ∈ {2, 4, 8} (line). k = 2 decides; 4 and 8 are tested by the same rule with their own δ_k.
- End point (every line arm): `line_min` returns its last bracket midpoint (L672), about top·(1 − 6e-7) when the minimiser is the end point, while jvp is clipped exactly to top. The harness sets a line scale to top when it is ≥ top·(1 − 1e-5). A batch with |η_k − η_L1| ≤ 1e-5·top is "same step": η_k is set to η_L1, so its per-sequence differences are exactly 0 (the same rule for η1 against η_L1).
- Two caps, both root-test estimates, never R, applied two-sided for η1:
  - C-des (decides): what current designs use: ρ̂32 on pool (256, `pools.pt`) ∪ batch on MSE; ρ̂32 on the batch on CE (F21).
  - C-arm (attribution of R23 (a)): ρ̂24 on the batch only, as v2's refresh steps.
- A C-arm step above the C-des estimate is counted "left R or unclassified". No step is called inside R.
- Scoring set F: 2048 fresh sequences per loss (seed 71900), real loss, float64; per-sequence Δ_k(b,s) = L_s(θ) − L_s(θ + η_k(b)·u), and Δ_1(b,s) the same at η_L1(b). Series coefficients in float64. F and the batches are checked by content hash against the states' xsep sets and the cap pool.

## Checks (all must pass; otherwise INVESTIGATE, no verdict)
- E1: on the saved xe, η* and ρ̂ of the saved direction reproduce the stored values (MSEgap: u1 ρ̂24, ρ̂32, η*; BESTGAIN: the U check ≤ 1e-6 relative, and step_log η*) to 1e-3 relative.
- E2: MSE: η_L1, after the end-point rule, equals max(η1, 0) under the same cap to 1e-3 relative (on MSE the loss of z0 + ηz1 is the Gauss–Newton quadratic).
- E3: every scale, cap and loss finite.

## Decision rule
Per state and k, C-des, primary direction. SE over batches and F sequences by §8(b) (two-term). Z = mean[Δ_k − (1+δ)Δ_1]; D = mean[Δ_k − Δ_1].
- δ is read twice: δ = 0 (designs that already compute the K = 32 series for the cap every step: the coefficients to order k come at no extra matrix product, 5.13a) and δ = δ_k (designs that carry the cap, as v2): δ is counted from the line k = 1 arm, whose matrix products equal the jvp's (THEORY L574, L689). δ_2 = 0.18 (measured v2 flop ratio 4.58/3.88 − 1, line order 2 against jvp, DF49), δ_4 = 0.45, δ_8 = 1.07 (δ_2 plus the added series flops of 5.13a over 3.88 × 4.14 F). Disclosed constants; if 0.13 (series count only) in place of 0.18 changes a k = 2 verdict, that verdict is "indeterminate".
- "raise": Z ≥ 2 SE and D ≥ 2 SE, with Δ_k resolved positive. "keep": Z ≤ −2 SE, or every batch is "same step" with δ > 0. "same": every batch is "same step" with δ = 0 (D = 0 exactly: neither a raise nor a veto). Else "indeterminate". If Δ_1 is not resolved positive (§8(d)), "raise" needs D and Δ_k resolved positive; otherwise "indeterminate".
- Per loss: raise to k if at least half of its states say "raise" and none has D ≤ −2 SE; keep order 1 if no state says "raise" ("same" states included); otherwise "state-dependent": reported, designs stay at order 1, and any further test is a later contract.
- Secondary (no decision): the same numbers under C-arm and for u1; mean[Δ_1 − Δ_jvp] with its SE (Δ_jvp at η1); on CE, v2's jvp against its order-2 line arm is the sum of this and D. Reading for R23 (a): order 2 ahead under C-arm but not C-des → per step, the order-2 model limits an overstated cap; ahead under both → order itself; under neither → one step does not explain the v2 end losses, and R23 (a) stays open.
- Not covered: R23 (b) (the step against published SOAP) stays REQUESTED.

Also printed, no decision: cap-set fraction per arm; same-step fraction; η1 < 0 fraction; batch spread of η_k; |η_k − η_L1|/top; |η1 − η_L1|/top.

## Predictions
Owner: the theory role, written in its gate note before the run as `PREDICT: label | metric | range` lines for, per loss: the k = 2 verdict under C-des, the sign of D under C-arm at MSE k = 300 and 500, and the cap-set fraction at MSE k = 60. No run starts without them.

## Code
New `bench/lsord_onestep.py` and `bench/run_lsord.sh`: state loading as `mse_gap_onestep.py` onestep and `bestgain_grid.py` (direction and U check); `root_R`, `pool_norms`, `line_min`, `resid0` from `oh1.py` unchanged; output in a new folder `$SCRATCH/hn_logs/bso_LSORD/` (refused if it exists). Code audit: R-H1b trace of num, den, line objective (k = 1 included), cap, end-point and same-step rules.

## Cost and runs
Per state and direction: 64 series of order 32 on 32 sequences, one pool series, and at most 11 loss forwards of F per batch (5 scales under 2 caps, and θ; equal scales evaluated once). Done: smoke (CPU, exit 0) and MSE (1332 s for 8 state-directions). Left: CE, 20 min (estimated, not timed; 3 state-directions). Login-node GPU through `bench/runq.sh`, lane 0, ≤ 6000 MiB; no Slurm.

Runs, from `bs_optimizer/bench/` (`lsord_smoke` and `lsord_mse` are done and are not rerun):
- `lsord_ce` (login GPU, 20 min, ≤ 6000 MiB): `bash run_lsord.sh ce`

## Done means
For CE: E1 and E3 pass (E2 is MSE only); a table per state (scales, caps, Δ_k, Z, D, SEs, fractions); the CE verdict by the rule; SCORED lines against the theory's two `lsord_ce` PREDICT lines; a knowledge fact and ASSETS row. MSE is done (DF69).
