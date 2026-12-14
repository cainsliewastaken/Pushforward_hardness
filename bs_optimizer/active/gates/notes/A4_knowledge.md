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

# A4 rev 3: knowledge audit (knowledge role, dispatcher fork, job 20261214-005406_A4_audit_ad08)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 99d6c46e1b8527c0c71816295ccb5bc9
HEAD: 9dcdfb5

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the §10.7 carry is called a truncation; no partial sum is read as a result.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: end-loss shares and stall readings are read as measurements, not as theory.

## First item, R-H0b: PARTLY_MEASURED
Searched: the rev 2 search above, and the knowledge/ changes since HEAD 4ce72f0 (DF57–DF62, KG2's NOT-A-RESULT lines, new ASSETS rows): none measures a switch.
- Held and reused: published SOAP ends at the three cells and at the three stalling runs, seeds 5–7 (F1c).
- Held in part: the variant at seed 5 (DF51, DF52; commit not recorded). Now cited, and compared in a4_ends.
- Not measured: any single switch, at the end or at one step; the variant at seeds 6, 7.
- Planned nearby: q1.r1's O_v. Why a4_step makes its own replay is stated and holds (online shadow states from call 1, calls past 102, CE and rate 0.025).

## Earlier findings
K1 (must): met. The stall question is read per (seed, rate) on F14's three stalling runs, outside the cell sign rule, one run each, labelled preliminary. The excesses 16.8656, 15.1078 and 54.1617 recompute from F1c's ends, with F14's fine runs as pairs; F14's milder pair is rightly left out.
W1: met (DF51, DF52 cited; const-arm ends 10.6034, 10.6712, 1.3502 match the facts). W2: met, see N1. W3: met. W4: met.

## Non-blocking wording
N1. "Shared with q1.r1": O_v is read at every q1.r1 state, so on its failing rates too, not only on the rate-0.02 runs. The reason for two replays does not change.

## Row
R-H0b+: PASS.
R-H2: PASS. The count of at most 146 runs adds up (6 check, 11 variant, 9 all-on, 108 switch, 12 stall beyond the shared 6).
R-H11: PASS. 3 seeds per cell; stall readings one run each and labelled preliminary.
R-H12: PASS. Output folder, provenance block, script md5s; reused variant values come from facts labelled commit not recorded.
R-H14: PASS. As rev 2: the owner's 2026-12-01 rule and the opening of A4 are new.
R-H15: PASS. A4 covers the SUMMARY bullet on the re-implementation against published SOAP (still REQUESTED; the OWED line above stands). No new optimizer difference.
R-S1: PASS. "Mode" is not used for a basis direction.
R-S2: PASS.
R-H0p on this row: PASS. The harness is a stand-in and never a baseline; published SOAP is a reference, not a bar; a candidate is stated not to explain the stall.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | A candidate is not an explanation of the stall.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | **Stall runs, not gated by that rule:** published + x (6 arms) at
QUOTE: bs_optimizer/knowledge/facts/F14.md | the milder pair has no stall
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS

## Outcome of run a4_smoke (knowledge, HEAD 99a474b, job 20261214-024141_A4_fact_3c5c)

NOT-A-RESULT: a4_smoke | refused before the harness ran: exit=3, ABORT because $SCRATCH/hn_logs/bso_A4/smoke already existed and was not empty (node/a4_smoke.log L2; node/done.txt L225); nothing was measured and no product was made. The files in that folder are from the earlier launch of the same label that the old launcher timeout killed (swarm/runs_unstarted.jsonl L3, not a result); they are a CPU smoke and are not archived.

## Outcome of run a4_ends (knowledge, HEAD 8524404, job 20261214-030719_A4_fact_4036)

NOT-A-RESULT: a4_ends | refused before any arm ran: exit=3, ABORT "smoke has not passed" (node/a4_ends.log L5; node/done.txt, run of 2026-12-14T03:06:24); nothing was measured and no product was made. The repro check it ran first (REPRO OK 1.3642) is the standing check, not a result.

## Follow-up OW-b0af5ff4e0 (knowledge, job 20261214-041756_A4_followup_85a2)

Both parts are committed: the SUMMARY bullet in 408417f, the ASSETS planned rows for bso_A4 in d4b84c9.

DONE: rewrite the SUMMARY bullet on the re-implementation to COVERED: A4 and add ASSETS planned rows for bso_A4 once approved | 408417f
FOLLOW-UP: OW-b0af5ff4e0 -> answered: 408417f

## Outcome of run a4_step (knowledge, HEAD 3f86f56, job 20261214-043750_A4_fact_9569)

NOT-A-RESULT: a4_step | refused before the step readout ran: exit=3, ABORT "ends has not passed" (node/a4_step.log L5; node/done.txt L247); bso_A4/ holds only the earlier smoke folder, so nothing was measured and no product was made. The repro check it ran first (REPRO OK 1.3642) is the standing check, not a result. The ASSETS planned row for bso_A4/step stays planned.

# A4 rev 4: knowledge audit (knowledge role, dispatcher fork, job 20261214-050144_A4_audit_1de5)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 ba68fee689b12dc6b542ad934c1fe3ba
HEAD: 763ab69

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: Lemma 4.5a's off-diagonal drop is called a truncation; no partial sum is read as a result.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: end-loss shares and stall readings are read as measurements, not as theory.

## First item, R-H0b: PARTLY_MEASURED
Searched: the rev 2 and rev 3 searches above, and the INDEX lines added since HEAD 9dcdfb5 (DF63 to DF76) with their assets.
- Held and reused: published SOAP ends at the three cells and the three stalling runs, seeds 5 to 7 (F1c).
- Held in part: the variant at seed 5 (DF51, DF52; commit not recorded).
- New since rev 3, nearby: DF68 (q1.r1, seed 6, rates 0.025 and 0.03, partial run) reads SOAP's one step and O_v (v recomputed against published) on A4's stalling run (seed 6, 0.03). It measures no switch. Its saved states do not replace a4_step_r2's shadows, which are built online from call 1.
- Not measured: any single switch, at one step or at the end; the variant at seeds 6, 7.
- Products of the refused launches: none (the three NOT-A-RESULT lines above). The killed smoke folder is recorded in ASSETS as not a product.

## Changes from rev 3
New labels a4_smoke_r2, a4_ends_r2, a4_step_r2; stated minutes; Lemma 4.5a in place of section 10.7 (the lemma is in theory/THEORY.md and is stated for a matrix diagonal in the old basis, off-diagonal parts dropped otherwise, as the contract says). No arm, seed, cell, reading rule or output folder changed. The cause given for the new labels matches swarm/runs_unstarted.jsonl L3 and done.txt. run_a4.sh and a4_switch.py have the md5s of the reviewed code_r02; the bso.py pin matches the file.

## Non-blocking wording
N1. R-H0b and "Shared with q1.r1": cite DF68, which now holds O_v at seed 6.
N2. "Under 1 h" (Effort, Cost) against stated GPU minutes 20, 20 and 60: say which is the estimate and which the limit.

## Row
R-H0b+: PASS.
R-H2: PASS. Numbers and counts unchanged from rev 3.
R-H11: PASS. 3 seeds per cell; stall readings one run each, labelled preliminary.
R-H12: PASS. Output folders, provenance block, script md5s.
R-H14: PASS. No directory move; new labels answer refused runs.
R-H15: PASS. The SUMMARY bullet on the re-implementation is COVERED: A4. No new optimizer difference.
R-S1: PASS.
R-S2: PASS.
R-H0p on this row: PASS. The harness is a stand-in and never a baseline; published SOAP is a reference, not a bar.

## Owed by knowledge
OWED: rename the ASSETS planned rows for bso_A4 to the _r2 labels and the rev 4 md5 | knowledge | none

QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | Nothing is measured. It needs the four-role audit and a theory prediction on the new labels.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | No fact measures any single switch.
QUOTE: bs_optimizer/knowledge/facts/DF68.md | |O_v|/d = 0.031, 0.004, 0.013, 0.001, 0.005
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | Nothing is measured. It needs the four-role audit and a theory prediction on the new labels.

## Outcome of run a4_smoke_r2 (knowledge, HEAD ea6cf5f5, job 20261214-071645_A4_fact_4785)

NOT-A-RESULT: a4_smoke_r2 | smoke: a CPU code check of the A4 harness (24 calls, F of 64 sequences), exit 0, "A4 SMOKE OK" (node/a4_smoke_r2.log L120; md5 30bb5135); its pass markers compare the harness with run_soap, run_bso and its own step replay, and its 24-call readings are not measurements of any quantity A4 asks for. No product to reuse ($SCRATCH/hn_logs/bso_A4/smoke is the pass marker for the gated modes); the ASSETS planned rows for a4_ends_r2 and a4_step_r2 stay planned.

## Outcome of run a4_ends_r2 (knowledge, HEAD 3095a914, job 20261214-105826_A4_fact_3812)

Archived as DF107 (knowledge/facts/DF107.md), with its INDEX line, the made ASSETS row for bso_A4/ends and the SUMMARY bullets. The planned rows for bso_A4/step and switch now carry a4_step_r2 and rev 4 (md5 ba68fee6).

DONE: rename the ASSETS planned rows for bso_A4 to the _r2 labels and the rev 4 md5 | knowledge/ASSETS.md
