# DERIV (rev 1.9): the accuracy-per-flop-optimal update, derived from the best step's pieces (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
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
  - Cost cannot separate D3, D4 and D6 at 15% until S1's exact counts exist, because DSCOUT's costs are ±50% estimates (km2).
  - With tm4's S5 prediction (S2 within ×1.5 at ≥ 2 of 3 CE states, 55%), S4's likely resolution is S5's error, not 15%, so D3/D4/D6-type choices will likely tie. That outcome is defined, and it changes no rule.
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
- **S0 inventory.** Map each piece of d_B to its statement and mark, citing DESIGN §5. Citations only. Stop when merged.
- **S1 cost model (a).** Cost per step in F (FL1: matrix products only) and memory per parameter, as exact counts in shapes (d_in, d_out), B, k, r, L.
  - Derive per component, citing code file:line and md5s as FL1 does: G-products, jvp (O4), NS-k and CG-k on G, Kronecker/SOAP basis and refresh, per-sequence gradients for ς̂², the transported prior (M2 order j), O5 at order k, rough R (root test K).
  - Do not reuse the F18/F20 totals (that counter runs ~4.9× high).
  - Step cost and diagnostic cost are separated wherever a design's cost is cited. OH1 v4, split by loss (km3's relabel, committed), in series_flops units (the logs' counter, not FL1):
    - CE: 119.5 / 115.0 F step (106.2 F of it the root test), plus 133.9 F diagnostics;
    - MSE: design-only about 970 / 965 F, from the cap on the 256-sequence pool every step (oh1.py L1001–1005; the 850.4 F pool step is computed from code and settings, and labelled so), plus about 116 F diagnostics.
    The old "~250 F/step" is not a design cost. S1 counts the step only and lists diagnostics separately.
  - CG-to-tolerance costs are either fixed counts (a set iteration number) or read per state with their own sampling error, which is printed.
  - Marks: [exact as a count]; [model: cost amortised over L steps; §8 L191] for refresh L and horizon T; LLM shapes [truncation: dense layers; shapes as parameters].
  - Stop when merged.
- **S2 the one-step excess of the step taken (b)** (tm4's text, rev 1.2 note).
  - Setting: the step is d = −A x̂ with A = η_cĜ⁺, η_c = min(η̂, ρ̂(u)) its own scale; ρ̂ is a rough R estimate (CHARTER L401, factor 2). x̂ = m⁻ + gν, with m⁻ the predictable transported prior and g the gain. x is the full-data gradient of J; its conditional mean given 𝓘_t is x̄, J̄'s gradient (Thm 9). B = G⁺; x̃ = x − m⁻.
  - Expectation: given 𝓘_{t−1}, over the batch draw and targets (Thm 9 per batch; Thm 10.2 average).
  - Identity: Φ₁(d) − Φ₁(−Bx) = ½(x̂−x)ᵀAGA(x̂−x) + ½xᵀ(A−B)G(A−B)x + (x̂−x)ᵀAG(A−B)x, all at the one scale η_c. The terms:
    - **info:** W = AGA = η_c²Ĝ⁺GĜ⁺ (5W §3(b)), P = 𝔼x̃x̃ᵀ, bias included.
    - **operator (+scale):** E11 at u_op = −Ĝ⁺x against d_GN = −G⁺x, plus ½(η_c − η*(u_op))²u_opᵀGu_op; print (H3) u_opᵀGu_op > 0. (H1) is exact for the CE full-data gradient (per-point sums are 0); E9's projection is a numerical safeguard.
    - **cross:** E[· | 𝓘_{t−1}] = (g−1)(tr(MP) + bᵀMm⁻), with M = AG(A−B) and b = E[x̃]. It vanishes when g = 1, or when ηĜ⁺ = G⁺ on range(G). Otherwise its sign is not fixed; it is measured or bounded, never dropped.
  - The scale is the rule η_c = min(η̂, ρ̂), not a fourth term. Steps at η_c = ρ̂ are "cap-set (rough ρ̂)": they may have left R and are classified, never called inside R (CHARTER L390, L397).
  - Excess over d_GN(x̄) (= d_(1) only when in R) differs from the excess over −G⁺x by the rule-independent ½E‖G⁺(x − x̄)‖²_G.
  - Marks: [exact for Φ₁ at the step's own scale with predictable η, g, Ĝ; truncation: order 1, kernel at θ (not end-of-step, L22), CE G loss to order 2; first order in a batch-read η̂ away from the cap's kink (5W §3(c))].
  - CE: weight-space per-tensor information term only (L189). Order k with R beyond O5's line result is [open].
  - Stop when merged.
- **S3 each estimator's error against its cost.**
  - ς̂² (E1) [exact].
  - χ̂ variance and lag (Thm 3) [truncation: first order in T^{-1/2} and drift; finite 4th moments]. Plug-ins carry their 3-seed spread:
    - N̂_eff late median 203.1 / 125.0 / 161.1 (s5 / s6 / s7). S3's 1/N̂_eff terms (b_alt = 2/(T·N̂_eff)) are carried over the range 125–203, a factor of 1.6;
    - T* late median 56.2 / 56.7 / 61.1 (s5 / s6 / s7), with T 56 / 57 / 61; T ≥ 150 on 12% of tensor-steps (s5).
    - Label: "plug-in estimate (MEMORY_GAIN Thm 3), OH1v4 arm 1 (gain=ppool, our design's trajectory), CE, k ≥ 300, 1 run per seed, single-problem; an observation, not a knowledge fact". Sources: `$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s{5,6,7}_a1.json` (md5 9827064c…, 63248db7…, b9d3ca82…; RUNS L370–379); SCORED oh1v4_ce_a1_s5_Neff and _T (OH1v4_theory.md L221–222). Not the missed OH1v4 predictions.
  - η* ratio bias [open] (O4: a biased ratio).
  - Operator lag and refresh L: held [open] until P7i2 passes its audit and is scored (R-H7; P7i2 rev 1, 0bdad002, failed the theory row). E11 already prices the lag as operator error: ê(L) = 1 − cos²_{G_k}(u_L, d), with ê(L)'s size [open]. No lagged-operator input is used meanwhile.
  - Operator, by M-op: cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) at a common ḡ (E9) per estimator. NS-k/CG-k per-eigenvalue residuals are exact (DESIGN O2.5–6); their G-weighted size is measured.
  - **An operator piece's per-flop value under noise** (merged PERFLOP Prop. 1.3: −Φ₁ = D₁ − I − O − X, with O = D₁(1 − cos²_G) at the operator's own scale, E11; the held stage-3 audit gives the numerical illustration, 186.3 vs 8.9): its value is δ(D₁cos²_G) − δI − δX, i.e. the change of the full-information decrease minus the changes of the information term (its weight AGA moves with Ĝ) and of the cross term X. It is not D₁·δcos²_G. M-op therefore prints the information weight and the cross term per estimator, beside cos²_G.
  - No distributional model.
  - Stop: each error is a formula, or a named measurement with its precision.
