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
