# BGPRIOR.u2.u1: why did the previous step end on the side of F's line minimum that it did, on cross-entropy and on squared error? (contract draft, derivation and saved output, no run, 2026-12-14)

Drafted by a dispatcher fork of the theory expert (job 20261214-125714_BGPRIOR.u2.u1_draft_1c86). Opened by `bs_optimizer/records/facts/bgpu1_read.json`, difference 3. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Premise (R-H0p). Every quantity is a slope or a curvature at a saved state, on a finite set of sequences. F's gradient stands in for the full-data gradient. A cap is an estimate ρ̂ of ρ(u). Each approximation is labelled where used. Nothing here is a statement about the best step, R or training.

## Decision (R-H00)
DECISION: whether any next design item on the previous step's scale is specific to a loss, that is whether the side on which the step ended (past or short of F's line minimum) is fixed by the state or by the one set of sequences the step read.
- Precision: per state, the fraction π of draws of those sequences that end on the observed side, well enough to tell it from 0.9.
- Effort: **small**. Arithmetic on two saved read summaries; no run, no code, no GPU.
- Stop condition: each state marked "draw", "cap", "state" or "indeterminate" by the rule below; MSE k = 300 waits for BGPRIOR.u2's read.

## Needed? (R-H0a–c)
R-H0a theory: partly. A batch read at weights and along a direction that do not depend on it is unbiased (theory/THEORY.md Lemma 3.5(1), L293). Which side of the line minimum one draw of the scale lands on is not derived.
R-H0b knowledge: partly. knowledge/facts/DF115.md L13–L25 has H₀, Q, S and their SEs on CE, and knowledge/facts/DF97.md L10 has α at the MSE states. No fact gives the side's frequency over draws, and H₀ and Q on MSE are saved nowhere.
R-H0c closed: not_tried. No closed item read it (closed/INDEX.md L30, CR56, reads the carried memory, not the step's scale).

## The question as an identity [exact]
Let u be the direction of step k−1, ℓ(η) := L_F(θ_{k−1} + ηu), η_obs > 0 the scale applied, d = η_obs u, S = ∇L_F(θ_k)·d and H₀ = ∇L_F(θ_{k−1})·d. Write t = η/η_obs. Then ℓ'(t) in units of d is H₀ at t = 0 and S at t = 1. If ℓ' has one sign change t† (the line's first minimum), then S > 0 iff 1 > t†. The step rule is t̂ = min(−â/b̂, c), with â, b̂ the slope and curvature on 32 sequences and c the cap. So the side is decided by where t†, the cap and the law of −â/b̂ sit.

**Stand-ins used.** t† = H₀/(H₀ − S), the secant of the two exact end slopes **[truncation: ℓ' linear between them; extrapolated at a2 k = 60, where S < 0]**. The law of −â/b̂ is normal with mean t_F = −H₀/Q and SD σ = √(2048/32)·SE(H₀)/Q **[normal approximation; per-sequence variance on the step's sequences taken equal to F's; denominator held at Q]**. The denominator's own relative SD at 32 sequences is 0.028 (from Q's SE), so the ratio's bias is at most about 0.028² + 0.028·0.45 ≈ 0.014 of the step **[second-order delta method, |correlation| ≤ 1]**.

## Cross-entropy: what the saved output says
From `$SCRATCH/hn_logs/bso_BGPRIOR_u1/read/summary.json` (md5 b3e69330ff1711d244abae997d799439), computed in this draft on the login node:

| state | observed side | t† | t_F | σ | P(past) | π (observed side) | cap / η_obs |
|---|---|---|---|---|---|---|---|
| a1 k60 | past | 0.757 | 0.799 | 0.242 | 0.57 | 0.57 | 2.33 |
| a1 k100 | past | 0.455 | 0.493 | 0.204 | 0.575 | 0.575 | 2.36 |
| a1 k300 | past | 0.867 | 0.871 | 0.385 | 0.50 | 0.50 | 5.55 |
| a2 k60 | short | 1.160 | 1.060 | 0.277 | 0.36 | 0.64 | 1.73 |
| a2 k100 | past | 0.684 | 0.624 | 0.438 | 0.45 | 0.45 | 2.36 |

**Reading rule** (per state): π ≥ 0.9 "state" (the rule lands there on nearly every draw: the cap if c ≤ t†, else name |t_F − t†| or the ratio's bias); π ≤ 0.75 "draw"; between, "indeterminate". The rule was written after the CE values were seen; they are far from 0.9, so its placement does not decide them.

**Outcome: "draw" at all five.** The side is not a property of these states: a redraw of the 32 sequences would land either way (π 0.45–0.64). |t_F − t†| ≤ 0.10 against σ 0.20–0.44, and the ratio's bias is about 0.014. To reach π = 0.9 the mean would have to sit 1.28σ (0.26–0.56 of the step) from t†.

**Two remarks.**
- The arms read the same 32 sequences at k = 60 and at k = 100 (theory/inbox/BGPRIOR.u1.u1.md, item 3; unaudited), so the five states are not five independent trials, and "four past of five" carries no evidence of a side.
- BGPRIOR.u1.u1 item 4 has E[N] > 0 (the noisy reading also sets the length it is weighted by). That is a mean of magnitudes. It does not make "past" frequent: P(past) here is 0.36–0.575.

The one unusual draw is a1 k = 100: the observed t = 1 lies 2.5σ above t_F. It does not change that state's π.

## Squared error
**MSE a1 k = 100: the cap [exact given the code, one first minimum assumed beyond η_obs].** The step is short (S = −0.47; theory/inbox/BGPRIOR.u2.md L26, identity on DF97's α) and was cut: `capped` = 1, η = 0.0090966 against η* = 0.0126504 (`$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s5_a1.json`, md5 a0bf2041cd0c170d2de88d482634c52c, record k = 99). The cap is the root test on the pool plus the step's sequences, and here the pool sets it (ρ̂₃₂ = 0.00910572 for both pool plus step set and pool alone; 0.0175 for the step set alone). Adding any other 32 sequences to the same pool can raise the series norms and not lower them, so every redraw's cap is at most the realised one. Hence every redraw ends short: π = 1. Outcome **"cap"**. This is the rule working as intended to the precision of ρ̂: F's line minimum along u lies beyond the estimated edge of R, and the cap is part of the target (theory/THEORY.md §6, Theorem 6.1, L836). No scale item follows.

**MSE a1 k = 300: open.** The step is short (S = −0.0146) and uncapped. H₀ and Q there are read by BGPRIOR.u2 and saved nowhere yet. The same three numbers (t† = H₀/(H₀ − S), t_F = −H₀/Q, σ = 8·SE(H₀)/Q, with BGPRIOR.u2's squared-error Q) and the same rule give its outcome. Judgement, written before that read: "draw", π in [0.25, 0.75] (70%).

OWED: apply this contract's rule to MSE a1 k = 300 from bgpu2_read's summary and record it with BGPRIOR.u2's fact | theory | none

## Answer to the task's question
On CE the sign is the draw's, at every state read. On MSE k = 100 it is the cap's. So the "downhill on MSE, uphill on CE" split (the sign of α is −S, BGPRIOR.u2's identity) is not shown to be a property of either loss. No loss-specific design item follows from the sign. A scale item, if one is drafted, is about the noise of a 32-sequence numerator (BGPRIOR.u1.u1), on either loss.

**Not answered.** MSE k = 300 until the read above; other states, seeds and arms (MSE arm 2); the tail of the 32-sequence mean (no per-sequence values are saved); arm 2's k = 60 remainder as such (BGPRIOR.u1.u2); whether any change of the scale lowers a later loss.

## Done means
A fact records the CE table, the MSE k = 100 cap argument and the owed MSE k = 300 row, labelled 1 seed (5), preliminary, derivation on saved output, with the two paths and md5s above. No prediction line: nothing is run. It opens again if (T1) BGPRIOR.u2's read gives π ≥ 0.9 at MSE k = 300 without a cap, or finds a state where ℓ' changes sign more than once below t = 1; or (T2) a design contract claims a loss-specific side of the previous step.

## Lookups
- Theory relied on: theory/THEORY.md Lemma 3.4(1) (L288), Lemma 3.5(1) (L293), Theorem 6.1 (L836). New mathematics: the side identity and the cap argument, both proven above.
- Facts used: DF115 (preliminary, 1 seed), DF97 (preliminary, 1 seed).
- Assets reused: `bso_BGPRIOR_u1/read/summary.json`, `bso_OH1_v4_mse/mse_s5_a1.json` (paths and md5s above). Produced: none.
- Tried before: closed/INDEX.md and closed/SUMMARY.md (CR56 only, different object). Active: BGPRIOR.u1.u1 reads noise against bias of the slope reading (CE); its unbiasedness is used here in the same form and its items are not repeated. BGPRIOR.u1.u2 reads the a2 k = 60 remainder. BGPRIOR.u2 reads the carrier on MSE; this contract adds no run to it.
- Movement history checked: no earlier BGPRIOR.u2.u1 record under records/pipeline/ (stuck loop: no).
