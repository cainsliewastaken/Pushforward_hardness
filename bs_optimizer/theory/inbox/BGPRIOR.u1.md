# BGPRIOR.u1: why is the carried prior uphill on fresh data at four of the five OH1 v4 CE states and downhill at arm 2's k = 60? (contract draft, 2026-12-14)

Drafted by the theory expert (job 20261214-055725_BGPRIOR.u1_draft_d6e8). Opened by `bs_optimizer/records/facts/bgprior_align.json`, difference 1. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Premise (R-H0p). Every quantity is a slope or a curvature at a saved state, on a finite set of sequences. F's gradient stands in for the full-data gradient. The curvature terms are order 1 (R dropped, kernel at θ): a truncation, and the remainder is one of the terms read. A cap is an estimate ρ̂ of ρ(u). Nothing here is a statement about the best step, R or training.

## Decision (R-H00)
DECISION: what made the sign of α (DF82), and so what the next design item on the carried prior is: the previous step's scale (its slope estimate, its curvature estimate, or its order; its cap is already excluded, R-H0b), or the direction G̃⁺m⁻ having moved away from the previous step (the operator's average λ̂, the basis, the transport). D4, D6 and DERIV S2 read it.
- Precision: per state, one term carrying more than half of the end slope S, or "several"; the link between α and S to a factor of 2; S resolved at 2 SE over F.
- Effort: **small**. One replay of the two arms by the existing state saver (412 s + 110 s measured), one short read script, one wrapper; login-node GPU, unbilled.
- Stop condition: the per-state table at the five states (CE a1 k = 60, 100, 300; a2 k = 60, 100), each with one outcome of the reading rule; or INVESTIGATE.

## Needed? (R-H0a–c)
R-H0a theory: partly. The end slope of a step, on a fresh batch, is the derivative of the line loss at the applied scale (theory/THEORY.md Proposition 5.12a item 1, L675), and a partial step carries part of the old mean (L138). The theory gives the identities below. It gives neither their terms' sizes nor their signs at a state.
R-H0b knowledge: partly. DF82 (prelim, stand-in, 1 seed) has α and its SE at the five states (knowledge/facts/DF82.md L8); why its sign differs is the open difference (records/facts/bgprior_align.json, difference 1). The run's step records (`res[0].info.steps_log` of `$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s5_a1.json` and `ce_s5_a2.json`) hold one record for each of the 600 steps: `capped` = 0 and `eta` = `eta_star` > 0 at arm 1's steps 59, 99, 299 and arm 2's steps 59, 99. So K = 0 (Identity 1) at all five states, known before any run. The records do not hold S, H₀, Q, H₀ˣ or Qˣ, and the BESTGAIN states hold step k only, not k−1.
R-H0b products:
- states at k−1 and k (k−1 = 59, 99, 299 and 59, 99): made here by `bgpu1_replay`, because the BESTGAIN states hold step k only (knowledge/ASSETS.md L216–L220); the replay also saves the five states k, for the check against them. CR56.r1 (active/inbox/2026-12-14_CR56.r1.md) plans the same replay and reuses these.
- logged trajectories and step records (η, `eta_star`, `capped`): reused, knowledge/ASSETS.md L69.
- α at the five states: reused, DF82 (the reproduction target); F (2048 sequences, seed 31021) redrawn by BGPRIOR's rule.
- S, H₀, Q, c, H₀ˣ, Qˣ and the split of ∇L_F·a_⊥: made here, because they are saved nowhere.
R-H0c closed: not_tried. CR56 (closed/INDEX.md L30, whose row still reads on hold) was reopened on 2026-12-14 (records/closed/bgprior-align-CR56.json) and is drafted as CR56.r1 (active/inbox/2026-12-14_CR56.r1.md, unaudited); nothing of it has run. It contracts the same replay (same two runs, same steps). Shared between the two: **one replay run**, this task's `bgpu1_replay`, and **one state folder**, `$SCRATCH/hn_logs/bso_BGPRIOR_u1/states_ce/{a1,a2}`; CR56.r1 reuses it by its own REUSE branch (SAVE OK for both arms), so `cr56_replay` is launched after `bgpu1_replay` and replays nothing. What each reads differs: this task reads the previous step's end slope S, its split, and the split of α into the part along that step and the rest; CR56.r1 reads α on the trained batches that built m⁻, and α of the prior without transport and with full transport.
So the task is: a measurement of what is not known (the terms of S and of α at the five states).

