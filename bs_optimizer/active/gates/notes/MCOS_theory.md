# MCOS rev 1: theory audit (theory role, dispatcher fork, job 20261213-235657_MCOS_audit_db91)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 78f2379f771493a24b1d2fd4dc3eb61a
HEAD: 491832e
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?

## Premise check, PASS (R-H0p)
No option treats the cap or R as a choice, no reference optimizer is a bar, nothing is called a theory result, and no step is taken. The reading is about the memory at one state, so BEST_STEP §8 is not touched.

## Answerable by the theory, PASS (R-H0a)
Theorems 3.1 to 3.3 give the transport term and the gain's form. They give no size for either at a state. The sizes are a measurement.

## Decision value, PASS (R-H00)
Effort is small (one script, about 1 min). The filter of Theorem 3.3 uses both items (a gain applied to a transported prior), so the outcome only orders them. The contract says so (L15).

## Estimator and object, FAIL with two findings (R-H1, R-H2a)

M1 (must). L39 to L47: the statistic does not measure the split the DECISION asks about. The memory's error as an estimate of the current gradient is m − ḡ(θ_k): batch noise Σw_i ξ_i plus the lag Σw_i ḡ(θ_i) − ḡ(θ_k). This is the reading-minus-truth of Theorem 3.3 applied to SOAP's memory. Q = |m|² − c²/S keeps only the part of m off ḡ(θ_k). It drops the lag along ḡ(θ_k), the amount of the current gradient that m lacks, which is pure old-gradient error.
DF21's readings at θ_150 show that this decides the class. |g_D| = 0.1572 and its half-split error is 0.3338 × 0.1835 = 0.061, so σ² ≈ 32 × 0.061² = 0.12 and V = σ²/19 ≈ 0.0063. |m⁻| = 0.0772, so |m|² ≈ 0.0063 and Q ≈ 0.0063. Then ρ ≈ 1, class "noise". The memory's whole error is |m − ḡ|² = |m|² − 2 m·ḡ + |ḡ|² with |ḡ|² ≈ 0.1572² − 0.061² = 0.021, so |m − ḡ|² ≈ 0.026 and V/|m − ḡ|² ≈ 0.24, class "old gradients". These are estimates: |m| is taken from |m⁻| (m = 0.9 m⁻ + 0.1 ĝ, ĝ not printed) and σ² from one half-split. The two statistics still give opposite next items.
Fix: replace Q by E = |m|² − 2c + S, unbiased for |m − ḡ|² given m, and read ρ = V/E with the same thresholds. 1 − ρ is then the lag share. No ratio c²/S is left in the rule. Q may stay as a printed column.

M2 (must). L34 to L39: every energy is Euclidean in weight space, and the contract neither names this as a stand-in nor states its error. The loss of an error η in the gradient estimate is ½ηᵀMη with M = P̃ᵀGP̃ (Proposition 5.3; ½ηᵀG⁺η at the exact operator). Directions can differ in weight by orders of magnitude, so a factor-2 reading on the Euclidean ratio does not carry to the step.
Fix: print the same split in the step's loss metric, with m and each group gradient passed through SOAP's operator P (returned by soap_parts) and inner products taken as (P a)ᵀG(P b), G from forward-mode products on sequences that are in no group (256 sequences, 96 vectors: about 2,300 F, 3.5e11 flops; G is the order-2 cross-entropy truncation, named). This ratio decides the reading. The Euclidean ratio is printed beside it. If cost must stay lower, keep the Euclidean rule and let it order the two items only where both ratios give the same class.

## Other items
R-H1b: PASS. m as bias-corrected after the call's update agrees with bench/d3_scale.py L568 and L578. Training batches are sequential fresh slices of make_pool(K) (d3_scale.py L279, bso.py L64 to L67), B = 32, so V with one batch's noise energy over 19 is the right size and D and F are draws from the same distribution.
R-H2: N/A. R is not read.
R-H2b: N/A. Nothing has run.
R-H3: PASS. σ² at θ_k for past states and the dropped dependence of later θ on earlier noise are stated (L42). Because of that dependence the noise and lag parts are not orthogonal, so ρ is a ratio and can exceed 1.
R-H6: PASS. The thresholds 0.5 and 0.25 and the 5-of-6 count are disclosed conventions in a reading labelled preliminary.
R-H7: PASS. No method is built.
R-H8: predictions below.
R-H11: PASS. One seed, labelled preliminary.
R-H14: PASS. First contract for R20.

