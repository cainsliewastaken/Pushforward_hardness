# E9R.u1: closed audit (dispatcher fork of the closed expert, job 20261214-024302_E9R.u1_audit_2ae4, HEAD 13edff0)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 602b6a6fc298360da4038cc6582ca912 (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the identity is exact algebra on the run's own gradients; the null projector is the direct limit, not 6 rounds; nothing is claimed about the best step, R or training.

## First item, R-H0c: not tried (PASS)
closed/INDEX.md and closed/SUMMARY.md read whole: no entry asks where a memory's null part comes from. Nearest items, none settling it:
- OH2 / OH3 (on hold): transport added to SOAP's averaged gradient. They ran the transport term, not the removed share; the Decision here ("when it decides on a transport term", L5) does not revive or meet their condition.
- F23 and DF66: the removed share itself, no split into factors. DF66 (L"*Open:*") records the difference this contract asks about; records/facts/e9r_rounds.json opens it to E9R.u1.
- P7i2: the part of one current gradient outside the range of a lagged operator, not the factors of a memory's null part. DF62: the memory filter's propagation error q, a different quantity.
- No saved output holds per-call gradients of either arm: bench/a1late.py replay(readings=True) keeps rd["g"] in memory only, and knowledge/ASSETS.md has no such row. No bso_E9Ru1 folder, no e9ru1 line in node/done.txt.
- Not flawed by design: theory/THEORY.md §2.8 gives the mechanism and no size or split.

## Checked against files
- Numbers from DF66: shares 0.102 / 0.0587 and 0.0315 / 0.0172; bufonly 0.0932 / 0.0235; lambda_Muon 0.630 / 0.732; log gaps 0.553 / 0.605.
- SOAP weights c_t: a1late.py replay() (published soap.py, betas (0.9, 0.95), precondition_frequency 10, rate LR*(1-(k-1)/KSCH), TF32 at the torch default) is as L37 says; a1s3_split.py L144 forms 0.9 exp_avg + 0.1 g. Muon: d1_scale.py replay() L371 loop is as L38 says; a = 0.9025 buf + 0.0975 g as in DF66.
- md5: e9r_rounds.py 36cef7cb9dc64849226f6f9b4e9ee940 and POOL_MD5 718b0b1b (d1_scale.py L41) match.

## Row
- R-H0p PASS: the end states choose what may be logged; no theory object is a choice; no optimizer is a bar.
- R-H9 N/A: nothing moves to closed/.
- R-H14 PASS: E9R.u1 is a new unit; no directory move; no earlier run under its label.
- R-H5 PASS (W1): Lookups present; DF66, F23, the pool, the Muon states, F20's states and the Limit solve are cited and reused.
- R-H1 PASS: the compared right-hand sides and replays are the ones the text names; the known null directions are those of §2.8, CE only.
- R-H3 PASS: no truncation in the identity or the projector. R-H4 N/A: published soap.py and muon.py as reference memories; nothing is ranked.
- R-H11 PASS: 1 seed, CE, two states, preliminary (L70).

## Findings (wording, non-blocking)
- W1, L67-L70: Lookups has no "tried before", "movement history" or "facts and assets it will produce" line (WORKER_GUIDE §4), and the R-H0c line L14 names no entry. Add: OH2/OH3 (on hold, not met and not addressed), P7i2, DF62 consulted; no movement history; produces one fact and run row and, under bso_E9Ru1/mem, the per-call weights and mu-block gradients of both arms (planned ASSETS rows).
- W2, L8: end states (b) and (c), and a failed Verification check, rest on one seed. Say that they set what this contract logs and close nothing (CHARTER §8), and that after a failed check the why stays open with a follow-up.

DECISION: whether a carried memory's removed share may be logged as a displacement reading
QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | No closed task asks where a memory's null part comes from.
VERDICT: PASS (W1, W2 wording)
R-H0c: not_tried
ROW: PASS

## Delta round on the revision (dispatcher fork of the closed expert, job 20261214-025047_E9R.u1_audit_0baa, HEAD e53940b)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 b769b2bc8c5b06dbe02628ce8fc04f1e (md5sum checked). This section applies to that md5; the section above stays as written for 602b6a6f. Verdict in the job's record.

