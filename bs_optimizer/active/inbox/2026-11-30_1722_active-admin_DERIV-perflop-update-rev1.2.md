# DERIV (rev 1.2): the accuracy-per-flop-optimal update, derived from the best step's pieces (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** every piece of the batch best step d_B (BEST_STEP §7, Thm 10) has to be estimated in training (L24: it is never computed). Which estimators of those pieces, at what precision and refresh, give the largest expected one-step loss decrease per flop, and what update follows?
**Restatement.** Goal: the highest accuracy per flop the theory allows, no bar (charter §1). Reference: d_B; d_GN = −G⁺x̄ and d_(k) are stand-ins (DESIGN O1, §1). Stage: charter §3 stage 4, the main line (CHARTER L422, 68c9b8f). The update is stated for CE; MSE is [open] until MSEgap is scored. Single-problem facts only (L408), labelled so. RULES_AT 1708912 HEAD 68c9b8f FRAME_DIFF read.

## Decision (R-H00)
- **Next decision:** which update the next design contract implements. Each piece gets an estimator, a precision and a refresh:
  - memory: the gain target and estimator, and the transported prior;
  - operator: the estimator of G⁺, DESIGN O1/O2;
  - scale: O4, or O5 at order k;
  - the rough R estimate.
  Every later design names the DERIV statement it derives from (owner item 2). Recombined Muon/SOAP/Adam steps are references or tests only. DSCOUT's fact-based ranking is kept as a reference and superseded by S4 for design choice.