## Predictions (R-H8)
The theory does not decide these sizes. They rest on DF21 (θ_150), F22 and F4. The values at the other five states assume the θ_150 regime carries over, so their ranges are wide. rho is the contract's V/Q. rhoE is M1's V/|m − ḡ|², Euclidean. No prediction is made for the loss-metric ratio: no fact holds it.
The cosine is a replay of F22 and should land within 0.0006.
PREDICT: mcos_ce | cos_105 | 0.0474 0.0486 | MCOS_theory cosine check
PREDICT: mcos_ce | cos_150 | 0.0484 0.0496 | MCOS_theory cosine check
PREDICT: mcos_ce | cos_305 | 0.0084 0.0096 | MCOS_theory cosine check
PREDICT: mcos_ce | cos_500 | 0.0744 0.0756 | MCOS_theory cosine check
PREDICT: mcos_ce | cos_545 | 0.1204 0.1216 | MCOS_theory cosine check
PREDICT: mcos_ce | cos_585 | 0.1594 0.1606 | MCOS_theory cosine check
PREDICT: mcos_ce | rho_150 | 0.5 1.5 | MCOS_theory DF21 estimate
PREDICT: mcos_ce | rho_105 | 0.2 1.5 | MCOS_theory
PREDICT: mcos_ce | rho_305 | 0.3 1.5 | MCOS_theory
PREDICT: mcos_ce | rho_500 | 0.3 1.5 | MCOS_theory
PREDICT: mcos_ce | rho_545 | 0.3 1.5 | MCOS_theory
PREDICT: mcos_ce | rho_585 | 0.3 1.5 | MCOS_theory
PREDICT: mcos_ce | rhoE_150 | 0.12 0.45 | MCOS_theory DF21 estimate
PREDICT: mcos_ce | rhoE_105 | 0.1 0.5 | MCOS_theory F4
PREDICT: mcos_ce | rhoE_305 | 0.1 0.7 | MCOS_theory
PREDICT: mcos_ce | rhoE_500 | 0.1 0.7 | MCOS_theory
PREDICT: mcos_ce | rhoE_545 | 0.1 0.8 | MCOS_theory
PREDICT: mcos_ce | rhoE_585 | 0.1 0.8 | MCOS_theory

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | Q = |m|² − c²/S: the energy of m off ḡ. ρ = V/Q.
QUOTE: bs_optimizer/knowledge/facts/DF21.md | |x| 0.1572, |m⁻| 0.07717
QUOTE: bs_optimizer/theory/THEORY.md | The information term is in the step's own metric $M$
ROW: BLOCK
VERDICT: BLOCK (M1, M2)

# MCOS rev 2: theory audit (theory role, dispatcher fork, job 20261214-000604_MCOS_audit_9887)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 c93864b76ea171639b2dd23ba42f8197
HEAD: 6d363c5
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?

