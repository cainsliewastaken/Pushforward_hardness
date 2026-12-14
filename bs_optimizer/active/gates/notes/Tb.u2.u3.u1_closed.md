# Tb.u2.u3.u1: closed audit (dispatcher fork of the closed expert, job 20261214-130130_Tb.u2.u3.u1_audit_38ee, HEAD 085fde55)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md, contract_md5 2ce3e971cced17a051fc3e4a185fd4a9 (md5sum checked, 57 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state per loss, labelled so (L9); no run; nothing about the best step, R or training.

DECISION: Tb.u2.u3.u1 closes from saved output with no run; audit row PASS

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md read at HEAD: no closed, held or retired item asks why the CE and MSE factors differ, or splits an in-sample solve value into signal and label noise. Nearest rows: Tb (done at (c), group split) and Tb.u2.m1 (stability in the CG count k).
- Tb.u2 measured the four solves (DF86, DF90, DF104, DF114). Tb.u2.u3 asks how the CE value depends on N and gives the sign only; it has no factor and no CE/MSE contrast. The difference is stated (L23) and can change the answer: items 1-2 are new second-moment identities.
- grep for label noise / sampled labels over closed/, active/, knowledge/, theory/: no earlier split of this kind.
- Not a run. Not flawed by design: nothing the theory already gives is measured.

## Row
- R-H9 PASS: no direction is closed; the cause stays [open] (item 4) with a revive condition (L48). See N1.
- R-H14 PASS: a new item opened from records/facts/tb_u2_mse1024.json difference 1; no earlier move.
- R-H5 PASS: Lookups present (L56-L57); THEORY.md L452 and L216, DF114.md L18, DF104.md L20 say what is cited; Lemma 5.6 / Theorem 5.7 are named as another quantity.
- R-H1 PASS: the factors and iterates agree with DF86, DF90, DF104, DF114; the four results.json md5s and yardstick_seq.py's agree. Recomputed: 2.88, 3.71; 0.135, 0.066, 0.0084, 0.0041; 13.5, 6.6, 0.84, 0.41 (n = 32 N, NOISE 0.1). yardstick_seq.py draw: MSE adds independent noise to the teacher output; CE samples each token from softmax(TEMP * teacher) and feeds it back, as items 1-2 assume. See N2.
- R-H3 PASS: order 1 and the CG count k are stated; iterates are kept apart from converged values (premise).
- R-H4 N/A: no comparison of optimizers. R-H11 PASS: 1 seed, one state per loss, one draw per size, post hoc (L46).
- R-H0 / R-H0p PASS (closed row): Needed? block present; item 3 is a reading and is not read as noise fit (L47); q = p is marked as a model.

## Not blocking
- N1, L50-L51: "Done means" names THEORY and knowledge and not closed/. At closing, closed/INDEX.md gets a line for Tb.u2.u3.u1 (kept closed with the revive condition of L48, cause open, not a research closure). The revive line points to "Tb.u2.u3's trigger", and Tb.u2.u3 has no closed/INDEX.md row at this HEAD; both rows are needed, each with the trigger written out. The closed role writes them.
- N2, L34: "under 2 %" does not hold against the fall it is set beside: 0.135/(7.105 - 3.810) = 4.1 % (mu), 0.066/(4.718 - 2.960) = 3.8 % (a). It holds against Delta*(64) >= 7.157, 4.730 (1.9 %, 1.4 %). "In expectation MSE's fall with N is in the signal term" keeps (about 96 % or more, read on iterates); the merge into THEORY should state about 4 % of the iterate's fall.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md | Result: **no test.** No decision reads the factor: Tb is done at (c)
QUOTE: bs_optimizer/closed/INDEX.md | What has to be stable in the CG count k for Tb's restricted-ray fraction to be readable
