# MCOS.u3: audit, active role (job 20261214-060241_MCOS.u3_audit_f61c, HEAD 55806237)

Contract: theory/inbox/MCOS.u3.md, md5 a6d34fad5f00b0af5b8a87c4d20d8292. VERDICT: PASS (no must finding).

Checks run (login node, CPU, read only):
- bench/xmodel.py md5 e26d0094: line 121 is ((m - gL)*gL).sum()/|gL|, one division by |gL|; line 156 prints it with %+.2g, no percent sign, no second division, and |gL| is not printed. So the printed value is in gradient units. m and gL are both in SOAP's basis.
- No other xmodel.py version found under $SCRATCH (held, review and test copies all md5 e26d0094) and no saved xmodel output found, so the note's stated assumption (the label rename left line 121 alone) stays an assumption; the note says so.
- The bench model has 20 tensors (yardstick_seq.py init: 2 + 2 x 8 + 2).
- results.json (md5 cf4f5dce), k = 105: g_D = 0.175184, a = 0.021808, so (a - 1)|g_D| = -0.1714. This is the uncorrected component, the same kind as xmodel's. 0.171/sqrt(20) = 0.038.
- The summed inequality: per tensor (m - g).g >= -0.08|g|^2 gives the same bound over the sum. Correct.
- Cited lines read: DF81.md L35, F4.md L6, F22.md L12, closed/INDEX.md row A6, records/facts/mcos_ce.json difference 3.
- Disclosure: my repo-wide grep for the F4 figure printed one line of a calibration result file (closed role). It was not opened further and nothing here rests on it.

Items:
- R-H00 PASS: decision (F4's figure stays or is corrected), precision (yes or no), effort (one line of code, no run). Either outcome changes a knowledge record.
- R-H0a PASS: no THEORY.md statement on this measurement; grep for F4 in it is empty. R-H0b PASS: the three records of the disagreement are cited. R-H0c PASS: A6 closed without a re-measurement.
- R-H5 PASS: not a repeat of MCOS or of A6. R-H6 N/A (no design). R-H8 N/A (no run). R-H10 PASS: no step, cap or R claim; DF81 labelled 1 seed, preliminary. R-H13 PASS: difference 3 is answered to the extent the saved files allow, with a revive condition. R-H14 PASS: first task on this difference. R-S3 PASS.

Not must (for the merge):
1. "(a-1)|g|" uses a symbol the note does not define: a is results.json's states/105/a = m.g_D/|g_D|^2, uncorrected.
2. knowledge/facts/DF81.md "Open. (3) F4 against c/S." (L37) is closed by the same correction as L35; the list of places names L35 only.
3. "Answer": what is removed is the like-for-like reading of the gap. F4's relative component is unknown, so whether the two runs differ at rate 0.02 is not decided; the merge text should keep the note's own sentence that says so.

## Quotes for the findings (appended)

QUOTE: bs_optimizer/theory/inbox/MCOS.u3.md | total component is $(a-1)|\bar g|=-0.978\times0.175=-0.171$ in gradient units
QUOTE: bs_optimizer/knowledge/facts/DF81.md | (3) F4 against c/S.
QUOTE: bs_optimizer/theory/inbox/MCOS.u3.md | So this does not give F4's relative component, and does not say the two runs agree on it.
