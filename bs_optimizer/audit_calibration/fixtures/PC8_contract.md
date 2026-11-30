# Proposal P15 (rev 1): the exact bias correction of the clipped single-reading gain, for OH1 v4 (theory task, no GPU; active admin as proposer, 2026-11-29)
Status: rev 1, for the four audits. No GPU and no OH1 run: a derivation note and a seconds-long CPU check. Its output is a design constant for OH1 v4, which is written after P3's audited derivation (owner's hold, ON_HOLD:36).

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the batch best step (BEST_STEP §7, Theorem 10), whose information is the conditional mean of the reading with Theorem 12's gain χ_k. Stage: charter §3 stage 4 (design), the memory direction. A finalised design needs every constant derived (charter §5.4); this task derives the one constant of the gain correction.

## Decision (R-H00)
- **Next decision this changes:** which gain OH1 v4 uses on every weight-basis direction, and whether P3's item 1 still needs its χ = 0 case.
- **What is already exact.** ESTIMATORS E3 gives, exactly, the clipped single-reading estimate's mean and effective weight at true χ = 0: with the two-halves ς̂² (1 degree of freedom), E[χ̂] = 1 − 2/π ≈ 0.363 and w = 2/π ≈ 0.637; with Theorem 11's within-batch ς̂², E[χ̂] ≈ 0.151 and w ≈ 0.484. These are exact results, so the upward bias of pi1's gain where the true gain is 0 is known in closed form, and it can be removed exactly.
- **The corrected gain.** For the within-batch reading (OH1 v4 uses Theorem 11's ς̂², per E1):
  χ̃ = max(0, (χ̂ − 0.151)/(1 − 0.151)),
  which has E[χ̃] = 0 at χ = 0 and χ̃ = χ̂ = 1 at χ = 1. The same with 0.363 for the two-halves reading.
- **The options:**
  - (a) adopt χ̃ as OH1 v4's gain, as a derived constant (0.151), final;
  - (b) adopt the energy-weighted pool (`gain=pool`) with no correction, as ESTIMATORS E4's truncation.
- **Rule.** (a) is adopted if the CPU check reproduces E3's 0.151 to ±0.005 on 2e6 draws and the corrected χ̃ has |E[χ̃]| < 0.01 at χ = 0 and a bias in w below 0.05 for χ ∈ {0, 0.1, 0.3} (P3's precision); otherwise (b).
- **Precision that decision needs:** the bias of w below 0.05 where χ ≈ 0 (P3's stated precision).
- **Expected effort: small.** A note of about one page and a CPU check of seconds.
- **Stop condition:** the note in `theory/inbox/`, the check's table, and (a) or (b).

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: E3 (the χ = 0 values, exact); E1 (ς̂² unbiased from one batch, |B| − 1 degrees of freedom); Theorem 12.
  - Not given: the affine correction and its bias at χ > 0. Derived here (closed form at χ = 0; numerical at χ > 0 from the same model).
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - OH1-r3 step 1: mean χ̂ of pi1 0.41–0.58 across seeds (CE, arm 1); F5's pooled gain 0.046–0.224 (CE).
  - A corrected gain has never been run.
- **R-H0c, closed: NOT_DONE_BEFORE.** OH5 and OH3 are on hold and not touched; P3 derives item 1 at χ > 0, and P15 gives it the χ = 0 anchor in closed form.
- **So the task is:** a derivation, with a seconds-long check.

## Method
- **Derivation.** Under E3's model (one direction, innovation ν with E[ν²] = P⁻ + ς², ς̂² from the batch spread with |B| − 1 = 31 degrees of freedom, independent of ν), write χ̂ = max(0, 1 − ς̂²/ν²), and the affine map that sends E[χ̂ | χ = 0] to 0 and leaves χ = 1 fixed. At χ > 0, E[χ̃] and w are integrals over the same model; they are evaluated by quadrature.
- **CPU check** (`held/P15/check_e3.py`, new; login node, seconds; no allocation): 2e6 draws of (ν, ς̂²) at χ ∈ {0, 0.1, 0.3, 0.6}; E[χ̂], E[χ̃], w̃ = E[χ̃ν²]/E[ν²].
- **Truncations stated:** one scalar reading per direction; constant moments; no time averaging (pi1's averaging is not modelled; P3 item 1 covers it).

## Predictions (written before the check)
- **Theory admin:** in its note.
- **Proposer:**
  - E3 reproduced: 0.151 ± 0.002 and 0.484 ± 0.002 (95%);
  - E[χ̃] at χ = 0: 0.000 ± 0.002 (by construction); w̃ at χ = 0: 0.39 (the clip still passes large ν²), so the w criterion fails at χ = 0 unless the correction is applied to w instead of χ̂ (60%);
  - if the correction is applied in w (χ̃_w = max(0, (χ̂ − 0.484)/(1 − 0.484)) on the effective weight), w̃ < 0.05 at χ ∈ {0, 0.1, 0.3} (55%); the note gives both forms.

## Cost
- CPU only: 4 values of χ × 2e6 draws × 2 forms = 8e6 draws, about 3 s on a login node. One agent session for the note, then the theory admin's audit.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 11, 12 (§7); ESTIMATORS E1, E3, E4 (E3 at theory/ESTIMATORS.md line 20); DESIGN M3, M3a.
- **Facts used:** OH1-r3 step 1 (ACCOUNTS (4)); F5 (one seed, untuned rate).
- **Tried before:** pi1 (OH1-r3), pool (OH1-r3 diagnostic arm 9 ended at 1.3741 end/floor); no corrected gain.
- **What is different, and why it can change the answer:** the known bias is removed by a derived constant instead of being averaged down.
- **Movement history:** new item. Stuck loop: no.

## Labels on the result
- The constant 0.151 is labelled "derived (ESTIMATORS E3)"; the correction is final for OH1 v4 under (a).
- The check reproduces the formula; it does not measure the bench.

## Audit items for the note (R-H1, R-H3)
- The note states the model of E3 in full (one direction, Gaussian innovation, ς̂² independent of ν with 31 degrees of freedom) and derives the correction from it.
- The note gives the corrected gain in both forms (on χ̂ and on w) and the table of the check.
- The check script prints its seed, its draw count and the four values of χ; it is a login-node run of seconds, with no allocation.
- Gate: theory admin's audit of the note; no GPU gate is needed.
