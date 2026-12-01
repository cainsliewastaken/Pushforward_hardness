# DERIV rev 1.1: knowledge admin, round 1 (knowledge_admin:km2, fork of the calibrated knowledge master; brief from active_admin:am3, socket 1205759, 2026-11-30)

RULES_AT: 1a605cf HEAD: 05e58be FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md, md5 1e2ac07d273536cec236ba0910bc1835 (verified; committed f661d75)

Frame diff 1a605cf..HEAD: CHARTER +22, SWARM_SETUP +14 lines, read. Bearing on this audit: "The theory is the novel part: derive, don't recombine" (68c9b8f: the main line is a derivation of the accuracy-per-flop-optimal update; recombined optimizer steps are references or tests only); "Do not optimize for one problem" (every fact single-problem, labelled); "R is not the focus" (a rough R suffices unless R is the decision's object); owner answer L409 (5W weighting allowed as a labelled design choice); "Structural vs wording vs code" (wording findings carry, no round).

## RULINGS (BEST_STEP.md, verbatim, with line numbers; obeyed or not)
- L9 "There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: every truncation in S2/S3 is marked as a truncation of a design object, not the theory's step (contract L44, L48).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: "kernel at θ (not end-of-step, L22)" is marked [truncation] (L44); a partial sum as the update is an OWNER QUESTION only if S4 selects it (L58).
- L22 "the kernel is the one at the end of the step." — obeyed (L44 marks the deviation).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: S3 "No distributional model" (L51); 5W only as the owner's labelled design choice (L58, L409); Thm 7 shrinkage an OWNER QUESTION (L16, L58).
- L24 "a theoretical object that can't ever be computed. its just the guide for design decisions" — obeyed: Why question and S4 treat d_B as the reference; S4's output is "the update with its marks" (L54), a design object.
- L191 (§8) "Anything about more than one step or about the final loss." — obeyed: "Not claimed: optimality over a run (§8 L191) [open], tested only by measurement" (L55); refresh/horizon marked [model: amortised over L; §8 L191] (L37).
- L189 (§8) "The per-mode form of the expected residual for cross-entropy." — touched by S2 info on CE (Thm 5/5W pooled targets, not per-mode χ_k): obeyed as written; S2's tm4 text must keep the CE pooled target as a stand-in (theory row).

## R-H0p (whole contract): PASS
Each piece is restated in BEST_STEP terms: d_B (§7, Thm 10) is the reference, never computed (L2, L24); d_(1) and Φ₁ are order-1 truncations, marked (L39, L44); the per-flop optimum is a design object over a stated set (L52–55), not claimed as the theory's step or as optimal over a run; accuracy per flop is the charter's goal, not presented as a BEST_STEP theorem ("The theory has no flop count (§0–§8)", L17); stand-ins named (Ĝ⁺ estimators, χ̂, the transported prior); reference optimizers appear only "side by side" (L54); R enters only as an estimate (root test at K, r_lin; L36) and order k with R is [open] (L44). No theory object is offered as a design option; no end-loss claim as theory.

## R-H0b (first): PARTLY_MEASURED — quantity by quantity, and the contract's claims checked
| Quantity a stage needs | Source | Status | Contract's claim |
|---|---|---|---|
| Unit F, per-step cost of SOAP / Adam / Muon (S1, S4) | FL1, knowledge/soap/FACTS.md §FL1 (~L546): F = 150994944 flops, SOAP 4.14 F, Adam 3 F, Muon 3.44 F, matrix products only, elementwise excluded | a convention and computation, not a measurement | right (L19: "FL1, a convention not a measurement … F = 1.51e8 flops") |
| Cost of an order-k series pass, root test at K (S1 scale, R) | FL1 §4: series_flops(k) = [(1+2k)(1−ATT) + (k+1)(k+2)/2·ATT]·F; 72.0 F (k 24), 106.3 F (k 32); converts to flops ×F | derived (FL1) | not cited; S1 should cite FL1 §4 rather than re-derive |
| Cost of G-products, jvp (O4), NS-k / CG-k on G, Kronecker/SOAP basis, memory per parameter (S1 operator, memory) | none in FL1 or any fact; DSCOUT rev 2's costs (L19–23: D3/D4/D6 1.55–1.8× SOAP/step) are a contract's estimates, not facts; OH1 v4's parts (FL1 §5: jvp 3.0 F, pool 87.5 F, series_x 106.2 F, CE arm 1) are computed per-part costs of one design | not derived (S1's job), partly computed for OH1 v4 | L20 "DSCOUT rev 2 cost estimates" listed under R-H0b without the label "estimates (a contract), not facts" — WORDING W2 |
| Information vs operator split of SOAP's one-step shortfall (S2 weighting, S4 priorities) | F20 (1 seed, 2 CE states, preliminary; O at θ_150 undetermined in sign, corner c a stand-in, edge-bound) | measured, preliminary | **misquoted** (L21 "information share 0.954 at θ_150"): F20 L481 gives 0.954 in nats as the mean over θ_150 and θ_500; per state 0.983 (θ_150) and 0.872 (θ_500), in shares — WORDING W1 |
| Pooled gain along SOAP (S2 info, S3 χ̂) | F5 (CE 0.046–0.224, MSE 0.077–0.681; rate 0.02, 1 seed, a weight-basis stand-in, not χ_k; bias-exponent note FACTS L116), AF2 | measured, preliminary | cited "F5 (preliminary)" (L22): right, but carry "stand-in, rate 0.02, not Theorem 12's χ_k" — WORDING W3 |
| Error of the cheap R estimate (S1/S3 R) | F21 (estimate-relative, 1 seed, preliminary): CE k32 batch within [1/2, 2] of the order-32 reference at all 40 points; MSE along SOAP's step max 4.53; **MSE along the GN direction up to 75.84× (12 of 20 out), early states**; r_lin "excluded" | measured, preliminary, estimate-relative | **incomplete** (L22 "F21 (rough R, k32, within 2×)"): true on CE only; DERIV's operator line (O1/O2, NS-k/CG-k) produces exactly GN-type directions and M-op covers MSE — WORDING W4 (owner: R is not the focus, so not blocking) |
| Tuned Muon per step / equal flops (S4 side by side) | MF3, MF2 (3 seeds, single-problem; MF2 preliminary: CE lr_M 0.02/0.04 tie at the grid edge, MSE spread) | measured | cited "MF2 and MF3" (L22) without labels — WORDING W5 |
| D3 scale term (S2-scale, S3 η*, S5) | D3 rev 3.1, md5 f6142a70 (CONSOLIDATED ALL_FOUR_PASS, D3_active L127); not run; RUNS.md has no D3 row | not measured (planned) | right ("signed f6142a70"); the table names what D3 settles, not a result. Note rev 3.2 (babeda83, 17:17) exists after the signed one — WORDING W6: name which revision DERIV waits on |
| D4 5W information term (S2 info, S4, S5) | D4 rev 2, md5 0057e81c (ALL_FOUR_PASS, D4_active L54); rule at D4 L7: ≥ 20% at ≥ 2 of the 3 late states (k 300, 500, 550), k 150 report-only; not run | not measured (planned) | right (L64 matches D4 L7, L17 and "64 readings") |
| D6 prior error P and T* on CE (S2 info P, S3 horizon, S5) | D6 rev 4.3, md5 1f3b9b07 (ALL_FOUR_PASS, D6_active L100); MSE leg held for MSEgap; T* [first order] (D6 L23); not run | not measured (planned) | right ("signed 1f3b9b07", "on CE") |
| MSE info term under heterogeneous χ (S2/S3 MSE) | MSEgap rev 5.2, md5 090e6bf1 (ALL_FOUR_PASS); its question (rev 5.2 L2) is why gain=ppool ends at 11.35 / 10.63 × floor against 3.99 / 3.93 for gain=const on MSE (seeds 5, 6); its runs so far: RUNS L450–453, all aborted or stopped before training, no result | not measured | wording (L66 "whether the pooled object fails under heterogeneous χ"): heterogeneous χ is one candidate cause, not MSEgap's question; state its status "signed, no result yet (RUNS L450–453)" — WORDING W7 |
| Tuned references and shapes per problem (S1 shapes, S4, the §8 test) | BENCH2 rev 2 (638d3571, ALL_FOUR_PASS; wording carries 46deb81b, 518fcac2); data checked by km2 (CIFAR-100 50000/10000, FineWeb 749876657/2220835 tokens, KS_var (32, 850, 1024)); nothing run | not measured (planned) | right; add: FL1's F is the yardstick bench's only; each BENCH2 problem needs its own F (FL1 "Single-problem") — WORDING W8 |
| Two M-op reference points (S3-op, S4) | D1 rev 2, md5 71156bec (ALL_FOUR_PASS, D1_active L74; CARRIED for knowledge from km2's PASS on a2a132ad); six Muon states verified by km2 (md5s match, P6 lrgrid, s5 end/floor 1.2038 = MF3's cell); not run | not measured (planned) | right (L68, L70; "different trajectories" label kept) |
| cos²_G against cost for Ĝ⁺ estimators (M-op) | none | not measured | right ("missing: M-op", L69; "No fact gives an error-versus-cost curve for any estimator of G⁺", L23) |
No table entry presents a not-yet-run task's result as measured. Two quoted facts are misquoted or incomplete (F20, F21); under the owner's "Structural vs wording" rule these are numbers and labels restated from their source, so WORDING, but the F20 one recurs (it was W3 in D6 round 1) and should be fixed at the source line.

