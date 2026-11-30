# Active admin audit of Tb rev 1 (T-b), md5 6da1cc4c877c053c2d11e3b60f79380d (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md
DECISION: whether our design treats the non-matrix tensors (embedding, head, LayerNorm) with their own operator/memory rule or with the same per-tensor rule as the matrices (OH1 v4 and later designs apply one rule to all tensors).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | Starts only after MF3 exists with a settled rate pair
First full audit (md5sum today 6da1cc4c…, committed ce54a22). Frame diff 1919c28..4c80307 read: CHARTER appendix "Node 62316800 and future nodes" (every new allocation needs the owner's yes), "Signed work moves at once", "Node for OH1v4_MSE" (that node's approval names the OH1v4_MSE runs and T-c or P6 only); SWARM_SETUP §0c. Relevant here: R-H10 below.

## RULINGS (verbatim; $SCRATCH/hn_logs/held/masters/active/RULINGS.md)
- BS L191 "Anything about more than one step or about the final loss." — OBEYED: L16 "Nothing about the end loss is claimed"; the readings are one-step (L47); end losses (MF1) are only the facts the why question starts from.
- CH L11 / L392 (no bar; "Rankings appear only on request") — OBEYED: L7 "Muon is a reference point measured to understand why it works".
- CH L51 (published Muon unmodified) — OBEYED: L22 "muon.py 94073fa1…, unmodified".
- CH L24 / L391 / L395 (root-test estimate is an estimate; 0.999 guard labelled cap-set) — OBEYED: L25 "inside {ρ̂₃₂ > 1} with the 0.999·ρ̂₃₂ guard (labelled cap-set)".
- CH L398 (Node for OH1v4_MSE) and the new-allocation rule — OBEYED: L35 "new allocations need the owner's yes".

