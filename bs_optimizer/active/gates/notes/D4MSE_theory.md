# D4MSE: theory audit (dispatcher fork of the theory expert, job 20261214-014655_D4MSE_audit_b904, HEAD 9124f99)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 5c07cdcc9b8f7ce4db9f9c54258de8bd (md5sum checked). No signature line: the verdict goes in the job's record. The repository had moved to a2d81e2 when this was written; THEORY line numbers below are from that tree (the candidates list the contract cites at L853 is §10.8, now L903).

QUOTE: bs_optimizer/theory/THEORY.md | For squared error, signal and noise of a mode's gradient component both scale with

## RULINGS (best_step/BEST_STEP.md, verbatim; the ones the contract touches)
- §1 L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1 L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §1 L24: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions".
- §8 L191: "Anything about more than one step or about the final loss."
- Obeyed: the arms are one-step order-1 oracle readings with the kernel at θ_k, labelled truncations; no claim about training, the best step or R.

## The object, and what the contrast measures
Theorem 4.13(1), at one realised state with M positive definite: D(g) = c g^T (n + h) - 1/2 c^2 g^T M g. A3's gain is g3 = M^{-1} n / c at c = c*; A2's is the per-tensor pooled gain g_I. With Δ = g3 - g_I,

D(g3) - D(g_I) = 1/2 c^2 Δ^T M Δ + c Δ^T h   [exact for Φ₁]

The first term is non-negative and is the advantage of the weighted target that Theorem 4.13(2) predicts when E[x̃ | past] = 0. The second is first order in Δ (Proposition 4.14: a gain M^{-1} n / c keeps -c h^T δ at a realised state; Theorem 4.13(3)). P1 is the first term alone. The real-loss contrast reads the sum.

On CE the two terms had opposite signs and the second won at all four states (DF63: D_A3 - D_A2 without h 0.0095, 0.0176, 0.0147, 0.0109; with h -0.0009, -0.0036, -0.0076, -0.0072). The contract predicts the same structure on squared error (P5 60%, P6 75%).

## First item, R-H0p: premise check over the whole contract (FAIL on one premise)
- "The leg was held only for MSEgap", "independent of D4.m1's arms", "H = I so G is the kernel on D": hold.
- Premise of L48: a "5W ~ pooled" outcome is evidence that the pooled target should be kept against the weighted one. It does not hold where h is not small against n. There the rule's outcome is set partly or wholly by c Δ^T h, which belongs to the assumption E[x̃ | past] = 0 (m⁻ as predictor), not to the weighting by G̃. L51 asks for D4.m1 on squared error in that case but leaves L48 in force. Must finding M1.

## First item of the role, R-H0a: PARTLY_ANSWERED
- Derived: Theorem 4.9(5), 4.13(2) give the target; the split above gives A3 against A2 under Φ₁ once M, n, h are computed.
- Not derived: the sign of Cov_S(w, χ) on squared error (4.9(6) L362; L368 is a labelled hypothesis), the size of h at SOAP's states, the real-loss contrast (Φ₁ is a truncation). The run is needed.

## Theory to code (R-H1b): bench/d4_onestep.py as installed, against items 1 to 6
| theory quantity | code now | what MSE needs |
|---|---|---|
| loss branch | L155 exits unless ce; L163 LR 0.025 | MSE admitted; rate 0.015 |
| replay equality | L454 requires ref == held exactly | item 3's 1e-4 tolerance with the "not bitwise" label |
| per-sequence score | seq_ce L557 (cross-entropy) | 0.5 Σ_O (z - y)^2, mean over positions, as yardstick_seq.loss_fn |
| u^T G u | uGu_on L569 (diag p - p p^T) | H = I |
| Grams Q_P, Q_Σ, Y, C | per_tensor_grams L642 (HJ = pr J - pr Σ pr J) | HJ = J |
| G v, Π x̃ by MINRES | stepgap.Gv L79 already has the mse branch | none |
| h, Πm⁻ = x - Π x̃ | h_term; Lemma 4.11 covers squared error (H = I) | none |
| pooled gain | gI_full L1056 is per tensor | none |
| A3 gain | g3full L1243, coupled solve of M g = n | none |
| P1 check | exp_excess L1094, check L1250: the form without h | none |

