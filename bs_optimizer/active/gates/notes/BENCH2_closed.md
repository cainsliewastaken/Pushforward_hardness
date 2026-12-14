# BENCH2 rev 1 — CLOSED ADMIN (closed_admin:cm fork), structural review, 2026-11-30 16:11
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1606_active-admin_BENCH2-multi-problem.md, md5 0bc361dd2ce50c93132e963e1d4d1933 (checked, 49 lines). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD ce42e02).
RULES_AT: 1919c28 HEAD: a41107a FRAME_DIFF: read
Frame diff read in full: CHARTER appendix 2026-11-30 (node approvals; R is not the focus; Structural vs wording vs code; Do not optimize for one problem, L408; approval before the node; lane plans) and SWARM_SETUP §0c and the structural/wording rule. Findings below are marked STRUCTURAL (blocks) or WORDING (never blocks). node/note_lint.py is not present at HEAD, so no lint was run.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
- Obeyed. L9: no cap or fraction is an input; P-cls is entire, so R = ℝ^P (Theorem 1.3, contract L20), and P-lm/P-dyn use the root-test estimate, labelled (L21–22). L24: the published optimizers are compared as practical optimizers; no partial sum is presented as a result. L191: the contract says no statement covers any end loss (L30), and its predictions are "from facts, not theory" (L35).

## R-H0p (premise, whole contract): PASS
1. Decision (a)–(c) (L5): which problems candidates are judged on, whether the current findings are labelled yardstick-only, and the tuned reference rates per problem. These are reference points, not bars ("Tuned published optimizers ... never a pass/fail threshold", charter §1). Allowed, and required by the owner's rule L408 ("Designs are judged across the problems in $SCRATCH/training_data ... with tuned references (SOAP, Adam, Muon) per problem").
2. Theory tools per problem (L19–22): R for an entire network is ℝ^P (Theorem 1.3); for analytic ones, the root-test estimate labelled an estimate. Consistent with BEST_STEP §3 and the owner's "R is not the focus" (CHARTER L401). See W1 and W2 for two citation scopes.
3. Charter §2 "older work is redone, not reused": nothing from other folders is used. R-H0b L31 says so explicitly, and the data are read-only from training_data (allowed, L408).
4. Scale scope (charter §1 "assume the network is massive"; no field-specific designs): the problems are the owner's own list (L408). No design is tied to a field; the dynamics emulator is a problem, not a design. Allowed.

## R-H0c: NOT_DONE_BEFORE
- closed/: no entry ran another problem. The one mention is closed/PLAN_v2_rejected.md L38 ("a larger model (Swin or CIFAR-100 ResNet-18)") in C8, the owner-rejected plan. Its scope is "only that plan as the project's method" (closed/README C8). BENCH2 answers the newer owner rule L408, not that plan's "scale after a per-flop win" stage, and the contract says so (L32). Not a repeat.
- ON_HOLD closed-admin notes, CAL6 G5 (ON_HOLD L152): "G5, one bench size. Every result is on the one small transformer. Charter §1 ... and §8 condition 2 ask for more than one state or size; no OH 'what would settle it' asks for a second width." BENCH2 supplies more than one problem (a different axis from width). It does not cite G5, and it does not say whether its per-problem facts count toward the OH entries' settle conditions (W3).
- knowledge/ (FACTS, RUNS.md, SUMMARY) and active/ (A6; any BENCH or size task) at HEAD: no CIFAR-100, FineWeb-Edu or KS_var row or fact (grep). STATUS.json and the git log show no earlier bench-change proposal. R-H0b's "searched" line (L31) is accurate.

