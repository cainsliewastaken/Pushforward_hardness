# Tb.u2.u2: active audit (dispatcher fork of the active expert, job 20261214-102658_Tb.u2.u2_audit_6af4, HEAD d960c0cc)
Contract: bs_optimizer/theory/inbox/Tb.u2.u2.md, contract_md5 768d3f99e177e63a32902ed3539266e9 (md5sum checked). Not the author. The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the readings are order-1 stand-ins at one state per loss and a Ritz value at degree k is labelled a truncation; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u2.md
DECISION: whether why CE's restricted decrease sits low relative to the top Ritz value gets a crossed run; answer "no run"

## Checked
- md5 of ce64/results.json (d4ba40c4...) and mse64/results.json (b6e14ade...) match the contract.
- All 12 table rows recomputed from the two files (theta50 of M, Hc, H; F1, F2; q) agree; F1 x F2 x F3 = q at every saved k; F2 spans 0.43-3.46 (mu) and 1.33-1.52 (a).
- theta_max is constant over k = 32..1000 in all six solves (relative spread below 1e-13): MSE 20.329, 5.4638; Hc 2170.2, 58.069.
- Normalisation, which F3 depends on: MSE loss is 0.5 x sum over outputs, mean over positions (bench/yardstick_seq.py loss_fn), and stepgap.Gv divides by positions with H = I; Hc (bench/tb_u2_ritz.py L140) is dz minus its output mean with the same division. So F3 is not a loss-normalisation artefact.
- Item 1: identity. Item 2: theta_max <= lambda_max (Rayleigh-Ritz); lambda_max does not contain g; its reading as lambda_max is labelled a converged reading.
- Item 4's shares: for a at k = 250, log F1 / log q = 0.52; for mu F1 is 0.85-1.00 at k <= 250. F3 is the smallest factor for mu at every k.
- Cites: theory/THEORY.md §2.8b, knowledge/facts/DF90.md L16, DF86.md L18, closed/INDEX.md row Tb (done at (c)).

## Row
- R-H00 PASS: decision, precision (yes or no; which factor of q, to about 3), effort small, result stated; arithmetic on two saved files, in proportion.
- R-H0a-c PASS (partly, partly, not_tried). R-H0p PASS (the premise is examined: relative against absolute position, and two states that differ in loss and trajectory).
- R-H5 PASS. R-H6 PASS (no new threshold). R-H8 PASS (no run, no prediction owed). R-H10, R-H13 N/A. R-H11 PASS (1 seed, one state, preliminary, post hoc). R-H14 PASS (third task on this cause; it brings the MSE solve's absolute values, new since Tb.u2.u1; the cause is recorded open). R-S3 PASS (Tb.u2.u1's triggers kept).
ROW: PASS

## Not blocking (for the knowledge record)
- N1: F3 for mu is 1/106.8 (2170.196/20.329 = 106.754), not 1/106.7.
- N2: "unit output metric" is two metrics: I on MSE, the centring matrix on CE. They differ in the constant-output direction. Since I >= C, putting MSE under C could only lower its lambda_max and so F3; the direction of item 4 holds. The record should name both.
- N3: theta50 equals theta_min at k <= 128 in the H solves of both groups, not only in Hc mu. So the k = 64 rows' F1 and q (and mu's F2 = 1.96) are smallest-Ritz-value readings at that degree; item 4's statements also hold at k = 250, where no theta50 is theta_min.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u2.md | Result: **no run.** No decision reads the cause

DECISION: Tb.u2.u2 closes from saved output with no run; audit row PASS