The normalisation is consistent: Gv divides by N = rows x positions and the loss is a mean over positions of a sum over outputs, so G = Ψ_D^T Ψ_D / N as L20 says.

## Other items
- R-H0 Needed?: block present and agrees with the above. R-H00 FAIL: M1 (the outcome-to-decision map).
- R-H1 PASS: x, m⁻, G̃, G, the sets and the oracle label are stated.
- R-H2 N/A (R is not used). R-H2a PASS: the existing one-step script is the smallest computation that gives h, M and the real loss. R-H2b N/A before the run.
- R-H3 PASS with W1. R-H5 PASS. R-H6 PASS: constants listed and disclosed; 1000 MINRES iterations labelled a choice. R-H7 PASS: one-step readings before any training.
- R-H8 PASS with W2. R-H11 PASS. R-H14 PASS. R-S1 to R-S3 PASS.
- Pool identity (item 7): accepted. The targets come from a teacher forward pass under the replay's TF32 setting, so record tokens, targets and the flags; bso.pool_md5 covers tokens only, so the target md5 is new code.

## Findings
Must:
- M1, L48 (with L9, L51). Add to "What each outcome changes": where |Σh| > 0.2 |Σn| at two or more late states, a "not ahead" or undecided outcome does not set the memory target and is not read against the weighted one; the result is recorded with the two terms 1/2 c*^2 Δ^T M Δ and c* Δ^T h per state, and the target decision waits on D4.m1's arms. The script already prints D with and without h, so this costs no computation.

Wording:
- W1, L20: add the solver truncation: Π x̃, hence n and h, comes from MINRES with 1000 iterations. Read n's sensitivity from the printed residuals.
- W2, L40: name the estimator for P4 (one-block (g1_one/c*)/g_I one-block, as DF63 quotes it, or the trS-weighted per-tensor mean); they differ on CE (8.49 against 10.46 at k = 500). L37: P1 is exact for the form without h at full-data gains with M positive definite; say so.
- W3, L45: thresholds() (d4_onestep.py L771, called L1031) raises Stop, and states run in order 150, 300, 500, 550, so a solver-residual hit at k = 150, a state outside the rule, ends the run before any rule state. F8's residuals are largest early. By Lemma 4.11 (I - Π)x = 0 exactly, so that threshold reads solver convergence only. Consider recording it at k = 150 without stopping.
- W4, L33: the CE-only strings (LABEL, F5 range 0.046 to 0.224 and its MISMATCH tags, C_CONTRACT, HELD500) need an MSE branch or removal, so the MSE log does not carry CE comparisons or labels.

R-H0a: PARTLY_ANSWERED
VERDICT: BLOCK
ROW: FAIL

## Delta audit of the revision (dispatcher fork of the theory expert, job 20261214-020138_D4MSE_audit_0b05, HEAD 813782e)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 e874aed5744d1fb83df47206db159cff (md5sum checked). Replaces the verdict above, which was given on 5c07cdcc. The whole contract was audited again.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | "h large" means |Σh| > 0.2·|Σn| (sums over tensors, at c*) at 2 or more of the late states k = 300, 500, 550.

RULINGS: as in the section above; unchanged and obeyed (order-1 one-step oracle readings; L85 claims nothing about training, the best step or R).

### First item, R-H0p: premise check over the whole contract (FAIL on one premise)
- Hold: g*_{G~,c*} and g*_I are Theorem 4.9(5), 4.13(2) and the pool (Theorem 4.6), read as oracle quantities; for squared error H = I, so G on D is the kernel on D and (I - Pi)x = 0, Pi e_j = e_j (Lemma 4.11); no outcome is read as a statement about R, the best step or training.
- Fails: L52 to L54, the premise that |Σh| <= 0.2 |Σn| leaves the real-loss contrast a reading of the weighting. The contrast's Φ₁ form is 1/2 c*^2 Δ^T M Δ + c* Δ^T h (Method 9). Σh/Σn compares two sums over tensors, unweighted by Δ; it does not bound c* Δ^T h against 1/2 c*^2 Δ^T M Δ. The first is first order in Δ and the second is second order, so the smaller the two targets' difference, the more h decides.
- Measured counterexample (DF63, CE, 1 seed, preliminary): at k = 150 Σh/Σn = -0.101, "not large" under L52, and h flips the sign: D_A3 - D_A2 = +0.00947 without h, -0.00090 with it (h term -0.01037, 1.09 times the weighting term). At k = 300, 500, 550 |Σh/Σn| = 0.37, 0.61, 0.69 and the h term is 1.20, 1.52, 1.66 times the weighting term.
- The 0.2 criterion was this role's own wording in the section above (M1). It was wrong: the two terms themselves are the test.