- **Precision:** S4's predicted decrease per flop must resolve differences of about 15% between candidates. Candidates closer than that are ties for the next contract, decided by memory per parameter. Reason: DSCOUT's candidates D3, D4, D6 are each estimated at 1.55–1.8× SOAP per step (DSCOUT rev 2 L19–23, a contract's estimates), so their costs differ by at most 1.16×. If S5 measures S2's error above 15%, S4 ranks only to S5's measured error and states the ties.
- **Effort: large.** A multi-stage derivation, each stage audited by a separate theory instance. No GPU in DERIV itself; the measurements it needs are named below.
- **Stop:** S4's CE update is stated with its marks, and every input is labelled measured, derived or open.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given:
  - BEST_STEP Thms 9, 10.1–10.2, 11–13;
  - DESIGN M1–M4, O1–O5;
  - ESTIMATORS E1 (exact), E4, E7, E9–E11;
  - MEMORY_GAIN Lemma 0(ii), Thm 3(ii)–(iv), Thm 5, 5W (a)–(b) and 5W §3(b) for Ĝ ≠ G; Thm 7 (an OWNER QUESTION if used);
  - TOOLS T1 items 1–3 (the per-step settings' optimality condition).
  Not given: a cost model in shapes; the cross term's size for a stand-in prior; the operator error-versus-cost curve; any per-flop optimum.
- **R-H0b: PARTLY_MEASURED.**
  - FL1 is a convention, not a measurement, and its F is the yardstick bench's only; each BENCH2 problem has its own F.
  - F20: 0.954 in nats is the two-state mean (0.983 at θ_150, 0.872 at θ_500 as shares); 1 seed, preliminary.
  - F5: a pooled weight-basis stand-in, rate 0.02, not Thm 12's χ_k; 1 seed.
  - F21: CE k32 is within 2× of the reference; along the GN direction on MSE it is up to 75.84× early (estimate-relative, 1 seed); r_lin is "excluded".
  - MF3 (3 seeds); MF2 preliminary (knowledge/muon/FACTS.md L242).
  - DSCOUT rev 2's costs are a contract's estimates, not facts. No fact gives an estimator error-versus-cost curve.
- **R-H0c: NOT_DONE_BEFORE.** S1 extends DESIGN §4's per-quantity Flops and Memory columns (L142–159; refresh judged "by the O3 error per flop", L153) into a model in shapes, B, k, r, L, and reconciles §4's "a SOAP step is about 3F plus its basis work" with FL1. S2 derives what A1 stage 3 measured with stand-in corners (P2/F20; ACCOUNTS (5) and its addendum; E8; DESIGN §5). M-op's diagonal arm does not settle OH4 (on hold). D2 (held in DSCOUT rev 2 for the polar-map statement) is covered by S3-op/M-op only if a theory statement makes the polar map a Ĝ⁺ estimator; until then it stays held. OH6 (on hold) is a different object.
- **So the task is:** a derivation, plus named measurements for what the theory leaves open.

## Stages and owners
tm4's unaudited theory/inbox files (committed ed04e4c) map as follows: stage 1 → S0+S2; stage 2 → S3-info; stage 3 → S3-op and the M-op spec; stage 4 → S2-scale, S3 η* and R; stage 5 → S4 and the open list. The active side owns S1, the cost model. The costs inside tm4's stages 2–4 are provisional until S1 is merged and reconciled there. S5 stays with the measurement tasks. Each stage is audited by a theory instance that did not write it.
- **S0 inventory.** Map each piece of d_B to its statement and mark, citing DESIGN §5. Citations only.
- **S1 cost model (a).** Cost per step in F (FL1: matrix products only) and memory per parameter, as exact counts in shapes (d_in, d_out), B, k, r, L.
  - Derive per component, citing code file:line and md5s as FL1 does: G-products, jvp (O4), NS-k and CG-k on G, Kronecker/SOAP basis and refresh, per-sequence gradients for ς̂², the transported prior (M2 order j), O5 at order k, rough R (root test K).
  - Do not reuse the F18/F20 totals (that counter runs ~4.9× high).
  - Marks: [exact as a count]; [model: cost amortised over L steps; §8 L191] for refresh L and horizon T; LLM shapes [truncation: dense layers; shapes as parameters].
- **S2 the one-step excess of a step built from estimates (b)** (tm4's text). For d̂ = −η̂·Ĝ⁺(m⁻ + gν), with m⁻ the predictable transported prior and g the gain, expected given 𝓘_{t−1} over the batch draw and targets (Thm 9 per batch; Thm 10.2 average). Its excess over d_GN(x̄) (= d_(1) only when in R; it differs from the excess over −G⁺x by a rule-independent constant) is the sum of four terms:
  - **info:** ½𝔼(x̂−x)ᵀW(x̂−x) with W = η̂²Ĝ⁺GĜ⁺, in 5W §3(b)'s form, P = 𝔼x̃x̃ᵀ of the transported prior, bias included [exact, second moments, predictable g, η̂, Ĝ];
  - **operator (+scale):** E11 at the true gradient, u_op = −Ĝ⁺x against d_GN = −G⁺x, plus ½(η_c − η*(u_op))²u_opᵀGu_op [exact for Φ₁; (H1)–(H3)];
  - **cross:** 𝔼(x̂−x)ᵀAG(A−B)x [exact identity; sign not fixed; zero only if Ĝ = G; measured or bounded, never dropped];
  - **scale on the real loss:** at the capped scale η_c = min(η̂, ρ̂(u)), ρ̂ a rough R estimate (CHARTER L401, factor 2). Where order k is a choice, value it on O5's order-k line model along u (exact on [0, ρ(u)), DESIGN O5). Where η* ≥ ρ̂, Φ₁'s value at η* is not a decrease and is not used (E10).
  - Marks: [exact for Φ₁ with predictable η̂, g, Ĝ; truncation: order 1 outside the line scale, kernel at θ (not end-of-step, L22), CE G loss to order 2; batch-read η̂ → first order (5W §3(c))]. CE: weight-space per-tensor information term only (per-mode CE not proved, L189). Order k with R beyond O5's line result is [open].
- **S3 each estimator's error against its cost.**
  - ς̂² (E1) [exact].
  - χ̂ variance and lag (Thm 3) [truncation: first order in T^{-1/2} and drift; finite 4th moments], with measured plug-ins (N̂_eff CE late median 203, T*), labelled, not the missed OH1v4 predictions.
  - η* ratio bias [open] (O4: a biased ratio).
  - Operator: M-op, with cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) at the same ḡ (E9 projection) for every estimator at a state; NS-k/CG-k per-eigenvalue residuals exact (DESIGN O2.5–6), their G-weighted size measured.
  - No distributional model.
- **S4 the per-flop optimum (c), CE only.** Maximise (D_c − S2 excess)/(S1 cost) over the stated set, with D_c the capped decrease of S2's scale item. The objective is labelled [truncation: order 1 outside O5's line scale; kernel at θ], never the target.
  - Stationarity: the marginal decrease per flop is equal across pieces and equal to the achieved D/C [exact given S1–S3, continuous choices]. Otherwise a finite search. The L and T choices carry S1's [model] mark.
  - Output: the CE update with its marks, side by side with SOAP, Adam and Muon (no bar). Not claimed: optimality over a run (§8 L191) [open].
  - MSE: [open] until MSEgap's arms are scored with their R-H2b diagnosis (R-H7; as D6 rev 4.3).
- **S5 validation (R-H3).** S2's predicted one-step decreases against the measured ones (D3, D4, D6), including D3's cap-set states, before S4 is used. A miss goes to R-H2b.
- **OWNER QUESTION (only if S4 selects it):** weighting beyond 5W (approved, L409), Thm 7 shrinkage, or a partial sum as the update (§1 L21, L23).

## Predictions (tm4, DERIV_theory.md L32–41, inserted)
- S0 [exact] citations (90%). S1 [exact count] + [model] (90%); per-sequence gradient cost at LLM shapes stays [open] (70%).
- S2 ends [exact for Φ₁ …] (80%); the cross term is [open] as a sign and measured (85%); order k with R stays [open] (95%).
- S3: operator term has no closed form for Kronecker/diagonal (90%).
- S4: a stationarity condition plus closed forms for single pieces only (75%); CE-only update with MSE [open] (80%); ≥ 5 items open at the end (80%).
- S5 [fact-based]: S2 within 1.5× of measured at ≥ 2 of 3 CE states (55%); worse at cap-set states (60%).

## Measurements DERIV needs, named
| Task | Quantity it settles | Used in |
|---|---|---|
| D3 (signed rev 3.1 f6142a70; rev 3.3 under audit) | scale: the share of the line-optimum headroom that O4 recovers, incl. cap-set states | S2-scale, S3 η*, S5 |
| D4 (signed rev 2) | info, gain target: 5W g*_{G̃,c} vs pooled g*_I at SOAP's G̃ and a common c*; "≥ 20% of A2's decrease at ≥ 2 of 3 late states with paired SE ≤ ⅓ of the difference" (D4 rev 2 L7) | S2 info, S4, S5 |
| D6 (signed 1f3b9b07) | info: the transported prior's error P (w_a vs w_b) and T*, CE | S2 info (P), S3 χ̂, S5 |
| MSEgap (rev 5.2; no result yet, RUNS L450–453 stopped) | its own question: why gain = ppool ends at 11.35/10.63× floor against 3.99/3.93 for gain = const on MSE | the MSE release of S4 |
| BENCH2 (rev 2, nothing run) | tuned references and their own F per problem | S1 shapes, S4 side by side, the §8 test |
| D1 (signed rev 2 71156bec; rev 2.1 under audit) | two operator reference points: c²_op per optimizer on block μ against its own memory, with each operator's FL1 flop cost on block μ | S3-op, S4 |
| **missing: M-op** | cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) at a common ḡ against cost, for diagonal, Kronecker, NS-k and CG-k at common states (reusing D1's six Muon states and F20's SOAP tensors) | S3-op, S4 |
- **D1 runs as signed; M-op extends it.** The c²_op/cost printout goes into D1's RUN-note carry list by the active admin's route (a CARRIED line or a round).
- M-op's and S1's R rows cite the p7r5_item2 why-task: normalise u before the root test, and project x onto range(G) for a lagged Ĝ.

