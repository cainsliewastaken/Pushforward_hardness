# E9R.u1.m1: why SOAP's gradient-weighted displacement over its memory window is smaller than Muon's

Drafted by the theory expert's dispatcher fork (job 20261214-102555_E9R.u1.m1_draft_063b, HEAD a39bbeba). Opened by the miss `E9RU1_DLND_150` (`bs_optimizer/records/scores/e9ru1_mem.json`; `E9RU1_DLND_500` is the same miss). Derived from saved output: no run, no code change. Unaudited.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

Labels: 1 seed (5), CE, states θ_150 and θ_500, each arm on its own trajectory (published SOAP, published Muon), single problem (synthetic teacher-sequence bench), preliminary. The two optimizers are where the states come from; neither is a bar. The source run ended `INVESTIGATE`: SOAP's rows failed its Verification 2 (Σc_t g_t against the saved first moment: 0.00198 and 0.00204, limit 0.001).

## Decision (R-H00)
Next decision: whether E9R.u1's open question (why the range(G) projection takes more of SOAP's memory than of Muon's) spends a further run or derivation on the factor D̄, or takes D̄'s gap as set by the two memory windows and looks at the other factors.
Precision: the sign and rough size (to about 0.1 in the logarithm) of the window part and of the movement part at both states.
Effort: small (arithmetic on saved files; no run).
Stop: once both parts are given with both orderings.
Result: **D̄'s gap is the window.** No further run or derivation is owed on D̄.

## Needed? (R-H0a–c)
R-H0a theory: partly. D̄ is defined in the exact identity (bs_optimizer/theory/inbox/E9R.u1.md:24), and a memory of earlier gradients leaves range(G) because G's null directions move with θ (bs_optimizer/theory/THEORY.md:207). Neither gives D̄'s size for any optimizer.
R-H0b knowledge: partly. D̄ is measured at both states for both arms (bs_optimizer/active/gates/notes/E9R.u1_theory.md:19, bs_optimizer/active/gates/notes/E9R.u1_theory.md:20). Why the projection shares differ is recorded as unexplained (bs_optimizer/knowledge/SUMMARY.md:80). The split of D̄'s gap is in no record.
R-H0c closed: not tried.

