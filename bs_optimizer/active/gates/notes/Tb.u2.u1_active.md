# Tb.u2.u1: active audit (dispatcher fork of the active expert, job 20261214-064353_Tb.u2.u1_audit_0b5e, HEAD 7c4dde39)
Contract: bs_optimizer/theory/inbox/Tb.u2.u1.md, contract_md5 aeffbe9f72424a26294d90c4ed124941 (md5sum checked). Not the author. The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 readings are labelled a stand-in and a Ritz value at degree k a truncation; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u1.md
DECISION: whether why CE's restricted decrease sits at small Ritz values gets a test of its own; answer "no test"

## Checked
- $SCRATCH/hn_logs/bso_Tbu2/ce64/results.json, md5 d4ba40c4c0122e867d03bc5526c9bd8b: theta_max is the same from k = 32 to 1000 in all four solves (6.621, 0.8144, 2170, 58.07; ratios 327.8, 71.3); the ten table rows (Delta, theta50 of H and Hc, their ratio, h) recomputed and agree; item 2's Delta_1000 and residuals 0.003-0.07 agree; item 6's rho50 of Hc at 1000 (1.3e-5, 4.9e-4) agrees.
- Item 1: Var_p(v) <= (max - min)^2/4 <= |v|^2/2 and H 1 = 0 give H <= C/2; block eigenvalues follow. Item 2: |p - e_y|^2 <= 2. Item 3 and item 6's h q: identities. Item 4: 8.25 = 4.60 x 1.80 and 12.2 = 4.60 x 2.65; the normaliser factor is the larger one at every saved k from 64.
- Cites: theory/THEORY.md L218 and L224, knowledge/facts/DF86.md L18, DF28.md L11, closed/INDEX.md row Tb.

## Row
- R-H00 PASS: decision, precision (yes or no; which factor of h), effort small, result stated; arithmetic on one saved file, in proportion.
- R-H0a-c PASS (partly, partly, not_tried). R-H0p PASS (the premise is examined: a ratio of two readings, and Hc is another problem).
- R-H5 PASS. R-H6 PASS (no new threshold; h <= 3 is Tb.u2's). R-H8 PASS (no run). R-H10, R-H13 N/A. R-H14 PASS (new split of h; the cause of the small Ritz values is recorded open). R-S3 PASS (T1, T2 stated).
ROW: PASS

## Not blocking
- N1: item 5's attribution (H solve unconverged) holds for a, where Hc's theta50 stays in 0.027-0.033. For mu, Hc's theta50 also moves (0.223 to 0.0288), so the knowledge record should not carry that attribution to mu.
- N2: in the saved file theta50 equals theta_min at k = 32, 64 and 128 for H (both groups) and Hc (mu): the smallest Ritz value alone holds at least half of Delta_k there, so those rows' theta50 are smallest Ritz values at that degree. This belongs beside the table when it is recorded.
- N3: $SCRATCH/hn_logs/bso_Tbu2/mse64/results.json now exists (written 06:45, after the draft), so item 6's "planned" is out of date. Item 6 rests on nothing in it; no number from it is read here.
- N4: theory/THEORY.md L224 says a fixed-k design raises an owner question, not that it is excluded; T1 covers that case.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u1.md | Result: **no test.** No decision reads the cause

DECISION: Tb.u2.u1 closes from saved output with no test of its own; audit row PASS
