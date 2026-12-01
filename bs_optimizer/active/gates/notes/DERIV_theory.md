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

## Rev 1.3 delta round — theory_admin:tm4 (fork), 2026-11-30
RULES_AT: 1708912 HEAD: 77b94c7 FRAME_DIFF: read (CHARTER appendix since rev 1.2's round: login-GPU runs as a class; where code runs; cheaper calibration; workers as forks; structural changes after a pass — none changes the theory row's items)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1730_active-admin_DERIV-perflop-update-rev1.3.md md5 edf98b6592e6c78b0265f8d111da7f4b
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

### RULINGS touched (BEST_STEP.md, verbatim)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed as a design: η_c = min(η̂, ρ̂) is the cap at a rough estimate of the edge (CHARTER L401), cap-set steps classified (L51); the order-1 objective is labelled a truncation (L69).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: S4's objective "[truncation: order 1 …], never the target" (L69); partial-sum update an OWNER QUESTION (L76).
- L22 "the kernel is the one at the end of the step" — kernel at θ labelled a truncation (L53, L69). Obeyed.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (L65; Thm 7 OWNER QUESTION, L23/L76).
- L189 "The per-mode form of the expected residual for cross-entropy." — obeyed: per-tensor information term only (L54).
- L190 "A rate of convergence … in $m$ (Theorem 13)" — not claimed.
- L191 "Anything about more than one step or about the final loss." — obeyed: "Not claimed: optimality over a run (§8 L191) [open]" (L72); L and T amortisation [model] (L42, L71).

