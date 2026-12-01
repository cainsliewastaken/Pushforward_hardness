# DERIV (rev 1): the accuracy-per-flop-optimal update, derived from the best step's pieces (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** every piece of the batch best step d_B (BEST_STEP §7, Thm 10) has to be estimated in training (L24: it is never computed). Which estimators of those pieces, at what precision and refresh, give the largest expected one-step loss decrease per flop, and what update follows from them?
**Restatement.** Goal: the highest accuracy per flop the theory allows, no bar (charter §1). Reference: d_B and its order-k stand-in d_(k) (DESIGN §1). Stage: charter §3 stage 4, the main line (CHARTER appendix "The theory is the novel part: derive, don't recombine", 68c9b8f). Done by the theory master (tm4) with this proposer; each stage is merged into theory/ as it goes. It goes ahead of new design contracts. Single-problem facts only (L408), labelled so.
RULES_AT 1708912 HEAD 68c9b8f FRAME_DIFF read.

## Decision (R-H00)
- **Next decision:** which update the next design contract implements. Five pieces, each named with its estimator, precision and refresh:
  - memory: the gain target and its estimator;
  - operator: the estimator of G⁺ (DESIGN O1/O2);
  - scale: O4 or O5 at order k;
  - transport: M2's order;
  - the R estimate.
  Every design after DERIV names the DERIV statement it is derived from (owner item 2). Recombined Muon/SOAP/Adam steps are references or tests only.
- **Precision needed:** the ranking of candidate configurations by predicted one-step decrease per flop, correct to a factor 1.5. DSCOUT's candidates differ by about 1.5–2× in cost per step (DSCOUT rev 2 L21), so a finer ranking changes no choice.
- **Effort: large.** It is a multi-stage derivation, each stage audited by tm4. No GPU in DERIV itself; the measurements it needs are named below and run under their own contracts.
- **Stop:** S4's update is stated with its marks and every input labelled measured, derived or open. Stages stop individually (below).

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given, cited and not re-derived:
  - Thm 9 (expected loss given 𝓘, no distributional form) and Thm 10 (d_B optimal given 𝓘);
  - Thms 11–12 (ς², χ under their hypotheses) and Thm 13;
  - DESIGN M1–M4, O1–O5 (O3: the G-norm error equals the order-1 excess; O4: η* closed form; O5: order-k scale on [0, ρ(u)));
  - ESTIMATORS E1 (ς̂², |B|−1 dof, exact), E4, E7, E9–E11 (E11: excess ½dᵀGd(1−cos²_G));
  - MEMORY_GAIN Lemma 0(ii) (gain excess S(ĝ−χ)²), Thm 3 (horizon and drift), Thm 5 and 5W (pooled targets), Thm 7 (shrinkage, an OWNER QUESTION if used).
  Not given: a cost model; the joint excess with cross terms between pieces; any per-flop optimum. The theory has no flop count (§0–§8).
