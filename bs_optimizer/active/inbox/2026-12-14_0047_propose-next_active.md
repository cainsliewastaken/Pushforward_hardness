# CAPEST contract: should CE design caps use the linearised estimate (about 3F) in place of the order-K root test (72–106F)?

Author: active role (draft job 20261214-005226_CAPEST_draft_a146; revision job 20261214-033035_CAPEST_revise_6095, HEAD 2684b2b). No run, no training, no GPU, no code. The decision is read from P1's saved output.

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
The cap stays the edge of R. The question is only which estimate of ρ(u) a design computes, and its cost. 1/r_lin is a computed estimate, not an input radius.

## Decision (R-H00)
- **Next decision:** for CE, which cap estimator the next design contracts carry, per direction family, and the c_R that DERIV S4 puts in those candidates' totals. Signed contracts are not re-opened.
- **Precision:** the owner's factor 2 on ρ, either way, at every point read (CHARTER L380; P1's rule). No rounding: a ratio of 2.036 is outside.
- **Effort: small.** One note on saved output and its audits.
- **Size** [count] (arithmetic from the THEORY.md §5.11b formula at S = 4.136): D3 at β_I = 1 and K = 32 is 116.47F, of which 106.33F is the cap; with 3F it is 13.14F, and 10.14F if the rates come from row 3's jvp. At the signed 48F numerator: 161.47F against 58.14F.

## Needed? (R-H0)
- **R-H0a theory: partly.** Proposition 6.2: the cap's precision matters only where the step reaches it, and R is computed to the precision the binding steps need. Row 5b counts the linearised estimate at 3F and says its validity is not decided there (F21). The theory gives no error bound for 1/r_lin (§2.7 rates are truncations).
- **R-H0b knowledge: measured.** P1 saved the ratio per loss and direction (`$SCRATCH/hn_logs/bso_P1_rough/summary.log`, md5 f2bdc3279ac0c4b0d6964087ba37bdef, run at commit 6166b2f). F21 (1 seed, preliminary) carries the CE row pooled over directions only.
- **R-H0c closed: tried.** P1 measured r_lin and excluded it from its choice: `closed/SUMMARY.md` L36 forbids the linearised, batch-only estimate as R, as a cap or as a constraint [F8, OH1, OH6]. This file asks for that line to be narrowed (request below). **What is new** (R-H14): the line rests on F8, an MSE step 26× past the estimate that still lowered the loss. P1's saved rows give the estimate's ratio to the order-32 estimate per loss and direction. Nothing here changes the line for MSE.

## The saved numbers
Ratio = (1/r_lin) / ρ̂32, ρ̂32 the order-32 pool-and-batch root test. 1 seed (5), CE rate 0.025, published SOAP states k ∈ {10, 50, 150, 300, 500}, 4 batches each. Preliminary.

| rows (summary.log) | points | min | median | max | outside [1/2, 2] |
|---|---|---|---|---|---|
| CE, both directions (L8) | 40 | 1.017 | 1.158 | 2.036 | 1 |
| CE, SOAP's step (L73) | 20 | 1.017 | 1.171 | 1.345 | 0 |
| CE, Gauss–Newton direction (L68) | 20 | 1.04 | 1.107 | 2.036 | 1 |
| MSE, SOAP's step (L83) | 20 | 1.036 | 1.142 | 2.145 | 2 |
| MSE, Gauss–Newton direction (L78) | 20 | 1.154 | 1.71 | 28.15 | 9 |

The one CE point outside is state 10, j = 12, Gauss–Newton direction (`bso_P1_rough/ce.log` L29).

## Decision read from them
- **CE, SOAP's step: all 20 points within a factor 2 (L73).** CE designs whose direction is SOAP's step (D3) may carry r_lin as a labelled stand-in cap: c_R = 3F, or 0 extra where the rates are taken from a jvp the step already makes, once code does that.
- **Not before closed acts.** No design uses r_lin until the closed role narrows `closed/SUMMARY.md` L36. Until then D3 keeps the root test and no total in THEORY.md changes.
- CE, Gauss–Newton direction: one point outside (L68). Not adopted. Every direction other than SOAP's step, including any changed memory rule or basis (D6), keeps the root test.
- MSE: not adopted for either direction. The root test stays.
- **Cost comparisons between candidates use one cap rule** (THEORY.md §5.11b). r_lin enters such a comparison only if it is validated for every compared direction. So a comparison of D3 with the D6 arms keeps the root test for all of them.
- r_lin is not a certificate that a step is inside R: the certificate and its undecided fraction p (THEORY.md §5.14) stay open.

## Request to the closed role
After the four audits pass and before any design contract carries r_lin: narrow `closed/SUMMARY.md` L36 to allow 1/r_lin as a stand-in cap for CE along SOAP's step only (never as R; preliminary), with the MSE line unchanged.

OWED: narrow closed/SUMMARY.md L36 for CE, SOAP's step (stand-in cap, never R, preliminary), after CAPEST is signed | closed | none
OWED: add P1's CE per-direction r_lin rows (summary.log L68, L73) to F21 | knowledge | none

## Limits
- One seed, one CE rate, published SOAP states only. Preliminary.
- The split by direction was chosen after P1's pooled CE rule had refused r_lin. With one point outside among 40, one of the two directions had to be clean. The numbers were on disk before this rule was written; nothing here is a prediction.
- **The error is one-sided.** All 20 CE ratios along SOAP's step are above 1 (min 1.017, max 1.345): where the cap binds, a step at 1/r_lin lies beyond the order-32 estimate at every measured point. Such a step is classified "left R or unclassified", never "inside".
- SOAP's step only. A design that changes the memory rule or the basis was not measured, and D3's own states along its own trajectory were not measured.
- A design that adopts it prints a root-test check at stated steps as a diagnostic outside its step cost; a ratio beyond 2× there returns that design to the root test.
- The object is `bench/series.py` `taylor(.., 1)`'s max rate, read in `bench/p1_rough.py` L404–409: tanh and LayerNorm rates are truncations (inputs linearised), the softmax term is a one-sided rate bound (`series.py` L3–7).

## Lookups (WORKER_GUIDE §4)
- Theory: THEORY.md §2.7 (rates), §5.11b rows 4, 5, 5b and per-candidate totals, §5.14, Proposition 6.2, Theorem 6.1.
- Facts: F21 (measured), F8 (basis of the closed line), F2 and F12 (earlier readings of the linearised edge), F15; KG3 (the root test's own error at edge points is not validated, so ρ̂32 is an estimate and every ratio is relative to it).
- Tried: P1 rev 12.2 (excluded r_lin by the closed line); closed/ C9, C10, A1-T-rootlin (on hold; its revive conditions are about R itself on MSE, not met and not asked here).
- Movement history: CAPEST is new; no earlier move (R-H14).

PROPOSE: contract | CAPEST | decide from P1's saved output whether CE design caps use the linearised radius estimate (about 3F) in place of the order-K root test (72-106F); no run | bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md
