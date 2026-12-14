# Tb.u6 active audit, contract_md5 1f7fc922292bb2e08dc0ddbe89295029 (dispatcher fork of the active expert, job 20261214-033641_Tb.u6_audit_124d, HEAD 7e474bf)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md (md5sum checked). Active row only, not the consolidated verdict. The other roles' Tb.u6 notes were not read.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether a new test of the gap between the tuned aux rate and the one-step best is opened now, or it stays with R8's end-loss part and the open P6_aux WHY held by Tb

## Checked
- records/facts/tb_ce.json difference 3; DF70; MF3; F17; Tb.u4 (draft) and its triggers; Tb.u1's method and predictions; D1 rev 2.7 (states, batches); Tb rev 2.2 stop condition; Tb_theory.md scoring of tb_ce; THEORY L157, L848, Corollary of Proposition 5.10; CHARTER's per-step-causes entry. No GPU, no run.
- Item 1 recomputed: dec(d) - dec(d_mu) = -2.8168e-2 (state 150), -5.365e-4 (state 500). The inference "loss at s = 1 above loss at s = 0, so the minimiser is below 1 on a unimodal line" is correct; unimodality is a shape hypothesis, not a truncation.

## Row
- R-H0p PASS: nothing about the final loss is claimed; no bar; no path effect diagnosed.
- R-H00 PASS: both outcomes possible, one sign is enough for item 1, effort small.
- R-H0a-c PASS as far as answered.
- R-H5 PASS: Tb, Tb.u1, Tb.u4 named; overlap with Tb.u4 noted below.
- R-H6 PASS; R-H8, R-H10, R-H13 N/A: no run, no code.
- R-H14 FAIL (finding 1): an open per-step cause is deferred with nothing that tests or revives it.
- R-S3 PASS.

## Findings
1. MUST. Item 2 leaves the estimator cause open ("Whether these two batches are typical is not measured"), and no open task reads it: Tb.u1 uses the same states and the same one-batch step d, tb_ce_k300 is one more state with one batch, D1 reads one batch per state. T1-T4 do not catch it either. So item 5's "the step-level causes of the P6_aux WHY are still being tested (k = 300, Tb.u1)" does not hold for this cause, and CHARTER's order (per-step causes first; every open why gets a test) is not met. Fix, either: (a) request the cheap test - at the saved states 150 and 500, published Muon's step from several fresh batches with the same optimizer state, L(theta + d_mu) against L(theta + d) on F per batch (and s_line of d_a if wanted), a login-GPU diagnostic of minutes - by a WHY-OPEN line with its TEST file; or (b) state why no outcome of it can change the decision (R-H00), and add a revive trigger for it. The corollary of Proposition 5.10 does not settle it: it compares a batch population's scale with its mean step's, and says nothing about where one batch's line optimum lies in the population.
2. "Open elsewhere" and T4: T4 reads s*_{a|mu} from Tb.u1's output, but Tb.u1's contract does not print or score it (it prints a_a, c_mua, c_aa), and the only request for it is in Tb.u4, unsigned. Add an OWED line or name who computes it. T4 also does not "contradict item 1": an order-1 value on A of at least 1 against the all-order sign on F would show that order 1 is not the loss along that line.
3. T1-T3 are cited by line number from Tb.u4, a draft not signed (its active row was BLOCK). Write the three triggers out here, or cite where R11's trigger is already tracked.
4. "F17 ... 3 seeds": F17 has 2 admissible seeds (5, 7; knowledge/facts/F17.md, correction C1), and the reading used is labelled "Interpretation (open)". No decision rests on it here.
5. T1-T4 give R8's own question (the aux rate against lr_M, over training) no trigger if BENCH2 shows it on another problem; T3 is about the interaction only.
6. Soft: Tb.u4 and Tb.u6 both hold R8's end-loss part; one note could carry both.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Whether these two batches are typical is not measured.

ROW: BLOCK

# Tb.u6 active audit, contract_md5 06e2f92b56e8cc94e4c580fbdb41369a (dispatcher fork of the active expert, job 20261214-034511_Tb.u6_audit_a2c7, HEAD at job 36bdefd)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md (md5sum checked: match). Active row only. The knowledge and closed records at this md5 and the 1f7fc922 records were read; finding 1 below is in none of them.

## RULINGS (best_step/BEST_STEP.md, verbatim)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether tbu6_ce is run as written, or its optimizer-state restore and code checks are fixed first