## What is exact (the reason this can be answered)
OH1 v4's step is d_{k−1} = η u_{k−1}, u_{k−1} = −G̃⁺m_{k−1} (G̃ diagonal in SOAP's basis, value λ̂). η = num/den is the order-1 line optimum on the step's 32 `xsep` sequences (`bench/oh1.py` L1031–L1070; c = 1, no decay, `ashr` 0), cut at 0.999 ρ̂ when it exceeds it. `xsep` is never trained on.

**Identity 1 (the end slope).** With S := ∇L_F(θ_k)·d_{k−1}, H₀ := ∇L_F(θ_{k−1})·d_{k−1}, Q := d_{k−1}ᵀG_F(θ_{k−1})d_{k−1}, and H₀ˣ, Qˣ the same on `xsep`:
$$S=\underbrace{(H_0-H_0^x)}_{N:\ \text{slope estimate}}+\underbrace{(Q-Q^x)}_{C:\ \text{curvature estimate}}+\underbrace{(S-H_0-Q)}_{R:\ \text{order above 1}}+\underbrace{(H_0^x+Q^x)}_{K:\ \text{cap}} .$$
An uncapped step has K = 0, because η = num/den makes H₀ˣ + Qˣ = 0. A step cut short by the cap (den > 0, 0 < η < num/den) has K < 0; none of the five previous steps was (R-H0b), so K is read here only as a code check. *Proof:* the four terms sum to S; H₀ˣ = −η·num and Qˣ = η²·den. ∎

