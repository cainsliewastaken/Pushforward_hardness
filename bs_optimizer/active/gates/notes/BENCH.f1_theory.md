# BENCH.f1: theory role audit (job 20261214-005952_BENCH.f1_audit_fff6, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 e37c9398c93a3817f3be5bbc101b83b1 (checked on disk).
HEAD in the job text: 7b93d11; the branch has moved since (338c4c7 at this audit). Read only; no GPU, nothing run on the bench.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | The fix must be installed before d4_onestep_ce_r26 starts; this contract does not by itself hold that run.

## State found at the audit
- d4_onestep_ce_r26 has run: node/done.txt L216, exit 0, 01:10:17 to 01:17:37 on login13. Its provenance.txt gives d4_onestep.py md5 29675253, the file without this fix.
- The log ends D4 ONESTEP DONE and D4 OK. M with P^_c is positive definite at all four states (smallest eigenvalue 0.01445, 0.01315, 0.01693, 0.01648 at k = 150, 300, 500, 550). No INVESTIGATE line, so neither trace was printed.
- results.json holds neither trace. Trace M can be rebuilt (sum of n_i / (g_dec_i c): 373.1, 308.3, 290.4, 289.7), but that is one combination of tr Q_P, tr Q_C and tr Q_Sigma and does not give the ratio.
- bso_D4/onestep_r26/ holds results.json, so the same label and output folder cannot be run again (d4_onestep.py L1480-1481 refuses it).

## R-H0p (whole contract): PASS
The decision is an ordering of an install against a run. The trace ratio is called a prediction with its basis, not a theory result. No ruling of BEST_STEP §0-§1 or §8 is touched.

## R-H00 (first): FAIL
The decision named at L5 (start the run on 29675253, or only after the fix) has been taken by events. No outcome of this task changes it. With the RUN spec unchanged (Method 3, L19) the installed fix yields no number: the label has run and its folder is refused.

Would a new decision justify a second GPU run? Not for the trace ratio. The prediction (D4_theory.md:421) was stated beside M positive definite, and the ratio |B|/|D| is the reason a non-PD M would be a failed reading. M was positive definite at all four states; where it is not, the installed code already prints both traces. Theory records the ratio part of that prediction as not measured by d4_onestep_ce_r26 and asks for no rerun.

## Theory objects (R-H0a, R-H1, R-H1b): no fault in the method itself
- R-H0a, not answered by the theory. Lemma 4.12(1) gives the expected scaling Cov(x) = Cov(x_j)/J, hence a ratio of expectations near |B|/|D| = 32/1024 for a weight independent of D's gradients; the realised weighted traces at real states are not decided (V is built from D's inputs, Lemma 4.12(3), and C^ has 7 degrees of freedom).
- R-H1 and R-H1b. QC (d4_onestep.py L1061, sum of the GE[j, j] blocks over 8*7), QS_full (L1064) and M_full = QP + QS_full (L1071) are the objects of Theorem 4.13(1)'s M with the noise-corrected P^_c of Lemma 4.12. Printing and saving them changes no computed value.
- R-H2, R-H2a, R-H3, R-H7: N/A (no estimate, truncation or method is added or changed).

## Other items
R-H6 PASS (the reason is D4 contract L22 and the bench review's finding). R-H8 PASS for the smoke (a check; no theory quantity). R-H11 PASS (no measurement claimed). R-H14 PASS (new task).

## What would pass
The active role either records the task as overtaken by d4_onestep_ce_r26 (through the closed role's rules), or revises the contract to name a current decision: for example that a later D4 state set, with its own label and folder, needs both traces at every state. In that form the code change as written is sound.

## Prediction for this contract's smoke (fact-based)
bench_f1_smoke_cpu would end SMOKE OK (the same smoke without the new checks exited 0, d4_smoke_cpu_r26). One risk, not blocking: the check that the saved M's smallest eigenvalue equals targets.M_min_eigenvalue to rel 1e-10 is safe only if both use the same routine on the same matrix (L1161 uses eigvalsh on M_full).

VERDICT (theory): block (R-H00)
