# CAPEST: theory audit (job 20261214-010201_CAPEST_audit_5683, HEAD 56e5de5)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md md5 8182c5321c74be9a31d3049259fbc39d
QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | CE designs whose direction is SOAP's step carry r_lin
QUOTE: bs_optimizer/theory/THEORY.md | The candidates are compared at one cap rule.

VERDICT: BLOCK (findings 1 and 2 are musts; 3 and 4 are not).

## Rulings this note touches (BEST_STEP, verbatim)
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Kept: 1/r_lin is a labelled estimate of ρ(u), not an input radius.
- L191 (§8) "Anything about more than one step or about the final loss." Kept: nothing is claimed about training.

## Findings
1. MUST (R-H8; contract L24, L26–L38). The split that CAPEST_split would compute is already saved: `$SCRATCH/hn_logs/bso_P1_rough/summary.log` (md5 f2bdc327…, P1 run, 6166b2f) L73 gives CE along SOAP's step n 20, min 1.017, median 1.171, max 1.345, 0 outside; L68 gives CE along the Gauss–Newton direction n 20, max 2.036, 1 outside (`ce.log` L29, k = 10, j = 12). So the PREDICT line predicts a number on disk since the P1 run, and the rule is not fixed before the data. Fix: no run, no PREDICT line; state the split from summary.log and apply the rule to it.
2. MUST (contract L11, L32, L42; THEORY §5.11b L600). The candidate totals are compared at one cap rule: the cap's order is a parameter of the measurement protocol, not a property of the candidate. Rule A gives r_lin to designs along SOAP's step (D3) and leaves a design with a changed memory rule (D6, "not measured", L42) on the root test. D3 and D6 would then be compared at different caps: at the signed 48F numerator D3 reads 58.14F against about 130F for the D6 arms, a gap made by the cap rule. Fix: one sentence in rule A, that a cost comparison between candidates puts one cap rule on all of them, and r_lin enters that comparison only if it is validated for every compared direction; otherwise the r_lin total is printed beside it as D3's own.
3. Not a must (contract L43). "r_lin is batch-only and can overstate ρ" understates the saved result: on CE along SOAP's step every one of the 20 ratios is above 1 (min 1.017, max 1.345). A binding cap at 1/r_lin then puts the step beyond ρ̂32 at all those points, by 1.7% to 35%. The class "left R or unclassified" (THEORY §6.1(i), Proposition 6.2(2)) is stated; the one-sidedness should be stated beside it.
4. Not a must (contract L22–L24). The pooled CE rule of P1 refused r_lin, and the split by direction is chosen after that result; with one point out of 40 one direction had to be clean. Say so in the limits.

## Row
- R-H0p PASS: the cap stays the edge of R; only the estimate and its cost are chosen; r_lin is never called R or a certificate.
- R-H0a PASS: no statement in BEST_STEP or theory/ bounds the error of 1/r_lin (§2.7 rates are truncations), so the ratio is a measurement. It is already made (finding 1).
- R-H00 PASS: decision, precision (factor 2, CHARTER L380) and effort are stated.
- R-H1 PASS: the object is 1/r_lin on the step's batch over the order-32 pool-and-batch estimate, a stand-in, named as one.
- R-H1b PASS: `bench/p1_rough.py` L404–409 takes rlin as the largest rate of an order-1 `series.taylor` pass and stores 1/rlin, as contract L45 says; tanh and LayerNorm inputs are linearised and the softmax term is a one-sided rate bound (`series.py` docstring).
- R-H2 PASS: estimates are labelled; ρ̂32 has no error bound (contract L49).
- R-H2a PASS: the cheaper estimator is judged against the need, with k24 (72F) recorded as the fallback.
- R-H2b N/A: no run of this task exists.
- R-H3 PASS: truncations are named.
- R-H6 PASS: rests on Proposition 6.2, §5.11b rows 5 and 5b, and F21.
- R-H7 PASS: nothing is built; F21's open item is the MSE overstatement, outside rule A.
- R-H8 FAIL: finding 1.
- R-H11 PASS: one seed, one rate, preliminary (contract L41).
- R-H14 PASS: new item; no earlier move.

## Arithmetic checked
S + 3β_u + n + c_R with S = 4.136: 116.47, 13.14, 10.14 at n = 3 and 161.47, 58.14 at n = 48, as contract L14 (THEORY §5.11b prints 161.4).

