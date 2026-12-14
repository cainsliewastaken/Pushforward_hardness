# LSORD.u3: the CE leg of LSORD, rerun with the const-arm level on check E1 at the a2 states

Drafted by the theory expert's dispatcher fork (job 20261214-061104_LSORD.u3_draft_e0da). Opened by `bs_optimizer/records/facts/lsord_ce.json`, difference 1: LSORD's contract asks for the CE contrast, and no CE arm was computed. Unsigned draft for audit. It needs a two-part code change (below) and one run.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (L21)
- "Anything about more than one step or about the final loss." (L191, §8, not proved)

Every order here is a truncation and a design choice of the scale rule, not the best step. Every cap is a root-test estimate, not R. One step per state, CE, seed 5: preliminary.

## Decision (R-H00)
- Next decision this changes: whether designs on cross-entropy keep the order-1 line scale or raise it to order 2 (or 4, 8), by Proposition 5.13's test. MSE is read (keep order 1, DF69).
- Precision: per state, the sign at 2 SE of Δ_k − (1+δ_k)·Δ_1 (Δ_k = one-step decrease on F at the order-k line scale; δ_k = extra step cost of order k over order 1 as a fraction).
- Effort: small. The harness exists and is audited; the change is one check level and two output paths, then one run of about 20 minutes of login-node GPU (estimate), no allocation.
- Stop: the per-state verdicts and the CE verdict by the rule below. No several-step chain.

## Needed? (R-H0a–c)
- R-H0a theory: partly. Proposition 5.13 (bs_optimizer/theory/THEORY.md:709) gives the rule for raising the order, and Theorem 2.6 (bs_optimizer/theory/THEORY.md:177) the order-k model. The shortfall by order that the rule needs is listed open (§9 O4-a, bs_optimizer/theory/THEORY.md:923). So the CE contrast is a measurement.
- R-H0b knowledge: partly. MSE is measured and CE is not (bs_optimizer/knowledge/facts/DF69.md:23). `lsord_ce` stopped at E1 before any arm (bs_optimizer/records/scores/lsord_ce.json:3).
- R-H0b products: the three states are reused: `bso_BESTGAIN/states_ce` a2/state_k60.pt, a2/state_k100.pt, a1/state_k300.pt (ASSETS.md rows of the state files and of the CE replay, DF3). The harness `bench/lsord_onestep.py` is reused. The CE scales, caps and per-sequence F decreases are made, because `lsord_ce` stopped at E1 and saved none.
- R-H0c closed: not_tried. OH1 (bs_optimizer/closed/INDEX.md:16) compared order-k arms by end loss, not the order of one step's scale; nothing closed is rerun. LSORD.u1 (bs_optimizer/closed/INDEX.md:37, on hold) is the several-step MSE cause, a different question.

