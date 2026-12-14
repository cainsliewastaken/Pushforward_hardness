# E9R.u1.u2: active audit (job 20261214-115709_E9R.u1.u2_audit_5d60, job HEAD 99422f7b, repo at 2cf41632 when read)

Audited `bs_optimizer/theory/inbox/E9R.u1.u2.md`, contract_md5 a41c0886493df66492ae4481468f2477 (md5sum checked). Verdict: BLOCK. Two must findings, both text only; the measurement itself stands. Labels: 1 seed, CE, two states, preliminary.

## Must findings
1. R-H00, L7. The named decision is how E9R.u1.u1 treats Verification 2. E9R.u1.u1 (md5 ca35bea0) is blocked by active, closed and knowledge as a repeat of E9R.u1 revision 1 (md5 c8a1ba69, commit f8447f7f, committed one second after this draft), so no outcome here changes it. The "not rounding" branch ("no SOAP row of E9R.u1 is read") is overtaken too: revision 1 (E9R.u1.md, Verification 2 and "Revision 1") reads the SOAP rows with the GPU residual recorded, not conditional on this task, and the saved-m share agrees with s(a) to under 0.001 in ln whatever the cause, so the end state (b) does not move. What the result does change: revision 1 says "The attribution to TF32 in the rotations is read from the code and the CPU/GPU contrast; no run isolates it." Fix: name that decision. (a): the attribution is recorded as measured and difference 2 of records/facts/e9ru1_mem.json is closed. (b)/(c): the attribution is withdrawn in E9R.u1 and DF103, "published SOAP's memory is the linear sum" is marked unconfirmed on the GPU, and the why stays open.
2. R-H0b, L14. "No record has e with TF32 off" is wrong. The CPU smoke of e9ru1_mem (no TF32 arithmetic on CPU) has |sum c g - live|/|live| = 2.96e-06 and 3.03e-06 for SOAP at its states 50 and 60 ($SCRATCH/hn_logs/held/E9R.u1/smoke_r02.log L28, L62; read by this audit), and revision 1 cites it. Fix: cite it (and revision 1) and say what it lacks: the run's states, the GPU path and the same gradients in both arms. A smoke number is prior evidence here, not a result.

## Checked against files
- records/facts/e9ru1_mem.json difference 2 and log.txt L28, L46, L64, L82: 0.00198, 1.06e-07, 0.00204, 9.44e-08. As the contract says.
- soap.py md5 d90c23e2: project of g (L157), exp_avg update (L167), project_back and project around the Q update in update_preconditioner; get_orthogonal_matrix_QR permutes exp_avg_sq only. Exact-arithmetic linearity (item 1) holds with orthogonal Q. The cite "L150-159" is off (L157-L167). Non-blocking.
- e9ru1_mem.py replay_soap: betas, frequency, weight_decay, the live record before step() and the first-call skip match the Method. The memory does not depend on p or the rate.
- bso.tf32_set / tf32_flags exist and do what the Method says. replay_soap.pt md5 e7be0973 as logged at run time.
- End states (a)/(b)/(c) are exclusive and exhaustive.

## Rows
- R-H00 FAIL (1). R-H0a PASS (no theory statement gives the size). R-H0b FAIL (2). R-H0c PASS (not tried).
- R-H5 PASS in substance: revision 1 says no run isolates TF32. R-H14 PASS (new task).
- R-H6 PASS (0.1, 0.5, 1e-4, 10% are disclosed as chosen). R-H8 PASS: numeric, cost stated; e_on is already known from saved arrays (item 3) and Verification 1, so its two PREDICT lines are not blind. Non-blocking.
- R-H10 PASS (login-node GPU, no Slurm). R-H11 PASS. R-H12 PASS (inputs pinned by md5). R-H1, R-H13: no theory quantity; run stage. R-H2, R-H3, R-H7: N/A.
- R-S1, R-S2, R-S3 PASS.

## Non-blocking
- (b) can be printed by a flag that does not reach the arithmetic: then m_on = m_off. The contract records |m_on - m_off|/|m_off|; requiring it to be above 0 for any end state closes that hole. DF58 and KG2 show the flags do act.
- The off arm changes every matmul in the optimizer step (GG, QR input, rotations). In exact arithmetic with orthogonal Q the memory does not depend on Q, so (a) reads as "TF32 in the optimizer step"; "rotations" is from reading the code.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | - **R-H0b knowledge: partly.**

## Re-audit (job 20261214-122259_E9R.u1.u2_audit_eca0, HEAD f53c4e5b)

Audited `bs_optimizer/theory/inbox/E9R.u1.u2.md`, contract_md5 722a5c51aa611d9d967a79825faaef05 (md5sum checked), whole contract. Verdict: PASS. No must finding. Labels: 1 seed, CE, two states, preliminary.

## The two earlier must findings
1. R-H00: fixed. The decision is the TF32 attribution in E9R.u1.md:69 and DF103 open point (2), with a record for each end state; L70 states why E9R.u1's end state (b) does not move. Both lines read.
2. R-H0b: fixed. The CPU smoke is cited (smoke_r02.log L28, L62: 2.96e-06, 3.03e-06, read again) with what it lacks.
Earlier non-blocking points are also taken up (L157-L167; |m_on - m_off| > 0 is in Verification 3; "rotations" is from reading the code).

## Checked against files
- records/facts/e9ru1_mem.json difference 2; mem/log.txt L4 (TF32 on), L28, L46, L64, L82; replay_soap.pt md5 e7be0973. As stated.
- bench/e9ru1_mem.py: g_mu is taken before opt.step(), and the live record is 0.9 exp_avg + 0.1 project(g_{k+1}) before call k+1. The Method feeds the same gradients and records the same quantity. The memory does not depend on p or the rate (weight_decay 0).
- The image sets TORCH_ALLOW_TF32_CUBLAS_OVERRIDE=1 (log L4), which sets the starting state; the off arm changes the runtime flag (bso.tf32_set), and DF58 shows results that depend on that flag. Verification 3 catches a flag with no effect.
- No entry in knowledge/INDEX.md or closed/INDEX.md has SOAP's memory with TF32 off. bench/e9ru1_soapmem.py and the output folder do not exist yet.

## Rows
- R-H00 PASS (decision, factor-10 precision, small effort). R-H0a PASS. R-H0b PASS. R-H0c PASS. R-H0p PASS (no theory object is claimed; SOAP is not a bar).
- R-H5 PASS. R-H6 PASS (0.1, 0.5, 1e-4, 10% disclosed as chosen). R-H8 PASS (numeric; e_on disclosed as not blind). R-H10 PASS (login-node GPU, under 3 min, no allocation). R-H11 PASS. R-H12 PASS (inputs pinned by md5). R-H13: run stage. R-H14 PASS. R-H1, R-H2, R-H3, R-H4, R-H7: N/A.
- R-S1, R-S3 PASS. R-S2 PASS with the first note below.

## Non-blocking
- End state (c) with an r between 0.1 and 0.5 would leave TF32 as part of the gap; record it as partial with the four numbers, not as a full withdrawal.
- The replay_soap.pt row is at knowledge/ASSETS.md:397, not :396.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | - **Next decision this changes:**