### First item of the role, the theory answer
Derived: the targets (4.9(5), 4.13(2)) and the two-term split (4.13(1), Proposition 4.14). Not derived: the sign of Cov_S(w, χ) on squared error (4.9(6) L362; L368 a labelled hypothesis), the size of h at SOAP's states, the real-loss contrast.

### Theory to code (R-H1b)
The table in the section above still matches the installed bench/d4_onestep.py (read again: L155, L454, seq_ce L557, uGu_on L569, per_tensor_grams L610, h_term L832, exp_excess L1094, check L1250; stepgap.Gv has the mse branch; bso.make_pool draws the MSE pool). rootR and series act on the read-out series, so the cap needs no loss branch. The split of Method 9 is arithmetic on D_X with and without h, both already computed (jackknife L880 to L884).

### Other items
- R-H00 FAIL and R-H6 FAIL: the outcome-to-decision map turns on the underived 0.2 on a quantity that does not measure h's effect (must below). Constants otherwise listed.
- R-H1 PASS. R-H2 N/A. R-H2a PASS: MINRES 1000 is a labelled choice with printed residuals. R-H2b N/A before the run. R-H3 PASS with W3. R-H5 PASS. R-H7 PASS. R-H8 PASS: added flops check against the CE parts (gprod 193920 F at 250 iterations; 1000 iterations add 5.76e5 F). R-H11 PASS. R-H14 PASS. R-S1 to R-S3 PASS.

### Prediction (before the run)
- Exact: the form without h at full-data gains has A3 at or below A2 in excess where M is positive definite. No guarantee on the sign with h at a realised state (4.13(3)).
- Fact-based (from DF63, a CE run): M with P^_c positive definite at 4/4 (90%); |c* Δ^T h| >= 1/2 c*^2 Δ^T M Δ with a negative h term at 2 or more late states (60%); rule outcome "5W ~ pooled" or undecided (80%); Φ₁ with h has the real contrast's sign at 2 or more late states (70%); a solve threshold stops a late state (35%, above the contract's 25%: F8's full-data CG residuals after 250 iterations are 0.12 to 0.15 at rate 0.01, another solver and trajectory, against the 0.05 bound on |r_x|/|x|).

### Findings
Must:
- M1, L52 to L55 (with L8, L57). Define "h decides a state" from the two terms Method 9 records, not from Σh/Σn: at a late state h decides where |c* Δ^T h| >= 1/2 c*^2 Δ^T M Δ (no new constant; it flags all four DF63 states, including k = 150, which L52 misses). Where h decides at 2 or more late states, a "not ahead" or undecided outcome sets no target (L53 as written); L54 applies otherwise. Σh/Σn stays a printed record and P5 may stay; L57's D4.m1 question uses the same test. No added compute.

Wording:
- W1, L31: "these read solver convergence" holds for the normal-equation and |r_x|/|x| thresholds, not for the G half-split, which reads D's sampling.
- W2, L37: the code change also covers Method 8 (strings), Method 9 (the printed terms) and Method 5's no-stop at k = 150.
- W3, L21: also name one scalar gain per tensor, the P^_c stand-in, and R_V open for a weight built from D (Lemma 4.12(3)).
- W4, L84: the 1e-4 floor is a CE number in nats; the squared-error loss has another scale. THEORY §8(d)'s default is no floor; printing both verdicts complies. The MSE log should not call it nat.
- W5, L5: say that the weighted gain is a labelled design choice, not the theory's step (owner; THEORY, "Use in a design" under Theorem 4.9), and keep that in the MSE LABEL.

