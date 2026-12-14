# BGPRIOR — theory admin, full first round (theory_admin:tm5, expert fork theory2, 2026-12-01)
Brief: lean administrator tm5. FORK_CHECKLIST items 1–12 applied in full. Contract read in full and checked line by line against the rulings in $SCRATCH/hn_logs/held/admins/theory5/forks/bgprior_q_1.answer.txt (items 1–7) and the test request bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md. Code read: bench/bestgain_grid.py 109620eb (L103–L343), bench/oh1.py d627076d (L1018–L1080). No runs, no GPU, no commit.
RULES_AT: 66e622a HEAD: 6609e5e FRAME_DIFF: read (CHARTER appendix 2026-12-01: PS11 'b', administrators commit own notes, D1 diagnostic, GPU node need not be empty, knowledge records every run's outcome (38ae9e5); none changes the theory row's items)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1249_active-admin-am4_BGPRIOR-rev2.md md5 291720e447a355ccd58ac036f3597720 (verified)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed for the theory's object; the steps here are design steps with the design's two-sided cap at 0.999 ρ̂₃₂, labelled cap-set, never "inside R" (contract L68, L191).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: the order-1 fit is a labelled truncation [order 1, R dropped, kernel at θ] (L192) and the decision reads the real loss on F.
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — obeyed as a labelled truncation (kernel at θ).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: moments and paired contrasts only; two coefficients per step, not per mode. No rough/smooth mode categories.
- §8 L191: "Anything about more than one step or about the final loss." — the per-state reads are one-step; the trajectory facts (msegap_B, OHCE, OH1 v4 MSE end/floor) are fact-based. The path-question rule (L39, L89) is where this ruling bites: finding M5.
- §8 L189: "The per-mode form of the expected residual for cross-entropy." — not used; α and the steps are weight-space scalars.

## R-H0p (premise), whole contract
- Item under test (L9, L31): the design's one signed scale on −G̃⁺(m⁻ + gν) against two free-sign coefficients in span{a, b}. MEMORY_GAIN §11.2 [exact for Φ₁, order 1]: with the scale optimised, g only picks the direction in span{a, b}; with g ∈ [0, 1] and one scale c, the reachable set is {c_a·c_b ≥ 0, |c_b| ≤ |c_a|}. So the family misses BOTH the opposite-sign half of the span AND the same-sign part with g > 1. The contrast at L70 (free vs the g ∈ [0, 1] argmin) therefore confounds the sign effect with the g > 1 effect — and CE's argmin sat at the grid top g = 1, where g > 1 is the first suspect. Finding M1.
- Single-sign reference (L69): the state's grid argmin is selected on F and the same 8 batches, and then scored on the same F, while the free-sign step is fitted on xsep and scored on F. The two arms do not get the same fit/score split; the reference is self-selected on the scoring set (item 9′: flagged, judged an issue — the selection bias moves the decision quantity). Finding M1.
- Denominator (L67): "Ĝ from b's batch (oh1.py's denominator arithmetic)" misstates the code: oh1.py L1031–L1042 (and bestgain_grid.py design()) take BOTH the numerator a₁ and the denominator uᵀĜu from one JVP on b's xsep sequences (xe[:jsub]). Finding M2.
- Rule (a) (L88): "not resolved below 0" reads absence of a resolved effect as support (R-S2 D4; E12 (d): anything unresolved is indeterminate). Finding M3.
- Arm 2's "0.1 beaten" (L79, L89; point 1): read from J̄(0.1) − J̄(argmin) where the argmin is chosen over ≈ 9–20 g values on the same 8 batches and F: ≥ 0 by construction, its 2-SE test is biased toward "beaten". Finding M4.
- Path question (L39, L89): opened while the readout cause is named as untested residual (L34), and without conditioning on part 1's outcome. Per-step causes first (CHARTER L426) are not exhausted at that point. Finding M5.
- No SOAP as the fitter: the steps are the design's own (u from m⁻, ν, G̃⁺); SOAP only produced saved states. Allowed. Within-state only, no cross-arm rule (L16, L86, L190): matches answer item 1. Swap dropped and part 3 conditional, labelled CE-only cause (L82): matches items 2 and 7(d). Contrasts not levels (L49): matches 7(b). Sign handling named and the cap's two-sided sign a code trace (L35–L38): matches 7(c). Predictions verbatim from item 6 (L94–L97): checked, carried correctly.

