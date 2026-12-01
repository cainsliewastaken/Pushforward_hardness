# DERIV (rev 1.1): the accuracy-per-flop-optimal update, derived from the best step's pieces (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** every piece of the batch best step d_B (BEST_STEP §7, Thm 10) has to be estimated in training (L24: it is never computed). Which estimators of those pieces, at what precision and refresh, give the largest expected one-step loss decrease per flop, and what update follows from them?
**Restatement.** Goal: the highest accuracy per flop the theory allows, no bar (charter §1). Reference: d_B and its order-k stand-in d_(k) (DESIGN §1). Stage: charter §3 stage 4, the main line (CHARTER appendix "The theory is the novel part: derive, don't recombine", 68c9b8f). Theory master tm4 with this proposer; each stage is merged into theory/ as it goes; it goes ahead of new design contracts. Single-problem facts only (L408), labelled so. RULES_AT 1708912 HEAD 68c9b8f FRAME_DIFF read.

## Decision (R-H00)
- **Next decision:** which update the next design contract implements. Each piece gets an estimator, a precision and a refresh: memory (gain target and estimator, the transported prior), operator (estimator of G⁺, DESIGN O1/O2), scale (O4, or O5 at order k), and the R estimate. Every later design names the DERIV statement it derives from (owner item 2); recombined Muon/SOAP/Adam steps are references or tests only.
- **Precision:** the candidates' ranking by predicted one-step decrease per flop, correct to a factor of 1.5. DSCOUT's candidates differ by about 1.5–2× in cost per step (DSCOUT rev 2 L21), so a finer ranking changes no choice.
- **Effort: large.** A multi-stage derivation, each stage audited by tm4. No GPU in DERIV itself; the measurements it needs are named below and run under their own contracts.
- **Stop:** S4's update is stated with its marks, and every input is labelled measured, derived or open. Each stage also has its own stop.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given (cited, not re-derived):
  - BEST_STEP Thm 9 (expected loss given 𝓘, no distributional form); Thm 10; Thms 11–13.
  - DESIGN M1–M4 and O1–O5 (O3: the G-norm error is the order-1 excess; O4: the η* closed form; O5: the order-k scale on [0, ρ(u))).
  - ESTIMATORS E1 (ς̂², |B|−1 dof, exact), E4, E7, E9–E11 (E11: the excess ½dᵀGd(1−cos²_G)).
  - MEMORY_GAIN Lemma 0(ii) (gain excess S(ĝ−χ)²), Thm 3 (horizon, drift), Thm 5 and 5W (pooled targets), Thm 7 (shrinkage; an OWNER QUESTION if used).
  Not given: a cost model; the joint excess of a step built from estimates, with cross terms; any per-flop optimum. The theory has no flop count (§0–§8).
- **R-H0b: PARTLY_MEASURED.**
  - FL1, a convention not a measurement: SOAP 4.14 F, Adam 3 F, Muon 3.44 F; F = 1.51e8 flops.
  - DSCOUT rev 2 cost estimates.
  - F20: information share 0.954 at θ_150 (1 seed, 2 states, preliminary).
  - F5 (preliminary); F21 (rough R, k32, within 2×); MF2 and MF3.
  No fact gives an error-versus-cost curve for any estimator of G⁺.
- **R-H0c: NOT_DONE_BEFORE.** DESIGN §4 lists the hyperparameters without costs. OH6 (on hold) tunes SOAP's settings, a different object. DSCOUT ranked candidates by facts. C9 and C10 are untouched.
- **So the task is:** a derivation, plus named measurements for what the theory leaves open.

## Derivation plan (one theory/inbox submission per stage, audited and merged by tm4)
- **Ownership (per tm4):**
  - tm4's forks: S0+S2, S3-info, S3-op with the M-op spec, S2-scale with S3 η* and R, and S4 with the open list.
  - The active side (this proposer): S1, the cost model on FL1.
  - S5 stays with the measurement tasks.
- **S0 inventory.** Map each piece of d_B to its statement and mark. Citations only. Stop when merged.
- **S1 cost model (a).** Cost per step in F (FL1: matrix products only) and memory per parameter for each estimator, in shapes (d_in, d_out), B, k, readings r and refresh L.
  - Memory: m, ς̂² (E1), χ̂ (Thm 3/5/5W), and the transported prior at M2 order j.
  - Operator: diagonal, Kronecker/SOAP basis, NS-k on G, CG-k on G.
  - Scale: O4 (one jvp), O5 at order k. R: root test at K, r_lin.
  - Marks: [exact as a count]; [model: cost amortised over L steps; §8 L191] for refresh L and horizon T; LLM extrapolation [truncation: dense layers; shapes as parameters].
  - Stop when the table and formulas are merged.
