# E9R.u1.u3: active audit (job 20261214-120833_E9R.u1.u3_audit_a131, HEAD b131b43b)

Audited `bs_optimizer/theory/inbox/E9R.u1.u3.md`, md5 1533150c7000faec1335cea30dbbb8b3 (md5sum gives 1533150c7000faec1335cea30dbbbb8b3 prefix; full contract_md5 as in the job). Labels: 1 seed, CE, two states, preliminary. Verdict: BLOCK, one sentence; no run is needed to fix it.

## The block
L44: "So no property of the preconditioner's eigenbasis enters the ratio". False. SOAP divides m by sqrt(v) entry by entry in its eigenbasis (soap.py step: exp_avg / (sqrt(exp_avg_sq) + eps), then project_back). The orthogonal rotation back keeps the norm of the quotient; it does not make the quotient's norm the same in every basis. Two coordinates, g = (2, ±1) alternating, long averages: identity basis (m/sqrt v)^2 = (1, 0), rho^2 = 0.5; basis turned 45 degrees: 0.8 in each, rho^2 = 0.8. So rho_S, a factor of the ratio, depends on the eigenbasis (L41 itself defines it "in the eigenbasis"). The sentence is the note's answer to the preconditioner option in its own Decision (L11).
Auditor's reading (from replay_soap.pt, identity basis, same m/v averages, k = 150, 500): rho 0.216, 0.232 against SOAP's 0.222, 0.250. So on these gradients the basis moves rho by about 0.03 and 0.08 in the logarithm; that is a reading on one trajectory, not the general statement.
Minimal fix: replace L44 by what holds, e.g. "rho_S is taken in SOAP's eigenbasis, so the basis enters it; rotating back preserves its norm. The ratio is two published direction sizes (one of them basis-dependent), two published rates and two block norms left by the two paths." Result "neither" stands.

## Numbers (recomputed, CPU, $SCRATCH/hn_logs/audit_E9Ru1u3/rc.py)
- rho_S 0.22240, 0.24976; rho_M 0.12755, 0.11980; 40-call ranges as L35; absolute ratios 1.090, 1.303; products 1.361, 1.508. Agree.
- Block norms 19.28 / 24.08 (table prints 24.09; 24.0850) and 25.06 / 29.00. Agree.
- Pooled EMA ratio 0.215, 0.231 (L47). Agrees.
- Identity L25: exact; schedule (L23) matches e9ru1_mem.py L235 and bso.muon_set_lr. Logs: rate -0.470; size +0.556, +0.735; norm +0.222, +0.146; sum 0.31, 0.41 = ln 1.36, ln 1.51.

## Rows
- R-H00 PASS (decision, precision 0.1 in the log, effort small). R-H0a PASS (partly; THEORY L158, L716). R-H0b PASS (E9R.u1.m1.md L50, L54, L72 say what is cited; knowledge grep: no earlier split). R-H0c PASS.
- R-H0p PASS: references not a bar; no several-step claim. R-H1 FAIL (L44, above). R-H5 PASS. R-H11 PASS (labels). R-H14 PASS (new task). R-S3 PASS.
- R-H6, R-H8, R-H10, R-H13 N/A (no design, run or code).
- R-H12: the numbers name the replay files and md5; the recompute script is not saved and no commit is named (DF103: replays at b0ae430e). Non-blocking.

## Non-blocking
- L40: sigma = 0.88, 0.83 is rho_M * sqrt(48), not a measurement of the Newton-Schulz output (L63 has no SVD): say "implied". "The shape and the iteration set it" overstates: the output's singular values also depend on the input's spectrum, and sigma differs between the two states.
- L63: add "script not saved; replays written by code at commit b0ae430e".

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u3.md | So no property of the preconditioner's eigenbasis enters the ratio

Correction to the header line: the parenthesis there is a typing error. md5sum of the audited file is 1533150c7000faec1335cea30dbbb8b3, equal to the job's contract_md5.

## Re-audit of the revision (job 20261214-122926_E9R.u1.u3_audit_9e94, HEAD fe5f507a)

Audited md5 8a88ace0431f4140a1c04ed054061d83 (md5sum checked). Verdict: PASS. Labels: 1 seed (5), CE, two states, preliminary.

- The diff against 1533150c touches three places: the THEORY cite (now L724, which holds "level of the line-optimal rate ... not derived"), the SOAP bullet, and the closing sentence of the answer. The false clause is gone. The new text says the elementwise quotient depends on the basis, rotating back keeps only its norm, the basis enters the ratio through rho_S, and its share is not split. That answers the must finding of all three earlier audits.
- Recomputed on CPU from the two replay files (same script as the last audit): rho 0.22240, 0.24976 (SOAP), 0.12755, 0.11980 (Muon); block norms 19.28, 25.06 (SOAP), 24.08, 29.00 (Muon); pooled ratio 0.215, 0.231. The table and the products 1.36, 1.51 stand.
- Rows: R-H00, R-H0a, R-H0b, R-H0c, R-H0p, R-H1, R-H5, R-H11, R-H14, R-S3 PASS. R-H6, R-H8, R-H10, R-H13 N/A (no design, run or code). Result "neither" opens no run; revive T1, T2 are stated.
- Left as they were, non-blocking, not filed as findings on a pass: sigma is implied by rho_M*sqrt(48), not measured; 24.09 should read 24.08 and the k = 500 lower rho_S 0.225; the recompute script is not saved and the replays' commit (b0ae430e, DF103) is not named; "Tried before" could name E9R.u1.m1. The knowledge record should take "implied" for sigma.
