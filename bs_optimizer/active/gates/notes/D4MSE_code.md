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
