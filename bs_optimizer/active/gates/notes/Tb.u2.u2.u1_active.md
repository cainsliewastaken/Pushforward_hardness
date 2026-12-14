# Tb.u2.u2.u1: active audit (dispatcher fork of the active expert, job 20261214-130130_Tb.u2.u2.u1_audit_6123, job HEAD 085fde55, tree HEAD c0f0fb78 at reading)
Contract: bs_optimizer/theory/inbox/Tb.u2.u2.u1.md, contract_md5 d1bb56b43331caf455eafe9dab497f2c (md5sum checked). Not the author. The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state per loss, Ritz values at degree k labelled truncations; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u2.u1.md
DECISION: whether the two open parts of Tb.u2.u2's split get a crossed run or a further why-task; answer "neither"

## Checked
- Item 1's table from node/tb_u2_ce64.log and tb_u2_ce1024.log: all four rows (343/328/0.96, 335/329/0.98, 616/71/0.12, 1536/76/0.049), the factors 4.3-4.6 and 1.8-4.6, and the k = 1000 value 1459 agree.
- Item 2: H <= C/2 and H >= (min p_c) C (variance about the best constant), so the eigenvalue ratio lies in [2, 1/min p_c], 1/min p_c >= 256.
- Item 3: range(G_H) = range(G_C), g lies in it, and G_H <= G_C/2 gives g'G_H^+g >= 2 g'G_C^+g. The inequality holds. The delta ratios at k = 250 (317, 272, 246, 145) agree with the logs.
- Item 4: the Muon group is q, k, v, o, w1, w2 per block (bench/bso.py muon_split), so its outputs depend on it only through ln(h_final); the two-sided bound holds. The interval 0.026 to 508 for lambda_J(CE)/lambda_J(MSE) recomputes. md5 of both theta_150.pt files matches; head singular values recomputed on CPU: CE under C 26.12, 1.785; MSE under I 3.894, 0.4088 (MSE under C 3.871, 0.4085); sigma_max^2 ratio 45.0.
- Normalisation behind F3 was checked in Tb.u2.u2_active.md (MSE 0.5 x sum over outputs, mean over positions; Gv divides by positions).
- Cites: theory/THEORY.md L216, L229; knowledge/facts/DF90.md L16, DF114.md L17; closed/INDEX.md rows Tb and Tb.u2.m1.

## Row
- R-H00 PASS: decision, precision (yes or no; which side carries the factor, to about 3), effort small, result stated; arithmetic and one seconds-long CPU read, in proportion.
- R-H0a-c PASS (partly, partly, not_tried). THEORY L229 already records part (B)'s neighbour (why H moves the two blocks' top values differently) as open with no test; the contract keeps the same triggers. R-H0p PASS (the premise is examined: H lowers both theta50 and theta_max; the totals differ).
- R-H5 PASS. R-H6 PASS (no new threshold). R-H8 PASS (no run, no prediction owed). R-H10, R-H13 N/A. R-H11 PASS (1 seed, one state per loss, preliminary, post hoc). R-H14 PASS (new: one inequality and the head reading; the cause is recorded open, no further attempt). R-S3 PASS.
ROW: PASS

## Not blocking (for the merge)
- N1: the closed record's line should read "on hold (open theory question; not a research closure, no direction closed)", as the Tb.u2.m1 row does, name both open causes (F3's split between head, body and inputs; F1 < 1 in the aux group), and carry T1 and T2. "Opens no further why-task" covers only a later difference that asks the same cause; a new quantity or a decision that reads it is not covered by the line.
- N2: item 4 bounds the Muon group only (the head is in the aux group). The factor 45 is of the size of the Muon group's F3^-1 (107, 127), not of the aux group's (11, 12); the knowledge record should say "Muon group".
- N3: item 2's last sentence is loose: the theta_max ratio compares the maxima of two operators, whose top vectors need not be the same, so one vector's Var_p does not set it.
- N4: "Fourth why-task on one chain (Tb.u2.u1, Tb.u2.u2, this)" lists three.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u2.u1.md | Result: **neither.** No decision reads either part

DECISION: Tb.u2.u2.u1 closes from saved output with no run; audit row PASS
