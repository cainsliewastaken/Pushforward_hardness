# D4MSE.m1.u3: closed audit

## First audit (dispatcher fork of the closed expert, job 20261214-104558_D4MSE.m1.u3_audit_edc4)
Contract: bs_optimizer/theory/inbox/D4MSE.m1.u3.md, contract_md5 6b036bab0ed3dc6ac5a5575f57815d0f (md5sum checked), HEAD 11869a0e. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: Φ₁ is labelled order 1, R dropped, kernel at θ; one step; the label block claims nothing about training, the best step or R.

### First item, R-H0c: not tried (PASS)
- No fact, closed or held line reads whether the 20 % margin on squared error changes a design choice. closed/INDEX.md has no D4 line; OH5 (L20) is a several-step hold with a measured gain. D4MSE.u1, D4MSE.m1.u1 and .u2 are other differences of the same line of work. DF93 L43 open item (1) is the gap this contract answers.
- Not flawed by design: it is a derivation on saved output and asks first whether a further measurement changes a decision (charter §6).

### Row
- R-H9 N/A: nothing moves to closed/. The margin stays [open] with revive triggers T1–T3, and neither gain target is closed. No closed/INDEX.md line is owed.
- R-H14 PASS (new task from a fact difference; no directory move). R-H4 N/A (no baseline run or compared). R-H3 PASS (order 1 stated). R-H11 PASS (1 seed, preliminary, labelled). R-H5 PASS (no run; DF93 reused; wording C2).
- R-H1 FAIL (M1).

### M1 (must; L25-L26, T2 at L37): the pooled arm is not the contract's pooled family
- L25 defines the pooled family as z = (s, sg·1): one gain for all tensors. bench/d4_onestep.py L1213-L1214 forms gI_loo = trP/(trP + trS_loo) per tensor, and L1373 steps A2 with that vector.
- In $SCRATCH/hn_logs/bso_D4/onestep_mse_r1/results.json (md5 c0e3bd460338d0a559290c92407219ec) A2 is 64 batches × 20 tensors; at k = 500 the batch-mean gains run 0.114 to 0.608.
- So A2 is not in that subspace. A2 and A3 are two points of one per-tensor family (s, g_1..g_n): the inclusion says nothing about these arms, and T2's "joint solve of item 2 for both families" would set one scalar gain against per-tensor gains.
- Minimal fix: state A2 as per-tensor pooled gains, drop the family inclusion and "not of the two families", and rewrite T2 as a comparison of the two targets' gain vectors, each at its own scale. Items 1 and 3, and the answer (no further run now), do not rest on item 2.
- The active note (same job round) reports the same defect; checked here against the code and the saved arms.

### Wording (do not block)
- C1, L33: "no design choice depends on which side of 0.2 it lies". The parent contract (D4MSE.m1, "What each outcome changes") opens a squared-error design question for the weighted target on "5W ahead" at >= 2 of 3. Name that branch and say that undecided neither opens nor bars it, T1 being the route. A3s − A2s is positive beyond 2 SE at all four states, so the theory merge should keep T1–T3 beside DF93's open item (1), where they can be found.
- C2, Lookups "Tried before" (L57): add D4MSE.u1, D4MSE.m1.u1 and .u2 (earlier derivations on saved output from the same results).

DECISION: whether the 20 % margin of the loss-weighted over the pooled gain is measured further before a squared-error memory-gain design is written
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u3.md | R-H0c closed: not_tried (closed/INDEX.md has no entry on this margin; OH5 is a several-step hold on another question).
VERDICT: BLOCK (one must finding, M1; C1–C2 wording)
R-H0c: not_tried
ROW: FAIL (R-H1)

Correction to C2: the "Tried before" line is L47 of the contract, not L57.

## Second audit (dispatcher fork of the closed expert, job 20261214-110655_D4MSE.m1.u3_audit_61c7)
Contract: bs_optimizer/theory/inbox/D4MSE.m1.u3.md, contract_md5 3e8d4e30ecb14f284dacf666aca4df32 (md5sum checked). Job names HEAD 4410ae01; checkout HEAD at the audit 41b87ec6. Delta against 6b036bab (git diff: line numbers in Needed? and item 3, Object, item 2, T2), with R-H0p re-read on the whole. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: Φ₁ is labelled order 1, R dropped, kernel at θ; one step; the label block claims nothing about training, the best step or R.

### First item, R-H0c: not tried (PASS)
Unchanged: closed/INDEX.md has no line on this margin; OH5 is a several-step hold on another question; DF93 L43 open item (1) is the gap answered. T3 is not yet met: node/done.txt has no run of D4.m1's one-step arms (only the refused smoke d4m1_smoke_cpu).

### Earlier findings
- M1 repaired. L21 states A2 as 20 per-tensor leave-one-out pooled gains (checked: bench/d4_onestep.py gI_loo, stepped as arm A2); the family inclusion and "not of the two families" are gone; L23-L26 put A2 and A3 in one per-tensor family; T2 (L37) compares the two targets' gain vectors, each at its own scale.
- C1 (wording, open): L33 does not name the parent D4MSE.m1 branch ("5W ahead" at >= 2 of 3 opens a design question). Undecided neither opens nor bars it; T1 is the route. At the theory merge keep T1–T3 beside DF93's open item (1).
- C2 (wording, open): "Tried before" (L47) omits D4MSE.u1, D4MSE.m1.u1 and .u2.
- C3 (wording, new): L23 and L26 say "best point" and "at a best step" for the Φ₁ optimum of the per-tensor family. That is a stand-in, not the best step (charter §4): say "the family's Φ₁ optimum" where merged.

### Row
R-H9 N/A (nothing closed or held; the margin stays [open], no closed/INDEX.md line owed). R-H14 PASS (no directory move). R-H5 PASS (no run; DF93 reused). R-H1 PASS (arms match the code and DF93). R-H3 PASS (order 1 stated). R-H4 N/A (no baseline run or compared). R-H11 PASS (1 seed, preliminary, labelled). R-H0p PASS (no theory object made a design choice; the 20 % is called not derived).

DECISION: whether the 20 % margin of the loss-weighted over the pooled gain is measured further before a squared-error memory-gain design is written
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u3.md | So the ratio 0.23 / 0.08 / 0.28 is the margin between these two target constructions, and the joint solve does not give what that margin would be at a best step.
VERDICT: PASS (no must finding; C1–C3 wording)
R-H0c: not_tried
ROW: PASS
