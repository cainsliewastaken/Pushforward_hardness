# Tb.m1.u1.u1 audit, active role (job 20261214-130130_Tb.m1.u1.u1_audit_6afd)

CONTRACT: bs_optimizer/theory/inbox/Tb.m1.u1.u1.md, contract_md5 be0612bf9eb986f38b78830c346edb34 (md5sum checked; job HEAD 085fde55). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; no run. VERDICT: PASS.

DECISION: Next decision: the first change a per-group design contract makes to the matrix group's information under a polar (Muon-type) rule: a change against batch noise (more averaging) or a change against memory (transport, Theorem 3.2, or a shorter window).

QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.u1.md | Stop condition: one pass at state 500, matrix group only. No state 150 (rays cap-set)
QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.u1.md | the loss 0.5252 to 0.0939 is not batch noise at this averaging **if x's draw is typical**

## Checked
- Source: records/facts/tbm1m1_dirs.json difference 1 is this question (cover partial, opened Tb.m1.u1.u1); DF113 says it is not measured; Tb.m1.u1 excludes every matrix corner. No other fact in knowledge/facts answers it.
- Numbers: K00 0.0939, K01 0.2822, K10r 0.5252 with intervals match tbm1_gpu2.log L71, L73, L74 and DF106 L10, L12, L13; midpoint 0.3096. results.json md5 b9f77220 matches. THEORY L494 and L498 are Propositions 5.2 and 5.3 at the job HEAD.
- Item 1 by hand: M = 0.0975 g_{k+1} + sum_{j>=1} 0.045125*0.95^(j-1) g_{k+1-j}; sum of squares 0.03039 (32.9 batches); mean age 18; tail beyond j = 191 is 0.9025*0.95^191 = 5.0e-5.
- Item 2: 0.0304 C against C/32 = 0.0313 C. K's numerator is the F decrease of T(y) on a line chosen on A; F and A are independent of x and of the fresh batches, and r enters only the common denominator. So T(x) and T(M_f) are comparable although r is built from x.
- bench/tb_m1.py: w_mu is T of the unprojected mask of g_D with rate and shape factor (projection removes 2e-15 of x), so gate 3 compares like with like. PREDICT ranges and the label tbm1u1u1_gpu are well formed. 3 x 192 + 1 = 577 batch gradients, three block solves (about 25 s each in the parent) and eleven lines fit the stated minutes.

## Items
- R-H00 PASS: the two readings give different first changes (averaging, or transport / shorter window); precision is a side of the midpoint over three draws; effort small, about 5 login-GPU minutes, no allocation.
- R-H0a-c PASS: item 2 gives the noise part's expectation (near 0) from second moments only, with one draw of the corner; the spread over draws and the nonlinearity of T are not covered by a statement or an output, which is what the run adds. Reused products named with md5; Tb row of closed/INDEX.md L39 asks no noise-or-memory question. R-H5 PASS. R-H14 PASS (recorded difference). R-S3 PASS (one run).
- R-H6 PASS: constants listed as underived; labels preliminary, one seed, block-restricted stand-ins. R-H8 PASS: three numeric ranges, P2 and P3 stated as guesses. R-H10 PASS (CPU smoke, then login GPU). R-H13 N/A here (run_task.py runs check_repro at launch).

## Non-blocking (for the code role and the merge)
1. The PREDICT keys keep "_a_" from the parent, where it named the aux group. For Kf_muon_a_500 and Kf_block_a_500 the contract does not say which draw or mean is scored: take draw rho = 1, print all three, and say so in the script.
2. Item 3 lists Nesterov's extra weight on g_B inside L. M_f carries the same weights w_j as M, so that weight is common to K_f and K10r and is not part of L. L is staleness and the seen-batch term.
3. Gate 4: the momentum recursion from a zero buffer gives the unrenormalised weights (sum 1 - 5e-5); compare before renormalising, or the 1e-12 gate cannot be met.
4. The cos2_G records are taken on D against a ray built from x, so K10r's cos2 shares x's noise with the ray and a fresh corner's does not. Do not compare those records between x and M_f; the reading is on F.
5. A "noise" row would also put in question item 2's second-moment argument (T is nonlinear), not only x's draw.
