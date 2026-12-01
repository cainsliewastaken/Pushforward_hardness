# DERIV rev 1.1 — theory admin, full first round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json at 2874501). Contract read in full, md5 verified. Stage submissions of tm4's DERIVING fork (theory/inbox/2026-11-30_1715_…stage1-objective.md, _1725_…stage2-information.md) read only to check the contract's stage descriptions; they are not audited here (their own independent audit precedes any merge).
**Evaluator separation:** S2's text (contract L39–44) is tm4-sourced (tm4's pre-check of rev 1). This round is a separate tm4 fork and re-derived S2 from BEST_STEP Thms 9–10, MEMORY_GAIN Lemma 0(ii)/Thm 5/5W §3(b), DESIGN M2/O1/O3/O4, ESTIMATORS E10/E11, without relying on the pre-check (precedent: ESTIMATORS E11, "checked by a separate tm fork"). Two of the structural findings below are in that tm4-sourced text.
RULES_AT: 1708912 HEAD: 05e58be FRAME_DIFF: read (CHARTER appendix: one login node; login-GPU class; D6 rev 4 / no drop for drafting; tm4 pre-checks theory statements; structural changes after a pass; L422 "The theory is the novel part: derive, don't recombine"; SWARM_SETUP §0c matching lines — none changes the theory row's items; L422 is applied below)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md md5 1e2ac07d273536cec236ba0910bc1835
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh: memory (gain target and estimator, the transported prior), operator (estimator of G⁺, DESIGN O1/O2), scale (O4, or O5 at order k), and the R estimate.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed for the theory's object (d_B is the reference, L3); S2 drops R as a labelled truncation, but S4 reads S2's R-dropped scale term as a decrease with no cap rule: finding S2 below.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: order 1 and kernel at θ labelled truncations (L44); the OWNER QUESTION list (L58) covers a partial sum as the update.
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — obeyed as labelled ("kernel at θ (not end-of-step, L22)", L44).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: S3 "No distributional model" (L51); Thm 7 and weighting beyond 5W raised as OWNER QUESTION (L58); 5W allowed by the owner (CHARTER L409).
- L24: "a theoretical object that can't ever be computed. its just the guide for design decisions" — obeyed (L2).
- §8 L189: "The per-mode form of the expected residual for cross-entropy." — to keep: the CE information term stays in weight space / per tensor (stage-2 submission §4 does so; the contract does not say it — W8).
- §8 L191: "Anything about more than one step or about the final loss." — obeyed: S4 "Not claimed: optimality over a run (§8 L191)" (L55); amortisation [model] (L37).

## R-H0p (premise), on the whole contract
- **Why line / decision (L2, L6):** a per-flop optimum of the one-step expected decrease over estimators of d_B's pieces. One-step, given 𝓘 (Thms 9–10): a theory-posable object (L191 respected). Designs name the DERIV statement they derive from; recombined steps are references only — matches CHARTER L422 items (1)–(2). Allowed.
- **S0, S1:** citations; a flop count [exact as a count] with amortisation [model]. Allowed.
- **S2 re-derived (tm4-sourced text).** Write the step d̂ = −Aŝ with A = η̂Ĝ⁺ predictable, the estimate x̂ = m⁻ + gν (m⁻ the predictable prior, g the gain), B = G⁺, x the true full-data gradient, (H1) x ∈ range(G). Then exactly (DESIGN O3; pointwise):
  Φ₁(d̂) − Φ₁(−Bx) = ½(x̂−x)ᵀAGA(x̂−x) + ½xᵀ(A−B)G(A−B)x + (x̂−x)ᵀAG(A−B)x.
  The first term is the information term in the step's metric W = η̂²Ĝ⁺GĜ⁺; given 𝓘_{t−1} its expectation is MEMORY_GAIN 5W §3(b)'s form, which for Ĝ ≠ G is NOT tr(WP)/tr(WS) (5W L201: "the operator error couples to x̃"). The second is the operator(+scale) term **at the true gradient x**: with u_op = −Ĝ⁺x it equals E11 item 1 plus ½(η̂ − η*(u_op))²u_opᵀGu_op. The third (cross) term has expectation (g−1)𝔼[x̃ᵀM(m⁻+x̃)] with M = AG(A−B) (ξ drops out, mean zero given targets and 𝓘_{t−1}, M3): non-zero whenever Ĝ ≠ G, for any prior, and its sign is not fixed (stage-1 submission Prop. 1.3: "interaction"). Transport enters only through P = 𝔼[x̃x̃ᵀ] (bias included) — that part of the pre-check text stands. Conditioning "given 𝓘_{t−1}, over the batch draw and targets (Thm 9 per batch; Thm 10.2's average)" — correct (tower property as in Thm 10.2's proof).
- **S1 STRUCTURAL (R-H0p/R-H1): S2's "operator: O3/E11" is not defined at a common gradient, and its "info: Lemma 0(ii)/Thm 5/5W" is not in the step's metric.** As written (L40–41), E11 can be read with u = −Ĝ⁺x̂ (the step's own direction) against d_GN = −G⁺x; then 1 − cos²_G(u, d_GN) contains the information error too — the confound this role found in D1 rev 1.1 (D1_theory.md S1) — and S2's sum "info + operator + scale + cross" double-counts information. S4 sets each piece's marginal value from these terms (L53), so the decision rule's pieces are undefined. The M-op row (L69) inherits it: "cos²_G (E11) against cost … of G⁺" must apply each Ĝ⁺ to the same gradient as its reference. Fix (replace L40–41 and the M-op row's quantity): "info: ½𝔼(x̂−x)ᵀW(x̂−x) with W = η̂²Ĝ⁺GĜ⁺, in MEMORY_GAIN 5W §3(b)'s form (P = 𝔼x̃x̃ᵀ of the transported prior, bias included) [exact, second moments, predictable g, η̂, Ĝ]; operator(+scale): E11 at the true gradient, u_op = −Ĝ⁺x against d_GN = −G⁺x, plus ½(η̂−η*(u_op))²u_opᵀGu_op [exact for Φ₁; (H1)–(H3)]; cross: 𝔼(x̂−x)ᵀAG(A−B)x [exact identity; sign not fixed; zero only if Ĝ = G; measured or bounded, never dropped] — stage-1 Prop. 1.3." M-op: "cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) with the same ḡ (and E9 projection) for every estimator at a state".
- **S2 STRUCTURAL (R-H0p/R-H2; ESTIMATORS E10 "For contracts"): S4 maximises an R-dropped Φ₁ decrease with no cap rule.** S2's marks say "R dropped" (L44) and S4 maximises "Φ₁ decrease of d_(1) minus the S2 excess" (L52). E10: "Quantities computed with R dropped … are read as properties of the model, not as loss decreases, wherever η* ≥ ρ(u)". The cap binds often where it matters: OH1 v4 MSE T6 bind32 0.91–0.93 at k ≤ 100 (FL1 PCx-A logs; OH1v4MSE_theory.md SCORED lines), CE 0.03–0.27 early. A ranking by uncapped Φ₁ there can be off by far more than the stated factor 1.5. The cap is the target's (L9, CHARTER L386), not a design option, so the objective must state it. Fix (add to S2's scale item and to S4): "scale term at the capped scale η_c = min(η̂, ρ̂(u)), ρ̂ a rough R estimate (CHARTER L401, factor 2): ½(η_c − η*)²uᵀGu [exact for Φ₁]; where η* ≥ ρ̂ the Φ₁ value at η* is not a decrease and is not used; S5 checks Φ₁ against the real loss at cap-set steps (D3's cap-set states)". Rough R suffices; no exact R is asked.
- **S3 STRUCTURAL (R-H7): S4's MSE update rests on the open MSEgap miss without a hold.** The table (L66) routes MSE's information term to MSEgap, whose arms are unscored (msegap_A_s5 / msegap_B_s5 stopped, MSEgap_theory.md L824, L832; reruns pending), and whose object (Thm 5's pooled gain under heterogeneous χ on MSE; OH1v4MSE_theory.md R-H2b, cause (2) open) is the gain S3/S4 would choose among. S4 (L52–54) is stated for both losses with no hold. Precedent: D6 rev 4.3 held its MSE leg for the same reason (D6_theory.md L313–357). Fix: "S4's MSE update (and any S3 MSE gain choice) waits for MSEgap's arms scored with their R-H2b diagnosis; until then S4 is stated for CE, MSE [open]".
- Other readings: S4 stationarity "equal marginal decrease per flop across pieces, equal to the achieved D/C [exact given S1–S3, continuous choices]" — correct for maximising a ratio D(x)/C(x) with differentiable D, linear-in-pieces C (first-order condition ∂D/∂c_i = D/C); with discrete choices a finite search (stated). Allowed. "predicted decrease per flop next to SOAP's, Adam's and Muon's, side by side" — no bar (charter §1). Allowed. No Gaussian, trust level, damping, fraction or partial-sum-as-result.

## R-H0 — PASS. Decision (L5–9), Needed? (L11–25), Lookups (L75–79) present. R-H0a's "Given" list correct; one omission (W5: TOOLS T1).
## R-H0a — PARTLY_ANSWERED. Already given: the objective (Thms 9, 10.1–10.2); the order-1 excess of any step (O3), of a scaled direction (E11, exact), the scale (O4); the information target and its excess for a predictable gain (MEMORY_GAIN Lemma 0(ii), Thm 5, 5W (a)–(b), 5W §3(b) for Ĝ ≠ G); the gain estimator's error at first order (Thm 3(ii)–(iv)); the per-step settings' optimality condition (TOOLS T1 items 1–3); ς̂² (E1). Not given: a cost model; the cross (interaction) term's size for a stand-in prior; the operator error-vs-cost curve; any per-flop optimum. The contract's L12–17 match.

## Prediction (theory admin; per stage: mark at the end, outcome)
- S0: merged as citations [exact] (90%).
- S1: [exact as a count] + [model: amortised over L, T] (90%); open: per-sequence gradient cost and memory at LLM shapes (70% stays [open]).
- S2: ends [exact for Φ₁ with predictable η̂, g, Ĝ; truncation: order 1, R dropped (or capped per S2-fix), kernel at θ, CE loss to order 2] (80%); cross term [open as a sign], measured (85%); order k with R stays [open] beyond O5's line result (95%).
- S3: ς̂² [exact]; gain error [truncation: first order]; η* ratio bias [open] (85%); the operator term has no closed form for Kronecker/diagonal Ĝ⁺ (M-op measured) (90%); for NS-k / CG-k on G the per-eigenvalue residual is exact ((1−λx)^{2^k}, DESIGN O2.5–6) but its G-weighted size needs the spectrum (measured) (80%).
- S4: a stationarity condition plus closed forms for single pieces only — e.g. data per step b* = √(r c₀) under H_aff (stage-2 Thm 2.1) — not a closed-form joint optimum (75%); the update is stated for CE with MSE [open] (if S3-fix) (80%).
- Open at the end (≥ 5, 80%): the cross term X for SOAP-basis memory; the M-op curve; η* ratio bias; r_k (or pooled r) and κ_u per tensor; N_eff (measured CE late median 203, OH1v4_theory); the cap-binding frequency per loss; the order-k gain.
- S5 [fact-based]: S2's predicted one-step decrease within factor 1.5 of the measured decrease (D3 rev 3.2 / D4 / D6 readouts) at ≥ 2 of 3 CE states: 55%; worse at cap-set states (60%).

## Row
- R-H00 — PASS: decision named (the next design contract's update); precision factor 1.5 (W3: its justification misreads DSCOUT); effort large, stated; stop stated.
- R-H1 — FAIL (S1): the operator and information terms are not defined as distinct objects (operator at a common gradient; information in the step's metric). Otherwise stand-ins named (d_(1) vs d_GN — W2; kernel at θ; Φ₁).
- R-H1b — PASS (N/A for DERIV): no code in DERIV; S5's measurements run under their own contracts with their own traces (D3: D3_theory.md L203–239; D6, D4: at their code audits); M-op's code is traced at its contract, including the common-gradient rule of S1.
- R-H2 — FAIL (S2): the cap rule for S4's objective (E10 "For contracts"). R estimates are labelled rough (L36) — fine.
- R-H2a — PASS: each estimator's error against the decision's precision is S3's job (L46–51); η* bias [open] stated.
- R-H3 — PASS with S2's fix: every truncation stated with its parameter (order k, K, L, T, kernel at θ, CE order 2); the S4 update optimises a truncation and is validated by S5 before use (L57) — "an explanation is validated against measurement before anything is built on it".
- R-H6 — PASS: each stage cites its statement; CHARTER L422 item (2) built in (L6).
- R-H7 — FAIL (S3): MSE leg of S4 without a hold on the open MSEgap miss. Checked the other open items: OH1v4 CE T*/N_eff misses (routed to OH1v5) — S3 uses Thm 3's formulas with measured plug-ins, not the missed predictions (W6); p7r5_item2 (rho_of overflow; x outside range(G_lag), why-task 2026-11-30_1606) — bears on S1's R row and M-op's lagged estimators (W4); D3 C1 (rev 3.2 pending) — D3 readouts used only from rev 3.2 (W4); D6's MSE hold — the D6 row is CE only (L65), consistent.
- R-H8 — PASS: prediction above, numbers, labelled theory vs fact-based.
- R-H11 — PASS: single-problem facts labelled (L3); preliminary facts labelled (L21–22).
- R-H14 — PASS: new item; no move.

## WORDING (non-blocking; apply with the next structural revision)
- W1 (L39): "d̂ = −η̂·Ĝ⁺(m + ĝν)" → "d̂ = −η̂·Ĝ⁺(m⁻ + gν), m⁻ the predictable (transported) prior, g the gain" (ĝ is the batch gradient elsewhere, DESIGN M3).
- W2 (L39): "excess over d_(1)" with R dropped is over d_GN(x̄) = −G⁺x̄ (= d_(1) only when in R, DESIGN O1); for an 𝓘_t-measurable rule it differs from the excess over −G⁺x by a rule-independent constant ½𝔼(x−x̄)ᵀG⁺(x−x̄) (stage-1 Prop. 1.4's cross-term argument).
- W3 (L7): DSCOUT rev 2 L21–23 gives D3, D4, D6 each 1.55–1.8× SOAP per step; they do not "differ by about 1.5–2×". Write: "factor 1.5: candidates whose predicted decreases per flop differ by less are ties for the next contract".
- W4 (L63, L69): D3 row → "D3 rev 3.2 (pending; rev 3.1's C1, D3_theory.md L203–239)"; M-op and S1's R row cite the p7r5_item2 why-task (normalise u before the root test; project x onto range(G) for lagged Ĝ, E9/E11 (H1)).
- W5 (L12–16): add TOOLS T1 items 1–3 to the "Given" list (per-step settings' optimality condition).
- W6 (L48): S3's gain error uses measured plug-ins (N̂_eff CE late median 203, T*), labelled, not the missed OH1v4 predictions.
- W7 (L64): D4's rule reads "≥ 20% of A2's decrease at ≥ 2 of 3 late states with paired SE ≤ ⅓ of the difference" (D4 rev 2 L7) — add the SE clause.
- W8 (S2/S3): "CE: weight-space (per-tensor) information term only; the per-mode CE form is not proved (L189)".

R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# DERIV rev 1.2 — theory admin, delta round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json at 2874501). Contract read in full, md5 verified (851286e3…). Rev 1.1 → 1.2 diff read in full (75 insertions, 67 deletions). Checklist $SCRATCH/hn_logs/held/masters/theory4/FORK_CHECKLIST.md applied (R-H7 open-miss list; where each stated error's first-order form breaks; tm4-sourced text re-derived, not accepted). The derivation submissions in theory/inbox are not audited here.
RULES_AT: 1708912 HEAD: a084402 FRAME_DIFF: read (CHARTER appendix: one login node / where code runs; login-GPU runs as a class; D6 rev 4 no-drop; two-blocks step-back is for loops; theory read by two masters, workers as forks; structural changes after a pass; MACHINERY workers; mechanical lines by script; L422 derive-don't-recombine — none changes the theory row's items; L422 applied as in rev 1.1)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1722_active-admin_DERIV-perflop-update-rev1.2.md md5 851286e319c7d36082c23398ee4d2410
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed in intent (η_c = min(η̂, ρ̂), L45); the S2 identity mixes the capped and uncapped scale (S4 below).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: order 1 / kernel at θ labelled (L46); S4's objective "labelled [truncation …], never the target" (L53); partial sum as update is an OWNER QUESTION (L58).
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — obeyed as labelled (L46).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (L52, L58).
- L24: "a theoretical object that can't ever be computed. its just the guide for design decisions" — obeyed (L2).
- §8 L189: "The per-mode form of the expected residual for cross-entropy." — obeyed: "CE: weight-space per-tensor information term only" (L46).
- §8 L191: "Anything about more than one step or about the final loss." — obeyed (L55; [model] for L, T, L40).

## R-H0p (premise), on the whole of rev 1.2
- Why line, decision, precision, stages S0–S1, S3, S5, OWNER QUESTION list: as in rev 1.1, allowed. CHARTER L422 items (1)–(2) built in (L11). 15% precision (L12): with S5's tie rule ("If S5 measures S2's error above 15%, S4 ranks only to S5's measured error and states the ties") consistent with the predicted S5 band (×1.5): a ranking that may end in ties is a defined outcome. Allowed.
- **S2 re-derived (tm4-sourced text, checklist 3).** For a step d = −A x̂, A = ηĜ⁺, B = G⁺, x the true full-data gradient ((H1): exact for the CE full-data gradient, each point's g sums to 0 over classes, so x ∈ Ψᵀrange(H_ℓ) = range(G)), x̂ = m⁻ + gν, x̃ = x − m⁻, ν = x̃ + ξ:
  Φ₁(d) − Φ₁(−Bx) = ½‖d + Bx‖²_G = ½(x̂−x)ᵀAGA(x̂−x) + ½xᵀ(A−B)G(A−B)x + (x̂−x)ᵀAG(A−B)x.
  The info term's metric AGA = η²Ĝ⁺GĜ⁺ = W ✓; the operator(+scale) term = E11 item 1 at u_op = −Ĝ⁺x plus ½(η − η*(u_op))²u_opᵀGu_op ✓ (E11 proof: Φ₁(ηu) − Φ₁(d) = min + ½(η−η*)²uᵀGu); the cross term carries factor 1, as written (L44) ✓. The excess over d_GN(x̄) vs over −G⁺x: given 𝓘_t the rule is fixed and E[x − x̄ | 𝓘_t] = 0, so the two differ by the rule-independent ½E‖G⁺(x − x̄)‖²_G; the tower property carries this to the expectation given 𝓘_{t−1} ✓ (L41). x is J's full-data gradient; its conditional mean given 𝓘_t is J̄'s gradient x̄ (Thm 9), the batch best step's input ✓.
- **Cross term, closed form (corrects tm4-sourced wording).** With g, A predictable and M = AG(A−B): x̂ − x = (g−1)x̃ + gξ and E[ξ | targets, 𝓘_{t−1}] = 0 (M3), so E[cross | 𝓘_{t−1}] = (g−1)(tr(MP) + bᵀMm⁻), P = E[x̃x̃ᵀ] (bias included), b = E[x̃]. It vanishes when g = 1 or A = B on range(G) (ηĜ⁺ = G⁺); Ĝ = G alone does not make it vanish unless η = 1 ((A−B) = (η−1)G⁺). The contract's "zero only if Ĝ = G" (L44; my rev 1.1 note L23 said "non-zero whenever Ĝ ≠ G") is not right in either direction → W1.
- **S4 STRUCTURAL (R-H0p/R-H1; checklist 2): S2's identity mixes two scales, and S4's objective double-counts the scale.**
  - The info term uses W = η̂²Ĝ⁺GĜ⁺ (L42) and the cross term AG(A−B) with A = η̂Ĝ⁺ (implicit), while the operator(+scale) term uses η_c (L43). The identity above holds for one scale, the one the step takes. Where the cap binds (η_c = ρ̂ < η̂), "the sum of four terms" (L41) is not the excess of the step taken; and the fourth item ("scale on the real loss", L45) is not an additive term of the Φ₁ excess but a different evaluation.
  - S4 maximises "(D_c − S2 excess)/(S1 cost) … with D_c the capped decrease of S2's scale item" (L53). If D_c is the decrease of the design step at η_c (on the real loss or O5's line model), it already contains the operator, scale and information shortfalls that S2's excess subtracts again: the objective counts them twice. If D_c is the reference's decrease, it must be D_GN = ½x̄ᵀG⁺x̄ (Φ₁, unconstrained reference), and then D_GN − E[excess] = −E Φ₁(d) exactly — the order-1 value of the capped design step, valid whenever η_c ≤ ρ(u).
  - Checklist 2: with η̂ read on the batch the terms are first order in η̂'s error (5W §3(c)); min(η̂, ρ̂) has a kink at η̂ = ρ̂, so the first-order form fails at states where the cap binds on part of the batches (neither ≈ 0% nor ≈ 100%) — the cap-set states S5 reads (L57) and where the CE cap binds early (OH1v4 CE k ≤ 100: bind32 0.25–0.39; late 0.03–0.05). The decision is read there.
  - Fix: (i) state S2 with the step's own scale η_c in all three Φ₁ terms (A = η_cĜ⁺, W = η_c²Ĝ⁺GĜ⁺); the scale item is the rule η_c = min(η̂, ρ̂), not a fourth term; (ii) S4's objective is either D_GN(x̄) − E[S2 excess] (= −E Φ₁ of the capped step; [truncation: order 1, kernel at θ]) or the design step's own capped decrease D_c on O5's line model / the real loss — not their difference; (iii) where P(η̂ ≥ ρ̂) is not near 0 or 1 at a state, S2's first-order batch-η̂ value is not used there: S4 uses S5's measured decrease (D3's cap-set states) or marks that state [open].
- **(3) MSE hold:** complete — S4 CE only (L53), MSE [open] until MSEgap's arms are scored with their R-H2b diagnosis (L56: release event named); no MSE prediction in L60–65; D6 row CE (L72); MSEgap row "the MSE release of S4" (L73). ✓
- **(4) M-op common gradient:** cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) at the same ḡ with the E9 projection (L51, L76): the operator-only object at ḡ (at saved bench states ḡ = g_D, the full-data gradient, Thm 10.4's case). ✓ (H3) u_opᵀGu_op > 0 to be printed per estimator (W2).
- Other changes in the diff (wording lists, table, ownership) checked: no further structural change. The S4 stationarity condition, re-derived: for max D(c)/C(c), ∂D/∂c_i = (D/C)∂C/∂c_i at an interior optimum ✓ [exact, continuous choices]; denominators are flop counts (deterministic), no small-denominator propagation.

## R-H0 — PASS. Decision (L5–14), Needed? (L16–32), Lookups (L83–87) present and correct; TOOLS T1 now in "Given" (L22).
## R-H0a — PARTLY_ANSWERED. Unchanged from rev 1.1: the objective, the order-1 decomposition (O3/E11), the information targets (Lemma 0(ii), Thm 5/5W incl. §3(b)), Thm 3's first-order gain error and T1's per-step conditions are given; the cost model, the cross term's size, the operator error-vs-cost curve and the per-flop optimum are not.

## Prediction (update)
- S2: ends [exact for Φ₁ at the step's own scale with predictable η, g, Ĝ; truncation: order 1, kernel at θ, CE loss to order 2; first order in a batch-read η̂ away from the cap's kink] (80%); cross term (g−1)(tr(MP) + bᵀMm⁻) [exact], its size [open], measured (85%).
- S4: stationarity plus single-piece closed forms (75%); CE only (90%); ranking ends with ≥ 1 tie at the 15% precision because S5's measured error exceeds 15% at ≥ 1 state (65%).
- Others as rev 1.1 (L33–39 of this note); S5 within ×1.5 at ≥ 2 of 3 CE states 55%, worse at cap-set states 60%.

## Row
- R-H00 — PASS: decision, 15% precision with its tie rule, effort, stop.
- R-H1 — FAIL (S4): the S2 identity is not stated for the step actually taken, and S4's objective counts the shortfall twice. rev 1.1's S1 (common gradient, step metric) is resolved.
- R-H1b — PASS (N/A): no code in DERIV; M-op and S5 code traced at their own contracts.
- R-H2 — PASS: rev 1.1's S2 resolved in intent (η_c = min(η̂, ρ̂), rough R, Φ₁ at η* ≥ ρ̂ not used, S5 at cap-set states); the cap's place in the identity is S4 above (R-H1).
- R-H2a — FAIL (S4, checklist 2): the batch-η̂ first-order form is read at the cap's kink with no stated alternative.
- R-H3 — PASS with S4's fix: truncations stated with parameters; S5 validates before S4 is used.
- R-H6 — PASS.
- R-H7 — PASS. Each quantity read, against the open items: MSEgap miss → MSE held (L56) ✓; OH1v4 CE T*/N_eff misses → S3 uses measured plug-ins, not the missed predictions (L49) ✓; p7r5_item2 why-task → cited for M-op and S1's R rows (L78) ✓; D3 (rev 3.2 S2 finding, rev 3.3 under audit) and D1 (rev 2.1 S2 finding) → DERIV reads their readouts (measured one-step decreases, c²_op with its cost, w), not their branch verdicts, so the open count-rule fixes do not bear on S5 (W3); D6 MSE hold → D6 row CE only (L72) ✓.
- R-H8 — PASS: prediction updated above, numbers, theory vs fact-based labelled.
- R-H11 — PASS. R-H14 — PASS.
- rev 1.1 findings: S1 resolved; S2 resolved (cap rule in place; its placement in the identity is S4); S3 resolved.

## WORDING (non-blocking)
- W1 (L44): "zero only if Ĝ = G" → "E[cross | 𝓘_{t−1}] = (g−1)(tr(MP) + bᵀMm⁻), M = AG(A−B), P = E[x̃x̃ᵀ] (bias included), b = E[x̃]; it vanishes when g = 1 or ηĜ⁺ = G⁺ on range(G); otherwise its sign is not fixed".
- W2 (L43, L76): print (H3) u_opᵀGu_op > 0 per estimator in M-op; (H1) is exact for the CE full-data gradient (per-point sums to 0), the E9 projection is a numerical safeguard.
- W3 (L70, L75): "S5 and S3-op use D3's and D1's readouts (measured decreases; c²_op with cost), not their branch verdicts; the open count-rule fixes (D3 rev 3.2 S2, D1 rev 2.1 S2) do not bear on them".
- W4 (L41): "x the full-data gradient of J; its conditional mean given 𝓘_t is x̄, J̄'s gradient (Thm 9)".

R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=851286e319c7d36082c23398ee4d2410 items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=851286e319c7d36082c23398ee4d2410 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