Read: the committed text (commit d5ff032). The working tree holds one uncommitted change at L46 (H's seed 31097 to 31061, md5 9f7031ad). It is a seed number on a set that is in no group; no item below depends on it.

## M1 of rev 1: closed
E = |m|² − 2c + S is unbiased for |m − ḡ|² at given m: m comes from the training stream, D, F and H from other draws, so E[mean g_j] = ḡ and E[S] = |ḡ|². ρ = V/E keeps the lag along ḡ. The weights w_i = 0.1·0.9^(k+1−i)/(1 − 0.9^k) over k calls sum to 1 and their squares to 1/19 at these k.

## M2 of rev 1: closed
|a|²_M = (Pa)ᵀG(Pa) is Proposition 5.3's information metric M, the step scale cancels in ρ_M, and ρ_M decides. H is independent of D, F and m, so the energies stay unbiased in the metric. Code: `bench/d3_scale.py` soap_parts returns m after the call (no bias factor; the factor is at measure(), as the contract says) and P as a linear map on any vector; `bench/stepgap.py` Gv holds the cross-entropy weighting. P's denominator includes ĝ, so P is not independent of the part of η that ĝ carries; named in the contract.

## Items
R-H0p: PASS. No cap, no bar, no step; nothing is called a theory result.
R-H0a: PASS. Theorems 3.1 to 3.3 give the forms, no size at a state.
R-H00: PASS. Effort small; three outcomes, each with its next contract.
R-H1, R-H1b: PASS (above).
R-H2: N/A. R is not read. R-H2b: N/A. Nothing has run.
R-H2a, R-H3: PASS. σ² at θ_k for past states, order-2 G and 256 sequences are stated.
R-H6: PASS. Thresholds and the 5-of-6 count are disclosed conventions in a preliminary reading.
R-H7, R-H11, R-H14: PASS.
R-H8: lines below.

## Not blocking
N1. V is an expected noise energy and E_M holds one realisation of m's noise. If few directions carry M, the realised value scatters around V by about sqrt(2/r_eff), r_eff = (tr)²/tr(·²) of the group noise covariance in M. r_eff comes from the stored tangents at no extra cost; printing it says whether a factor-2 reading is one realisation's scatter.
N2. The jackknife SE of E does not carry H's draw (stated).

## Predictions (R-H8)
The theory does not decide these sizes. The rev 1 lines above stand for the cosine checks, rho_k (ρ_Q) and rhoE_k (ρ_E): those quantities are unchanged. rhoM_k is new. No fact holds any quantity in the step's metric, so the ranges rest only on the Euclidean estimates (DF21 at k = 150, F4 at k = 105) widened in both directions; they are low-confidence.
PREDICT: mcos_ce | rhoM_105 | 0.1 0.8 | MCOS_theory F4 widened
PREDICT: mcos_ce | rhoM_150 | 0.1 0.8 | MCOS_theory DF21 widened
PREDICT: mcos_ce | rhoM_305 | 0.1 0.9 | MCOS_theory
PREDICT: mcos_ce | rhoM_500 | 0.1 0.9 | MCOS_theory
PREDICT: mcos_ce | rhoM_545 | 0.1 0.9 | MCOS_theory
PREDICT: mcos_ce | rhoM_585 | 0.1 0.9 | MCOS_theory

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | **ρ_M = V_M/E_M decides.** Printed beside it: ρ_E = V/E (Euclidean)
QUOTE: bs_optimizer/theory/THEORY.md | The information term is in the step's own metric $M$
ROW: PASS
VERDICT: PASS

## Scoring (job 20261214-030218_MCOS_score_judgement_eb35, HEAD f7552e6)
SCORED: mcos_smoke | contract RUN line only; every PREDICT line above names mcos_ce | exit 0, MCOS OK, MCOS RUN OK, SELFTEST stats OK, REPLAY rel 0 at k=15 and k=35, PROVENANCE UNCHANGED ($SCRATCH/hn_logs/node/mcos_smoke.log L7-L10, L44-L47) | not scorable | CPU code smoke at cut sizes (states 15, 25, 35; D = 16); its ρ values are not readings and no range above is changed by them

## Scoring (job 20261214-053502_MCOS_score_judgement_aa7a, HEAD 9e9676f8)
Run mcos_ce: $SCRATCH/hn_logs/node/mcos_ce.log (md5 e6c8acf15d987084e32227e703e8e38d), exit 0, MCOS RUN OK, TREE CLEAN, SELFTEST stats OK, F1c 58/58, replay rel 0. 1 seed (5), CE, published SOAP's trajectory: preliminary.
SCORED: mcos_ce | cos_105, 150, 305, 500, 545, 585 | 0.04779, 0.04877, 0.008698, 0.07459, 0.1209, 0.1603 (L15-L26) | 6 of 6 hit | the replay reproduces F22's cosines
SCORED: mcos_ce | rho_105 to rho_585 (rho_Q) | 0.964, 1.024, 1.026, 0.985, 0.961, 0.998 (L34-L69) | 6 of 6 hit | Q drops the lag along g, as M1 of rev 1 said: rho_Q is near 1 at every state
SCORED: mcos_ce | rhoE_105, 150, 305, 500, 545 | 0.192, 0.236, 0.363, 0.625, 0.717 (L33-L61) | 5 hits |
SCORED: mcos_ce | rhoE_585 | 0.933, SE 0.022 (L68) | MISS (predicted 0.1-0.8) | target: the range carried the theta_150 regime to late states; the theory sizes neither part
SCORED: mcos_ce | rhoM_105, 150, 305, 500, 545 | 0.109, 0.121, 0.236, 0.501, 0.498 (L32-L60) | 5 hits |
SCORED: mcos_ce | rhoM_585 | 0.978, SE 0.062 (L67) | MISS (predicted 0.1-0.9), within 2 SE of the bound | same cause as rhoE_585
Reading (L71-L78), by the contract's rule: not ordered (old gradients 3, noise 2, mixed 1; 5 of 6 needed). k = 500 counts as noise by 0.0006 with SE 0.029; the outcome does not depend on it.
V/sigma^2 = 0.0526 at every state by construction, so the rise of rho_E with k is the fall of E/sigma^2 (0.274 to 0.056; L29-L70). [reading, not proved] Theorem 3.2's transport term is proportional to the past steps, which the decay shrinks late in the run; this run does not measure that. No THEORY.md statement is contradicted.