- **S4 the per-flop optimum (c), CE only.**
  - Objective: maximise E[Δ_c]/(S1 cost), with Δ_c the design step's own expected capped decrease. Order 1 gives D̄ − E[S2 excess at η_c], with D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}], common to all designs compared at the same state θ_t and information 𝓘_{t−1} (not across trajectories). On squared error it equals PERFLOP Prop. 1.4's ½Σ E e_k²; on CE there is no per-mode form (L189). The expression equals −E Φ₁ of the capped step. D̄'s absolute value is [open]: no estimator of it is named, and S4 does not need one (next item). Do not use D_GN(x̄): it is short by C = ½E‖x − x̄‖²_{G⁺}, which shrinks with batch size, so it would bias the batch/memory choice. Check: tm4 `$SCRATCH/hn_logs/held/masters/theory4/deriv13_check/check.py` (md5 8632fe23…, out.txt 982e8e1b…), equal to 1e-14 at b = 4, 16, 64 under non-Gaussian laws. Where order k is a choice, add O5's order-k line correction along u (it converges uniformly on [0, η₁], η₁ < ρ(u), DESIGN O5; at η_c = ρ̂, a rough factor-2 estimate, the line may lie beyond ρ(u), E7) [truncation: k].
  - **Ranking without D̄ (S6–S8).** For candidates i, j at one state, D̄ − e_i = Δ₁(d_i), so (D̄ − e_i)/C_i ≥ (D̄ − e_j)/C_j ⇔ U_ij = C_jΔ₁(d_i) − C_iΔ₁(d_j) ≥ 0. D̄ cancels at every cost ratio [exact], so either side of a pair can be decided.
    - **Rule:** the pair is settled in U_ij's direction when |U_ij| > 2 SE(U_ij). Otherwise it is a tie at that state.
    - **Reading (S9):** S4's target is the expectation over the batch draw, so U_ij is read on B batches crossed with the reference set F. The pairing is by batch and by sequence: for each batch b, d_i and d_j are built from that batch, and Δ₁(d_i), Δ₁(d_j) are evaluated per sequence on the common F.
      - SE: E12 (b)'s two-term SE, SE² = Var_b(batch means of U)/B + Var_s(sequence means of U)/|F|. It is conservative by exactly σ_e²/(B|F|), and the batch term has B − 1 degrees of freedom. With d fixed independently of F, U is linear in the per-sequence readings, so no D(x_D), G⁺ solve or ½tr(G⁺Σ_D) term enters.
      - B = 8. Cost per candidate per state is B·(C_i + the scoring of Δ₁ on F, about 2|F|/32 F for one jvp and one vjp per sequence block); at B = 8 that is 8× the one-batch readout. The measurement contracts carry it.
      - tm5's toy checks (not bench facts): with one batch and a per-sequence SE, U misses by > 2 SE 23.1% of the time; with B = 8 crossed and the two-term SE, 0.1%. Scripts: `$SCRATCH/hn_logs/held/masters/theory5/DERIV17_check/check17.py` (md5 9f2b0aed…) and `…/DERIV16_check/check16.py` (6db28fc6…).
    - **Cap-set states:** U is applied to the per-sequence measured decreases there (S5), in the same crossed design.
    - **Costs:** C_i, C_j are S1's counts. They are exact only as counts: refresh and horizon amortisation are [model], and CG-to-tolerance counts are data-dependent (read per state, and printed).
    - **Family-wise rate:** each pair uses 2 SE, a per-comparison convention with no family-wise claim (E12 (e)). Under E12 (e)'s normal-units reading (C4), P(|t_ν| > 2) is 0.139 at ν = 3 and 0.086 at ν = 7 (B = 8). For N candidates there are N(N−1)/2 pairs, 3 for D3/D4/D6, so the union-bound sum is 3 × 0.086 = 0.26 at B = 8 (3 × 0.139 = 0.42 at 3 dof). It is labelled a convention, not a probability claim (L23).
    - The continuous-choice stationarity below needs the achieved level D/C, so its absolute value is [open]. S4 uses it only to order nearby choices, and decides through the pairwise rule above.
  - Why this one: it is one evaluation of the step taken, so nothing is subtracted twice. S2's terms attribute its shortfall to the pieces, which gives each piece a marginal value. Order k and the rough R stay valued (active S-A1). The objective is labelled [truncation: order 1 outside O5's line scale; kernel at θ], never the target.
  - Binding states: at any state with a cap-set step among its scored batches, partially or fully binding (the cap's kink; e.g. CE k ≤ 100, bind32 0.25–0.39), S2's first-order batch-η̂ value is not used. S4 uses S5's measured decrease there (D3's cap-set states), or marks the state [open]. No fully binding CE state is in the data; MSE is held.
  - Stationarity: the marginal decrease per flop is equal across pieces and equal to the achieved D/C [exact given S1–S3, continuous choices]; otherwise a finite search. The L and T choices carry S1's [model] mark.
  - Output: the CE update with its marks, side by side with SOAP, Adam and Muon (no bar). Not claimed: optimality over a run (§8 L191) [open].
  - MSE: [open] until MSEgap's arms are scored with their R-H2b diagnosis (R-H7; as D6 rev 4.3).
  - Stop when merged.
