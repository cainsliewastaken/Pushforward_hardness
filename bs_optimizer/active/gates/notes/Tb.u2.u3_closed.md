# Tb.u2.u3: closed audit (dispatcher fork of the closed expert, job 20261214-120833_Tb.u2.u3_audit_1134, HEAD b131b43b)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u3.md, contract_md5 3ba21d6ec3f97f648317eba24448ff0e (md5sum checked, 67 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state, labelled as such (L9); no run; nothing about the best step, R or training.

DECISION: Tb.u2.u3 closes from saved output with no run; audit row PASS

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md read whole at HEAD: no closed, held or retired item asks how a solve's order-1 decrease depends on the number of sequences. Nearest rows: Tb (done at (c), group split) and Tb.u2.m1 (stability in the CG count k, not in N). Tb.u2 measured both sizes (DF86, DF104) and separated nothing; Tb.u2.u1 split h at N = 64. Other questions.
- THEORY.md Lemma 5.6 and Theorem 5.7 treat the decrease against the amount of data: the expected decrease under the exact operator, b entering through the reading. Not the in-sample value of D's own model. It does not answer this question (N2).
- Not a run, not a repeat. Not flawed by design: nothing the theory already gives is measured.

## Row
- R-H9 PASS: no direction is closed; the cause stays [open] (L53) with a revive condition (L58). See N1.
- R-H14 PASS: a new item opened from records/facts/tb_u2_ce1024.json difference 2; no earlier move.
- R-H5 PASS: Lookups present; the facts cited say what is cited (DF86, DF104). See N2.
- R-H1 PASS: the 16 table ratios recomputed from node/tb_u2_ce64.log and tb_u2_ce1024.log agree; the theta50 ratios (2.53, 1.04), lower bounds (8.70, 8.50; 0.792, 1.057) and residuals (0.0028, 0.0059) agree. Both sizes are the same solve on two data sets, stated as two problems (L26).
- R-H3 PASS: order 1 and the CG count k are stated (L9, L42); iterates are not called converged.
- R-H4 N/A: no comparison of optimizers. R-H11 PASS: 1 seed, one state, preliminary, post hoc (L40).
- R-H0 / R-H0p PASS (closed row): Needed? block present; no rule reads an iterate as the converged value or an in-sample value as a real-loss decrease. Items 1-2 claim nothing for a CG-k iterate (L36).

## Not blocking
- N1, L58-L61: "Done means" names THEORY and knowledge and not closed/. At closing, closed/INDEX.md gets a Tb.u2.u3 line: kept closed with the revive condition of L58, cause open (item 4), not a research closure, no direction closed. Without it the open question is not findable. The closed role writes it.
- N2, L21 and L67: "No statement there says how the order-1 decrease depends on the data set" is too wide: Lemma 5.6 and Theorem 5.7 (THEORY.md §5) state how the expected decrease depends on the amount of data. Cite them and say which quantity differs, in Lookups and in the §2.8b bullet, so the two are not read as contradicting (one rises with b, item 2's in-sample value does not increase with N).
- N3, L50: "does not come from the count" rests on a plateau and a small residual of the N = 1024 and N = 64 iterates, which do not bound the converged value from above (only B does). Record it as a reading on the saved counts.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u3.md | Result: **no test.** No decision reads the dependence: Tb is done at (c)
QUOTE: bs_optimizer/closed/INDEX.md | What has to be stable in the CG count k for Tb's restricted-ray fraction to be readable
