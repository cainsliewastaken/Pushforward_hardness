## Audit of theory/inbox/RUN.u3.md (md5 31239552d3ff236d204cf2edf83c2e7c), active, 2026-12-14, HEAD 763ab69, job 20261214-050144_RUN.u3_audit_d021

VERDICT: PASS

Read: the contract, AUDIT_RUBRIC.compact.md, DF75, F1c, MF3, theory/inbox/Tb.u5.md (L40-L51), THEORY.md Prop. 5.12b and §9, closed/SUMMARY.md and INDEX.md, the fact-difference record of Tb.u5, the R-S2 request files.
Recomputed from $SCRATCH/hn_logs/bso_A5_line_r2/ce_s{5,6,7}.json (md5s match the contract), median s_A per seed (5/6/7): steps 5-95: 1.0 / 0.92 / 1.08; 105-395: 0.73 / 0.67 / 0.79; 405-495: 0.92 / 1.04 / 1.09; 505-595: 3.08 / 2.37 / 3.01. 0.5287/0.3522 = 1.50. (The repo HEAD had moved to 6cb9898 when the job ran.)

Items:
R-H00 PASS. The decision is named, the answer is "none", no run is asked for, and the effort is small. The outcome is close to fixed (a design reads its own scale), and the note closes from saved output at matching cost.
R-H0a PASS, R-H0b PASS, R-H0c PASS. Needed? block present: theory partly, knowledge partly, closed tried.
R-H5 PASS (non-must finding 1). The task was opened by difference 2 of DF75's source record ("opened": "RUN.u3"). Against Tb.u5's signed paragraph it adds the statement that no single η0 is line-optimal along SOAP's run, names the carriers and widens T1. The answer does not change.
R-H6 PASS: three seeds, marked preliminary; no constancy claim on the two Muon values.
R-H8, R-H10, R-H13 N/A: no run.
R-H14 PASS: a new task from a fact difference; no repeated return.
R-S3 PASS: reading saved files only.

Findings (none must; fix at signing):
1. L37 "Tried before" omits Tb.u5 itself, whose paragraph "Why the tuned η0 sits where it does" (theory/inbox/Tb.u5.md:40) closed the same question as decided. Name it and say what is new here.
2. L24: "early and middle" is steps 105-395; over steps 5-95 the median s_A is about 1 (0.92-1.08), so "below 1 early" is wrong for that band. The ratio to the late band is 3.0-4.6, not "3 to 4". "[exact]" holds for the identity and the saved states; the band medians are three-seed preliminary values.
3. L28: R11 is in active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md, not the 1303 file. R15 and R8 carry neighbouring questions (SOAP's late tail; Muon's aux-rate dependence), not why SOAP's η0 sits where it does; the contract's "stays on the §9 line" is the accurate statement for that part.
4. L34: the knowledge record that keeps DF75's open item (2) should point to this closure with revive triggers T1/T2, so it is not reopened from the same difference.

QUOTE: bs_optimizer/theory/inbox/RUN.u3.md | A design reads its scale at each state from the line optimum (Theorem 2.4; the cap at the edge of R) and takes no η0 and no schedule factor from a reference.
