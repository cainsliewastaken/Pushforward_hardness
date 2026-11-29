# Closed admin gate: P1, MSE scale rule × cap (active admin as proposer)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` (md5 c1c3805c760c4d62ce7821025cbc7d93). Auditor: closed admin, calibrated this session; not the author.

R-H0c: NOT_DONE_BEFORE
- No arm without the cap has been run on MSE. The capped OH1 v2 MSE arms are cited, not rerun. The difference (cap removed) is stated, and the diagnostics show why it can change the answer (the jvp arm was held at the cap on most of the steps where the gap opens). Nothing in closed/ covers this. Not flawed by design: the multi-step effect of the scale rule is not decided by the theory (BEST_STEP §8).

ROW: FAIL (one item, a one-line fix)
- R-H0c: NOT_DONE_BEFORE.
- R-H9: PASS. "OH1 is on hold; this does not settle it." No closure.
- R-H14: PASS. No move is proposed.
- R-H5: **FAIL.** This is the same gap I found and saw fixed in OH1-r3. Decision arms 3–4 are gain=pi1 with gnd transport, which is OH3's object (transport + measured gain, on hold). Arms 3 against 1 and 4 against 2 are OH5's comparison (measured gain against SOAP's β₁, on hold). P1 cites OH1 and OH2 only (grep: no "OH3", no "OH5"). The SUMMARY quote and the [OH2] control labelling are correct.
- R-H1: PASS. The objects are named (OH1 v2's scale rules; decision arms = the OH1-r3 object). Condition for the code audit: arms 1–2 isolate the cap against v2's arms only if lean=1 and jsub=32 leave v2's step unchanged. oh1.py says "unchanged up to rounding"; confirm this on a short paired run, or the pairing is not a cap-only difference.
- R-H3: PASS. The order-2 line scale and order-1 jvp are stated, with k a parameter.
- R-H4: PASS. Published SOAP at MSE 0.015 (F1c), in-run per seed, one flop count.
- R-H11: PASS. 3 seeds on MSE, where seed variance is large (F1c); paired by seed; labels preliminary.

QUOTE FILE: bs_optimizer/closed/SUMMARY.md
QUOTE: No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: ## OH3. Transport + measured gain
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: | 3 | **decision** | gain=pi1, eta=jvp, edge=none | 8.91 |

Fix: in R-H0c and in Lookups, add "OH3 and OH5 (on hold): the decision arms contain OH3's object, and arms 3–4 against arms 1–2 are OH5's comparison. This task settles neither (the components are not tested alone on published SOAP; one bench size)."

---
# Delta: P1 rev 3 (md5 6793128d980bbac55b63726f9a0b3edd)
R-H0c: NOT_DONE_BEFORE.
ROW: PASS. R-H5 is now PASS: OH3 and OH5 are cited in R-H0c (lines 40–41) and in Lookups (line 78), with why P1 settles neither. The arms 1 vs 3 number is labelled side-by-side, not an OH5 result. R-H1 is PASS: the lean/jsub reproduction check (20 MSE steps, ≤1e-6 relative, stop if it fails) is now a precondition. The other items are unchanged and PASS.
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: This settles neither.