## Checked
- DF70 rows L10-L12, L19, L30; dec(d_mu) - dec(d) = 2.816835e-2 and 5.364861e-4 recomputed; MF3 headline; tb_ce.json difference 3; THEORY L157, L512, §8(b), and L848 at d764b30; CHARTER L409.
- theta_150/151/500/501 of smoke_ce/replay and ce/replay have equal md5s, so the bit check against the smoke replay is a check against DF70's states. Smoke results.json md5 as cited. Seed 31111 appears in no bench script or inbox file. ys.draw exists (bench/yardstick_seq.py).
- Optimizer restore, CPU, seconds, torch 2.10 image, pinned muon.py: Optimizer.load_state_dict deep-copies param_groups only; momentum_buffer, exp_avg, exp_avg_sq of the loaded dict are used as is. After load_state_dict(sd) and one step, those tensors of sd have changed, also when sd is a deepcopy taken once before the load. No GPU, no run.

## Earlier findings (1f7fc922)
1 answered: the estimator cause now has a test (L38-L56), with a reading rule. 2, 3, 5 answered: T1-T4 written out (L62-L66). 4 answered: "2 admissible seeds" (L59). 6 (soft) stands, no action.

## Row
- R-H0p PASS; R-H00 PASS (Down takes item 1's sign away from the step rule and holds back Tb.u1's outcome; effort small); R-H0a-c PASS; R-H5 PASS; R-H6 PASS; R-H10 PASS (login GPU, no allocation); R-H13 N/A; R-H14 PASS; R-S3 PASS.
- R-H8 FAIL (finding 1): the code checks can pass while the fresh batches are not read at the state the contract names.

## Findings
1. MUST. L41-L43: "copy the weights and the optimizer state" once, then "restore them" before each of 65 calls, is not safe with torch's load_state_dict: the loaded copy's momentum and Adam buffers are updated in place by the call, so the next restore returns a drifted state. The listed order takes the pool batch first, so "the restored-state call on the pool batch gives theta_{k+1} bit for bit" passes and all 64 fresh batches run from moving optimizer states; dhat is then not Delta(k) and no listed check says so. Fix (two sentences): load a fresh deepcopy of the saved optimizer state before every call; repeat the pool-batch call after the 64th fresh batch and require theta_{k+1} bit for bit again. A must because audit findings that are not must do not reach the code job (node/swarm/pipeline.py code_job: only code-review musts).
2. L53: "of a typical sign" does not follow from the mean; make it conditional on the share of batches above 0.5, or say "the batch mean has that sign". Tb.u1 reads line scales from theta, not this quantity (also in the closed record).
3. L55: Indeterminate leaves the estimator cause open with no revive trigger; add it to the T list.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | restore the weights and the optimizer state, take that one call, record d^b

ROW: BLOCK

# Tb.u6 active audit, contract_md5 369c2e2e74316696e7f53b7ee01cf914 (dispatcher fork of the active expert, job 20261214-035545_Tb.u6_audit_dca7, HEAD c3f91c2)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md (md5sum checked: match). Active row only. The knowledge and closed sections and records at this md5 were read.

## RULINGS (best_step/BEST_STEP.md, verbatim)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether tbu6_ce is run as written

## Checked
- Diff 06e2f92b -> 369c2e2e (7a4312c..001b726): restore, pool-batch check after the 64th batch, "typical" made conditional, T5.
- bso.muon_set_lr, muon_split, muon_state, run_muon's loop, ys.draw. THEORY lines L862 (at 3d5dd19) and L848 (at d764b30) read as cited. knowledge/ASSETS.md L166 (MF3's saved states). No GPU, no run.

## My findings at 06e2f92b
1 (must) answered: a fresh deepcopy of the saved optimizer state is loaded before every call (L41), weights copied in, rates set again, and the pool-batch call is repeated after the 64th batch with a bit-for-bit requirement (L43), so a drifting state fails a check. The save is a deepcopy of state_dict() before calls 151 and 501, and the replay ends before item 2 touches the state. 2 answered (L53). 3 answered (T5, L67).

## Row
- R-H0p PASS; R-H00 PASS; R-H0a-c PASS; R-H5 PASS (finding 1); R-H6 PASS; R-H8 PASS; R-H10 PASS (login GPU, no allocation); R-H13 N/A (tb_u6.py not written); R-H14 PASS (finding 2); R-S3 PASS.

## Findings (neither is a must: neither changes a number the run prints or the reading at state 150)
1. L76: MF3's saved states at k = 150 and 500 (ASSETS L166) are not named. The replay makes the same states, checked bit for bit, at minutes of unbilled login-GPU time; the code job may keep it. Name the asset in Lookups.
2. L54: the Down branch's follow-up (the line s -> E_b L on fresh batches before Tb.u1's outcome is used in a design) has no OWED line. If tbu6_ce reads Down, the scorer records it.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | load a fresh `copy.deepcopy` of the saved optimizer state

ROW: PASS