## Points left for the theory row
1. Arm 2 has no ppool ĝ. Reading "does ĝ beat 0.1" as "does the per-step best g beat 0.1" is the right object (BESTGAIN BG1′: the per-step best gain at the design's scale and cap). But J̄(0.1) − J̄(argmin) with the argmin chosen and scored on the same 8 batches and F is selection-biased toward "beaten" (≥ 0 always); the rule must handle it. Fix M4: prespecified comparison points g = 0.5 and g = 1.0, computed by bgprior_align with the E12 crossed SE; the grid's argmin contrast is a labelled readout only.
2. Yes — add bgprior_align at the saved MSE arm-1 states (k = 100, 300) unconditionally. The contract routes the six oh1v4mse WHY-OPENs (L4), but tests MSE only if CE gives (b) (L85); if CE gives (a) or indeterminate, those WHY-OPENs would be left with a TEST that never reads MSE. A within-state MSE read is also the cheapest MSE test (no replay; ≈ 4–5 min GPU at grid_mse's measured rate for 2 states × 8 batches × 2–3 capped steps, vs part 3's ≈ 16 min). Finding M6.
3. Yes, acceptable: no rule may read the level J̄(g); every decision quantity is a paired contrast with its E12 crossed SE, computed by bgprior_align itself (after M1, M4) or printed by the unchanged grid. No SE code round for bestgain_grid.py is needed.

## Code plan, order, cost, independence (checked)
- U CHECK (L72): u(g) = −pb(pinv(m⁻ + g ν_saved)) at one g checks only the sum a + g·b_saved and only with the SAVED ν. The two-coefficient step needs a and b_dir separately, and b_dir uses ν_b = P(ĝ_b) − m⁻ from the new batches, which U CHECK never touches. Insufficient alone. Fix in M2: a SCALE CHECK against the grid's own json (η̂*(u(g)) and ρ̂₃₂ per batch at g ∈ {0, 0.1, 1.0}), which pins a (g = 0), b_dir and ν_b (g ≠ 0), and the scale arithmetic, to the audited grid.
- Order: part 2 before part 1 is needed only for the arm-2 SCALE CHECK against part 2's json (after M1 the reference no longer needs the argmin). Cost: grid_ce_a2 ≈ 2–3 min (178 s / 3 states measured), align ≈ 1–2 min CE (≈ 8.9e3 F at 2.3 ms/F; M1 adds one fitted same-sign step per batch, ≈ +34 F root test + 64 F score: ≈ +3.9e3 F, still ≈ 1–2 min), MSE align (M6) ≈ 4–5 min; conditional replay ≈ 5 min, grid ≈ 11 min. All under the login-GPU class (CHARTER L415); never login05. The R-H00 line (L24) must be restated with M1/M4/M6's cost (wording).
- Independence: F (seed 31021) vs batches 41000–41007 and their xsep sets are hash-checked disjoint (bestgain_grid.py L193–L203; contract L58, L73). The free-sign fit reads xsep (numerator and Ĝ) and the batch reading only through b_dir; scoring on F. After M1 the same-sign competitor gets exactly the same split. Holds.
- Item 2 (first-order breakdowns): the 2×2 solve breaks down when Ĝ restricted to span{a, b} is near-singular (a ∥ b in the Ĝ metric, or b_dir noise-dominated): coefficients blow up, the cap then sets the step, and the sign of c_a is not determined there. The rule reads c_a's sign (L87): M3 adds the condition-number guard. α's SE (per-sequence, iid over F, E12 (a)) and the contrast's E12 (b) SE have no first-order step. The order-1 fit is used only to choose the step; the decision reads the real loss.

## Findings (all STRUCTURAL; the exact text changes)
- M1 (R-H1, R-H0p; L69, L70, L87): replace L69's bullet by: "**Same-sign reference:** the step c_a·a + c_b·b_dir with c_a·c_b ≥ 0 (g = c_b/c_a ∈ [0, ∞), either overall sign) that minimises the same order-1 model on b's xsep sequences as the free-sign step (when the free optimum has opposite signs, the better of the boundary fits c_b = 0 and c_a = 0), with the same two-sided cap on the combined direction, scored on F. **Design-family reference** (readout): the same fit restricted to 0 ≤ c_b/c_a ≤ 1. The grid argmin (selected on F) is printed as a readout only." In L70 and L87 replace "J̄(single)" by "J̄(same-sign)", and add to L71's log the design-family contrast J̄(free) − J̄(family) with its SE.
- M2 (R-H1b; L67, L72): in L67 replace "Ĝ from b's batch (oh1.py's denominator arithmetic)" by "Ĝ by JVP on the same xsep sequences as x (oh1.py d627076d L1030–L1042; bestgain_grid.py design()), the design scale's arithmetic". Append to L72: "SCALE CHECK: at every state and batch, the design scale η̂*(u(g)) and ρ̂₃₂ of bgprior_align at g ∈ {0, 0.1, 1.0} equal the grid json's i.info[g].es and .r32 (arm 1: grid_ce/grid_k*.json; arm 2: part 2's json) to ≤ 1e-6 relative. This checks a (g = 0), b_dir with ν_b (g ≠ 0) and the scale arithmetic separately. A failure is INVESTIGATE."
- M3 (R-H2a, R-S2; L87, L88, L90): L87: after "the free-sign optimum has c_a < 0 (opposite in sign to c_b)" add "on ≥ 6 of 8 batches; a batch whose 2×2 Gram on span{a, b_dir} has condition number > 1e8 counts as indeterminate for the sign (printed)". L88 becomes: "**(a) supported at s:** the 2-SE interval of J̄(free) − J̄(same-sign) lies wholly above −δ_s, δ_s = max(1e-4 nats, 0.1·|J̄(same-sign)|) [convention, disclosed; KG1 floor]. Otherwise, when (b) does not hold either, s is indeterminate."
- M4 (R-H2a, item 9′; L21, L79, L89): replace L79's "Is 0.1 beaten? …" by: "Is 0.1 beaten? Read from bgprior_align's prespecified contrasts J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) (the design step c(g)(a + g·b_dir) with design_cap, scored on F, E12 crossed SE): beaten if either is > 0 at 2 SE. The grid's printed J̄(0.1) − J̄(argmin) is a readout, labelled 'argmin selected on the scored batches and F: biased toward beaten'." Same change in L21 and L89, and add the two contrasts to Part 1's arm-2 log.
- M5 (R-H0p, CHARTER L426; L39, L89): replace L39's first sentence by: "**Path effect (last).** It is considered only if all of these hold: (i) (b) is supported at no state of either arm; (ii) at both arms' own states the per-step best g ≥ 0.5 and 0.1 is beaten (M4's contrasts); (iii) the trajectory readout (msegap_B and OHCE: one batch per state, 1024 pool) is ruled out or re-read at ≥ 8 batches; (iv) the code trace (cause 5) passes." Add after L90 the outcome table: "**What each outcome means for the owner's question ('is the one-step best not ideal over several steps?'):** (b) at any state → the design's single-sign step cannot reach the per-step best in span{m⁻, ν}; the question is not established and the leading cause is per-step (the combination); no path reading. (a) at every resolved state, with (i)–(iv) → per-step causes exhausted; the path question is open and reported to theory, with no theory claim (BEST_STEP §8 L191). Anything else → indeterminate: per-step causes not exhausted, no path reading."
- M6 (R-H5 routing, R-H00; L55, L85, L134): add to L55: "and at the saved MSE arm-1 states k = 100, 300 (states_mse/a1, capset pool as BESTGAIN), read within state; cost from grid_mse's measured rate". Add the label bgprior_align_mse to the RUN PLAN table and PLAN line (unconditional, after bgprior_align), with PREDICT lines "bgprior_align_mse | alpha_a1_k100 | (0, inf)" and "bgprior_align_mse | alpha_a1_k300 | (0, inf)". L85 keeps part 3 conditional on (b) at ≥ 1 CE or MSE state.

Wording (non-blocking): restate L24/L129 effort and cost after M1/M4/M6; L80 "open for theory" → "theory: M4"; L208–L209 close with this note's points 1–2.

## Theory admin's prediction (R-H8; written before any run; fact-based where marked; seed 5, 8 batches, preliminary)
- α (one-step, at fixed θ): arm 1 k=100 α < 0 resolved 90%; k=60 70%; k=300 resolved either sign 40%. Arm 2 k=60, 100 α > 0 resolved 45%, unresolved 35%, α < 0 resolved 20%. MSE arm 1 k=100, 300: α > 0 or unresolved 80% (0 of 176 negative-scale cells).
- Free-sign optimum at arm 1 k=100: c_a < 0 and c_b > 0 on ≥ 6/8 batches 65%; J̄(free) − J̄(same-sign) resolved < 0 50%; J̄(same-sign) − J̄(family) resolved < 0 (the g > 1 part) 45%.
- Task decision: (b) 50%, (a) 15%, indeterminate 35%. (b) at any MSE state: 15%.
- Arm 2 per-step: best g ≥ 0.5 (grid bracket, readout) 50%; 0.1 beaten by M4's prespecified contrasts 40%.
- Path question opened by M5's (i)–(iv): 10%.
- Basis: §11.2 [exact, order 1] for the shape of the reachable set; the sizes are fact-based (BESTGAIN grids and readout caution 540c945).

## Row
- R-H0 PASS (Decision L11–L28 with precision and "Expected effort: small" plus reason L24; Needed? L159–L175; Lookups L177–L185).
- R-H0a PARTLY_ANSWERED: §11.2 gives the order-1 best step in span{a, b} and the reachable set of the design family as a computation; the real-loss contrast with the cap, α's sign, and g†_step at arm 2 are measurements.
- R-H00 PASS on structure; the effort/cost line to be restated (wording).
- R-H1 FAIL (M1, M2). R-H1b N/A until the code round (traces owed there: M2's SCALE CHECK, cap2 on the combined direction).
- R-H2 PASS (cap-set labelled, ρ̂ an estimate). R-H2a FAIL (M3, M4). R-H3 PASS (order-1, R dropped, kernel at θ labelled).
- R-H6 PASS once M3's δ convention is disclosed (it is part of M3). R-H7 PASS (the task is the WHY-OPEN test itself; no branch builds on an open miss). R-H8 PASS (numeric predictions, mine above). R-H11 PASS (seed 5, preliminary). R-H14 PASS (new item).
- R-H0p FAIL (M1, M5; M6 for routing).
VERDICT: BLOCK (M1–M6 STRUCTURAL)
R-H0a: PARTLY_ANSWERED
SIGN gate=BGPRIOR role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=291720e447a355ccd58ac036f3597720 items=R-H0a
ROW: FAIL
SIGN gate=BGPRIOR role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=291720e447a355ccd58ac036f3597720 items=R-H0p,R-H1,R-H2a
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | With the scale optimised, g only picks the direction.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.

## Rev 3 — delta audit on the theory row (theory_admin:tm5, expert fork theory2, 2026-12-01)
Brief: lean administrator tm5 (re-audit rev 3 against the rev 2 BLOCK, M1–M6; PREDICT lines owed at rev 3 L115–L119). FORK_CHECKLIST 1–12 applied. R-H0p on the whole revision, then the musts. Read: rev 3 in full, diff rev 2 → rev 3 (matches CHANGES 1–9; nothing else changed), bestgain grid jsons (CPU read only). No run, no GPU, no commit.
RULES_AT: 66e622a HEAD: 5e1be87 FRAME_DIFF: read (CHARTER appendix 2026-12-01: knowledge records every outcome; tests run in parallel with L426's order of causes kept; debt_check tests and outcomes owed; the point of the secondary roles; L134 closed admin — none changes this row's items except the owner-table check below)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md md5 99d99ab2387df3cd878f52ee4ced36fe (verified; equals BGPRIOR_active.md L4)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)? (rev 3 L12, unchanged from rev 2)

### RULINGS: as rev 2 (L7–L13 above); rev 3 changes none of the readings they bear on. §8 L191 is now carried by the path rule L36–L42 and the owner table L92–L98 (checked below).

### Musts, one by one (rev 3 text)
- M1 MET. L69 is my fix verbatim (same-sign c_a·c_b ≥ 0, g ∈ [0, ∞), either overall sign, boundary fits when the free optimum has opposite signs, same xsep model, same cap, scored on F). Family readout L70; rule uses J̄(same-sign) (L88–L89); log adds J̄(free) − J̄(family) and J̄(same-sign) − J̄(family) (L74); grid argmin a readout (L74, L80). Fit/score split now identical for free and same-sign: item 9′ issue removed.
- M2 MET. L67 Ĝ by JVP on the same xsep sequences as x (oh1.py L1030–L1042; design()). SCALE CHECK L76 at g ∈ {0, 0.1, 1.0} against i.info[g].es and .r32, MSE included. Checked on disk: grid_ce/grid_k100.json and grid_mse/grid_k{100,300}.json carry info["0.000000"], ["0.100000"], ["1.000000"] with 8-entry es and r32 lists, so the check is executable; code trace item 3 (L161).
- M3 MET. L88: c_a < 0 on ≥ 6 of 8 batches, cond(H) > 1e8 indeterminate (printed); L89: (a) only if the 2-SE interval lies wholly above −δ_s, δ_s disclosed (L194); else indeterminate.
- M4 MET. L90 prespecified J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) at 2 SE; also L18, L30, L80; argmin contrast labelled "biased toward beaten" (L74, L80).
- M5 MET as written (L36–L42 conditions (i)–(iv); table L92–L98 is my text). But the check against the owner's question exposes a gap in my own M5 text and in part 3's condition: finding M7 below.
- M6 MET. L58 unconditional MSE states; RUN PLAN L131 and PLAN L141; my two PREDICT lines L112–L113; part 3 conditional on (b) at ≥ 1 CE or MSE state (L86).
- Cost (active's note): stated. L21 and L139: unconditional ≈ 12–14 min, conditional ≈ 16 min; L137: 7 root tests per (state, batch); L131: MSE ≈ 7–8 min (1.14e5 F at grid_mse's 3.73 ms/F), GPU-bound, prefer a non-busy GPU (L441). Arithmetic re-done: 2 × (192 + 8 × (7·957 + 399)) = 1.14e5 F ✓; CE 5 × (192 + 8 × (7·106 + 399)) = 4.7e4 F ✓.