- **R-H0b: PARTLY_MEASURED.** Measured or computed so far:
  - FL1 (a convention, not a measurement): SOAP 4.14 F, Adam 3 F, Muon 3.44 F; F = 1.51e8 flops;
  - DSCOUT rev 2 cost estimates;
  - F20 (information share 0.954 of SOAP's one-step split at θ_150; 1 seed, 2 states, preliminary);
  - F5 (pooled gain; preliminary);
  - F21 (rough R, k32, within 2×);
  - MF2/MF3 (Muon references).
  No fact gives an error-versus-cost curve for any estimator of G⁺.
- **R-H0c: NOT_DONE_BEFORE.** DESIGN §4 lists the hyperparameters with no cost model. OH6 (derivative of the gap to set SOAP's settings; on hold) tunes an existing optimizer, while DERIV derives the update. DSCOUT ranked candidates by facts, not by a derivation. C9 and C10 are untouched.
- **So the task is:** a derivation, with named measurements for the quantities the theory leaves open.

## Derivation plan (each stage: one theory/inbox submission by the proposer or tm4, audited and merged by tm4)
- **S0 inventory.** Map each piece of d_B to its theory statement and mark (exact / truncation with its parameter / open). No new proof. Mark: citations only. Stop: the table is merged.
- **S1 cost model (a).** For each estimator of each piece, the cost per step in F (FL1: matrix products only) and the memory per parameter, as functions of layer shapes (d_in, d_out), batch B, order k, readings r and refresh period L.
  - Pieces costed: memory (m, ς̂² by E1, χ by Thm 3/5/5W); operator (diagonal, Kronecker/SOAP-basis, k-step Newton–Schulz on G, CG-k on G); scale (O4: one jvp; O5: order-k series); transport (M2 order j); R (root test K, r_lin).
  - Statement: exact counts under FL1's convention [exact as a count]. LLM-scale extrapolation [truncation: dense layers, shapes as parameters].
  - Stop: the table and formulas are merged.
- **S2 the one-step excess of a step built from estimates (b).** For the order-1 objective Φ₁ at θ (Ω = 0 or L2), the expected excess of d̂ = −η̂·Ĝ⁺(m + ĝν) over d_(1), expected over the batch given 𝓘 (Thm 9, second moments only), equals four terms plus explicit cross terms:
  - the information term: Lemma 0(ii) and Thm 5/5W;
  - the operator term: O3/E11 in the G-norm;
  - the scale term: O4 bias, and O5's order-k correction;
  - the transport term: M2 order j.
  Expected mark: [exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar gain per tensor]. The order-k scale correction is [truncation: k]. Cross terms that cannot be signed are stated [open], not dropped. Stop: merged, with each cross term exact or open.
- **S3 each estimator's error as a function of its cost.**
  - [exact]: ς̂² (E1), χ̂'s variance and lag (Thm 3, second and fourth moments), η*'s ratio bias (E2/E5 sizes; size open).
  - Measured (named below): the operator term's cos²_G for each Ĝ⁺ estimator versus its cost. No closed form at these states; DESIGN O2 gives the forms, not their error.
  - No distributional model is assumed.
  - Stop: each error is either a formula or a named measurement with its precision.
- **S4 the per-flop optimum (c).** Maximise the S2 decrease (d_(1)'s decrease minus the S2 excess) divided by the S1 cost, over the configuration set.
  - Where terms separate, the stationarity condition is "equal marginal decrease per flop across pieces" [exact given S1–S3]. Otherwise a finite search over the stated set.
  - Output: the update, each estimator with its precision and refresh, and its predicted decrease per flop next to SOAP's, Adam's and Muon's, as side-by-side numbers.
  - Not claimed: that the one-step-per-flop optimum is optimal over a run. That is §8 L191 [open], tested by measurement only (BENCH2-type training runs, labelled facts-based).
  - Stop: the update is merged with its marks.
- **S5 validation (R-H3).** S2's predicted decreases against measured one-step decreases at saved states, from D3, D4 and D6 readouts. A miss goes to R-H2b before S4 is used.
- **OWNER QUESTION (raised only if S4 selects it):** a per-direction weighting beyond 5W (5W is already owner-approved, L409), Theorem 7's shrinkage, or any partial sum used as the update rather than as a truncation (§1 L21, L23).

## Measurements DERIV needs, named
| Task | Quantity it settles | Used in |
|---|---|---|
| D3 (signed f6142a70) | scale term: fraction of the line-optimum headroom that O4's η* recovers along SOAP's direction | S2 scale, S3 η*, S5 |
| D4 (signed rev 2) | information term: 5W target versus pooled at a common scale, one-step | S2 info, S4 gain choice, S5 |
| D6 (signed 1f3b9b07) | transport term: GN-diagonal transport's change of the prior error (w_a vs w_b), and T* on CE | S2 transport, S3 χ horizon, S5 |
| MSEgap | information term on MSE: whether the pooled object fails under heterogeneous χ | S2/S3 for MSE |
| BENCH2 | tuned references per problem (multi-step, facts-based); shapes per problem for S1 | S1 shapes, S4 side-by-side, the §8 test |
| **missing: M-op** | operator term: cos²_G (E11) against cost for diagonal, Kronecker, NS-k and CG-k estimators of G⁺ at saved states, CE and MSE | S3 operator, S4 |
- **D1: park D1.** Its readout (2) measures Q_op for Muon's polar map and SOAP's preconditioner against their own memories: a ratio between two published operators. The derivation's operator term needs the error-versus-cost curve of estimators of G⁺ (S3, M-op), and no theory derives polar(m) as one. Its scale readout is D3's quantity (O4's recovered headroom) on a second, non-derived direction. It settles no quantity DERIV needs; it stays signed and available as a reference (Muon row), with no run now.
- M-op gets its own contract after S2 is merged, with the precision S4 needs.

## Cost
- Agent effort: S0–S4, about 5 theory/inbox submissions, each with a tm4 audit. No GPU or node. Measurements: under their own contracts (D3, D4, D6 on the login-GPU lane, already signed; M-op later).

## Lookups
- Theory: BEST_STEP §0–§1, §7, §8 L191; DESIGN §0, §1, §5, M1–M4, O1–O5; ESTIMATORS E1, E2, E4, E5, E7, E9–E11; MEMORY_GAIN Lemma 0, Thms 3, 5, 5W, 7; TOOLS T1, T2. New mathematics: S0–S4, all to theory/inbox.
- Facts: FL1 (convention); F5, F20, F21 (preliminary); MF2, MF3; DSCOUT rev 2 costs.
- Tried before: DSCOUT (fact-ranked); OH6 (on hold; a different object); DESIGN §4 (no cost model). Movement history: new item; stuck loop: no.