### RULINGS (best_step/BEST_STEP.md)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the identity is exact algebra on the run's own gradients; the null projector is the limit; nothing is claimed about the best step, R or training.

### First item, R-H0c: not tried (PASS)
The revision adds no question. No bso_E9Ru1 folder exists. L14 now names OH2/OH3 (on hold, a transport term, not this split), P7i2 and DF62.

### Earlier findings
- W1 partly fixed: L14 names the items consulted. Lookups (L67-L70) still has no movement-history line and no produced facts/assets line.
- W2 fixed: L8 says one seed closes nothing and that after a failed check the why stays open.

### Changed text, checked
- Decision: the displacement-logging licence is dropped; the decision is the record of DF66's difference.
- Stop condition (d), L5 and L8: fails, see M1.
- L38-L39, L47-L48: Muon state pin, g_t saved before opt.step(), the float64 recompute and |N p|/|a| as the split s are consistent with the identity (L29).
- L54: the lambda_SOAP debug values and "carries at theta_150, not at theta_500" match E9R.u1_knowledge.md (0.355 against half-gap 0.275; 0.215 against 0.305).

### Row
- R-H0p FAIL (M1): end state (d) says more than its test shows. No theory object is a choice; no optimizer is a bar.
- R-H9 FAIL (M1): under (d) a gap present at one state can be recorded as a stand-in product and left with no follow-up.
- R-H5 PASS (W3). R-H1 PASS. R-H3 PASS. R-H4 N/A. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: a revision answering findings; no directory move.