### Owner question and CHARTER L426 (as amended 100f12d)
- The owner asks whether "the one-step best is not ideal over several steps" is real or a per-step artifact. L426 keeps per-step causes first in the diagnosis; the 2026-12-01 appendix lets the tests run in parallel (R14_1's several-step test, L5). The contract obeys both: BGPRIOR tests only per-step causes, opens no path reading of its own, and names R14_1 only in condition (iii). Row 1 of the table ("no path reading") is right for BGPRIOR's own outcome and does not stop R14_1.
- M7 (STRUCTURAL; R-H0p, R-H5 routing; L36–L42, L86, L92–L98). Two gaps:
  1. Scope. The table reads one outcome for the whole task, but the per-step cause is per state: (b) needs α_s < 0 resolved, which the evidence puts at CE only (MSE 0/176 negative-scale cells, L51; my prediction (b) at any MSE state 15%). "(b) at any state → the question is not established; the leading cause is per-step" would, on a CE (b), also be read as answering the MSE misses (oh1v4mse_* WHY-OPENs, L4), where the combination cannot bind (α ≥ 0).
  2. MSE arm 2. Condition (ii) needs "both arms' own states" per loss. MSE arm 2 has no saved state except through part 3 (L53, L84–L86), and part 3 runs only if (b) holds somewhere. So when MSE gives (a) and CE gives no (b), the MSE path row would be reached with (ii) never checked at MSE arm 2 — or never reachable, leaving the MSE WHY-OPENs unanswered with no follow-up (CHARTER appendix "The point of the secondary roles").
  Exact fix: (A) in L92 replace "**What each outcome means for the owner's question …**" table rows by the same rows read **per loss** ("(b) at any state of that loss"; "(a) at every resolved state of that loss, with (i)–(iv) for that loss"; "anything else") and add: "A CE (b) says nothing about MSE, and vice versa." (B) In L36–L40 read (i)–(ii) per loss ("of that loss"). (C) Replace L86 by: "It runs if part 1 gives (b) at ≥ 1 CE or MSE state, or if (a) is supported at every resolved MSE state (then condition (ii) on MSE needs arm 2's own MSE state). Otherwise the labels are recorded 'not run: (a) or indeterminate at every state, MSE not (a) throughout'." Restate L21/L139's conditional cost line accordingly (≈ 16 min in either case). Optional (wording): the follow-up request 2026-12-01_1301 entry 1 asks for a k=60 save in the same MSE replay; if adopted, it changes part 3's RUN line and goes to the code audit.

### Wording (non-blocking)
- W1: the "Machine-readable lines" at L104–L113 are not in node/FORMAT.md's form (decorated "- ", interval notation "(-inf, 0)") and live in the contract, while node/predict_score.py reads column-0 `PREDICT: <label> | <key> | <low> <high> | <ref>` lines from BGPRIOR_theory.md only. The counting lines are below in this note (transcribed with unchanged ranges, plus the owed ones). The contract's copies are a citation; changing them is wording.
- W2 (code audit): bgprior_align.py must print every metric key below exactly, as `<key> = <value>` (ca_* as the median c_a over the 8 batches; dJ_*, d01_* as the paired-mean contrast; alpha_* the F mean), and the arm-2 grid run must print gbest_lo_k60/k100 (the 2-SE union's lower end) — bestgain_grid.py is unchanged and prints no such key, so either the wrapper prints it from the json or those two lines are scored by the theory admin by hand.

### PREDICT lines (column 0, FORMAT.md form; ranges inclusive; probability in the ref cell)
Transcribed from the contract (L105–L113), ranges unchanged:
PREDICT: bgprior_align | alpha_a1_k100 | -inf 0 | BGPRIOR_theory.md L46: alpha < 0 resolved 90%
PREDICT: bgprior_align | alpha_a1_k60 | -inf 0 | BGPRIOR_theory.md L46: alpha < 0 resolved 70%
PREDICT: bgprior_align | alpha_a2_k60 | 0 inf | BGPRIOR_theory.md L46: alpha > 0 resolved 45%, unresolved 35%
PREDICT: bgprior_align | alpha_a2_k100 | 0 inf | BGPRIOR_theory.md L46: alpha > 0 resolved 45%, unresolved 35%
PREDICT: bgprior_align | ca_a1_k100 | -inf 0 | BGPRIOR_theory.md L47: c_a < 0 on >= 6/8 batches 65%
PREDICT: bgprior_grid_ce_a2 | gbest_lo_k60 | 0.5 1 | BGPRIOR_theory.md L49: best g >= 0.5 (readout) 50%
PREDICT: bgprior_grid_ce_a2 | gbest_lo_k100 | 0.5 1 | BGPRIOR_theory.md L49: best g >= 0.5 (readout) 50%
PREDICT: bgprior_align_mse | alpha_a1_k100 | 0 inf | BGPRIOR_theory.md L46: alpha > 0 or unresolved 80%
PREDICT: bgprior_align_mse | alpha_a1_k300 | 0 inf | BGPRIOR_theory.md L46: alpha > 0 or unresolved 80%
Owed lines (rev 3 L115–L119), consistent with L46–L50 above; fact-based (BESTGAIN grids, seed 5, 8 batches, preliminary):
PREDICT: bgprior_align | dJ_free_same_a1_k100 | -inf 0 | BGPRIOR_theory.md L47: value < 0 60%, resolved < 0 50%
PREDICT: bgprior_align | dJ_same_family_a1_k100 | -inf 0 | BGPRIOR_theory.md L47: value < 0 60%, resolved < 0 45% (CE argmin at the grid top g = 1)
PREDICT: bgprior_align | d01_05_a2_k60 | 0 inf | BGPRIOR_theory.md L49: each > 0 50%; 0.1 beaten (either contrast > 0 at 2 SE) 40%
PREDICT: bgprior_align | d01_05_a2_k100 | 0 inf | BGPRIOR_theory.md L49: each > 0 50%; 0.1 beaten 40%
PREDICT: bgprior_align | d01_10_a2_k60 | 0 inf | BGPRIOR_theory.md L49: each > 0 50%; 0.1 beaten 40%
PREDICT: bgprior_align | d01_10_a2_k100 | 0 inf | BGPRIOR_theory.md L49: each > 0 50%; 0.1 beaten 40%
PREDICT: bgprior_align_mse | ca_a1_k100 | 0 inf | BGPRIOR_theory.md L46, L48: median c_a > 0 75% (alpha >= 0 80%, (b) at any MSE state 15%)
PREDICT: bgprior_align_mse | ca_a1_k300 | 0 inf | BGPRIOR_theory.md L46, L48: median c_a > 0 75%
PREDICT: bgprior_align_mse | dJ_free_same_a1_k100 | -0.09 0.05 | free = same-sign where c_a*c_b >= 0; |value| within delta_s ~ 0.1*|J(same)| ~ 0.09 (grid_mse k100 min J -1.006); 75%
PREDICT: bgprior_align_mse | dJ_free_same_a1_k300 | -0.003 0.002 | as k100; delta_s ~ 0.1*0.028 (grid_mse k300 min J -0.0280); 75%
PREDICT: bgprior_align_mse | d01_05_a1_k100 | 0.64 0.67 | NEAR-READOUT, not a hypothesis: grid_mse/grid_k100.json J(0.1) -0.27396, J(0.5) between J(0.47) -0.89295 and J(0.52) -0.95676 (linear 0.9312), same state, batches, F and design_cap -> about 0.657; 90%
PREDICT: bgprior_align_mse | d01_10_a1_k100 | 0.47 0.485 | KNOWN READOUT, not a prediction: grid_mse/grid_k100.json J(0.1) - J(1.0) = 0.47740 on the same state, batches 41000-41007, F 31021 and design_cap; the run reproduces it (SCALE CHECK); 95%
- These two MSE contrast lines score the reproduction, not a hypothesis; they are reported as readouts and are not counted as held predictions in any prediction tally.

### Signing and the md5
The PREDICT lines are this note's lines (FORMAT.md; predict_score.py reads <ID>_theory.md), not the contract's, so they do not change the contract md5 99d99ab2. The question of carrying a signature over a wording addition does not arise. The row does not pass on M7, so the signature is a FAIL at 99d99ab2.

### Row
- R-H0 PASS (Decision L11–L25 with precision and "Expected effort: small" plus reason L21; Needed? L168–L180; Lookups L182–L186).
- R-H0a PARTLY_ANSWERED (as rev 2: §11.2 gives the order-1 span step and the reachable sets; α's sign, the real-loss contrasts with the cap, and the arm-2 grid are measurements).
- R-H00 PASS (effort and cost restated, L21, L135–L139). R-H1 PASS (M1, M2). R-H1b N/A until the code round (trace items L159–L166 owed there, plus W2). R-H2 PASS. R-H2a PASS (M3, M4; first-order breakdown at cond(H) guarded, L68). R-H3 PASS. R-H6 PASS (δ_s and 1e8 disclosed, L194). R-H7 PASS (the task is the WHY-OPEN test). R-H8 PASS (numeric predictions, lines above). R-H11 PASS. R-H14 PASS (revision with new content).
- R-H0p FAIL: M7 (the owner table and part 3's condition read the owner's question across losses and leave MSE arm 2 unread).
VERDICT: BLOCK (M7 STRUCTURAL; M1–M6 met)
SIGN gate=BGPRIOR role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=99d99ab2387df3cd878f52ee4ced36fe items=R-H0a
SIGN gate=BGPRIOR role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=99d99ab2387df3cd878f52ee4ced36fe items=R-H0p
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | With the scale optimised, g only picks the direction.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.

## Rev 4 — delta check on the theory row (theory_admin:tm5, expert fork theory2, 2026-12-01)
Brief: lean administrator tm5 (delta check of rev 4 against the rev 3 BLOCK: M7, W1, W2, the PREDICT lines; C-R5/C-R6 left out). FORK_CHECKLIST 1–12 applied. R-H0p on the whole revision, then M7 against my own exact text (L88–L91 above). Read: rev 3 → rev 4 diff in full, rev 4 L1–L110, closed/FOLLOWUP_2026-12-01.md L78–L109 (no BGPRIOR_closed.md is committed). No run, no GPU, no commit.
RULES_AT: 66e622a HEAD: 26642fe FRAME_DIFF: read (CHARTER/SWARM_SETUP 100f12d: tests in parallel, debt_check tests and outcomes owed, the point of the secondary roles, L134, L426's added sentence; nothing in the frame since 100f12d)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1330_active-admin-am4_BGPRIOR-rev4.md md5 b32b97a8b25f41468cd0c75a858dbfa1 (verified; equals BGPRIOR_active.md's last CONTRACT line; committed 8fda229, clean)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

### Delta confirmed
`diff` rev 3 → rev 4 touches only: L1–L3 (title, status, redraft rule), L21 (effort line), L36–L38 (path conditions per loss), L86 (part 3 condition), L92–L100 (owner table per loss plus "A CE (b) says nothing about MSE, and vice versa."), L104–L119 → L106–L107 (PREDICT copies replaced by a pointer; KNOWN READOUT / NEAR-READOUT labels), L139 → L127 (Total GPU line), new trace item 9 (L155), new CHANGES block (L195–L200). This is exactly CHANGES rev 3 → rev 4 items 1–4; nothing else changed. RULINGS as in rev 2/3 (L7–L13); none is touched by the delta.

### M7 against my exact text (L91)
- (A) MET: L92 "read per loss"; rows "(b) at any state of that loss" / "(a) at every resolved state of that loss, with (i)–(iv) for that loss" / "anything else … for that loss"; L100 "A CE (b) says nothing about MSE, and vice versa." — verbatim.
- (B) MET: L36–L38 (i)–(ii) "of that loss". (iii) names msegap_B (MSE) and OHCE (CE), so it is already per loss; (iv) is loss-free.
- (C) MET as I wrote it: L86 verbatim; L21 and L127 restate the conditional cost.
- W1 MET (L106–L107; the counting lines are this note's L99–L120). W2 MET (L155, trace item 9).
- PREDICT keys: every key of L99–L120 names a quantity rev 4 still defines and logs (α, c_a per batch → ca_* median, J̄(free) − J̄(same-sign), J̄(same-sign) − J̄(family), J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0): L71–L80; gbest_lo via item 9). Labels bgprior_align, bgprior_align_mse, bgprior_grid_ce_a2 unchanged. Lines stand.

### R-H0p on the whole revision, read once more against the owner's question and L426 (as amended 100f12d)
The owner asks whether "the one-step best is not ideal over several steps" is real or a per-step artifact; L426 keeps per-step causes first (the tests may run in parallel). Two gaps remain, both in the MSE/path half that M7 was meant to make answerable. The first is an omission in my own M7 fix, which rev 4 applied faithfully.
- **M8 (STRUCTURAL; R-H0p, R-H5 routing; L37, L84–L86).** Condition (ii) for MSE needs, at arm 2's own MSE state, "the per-step best g ≥ 0.5 and 0.1 is beaten (M4's contrasts)". M4's contrasts J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) are computed only by bgprior_align (L79–L80, L90). Part 3 (L83–L86) runs only bestgain_save + bestgain_grid (unchanged) at MSE arm 2. The grid gives the bracket and the argmin contrast "biased toward beaten" (L80), not M4's contrasts. So when MSE gives (a) at every resolved state, part 3 runs and (ii) on MSE still cannot be read. The MSE path row stays unreachable, and the six oh1v4mse WHY-OPENs keep a TEST that cannot close them (CHARTER appendix "The point of the secondary roles"). Exact fix:
  - In part 3 (after L85) add: "bgprior_align_mse_a2: bgprior_align in MSE mode at the replayed arm-2 MSE state k = 100 (from bgprior_replay_mse_a2), same F, batches 41000–41007 with their xsep sets, capset pool as bgprior_align_mse; logs α, the design steps at g ∈ {0.1, 0.5, 1.0} and J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) with E12 crossed SE (free/same-sign fits optional); U CHECK u(0.1) against the replay's u_taken; SCALE CHECK against bgprior_grid_mse_a2's json. Pass `ALIGN OK`; stop markers as part 1. Runs after bgprior_grid_mse_a2, under the same condition."
  - Add the label to the RUN PLAN table and PLAN line (≈ 192 + 8 × (6699 + 399) ≈ 5.7e4 F ≈ 3.5 min at grid_mse's 3.73 ms/F).
  - Restate L21/L127's conditional cost as ≈ 20 min.
- **M9 (STRUCTURAL; R-H0p, CHARTER L426; L36–L42, L98).** Row 2 of the table and L42 read "per-step causes exhausted for that loss" from (i)–(iv). But the closed administrator's C-R5 (alignment of m⁻ on the seen batches that built it, against α on fresh F) and C-R6 (transported prior m⁻ + G̃d_{k−1} against the uphill slope) are per-step causes of the prior's sign, the leading cause this task routes (bestgain-prior-why request). Rev 4 leaves them out (CHANGES 4), which is acceptable for BGPRIOR's own (a)/(b) decision: neither changes how free-sign versus same-sign is read. But they must not be counted as exhausted. Exact fix, text only (no new measurement here):
  - add to L36–L40 "(v) the prior's per-step causes C-R5 (seen vs fresh alignment) and C-R6 (transport against the uphill prior) are measured by their own follow-up tests, or recorded as open";
  - in row 2 replace "per-step causes exhausted for that loss; the path question is open" by "per-step causes exhausted for that loss only if (v) is met; otherwise 'per-step causes not exhausted: C-R5/C-R6 open', no path reading".

### C-R5, C-R6: theory gap or follow-up?
Not a gap in this contract's decision ((a) gain versus (b) sign handling reads J̄(free) − J̄(same-sign) and α on F; neither C-R5 nor C-R6 enters it). Both are real follow-ups and must be tracked, each as its own test:
- C-R5 (estimator cause of the uphill prior): at CE a1 k = 60, 100, the alignment of m⁻ on the batches that built it, against α on F. Bears on ESTIMATORS E5 (seen-against-fresh gap, size [open]).
- C-R6 (memory-form cause): at CE a1/a2 k = 60, 100, the alignment of m⁻ + G̃d_{k−1} next to m⁻ (DESIGN M2, §4 transport (a)). If transport removes the resolved uphill slope, the design's next item is the transport rather than the sign handling. This would change BGPRIOR's (b) reading at the design level.
Both feed M9's condition (v). Owner of the follow-ups: the active administrator (closed/FOLLOWUP_2026-12-01.md C-R5/C-R6). WHY-OPEN lines are not written here: no label of this task has missed yet.

### PREDICT lines proposed for M8's label (indented, so they do not count until rev 5 defines the label; fact-based, seed 5, 8 batches, preliminary)
  PREDICT: bgprior_align_mse_a2 | alpha_a2_k100 | 0 inf | MSE: 0/176 negative-scale cells at the shared prior; alpha >= 0 or unresolved 80%
  PREDICT: bgprior_align_mse_a2 | d01_05_a2_k100 | 0 inf | at arm 1's MSE k100 state 0.657 (near-readout); at arm 2's own prior 0.1 beaten 55%
  PREDICT: bgprior_align_mse_a2 | d01_10_a2_k100 | 0 inf | as d01_05; 50%
  PREDICT: bgprior_grid_mse_a2 | gbest_lo_k100 | 0.5 1 | MSE arm-1 shared-prior argmin 0.62; at arm 2's own state 50% (readout)

### Row
- R-H0 PASS. R-H0a PARTLY_ANSWERED (unchanged). R-H00 PASS (effort and cost lines restated; M8 adds ≈ 3.5 min to the conditional part). R-H1 PASS. R-H1b N/A until the code round. Trace items owed there: L147–L155 including item 9; cap2 on the combined direction; M8's U/SCALE CHECK at MSE arm 2 once added.
- R-H2 PASS. R-H2a PASS. R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (lines L99–L120 stand; M8's proposed above). R-H11 PASS. R-H14 PASS (revision with new content; converging: M1–M7 met, the two new musts are narrower than M7).
- R-H0p FAIL: M8 (MSE arm 2's M4 contrasts are not computed, so the per-loss MSE path row is still unreachable); M9 (the path row counts per-step causes as exhausted while C-R5/C-R6 are open).
VERDICT: BLOCK (M8, M9 STRUCTURAL; M7, W1, W2 met; delta confirmed)
SIGN gate=BGPRIOR role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=b32b97a8b25f41468cd0c75a858dbfa1 items=R-H0a
SIGN gate=BGPRIOR role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=b32b97a8b25f41468cd0c75a858dbfa1 items=R-H0p
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | With the scale optimised, g only picks the direction.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
FOLLOW-UP: FU-6e8cd7c8c7 -> answered: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
FOLLOW-UP: FU-fa9031ddee -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
FOLLOW-UP: FU-4d9732433d -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
FOLLOW-UP: FU-6f99203ec0 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
FOLLOW-UP: FU-3ca30d370e -> answered: 378b6dc
FOLLOW-UP: FU-d28709cab9 -> answered: 378b6dc
FOLLOW-UP: FU-6cb27f22ed -> answered: 378b6dc
FOLLOW-UP: FU-5b74c264ef -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of the rev 4 row's code-round traces (theory fork, job 20261213-160440_BGPRIOR_followup_faef, HEAD c3a3c9e)
L176 names the theory R-H1b trace due at BGPRIOR's code round (L147–L155 incl. item 9; cap2 on the combined direction; M8's U/SCALE CHECK at MSE arm 2). It is carried by the open ASSIGNMENTS.json item E11 (theory R-H1b traces at code rounds; items D6, D4, BGPRIOR, D3, D1; one theory fork per code round).
FOLLOW-UP: FU-4ee619eec6 -> assignment E11 BGPRIOR (theory R-H1b trace at BGPRIOR's code round: L147–L155 incl. item 9, cap2 on the combined direction, M8's U/SCALE CHECK at MSE arm 2)

## Rev 5, theory row (theory dispatcher fork, job 20261213-232437_BGPRIOR_audit_18e1)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 1cd01fda2e5217accea5b70197d8bf1a (md5sum checked). Read: the contract in full, this note, THEORY.md Lemma/Thm 4.10–4.14, bestgain_grid.py L103–L345, oh1.py cap and transport code, the diff 796df37 → HEAD of the contract (run specs only), closed/TRIGGERS_2026-12-01.md §4, BESTGAIN grid jsons (CPU read). No run.

### RULINGS (BEST_STEP §0–§1, §8, as above)
Obeyed: the steps are design steps under the labelled guard 0.999·ρ̂32 ("cap-set", never "inside R"); order 1 is a labelled truncation and the decision reads the real loss on F; no frozen-kernel result, no distributional form, no per-mode trust level; nothing about more than one step is called theory.

### M8, M9, floor (the rev 4 BLOCK and the floor answer)
- M8 MET: bgprior_align_mse_a2 (contract L97), with U CHECK, SCALE CHECK, pass mark, RUN PLAN row and PLAN entry. M9 MET: condition (v) (L42) and owner-table row 2 (L109). Floor: δ_s = 0.1·|J̄(same-sign)| with the floor-sensitive flag (L101, code trace 12).

### R-H0p, whole contract
- The item under test (L9) rests on the reachable set of the design family, which THEORY.md Theorem 4.10 item 2 keeps "whatever the scale". The other half of L9 and L182, "with the scale optimised, g only picks the direction", holds for the oracle scale only (true x, exact G, signed, no cap), and the design's scale is noisy and capped. The files cited (MEMORY_GAIN, ESTIMATORS) are merged into THEORY.md (Theorem 4.10, §8). Wording.
- What (b) can mean: under the hypotheses of Theorem 4.13(2) (prior error with mean 0 given the past) the step is −G̃⁺(m⁻ + gν) with a positive coefficient on both, so a resolved opposite-sign optimum says those hypotheses fail for this m⁻ (the runs' transport is the diagonal order-1 "gnd"), as much as that the combination is wrong. The DECISION's (b) and the table's row 1 read it as the combination alone; C-R5/C-R6 are what separate the two. Condition (v) guards the path reading, not the (b) reading. Also "per-step best in span{m⁻, ν}" names a fit on 32 xsep sequences (a stand-in), and (a) says only that the xsep-fitted free-sign step does not do better on F than the xsep-fitted same-sign step. Wording: the decision rule and thresholds do not change.
- Rule (b) (L100): "c_a < 0 (opposite in sign to c_b)" leaves open a batch with both negative. Count c_a < 0 with c_b > 0. Wording (such a batch adds 0 to J̄(free) − J̄(same-sign)).

### R-H1: the line-optimum key is defined wrongly (FAIL)
- L81–L83 define V_b = η̂*_b − s_A,b (signed) and call V < 0 "short" and V > 0 "past". For a negative line optimum the labels are reversed: η̂* = −2, s_A = −1 gives V = −1, "short", for a step twice too long. This occurs at the states read: in grid_ce/grid_k100.json, η̂*(u(0.1)) is negative on 6 of 8 batches (median −0.00205; k = 300: 1 of 8; k = 60: 0 of 8). The key a3b_opposite_sides feeds closed's revive trigger (b) of A3 (closed/TRIGGERS_2026-12-01.md: "O4 short of the line optimum at ≥ 2 states of one loss, and past it at ≥ 2 states of the other"), so it could fire or stay silent wrongly.
- Fix: V_b = sign(s_A,b)·(η̂*_b − s_A,b) (short < 0, past > 0; a scale of the other sign then counts as short); print the number of batches where sign(η̂*_b) ≠ sign(s_A,b).
- The key also has no producer: it needs both losses, but bgprior_align takes CE states only and bgprior_align_mse (L131) takes states_mse and its out dir only. Fix: bgprior_align_mse (second in the PLAN) takes the CE align out dir as an argument and prints the key.

### Other items
- R-H0 PASS (Decision block L12–L26; Needed? L180–L192). R-H0a PASS, PARTLY_ANSWERED: Theorem 4.10 item 2 gives the order-1 step in span{a, b} as a computation; α's sign, the capped real-loss contrasts and arm 2 are measurements. R-H00 PASS on this row (overlap with BGKSTEP rev 2 is the closed row's M1).
- R-H1 FAIL only on the item above: a, b_dir, u(g), the scale and the cap match oh1.py and bestgain_grid.py (design(), design_cap), and U CHECK and SCALE CHECK test it; α = ḡ_F·G̃⁺m⁻ and the constrained fits are correct for the convex order-1 model. R-H1b N/A until the code round (assignment E11).
- R-H2 PASS. R-H2a PASS (root test default; cap-set labelled). R-H2b N/A (no run). R-H3 PASS. R-H6 PASS (δ_s and 1e8 disclosed and held equal). R-H7 PASS. R-H8 PASS with the lines below (the contract leaves the a3b line to theory, and M8's lines were indented until rev 5 defined the label). R-H11 PASS (seed 5, preliminary). R-H14 PASS.

### PREDICT lines owed (written before any run; fact-based, seed 5, 8 batches, preliminary)
a3b basis: it needs both MSE states resolved on one side and two CE states on the other; MSE k = 100 is likely cap-set (81 of 176 grid cells), where "past" is undecidable; MSEgap B found O4's scale and the line optimum near-equal on MSE. The prediction is for the corrected V_b.
PREDICT: bgprior_align_mse | a3b_opposite_sides | 0 0 | BGPRIOR_theory.md rev 5 row: trigger (b) not met 90%
PREDICT: bgprior_align_mse_a2 | alpha_a2_k100 | 0 inf | MSE: 0/176 negative-scale cells at the shared prior; alpha >= 0 or unresolved 80%
PREDICT: bgprior_align_mse_a2 | d01_05_a2_k100 | 0 inf | at arm 1's MSE k100 state 0.657 (near-readout); at arm 2's own prior 0.1 beaten 55%
PREDICT: bgprior_align_mse_a2 | d01_10_a2_k100 | 0 inf | as d01_05; 50%
PREDICT: bgprior_grid_mse_a2 | gbest_lo_k100 | 0.5 1 | MSE arm-1 shared-prior argmin 0.62; at arm 2's own state 50% (readout)

VERDICT: BLOCK (one must: the a3b line-optimum key, L81–L83 and L131; M8, M9 and the floor line met)
QUOTE: bs_optimizer/theory/THEORY.md | is a statement about directions only and holds whatever the scale.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | Side test: V_b = η̂*_b − s_A,b.

## Rev 6 text (file name keeps "rev5"), theory row (theory dispatcher fork, job 20261214-020516_BGPRIOR_audit_b227)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 2383dcc7f8f3b8cb96c7ebb56c8527ca (md5sum checked; HEAD 7035dd9). Read: the contract in full, this note in full, diff 82fb5df → 70eb02b, bench/bestgain_grid.py (L103–L343), bench/bestgain_save.py in full, the oh1.py scale and cap lines, BGKSTEP's arm, save and shared-point lines, THEORY.md Theorem 4.10. One CPU read of the saved arm-2 CE states (login node, seconds). No run, no GPU.

### RULINGS
As in the rev 5 row above (BEST_STEP §0–§1, §8): obeyed. The diff touches no theory object.

### The previous must (a3b key): met
- V_b = sign(s_A,b)·(η̂*_b − s_A,b) (contract L92): short < 0 and past > 0 for either sign of s_A; the sign-disagreement count is printed. The key has a producer (L94, the CE align out dir as third argument; smoke and GPU commands carry it).

### R-H1b on the existing code the design reuses or copies: one FAIL
- Design scale: η̂* = −a1h/den with the softmax-Fisher den: bestgain_grid.py L233–L237 and oh1.py L1039–L1045, L1069. Agree.
- Cap: two-sided at 0.999·ρ̂32: bestgain_grid.py design_cap L119 (called at L258). Agrees with the contract.
- Directions: u(g) = −G̃⁺(m⁻ + gν): bestgain_grid.py u_of L170. Agrees.
- **U CHECK at a const-gain state: disagrees (must).** A const arm does not take g = 0.1. SOAP's bias-corrected average has the weight w = (1 − b1)/(1 − b1^t) (bestgain_save.py L205–L209, saved as g; bestgain_grid.py L166 reads it as ĝ and its U CHECK L172–L178 uses it). The contract's U CHECK at arm 2 compares u(0.1) with u_taken to ≤ 1e-6 relative (L97; L108 and code-trace item 11 at MSE arm 2). Read from the saved states (b1 = 0.9): states_ce/a2/state_k60.pt has g = 0.1002000673 (t = 59), and max|u(0.1) − u(g)| / max|u_taken| = 1.2e-3; state_k100.pt has g = 0.1000029514 (t = 99), 3.0e-5. Both exceed 1e-6, so the check fails by construction: INVESTIGATE at bgprior_align, the plan halts, and bgprior_align_mse never runs. Fix: the U CHECK at every state is u(g) with the state's saved g (w at a const arm), as bestgain_grid.py forms it, at L97, L108 and L189. The design steps and SCALE CHECK keep g = 0.1.
- This line has been in the contract since rev 2. The earlier theory rows passed it; they traced the formula, not the gain the const arm takes.

### R-H0p, whole contract
No further premise failure. The decision reads within one state, at one step, on the real loss; (b) and (a) are statements about two xsep-fitted steps scored on F; the path question carries no theory claim. Carried wording points from the rev 5 row stand (L9 "with the scale optimised" holds for the oracle scale only; (b) also reads as the unbiased-prior hypothesis failing).

### Non-blocking
- L102: the grid's ĝ point at arm 2 is w (0.10018 at k = 60), not 0.1, so J̄(ĝ) − J̄(0.1) is small, not identically 0.
- Task decision (L114): "(a) at every state where α is resolved" holds vacuously if α is resolved at no state; add "and at least one". Unlikely: arm 1 at k = 100 has η̂*(u(0)) < 0 on 8 of 8 batches.
- L105 "≈ 16 min" against ≈ 20 min elsewhere.
- Code trace item 14: the reused BGKSTEP state should be checked to carry k = 100 in bestgain_save's convention (state before update k). Neither U CHECK nor SCALE CHECK can see an index shift.

### Row
- R-H0p PASS. R-H0a PASS (PARTLY_ANSWERED: Theorem 4.10 item 2 gives the order-1 step in span{a, b} as a computation; α's sign, the capped real-loss contrasts and arm 2 are measurements). R-H00 PASS. R-H1 FAIL (the U CHECK). R-H1b FAIL (the same, traced above); the new code's traces stay due at the code round (assignment E11). R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (the PREDICT lines above stand; no quantity changed). R-H11 PASS (seed 5, preliminary). R-H14 PASS.
- R-S1 PASS. R-S2 PASS (L102 aside, wording). R-S3 PASS (no new agents or runs beyond the independent questions).
- Required fix: 1. The U CHECK uses the state's saved g (L97, L108, L189).

VERDICT: BLOCK (one must: the U CHECK at the const-gain arm-2 states)
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | at arm 2, u(0.1) from the saved ν reproduces u_taken to ≤ 1e-6 relative
QUOTE: bs_optimizer/bench/bestgain_save.py | w = (1 - b1) / (1 - b1 ** r["t"])

## Rev 7 text (file name keeps "rev5"), theory row (theory dispatcher fork, job 20261214-021229_BGPRIOR_audit_8038)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 bbc3b64b42d115c7479290bc46b3a74a (md5sum checked; HEAD 81603f4). Read: the contract in full, this note in full, diff 70eb02b → 7821a68, bench/bestgain_grid.py (L100–L520), bench/bestgain_save.py (the hook and HOOK CHECK), the CE arm-2 save log. Three CPU reads of saved CE states (login node, seconds to a minute). No GPU, no run, no commit.

### RULINGS
As in the rev 5 row above (BEST_STEP §0–§1, §8): obeyed. The diff touches no theory object.

### The previous must (U CHECK gain): met as to the gain
The contract now forms u(g) with the state's saved g (w at a const arm) at part 1, part 3 and trace item 11 (L97, L108, L189).

### R-H1b on the existing check, traced once more: FAIL at the const-gain states
- At arm 1 the saved memory is exactly m⁻ + gν (bestgain_save.py requires md_mem == 0), so the grid's U CHECK reproduces u_taken bit for bit on the GPU (grid logs: max |diff| 0).
- At a const arm it is not. u_taken and the HOOK CHECK's "max |diff| 0" are formed from mh = ea/(1 − b1^t) (bestgain_save.py, u_rec from mh). The U CHECK forms m⁻ + wν instead, and save_a2.log gives mh against m⁻ + gν as 1.18e-07 (k = 60) and 1.63e-07 (k = 100) relative, not 0. So the contract's citation for bit-exactness (L97) does not cover the arithmetic the check runs.
- The GPU product is at TF32 level: the contract's own CPU read is 2.9e-4 to 4.7e-4, and CPU float32 and float64 agree with each other there (2.9e-4 at a1 k = 60 in both), so the difference is the GPU's.
- Estimate of what a last-bit difference in the memory does under TF32 [estimate: TF32 input rounding emulated on CPU, the second float32 memory modelled as 1-ulp moves on a random half of the entries; not the GPU's bit pattern, not mh]: at states_ce/a2, 5 to 11 entries round differently and max|Δu|/max|u_taken| = 1.3e-5 (k = 60) and 1.6e-5 to 3.5e-5 (k = 100), over 5 draws each. The tolerance is 1e-6.
- Consequence: the unchanged bestgain_grid.py runs the same check (L170–L178) at arm 2 and returns exit 3 without GRID OK; it is the first GPU label (bgprior_grid_ce_a2, pass mark GRID OK), so the plan would halt there. The same holds for bgprior_align at arm 2 and for part 3 at MSE arm 2. Not verified on the GPU (this node is login05).
- Required fix (must): at const-gain states set a U CHECK pass level above TF32's response to float32 rounding, e.g. ≤ 1e-4 relative, the value printed; arm 1 keeps 1e-6. For the unchanged grid script, either its grid_ce_a2 / grid_mse_a2 GPU modes accept exit 3 when the only failed check is that U CHECK within the level (the rule already written for the smokes), or bestgain_grid.py takes the level for a const arm (new md5, code audit). A seconds-long GPU read of u(w) against u_taken at state_k60.pt before the text is fixed would replace the estimate by the number.
- The two earlier theory rows passed this check with 1e-6; neither traced the memory the const arm is saved with.

### R-H0p, whole contract
No premise failure. Carried wording points stand (L9 "with the scale optimised" holds for the oracle scale only; (b) also reads as the unbiased-prior hypothesis failing; the task decision's "(a) at every state where α is resolved" should add "and at least one").

### Row
- R-H0 PASS. R-H0a PASS (PARTLY_ANSWERED, unchanged: Theorem 4.10 item 2 gives the order-1 step in span{a, b} as a computation; α's sign, the capped real-loss contrasts and arm 2 are measurements). R-H00 PASS.
- R-H1 FAIL (the U CHECK level). R-H1b FAIL (the same, traced above); the new code's traces stay due at the code round (assignment E11).
- R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (the PREDICT lines above stand; no quantity changed). R-H11 PASS (seed 5, preliminary). R-H14 PASS.
- R-S1 PASS. R-S2 PASS. R-S3 PASS.

VERDICT: BLOCK (one must: the U CHECK pass level at the const-gain arm-2 states)
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | U CHECK and SCALE CHECK stop a run only on the GPU, the arithmetic that saved the states and wrote the grid jsons
QUOTE: bs_optimizer/bench/bestgain_save.py | u_rec = self.project_back(-(pinv * mh), {"Q": r["Q"]})

## Rev 8 text (file name keeps "rev5"), theory row (theory dispatcher fork, job 20261214-021932_BGPRIOR_audit_cb9b)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 ca5fff76bafde090c5dcfc04c1f99a88 (md5sum checked; HEAD 3bcf024). Read: the contract in full, this note in full, diff 7821a68 → HEAD of the contract, bench/bestgain_grid.py (L100–L520), the saved-state keys (CPU). One CPU emulation on the login node (three saved CE states, minutes, script not saved). No GPU, no run, no commit.

### RULINGS
As in the rev 5 row above (BEST_STEP §0–§1, §8): obeyed. The diff touches no theory object.

### The previous must (U CHECK pass level): met
- δ_u is defined as bestgain_grid.py forms its check; ≤ 1e-6 at ppool states, ≤ 1e-4 at const states, disclosed as a convention; what it misses (g = 0.1 for w at k = 100) is stated and traced in item 11.
- The wrapper's acceptance rule for the unchanged grid script is complete: in bestgain_grid.py exit 3 arises only from a STATE U CHECK line, a SETS overlap line or a missing state file (non-finite values exit 8), and the rule accepts the first alone. The saved states carry gain_rule (const at a2, ppool at a1).

### R-H1 / R-H1b: the SCALE CHECK against the design step's formula: FAIL (must)
- L85 writes the design steps as c(g)(a + g·b_dir), with a and b_dir two separate back-projections (L174); L103 holds η̂*(u(g)) and ρ̂₃₂ to ≤ 1e-6 relative of the grid json at g ∈ {0, 0.1, 1.0}. The grid forms u(g) by ONE back-projection of pinv(m⁻ + g ν) (bestgain_grid.py u_of, L170). The two are equal in exact arithmetic and not under the TF32 products that project_back runs on the GPU: the same class as the U CHECK musts of rev 6 and rev 7.
- Size [estimate: TF32 input rounding emulated on CPU, the saved ν in place of a batch ν; not the GPU's bit pattern]: at states_ce/a2 k = 60, 100 and a1 k = 100, max|u_comb − (a + g·b)| / max|u_comb| = 3.0e-4 to 6.4e-4 at g ∈ {0.1, 1.0}; η̂* on the state's xsep set (float64 forward, both u) differs by 9e-6 to 1e-3 relative. All six cells exceed 1e-6.
- Consequence: a code round faithful to L85 and L174 stops with INVESTIGATE at bgprior_align, the second GPU label. At g = 0 the two forms coincide.
- Required fix (must): the design steps at g ∈ {0, 0.1, 0.5, 1.0}, the SCALE CHECK and u(0.1) form u(g) = −G̃⁺(m⁻ + gν_b) with one back-projection, as bestgain_grid.py u_of does, under the grid's TF32 setting (off for the draws only). a and b_dir are formed separately only for the free-sign, same-sign and family fits. Text at L85, L174 and trace item 3; no threshold, state, seed or prediction changes.

### R-H0p, whole contract
No premise failure. Carried wording points stand (L9 "with the scale optimised" holds for the oracle scale only; (b) also reads as the unbiased-prior hypothesis failing; "(a) at every state where α is resolved" should add "and at least one").

### Non-blocking
- The TF32 estimate behind the 1e-4 level is from CE states. MSE arm 2 (part 3) has a wider operator spread; a δ_u above 1e-4 there stops the run, it cannot give a wrong reading.

### Row
- R-H0 PASS. R-H0a PASS (PARTLY_ANSWERED, unchanged: Theorem 4.10 item 2 gives the order-1 step in span{a, b} as a computation; α's sign, the capped real-loss contrasts and arm 2 are measurements). R-H00 PASS.
- R-H1 FAIL (the SCALE CHECK object). R-H1b FAIL (the same, traced above); the new code's traces stay due at the code round (assignment E11).
- R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS (1e-4 disclosed). R-H7 PASS. R-H8 PASS (the PREDICT lines above stand; no quantity changed). R-H11 PASS (seed 5, preliminary). R-H14 PASS.
- R-S1 PASS. R-S2 PASS. R-S3 PASS.

VERDICT: BLOCK (one must: u(g) for the design steps and SCALE CHECK is one back-projection, not a + g·b_dir)
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | **Design steps** c(g)(a + g·b_dir) with design_cap
QUOTE: bs_optimizer/bench/bestgain_grid.py | # U CHECK: the grid's u formula on the saved nu reproduces the taken u (exactly, same arithmetic)

## Rev 9 text (file name keeps "rev5"), theory row (theory dispatcher fork, job 20261214-022540_BGPRIOR_audit_d77e)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 f9721c2a9d7cd86389e5f17272744337 (md5sum checked; HEAD d106372). Read: the contract in full, this note in full, diff ac41fb5 → HEAD of the contract (rev 8 → rev 9), bench/bestgain_grid.py (L100–L345), the BESTGAIN grid wrapper logs and grid_ce/grid_k100.json keys. No GPU, no run, no emulation, no commit.

### RULINGS
As in the rev 5 row above (BEST_STEP §0–§1, §8): obeyed. The diff touches no theory object.

### The previous must (design steps' arithmetic): met
- L85: design steps are c(g)·u(g), u(g) one back-projection of pinv(λ̂)(m⁻ + gν_b) as bestgain_grid.py u_of (L170–L171); never a + g·b_dir. The same u(g) is used by the SCALE CHECK (L103), u(0.1) (L88), the new-code line (L174) and trace item 3 (L187). No other "a + g·b_dir" remains.
- The two fit contrasts and the two design contrasts each use one arithmetic. J̄(free) − J̄(same-sign) compares two fitted steps; J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) two design steps.

### R-H1 / R-H1b: PASS on the code the design copies or reuses
- u_of L170–L171; batch ν from two half gradients projected into the basis, L204–L213; design scale −a1h/den with the softmax or plain den, L224–L237; two-sided cap, L119–L128 called at L258; capset pool root test, L246–L251; TF32 off for the draws only, L180–L187. All agree with the contract.
- The SCALE CHECK references were made by the installed code: both grid wrapper logs print bestgain_grid.py 109620eb, oh1.py d627076d and U CHECK max |diff| 0 (MSE k = 100, 300 read).
- The new code's traces stay due at the code round (assignment E11).

### R-H0p, whole contract
No premise failure. The decision reads within one state, at one step, on the real loss; the path question carries no theory claim.
Carried wording points, none changes a rule's outcome on the states read:
- L9 "with the scale optimised, g only picks the direction" holds for the oracle scale only (THEORY.md Theorem 4.10 item 2); the reachable set it is used for holds whatever the scale.
- A resolved (b) also reads as the unbiased-prior hypothesis of Theorem 4.13(2) failing for this m⁻; C-R5/C-R6 separate the two.
- L119 "(a) if (a) is supported at every state where α is resolved" holds vacuously if α is resolved at no state; "and at least one" would close it.

### Row
- R-H0 PASS. R-H0a PASS (PARTLY_ANSWERED: Theorem 4.10 item 2 gives the order-1 step in span{a, b} as a computation; α's sign, the capped real-loss contrasts and arm 2 are measurements). R-H00 PASS.
- R-H1 PASS. R-H1b PASS (existing code, above). R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (the PREDICT lines above stand; no quantity changed). R-H11 PASS (seed 5, preliminary). R-H14 PASS.
- R-S1 PASS. R-S2 PASS. R-S3 PASS.

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | It is never summed as a + g·b_dir
QUOTE: bs_optimizer/theory/THEORY.md | is a statement about directions only and holds whatever the scale.

## Scored (theory dispatcher fork, job 20261214-030719_BGPRIOR_score_judgement_d42d, HEAD 8524404)
SCORED: bgprior_grid_ce_a2_smoke | contract rev 5 L182 (CPU smoke pass rule); no PREDICT line names this label | exit=0, BGPRIOR OK, PROVENANCE UNCHANGED (node/bgprior_grid_ce_a2_smoke.log L38-L39); GRID OK, gridcheck exit 0 (L35-L36); grid_k60.json and grid_k100.json written; in the wrapper's grid.log the failed check is the U CHECK (L4, L33), SETS overlaps all 0 | not scorable | CPU code smoke at cut sizes (2 batches, F 64): the smoke rule is met, but its gbest_lo, bracket and J values are not readings; the bgprior_grid_ce_a2 PREDICT lines stay unscored

## Scored (theory dispatcher fork, job 20261214-032834_BGPRIOR_score_judgement_66c0, HEAD c674ed5)
SCORED: bgprior_align_smoke | contract rev 5 L102, L143 (CPU smoke of the align command; U CHECK and SCALE CHECK are readouts on CPU); the bgprior_align PREDICT lines name the GPU label, not this one | exit=0, ALIGN OK, BGPRIOR OK, PROVENANCE UNCHANGED (node/bgprior_align_smoke.log L111-L115); 5 CE states, wall 132 s (L109); SETS overlaps all 0 | not scorable | CPU code smoke at cut sizes (2 batches, F 64, A 64): its alpha, ca, dJ, d01, RULE, OUTCOME and LINEOPT values are not readings; the bgprior_align PREDICT lines stay unscored

## Scored (theory dispatcher fork, job 20261214-033916_BGPRIOR_score_judgement_7e57, HEAD 123e08d)
SCORED: bgprior_align_mse_smoke | contract rev 5 L102, L144, L192 (CPU smoke of the align_mse command; U CHECK and SCALE CHECK are readouts on CPU); the bgprior_align_mse PREDICT lines name the GPU label, not this one | exit=0, ALIGN OK, BGPRIOR OK, PROVENANCE UNCHANGED (node/bgprior_align_mse_smoke.log L60-L64); 2 MSE states, wall 36 s (L58); SETS overlaps all 0 | not scorable | CPU code smoke at cut sizes (2 batches, F 64, A 64, cap pool 32): its alpha, ca, dJ, d01, RULE, OUTCOME, LINEOPT and a3b values are not readings; the bgprior_align_mse PREDICT lines stay unscored
- The SCALE CHECK differences (worst 2.6 at k100, 0.44 at k300; L24, L42) do not test the code path: draw_sets seeds torch.Generator(device=DEV), so CPU batches are not the GPU grid's batches (by inspection, bgprior_align.py L495-L502; the MSE cap pool is also cut). The SCALE CHECK gates first on the GPU.

## Scored (theory dispatcher fork, job 20261214-051021_BGPRIOR_score_judgement_5326, HEAD 79b225c)
Run bgprior_grid_ce_a2: CE, OH1 v4 arm 2, k = 60, 100, seed 5, 8 batches of 32 + 32, F 2048, unchanged bestgain_grid.py 109620eb; exit=0, BGPRIOR OK (node/bgprior_grid_ce_a2.log L35-L38). The grid script's own U CHECK stop is accepted by the contract's const-arm level (δ_u 6.2e-6, 3.1e-6 ≤ 1e-4; L33). PREDICT lines of 2026-12-01 (L104, L105), committed before the run.
SCORED: bgprior_grid_ce_a2 | L104 gbest_lo_k60 in [0.5, 1] | gbest_lo_k60 = 0.4 (node/bgprior_grid_ce_a2.log L29) | missed | the 2-SE union is [0.4, 0.7]; argmin 0.525, bracket [0.5, 0.55] (grid_ce_a2_wrap/gridcheck.out L8, L20), preliminary
SCORED: bgprior_grid_ce_a2 | L105 gbest_lo_k100 in [0.5, 1] | gbest_lo_k100 = 0.7 (node/bgprior_grid_ce_a2.log L31) | held | union [0.7, 1], argmin at the grid top g = 1 (gridcheck.out L15, L22), preliminary
MISS-ROUTED: bgprior_grid_ce_a2 | no task: the key is the lower end of the 2-SE union, not the best g; at k = 60 the argmin (0.525) and bracket are above 0.5, and g = 0.4 stays in the union (J(0.4) − J(0.525) = +1.6e-4, SE 9.4e-5) while 0.35 does not (+4.1e-4, SE 1.5e-4)
- Reading (R-H2b): "best g ≥ 0.5" is not resolved at k = 60 with these 8 batches; it is at k = 100. The contract's path condition (ii) (L50) is read with the BGPRIOR decision after bgprior_align; this run decides nothing alone.
- Scope: the grid's best g is the best under the design's scale and estimated cap (cap-set cells 75 of 152 at k = 60, 29 of 120 at k = 100; "left R or unclassified", THEORY.md §6). The printed J̄(0.1) − J̄(argmin) is selected on the scored set and stays a readout. No THEORY.md statement is contradicted (Theorem 4.10 gives no location of g°).

## Scored (theory dispatcher fork, job 20261214-054125_BGPRIOR_score_judgement_6cb6, HEAD ab317e5c)
Run bgprior_align: CE, OH1 v4 states a1 k = 60, 100, 300 and a2 k = 60, 100, seed 5, 8 batches, F 2048; exit=0, ALIGN OK, BGPRIOR OK, PROVENANCE UNCHANGED; U CHECK and SCALE CHECK yes at all 5 states. "node/log" below is node/bgprior_align.log. α here is ḡ_F·G̃⁺m⁻ (α < 0: the prior step is uphill). All readings preliminary, 1 seed. PREDICT lines of 2026-12-01 (L99-L103, L109-L114).
SCORED: bgprior_align | L99 alpha_a1_k100 in (-inf, 0] | alpha_a1_k100 = -1.20842, SE 0.052 (node/log L46) | held | resolved
SCORED: bgprior_align | L100 alpha_a1_k60 in (-inf, 0] | alpha_a1_k60 = -0.556515, SE 0.0638 (node/log L16) | held | resolved
SCORED: bgprior_align | L101 alpha_a2_k60 in [0, inf) | alpha_a2_k60 = 0.121933, SE 0.0279 (node/log L106) | held | resolved
SCORED: bgprior_align | L102 alpha_a2_k100 in [0, inf) | alpha_a2_k100 = -0.133575, SE 0.0253 (node/log L135) | missed | resolved negative (given 20% at L46)
SCORED: bgprior_align | L103 ca_a1_k100 in (-inf, 0] | ca_a1_k100 = -0.00055817 (node/log L65) | held | the key (median) holds; the L47 reading "c_a < 0 on >= 6/8 batches" does not: 4 of 8
SCORED: bgprior_align | L109 dJ_free_same_a1_k100 in (-inf, 0] | dJ_free_same_a1_k100 = +0.000349534, SE 0.000318 (node/log L66) | missed | unresolved (1.1 SE); |value| below delta_s 0.001757
SCORED: bgprior_align | L110 dJ_same_family_a1_k100 in (-inf, 0] | dJ_same_family_a1_k100 = -0.00108538, SE 0.000252 (node/log L68) | held | resolved (the g > 1 part)
SCORED: bgprior_align | L111 d01_05_a2_k60 in [0, inf) | d01_05_a2_k60 = 0.0143968, SE 0.000693 (node/log L129) | held | resolved
SCORED: bgprior_align | L112 d01_05_a2_k100 in [0, inf) | d01_05_a2_k100 = 0.0115195, SE 0.000721 (node/log L158) | held | resolved
SCORED: bgprior_align | L113 d01_10_a2_k60 in [0, inf) | d01_10_a2_k60 = 0.0139941, SE 0.000768 (node/log L130) | held | resolved
SCORED: bgprior_align | L114 d01_10_a2_k100 in [0, inf) | d01_10_a2_k100 = 0.0120972, SE 0.000741 (node/log L159) | held | resolved; 0.1 beaten at both arm-2 states (given 40% at L49)
MISS-ROUTED: bgprior_align alpha_a2_k100 | no new task: the two estimator causes of an uphill carried prior are the held requests C-R5 (the batches that built m⁻ against F) and C-R6 (transported prior against carried), closed/INDEX.md CR56, held until bgprior_align exists, which it now does; their read should include a2 k = 60 and 100, where α changes sign (+0.12, -0.13)
MISS-ROUTED: bgprior_align dJ_free_same_a1_k100 | no task: unresolved and within delta_s, so the contract's verdict at this state is (a) (node/log L72). free <= same-sign is exact on the fitting model (b's xsep sequences), not on F; the sign on F is read as fit noise of two coefficients (c_a < 0 on 4 of 8 batches) [reading, not tested]
- Reading (R-H2b): RULE is (a) at a1 k60, a1 k100, a2 k60, a2 k100 and indeterminate at a1 k300 (node/log L42, L72, L102, L131, L160); (b) at no CE state; CE outcome indeterminate (L162). The task decision waits for bgprior_align_mse; this run decides nothing alone.
- Scope: order-1 fits with R dropped and the kernel at θ, scored on F; several steps are capped at 0.999 ρ̂₃₂ ("left R or unclassified", THEORY.md §6). No THEORY.md statement is contradicted: Theorem 4.10 states no sign of α and no location of g°.

## Scored (theory dispatcher fork, job 20261214-073119_BGPRIOR_score_judgement_7fce, HEAD e7e4cd21)
Run bgprior_align_mse: MSE, OH1 v4 arm 1 states k = 100, 300, seed 5, 8 batches, F 2048; exit=0, ALIGN OK, BGPRIOR OK, PROVENANCE UNCHANGED; U CHECK and SCALE CHECK yes at both states (node/bgprior_align_mse.log L16, L34, L46, L64). "node/log" below is node/bgprior_align_mse.log. α = ḡ_F·G̃⁺m⁻ (α > 0: the prior step is downhill). All readings preliminary, 1 seed. PREDICT lines of 2026-12-01 (L106, L107, L115–L120) and of the rev 5 row (L223), committed before the run.
SCORED: bgprior_align_mse | L106 alpha_a1_k100 in [0, inf) | alpha_a1_k100 = 51.325, SE 1.53 (node/log L17) | held | resolved
SCORED: bgprior_align_mse | L107 alpha_a1_k300 in [0, inf) | alpha_a1_k300 = 1.33397, SE 0.0973 (node/log L47) | held | resolved
SCORED: bgprior_align_mse | L115 ca_a1_k100 in [0, inf) | ca_a1_k100 = 0.0159693 (node/log L36) | held | c_a < 0 on 0 of 8 batches
SCORED: bgprior_align_mse | L116 ca_a1_k300 in [0, inf) | ca_a1_k300 = 0.0156827 (node/log L66) | held | c_a < 0 on 0 of 8 batches
SCORED: bgprior_align_mse | L117 dJ_free_same_a1_k100 in [-0.09, 0.05] | dJ_free_same_a1_k100 = 0, SE 0 (node/log L37) | held | free = same-sign = family on all 8 batches (0 < c_b < c_a), so the contrast is identically 0
SCORED: bgprior_align_mse | L118 dJ_free_same_a1_k300 in [-0.003, 0.002] | dJ_free_same_a1_k300 = 0, SE 0 (node/log L67) | held | as k = 100
SCORED: bgprior_align_mse | L119 d01_05_a1_k100 in [0.64, 0.67] | d01_05_a1_k100 = 0.659625, SE 0.0303 (node/log L40) | held | near-readout (L121): reproduction, not counted in a tally
SCORED: bgprior_align_mse | L120 d01_10_a1_k100 in [0.47, 0.485] | d01_10_a1_k100 = 0.477396, SE 0.0485 (node/log L41) | held | known readout (L121): reproduction, not counted in a tally
SCORED: bgprior_align_mse | L223 a3b_opposite_sides in [0, 0] | a3b_opposite_sides = 0 (node/log L79) | held | V_b is resolved short or past at no state of either loss (node/log L78), so trigger (b) of A3 is not met
- Tally: 7 of 7 hypothesis lines held, no miss; the two reproduction lines also reproduce.
- Reading (R-H2b): RULE is (a) at both MSE states and 0.1 is beaten at both (node/log L43, L73, L75). With the CE run, (b) is supported at no state; (a) at a1 k60, a1 k100, a2 k60, a2 k100 (CE) and a1 k100, a1 k300 (MSE); CE a1 k300 is indeterminate. MSE is (a) at every resolved state, so the contract's condition for its part 3 (MSE arm 2) is met (contract L182); arm 2 at MSE is unread until it runs.
- Scope: order-1 fits with R dropped and the kernel at θ, scored on F; capped steps are at 0.999 ρ̂₃₂ ("left R or unclassified", THEORY.md §6). The prior is downhill on F at these two arm-1 states only; this says nothing about arm 2, about CE, or about more than one step. No THEORY.md statement is contradicted: Theorem 4.10 states no sign of α and no location of g°.

## Scored (theory dispatcher fork, job 20261214-111255_BGPRIOR_score_judgement_c907, HEAD d46ba3e6)
SCORED: bgprior_replay_mse_a2 | contract rev 5 L166 (pass marker REPLAY OK; L111 also names SAVE OK); no PREDICT line names this label | exit 0; REPLAY OK (10 held-out points k <= 100: worst relative difference held 0, per-step eta/eta*/rho 1.83e-15, differences > 1e-06: 0), SAVE OK 1 state (state_k100.pt md5 be7209b9048d634823271477ac972aa8, pools.pt md5 5a7cf68f87d6b37576c032066690fc9e), BGPRIOR OK, PROVENANCE UNCHANGED ($SCRATCH/hn_logs/node/bgprior_replay_mse_a2.log L28-L38, md5 bf0312eb6c398de2f9000c71679b6bdd) | held | 1 seed (5), MSE, preliminary; a replay, so no hypothesis is tested and nothing is tallied; the saved step at k=100 is capped, class U (L32: eta 0.097728 at rho^32 0.097826, "left R or unclassified"); arm 2's prior stays unread until bgprior_grid_mse_a2 and bgprior_align_mse_a2

## Scored (theory dispatcher fork, job 20261214-124750_BGPRIOR_score_judgement_3c3c, HEAD c312e0ef)
Run bgprior_grid_mse_a2: MSE, OH1 v4 arm 2 (fixed gain 0.1), state k = 100, seed 5, 8 batches, F 2048, unchanged bestgain_grid.py 109620eb; exit=0, BGPRIOR OK (node/bgprior_grid_mse_a2.log L35-L36, md5 7fda1468). U CHECK within the const-arm level (δ_u 3.7e-6 ≤ 1e-4; L31). One PREDICT line names the label (L227; L173 is its indented proposal), committed before the run.
SCORED: bgprior_grid_mse_a2 | L227 gbest_lo_k100 in [0.5, 1] | gbest_lo_k100 = 0.175 (node/bgprior_grid_mse_a2.log L29) | missed | resolved: 2-SE union [0.175, 0.25], argmin 0.2125, bracket [0.2, 0.225] (L30); g = 0.47 lies +0.115 (SE 0.026) above the argmin (grid_mse_a2_wrap/grid.log L20), preliminary
MISS-ROUTED: bgprior_grid_mse_a2 | new theory task (cause: estimator, the prior the arm carries): the prediction carried arm 1's shared-prior argmin (0.62) to arm 2's state, whose prior differs, and Theorem 4.10 places g° at one prior only; what sets 0.21 here against 0.62 there is read from the two grid jsons and bgprior_align_mse_a2's output
- Reading (R-H2b): at this state the per-step best g is below 0.5, so contract condition (ii) (L50: best g ≥ 0.5 and 0.1 beaten at both arms' own states) does not hold at MSE as read here; the BGPRIOR decision is taken after bgprior_align_mse_a2. J̄(0.1) − J̄(argmin) = +0.269 (L30) is selected on the scored set and stays a readout.
- Scope: the best g under the design's scale and estimated cap (cap-set cells 13 of 112; "left R or unclassified", THEORY.md §6), one state, one seed. No THEORY.md statement is contradicted (Theorem 4.10 gives no location of g°).