## Definitions
At state k, age a = k+1−t for the calls t = 1..k. d_a = |θ_k − θ_{k−a}|/|θ_k| is the **net** displacement over the last a calls (q, k, v, o weights), g_a = |g_{k+1−a}| the block gradient norm, and β the memory decay. Then
$$\bar D(\beta,X)=\frac{\sum_{a=1}^{k}\beta^a g^X_a d^X_a}{\sum_{a=1}^{k}\beta^a g^X_a}$$
for the series of arm X (SOAP's sum also sets the weight at t = 1 to zero, as published soap.py does). D̄_SOAP = D̄(0.9, SOAP) and D̄_Muon = D̄(0.95, Muon): the run's c_t are β^a times a constant that cancels **[exact]**. So
$$\ln\bar D_S-\ln\bar D_M=\underbrace{\ln\frac{\bar D(0.9,X)}{\bar D(0.95,X)}}_{\text{window}}+\underbrace{\ln\frac{\bar D(\cdot,S)}{\bar D(\cdot,M)}}_{\text{movement}}\qquad\text{[exact, telescoping]}$$
in two orderings: (i) X = S, movement taken at 0.95; (ii) X = M, movement taken at 0.9. Both are given, and their average.

**Sources.** `results.json` (md5 6c7acfd83152a963d9eddbad10efc323) holds d_a and D̄ but not g_a. g_a and the single steps are from the rows the same run saved, `replay_soap.pt` (md5 e7be0973c85e082c74ea6b91b8b6b2ec) and `replay_muon.pt` (md5 f6cb7f426e7db503fb4828e22f0f2020), all in `$SCRATCH/hn_logs/bso_E9Ru1/mem/`. Read on a login-node CPU. The recomputed d_a agree with the saved ones to 6e-8 relative, T and D̄ to 1e-8.

## The numbers
| k | D̄(0.9,S) = D̄_S | D̄(0.95,S) | D̄(0.9,M) | D̄(0.95,M) = D̄_M |
|---|---|---|---|---|
| 150 | 0.21382 | 0.33807 | 0.15412 | 0.26355 |
| 500 | 0.045893 | 0.080170 | 0.028119 | 0.052256 |

| k | ln D̄_S − ln D̄_M | window (i), (ii), mean | movement (i), (ii), mean |
|---|---|---|---|
| 150 | −0.209 | −0.458, −0.537, **−0.497** | +0.249, +0.327, **+0.288** |
| 500 | −0.130 | −0.558, −0.620, **−0.589** | +0.428, +0.490, **+0.459** |

The weighted mean age (β^a g_a) is 10.1 and 10.0 calls for SOAP at 0.9, and 20.3 and 20.3 for Muon at 0.95.

Within the movement part, the gradient-norm profile g_a moves ln D̄ by at most 0.018 at either decay and state; the rest is d_a (+0.26 to +0.35 at 150, +0.44 to +0.49 at 500).

d_a = a × (mean single step over the last a calls) × (straightness d_a/path). SOAP over Muon:

| k | a | d ratio | mean-step ratio | straightness S, M |
|---|---|---|---|---|
| 150 | 1 | 1.36 | 1.36 | 1, 1 |
| 150 | 10 | 1.49 | 1.32 | 0.83, 0.73 |
| 150 | 20 | 1.38 | 1.33 | 0.68, 0.65 |
| 150 | 40 | 1.21 | 1.30 | 0.50, 0.54 |
| 500 | 1 | 1.51 | 1.51 | 1, 1 |
| 500 | 10 | 1.68 | 1.46 | 0.86, 0.74 |
| 500 | 20 | 1.62 | 1.45 | 0.74, 0.66 |
| 500 | 40 | 1.51 | 1.43 | 0.58, 0.55 |

## Answer
1. **The judgement's basis about movement holds.** SOAP moves the block's weights further per call than Muon at both states (single step 1.36× and 1.51×), and its net displacement is larger at every age from 1 to 60 (1.11–1.53× at 150, 1.45–1.69× at 500).
2. **The window outweighs it.** SOAP's weights (β = 0.9) sit at half the mean age of Muon's (β = 0.95). Since d_a grows with a, the shorter window lowers D̄ by 0.50 and 0.59 in the logarithm, against +0.29 and +0.46 from movement. The sum is the measured −0.21 and −0.13, opposite in sign to the predicted [0.2, 1.5].
3. So the miss is one of weighing two effects of opposite sign, both of which the basis named; it put a sign on their sum without computing either. D̄_SOAP < D̄_Muon is not evidence that SOAP's step is the smaller one.

## Truncations and limits
- An accounting split, not an intervention: D̄(0.95,S) is SOAP's trajectory read with a longer window. A run whose memory has another decay would move differently, so nothing here says what D̄ or the null share would be under that decay.
- The two orderings differ by 0.06–0.08, well under either part.
- SOAP's rows failed Verification 2 at about 0.2%. D̄ is built from the replay's θ and g and the formula for c_t, not from the saved first moment, and θ_150, θ_500 of the replay match the saved states exactly (results.json, v1: 0.0). The cause of the 0.2% is not known.
- 1 seed, two states, one block, one problem.
- D̄ is one of five factors. At these states the others do not have small log-gaps (1/C_g and C_n are each larger than D̄'s), and E9R.u1 has no end state, so this note says nothing about why s differs.

## What stays open
**[open]**: why SOAP's single step on these weights is 1.36–1.51× Muon's (published rates and schedules differ, and no theory here ties the step length to the preconditioner); why s differs (E9R.u1).

Revive: (T1) a signed design contract sets a memory decay from D̄ or from the null share; then D̄ needs a run at that decay. (T2) E9R.u1's verification is repaired and its rows change D̄ by more than 0.1 in the logarithm.

## Merge text for THEORY.md
None. The split is an identity on measured series, not a statement about training.

## Done means
This note is signed; the task closes as decided from saved output; no run and no prediction is owed.

## Lookups
`bs_optimizer/bench/e9ru1_mem.py` (definitions of c_t, d_t, D̄); `bs_optimizer/theory/inbox/E9R.u1.md`; `bs_optimizer/records/scores/e9ru1_mem.json`; `$SCRATCH/hn_logs/bso_E9Ru1/mem/log.txt` (ROW lines 27, 45, 63, 81).