## Required fixes (minimal)
1. Remove CAPEST_split, its PREDICT line and "fixed before the readout"; write the decision from summary.log L68 and L73 with md5 and commit.
2. Add the one-cap-rule sentence of finding 2 to rule A.

# CAPEST: theory audit, round 2 on the revised contract (job 20261214-041128_CAPEST_audit_e1c3, HEAD 863034f)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md md5 ada853a0f137e0e022fded93612571f9 (md5sum run)
QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | **Cost comparisons between candidates use one cap rule** (THEORY.md §5.11b). r_lin enters such a comparison only if it is validated for every compared direction.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | - **The error is one-sided.** All 20 CE ratios along SOAP's step are above 1 (min 1.017, max 1.345)

VERDICT: PASS (no must; three wording items).
Read: the contract whole; this note's round 1; the closed and knowledge sections on this md5; `$SCRATCH/hn_logs/bso_P1_rough/summary.log` (md5 f2bdc3279ac0c4b0d6964087ba37bdef) and ce.log L25–L32; bench/p1_rough.py L395–420; bench/series.py L1–45; facts F21; CHARTER.md owner rulings on R. No run, no GPU.

## Rulings (BEST_STEP, verbatim)
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Kept: 1/r_lin is a computed, labelled estimate of ρ(u).
- L191 "Anything about more than one step or about the final loss." Kept: nothing is claimed about training.

## Round-1 findings
1 (saved split, PREDICT): answered; no run, no PREDICT line, the table is from summary.log L8, L68, L73, L78, L83 (all five rows match). 2 (one cap rule): answered in the "one cap rule" bullet. 3 (one-sided error): answered in Limits. 4 (split chosen after the pooled row): answered in Limits, with the wording item W1.

## Row
- R-H0p PASS: the cap stays the edge of R; r_lin is never R or a certificate; a binding step at it is "left R or unclassified" (THEORY §6.1(i), Proposition 6.2(2)).
- R-H0a PASS: no statement bounds the error of 1/r_lin (§2.7 rates are truncations), so the decision rests on the saved measurement.
- R-H00 PASS: decision, factor 2 and effort stated.
- R-H1 PASS: stand-ins named (1/r_lin on the batch over the order-32 pool-and-batch estimate).
- R-H1b PASS: p1_rough.py takes rlin as the largest rate of an order-1 series.taylor pass and stores 1/rlin.
- R-H2 PASS; R-H2a PASS: the cheap estimate is judged against the owner's factor 2. R-H2b N/A: no run.
- R-H3 PASS: truncations named. R-H6 PASS: rests on Proposition 6.2, §5.11b rows 5, 5b, and F21.
- R-H7 PASS: nothing is built. R-H8 PASS: no prediction is made and the contract says so. R-H11 PASS: one seed, one rate, preliminary. R-H14 PASS: the content changed in answer to round 1.
- Arithmetic: S = 4.136 gives 116.47, 13.14, 10.14 (n = 3) and 161.47, 58.14 (n = 48).

## Wording (none blocks)
- W1: "after P1's pooled CE rule had refused r_lin": r_lin was left out of P1's choice by the closed line (summary.log L90), not refused by P1's rule. My round-1 finding 4 had the same error.
- W2: where the root test is kept, its order K is not named. On CE the saved k24 rows have 0 of 40 points outside a factor 2 (summary.log L10) at 72F against k32's 106.33F; a later design contract states its K.
- W3: the closed narrowing request sits in active/inbox, which the debt check does not read; filed here.

OWED: narrow closed/SUMMARY.md L36 for CE, SOAP's step (1/r_lin as stand-in cap, never R, preliminary), after CAPEST is signed | closed | none

# CAPEST: theory follow-up, L36 narrowed (job 20261214-042907_CAPEST_followup_f9a3, HEAD acf13a7)

closed/SUMMARY.md L36 is narrowed as the OWED line above asks: 1/r_lin is a labelled stand-in cap for CE along SOAP's step only, never R, preliminary; every other direction and MSE keep the root test.
Its clause "not yet in F21" is out of date: knowledge/facts/F21.md now carries the CE per-direction rows. Wording only; sent to closed.

DONE: narrow closed/SUMMARY.md L36 for CE, SOAP's step (1/r_lin as stand-in cap, never R, preliminary), after CAPEST is signed | bs_optimizer/closed/SUMMARY.md:36
FOLLOW-UP: CAPEST-L36-DONE -> answered: bs_optimizer/closed/SUMMARY.md
