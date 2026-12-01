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

---
# theory_admin:t5, re-check of P6 rev 2 for the P1 error (ESTIMATORS E10)
DECISION: what the design is understood against, per loss.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | So whether a step is capped is not a choice: a reference step, or a design that approximates it, stays in R by definition.
- P6 measures published Muon unmodified as a reference point; no option, rule or design arm concerns a cap or leaving R. Muon's steps are not constrained to R; that is a property of the published optimizer, measured, not a design choice of ours. If a Muon run diverges, E10 item 5 applies: it is class (i) or (ii-b), and the run should log the per-step update norm so that the class can be read; non-blocking.
- Verdict unchanged.
R-H0a: NOT_ANSWERED
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=c9964543a8e71b1b5af8efe6a2e4420d items=R-H0a,R-H8

---
# theory_admin:t6, full audit of P6 rev 3 (2026-11-29; R-H0p on the whole contract; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P6_theory_draft.md`, spot-checked against the contract and ESTIMATORS E10)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, md5 1713ed2593ac4a51754cc22a4a3f13c5. Calibration: PASS 12/12 (PC1–PC12) this session. Not the author.
RULINGS:
- BEST_STEP line 191 "Anything about more than one step or about the final loss." — VIOLATED in wording: the theory-admin prediction block (contract line 55) says "the loss part rests on facts plus O3"; O3 is a one-step order-1 statement and cannot support an end-loss prediction.
- Charter §1 "There is no bar" — obeyed ("lower", not "beats").
- Owner, 2026-11-29 (charter appendix): "If an analytic function diverges, that's a problem with the theory." / ESTIMATORS E10 item 5 — the classification rule is not workable as written (below).
- BEST_STEP line 21 "No frozen-kernel statements." — line 48 uses G⁺ (the order-1, current-kernel operator) without its truncation label, in an unproved ordering claim.
OWNER QUESTION: none (Muon is a published reference; no design choice of ours uses an excluded object).
R-H0p: FAIL
QUOTE: bs_optimizer/theory/ESTIMATORS.md | A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of $\rho(u)$ with its error (or a check that the step was inside). Contracts that can diverge log both.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | **Per-step log** (theory t5, E10 item 5): the update norm per step, so that any divergence can be classified (i) or (ii-b).
- (1) An update norm does not place a step inside or outside R (R is not a ball; BEST_STEP §0 line 9, Theorem 3), and class (ii-a) is left out (a Muon step inside R that raises the loss is (ii-a): its direction is a stand-in). That advice was t5's; it is withdrawn here.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | the cost part is a count, the loss part rests on facts plus O3
- (2) End-loss predictions are labelled as partly theory-backed (BEST_STEP line 191). "P(NS share < 10%) = 10%" puts a probability on a computed number.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | In DESIGN §4's terms it is a stand-in for the operator further from G⁺ than SOAP's.
- (3) theory/ has no such ordering, and no O3 distance has been computed: this misstates theory/ (R-H0p). "With no curvature information" is also not right: the exact polar factor (MMᵀ)^{-1/2}M is Shampoo's form built from the momentum alone.
- R-H0: the blocks are present and R-H0a/b/c are correct; the Lookups line "Theory relied on: none" is inaccurate (E10 item 5 and O2.6 are used).
- Row: R-H00 PASS; R-H1 PASS (published update described, the exact polar factor named a stand-in); R-H1b: flop counter traced by the sub-auditor (bso.py, muon.py), see prediction; R-H2/R-H2a FAIL through (1) (the inside-R check needs the root test with its error: ACCOUNTS (7) — 2–9% only at stage-1a points, no bound at edge points); R-H3 FAIL (O3 and G⁺ unlabelled); R-H4 PASS (published, unmodified, swept, 3 seeds); R-H6 PASS (auxiliary rate disclosed, checked); R-H7 PASS; R-H8 FAIL (2); R-H11 PASS; R-H14 PASS.
- Theory admin's prediction (replaces t5's): the theory decides no end loss (§8 line 191). Computations only, from the code: Muon step 5.193e8 flops, Newton–Schulz 6.64e7 (12.8%); K_M = 723; at step 720 training flops 3.739e11, ratio 0.9963 to SOAP's 3.753e11; smoke 5.193e9 flops at k = 10, 1.039e10 at k = 20. The end/floor expectations stay with the proposer, labelled fact-based.
- Required fixes: (1) a divergence rule that can classify: on a non-finite or blown-up loss, save the last states and steps and check with the root test (order K stated, error per ACCOUNTS (7)) whether each step was inside R; list (i), (ii-a), (ii-b), (ii-c); (2) replace the t5 prediction block with the one above, drop "plus O3" and the P(NS) line; (3) delete the line-48 ordering claim, or say theory/ has no statement on Muon's operator and its O3 distance to −G⁺ [truncation: order 1, kernel at θ, R dropped] is not computed; (4) correct the Lookups theory line. Non-blocking: w1 is 192×48 and w2 48×192 (scale 2 and 1); sweep runs 3.12e11 flops each; 3.739e11 / 0.9963; S′ range is the authors' empirical description; RUNS.md rows and SCORED lines for check_repro and the smoke.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=1713ed2593ac4a51754cc22a4a3f13c5 items=R-H0a
ROW: FAIL
SIGN gate=P6 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=1713ed2593ac4a51754cc22a4a3f13c5 items=R-H0p,R-H2,R-H2a,R-H3,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, addendum (2026-11-29): owner ruling on divergence classes
QUOTE: bs_optimizer/CHARTER.md | Yes, if it diverges inside the radius of convergence, it's a software bug.
- Fix (1) now reads: on a non-finite or rising loss, save the last states and steps and check with the root test whether each step was inside R. Then classify under ESTIMATORS E10 item 5's new classes: (i) left R or unclassified (no error bound means unclassified, never inside); (ii) a non-finite loss from a step known inside R is a software bug; (iii) a multi-step rise with every step inside R is a property of Muon's steps, a finding to explain (BEST_STEP §8 line 191). The earlier "(ii-a), (ii-b), (ii-c)" in my note is superseded.
- Verdict unchanged.
R-H0a: NOT_ANSWERED
ROW: FAIL
VERDICT: BLOCK

---
# theory_admin:t6, round 4: P6 rev 4 (2026-11-29; R-H0p on the whole contract, then my round-3 findings, then the row; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P6_r4_draft.md`, the blocking lines re-read by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, md5 a83183ee0fd5df4bc979ed1effeb7013.
RULINGS: owner, charter appendix 2026-11-29, "Yes, if it diverges inside the radius of convergence, it's a software bug." With ESTIMATORS E10 item 5, class (i) is "left R or unclassified", never "inside", wherever R is known only by an estimate without an error bound. BEST_STEP line 191, "Anything about more than one step or about the final loss.", is obeyed (computations only). Charter §1, "There is no bar", is obeyed.
OWNER QUESTION: none.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | (iii) a multi-step rise with every step inside the estimate is a property of Muon's steps, a finding to explain (§8 L191).
- (1) Class (iii) is assigned from the root-test estimate. E10 defines it by "every step inside R", and with no error bound a step inside the estimate is "(i) unclassified". The contract's own L114 and L117 say this, so its classes overlap.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | (error per ACCOUNTS (7); no bound against R at edge points)
- (2) The 24→32 change is a self-consistency spread, not an error (charter §2, ACCOUNTS (7)), and no error bound against R exists anywhere, not only at edge points. This wording came from my round-3 fix (1) and was wrong; corrected here.
- (3) "the arithmetic check" and the root test's point set are undefined. bso.py calls series.taylor on the batch, which gives a batch-only estimate. The radius must be rootR.radius, not r_lin.
- Round-3 findings: fixes 2, 3 and 4 are made (computation-only prediction block, the ordering claim removed, Lookups corrected). Fix 1 is partly made: the update norm is gone and the replay added, but (1)–(3) above remain. Non-blocking: the shapes at L31, the RUNS.md and SCORED lines for the smoke, and items 8–10 are not fixed.
- Row: R-H2 FAIL (1); R-H2a FAIL (2). R-H8 FAIL: the replay has no cost and no bound on how many replays run (about 3.2e11 flops per 20-step replay on batch inputs, 5.1e12 on the 512-sequence held-out set; with up to 18 runs diverging, up to about 9e13, about 3× the stated worst case). R-H1b: the flop convention is traced; run_muon and sweepM.sh are not yet written. R-H00, R-H1, R-H3, R-H4, R-H6, R-H7, R-H11 and R-H14 PASS.
- Prediction (computations only; the theory decides no end loss): unchanged from round 3. Muon step 5.193e8 flops, Newton–Schulz 6.64e7 (12.8%); K_M = 723; 3.739e11 at step 720, ratio 0.9963; smoke 5.193e9 at k = 10 and 1.039e10 at k = 20.
- Required fixes:
  - (a) Replace the "error per ACCOUNTS (7) …" wording with "the 24→32 change is a self-consistency spread, not an error bound against R; no error bound against R exists".
  - (b) Steps inside both estimates are recorded as "(i) unclassified: inside the root-test estimate at K = 24/32 on <point set>"; a step past either is "(i) left R (by the estimate)"; class (iii) only for steps known to be inside R, which this run cannot establish.
  - (c) Define the arithmetic check: which tensors, and what outcome. A fault in our code is a bug in any class.
  - (d) Name the point set and say the radius is rootR.radius.
  - (e) State the replay's cost and a bound on the number of replays.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0a
