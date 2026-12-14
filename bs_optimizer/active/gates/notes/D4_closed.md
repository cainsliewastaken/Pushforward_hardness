# D4 (D4-5W-gain-on-SOAP rev 1) — closed admin master fork (closed_admin:cm), 2026-11-30 16:26, closed row, round 1
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md, md5 abf9c96228fba2e4319affd473ebde99 (checked, 42 lines). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 39c32e0).
RULES_AT: 1919c28 HEAD: 39c32e0 FRAME_DIFF: read
(Frame diff 1919c28..HEAD read: CHARTER appendix +12 (incl. L401 R is not the focus; L408 do not optimize for one problem; L409 owner answers on the design scout: Theorem 5W's per-direction weighting allowed as a labelled design choice; Structural vs wording vs code; node rules), SWARM_SETUP +29 (§0a–§0c, STRUCTURAL/WORDING marking). BEST_STEP, AUDIT_RUBRIC, WORKER_GUIDE unchanged.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source /pscratch/sd/c/cainslie/hn_logs/held/masters/closed/RULINGS.md)
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeys? L13/L23 (batch best step; no per-mode trust levels; no distributional form): obeyed as a design choice — the 5W weighting is labelled "a design choice, not the theory's step" (L2) under the owner's yes (CHARTER L409); no distributional model; oracle quantities from second moments only. L21/L22 (no partial sum as a result; kernel at the end of the step): obeyed — Φ₁ is labelled a truncation (order 1, R dropped, kernel at θ) and scored against the real loss (L11, L20). L189: obeyed (L11 cites it; the gain is a per-tensor scalar, not a CE per-mode χ_k). L191: obeyed (end loss marked not decided, L11; no training run proposed).

## R-H0p (premise; whole contract)
1. Why question (L2): does the order-1 target g*_{G̃} (MEMORY_GAIN §10.3(b)) at SOAP's G̃ differ from the pooled g*_I (Thm 5) by what it buys on unseen sequences? Allowed: a measurement of what the theory does not decide (the size of the difference at this state and its value on the real loss).
2. **FINDING S1 (STRUCTURAL, R-H0p/R-H1 — the theory relied on is misstated).** L2: "Thm 5W §10.4(a) says they differ exactly when Cov_S(w, χ) ≠ 0", said of g*_{G̃} vs g*_I. MEMORY_GAIN §10.4(a) is a statement about g*_W = tr(WP)/tr(WS) with W diagonal in an orthonormal basis; §10.3(b) says of g*_{G̃}: "This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃", and §10.5: "with G̃ ≠ G, 3(b)'s form is the target". At G̃ ≠ G (SOAP's preconditioner is not G) the iff does not hold as stated, and L20's printed readout "Cov_S(w, χ)'s sign from the traces" names an object §10 does not define for g*_{G̃}. The measurement itself is sound; the theory statement it rests on for its why-question and its explanatory readout is wrong. Fix (text, minimal): say §10.4(a) holds for g*_W with W diagonal (e.g. W = G⁺, the case G̃ = G); at SOAP's G̃ the target is §10.3(b), not of that form, so whether g*_{G̃} differs from g*_I is computed here, not decided by §10.4(a); keep Cov_S(w, χ) only as a labelled diagnostic for a named diagonal W (e.g. W = G̃⁺ or G⁺), not as the criterion.
3. Options/rule (L7): open stage 2 iff ≥ 2 of 3 states show a paired one-step gain ≥ 20% with SE ≤ ⅓ of the difference; otherwise "5W ≈ pooled on CE here", stage 2 "not opened now", MSE re-asked after MSEgap. Allowed: a priority decision with a stated precision, no closure language, no bar.
4. Oracle quantities (L18): P̂ = x̃x̃ᵀ one realised draw, x on F, G on 256 sequences — each labelled a stand-in, both arms share them. Allowed. L38's "an upper limit on what any estimator of either target can buy" is not shown (real-loss decrease with a truncated objective and a one-draw P̂): WORDING W2.
5. R (L21): rough r_lin, labelled, divergence classes cited (CHARTER L387/L390, L401). Allowed.
6. No reference as a bar; SOAP is the operator whose memory is studied. No §8 claim.
R-H0p: FAIL (S1, structural, text fix).

## R-H0c (has it been done before?)
- OH5 (on hold; ON_HOLD HEAD L113–124: "What would settle it: that account first (charter stage 3), then published SOAP at 3 seeds"; closed notes OH5 items 1–5, L195ff.). D4 measures pooled vs 5W targets one-step on published SOAP; it does not claim to settle OH5 (L13). Not a repeat. OH5's settlement step 1 (closed notes OH5 item 2: one-step decrease with the measured gain against SOAP's fixed 0.1 at the same states) is not done by D4 and D4 does not say so: WORDING W1 (state it; optionally add a g = 1 − β₁ = 0.1 arm, which shares every quantity already computed).
- OH1 v4 (CE pooled-gain tie: −0.0229/+0.0333/+0.0026, mean +0.0043, paired SE 0.016, sd 0.028; OH1v4_theory.md L233 SCORED): cited correctly at L12 (training-run result; D4 is one-step at fixed states). Not a repeat.
- OH1 v5 (STATUS: on_hold_inconclusive; next "settle: MSEgap result; theory ruling on whether Theorem 5W changes the gain target; then a redesigned item-0 statistic"): L6/L13 call D4 "its settle item". D4 supplies a one-step CE measurement that informs the theory admin's ruling; it is not itself the ruling (WORDING W3). DSCOUT W3 (cross-ref) is met.
- OH1-r3 pi1 / arm 9 gain=pool 1.3741: pi1 excluded by Thm 1/Cor 4 (L13); arm 9 was a training run on bso.py's path. Not a repeat.
- MSEgap (signed rev 5.2; arms A/B pending): D4 is CE; its MSE leg waits on MSEgap arm B's saved states (L37). No overlap.
- F5 (pooled gain along SOAP, CE 0.046–0.224, 1 seed, rate 0.02): cited with labels (L12). F20 0.954 cited as an upper limit, not a gain (L12). F20/F21 provenance value 2.5505597591400146 verified at knowledge/soap/FACTS.md L466.
- closed/: C6 — published SOAP (L17; bench/a1late_state.py L34–36 imports third_party/soap, unmodified); C8–C11 not touched (G̃ is SOAP's own preconditioner, so C11 D1's v-handling is part of the object studied, not a defect).
R-H0c: NOT_DONE_BEFORE.

## Row
- R-H9: PASS — "not opened now", "re-asked after MSEgap" (L7); no closure of OH5, OH1 v5 or the 5W line.
- R-H14: PASS — new item, child of DSCOUT (L42); OH5 and OH1v5 do not move.
- R-H5: PASS — Lookups present (L40–42) and accurate on the cited items; W1/W3 are wording.
- R-H1: FAIL — S1 (g*_{G̃} attributed §10.4(a)'s W-form criterion). Stand-ins otherwise named (L18).
- R-H3: PASS — order 1, R dropped, kernel at θ, scalar per tensor, transport dropped, O4 η* first order, all labelled (L11, L18, L19); Φ₁ validated against the real loss (L20).
- R-H4: PASS — published SOAP (soap.py d90c23e2…, unmodified) at tuned CE rate 0.025 (F1c); no per-flop claim.
- R-H11: PASS — "1 seed, 3 states, CE, single-problem, preliminary" (L38); the decision only defers.

## Findings
STRUCTURAL: S1 (above).
WORDING (never block): W1 OH5 settlement step 1 not addressed — say so, or add a g = 0.1 arm. W2 L38 "upper limit on what any estimator … can buy" → "oracle comparison (same oracle quantities in both arms)". W3 L6/L13 "D4 is its settle item" → "informs OH1 v5's settle item (the theory admin's ruling)".

## Required fix (structural)
1. L2 (and L20's readout): restate the theory relied on as in S1: §10.4(a) for diagonal W only; at SOAP's G̃ the target is §10.3(b), whose difference from g*_I is computed here, not decided by §10.4(a).

VERDICT: BLOCK
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md | Thm 5W §10.4(a) says they differ exactly when Cov_S(w, χ) ≠ 0
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md | OH5 (measured per-tensor gain replacing β₁; on hold for want of a theory-backed account): D4 tests a theory target, one-step, before any run.
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0c
ROW: FAIL
SIGN gate=D4 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# D4 rev 2 (2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md, md5 0057e81cf2247db5c0a9e52ea8215b8a, committed 56f1cbd) — closed admin master fork (closed_admin:cm), 2026-11-30 16:43, closed row, round 2 (brief from active_admin:am2, socket 13880 = ROSTER active role at HEAD 5063fd7)
RULES_AT: 1919c28 HEAD: 5063fd7 FRAME_DIFF: read
Frame changes read and applied: owner answer (1) on 5W weighting as a labelled design choice (CHARTER L409); "R is not the focus" (L401: a rough R estimate is enough where R is not the decision's object); structural vs wording (findings marked; wording never blocks); one pass per directory per task (my row had not passed D4, so this round is mine); the active admin runs the pipeline (L411).

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
  Obeyed: no ball/damping/fraction is an input; the edge is not a design option here. c* is O4's η* with R dropped (see W-a).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
  Obeyed: Φ₁ is used only as a labelled truncation (R-H0a line L11: "Φ₁ is a truncation"); no partial sum is called a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
  Obeyed as a labelled truncation: G at θ_k ("kernel at θ", L11); no claim about the theory's end-of-step kernel.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
  Obeyed: no distributional form (P̂ is one realised draw, Σ̂ a within-state spread, both labelled stand-ins); the 5W weighting is a design choice (CHARTER L409, owner "yes"), not a per-mode trust level of the theory.
- L189: - The per-mode form of the expected residual for cross-entropy.
  Obeyed: CE is covered only as the weight-basis pooled gain with order-2 GN (MEMORY_GAIN §10.4(c)); "χ not used" (CHANGES 6).
- L191: - Anything about more than one step or about the final loss.
  Obeyed: L11 "Not decided: the size of the difference on the real loss (Φ₁ is a truncation; end loss §8 L191)"; the rule reads one-step decreases only.

## R-H0p (premise; whole revision): PASS
1. Why question (L2): does the order-1 target g*_{G̃,c} = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) buy more one-step decrease than Thm 5's g*_I at SOAP's G̃ and a common scale? In BEST_STEP terms: two stand-in memory gains for the batch best step's information part, compared on the real loss at one step. MEMORY_GAIN §10.3(b) "minimised at g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S)" and §10.3(c) "With c, g* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S))" match the contract verbatim in form. Allowed.
2. L2 "§10.4(a)'s Cov_S criterion holds for a diagonal W only and is not used here" matches §10.4(a) ("In an orthonormal basis where W is diagonal ..."). L2 "the operator error couples to x̃" quotes §10.3(b). Allowed.
3. L2 "The 5W weighting is a design choice, not the theory's step (CHARTER L409)": the owner's answer (1) at CHARTER L409 is on record; §10.5's owner question is answered. Allowed.
4. Rule (L7): open stage 2 iff A3 − A2 ≥ 20% of A2 at ≥ 2 of 3 late states with SE ≤ ⅓ of the difference; otherwise "stage 2 not opened now; MSE re-asked after MSEgap". A design priority rule, not a theory claim, not a bar, not a closure. Allowed.
5. R-H0a (L11): "the 5W arm's Φ₁ excess is never above the pooled arm's at the same c" follows from completing the square in §10.3(b)–(c) at a common c; stated for Φ₁ (truncation), with the real-loss size "not decided". Allowed. (Whether it holds with plug-in P̂, Σ̂ rather than conditional moments is the theory admin's R-H0a/R-H2 item, noted, not mine.)
6. R line (L23): "each step's rough R estimate r_lin ... is printed; a step not shown inside by it is 'left R or unclassified'; a non-finite loss stops the run and is classified (L387, L390)". The non-finite reading defers to L390 ("never 'inside'" for estimate-only R); r_lin is not used to call any step inside R or to read any result. R is not the decision's object (L401). Allowed; see W-a for a label.
No option treats the cap as a design choice, reads a divergence unclassified, takes an estimator for χ_k, uses a reference as a bar, or presents a §8 item as theory.

## Round-1 findings against the diff (rev 1 abf9c962 → rev 2)
- S1 (STRUCTURAL; R-H0p, R-H1): FIXED. Rev 1 L2 "Thm 5W §10.4(a) says they differ exactly when Cov_S(w, χ) ≠ 0" is replaced by rev 2 L2 "§10.4(a)'s Cov_S criterion holds for a diagonal W only and is not used here", with the target named as §10.3(b)/(c)'s. The Cov_S readout (rev 1 L20 "Cov_S(w, χ)'s sign from the traces") is gone: `grep Cov_S` in rev 2 finds only L2 (the disclaimer) and CHANGES L50. Remaining readouts (L22: per tensor g*_I, g*_{G̃,c}, g*_{G̃,c*}, c, c*; real-loss decreases; Φ₁'s predicted excess; uᵀGu) are objects §10.3 defines or measured losses.
- W1 (OH5 settle step 1): FIXED. L13 "D4 adds arm A0 (SOAP's own gain 0.1) next to the pooled arm at the same states, which is OH5's settlement step 1 at one step, and does not settle OH5"; arm A0 at L21.
- W2 ("upper limit"): FIXED. L40 "expected but not proved to bound what an estimator of either target can buy on the real loss".
- W3 (settle item): FIXED. L6 "It informs OH1 v5's settle item (the theory admin's ruling on whether 5W changes the gain target); it is not that ruling."

## CHANGES classification check: PASS
Items 1–5 (scale c in every target; arms A0–A3 and a rule on A3 − A2; one set D with least-squares projection; S1 restatement; four states with three in the rule) change the estimator, arms, rule or states: correctly STRUCTURAL. Item 6's entries (labels, cites, rewording, cost correction, where it runs) are wording or bookkeeping; the A0 arm it mentions is already covered by STRUCTURAL item 2. No misclassification found.

## R-H0c (structural changes): NOT_DONE_BEFORE
- Arm A0 (g = 0.1 at c) is SOAP's own step per batch (m_b = m⁻ + 0.1·ν_b = SOAP's β₁ = 0.9 update), a paired control at the same 64 batches and set A, not a re-measurement of a fact: F20 split SOAP's one-step decrease at θ_150/θ_500 for its own readout; no fact gives SOAP's step distribution over 64 batches against oracle-gain arms at these states. Against OH5 (ON_HOLD L97–110, closed notes OH5 item 2 "compare the one-step decrease with χ and with 0.1 at the same states"): A1 − A0 is that comparison at one step on CE, with the oracle g*_I in place of the measured gain; the contract says it does not settle OH5. Against the measured const arms (OH1 v2/r3/v4 gain=const, training runs at 600 steps): those are end losses along their own trajectories, not one-step oracle comparisons; not a repeat.
- A1/A2/A3 at oracle quantities: no fact or run in RUNS.md measures g*_I or g*_{G̃,c} at oracle quantities; F5 (pooled weight-basis gain along SOAP, CE rate 0.02) and OH1 v4 CE ppool are estimator readings, which rev 2 prints beside g*_I (L22) as a check, not as a replacement.
- The four states (k = 150, 300, 500, 550): k = 150/500 are F20's pinned states (repro values cited, L17); k = 300/550 are new replays (identity only, stated). P7 uses late states for a different question (lagged kernel); D3 (sibling) uses late states for the scale; the contract keeps A2 − A1 as "D3's question, not settled here" (L21). No repeat.
- Closed entries: C6 (no re-implemented SOAP baseline): published soap.py d90c23e2…, unmodified (L17). C11 D1 (v re-sorted, not rotated, at refresh): G̃⁺ is SOAP's actual preconditioner as it runs, so D1 is part of the object, not a defect. C8–C10: not touched.
- R-H14: new item, child of DSCOUT; no move; stuck loop no (L44).

## Row
- R-H9: PASS. The negative branch is "stage 2 not opened now; MSE re-asked after MSEgap" (L7), labelled preliminary (L40); nothing is closed; OH5 is explicitly not settled (L13).
- R-H14: PASS (new item, no move).
- R-H5: PASS. Lookups (L42–44) present: theory, facts with labels, tried before (OH5, OH1-r3, OH1 v4, OH1 v5, MSEgap), movement. W-b below.
- R-H1: PASS. Stand-ins named: x on set D "[stand-in for the full-data gradient]" (L19), P̂ "one realised draw", Σ̂ "a stand-in on CE" (L20), the gain a per-tensor scalar (L11 truncation list), "χ not used" (CHANGES 6); 5W "not the theory's step" (L2).
- R-H3: PASS. Truncations stated with parameters: order 1, R dropped, kernel at θ, scalar per tensor (L11); loss to order 2 (L19); transport dropped (L20); first order in §10.3(c) (L21). W-a below.
- R-H4: PASS. Published SOAP, F1c's tuned CE rate 0.025 (L17); one-step only; no per-flop comparison or bar.
- R-H11: PASS. "1 seed, 4 states (3 in the rule), CE, single-problem, preliminary" (L40); F5 and F20 carry their labels (L12).

## Findings
- W-a (WORDING; R-H3): c* is O4's η* "[oracle; truncation: first order, §10.3(c)]" (L21) but not labelled "[truncation: R dropped]" as ESTIMATORS E10 item 3 asks for uncapped O4 readouts; and the printed r_lin (L23) overstates the order-32 reference (F21: CE median 1.158, max 2.036; "every out was > 2, i.e. the candidate overstated the reference"). Add the R-dropped label to c*, print whether c* exceeds r_lin per state, and say once that "inside r_lin" is "inside the r_lin estimate", not inside R.
- W-b (WORDING; R-H5): "Tried before" (L44) omits sibling D3 (shares the A2 − A1 scale readout and late states) and P7 (late states); cite them.
- W-c (WORDING): L30 cites "(L411)" for "after the owner's yes"; L411 is the pipeline rule. The owner's-yes rules for compute are the node rules (CHARTER L404 area) and the global compute rule; fix the cite.
No STRUCTURAL finding.

DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md | §10.4(a)'s Cov_S criterion holds for a diagonal W only and is not used here
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md | D4 adds arm A0 (SOAP's own gain 0.1) next to the pooled arm at the same states, which is OH5's settlement step 1 at one step, and does not settle OH5.
QUOTE: bs_optimizer/CHARTER.md | a design may use MEMORY_GAIN Theorem 5W's per-direction (curvature-weighted) weighting of the gain, labelled as a design choice and not as the theory's step
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | "Out" counts points outside [1/2, 2]; every out was > 2, i.e. the candidate overstated the reference.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0c
ROW: PASS
SIGN gate=D4 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
# format: DECISION from committed D4_active.md (contract md5 7f2425ab; no verdict change; closed carries 0057e81c -> 2.3 -> 50d35c88 -> 7f2425ab (D4_active L183, L209)), 2026-11-30
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a)

# D4 rev 2.7 (2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md) — closed expert fork (job 20261213-204308_D4_audit_ba60), closed row, 2026-12-13
RULES_AT: 3db1f43 (job HEAD). Audited text: md5 16eac95a336563bb5079b39b963d66e2 (the version at 796df37). The working file has since gained a "Run specs" section (0d7947c, md5 678a98da); that section is not part of this verdict.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md
No gate signature lines are written here: the verdict goes to code in the job's record block.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262; the lines quoted verbatim in the rev 2 section above)
L9 (only cap is the edge of R; no ball, damping, fraction): obeyed; no such input, and no step is called inside R.
L21 (no partial sum is a result): obeyed; the coupled Φ₁ form is a labelled order-1 truncation, checked on the real loss.
L22 (kernel at the end of the step): obeyed as a labelled truncation (kernel at θ).
L23 (no distributional form; no per-mode trust levels): obeyed; the jackknife is stated law-free; the 5W weighting is labelled a design choice (CHARTER L409).
L189 (per-mode CE form not proved): obeyed; one scalar gain per tensor, no per-mode χ.
L191 (nothing about several steps or the final loss): obeyed; one step only, no training run.

## R-H0p (whole contract): PASS
The rule reads one-step real-loss decreases of two stand-in gains at SOAP's operator. A non-positive-definite corrected M is a failed reading that counts for no side. The 20% threshold is a design priority, not a bar. Stage 2 stays held, and neither branch closes anything.

## R-H0c (has it been done before?): NOT_DONE_BEFORE
No run or fact compares the real-loss decrease of A3 and A2 at SOAP's operator and a common scale. d4_onestep_ce (rev 2.2) stopped before any arm (DF21), and no r26 run exists in done.txt. DF22 and DF23 are MSE gain values, not this contrast. DF46, DF51 and DF52 are training runs on other gain estimators.
S5COMMON's readout (planned asset in knowledge/ASSETS.md, contract rev 1.4) will report D4-A1 and D4-A3 per state and their contrast A3 − A1. It does not settle D4's question: A1 is stepped at c and A3 at c*, so that contrast mixes scale with weighting; there is no A2 arm, no noise correction, 8 batches against D4's 64, and the D4 arms are unranked there. Its readout has not completed (done.txt: exit=6).
OH5 is not settled and not claimed settled. Closed C6 is respected (published SOAP states from repro_r22).

## Row
R-H9 PASS: the negative branch is a labelled preliminary reading, "5W ≈ pooled at a common scale, CE, here"; no closure.
R-H14 PASS: a revision inside active/; each version since 2.5 answers a new theory finding.
R-H5 PASS with W-1: the change from the last version is stated and Lookups is present.
R-H1 PASS: A3's coupled target and the coupled D_X are the same object; the per-tensor sum is a labelled record (theory owns the trace).
R-H3 PASS: order 1, R dropped, kernel at θ, scalar per tensor, first order in SD, all labelled.
R-H4 PASS: published SOAP at its tuned CE rate; no per-flop or bar claim.
R-H11 PASS: 1 seed, 4 states, CE, preliminary.

## Wording (never blocks)
W-1 (R-H5, R-H0b products): Lookups does not name S5COMMON, which plans D4-A1 and D4-A3 readings on common CE states. Name it and say what differs (above).
W-2 (stale premise): the stage-2 hold reads "until BESTGAIN's T0/M1 report". BESTGAIN rev 1.5 has since run and been diagnosed (DF29 contradicts the earlier "target above the loss-optimal gain" cause at a shared prior). The scoring of D4 should state the hold's condition against that record.

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | Rev 2.4 reruns only the onestep stage, on rev 2.2's saved states (repro_r22), because the first run stopped before any arm.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md | D4 is reported only as Δ₁/ΔL_F per arm and the within-D4 contrast A3 − A1.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md | They differ from D4's own cells: c* and Σ̂ come from the 56 unscored batches here
VERDICT: PASS

# D4 rev 2.7 with Run specs (md5 678a98daf381c894bacf5b4fd480e9d6) — closed dispatcher fork (job 20261213-232335_D4_audit_b32f), closed row, 2026-12-14
RULES_AT: afd90ff (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md

## What changed since the audited text
`git diff 796df37 HEAD` on the contract: seven added lines, the "Run specs" section (0d7947c). The text at 796df37 is md5 16eac95a, the version of the closed row above (PASS). No other line differs.
The section names the same two runs as the RUN PLAN (d4_smoke_cpu_r26, then d4_onestep_ce_r26 on repro_r22's saved states) with their commands, lanes, times and pass marks, and the code round's two files. It adds no arm, state, reading rule, prediction or number that enters a decision.

RULINGS: as in the rev 2.7 section above (BEST_STEP §0–§1 lines L9, L21, L22, L23 and §8 lines L189, L191); the added section touches none of them.

## R-H0p (whole contract): PASS
The reading rule is unchanged: one-step real-loss decreases of two stand-in gains at SOAP's operator and a common scale; a non-positive-definite corrected M counts for no side; stage 2 stays held; neither branch closes anything; the 5W weighting is labelled a design choice.

## R-H0c (has it been done before?): NOT_DONE_BEFORE
Rechecked at job time. done.txt holds d4_repro_ce (exit 0) and d4_onestep_ce (rev 2.2, stopped before any arm, DF21); no r26 label and no onestep_r26 folder exists. knowledge/ASSETS.md lists onestep_r26 and the S5COMMON readout as planned products; the readout has not completed (done.txt exit=6; only a stopped1 folder). No closed/INDEX.md line names D4. The newest facts (DF54, OH1 grid; DF55, OH1-r3 timing check) are training or timing runs, not the A3 against A2 one-step contrast.

## Row
R-H9 PASS: no closure in either branch. R-H14 PASS: the addition is run specifications inside active/; no move. R-H5 PASS: not a repeat; repro_r22 is reused, not remade. R-H1 PASS, R-H3 PASS, R-H4 PASS, R-H11 PASS: unchanged text, as scored above.

## Wording (never blocks)
W-1 and W-2 of the rev 2.7 section above stand (Lookups does not name S5COMMON; the stage-2 hold condition is worded against a BESTGAIN report that has since been followed by DF29).

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | Run specs (in run order; each command runs in bs_optimizer/bench/ through node/swarm/run_task.py)
VERDICT: PASS

# D4 rev 2.8 (file name kept; md5 c1c77993d0fbb6e14c9ea96851dbfaef) — closed dispatcher fork (job 20261214-003003_D4_audit_adf0), closed row, 2026-12-14
RULES_AT: 7554a52 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md

## What changed since the text I passed (678a98da, 0d7947c)
`git diff 0d7947c af3db7d` on the contract: L1, L3, L7, L12, L20, L22, L30, L33, L39, L50 and the CHANGES (rev 2.8) section. One structural change (theory's S-D4): D_X's linear term is n + h (THEORY.md Theorem 4.13(1)), with h and the variants without h and with leave-one-out h printed. Gains, arms, thresholds, states and runs are unchanged. The old version is in git (0d7947c).

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim lines as quoted in the rev 2 section above)
L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level": obeyed; no such input, no step is called inside R.
L21 "no partial sum is a result": obeyed; Φ₁ is a labelled order-1 truncation, checked on the real loss.
L22 "the kernel is the one at the end of the step": kernel at θ, labelled truncation.
L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": obeyed; the delete-one jackknife is law-free; one gain per tensor, labelled a design choice.
L189 "The per-mode form of the expected residual for cross-entropy.": no per-mode claim.
L191 "Anything about more than one step or about the final loss.": one step at replayed states only.

## R-H0p (whole contract): PASS
The rule still reads one-step real-loss decreases of two stand-in gains at SOAP's operator and a common scale. D_X is now described as the g-dependent part of Φ₁ at the replayed state, and the text says A3's target is not its maximiser there (h ≠ 0), which matches Theorem 4.13(3). Stage 2 stays held; neither branch closes anything.

## R-H0c (has it been done before?): NOT_DONE_BEFORE
done.txt has no d4_smoke_cpu_r26 or d4_onestep_ce_r26 line; bso_D4/ holds only repro_r22 and onestep_r22 (stopped before any arm, DF21). No fact holds h or the A3 against A2 contrast; DF55 and DF56 are training runs. closed/INDEX.md and closed/SUMMARY.md have no D4 line. s5c_readout13_ce_s5 is still exit=6.

## Row
R-H9 PASS: no closure in either branch.
R-H14 PASS: rev 2.8 answers a new theory finding (S-D4); no move.
R-H5 PASS: the change from 678a98da is stated (CHANGES rev 2.8); Lookups is present and now names Lemma 4.11 and Theorem 4.13; repro_r22 reused.
R-H1 PASS: h_i and h[v] in L7/L20 match Theorem 4.13(1); Πm⁻ = x − Πx̃ follows from Lemma 4.11. Holding h at full data in D_X(−j) differs from theory's S-D4 text; it is disclosed (CHANGES item 2), the other version is printed, and it is left to theory's delta check.
R-H3 PASS: order 1, R dropped, kernel at θ, one gain per tensor, first order in SD, all labelled.
R-H4 PASS: published SOAP at its tuned CE rate; no per-flop or bar claim.
R-H11 PASS: 1 seed, CE, preliminary.

## Wording (never blocks)
W-1 and W-2 of the rev 2.7 section stand (Lookups does not name S5COMMON; the stage-2 hold condition is worded against a BESTGAIN report since followed by DF29).
W-3: L33 "never login05" is stale: CHARTER now excludes no login node by name.

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | gains, arms, thresholds and runs unchanged
QUOTE: bs_optimizer/theory/THEORY.md | At one realised state $M^{-1}n/c$ (with the realised $\tilde x\tilde x^\top$ for $\mathbf P$) is **not** the maximiser
VERDICT: PASS
