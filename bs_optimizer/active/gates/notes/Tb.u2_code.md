# Tb.u2 code review, round 1 (held/Tb.u2/code_r01/, MD5SUMS md5 ec5b8be7294a10eaa3cec97828bb0ea8; HEAD aa1b8c0)

RULINGS (BEST_STEP, as quoted in the contract) and whether the code obeys them:
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed. No damping in the CG (M = identity); everything is Phi_1 and labelled a stand-in (tb_u2_ritz.py L2-L5, LABEL L31).
- "Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"." (§1): obeyed; nothing is called a best step.
- "Anything about more than one step or about the final loss." (§8): obeyed; one saved state per loss.

Files checked: tb_u2_ritz.py md5 15d5c52de181601476df2db8927be0ea, run_tbu2.sh md5 e5c8684b7aaf9f46e63580f3cdbdbbf5 (both match MD5SUMS). Contract md5 5167eedba1f5c472b1bfee54f79e819d = CONMD5 (run_tbu2.sh L22) and CONTRACT (tb_u2_ritz.py L30).

Theory-to-code trace (R-H1):
- CG loop (tb_u2_ritz.py L166-L196) against bench/stepgap.py cg L98-L118 with M = identity: same d, r, q, alpha = rz/qGq, q = (rn/rz) q + r. Agrees. The block mask on input and output is tb_split.py's restricted.
- T_k (quadrature, L52-L65): B upper bidiagonal gives (B^T B)[j,j] = 1/alpha_j + beta_{j-1}/alpha_{j-1} and off-diagonal sqrt(beta_j)/alpha_j, as contract item 1; theta = sigma^2, weights = squared first components of the right vectors; Delta_k = 1/2 |g|^2 sum w/theta. Agrees. rho50 is summed from theta_max downward. Agrees.
- Hc (L134-L144): stepgap.Gv with H replaced by I - 11^T/V, same normalisation N = rows x T; g_D unchanged and in its range. Agrees.
- B (L125-L132): 1/2 mean over positions of expm1(-log p_y) = 1/2 mean(1/p_y - 1). Agrees with contract item 2.
- D: ys.draw(N, seed 31001), TF32 off, float64, as tb_split.py's set D. Groups by bso.muon_split, checked against the replay names. Agrees.
- Checks (i), (ii) and the rows C1, C2 (L283-L290, L308-L311) and C3's thresholds (L312-L325): as contract L45 and L50-L52.

Inputs checked on disk: the four pinned md5 (replay and s150 results.json, ce and mse) match the files; the keys the script reads exist (mode, complete, usable, settings, manifest theta_150, names; rays.x.snapshots 64 and 250 order1_decrease; settings state 150, YN 64).
Code smoke (held/Tb.u2/smoke_r01, CPU, N = 4): solves on both losses end with checks_failed 0, check (i) at 1e-15; read runs on copies. Check (ii) is not exercised by the smoke.
Times: Tb smoke RAY rows give 16-45 s per 250 iterations at N = 64; the hard limits 14m (N = 64) and 44m (N = 1024) cover that estimate and are inside 1.5 x the stated minutes.

Finding 1 (must). The wrapper cannot start a run by any route. run_tbu2.sh L28-L29 require runq.sh (wc_check_runq, label read from the runq lock), and the run specs launch "./runq.sh tb_u2_<x> ./run_tbu2.sh". runq.sh calls bench/gate_check.py with GATE, and gate_check.py L811 refuses a task id with a dot. Checked read-only: "python3 -I -B gate_check.py Tb.u2 tb_u2_ce64 -- ./run_tbu2.sh" prints "GATE REFUSED Tb.u2: bad gate id 'Tb.u2'", exit 77. Calling the wrapper directly under node/swarm/run_task.py is refused too ("not launched by runq.sh", wrap_common.sh L55). The wrapper's own comment L6-L7 notes the dot but only for the GATE variable. Fix, as bench/run_d4.sh L9 does: no runq lock requirement; take the label from an argument or from YOUT (run_task.py passes the VAR= words through bash -c, and holds the lane lock and runs check_repro itself). The run spec commands in the contract record must drop "./runq.sh <label>" to match (record field of the theory role, not of this diff); runq.sh and gate_check.py are not to be edited.