Flop facts and S1: no citation of the removed knowledge/flops/ path anywhere in the contract (checked). S1's convention (L33 "Cost per step in F (FL1: matrix products only)") agrees with FL1 §2 (elementwise optimizer arithmetic and evaluation excluded). What S1 needs that FL1 does not give: the cost of a G-product (Ψ and Ψᵀ products, per reading r), of O4's jvp, of NS-k and CG-k on G, of the Kronecker basis refresh per tensor shape, and memory per parameter; these are "not derived" until S1 derives them, in FL1's convention and units, citing FL1 §3–§5 for the parts already computed (OH1 v4: jvp 3.0 F, series_x 106.2 F, pool 87.5 F). FL1 §6: the a1s1b_red.py counter (used by F18/F20's logged flop totals) is not this convention (about 4.9× high at K 32); S1 must not take costs from F18/F20 totals.

## Other items
- **R-H0b+: N/A at this stage, with one flag.** DERIV runs nothing; its estimators are compared with measurements in S5 (L57) and in D3/D4/D6/D1/M-op. Where facts exist they bound S3's inputs: F5/AF2 for χ̂'s range, F21 for the R estimate's error (CE within 2×, MSE-GN up to 75.84×), F9 (ηpλ max 0.015–4.04 CE, 1.0–29.2 MSE; diagonal model that failed validation) for any diagonal-operator stability claim, F20 for the information/operator ordering (O at θ_150 undetermined in sign). S3 should cite these when it states an estimator's error. Flag for am3 (R-H00, not on my row): the precision line (L7) reads DSCOUT L21 as "candidates differ by about 1.5–2× in cost per step"; DSCOUT rev 2 L21–23 gives D3, D4 and D6 each at 1.55–1.8× **SOAP's** cost per step, so the candidates differ from each other by at most about 1.16× in cost, not 1.5–2×. A ranking "correct to a factor of 1.5" may not separate them; this bears on the decision's precision (R-H00, active/theory) — STRUCTURAL for am3's row, not a hard item on mine.
- **R-H2: PASS.** No estimate of R is called R; the R estimate is "root test at K, r_lin" (L36); order k with R is [open] (L44). WORDING W4 above (F21's MSE-GN figure) and: r_lin carries F21's "excluded" label (closed/SUMMARY L24).
- **R-H11: PASS with WORDING.** Single-problem stated globally (L3, L408); F20 labelled preliminary; F5 preliminary; MF2 (preliminary), F21 (estimate-relative, 1 seed) unlabelled — W4, W5.
- **R-H12: N/A** (no run; S1's counts must cite code file:line and md5s, as FL1 does — W9).
- **R-H14: PASS.** New item; it builds on OH1 (on hold), P3/MEMORY_GAIN, DSCOUT and D1/D3/D4/D6 with new content (a cost model and joint excess); no return of a closed item; MSEgap's open MSE question is respected (S2/S3 for MSE wait on it, L66).
- **R-S1: PASS.** "mode" not misused; G is the GN matrix, not "curvature"; weight-basis quantities named as such where used.
- **R-S2: PASS.** No ranking language; "side by side" (L54).

## WORDING (for the proposer; no round)
W1 F20 is 0.954 in nats as the two-state mean (per state 0.983, 0.872 in shares), not "at θ_150". W2 label DSCOUT rev 2's costs as a contract's estimates, not facts. W3 F5: "stand-in, rate 0.02, not Theorem 12's χ_k". W4 F21: "CE k32 within 2×; MSE along the GN direction up to 75.84× early (estimate-relative, 1 seed)"; r_lin "excluded". W5 MF2 preliminary (CE lr_M tie at the grid edge; MSE spread), MF3 single-problem. W6 name the D3 revision waited on (signed f6142a70; rev 3.2 babeda83 exists). W7 MSEgap's question and status (no result yet; RUNS L450–453). W8 FL1's F is the yardstick bench's; each BENCH2 problem needs its own F. W9 S1 cites FL1 §3–§5 for computed parts and code file:line + md5 for each new count.
For am3 (not my row): the L7 precision reading of DSCOUT L21 (see R-H0b+).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Matrix products only. Elementwise optimizer arithmetic and the held-out evaluation are not counted
DECISION: which update the next design contract implements
R-H0b: PARTLY_MEASURED
SIGN gate=DERIV role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0b
ROW: PASS
SIGN gate=DERIV role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## rev 1.2 (851286e3…) — knowledge_admin:km2, delta round (brief from am3, socket 1205759)

RULINGS: (BEST_STEP.md, verbatim; touched by rev 1.2)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: S4's objective is labelled "[truncation: order 1 outside O5's line scale; kernel at θ], never the target"; a partial sum as the update stays an OWNER QUESTION.
- L22 (§1): "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." Obeyed: S2 marks "kernel at θ (not end-of-step, L22)" as a truncation.
- L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: S3 "No distributional model"; 5W used as the owner-approved design weighting (CHARTER L409); Thm 7 an OWNER QUESTION.
- L24 (§1): "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"." Obeyed (why question).
- L189 (§8): "The per-mode form of the expected residual for cross-entropy." Obeyed: "CE: weight-space per-tensor information term only (per-mode CE not proved, L189)".
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: "Not claimed: optimality over a run (§8 L191) [open]"; L and T carry [model; §8 L191].

RULES_AT: 1a605cf HEAD: 059c047 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1722_active-admin_DERIV-perflop-update-rev1.2.md md5 851286e319c7d36082c23398ee4d2410 (verified)

Frame diff read: CHARTER +23 (incl. L402 structural vs wording, L408 single-problem, L422 derive-don't-recombine), SWARM_SETUP +14 (pipeline, structural vs wording, run plans, one login node). Nothing changes the knowledge checks below.

- **R-H0p: PASS** on the whole rev 1.2. d_B is the reference, d_GN and d_(k) stand-ins ("d_GN = −G⁺x̄ and d_(k) are stand-ins (DESIGN O1, §1)"); S4 objective a labelled truncation; CE only, "MSE is [open] until MSEgap is scored"; no end-loss claim; reference optimizers "side by side ... (no bar)"; the cap "η_c = min(η̂, ρ̂(u)), ρ̂ a rough R estimate (CHARTER L401, factor 2)".

### S3's measured plug-ins (R-H0b, R-H0b+, R-H11, R-H12)
S3 text: "χ̂ variance and lag (Thm 3) [...] with measured plug-ins (N̂_eff CE late median 203, T*), labelled, not the missed OH1v4 predictions." These are the only measured values S3 names.

| value in rev 1.2 | source found | label the source carries | status |
|---|---|---|---|
| N̂_eff CE late median 203 | OH1v4 arm 1 (gain=ppool, our design), CE, seed 5 only: `$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s5_a1.json` (md5 9827064c9ab612698a0f51db3d497da9; RUNS L370), field gain[Neff], k ≥ 300; SCORED oh1v4_ce_a1_s5_Neff (OH1v4_theory.md L222: "late median 203 (q10 49, q90 923)"). Recomputed by me: median 203.1, q10 49.4, q90 922.6 over 6020 tensor-steps, k ≥ 300. Not a knowledge fact. | json schema: "N_eff, kap_u, chi^ and pi1 are ESTIMATES (plug-in), never the theory's quantities"; 1 seed; our design's trajectory, not SOAP's; single-problem | traceable as an observation; **unlabelled in the contract**; **other seeds differ**: s6 125.0 (ce_s6_a1.json md5 63248db7…), s7 161.1 (ce_s7_a1.json md5 b9d3ca82…), same field and window, recomputed by me |
| T* (no value given) | same files, gain[Tstar] / gain[T]: late (k ≥ 300) median T* 56.2 (s5), T 56 / 57 / 61 (s5 / s6 / s7); T ≥ 150 on 12% of tensor-steps (s5; SCORED oh1v4_ce_a1_s5_T, OH1v4_theory.md L221) | estimate (plug-in), 1 run per seed, our design's trajectory | **no number in the contract**: not traceable as written (R-H12) |

What N̂_eff is: the logged plug-in v̂/v_pool (MEMORY_GAIN Thm 3's effective number of independent directions carrying the pooled reading's variance, per tensor), read along OH1v4 arm 1's own trajectory (gain=ppool, transported prior). The source supports "OH1v4 arm-1 CE late median, seed 5, plug-in estimate". It does not support an unqualified "measured N̂_eff" for SOAP-basis memory in general.

- **R-H0b: PARTLY_MEASURED.** N̂_eff and T* exist as logged plug-in estimates along OH1v4 arm 1 (3 seeds, CE); no knowledge fact holds them; the rest of the table (D3, D4, D6, MSEgap, BENCH2, D1, M-op missing) is stated correctly (D3 "rev 3.1 f6142a70; rev 3.3 under audit"; MSEgap "no result yet, RUNS L450–453 stopped"; MSEgap's 11.35/10.63 vs 3.99/3.93 match the OH1v4 MSE rows).
- **R-H0b+: FAIL.** The contract plugs in the seed-5 value 203 with no stated error, while the same estimator at seeds 6 and 7 gives 125.0 and 161.1 (−38% and −21% from 203). Both differences exceed the 15% precision the contract now sets, so the plug-in's spread is a mismatch beyond its (unstated) error. S3's χ̂ error terms that scale with 1/N̂_eff (b_alt = 2/(T·N_eff)) move by up to 1.6× across seeds. T* is named with no value.
- **R-H11: FAIL.** "measured plug-ins (...), labelled" with no label given: a 1-run-per-seed estimate from our own design's trajectory is cited without "seed 5, OH1v4 arm 1, plug-in estimate, single-problem".
- **R-H12: FAIL (T*).** T* has no value or source in the contract; N̂_eff has no path or md5 in the contract (traceable only by search).
- **R-H2: PASS.** N̂_eff carries a hat (an estimate); no estimate is called the theory's quantity. (Whether S3 needs the error of N̂_eff against 15% is R-H2a, theory row: flagged to tm4.)

### The 15% precision (change 4; flag for am3's R-H00, not decided here)
- The facts: FL1 (knowledge/soap/FACTS.md, L546+) gives exact per-step counts only for SOAP 4.14 F, Adam 3 F, Muon 3.44 F and OH1 v4 (~250 / ~1080 F). D3, D4, D6's 1.55–1.8× SOAP are DSCOUT rev 2 estimates (contract numbers, "a contract's estimates", as rev 1.2 now says), and DSCOUT stated its cost precision as ±50%. Their mutual differences are ≤ 1.16× (≤ 16%).
- So a 15% resolution sits at the edge of the candidates' cost differences, and those differences are themselves inside the ±50% error of the estimates they come from. Until S1's exact counts replace DSCOUT's estimates, the cost side cannot separate D3/D4/D6 at 15%; the rev 1.2 tie rule ("closer than that are ties ... decided by memory per parameter") covers the outcome. The precision is consistent with the facts once S1 is merged; before that it is not testable on cost. Flag only.

### Round-1 WORDING W1–W9 against the diff
All applied (quotes in rev 1.2): F20 "0.954 in nats is the two-state mean (0.983 at θ_150, 0.872 at θ_500 as shares); 1 seed, preliminary"; F21 "CE k32 is within 2× ...; along the GN direction on MSE it is up to 75.84× early (estimate-relative, 1 seed); r_lin is "excluded""; "DSCOUT rev 2's costs are a contract's estimates, not facts"; F5 "a pooled weight-basis stand-in, rate 0.02, not Thm 12's χ_k; 1 seed"; "MF3 (3 seeds); MF2 preliminary"; D3 "(signed rev 3.1 f6142a70; rev 3.3 under audit)"; MSEgap "(rev 5.2; no result yet, RUNS L450–453 stopped)"; "each BENCH2 problem has its own F"; S1 "citing code file:line and md5s as FL1 does" and "Do not reuse the F18/F20 totals (that counter runs ~4.9× high)".

### Rest of the row (changed items)
- **R-H14: PASS** (no move proposed). **R-S1: PASS** (weight-space per tensor for CE; "modes" not used for weight-basis directions). **R-S2: PASS** ("side by side ... (no bar)").
- New WORDING: W10 the D4 row's quote "≥ 20% of A2's decrease at ≥ 2 of 3 late states with paired SE ≤ ⅓ of the difference" (D4 rev 2 L7) is a paraphrase in quotation marks, not verbatim (D4 L7: "A3's paired mean one-step decrease exceeds A2's by ≥ 20% of A2's, with paired SE ≤ ⅓ of the difference"); quote it exactly or drop the quotation marks.

### Required fixes (BLOCK)
1. STRUCTURAL (R-H0b+): S3's N̂_eff plug-in is the seed-5 value of a quantity whose three seeds give 125.0 / 161.1 / 203.1 (OH1v4 arm 1, CE, k ≥ 300). State the three-seed values (or a range) and carry their spread into S3's χ̂ error, or state why seed 5 alone suffices against the 15% precision.
2. WORDING (R-H11/R-H12): label each plug-in where cited: "plug-in estimate (MEMORY_GAIN Thm 3), OH1v4 arm 1 (gain=ppool, our design's trajectory), CE, k ≥ 300, 1 run per seed, single-problem", with the json paths and md5s (ce_s{5,6,7}_a1.json: 9827064c…, 63248db7…, b9d3ca82…) or RUNS L370–379; give T*'s value (late median T* 56 / T 56–61 across seeds; T ≥ 150 on 12% at s5) and its source (SCORED oh1v4_ce_a1_s5_T, OH1v4_theory.md L221).
3. WORDING: W10 (D4 quote).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Matrix products only. Elementwise optimizer arithmetic and the held-out evaluation are not counted
DECISION: which update the next design contract implements
R-H0b: PARTLY_MEASURED
SIGN gate=DERIV role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=851286e319c7d36082c23398ee4d2410 items=R-H0b
ROW: BLOCK
SIGN gate=DERIV role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km2 contract_md5=851286e319c7d36082c23398ee4d2410 items=R-H0b+,R-H11,R-H12

## rev 1.3 (edf98b65…) — knowledge row, delta round (knowledge_admin:km2, fork; brief from am3, socket 1205759)

RULINGS:
- BEST_STEP L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: S2/S4 carry [truncation: order 1, kernel at θ] marks; the objective is "labelled … never the target"; the cap is η_c = min(η̂, ρ̂), the edge of R by a rough estimate.
- BEST_STEP L22 "the kernel is the one at the end of the step" — obeyed as a stated truncation ("kernel at θ (not end-of-step, L22)").
- BEST_STEP L189 "The per-mode form of the expected residual for cross-entropy." — obeyed: "CE: weight-space per-tensor information term only (L189)".
- BEST_STEP L191 "Anything about more than one step or about the final loss." — obeyed: S2/S4/S5 are one-step; no end-loss claim.
RULES_AT: 1a605cf HEAD: 9b6d531 FRAME_DIFF: read (CHARTER +24, SWARM_SETUP +14 since 1a605cf; owner rules on one pass per directory, the active pipeline, login GPUs, "derive, don't recombine", cheaper calibration; none changes this verdict)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1730_active-admin_DERIV-perflop-update-rev1.3.md, md5 edf98b6592e6c78b0265f8d111da7f4b (verified)

- R-H0p (whole rev 1.3): PASS. S2 is now stated at the step's own scale η_c ("The scale is the rule η_c = min(η̂, ρ̂), not a fourth term"); cap-set steps "may have left R and are classified, never called inside R (CHARTER L390, L397)"; S4's objective "labelled [truncation …], never the target"; CE only (MSE waits on MSEgap). No reference optimizer as a bar.
- Fix 1 (STRUCTURAL, R-H0b+): FIXED. Rev 1.3 L59: "N̂_eff late median 203.1 / 125.0 / 161.1 (s5 / s6 / s7). S3's 1/N̂_eff terms (b_alt = 2/(T·N̂_eff)) are carried over the range 125–203, a factor of 1.6". Recomputed from ce_s{5,6,7}_a1.json, gain field Neff, k ≥ 300, finite values: 203.1 / 125.0 / 161.1 (6020 tensor-steps each). md5s 9827064c… / 63248db7… / b9d3ca82… match the files. No downstream number uses 203 alone (grep: L59, L110 only).
- Fix 2 (R-H12): FIXED. L60: "T* late median 56.2 (s5), with T 56 / 57 / 61; T ≥ 150 on 12% of tensor-steps (s5)". Recomputed: Tstar median 56.2 / 56.7 / 61.1, T median 56 / 57 / 61, T ≥ 150 fraction 0.124 / 0.083 / 0.132 (s5/s6/s7). Matches; SCORED lines OH1v4_theory.md L221–222 exist; RUNS L370–379 hold the a1 rows.
- Fix 3 (R-H11 labels): FIXED. L61: "plug-in estimate (MEMORY_GAIN Thm 3), OH1v4 arm 1 (gain=ppool, our design's trajectory), CE, k ≥ 300, 1 run per seed, single-problem; an observation, not a knowledge fact".
- W10: FIXED. The D4 row now quotes D4 rev 2 L7 verbatim ("open stage 2 iff at ≥ 2 of the 3 late states (k = 300, 500, 550) A3's paired mean one-step decrease exceeds A2's by ≥ 20% of A2's, with paired SE ≤ ⅓ of the difference"); checked against the file.
- ±50% point: FIXED. L13: "Cost cannot separate D3, D4 and D6 at 15% until S1's exact counts exist, because DSCOUT's costs are ±50% estimates (km2)."
- New, WORDING only (non-blocking): W11 give T* for s6/s7 too (56.7 / 61.1) beside s5's 56.2, as for N̂_eff; W12 (for tm4) "PERFLOP stage-3 audit finding" (δ(D₁cos²) − δI − δX) cites theory/PERFLOP.md, whose stage 3 is "Held, not merged" with a failed sub-audit (PERFLOP L13); label it so until merged.
- R-H0b: PARTLY_MEASURED (unchanged: S3's plug-ins are observations from our design's runs; M-op and the per-piece costs are not measured).
- R-H2: PASS (ρ̂ "rough R estimate", cap-set classified). R-H11: PASS. R-H12: PASS (sources with md5s and RUNS/SCORED lines). R-H14: PASS. R-S1: PASS. R-S2: PASS.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Matrix products only. Elementwise optimizer arithmetic and the held-out evaluation are not counted
DECISION: which update the next design contract implements
R-H0b: PARTLY_MEASURED
SIGN gate=DERIV role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=edf98b6592e6c78b0265f8d111da7f4b items=R-H0b
ROW: PASS
SIGN gate=DERIV role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=edf98b6592e6c78b0265f8d111da7f4b items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
