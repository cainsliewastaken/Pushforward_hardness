# E6S.u1: active role audit (job 20261214-070824_E6S.u1_audit_6de9, 2026-12-14)

CONTRACT: bs_optimizer/theory/inbox/E6S.u1.md, md5 ff77d45eda8c0fe86c990c9c2c543db3 (checked on disk).
Job HEAD ee43e8e3; checked at HEAD b0ae430e. Login node, read only; this fork wrote only this note.

QUOTE: bs_optimizer/theory/inbox/E6S.u1.md | No correction is needed, because M is a quadratic form that forward-mode products read.

## Checks
Identity (L23): r_W = tr(WΣ)/sᵀWs at W = P̃ and W = M gives r_P̃/r_M = h_s/h_n as written; the unweighted case follows with I and H = M.
Table (L28-34): h_n = N_M/N_P̃ and h_s = (N/rm)_M / (N/rm)_P̃ recomputed from $SCRATCH/hn_logs/node/e6s_ce.log at all five states; h_s/h_n matches DF89's rm P̃ ÷ M (1.81 to 3.02).
Estimator (L41-46): with halves of mean x, E‖J u_a − J u_b‖²_H/4 = tr(MΣ) and E⟨J u_a, J u_b⟩_H = sᵀMs under the stated conditions; the |B|/n factor of Lemma 3.4(2) is disclosed as a truncation.
Count (L48): primal F plus two tangents 2F each is 5F b/B; rows 3 and 8c of §5.11b support it.
Stand-in (L50): matches E6S reading rule 2 on CE, with the 2 SE caveat stated (1.984, SE 0.06).

## R rows
R-H00: PASS. E6S names the same decision (which r DERIV's data-per-step choice reads). Its rule 1 says r is read with G; this contract answers whether a correction could rescue the diagonal reading. Factor 2 matches §5 "Precision needed"; no run.
R-H0a-c: PASS. Needed? present; the cited lines (THEORY.md Proposition 5.10, §2.9a item 2; DF89 "Open") say what is claimed. OH4 (on hold) concerns choosing a step from a diagonal model, which this does not do.
R-H5: PASS (Lookups present; not a repeat). R-H6: PASS (no fitted divisor taken). R-H8: N/A (no run, no prediction claimed).
R-H10, R-H13: N/A. R-H14: PASS (new item). R-S3: PASS (arithmetic on saved output).

## Non-blocking
1. e6s_mse ran at 07:15, after the draft (07:07). $SCRATCH/hn_logs/node/e6s_mse.log: rm P̃ ÷ M 3.517 (k100), 1.127 (k300); rm I ÷ M 0.9596, 0.8842; rule 1 "r is read with G", rule 2 "agree", both as on CE. So revive T2 is not met, and L53's "no number before e6s_mse" is now only history.
2. L36's [open] why has no trigger (T1, T2 do not cover it). No decision here depends on it, since r is read in M. knowledge/SUMMARY.md's bullet on this difference ends COVERED: E6S, whose runs are done and do not read the why; the knowledge send of this result should restate that ending.

## VERDICT (active): pass