### Findings
- M1 (must), L8 with L5: "(d) \"no gap\" if Δ_k < 0.1 at either state" fires (i) when the gap is present at one state and not the other (e.g. Delta_150 = 0.55, Delta_500 = 0.05), and (ii) when the gap is large and reversed (e.g. Delta = -0.5, Muon's share the larger). L5 then records "no gap once the real batch gradient is used" and re-records DF66's gap as a product of its stand-in g. Both are false for those inputs and drop an open difference. Fix, minimal, no run or prediction change beyond the names: (d) requires |Delta_k| < 0.1 at both states; a gap at one state only, or of opposite sign at the two, gets its own printed end state that keeps the why open and names the state(s); a reversed gap at both states is printed as reversed (the carry rule delta/Delta > 1/2 already handles the sign).
- W3 (wording), L33 and L13: "the difference of the two λ, which is what counts, is not known" is out of date against L54's debug reading; DF20's repro_r22 states (gB, SOAP state at k = 150 and 500) are still not listed as reused.
- W1 (wording, carried), L67-L70: add the movement-history line and the produced fact, run row and planned assets.

DECISION: what is recorded as the account of DF66's open removed-share difference
QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | (d) "no gap" if Δ_k < 0.1 at either state
VERDICT: BLOCK (M1; W1, W3 wording)
R-H0c: not_tried
ROW: FAIL (R-H0p, R-H9: M1)

## Delta round on the second revision (dispatcher fork of the closed expert, job 20261214-025438_E9R.u1_audit_96c1, HEAD 0ab91a8)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 7b1521196bc33240d55b27c57a2fd072 (md5sum checked). This section applies to that md5; the sections above stay as written for their versions. Verdict in the job's record.

### RULINGS (best_step/BEST_STEP.md)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the identity is exact algebra on the run's own gradients; the null projector is the limit; nothing is claimed about the best step, R or training.

### First item, R-H0c: not tried (PASS)
The revision adds no question; it splits one end state into three. No bso_E9Ru1 folder and no e9ru1 line in node/done.txt.

### Earlier findings
- M1 fixed (L8, L5, L48, L54): each state is classed present / reversed / none; (d) needs none at both; (e) takes unequal classes and (f) reversed at both, each keeping the why open. The nine class pairs each fall in exactly one branch: (none, none) in (d), six unequal pairs in (e), (reversed, reversed) in (f), (present, present) in (a)-(c).
- W1 open: Lookups (L67-L70) has no movement-history line and no produced facts/assets line.
- W3 open: L33 still calls the lambda difference unknown against L54's debug reading; L13 does not list DF20's repro_r22 states as reused.

### Row
- R-H0p PASS: (d) now says only what its test shows; no theory object is a choice; no optimizer is a bar.
- R-H9 PASS: nothing moves to closed/; every end state other than a named account or (d) keeps the why open.
- R-H5 PASS (W3). R-H1 PASS. R-H3 PASS. R-H4 N/A. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: a revision answering a finding; no directory move.

### Findings (wording, non-blocking)
- W1, L67-L70 (carried).
- W3, L33 and L13 (carried).
- W4, L5: end state (c) also covers one factor carrying at θ_150 and a different one at θ_500; record it as "no factor at both states" with the per-state carriers, not as "a several-factor one".

DECISION: what is recorded as the account of DF66's open removed-share difference
QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | (d) "no gap" if both states are none
VERDICT: PASS (W1, W3, W4 wording)
R-H0c: not_tried
ROW: PASS

## Delta round on revision 1, after the run (dispatcher fork of the closed expert, job 20261214-115709_E9R.u1_audit_6efd, HEAD 99422f7b)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 c8a1ba696a591cffafefd4a74ee1b36e (md5sum checked). This section applies to that md5; the sections above stay as written for their versions. Verdict in the job's record.

### RULINGS (best_step/BEST_STEP.md)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the identity is exact algebra on the run's own gradients; nothing is claimed about the best step, R or training.

### First item, R-H0c: not tried (PASS)
The revision adds no question and no run. closed/INDEX.md has no E9R entry. E9R.u1.u1 (same question) stands as covered by this contract, so the end state and the DF103 update are carried once.

### Checked against files
- results.json md5 6c7acfd83152a963d9eddbad10efc323; done.txt: e9ru1_mem exit=9, gate=E9R.u1.
- The table at L73-L77 recomputed from DF103's rows: all ten log differences, both gaps and the δ/Δ row agree. By the unchanged rule, C = {Γ, C_n} and both gaps are present: (b).
- V2 change (L66-L70): made after the numbers were seen and labelled so. The split sum's share agrees with the share from the saved m to under 0.001 in ln, so the reading does not rest on the cause of the 0.2% residual. Not flawed by design.

### Row
- R-H0p PASS: the end state records factors; no theory object is a choice; nothing is ranked.
- R-H9 PASS: nothing moves to closed/; one seed, preliminary, closes nothing (L8). Follow-up: see W5.
- R-H14 PASS: a revision after a run, with a new result; no directory move.
- R-H5 PASS (W1): no rerun (L70); DF103 is this contract's own run.
- R-H1 PASS (W6): the split object is the exact-arithmetic sum, named as such and set against the saved m.
- R-H3 PASS: no truncation. R-H4 N/A: published codes as reference memories. R-H11 PASS: 1 seed, CE, two states, preliminary.

### Findings (wording, non-blocking)
- W1 (carried), L82-L85: Lookups has no movement-history line and no produced facts/assets line, and "Facts used" does not name DF103.
- W5: (b) names Γ and C_n; what sets Γ, and C_n against C_g, stays open, and this contract names no follow-up file. theory/inbox/E9R.u1.u1.md:30 says it was filed as active/inbox/2026-12-14_1205_theory_why-task-request-E9R.u1-gamma.md. That file does not exist: the dispatcher reverted it (hn_logs/swarm/alarms.log, 2026-12-14T12:07:20). The request has to be filed again, as an outbound request item. When DF103 is updated, the knowledge/SUMMARY.md bullet on this difference is not explained by (b) and ends REQUESTED naming a file that exists.
- W6, L67: the 3.0e-6 CPU smoke residual is at calls 50 and 60 (61 replayed), the GPU run's at 150 and 500; say so beside the CPU/GPU contrast.
- W7, L69: E9R.u1.u2 is the open test of the TF32 attribution; name it. Its draft says no SOAP row is read unless the gap is rounding (theory/inbox/E9R.u1.u2.md, Decision), which revision 1 does not follow; say why the reading does not depend on u1.u2's outcome.

DECISION: what is recorded as the account of DF66's open removed-share difference
QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | **End state (b): several factors, Γ and C_n.**
VERDICT: PASS (W1, W5, W6, W7 wording)
R-H0c: not_tried
ROW: PASS