- **S2 the one-step excess of a step built from estimates (b)** (tm4's text). Take d̂ = −η̂·Ĝ⁺(m + ĝν) on Φ₁ at θ (Ω none or L2). The expected excess over d_(1), "expected given 𝓘_{t−1}, over the batch draw and targets (Thm 9 per batch; Thm 10.2 average)", is the sum of:
  - **info:** Lemma 0(ii)/Thm 5/5W, with P = the error of the transported prior, M2 order j. Transport is not a separate term; it enters only through P.
  - **operator:** O3/E11, under (H1)–(H3), ḡ ∈ range(G).
  - **scale.**
  - **cross terms.**
  - Marks: [exact for Φ₁ with predictable η̂ and gain; truncation: order 1, R dropped, kernel at θ (not end-of-step, L22), CE G loss to order 2]; a batch-read η̂ → first order (5W §3(c)). Order k with R is [open] beyond O5's line result. Cross terms that cannot be signed are [open], not dropped.
  - Stop when merged.
- **S3 each estimator's error against its cost.**
  - ς̂² (E1) [exact].
  - χ̂ variance and lag (Thm 3) [truncation: first order in T^{-1/2} and drift; finite 4th moments].
  - η* ratio bias [open] (O4: a biased ratio, size not derived).
  - The operator's cos²_G per Ĝ⁺ estimator against cost is measured (M-op); no closed form is claimed.
  - No distributional model. Stop: each error is a formula, or a named measurement with its precision.
- **S4 the per-flop optimum (c).** Maximise (Φ₁ decrease of d_(1) minus the S2 excess)/(S1 cost) over the stated set.
  - Stationarity: the marginal decrease per flop is equal across pieces and equal to the achieved D/C [exact given S1–S3, continuous choices]; otherwise a finite search.
  - Output: the update with its marks, and its predicted decrease per flop next to SOAP's, Adam's and Muon's, side by side.
  - Not claimed: optimality over a run (§8 L191) [open], tested only by measurement (BENCH2-type, facts-based).
  - Stop when merged.
- **S5 validation (R-H3).** S2's predicted one-step decreases against the measured ones (D3, D4, D6 readouts); a miss goes to R-H2b before S4 is used.
- **OWNER QUESTION (raised only if S4 selects it):** weighting beyond 5W (5W is approved, L409), Thm 7 shrinkage, or a partial sum as the update rather than as a truncation (§1 L21, L23).

## Measurements DERIV needs, named
| Task | Quantity it settles | Used in |
|---|---|---|
| D3 (signed f6142a70) | scale term: the share of the line-optimum headroom O4's η* recovers along SOAP's direction (paired Z rule) | S2-scale, S3 η*, S5 |
| D4 (signed rev 2) | info term, gain target: at SOAP's G̃ and a common scale c*, whether 5W's g*_{G̃,c} buys ≥ 20% more one-step decrease than the pooled g*_I at ≥ 2 of 3 late CE states (oracle P̂, Σ̂ from 64 readings) | S2 info, S4 gain choice, S5 |
| D6 (signed 1f3b9b07) | info term: the transported prior's error P (w_a vs w_b, priors m̂_{t−1} and m̂_{t−1} + G̃d_{t−1}) and T* on CE | S2 info (P), S3 χ̂ horizon, S5 |
| MSEgap | info term on MSE: whether the pooled object fails under heterogeneous χ | S2/S3 for MSE |
| BENCH2 | tuned references per problem (multi-step, facts-based); shapes per problem for S1 | S1 shapes, S4 side by side, the §8 test |
| D1 (signed rev 2 71156bec) | M-op operator term: two reference points | S3-op, S4 |
| **missing: M-op** | the operator term: cos²_G (E11) against cost for diagonal, Kronecker, NS-k and CG-k estimators of G⁺ at common saved states, CE and MSE | S3-op, S4 |
- **D1 held for M-op.** Readout (2) gives two reference points (per-optimizer c²_op on block μ against its own memory, with each operator's flop cost on block μ), not Ĝ⁺ estimators. D1 runs first, as signed (rev 2, 71156bec). Its RUN note prints each c²_op and its operator flop cost, not only Q_op, labelled "different trajectories". M-op's contract adds the theory's Ĝ⁺ estimators at common states, after S2 is merged.

## Cost
- Agent effort: S0–S4, about 5 theory/inbox submissions, each with a tm4 audit. No GPU or node. The measurements run under their own contracts: D1, D3, D4 and D6 on the login-GPU lane, already signed; M-op later.

## Lookups
- Theory: BEST_STEP §0–§1, §7, §8 L191; DESIGN §0, §1, §5, M1–M4, O1–O5; ESTIMATORS E1, E2, E4, E5, E7, E9–E11; MEMORY_GAIN Lemma 0, Thms 3, 5, 5W, 7; TOOLS T1, T2. New mathematics: S0–S4, all to theory/inbox.
- Facts: FL1 (convention); F5, F20, F21 (preliminary); MF2, MF3; DSCOUT rev 2 costs.
- Tried before: DSCOUT (ranked by facts); OH6 (on hold, a different object); DESIGN §4 (no cost model).
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.1)
1. STRUCTURAL (tm4 pre-check): S2 replaced by tm4's text. Transport moves into the info term's P; the conditioning is now Thm 9 per batch with the Thm 10.2 average; operator hypotheses (H1)–(H3); order k with R is [open]. The measurements table follows: D6 settles P and T*.
2. WORDING (marks): χ̂ [truncation: first order in T^{-1/2} and drift; finite 4th moments]; η* bias [open]; refresh/horizon [model: amortised over L; §8 L191]; S4 stationarity text.
3. WORDING: stage ownership stated (tm4's forks; S1 active side; S5 with the measurements).
4. STRUCTURAL (D1 disposition): "park D1" becomes "D1 held for M-op". D1 runs first as signed, with c²_op and operator cost printed; the table row is added.
5. WORDING: D4's row cites D4's contract content.