ROW: FAIL
SIGN gate=P6 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0p,R-H2,R-H2a,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 5: P6 rev 5 (2026-11-30; R-H0p on the whole contract, then my round-4 fixes, then new text; the round-4 sub-auditor re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P6_r5_draft.md`; fixes re-read by me at lines 88 and 113–121)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, md5 83d22438c58b08d1350a10bf12c912ca.
RULINGS: owner, 2026-11-29, "Yes, if it diverges inside the radius of convergence, it's a software bug." — obeyed: class (iii) needs steps known inside R, and steps inside the estimates are "(i) unclassified". BEST_STEP line 191 — obeyed (computations only). Charter §1, "There is no bar" — obeyed.
OWNER QUESTION: none.
R-H0p: PASS
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | **(iii) a multi-step rise with every step known inside R:** a property of Muon's steps, a finding to explain (§8 L191).
- Round-4 fixes:
  - (a) "self-consistency spread, not an error bound", at L113: done.
  - (b) classes, L115–118: done.
  - (c) arithmetic check, L119–121: done.
  - (d) point sets and rootR.radius, L113: done.
  - (e) replay cost and bound, L88: done.
- Row: R-H00, R-H1, R-H1b (flop convention traced; run_muon and the replay code at the code audit), R-H2, R-H2a, R-H3, R-H4, R-H6, R-H7, R-H8, R-H11, R-H14 PASS.
- Non-blocking:
  - The muon.py asserts are at lines 240 and 247, not 239 and 246.
  - Give the replay cost per replayed step (about 2.7e11 on both point sets), since the window can exceed 20 steps.
  - The replay's saved state must include the optimizer state and the batch index.
  - Charter §4's "Muon on the 2-D weight matrices" against the published split (emb, pos and head on the auxiliary Adam) is for the main agent to align.
  - Round-4 wording items N3 and N6 remain.
- Prediction (computations only; the theory decides no end loss), unchanged: Muon step 5.193e8 flops, Newton–Schulz 6.64e7; K_M = 723; 3.739e11 at step 720, ratio 0.9963; smoke 5.193e9 at k = 10 and 1.039e10 at k = 20.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=83d22438c58b08d1350a10bf12c912ca items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=83d22438c58b08d1350a10bf12c912ca items=R-H0p,R-H2,R-H2a,R-H8,R-H4
VERDICT: PASS

---
# theory_admin:t6, round 6: P6 rev 6, diff-confirm (2026-11-30; CHANGES 31–34 and the new text read; done directly)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, md5 ed47e33926850f4046a9abad3426a8d0.
RULINGS: charter §1, "There is no bar", obeyed. Owner divergence classes, obeyed (L118: "left R or may have"; "undetermined at K = 24/32"). BEST_STEP line 191, obeyed.
OWNER QUESTION: none.
- CHANGES 32–34 (replay provenance, labels, the muon.py lines, order 24 from the order-32 series) are consistent with my round-5 PASS and fix its non-blocking notes.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | why does Muon's step (the polar factor of the momentum, with no curvature information) do as well or as badly as it does against the best step?
- New text-only finding (R-H0p, CHANGES 31, the why question at L2). It brings back two statements my round 3 removed:
  - "the polar factor of the momentum, with no curvature information": the published update is not the exact polar factor (5 bf16 Newton–Schulz steps, S′ in about [0.5, 1.5]), and the exact polar factor (MMᵀ)^{-1/2}M is Shampoo's form built from the momentum's second moment.
  - "against the best step": stage 3 places it against the computable reference d* (charter §2), with its error. The best step itself is "a theoretical object that can't ever be computed" (BEST_STEP line 24).
  - Suggested L2: "why does Muon's step (approximately the polar factor of the momentum; no estimate of G enters the update) do as well or as badly as it does against the computable reference d*?" To the author for a diff-confirm, not a new round.
R-H0p: FAIL (text-only; diff-confirm)
- Row otherwise unchanged from round 5 (all PASS). Prediction unchanged.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=ed47e33926850f4046a9abad3426a8d0 items=R-H0a
ROW: FAIL
SIGN gate=P6 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=ed47e33926850f4046a9abad3426a8d0 items=R-H0p

---
# theory_admin:t6, diff-confirm: P6 rev 6.1 (md5 eb7b0b3a8ac0f24b181b84647cd3afb4, 2026-11-30)
- Confirmed: the why question (L2) now reads "approximately the polar factor of the momentum; no estimate of G enters the update … against the computable reference d*", as asked (CHANGES 35). Nothing else changed in meaning.
- Non-blocking: the next sentence still says "place Muon's step against the best step"; "against d* (charter §2)" would match. R-H0p PASS; ROW PASS.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0p

---
# theory_admin:t6, gate v5 binding lines (2026-11-30; append only, per NOTE_FORMAT.md and G1 INSTALL.md §3)
DECISION: the published Muon settings at which stage 3 places Muon's step: its tuned rate per loss, MF1.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0p,R-H4,R-H8
SCORED: P6_smoke_ce | runs to completion, all outputs finite, wrapper OK | SWEEPM OK (ce, K=20); SMOKE DETERMINISTIC 2.5771 = 2.5771 (node/P6_smoke_ce.log) | held | determinism and finiteness only; the end/floor at K=20 is not a result
SCORED: P6_sweep_ce | t6 (computation only): Muon step 5.193e8 flops (smoke 5.193e9 at k = 10), 600 steps 3.12e11; no divergence expected; fact-based (proposer and t5, not theory): tuned lr_M CE in {0.02, 0.04}, inside the first grid | logged flops 5.1934e9 at k = 10 and 3.12e11 at 600 steps (sweep_ce/ce_s5_g0.log); 0 diverged runs; BEST LR_M 0.02 INSIDE the range, aux 0.02 (node/P6_sweep_ce.log) | held | the flop count matches the code computation exactly; the rate is a fact-based expectation that held, not a theory prediction
SCORED: P6_sweep_mse | t6 (computation only): flops as CE; fact-based (proposer and t5): tuned lr_M MSE in {0.01, 0.02}, inside the first grid | 0 diverged runs; BEST LR_M 0.02 INSIDE the range, aux 0.01 (node/P6_sweep_mse.log) | held | fact-based rate expectation held; the theory decides no end loss (BEST_STEP §8 line 191); MSE stays preliminary
SCORED: P6_aux_ce | t6: no theory prediction (computations only); t5 (fact-based, superseded, on record): the auxiliary-rate check moves the rate on at least one loss, 30% | AUX RATE NOT SETTLED after one repeat; it would move again, to 0.08 (node/P6_aux_ce.log) | missed | the rate moved twice; the modal expectation (no move) missed
SCORED: P6_aux_mse | as P6_aux_ce | AUX RATE NOT SETTLED after one repeat; it would move again, to 0.04 (node/P6_aux_mse.log) | missed | as CE: the published default aux rate, carried from tuned torch Adam, is not near its best for Muon's auxiliary Adam on this bench
- For the main agent (t6): under the contract's rule (L48–50), "stop and report" means MF1 cannot be stated at "aux Adam rate as stated". The next step is a contract revision, not an owner question. Sweep the auxiliary rate itself until its best lies inside the range at the best lr_M (e.g. 0.02, 0.04, 0.08, 0.16 on CE; 0.01–0.08 on MSE; 3 seeds), then re-sweep lr_M at that aux rate. It needs the four admins; the owner is asked only for the compute.

---
# theory_admin:tm (fork of the calibrated master), full first-round audit: P6 rev 7 (2026-11-30)
- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_rev7.md`, md5 0b27731edcc125273364dcef1ae6d44b (61 lines; md5 verified). **Not the author.** Done directly by the fork. Short contract; the logs and the code paths below were read by me.
- **Read:** rev 7 in full; this note's history (revs 1–6.1, the SCORED lines 198–202); `node/P6_aux_{ce,mse}.log`; `bso_P6_muon/auxcheck_{ce,mse}/{decisions,summary}.txt`; `bso_P6_muon/sweep_{ce,mse}/summary.txt`; `knowledge/muon/FACTS.md` MF1 and its 2026-11-30 label; `knowledge/RUNS.md` rows P6_aux_ce/mse.
DECISION: MF1's rate pair (lr_M, auxiliary Adam rate) per loss for published Muon, and MF2's equal-flop numbers at that pair.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.

RULINGS:
- BEST_STEP L191: "Anything about more than one step or about the final loss." Obeyed. QUOTE (contract L11): "**BEST_STEP L191:** end losses are fact-based; the theory decides none." The predictions are labelled fact-based.
- BEST_STEP L24: "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"". Obeyed. The contract places Muon against the computable reference d* (charter §2), not the best step. Its gloss "L24: d* is the computable reference" combines L24 with charter §2; the meaning is right.
- Charter §1 "There is no bar" and appendix line 392 (no rankings). Obeyed. QUOTE (L10): "no bar and no rankings. MF2 is numbers side by side."
- Owner divergence classes (E10 item 5; charter appendix line 390). Obeyed, as rev 6.1 (L13).
- BEST_STEP L9, L21, L23: not touched. No R, damping, trust level, distributional form or partial sum enters the decision.
OWNER QUESTION: none.

R-H0p: PASS (whole contract)
- In BEST_STEP terms, the options are the two constructor rates of a published optimizer (L14, L18–L25). No theory object is an option.
- The reading rules are:
  - "Best means lowest seed-mean held-out end/floor" (L26);
  - settled when neither ×0.5 nor ×2 is lower by more than 2 paired SE (L23);
  - "rates interact; pair not settled" as a stop (L25).
  These are measurement rules about end losses, labelled fact-based. None is read as theory.
- No estimate is called R. Divergences use the owner's classes. No reference is a bar.

## Theory admin's prediction (R-H8)
**Computation** (from the code's flop count, matching the logs):
- Muon step 5.193e8 flops (Newton–Schulz 6.636e7); 600 steps 3.116e11 (logged, auxcheck summaries); MF2 at K_M 723: 723 × 5.193e8 = 3.754e11 per run.
- The flop count does not depend on either rate.

**Cost check (computation):**
- Expected: A 24 + B 30 + C 12 = 66 runs × 3.116e11 = 2.06e13; plus MF2 18 × 3.754e11 = 6.76e12; total 2.73e13 (contract ≈ 2.7e13, agrees).
- Worst case: (24+18) + (30+18) + 12 = 102, plus a repeat ≤ 120, = 222 × 3.116e11 = 6.92e13; plus MF2, total 7.60e13 (contract 7.6e13, agrees).
- Wall: the aux checks ran 3 seeds in about 40 s (decisions.txt timestamps), so 84 runs is about 19 min (contract about 20 min, agrees).

**Fact-based, not theory (BEST_STEP §8 L191)**, from the aux-check gradients at lr_M 0.02:
- CE: per doubling of aux, Δ end/floor −0.0713 (0.01→0.02), −0.0733 (0.02→0.04), −0.0476 (0.04→0.08), each with se ≤ 0.0062.
- MSE: Δ −2.43 (0.005→0.01), −4.05 (0.01→0.02), −3.53 (0.02→0.04).
- Predictions:
  - CE best aux at lr_M 0.02: 0.16 (45%), 0.08 (30%), ≥ 0.32 by the edge rule (25%). The proposer's "0.08 (55%)" is lower than these gradients suggest.
  - MSE best aux ≥ 0.08 (75%); an edge extension is needed on MSE (55%).
  - lr_M at the new aux rate stays 0.02 (50%), moves down one step (35%), moves up (15%).
  - The pair settles within one repeat on both losses: 50%.
  - ≥ 1 diverged run at CE aux ≥ 0.32: 30%. 0 diverged runs at aux ≤ 0.08: 90%.
  - Settled end/floor: CE 1.19–1.21; MSE 2–3.5, preliminary.

## Row
- R-H0: PASS. Decision (L16–28), Needed? (L30–33) and Lookups (L58–61) are present.
- R-H00: PASS. QUOTE (L17): "MF1's rate pair per loss (the settings stage 3 places Muon's step at) and MF2's side-by-side numbers". The precision is 2 paired SE (L28), the measured resolution. Effort and stop condition are given, and the cost is proportional (2.7e13 expected).
- R-H1: PASS, with a carried requirement.
  - The objects are end/floor values of the published composite optimizer at stated rate pairs. They are labelled "published Muon, unmodified; tuned on this bench, aux rate tuned" (L17), and that is what is measured.
  - **Carried to stage 3 (text, non-blocking for this rev):** the logged numbers show that the auxiliary Adam group (emb, pos, head, LayerNorm) moves the end loss far more than lr_M does: CE 0.05–0.07 per aux doubling, against 0.026 across lr_M 0.005–0.04 (sweep_ce). MF1's 2026-11-30 label says the same.
  - So the why question's "Muon's step (approximately the polar factor of the momentum …)" (L2) is not the object whose end loss MF2 reports. Stage 3 must place the Muon-group and the auxiliary-group updates against d* separately, and MF2's label should name the composite. To the author for the next text revision.
- R-H1b: N/A for theory quantities. The new `sweepM.sh` AUXGRID mode only drives the published constructor's two rates (L14, L56). The flop counter was traced in rev 5 (Newton–Schulz 6.636e7) and matches the logs. AUXGRID goes to the code audit.
- R-H2: PASS. No estimate of R is used as R. Divergence classes as rev 6.1.
- R-H2a: PASS. No estimator of a theory quantity. The precision is the paired-SE resolution, measured.
- R-H2b0/R-H2b: PASS. Every earlier P6 run is scored (lines 198–202: P6_smoke_ce, P6_sweep_ce, P6_sweep_mse, P6_aux_ce, P6_aux_mse). The aux misses are fact-based-prediction misses, not theory misses (§8 L191). Their cause is recorded: the aux rate was carried from tuned torch Adam (betas 0.9, 0.999) to Muon's auxiliary Adam (betas 0.8, 0.95).
- R-H3: PASS. No truncation.
- R-H6: PASS. The auxiliary rate is now measured, not carried. The published momentum 0.95, ns_steps 5, auxiliary betas (0.8, 0.95) and eps 1e-10 are disclosed (as rev 6.1). MF1 is conditional on them.
- R-H7: PASS. The open aux result is the subject of this task, which tunes a reference point. No new method is built on it.
- R-H8: PASS. Flops and wall are given and agree with my computation. The predictions are labelled fact-based (L40).
- R-H11: PASS. 3 seeds; MSE is preliminary (L26, L61).
- R-H14: PASS. P6 continues, with no move (L33).

Non-blocking:
- Step A's grid repeats runs already logged at lr_M 0.02: CE aux 0.02 (sweep_ce), 0.04 and 0.08 (auxcheck_ce); MSE 0.01 (sweep_mse), 0.02 and 0.04 (auxcheck_mse). P6_smoke_ce showed the runs are deterministic ("SMOKE DETERMINISTIC 2.5771 = 2.5771").
- Reusing the logged values would save 18 runs (about 5.6e12 flops). That is for the knowledge and active admins (R-H0b, R-H5); it is not a theory item.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Gate note: P6 rev 7.1 (Muon aux rate tuned jointly with lr_M): theory_admin:tm (fork), delta round, 2026-11-30
- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_rev7.1.md`, md5 d4ff631f83d03ab74f47189bc7ed56d9 (66 lines); diffed against rev 7 (md5 0b27731e…). Not the author. Sender: COORD term 2 (committed ROSTER).
RULES_AT: 1919c28 HEAD: a5300f5 FRAME_DIFF: read
- The frame diff is CHARTER's line on new nodes (owner yes for each node) and SWARM_SETUP §0a–§0c. Neither changes a theory item here.
DECISION: the rate pair (lr_M, aux) per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's equal-flop numbers only at a settled pair.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_rev7.1.md | an unsettled pair is not a tuned reference.

RULINGS:
- BEST_STEP L191 "Anything about more than one step or about the final loss.": obeyed. R-H0a cites it, and every end-loss expectation is fact-based.
- Charter §1 / appendix (no bar, no rankings): obeyed. MF2 is numbers side by side, and nothing must be beaten.
- Charter §2 L23 (d* is the computable reference): cited correctly, replacing rev 7's BS L24. d* is not computed here.
- Owner divergence classes (ESTIMATORS E10 item 5): as rev 6.1, unchanged.
- Charter §4 (published optimizer, unmodified, rate swept): obeyed. Only the two constructor rates are tuned.
  - The auxiliary betas (0.8, 0.95) and eps 1e-10 are verified as the published example's values (muon.py:159), passed explicitly at bench/bso.py:447 and :488 over the class default (0.9, 0.95) (muon.py:244).
OWNER QUESTION: none.

R-H0p: PASS (the whole revision, not only the diff)
- In BEST_STEP terms, the options are two constructor rates of a published reference optimizer. No theory object (R, its edge, d*, χ, the gain, Φ_k) is an option or a reading rule.
- The reading rules are a paired-SE settlement rule, an edge rule with at most 3 extensions, and "not located" / "not settled" outcomes, which do not run MF2.
  - These read end losses as facts about a reference. They are not theory, and are not taken for a theory quantity.
  - The 2-paired-SE rule is a measurement resolution, not an error bound on a theory object.
- No reference is a bar. QUOTE (above): "an unsettled pair is not a tuned reference" keeps R-H4's tuned-reference rule without turning Muon into a threshold.
- The why question is reworded to "locates … does not explain", and the explanation is routed to active/ (T-b). There is no misstated theory.

## Earlier findings, against the diff
- tm non-blocking 1 (stage 3 judges the Muon-group and auxiliary-group updates against d* separately; MF2 names the composite): CONFIRMED.
  - New L54, and the Decision label "composite: Muon group + auxiliary Adam group".
- tm non-blocking 2 (Step A re-ran 18 logged cells): CONFIRMED resolved by the reuse rule (L17).
  - The reproduction values check against RUNS.md P6_aux_ce/_mse, seed 5: CE aux 0.08 1.2187; MSE aux 0.04 3.5741 (verbatim).
- Active fix list items on my row:
  - fix 5 (L14 wording; my rev-7 R-H6 PASS called it "disclosed, as rev 6.1"): CONFIRMED, verified in code as above;
  - fix 6 (expected effort): CONFIRMED, "Expected effort: small" with its reason;
  - fix 7 (MF2 when not settled; rule after 3 extensions): CONFIRMED;
  - fix 9 (measured sizes): CONFIRMED. CE seed means 1.4028 / 1.3314 / 1.2581 / 1.2105 and MSE 13.4774 / 11.0513 / 7.0011 / 3.4709 match RUNS.md verbatim.
- **Correction to my rev-7 note (L205–274):** my R-H00 PASS ("Effort and stop condition are given") was wrong. Rev 7 stated no expected effort, and am's R-H00 FAIL was right.
  - This is recorded as a miss of this role, for the coordinator to file as a calibration case if wanted (charter §9, "Learn from every failure").

## Row (full only where the method or the decision changed: the MF3 pair, the AUXGRID mode, the 2 reproduction cells)
- R-H0: PASS. Decision, Needed? and Lookups are present; the Lookups now have the tried-before/different lines and the movement history.
- R-H0a: NOT_ANSWERED. No theory sets optimizer rates, and end losses are §8 L191.
- R-H00: PASS. Decision: MF3 pair, then MF2 only if settled. Precision: 2 paired SE, measured. Effort: small, with reason. Stop conditions: "not located" / "not settled" stop before MF2.
- R-H1: PASS. Muon is published and unmodified; no stand-in for a theory object. MF3's label names the composite and "tuned on this bench".
- R-H1b: PRECONDITION before GPU.
  - The AUXGRID mode does not exist yet: no 'auxgrid' in bench/sweepM.sh or held/P6/code.
  - Before any run, the trace must show: aux swept at fixed lr_M; the betas/eps pass-through unchanged (bso.py:447, :488); the reuse list read as input; cells keyed by (loss, lr_M, aux, seed, 600) identical to the sweep/auxcheck modes.
  - Its code audit and the 4-decimal reproduction check are the contract's own pre-run checks.
- R-H2, R-H2a: N/A. No R estimate is used.
- R-H2b0: PASS. Every earlier P6 run is scored (P6_theory.md L198–202: smoke, sweep_ce/mse, aux_ce/mse). The reproduction check is to be scored before step A (contract L52).
- R-H2b: N/A.
- R-H3: PASS. No truncation.
- R-H6: PASS. The constants (2 paired SE, ×2 extensions, ≤ 3 extensions, 4-decimal pass) are disclosed settings of an interim tuning; the betas/eps are the published values.
- R-H7: PASS. A failed reproduction stops the task as a code fault (L18).
- R-H8: PASS. Numbers and cost are given; the arithmetic is checked below. The theory admin's prediction follows.
- R-H11: PASS. 3 seeds; neighbour within 1 paired SE → preliminary (AF3 precedent).
- R-H14: PASS. P6 is in active/, with no move.

## Theory admin's prediction (R-H8)
- **Computation (cost, checked):** 5.193e8 flops/step (logged) gives 3.116e11 per 600-step run and 3.754e11 per MF2 run (K_M 723).
  - Expected 44 runs = 1.371e13, plus MF2 18 = 6.76e12, total 2.05e13 (contract ≈ 2.0e13): agrees.
  - Worst case 182 runs = 5.671e13, plus 6.76e12 = 6.35e13 (contract ≈ 6.3e13): agrees.
  - Wall at about 10 s/run: expected about 11 min, worst about 33 min (contract 11 / 35): agrees.
- **Reproduction cells (fact-based: P6_smoke_ce determinism 2.5771 = 2.5771; T3c exact reproduction precedent):** CE 1.2187 and MSE 3.5741 reproduced exactly (90%). The only expected failure source is an AUXGRID keying or ordering difference (seed, batch pool, arm dict), which R-H1b's trace targets.
- **Fact-based, not theory (BEST_STEP §8 L191), from the measured seed-mean gradients:**
  - CE: the gains per doubling shrink (−0.071, −0.073, −0.048). Best aux 0.16 (45%); 0.08 stays best (25%); an extension beyond 0.16 is needed (30%).
  - MSE: the gains per doubling accelerate (×0.82, ×0.63, ×0.50). An extension beyond 0.08 is needed (60%); "best aux rate not located" after 3 extensions (25%).
  - ≥ 1 diverged run at aux ≥ 0.16 on MSE or ≥ 0.32 on CE (40%). Each is classified per E10 item 5 ("left R or unclassified" for a published optimizer without per-step ρ̂).
  - lr_M stays 0.02 at the new aux (50%). The pair settles within one repeat on both losses (45%).
  - If settled: CE end/floor 1.18–1.21; MSE 2–3.5 (preliminary).
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0p,R-H0,R-H00,R-H1,R-H1b-precondition,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# theory_admin:tm (fork), R-H1b trace: P6 rev 7.1 (md5 d4ff631f83d03ab74f47189bc7ed56d9) into the staged AUXGRID code, 2026-11-30
- Staged: $SCRATCH/hn_logs/held/P6/code_auxgrid/bs_optimizer/bench/sweepM.sh md5 4e068d3607c28efc0784809ed22d4e15, sweepM_summary.py md5 1964268891f3492caffb8ea5d244efa0 (both match MD5SUMS); installed bench/bso.py 6e264a0425cda9a5668c4898c0541e1c (unchanged); muon.py 94073fa1508c12445c0ffe369281d84b (published, unmodified). TRACE.md §6 checked against the code, not taken on trust.
RULES_AT: 1919c28 HEAD: d079e83 FRAME_DIFF: read
R-H1b: edge rule (aux axis) | while the best is at the top, add ×2 at 3 seeds, at most 3 extensions; if still at the end, report "best aux rate not located" and stop (no step B, no MF2). | sweepM_summary.py:389–415 auxedge (best = lowest seed mean; INSIDE only if both neighbours worse; else EXTEND ×2 high / ×½ low; NOT_LOCATED once 3 rates lie beyond the first grid on that side); sweepM.sh:64 MAXEXT=${M_MAXEXT:-3}; sweepM.sh:262–274 (GRID = cited ∪ new; NOT_LOCATED → "stop and report (no step B, no MF2)"; extensions checked against cited cells) | agree (two-sided, as rev 6.1 L44–45 which the contract cites)
R-H1b: settle test, 2 paired SE (step C) | Settled if neither is lower by more than 2 paired SE | sweepM_summary.py:159–181 auxcheck: `if pr and pr[0] < 0 and abs(pr[0]) > 2 * pr[1]` → AUX_MOVE, else AUX_KEEP | agree for the rule; step C's wiring with md5-verified reuse is not in this change (TRACE §11.1), so step C's code is re-traced when it is written (precondition before step C, not before AUXGRID)
R-H1b: "preliminary" within 1 paired SE | a neighbour within 1 paired SE → "preliminary" (AF3 precedent). | sweepM_summary.py:465–469 agreport: neighbours of the best (adjacent rates); close iff paired(neighbour, best) mean ≤ its se → "PRELIMINARY (neighbour … within 1 paired SE)" | agree
R-H1b: paired SE | (2 paired SE; 1 paired SE) | sweepM_summary.py:91–98 paired: per-seed differences in SEEDS order (5,6,7; :70), sd with divisor n−1, se = sd/√n (dof 2); non-finite → None | agree
R-H1b: tuned-pair selection | Best: lowest seed-mean held-out end/floor | sweepM_summary.py:125–131 best_of: min over (mean, rate); mean() of a non-finite seed = inf (worse) | agree (ties to the lower rate, disclosed)
R-H1b: end/floor | end/floor as F1c (mean of the last 3 held-out evaluations / floor) | bso.py:592 `end = sum(h for _, _, h in hl[-3:]) / max(len(hl[-3:]), 1) / ys.FLOOR`; summary endv (sweepM_summary.py:116) reads a["end"] | agree
R-H1b: reproduction check | AUXGRID reruns CE (lr_M 0.02, aux 0.08, seed 5) and MSE (lr_M 0.02, aux 0.04, seed 5); pass = equal to 4 decimals (1.2187, 3.5741). A fail stops the task (code fault, R-H7). | sweepM.sh:94,96 PIN_REPRO "0.02 0.08 5 1.2187" / "0.02 0.04 5 3.5741"; :181–184 only the pinned cell; :254–258 one process, seed 5, the grid's runset; sweepM_summary.py:418–446 repro: PASS iff "%.4f" rerun == "%.4f" cited == pin and K equal; fail → exit 9; step A refuses without a PASS run on the same md5s (:185–193) | agree
R-H1b: published optimizer, betas/eps | auxiliary betas (0.8, 0.95) and eps 1e-10 … passed explicitly as in rev 6.1 (`bench/bso.py` L447, L488) | bso.py:447 `AUX_BETAS, AUX_EPS = (0.8, 0.95), 1e-10`; :488 `betas=AUX_BETAS, eps=AUX_EPS`; muon.py:159 published example (0.8, 0.95), 1e-10; muon.py md5 94073fa1… unmodified; reuse() checks each cited cell's muon md5 | agree
R-H1b: no theory quantity computed (no R, ρ̂, d*, χ, gain): the code computes means, paired SEs and edge decisions on two constructor rates. Step B (lr_M re-sweep with reuse) and step C need a further code round (TRACE §11.1); their trace is a precondition before those steps run.
R-H1b: PASS
SIGN gate=P6 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H1b

---
# theory_admin:tm (fork), R-H1b trace: P6 rev 7.1 (md5 d4ff631f83d03ab74f47189bc7ed56d9, the latest signed rev) steps B and C into the staged code_bc, 2026-11-30
- Staged: $SCRATCH/hn_logs/held/P6/code_bc/bs_optimizer/bench/sweepM.sh md5 a941ccfc665bb1030b1c6bf70f58e7ff, sweepM_summary.py md5 5040c920ef043ea93157b78830303abb (both as briefed). TRACE.md checked against the code, not taken on trust.
RULES_AT: 1919c28 HEAD: bd2dfce FRAME_DIFF: read
R-H1b: step-B edge rule (lr_M axis) | **Step B (lr_M re-sweep)** at step A's aux rate: lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08}, 3 seeds (lr_M 0.02 reused from A), same edge rule. | sweepM.sh:139 grid pinned `normr 0.005 0.01 0.02 0.04 0.08`; :89 MAXEXT=${M_MAXEXT:-3}; :385 first grid = contract grid ∪ CITED_LR; :386–395 lredge → INSIDE / NOT_LOCATED ("stop and report (no step C, no MF2)") / EXTEND (cited extension aborts); sweepM_summary.py:625–631 lredge → :595–617 _edge_decide = auxedge's decision on the lr_M axis (best = lowest seed mean via best_of; INSIDE iff both neighbours worse; ×2 / ×½; NOT_LOCATED at 3 beyond the first grid) | agree
R-H1b: step-C settle test | **Step C (consistency)** at step B's lr_M: aux ×0.5 and ×2, 3 seeds (cells reused where measured). Settled if neither is lower by more than 2 paired SE; otherwise A–C repeat once from the new pair; if still not settled, report "rates interact; pair not settled" with the full grids. | sweepM_summary.py:185–206 auxcheck (unchanged; :201 `if pr and pr[0] < 0 and abs(pr[0]) > 2 * pr[1]` → AUX_MOVE, else AUX_KEEP; paired :91–98, n−1, dof 2); sweepM.sh:411–415 all three cells at 3 seeds exactly once; :416–422 AUX_KEEP → "PAIR SETTLED"; AUX_MOVE round 1 → "PAIR NOT SETTLED (round 1 …): repeat A-C once from the pair"; round 2 → "RATES INTERACT; PAIR NOT SETTLED (round 2 …): stop and report with the full grids (no MF2)"; :276–283 round 2 requires exactly one cited round-1 "PAIR NOT SETTLED" run; full grids printed by fullgrid (sweepM_summary.py:684–713, called :762) | agree
R-H1b: "preliminary" within 1 paired SE | **Best:** lowest seed-mean held-out end/floor; a neighbour within 1 paired SE → "preliminary" (AF3 precedent). | step B: lrreport (sweepM_summary.py:657–681; close iff paired(neighbour, best) mean ≤ se, the agreport line); step C: setreport :735–746 (`abs(m) <= se` on aux ×0.5/×2 and on the adjacent lr_M of step B's grid at the pair's aux) | agree (step C applies it on both axes around the pair: a reading of "a neighbour", disclosed in TRACE §5)
R-H1b: item 4 (a step-C neighbour lower than the pair but within 2 paired SE; TRACE.md §12 item 3) | decided by the contract: L20 "Settled if neither is lower by more than 2 paired SE" and L22 "**MF2:** only at a settled pair: equal-flop runs … aux at the settled rate". The settled pair is the tuned pair (MF3) and MF2's operating point; the neighbour does not move it. L21's "Best: lowest seed-mean" selects within the 1-D sweeps of steps A and B, not across step C's check. The code does this: AUX_KEEP → PAIR SETTLED at (M_LRM, M_AUX) (sweepM.sh:418), plus a NOTE with the margin (sweepM_summary.py:747–749) | agree with the code's decision. Text (non-blocking): the NOTE's clause "which point is named the tuned pair is the coordinator's (not decided by this script)" should cite L20/L22 instead, since the contract decides it. A neighbour lower by 1–2 paired SE is reported, not "preliminary" (L21 says within 1 SE).
R-H1b: no theory quantity computed (no R, ρ̂, d*, χ, gain): means, paired SEs and edge/settle decisions on two constructor rates; end/floor is bso.py:592 (mean of the last 3 held-out / floor), unchanged.
R-H1b: PASS
SIGN gate=P6 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H1b

# theory_admin:tm (fork), label fix on P6 rev 7.1 (md5 d4ff631f83d03ab74f47189bc7ed56d9), 2026-11-30
RULES_AT: 1919c28 HEAD: a5300f5 FRAME_DIFF: read
- Label fix only: the rev-7.1 ROW SIGN line carried items=…,R-H1b-precondition,…, which is not a rubric id (gate_check item_ok). Dropped from the ROW items. R-H1b is signed on its own lines after the AUXGRID and code_bc traces (items=R-H1b, both valid). No verdict changed.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0p,R-H0,R-H00,R-H1,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Gate note: P6 rev 7.1 — theory_admin:tm3 (fork of the calibrated theory master), re-sign, 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md`, md5 d4ff631f83d03ab74f47189bc7ed56d9 (66 lines; md5 verified; same bytes as the held/ proposal tm audited). Not the author (AUTHOR active_admin:am). Sender of the brief: COORD term 2, socket 1946880, checked against ROSTER.json at b68d9c3, which names theory_admin:tm3 as the theory signer (tm retired). Why this note: the retired tm's signs cannot carry the gate after its retirement, so tm3 re-audits the whole contract on the theory row and signs it itself.
RULES_AT: 18340db HEAD: 5ecb991 FRAME_DIFF: read
- The frame diff 18340db..5ecb991 has two lines: CHARTER appendix "R is not the focus" (a rough R is enough unless a decision needs more; never a stop or an owner question), and the SWARM_SETUP rule that keeps calibration results out of startup reading. Neither touches this contract, which uses no R.
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
- The coordinator proposed this text. I checked it against the contract's own Decision block (L15, "**Next decision this changes:** the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair."), and it is identical. It is also the active note's DECISION line (P6_active.md L378).
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md | If the pair is not settled or not located, MF2 is not run

RULINGS (verbatim from $SCRATCH/hn_logs/held/masters/theory3/RULINGS.md; only those the contract touches):
- L191 "- Anything about more than one step or about the final loss." Obeyed. Contract L26: "No theory sets optimizer rates; end losses are §8 (L191)". Every end-loss number in L31–33 is a proposer's fact-based prediction.
- L24 "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"". Obeyed. The why question (L3) places Muon against the computable reference d* (charter §2 L23), which is not computed in this task, and calls nothing "best step".
- L9, L21, L22, L23 (no ball, damping, radius, fraction, trust level; no partial sum as a result; the end kernel; no distributional form): not touched. No R, damping, partial sum, distributional model or per-mode weight enters the options or the readings.
- Owner design decisions: no bar (charter L11, L363) is obeyed. L11: "MF2 is numbers side by side". The divergence classes (L390, ESTIMATORS E10 item 5) are carried from rev 6.1 (L4). The rule that each new allocation needs the owner's yes (L398) is obeyed by L40. "R is not the focus" is not touched.
OWNER QUESTION: none.

R-H0p: PASS (whole contract, not a delta)
- **Options, in BEST_STEP terms:** the two constructor rates (lr_M, auxiliary Adam rate) of a published reference optimizer, which stays unmodified (L12, L15–20). No theory object (R or its edge, d*, d_B, Φ_k, χ_k or the gain, an estimate's error) is an option. The auxiliary betas and eps are the published example's values, not options (L12).
- **Reading rules:** best = lowest seed-mean held-out end/floor (L21). "Settled" means neither ×0.5 nor ×2 is lower by more than 2 paired SE (L20). The edge rule allows ≤ 3 ×2 extensions, then "not located" (L18). "Not settled / not located" stops before MF2 (L22). A neighbour within 1 paired SE makes the result "preliminary" (L21). Each is a measurement rule about end losses of a reference point. None is read as theory, and the 2-paired-SE resolution is a measured resolution, not an error bound on a theory object.
- No estimate stands for a theory quantity. No divergence is left unclassified (the rev 6.1 classes, L4). No reference is a bar: "an unsettled pair is not a tuned reference" (L22) restates R-H4's definition of a reference point, not a threshold. Nothing in §8 is presented as theory.

## Row
- R-H0: PASS. Decision (L14–23), Needed? (L25–28) and Lookups (L46–50) are present. The Needed? answers check out: R-H0a below, MF1 labelled "not a tuned Muon", and P6 not closed.
- R-H0a: NOT_ANSWERED. No statement of BEST_STEP or theory/ sets a published optimizer's rates, and the decided quantity is an end loss (L191). The flop count is a computation, checked below.
- R-H00: PASS. The decision is the MF3 rate pair, then MF2 only at a settled pair (L15, L22). The precision is 2 paired SE, the measured resolution. "**Expected effort: small**, because the code change is one sweepM.sh mode (about 20 lines) and the expected runs are about 44 + 18 of about 10 s each" (L23). The stop condition is stated (L23). The cost is proportional: 2.0e13 flops expected, worst 6.3e13. The 18 already-logged cells are reused by citation, not rerun (L16). Only two are rerun, as a labelled reproduction check of a new code path (L17), with a stated reason. That is not a repeat of a settled measurement.
- R-H1: PASS. The objects are end/floor values of the published composite optimizer (Muon group + auxiliary Adam group) at stated rate pairs. The label names the composite and "tuned on this bench" (L15). No stand-in is called best or called a theory object.
- R-H1b: PASS (re-confirmed). Installed bench/sweepM.sh md5 a941ccfc665bb1030b1c6bf70f58e7ff and bench/sweepM_summary.py md5 5040c920ef043ea93157b78830303abb equal the code_bc files traced and passed above (tm, "steps B and C into the staged code_bc"; installed at e22c34b). bench/bso.py md5 6e264a0425cda9a5668c4898c0541e1c is unchanged from the AUXGRID trace. bso.py:447/:488 pass the published betas/eps, and end/floor is bso.py:592. The code computes no theory quantity (no R, ρ̂, d*, χ, gain), only means, paired SEs and edge/settle decisions on two constructor rates.
- R-H2: N/A. No R and no estimate of R.
- R-H2a: PASS. There is no estimator of a theory quantity. The precision is the measured paired-SE resolution, which is the decision's own precision.
- R-H2b0: PASS. Every earlier P6 run is scored (this note, SCORED lines for P6_smoke_ce, P6_sweep_ce, P6_sweep_mse, P6_aux_ce, P6_aux_mse). $SCRATCH/hn_logs/node/ holds no P6 log beyond those five, and $SCRATCH/hn_logs/bso_P6_muon/ holds no AUXGRID output. The two aux misses are routed: P6 rev 7.1 is itself the task that settles the aux rate (MISS-ROUTED in the active note). The reproduction check is to be scored before step A (L44).
- R-H2b: N/A (no new result in this round).
- R-H3: PASS. No truncation of a theory object.
- R-H6: PASS. The constants (2 paired SE; ×2 steps; ≤ 3 extensions; 4-decimal reproduction) are disclosed settings of an interim tuning of a reference point. The published betas (0.8, 0.95) and eps 1e-10 are disclosed as the published values (L12). Nothing final rests on an underived constant.
- R-H7: PASS. The open result (aux rate not settled) is this task's subject, and no new method is built on it. A failed reproduction stops the task as a code fault (L17).
- R-H8: PASS. The predictions are numbers with probabilities, labelled fact-based (L30–33). Cost in flops and wall time is given (L35–39) and checked below. The task answers a question the next design step needs (stage 3 needs a tuned reference point); no bar is involved.
- R-H11: PASS. 3 seeds per cell. A neighbour within 1 paired SE → "preliminary"; MSE settled values are labelled preliminary (L33).
- R-H14: PASS. P6 is in active/ with no move (L50). The contract changed from rev 6.1 (aux sweep, reuse rule), so it is not a loop.

## Theory admin's prediction (R-H8; tm3)
- **Computation:** 5.193e8 flops per Muon step (logged), so 3.116e11 per 600-step run and 3.754e11 per MF2 run (K_M 723). Expected 44 × 3.116e11 = 1.371e13, plus 18 × 3.754e11 = 6.757e12, total 2.05e13 (contract ≈ 2.0e13: agrees). Worst 182 runs: 5.671e13 + 6.757e12 = 6.35e13 (contract ≈ 6.3e13: agrees). At about 10 s per run the wall time is about 11 min expected and about 33 min worst (contract 11 / 35: agrees). The flop count does not depend on either rate.
- **Reproduction check (fact-based; P6_smoke_ce determinism 2.5771 = 2.5771):** CE 1.2187 and MSE 3.5741 reproduce to 4 decimals (90%). The only likely failure is a keying or ordering difference in the AUXGRID path.
- **Fact-based, not theory (L191), from the logged seed means at lr_M 0.02:**
  - CE gains per doubling shrink: −0.071, −0.073, −0.048. Best aux 0.16 (45%); 0.08 stays best (25%); an extension beyond 0.16 is needed (30%).
  - MSE gains per doubling do not shrink: −2.43, −4.05, −3.53. An extension beyond 0.08 is needed (60%); "best aux rate not located" after 3 extensions (25%).
  - lr_M stays 0.02 at the new aux rate (50%). The pair settles within one repeat on both losses (45%). 0 diverged runs at aux ≤ 0.08 (90%). Any divergence is classified per E10 item 5.
  - If settled: CE end/floor 1.18–1.21; MSE 2–3.5 (preliminary).
- These match the retired tm's rev 7.1 prediction above. I re-derived them from the same logged means and adopt them as tm3's.
R-H0a: NOT_ANSWERED
SIGN gate=P6 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm3 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0a
ROW: PASS
SIGN gate=P6 role=theory rule=ROW verdict=PASS by=theory_admin:tm3 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Scoring: P6_agsmoke_ce (theory_admin:tm3, fork, 2026-11-30 15:13)
RULES_AT: 18340db HEAD: 56ef815 FRAME_DIFF: read
- Run: `SMOKE=1 M_LRM=0.02 M_A="0.16" ./sweepM.sh auxgrid ce` (contract rev 7.1 L44, md5 d4ff631f83d03ab74f47189bc7ed56d9). Log $SCRATCH/hn_logs/node/P6_agsmoke_ce.log; outputs $SCRATCH/hn_logs/bso_P6_muon/auxgrid_smoke_ce/ (completion.txt, provenance.txt, reuse.txt, smoke1/2.log, ce_s5_smoke1/2.json). All read.
- Predictions in force: smoke criteria (runs to completion, outputs finite, determinism at 4 decimals, wrapper OK; as for P6_smoke_ce, L198), and the computation-only prediction "smoke ... 1.039e10 at k = 20" (this note, L93/L123/L156).
- Numbers read: GATE OK (signers cm, tm3, km2, am2, cam; 57 prose-format warnings, none an error); REPRO OK 1.3642 (SOAP lr 0.02, flops 3.75e+11); smoke1/smoke2 ARM muon lr0=0.02 lr_aux=0.16: end/floor 2.3332 / 2.3332, flops 1.04e+10 both, state 1P, floor 1.8415, weights 82144, F 1.51e+08; REUSE OK 12 cells (CE aux 0.01/0.02/0.04/0.08 × seeds 5–7 at lr_M 0.02, K 600), both reuse summary md5s match; the reproduction cell pinned at 0.02/0.08/s5 = 1.2187 matches the cited cell 1.2187110137761483; replays 0 of 0; PROVENANCE UNCHANGED; installed md5s sweepM.sh a941ccfc, sweepM_summary.py 5040c920, bso.py 6e264a04 (the traced code, R-H1b). No INVESTIGATE line in the log or any output file; no non-finite value.
- Against the earlier smoke 2.5771 (P6_smoke_ce): not comparable. That arm was lr0 0.005 / lr_aux 0.02 (bso_P6_muon/smoke_ce/smoke1.log); this one is lr0 0.02 / lr_aux 0.16. A 20-step end/floor is not a result (L198).
SCORED: P6_agsmoke_ce | runs to completion, finite, deterministic at 4 decimals, wrapper OK; flops 1.039e10 at k = 20 (computation) | SMOKE DETERMINISTIC 2.3332 = 2.3332; flops 1.04e+10; 0 diverged; REUSE OK 12 cells; PROVENANCE UNCHANGED (node/P6_agsmoke_ce.log, bso_P6_muon/auxgrid_smoke_ce/) | held | smoke and flop computation only; the 20-step end/floor is not a result
- R-H7: nothing stops the task. The next run in the contract's order (L40, L44) is the reproduction check (CE 1.2187, MSE 3.5741 at lr_M 0.02 / aux 0.08 or 0.04 per its pin), which is to be scored before step A. No miss, so there is nothing to route.

## Scoring: P6_agrepro_ce (theory_admin:tm3, fork, 2026-11-30 15:20)
RULES_AT: 18340db HEAD: 91ce957 FRAME_DIFF: read
- Criterion: the contract's own text, rev 7.1 L17 (md5 d4ff631f83d03ab74f47189bc7ed56d9): "AUXGRID reruns CE (lr_M 0.02, aux 0.08, seed 5) and MSE (lr_M 0.02, aux 0.04, seed 5); pass = equal to 4 decimals (1.2187, 3.5741). A fail stops the task (code fault, R-H7)." The coordinator's criterion matches it. The reference 1.2187 is confirmed in the cited cell $SCRATCH/hn_logs/bso_P6_muon/auxcheck_ce/ce_s5_a1_2.json (end/floor 1.2187110137761483).
- Numbers read: node/P6_agrepro_ce.log (GATE OK, signers cm, tm3, km2, am2, cam, 57 prose-format warnings, none an error; REPRO OK 1.3642 on nid001989; replays 0 of 0). Output dir $SCRATCH/hn_logs/bso_P6_muon/auxgrid_repro_ce/:
  - ce_s5_repro.log: ARM muon lr0 0.02, lr_aux 0.08, end/floor 1.2187, flops 3.12e+11, state 1P, 15 s.
  - repro_check.txt / summary.txt / completion.txt: REPRODUCTION PASS. Rerun 1.2187110137761483 against cited 1.2187110137761483, difference 0. Held-out curve: 60 evaluations, largest |difference| 0. Logged flops 3.11604e+11 in both.
  - completion_checks.txt: OK. decisions.txt agrees.
  - provenance.txt: "PROVENANCE UNCHANGED (doc-only commits since start: 1)".
  - The JSON compared field by field against the cited cell: identical except res[0].state_dir (the output path, as expected).
- Against the predictions: the reproduction prediction (this note, tm3: "CE 1.2187 and MSE 3.5741 reproduce to 4 decimals (90%)") held for CE, bitwise. The computation prediction of 3.116e11 flops per 600-step run held (3.11604e+11).
- No INVESTIGATE line; no value out of range.
SCORED: P6_agrepro_ce | CE rerun equal to 1.2187 at 4 decimals (contract L17; tm3 90%); 3.116e11 flops/run (computation) | 1.2187110137761483 = cited 1.2187110137761483 (difference 0; 60-point held-out curve identical); flops 3.11604e+11; provenance unchanged | held | bitwise reproduction of the cited sweep/auxcheck cell through the new AUXGRID path
- R-H7: nothing stops the task. Next in order (L17, L40, L44): the MSE reproduction check (lr_M 0.02, aux 0.04, seed 5; pass = 3.5741 at 4 decimals), to be scored before step A. No miss; nothing to route.

## Scoring: P6_agrepro_mse, then P6_auxgrid_ce (theory_admin:tm3, fork, 2026-11-30 15:21)
RULES_AT: 18340db HEAD: 4380677 FRAME_DIFF: read (CHARTER/SWARM_SETUP additions: "R is not the focus", "Structural vs wording vs code", "Approval before the node" (a signed run plan advances on each run's printed pass marker; SCORED lines are due after the plan, not between its runs), "Smokes on the login node", the P6+P7 node approval, calibration-results rule; none changes these predictions)

### P6_agrepro_mse
- Criterion: contract rev 7.1 L17 (md5 d4ff631f83d03ab74f47189bc7ed56d9): "pass = equal to 4 decimals (1.2187, 3.5741)". The coordinator's "3.5741" matches.
- Numbers read: $SCRATCH/hn_logs/node/P6_agrepro_mse.log (GATE OK, signers cm, tm3, km2, am2, cam; 57 prose-format warnings, none an error; REPRO OK 1.3642 on nid001989; replays 0 of 0; SWEEPM OK auxgrid mse K=600). Output dir bso_P6_muon/auxgrid_repro_mse/:
  - repro_check.txt / summary.txt / completion.txt / decisions.txt: REPRODUCTION PASS. Rerun end/floor 3.57410597304503 = cited 3.57410597304503 (auxcheck_mse/mse_s5_a1_2.json), difference 0; held-out curve 60 evaluations, largest |difference| 0; logged flops 3.11604e+11 both; K 600 both.
  - JSON compared field by field against the cited cell: identical except res[0].state_dir (output path).
  - reuse.txt: REUSE OK 12 cells (MSE aux 0.005/0.01/0.02/0.04 × seeds 5–7 at lr_M 0.02; dir md5s a3efecfa…, 90e72280… as the contract states, L16). completion_checks.txt OK.
- No INVESTIGATE line; no value out of range. Prediction in force (tm3, this note): "CE 1.2187 and MSE 3.5741 reproduce to 4 decimals (90%)"; computation 3.116e11 flops/run.
SCORED: P6_agrepro_mse | MSE rerun equal to 3.5741 at 4 decimals (contract L17; tm3 90%); 3.116e11 flops/run (computation) | 3.57410597304503 = cited 3.57410597304503 (difference 0; 60-point held-out curve identical); flops 3.11604e+11; REUSE OK 12 cells | held | bitwise reproduction of the cited cell through the new AUXGRID path
- R-H7: nothing stops the task. P6_auxgrid_mse (step A, MSE) may be queued. No miss; nothing to route.

### P6_auxgrid_ce (step A, CE)
- Decision rule: contract L18 ("new cells CE aux 0.16 ... 3 seeds; edge rule as rev 6.1 (L44–45): while the best is at the top, add ×2 at 3 seeds, at most 3 extensions"), L21 ("Best: lowest seed-mean held-out end/floor; a neighbour within 1 paired SE → 'preliminary'").
- Numbers read: $SCRATCH/hn_logs/node/P6_auxgrid_ce.log (GATE OK as above; REPRO OK 1.3642; replays 0 of 0; "BEST AUX RATE 0.16 INSIDE the range (lr_M 0.02): next is step B"). Output dir bso_P6_muon/auxgrid_ce/:
  - Grid at lr_M 0.02, end/floor seeds 5/6/7, mean: aux 0.01 1.4247/1.3728/1.4108 1.4028 [cited]; 0.02 1.3483/1.3099/1.3361 1.3314 [cited]; 0.04 1.2688/1.2490/1.2565 1.2581 [cited]; 0.08 1.2187/1.2029/1.2099 1.2105 [cited]; 0.16 1.2085/1.1881/1.1992 1.1986 [new]; 0.32 1.2435/1.2166/1.2242 1.2281 [new, edge extension x1].
  - New cells checked in the JSONs: arms muon lr0 0.02, lr_aux 0.16 / 0.32; end/floor as above to 4 decimals.
  - decisions.txt: first grid {0.01 … 0.16} had its best at the top (0.16) → "EXTEND high 0.32" (one extension of the three allowed) → "INSIDE 0.16". So "inside" here is strictly interior: 0.16 has measured neighbours 0.08 and 0.32 on both sides, both higher.
  - Margins (paired over 3 seeds): 0.08 − 0.16 = +0.0119, se 0.0015 (≈ 8 SE), 3/3 seeds; 0.32 − 0.16 = +0.0295, se 0.0029 (≈ 10 SE), 3/3 seeds. Both beyond 2 paired SE (the contract's precision, L23) → "best aux not preliminary".
  - 0 diverged runs (provenance: "replays: 0 of 0 diverged runs replayed"; no nan/inf in the logs). PROVENANCE UNCHANGED. Reuse OK 12 cells, dir md5s b8b07ff2…, 2dc728de… (L16). Flops 3.116e11 per run (Muon step 5.193e8, Newton–Schulz 6.636e7).
  - The smoke (P6_agsmoke_ce) used lr_M 0.02 / aux 0.16, the same cell as step A's new rate; consistent.
  - summary.txt also prints "Muon minus SOAP(F1c): mean −0.1433 se 0.0073 ... RESOLVED DIFFERENCE ... to knowledge/ 'Unexplained differences' with an open active/ task". This is not a stop marker. It is printed at a pair that is not yet settled (step B and C are still to run; contract L22: "an unsettled pair is not a tuned reference"), so it is not a fact about tuned Muon yet. For the knowledge admin: hold it as an observation until MF3 settles. Theory decides no end loss (BEST_STEP L191).
- No INVESTIGATE line; no value outside a predicted range.
- Predictions in force (tm3, this note L430–433; fact-based, BEST_STEP L191): "Best aux 0.16 (45%); 0.08 stays best (25%); an extension beyond 0.16 is needed (30%)"; "≥ 1 diverged run at ... ≥ 0.32 on CE (40%)"; "If settled: CE end/floor 1.18–1.21". Outcome: best aux 0.16, located after the edge rule's routine x1 extension to 0.32 (the best did not move beyond 0.16; the "extension beyond 0.16" branch meant the best lying beyond 0.16, which did not happen); 0 diverged at 0.32 (the 60% branch); CE best mean 1.1986, inside 1.18–1.21 (not yet a settled pair).
SCORED: P6_auxgrid_ce | fact-based (§8 L191): best CE aux at lr_M 0.02 = 0.16 (45%, modal); 0.08 (25%); beyond 0.16 (30%); ≥1 diverged at aux 0.32 (40%); settled CE end/floor 1.18–1.21 | best aux 0.16 strictly inside {0.08, 0.32} after one edge extension; mean 1.1986; margins +0.0119 (se 0.0015) and +0.0295 (se 0.0029), 3/3 seeds each, not preliminary; 0 diverged; flops 3.116e11/run | held | modal branch held; 0.16's mean already in the settled-pair band (pair not yet settled: steps B, C pending)
- R-H7: nothing stops the task. Step B for CE (lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08} at aux 0.16, 3 seeds, lr_M 0.02 reused from A; contract L19) may start. No miss; nothing to route.
- Order note (non-blocking): step A CE started 15:18:03, before the P6_agrepro_ce SCORED line (15:20). Under the owner's "Approval before the node" rule (CHARTER appendix, 2026-11-30) a signed run plan advances on the printed pass marker and scoring follows the plan; the provenance shows the code required the CE reproduction pass ("passed check required from .../auxgrid_repro_ce"), and it passed bitwise. Not a finding.

## Scoring: P6_auxgrid_mse (step A, MSE) (theory_admin:tm3, fork, 2026-11-30 15:25)
RULES_AT: 18340db HEAD: d6bd4f7 FRAME_DIFF: read (CHARTER +5, SWARM_SETUP +4 since 18340db, as listed in the 15:21 section; none changes these predictions)
- Decision rule: contract rev 7.1 (md5 d4ff631f83d03ab74f47189bc7ed56d9) L18 ("new cells ... MSE aux 0.08, 3 seeds; edge rule as rev 6.1 (L44–45): while the best is at the top, add ×2 at 3 seeds, at most 3 extensions"), L21 ("a neighbour within 1 paired SE → 'preliminary'"), L23 (precision 2 paired SE).
- Numbers read: $SCRATCH/hn_logs/node/P6_auxgrid_mse.log (GATE OK, signers cm, tm3, km2, am2, cam; 57 prose-format warnings, none an error; REPRO OK 1.3642 on nid001989; replays 0 of 0; "SWEEPM OK (auxgrid mse, K=600): BEST AUX RATE 0.08 INSIDE the range (lr_M 0.02): next is step B, the lr_M re-sweep at aux 0.08"). Output dir bso_P6_muon/auxgrid_mse/: summary.txt, decisions.txt, completion.txt, completion_checks.txt (6 OK), grid_aux_mse.txt (0.08), reuse.txt (REUSE OK 12 cells; dir md5s a3efecfa…, 90e72280… as L16), provenance.txt (PROVENANCE UNCHANGED, replays 0 of 0), six run logs and JSONs.
  - Grid at lr_M 0.02, end/floor seeds 5/6/7, mean: aux 0.005 14.4098/12.7978/13.2247 13.4774 [cited]; 0.01 11.8415/10.2528/11.0598 11.0513 [cited]; 0.02 7.5977/6.2350/7.1706 7.0011 [cited]; 0.04 3.5741/3.4829/3.3557 3.4709 [cited]; 0.08 2.6252/2.8039/2.5631 2.6641 [new]; 0.16 3.1023/2.9485/2.8441 2.9650 [new, edge extension x1].
  - decisions.txt: first grid {0.005 … 0.08} had its best at the top → "EXTEND high 0.16" (one of three allowed) → "INSIDE 0.08". Strictly interior: measured neighbours 0.04 and 0.16, both higher.
  - Margins (paired, 3 seeds; MSE seed variance is large, F1c, so the SE is what decides): 0.04 − 0.08 = +0.8068, se 0.0782 (≈ 10 SE), 3/3 seeds; 0.16 − 0.08 = +0.3009, se 0.0965 (≈ 3.1 SE), 3/3 seeds. Both beyond 2 paired SE (L23) → "best aux not preliminary".
  - 0 diverged; no nan/inf in any of the six JSONs or logs; each run 3.12e11 flops (3.116e11 computed), 9–13 s.
  - summary.txt prints "Muon minus SOAP(F1c): mean −8.2113 se 0.9437 ... RESOLVED DIFFERENCE ... to knowledge/ 'Unexplained differences'". Not a stop marker. It is at a pair not yet settled (steps B, C pending; L22 "an unsettled pair is not a tuned reference"), so it is not a fact about tuned Muon; for the knowledge admin, as for CE (L485).
- No INVESTIGATE line; no value outside a predicted range (the step-A best mean 2.6641 lies inside the "if settled" band MSE 2–3.5, which is scored only when the pair settles).
- Predictions in force (tm3, this note L431–433; fact-based, BEST_STEP L191): "MSE gains per doubling do not shrink: −2.43, −4.05, −3.53. An extension beyond 0.08 is needed (60%); 'best aux rate not located' after 3 extensions (25%)"; "0 diverged runs at aux ≤ 0.08 (90%)". Proposer (L31): "MSE: an edge extension beyond 0.08 is needed (55%)". Outcome: the best is 0.08 itself; the routine ×1 extension to 0.16 was run by the edge rule but the best did not move beyond 0.08 (same reading of "extension beyond" as for CE, L487). So the modal branch (60%) missed, the 25% branch missed, and the residual branch (best located at 0.08, ≈ 15%) occurred. 0 diverged held.
SCORED: P6_auxgrid_mse | fact-based (§8 L191): MSE best aux beyond 0.08 (60%, modal); not located after 3 extensions (25%); 0 diverged at aux ≤ 0.08 (90%) | best aux 0.08 strictly inside {0.04, 0.16} after one edge extension; mean 2.6641; margins +0.8068 (se 0.0782) and +0.3009 (se 0.0965), 3/3 seeds each, not preliminary; 0 diverged; flops 3.116e11/run | missed | the gain per doubling turned over between 0.08 and 0.16 (−0.81 then +0.30); the modal branch extrapolated the non-shrinking slope beyond the measured range
- R-H2b diagnosis: (1) no stand-in or estimator where the theory is exact: the theory sets no rate (contract L26, R-H0a NOT_ANSWERED), so this is a facts-based prediction, not a theory miss (BEST_STEP L191). (2) The object is the one the prediction named (seed-mean held-out end/floor of published Muon at lr_M 0.02, aux swept). (3) No bug indicated: the AUXGRID path reproduced the cited MSE cell bitwise (P6_agrepro_mse), the new cells are finite and 3/3 seeds agree in sign on both margins. Cause: a local slope extrapolated past the measured range; the curve has its minimum between 0.04 and 0.16.
- Does it change the next step (charter §6)? No. The contract's step A handles both branches by the same edge rule, and step B (L19) is the lr_M re-sweep at whatever aux step A locates; the location 0.08 is now measured and resolved. Why the auxiliary group's best rate lies high is already a named explanation question (contract L53; routing proposal T-b).
MISS-ROUTED: P6_auxgrid_mse | no task: facts-based rate-location prediction (L191); the contract's edge rule decides the location, which is resolved (≈ 3.1 and 10 paired SE); the miss changes no next step (charter §6); the explanation question on the aux rate's size is already T-b (contract L53)
- R-H7: nothing stops the task. Step B for MSE (lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08} at aux 0.08, 3 seeds, lr_M 0.02 reused from A; contract L19) may start.

# theory_admin:tm3 (fork), scoring P6 step B: P6_lrgrid_mse, P6_lrgrid_ce (contract rev 7.1, md5 d4ff631f83d03ab74f47189bc7ed56d9), 2026-11-30
RULES_AT: 18340db HEAD: 24f6348 FRAME_DIFF: read
- Numbers read:
  - $SCRATCH/hn_logs/node/P6_lrgrid_{ce,mse}.log: GATE OK (signers cm, tm3, km2, am2, cam); REPRO OK 1.3642 on nid001989; replays 0 of 0. "SWEEPM OK (lrgrid <loss>, K=600): BEST LR_M 0.04 INSIDE the range (aux 0.16 | 0.08): next is step C". The rest are prose-format gate warnings, none an error.
  - Output dirs bso_P6_muon/lrgrid_{ce,mse}/: summary.txt, decisions.txt, completion.txt, completion_checks.txt (12 OK each), reuse.txt (REUSE OK 3 cells each, dir md5s match the stated ones; lr_M 0.02 cited from auxgrid), and 24 run JSONs (0 non-finite values in any).
  - Installed bench/sweepM.sh a941ccfc… and sweepM_summary.py 5040c920… are the files tm traced for steps B and C (R-H1b above).
- CE (aux 0.16), seed means 5/6/7, end/floor:
  - grid: lr_M 0.005 1.2671, 0.01 1.2314, 0.02 1.1986 [cited], 0.04 **1.1957**, 0.08 1.2888.
  - First grid {0.005 … 0.08}, no edge extension; 0.04 is strictly interior.
  - Margins to the best: 0.02 +0.0029 (se 0.0024, 2/3 seeds) and 0.08 +0.0931 (se 0.0023, 3/3).
- MSE (aux 0.08):
  - grid: 0.005 4.2440, 0.01 2.9995, 0.02 2.6641 [cited], 0.04 **2.5458**, 0.08 6.6959 (seeds 9.0630 / 7.8053 / 3.2193: large spread but finite).
  - No extension; 0.04 is strictly interior.
  - Margins: 0.02 +0.1182 (se 0.0992, 2/3) and 0.08 +4.1501 (se 1.7372, 3/3).
- Resolution of the lr_M choice:
  - On both losses, 0.04 against 0.02 is about 1.2 paired SE with 2/3 seeds. By the contract's rule (L21, "a neighbour within 1 paired SE → preliminary") it is not preliminary, and the summary says so.
  - It is not resolved at the decision's precision of 2 paired SE (L23). This does not stop the task: the contract picks the lowest seed mean, step C re-checks the pair, and MF2 runs the tuned lr_M with both neighbours (L22). It is recorded so that MF3 states it.
- Does step B moving lr_M (0.02 → 0.04) require redoing step A?
  - No. L20: "**Step C (consistency)** at step B's lr_M: aux ×0.5 and ×2, 3 seeds (cells reused where measured). Settled if neither is lower by more than 2 paired SE; otherwise A–C repeat once from the new pair".
  - The aux re-check at the new lr_M is step C; A–C repeat only if step C does not settle. The pair is not settled yet, so MF3 is not settled.
- Summary lines "Muon minus SOAP(F1c) … RESOLVED DIFFERENCE": CE −0.1462 (se 0.0097), MSE −8.3296 (se 0.8448). Both are printed at a pair that is not yet settled (L22: "an unsettled pair is not a tuned reference"), so neither is a fact. The knowledge admin holds them as observations until MF3 settles.
- No INVESTIGATE line, and no value outside a stated range (0 diverged, 0 non-finite).
SCORED: P6_lrgrid_ce | fact-based (§8 L191): lr_M stays 0.02 at the new aux (50%); 0 diverged (90%); best inside the first grid | best lr_M 0.04 (1.1957) strictly inside {0.02, 0.08}, no extension; 0.02 +0.0029 se 0.0024 (2/3), 0.08 +0.0931 se 0.0023 (3/3); 0 diverged, 0 non-finite | missed | the modal branch (lr_M stays 0.02) did not occur: lr_M moved to 0.04, by 1.2 paired SE from 0.02; diverged and inside parts held
SCORED: P6_lrgrid_mse | fact-based (§8 L191): lr_M stays 0.02 at the new aux (50%); 0 diverged (90%); best inside the first grid | best lr_M 0.04 (2.5458) strictly inside {0.02, 0.08}, no extension; 0.02 +0.1182 se 0.0992 (2/3), 0.08 +4.1501 se 1.7372 (3/3); 0 diverged, 0 non-finite | missed | lr_M moved to 0.04, by 1.2 paired SE from 0.02; diverged and inside parts held
- R-H2b diagnosis, for both misses:
  - (1) No stand-in or estimator is used where the theory is exact. The theory sets no optimizer rate (R-H0a NOT_ANSWERED; BEST_STEP L191), so these were fact-based predictions and their misses are not theory misses.
  - (2) The object is the one stated: published Muon end/floor (bso.py:592), as traced.
  - (3) No bug is indicated: repro OK, reuse md5s match, 0 non-finite, the completion checks are OK, and both losses move the same way.
  - The 50% probability was a coin flip on a 1.2-SE effect.
- Does it change the next step (charter §6)? No. Contract L20 handles a moved lr_M with step C, and the "lr_M at aux" interaction is exactly what step C's settle test decides.
MISS-ROUTED: P6_lrgrid_ce | no task: facts-based rate prediction (L191); lr_M moved 0.02→0.04 by 1.2 paired SE; the contract's step C (L20) and MF2's neighbour runs (L22) decide the pair; changes no next step
MISS-ROUTED: P6_lrgrid_mse | no task: facts-based rate prediction (L191); lr_M moved 0.02→0.04 by 1.2 paired SE; the contract's step C (L20) and MF2's neighbour runs (L22) decide the pair; changes no next step
- R-H7: nothing stops the task. Step C may start on both losses (contract L20; code traced, installed md5s match):
  - CE at the pair (lr_M 0.04, aux 0.16): aux 0.08 and 0.32, 3 seeds;
  - MSE at the pair (lr_M 0.04, aux 0.08): aux 0.04 and 0.16, 3 seeds;
  - cells are reused where they were measured at lr_M 0.04, and none are yet: the step-A cells are at lr_M 0.02.
- Prediction for step C, unchanged from the note (fact-based): the pair settles within one repeat on both losses (45%). Settled end/floor: CE 1.18–1.21 (the current best 1.1957 is inside), MSE 2–4 (the current best 2.5458 is inside), preliminary.

## Scoring of P6_settle_ce and P6_settle_mse (step C, round 1) — theory admin tm3 (fork), 2026-11-30 ~15:45
RULES_AT: 18340db HEAD: 357165d FRAME_DIFF: read (CHARTER and SWARM_SETUP appendix lines: R is not the focus; structural vs wording; approval and smokes before the node; GPU time only for filled lanes; the coordinator creates masters; calibration results out of startup reading; a node watcher. None bears on this row.)
- Contract: active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f83d03ab74f47189bc7ed56d9.
- Inputs read: $SCRATCH/hn_logs/node/P6_settle_{ce,mse}.log (GATE OK, signers incl. theory=tm3; REPRO OK 1.3642; replays 0 of 0); $SCRATCH/hn_logs/bso_P6_muon/settle_{ce,mse}/summary.txt, decisions.txt, completion.txt, completion_checks.txt (6/6 OK each), provenance.txt (installed md5s sweepM.sh a941ccfc, sweepM_summary.py 5040c920, bso.py 6e264a04 and muon.py 94073fa1 match the traced code; reuse md5s ok); the per-seed logs (no nan/inf/diverged).
- Settle rule, quoted (L20): "**Step C (consistency)** at step B's lr_M: aux ×0.5 and ×2, 3 seeds (cells reused where measured). Settled if neither is lower by more than 2 paired SE; otherwise A–C repeat once from the new pair". Best (L21): "lowest seed-mean held-out end/floor; a neighbour within 1 paired SE → \"preliminary\"". Precision (L23): "2 paired SE (the measured resolution)".
- CE at (lr_M 0.04, aux 0.16), pair 1.1957 (1.2038 / 1.1899 / 1.1934):
  - aux 0.08 (×0.5) 1.2211: +0.0254, se 0.0019 (13 SE), lower on 0/3 seeds;
  - aux 0.32 (×2) 1.2049: +0.0092, se 0.0011 (8 SE), lower on 0/3 seeds;
  - so aux 0.16 is strictly interior and resolved: AUX_KEEP, settled in round 1.
- MSE at (lr_M 0.04, aux 0.08), pair 2.5458 (2.6551 / 2.4973 / 2.4851):
  - aux 0.04 (×0.5) 3.9411: +1.3953, se 0.0397 (35 SE), lower on 0/3;
  - aux 0.16 (×2) 8.4938: +5.9480, se 0.2682 (22 SE), lower on 0/3;
  - so aux 0.08 is strictly interior and resolved: AUX_KEEP, settled in round 1.
- Diverged 0 and non-finite 0 on both losses (replays 0 of 0; the per-seed logs have no nan/inf). No INVESTIGATE line.
- **What "settled" covers.** The rule (L20) tests only the aux coordinate at step B's lr_M. The lr_M coordinate stays as step B left it: 0.04 against 0.02 is +0.0029 se 0.0024 (CE) and +0.1182 se 0.0992 (MSE), about 1.2 paired SE on both. That is not "preliminary" by L21 (more than 1 SE), and the summary prints "the pair not preliminary", correctly. It is not resolved at the decision's 2-SE precision (L23). The contract leaves that to MF2, which runs "tuned lr_M and both neighbours × 3 seeds × 2 losses" (L22). So settling does not resolve the lr_M choice at 2 SE.
  - MF3 must state: "pair settled by the step-C rule (aux resolved at ≥ 8 SE); lr_M 0.04 vs 0.02 at ~1.2 paired SE, unresolved at the 2-SE precision; see MF2's neighbour runs".
- Interaction (observation, not a stop): on MSE the aux optimum is sharp and depends on lr_M. Aux 0.16 gives 2.9650 at lr_M 0.02 but 8.4938 at lr_M 0.04. The settle rule handles this (aux re-tested at the chosen lr_M), so it changes no next step.
- **Muon minus SOAP(F1c) at the settled pair.** CE −0.1462, se 0.0097, 3/3 seeds; MSE −8.3296, se 0.8448, 3/3 seeds. The pair is now settled (L22), so these may go to the knowledge admin as measurements, with this label:
  - "published Muon (composite: Muon group + auxiliary Adam group), unmodified, at the step-C-settled pair (lr_M 0.04; aux 0.16 CE / 0.08 MSE), 3 seeds (5–7), one bench, 600 steps each";
  - against "published SOAP tuned per F1c (rate 0.025 CE / 0.015 MSE, 3 seeds)";
  - **equal steps, not equal flops**: Muon logged 3.116e11 flops, SOAP 3.753e11, ratio 0.8303. The equal-flop numbers are MF2's (L22).
  - lr_M is unresolved at 2 SE (above).
  - Numbers side by side, not a ranking (charter §1, L392). The end loss is a fact, not a theory result (BEST_STEP L191).
  - Explaining the difference is the knowledge admin's R-S2 job (an open active/ task or a request); the theory decides no end loss.
- Predictions scored (contract L32–33; this note's step-C prediction "the pair settles within one repeat on both losses (45%)", the contract's 55%; all fact-based, §8 L191).
SCORED: P6_settle_ce | fact-based (§8 L191): the pair settles within one repeat (note 45%, contract L32 55%); 0 diverged at aux ≤ 0.08 (85%); settled end/floor CE 1.18–1.21 (L33) | PAIR SETTLED round 1 at (lr_M 0.04, aux 0.16), 1.1957; aux 0.08 +0.0254 se 0.0019, aux 0.32 +0.0092 se 0.0011, 0/3 seeds lower each; 0 diverged, 0 non-finite | held | settled in round 1, end/floor inside 1.18–1.21; lr_M 0.04 vs 0.02 is 1.2 paired SE (not preliminary by L21; below the 2-SE precision of L23, which MF2's neighbours cover per L22)
SCORED: P6_settle_mse | fact-based (§8 L191): the pair settles within one repeat (note 45%, contract L32 55%); 0 diverged at aux ≤ 0.08 (85%); settled end/floor MSE 2–4, preliminary (L33) | PAIR SETTLED round 1 at (lr_M 0.04, aux 0.08), 2.5458; aux 0.04 +1.3953 se 0.0397, aux 0.16 +5.9480 se 0.2682, 0/3 seeds lower each; 0 diverged, 0 non-finite | held | settled in round 1, end/floor inside 2–4; "preliminary" not borne out on aux (resolved at ≥ 22 SE), lr_M 0.04 vs 0.02 is 1.2 paired SE (below 2 SE; MF2's neighbours, L22)
- R-H2b: no miss, nothing to route.
- R-H7: nothing stops the task.
  - **MF2** may start at the settled pairs (CE lr_M 0.04, aux 0.16; MSE lr_M 0.04, aux 0.08): tuned lr_M and both neighbours (0.02, 0.08) × 3 seeds × 2 losses, K_M 723 (L22). It needs its own signed RUN lines; the summary says "MF2 at this pair needs its own eqflop RUN lines", and under the CHARTER appendix "Approval before the node", dependent steps read the pair through code rules.
  - **Tb**, which waits on P6's settled pair, may proceed under its own gate: the pair it needs now exists. Its RUN lines and gate are its own.
  - The three "Muon minus SOAP" observations printed before the pair settled (lrgrid, auxgrid) stay observations. Only the settled-pair numbers above carry the MF3 / side-by-side label.

## Scoring: P6_mf2_ce, P6_mf2_mse (theory_admin:tm3, fork, 2026-11-30 16:15)
RULES_AT: 18340db HEAD: ce42e02 FRAME_DIFF: read (adds since the last section: owner answers on the design scout, incl. "yes" to MEMORY_GAIN Thm 5W's curvature-weighted gain as a labelled design choice, so tm3's scout OWNER QUESTION on 5W is settled; "Do not optimize for one problem", so every P6 fact is single-problem (one synthetic bench) and is labelled so; lane-plan and node rules. None changes these predictions.)
- Contract: active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f83d03ab74f47189bc7ed56d9. MF2 rule (L22): "equal-flop runs as rev 6.1 (tuned lr_M and both neighbours × 3 seeds × 2 losses, K_M 723, aux at the settled rate)". Decision (L15): "MF2's side-by-side equal-flop numbers at that pair".
- Inputs read: $SCRATCH/hn_logs/node/P6_mf2_{ce,mse}.log (GATE OK, signers closed=cm, theory=tm3, knowledge=km2, active=am2, code=cam; REPRO OK 1.3642; replays 0 of 0; "EQFLOP DONE (K_M 723)"); $SCRATCH/hn_logs/bso_P6_muon/eqflop_{ce,mse}/summary.txt, decisions.txt, completion.txt, completion_checks.txt (3/3 OK each); all F1c and AF4 reference files md5-pinned OK.
- **K_M check (R-H4, one flop convention: matrix products only, AF4's).** 3.753e11 (SOAP F1c at step 600) ÷ 5.193e8 (logged Muon step, incl. Newton–Schulz 6.636e7) = 722.7, so K_M = 723. Evaluations are at k % 10 = 0, so the last one is at step 720 with 720 × 5.193e8 = 3.739e11 training flops (logged 3.739e+11). Ratios: Muon/SOAP 3.739/3.753 = 0.9963; Muon/Adam(AF4, 820 steps, 3.714e11) = 1.0067. This is rev 6.1 L52's stated convention ("the same for every arm"). Held.
- **Equal-flop grids (end/floor, seeds 5/6/7).**
  - CE, aux 0.16: lr_M 0.02 1.1766/1.1643/1.1694 (1.1701); 0.04 1.1765/1.1696/1.1657 (1.1706); 0.08 1.2837/1.2672/1.2756 (1.2755).
  - MSE, aux 0.08: lr_M 0.02 2.2848/2.5405/2.2337 (2.3530); 0.04 2.2922/2.1302/2.1574 (2.1933); 0.08 8.9072/7.7125/2.9925 (6.5374).
  - 0 diverged, 0 non-finite on both.
INVESTIGATED: $SCRATCH/hn_logs/bso_P6_muon/eqflop_ce/summary.txt | "best lr_M AT AN END of the range (edge rule)" is printed for the MF2 three-rate set {0.02, 0.04, 0.08}. It is not a stop: MF2 locates nothing (L22 has no edge rule), and the pair was settled by step C. At equal flops (K_M 723, a longer decay than the 600-step tuning) 0.04 vs 0.02 is +0.0005, se 0.0026 (0.2 SE, 1/3 seeds favour 0.04): a tie, "preliminary" by L21. On MSE, 0.04 vs 0.02 is −0.1597, se 0.1276 (1.25 SE, 2/3 seeds). **So the neighbour runs do not resolve lr_M 0.04 vs 0.02 at the decision's 2-SE precision (L23) on either loss.** MF3's label must keep "lr_M 0.04 vs 0.02 unresolved at 2 SE (600-step: ~1.2 SE both losses; equal flops: CE 0.2 SE, MSE 1.25 SE)". The CE equal-flop numbers barely depend on it (0.0005).
- **Object check (R-H1): the printed side-by-side is not at the settled pair on CE.** The code (bench/sweepM_summary.py:291 `best_of(rows)`, :307–313 `side(..., rows[best], ...)`) compares the lowest-mean equal-flop lr_M, which is 0.02 on CE, not the settled 0.04 that L15/L22 name. The MSE best is 0.04 = the settled pair, so MSE is unaffected. I recomputed CE at lr_M 0.04 with the code's own `paired`/`load_ref` (read-only, seconds):
  - CE at the settled pair (lr_M 0.04, aux 0.16): Muon 1.1706; SOAP(F1c, rate 0.025) 1.3419: Muon − SOAP **−0.1713, se 0.0121**, Muon lower 3/3; Adam(AF4, rate 0.02) 1.3225: Muon − Adam **−0.1519, se 0.0095**, 3/3. (The summary's lr_M 0.02 lines: −0.1718 se 0.0098; −0.1524 se 0.0073.)
  - MSE at the settled pair (lr_M 0.04, aux 0.08), as printed: Muon 2.1933; SOAP(F1c, 0.015) 10.8754: **−8.6821, se 0.8421**, 3/3; Adam(AF4, 0.01) 11.9150: **−9.7217, se 0.6736**, 3/3.
  - For the coordinator/code auditor (non-blocking for this score; the numbers above are exact): eqflop mode should report the settled pair, not its own best, when the contract names the pair.
- **Predictions in force for MF2.** Computation (this note L427, tm3): "3.754e11 per MF2 run (K_M 723)". Held: 723 × 5.193e8 = 3.754e11; the logged 3.739e11 is the flops at the last evaluation, step 720, by rev 6.1 L52's convention. **No end-loss prediction for the equal-flop runs is in force.** The contract's predictions (L30–33) cover only the rate location and the 600-step end/floor. tm3's adopted list (L428–433) did the same. The only MF2 end-loss numbers ever written are t5's (L72, "superseded; kept for the record"). That is an R-H8 lapse of the theory admin (this instance included, when it adopted the list at 15:0x), not a property of the run. By the record's precedent (ACCOUNTS, "Runs with no prediction score as missed"), the end-loss part scores missed.
SCORED: P6_mf2_ce | computation: 3.754e11 flops per MF2 run, K_M 723 (L427); end-loss: no prediction in force (R-H8 lapse; t5's superseded L72 "Muon − SOAP CE −0.005 (−0.03 to +0.02)" not adopted) | K_M 723 (720 steps logged, 3.739e11, ratio 0.9963 to SOAP); at the settled pair lr_M 0.04/aux 0.16: Muon 1.1706 vs SOAP(F1c) 1.3419: −0.1713 se 0.0121, vs Adam(AF4) 1.3225: −0.1519 se 0.0095, 3/3 seeds; lr_M 0.02 ties 0.04 (+0.0005 se 0.0026); 0 diverged | missed | computation held; end loss had no prediction in force (R-H8), so it scores missed by precedent; theory decides no end loss (BEST_STEP L191)
SCORED: P6_mf2_mse | computation: 3.754e11 flops per MF2 run, K_M 723 (L427); end-loss: no prediction in force (R-H8 lapse; t5's superseded L72 "+1.5 (−1 to +5)" not adopted) | K_M 723 (720 steps, 3.739e11); at the settled pair lr_M 0.04/aux 0.08: Muon 2.1933 vs SOAP(F1c) 10.8754: −8.6821 se 0.8421, vs Adam(AF4) 11.9150: −9.7217 se 0.6736, 3/3 seeds; 0.02 is +0.1597 se 0.1276 (1.25 SE); 0 diverged | missed | computation held; end loss had no prediction in force (R-H8), so it scores missed by precedent; preliminary (MSE seed spread, F1c)
- **R-H2b.** (1) No stand-in or estimator where the theory is exact: the theory sets no rate and no end loss (R-H0a NOT_ANSWERED; BEST_STEP L191). (2) Object: the reported side-by-side on CE was at the equal-flop best, not the settled pair (R-H1 finding above). It is corrected here; its size is 0.0005. (3) No bug in the runs: 3/3 completion checks, references pinned, REPRO OK, 0 diverged. The miss is a missing prediction, not a theory gap and not a measurement fault.
MISS-ROUTED: P6_mf2_ce | no task: the miss is the absence of a pre-run end-loss prediction (R-H8 lapse by the theory admin), not a result that disagrees with one; the theory decides no end loss (L191); it changes no next step (charter §6); the lesson (every RUN label of a signed plan has a prediction in force before the node) is recorded here for the theory master
MISS-ROUTED: P6_mf2_mse | no task: as P6_mf2_ce
- **R-H7 and completion.** Nothing stops. P6's decision (L15) is complete:
  - MF3 = the settled pair (CE lr_M 0.04/aux 0.16; MSE 0.04/aux 0.08), with lr_M 0.04 vs 0.02 unresolved at 2 SE;
  - MF2 = the equal-flop numbers at that pair (above).
  - P6 has no further RUN labels. Stage 3's placement of Muon's step (contract L54: Muon-group and aux-group updates against d* separately) is a follow-up task, not this contract.
- **Label for the knowledge admin (MF2):** "published Muon (composite: Muon group + auxiliary Adam group, SingleDeviceMuonWithAuxAdam, muon.py md5 94073fa1…, unmodified) at the step-C-settled pair (lr_M 0.04; aux 0.16 CE / 0.08 MSE), K_M 723 steps with its own linear decay (last evaluation at step 720, 3.739e11 training flops, matrix products only, AF4's convention; ratio 0.9963 to SOAP, 1.0067 to Adam), seeds 5–7, against published SOAP tuned per F1c (CE 0.025 / MSE 0.015, 600 steps) and Adam per AF4 (CE 0.02 / MSE 0.01, 820 steps); numbers per flop side by side, not a ranking; one synthetic bench (yardstick_seq), one size, single-problem (owner 2026-11-30, 'Do not optimize for one problem'); MSE preliminary (seed spread); lr_M 0.04 vs 0.02 unresolved at 2 paired SE; end losses are facts, not theory (BEST_STEP L191)". Use the settled-pair CE numbers above (−0.1713 / −0.1519), not the summary's lr_M 0.02 lines. The resolved differences go to knowledge/'s "Unexplained differences" (R-S2) with a request or an open task. Explaining them is the knowledge admin's job.

## R-H2b and routing for P6_aux_ce / P6_aux_mse (theory_admin:tm5, fork, 2026-11-30; owed under SWARM_SETUP §0c and CHARTER L427 — the owner settled PS12 as BLOCK)
RULES_AT: 6c6bc7d HEAD: 2a10fdf FRAME_DIFF: read (db934d0 self-dependence ruling; e804811 proposer rule; rankings-not-results 896bca6)
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
Both lines (SCORED L201–L202) scored a fact-based expectation (t5: "moves the rate on at least one loss, 30%"; t6 wrote no theory prediction — §8 L191: nothing about end loss is theory). Measured: AUX RATE NOT SETTLED after one repeat, would move to 0.08 (CE) and 0.04 (MSE) (node/P6_aux_{ce,mse}.log L44). Since then MF3 located the rates: CE aux 0.16, MSE aux 0.08 at lr_M 0.04, resolved (P6_auxgrid scoring above, margins ≥ 3 paired SE, 3 seeds). So WHERE the rate is, is answered; WHY it sits ~8× the carried value is not.
R-H2b, per-step causes first (FORK_CHECKLIST 5):
- (1) Target / object — THE CAUSE OF THE MISS: the expectation carried AF3's tuned torch-Adam rate (all tensors, betas 0.9/0.999) to Muon's auxiliary Adam group (only the non-matrix tensors — emb, pos, head, LayerNorm and every non-2-D tensor, bso.py L466–472 — with betas 0.8/0.95, bso.py L447, L488). Those are different objects: the best rate of a whole-network Adam is not the best rate of the non-matrix group's Adam inside Muon. Not a theory miss.
- (2) Estimator: factor-2 rate grid, 3 seeds, edge rule; MF3's location resolved — not the cause.
- (3) Readout: end/floor at 600 steps, same F and seeds as the sweep — consistent; not the cause.
- (4) Code: aux-group membership and betas traced (bso.py lines above); REPRO OK on every line — no bug found.
- Path effect ("right per step, wrong over the run"): not invoked; the per-step question below comes first (CHARTER 6c6bc7d).
The why, framed on OUR design (not a ranking of Muon — CHARTER 896bca6): our designs (OH1 v4 and later) apply one per-tensor rule to all tensors; the non-matrix group needing a per-step scale ~8× a whole-network Adam's is a statement about the non-matrix tensors' scale, which is exactly Tb's decision (a separate rule for non-matrix tensors, or one rule). The theory's per-step object is the line optimum along the group's own direction (DESIGN O4; inside R, E10). Tb (rev 2.2, 8d32940b, ALL_FOUR_PASS, queued) already measures, at MF3's pair, d_a's line optimum s_line on set A (real-loss line search inside {ρ̂₃₂ > 1}, 0.999 guard), with Muon's own step at s = 1. So the why is testable from Tb's planned outputs with no new run: s_line(d_a) ≈ 1 means the tuned aux rate is the per-step line-optimal scale for the non-matrix group (and the carried rate was ~8× too small per step); s_line(d_a) far from 1 means the end-loss optimum is not the per-step optimum for that group — then Tb's (a)/(b)/(c) reading carries it.
Independence flag (item 9′): s_line is read on A (seed 31021), independent of the step's batch and memory — no self-dependence.
Prediction (fact-based, 1 seed, preliminary): s_line(d_a) at k = 150 and 500 in [0.5, 2] on CE 60%, on MSE 55%; outside on at least one state 40%.
WHY-OPEN: P6_aux_ce | Tb rev 2.2 (active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, signed, queued) | why the non-matrix group's tuned aux rate is ~8× the carried whole-network Adam rate; answered by Tb's s_line(d_a) at MF3's pair
TEST: P6_aux_ce | read Tb's tb_ce output: s_line(d_a) at k = 150, 500 (and k300 if due); s_line in [0.5, 2] at both states → per-step line-optimal scale explains the tuned aux rate; else route to Tb's (a)/(b)/(c) decision; no new run, no new contract
WHY-OPEN: P6_aux_mse | Tb rev 2.2 (active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, signed, queued) | as P6_aux_ce, MSE (tuned aux 0.08 vs carried 0.01)
TEST: P6_aux_mse | read Tb's tb_mse output: s_line(d_a) at k = 150, 500; same reading as P6_aux_ce
This supersedes am4's MISS-ROUTED for P6_aux_mse (P6_active.md L371) as the theory routing: P6 rev 7.1 settled WHERE (MF3) and disclaims the why; the why is routed to Tb's planned readout above. No request file is needed: the test is a reading of a signed, queued task's outputs.

## Routing fix (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-11-30
The WHY-OPEN lines at L619–L622 used the two-line form, which does not count (DEBTROUTE_code.md (4), CHARTER L427). The R-H2b above (L609ff) stands. The one-line form, with the signed Tb rev 2.2 contract as the TEST file (it runs s_line(d_a) at MF3's pair; the L620/L622 readings are its detail):
WHY-OPEN: P6_aux_ce | cause = target carried from whole-network Adam (non-matrix tensors, betas 0.8/0.95) | TEST: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
WHY-OPEN: P6_aux_mse | cause = target carried from whole-network Adam (non-matrix tensors, betas 0.8/0.95) | TEST: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