Finding 2 (not must). tb_u2_ritz.py L322 puts the smallest saved k into the decision string and L326 compares the strings, so two groups that both decide (i) with different k print "C3: mixed". The contract's "mixed" is a disagreement between (i) and (ii). Per-group lines stay correct.

Finding 3 (not must). tb_u2_ritz.py L176-L196 save no snapshot at the iteration where CG stops (stepgap.cg does, L119-L120): a stop between saved k loses the last iterate's values, and a stop before k = 32 leaves snapshots empty, on which read's max() raises. Unlikely with a positive semidefinite operator in float64.

Verdict: fail (finding 1).

DECISION: how Tb's full-size ray fractions on CE are read: raise the CG iteration count in a revision of Tb, or remove the restricted-ray fraction from Tb's outcome (a)
QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | is printed as a label (`over_loss_<x>_<N>`) and enters no rule
DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)

# Tb.u2 code review, round 2 (held/Tb.u2/code_r02/, MD5SUMS md5 c12c2e7aee23a5f0b00ee4e3ba4f22c0; HEAD e15c1a1)

RULINGS (as in round 1) and whether the code obeys them:
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; CG has M = identity, everything is Phi_1 and labelled a stand-in (tb_u2_ritz.py L2-L4, L31).
- "Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"." (§1): obeyed; nothing is called a best step.
- "Anything about more than one step or about the final loss." (§8): obeyed; one saved state per loss.

Files: tb_u2_ritz.py md5 744fa391472d08fefb2cf32cfea9f425, run_tbu2.sh md5 7dfdecfc3b06f91024bffffbcd560150 (match MD5SUMS). Contract md5 5167eedba1f5c472b1bfee54f79e819d = the file = CONMD5 (run_tbu2.sh L22) = CONTRACT (tb_u2_ritz.py L30).

Round-1 findings:
- code.1, wrapper half: fixed. No runq lock requirement; the label follows from YOUT (L28-L37), a differing YLOSS/YN/YCGIT is refused (L41-L43), GATE=Tb.u2 is required (L20). bash -n passes; four refusals run on the smoke copy (same md5) each gave exit 3 and wrote nothing. Under run_task.py the command gets GATE, REPRO_LOG, SCRATCH and lane 0, which is all the wrapper needs. TLIM is inside run_task's 1.5 x stated minutes for all five labels.
- code.1, record half: NOT done (below).
- code.2: fixed (L337-L344): "mixed" now only when the two groups' outcomes differ, not their smallest k.
- code.3: fixed (L194-L213): a stop keeps the last completed iterate; rn = 0 counts the step (beta 0 is outside quadrature's beta[:k-1]); no iteration is a failed check. smoke_r02/stop4: stop at iteration 39, snapshot k=38 saved, check (i) holds. A non-finite |r|^2 exits 8, so the d already updated there is never read.

Trace against the contract (R-H1): the CG loop, T_k, Hc, B, D, groups, checks (i), (ii) and rows C1-C3 are unchanged from round 1 apart from the lines above and agree. The four pinned md5 match the files on disk. $SCRATCH/hn_logs/bso_Tbu2 does not exist yet.

Time note, not a finding: scaling the smoke's 16-45 s per 250 iterations at N = 64 linearly to N = 1024 and four CE solves gives up to about 48 min against the 44 min limit of ce1024; scaling below linear is expected. A timeout leaves complete = false and the readout refuses it.

Open, outside this diff (not fixable by a code round): the contract record's five run commands still start "./runq.sh <label>" (records/pipeline/Tb.u2/revise_5167eedb.json, and the task's run_specs). bench/gate_check.py refuses the id "Tb.u2" (read-only call repeated today: "bad gate id 'Tb.u2'", exit 77), so as recorded no run of this task can start, with this code or any other the code role may install. Each command has to become "GATE=Tb.u2 ... ./run_tbu2.sh [read]" (the forms in run_tbu2.sh L6-L7) before the first launch. No revise job is made for this by the pipeline (the record has run specs and no audit must), so it is sent to the coordinator. If code is installed first, the launch of tb_u2_ce64 will spend a check_repro run and then be refused with exit 77.

Verdict: pass (the staged code). It does not mean the runs can start; see the open item.
