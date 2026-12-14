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

## Re-audit of md5 86794e53 (dispatcher fork of the knowledge expert, job 20261214-062724_D4MSE.m1.u1_audit_91fa, HEAD 33b583c8)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u1.md, contract_md5 86794e53d17b622f4ad03438e7a12e9d (md5sum checked). Read whole, with the diff 9820eabc..14851eb6.

QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u1.md | Neither is a reading of the gradient step, whose line scale the saved arrays do not hold.

## RULINGS (BEST_STEP, verbatim)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ named a truncation, one step, no claim about the best step, R or training.

## First item, R-H0b: PARTLY_MEASURED (PASS)
The earlier split of the CE gap (run d4m1u1_split, no fact yet) is now named, its restated numbers listed, and its outcome A kept beside the Decision (checked against node/d4m1u1_split.log: smallest sets, F_batch, F_cross values). DF80 L38 open (1) is still the unmeasured part. No new product; inputs are the two ASSETS rows.

## Earlier findings
- M1 met: c* is named as A2's mean memory step's line scale (bench/d4_onestep.py u, eta), MSE k = 150 labelled cap-set and left R or unclassified, gradient-direction and curvature claims removed.
- N1, N2, N3, N4, N6 met. N5: see W1.

## Row
- R-H0b+ PASS: CE R, h/n, c*/c against DF63 (Σh/Σn and targets); MSE against DF80; CE Λ and F_len·c/c* reproduced from the split log's factors and c*/c; R·c*/c, the cross-loss ratios, W and I2's one-block ratios recomputed by hand from the table; per-tensor |h term|/weighting on CE (1.10, 1.20, 1.52, 1.66) from DF63's D values. The table differs from the md5 f5c52cb0 one, checked there from results.json and gain_k*.pt, only in CE k = 150 h2/h1 (0.69 to 0.68).
- R-H2 PASS. R-H11 PASS (1 seed, preliminary, oracle). R-H12 PASS (input run commits match the provenance files; script outside the repo). R-H14 PASS. R-H15 PASS with W1. R-S1 PASS. R-S2 PASS.

## Wording (none blocks)
- W1: the open why ("COVERED by no run ... REQUESTED again by any design contract") is not a SUMMARY ending. When the fact is archived the knowledge/SUMMARY.md bullet needs COVERED: <open task> or REQUESTED: <active/inbox file>.
- W2: "F_cross is still a factor of 4–5" is 3.7–5.2 on the table's 0.193–0.270.
- W3: the MSE h/n column also restates DF80 L32 (Σh/Σn), not only R and c*/c.

VERDICT: pass
