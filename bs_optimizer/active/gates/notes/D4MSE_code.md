## D4MSE: what the code review of held/D4MSE/code_r01 must check (job 20261214-023106_D4MSE_followup_15e7, HEAD 7336727, item BENCH.f1-trQ-print)

This section records the active role's ruling for the review and what was checked against the staged file. It is not a review and carries no SIGN line. Read only; nothing installed or run.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | per state M's smallest eigenvalue, tr Q_C and tr Q_Σ; the unweighted share

- MUST (R-H1, active role's ruling): `d4_onestep.py` prints, at every state (M with P^_c positive definite or not), M's smallest eigenvalue, tr Q_C and tr Q_Sigma. Basis: D4 contract (the file in the QUOTE line) L22, which D4MSE applies. D4MSE's contract is not edited. Staged code that lacks the print fails review.
- Staged file checked: `$SCRATCH/hn_logs/held/D4MSE/code_r01/d4_onestep.py`, md5 f2ce476f9588438a04fe47c418baf0b3.
  - Smallest eigenvalue: already printed at every state (the `log` call at L1305-L1308, value `mev` from L1304). This narrows the ruling's wording, which says all three are printed only in the INVESTIGATE line.
  - tr Q_C and tr Q_Sigma: printed only in the non-PD INVESTIGATE line (L1437-L1438). The MUST is unmet on these two.
  - Both matrices are in scope where the eigenvalue is printed (`QC` set at L1204, `QS_full` at L1207), so adding `float(torch.trace(QC))` and `float(torch.trace(QS_full))` to the L1308 line meets it, with no method or number change.
- Same code round, not a MUST by itself: save the two traces and the full M, directly after `M_full` (L1214). Because the MUST above is unmet in code_r01, a new round is needed, so the save belongs in it.
- A later round is checked against the same two bullets on its own md5; line numbers above are code_r01's.

FOLLOW-UP: BENCH.f1-trQ-print -> answered: bs_optimizer/active/gates/notes/D4MSE_code.md

## Code review of held/D4MSE/code_r01 (dispatcher fork of the code expert, job 20261214-023404_D4MSE_code_review_2925, HEAD 0f4d18a)

diff md5 9385142e69aa5485f53cfe7b458f58fb (md5 of MD5SUMS): d4_onestep.py f2ce476f9588438a04fe47c418baf0b3, run_d4mse.sh ec0e15e0097b9c2ecb32247cc6f252c5, smoke_d4mse.sh c90737f202475fe35b8cb73d6e716668. Contract md5 a49ddb9326dabfade86f373b081deca4 (the wrapper pins it). Base: bench/d4_onestep.py md5 14a855ac0211e1b15ae6dc3e4053b624. Read only; nothing installed or rerun.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | "h decides" a late state (k = 300, 500, 550) where |c* Δᵀh| ≥ ½c*²ΔᵀMΔ

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the code adds loss branches to one-step order-1 oracle readings at θ_k; no new claim about training, the best step or R.

### Checked and found in order
- Object and code (R-H1): squared-error per-sequence score 0.5 Σ_O (z − y)², mean over positions; H = I in uGu_on and per_tensor_grams, the same G as stepgap.Gv's mse branch. Smoke (7) compares score, G v and uGu with the direct forms; (3) compares the Grams, n, h, the jackknife and Φ₁ with dense G. h_split's two terms are Method 9's: wt = ½c*²ΔᵀMΔ, ht = c*Δᵀh at the full-data gains, identities against the jackknife's D with and without h checked in (3).
- Method 2, 3, 5, 7, 8, 10: rate 0.015, K 600, seed 5; mse_s5.json md5 a9c0fb6c; held-out rule equal or ≤ 1e-4 labelled "not bitwise", else INVESTIGATE; 1000 MINRES iterations; no stop at k = 150 only; token and target md5 recorded and asserted on a later replay; no CE pins, references or strings on MSE; a gated onestep needs YD4DUMP=1 and A3 coupled.
- Wrapper: run_d4.sh's stages and checks; differences are the contract md5, the pins, the MSE refusals, the pool reference and the roots. Run specs of the contract match its environment and pass lines.
- CE path: held/D4MSE/ce_regress holds the staged d4_onestep.py (md5 f2ce476f) and ends SMOKE OK. MSE smoke run_20261214_022436_1960942 ran the three staged md5s and ends SMOKE OK.
- The field gate (node/swarm/pipeline.py L536-L570) does not scan a predecessor's log for stop words, so the smoke's forced INVESTIGATE lines do not block d4mse_repro_s5.

### Findings
1. MUST (R-H1; the ruling in the section above): tr Q_C and tr Q_Σ are printed only in the non-PD INVESTIGATE line (d4_onestep.py L1437-L1438). The per-state line (L1306-L1308) prints M's smallest eigenvalue only. Fix: add float(torch.trace(QC)) and float(torch.trace(QS_full)) to that line.
2. MUST (R-H1; contract "What each outcome changes"): h_reading (L388-L390) does not count a late state with M not positive definite (h_decides None, L1067) toward "h decides", then asserts "h does not decide". With one such state, one deciding state and two "not ahead" states it prints "h does not decide, 5W ~ pooled: the pooled target stays the next derived design's default" and calls D4.m1 a CE question only; h at one late state was never read. The contract defines no such exclusion, and the theory audit passed the contract reading such a state as deciding (no target set). smoke_d4mse.sh L156 asserts the present behaviour. Fix: the count used for the reading includes the unread states (ndec + nna >= 2 reads as "h decides", stating how many were not read); change that smoke assertion with it.
3. Not a MUST (same round): save the two traces and the full M after M_full (L1214), as the section above asks.
4. Not a MUST: the MSE LABEL (L251-L253) drops the CE label's clause "5W weighting a design choice, not the theory's step"; the theory audit's W5 asked to keep it.

VERDICT of this review: FAIL (findings 1 and 2).

## Code review of held/D4MSE/code_r02 (dispatcher fork of the code expert, job 20261214-025627_D4MSE_code_review_8aa8, HEAD e15c1a1)

diff md5 c02d9e2b4c63cef1acd2f0b60cdd0e10 (md5 of MD5SUMS; md5sum -c OK): d4_onestep.py cbef2c26bb5260d42c81ce0ca7a57f50, run_d4mse.sh ec0e15e0097b9c2ecb32247cc6f252c5, smoke_d4mse.sh 514bd1bec5929baa077029a2e255cc20. Contract md5 a49ddb9326dabfade86f373b081deca4 (recomputed; the wrapper pins it). Base: bench/d4_onestep.py md5 70ce0ef147f7a1af94cef7bfe996c3ae (D4.m1 installed, b102c66). Read only; nothing installed or rerun.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | "h decides" a late state (k = 300, 500, 550) where |c* Δᵀh| ≥ ½c*²ΔᵀMΔ

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: one-step order-1 oracle readings at θ_k; the order and kernel truncation are stated in the contract's Object block; no claim about training, the best step or R.

### The findings of the code_r01 review
1. Met: the per-state line prints M's smallest eigenvalue, tr Q_C and tr Q_Σ whether or not M is positive definite; results.json also holds both traces and M. Smoke (3) asserts the line at both states and the saved M's smallest eigenvalue.
2. Met: h_reading counts an unread late state toward "h decides" (ndec + nna >= 2) and says how many were not read. Smoke (7) asserts the case that failed in r01 and the case where one unread state leaves "h does not decide".
3. Done (save of the traces and M). 4. Done (the MSE LABEL carries the design-choice clause).

### End to end
- Against code_r01 the change is the rebase on D4.m1's installed additions plus the four items above; against bench HEAD the diff holds D4MSE only. The checks of the r01 review's "found in order" section apply to unchanged lines.
- CE path: ce_regress_r02 (md5 cbef2c26) ends SMOKE OK; CE adds only the two traces on the log line and three record fields.
- D4.m1 path under the new file: m1_regress_r02 (md5 cbef2c26) ends SMOKE OK.
- MSE smoke run_20261214_024205_2139114 ran the three staged md5s: SMOKE OK, dense checks and units pass, no stop marker in the passing logs.
- Wrapper: unchanged since r01; it refuses YD4M1 and YD4M1REF in a gated run. d4_onestep.py sets repro_ok in a full replay (the flag the pool reference and onestep read).
- Sign record (P6): the real-loss contrast is a difference of decreases (A3 minus A2), the same sense as D_A3 - D_A2.

### Not a MUST
- Installing this file changes bench/d4_onestep.py from 70ce0ef1 to cbef2c26. D4.m1's code signature was given on 70ce0ef1 and node/done.txt has no d4m1 run, so D4.m1's run needs its code md5 bound again after this install (the contract's Code section expects the shared file; the CE and D4.m1 smokes pass on the new file).

CODE: PASS

## Re-sign of D4MSE after the install of D4.m1.u1 (dispatcher fork of the code expert, job 20261214-031408_D4MSE_followup_eeb9, HEAD 0b8da0e)

bench/d4_onestep.py is now md5 3e6387fdab71a1b1bbb29eca1f4765ab (install 0d51f1a); D4MSE installed cbef2c26bb5260d42c81ce0ca7a57f50 (56ac610). run_d4mse.sh ec0e15e0097b9c2ecb32247cc6f252c5 and smoke_d4mse.sh 514bd1bec5929baa077029a2e255cc20 are unchanged and pin no md5 of d4_onestep.py.

QUOTE: bs_optimizer/theory/inbox/D4.m1.u1.md | (ii) the product of the factors equals g_u° to 1e-9 relative

### What changed, and the signed runs
- Diff cbef2c26 -> 3e6387fd: a docstring paragraph (L136-L140) and additions inside the `if DUMP:` block of one_state (L1425-L1438). No line outside them.
- d4mse_repro_s5: stage repro, YD4DUMP unset; the block is not reached. Same path as before.
- d4mse_onestep_s5: YD4DUMP=1, so the block runs. It forms h_c (h_term at c), xAxt, e_b, u_b and adds them, with arrays the run already holds, to gain_k<k>.pt. Every name it reads is bound at one_state's top level (no branch, no MSE/CE condition); it rebinds none; no product with J or G; the readings, rule, log values and results.json fields are computed from the same arrays as before. Two things differ: gain_k<k>.pt has more keys, so its md5 (recorded in gain_dump) differs. Extra memory is one parameter-sized difference per tensor at a time.
- The new keys are D4.m1.u1's; no D4MSE reading or PREDICT key reads the gain file.
- Run: the installed smoke_d4mse.sh on the installed files (login05, CPU, HEAD 0b8da0e, the D4MSE files are HEAD's): SMOKE OK, every check met, including dense checks on squared error with YD4DUMP=1 and the saved gain arrays. Log $SCRATCH/hn_logs/held/D4MSE/smoke_stdout_resign_eeb9.txt; outputs held/D4MSE/smoke/run_20261214_031648_59645.

### For the coordinator (not a finding against D4MSE)
- The RESIGN line below has no reader: the only RESIGN string under node/ and bench/ is the job text in node/swarm/pipeline.py (resign_others). The task record swarm/tasks/D4MSE.json still has installed_files d4_onestep.py = cbef2c26, and run_gate (pipeline.py, "installed file %s changed since install") will refuse d4mse_repro_s5 and d4mse_onestep_s5.

FOLLOW-UP: D4MSE-resign -> answered: bs_optimizer/active/gates/notes/D4MSE_code.md
RESIGN: PASS 3e6387fdab71a1b1bbb29eca1f4765ab
