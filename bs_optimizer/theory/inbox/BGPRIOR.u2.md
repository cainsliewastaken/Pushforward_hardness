# BGPRIOR.u2: why did OH1 v4 arm 1's previous step stop short of F's line minimum at MSE k = 100, 300, when it went past it at the CE states? (contract draft, 2026-12-14)

Drafted by a dispatcher fork of the theory expert (job 20261214-110321_BGPRIOR.u2_draft_00e2). Opened by `bs_optimizer/records/facts/bgprior_align_mse.json`, difference 1 (why the carried prior is downhill on fresh F at the MSE states and uphill at the CE states). Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Premise (R-H0p). Every quantity is a slope or a curvature at a saved state, on a finite set of sequences. F's gradient stands in for the full-data gradient. The curvature terms are order 1 (R dropped, kernel at θ): a truncation, and the remainder is one of the terms read. A cap is an estimate ρ̂ of ρ(u). Nothing here is a statement about the best step, R or training.

## Decision (R-H00)
DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error, and whether it is the part BGPRIOR.u1 names on cross-entropy: the slope reading on 32 sequences (N), the curvature reading on 32 sequences (C), the order of the line model (R), or none of them because the cap held the step short (K). N, C or R on both losses means one item; different parts mean the item is loss-specific and is not written as general; K means the step stopped at the estimate of R's edge, the only cap, so no item changes the scale and the radius estimate ρ̂ is what is checked next.
- Precision: per state, one term carrying more than half of the end slope S, or "several" with all four printed. S itself is already resolved (more than 13 SE of α, DF97).
- Effort: **small**. One replay of arm 1 to step 300 by the existing state saver, one short driver over BGPRIOR.u1's read, one wrapper; login-node GPU, unbilled.
- Stop condition: the two-state table (MSE a1 k = 100, 300), each with one outcome; or INVESTIGATE. One pass, seed 5. No training run.

