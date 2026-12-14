## Audit of theory/inbox/BGKSTEP.u1.md (md5 8154b71fa0e6ea6e0fe1cadd5ad325da), active, 2026-12-14, HEAD 55806237, job 20261214-060241_BGKSTEP.u1_audit_9cc3

VERDICT: BLOCK (one must, on the CE close; the MSE hold and "no run now" stand).

Read: the contract; records/facts/bgprior_align.json (difference 2); knowledge/facts/DF2, DF24, DF26, DF35, DF39, DF42, DF82; knowledge/SUMMARY.md L84-L90; closed/FOLLOWUP_2026-12-01.md L39-L43, L91-L95; active/inbox/2026-11-30_1612 (R10 answer); active/inbox/2026-12-01_1340 (C-R3 answer); BGKSTEP contract (active/inbox/2026-12-01_1320, outcome table, path conditions, R-S2, cost); theory/THEORY.md (the frozen expert's reading); compact/CHARTER.compact.md L62, L72.

Recomputed (CPU, login node, the logged res[0].hl of bso_OH1_v4_{mse,ce}): every entry of the table L28-L34 matches to rounding (MSE seed 5 at k = 600: 7.335; DF35 prints 7.33, the note 7.34).

Must 1. CE is closed as answered ("no resolved difference to explain", L36, L49) with no revive condition, and R10 is not named. R10 (why the derived-minus-fixed end difference on CE changes sign across seeds) is recorded open: knowledge/SUMMARY.md L87 REQUESTED, DF42 "Open". Its revive trigger fired (C-R3), and the answer of record was BGKSTEP (active/inbox/2026-12-01_1340 L52-L54), which reads CE to k = 100 only. The sign split forms after k = 100: at k = 100 the fixed gain is lower at 3 of 3 seeds (+0.018, +0.052, +0.036), at k = 600 the signs are -0.025, +0.033, +0.003. So this note is where R10's remaining part is disposed of, and it must say so: name R10 and DF42's open line, and either hold CE with a revive trigger (for example: a design contract sets or reads a CE memory gain past k = 100; or another problem or more seeds resolve a difference; or BGKSTEP's CE row is path) or state why R10 needs none. An unresolved paired mean supports "no run now"; it does not answer why the seeds differ (CHARTER compact L62).

Non-blocking.
- N1 (L36). The absolute CE gap falls from k = 100 to 600 at all three seeds (-0.043, -0.019, -0.032), while the excess ratio falls at seeds 5 and 7 and rises at seed 6 (1.08 to 1.12). The note reads MSE late by the ratio and CE by the absolute difference; say which measure decides CE and print both readings. Preliminary, post hoc.
- N2 (L37). DF26 is listed in Lookups but not used: on MSE seed 5 replaying arm 1's gain levels as a schedule ends with arm 1, so the end gap is carried by the gain's level and not by ppool's per-step noise (1 seed, preliminary). It is the one logged reading past k = 100 that removes a per-step item; state it beside "no measured per-step cause".
- N3 (L43-L46). If BGKSTEP's MSE row is indeterminate (row 7), runs seed 6 and stays indeterminate, none of T1-T4 fires. Widen T3 to "ends with no per-step or path row".
- N4 (L49). A closed note is not a cover for an open difference. DF39's uncovered line is REQUESTED; after this close the record should point at the closed/INDEX.md hold line carrying T1-T4, not at this task.
- N5 (L40). The 51 min is an upper figure: arm 1's MSE states at k = 100 and 300 are saved (bso_BESTGAIN/states_mse). The decision rests on decision value, not on this number.

Items: R-H00 PASS. R-H0a-c FAIL (CE: the recorded request R10 is not looked up or disposed of). R-H5 FAIL for the same line (Lookups omit R10 and the C-R3 answer); no rerun is proposed. R-H6 PASS. R-H8 N/A (no run). R-H10 PASS (stand-ins and post hoc arithmetic labelled). R-H13 N/A. R-H14 PASS. R-S3 PASS.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u1.md | There is no resolved difference for a run past k = 100 to explain.

## Audit of theory/inbox/BGKSTEP.u1.md (md5 7ea44bf55e87b01b07436ca34b33f181), active, 2026-12-14, job HEAD 04358232, job 20261214-062126_BGKSTEP.u1_audit_b924

VERDICT: PASS (no must). The four musts of the round on md5 8154b71f are answered.

Read: the revised note; this file's earlier section and the closed and knowledge sections; records/pipeline/BGKSTEP.u1; the note's line cites; DF2, DF24, DF26, DF42; the R10 answer (active/inbox/2026-11-30_1612 L5-L10); C-R3 (closed/FOLLOWUP_2026-12-01.md); BGPRIOR rev 5 run plan and part 1; node/done.txt under $SCRATCH/hn_logs; the BGKSTEP run folder.

Answered musts.
- active and closed (CE closed with R10 not named): L37 names R10 and DF42's open line and holds the part past k = 100 under C1-C3; L15 and L56 say it stays open. C2 matches R10's own BENCH2 trigger (R10 answer L10).
- knowledge M1 (bgprior_align_mse not cited): L38, L41 and T1 name it, and say what it leaves open (arm 2's own states, later steps). Checked: the label has not run (no bso_BGPRIOR/align_mse, no done.txt line; only its smoke).
- knowledge M2 (arm 1's saved state): L41 and T1 reuse bso_BESTGAIN/states_mse/state_k300.pt; only arm 2 needs a replay (300 x 5.1 s, about 26 min); Lookups list the asset.

Recounted (CPU, login node, logged res[0].hl of bso_OH1_v4_{mse,ce}): CE L1 - L2 past k = 100 is positive at 50 of 50 points at seed 6, 44 of 50 at seed 7, negative at 40 of 50 at seed 5, as L36 says. "No run now" rests on decision value: BGKSTEP's MSE leg was still running at this audit, so it has no MSE row, and no design contract read here sets a gain past k = 100.

Non-blocking.
- N1 (L41 area, L38). DF26 is in Lookups and unused: on MSE seed 5 the end gap is carried by the gain's level, not ppool's per-step noise (1 seed, preliminary). It belongs beside "no measured per-step cause".
- N2 (L52). T3 does not cover an MSE row that is indeterminate after its second seed; "ends with no per-step or path row" would. T4 still brings it back when a design needs it.
- N3 (L56). A closed task is not a cover: the knowledge record should point at the hold line carrying C1-C3 and T1-T4 (closed/INDEX.md), and the MSE part stays REQUESTED (R14).
- N4 (L19, L37). Cites have shifted by a line: the R10 bullet is at knowledge/SUMMARY.md L88 at this audit, and "more than one step" is at theory/THEORY.md L901.

Items: R-H00 PASS. R-H0a-c PASS (partly measured; no rerun proposed). R-H5 PASS. R-H6 PASS. R-H8 N/A (no run). R-H10 PASS (stand-ins and post hoc arithmetic labelled). R-H13 N/A. R-H14 PASS. R-S3 PASS.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u1.md | That unresolved mean supports no run now. It does not say why the seeds differ.
