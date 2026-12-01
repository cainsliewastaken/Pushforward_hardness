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
