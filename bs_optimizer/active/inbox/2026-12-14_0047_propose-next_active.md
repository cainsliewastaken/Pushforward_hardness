# CAPEST contract (draft): should CE design caps use the linearised estimate (about 3F) in place of the order-K root test (72–106F)?

Author: active role (draft job 20261214-005226_CAPEST_draft_a146; HEAD 3101576). Unaudited. No training, no GPU, no new code in the tree. One CPU readout of saved P1 points (seconds).

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
The cap stays the edge of R. The question is only which estimate of ρ(u) a design computes, and its cost. 1/r_lin is a computed estimate, not an input radius.

## Decision (R-H00)
- **Next decision:** for CE, which cap estimator the next design contracts carry, per direction family, and the c_R that DERIV S4 puts in those candidates' totals. Signed contracts are not re-opened.
- **Precision:** the owner's factor 2 on ρ, either way, at every point read (CHARTER L380; P1's rule). No rounding: a ratio of 2.036 is outside.
- **Effort: small.** One CPU readout of 80 saved records, one note, its audits.
- **Size** [count] (THEORY.md §5.11b, per-candidate totals): D3 at β_I = 1 and K = 32 is 116.47F, of which 106.33F is the cap; with 3F it is 13.14F, and 10.14F if the rates come from row 3's jvp. At the signed 48F numerator: 161.47F against 58.14F.

## Needed? (R-H0)
- **R-H0a theory: partly.** Proposition 6.2: the cap's precision matters only where the step reaches it, and R is computed to the precision the binding steps need. Row 5b counts the linearised estimate at 3F and says its validity is not decided there (F21). The theory gives no error bound for 1/r_lin (§2.7 rates are truncations).
- **R-H0b knowledge: partly.** F21 (1 seed, preliminary), r_lin over the order-32 pool-and-batch estimate: CE, 40 points, median 1.158, max 2.036, 1 outside [1/2, 2]; MSE SOAP step 2 of 20 out; MSE Gauss–Newton direction 9 of 20 out, max 28.15. F21 gives CE for both directions together, so which direction holds the one CE point is not recorded. The saved points hold it (ASSETS: `bso_P1_rough/`).
- **R-H0c closed: tried.** P1 measured r_lin and excluded it from its choice: `closed/SUMMARY.md` L36 forbids the linearised, batch-only estimate as R, as a cap or as a constraint [F8, OH1, OH6], and P1 said adoption needs a reopening under closed/. This file asks for that narrowing. **What is new** (R-H14): the line rests on F8 (an MSE step 26× past the estimate still lowered the loss). F21 is the first measurement of its ratio to the order-32 estimate, per state and per loss. F8 is on MSE; nothing here changes the line for MSE.

## What the facts already decide
- CE, both directions pooled: r_lin is **not** within factor 2 at every point (1 of 40, 2.036). Adoption for every CE direction is refused on F21 as recorded.
- MSE: refused (11 of 40 out). Root test stays.
- Open: with 1 point out of 40, exactly one of the two CE directions has all 20 points inside. If that is SOAP's step, designs that step along SOAP's direction (D3) could carry r_lin.

## Run: CAPEST_split (CPU, reads saved records only)
From `$SCRATCH/hn_logs/bso_P1_rough/{ce,mse}/points.jsonl` (40 records each), written to `$SCRATCH/hn_logs/bso_CAPEST/split.txt`. Per loss and direction: n, median, min, max of ratio.rlin, counts below 1/2 and above 2; the same for ratio.k24; each r_lin point outside, with state, j, ratio, 1/r_lin and ρ̂32; and the count of points where 1/r_lin and ρ̂32 disagree on whether the unit step is inside (one is above 1, the other not).
The author has seen two records of the CE file (state 10, SOAP's step, j = 10 and 11), not the split.

## Rule (fixed before the readout)
- **Check:** pooled CE r_lin reproduces F21 (median 1.158, max 2.036, 1 out of 40). If not, stop: INVESTIGATE, no decision.
- **A (narrow adoption):** CE, SOAP's step: all 20 ratios in [1/2, 2] → CE designs whose direction is SOAP's step carry r_lin (c_R = 3F, or 0 extra where the rates are taken from a jvp the step already makes, once code does that). Every other direction keeps the root test.
- **B (keep):** CE, SOAP's step has a point outside → r_lin is not adopted; the root test stays. F21's batch k24 (72F, 0 of 40 out on CE) is the cheaper root-test option already recorded.
- The disagreement count at the unit step is printed, not a decision term: designs scale their steps.
- A Gauss–Newton pass with SOAP failing is B for SOAP-direction designs; no current design steps along the batch CG direction F21 read, so nothing is adopted from it.

PREDICT: CAPEST_split | soap_ce_out | 0..0
This rests on facts only (F21: on MSE the Gauss–Newton direction overstates far more than SOAP's step, 28.15 against 2.145). MSE SOAP's 2 of 20 out means it can miss. The theory does not decide it.

## Limits to be written into any A verdict
- One seed (5), one CE rate (0.025), published SOAP states k ∈ {10, 50, 150, 300, 500}, 4 batches each. Preliminary.
- SOAP's step only. A design that changes the memory rule or the basis was not measured.
- r_lin is batch-only and can overstate ρ (all F21 outs were above 2). A step under this cap is classified "left R or unclassified", never "inside".
- A design that adopts it prints a root-test check at stated steps as a diagnostic outside its step cost; a ratio beyond 2× there returns that design to the root test.
- The object is `bench/series.py` `taylor(.., 1)`'s max rate, read in `bench/p1_rough.py` L404–409: tanh and LayerNorm rates are truncations (inputs linearised), the softmax term is a one-sided rate bound (`series.py` L3–7).

## Lookups (WORKER_GUIDE §4)
- Theory: THEORY.md §2.7 (rates), §5.11b rows 4, 5, 5b and per-candidate totals, Proposition 6.2, Theorem 6.1.
- Facts: F21 (measured), F8 (basis of the closed line), F12, F15; KG3 (the root test's own error at edge points is not validated, so ρ̂32 is an estimate and every ratio is relative to it).
- Tried: P1 rev 12.2 (excluded r_lin by the closed line); closed/ C9, C10, A1-T-rootlin (on hold; its revive conditions are about R itself on MSE, not met and not asked here).
- Movement history: CAPEST is new; no earlier move (R-H14).

PROPOSE: contract | CAPEST | decide whether CE design caps use the linearised radius estimate (about 3F) in place of the order-K root test (72-106F), from F21 and closed/SUMMARY L36; no run | bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md
(Note to the line above: "no run" meant no training and no GPU; the CPU readout CAPEST_split is the one run.)