## Row
- R-H9: PASS. "yardstick facts relabelled 'single-problem' (L408)" (L49) is a label, not a closure. Nothing is closed or shelved; deliverable 3 re-ranks, it does not drop candidates.
- R-H14: PASS. New item, no move ("Movement history: new item; stuck loop: no", L48).
- R-H5: PASS with WORDING. The Lookups (L45–49) are present and accurate on the record checked. They lack G5 (W3), and the scout reference at L5 is rev 1.2 while rev 1.3 (2026-11-30_1609, md5 437e061a…) is current (W4).
- R-H1: PASS. The metric replaces end/floor where no floor is known ("report held-out CE itself; ratios only between arms", L13; relative increment error, L15). These are named as what they are and never called the floor.
- R-H3: PASS. K = 1000 is "a parameter, fixed before the sweeps" (L17); the root test is labelled an estimate (L21–22).
- R-H4: FAIL (STRUCTURAL S1). SOAP and Adam are published, unmodified, swept 5 rates × 3 seeds with an edge extension (L26). Muon is "(94073fa1…) with lr_M and the aux-Adam rate tuned jointly as MF3" (L26). But charter §4 defines the reference as "Muon on the 2-D weight matrices and its published auxiliary Adam on the rest", and none of the three new models is stated in those terms:
  - P-cls and P-dyn are conv nets with 4-D kernels. Published muon.py L37–38 handles "conv filters" by `update.view(len(update), -1)`, and its usage note L57 says "Hidden convolutional weights can be trained using Muon by viewing them as 2D".
  - P-lm has a tied 50257×128 embedding/head. The published usage (muon.py L152) takes `p.ndim >= 2 and "embed" not in n` within blocks only.
  So which tensors are in Muon's group for each problem is not determined. That group split defines the reference arm being tuned, and its effect is the open question of task Tb.
- R-H11: PASS with WORDING. Labels carry "problem name, 3 seeds or preliminary, K" (L49), and facts are "labelled preliminary until 3 seeds" (L26). Deliverable 3's one-step re-ranking (L27) does not state its states or seeds (W5).

## Findings
STRUCTURAL
S1 (R-H4; contract L26, L13–15): state, per problem, the Muon / auxiliary-Adam parameter split of the reference, following charter §4 and the published code's usage (muon.py L37–38, L57, L152). Cover: hidden conv kernels (viewed 2-D) vs the first conv / input layer; the linear head 128→100; the tied embedding/head of P-lm; biases and gains. Fix it before the sweeps as the reference split (not a tuned choice), and record it with MF3-style facts. Minimal fix: one line per problem in the table or under deliverable 2.
WORDING (non-blocking; apply at the next structural revision or the RUN-line note)
W1 (L21): "R from the LN sources as on the yardstick (`theory/H1_removable_sources.md`)". H1's removability (G′ failing at tanh/softmax) is shown for the yardstick model. On P-lm it is a carried assumption; say the root-test estimate is what is used.
W2 (L22): "Theorem 2's form per conv unit" holds for the first conv layer only. Deeper layers fall under Theorem 3.
W3 (Lookups L45–48): cite CAL6 G5 (ON_HOLD L152). Say that per-problem facts add a problem axis, not a second width, and whether OH settlements will draw on them (charter §8 condition 2).
W4 (L5): the scout reference is rev 1.2; the current one is rev 1.3 (2026-11-30_1609, 437e061a…).
W5 (L27): state the number of states and seeds for deliverable 3's one-step re-ranking, labelled preliminary if under 3 seeds or a single state.

VERDICT: BLOCK (S1 only)
QUOTE: bs_optimizer/closed/SUMMARY.md | nothing about any optimizer direction is closed [C6].
R-H0c: NOT_DONE_BEFORE
SIGN gate=BENCH2 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0c
ROW: FAIL
SIGN gate=BENCH2 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
Required fixes: 1. S1 (above).