R-H0a: PARTLY_ANSWERED
VERDICT: BLOCK
ROW: FAIL

## Delta audit of the second revision (dispatcher fork of the theory expert, job 20261214-021116_D4MSE_audit_dc71, HEAD d80055f)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 a49ddb9326dabfade86f373b081deca4 (md5sum checked). Diff read against e874aed5 (commit bbcf280): the definition of "h decides" (L52), its uses (L8, L53 to L57), Precision (L9), and line citations.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | "h decides" a late state (k = 300, 500, 550) where |c* Δᵀh| ≥ ½c*²ΔᵀMΔ

RULINGS: as in the first section; unchanged and obeyed (order-1 one-step oracle readings; L85 claims nothing about training, the best step or R).

### First item, R-H0p: premise check over the whole contract (PASS)
- The must of the previous section is answered: the test is now on the two terms of D_A3 - D_A2 themselves. Checked: with g3 = M^{-1} n / c* and Δ = g3 - g_I, D(g3) - D(g_I) = 1/2 c*^2 Δ^T M Δ + c* Δ^T h [exact for Φ₁]; the installed A3 gain is the unclipped coupled solve (bench/d4_onestep.py L1243), and pred_A2_minus_A3coupled_excess (L1249) is the weighting term.
- Where M is not positive definite the inequality can hold trivially, so h "decides" and no target is set: the conservative side; such a state already prints INVESTIGATE.
- THEORY.md changed after the last audit (33ace39). Theorem 4.9(5), (6), Theorem 4.13(1) to (3) and Lemma 4.11 stand; the cited lines L381, L387, L432, L433 are right in this tree; §10.8 and §10.9 are gone from it and are cited at commit 73428f7 (L903, L909 checked).

### First item of the role, the theory answer
Unchanged: the targets and the two-term split are derived; the sign of Cov_S(w, χ) on squared error, the size of h at SOAP's states and the real-loss contrast are not. The new §5.14 is scoped to cross-entropy and leaves squared error open.

### Theory to code and other items
bench/d4_onestep.py last changed at f1bb815, as read in the sections above. R-H00 PASS (the outcome map now turns on a derived split, no new constant). R-H6 PASS. The other rows are as in the previous section: no text they rest on changed.

### Prediction (before the run)
The previous section's prediction stands.

### Wording, not blocking (no contract revision asked)
- W1 to W5 of the previous section are not taken up and stand as notes for the code and the readout.
- W6, L55: a stage-2 case in which h is positive and decides is not evidence for the weighting. A predictable gain has E h = 0 (Theorem 4.13(2)), so that part of the decrease need not carry over; the design question it opens should quote the two terms per state.
- W7, L54: §5.14(d) item 2 names g*_I a stand-in for the order-1 target; the record of a "pooled stays default" outcome should keep that label.

R-H0a: PARTLY_ANSWERED
VERDICT: PASS
ROW: PASS

## Scoring (job 20261214-030507_D4MSE_score_judgement_dad9, HEAD 16ac3d0)
SCORED: d4mse_smoke_cpu | contract Run specs, PASSMARK `SMOKE OK`; P1 to P9 and the fact-based guesses above name the MSE states of the replay and one-step runs, none this label | SMOKE OK, rc=0, 26 `ok:` lines and no FAIL line, D4 OK in the dense-check and 1000-iteration runs, PROVENANCE UNCHANGED (repro wrapper) ($SCRATCH/hn_logs/node/d4mse_smoke_cpu.log L22, L51, L64, L102-L103) | held | check | CPU code smoke on a tiny model (states 10, 20); its gains, h terms and Phi_1 lines are not readings and no prediction is scored from them

