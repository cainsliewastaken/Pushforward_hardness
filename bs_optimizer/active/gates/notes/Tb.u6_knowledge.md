# Tb.u6: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-033641_Tb.u6_audit_3445, HEAD 161986a)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 1f7fc922292bb2e08dc0ddbe89295029 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the tuned rate's end loss is left unexplained; one-step readings are read as one-step readings; nothing is claimed about which rate ends lower.

## First item, R-H0b: no run or product is asked for; no fact reads Muon's aux-rate end loss from a one-step quantity (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds; rows DF56-DF70 re-read at HEAD. Opened: records/facts/tb_ce.json (difference 3, as the contract states it), MF3, DF70, DF65, F17 (head), theory/inbox/Tb.u4.md, R8 request.
- Measured: end losses against the aux rate (MF3, 3 seeds); one-step parts at the tuned pair, CE states 150/500 (DF70, 1 seed). Tb.u1 and tb_ce_k300 have no run in done.txt.
- Saved and not named: the per-rate held-out trajectories of MF3's aux grid (bso_P6_muon/auxcheck_ce, auxgrid_ce json). They show when rates separate, not why; the decision does not need them.
- Sibling Tb.u4 (difference 5 of the quarantined record) has the same decision, triggers and dec(d) - dec(d_mu) numbers. Tb.u6 is the one the committed record opens.

## Row
- R-H0p PASS: the one-step multiplier and the initial rate of a 600-step run are kept apart; no claim on the best step, R or training; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: line readings named; the root-test estimate labelled; no stand-in taken for a theory object.
- R-H11 PASS with W1: labels present in Needed? and What follows; F17's seed count is wrong.
- R-H12 PASS with W2: facts by id and line. Cited fact lines checked: MF3 L1, DF70 L10-L12, L19, L30; theory L157-L159, L512-L515, L848; BEST_STEP L191; INDEX L31; Tb.u4 L30, L37-L42.
- R-H14 PASS: a deferral with revive triggers, no new attempt.
- R-H15 PASS with W3: the difference is recorded and stays requested through R8; F17 is not transferred to Muon.
- R-S1 PASS. R-S2 PASS apart from W1.

## Findings (none blocks: no number here changes the deferral)
- W1 (What follows, L37): "F17 ... 3 seeds" is wrong: two admissible seeds (5, 7), seed 6 not admissible. knowledge/CONVENTIONS.md L19 says F14-F17 have three, which is wrong for F17 (knowledge's own page to correct).
- W2 (item 1, L30): 1.359131e-04 - 6.723992e-04 = -5.3649e-04, so -5.365e-4, not -5.366e-4. Label this reading preliminary (1 seed) where it is stated.
- W3 (Reading rule): R8 as filed asks why the aux rate dominates lr_M, not why the rate best over training is not the one-step best (difference 3 of tb_ce.json). knowledge/SUMMARY.md's R8 bullet should name this second question (knowledge's page), or it is carried only by this note.
- W4 (T4): Tb.u1's contract prints a_a, c_mua, c_aa but asks no one to form s*_{a|mu}, so T4 has no carrier. An OWED line naming the Tb.u1 scorer would keep it from being lost.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Result: **no new test.** It stays where it is (rule below).
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**