## R-H00 (first) — FAIL
- Why question (L3): present, and it is the knowledge admin's R8 (R-S2 standing job, SWARM_SETUP §0c). Precision (L11), effort (L12), stop condition (L13), dependency (L4: runs only after MF3 has a settled pair; returns to the coordinator otherwise). Creating the contract before MF3 is not R-H7: nothing runs until the result it depends on exists. PASS on those parts.
- FAIL 1 (decision link). The decision (L10) is about OUR design's rule for the non-matrix tensors. The planned readings are about Muon's step at Muon's states: each group's share of Muon's one-step decrease and Muon's fraction of each restricted ray (L13, L26), and both predictions (L29–L30) are about Muon's rule. No stated outcome maps to the decision: a result "the auxiliary group carries ≥ 50% of Muon's decrease" says where Muon's step gets its decrease, not whether OH1 v4's one-rule-for-all handles those tensors badly. Only the restricted rays (where the reference order-1 decrease lives by group) bear on our design, and the contract does not say how. Fix: an outcome → decision map (which result opens a per-group design task, which leaves one rule), or re-point the Decision to R8's explanation as the knowledge task it is, naming the design question as the follow-up it may open; or add OH1 v4's step at the same split.
- FAIL 2 (what the precision is on). L25 puts every direction at its own line optimum, then L26 forms shares dec(d_μ)/dec(d), dec(d_a)/dec(d) and an "interaction" dec(d) − dec(d_μ) − dec(d_a). With each direction at a different scale this is not a decomposition of one step: the shares need not sum near 1 and the interaction mixes scale effects with coupling. L25 also measures "Muon's actual step at s = 1". Fix: define the shares at one common scale (Muon's actual s = 1, with d_μ, d_a at the same s), and report the line-optimum values separately as "fraction of own line optimum".

## R-H0p — PASS
- Each reading restated: shares and fractions are one-step decreases on F (2048 fresh sequences) of directions built from a reference optimizer's step, labelled one-step (L47); the restricted rays are an order-1 stand-in on one group's block of G_D, "never d*" (L7, L24, L47); the cap is the root-test estimate with the 0.999 guard, cap-set (L25); no end-loss or multi-step claim (L16); Muon a reference point, no ranking (L7). No theory object is a design option; no estimate is called the quantity.
- Text (non-blocking, R-S2): L3 compares "about 3.9× on MSE" (a ratio, 13.4774/3.4709 = 3.88) with "3.26" for lr_M (an absolute difference, P6 rev 7.1 L7). The like-for-like MSE aux difference is 10.01 (13.4774 − 3.4709). The conclusion (aux moves the end loss more) holds; state both as differences or both as ratios. CE 0.19 checks (1.4028 − 1.2105 = 0.1923).

## Row
- R-H0a–c + Needed? (L15–L19): present and correct when checked. R-H0a NOT_ANSWERED is right (a per-group split at a state is a computation, not decided by BEST_STEP). R-H0b NOT_MEASURED per group: MF1 has end losses only (knowledge/muon/FACTS.md L24); P6 rev 7.1's aux grid measures end loss against the aux rate, not the step by group (P6 rev 7.1 L16–L22); RUNS.md has no per-group row (grep). R-H0c: none. PASS.
- R-H5: Lookups L40–L44 present (theory, facts, tried before, what is different, why it can change the answer, movement). PASS. Non-blocking: routing proposals rev 3 (a9, L82) say "after P6 rev 7's MF2"; the contract says after MF3 (the settled pair), which is the right dependency (states need the pair, not MF2's equal-flop runs). Align the routing file's wording if it is reissued.
- R-H6: constants disclosed (1024/2048 sequences and seeds, CGLS 250, ±20%, 0.999 guard); the task's decision does not depend on their values beyond the stated precision; preliminary labels (L46–L47). PASS.
- R-H8: FAIL (cost). L24 lists five directions to put at a line optimum (d, d_μ, d_a, r_μ, r_a; L25 "Each direction at its line optimum"); L34 costs four. Per state: 2 × 3.6e12 + 5 × (1.65e12 + 1.2e11) = 7.2e12 + 8.85e12 ≈ 1.6e13 (not 1.4e13); 4 states ≈ 6.4e13. Replays: states k = 150 and 500 of one loss come from one 600-step run, so 2 replays (6.2e11), not 4 (1.2e12), unless each state is replayed separately (then say so). Total ≈ 6.5e13 flops (not 5.8e13), +1.6e13 per extra state; wall ≈ 6 min at the stated 5.6e-12 s/flop still holds. Unit costs check against P7 rev 3 L138 (3.6e12 ref solve; 1.65e12 three root tests; 1.2e11 25 line forwards). Predictions are numbers with probabilities, fact-based, labelled (L28). Fix: recount and restate.
- R-H10: runq with GATE, REPRO OK, replay check, smoke of the exact command (L35, L38). PASS. Note: the current node approval (CHARTER "Node for OH1v4_MSE") names only the OH1v4_MSE runs and T-c or P6; T-b needs the owner's yes for an allocation (L35 says so).
- R-H13: REPRO OK in pre-run checks (L38). PASS.
- R-H14: new item (L44); no move. PASS.
- R-S3: one script, 4 states (+2 at most). PASS.

## Required fixes (text; one revision)
1. R-H00: an outcome → decision map for the stated decision (or re-point the decision to R8's explanation and name the design follow-up it may open, or add OH1 v4's step at the same split).
2. R-H00: define the group shares at one common scale (Muon's s = 1), and report each direction's line-optimum value separately; drop or redefine the "interaction" term accordingly.
3. R-H8: cost for five line-searched directions and the replay count (≈ 6.5e13 flops).
Non-blocking: L3 ratio vs difference; routing rev 3's "after MF2" vs the contract's "after MF3".

R-H0p: PASS
R-H00: FAIL
SIGN gate=Tb role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=6da1cc4c877c053c2d11e3b60f79380d runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=Tb role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H00,R-H8

## Consolidation (active admin am, 2026-11-30), md5 6da1cc4c877c053c2d11e3b60f79380d
Tb_theory.md and Tb_closed.md do not exist at HEAD 4c80307; Tb_knowledge.md exists but is not committed (no git log entry). Nothing to consolidate yet.
CONSOLIDATED: PENDING (theory tm, closed cm notes missing; knowledge km note not committed)