## Scoring (job 20261214-043750_D4MSE_score_judgement_3461, HEAD 3f86f56)
SCORED: d4mse_repro_s5 | P3 (contract L43, 90%): replay held-out equal to F1c's at 4/4; P1, P2, P4 to P9 and the audit's fact-based guesses name the one-step run | equal to F1c's logged value at 4/4 (k = 150, 300, 500, 550: 46.33623886, 21.04294968, 16.50803375, 16.00613785; F1c_rel 0.0 at k = 150, 300, 500, not_bitwise empty, k = 550 "same"), D4 REPRO OK, exit 0, PROVENANCE UNCHANGED; pool md5s recorded, tokens 434a8f75da70814c78cbce28541b6fb7, targets 55ac80ca714a6f966d458bdca30bffb9 ($SCRATCH/hn_logs/node/d4mse_repro_s5.log L24-L35; $SCRATCH/hn_logs/bso_D4/repro_mse_r1/results.json) | held | k = 550, not replayed before, is equal too; a replay identity, 1 seed, preliminary; no gain or Phi_1 quantity is read from it

## Scoring (job 20261214-053136_D4MSE_score_judgement_2f0c, HEAD 0e55dcf5)
Source: L = $SCRATCH/hn_logs/node/d4mse_onestep_s5.log (md5 806c8881; D4 OK, flags none). 1 seed, squared error, 3 late states of one trajectory, oracle one-step readings, preliminary.
SCORED: d4mse_onestep_s5 | P1 (exact): without h, expected Phi_1 excess of A3 <= A2 at 4/4 | yes at k = 150, 300, 500, 550 (L L91, L159, L227, L295) | held | check | the exact statement as coded
SCORED: d4mse_onestep_s5 | P2 (85%; audit 90%): M with P^_c positive definite at 4/4 | smallest eigenvalue 2.167, 3.61, 3.816, 3.466 (L L27, L95, L163, L231) | held | check | -
SCORED: d4mse_onestep_s5 | P4 (55%): trS-weighted mean of g*_{G~,c*}/g*_I in [0.4, 1.2] at >= 2 of 3 late states; sub-guess below 0.67 at >= 2 of 3 (35%) | 0.6947, 0.9259, 1.577: inside at 2 of 3; below 0.67 at 0 of 3 (L L116, L184, L252) | held | check | one-block ratio printed beside: 0.651, 0.589, 1.186
SCORED: d4mse_onestep_s5 | P5 (60%): |Sigma h| > 0.2 |Sigma n| at >= 2 of 3 late states | |Sigma h / Sigma n| 0.029, 0.022, 0.224: 1 of 3 (L L143, L211, L279) | missed | check | a CE value carried to squared error; a record, decides nothing
SCORED: d4mse_onestep_s5 | P6 (75%; audit 70%): D_A3 - D_A2 with h has the real contrast's sign at >= 2 of 3 late states | same, same, opposite (k = 550, both near 0): 2 of 3 (L L150, L218, L286) | held | check | -
SCORED: d4mse_onestep_s5 | P7 (70%): A2's decrease resolves at all 3 late states | resolved at 300 and 550; k = 500 0.00430 (SE 0.0083), not resolved (L L298, L300, L302) | missed | check | per-step cause target: A2 and A1 are one direction at c* = 1.069 c and at c; their Phi_1 batch means -0.01345 and -0.02876 put that direction's Phi_1 line optimum near 0.56 c, so c* is about 1.9 times it [arithmetic on the quadratic]; c* is a common scale, not the pooled arm's batch line scale s_b (THEORY Proposition 5.10 corollary)
SCORED: d4mse_onestep_s5 | P8 (55% / 30% / 15%): rule outcome "5W ~ pooled" / undecided / stage-2 | undecided: 1 '5W ahead' (k = 300), 0 'not ahead', of 3 (L L305) | missed | check | the modal branch missed; k = 500 is indeterminate through P7's miss, k = 550 through a contrast near 0
SCORED: d4mse_onestep_s5 | P9 (25%; audit 35%): a state stopped by a solve threshold | none stopped; flags none (L L304-L307) | held | check | the likelier side (no stop)
SCORED: d4mse_onestep_s5 | audit fact-based (60%): |c* Delta^T h| >= 1/2 c*^2 Delta^T M Delta with a negative h term at >= 2 late states | ratios 0.254, 0.414, 0.991, h term negative at all: 0 of 3 (L L147, L215, L283) | missed | check | at k = 550 the two terms nearly cancel (0.991): the threshold is just not met
SCORED: d4mse_onestep_s5 | audit fact-based (80%): rule outcome "5W ~ pooled" or undecided | undecided (L L305) | held | check | -