- **S5 validation (R-H3).** S5 compares predicted and measured pairwise differences of one-step decrease between candidates at the same state, read on the same B = 8 batches crossed with the same reference set F (E12 (b) two-term SE), so D̄ and the reference-set term ½tr(G⁺Σ_D) cancel. S5's error, and so the tie threshold of the precision item, is the error of those paired differences, with no ½tr(G⁺Σ_D) inflation.
  - **S5-common (DERIV's own measurement; contract to follow).** One common-protocol readout produces every U and every S5 paired difference.
    - States: CE, published SOAP (soap.py d90c23e2…), rate 0.025, seed 5, replayed to k ∈ {150, 300, 500, 550} (θ_150 md5 9fd7c960…, θ_500 md5 abecb63c…, as F20/D4).
    - Batches: B = 8, seeds 41000–41007.
    - F: 1024 sequences, seed 31021.
    - Estimation sets, disjoint from F: η̂ and c* read on set D (1024 sequences, seed 31001); ρ̂ from its own 256-sequence pool (seed 31003). Overlap with F and with the batches is checked and printed.
    - Candidates scored, each built per batch at each state:
      - SOAP's own step (reference);
      - D3's O4 scale on SOAP's direction;
      - D4's arms A1 (pooled g*_I at c) and A3 (5W g*_{G̃,c*} at c*);
      - D6's CE arms (priors m̂_{t−1} and m̂_{t−1} + G̃d_{t−1}).
      D1's Muon readings sit on Muon's own states and are cited as a reference only.
    - Until S5-common exists, every cross-contract pair is [open]. D3, D4 and D6 keep their own signed protocols (D3: k = 500/545/585, 1 batch, F seed 31002; D4: k = 300/500/550, 64 batches, set A) and are cited for their within-task readings only.
  - S2's and S4's predicted one-step decreases are checked against S5-common's measured ones, including cap-set states, before S4 is used. A miss goes to R-H2b. Within-task readings of D3 and D1 (measured decreases; c²_op with its cost) are cited, not their branch verdicts.
- **OWNER QUESTION (only if S4 selects it):** weighting beyond 5W (approved, L409), Thm 7 shrinkage, or a partial sum as the update (§1 L21, L23).

## Predictions (tm4: DERIV_theory.md L32–41, updated L113–116)
- S0 [exact] citations (90%). S1 [exact count] + [model] (90%); per-sequence gradient cost at LLM shapes stays [open] (70%).
- S2 ends [exact for Φ₁ at the step's own scale with predictable η, g, Ĝ; truncation: order 1, kernel at θ, CE loss to order 2; first order in a batch-read η̂ away from the cap's kink] (80%). Cross term (g−1)(tr(MP) + bᵀMm⁻) [exact], its size [open], measured (85%). Order k with R stays [open] (95%).
- S3: the operator term has no closed form for Kronecker/diagonal (90%).
- S4: a stationarity condition plus single-piece closed forms (75%); CE only (90%); ≥ 1 tie at 15% because S5's error exceeds 15% at ≥ 1 state (65%); ≥ 5 items open at the end (80%).
- S5 [fact-based]: S2 within 1.5× of measured at ≥ 2 of 3 CE states (55%); worse at cap-set states (60%).

## Measurements DERIV needs, named
| Task | Quantity it settles | Used in |
|---|---|---|
| D3 (signed rev 3.1 f6142a70; rev 3.3 under audit) | scale: the share of the line-optimum headroom that O4 recovers, incl. cap-set states | S2-scale, S3 η*, S5 |
| D4 (signed rev 2) | info, gain target: 5W g*_{G̃,c} vs pooled g*_I at SOAP's G̃ and a common c*; rule (D4 rev 2 L7, verbatim): "open stage 2 iff at ≥ 2 of the 3 late states (k = 300, 500, 550) A3's paired mean one-step decrease exceeds A2's by ≥ 20% of A2's, with paired SE ≤ ⅓ of the difference" | S2 info, S4, S5 |
| D6 (signed 1f3b9b07) | info: the transported prior's error P (w_a vs w_b) and T*, CE | S2 info (P), S3 χ̂, S5 |
| MSEgap (rev 5.2; no result yet, RUNS L450–453 stopped) | its own question: why gain = ppool ends at 11.35/10.63× floor against 3.99/3.93 for gain = const on MSE | the MSE release of S4 |
| BENCH2 (rev 2, nothing run) | tuned references and their own F per problem | S1 shapes, S4 side by side, the §8 test |
| D1 (signed rev 2 71156bec; rev 2.1 under audit) | two operator reference points: c²_op per optimizer on block μ against its own memory, with each operator's FL1 flop cost on block μ | S3-op, S4 |
| **missing: M-op** (operator lag and refresh L held [open] for P7i2) | cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) at a common ḡ against cost, with each estimator's information weight and cross term (per-flop value δ(D₁cos²) − δI − δX, PERFLOP Prop. 1.3) and (H3) printed, for diagonal, Kronecker, NS-k and CG-k at common states (reusing D1's six Muon states and F20's SOAP tensors) | S3-op, S4 |
- **D1 runs as signed; M-op extends it.** The c²_op/cost printout goes into D1's RUN-note carry list by the active admin's route (a CARRIED line or a round).
- p7r5_item2's diagnosis (normalising u; projecting onto range(G) for a lagged Ĝ) is not adopted as a rule. It is P7i2's unaudited diagnosis of an open miss, held [open] with the lag (R-H7).
- **S5-common:** DERIV's own common-protocol readout (S5 above); contract to follow.

