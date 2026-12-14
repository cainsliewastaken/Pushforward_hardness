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