**Identity 2 (the link to α).** α = −∇L_F(θ_k)·a, a = −G̃_k⁺m⁻ (BGPRIOR's a). With c = aᵀG_F d_{k−1}/(d_{k−1}ᵀG_F d_{k−1}) at θ_k and a_⊥ = a − c d_{k−1}:
$$\alpha=-c\,S-\nabla L_F(\theta_k)\cdot a_\perp .$$
*Proof:* substitute a. ∎

**Why a is expected near d_{k−1}.** The transport this arm uses is λ̂_{k−1} ⊙ d_{k−1} = −η Π m_{k−1} (Π the directions λ̂ keeps) when the basis is unchanged, so on those directions m⁻ = (1−η) m_{k−1}. η in the BESTGAIN replays' step records lies in −0.004 to 0.038, so the carried mean is the old mean almost unchanged, and a' := −G̃_{k−1}⁺m⁻ = (1−η) u_{k−1} there. Then a differs from a multiple of d_{k−1} by the change of λ̂ (a − a') and by what the basis, the tolerance and Π leave. SOAP refreshes its basis every 10 steps, so none of the five pairs (k−1, k) should straddle a refresh; this is read from the two states' `Q`, not assumed.

So if a_⊥'s term is small, the sign of α is read off the previous step: the carried direction is uphill where that step went past F's line minimum (cS > 0) and downhill where it stopped short. The older history of the memory enters only through the direction.

## Method
**Replay** (no new method): `bench/bestgain_save.py` unchanged, on the two OH1 v4 CE reference runs (`bso_OH1_v4_ce/ce_s5_a1.json`, `ce_s5_a2.json`; K = 600), saving steps 59, 60, 99, 100, 299, 300 (arm 1, stop 300) and 59, 60, 99, 100 (arm 2, stop 100), into `$SCRATCH/hn_logs/bso_BGPRIOR_u1/states_ce/{a1,a2}` (new folders).

**Read** (new `bench/bgpu1_read.py`; new wrapper `bench/run_bgpu1.sh replay|read`, with `run_bgprior.sh`'s refusals): per state k of the five, from the states at k−1 and k:
- d_{k−1} = η·u_taken of state k−1, checked against θ_k − θ_{k−1};
- F: 2048 sequences, seed 31021, drawn with TF32 off (BGPRIOR's set); S, H₀ with per-sequence SEs, Q and c by JVPs;
- H₀ˣ, Qˣ on state k−1's saved `xe`, `ye`; η* = num/den and the logged `eta_star`, `capped` of step k−1;
- a, a' and α on F from state k (`lam`, `lam_prior`, `m_minus`, `Q`), and the split ∇L_F·a_⊥ = ∇L_F·(a − a') + ∇L_F·(a' − c d_{k−1});
- records: cos_G(a, d_{k−1}), whether the basis of state k equals state k−1's, η, ρ̂.

**Reading rule** (per state, in this order):
1. S not resolved (|S| < 2 SE): "end slope unresolved".
2. |∇L_F·a_⊥| > |α|/2: "direction moved"; the larger of the two parts of its split is named (λ̂'s change, or the rest). The terms of S are still printed, and are not the cause of α's sign.
3. Otherwise "linked", and the term of Identity 1 that carries S is named: the one term X ∈ {N, C, R} with X/S > 1/2; if none, or more than one, "several" with all three printed. K is no outcome: it is zero at these states, and a nonzero K is a code failure (Verification).

Across states the table says whether arm 2's k = 60 differs in the link, in the carrier or only in the sign. Arms are not otherwise compared.

**Causes, in order (CHARTER per-step order).** Target: the step's scale was the order-1 optimum of 32 sequences, not of F (N, C). Estimator: λ̂'s average (a − a'). Truncation: R. Code: the replay and state checks below; K ≠ 0 (all five previous steps are uncapped). Path: none; one previous step is read and nothing is said about training.

## Verification (INVESTIGATE otherwise; no number is read)
- Both replays print REPLAY OK and SAVE OK.
- θ_k of the new states equals the BESTGAIN state's, relative difference ≤ 1e-6 (`BGPU1_STATE_MAX`).
- α reproduces DF82 at all five states, relative difference ≤ 1e-3 (`BGPU1_ALPHA_REPRO_MAX`).
- |θ_k − θ_{k−1} − η u_taken| ≤ 1e-3 |η u_taken| (float32 weights).
- η* from the recomputed num/den agrees with the logged `eta_star` to 1e-3; the logged `capped` is 0 at all five previous steps and |K| ≤ 1e-3 |H₀ˣ|.

## Predictions (written before the run; judgement, not theory)
- `BGPU1_STATE_MAX` in [0, 1e-6] and `BGPU1_ALPHA_REPRO_MAX` in [0, 1e-3] (85%).
- `BGPU1_LINKED_N`, the number of the five states read "linked": 3 to 5 (55%). Basis: the small logged η makes m⁻ nearly the old mean; the doubt is λ̂, whose average can act as a single reading (theory/THEORY.md Proposition 4.3).
- `BGPU1_SIGN_N`, the number of the five states where sign(α) = −sign(cS): 4 or 5 (70%).
- Carrier at the linked states with α < 0: N or C (60%), several (25%), R (15%).

PREDICT: bgpu1_read | BGPU1_STATE_MAX | 0 1e-6 | BGPRIOR.u1 contract, Predictions
PREDICT: bgpu1_read | BGPU1_ALPHA_REPRO_MAX | 0 1e-3 | BGPRIOR.u1 contract, Predictions
PREDICT: bgpu1_read | BGPU1_LINKED_N | 3 5 | BGPRIOR.u1 contract, Predictions
PREDICT: bgpu1_read | BGPU1_SIGN_N | 4 5 | BGPRIOR.u1 contract, Predictions

## Runs and cost
1. Code: `bench/bgpu1_read.py`, `bench/run_bgpu1.sh`; code audit and R-H1b trace (oh1.py's step, the save hook's `lam_prior`, `m_minus`, `u_taken`).
2. CPU smoke of both modes on cut sizes (`BG_SMOKE=1`), then `check_repro`.
3. The replay (about 10 min, 15 allowed):
RUN: bgpu1_replay | env YDEV=cuda YLOSS=ce YSEED=5 ./run_bgpu1.sh replay /pscratch/sd/c/cainslie/hn_logs/bso_BGPRIOR_u1
4. The read (about 3 min, 8 allowed):
RUN: bgpu1_read | env YDEV=cuda YLOSS=ce YSEED=5 ./run_bgpu1.sh read /pscratch/sd/c/cainslie/hn_logs/bso_BGPRIOR_u1

One GPU on the swarm's login GPU node, under 4 GB; no allocation, no Slurm. Flops: the replay repeats 400 steps of OH1 v4 (a measurement cost, not a design's).

## Done means
A fact records the five-state table (α, S and SE, N, C, R, K, c, ∇L_F·a_⊥ and its split, the outcome of the rule), with output paths and md5s, labelled 1 seed (5), CE, preliminary. The task's decision names what is studied next, or records "several" or "unresolved" and leaves the difference open. MSE, other seeds and the end loss are not read.

## Lookups
- Theory relied on: theory/THEORY.md §2.1, consequence for memory (L138; order 1, Gauss–Newton transport; used only for why a is near d_{k−1}); Theorem 3.2 (L248; needs Ŷ twice continuously differentiable on the segment, or one activation pattern for ReLU; describes the code's transport only, neither identity uses it); Proposition 4.3 (L340; ground for one prediction's doubt, nothing else); Proposition 5.12a item 1 (L675; exact; holds for a batch drawn independently of the weights' history, which F is: it is never trained on). New mathematics submitted: none as a separate file; Identities 1 and 2 are exact algebra proven above and need only L_F differentiable at θ_k and θ_{k−1}.
- Facts used: DF82 (prelim, stand-in, 1 seed); DF1 (prelim, stand-in, 1 seed; the same five states); DF3 (CE replay reproduced both arms exactly, `capped` 0 at the saved states; status explained).
- Assets reused (knowledge/ASSETS.md rows): L57, L58 (BESTGAIN CE states and replay logs); L216–L220 (the five state files, for `BGPU1_STATE_MAX`); L69 (reference trajectories `ce_s5_a1.json`, `ce_s5_a2.json`); L280 (`bso_BGPRIOR/align/`, DF82's values). Code: `bench/bestgain_save.py` unchanged; `bench/bgprior_align.py`'s F set and a; `bench/run_bgprior.sh`'s refusals.
- Produced: one fact with the five-state table (id assigned at closure). `$SCRATCH/hn_logs/bso_BGPRIOR_u1/states_ce/{a1,a2}/state_k<k>.pt` (a1: k = 59, 60, 99, 100, 299, 300; a2: k = 59, 60, 99, 100; θ, m⁻, λ̂ and its prior, basis, `u_taken`, `xe`, `ye`, step record), with the replay logs; `$SCRATCH/hn_logs/bso_BGPRIOR_u1/read/summary.json` (per state: the table's values and SEs) with the read log; `bench/bgpu1_read.py`, `bench/run_bgpu1.sh`.
- Tried before: closed/INDEX.md and closed/SUMMARY.md; active/ON_HOLD_2026-11-28.md: OH3 (measured-gain half sent to BGPRIOR; transport half waits on D6), OH5 (held until BGPRIOR is DONE); closed/INDEX.md OH1v5 (held until BGPRIOR is DONE) and CR56 (reopened, now CR56.r1); active: BGPRIOR (the parent; DF82 is its part 1), CR56.r1. What is different: no arm and no training; a one-step reading at saved states of the previous step's end slope, which DF82 and BGPRIOR did not read. It does not revive OH3, OH5 or OH1v5.
- Movement history checked: STATUS.json (no entry or history for BGPRIOR.u1; the parent entry BGPRIOR), records/closed/bgprior-align-CR56.json (stuck loop: no).
