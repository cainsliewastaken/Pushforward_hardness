# DERIV — active admin note (am3, signing fork; not the author), 2026-11-30
RULES_AT: 1708912 HEAD: 05e58be FRAME_DIFF: read (CHARTER appendix since 1708912: "One login node for the whole swarm", "Login-GPU runs as a class", "D6 rev 4" incl. no-drop, two-blocks step-back only for loops, "Reading the theory, and workers as forks", "Structural changes after a pass", "The theory is the novel part: derive, don't recombine"; SWARM_SETUP §0c pipeline/structural lines)

RULINGS (BEST_STEP, verbatim; obey/not):
- L24 "a theoretical object that can't ever be computed. its just the guide for design decisions" — obeyed: L2 "every piece of the batch best step d_B ... has to be estimated in training (L24: it is never computed)".
- L191 (§8) "Anything about more than one step or about the final loss." — obeyed: L55 "Not claimed: optimality over a run (§8 L191) [open], tested only by measurement".
- L22 "the kernel is the one at the end of the step" — labelled: L44 "kernel at θ (not end-of-step, L22)" as a truncation.
- L23 "No distributional form (no Gaussian) ... No per-mode trust levels" — obeyed: L51 "No distributional model"; L58 OWNER QUESTION only if S4 selects Thm 7 / weighting beyond 5W.
- L21 "The infinite series is the result; no partial sum is a result." — NOT obeyed in S4's objective: see S-A1 below (the order-1 Φ₁ truncation is what S4 maximises).

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md
DECISION: which update the next design contract implements
AUTHOR: active_admin:am3-proposer (fork)

QUOTE: L6 "which update the next design contract implements. Each piece gets an estimator, a precision and a refresh: memory (gain target and estimator, the transported prior), operator (estimator of G⁺, DESIGN O1/O2), scale (O4, or O5 at order k), and the R estimate"
QUOTE: L39 "S2 the one-step excess of a step built from estimates (b) (tm4's text). Take d̂ = −η̂·Ĝ⁺(m + ĝν) on Φ₁ at θ"
QUOTE: L44 "Marks: [exact for Φ₁ with predictable η̂ and gain; truncation: order 1, R dropped, kernel at θ (not end-of-step, L22), CE G loss to order 2]; ... Order k with R is [open] beyond O5's line result."
QUOTE: L52 "S4 the per-flop optimum (c). Maximise (Φ₁ decrease of d_(1) minus the S2 excess)/(S1 cost) over the stated set."
QUOTE: L36 "Scale: O4 (one jvp), O5 at order k. R: root test at K, r_lin."

R-H0p: FAIL — one premise defect, the rest obeys the frame.
- Readings checked and allowed: d_B never computed (L2); every R piece an estimate ("R dropped" labelled L44; root test at K, L36); kernel-at-θ labelled (L44); no Gaussian / trust / damping assumed (L51, L58 OWNER QUESTION conditional); no bar ("side by side", L54); no recombined design (L6 "recombined Muon/SOAP/Adam steps are references or tests only"); §8 kept out (L55).
- **S-A1 STRUCTURAL (R-H0p "truncation as the target", charter §2 "Truncations are not the target", §5.1; BEST_STEP L21; owner appendix "why would you only use the first order?").** The decision includes the scale choice "O4, or O5 at order k" (L6) and S1 costs "O5 at order k" (L36), but S4 maximises "(Φ₁ decrease of d_(1) minus the S2 excess)/(S1 cost)" (L52), with S2 defined "on Φ₁ at θ" (L39). On Φ₁, O4's η* is the exact minimiser along u (DESIGN O4), so an order-k scale can only tie or lose there, and S4 picks O4 for every k by construction: the order-1 truncation decides a question about the higher orders. The same holds for "the R estimate" piece, since S2 drops R ("R dropped", L44), so S4 cannot value any R estimator. Minimal fix (either): (a) give S2's scale term on the real loss along u by O5's order-k line model (exact on [0, ρ(u)) along u, DESIGN O5; the line result L44 already cites), so S4 compares k with its O5 cost, and value the R estimate through the cap's binding share there (D3 readout); or (b) remove "O5 at order k" and "the R estimate" from S4's choice set, saying they are decided outside S4 (by O5's line result and D3's measured headroom), with the order-1 restriction stated as a [truncation: order 1] of the S4 objective, never as the target.

R-H00: FAIL — the decision (L6) names choices (O5 order k; R estimate) that S4's stated objective (L52) cannot rank (S-A1); precision factor 1.5 (L7) and effort large (L8) are otherwise in proportion, and each stage has a stop (L32–L57).

