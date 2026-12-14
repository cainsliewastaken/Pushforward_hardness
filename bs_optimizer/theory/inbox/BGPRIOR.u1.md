# BGPRIOR.u1: why is the carried prior uphill on fresh data at four of the five OH1 v4 CE states and downhill at arm 2's k = 60? (contract draft, 2026-12-14)

Drafted by the theory expert (job 20261214-055725_BGPRIOR.u1_draft_d6e8). Opened by `bs_optimizer/records/facts/bgprior_align.json`, difference 1. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Premise (R-H0p). Every quantity is a slope or a curvature at a saved state, on a finite set of sequences. F's gradient stands in for the full-data gradient. The curvature terms are order 1 (R dropped, kernel at θ): a truncation, and the remainder is one of the terms read. A cap is an estimate ρ̂ of ρ(u). Nothing here is a statement about the best step, R or training.

## Decision (R-H00)
DECISION: what made the sign of α (DF82), and so what the next design item on the carried prior is: the previous step's scale (its slope estimate, its curvature estimate, its order, or its cap), or the direction G̃⁺m⁻ having moved away from the previous step (the operator's average λ̂, the basis, the transport). D4, D6 and DERIV S2 read it.
- Precision: per state, one term carrying more than half of the end slope S, or "several"; the link between α and S to a factor of 2; S resolved at 2 SE over F.
- Effort: **small**. One replay of the two arms by the existing state saver (412 s + 110 s measured), one short read script, one wrapper; login-node GPU, unbilled.
- Stop condition: the per-state table at the five states (CE a1 k = 60, 100, 300; a2 k = 60, 100), each with one outcome of the reading rule; or INVESTIGATE.

## Needed? (R-H0a–c)
R-H0a theory: partly. The end slope of a step, on a fresh batch, is the derivative of the line loss at the applied scale (theory/THEORY.md Proposition 5.12a item 1, L675), and a partial step carries part of the old mean (L138). The theory gives the identities below. It gives neither their terms' sizes nor their signs at a state.
R-H0b knowledge: partly. DF82 has α and its SE at the five states (knowledge/facts/DF82.md L8); why its sign differs is the open difference (records/facts/bgprior_align.json, difference 1). The previous step, its end slope and the terms are saved nowhere: the BESTGAIN states hold step k only, and the run's step records are every 10 steps.
R-H0c closed: not_tried. CR56 (closed/INDEX.md L30, on hold until BGPRIOR is DONE) reads the prior's alignment on the batches that built m⁻, and the transported prior against the carried one. Neither is read here and CR56 is not revived.

## What is exact (the reason this can be answered)
OH1 v4's step is d_{k−1} = η u_{k−1}, u_{k−1} = −G̃⁺m_{k−1} (G̃ diagonal in SOAP's basis, value λ̂). η = num/den is the order-1 line optimum on the step's 32 `xsep` sequences (`bench/oh1.py` L1031–L1070; c = 1, no decay, `ashr` 0), cut at 0.999 ρ̂ when it exceeds it. `xsep` is never trained on.

**Identity 1 (the end slope).** With S := ∇L_F(θ_k)·d_{k−1}, H₀ := ∇L_F(θ_{k−1})·d_{k−1}, Q := d_{k−1}ᵀG_F(θ_{k−1})d_{k−1}, and H₀ˣ, Qˣ the same on `xsep`:
$$S=\underbrace{(H_0-H_0^x)}_{N:\ \text{slope estimate}}+\underbrace{(Q-Q^x)}_{C:\ \text{curvature estimate}}+\underbrace{(S-H_0-Q)}_{R:\ \text{order above 1}}+\underbrace{(H_0^x+Q^x)}_{K:\ \text{cap}} .$$
An uncapped step has K = 0, because η = num/den makes H₀ˣ + Qˣ = 0. A step cut short by the cap (den > 0, 0 < η < num/den) has K < 0, which alone leaves the end point downhill. *Proof:* the four terms sum to S; H₀ˣ = −η·num and Qˣ = η²·den. ∎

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
3. Otherwise "linked", and the term of Identity 1 that carries S is named: the one term X ∈ {N, C, R, K} with X/S > 1/2; if none, or more than one, "several" with all four printed.

Across states the table says whether arm 2's k = 60 differs in the link, in the carrier or only in the sign. Arms are not otherwise compared.

**Causes, in order (CHARTER per-step order).** Target: the step's scale was the order-1 optimum of 32 sequences, not of F (N, C). Estimator: λ̂'s average (a − a'). Truncation: R. Code: the replay and state checks below; K ≠ 0 on an uncapped step. Path: none; one previous step is read and nothing is said about training.

## Verification (INVESTIGATE otherwise; no number is read)
- Both replays print REPLAY OK and SAVE OK.
- θ_k of the new states equals the BESTGAIN state's, relative difference ≤ 1e-6 (`BGPU1_STATE_MAX`).
- α reproduces DF82 at all five states, relative difference ≤ 1e-3 (`BGPU1_ALPHA_REPRO_MAX`).
- |θ_k − θ_{k−1} − η u_taken| ≤ 1e-3 |η u_taken| (float32 weights).
- η* from the recomputed num/den agrees with the logged `eta_star` to 1e-3; on uncapped steps |K| ≤ 1e-3 |H₀ˣ|.

## Predictions (written before the run; judgement, not theory)
- `BGPU1_STATE_MAX` in [0, 1e-6] and `BGPU1_ALPHA_REPRO_MAX` in [0, 1e-3] (85%).
- `BGPU1_LINKED_N`, the number of the five states read "linked": 3 to 5 (55%). Basis: the small logged η makes m⁻ nearly the old mean; the doubt is λ̂, whose average can act as a single reading (theory/THEORY.md Proposition 4.3).
- `BGPU1_SIGN_N`, the number of the five states where sign(α) = −sign(cS): 4 or 5 (70%).
- Carrier at the linked states with α < 0: N or C (60%), several (25%), R (15%). At arm 2's k = 60: K < 0 if step 59 was capped (not known: the cap counter rose by one over steps 51–60).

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
Theory: §2.1 (L138), Theorem 3.2, Proposition 4.3, Proposition 5.12a. Facts: DF82, DF1. Reused: `bestgain_save.py`, `bgprior_align.py`'s F set and a, the BESTGAIN states. Closed: CR56 (on hold, not revived).
