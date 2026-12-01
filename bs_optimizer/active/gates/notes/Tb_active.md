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

---
# Delta round: Tb rev 2, md5 fbb1131ab1f110f97ac02cb526b528a6 (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: fe695f5 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is closed with one rule kept.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | the s = 1 shares, which decide (a)–(c), do not use the rays.
Frame diff read: CHARTER node lines (62316800; OH1v4_MSE node approval; "signed work moves at once") and SWARM_SETUP §0c. Relevant here only to L41: the current node's approval does not name T-b, so a new allocation needs the owner's yes; rev 2 says so. md5 confirmed (fbb1131a…, committed at fe695f5). Brief from COORD term 2 (socket 1946880, the open term in ROSTER.json at HEAD).

## R-H0p on the whole revision: PASS
- Reference: "the order-1 ray −G_D⁺g_D restricted to each group (a stand-in for the order-1 part of the full-data best step, never d*)" (L7); "The split is a measurement of one step, not a theory result" (L7). Restricted rays labelled "[stand-in: order 1; block restriction]" (L30).
- Cap: lines optimised "inside {ρ̂₃₂ > 1} [truncation: finite K = 32, root-test estimate of R] with the 0.999·ρ̂₃₂ guard"; capped values labelled per E8 (L29). No fraction or radius as an input of a theory object.
- No bar or ranking: Muon "a reference point measured to understand why it works (L11, L392: no rankings)" (L7). No end-loss theory: "BEST_STEP decides nothing per group, and nothing about the end loss (L191)" (L20); F17 cited, R8 answered only in part (L3, L53).
- Divergence: non-finite values classified per E10 item 5 (L32). Owner decisions: compute line (L41) matches CHARTER's node rule.

## Round-1 findings against the diff (rev 1 6da1cc4c → rev 2)
Theory (Tb_theory.md, findings 1–4, R-H1b):
1. Shares at Muon's s = 1, interaction of one step: FIXED (L28; d = d_μ + d_a, L27; the interaction is now dec(d) − dec(d_μ) − dec(d_a) at one scale). Line-optimum readings separate, labelled "direction quality, scale removed" (L29). Stop condition names the s = 1 shares (L17).
2. Bind flags and E8 labels: FIXED (L29).
3. R-H2a, solve error vs ±20%: FIXED in method (L31: bias direction stated, residual and order-1 decrease at 64 and 250, "unconverged ray" label, solver `stepgap.cg`, checked at bench/stepgap.py L94). But see new finding N1: L31's claim that the decision does not use the rays is false.
4. Cost, 5 directions: FIXED (L39–L40), recomputed below.
R-H1b group-mask precondition: FIXED (L44: (G_D)_{xx}u = P_x G_D P_x u on input and output, g_{D,x} = P_x g_D, d_μ + d_a = d to 1e-6, with code audit and R-H1b trace).
Active (round 1, this note L35–L39):
1. Outcome → decision map: FIXED (L11–L14), subject to N1 and N2.
2. Shares at one common scale (s = 1): FIXED (L28).
3. Cost ≈ 6.5e13: FIXED (L40). Non-blocking L3 ratio vs difference: FIXED (L3: "by 0.19 on CE ... 10.01 on MSE ... at most 0.1045 and 3.26 for lr_M"). MF2 vs MF3: rev 2 correctly depends on MF3 (L4); L64 sends the wording fix to the routing file. OK.
Knowledge: K1 (F17, partial answer to R8): FIXED (L3, L48, L53). T1 (one unit, grid spans): FIXED (L3). Confirmed also in the knowledge rev-2 section of Tb_knowledge.md (uncommitted at fe695f5).
Closed non-row notes: ρ̂₃₂ truncation label (L29), E10 classification (L32), E8 reading (L29): all present.

