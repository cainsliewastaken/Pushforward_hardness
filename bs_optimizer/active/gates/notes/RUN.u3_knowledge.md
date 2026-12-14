## Audit of theory/inbox/RUN.u3.md, knowledge, 2026-12-14, job 20261214-050144_RUN.u3_audit_98ab

contract_md5: 31239552d3ff236d204cf2edf83c2e7c

VERDICT: PASS

RULINGS: "Anything about more than one step or about the final loss." (§8): obeyed. The line optimum is read as a one-step quantity, η0 as an end-loss selection, and no relation between them is claimed. SOAP and Muon are reference points; no ranking.

R-H0b PASS, PARTLY_MEASURED (first item). INDEX.md and ASSETS.md read. Levels held: DF75 (CE, the identity and the medians), DF70 (tuned Muon, states 150 and 500), F1c and MF3 (how each η0 was chosen: lowest end loss of a sweep), F3, F16, F17. The "why" is recorded open (DF75, open item 2) and no fact answers it. Also on the same quantity: knowledge/inbox/2026-12-14_0414_theory_Tb.u7.md and DF71 (MSE; SOAP there at 0.01, not tuned), R16 (Adam). Planned and not cited: d1_scale_r27 (D1 rev 2.7; d1_repro_r27 exit 0, the scale run not yet in done.txt), Muon's s_A on its own step at CE k = 100, 150, 300, 500, 540, 580, seed 5.
R-H0b products PASS: no run and no new product; ce_s{5,6,7}.json of bso_A5_line_r2 reused. Their md5s match the contract; eta_line/0.025·(1/φ) is the stored s_A (eta_line/eta = s_A to 2e-16).
R-H0b+ N/A: nothing is estimated by a design.
R-H2 PASS: the contract calls the region the edge of R and takes no estimate as R.
R-H11 PASS: SOAP "3 seeds; preliminary", Muon "1 seed, preliminary".
R-H12 PASS: medians in L16-L20 of the Tb.u5 submission; recomputed here from the three files for steps 105-595, every median as DF75; A5 commit ac220ff is in F16; 0.3522, 0.5287 in DF70; 0.0029 (se 0.0024) in MF3 table B.
R-H14 PASS: a new task from DF75's fact difference; no return.
R-H15 PASS: difference 2 is in knowledge/SUMMARY.md's SOAP-late-against-Muon bullet, which ends REQUESTED (R16 request) and names R15 and R8 for the tuned η0.
R-S1 PASS.
R-S2 reported (W1, W4).

Wording findings (none blocks; none changes the decision "none", since s_line still runs from below 1 to about 3 along SOAP's run):
- W1 (L24): "Below 1 early (the tuned rate is past the line optimum)" holds for steps 105-395 only. At steps 5-95, which the same files hold and DF75's table omits, the median s_A is 1.00 / 0.92 / 1.08 (seeds 5 / 6 / 7), with s_A > 1 at 4 / 3 / 8 of 10 checkpoints. Say "steps 105-395" and state the first band. The factor is 3.0 to 4.6, not "3 to 4".
- W2 (L25, L37): cite D1's planned d1_scale_r27 table: six CE states of the same Muon run, where item 3 has two and makes no statement about constancy.
- W3 (L12, L24): items 2 and 3 are CE. Say so for the Result, or cite Tb.u7 / DF71 for MSE (SOAP's tuned MSE rate 0.015 is not read there). Adam's rate is R16, not this task.
- W4 (L24): "[exact at the saved states]" belongs to the identity; s_A is a measured grid line optimum on set A (1024), R membership not checked.
- W5 (L28): R11's request is in active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md, not the 1303 file.

Knowledge's own follow-up at the merge (not contract findings): DF75 open item 2 names Tb.u6 as a carrier, which does not test the end loss; point it to R15 / R8 / R11 and RUN.u3. The SUMMARY bullet should cite RUN.u3, and Tb.u7 for the MSE side.

QUOTE: bs_optimizer/knowledge/facts/DF75.md | (2) why the tuned η0 sits where it does against the line-optimal rate (an end-loss choice, BEST_STEP §8
R-H0b: PARTLY_MEASURED
ROW: PASS
