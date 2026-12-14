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