## New findings
- **N1 (R-H00; blocking, one-line fix).** L12 outcome (a) requires "d_a's fraction of r_a (scale removed) ≥ 0.5", a reading against the restricted ray r_a. L31 says "the s = 1 shares, which decide (a)–(c), do not use the rays". They contradict: (a) uses a ray fraction, which L31 itself says is biased upward at order 1 against an unconverged CG iterate, and which is "cap-set, E8: ray length inside the estimate, not operator quality" when d_a's line optimum binds (L29). So the decision rule can open a design task on a biased or cap-set reading. Fix (either): (i) decide (a) on the s = 1 shares alone and report the fraction as context; or (ii) keep the fraction in (a) only where its solve is converged (order-1 decrease changes by less than 20% from 64 to 250) and d_a's line optimum is not cap-set, else (a) falls to (c); and correct L31 to match.
- **N2 (R-H00 precision; text).** L15 "each s = 1 share to ±20% (enough to place it in (a), (b) or (c))": a share near a threshold (0.5 or 0.3) with a ±20% error cannot be placed. Say what the rule does when a share's bootstrap interval straddles 0.5 or 0.3 (e.g. it reads as (c)), so the outcome is always defined.

## Row
- R-H00: FAIL (N1; N2 text). The decision is a real design fork (L10), effort small to medium with reason (L16), stop condition bounded at ≤ 3 states per loss (L17).
- R-H0a–c / Needed?: PASS (L20–L23). R-H0a NOT_ANSWERED is right (no per-group statement in BEST_STEP); R-H0b NOT_MEASURED per group (MF1 end losses only, MF3 pending, F20 SOAP); R-H0c none.
- R-H5: PASS (L46–L50: theory, facts incl. F17, tried before, what is different, why it can change the answer, movement "new item").
- R-H6: PASS (250 iterations, |A| 1024, |F| 2048, ±20%, thresholds 0.5/0.3 disclosed; interim, the decision does not adopt a design from them, L12 "no per-group rule is adopted from T-b alone").
- R-H8: PASS on cost, recomputed: per state 2 × 3.6e12 + 5 × (1.65e12 + 1.2e11) + 2.9e10 = 7.2e12 + 8.85e12 + 0.029e12 = 1.608e13; 4 states 6.43e13; replays 2 × 3.116e11 = 6.2e11 (Muon 600-step run 3.116e11, P6 rev 7.1 L36); total 6.49e13 ≈ 6.5e13; 6.5e13 × 5.6e-12 s/flop = 364 s; extra state +1.6e13. Predictions are numbers, labelled fact-based (L34–L36).
- R-H10: PASS (L41: one lane, owner's yes for a new allocation, runq with GATE; smoke of the exact command, L44). R-H13: PASS (REPRO OK, L44). R-H14: PASS (new item, L50). R-S3: PASS.
- Code paths cited check out: `run_muon` at bench/bso.py L521; `cg` at bench/stepgap.py L94; a1s3_split.py md5 dd0ce4ed….

## Required fixes (one revision, text only)
1. N1: make outcome (a) and L31 consistent: decide on the s = 1 shares alone, or gate the ray fraction on a converged, non-cap-set reading (else (c)).
2. N2: define the outcome when a share's interval straddles 0.5 or 0.3.

R-H0p: PASS
R-H00: FAIL
SIGN gate=Tb role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=fbb1131ab1f110f97ac02cb526b528a6 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=Tb role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H00

## Consolidation (active admin am, 2026-11-30), md5 fbb1131ab1f110f97ac02cb526b528a6
Notes on this md5 at HEAD fe695f5: theory none; closed none; knowledge present in the working copy but not committed; active this note.
CONSOLIDATED: PENDING (theory and closed notes on fbb1131a… missing; knowledge note uncommitted)

---
# Text check: Tb rev 2.1, md5 bd6935287df87ace04aeed5c4978969c (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 683a814 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.1.md
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.1.md | a share whose 90% bootstrap interval (F's per-sequence bootstrap) contains 0.5 (for (a)) or 0.3 (for (b)) is not placed on either side; the outcome on that loss is (c).
Frame diff 1919c28..683a814 read: CHARTER (node 62316800 approval; "signed work moves at once"; OH1v4_MSE node), SWARM_SETUP §0c (standing jobs, debt_check). None bears on this check.
Method: md5 confirmed (bd693528…, uncommitted; rev 2 fbb1131a…); `diff rev2 rev2.1`; SWARM_SETUP §2a text-only check.

## Checks (rev 2.1 line numbers)
- R-H0p on the whole revision: PASS. Outcome (b) is "answered provisionally (1 seed ... not a closure, R-H9)" (L10, L51); non-finite values are E10 class (i) "left R or unclassified" unless shown inside R, "inside {ρ̂₃₂ > 1} is not shown inside R" (L33); s = 1 shares outside the estimate are "a fact about Muon's step, not about the theory" (L34); no bar, no end-loss theory.
- Fix 1 (closed, R-H9 "closed"): FIXED, L10 and L51.
- Fix 2 (closed, E10 L104 classification): FIXED, L33.
- Fix 3 (theory N1, (a) reads as (c) where r_a unconverged): FIXED in substance, L12 and L32 ((a)'s fraction read only where r_a is converged; "rays do not decide" corrected at L32).
- Fix 4 (active, (a) wording vs old L31): FIXED, L32 now says (a) also uses the fraction of r_a. The added gate "d_a's line optimum is not cap-set" (L12, L32) narrows (a); consistent with rev 2's bind flags; accepted as text.
- Fix 5 (active, interval straddling 0.5/0.3): FIXED, L15 (Thresholds) and L16 (Precision).
- Change 6 (theory N2, label): text only, L34. Nothing else changed: cost, states, method, stop condition identical to rev 2 apart from the lines above and the CHANGES list (L67–74).
- **New text slip, L12 (FIX):** the inserted clause ends "...; otherwise the fraction condition is undecided and the outcome is (c): the non-matrix group carries Muon's decrease with a good direction. Open a design task whose first step measures OH1 v4's step ...". The colon now attaches (a)'s reading and its action ("Open a design task") to (c), which L14 defines as "recorded as a fact; no task". The decision mapping reads two ways (R-H00).

## Required fix (text only)
1. L12: put (a)'s reading and action right after its condition, and the fallback last, e.g. "(a) aux share ≥ 0.5 at both states and d_a's fraction of r_a (scale removed) ≥ 0.5: the non-matrix group carries Muon's decrease with a good direction. Open a design task ... (1 seed; F17). The fraction is read only where r_a is converged (...) and d_a's line optimum is not cap-set; where it cannot be read, the fraction condition is undecided and the outcome is (c)."

R-H0p: PASS
R-H00: FAIL
SIGN gate=Tb role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=bd6935287df87ace04aeed5c4978969c runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=Tb role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=bd6935287df87ace04aeed5c4978969c items=R-H00

## Consolidation (active admin am, 2026-11-30), md5 bd6935287df87ace04aeed5c4978969c
Rev 2 verdicts (fbb1131a…): knowledge PASS; closed ROW FAIL (2 text, Tb_closed.md L103); theory ROW FAIL (1 text, Tb_theory.md L153); active BLOCK (2 text). Rev 2.1 fixes all five (checks above), but by role each fix goes back to the admin that raised it (charter §9): Tb_closed.md and Tb_theory.md hold no confirmation on bd693528… at HEAD 683a814. Active: one new text fix (L12) open.
CONSOLIDATED: PENDING (closed and theory confirmations of their fixes on bd693528… missing; active text fix L12 open)

---
# Text check: Tb rev 2.2, md5 8d32940bed856ac2b553a5ff10d6c772 (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 9744a2a FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | where it cannot be read, the fraction condition is undecided and the outcome on that loss is (c).

Frame diff 1919c28..9744a2a read: CHARTER (node approvals; signed work moves at once; OH1v4_MSE node) and SWARM_SETUP §0c (standing jobs by forks; debt_check; ASSIGNMENTS.json). None changes this check.
md5s confirmed: rev 2.2 8d32940b… (uncommitted), rev 2.1 bd693528… (committed). `diff` rev 2.1 → 2.2: 14 lines in 4 hunks (L1–2 header/RULES_AT; L4 status; L12 outcome (a); L33 cite; L75–78 CHANGES 7–8). Nothing else changed: method, thresholds (L15–16), precision, cost, stop condition identical.

- **R-H0p (whole revision): PASS.** Unchanged from the confirmed rev 2.1 apart from the two fixes; neither touches a theory object. One-seed outcome recorded as "a fact with caveats, not a closure" (L10); non-finite classified "left R or unclassified" per E10 item 5 (L33); no bar, no end-loss theory.
- **L12 order fix: FIXED.** L12 now: "(a) aux share ≥ 0.5 at both states **and** d_a's fraction of r_a (scale removed) ≥ 0.5: the non-matrix group carries Muon's decrease with a good direction. Open a design task …"; the fallback is last: "where it cannot be read, the fraction condition is undecided and the outcome on that loss is (c)." "Open a design task" is now (a)'s action only; L14 "(c) otherwise: recorded as a fact; no task" unchanged and consistent.
- **ESTIMATORS cite L101 → L102: FIXED, correct.** theory/ESTIMATORS.md L102 at HEAD is E10 item 5's [exact] bullet ("For d∈R the outputs on the whole segment are the convergent series … a non-finite loss after a finite real step can come only from the arithmetic"), the statement L33 relies on; L101 is the item heading.
- **CHANGES 7–8:** accurate, cite their sources (Tb_active.md last section; Tb_closed.md non-blocking).
- Rest of the row: unchanged text, verdicts of the bd693528 check carry: R-H5, R-H6, R-H8 (≈6.5e13 flops, ~364 s), R-H10, R-H13, R-H14, R-S3 PASS.

R-H0p: PASS
R-H00: PASS
SIGN gate=Tb role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=8d32940bed856ac2b553a5ff10d6c772 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=Tb role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation (active admin am, 2026-11-30), md5 8d32940bed856ac2b553a5ff10d6c772
Latest verdicts: closed PASS (R-H0c NOT_DONE_BEFORE, ROW PASS) on bd693528… (Tb_closed.md, fd07b01); theory PASS (R-H0a NOT_ANSWERED, ROW PASS) on bd693528… (Tb_theory.md, 9ebe68c); knowledge PASS (R-H0b PARTLY_MEASURED, ROW PASS) on fbb1131a… (Tb_knowledge.md, aa6a2bb); active PASS here on 8d32940b…. No conflicts. On substance all four pass: the rev 2.1 → 2.2 change is text only (active's own finding and closed's non-blocking cite), confirmed against the diff above (SWARM_SETUP §2a).
But the gate counts a role only when that role's last SIGN carries the current contract md5 (bench/gate_check.py L727–729: "SIGN for %s has contract_md5 %s, contract is %s now (re-audit needed)"). So the closed, theory and knowledge notes each need a one-line text confirmation on 8d32940b… (knowledge also has not yet signed bd693528…). No new finding for any of them; the diff is 14 lines.
CONSOLIDATED: PENDING (closed, theory, knowledge confirmations on 8d32940b needed by the gate)

## Consolidation (active admin am, 2026-11-30), md5 8d32940bed856ac2b553a5ff10d6c772
Verified at HEAD 73dd9b7 (all four notes committed, clean): each role's last SIGN lines carry contract_md5=8d32940b….
- theory_admin:tm (Tb_theory.md, last commit fabdf72): R-H0a NOT_ANSWERED, ROW PASS (L178–181).
- closed_admin:cm (Tb_closed.md, 73dd9b7): R-H0c NOT_DONE_BEFORE, ROW PASS (L160–163).
- knowledge_admin:km (Tb_knowledge.md, 4e90ab6): R-H0b PARTLY_MEASURED, ROW PASS (L88–91).
- active_admin:am (this note, d139462): R-H00 PASS, ROW PASS (text check of rev 2.2 above).
Conflicts: none. The PENDING line above (gate needed the three confirmations on 8d32940b) is superseded by this consolidation.
Preconditions before GPU time: (1) P6's MF3 exists with a settled rate pair (Tb starts only after it); (2) the group-mask code, its code audit (code master) and the theory master's R-H1b trace; (3) RUN lines copied from the code audit into this note with R-H00 re-signed with their runs md5. Node: CHARTER 2026-11-30, every new allocation needs the owner's explicit yes.
RULES_AT: 1919c28 HEAD: 73dd9b7 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | where it cannot be read, the fraction condition is undecided and the outcome on that loss is (c).
R-H00: PASS
SIGN gate=Tb role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=8d32940bed856ac2b553a5ff10d6c772 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=Tb role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=Tb role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H00

---
# Active row re-sign with RUN lines: Tb rev 2.2, md5 8d32940bed856ac2b553a5ff10d6c772 (active_admin:am2, separate calibrated instance, fork; did not write Tb), 2026-11-30
RULES_AT: 1a605cf HEAD: 6e70ddf FRAME_DIFF: read
Frame diff 1a605cf..6e70ddf read: CHARTER appendix (R is not the focus; structural vs wording vs code; node for P6+P7; approval before the node; smokes on the login node, nodes never idle; GPU time only for approved work that fills it; coordinator creates masters; do not optimize for one problem; owner answers on the design scout) and SWARM_SETUP (who starts masters; misses routed; node requests include the gate's pauses; summaries read in full; failure cases join calibration; structural vs wording; approval before the node; smokes on the login node; GPU time only for work that fills it; a watcher on every node session). The node-planning rules bear on R-H10 below; nothing else changes this row.

RULINGS (BEST_STEP verbatim, touched by the contract):
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one-step split only; R8's end-loss part stays open (contract L3, L13).
- L21 (§1): "No damping value, radius or fraction as an input." Obeyed: Muon's own step at s = 1; the 0.999·ρ̂₃₂ factor is only the labelled numerical guard on the estimate (CHARTER L391/L395), capped values carry E8's label (L30).
- L9 (§0): "The only cap is the edge of R." Obeyed: the line optima are bounded by the root-test estimate of the edge, labelled [truncation: finite K = 32, root-test estimate of R]; R is not the focus (CHARTER L401).

CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
AUTHOR: active_admin:am-proposer (fork) — the proposer fork of the retired active_admin:am (contract header L1 names it "active_admin:am (fork, proposer)"); recorded under the proposer-fork id convention ruled by the coordinator (term 2), since the gate refuses an author id listed in AUDITORS.json; no signature below is by the author.
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | Starts only after MF3 exists with a settled rate pair

Audit (am2, whole contract re-read; RUN lines from Tb_code.md L101–L106, cam's CODE PASS at bench tree f15cb84c, runs=84c7aa7d…):
- R-H0p (whole contract): PASS. Muon is a reference point measured to understand it (L7), no bar, no ranking; the restricted rays are labelled stand-ins for the order-1 part, never d* (L7, L31); one-step readings only, end loss left open (L3, L191); non-finite values classified per E10 item 5 (L33); the 0.999 guard is a labelled numerical guard; 1 seed, preliminary, a fact with caveats, not a closure (L10, L55).
- R-H00: PASS. MF3 is committed (890dc90; knowledge/muon/FACTS.md): CE (lr_M 0.04, aux 0.16), MSE (0.04, 0.08); the six RUN lines carry exactly those pairs and the seed-5 step-B run jsons with md5s (CE 526f3cef…, MSE 5b33a7a6…). The precondition L4 is met. The outcome map (a)/(b)/(c) (L11–L16) still decides "whether a design task gives the non-matrix tensors their own rule": nothing since signing (MF2, MF3, R9–R11 answers) answers that per-group question; R11's answer names Tb as the task covering it (2026-11-30_1612 answer). Effort small (~17–21 GPU-min) against a design-scope decision: in proportion.
- R-H8: PASS. Contract cost ≈ 6.5e13 flops (L41–L42); code note: 1.32e13 per state + 3.1e11 per replay, inside it; wall: smoke ≈ 3 min each, full call ≈ 5–6 min each, k300 ≈ 2 min each if due (Tb_code.md L93): ≈ 17 GPU-min, ≈ 21 with both extra states. Proposer predictions are numbers (L37–L38); theory's prediction is in its note.
- R-H10: PASS with conditions (queue plan, for the coordinator): (1) **tb_smoke_ce / tb_smoke_mse run first and alone; the tb_* main lines only after both smokes are scored and have RUNS rows** (coordinator's condition, carried); tb_smoke_ce first of all (its replay check decides whether any other Tb line runs: exit 3 "REPLAY DOES NOT REPRODUCE" stops the plan and goes to the active master as a contract-text question on L27's tolerance — Tb_code.md L88). (2) The smokes must replay MF3's GPU run to 1e-6, so they cannot be CPU login smokes (code note L91); under CHARTER's "smokes on the login node" they run on login05's GPU through runq with GATE before any node request, not on a held node; if login05's GPU does not reproduce the node replay, that exit 3 is itself the answer and no node is requested for Tb. (3) tb_ce_k300 / tb_mse_k300 only when that loss's combine prints the extra state due (L18; Tb_code.md L90); otherwise never queued. (4) A node for the main lines needs the owner's explicit yes and account (L43), packed into a lane plan with other signed work (CHARTER: GPU time only for work that fills it). runq + GATE for every line.
- R-H13: PASS — run_tb.sh calls repro_ok.sh as its verifier (Tb_code.md L28); REPRO OK in the session before the first line.
- R-H14: PASS — no move; Tb stays active. R-S3: PASS — six lines, two conditional, one question per loss. R-H5, R-H6: PASS, unchanged from the signed text (constants disclosed: bootstrap seed 31091, probe seed 31061, NBOOT 2000 — Tb_code.md L25, L85).

Gate notes (for the coordinator):
- **Bench tree.** gate_check's bench_state (L158–L170) compares the code note's BENCH_TREE with the bench tree at HEAD; HEAD's bench is now a8d7697095071958036aa54d894c582c66a1a51c (MSEgap install, 7195553), not f15cb84c, so the gate refuses every Tb label until cam re-signs Tb_code.md at the new tree. runs= is the md5 of the sorted RUN lines (runs_md5, L458–L459) and does not depend on the tree: it stays 84c7aa7d94f48ca4d8fa45262253671e if cam's six RUN lines are unchanged.
- **Decision quote.** The gate needs the DECISION text above in every note (gate_check L771–L772). It is present in Tb_code.md and here; Tb_theory.md has only its first part, Tb_closed.md and Tb_knowledge.md not at all, and no 40-character stretch of the contract's decision text appears in all five notes. Each of tm3 (theory), cm (closed) and km2 (knowledge) must append one line quoting the DECISION line above verbatim (a text line, no new audit).

RUN: tb_smoke_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_smoke_mse | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce YOUT=$SCRATCH/hn_logs/bso_Tb/ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_mse | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_mse YOUT=$SCRATCH/hn_logs/bso_Tb/mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_ce_k300 | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/ce YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/ce_k300 YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_mse_k300 | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_mse YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/mse YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/mse_k300 YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh

QUEUE: tb_smoke_ce / tb_smoke_mse run first and alone; the tb_* main lines only after both smokes are scored and have RUNS rows. tb_*_k300 only when that loss's combine prints the extra state due.
R-H00: PASS
SIGN gate=Tb role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=8d32940bed856ac2b553a5ff10d6c772 runs=84c7aa7d94f48ca4d8fa45262253671e items=R-H00,R-H0p,R-H8
ROW: PASS
SIGN gate=Tb role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation (am2): last SIGNs on 8d32940b, committed, by signers active at their commit time: theory_admin:tm R-H0a NOT_ANSWERED, ROW PASS (fabdf72, before tm's retirement 15:10); closed_admin:cm R-H0c NOT_DONE_BEFORE, ROW PASS (73dd9b7); knowledge_admin:km R-H0b PARTLY_MEASURED, ROW PASS (4e90ab6, 13:46, before km's retirement 14:00); code_auditor:cam CODE PASS at f15cb84c, runs=84c7aa7d (a re-sign at the new bench tree is pending). No conflict between the notes.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=Tb role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H00

## WHY-OPEN routing from P6 (active admin am4, fork of the active expert, 2026-11-30; no change to the contract, signatures or RUN lines)
RULES_AT: 7d8eaea HEAD: 06c8c5f FRAME_DIFF: read (CHARTER appendix: master restart ~400k, one node runs code / GPU node rule, admin quality, one theory admin, self-dependent estimates, BESTGAIN authorship, expert + master; SWARM_SETUP restart lines; none changes the active row for Tb)
CARRY-TO-RUN-NOTE: (P6 WHY-OPEN, tm5, P6_theory.md L619–L623, commit 06c8c5f) the RUN note and the tb_ce / tb_mse outputs (and tb_ce_k300 / tb_mse_k300 if due) must report s_line(d_a) at MF3's pair (lr_M 0.04; aux CE 0.16, MSE 0.08), seed 5, at k = 150 and 500 (and 300 if run), with its bind / cap-set flags. Reading rule (tm5): s_line(d_a) in [0.5, 2] at both states → the tuned aux rate is the per-step line-optimal scale for the non-matrix group (answers WHY-OPEN P6_aux_ce / P6_aux_mse); otherwise the why is carried by Tb's own (a)/(b)/(c) reading. A cap-set s_line(d_a) is labelled per E8 and is not read as the group's line-optimal scale. No new run, no contract change. Code check: installed bench/tb_split.py (md5 d7d41ec6…, a97b558) already logs it per state — L512 "LINE d_a … s_line …" and RES["dirs"]["d_a"]["s_line"] (L504) in the results JSON — so no code item; the knowledge/theory scoring forks read it from there.

## Exit-code carry for the run_tb.sh wrap_common rewrite (active admin am4, gated code worker for Tb, fork of the active expert, 2026-11-30; no change to the contract, signatures, RUN lines or commands)
CARRY-TO-RUN-NOTE: (code_r01, answer to cam's delta FAIL, Tb_code.md item 4 and (b)) the stop marker for a replay miss in L207 ("exit 3 'REPLAY DOES NOT REPRODUCE' stops the plan") reads, with the rewritten wrapper: the wrapper exits 8 and prints "INVESTIGATE: tb_split.py replay exit 3 (REPLAY DOES NOT REPRODUCE MF3 ...): stop the plan" (gate STOPMARK INVESTIGATE); no TB OK. Reason (cam): exit 3 is a refusal before any write (the same RUN line may be retried on the same YOUT), and 6 is wrap_common's GPU-busy retry code; a replay miss writes YOUT and must stop the plan, so it takes the INVESTIGATE code 8. tb_split.py's own replay exit stays 3; other script failures exit 9 (was 6). The contract-text routing of L207 (to the active master as a question on L27's tolerance) is unchanged.
