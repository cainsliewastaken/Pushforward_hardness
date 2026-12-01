# Gate note: BENCH2 rev 1 (the bench on more than one problem) — theory admin tm3, 2026-11-30, first full round
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1606_active-admin_BENCH2-multi-problem.md`, md5 0bc361dd2ce50c93132e963e1d4d1933 (49 lines). Author: active admin am2 (proposer fork). Not the author. Fork of the calibrated theory master tm3.

RULES_AT: 18340db HEAD: ba97c83 FRAME_DIFF: read (CHARTER appendix: R is not the focus; structural vs wording vs code; approval before the node; smokes on the login node; GPU time only for work that fills it; do not optimize for one problem (L408); 5W weighting allowed as labelled design choice; SWARM_SETUP mirrors. The STRUCTURAL/WORDING rule is in the frame and is applied: only STRUCTURAL findings block.)

RULINGS: (verbatim, $SCRATCH/hn_logs/held/masters/theory3/RULINGS.md)
>   9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
>  19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
>  21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
>  23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
> 189: - The per-mode form of the expected residual for cross-entropy.
> 191: - Anything about more than one step or about the final loss.
- L9 (only cap is the edge of R): obeyed. P-cls is entire (exact GELU, conv/linear, average pooling), R = ℝ^P by Theorem 1.3, so no cap (contract L20). P-lm and P-dyn use a root-test estimate, labelled (L21–22).
- L19/L21 (no radius, fraction or damping input; no partial sum as a result): obeyed. Deliverables 1–2 measure end metrics of published references, with no theory object as an input.
- L23 (no distributional form): obeyed. No model law is used.
- L189 (per-mode CE not proved): no per-mode CE claim is made. It binds deliverable 3 on P-cls and P-lm, which are both CE.
- L191 (nothing about more than one step or the final loss): obeyed. R-H0a at L30 says the theory decides no end loss; the proposer's predictions are labelled fact-based (L35).

OWNER QUESTION: none. The owner ordered the multi-problem bench (CHARTER L408). No design choice here uses something the §0–§1 rulings exclude.
QUOTE: best_step/BEST_STEP.md | *Entire networks.* $R=\mathbb R^P$.

## R-H0p (premise, whole contract)
- The options and readings in BEST_STEP terms:
  - (a) which problems the scout's candidates are judged on: a measurement choice, with no theory object;
  - (b) whether yardstick-only findings carry: a labelling question;
  - (c) tuned reference rates per problem: reference points, never a bar (L5, L33). Nothing reads a reference as a bar.
  - "re-ranked" (L3, L27) ranks the scout's candidates by one-step measurements, as the owner ordered for the scout. It is not a ranking of SOAP, Adam or Muon. PASS.
- Theory statements made (L19–22):
  - P-cls entire ⇒ R = ℝ^P: correct (BEST_STEP §2 L35, Theorem 1.3 L45). The CE softmax is in the loss, not the network, and R involves outputs only (L40).
  - P-lm analytic: correct (§2).
  - P-dyn: "tanh poles are the sources (Theorem 3; Theorem 2's form per conv unit)" (L22) misstates scope. Theorem 2 is one hidden layer of tanh. In a 4-layer net the source zeros are found layer by layer (Theorem 3), and Theorem 2's per-unit form there is the linearised rate, a truncation (DESIGN O5 L139: "for deeper nets the linearised source zero is a truncation"). WORDING: it changes nothing in the method, since R is a labelled root-test estimate and not the focus (CHARTER, R is not the focus).
  - P-lm: "R from the LN sources as on the yardstick (theory/H1_removable_sources.md)" (L21). H1 is proved for the bench transformer under (N_LN), with G′ at inner-LN zeros [open]. P-lm has 4 blocks and a tied embedding, so carrying H1 is a hypothesis to state. WORDING: the method uses the root-test estimate, labelled.
- R-H0p: PASS. No option treats a theory object as a design choice, no estimate stands for a quantity, no divergence is read, there is no bar, and nothing about the end loss is called theory. The two scope misstatements are WORDING.

## Which theory tools apply (brief item 2)
- **P-cls (CIFAR-100, conv, exact GELU, CE).**
  - [exact] R = ℝ^P (Theorem 1.3). The cap never binds, the root test has no finite limit (the harness check should show ρ̂_K rising with K), and DESIGN O5 has no cap.
  - O6 has no sources, so C = 0 and μc_k = 0: O6 reduces to the unconstrained (pseudo-inverse) diagonal step.
  - The CE G = ΨᵀH_ℓΨ/n is the order-2 loss truncation (DESIGN §3).
  - DESIGN M2's CE transport radius is set by the loss-softmax zeros alone (DESIGN L71, CE scope). An outputs-only root test does not see them.
  - MEMORY_GAIN Thms 5/5W (second moments) and E1/Theorem 11 apply, with images as sampling units.
  - Per-mode CE is not proved (L189).
  - ReLU was avoided: correct. With ReLU, R would be the activation cell (Theorem 1.2), and the root test on the cell polynomial is meaningless there (L80–81).
- **P-lm (FineWeb, tanh, softmax attention, parameter-free LN, CE).**
  - Analytic. R has a finite radius from LN sources (H1, a hypothesis at this depth) and a root-test estimate.
  - O1–O6 as on the yardstick CE. The units of Theorem 11 / E1 are the windows (sequences), not tokens.
  - The memory-gain statements apply.
  - Published SOAP is one-sided on the 50257×128 tied embedding (L21, stated).
- **P-dyn (KS_var, tanh conv, MSE).**
  - Analytic, with no LN, so the tanh poles are not removed (unlike H1). Theorem 3.2's bound applies; G′ is not checked.
  - Squared error, so DESIGN M2's radius bound is the network's own.
  - O1–O6, Theorems 11–12 (squared error: per-mode statements hold), Theorem 13 and MEMORY_GAIN all apply.
  - Theorem 11 units are (u_t, u_{t+1}) pairs drawn uniformly from the train set. Correlation between frames does not break Theorem 11, which holds for any finite set.

## Prediction (brief item 3: ordering of difficulty of the references, SOAP / Adam / Muon)
- **[theory decides nothing]** No end-loss or per-flop ordering of references on any problem (§8 L191). Everything below about end metrics is fact-based.
- **[exact]** P-cls: cap-set fraction 0 for any capped candidate. Root-test ρ̂_K grows with K, with no finite limit.
- **[truncation: order 1, R dropped; DESIGN O3]** An operator error costs in proportion to the eigenvalue of the direction it lies in. The operator's share of one-step headroom grows with the spread of G's spectrum over the directions carrying the residual. It is largest for squared-error regression of small increments (P-dyn) and smaller where the CE information limit binds (ACCOUNTS (1), a facts-based account).
- **[facts-based]** Spread between tuned references, in units of each problem's paired seed spread: P-dyn largest, then P-lm, then P-cls (45%). Alternatives: P-lm largest (30%); P-cls largest (25%).
  - Basis: yardstick MSE spread is large (MF2 settle: Muon − SOAP −8.33 end/floor, se 0.84, 3 seeds; equal steps), while CE is small (−0.146, se 0.0097).
  - On P-lm, 89% of the weights (the tied embedding) get Adam-type updates under published Muon (aux group, muon.py L55, L152–158) and one-sided SOAP. That narrows the reference spread on those weights.
  - P-cls batches carry more information per step (128 images) than yardstick CE (F20 memory share 0.95, 1 seed, preliminary).
- **[facts-based]** Per-step order on P-dyn: SOAP and Muon ahead of Adam (yardstick MSE: AF3/AF4, MF2). On CE problems the per-flop order is not predicted (yardstick CE: Adam ahead per flop, AF3; the theory decides nothing).
- Proposer's predictions (L36–38): rate ≥2× on ≥2 problems, 65% (agree in direction; rates scale with problem normalisation); seed spread larger on P-cls, 55%; scout top stays top on ≤2 of 3, 60% (the P-cls cap is inert and per-mode CE is not proved, so cap- and per-mode-based candidates lose their yardstick basis there).

## Row (each with evidence; STRUCTURAL blocks, WORDING never blocks)
- R-H0: PASS. Decision (L4–8), Needed? (L29–33) and Lookups (L45–49) are present.
- R-H0a: NOT_ANSWERED for the measured quantities (end metrics, tuned rates; §8 L191). The part the theory answers, which tools apply and R per problem, is done in the contract as a computation (L19–22). Correct apart from the two WORDING scope fixes above.
- R-H00: PASS. Decisions (a) and (c) are served by deliverables 2–3; the precision (one grid step, paired seed spread) fits; effort large, ordered by the owner.
  - WORDING: decision (b) (L5, "whether P7's L, the OH1 v4 CE tie and MSEgap's gain-object conclusion are stated as yardstick-only or carried") is served by no deliverable. None of deliverables 1–3 measures P7's lag, the OH1 v4 tie or MSEgap on a new problem, and CHARTER L408 already labels them single-problem. Drop (b) or state that it is settled by L408.
- R-H1: FAIL (one STRUCTURAL finding). The Muon reference on P-dyn is undefined.
  - All of P-dyn's hidden weights are 1-D conv kernels, 3-D tensors (out, in, k).
  - Published muon.py flattens only 4-D tensors (L37: `if update.ndim == 4: # for the case of conv filters`). A 3-D tensor goes to the batched Newton–Schulz (L15: "batched Muon implementation"), which orthogonalises each output channel's in×k slice separately. Its README says "Hidden convolutional weights can be trained using Muon by viewing them as 2D and then collapsing their last 3 dimensions" (L56–58).
  - The two readings are different arms. The contract (L26: "Muon (94073fa1…) … published code unmodified") does not say which; the tuned Muon rate (decision c) and every later P-dyn comparison depend on it; and the code auditor cannot settle it from the contract.
  - Minimal fix: one line saying how 3-D conv weights are given to published Muon (as the code does, batched per output channel; or viewed as (out, in·k), as the README's conv rule), with the reason.
  - WORDING: state that P-lm's tied embedding is in the aux-Adam group, as published (muon.py L55 and the example L152–158). It holds 6.4M of the 7.2M weights.
- R-H1b: PASS as planned. The contract requires the theory R-H1b on the held-out metric and the flop count before any GPU (L25). It is due at the harness audit.
- R-H2: PASS. R per problem is stated by theorem (P-cls exact) or as a labelled root-test estimate (P-lm, P-dyn). It is never used to question the definition.
- R-H2a: PASS. A rough R is enough (no decision here needs R).
- R-H3: PASS. Deliverables 1–2 have no truncation; K = 1000 is a stated parameter (L17); deliverable 3 inherits the scout's labelled truncations.
- R-H6: PASS. The task rests on an owner rule, not a design. Its constants are disclosed: K, the 5 rates × 3 seeds, B, model sizes, held-out sets and seeds. The decision does not depend on an underived constant beyond the tuned rates it measures.
- R-H7: PASS. Nothing open bears on reference tuning on new problems; the per-problem order rule is at L24. P7's stopped solver path and MSEgap do not feed BENCH2.
- R-H8: PASS. The predictions are labelled fact-based (L35); the theory admin's are above.
  - Flops checked: P-cls ≈2.06e7/image (conv 1.77e6 + 9.4e6 + 9.4e6 + linear); P-lm 1.47e7/token; P-dyn ≈3.3e7/sample; per line 1.2e13 / 2.7e14 / 9.9e12; total ≈1.8e16.
  - Wall: ≲5 min/line, to be replaced by measured timing lines (L42, L25).
- R-H11: PASS. Results stay preliminary until 3 seeds; yardstick facts are relabelled single-problem (L26, L49).
- R-H14: PASS. New item, no loop.
- Required fix (STRUCTURAL, 1): the R-H1 line on Muon's treatment of P-dyn's 3-D conv weights.
- WORDING (4): L22 Theorem 2 scope; L21 H1 at 4 blocks is a hypothesis; L5 decision (b); the tied-embedding group on P-lm.

VERDICT: BLOCK
R-H0a: NOT_ANSWERED
SIGN gate=BENCH2 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm3 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0a
ROW: FAIL
SIGN gate=BENCH2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
