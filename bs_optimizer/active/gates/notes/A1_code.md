# A1 code review of held/A1/code_r01 (dispatcher fork of the code expert, job 20261214-023837_A1_code_review_3cc8, HEAD 86c3f70, 2026-12-14)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md (rev 2), md5 d6f66d6b3c855a67262750e2ee13a0d4 (committed file checked).
Code: MD5SUMS md5 dcc76b93b7dd8d55355a379e2aa4983d (mop.py 66773455, run_mop.sh 5b09fd26, test_mop.py 3bbbe5b7; the three files match it). Held code is not committed, so it is cited by line in prose.

VERDICT: PASS (no must finding; notes 1-6)

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | s° ≤ 0 gives s_P = 0, reported "backward"
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | A CG-k arm whose residual exceeds that at a smaller k, or that stopped at qᵀG_Oq ≤ 0, is labelled "solve not converged"
QUOTE: bs_optimizer/bench/stepgap.py | """Gauss-Newton product (1/N) Psi^T H Psi v over the large batch (N = points)."""

## RULINGS (best_step/BEST_STEP.md) the code touches
No damping: deciding arms have none (diag and Kronecker pseudo-inverses, mop.py L267-308); the damped forms are record arms left out of the tests (L808, L881, L930). One step only: nothing runs past one step. The only cap is the estimate of the edge of R with the labelled 0.999 guard (L243-247), labelled "cap-set (estimate; may have left R)". No object is called the best step. Obeyed.

## R-H1 and the theory-to-code trace
- common gradient g^_b = P_range(m_b): L366-372, L725-727; 6 rounds [truncation]; make_project equals d1_scale's (unit test, rel 0).
- SOAP operator [stand-in]: L375-377, v^ with 1 - B2^step, eps 1e-8, v excludes reading b. lr of the step taken from state k is LR(1 - k/K): agrees with the replay's LR(1 - (c-1)/K) at call c = k+1.
- G on set O for CG: stepgap.Gv, mean over sequences and positions of dz^T H dz; V_s (L251-264) has E[V V^T] on the same 1/T normalisation; unit test against the dense value (ratio 0.956 at 3000 samples).
- diag and Kronecker: L267-308; thresholds as the contract states; tr(A) kept; dense unit tests rel <= 1e-9.
- CG-k: L321-353, from 0, no damping, no preconditioner; Galerkin and dense-solve tests.
- cap: L225-247, root test at order 32 on the 32 cap sequences, unit direction, rescaled by 1/|u|; labelled estimate.
- scale rule: L411-485; band L488-507; SE L511-519 (same two terms as d4 e12_crossed); tests L560-599; outcomes (A)-(D) as L13-L17; printed keys match the four PREDICT keys.
- costs: L602-611; flop counts re-checked by FlopCounterMode in test_r01b.log (TEST_MOP OK).
- run_mop.sh: refusals before any write, contract, soap.py and state pins, clean tree, repro_ok, GPU memory, new output directory; works under run_task.py's env -i (shifter, git, nvidia-smi are in /usr/bin).
- smoke: smoke_r01b.log ran the submitted mop.py md5, SOAP rebuild 3.1e-5 <= 1e-3, MOP DONE. The wrapper test ran an earlier mop.py (7f962851) that differs from the submitted one by three added log statements only (diffed); run_mop.sh is the same file.

## Notes (not blocking)
1. Diagonal arm, a property of the contract's operator and not a code defect: a CPU probe (login node, k = 150, calibration batch 0, mop.py's own functions, 2026-12-14) found |u_diag|^2 is 100% in emb and 99.3% in the single row of token 59, which occurs once in set O; kept min D / max D is 2.7e-9 there (at least 1.9e-2 on the tensors other than emb, head and hb). One sampled-output draw of one occurrence gives a near-zero diagonal entry and the undamped pseudo-inverse amplifies it; the smoke's diag arm is backward (mean g.u -1303). The 41 tokens absent from O (zeroed by rule) carry about 6% of |g_emb|^2. A "below" or "unresolved" for diag reads this one-draw diagonal, as built; theory and active should read it so.
2. cg_unsolved (L356-363) counts the start (residual 1) as a smaller k, so CG-4 is flagged whenever its residual exceeds 1 (smoke: 2.4). The contract's "a smaller k" can be read either way. It changes only which arms outcome (C) counts; (C) and (D) select no piece.
3. run_mop.sh L60 greps ^COSTS, ^TEST:, ^SOAP arm into the provenance, but mop.py prints those through log() with a time prefix (L906, L934, L950): they are in mop.log only.
4. An arm with s_P = 0 and a nonzero jackknife SE prints "SE_s/s_P inf" (L800). The field gate reads no stop markers, so nothing is blocked; the comparison is "unresolved", as the contract's ratio rule gives.
5. MOP_CG_PHI_VIOL counts scored batches only (L757-769); the contract says "(state, batch)".
6. The mop.py docstring says test_mop.py compares each copy with the installed source; it does so for the projector and seq_losses. forms is checked against finite differences instead, and e12 and the chunk-norm combine are not compared (read here: same formulas).
