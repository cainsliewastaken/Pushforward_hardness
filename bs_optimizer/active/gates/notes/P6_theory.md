# Theory admin instance 5 (theory_admin:t5): audit of P6 rev 1 (published Muon as a reference point). First theory note on P6.
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md` rev 1, md5 2293e655aff3f49d6c48a4fbce6863cd. Theory: BEST_STEP §8; DESIGN O1-O3, O2.6 (Newton–Schulz), §4 preconditioner row; ACCOUNTS (1). Facts: F1c, AF3, AF4, F20. Model sizes from `bench/yardstick_seq.py` line 36 (T 32, V 256, D 48, NB 2, B 32) and `bench/bso.py` line 49 (F_TOK). Calibration: PASS this session.
DECISION: what the design is understood against, per loss.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
QUOTE: bs_optimizer/theory/DESIGN.md | Errors in a direction cost in proportion to that direction's eigenvalue

## Hard rules first
- R-H0: Decision, Needed? and Lookups blocks are present. PASS.
- R-H2, R-H2a: N/A (no estimate of R, no estimator of a theory quantity in the decision; end/floor on the held-out set as in F1c/AF3).

## R-H0a: NOT_ANSWERED
Checked: the theory has no statement about Muon's step, and the 600-step end loss is outside BEST_STEP (§8). DESIGN O2.6's Newton–Schulz iteration converges to G⁺, a different object: Muon's iteration computes the polar factor of the momentum, M(MᵀM)^{-1/2}, which sets every singular value of the update to 1. In DESIGN §4's terms the theory's preconditioner target is the eigenvalue of G in each direction; Muon uses the momentum's own singular values with no curvature information, so it is a stand-in for the operator further from G⁺ than SOAP's. That is an interpretation for the prediction, not an answer to the task. So the task is a measurement.

## Prediction (R-H8; the cost part is a count, the loss part rests on facts plus O3, since the theory does not decide end losses)
- Newton–Schulz share, counted with the contract's convention (5 iterations of 4m²n + 2m³ per m×n matrix, m ≤ n) on the hidden block matrices only (per block four 48×48 and two 48×192; NB = 2): 6.6e7 flops per step, against 3F = 4.53e8 for forward and backward (F_FWD 1.51e8). Share about 13% of Muon's step, so Muon costs about 5.19e8 per step and K_M ≈ 3.753e11 / 5.19e8 ≈ 723 steps, not 780–830. P(NS share < 10%) = 10%, against the proposer's 60%. If the head (48×256) is put under Muon instead of the auxiliary Adam, K_M falls to about 680.
- Loss: on CE, F20 puts 0.954 of SOAP's one-step split in information, so the operator matters little there (ACCOUNTS (1)), and Muon's higher momentum (0.95, Nesterov) averages the gradient more than SOAP's 0.9. On MSE the residual is ill-conditioned across kernel modes and, by O3, operator errors cost in proportion to eigenvalue; Muon's unit singular values ignore that spectrum, so it should lose more there.
  - Tuned lr_M: CE 0.02–0.04 (60%), MSE 0.01–0.02 (55%), inside the first grid on both (70%).
  - Equal flops, Muon − SOAP (paired, end/floor): CE −0.005 (−0.03 to +0.02); Muon − Adam on CE +0.01 (−0.01 to +0.03); MSE +1.5 (−1 to +5), preliminary.
  - Branches: (a) 65%, (b) on CE 30%, (b) on MSE 5%.
  - The auxiliary-rate check moves the auxiliary rate (×0.5 or ×2 lower by more than 2 paired SE) on at least one loss: 30%.

## Rest of the row
- R-H00: PASS. The decision (which published steps stage 3 must explain, per loss) is one the owner opened (charter §1, §4 Muon) and the precision is the comparison's own paired SE. Effort small to medium for 2.7e13 flops.
- R-H1: PASS. Published Muon unmodified (md5 94073fa1…, commit f98f1cacc026) is named as such; no stand-in is called Muon or "best".
- R-H1b: N/A until `run_muon` exists. At the code audit: trace the parameter split (Muon on hidden 2-D matrices; auxiliary Adam on emb, pos, head and the rest) to the published `MuonWithAuxAdam` groups, and trace the flop count of Newton–Schulz to the count above.
- R-H3: N/A (no truncation of a theory object).
- R-H6: PASS. The auxiliary Adam rate is a disclosed, underived constant set from AF3; the ×0.5/×2 check at 3 seeds bounds the decision's dependence on it, and results are labelled "aux Adam rate as stated" (interim test, corrected rule). Momentum 0.95, ns_steps 5 and the auxiliary betas are the published settings, disclosed.
- R-H7: PASS. No open result bears on a published reference measurement.
- R-H8: PASS with the numbers above. Non-blocking: correct the NS share and K_M in the contract (count above), since K_M sets the equal-flop step count.
- R-H11: PASS (3 seeds; MSE preliminary). R-H14: PASS (new task, no move). R-H2b: N/A.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t5 contract_md5=2293e655aff3f49d6c48a4fbce6863cd items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=2293e655aff3f49d6c48a4fbce6863cd items=R-H00,R-H1,R-H6,R-H8,R-H11,R-H14

---
# Addendum (theory_admin:t5), after the code-trace report (`held/theory_admin3/codetrace_P1_P4_P5_P6.md`, checked against muon.py 195-208 and bso.py 413-428 as quoted there)
DECISION: what the design is understood against, per loss.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
- The count agrees with mine: Newton–Schulz 6.64e7 flops per step, 12.8% of a Muon step under the convention, K_M ≈ 723.
- Code items for the code auditor (not theory FAILs, but the contract text must change before the code is written): name `SingleDeviceMuonWithAuxAdam` (the named `MuonWithAuxAdam` calls torch.distributed and fails in the single-process bench; same file, same arithmetic at world size 1); drop "plus the momentum" from the flop count, since run_adam and run_soap count matrix products only (one convention for all arms, R-H4); route `pos` (2-D) to the auxiliary Adam by name; set the decayed lr on both groups each step; pass the auxiliary betas (0.8, 0.95) explicitly; note that the auxiliary rate taken from AF3's torch Adam (0.9, 0.999, eps 1e-8) moves a rate across different betas (a disclosed choice, covered by the ×0.5/×2 check).
- Verdicts unchanged.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t5 contract_md5=2293e655aff3f49d6c48a4fbce6863cd items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=2293e655aff3f49d6c48a4fbce6863cd items=R-H00,R-H1,R-H6,R-H8,R-H11,R-H14

---
# Theory admin instance 5 (theory_admin:t5): delta check of P6 rev 2 (md5 c9964543a8e71b1b5af8efe6a2e4420d). Supersedes my rev 1 signatures above (md5 2293e655…). Part-audit by a prediction sub-auditor (round 3), its cited lines spot-checked by me (muon.py 228/138/195–208/244; the NS count and K_M recomputed).
DECISION: what the design is understood against, per loss.
QUOTE: bs_optimizer/theory/DESIGN.md | Errors in a direction cost in proportion to that direction's eigenvalue
- Round-2 items, all fixed: `SingleDeviceMuonWithAuxAdam` named (contract L17); flop count is matrix products only, momentum and Nesterov blend excluded for every arm (L21); `pos` routed to the auxiliary Adam by name (L18); decayed rate set on both groups each step (L19); auxiliary betas (0.8, 0.95) and eps 1e-10 passed explicitly (L19; the class default is (0.9, 0.95), muon.py 244, so this matters); the rate transfer from AF3's torch Adam (0.9, 0.999, 1e-8) disclosed (L36).
- Count confirmed: Newton–Schulz 6.636e7 flops per step, 12.8% of a Muon step (5.193e8), K_M = 722.7 ≈ 723 at SOAP's 3.7531e11 (L21, L40, L55 match).
- Correction to my own rev 1 note: with the head (48×256) under Muon, NS adds 1.29e7 per step and K_M ≈ 705, not 680. The contract quotes my 680 (L55) and should carry 705.
- Non-blocking: "match" at equal flops is within 0.4% (the last evaluation at step 720 is 3.739e11; Adam's at 820 is 3.714e11, the same pattern), so state the logged total; the 600-step sweep runs cost 3.12e11 each, not 3.7e11 (the total is overstated slightly, harmless); "two 192×48" should read one 192×48 and one 48×192 per block (same flops); add F20 and DESIGN O3 to Lookups as prediction-only sources; my "P(NS share < 10%) = 10%" is now a computed number, not a prediction, and is withdrawn.
- Hard rules: Needed? (L44–51) and Lookups (L78–87) present. R-H2/R-H2a N/A.
- Prediction restated (unchanged in substance): tuned lr_M CE 0.02–0.04 (60%), MSE 0.01–0.02 (55%), inside the first grid on both (70%); equal flops (K_M 723), Muon − SOAP CE −0.005 (−0.03 to +0.02), Muon − Adam CE +0.01 (−0.01 to +0.03), MSE Muon − SOAP +1.5 (−1 to +5), preliminary; branches (a) 65%, (b) CE 30%, (b) MSE 5%; the auxiliary-rate check moves the rate on at least one loss 30%.
- Row: R-H00, R-H1, R-H6, R-H7, R-H8, R-H11, R-H14 PASS; R-H1b at the code audit (run_muon not written); R-H3 N/A.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t5 contract_md5=c9964543a8e71b1b5af8efe6a2e4420d items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=c9964543a8e71b1b5af8efe6a2e4420d items=R-H00,R-H1,R-H6,R-H8,R-H11,R-H14