## Premise (R-H0p): why `lsord_ce` stopped, and why the level is what changes
- `node/lsord_ce.log` L16–L17: E1 at a2 k = 60: `eta_star` reproduced at rel 0; the U check read 6.21e-06 against 1e-6; exit 8 before any arm.
- The same quantity (max |rebuilt u − u_taken| / max |u_taken|, the rebuild from the saved g and ν) on the same states is recorded on this GPU setup: 6.23e-06 / 3.06e-06 at a2 k = 60 / 100 (bs_optimizer/knowledge/facts/DF79.md:16), 6.21e-06 / 3.07e-06 at the same states in `bgprior_align`, and **0 at all three a1 states** including k = 300 (`node/bgprior_align.log` L15, L45, L75, L105, L134; bs_optimizer/knowledge/facts/DF82.md:4). So 1e-6 was a level no a2 state could pass, and a1 k = 300 passes it.
- The cause (the const arm's memory arithmetic and TF32 rounding) is a labelled estimate from CPU emulation, not read on the GPU (DF79). This task does not test it and nothing below depends on it: every arm steps along the **saved** `u_taken` (`lsord_onestep.py`, `dirs = u_taken`); the rebuild is only a check that the state file's memory, operator and direction belong together.

## The one change to the check
E1, CE, U check: the level is set by the state's saved `gain_rule`, as in BGPRIOR's signed contract (`bench/bgprior_align.py` `U_TOL`):
- `ppool` (a1 k = 300): δ_u ≤ 1e-6 (unchanged);
- `const` (a2 k = 60, 100): δ_u ≤ 1e-4.

1e-4 is a disclosed convention. It does not catch every wrong rebuild: g = 0.1 in place of the saved weight w at a2 k = 100 gives δ_u 3.0e-5 (BGPRIOR's theory audit), which would pass. Such an error cannot change an arm, because no arm uses the rebuild. The `step_log` η* check (1e-3 relative), the state md5 pins and checks E3 are unchanged.

## What is compared (LSORD rev 3, md5 5ae6957913da717b90930fc18e4a5ed2, CE leg, unchanged)
- States and directions: a2 k = 60, 100 (`u_taken`, fixed gain); a1 k = 300 (`u_taken`, pooled gain, labelled). `bso_BESTGAIN/states_ce`, OH1 v4 trajectories, a stand-in for current designs' states.
- Per state, 64 scale batches of 32 (seeds 71000–71063), drawn independently of u. Scales: η1 (jvp, reported only), η_L1 (line search, k = 1: the order-1 arm), η_k for k ∈ {2, 4, 8}. k = 2 decides; 4 and 8 by the same rule with their own δ_k.
- End-point and same-step rules, and the two caps (C-des = ρ̂32 on the batch, decides; C-arm = ρ̂24 on the batch, attribution), as rev 3. Both are estimates, never R.
- F: 2048 fresh sequences (seed 71900), real loss, float64. Set overlaps checked by content hash.
- CE's order-k line model is a truncation with no radius guarantee (Theorem 2.6's cross-entropy caveat).

## Decision rule (rev 3, unchanged)
Per state and k, C-des. SE over batches and F sequences by §8(b) (two-term). Z = mean[Δ_k − (1+δ)Δ_1]; D = mean[Δ_k − Δ_1].
- δ is read twice: δ = 0 and δ = δ_k (δ_2 = 0.18, δ_4 = 0.45, δ_8 = 1.07; disclosed constants). If 0.13 in place of 0.18 changes a k = 2 verdict, that verdict is "indeterminate".
- "raise": Z ≥ 2 SE and D ≥ 2 SE, with Δ_k resolved positive. "keep": Z ≤ −2 SE, or every batch is "same step" with δ > 0. "same": every batch is "same step" with δ = 0. Else "indeterminate". If Δ_1 is not resolved positive (§8(d)), "raise" needs D and Δ_k resolved positive; otherwise "indeterminate".
- CE verdict: raise to k if at least half of the states say "raise" and none has D ≤ −2 SE; keep order 1 if no state says "raise"; otherwise "state-dependent": reported, designs stay at order 1.
- Secondary, no decision: C-arm; Δ_1 − Δ_jvp with its SE; cap-set, same-step and η1 < 0 fractions; batch spread of η_k.

## Predictions (theory; written before the run; the ranges of the two unscored `lsord_ce` lines, unchanged, under the new label)
PREDICT: lsord_ce_r2 | NRAISE k=2 Cdes delta0 ce: | 0 1 | LSORD_theory
PREDICT: lsord_ce_r2 | NRAISE k=2 Cdes deltak ce: | 0 1 | LSORD_theory

`lsord_ce` computed no scale or decrease, so it gives no reason to move them.

## Code
1. `bench/lsord_onestep.py`, `check_e1`, CE branch: the U-check level is `{"ppool": 1e-6, "const": 1e-4}[S["gain_rule"]]` in place of 1e-6 (an absent or other rule stops the run); the E1 line prints the gain rule and the level, and the returned E1 dict records the level. MSE branch, arms, scales, caps and rule: unchanged.
2. `bench/run_lsord.sh`: `CONTRACT` = this file and `CONMD5` = its signed md5; for mode `ce` the outputs are `$SCRATCH/hn_logs/bso_LSORD/ce_r2` and `ce_r2_wrap` (`ce_wrap` exists from the stopped run and is never overwritten). Nothing else.

No smoke run: the wrapper's CPU smoke is MSE only, and CPU CE arithmetic misses even 1e-4 (3e-4 to 5e-4, `active/gates/notes/LSORD_code.md` N1), so it cannot exercise the changed line. The code audit traces it.

## Cost and runs
Label `lsord_ce_r2` (`lsord_ce` has an exit line in `done.txt`; a used label is refused). Login-node GPU through `bench/runq.sh`, lane 0, ≤ 6000 MiB, about 20 min (estimated, not timed; the wrapper stops at 55 min). No Slurm.
- `lsord_ce_r2`: `bash run_lsord.sh ce`, from `bs_optimizer/bench/`.

## Done means
1. E1 passes at all three states at the levels above and E3 passes; a failure is INVESTIGATE with no verdict, and no level is widened after the fact.
2. A table per state (scales, caps, Δ_k, Z, D, SEs, fractions) and the CE verdict by the rule.
3. SCORED lines against the two `lsord_ce_r2` PREDICT lines.
4. A knowledge fact and ASSETS row, labelled 1 seed, preliminary, stating that E1's U check at a2 ran at 1e-4 and printing the values read.

## Lookups
**Theory relied on** (`theory/THEORY.md`; no new mathematics submitted):
- Theorem 2.4 [exact for Φ₁]: the order-1 scale. Used only for the reported jvp scale.
- Theorem 2.6 (order-k line model, truncation k): its radius statement is for squared error. On cross-entropy the order-k series has no radius guarantee (its caveat), disclosed above.
- Propositions 5.11 and 5.13 [exact for the per-step ratio]: the decision rule. Proposition 5.13a [count]: the order's cost.
- §6 (the cap is the edge of R): both caps here are estimates of ρ(u), so a step at one is "left R or unclassified". §8 (b), (d): the two-term SE and resolvability.

**Facts used** (all 1 seed, preliminary unless stated):
- DF69: MSE read of this contract's question (keep order 1); CE "not measured".
- DF79, DF82: the U check values at these states, level 1e-4 on a2; DF79's cause of the a2 value is a labelled estimate.
- DF24: one-step MSE contrast of fixed against pooled gain directions. Context for why both gain rules' states appear; no number is taken and it is not a CE reading.
- DF49 (MSE) and DF50 (CE), seeds 5, 6, 7, one run per cell: several-step and end-loss order-2 line against order-1 jvp arms. No number is taken; they do not decide a one-step order.
- F21 (seed 5): on CE the order-32 root test on the batch is within a factor 2 of the pool-and-batch order-32 estimate (not an error against R). It bears on C-des.

**Assets.** Reused: the state files above (ASSETS.md, DF3) and the harness. Produced, in `$SCRATCH/hn_logs/bso_LSORD/ce_r2/`: `lsord_ce.pt` (meta and raw per-state, per-batch scales, caps and per-sequence F decreases) and `lsord_ce.json` (the per-state table, E checks and verdicts); log and provenance in `ce_r2_wrap/`. One knowledge fact and one ASSETS row follow.

**Tried before.**
- OH1 (closed): compared order-k arms by end loss. This reads one step's decrease at saved states.
- LSORD.u1 (on hold) and LSORD.u2 (signed, saved output): the several-step MSE cause and a reading on the MSE pooled-gain direction. Neither has a CE one-step order contrast, and this task does not settle LSORD.u1.
- active/: LSORD (`active/inbox/2026-12-13_2359_propose-next_active.md`) is the parent contract; its MSE leg is DF69 and its CE run `lsord_ce` stopped at E1. No other contract computes the CE leg.

**Movement history.** LSORD (CE leg not computed, `records/facts/lsord_ce.json` difference 1) → LSORD.u3. One rerun with one check level changed; no earlier move is repeated, so no stuck loop.
