## Active audit of Tb.u4, md5 0a8661965967742404967b49acc88956 (active fork, job 20261214-033420_Tb.u4_audit_f6f6, 2026-12-14), HEAD fadde5f
CONTRACT: bs_optimizer/theory/inbox/Tb.u4.md
contract_md5 0a8661965967742404967b49acc88956 (md5sum checked). Active row only, not the consolidated verdict. The other roles' Tb.u4 records were not read.
DECISION: whether a separate task on the rate dependence over training is opened now, or R8's end-loss part and R11 stay requested with stated revive triggers
QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | Muon is a reference point measured to understand a scale effect; no ranking.

Checked: THEORY.md Theorem 2.4 (L157) and section 9 (L848); BEST_STEP section 8; MF3, DF70, F17; the R8 and R11 requests and the am2 answer; Tb rev 2.2 (Why question, Decision); Tb.u1 and bench/tb_why.py (c_mua and a are saved, so item 2's arithmetic is possible); the expansion in item 2 (correct) and the two differences in item 3 (-2.817e-2, -5.365e-4, correct). No GPU, no run.

R-H00: PASS
The decision, its precision and effort are named; a fired trigger would open a task.
R-H0a: PASS
R-H0b: PASS
R-H0c: PASS
R-H5: PASS
R-H6: PASS
R-H8: N/A
R-H10: PASS
R-H11: FAIL
Finding 1.
R-H13: N/A
R-H14: PASS
R-S3: PASS

Findings.
1. MUST. L35 gives F17 as "SOAP, 3 seeds, preliminary". F17 has two admissible seeds, 5 and 7 (knowledge/facts/F17.md L4, L20; seed 6 is not admissible), and the reading quoted from it is labelled "Interpretation (open)" there (L17). The note uses it as the ground for "A run at the tuned pair's states therefore cannot decide it, and none is proposed". Fix: state two admissible seeds and the open-interpretation label, and rest "cannot decide" on BEST_STEP section 8 and item 3's last sentence (another aux rate gives other states from step 1), or drop F17.
2. L32 "At one step the whole of the lr_M x aux interaction that R11 names is the term c_mua". This is the order-1 interaction only. R11 names an end-loss interaction, and at one step the real loss also has residual curvature (h_mua, which Tb.u1 prints) and higher orders. Fix: "at one step and at order 1 the interaction is c_mua".
3. L44 asks the Tb.u1 scorer to add s*_{a|mu}. Tb.u1's signed contract does not ask for it, so nothing tracks it. Add a column-0 OWED line (node/FORMAT.md, Marker lines).
4. L39-L41. T1-T3 are about two coupled rates (R11). R8's own question, the aux rate moving the end loss far more than lr_M, has no trigger if BENCH2 shows it on another problem. Add it to T3. Say where the triggers are checked (the R8 and R11 request files or their index rows).
5. L3 cites "difference 5" of records/facts/tb_ce.json. The committed record (30f65c4) has three differences; the one about the aux rate is difference 3, which opened Tb.u6. Name the source as the quarantined version, or cite what is committed.
6. L23 "Tb.u1 ... running": no tbu1 output directory exists under $SCRATCH/hn_logs/bso_Tb at this audit.
7. R-S3, soft: Tb.u4 and Tb.u6 both hold R8's end-loss part; one note could carry both.

ROW: BLOCK

## Active audit of the revision, md5 c8b204254e55876a7807a771cd8542af (active fork, job 20261214-034330_Tb.u4_audit_9cc0, 2026-12-14)
CONTRACT: bs_optimizer/theory/inbox/Tb.u4.md
contract_md5 c8b204254e55876a7807a771cd8542af (md5sum checked). Active row only, not the consolidated verdict. The other roles' records on this md5 were not read.
DECISION: whether a separate task on the rate dependence over training is opened now, or R8's end-loss part and R11 stay requested with stated revive triggers
QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | A run at those states therefore cannot decide it, and none is proposed.

Checked: the diff from md5 0a866196 (commit 40a5582: item 4 and Lookups only, F17 removed); my finding 1; the reading rule against the tb_mse output that arrived after the draft ($SCRATCH/hn_logs/node/tb_mse.log, OUTCOME mse (c), unscored), so T1 does not hold on either loss (CE (c), provisional). No GPU, no run.

Finding 1 (MUST, F17) is fixed: "cannot decide" now rests on BEST_STEP section 8 and item 3's last sentence, and that sentence supports it (another aux rate gives other states from step 1).

R-H00: PASS
R-H0a: PASS
R-H0b: PASS
R-H0c: PASS
R-H5: PASS
R-H6: PASS
R-H8: N/A
R-H10: PASS
R-H11: PASS
R-H13: N/A
R-H14: PASS
R-S3: PASS

Open, none MUST (no decision changes):
- L32: "the whole of the lr_M x aux interaction" is the order-1 statement (item 2's mark says so; the sentence should too).
- L44: s*_{a|mu} has no carrier; a column-0 OWED line would keep it.
- L39-L41: T3 has no trigger for R8's own difference (aux rate over lr_M) on another problem.
- L3: "difference 5" is in the quarantined record only; the committed tb_ce.json has three.
- L23: the MSE full-size states have now run (tb_mse, RUNS.md, unscored); k = 300 has not. T1 is read when Tb's final readings are in.

ROW: PASS
