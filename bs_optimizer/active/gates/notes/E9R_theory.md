# E9R: theory audit (dispatcher fork of the theory expert, job 20261214-014655_E9R_audit_35ff, HEAD 9124f99)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 9428a04a690cccafe95024cbcb2904d8 (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: BLOCK (two must findings)

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | rounds r ∈ {1, 2, 6, 12, 50, 200}.
QUOTE: bs_optimizer/theory/THEORY.md | The order-1 object is $-G^+P_{\rm range}m$: project onto ${\rm range}(G)$

## RULINGS (best_step/BEST_STEP.md) touched
L21 (no damping, radius or fraction as an input; no partial sum is a result) and L191 (nothing about more than one step or the final loss). Obeyed: the contract claims nothing about the best step, R, the series or training. P7i2's damped solve is read back as that run's labelled stand-in.

## Premise (R-H0p) PASS
The end states choose a code action (keep 6 rounds, or revise D1). No theory object is treated as a design choice. 0.01 is labelled a chosen criterion.

## Answerable (R-H0a) PASS
THEORY.md §2.8 gives the object (P_range) and names the 6-round truncation; it gives no error bound. The answer "not_answered" is right.

What theory does decide (checked here, not in the contract):
The limit of the rounds is the exact orthogonal projection the object needs. lin_proj is an orthogonal projector L. nl_null is Q = P_theta + P_sym, a sum of two orthogonal projectors (the Sylvester solve is the least-norm one), so I − Q is self-adjoint with norm at most 1. (L(I − Q))^r therefore converges to the orthogonal projector onto {L r = r, Q r = 0}, and the error is non-increasing in r. P_theta and P_sym are not orthogonal to each other, so one round is not a projection; the limit is.
For P_mu: q, k, v, o are all in mu (bso.py L515, L535: aux = emb, pos, head), so every symmetry tangent lies inside the block and the masked limit is the projection within mu. Nothing that is not null is removed.
The damped identity in "What the saved data already say" is exact for the exact solve: u(g + z) = u(g) − z/δ for z in null(G), and u_50 = u_6 + (g_6 − g_50)/δ has the right sign.

## Object identity (R-H1, R-H1b) FAIL (finding 2)
Code traced: bench/d1_scale.py L224–L258 (make_project, keep, scale_term), L699–L717 (readout2_state: th and m from muon_step for Muon; P_mu = make_project(th, scale_term=False, keep=names)).
D1's P_mu is built at Muon's θ_k and applied to Muon's memory. The contract applies it at SOAP's θ to SOAP's m. The null directions and the rate of the rounds both depend on θ (the Sylvester systems are built from q, k, v, o), so e_6 at SOAP's state has no stated error as a reading of D1's e_6, and end state (a) would keep D1's 6 rounds on it.
D1's own θ is on disk (bso_P6_muon states, d1_scale.py MUON_STATES). m^Mu = 0.0975 g + 0.9025 buf from L331–L362 (lerp 0.05 then 0.95), so θ and the saved momentum_buffer give 0.9025 of the memory exactly with no data. The g term needs batch k+1 of the GPU pool, which a CPU draw does not reproduce (d1_scale.py L24); if g is left out or drawn on CPU, that is the named stand-in.

## Method precision (R-H2, R-H2a) FAIL (finding 1)
e_r is measured against P_200. P7i2's saved depth columns (results.json md5 a601192a, L = 30) give 6→50 = 6.2e-3, 20→50 = 3.0e-3, one round at 50 = 6.5e-5: the per-round change falls slowly, so 50 rounds is not the limit and 200 is not shown to be. One difference P_201 − P_200 gives no remaining distance without a rate. End state (a), max e_6 ≤ 0.01, cannot follow from e_r that are lower bounds.
A converged reference is as cheap as the rounds: the limit is a least-squares projection on the constraint span (lin, theta_S, symmetry tangents), solvable matrix-free by CG or LSQR to about 1e-12 on 82144 parameters, checked by printing |nl_null(r)| and |r − lin_proj(r)| relative to |r|. With it there is no lower-bound branch.

