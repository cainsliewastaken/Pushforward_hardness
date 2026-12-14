# BGPRIOR.u1.u1: is the gap between the previous step's 32-sequence slope reading and F's a bias or sampling noise? (contract draft, derivation and saved output, no run, 2026-12-14)

Drafted by a dispatcher fork of the theory expert (job 20261214-125714_BGPRIOR.u1.u1_draft_e37a). Opened by `bs_optimizer/records/facts/bgpu1_read.json`, difference 1. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Premise (R-H0p). Every quantity is a slope or a curvature at a saved state, on a finite set of sequences. F's gradient stands in for the full-data gradient. The curvature terms are order 1 (R dropped, kernel at θ), a truncation. Nothing here is a statement about the best step, R or training.

## Decision (R-H00)
DECISION: whether the next design item on the carried prior's previous-step scale corrects the estimator of the slope reading (a bias) or deals with its sampling noise.
- Precision: whether the reading's expectation differs from the full-data slope (yes or no); its noise SD at each state to a factor of 2.
- Effort: **small**. A derivation and one saved summary; no run, no code, no GPU.
- Stop condition: the audited statement below, or a code path by which u_t depends on step t's own `xsep` sequences (then it is BLOCKED and re-drafted as a measurement).

## Needed? (R-H0a–c)
R-H0a theory: answered. A batch read at weights and along a direction that do not depend on it is unbiased, and its variance is the per-sequence variance over the number of sequences (theory/THEORY.md Lemma 3.4(1), L288; Lemma 3.5(1), L294). The step's `xsep` sequences are such a batch (the code lines below).
R-H0b knowledge: partly. knowledge/facts/DF115.md L13–L25 has H₀, N and the states; it says the cause of the gap is not read (L31). The SE of a 32-sequence reading follows from the saved H₀ SE.
R-H0c closed: not_tried. The closed review of DF115 kept CR56 closed and lists this question as a separate one (records/closed/bgpu1-read-CR56.json).

## The answer
**1. The slope reading is not biased [exact, given the code].** Let a_F := ∇L_F(θ_{k−1})·u and a_x the same slope on the step's 32 `xsep` sequences, u the step's direction. `xsep` is drawn at each step from its own generator (seed 7070 + seed; `bench/oh1.py` L864, L956) by the same `ys.draw` as F, and no step trains on it. u does not read it: ppool's gain uses the window of steps before this one and takes this step's per-sequence gradients only after use (L344–L346, L538–L539); the fixed-gain arm does not use them; λ̂ is read on the training batch (L931, L492); the basis is refreshed after the direction (L579). So E[a_x | θ_{k−1}, u] is the data's slope, and a_F is another unbiased reading of it, on 2048 independent sequences. The difference a_x − a_F has mean zero. (F was drawn with TF32 off, the training streams with it on; the difference is at rounding level and is not measured.)

**2. Its size [plug-in: the per-sequence variance is F's].** SE(N) = SE(H₀)·√(2048/32 + 1), with SE(H₀) from `bso_BGPRIOR_u1/read/summary.json`:

| state | N = H₀ − H₀ˣ | SE(N) at 32 sequences | N / SE(N) | SE(N)/\|H₀\| (the scale's relative noise) | C/Q |
|---|---|---|---|---|---|
| a1 k60 | 0.00351028 | 0.00506 | +0.69 | 0.31 | 0.031 |
| a1 k100 | 0.0156267 | 0.00627 | +2.49 | 0.42 | −0.007 |
| a1 k300 | 0.000704521 | 0.00305 | +0.23 | 0.45 | 0.040 |
| a2 k60 | −0.000614403 | 0.00426 | −0.14 | 0.26 | −0.020 |
| a2 k100 | 0.00221763 | 0.00265 | +0.84 | 0.71 | 0.006 |

**3. Three draws, not five.** Both arms use the same generator, so at k = 60 and at k = 100 they read the step on the same 32 sequences (the saved `xsep_hashes` of the states at k = 59 and at k = 99 are equal between arms; checked in this draft, login node, read only). The five states hold three independent draws (steps 59, 99, 299). The "past at four of five" count is not five trials. The largest reading, 2.49 SE at step 99 (arm 1), has normal two-sided probability about 0.013, about 0.04 over three draws **[normal approximation; the tail of the 32-sequence mean is not measured]**. It does not bear on item 1, which is an expectation.

**4. Why "past" is nevertheless expected on average [model: order-1 line, curvature q = Q_F/η² not random].** The step is η = −a_x/q. With e := a_x − a_F, N = η(a_F − a_x) = −ηe: the same reading that carries the error sets the length it is weighted by, so E[N | u] = Var(e)/q > 0, although E[e] = 0. It is the noisy-numerator term of Theorem 4.10 item 6 (theory/THEORY.md L438). In units of the line: the noise of the numerator costs, in expectation, the fraction (SE(N)/H₀)² = 0.09, 0.17, 0.20, 0.07, 0.50 of the order-1 decrease along u at the five states. These fractions use the realized H₀ and are a size estimate only (factor 2 at best). The curvature reading is on the same 32 sequences; its error is small here (|C/Q| ≤ 0.040), and the bias of the ratio num/den is not derived (theory/THEORY.md Proposition 5.12, L711).

**Conclusion.** The 32-sequence slope reading differs from F's by sampling noise; there is no bias of the reading to correct. A next design item on the previous step's scale deals with the variance of its numerator (the number of sequences, or how much of a noisy numerator the step takes) or with nothing. This contract proposes neither.

**Not answered.** MSE (BGPRIOR.u2 reads N there; this argument gives its mean and SE the same way); arm 2's k = 60 remainder (BGPRIOR.u1.u2); why the carried prior has its sign on either loss beyond the previous step (BGPRIOR.u2.u1); whether less noise at this step lowers any later loss.

## Done means
A fact records items 1–4 with the table, labelled 1 seed (5), CE, preliminary, derivation on saved output, with the path and md5 of the summary (b3e69330ff1711d244abae997d799439) and `bench/oh1.py` md5 d627076db8f03065de14cd7fd4dc7c65. No prediction line: nothing is run. It opens again if a design reads its scale on sequences some step trains on, or lets u depend on the step's own `xsep`.

## Lookups
- Theory relied on: theory/THEORY.md Lemma 3.4(1) (L288), Lemma 3.5(1) and (3) (L294, L296), Theorem 4.10 item 6 (L438), Proposition 5.12 (L711). New mathematics: item 4's E[N | u] = Var(e)/q, two lines above, under the stated model.
- Facts used: DF115 (preliminary, 1 seed), DF105 (the states at k−1, preliminary, 1 seed).
- Assets reused (knowledge/ASSETS.md): L448 (`bso_BGPRIOR_u1/read/summary.json`); L402–L403 (the states, for the `xsep_hashes`). Produced: none.
- Tried before: closed/INDEX.md and closed/SUMMARY.md (CR56, L30 of INDEX, reads the carried memory on its own batches, not the step's scale); active BGPRIOR, BGPRIOR.u2, CR56.r1: none reads noise against bias of the previous step's reading. BGPRIOR.u1's Method named the target (32 sequences, not F) as the first cause (theory/inbox/BGPRIOR.u1.md).
- Movement history checked: no earlier BGPRIOR.u1.u1 record under records/pipeline/ (stuck loop: no).
