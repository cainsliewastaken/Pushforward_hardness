# Closed review: a4_ends_r2 against C6: keep closed (job 20261214-121749_NONE_closed_review_771f, HEAD f660c081)

## RULINGS
No BEST_STEP §0–§1 ruling or §8 non-result is touched: C6 is a charter §4 rule about which code may serve as a baseline, and a4_ends_r2 reads no theory object. Its 10-step held-out rises are labelled "left R or unclassified" (charter §2: obeyed).

## Item
C6 (`closed/README.md#c6`): only the use of the SOAP re-implementation inside `bso.py` as the baseline is closed, as a consequence of charter §4. No optimizer direction is closed.

## What a4_ends_r2 measured (fact DF107; MSE preliminary, single problem)
- The diagnostic copy of published SOAP with all switches off reproduces F1c exactly (max relative difference 0, `$SCRATCH/hn_logs/node/a4_ends_r2.log:104`).
- The `bso.py` variant differs from published SOAP at seeds 5, 6, 7: below at CE 0.04 on all three seeds; on MSE 0.02 and 0.025 below at seeds 5 and 7 and above at seed 6.
- The seed-5 variant ends at MSE 0.02 and 0.025 are 10.6034 and 10.6712 (log L46, L49), matching C6's 10.60 and 10.67.
- No switch share is measured; the cause is still open.

## Decision
Keep closed. The record's premise is that the re-implementation is not published SOAP and so is not a baseline. DF107 supports it with three seeds where C6 had one, and contradicts nothing in the entry. The harness used here is labelled a stand-in, never a baseline, so nothing reverses C6's scope.

The open gaps are not C6's and need no new task from it: why the two codes differ is task A4 (C11), and the parts A4 does not cover are recorded in `records/facts/a4_ends_r2.json` with tasks A4.u1, A4.u2 and A4.u3 opened. A reopen of C6 would duplicate them (R-H5).

## For the next closed merge (wording, non-blocking)
- `closed/README.md#c6`, `closed/INDEX.md` C6 line and `closed/SUMMARY.md`: the entry says "seed 5 only". Add a pointer to DF107: at MSE 0.02 and 0.025 and CE 0.04 there are now seeds 5–7, and the sign of variant minus published changes at MSE seed 6. The cause remains unverified (A4). The other rates in the C6 table remain seed 5 only.
- `closed/SUMMARY.md` "nothing has been measured yet" (C6 bullet on the diagnostic) is out of date: endpoints are measured (DF107); the switch shares are not.