R-H0a–c (as proposer-check) and Needed? block: PASS — block present (L11–L25); R-H0a PARTLY_ANSWERED correct ("The theory has no flop count", L17); R-H0b FL1 labelled "a convention not a measurement" (L19), F20/F5/F21 labelled preliminary; R-H0c NOT_DONE_BEFORE (DSCOUT ranked by facts, OH6 different object, L24).
R-H5: PASS — Lookups present (L75–L79); no duplicate in active/: D3, D4, D6, MSEgap, BENCH2 are named as inputs (L60–L69), DSCOUT is the facts-ranked predecessor whose ranking DERIV replaces with a derivation (owner item 2).
R-H6: PASS on citations (Thms 9–13, DESIGN M/O, ESTIMATORS, MEMORY_GAIN; new mathematics to theory/inbox, L76); the theory backing of S4's objective is the S-A1 defect, scored there.
R-H8: PASS on cost (agent effort only; no GPU in DERIV, L73); S1 includes memory per parameter and an LLM extrapolation [truncation: dense layers; shapes as parameters] (L33–L37). Named measurements: D3, D4, D6 already signed and small; MSEgap signed; M-op deferred until after S2 (L70) — the cheapest ordering. Prediction: none needed beyond stage stops (a derivation; tm4 writes predictions for S5).
R-H10: PASS (no GPU in DERIV; measurements under their own gates, login-GPU lane). R-H13: N/A (no run). R-H14: PASS (new item). R-S3: PASS (5 submissions; tm4's forks per stage).

Measurements table against the signed contracts (step 4):
- D3 (f6142a70, now held for rev 3.2 on tm4's C1): scale-headroom share along SOAP's direction — matches D3's decision "whether the next design derives its scale by O4". WORDING W1: note D3 is held for rev 3.2.
- D4 rev 2: "does Theorem 5W's loss target buy more one-step decrease than the pooled target" (D4 L2) — matches.
- D6 rev 4.3: g_a, g_b "Thm 5's per-tensor pooled gain g* = tr P/tr S for its own prior" and T* [first order] (D6 L21, L23) — P enters through g; matches as "P (w_a vs w_b) and T* on CE". OK.
- D1 rev 2: readout (2) defines c²_op(X) per optimizer (D1 L23) and Q_op (L34); the operator FLOP COST on block μ is not in the signed D1 nor in D1_active.md's CARRY-TO-RUN-NOTE (11 items). WORDING W2 (for am3): add "print each c²_op and its operator flop cost on block μ (FL1 count), labelled 'different trajectories'" to D1's RUN-note carry list; until then L70's "Its RUN note prints ... its operator flop cost" is a claim D1 does not yet deliver. A printout changes no rule (WORDING, not STRUCTURAL).
- MSEgap rev 5.2: an ablation of why ppool ends worse on MSE (MSEgap L2); WORDING W3: quote MSEgap's own decision text instead of "whether the pooled object fails under heterogeneous χ".
- BENCH2: tuned references and shapes — matches rev 2 decision (c).
WORDING W4 (R-S3): M-op should reuse D1's six Muon states and F20's SOAP tensors so the two reference points sit at M-op's common states.

R-H00: FAIL
SIGN gate=DERIV role=active rule=R-H00 verdict=FAIL by=active_admin:am3 contract_md5=1e2ac07d273536cec236ba0910bc1835 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=DERIV role=active rule=ROW verdict=BLOCK by=active_admin:am3 contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0p,R-H00
Required fixes: (1) S-A1 STRUCTURAL as above (option (a) or (b)); WORDING W1–W4 (non-blocking).
CONSOLIDATED: PENDING (theory tm4, closed cm, knowledge km2)

## Delta round on rev 1.2 (am3 signing fork, not the author), 2026-11-30
RULES_AT: 1708912 HEAD: 531f93c FRAME_DIFF: read (no frame change since the rev 1.1 entry)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1722_active-admin_DERIV-perflop-update-rev1.2.md
DECISION: which update the next design contract implements
QUOTE: L41 "scale on the real loss: at the capped scale η_c = min(η̂, ρ̂(u)), ρ̂ a rough R estimate (CHARTER L401, factor 2). Where order k is a choice, value it on O5's order-k line model along u (exact on [0, ρ(u)), DESIGN O5). Where η* ≥ ρ̂, Φ₁'s value at η* is not a decrease and is not used (E10)."
QUOTE: L54 "Maximise (D_c − S2 excess)/(S1 cost) over the stated set, with D_c the capped decrease of S2's scale item. The objective is labelled [truncation: order 1 outside O5's line scale; kernel at θ], never the target."
QUOTE: L11 "S4's predicted decrease per flop must resolve differences of about 15% between candidates. Candidates closer than that are ties for the next contract, decided by memory per parameter. ... If S5 measures S2's error above 15%, S4 ranks only to S5's measured error and states the ties."

R-H0p (whole of rev 1.2): PASS. d_B never computed (L2); d_GN and d_(k) named stand-ins (L3); kernel at θ labelled (L42); CE per-tensor only, L189 respected (L42); MSE [open] until MSEgap (L58, R-H7); cross term "measured or bounded, never dropped" (L40); §8 kept out (L57); no Gaussian/trust/damping assumed (L51), OWNER QUESTION only if selected (L60); no bar ("no bar", L57); recombined optimizers references only (L10); rough R as owner L401 allows.
S-A1 (my rev 1.1 STRUCTURAL): RESOLVED by option (a). The scale item is valued on the real loss at η_c with order k on O5's line model (L41); Φ₁ at η* ≥ ρ̂ is not used; S4's objective carries "[truncation: order 1 outside O5's line scale; kernel at θ], never the target" (L54). The order-k choice is no longer decided by Φ₁ by construction; the R estimate is fixed at the owner's rough level (factor 2, L401), not a free S4 choice, and its effect is checked at cap-set states in S5 (L59).
R-H00: PASS. Decision unchanged and real (L6–L10). Precision 15% (L11) matches what ranking D3/D4/D6-type choices needs: their estimated costs differ by ≤ 1.16× (DSCOUT rev 2 L19–23, contract estimates), so a decrease-per-flop resolution coarser than ~15% could not order them; ties are resolved by a stated rule (memory per parameter), and the fallback to S5's measured error is stated. Stop (L14) serves the decision. Effort large, agent-only.
R-H0a–c and Needed?: PASS (L16–L32; R-H0a givens extended to TOOLS T1, 5W §3(b); R-H0c now names A1 stage 3/P2/F20, OH4, D2 as cm asked).
R-H5: PASS (Lookups L83–L87; no duplicate; DSCOUT's ranking kept as a reference, superseded for design, L10).
R-H6: PASS. R-H8: PASS (agent effort; S1 derived per component with file:line, F18/F20 totals not reused, L35–L37). R-H10: PASS (no GPU). R-H13: N/A. R-H14: PASS. R-S3: PASS.
Measurements table: my W1–W4 applied (D3 rev 3.3 noted, MSEgap's own question, D1 printout routed to its carry list, M-op reuses D1's states and F20's tensors).
WORDING (non-blocking, for the RUN-line note or next structural revision):
- W5: the per-stage "Stop when merged" lines were dropped in rev 1.2; restore one stop per stage (S0–S4) so each theory/inbox submission has a done condition.
- W6: tm4's own S5 prediction is "S2 within 1.5× of measured at ≥ 2 of 3 CE states (55%)" (L66), so S4's likely resolution is S5's error, not 15%, and D3/D4/D6-type choices will likely tie. Say so next to L11's fallback (it changes no rule).
- W7: steps at η_c = ρ̂ with a factor-2 ρ̂ are "cap-set (rough ρ̂)", may have left R, and are classified, never "inside R" (CHARTER L390, L397), in S2's scale item and S5.
- W8: S3's plug-in "N̂_eff CE late median 203" (L48) is from tm4's OH1v4MSE note, not a fact in knowledge/; cite its log path or label it an observation (knowledge's area, see CARRIED).
R-H00: PASS
SIGN gate=DERIV role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=851286e319c7d36082c23398ee4d2410 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=DERIV role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=851286e319c7d36082c23398ee4d2410 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CARRIED: 851286e319c7d36082c23398ee4d2410 roles=closed | closed cm (passed 1e2ac07d): rev 1.2's structural changes (S2 info in metric W, operator at the true gradient, cross term; scale at η_c with O5 order k; S4 CE-only with MSE held for MSEgap; precision 15%) are theory, active and knowledge matters; none touches repeat, closure, on-hold or history, and the R-H0c/tried-before edits (A1 stage 3, OH4, D2) apply cm's own wording items. knowledge km2 does NOT carry: CHANGES 4 is the fix of km2's own precision finding (charter §9: a fix goes back to the admin that raised it), and S3 now relies on a measured plug-in (N̂_eff 203, T*, L48) whose traceability is knowledge's (R-H0b+, R-H12).
CONSOLIDATED: PENDING (theory tm4 delta on 851286e3; knowledge km2 delta on CHANGES 4 and the S3 plug-ins)

## Consolidation, rev 1.9 (active_admin:am3, consolidator fork; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: ac1b636 FRAME_DIFF: read (CHARTER appendix "Rankings of published optimizers are not results", "Workers are forks of the active master", SWARM_SETUP §0c structural-after-pass; DERIV obeys them: DSCOUT ranking kept as reference only, recombined steps are references or tests only, L6–L11)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1815_active-admin_DERIV-perflop-update-rev1.9.md
DECISION: which update the next design contract implements
Active row re-judged on rev 1.9 (structural changes since 851286e3 touch the active area: the S4 decision rule (D̄ → U_ij settled both ways), B = 8 crossed batches, the named S5-common readout, lag inputs held [open]).
- R-H0p: PASS. Checked L6–L16, L79–L83, L92–L105: no §8 claim as theory (S5-common checks one-step decreases only); no bar (L11 "DSCOUT's fact-based ranking is kept as a reference and superseded by S4"); OWNER QUESTION kept for weighting beyond 5W, Thm 7 shrinkage or a partial sum (L105); p7r5_item2's unaudited diagnosis not adopted (L125).
- R-H00: PASS. Decision L6 "which update the next design contract implements"; precision L12 "about 15% between candidates", with the tie outcome defined and its consequence stated ("Candidates closer than that are ties ... decided by memory per parameter"; L14 "That outcome is defined, and it changes no rule"); effort L15 "large", agent-only; stop L16 "S4's CE update is stated with its marks, and every input is labelled measured, derived or open". Cross-contract pairs [open] until S5-common exists (L103), so no decision is read from a missing measurement.
- R-H8: PASS. Cost L129 "Agent effort ... No GPU. The measurements run under their own contracts"; S5-common's GPU cost belongs to its own contract (L92 "contract to follow"); the per-candidate readout cost is stated as 8× the one-batch readout (L79).
- R-H10: PASS (no GPU in DERIV). R-S3: PASS (one readout serves every U and S5 difference, L92).
R-H00: PASS
SIGN gate=DERIV role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=DERIV role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
WORDING (non-blocking, active): W9 the measurements table cites superseded revisions: D3 is signed rev 3.6 (93809a46), D4 rev 2.2 (2c432af8, whose rule is now E12's z' ≥ 2 SE with c* on set D, not the quoted rev-2 L7 text), D6 rev 4.6 (0f3c2395), D1 rev 2.6 (62a588cb); the quantities each settles are unchanged. W10 cite the cost split's source as knowledge/RUNS.md L460–461 (km3, commit d6f9a7b).
CARRIED: 9dafd87207ce1a86bcbda3b4e6bc5352 roles=closed,knowledge | closed cm (passed 1e2ac07d; carried to 851286e3): revs 1.3–1.9 change the objective, the pair test, the batch design, the named S5-common readout and the cost split; none moves, holds, closes or repeats an item. P7 stays on hold and P7i2's diagnosis is not adopted (L125); lag inputs are held [open] within DERIV, not moved. knowledge km2 (passed edf98b65): the only knowledge-area addition is the OH1 cost split by loss (L43–44, L140), copied verbatim from km3's committed relabel (knowledge/RUNS.md L460–461: CE 119.5/115.0 F, MSE 969.9/965.4 F; commit d6f9a7b), i.e. the knowledge admin's own item applied; the N̂_eff and T* plug-ins are unchanged since edf98b65; S5-common's seeds are a new measurement's design, not facts; no fact is relabelled or newly relied on.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=DERIV role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 items=R-H00
CARRY-TO-RUN-NOTE (applied at the next structural revision or the stage submissions; DERIV has no RUN lines):
1. tm5 W22: S3's χ̂ bias/lag item cites the open miss oh1v4_T6_bias (why-task 2026-11-30_1751, contract T6BIAS rev 1 398b61a); blocks nothing before S5-common.
2. tm5 W23: S5-common's own contract states how its arms relate to signed D4/D6 at B = 8 (D4's Σ̂ falls from 62 to 6 dof; D6's m̂_{t−1} needs a stated source at replayed SOAP states).
3. tm5 W24: cite merged theory/PERFLOP.md (cb291018) for the stage mapping, not tm4's inbox files.
4. active W9 (superseded revision citations in the measurements table) and W10 (cost-split source RUNS L460–461).
5. Trim the old CHANGES history (rev 1.3–1.8 blocks, file now 169 lines) into a short history pointer.
6. S5-common: its contract is drafted next (states, B = 8 seeds 41000–41007, F seed 31021, disjoint estimation sets, candidates per L92–L102), and goes through all four admins.
7. P7i2 dependency: lagged-operator inputs and refresh L stay [open] until P7i2 passes and is scored.

## Rev 1.10 binding (am4-proposer fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 1de765e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md md5 d1840006c5ceba3490911c1bac0ff990
AUTHOR: active_admin:am4-proposer (fork)
DECISION: which update the next design contract implements
Proposer checks: R-H0p — the scale's numerator source is stated; the self-numerator is a cost shortcut with its measured bias and a label, not a decision input; no ball/damping/fraction, no Gaussian, no partial sum as a result; lag valued by E11 with sizes [open]; no ranking of published optimizers. Needed? block unchanged (R-H0a PARTLY_ANSWERED, R-H0b PARTLY_MEASURED, R-H0c NOT_DONE_BEFORE). CHANGES: all WORDING (S-I9 reclassified per tm5's restored rev 1.9 theory PASS and the owner's flag ruling): no STRUCTURAL change, so a CARRY line, not a round.

## am4 wording check of rev 1.10 (active_admin:am4 fork, 2026-11-30; not the proposer)
RULES_AT: 7d8eaea HEAD: f83dfda FRAME_DIFF: read
Diff 9dafd872 -> d1840006 (and theory extracts) classified line by line, all WORDING: header/RULES_AT; stage-mapping citation (L37); cost-split source (L45); S2 numerator data source (L50; per tm5's restored PASS and the owner's self-dependent-estimate rule, no DERIV decision reads a design's eta-hat alone: S4 via measured crossed decreases, S5-common on disjoint set D); S3 self-numerator as a labelled cost shortcut with its measured bias (L68); lag valued by E11 (L69; E11 already relied on in rev 1.9 R-H0a, size and solver cost still [open] until P7i2 is scored, no lagged input used, applying tm5's own P7i2_theory.md L23 ruling); S5-common contract named and its candidates re-cited to signed S5COMMON rev 1.3 (arms audited by all four there); measurements table and open list re-cited to current revisions; facts lookup; CHANGES history trimmed (rev 1.9's binding cost split is in the body L42-45; pointer to 9dafd872 kept). No question, method, decision rule, prediction, stop condition, cost class or theory relied on changes.
R-H0p on the whole of rev 1.10: PASS (no theory object as a design choice; cap-set steps labelled, never inside R, L56; no Gaussian L72; partial sum and per-mode weights only as OWNER QUESTION L106; nothing about more than one step claimed L89; self-numerator a labelled cost choice per the owner's rule).
Wording for the next revision (non-blocking): W-J1 S2 L50 says the shared numerator/denominator ratio bias is "first order (S3)" while S3 L67 keeps "eta* ratio bias [open]"; say "first order, size [open]" in both. W-J2 CHANGES numbering (1, 0, 2, 3, 4).
CARRIED: d1840006c5ceba3490911c1bac0ff990 roles=theory,closed,knowledge | wording only: numerator data source stated and self-numerator labelled a cost shortcut (tm5 S-I9 reclassified WORDING), lag valued by E11 per tm5's ruling, citations re-pointed to current revisions; no decision, rule, prediction or cost class changes
QUOTE: bs_optimizer/active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md | which update the next design contract implements
R-H00: PASS
SIGN gate=DERIV role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=d1840006c5ceba3490911c1bac0ff990 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=DERIV role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=d1840006c5ceba3490911c1bac0ff990 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=DERIV role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=d1840006c5ceba3490911c1bac0ff990 items=R-H00

RE-SIGN (gate v6 rev7 carried= form; active_admin:am4, 2026-11-30, prepared at repo HEAD 1dc72c0): same verdicts and items as the last am4 SIGNs on this note's current contract, re-written by rev7 node/sign.py with carried= matching the note's last CARRIED line; no audit content changed.
SIGN gate=DERIV role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=d1840006c5ceba3490911c1bac0ff990 carried=theory,closed,knowledge items=R-H00,R-H0p
SIGN gate=DERIV role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=d1840006c5ceba3490911c1bac0ff990 carried=theory,closed,knowledge items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=DERIV role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=d1840006c5ceba3490911c1bac0ff990 carried=theory,closed,knowledge items=R-H00
