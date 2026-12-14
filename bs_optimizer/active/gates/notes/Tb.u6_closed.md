# Tb.u6: closed audit (dispatcher fork of the closed expert, job 20261214-033641_Tb.u6_audit_ddda)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 1f7fc922292bb2e08dc0ddbe89295029 (md5sum checked, 48 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: no end-loss value or cause is read from theory or from one step (L25-L27, L34, L40).

DECISION: whether a new test of the difference between the tuned aux rate and the one-step line optimum is opened now, or it stays with R8's end-loss part and the open P6_aux WHY held by Tb

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md: no closed, held or retired item asks why a rate that is best over training differs from the one-step line optimum on Muon. The nearest, A5 (F17: one-step line optima in SOAP's tail did worse over training; A5:q1 kept closed), is another optimizer and another question; the note cites it and does not transfer it. A3 and A2:q2 ask other things.
- The record's difference 3 (records/facts/tb_ce.json: cover partial, "No task tests why ...", opened Tb.u6) is answered by a deferral: no run, nothing repeated. The question stays held by the requested R8 bullet (knowledge/SUMMARY.md L76) and MF3's COVER-CHECKED line (why the best aux rate sits where it does: requested), so it is not left without a follow-up.
- tbu1 has no run in node/done.txt, so T4 cannot be read yet and no existing number is skipped.

## Row
- R-H0p PASS: two different objects are separated (L25-L27); s_line is read as a line quantity, not as a statement about training; no bar, no ranking.
- R-H9 PASS: nothing moves to closed/; the difference is "recorded, not explained" (L40). Closed role's upkeep once signed: a closed/INDEX.md line for the deferral with triggers T1-T4 and this record.
- R-H14 PASS: no directory move; no new attempt at R8 (L48).
- R-H5 PASS: Lookups present (L47-L48); Tb, Tb.u1, Tb.u4 and F17 named.
- R-H1 PASS: s -> L(theta + d_mu + s d_a) against Tb's s_line(d_a) from theta is the right distinction (Tb.u4.md L30); dec(d) - dec(d_mu) recomputes from DF70 (-2.817e-2 at 150, -5.366e-4 at 500 up to rounding); 0.36 and 0.72 are DF70's 0.3625 and 0.7202.
- R-H3 PASS: the unimodality assumption of item 1 and order 1 of T4 are stated.
- R-H4 N/A: no comparison between optimizers is made.
- R-H11 PASS with finding 1: DF70 readings labelled 1 seed, MF3 3 seeds; F17's seed count is wrong and does not enter the decision.

## Findings (none blocks; wording)
1. L37: "F17 ... 3 seeds, oracle, preliminary". F17 has 2 admissible seeds (5, 7); seed 6 is not admissible (knowledge/facts/F17.md L4; closed/INDEX.md A5:q1). Should read "2 seeds".
2. L42: T4 needs s*_{a|mu}, which Tb.u1 does not print; only the draft Tb.u4 asks its scorer to compute it. Name who computes it (the Tb.u1 scorer, from a_a, c_mu_a, c_aa) or say that the arithmetic is done when tbu1_ce is scored.
3. Title and L11: "one-step best" names what was measured as s_line, a stand-in; say "one-step line optimum".

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | The difference stays **recorded, not explained**, inside R8's end-loss part (requested). It is taken up again when any of these holds:
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**
QUOTE: bs_optimizer/knowledge/SUMMARY.md | Why Muon's end loss depends far more on its auxiliary Adam rate than on lr_M: no task explains it; P6 only measured it [MF3]. REQUESTED:

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