### Checklist 3: tm4-sourced fixes re-derived
(i) S2 identity. With d = −Ax̂, A = η_cĜ⁺, B = G⁺, (H1) x ∈ range(G): d + Bx = −A(x̂ − x) − (A − B)x, so by O3 Φ₁(d) − Φ₁(−Bx) = ½(x̂−x)ᵀAGA(x̂−x) + ½xᵀ(A−B)G(A−B)x + (x̂−x)ᵀAG(A−B)x (A, B symmetric). Matches L47 exactly, all at η_c. Cross term: x̂ − x = (g−1)x̃ + gξ, x = m⁻ + x̃, E[ξ | targets, 𝓘_{t−1}] = 0 (M3) → E[cross | 𝓘_{t−1}] = (g−1)(tr(MP) + bᵀMm⁻) with M = AG(A−B), P = E[x̃x̃ᵀ] (uncentred), b = E x̃ — exact **only for predictable M, i.e. predictable η_c and Ĝ**; with a batch-read η̂ it is first order (5W §3(c)) — L53's mark covers this. Matches L50. Vanishes iff-not: g = 1 or A = B on range(G), correct.
(ii) S4's order-1 objective (L68) — **does NOT re-derive. New STRUCTURAL S5 below.**
(iii) η_c = min(η̂, ρ̂): nondifferentiable at the kink; L70 replaces S2's batch-η̂ value by the measured decrease at partially binding states. Correct. WORDING W5, W6 below.
(iv) "An operator piece's per-flop value under noise … δ(D₁cos²_G) − δI − δX" (L64): follows directly from **merged** PERFLOP Prop. 1.3 (−Φ₁ = D₁ − I − O − X, with D₁ fixed; at the operator's own optimal scale O = D₁(1 − cos²_G), E11), so δΔ = δ(D₁cos²) − δI − δX. True. It cites "theory/PERFLOP.md stage-3 audit finding"; stage 3 is HELD (PERFLOP.md L13). WORDING W7: cite merged Prop. 1.3 as the source, the stage-3 audit as the numerical illustration.

### New STRUCTURAL S5 (R-H1, R-H0p "misstates what the theory says"): S4's order-1 objective double-counts the posterior uncertainty
- Quote (L68): "Order 1 gives D_GN(x̄) − E[S2 excess at η_c] (= −E Φ₁ of the capped step)."
- S2's excess is over −G⁺x (x the full-data gradient, L45, L47). Then −EΦ₁(d) = D̄ − E[excess over −G⁺x], with **D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}]**, design-independent (exact: Φ₁(d) = xᵀd + ½dᵀGd and Φ₁(−G⁺x) = −½xᵀG⁺x). Since x̄ = E[x | 𝓘_t] and d is 𝓘_t-measurable, E[D_GN(x̄)] = D̄ − C with C = ½E‖x − x̄‖²_{G⁺} ≥ 0 (L52 states this difference). So L68's "D_GN(x̄) − E[S2 excess]" = −EΦ₁(d) − C: the "=" is false, and it subtracts the posterior uncertainty twice (inside D_GN(x̄) and again in S2's information term).
- C is not rule-independent for S4: it depends on what the step sees (batch size b, memory), so it falls with b. In a ratio objective E[Δ_c]/cost the missing C changes which (b, memory, operator) choice wins — S3-info/S4's batch-and-memory allocation (PERFLOP stage 2's b* uses the correct form, merged Prop. 1.4: ½Σ(E e_k² − MSE_k)).
- Numerical check (login CPU, seconds; sparse-exponential prior error, Laplace reading noise; `$SCRATCH/hn_logs/held/masters/theory4/deriv13_check/check.py` md5 8632fe23…, `out.txt` md5 982e8e1b…): −EΦ₁(d) = D̄ − E[excess over −G⁺x] to 1e-14 at b = 4, 16, 64.
- Fix (one line): "Order 1 gives D̄ − E[S2 excess at η_c], D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}] (design-independent; = PERFLOP Prop. 1.4's ½Σ E e_k² with the exact operator) (= −EΦ₁ of the capped step)". Equivalently E[D_GN(x̄)] − E[excess over −G⁺x̄], with S2's terms rewritten at x̄; not a mix of the two.

### Delta rev 1.2 → 1.3 (diff read in full)
- S4 (rev 1.2): resolved in part — one scale η_c in all three terms (L47); the scale is the rule, not a fourth term (L51); one evaluation of the step taken (L68–69); partially binding states use the measured decrease or [open] (L70). The remaining defect is S5 above (the identity at L68).
- STRUCTURAL CHANGES 2 (operator value under noise) and 3 (N̂_eff 3-seed spread 125–203, T* with value and source, L59–61): consistent with merged PERFLOP and the OH1v4 CE jsons as labelled; plug-ins are observations, not the missed predictions. Nothing else structural changed.
- W1–W4 of rev 1.2 applied (cross-term closed form L50; (H3) print L49; D3/D1 readouts only L75; x defined L45).

### Checklist 1 (R-H7: each quantity read vs open misses)
- x, Ĝ, η̂, ρ̂, g, P, b, m⁻ (S2): P and the gain from D6 readouts (w_a vs w_b) — D6's open S8 concerns its branch SE, not the measured P; MSEgap: S4 CE-only, MSE [open] with release event (L73). PASS.
- N̂_eff, T* (S3): measured plug-ins with spread; the OH1v4 CE T*/N_eff misses are missed PREDICTIONS (routed; T* to OH1v5), not a fault of the measured values. PASS.
- D3/D1 readouts (S5, S3-op): measured decreases and c²_op with cost, not branch verdicts (L75); D3 rev 3.4 S3, D1 rev 2.2/2.3 S3–S4 are count-rule/verdict fixes. PASS.
- PERFLOP stages 3–5 held: contract treats tm4's stage files as unaudited (L37) and cites the operator-value point via (iv). PASS with W7.

### Checklist 2 (where each stated error's first-order form breaks)
- Batch-read η̂: first order away from the cap's kink; at the kink L70 uses measured. Handled.
- Cross term with batch-read η_c: first order (M not predictable); labelled (L53). Its use near the kink is covered by L70.
- S4's ratio E[Δ_c]/C: C an exact count; no SE propagated through it. The 15% resolution compares predicted ratios; S5's measured error governs ties (L12–14). No breakdown read.
- N̂_eff range: carried as a range (factor 1.6), not a propagated SE. OK.

### WORDING (non-blocking)
- W5 (L68): "O5's order-k line correction along u (exact on [0, ρ(u)), DESIGN O5)" → "(converges uniformly on [0, η₁], η₁ < ρ(u); DESIGN O5) [truncation: k]" — O5 is a convergence statement, not exactness at finite k; and at η_c = ρ̂ (rough, factor 2) the line may lie beyond ρ(u) (E7).
- W6 (L70): define "P(η̂ ≥ ρ̂) not near 0 or 1" operationally (e.g. any state with a cap-set step among its scored batches uses the measured decrease) and extend it to fully binding states (none on CE in the data; MSE is held).
- W7 (L64, L94): cite merged PERFLOP Prop. 1.3 for δ(D₁cos²) − δI − δX; the held stage-3 audit only as the numerical illustration (186.3 vs 8.9).

### Row
- R-H0p: FAIL — S5 (L68 misstates the identity it calls exact). Everything else in BEST_STEP terms is allowed (RULINGS above; no bar; designs name DERIV statements, recombinations are references only, L11; rough R, L51).
- R-H0: PASS (Decision L5–16, Needed? L18–34, Lookups L101–105).
- R-H0a: PARTLY_ANSWERED (S2's identity and cross term exact from O3/E11/5W given predictable pieces; the per-flop optimum, operator curve and cost model are not given).
- R-H00: PASS (decision named; 15% with tie rule; effort large with reason).
- R-H1: FAIL — S5.
- R-H1b: N/A (no code in DERIV; S1's code citations owed at its own audit).
- R-H2: PASS (rough ρ̂ labelled; cap-set classified, L51).
- R-H2a: PASS (L70's measured decrease where the first-order form breaks).
- R-H3: PASS with W5 (truncations labelled; O5 wording).
- R-H6: PASS (15% derived from DSCOUT's 1.55–1.8× spread and ±50% costs, stated; no undisclosed constant).
- R-H7: PASS (checklist 1).
- R-H8: PASS — prediction (L78–83) is tm4's; unchanged by S5's fix (it changes the objective's value, not the marks).
- R-H11: PASS (single-problem, 1-seed labels, L27–32, L61).
- R-H14: PASS (new item, no loop; DERIV revisions converge on different findings — CHARTER appendix "What the two-blocks step-back is for").
Required fix: S5 (one line at L68). W5–W7 with it.
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=edf98b6592e6c78b0265f8d111da7f4b items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=edf98b6592e6c78b0265f8d111da7f4b items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Rev 1.4 delta round — theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: 3bf22b5 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1738_active-admin_DERIV-perflop-update-rev1.4.md md5 efdf963e496c7f3d02959944c4cf17f5 (theory extract 2026-11-30_1738_active-admin_DERIV-rev1.4-theory-extract.md md5 9975518a4242e7e03777e92de5f8417d)
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1738_active-admin_DERIV-perflop-update-rev1.4.md | Order 1 gives D̄ − E[S2 excess at η_c], with D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}], which is design-independent

### RULINGS touched (BEST_STEP.md, verbatim)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed as a design: η_c = min(η̂, ρ̂), cap-set steps classified (L51); objective labelled a truncation (L69).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed (L69 "never the target"; partial-sum update an OWNER QUESTION, L76).
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — kernel at θ labelled a truncation (L53, L69). Obeyed.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (L65; Thm 7 OWNER QUESTION, L76).
- L189 "The per-mode form of the expected residual for cross-entropy." — touched by the new L68 parenthetical "(= PERFLOP Prop. 1.4's ½Σ E e_k² with the exact operator)" in a CE-only stage: see W8. The objective itself is defined in weight space (D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}]), so no option or reading rule rests on a CE per-mode form.
- L191 "Anything about more than one step or about the final loss." — obeyed (L72 "Not claimed: optimality over a run (§8 L191) [open]"; L/T amortisation [model], L42, L71).

### Checklist 3: S5 fix re-derived independently (not taken from tm4's text)
- Φ₁(d) = xᵀd + ½dᵀGd with x the full-data gradient, posterior-random given 𝓘_{t−1}. Under (H1) x ∈ range(G) (exact for the CE full-data gradient: per-point g ⊥ 1 ⇒ g ∈ range(H_i) ⇒ Ψᵀg ∈ range(ΨᵀH^{1/2}) = range(G)), min_d Φ₁ = Φ₁(−G⁺x) = −½xᵀG⁺x. Hence, pointwise for ANY d (batch-read, capped, not predictable): −Φ₁(d) = ½xᵀG⁺x − [Φ₁(d) − Φ₁(−G⁺x)]. Taking E[· | 𝓘_{t−1}]: −EΦ₁(d) = D̄ − E[excess over −G⁺x]. [exact for Φ₁; truncation: order 1, kernel at θ, CE loss to order 2, R dropped]. The excess is over −G⁺x with x posterior-random, as S2's identity (L47, B = G⁺) states — CONFIRMED.
- Only the decomposition of the excess into S2's three closed-form terms needs predictable η, g, Ĝ (L53); the identity above does not. CONFIRMED.
- D_GN(x̄) relation: d is 𝓘_t-measurable and E[x − x̄ | 𝓘_t] = 0, so E[D_GN(x̄)] = D̄ − C and E[excess over −G⁺x̄] = E[excess over −G⁺x] − C, C = ½E‖x − x̄‖²_{G⁺}. So rev 1.3's mixed form was short by C; rev 1.4's form (and L52's statement) are consistent. CONFIRMED.
- Checks (login CPU, seconds; mine, independent of tm4's): `$SCRATCH/hn_logs/held/masters/theory5/DERIV14_check/check14.py` md5 ec84638d6e71bccd30e7ec7b885896bb, out.txt md5 1c141cf725c12de556d75ee1f4565552 — exact enumeration, discrete skewed prior and asymmetric reading noise, SINGULAR G (rank 3 of 5), batch-read O4 scale capped at ρ: −EΦ₁ = D̄ − E[exc_x] to 1e-15 at b = 4, 16, 64 (tm4's check had full-rank G and a fixed scale). `check14b.py` md5 12e218f3e2ccc2518208c4ca7b919d86, out_b.txt md5 e5d53b9bd7fbc14c02306791b0e1001b — the C relations: D̄ − D_GN(x̄) = 0.903/0.262/0.070 vs C = 0.900/0.264/0.069 (b = 4/16/64; Monte Carlo 4e5; [illustration: Gaussian-linear posterior used only because x̄ is closed-form there; the identities checked are law-free]); E[exc over −G⁺x̄] − E[exc over −G⁺x] = −C exactly in sample.
- "Design-independent": D̄ depends only on θ_t, G(θ_t) and the law of x given 𝓘_{t−1}. It is common to designs compared at the same state with the same 𝓘_{t−1} (e.g. the step-t batch size, operator, scale, memory estimator at one state); it is not common across trajectories that reach different θ_t or condition on different past batches. S4 is a one-step objective at a state, so the use is correct; the word needs that qualifier (W9).
- Binding states (L70): any state with a cap-set step among its scored batches uses S5's measured decrease or is [open]; the order-1 value is not read there. CONFIRMED (W6 applied).

### New STRUCTURAL S6 (R-H2a, R-H1; checklist 2): D̄ is a new input with no estimator and no error against the 15% precision
- Quote (L68): "Order 1 gives D̄ − E[S2 excess at η_c], with D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}]". Stop (L16): "every input is labelled measured, derived or open". D̄ is not labelled, and no estimator is named.
- Why it bears on the decision: S4 ranks by a RATIO, E[Δ_c]/cost (L68). A common additive error δ in D̄ does not cancel: (D̄ + δ − e_i)/C_i reorders candidates with different costs, and S5 (L75) compares predicted decreases (which contain D̄) with measured ones, so a biased D̄ inflates S5's measured error and so the tie threshold (L12–14).
- Where its first-order form breaks: the natural bench estimate ½x_DᵀG⁺x_D on a finite reference set D (the bench streams fresh data, so D is a sample, not the population; charter §2) has E = D̄ + ½tr(G⁺Σ_D) with Σ_D the reference-set reading covariance (E1/E6: Σ/K for K = |D|/|B|). This is the same posterior-noise kind of term S5 removed, now entering from the reference side, and it is weighted by 1/λ, so it is largest in G's near-null directions (CE: logit shift and symmetry null directions excluded by G⁺, but small positive λ amplified). Illustration (check14.py, last 3 lines): bias 0.087/0.022/0.005 at K = 16/64/256 on a toy with λ_min⁺ = 0.092; on the bench the size depends on r (E6) and the small-λ tail and is not known — CE late states are information-dominated (F20: 0.872–0.983 info share, 1 seed), so the term need not be small against 15%.
- Fix (one or two lines in S4/S5): name D̄'s estimator at the states S5 uses (e.g. ½x_DᵀG_D⁺x_D by CG on the reference set, with (i) the reference-noise term ½tr(G⁺Σ̂_D) removed or bounded from an E1-type split of D, (ii) the CG residual, (iii) G restricted to range as E9), and state its error against the 15% resolution; or state that S4 ranks only on differences at a common state with a common D̄ and give the ratio's sensitivity to δ; or mark D̄'s value [open] at a state.

### Delta rev 1.3 → 1.4 (diff read in full: L1, L60, L64, L68, L70, L94, CHANGES)
- S5 (tm4, rev 1.3): RESOLVED (above).
- W5 (L68: O5 uniform convergence on [0, η₁], η₁ < ρ(u); beyond ρ(u) at η_c = ρ̂, E7): applied. W6 (L70: binding states operational; fully binding covered; MSE held): applied. W7 (L64, L94: merged PERFLOP Prop. 1.3 cited; held stage-3 audit only as illustration): applied — Prop. 1.3 checked in theory/PERFLOP.md L20, L75 (merged, [exact for Φ₁; pointwise], A2 predictable-operator hypothesis). km2 W11 (L60: T* 56.2/56.7/61.1): applied.
- Earlier structural findings S1–S4 (rev 1–1.2): resolved per the rev 1.3 round; nothing in the 1.3→1.4 diff reopens them.
- No other change.

### Checklist 1 (R-H7: each quantity read vs open misses)
- D̄, x, Ĝ, η̂, ρ̂, g, P, b, m⁻: none is a missed prediction's object; D6 P from readouts; MSE held until MSEgap is scored (L73; MSEgap_theory.md msegap_A_s5 / msegap_B_s5 MISS-ROUTED as launch/stop errors, no result). N̂_eff / T* measured plug-ins with spread, not the missed OH1v4 predictions (L61). PASS.
### Checklist 2: see S6 (D̄ reference-set term, 1/λ weighting). Other forms as in tm4's rev 1.3 list (batch-read η̂ at the kink → measured, L70). 
### Checklist 4 (R-H00): next decision (L6–11), precision 15% with tie rule (L12–14), expected effort "large" with a reason (L15): all three present. PASS.

### WORDING (non-blocking)
- W8 (L68, R-H0p note on L189): "(= PERFLOP Prop. 1.4's ½Σ E e_k² with the exact operator)" — Prop. 1.4 is merged for squared error only (PERFLOP.md L21) and S4 is CE-only; write "(on squared error = Prop. 1.4's ½Σ E e_k²; on CE no per-mode form, L189)". (This text came from tm4's rev 1.3 fix line; re-derived here and found MSE-only.)
- W9 (L68): "design-independent" → "common to all designs compared at the same state θ_t and information 𝓘_{t−1}".

### Row
- R-H0p: PASS — every option and reading in BEST_STEP terms allowed (RULINGS above; no bar, L72; recombinations references only, L11; rough R with classification, L51; order-1 objective a truncation, L69). W8 is a citation, not a reading.
- R-H0: PASS (Decision L5–16, Needed? L18–34, Lookups L101–105).
- R-H0a: PARTLY_ANSWERED (S2's identity, cross term and S4's order-1 objective are exact from O3/E11/5W/Φ₁; the cost model, operator curve and per-flop optimum are not given).
- R-H00: PASS (checklist 4).
- R-H1: FAIL — S6 (D̄ named as the theory's ½E[xᵀG⁺x] with no named estimator or stand-in at the states where it is read).
- R-H1b: N/A (no code in DERIV).
- R-H2: PASS (rough ρ̂ labelled; cap-set classified).
- R-H2a: FAIL — S6.
- R-H3: PASS (truncations labelled; W5 applied).
- R-H6: PASS (15% derived and disclosed).
- R-H7: PASS (checklist 1).
- R-H8: PASS (tm4's predictions L78–83 unchanged by S5; S6's fix changes how D̄ is evaluated, not the marks).
- R-H11: PASS (single-problem, 1-seed labels).
- R-H14: PASS (revisions converge on different findings; not a loop).
Required fix: S6 (name D̄'s estimator and its error vs 15%, or rank on differences, or [open]). W8, W9 with it.
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=efdf963e496c7f3d02959944c4cf17f5 items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=efdf963e496c7f3d02959944c4cf17f5 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Rev 1.5 delta round — theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: 80d187e FRAME_DIFF: none
Contract: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_DERIV-perflop-update-rev1.5.md, md5 349ac808513c4ac733c66dd4a56aeaff (verified). Brief from am3 (socket 1205759): R-H0p on the whole, S6 against the 1.4→1.5 diff, the lower bound D̄ ≥ Δ₁(d_k) (valid? hypotheses? unbiased?), then the row.
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_DERIV-perflop-update-rev1.5.md | It is settled when the one-sided bound D̄ ≥ Δ₁(d_k) for any candidate k exceeds D*_ij at 2 SE.
RULINGS (touched; verbatim BEST_STEP):
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Φ₁ and D̄ are labelled [truncation: order 1, kernel at θ] (L53, L74); nothing is called the best step.
- L22 "the kernel is the one at the end of the step" — truncation labelled (L53).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (L65; OWNER QUESTION L81).
- L189 "The per-mode form of the expected residual for cross-entropy." — obeyed after W8 (L68).
- L191 "Anything about more than one step or about the final loss." — obeyed (L77: optimality over a run not claimed).

### R-H0p on the whole revision — PASS
Unchanged options/readings from rev 1.4 (passed there) re-read: target d_B with d_GN/d_(k) as stand-ins (L3); rough ρ̂ with cap-set classification (L51); references side by side, no bar (L77); recombinations references only (L11); objective a truncation (L74). New in 1.5: the pairwise rule (L69–73) and S5's paired differences (L80). Both are readings of an order-1 model value used to rank candidates; no theory object becomes a design option, no estimate is called the theory's quantity (D̄'s absolute value is [open], L68). Allowed.

### S6 against the diff — answered in substance; one new STRUCTURAL finding (S7)
Re-derived (tm5's own algebra; check `$SCRATCH/hn_logs/held/masters/theory5/DERIV15_check/check.py` md5 f198a078feede0bb338130bc039c0320, out.txt md5 576f33cabb1ab8181cd67b591370472b, 8 s CPU, non-Gaussian per-sequence law, singular G rank 7/12):
1. Equal cost (L70): (D̄−e_i)/C ≥ (D̄−e_j)/C ⇔ e_i ≤ e_j. Exact. CONFIRMED.
2. Dominance (L71): with e_i ≤ e_j, C_i ≤ C_j, the inequality needs D̄ − e_i ≥ 0 (if D̄ − e_i < 0, a smaller C makes i's ratio more negative). The condition is stated ("for any D̄ with D̄ ≥ e_i") — CONFIRMED; how D̄ ≥ e_i is established is not said (W10).
3. D*_ij algebra (L72): for C_j > C_i, i ≥ j ⇔ D̄ ≥ (e_iC_j − e_jC_i)/(C_j − C_i). CONFIRMED; C_j < C_i is the same rule with i, j swapped (WLOG labelling — W11 says so). D̄ ≥ 0 always (G⁺ ⪰ 0), so D*_ij ≤ 0 ⇒ i above j is correct for exact e, C. A lower bound can settle only "i above j"; the opposite sign has no bound and stays [open] (as the text implies).
4. **The lower bound D̄ ≥ Δ₁(d_k) — VALID, and stronger than needed, under these hypotheses:**
   - Statement [exact]: for x ∈ range(G), Φ₁(d) = x·d + ½dᵀGd ≥ −½xᵀG⁺x for EVERY d ∈ ℝ^P (O3: Φ₁(d) − Φ₁(−G⁺x) = ½‖d + G⁺x‖²_G ≥ 0). So −Φ₁(d) ≤ ½xᵀG⁺x pointwise, for every realisation of x and every step d, whatever d depends on (batch, memory, a batch-read η̂, a cap at ρ̂, even x itself). Taking E[·|𝓘_{t−1}] gives Δ₁(d_k) := −E[Φ₁(d_k)|𝓘_{t−1}] ≤ D̄ for every design k. No predictability of η or g is needed for the inequality itself (it is for S2's excess formula, not here). Check (1): 0 violations in 20,000 steps incl. x-dependent ones.
   - Hypotheses: (H1) x ∈ range(G) — needed: with a null component Φ₁ is unbounded below (check (1b): −Φ₁ = 2.50 vs ½xᵀG⁺x = 0.002). For squared error x = Ψᵀ E/n ∈ range(G) always; for CE G = ΨᵀH_ℓΨ/n and g_i = softmax − y sums to 0 per point, so g ∈ range(H_ℓ) and x ∈ range(G) [exact] (agrees with L49). Same θ_t, same G (the kernel at θ_t, order-1, R dropped: a [truncation], L53) and same 𝓘_{t−1} for D̄ and every Δ₁(d_k). For CE, Φ₁ is the loss to order 2 (DESIGN §3) — the bound is on that model, not on the loss decrease.
   - Cap-set steps: the bound holds at any d, so cap-set steps are allowed as bound candidates; but at binding states S4 does not use Φ₁ (L75), so there the bound is not read. Consistent.
   - Realised vs posterior: on the bench x is the realised full-data gradient, so a measured Δ̂₁(d_k) bounds D(x) = ½xᵀG⁺x (realised), not the posterior D̄ = E[D(x)|𝓘_{t−1}]. The pointwise inequality makes each batch realisation a valid lower bound on D(x) — no average over batch draws is needed. The ranking must then use e_i, e_j at the same realised x (measured or S2-predicted for the realised targets); mixing a realised-x bound with posterior-averaged e's is not the same comparison (W12).
5. **Unbiased as used? — each Δ̂₁(d_k) yes, the rule as written no.**
   - Per candidate [exact]: on a reference set D, Δ̂₁ = −(x_D·d + ½dᵀG_D d) is linear in (x_D, G_D), both unbiased for (x, G) under uniform draws, so E_D Δ̂₁ = Δ₁ — provided d_k is fixed independently of D (not scaled or selected on D). Check (2): mean bias ≤ 6e-3 against MC sd 1e-2; per-sequence SE matches the spread (0.0768/0.0794 etc.). The text says "linear in x" (L72); it is also linear in G_D, and the independence of d_k from D is a hypothesis (W13).
   - "for any candidate k" (L72): choosing the k after seeing the Δ̂'s is a max over noisy unbiased estimates, biased upward (E max ≥ max E), and K tests at 2 SE give a false-settle rate up to K·2.3%. Check (3): pre-specified k 0.000 vs "any k" 0.002–0.029 (my candidate set is far below D; with candidates near D it grows toward K·2.3%). Fix: name k before measuring (e.g. the candidate with the largest predicted Δ₁), or Bonferroni, or a fresh reference set for the selected k.
6. **S7 (STRUCTURAL; R-H2a, checklist item 2 — where the first-order form breaks down and the decision reads there).** D*_ij = (e_iC_j − e_jC_i)/(C_j − C_i) has denominator C_j − C_i → 0 at near-equal costs, and the contract's own candidates sit there: DSCOUT's D3/D4/D6 differ by ≤ 1.16× in cost (L12). The "2 SE" of L72 is the SE of Δ̂₁ only; D*_ij's error from e_i, e_j (S2's predicted excesses, with S5's measured error) is not carried, and the branch "If D*_ij ≤ 0, i ranks above j" is read with no error at all. Check (4) with e_i = 0.30, e_j = 0.32, sd(e) = 0.02: C_j/C_i = 1.05 → sd(D*) = 0.58, P(D* ≤ 0 by noise) = 0.57; 1.16 → sd 0.19, P 0.18; 1.5 → sd 0.07, P 0.00. So at the cost ratios the decision reads, the D* ≤ 0 branch and the bound test settle pairs on noise. Fix: settle a pair only when (bound − D*_ij) > 0 at 2 SE with D*_ij's propagated error included (from e_i, e_j at S5's error and C's once S1 is exact; cite ESTIMATORS E12 for the one-step error rule), and likewise D*_ij ≤ 0 at 2 SE; otherwise [open]. This is consistent with L12–14's "S4 ranks only to S5's measured error" but the rule as written does not implement it.
7. S5's tie threshold (L80): paired differences of measured decreases on one reference set contain no quadratic-in-x_D term, so ½tr(G⁺Σ_D) does not enter. CONFIRMED.
W8, W9 (rev 1.4 wording): applied (L68). CONFIRMED.

### Checklist
- 1 (R-H7): the new readings use Δ̂₁(d_k), e_i, e_j, C_i, C_j, D*_ij — no missed prediction's object; MSE held (L78). SCORED oh1v4_ce_a1_s5_Neff is `missed` (OH1v4_theory.md L222) and its N̂_eff plug-in is used in S3 (L59) — but as a measured range carried with its spread, not the missed prediction's value; unchanged since rev 1.4 (passed). PASS.
- 2: S7 above (D*_ij denominator); Δ̂₁ is linear, no breakdown.
- 3: tm4-sourced text (S2, D̄ identity) was re-derived in the rev 1.4 round (DERIV14_check); the new pairwise algebra re-derived here.
- 4 (R-H00): decision L6–11, precision L12–14, effort "large" with reason L15. PASS.

### WORDING (non-blocking)
- W10 (L71): say how D̄ ≥ e_i is established for the dominance case (e.g. Δ̂₁(d_i) > 0 at 2 SE, since D̄ − e_i = Δ₁(d_i) at order 1).
- W11 (L72): state that C_j < C_i is the same rule with i, j relabelled, and that a lower bound settles only the "cheaper ranks higher" side.
- W12 (L72): name what the measured bound bounds (realised D(x) on the bench vs posterior D̄) and require e_i, e_j at the same object.
- W13 (L72): "linear in x_D and G_D, hence unbiased, for d_k fixed independently of the reference set (scale and selection not read on it)".

### Row
- R-H0p: PASS.
- R-H0: PASS (Decision L5–16, Needed? L18–34, Lookups L106–110).
- R-H0a: PARTLY_ANSWERED (the pairwise reduction and the bound are exact consequences of O3/Φ₁; cost model, operator curve and per-flop optimum are not given).
- R-H00: PASS.
- R-H1: PASS — S6 resolved: D̄'s absolute value is [open] and no stand-in is named for it; Δ̂₁ is named as −Φ₁ on a reference set.
- R-H1b: N/A (no code).
- R-H2: PASS. R-H2a: FAIL — S7 (the settle test omits D*_ij's error where its denominator is small, and the "any k" selection is uncorrected).
- R-H3: PASS. R-H6: PASS. R-H7: PASS. R-H8: PASS (predictions L83–88 unaffected). R-H11: PASS. R-H14: PASS (converging on new findings).
Required fix: S7 — carry D*_ij's propagated error (and S5's error on e) into both settle branches at 2 SE; pre-specify the bound's candidate k (or correct for selection). W10–W13 with it.
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=349ac808513c4ac733c66dd4a56aeaff items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=349ac808513c4ac733c66dd4a56aeaff items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Rev 1.6 delta round — theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: 3d75689 FRAME_DIFF: none
Contract: bs_optimizer/active/inbox/2026-11-30_1752_active-admin_DERIV-perflop-update-rev1.6.md, md5 6b97441ac5150cb35920b27bb150d02c (verified).
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1752_active-admin_DERIV-perflop-update-rev1.6.md | "j beats i" (the costlier ranks higher) needs an upper bound on D̄. A lower bound cannot settle it, so that side is [open].
RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: S4 objective labelled [truncation: order 1 outside O5's line scale; kernel at θ], "never the target" (L80).
- L22 "the kernel is the one at the end of the step" — obeyed by labelling (S2 L53: kernel at θ, "not end-of-step, L22").
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (L65 "No distributional model"; Thm 7 / weighting beyond 5W as OWNER QUESTION, L87).
- L189 (per-mode CE form not proved) — obeyed (L54, L68).
- L191 (nothing about more than one step / final loss) — obeyed (L83 "Not claimed: optimality over a run (§8 L191) [open]").

### R-H0p on the whole revision — PASS
Options and readings restated: S4 ranks candidate updates by their expected one-step order-1 decrease per exact flop count at one state (a truncation, labelled), pairwise; cap-set states use measured decreases or are [open]; MSE held. No theory object is a design option, no estimate questions R, no reference optimizer is a bar (L83 "no bar"), no spread is called an error bound, no §8 non-result is claimed. Rulings above obeyed.

### S7 against the 1.5→1.6 diff — D*_ij removed (CONFIRMED); one new STRUCTURAL finding (S8)
1. Direction of the inequality (L69, L72): with C_i, C_j > 0, (D̄−e_i)/C_i ≥ (D̄−e_j)/C_j ⇔ D̄(C_j−C_i) ≥ e_iC_j − e_jC_i (multiply by C_iC_j > 0). For C_j > C_i the left side increases in D̄, so L ≤ D̄ and T_ij ≥ 0 imply "i ranks at least as high as j". Valid sufficient condition; no ratio; nothing divides by C_j − C_i. CONFIRMED (S7's denominator problem is gone).
2. **S8 (STRUCTURAL; R-H2a, R-H00, checklist item 2).** The contract's own identity (L71: "D̄ − e_i = Δ₁(d_i) at order 1"; exactly D(x_D) − e_i = Δ₁(d_i) at the realised object, W12) turns the pair criterion into
   D̄(C_j−C_i) ≥ e_iC_j − e_jC_i  ⇔  U_ij := C_jΔ₁(d_i) − C_iΔ₁(d_j) ≥ 0,
   with D̄ cancelling identically, at every cost ratio (check: DERIV16_check/check16.py, D-form = U to ≤3e-18 on all pairs). Consequences:
   (a) L75 "'j beats i' (the costlier ranks higher) needs an upper bound on D̄ ... that side is [open]" is false: the theory decides both sides by the sign of U_ij. The rule as written can never conclude that the costlier candidate ranks higher, which biases the design choice toward the cheaper candidate for no theory reason, at exactly the near-equal costs where D3/D4/D6 sit (L12: ≤1.16×).
   (b) L74 "SE(T_ij) comes from T_ij's per-sequence values ... as one linear contrast of L, e_i and e_j (E12)" does not hold: measured e_i = D(x_D) − Δ₁(d_i) contains D(x_D) = ½x_DᵀG_D⁺x_D, quadratic in the reference-set mean and needing a G_D⁺ solve; T_ij = (L − D(x_D))(C_j−C_i) + U_ij has no per-sequence linear decomposition, so E12's per-unit SE (for linear contrasts, E12 C2) does not apply; a delta-method SE is first order and breaks in G's near-null directions (1/λ weights) — the S6 term ½tr(G⁺Σ_D) re-enters as an upward bias of D(x_D), which (coefficient −(C_j−C_i)) makes T conservative by (D(x_D) − L)(C_j−C_i) ≥ 0 plus that bias.
   (c) U_ij is linear in per-sequence values for fixed d_i, d_j (each Δ₁(d) = −mean_s[x_s·d + ½dᵀG_sd]), so its SE is exactly E12's per-unit contrast, with E12's crossed design over batches when d depends on the batch; no G⁺ solve, no D, no bound L.
   Toy illustration (not a bench fact): 900 pair-tests, near-null G, t3-mixed residuals, costs 1/1.08/1.16 — T settled 0 pairs (realised D bias +0.0189 ≫ contrasts ~1e-4); U settled both sides (16 cheaper, 27 costlier) at about its nominal 2-SE false rate (truth ≈ 0 there). out.txt md5 9172bb336333a4247937926179ed4cf1, check16.py md5 6db28fc678db1afe6f2e1293c210eb6e.
   Fix: rank each pair by U_ij = C_jΔ̂₁(d_i) − C_iΔ̂₁(d_j), settled in either direction at |U_ij| > 2 SE(U_ij) (E12 per-unit; crossed over batches; dof factor per E12 C4); equal cost and dominance become special cases; drop L and the [open] costlier side; keep D̄'s absolute value [open] (not needed). This also removes the G⁺ solve from S4's ranking.
   Own omission recorded: the same identity was available in rev 1.5 (its L71 dominance line); my rev 1.5 round did not raise it.
3. L, if kept anywhere: valid pointwise (rev 1.5 round); k named before measuring (L77, W13) — CONFIRMED as written.
4. S5 paired differences (L86): CONFIRMED (unchanged; linear, no ½tr(G⁺Σ_D)).
5. W10–W13 applied (L71, L72, L77, L78): CONFIRMED.

### Checklist
- 1 (R-H7): readings are Δ̂₁, e, C; no missed prediction's object read as a decision input; N̂_eff/T* plug-ins carried with spread as an observation (L59–61), not the missed OH1v4 predictions. PASS.
- 2: S8(b) — T's SE is first order in D(x_D) and breaks in near-null directions; the decision reads it at every non-equal-cost pair. STRUCTURAL.
- 3: no tm4 text changed in this diff; S7/S8 algebra re-derived here.
- 4 (R-H00): decision L6–11, precision L12–14, effort "large" with reason L15. PASS on presence; see R-H00 below.

### WORDING (non-blocking)
- W14 (L69, L119 "costs carry no error"): exact as counts only for fixed k, fixed iteration counts and fixed refresh; S1 itself marks refresh L and horizon T as [model: amortised] (L42), and any iterate-to-tolerance solve (CG) or golden-section count is data-dependent — say so.
- W15 (L73): state the familywise false-settle rate over the pairs ranked (one-sided 2 SE ≈ 2.3% per pair; 3 pairs ≤ ≈7%).

### Row
- R-H0p: PASS. R-H0: PASS (Decision L5–16, Needed? L18–34, Lookups L112–116).
- R-H0a: PARTLY_ANSWERED (pairwise per-flop ranking at one state is decided exactly by U_ij at order 1; cost model, operator curve and per-flop optimum not given).
- R-H00: FAIL — S8(a): the rule leaves [open] every pair whose costlier member ranks higher, which the theory decides; the decision loses outcomes it needs.
- R-H1: PASS (Δ̂₁, e, D̄ named; D̄ [open]). R-H1b: N/A (no code).
- R-H2: PASS. R-H2a: FAIL — S8(b),(c): the stated SE does not exist as a per-unit E12 contrast; a simpler exact linear contrast meets the precision.
- R-H3: PASS. R-H6: PASS. R-H7: PASS. R-H8: PASS. R-H11: PASS. R-H14: PASS (new finding, converging).
Required fix: S8 — rank by U_ij with E12's per-unit SE, both directions; drop L and the [open] costlier side. W14, W15 with it.
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=6b97441ac5150cb35920b27bb150d02c items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=6b97441ac5150cb35920b27bb150d02c items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Rev 1.7 delta round — theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: 0eaed22 FRAME_DIFF: none
Contract: bs_optimizer/active/inbox/2026-11-30_1800_active-admin_DERIV-perflop-update-rev1.7.md, md5 fab36b41f35b57eea2e3f043498aaf5f (verified).
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1800_active-admin_DERIV-perflop-update-rev1.7.md | U_ij is read from the paired per-sequence values of Δ₁(d_i) = −Φ₁(d_i) and Δ₁(d_j) on the common reference set.
RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: S4's objective labelled [truncation: order 1 outside O5's line scale; kernel at θ], "never the target" (L75).
- L22 "the kernel is the one at the end of the step" — obeyed by labelling (L53).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed in the theory (L65); see W16: L73's "about 15% chance" is a probability read off a normal-units convention (E12 (e)) and must be labelled so.
- L189 (per-mode CE form not proved) — obeyed (L54, L68).
- L191 (nothing about more than one step / final loss) — obeyed (L78).

### R-H0p on the whole revision — PASS
S4 ranks candidate updates at one state by U_ij (expected order-1 one-step decrease per exact flop count, pairwise), measured decreases at cap-set states or [open], MSE held, no bar (L78), OWNER QUESTION only if S4 selects an excluded object (L82). No theory object offered as a design option; no estimate questions R; no spread called an error bound; no §8 non-result claimed.

### S8 against the 1.6→1.7 diff
1. Criterion (L69): with C_i, C_j > 0 and D̄ − e_i = Δ₁(d_i) (exact given x ∈ range(G), E11 item 2; exact for CE full-data gradients), (D̄−e_i)/C_i ≥ (D̄−e_j)/C_j ⇔ U_ij ≥ 0; D̄ cancels at every cost ratio; both sides decidable. CONFIRMED. The "[open] costlier side", L and T_ij are gone (diff L69–78 → L69–73).
2. Linearity (L71): for fixed d_i, d_j, Δ₁(d) = −mean_s[x_s·d + ½dᵀG_s d] with the same per-sequence G_s that define G_D (squared error ΨᵀΨ/n and CE ΨᵀH_ℓΨ/n are both sums over points), so U = mean_s u_s exactly; no G⁺ solve, no D(x_D). Check: DERIV17_check/check17.py, |mean_s u − U(x_D, G_D)| = 4.3e-14. CONFIRMED.
3. **S9 (STRUCTURAL; R-H2a, R-H1; S8's required fix applied only in part).** S4's objective is E[Δ_c] "over the batch draw" (L46, L68), so U_ij's target is E_batch[C_jΔ₁(d_i) − C_iΔ₁(d_j)]: each design's step d_i depends on its batch reading (x̂, η̂, the gain). L71 and L81 read the SE "from the paired per-sequence values ... on the common reference set", i.e. conditional on the batch(es) drawn. That SE omits the batch component σ_a²/B of E12 (b), so 2 SE is too small for the quantity the decision needs. My rev 1.6 fix said "E12 per-unit; crossed over batches; dof factor per E12 C4" (this note, rev 1.6 round, item 2 fix); the "crossed over batches" part is not in rev 1.7. Toy (not a bench fact; DERIV17_check/check17.py md5 9f2b0aed…, out.txt md5 84ae0f48…): one batch with the per-sequence SE misses E_b U by more than 2 SE in 23.1% of draws (nominal ≈4.6%); B = 8 batches with E12 (b)'s two-term SE, 0.1% (conservative, as E12 (b) states). On CE the information share of the one-step split is large (F20: 0.954, preliminary), so the batch component is not small on the bench either.
   Fix: U_ij is read on B batches crossed with the common reference set F, the same batch used for both designs in each cell (paired by batch and by sequence), with E12 (b)'s two-term SE (optionally MS_e-corrected) and its batch dof (B − 1) under E12 (e)'s stated factor; state B. A single batch gives a statement about that realised step only, labelled so, and cannot rank designs. The same applies to S5's paired differences (L81 "SE from the per-sequence spread").
4. Cap-set states (L76): there S4 uses the measured decrease; U formed from per-sequence measured decreases ΔL_s(d_i), ΔL_s(d_j) is still linear and E12 applies unchanged (with the band/kink caveat of E12 (c)4 for any scale band). State that the same U rule is used with measured decreases there (W17).
5. Family-wise rate (L73): with both sides now decidable the per-pair rate is two-sided; under a normal-units convention P(|z| > 2) = 0.0455, ×3 pairs = 0.137 ≤ "about 15%" — arithmetic CONFIRMED for large dof. With B batches as the units (item 3), the dof is B − 1 and the per-pair rate is larger (E12 C4: 0.184 at 2 dof, 0.139 at 3, 0.086 at 7) — W16.
6. Earlier findings: S5 (D̄ objective) CONFIRMED unchanged; S6 (no D̄ estimator needed) CONFIRMED — D̄ [open], not used (L68, L74); S7 CONFIRMED gone; S8 CONFIRMED except item 3 above. W8, W9 (L68), W10–W13 (subsumed: dominance/equal cost are special cases of U; d fixed independently of F kept in L71), W14 (L72) CONFIRMED. W15 applied (L73), see W16.

### Checklist
- 1 (R-H7): readings Δ̂₁, measured decreases, C; no missed prediction's object read as an input; N̂_eff/T* plug-ins carried as an observation with spread (L59–61). PASS.
- 2: U's SE is exact (linear, no first-order step) once the right units are used; the first-order breakdowns that remain are S2's batch-read η̂ at the cap's kink (handled by L76) and E12 (c)'s band rule. S9 is a units error, not a first-order one. STRUCTURAL as S9.
- 3: no tm4-sourced text changed in this diff.
- 4 (R-H00): decision L6–11, precision L12–14, effort "large" with a reason L15. PASS on presence.

### WORDING (non-blocking)
- W16 (L73): label "about 15% chance" as E12 (e)'s normal-units convention (no probability claimed; BEST_STEP L23), and give it at the dof actually used (B − 1 batches): e.g. 3 × 0.139 = 0.42 at 3 dof.
- W17 (L76): say that at cap-set states the pair rule is the same U with per-sequence measured decreases (linear; E12 applies).

### Row
- R-H0p: PASS. R-H0: PASS (Decision L5–16, Needed? L18–34, Lookups L107–111).
- R-H0a: PARTLY_ANSWERED (the pairwise per-flop ranking at one state is exact in U_ij at order 1; cost model, operator curve and per-flop optimum not given).
- R-H00: PASS (both sides decidable; ties defined; effort stated).
- R-H1: FAIL — S9: the SE named for U is the error of the realised-batch step, not of S4's object E over the batch draw.
- R-H1b: N/A (no code). R-H2: PASS.
- R-H2a: FAIL — S9: the stated per-sequence SE understates the error the decision needs (toy 23.1% vs 4.6% nominal); E12 (b)'s crossed SE meets it at little extra cost.
- R-H3: PASS. R-H6: PASS. R-H7: PASS. R-H8: PASS. R-H11: PASS. R-H14: PASS (finding narrows; converging).
Required fix: S9 — read U_ij (and S5's paired differences) on B batches crossed with F, paired by batch and sequence, with E12 (b)'s two-term SE and B − 1 dof; state B. W16, W17 with it.
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=fab36b41f35b57eea2e3f043498aaf5f items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=fab36b41f35b57eea2e3f043498aaf5f items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Rev 1.8 delta round — theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: 80b8546 FRAME_DIFF: read (CHARTER +1 line: "Rankings of published optimizers are not results"; rev 1.8 keeps SOAP/Adam/Muon "side by side (no bar)" as references only and headlines no ranking of them — obeyed)
Contract: bs_optimizer/active/inbox/2026-11-30_1808_active-admin_DERIV-perflop-update-rev1.8.md, md5 1bbe661d0c3be8be68a6dc842d764bcc (verified). Diff read against rev 1.7 (fab36b41…). Check: $SCRATCH/hn_logs/held/masters/theory5/DERIV18_check/check18.py (md5 e2f21f15ec50c36c1c5992c5c11d8942), output check18_out.txt (md5 7a6c4c60fc378548c4187641b2ee3ec3).
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1808_active-admin_DERIV-perflop-update-rev1.8.md | S4's target is the expectation over the batch draw, so U_ij is read on B batches crossed with the reference set F.

RULINGS (touched): L21 "no partial sum is a result" — S4's objective labelled [truncation: order 1 …], never the target: obeyed. L22 "the kernel is the one at the end of the step" — kernel at θ labelled a truncation (S2 marks): obeyed. L23 "No distributional form (no Gaussian) is assumed" — the 0.26 / 0.42 sums are labelled E12 (e)'s normal-units convention, "not a probability claim": obeyed. L189 per-mode CE — "on CE there is no per-mode form": obeyed. L191 "Anything about more than one step or about the final loss" — S4 "Not claimed: optimality over a run (§8 L191) [open]"; L and T choices [model]: obeyed.

R-H0p (whole revision) — PASS. Options/readings restated: the update is chosen by S4's pairwise U_ij at fixed state and information, a one-step [truncation: order 1, kernel at θ] objective, with cap-set states read from measured decreases (W17 applied); reference optimizers side by side, no bar; R is the rough ρ̂ with cap-set steps classified (CHARTER L390/L397); no fraction, damping, trust level or distributional form enters a decision. Nothing presents an end-loss or multi-step result as theory.

S9 against the 1.7→1.8 diff — RESOLVED as theory:
- E12 (b) applies to U exactly: z_bs = C_jΔ₁(d_i^b)_s − C_iΔ₁(d_j^b)_s, with d_i^b, d_j^b built from batch b and fixed before F is read, is a crossed batch × sequence table; the two-term SE² = Var_b/B + Var_s/|F| has expectation Var(z̄) + σ_e²/(B|F|) (E12 (b), exact moment identity, C1). The stated "conservative by exactly σ_e²/(B|F|)" and "batch term B − 1 dof" are right. Pairing by batch (both candidates from the same b) is what makes the batch term a paired contrast. Toy (not a bench fact; check18, B = 8, |F| = 256, fixed costs): U misses its true value by > 2 SE 7.7% of the time against P(|t₇| > 2) = 0.086.
- W16: P(|t₇| > 2) = 0.0856, ×3 = 0.257 ≈ 0.26; at 3 dof 0.418 ≈ 0.42 (check18 by quadrature; E12 C4 0.086/0.139). Labelled a convention: CONFIRMED. W17 applied: CONFIRMED.
- S1 cost split (CHANGES 2) checked against $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt L4–5 (arm 1 s5): parts train 5.1, rot 2.2, perseq 3.0, jvp 3.0, series_x 106.2, pool 87.5, late 46.4, total 253.4; step = 119.5 (106.2 the K = 32 root test), diagnostics = 133.9. "about 120 F … 106 F … about 134 F" CONFIRMED (see W19 on the convention).
- Earlier findings S5–S8, W8–W15: unchanged in the diff and still hold.

NEW STRUCTURAL S10 (R-H00, R-H1; consequence of S9's fix, not a new direction): no named measurement produces U's reading. S4 (L72–76) and S5 (L86) read candidates' paired Δ₁ "at the same state, … on the same B = 8 batches crossed with the same reference set F", and L76 says "The measurement contracts carry it". The table "Measurements DERIV needs, named" (L98–105) does not contain such a measurement: the signed/under-audit candidates read different states, sets and batch designs — D3 rev 3.6 late states k ∈ {500, 545, 585}, F = 2048 sequences seed 31002, one batch per state (D3 L8–11); D4 rev 2.2 k ∈ {300, 500, 550}, 64 batches (seeds 41000–41063) × set A (D4 L7–8, L18); D6 its own. Cross-contract pairs cannot be paired by batch or sequence, and their states differ, so S4's ranking and S5's tie threshold have no data source. (Rev 1.7's "common reference set" had the same gap; I did not flag it then.) Fix: name the measurement that produces U — a common-protocol readout (each candidate's step built from the same B = 8 batches at the same states, all scored on one F, with its cost) — either as a new named task in the table or as a stated carry into D3/D4/D6's RUN notes with the common states, batch seeds and F named; until then S4's ranking is [open] for cross-contract pairs.

NEW STRUCTURAL S11 (R-H7; checklist item 1): L107 "M-op's and S1's R rows cite the p7r5_item2 why-task: normalise u before the root test, and project x onto range(G) for a lagged Ĝ." and L64/L105 cite P7i2 rev 1 (0bdad002…) as "the operator-lag measurement". p7r5_item2 is an open miss and P7i2 rev 1 is under theory audit, not passed and not run; its (H1) diagnosis is the proposer's reading. S4 chooses refresh L (L83, "The L and T choices …"), which reads the operator lag. A rule adopted from an unaudited diagnosis of an open miss, with no hold, is the R-H7 case. Also the projection target is wrong as written: for a lagged operator the right-hand side must lie in the range of the operator being inverted, Ĝ_L = G_{k−L} (ESTIMATORS E9; E11 lagged paragraph: "(H1) must hold for G_k on the product set, for the ḡ used" concerns the comparison metric G_k), so "range(G)" should be "range(Ĝ_L)" with the G_k-metric comparison stated separately. Fix: mark lagged-operator inputs and the refresh-L choice [open] pending P7i2's audit and scored run (a hold line), cite P7i2 as pending only, and drop or re-label L107's projection rule as the why-task's hypothesis.

WORDING (non-blocking):
- W18: L86 "(SE from the per-sequence spread)" contradicts the same sentence's "E12 (b) two-term SE"; delete the parenthetical.
- W19: the 120/106/134 F split is in summary_v4.txt's "series_flops convention", not FL1 (matrix products only); label it so (S1 says it does not reuse other counters' totals).
- W20: L80 allows data-dependent (CG-to-tolerance) counts "read per state". If any compared candidate's C is estimated from the same batches, U's SE must include C's sampling error or use counts fixed in advance (CG-k); check18's toy (C sd 15%) gives 37% misses beyond 2 SE when C's noise is ignored. D3/D4/D6/M-op's CG-k use fixed counts, so no current pair reads this; state the restriction.
- W21: state that ρ̂'s pool (and any η̂/c* set) is disjoint from F (E12 setting: F independent of everything selected).

Row:
- R-H0 PASS (Decision with precision and "Effort: large" with reason L23; Needed? L26–36; Lookups L112–116). R-H00 FAIL (S10: the precision item's tie threshold and S4's ranking have no named data source). R-H0a PARTLY_ANSWERED (unchanged: derivation plus named measurements).
- R-H1 FAIL (S10: the object S4 reads is not produced by any named measurement). R-H1b N/A (no code). R-H2 PASS (rough ρ̂, cap-set classified). R-H2a PASS for S9's SE form; W20 conditional. R-H3 PASS (truncations marked). R-H6 PASS (B = 8 disclosed; the decision reads 2 SE at the stated dof). R-H7 FAIL (S11). R-H8 PASS (tm4's predictions carried, cited L127–132; no new run). R-H11 PASS (1-seed/single-problem labels kept). R-H14 PASS (revision changes each round; no loop).
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=1bbe661d0c3be8be68a6dc842d764bcc items=R-H0a
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=1bbe661d0c3be8be68a6dc842d764bcc items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round: DERIV rev 1.9 delta (theory_admin:tm5 fork, 2026-11-30)
RULES_AT: cb34432 HEAD: 398b61a FRAME_DIFF: read (CHARTER +1 line: "Rankings of published optimizers are not results"; DERIV's S4 output keeps SOAP/Adam/Muon side by side as yardstick, "no bar" — compliant)
DECISION: which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1815_active-admin_DERIV-perflop-update-rev1.9.md | Until S5-common exists, every cross-contract pair is [open].

RULINGS (touched): L21 "no partial sum is a result" — S4's objective labelled [truncation: order 1 …], never the target; OWNER QUESTION kept for a partial sum as the update: obeyed. L22 "the kernel is the one at the end of the step" — kernel at θ labelled a truncation (S2 marks): obeyed. L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — "No distributional model" (S3); family-wise sum labelled a convention: obeyed. L24 "a theoretical object that can't ever be computed" — Why question: obeyed. L189 per-mode CE form not proved — S2/S4 CE weight-space only: obeyed. L191 "Anything about more than one step or about the final loss." — "Not claimed: optimality over a run (§8 L191) [open]"; refresh L and horizon T [model]: obeyed.

R-H0p (whole live text, L1–135 plus rev 1.9 CHANGES) — PASS. Options/readings restated: the update is chosen by S4's pairwise U_ij at one state and one 𝓘_{t−1}, a one-step [truncation: order 1, kernel at θ] objective; cap-set steps read on measured decreases and classified "may have left R", never "inside"; ρ̂ a rough estimate (factor 2, CHARTER); no fraction/damping/trust input; no reference optimizer is a bar; lagged-operator inputs held. Nothing treats a theory object as a design option. Allowed.

S10 against the 1.8→1.9 diff — RESOLVED as a theory matter:
- Every DERIV use of U and of S5's paired differences is now tied to S5-common or [open]: L95 "Until S5-common exists, every cross-contract pair is [open]"; D3/D4/D6 "cited for their within-task readings only". No pair is read before the readout exists.
- The protocol is specified enough for E12 (b)'s crossed design: common states (SOAP CE seed 5, k = 150/300/500/550, θ md5s given), B = 8 batch seeds 41000–41007, F = 1024 sequences seed 31021, "each built per batch at each state", estimation sets disjoint from F (set D seed 31001 for η̂, c*; ρ̂ pool seed 31003), overlap checked and printed. Each candidate's step is a function of its batch and of sets other than F, so U is linear in the per-sequence F readings (as checked in rev 1.8, DERIV18_check).
- F seed 31021 is distinct from every named estimation set: D3's F 31002, D4's set D 31001 and set A, ρ̂ pool 31003, batches 41000–41007 (D4's 41000–41063 overlap the batches, not F; fine — batches are the crossed factor).
- Arm consistency with the signed contracts is a matter for S5-common's own contract (W23), since nothing is read before it exists.

S11 against the diff — RESOLVED: L107-type adoption removed ("p7r5_item2's diagnosis … is not adopted as a rule … held [open] with the lag (R-H7)"); S3 "Operator lag and refresh L: held [open] until P7i2 passes its audit and is scored … No lagged-operator input is used meanwhile"; E11 cited as merged theory (ê(L) form, size open). Nothing rests on P7i2.

Confirmed: W18 (parenthetical gone; L86 now "E12 (b) two-term SE"), W19 (series_flops units, "not FL1"), W20 (CG costs fixed counts or with printed sampling error, L80), W21 (sets disjoint from F, S5-common item). Cost relabel: CE 119.5/115.0 F step (106.2 root test) + 133.9 F diagnostics matches the rev 1.8 check of summary_v4.txt; MSE ~970/965 design-only labelled "computed from code and settings" — a count from code, labelled so: acceptable.

Checklist:
1. R-H7 (open misses): oh1v4_T6_bias / oh1v4mse_T6_bias (SCORED missed 17:51–52, why-task active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md) bear on S3's χ̂ bias/lag statement and its OH1v4 plug-ins (N̂_eff, T*). No DERIV branch reads them before validation: S4's decision is U from S5-common's measured decreases, and S2/S4 predictions are checked against S5-common before S4 is used (L97). So not blocking; cite it (W22). P7i2 (failed rev 1; rev 1.1 under audit): held. MSEgap: MSE held. OK.
2. First-order forms: E12 (b) SE exact (no first-order step); S2's batch-η̂ first order excluded at cap-set states (binding-states item); Thm 3's first-order χ̂ terms are [truncation] and their early-k breakdown is exactly the open miss above (W22). Decisions are not read there.
3. tm4-sourced text: S2 identity, S4 D̄ relation and Prop 1.3 re-derived in rounds 1.4–1.8 (DERIV14–18 checks); unchanged in this diff.
4. R-H00: next decision, precision (15%, ties to S5's error) and "Effort: large" with reason all present.

WORDING (non-blocking):
- W22: S3's "χ̂ variance and lag (Thm 3)" item — cite the open miss oh1v4_T6_bias/oh1v4mse_T6_bias (why-task 2026-11-30_1751): the corrected-estimator bias check missed (CE 0.002–0.008 at k > 300 against < 1e-3; diagnosed as a readout mismatch, not a theory gap); S3's first-order bias claim for χ̂ waits on that why-task.
- W23: S5-common's contract must state each candidate's estimators at B = 8 and how they relate to the signed protocols: D4's A3 uses Σ̂ "across-batch estimate, 62 dof" from 64 batches (D4 rev 2.2 L21, L57); at B = 8 that is 6 dof, a different and noisier arm; D6's arms need m̂_{t−1} (and G̃d_{t−1}) at replayed SOAP states — say whether SOAP's m or a D6 trajectory memory. Otherwise S5-common scores different arms than D4/D6 signed.
- W24: "Stages and owners" still maps tm4's "unaudited theory/inbox files (committed ed04e4c)"; stages 3–5 and Prop 1.5 are now merged in theory/PERFLOP.md (cb291018, tm5 check). Cite the merged text.
- Trim the CHANGES history (am3's stated plan).

Row:
- R-H0 PASS (Decision L6–21 with precision and "Effort: large" + reason; Needed? L23–39; Lookups L131–135).
- R-H0a PARTLY_ANSWERED (as listed L25–31; not given: cost model in shapes, cross term size, operator error-vs-cost, per-flop optimum).
- R-H00 PASS (S10 resolved: the ranking's data source is named; ties to S5's measured error defined).
- R-H1 PASS (U is produced by S5-common; stand-ins named: d_GN, d_(k), ρ̂, F5 pool). R-H1b N/A (no code; S5-common's code gets its own trace).
- R-H2 PASS (rough ρ̂, cap-set classified). R-H2a PASS (E12 (b) two-term SE, B − 1 dof; CG cost errors handled).
- R-H3 PASS (orders/truncations marked with parameters: order 1, k, K, T, L, B).
- R-H6 PASS (B = 8 and 2 SE disclosed conventions; 15% from DSCOUT cost spread, reasoned; no underived constant in a final statement).
- R-H7 PASS (P7i2 held; MSE held; T6 bias miss not read by any branch before validation — W22).
- R-H8 PASS (predictions numeric, tm4's carried and labelled; S5 fact-based labelled). R-H11 PASS (single-problem, 1 seed, preliminary labels). R-H14 PASS (new item; revisions each narrowed by new findings — not a loop).
R-H0a: PARTLY_ANSWERED
SIGN gate=DERIV role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 items=R-H0a
ROW: PASS
SIGN gate=DERIV role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Item-9 re-check (estimator independence) — theory_admin:tm5 fork, 2026-11-30 (COORD term 2; FORK_CHECKLIST item 9, owner rule)
Rule: every estimator's inputs are independent of the quantity it scores, or the dependence is stated and its bias bounded. Re-checked on the current contract 9dafd87207ce1a86bcbda3b4e6bc5352 (DERIV_active.md CONTRACT line). Full table: $SCRATCH/hn_logs/held/masters/theory5/item9_recheck.md.
- PASS: Delta_1(d_k) per sequence on F (d_k from batch/memory, eta-hat and c* on D, all disjoint from F); U_ij's E12 (b) SE; S5-common's eta-hat and c* on set D (L96).
- S-I9 (STRUCTURAL; R-H1, R-H2a; my own escape, found by this re-check): S2/S3's design scale eta-hat (L50, L56, L58, L86, L109; S3 "eta* ratio bias [open] (O4: a biased ratio)") leaves the numerator's data source unstated. With the numerator <x-hat, u> built from the reading/memory that defines u = -G~+ x-hat — the design-candidate form in D3/D1 and the D6 code — the scale is a self-projection with a systematic overshoot, measured 5.7-17.6x (D3 SCORED, D3_theory.md) and every D6 arm cap-set (D6_theory.md). S3 names only the ratio noise, not this term, and S4 would rank designs on mis-scaled steps. My rev 1.4-1.9 rows passed S2/S3 without checking the numerator's inputs.
- Fix: S2 defines eta-hat = -g_I . u/(u^T G-hat u) with g_I read on data independent of x-hat and of the batch reading that builds u (set D, or fresh xsep sequences as oh1.py xfit=1/xsep=1 L1044-1057), its shared num/den ratio bias stated first order; S3 adds "self-numerator scale <x-hat,u>: systematic overshoot 5.7-17.6x (D3, CE), not an admissible design scale"; S4 scores no candidate on it, or labels it.
ROW: FAIL
SIGN gate=DERIV role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 items=R-H1,R-H2a

## S-I9 reclassified (owner: item 9 flag-not-block) — theory_admin:tm5 fork, 2026-11-30 (COORD term 2; FORK_CHECKLIST item 10)
Decision: S-I9 does not fail rev 1.9 on any hard item other than item 9, so it becomes a FLAG/WORDING item and the row returns to PASS.
Reasoning (rev 1.9 text, md5 9dafd87207ce1a86bcbda3b4e6bc5352):
- No DERIV decision reads a design's η̂ by itself. S4's ranking runs only through the pairwise rule on measured, crossed one-step decreases (L77, L81). Every cross-contract pair stays [open] until S5-common exists (L103). S2/S4 predictions are checked against S5-common's measured decreases before S4 is used (L104).
- S5-common, DERIV's own readout, reads η̂ and c* on set D (1024 sequences, seed 31001), disjoint from F and from the batches (L96). That is an independent numerator, so DERIV's own measurement is not self-dependent.
- S2's identity is exact at whatever scale the step uses (η_c = min(η̂, ρ̂), L50, L56). Its mark already limits the first-order form to "a batch-read η̂ away from the cap's kink" (L58). At cap-set states S4 uses S5's measured decreases (L86). So a self-numerator η̂, whose step goes to the cap, is read on measurement, not on the order-1 value.
- The self-numerator overshoot sits in the design contracts, where it was measured and fixed: D3 and D6 rev 4.7/4.8 and S5COMMON rev 1.3 use ḡ_D.
FLAG / WORDING S-I9 (for the next DERIV revision): S2/S3 should name the data source of the design scale η̂'s numerator. Known bias: a self-numerator ⟨x̂, u⟩ with u built from the same memory overshoots the independent-numerator scale by 5.7–17.6× (D3_theory.md: η*_m/η*_D = m·u/g_D·u at D3's states). D6 rev 4.6 (bench_d6_onestep.py L489–492) went to the cap on 52–64 of 64 batches as a result. List the self-numerator in S3 as a cost shortcut with that measured bias, not as the scale O4 defines.
My earlier "Item-9 re-check" FAIL (above) is superseded by this section.
ROW: PASS
SIGN gate=DERIV role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=9dafd87207ce1a86bcbda3b4e6bc5352 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