## What saved output already answers
**Identity (exact algebra, given the code's update).** In arm 1, λ̂ is not read at the even steps k = 100, 300 and no basis refresh falls between k−1 and k (the premise finding on `bench/oh1.py` L912 in `records/pipeline/BGPRIOR.u1/review_a2bdd0b1.json`, made at the CE states). The transport is then T_k = λ̂ ⊙ d_{k−1} = −η Π m_{k−1} (Π the directions λ̂ keeps), the carried direction is a = −G̃⁺m⁻ = (1−η) u_{k−1} = ((1−η)/η) d_{k−1}, and with S := ∇L_F(θ_k)·d_{k−1}
$$\alpha=-\frac{1-\eta}{\eta}\,S,\qquad S=-\frac{\eta\,\alpha}{1-\eta}.$$
So at these states the sign of α is exactly minus the sign of the previous step's end slope on F, on either loss. The direction, the operator's average and the older history of the memory enter the sign only through d_{k−1}.

**From the logged records and the saved α** (`res[0].info.steps_log` of `$SCRATCH/hn_logs/bso_OH1_v4_{mse,ce}/*_s5_a1.json`, the record whose field `k` is the state's k − 1; DF97, DF82):

| state | previous step | η | capped | η/η* | η/ρ̂₃₂ | α | S implied |
|---|---|---|---|---|---|---|---|
| MSE k100 | 99 | 0.0090966 | 1 | 0.719 | 0.999 | 51.325 | −0.4712 |
| MSE k300 | 299 | 0.0108227 | 0 | 1 | 0.075 | 1.33397 | −0.01460 |
| CE k60 | 59 | 0.0094779 | 0 | 1 | 0.43 | −0.556515 | +0.0053 |
| CE k100 | 99 | 0.0146793 | 0 | 1 | 0.42 | −1.20842 | +0.0180 |
| CE k300 | 299 | 0.0133488 | 0 | 1 | 0.18 | −0.07738 | +0.00105 |

On MSE the previous step stopped short of F's line minimum; on CE it went past. At MSE k = 100 the step was cut by the cap to 72% of its own order-1 optimum (the arm's steps 50–99 were capped 88% of the time), so the cap contributes to S there; its share is not known, because H₀ˣ is not logged. At MSE k = 300 the step was not capped, so the cap is not the cause there. What no saved output holds is why the slope at the end of each step has that sign: F's slope and curvature along d_{k−1}, and the step's own H₀ˣ and Qˣ, were never read or saved.

## Needed? (R-H0a–c)
R-H0a theory: partly. A partial step carries (I − ηGP̃)ḡ, whose sign flips when the step is over-long (theory/THEORY.md §2.1, L138; order 1, full data), and the end slope of a step on a fresh batch is the derivative of the line loss at the applied scale (theory/THEORY.md Proposition 5.12a, L694). Neither gives the size or sign of N, C or R at a state.
R-H0b knowledge: partly. knowledge/facts/DF97.md L10 has α and its SE at the two MSE states and says the cause is not read. The sign of S follows from it (table above). H₀, Q, H₀ˣ and Qˣ are saved nowhere, and BESTGAIN's MSE states hold step k only, not k−1 (knowledge/ASSETS.md L228–L229).
R-H0c closed: not_tried. No closed item read the previous step's end slope. CR56 (closed/INDEX.md L30), reopened as CR56.r1, reads the data and the transport of the memory on CE, not the step's scale, and leaves MSE to a later task.

## What the run reads
**Identity 1 of BGPRIOR.u1**, unchanged, on squared error. With H₀ := ∇L_F(θ_{k−1})·d_{k−1}, Q := d_{k−1}ᵀG_F(θ_{k−1})d_{k−1}, and H₀ˣ, Qˣ the same on state k−1's `xsep`:
$$S=\underbrace{(H_0-H_0^x)}_{N}+\underbrace{(Q-Q^x)}_{C}+\underbrace{(S-H_0-Q)}_{R}+\underbrace{(H_0^x+Q^x)}_{K}.$$
The terms sum to S. An uncapped step has K = 0, because η = num/den makes H₀ˣ + Qˣ = 0; a step cut short by the cap has K = (1 − η/η*) H₀ˣ < 0. So K is a possible cause at k = 100 and a code check at k = 300. For squared error G_F v·w is the mean over sequences and positions of the output-space dot product (`bench/oh1.py` L1038–L1039, the step's own den).

**Reading rule** (per state): the one term X ∈ {N, C, R, K} with X/S > 1/2; if none, or more than one, "several" with all four printed. Also printed, with no verdict: η_F := −H₀/Q beside η, the ratios H₀/H₀ˣ and Q/Qˣ, and R/(H₀+Q).

**Causes, in order (CHARTER per-step order).** Target: the scale was the order-1 optimum of the step's 32 sequences, not of F (N, C), and at k = 100 it was then cut at 0.999 ρ̂ (K). Estimator: λ̂'s average and the basis enter d_{k−1} but not the sign (identity above). Truncation: R. Code: the checks below. Path: none; one previous step is read and nothing is said about training.

## Method
**Replay** (no new method): `bench/bestgain_save.py` unchanged on `bso_OH1_v4_mse/mse_s5_a1.json` (md5 a0bf2041cd0c170d2de88d482634c52c; K = 600, stop 300), saving steps 99, 100, 299, 300 into `$SCRATCH/hn_logs/bso_BGPRIOR_u2/states_mse/a1`.

**Read** (new `bench/bgpu2_read.py`; new wrapper `bench/run_bgpu2.sh replay|read`). The driver imports `bgpu1_read.read_state` unchanged, replaces its CE-only cap checks and its three-term rule by the ones here (from the record it returns), and supplies: the states (a1, 100) and (a1, 300); the squared-error `per_seq`; DF97's values from `$SCRATCH/hn_logs/bso_BGPRIOR/align_mse/summary.json` (md5 a0e3ca3d7a071a431bfbe0f190b5868b); BESTGAIN's MSE states, which sit directly in `states_mse/` with no arm folder (state_k100.pt md5 95b5fd92066f2b96dbb299c59090e35a, state_k300.pt md5 95fad7bd5d810257b7ee28a0bfc5522e). F is BGPRIOR's set (2048 sequences, seed 31021, TF32 off). No existing bench file changes, so BGPRIOR.u1's signed read is not disturbed.

**Comparison with CE.** If BGPRIOR.u1's `read/summary.json` exists when this read is scored, the fact sets its CE rows (a1 k = 60, 100, 300) beside the two MSE rows, term by term, as the outcomes and the shares X/S; no level is compared across losses. If it does not exist, the MSE table stands alone and the comparison is recorded as owed by BGPRIOR.u1's closure.

## Verification (INVESTIGATE otherwise; no number is read)
- The replay prints REPLAY OK and SAVE OK.
- θ_k of the new states equals the BESTGAIN state's, relative ≤ 1e-6 (`BGPU2_STATE_MAX`).
- α reproduces DF97 at both states, relative ≤ 1e-3 (`BGPU2_ALPHA_REPRO_MAX`).
- |θ_k − θ_{k−1} − η u_taken| ≤ 1e-3 |η u_taken|.
- The identity's premise holds: same basis at k−1 and k, |a − (1−η)u_{k−1}| ≤ 1e-3 |(1−η)u_{k−1}|, and the measured S equals −ηα/(1−η) to 1e-2 relative (`BGPU2_IDENT_MAX`).
- η* from the recomputed num/den agrees with the logged `eta_star` to 1e-3; `capped` is 1 before k = 100 and 0 before k = 300; |K − (1 − η/η*) H₀ˣ| ≤ 1e-3 |H₀ˣ|.

## Predictions (written before the run; judgement, not theory)
- `BGPU2_ALPHA_REPRO_MAX` in [0, 1e-3] (85%).
- `BGPU2_IDENT_MAX` in [0, 1e-2] (85%).
- `BGPU2_K100_CAPSHARE` = K/S at k = 100: in [0.1, 1.5] (60%). K and S are both negative, so the share is positive; its size depends on H₀ˣ, which no saved output holds.
- `BGPU2_R_N`, the number of the two states carried by R: 0 or 1 (70%). Basis: at k = 300 η is far inside ρ̂₃₂ (0.075 of it); at k = 100 the step sits at the estimate of the edge, where the remainder has no bound from ρ̂.
- The carrier at k = 100: K (40%), C (20%), several (25%), N or R (15%). Judgement only; not scored.

PREDICT: bgpu2_read | BGPU2_ALPHA_REPRO_MAX | 0 1e-3 | BGPRIOR.u2 contract, Predictions
PREDICT: bgpu2_read | BGPU2_IDENT_MAX | 0 1e-2 | BGPRIOR.u2 contract, Predictions
PREDICT: bgpu2_read | BGPU2_K100_CAPSHARE | 0.1 1.5 | BGPRIOR.u2 contract, Predictions
PREDICT: bgpu2_read | BGPU2_R_N | 0 1 | BGPRIOR.u2 contract, Predictions

## Runs and cost
1. Code: `bench/bgpu2_read.py`, `bench/run_bgpu2.sh` (on `wrap_common.sh`, with `run_bgpu1.sh`'s refusals, GATE=BGPRIOR.u2); code audit and R-H1b trace (the squared-error G against the step's den; the α sign convention).
2. CPU smoke of both modes on cut sizes (`BG_SMOKE=1`), then `check_repro`.
3. The replay (about 10 min, 20 allowed):
RUN: bgpu2_replay | env YDEV=cuda YLOSS=mse YSEED=5 ./run_bgpu2.sh replay /pscratch/sd/c/cainslie/hn_logs/bso_BGPRIOR_u2
4. The read (about 3 min, 10 allowed):
RUN: bgpu2_read | env YDEV=cuda YLOSS=mse YSEED=5 ./run_bgpu2.sh read /pscratch/sd/c/cainslie/hn_logs/bso_BGPRIOR_u2

One GPU on the swarm's login GPU node, under 4 GB; no allocation, no Slurm. The replay's flops are a measurement cost, not a design's.

## Done means
A fact records the two-state table (α, S and SE, N, C, R, K, η, η*, ρ̂, η_F, the ratios, the outcome), the identity check, output paths, md5s and code commit, labelled 1 seed (5), MSE, preliminary, with the CE rows beside it or the comparison recorded as owed. It states that the sign of α at these states is the sign of −S (identity, checked), and names the term as the cause or records "several". The task's decision follows the Decision block. MSE states past k = 300, arm 2's MSE states (BGPRIOR part 3), CR56's MSE leg and the end loss are not read and stay open.

## Lookups
- Theory relied on: theory/THEORY.md §2.1 (L138: the carried mean after a partial step; order 1, used for the reading only); Theorem 3.2 (L259: the transport term; the code's T is its diagonal order-1 stand-in); Proposition 5.12a item 1 (L694: end slope). The identity and Identity 1 are exact algebra of the code's update, proven above and in theory/inbox/BGPRIOR.u1.md; they need L_F differentiable at θ_k and θ_{k−1}. New mathematics submitted: none as a separate file.
- Facts used: DF97 (preliminary, 1 seed: the reproduction target), DF82 (preliminary, 1 seed: the CE signs), DF4 (the MSE states and their exact replay).
- Assets reused (knowledge/ASSETS.md): L99 (`mse_s5_a1.json`); L228–L229 (BESTGAIN MSE states); `$SCRATCH/hn_logs/bso_BGPRIOR/align_mse/` (DF97's values); code `bench/bestgain_save.py`, `bench/bgpu1_read.py`, `bench/bgprior_align.py`, unchanged.
- Assets produced: `$SCRATCH/hn_logs/bso_BGPRIOR_u2/states_mse/a1/state_k{99,100,299,300}.pt` with the replay log; `$SCRATCH/hn_logs/bso_BGPRIOR_u2/read/summary.json`; `bench/bgpu2_read.py`, `bench/run_bgpu2.sh`.
- Tried before: closed/INDEX.md and closed/SUMMARY.md; active/ON_HOLD_2026-11-28.md: OH3 and OH5 (on hold; OH5 until BGPRIOR is DONE) and OH1v5 (same) are neither revived nor met. Active: BGPRIOR (parent), BGPRIOR.u1 (the CE read of the same terms; its replay holds CE states only), CR56.r1 (CE, data and transport). What is different: the squared-error states. A3 (closed): no scale-short-or-past trigger is read here, since S is at one previous step and not the design's scale against a line optimum.
- Movement history checked: no earlier BGPRIOR.u2 record under records/pipeline/ (stuck loop: no).