## Other rows
R-H2b N/A (no run). R-H3 PASS: the round count is the parameter and is swept. R-H6 PASS: cites §2.8 and F23. R-H7 PASS. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: first contract, no move. R-H00 PASS: named decision, small effort.
R-H8 PASS with a wording point: the four predictions rest on facts (F23, P7i2's columns), not theory, and the contract should say so. Theory adds: e_r non-increasing in r, so E9R_M150_RATIO ≤ 1; F23's 2.68e-3 is the distance from 6 to 12 rounds, so e_6 at θ_150 on m is at least 1.34e-3; g_D lies in range(G_D) (Lemma 4.11), so its e_1 is at rounding or LayerNorm-ε level.

## Findings
Must 1. L39 and L9: reference P_200 with an unstated error, and no rule for which end state may be printed on lower bounds. Use the converged projection above (or rounds until the constraint residual is below 1e-10) as the reference.
Must 2. L13, L31, L41: the P_mu rows that decide D1 are at SOAP's θ with SOAP's m. Read them at D1's states (k = 150 and 500 at least) with Muon's saved θ and momentum_buffer, stand-in for the g term named; SOAP's state may stay as a second row.
Non-blocking. L66: the P7i2 request prints ê at 50 rounds; the damped solve divides the remainder by δ, so ask for the converged projection instead. L41: P7i2's ḡ is the batch gradient (m-K, K = 1), not SOAP's m.

## Predictions recorded for scoring (the contract's, basis: facts plus the three theory points above)
PREDICT: e9r_rounds | E9R_MU_E6_MAX | 0 0.01 | E9R contract, Predictions; facts F23 and P7i2 depth columns
PREDICT: e9r_rounds | E9R_M150_E6 | 0.001 0.01 | E9R contract, Predictions; facts F23 and P7i2 depth columns
PREDICT: e9r_rounds | E9R_M150_RATIO | 0.5 1.0 | E9R contract, Predictions; theory bounds it by 1
PREDICT: e9r_rounds | E9R_CTRL_E1_MAX | 0 1e-6 | E9R contract, Predictions; Lemma 4.11 for g_D, E9 spot-check for corner d


# E9R: theory audit, round 2 (dispatcher fork of the theory expert, job 20261214-015621_E9R_audit_07ed, HEAD 7ac3cc2)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 88d141ac0d4fa4fa5bf97c4f5c5bd17a (md5sum checked). Scored on the whole contract. No signature line: the verdict goes in the job's record.

VERDICT: PASS (both must findings of round 1 are fixed; four non-blocking notes)

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | P_∞ is solved directly, not by rounds
QUOTE: bs_optimizer/theory/THEORY.md | The order-1 object is $-G^+P_{\rm range}m$: project onto ${\rm range}(G)$

## Round 1 findings
Must 1 (reference): fixed. P_∞ by dense SVD of the constraint directions, residuals checked in the installed operators' terms. Dimensions checked: the Muon group is q, k, v, o, w1, w2 (bench/bso.py L533-L539), so mean removal plus the two tangent families is the whole constraint set; (q,k) 4608 x (96 + 2304), (v,o) the same.
Must 2 (state): fixed. The Muon rows are at D1's saved θ and momentum_buffer; m^Mu = 0.9025 buf + 0.0975 g matches bench/d1_scale.py muon_step (buf.lerp(g, 0.05) then g.lerp(buf, 0.95)); the SOAP rows are D1's SOAP_FILES; P_mu matches L714 and RAT_STATES = (150, 500).

## R rows
R-H0p PASS: the end states choose a code action; no theory object is a design choice; 0.01 is labelled a chosen criterion; no BEST_STEP ruling is touched.
R-H0a PASS: THEORY.md §2.8 gives the object and names the truncation, not its size at D1's states. R-H00 PASS: named decision, about 10 CPU min; a failed D1 solve gate costs a GPU run.
R-H1 PASS. R-H1b PASS: d1_scale.py L224-L258 (rounds), L714 (P_mu), muon_step and SOAP_FILES (inputs), L654-L656 (the true residual includes the leftover), L673-L677 (c2 is a G_q form). The g stand-in is orthogonal to the constraint set, so it enters only the denominator.
R-H2 N/A (no radius). R-H2a PASS: a right-hand-side number is the simplest quantity that screens the choice. R-H2b N/A. R-H3 PASS: rounds swept, SVD cut stated. R-H6 PASS. R-H7 PASS. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: revision that answers the findings.
R-H8 PASS with note 2.

## Non-blocking notes
1. What theory adds on the readout: for z in null(G), G^+(b + z) = G^+ b [exact], and c2_op is a G_q form that does not see null components. The leftover therefore reaches c2_op only through CG's scalars (r^T r contains |z|^2), and a large one shows in the true-residual gate. So end state (b) just above 0.01 is a conservative revision, not evidence that c2_op would move.
2. The predictions state no basis (facts F23 and P7i2's depth columns; theory gives only e_r non-increasing, so the ratio is at most 1). The PREDICT lines are those recorded in round 1, unchanged.
3. The SVD cut (1e-10 σ_max) is below the Sylvester cut of _sylv (eps n^2 on eigenvalues, about 7e-7 in singular value). A direction between the two would be removed by P_∞ and never by the rounds, and the residual check would not see it. If the printed smallest kept singular value is below 1e-6 σ_max, e_r has a floor and the row is to be read with that.
4. Correction to round 1: "e_6 at θ_150 on m is at least 1.34e-3" holds for P_full only (F23's projector). It is not a bound for P_mu, which has no θ_S term.
P7i2 request (round 1's non-blocking point stands): 50 rounds is not shown to be the limit; ask for the converged projection.

# E9R: theory audit, round 3 (dispatcher fork of the theory expert, job 20261214-020736_E9R_audit_4ced, HEAD 58d89ac)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 137c7da16cf97b1633e34942b2129e7a (md5sum checked). Scored on the whole contract. No signature line: the verdict goes in the job's record.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8): "Anything about more than one step or about the final loss."
- Obeyed: the 6 rounds are a labelled truncation and P_∞ is the limit object; δ is P7i2's solve setting read back; nothing is claimed about the best step, R or training.

VERDICT: PASS (no must finding; four non-blocking notes)

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | that residual is at least the share of P_6 m in null(G_D) [exact: G_D u lies in range(G_D)]
QUOTE: bs_optimizer/theory/THEORY.md | every installed caller is cross-entropy only, and a squared-error use must drop those two terms first.

## Changed text since round 2 (md5 88d141ac), checked
- q1.r1 caller row and paragraph (L36, L38). The bound is correct: with Π the projector onto range(G_D) and r = G_D u + P_6 m, (I − Π) r = (I − Π) P_6 m for every u, so |r| ≥ |(I − Π) P_6 m| [exact; in float32 up to rounding]. It bounds the leftover from above by the residual, not the reverse, and the contract claims no more.
- bench/q1r1_parts.py (md5 08d00e330905c9ba1e2d3db11f290a84): L137-L148 lin_proj has no hb removal and only the dim-1 head removal (bench/d1_scale.py lin_proj has hb and both head removals); L186-L191 six rounds; L376-L384 prints the true residual and marks it above CG_ACCEPT = 0.2; L404 mP = project(m); L274-L279 saves θ and the optimizer state.
- Under P_mu the removals q1.r1 drops are on hb and head, which the Muon mask excludes, so the D1 rows are unaffected by the difference.
- L76-L77: items 2 and 3 are routed.

## R rows
R-H0p PASS (first, whole contract): the end states choose a code action; no theory object is offered as a design choice; 0.01 is labelled a chosen criterion; rounds are a truncation with the limit solved; no optimizer is a bar.
R-H0a PASS: THEORY.md §2.8 (L204-L207) states the null directions and the truncation and gives no error bound. R-H00 PASS: named decision (d1_ehat at 6 rounds or revised), about 10 CPU min.
R-H1 PASS. R-H1b PASS: q1.r1 lines above; the D1 lines as traced in round 2 (d1_scale.py md5 ac3bb8cf unchanged).
R-H2 N/A. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS: rounds swept, SVD cut stated. R-H6 PASS. R-H7 PASS. R-H8 PASS with note 2. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: a revision that answers the findings.

## Non-blocking notes
1. q1.r1's GPU run has started since this revision was written (seed 6, $SCRATCH/hn_logs/bso_q1r1/s6/run.log, start 2026-12-14T10:07:03+00:00, seen 02:09 local, run incomplete): "only its CPU smoke has run" (L36) is out of date. At the first state logged, corner c on P_6 m has true residual 2.83 after 250 iterations, marked not a G+ solve; corner d on g_D has 0.143. The log does not show how much of c's residual is null content: a large residual does not imply a large leftover (the bound above runs one way). The q1.r1 request under Left open (distance of P_6 m to P_∞ m from the saved states) is the measurement that separates the two, and q1.r1's owner should have it before reading c.
2. The predictions state no basis (facts F23 and P7i2's depth columns; theory gives only e_r non-increasing, so the ratio is at most 1). Carried from round 2.
3. The SVD cut (1e-10 σ_max) is below the Sylvester cut of _sylv (about 7e-7 in singular value). If the printed smallest kept singular value is below 1e-6 σ_max, e_r has a floor and the row is to be read with that. Carried from round 2.
4. The P7i2 request still asks for 50 rounds; 50 is not shown to be the limit, so the converged projection is the better ask. Carried from round 2.

## Theory file (owed, not part of this audit)
THEORY.md §2.8's "every installed caller is cross-entropy only" no longer holds: q1r1_parts.py is a squared-error caller. It drops the two removals, as §2.8 requires, so the rule stands and only the inventory sentence needs the edit (a theory merge job).

# E9R: score of run e9r_rounds (dispatcher fork of the theory expert, job 20261214-023237_E9R_score_judgement_7b40, HEAD 95b27a9)
Log: $SCRATCH/hn_logs/node/e9r_rounds.log (md5 fc2ef01c7732336a704f2fe3e21bf164), exit 0, commit 1143e8bc. Checks passed: F23 reproduced (0.00267851), every reference residual OK, e_r non-increasing on every row, smallest kept/max singular value 2.3e-4 (no floor; note 3 of rounds 2 and 3 does not apply). 1 seed (5), CE, two states, preliminary. Muon rows use the CPU-batch stand-in for the g term (the buf-only rows carry none).

SCORED: e9r_rounds | E9R_MU_E6_MAX [0, 0.01], E9R_M150_E6 [1e-3, 1e-2], E9R_M150_RATIO [0.5, 1.0], E9R_CTRL_E1_MAX [0, 1e-6] | MU_E6_MAX = 0.0108678 (L39, out); M150_E6 = 0.0108678 (L36, out); M150_RATIO = 0.753717 (L37, in); CTRL_E1_MAX = 1.07428e-13 (L38, in) | missed | two of four: both misses are one row, SOAP m at θ_150 under P_mu, 1.09 times the upper bound; end state (b)
MISS-ROUTED: e9r_rounds | no task: the cause is read off this run's own table (estimator: the prediction's basis was a finite-round difference, not the distance to the limit)

## R-H2b diagnosis (both misses)
- Per-step cause: estimator. The predictions rested on facts, not theory: F23's 2.68e-3 (one second application, rounds 6 to 12, P_full) and P7i2's 6 to 50 differences (another right-hand side). The run measures the distance to the limit. On the deciding row e_6 − e_12 = 2.677e-3, the size of F23's number (another projector: sizes compared only), while e_6 = 1.087e-2 is 4.1 times that; e_50 = 3.2e-3 and e_200 = 8.0e-4 show that most of the distance lies past a few rounds. A finite-depth difference understates the distance when the rounds converge slowly.
- Target, readout, code: nothing against them. The object is P_mu a − P_∞ a as contracted, the printed keys are the contract's quantities (M150 is SOAP's m), and the reference checks passed. Path: not reached.
- No theory statement is contradicted: theory gives only that e_r does not increase and the ratio is at most 1, and both held. THEORY.md §2.8's "[truncation: 6 rounds]" stands; its measured size is for the knowledge fact.
- Reading of end state (b): it is decided by the SOAP arm alone (Muon rows 3.7e-3 and 2.0e-3). The line 0.01 is a chosen criterion, and the leftover does not reach c²_op's G_q form except through CG's scalars (round 2, note 1), so (b) is a conservative revision, not evidence that c²_op would move.

OWED: revise D1 so that d1_ehat launches with a direct projection, not 6 rounds (E9R end state (b); d1_scale is not held) | D1 | none