## Cost
Agent effort: S0–S4, about 5 theory/inbox submissions with separate audits. No GPU. The measurements run under their own contracts.

## Lookups
- Theory: as R-H0a; BEST_STEP §0–§1, §7, §8 L189, L191; ESTIMATORS E2, E5, E8. New mathematics: S0–S4, in theory/inbox.
- Facts: FL1; F5, F20, F21 (preliminary); MF2 (preliminary), MF3; DSCOUT rev 2 (estimates).
- Tried before: A1 stage 3 (P2/F20, ACCOUNTS (5)); OH4, OH6 (on hold); DSCOUT; D2 (held); DESIGN §4.
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.9)
1. STRUCTURAL (tm5 S10, R-H00/R-H1): S5-common is named as DERIV's own common-protocol readout. It fixes the states, batch seeds and F seed, lists the candidates, and has its contract to follow. Cross-contract pairs are [open] until it exists, and D3, D4 and D6 are cited for their within-task readings only.
2. STRUCTURAL (tm5 S11, R-H7): every lagged-operator input and refresh L is held [open] until P7i2 passes and is scored. E11 is cited as already pricing the lag (ê(L) = 1 − cos²_{G_k}(u_L, d), size open). P7i2's diagnosis is not adopted.
3. Carry (km3, committed): OH1 cost split by loss. CE 119.5 / 115.0 F step (106.2 F root test) + 133.9 F diagnostics; MSE about 970 / 965 F design-only + about 116 F diagnostics.
4. WORDING: W18 (per-sequence-spread parenthetical deleted); W19 (series_flops units, not FL1); W20 (CG costs: fixed counts, or with their own sampling error); W21 (ρ̂'s pool and the η̂, c* sets disjoint from F).

## CHANGES (rev 1.8, history)
1. STRUCTURAL (tm5 S9, R-H1/R-H2a): U and S5's paired differences are read on B = 8 batches crossed with F, paired by batch and sequence, with E12 (b)'s two-term SE (B − 1 dof). The cost is stated (8× the one-batch readout), and tm5's checks are cited.
2. STRUCTURAL (OHCE W1, audited log check): S1 separates step cost from diagnostic cost. OH1 v4 is about 120 F step (106 F the K = 32 root test) plus about 134 F diagnostics, not 250 F/step (OHCE rev 1, c3f52a23). No 250 F design figure remains.
3. WORDING: W16 (family-wise sum labelled as E12 (e)'s normal-units convention: 3 × 0.086 = 0.26 at 7 dof; 3 × 0.139 = 0.42 at 3 dof); W17 (U on per-sequence measured decreases at cap-set states); P7i2 rev 1 (0bdad002) re-cited for operator lag and refresh L.

## CHANGES (rev 1.7, history)
1. STRUCTURAL (tm5 S8): the pair criterion is now U_ij = C_jΔ₁(d_i) − C_iΔ₁(d_j), with D̄ cancelling at every cost ratio. Each pair is settled either way at |U_ij| > 2 SE, from paired per-sequence Δ₁ readings (E12, exact). L, the lower bound, the contrast T_ij and the "[open] costlier side" are dropped; tm5's toy check is cited.
2. WORDING: W14 (costs exact only as counts; amortisation [model]; CG counts data-dependent); W15 (per-pair 2 SE, no family-wise claim; 3 pairs for D3/D4/D6, up to about 15%).

## CHANGES (rev 1.6, history)
1. STRUCTURAL (tm5 S7, R-H2a): the threshold D*_ij and its "D* ≤ 0" branch are removed. The pair is now one linear contrast T_ij = L(C_j − C_i) − (e_iC_j − e_jC_i), settled "cheaper ranks higher" at T_ij > 2 SE(T_ij), with the SE taken per unit on the common reference set (E12). "Costlier ranks higher" is [open] from a lower bound alone. The costs are exact counts with no error.
2. WORDING: W10 (dominance via Δ̂₁(d_i) > 0 at 2 SE); W11 (relabelling; a lower bound settles one side only); W12 (realised D(x) on the bench, all terms at the same object); W13 (k named before measuring, fixed independently of the reference set).

## CHANGES (rev 1.5, history)
1. STRUCTURAL (tm5 S6, R-H1/R-H2a): S4 ranks by pairwise comparisons in which D̄ cancels (equal cost, dominance) or enters only through the threshold D*_ij, settled by the unbiased one-sided bound D̄ ≥ Δ₁(d_k); otherwise the pair is [open]. D̄'s absolute value is [open], with no estimator. The tie threshold of the precision item is restated through S5's paired differences, without the ½tr(G⁺Σ_D) inflation.
2. WORDING: W8 (Prop. 1.4's form is squared error only; no per-mode CE form, L189); W9 (common only at the same θ_t and 𝓘_{t−1}).

## CHANGES (rev 1.4, history)
1. STRUCTURAL (tm4 S5, R-H0p/R-H1): S4's order-1 objective is now D̄ − E[S2 excess at η_c], replacing D_GN(x̄) − …, which was short by C = ½E‖x − x̄‖²_{G⁺}; tm4's check is cited.
2. WORDING: W5 (O5 is uniform convergence under truncation k, and the line may lie beyond ρ(u) at η_c = ρ̂); W6 (binding states defined operationally, fully binding ones covered); W7 (merged PERFLOP Prop. 1.3 cited, with the stage-3 audit as illustration); km2 W11 (T* for s6/s7: 56.7/61.1).

## CHANGES (rev 1.3, history)
1. STRUCTURAL (tm4 S4, R-H1/R-H2a): S2 is stated at the step's own scale η_c in all three Φ₁ terms; the scale is the rule, not a fourth term. S4's objective is the design step's own expected capped decrease (order-1 value D_GN − E[excess] plus O5's line correction), not D_c minus the excess; the reason is given. At partially binding states the measured decrease is used, or the state is [open].
2. STRUCTURAL (PERFLOP stage-3 audit finding): an operator piece's per-flop value under noise is δ(D₁cos²) − δI − δX; S3 and M-op carry the information weight and the cross term.
3. STRUCTURAL (km2, R-H0b+): N̂_eff carries its 3-seed spread (125–203); T* is given its value and source (R-H12).
4. WORDING: tm4 W1–W4 (cross term's closed form, (H3) print, D3/D1 read for readouts only, x defined); km2 R-H11 labels and W10 (D4 L7 verbatim); the ±50% cost point beside the 15% precision; active W5–W8 (a stop per stage, the likely tie, "cap-set (rough ρ̂)", the N̂_eff label); tm4's prediction update.
(Rev 1.2 CHANGES: see rev 1.2, md5 851286e3.)
