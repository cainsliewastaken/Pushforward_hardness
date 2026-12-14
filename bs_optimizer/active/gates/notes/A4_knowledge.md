# A4 rev 2: knowledge audit (knowledge role, dispatcher fork, job 20261214-004738_A4_audit_7cf4)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 1741eae23919e9d0f2b29857b08f5316
HEAD: 4ce72f0

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the §10.7 carry is called a truncation; no partial sum is read as a result.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: end-loss shares are read as measurements, not as theory.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole, including DF55 and DF56); F1c, F14, F15, DF51, DF52, DF54; closed C6 and C11; held/code_auditor3/C11_v_at_refresh.md (code reading, no run); active/inbox q1.r1.
- Held and reused: published SOAP ends at all three cells and seeds (F1c, bso_A1_sweep0b).
- Held in part: the variant at seed 5 (DF51: MSE 0.02 10.6034, 0.025 10.6712; DF52: CE 0.04 1.3502; commit not recorded). Seeds 6, 7 are not measured.
- Not measured: any single switch, end loss or one step. The run is new.
- Planned nearby: q1.r1 step 5 (O_v), a different v-handling contrast (W2).

## Findings

**K1 (must). The stall rule cannot give its reading on the cells it names (R-H0b+, R-H2; contract L42, L56).**
The DECISION's second question is whether a handling choice is a candidate cause of SOAP's MSE stalls. A switch qualifies only if it "accounts" in an MSE cell where published SOAP stalls, and "accounts" needs seed means and one sign at all 3 seeds of the cell. F14's clear pairs fail at (seed 6, 0.03), (seed 7, 0.02 to 0.025) and (seed 5, 0.04 to 0.05); its seed 5 0.02 to 0.025 pair "has no stall". So in A4's MSE cells (0.02, 0.025) one run of six stalls: seed 7 at 0.025. Rate 0.025 at seed 6 is that pair's fine run and seed 6's lowest published end (8.7015, F1c). A cell share therefore mixes one stalling seed with two that do not stall, and the cell gets no switch runs at all if G at seed 6 (variant not measured there) has the other sign from seeds 5 and 7, as G at seed 5 is negative (10.6712 against 23.2068, DF51).
Fix (one of): read the stall question per (seed, rate) on F14's stalling runs (seed 7 0.025; add seed 6 0.03 and seed 5 0.05 if wanted, published ends in F1c), with those runs not gated by the cell sign rule and the reading labelled one run per cell; or drop the second question from the DECISION and leave the stall to q1.r1.

## Wording (non-blocking)
W1. R-H0b knowledge and Lookups: cite DF51, DF52 (the facts holding the variant's seed-5 ends). In a4_ends, compare run_bso at seed 5 with those const-arm values and report a mismatch: `bso.py` has changed since (md5 567a977a then, D1 install since).
W2. "Shared with q1.r1": also say that q1.r1's O_v measures a v-handling effect (the average recomputed in the current basis, against published) on the same MSE runs, and how switch d (M∘M against permutation) differs from it. q1.r1's own line that A4 need not remake its saved states is stale.
W3. "D1" and "D2" name the C11 leads and also tasks (D1 is a task; "since the D1 install"). Write "lead D1".
W4. State the labels of the fact to be produced: single problem, switch harness a stand-in, MSE preliminary.

## Row
R-H0b+: FAIL (K1).
R-H2: PASS otherwise. Flops 4.78e11 and 3.75e11 match C6 and DF51; "about 13 s" matches bso_A1_sweep0b/mse_s5.log.
R-H11: PASS. 3 seeds per cell.
R-H12: PASS. The contract names the output folder, a provenance block and the script md5s; the reused C6 values are stated "commit not recorded".
R-H14: PASS. C11 to active: the owner's 2026-12-01 rule and the owner's opening of A4 are new.
R-H15: PASS. A4 covers the SUMMARY bullet "Why the re-implementation differs from published SOAP" (still REQUESTED R6; knowledge's own update, below). No new optimizer difference.
R-S1: PASS. "Mode" is not used for a basis direction.
R-S2: PASS apart from K1.
R-H0p on this row: PASS. The harness is a stand-in and never a baseline; published SOAP is a reference, not a bar.

## Owed by knowledge
OWED: rewrite the SUMMARY bullet on the re-implementation to COVERED: A4 and add ASSETS planned rows for bso_A4 once approved | knowledge | none

QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | a switch is a candidate cause only if it "accounts" in an MSE cell where published SOAP stalls (F14's pairs).
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | A cell whose gap (below) does not have one sign at all 3 seeds gets no switch runs.
QUOTE: bs_optimizer/knowledge/facts/F14.md | the milder pair has no stall
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (K1)
