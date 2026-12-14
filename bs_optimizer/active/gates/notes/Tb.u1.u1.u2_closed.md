# Tb.u1.u1.u2: closed audit (dispatcher fork of the closed expert, job 20261214-063854_Tb.u1.u1.u2_audit_3d18, HEAD 197422d4)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md
contract_md5 2a7f9203180a4932e2622677098a4fa4 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; rows 2 and 3 are labelled order 1, and no partial sum is called a result.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the link to the 600-step loss is left open and no test of it is filed.

DECISION: whether this difference needs a run, or changes a design's scale rule, or neither

## First item, R-H0c: NOT_DONE_BEFORE (pass): the link part is a declared repeat, the premise correction is new, and nothing is rerun
- closed/INDEX.md read for Muon, R8, R11, Tb, RUN and rate rows: no closed or held item computes the Muon part's scale with the aux part taken, or tests the link to the end loss. The Tb row is a task done at (c). RUN.u3 is SOAP's tuned CE rate (same kind of question, another optimizer).
- The end-loss link was deferred before (Tb.u4, RUN.u4, Tb.u6.u1); the contract says so (Lookups). No new fact gives a statement linking one step to the end loss.
- New here: the conditional Muon multiplier (0.099, 0.294) and the real-loss sign check on MSE. DF85 already holds the conditional aux multiplier (0.421, 0.428) under Proposition 5.12c.

## Row
- R-H0p PASS (whole contract): one-step multipliers and a 600-step initial rate are kept apart; no claim on R or the best step; Muon is a reference, no ranking.
- R-H9 PASS: nothing moves to closed/; R8's end-loss part and R11 stay requested, not answered.
- R-H14 PASS: no directory move, no new attempt.
- R-H5 PASS with N2: repeat declared, Lookups present.
- R-H1 PASS: table recomputed from DF85's a, c and c_mua: rows 1 to 3 reproduce, as do the four dec_F differences and 0.94 / 0.80.
- R-H3 PASS: order 1, R dropped, stated at the table.
- R-H4 N/A: no comparison between optimizers, no baseline.
- R-H11 PASS: scope line says MSE, seed 5, two states, preliminary.
- Triggers at HEAD: T1, T5 cannot fire; T2 not met (no tbu1_ce in done.txt); T3, T4 not met.

## Findings (all WORDING; none blocks)
N1. Done means (L51) carries the correction to the "s = 1 step" line of knowledge/SUMMARY.md only. It also bears on the recorded P6_aux_mse answer: DF71 ("P6_aux TEST") and knowledge/SUMMARY.md L77 say the per-step line scale accounts for the tuned aux rate on MSE to a factor 2, read on s_line(d_a) from theta (0.6077, 0.6899). The note says that line is not the dependence on the rate at the tuned pair; with the Muon part taken the multiplier is 0.421 and 0.428 [order 1], outside [0.5, 2], and dec_F(d) - dec_F(d_mu) is negative at both states. Say so in Done means. The pre-run rule's reading stays on record as read; it cannot stand alone as the answer to P6_aux_mse.
N2. Tried before (L59): also name RUN.u3 and Tb.u1.u1 (one-step scale against a tuned rate, deferred the same way).
N3. L36: at state 500 the 0.048 is within one se of the 0.05 threshold (DF85); say so beside "under 5 %".

OWED: qualify the P6_aux_mse reading in DF71 and knowledge/SUMMARY.md with the conditional aux multiplier 0.421 and 0.428 | knowledge | none

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md | **There both parts are longer than their one-step best, at both states.** The Muon part is not shorter.
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md | R-H0c closed: not_tried. No attempt at the link has been made
QUOTE: bs_optimizer/knowledge/facts/DF71.md | so by the rule written before the run the per-step line scale accounts for the tuned aux rate on MSE to the rule's factor 2

R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