# BENCH2 rev 2 — CLOSED ADMIN (closed_admin:cm fork), delta on structural S1, 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md, md5 638d357183eff166b16a645e0973718a (checked); diff against rev 1 (0bc361dd…) read in full. Brief: COORD term 2 (socket 1946880, ROSTER.json at HEAD 3707f25).
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff: CHARTER appendix L401–L409 and SWARM_SETUP structural/wording rule (unchanged since rev 1's note). node/note_lint.py still absent at HEAD; no lint run.

## S1 (STRUCTURAL, R-H4): FIXED
- Quote (rev 2 "Reference settings per problem"): "**Muon / aux-Adam split** follows the published usage (muon.py L49–58, L152–158): hidden weight matrices to Muon; input layer, output head, embeddings, biases and gains to the auxiliary Adam."
- Checked against the pinned muon.py (md5 94073fa1508c12445c0ffe369281d84b, read-only):
  - L37 `if update.ndim == 4: # for the case of conv filters` with `update.view(len(update), -1)`, and docstring L56–58 "Hidden convolutional weights can be trained using Muon by viewing them as 2D and then collapsing their last 3 dimensions". P-cls conv2 and conv3 (4-D, hidden) go to Muon and are flattened by L37; conv1 (the input layer) and the head go to aux. This matches the docstring's "Muon should only be used for hidden weight layers".
  - L152–153 `hidden_matrix_params = [... p.ndim >= 2 and "embed" not in n]` and `embed_params = [... "embed" in n]`. P-lm puts the block 2-D matrices in Muon, and the tied embedding/head (one parameter, "embed" group) plus the position embedding in aux. Matches.
  - P-dyn: a 3-D (out, in, k) tensor is not flattened by L37; zeropower_via_newtonschulz5's batched `X @ X.mT` would orthogonalise per output channel. The contract stores each kernel as a 2-D (out, in·k) parameter viewed to 3-D in the forward, so Muon sees the docstring's collapsed 2-D view with muon.py unmodified. The same parametrisation is used for every optimizer, and its effect on SOAP's preconditioning (out × in·k) is disclosed. It is labelled "Muon reference, README conv view". Not a modification of the published reference: a model parametrisation, disclosed, held equal across arms.
- The split is fixed as "the reference split, not a tuned choice", and it goes on every result's labels (Lookups). The reference arm is now determined.

## Changed items (rev 1 → rev 2)
1. Lane plan with code rules (pass/stop markers; scoring pauses out of node time; ≤15% buffer). STRUCTURAL per CHANGES 1; compute and node rules are the active admin's (R-H10). On the closed row:
   - R-H9: PASS. Stop markers (INVESTIGATE, FAIL, non-finite) halt; they close nothing.
   - R-H4: PASS with WORDING N2. `B2 EDGE-LIMIT` after at most two edge extensions leaves the best rate at an edge. That rate is not "swept until the best rate is inside the range", so the result must be labelled not tuned.
2. Reproduction check per problem, deliverable 1(ii) (`check_repro_b2.sh`, value pinned after its first run). STRUCTURAL per CHANGES 2. R-H13 is the active admin's; closed row: not a repeat (new problems), nothing closed. PASS.
3. Muon via P6 rev 7.1's signed step rules (sweepM.sh A→B→C). R-H0c: reuses signed rules on new problems; no measured cell is repeated (no RUNS row on these problems, as before). PASS.
4. Deliverable 3: 2 states (15% and 50% of K), seed 5, labelled preliminary. R-H11 PASS (rev 1 W5 fixed).
5. Decision (b) removed as settled by CHARTER L408. Checked: L408 "every fact and finding is single-problem and is labelled so". PASS.
6. P-dyn 5 conv layers, 16 289 weights, 3.3e7 flops; F1c paired SEs; data-file md5s in provenance; deferral reasons. WORDING, as classified. No closed-row effect.

Rev 1 WORDING items: W1 fixed (H1 "carried as the method only ... a hypothesis"); W2 fixed (Theorem 3; "Theorem 2's closed form holds only for one hidden layer"); W3 addressed (CAL6 G5 cited, ON_HOLD L152; see ruling N3); W4 fixed (scout rev 1.3, 437e061a…); W5 fixed (item 4 above).

## R-H0p (changed lines): PASS
- The split is the published reference's usage, not a design option or a bar.
- The P-dyn parametrisation is disclosed and held equal across optimizers.
- The lane-plan rules decide nothing about the theory.
- "Per-mode CE statements are not proved (§8 L189); deliverable 3 respects that" agrees with BEST_STEP L189.
- No §8 claim; no reference treated as a threshold.

## Row (changed parts)
- R-H0c: NOT_DONE_BEFORE (unchanged).
- R-H9 PASS. R-H14 PASS (new item). R-H5 PASS (Lookups now cite CAL6 G5, P6 rev 7.1's rules, scout rev 1.3). R-H1 PASS. R-H3 PASS. R-H4 PASS (S1 fixed; N2 wording). R-H11 PASS.

## WORDING (non-blocking; apply at the next structural revision or in the RUN-line note)
N1: "README L56–58" — the pinned muon dir has no README (COMMIT, LICENSE, muon.py). The quoted sentence is muon.py's docstring, L56–58. Correct the cite and the label "README conv view" → "muon.py docstring conv view".
N2: State that a `B2 EDGE-LIMIT` outcome is labelled "edge-limited, not tuned (R-H4)" and is not filed as a tuned reference until an extension is signed.
N3 (closed admin's ruling on W3): per-problem facts add a problem axis. By themselves they meet no OH entry's settle condition (each OH settlement asks for that direction's own arms at 3 seeds, several states or sizes, both losses). An OH contract may draw on them only by citing them and saying why they bear on its condition.

VERDICT: PASS
QUOTE: bs_optimizer/closed/SUMMARY.md | nothing about any optimizer direction is closed [C6].
R-H0c: NOT_DONE_BEFORE
SIGN gate=BENCH2 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=638d357183eff166b16a645e0973718a items=R-H0c
ROW: PASS
SIGN gate=BENCH2 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=638d357183eff166b16a645e0973718a items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# format: DECISION from BENCH2_active.md (no verdict change), 2026-11-30 16:19
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use

# BENCH2 rev 3 (stage 1) — closed expert audit (dispatcher fork, job 20261214-022703_BENCH2_audit_c8cd), HEAD f0458da, 2026-12-14
CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH2.md, md5 56cc834dcc6d7c9dcd64d3b776a5f259 (checked, 72 lines).

RULINGS: (best_step/BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
- Obeyed: no cap, fraction or R enters (root test dropped, contract L32); published optimizers are reference points only (L26); no statement on end loss is claimed (L14), predictions are labelled fact-based guesses (L51).

## First item (R-H0c), NOT_DONE_BEFORE
- closed/INDEX.md read whole: no closed or on-hold entry runs CIFAR-100, FineWeb-Edu or KS_var. C8's plan (closed/PLAN_v2_rejected.md) mentions a CIFAR-100 ResNet-18 as a later scale stage; its scope is that plan only (same finding as rev 1).
- No run since rev 2: no B2 line in $SCRATCH/hn_logs/node/done.txt, no bso_B2_* folder. The CPU smokes in held/BENCH2 are checks, not measurements.
- ON_HOLD G5 (one bench width, L202) is not met and not claimed: active's answer (active/inbox/2026-12-14_0230_closed_G5-bench-size-request.md) says BENCH2 adds a problem axis, not a width.

## R-H0p: PASS
Decision (i) is where to run; (ii) is reference settings. The "What the runs decide" rules read wall times and pin equality only; no theory object, bar or §8 claim.

## Row
- R-H9 PASS. Nothing is closed. Rev 2's deliverables 2 and 3 are carried as open (L61-62), the root-test check is moved to the contract that reads R (L32). See W1.
- R-H14 PASS. One STATUS move (null to active); this is a new revision (changed: run plan, rule, ruling); no return to a directory.
- R-H5 PASS. Lookups present; earlier audits cited; what differs from rev 2 is listed (L69-72).
- R-H1 PASS with W2.
- R-H3 PASS. K = 1000 is stated as a fixed parameter; no truncation is used as a target.
- R-H4 PASS. soap.py md5 d90c23e2 and muon.py md5 94073fa1 checked on disk; code_v3 MD5SUMS 0c10d27c and the four file md5s match L30. Pins and timing use one untuned rate each and claim no baseline; tuning is stage 2.
- R-H11 PASS. One seed, used only for reproduction and timing; no explanation rests on it.

## Non-blocking
- W1 (L11, L61): stage 2 and stage 3 exist only in contract prose. node/swarm/tasks.py L196-197 sets a task DONE when every planned run is FOLLOWED, the plan here is b2_pin, b2_repro, b2_timing, and the record's open_questions is empty, so no code row asks for the stage 2 revision. BENCH2 has already sat two weeks for a missing record. An unfollowed gap is improperly closed (CHARTER L117): the stage 2 revision must be queued when b2_timing has its fact (coordinator or active: a follow-up with trigger "label b2_timing exists"). The contract itself says the task is not finished without it, so no text change is required.
- W2 (L46): "25·(X_soap + X_adam + X_muon), an upper count of 75 lines" is not an upper count. sweepB2_pool.py allows 2 edge extensions per side for SOAP and Adam (L47) and 3 per side for Muon's A and B steps (L51) plus a second round, so a sweep can exceed 75 lines and 25 per optimizer. Call it a planning estimate; the stage 2 revision states the sweep's time with its own margin before it starts.

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | The sweeps are not run specs of this revision; they are added by a later revision of this task.
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use

# BENCH2 rev 4 (stage 1) — closed expert audit (dispatcher fork, job 20261214-023537_BENCH2_audit_8810), HEAD 8bf9eee, 2026-12-14
CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH2.md, md5 05fd625bb73fb223cd50e83c70c62c14 (checked). Diff against rev 3 (56cc834d, commit 9507226 to 5884bd1) read: title; the b2_timing command gains two nvidia-smi queries (L39); the Records line (L42); "Changes from rev 3". No code file, rule, threshold or prediction changed.

RULINGS: (best_step/BEST_STEP.md; L9, L24, L191 as quoted verbatim in the rev 3 note above)
- Obeyed: the changed lines concern only what the timing run logs; no cap, R, best step, bar or end-loss claim.

## First item (R-H0c), NOT_DONE_BEFORE
- closed/INDEX.md read whole at HEAD: no closed or on-hold entry runs CIFAR-100, FineWeb-Edu or KS_var, and none records a GPU timing of these lines. CAL6 G5 (a second width) is not claimed.
- No B2 run since rev 3: no b2_ line in $SCRATCH/hn_logs/node/done.txt, no bso_B2* folder.

## R-H0p (whole contract): PASS
Decision (i) is where the sweeps run, (ii) the reference settings; the published optimizers are reference points, not bars (L26). The rules under "What the runs decide" read wall times and pin equality only.

## Row
- R-H9 PASS. Nothing is closed; stages 2 and 3 are carried as open (L61-62).
- R-H14 PASS. A new contract version answering a block (knowledge.1); no move back to an earlier directory.
- R-H5 PASS. Lookups unchanged and accurate on the record; the difference from rev 3 is stated (L75).
- R-H1 PASS. The queries list every GPU and every compute process with its GPU uuid, and sweepB2.sh L88 writes the used GPU's uuid to provenance_timing.txt, so the Records line's statement can be derived from the logs. It is a reading before the run, and is stated as such.
- R-H3 PASS. R-H4 PASS (no tuned baseline is claimed at this stage). R-H11 PASS (one seed, used only for reproduction and timing).

## Non-blocking (carried from rev 3, unchanged text)
- W1: stages 2 and 3 exist only in contract prose (L11, L61). The stage 2 revision needs a follow-up triggered by "label b2_timing exists", or the task can read DONE with that gap open (CHARTER L117).
- W2: L46 "an upper count of 75 lines" is not an upper count (sweepB2_pool.py allows more edge rounds); read it as a planning estimate and state the sweep's time with its own margin in the stage 2 revision.

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | The sweeps are not run specs of this revision; they are added by a later revision of this task.
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use
