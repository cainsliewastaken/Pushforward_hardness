# D4MSE.m1.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-060100_D4MSE.m1.u1_audit_c70d, HEAD 023ae250)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u1.md, contract_md5 f5c52cb0dd19dbc8b36eb3513b91bb9d (md5sum checked).

QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u1.md | Result: the loss difference sits in one ratio of two line scales

## RULINGS (BEST_STEP, verbatim; the ones the submission touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ is named a truncation, the reading is one step, and nothing is claimed about the best step, R or training.

## First item, R-H0b: PARTLY_MEASURED (PASS, with N1)
INDEX.md and ASSETS.md were read by the expert this fork holds. Opened: DF63, DF80; node/d4m1u1_split.log (run finished, no fact yet).
- CE: d4m1u1_split (log L-block "D4.m1.u1 split"; scored in D4.m1.u1_theory.md) already holds F_len and F_cross at SOAP's c. The submission's CE Λ equals F_len·F_cross·c/c* from that run (1.41, 4.17, 10.5, 8.5), and its CE F_cross matches. See N1.
- MSE: the split of R, Λ and h1/h2 are not in knowledge/ or in a log found. DF80 L38 open (1) records the why as not derived.
- Products: onestep_mse_r1 and dump_m1u1 (ASSETS.md rows) reused; results.json and gain_k*.pt md5s match L31. Nothing new is made.

## Row
- R-H0b+ PASS: recomputed on the login node from results.json and gain_k*.pt (CPU, python -I): R, F_in, F_acr, F_cross, Λ, W, h/n, h1/n, h2/n, c*/c, the one-block h/weighting and F_len·c/c* agree with L36-L54 to rounding; g_I and g5 equal DF80 and DF63.
- R-H2 FAIL (M1). R-H11 PASS (1 seed, preliminary, four states, oracle). R-H12 PASS with N4. R-H14 PASS (new task from a fact difference). R-H15 PASS for the submission (a design's two losses; see N5). R-S1 PASS. R-S2 FAIL under M1 and N3.

## Must finding
- M1: c* is not the line scale of a preconditioned gradient step. bench/d4_onestep.py L1256-L1261 forms it for the batch-mean A2 direction u = -mean_b A[m- + g_I(-b)(x^_b - m-)], the memory step; knowledge/ already names it "the line scale of the mean step" (designs/SUMMARY.md L28, DF64). No gradient step's line scale is formed, so L27, L43, L56-L57 and the Decision (L8) would put an unmeasured comparison ("innovation against gradient", "lower Gauss-Newton curvature") into the fact L63 sends to knowledge. At MSE k = 150 c* is also cap-set at 0.999·ρ̂32 (0.005856 against η* 0.007289; DF80 says so), unlabelled here, so Λ there is cap-set. Minimal fix: name c* as A2's (mean memory step's) line scale, label MSE k = 150 cap-set, and reword or drop the gradient-direction and curvature claims.

## Wording findings (do not block)
- N1: L15 and the Lookups cite D4.m1.u1's factor names and dump, not the d4m1u1_split run that already measured CE F_len and F_cross. When archived, those two are cited, not recorded again.
- N2: W = 0.48 at MSE k = 500, so reading Λ alone misses R by more than the stated factor 2 there.
- N3: in the one-block form h also outweighs the weighting term on squared error at k = 550 (2.85, h against Δ in sign), so "does not drop h on cross-entropy" is too narrow; DF80's "h does not decide" is the per-tensor coupled form.
- N4: the recompute script is not saved (label "script outside the repo"), and the input runs' commits are not named (onestep_mse_r1 start 1a38a5f1; dump_m1u1 41718b07).
- N5: the why left open at L57 needs a COVERED or REQUESTED ending in knowledge/SUMMARY.md (R-H15, follow-up rule); "opens again if a design contract proposes" is not one.
- N6: I2's "h decides" is DF80's size reading; a change of sign also needs hΔ < 0, which fails at MSE k = 150, 300, 500.

VERDICT: block