## Cost
Agent effort: S0–S4, about 5 theory/inbox submissions with separate audits. No GPU. The measurements run under their own contracts.

## Lookups
- Theory: as R-H0a; BEST_STEP §0–§1, §7, §8 L189, L191; ESTIMATORS E2, E5, E8. New mathematics: S0–S4, in theory/inbox.
- Facts: FL1; F5, F20, F21 (preliminary); MF2 (preliminary), MF3; DSCOUT rev 2 (estimates).
- Tried before: A1 stage 3 (P2/F20, ACCOUNTS (5)); OH4, OH6 (on hold); DSCOUT; D2 (held); DESIGN §4.
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.2)
1. STRUCTURAL (tm4 S1): S2's info term is now in the step's metric W, the operator term is at the true gradient, and the cross term is stated; the M-op row uses a common ḡ.
2. STRUCTURAL (tm4 S2 + active S-A1, option (a)): scale at η_c = min(η̂, ρ̂); order k valued on O5's line model; Φ₁ at η* ≥ ρ̂ not used; S4's objective labelled a truncation; S5 checks cap-set states.
3. STRUCTURAL (tm4 S3, R-H7): S4 is CE only; MSE [open] until MSEgap is scored.
4. STRUCTURAL (km2, R-H00): precision restated as 15%, with ties and S5's error.
5. WORDING: tm4 W1–W8; km2 W1–W9 (F20 mean, F21 CE-only, DSCOUT estimates, F5/MF2/MF3 labels, MSEgap no result, per-problem F, S1 file:line and no F18/F20 totals); cm W1–W8 (DESIGN §4 columns, ownership map, A1 stage 3/ACCOUNTS (5)/OH4/D2, "D1 runs as signed"); active W1–W4; tm4's predictions inserted.
