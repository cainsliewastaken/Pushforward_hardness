# E9R.u1.u2: closed audit (dispatcher fork of the closed expert, job 20261214-115709_E9R.u1.u2_audit_d201, job HEAD 99422f7b, read at b131b43b)

Contract: bs_optimizer/theory/inbox/E9R.u1.u2.md, contract_md5 a41c0886493df66492ae4481468f2477 (md5sum checked). Verdict: BLOCK. Both must findings are text; the measurement itself is not tried and should not be dropped. Labels: 1 seed, CE, two states, preliminary.

## RULINGS (best_step/BEST_STEP.md)
- The contract states "none touched". Agreed: it measures one published code's arithmetic and says nothing about a step or about training. Obeyed.

## First item, R-H0c: not in closed/; partly read already
closed/INDEX.md and closed/SUMMARY.md: no entry asks what rounding does to an optimizer's memory. TF32POOL (cited by closed/FOLLOWUP_2026-12-01.md) is the pool draw, DF58 a rebuild of SOAP's step, DF12 one reproduced corner: none answers this question.
GREP: tf32|TF32 -- bs_optimizer/closed/INDEX.md bs_optimizer/closed/SUMMARY.md
Read already: the CPU smoke of e9ru1_mem (no TF32 arithmetic on CPU) has |sum c g - saved memory|/|saved| = 2.96e-06 and 3.03e-06 for SOAP at its states 50 and 60 ($SCRATCH/hn_logs/held/E9R.u1/smoke_r02.log, L28, L62; debug). E9R.u1 revision 1 (bs_optimizer/theory/inbox/E9R.u1.md, md5 c8a1ba69) cites it and says no run isolates TF32. The smoke differs in device, states and gradients, so it does not settle the question.

## Findings
- M1 (must), L14 and L52-L55: "No record has e with TF32 off", and neither Needed? nor Lookups names the CPU smoke or revision 1 (WORKER_GUIDE §4: a prior try is named with what is different). Minimal fix: cite both and say what this run adds (the same GPU path and gradients, the run's states, one flag changed); add the tried-before, movement-history and will-produce lines.
- M2 (must), L7: the named decision (how E9R.u1.u1 treats Verification 2; whether SOAP rows of E9R.u1 are read) is already taken: E9R.u1 revision 1 reads them with the GPU residual recorded, and the saved-m share agrees with s of the sum to under 0.001 in ln. What this result still changes is revision 1's attribution. Minimal fix: name that decision: (a) records the attribution as measured; (b) or (c) withdraws it and leaves the why open.
- W1 (wording), Stop condition (b), (c): the open why names no follow-up. Add that the fact job records it as a difference with a request.

## Row
- R-H0p PASS: no theory object is treated as a choice; no optimizer is a bar.
- R-H9 PASS: nothing moves to closed/. This task is the tracked follow-up of difference 2 of records/facts/e9ru1_mem.json.
- R-H14 PASS: a new unit; no directory move.
- R-H5 FAIL (M1, M2).
- R-H1 PASS: a_k uses E9R.u1's weights, m_arm the replay's live record (bench/e9ru1_mem.py replay_soap); the script is not yet written, so the code role checks it.
- R-H3 PASS: no truncation. R-H4 N/A: no optimizer is a reference for a bar.
- R-H11 PASS: 1 seed, CE, two states, preliminary.

DECISION: how task E9R.u1.u1 treats the Verification 2 that halted E9R.u1
QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | **R-H0b knowledge: partly.** DF58 (knowledge/SUMMARY.md:66) shows a rebuild of SOAP's *step* depends on the TF32 flag
VERDICT: BLOCK (M1, M2; W1 wording)
R-H0c: not_tried
ROW: FAIL (R-H5: M1, M2)

## Delta audit of revision 1 (dispatcher fork of the closed expert, job 20261214-122259_E9R.u1.u2_audit_340b, HEAD f53c4e5b)

Contract: bs_optimizer/theory/inbox/E9R.u1.u2.md, contract_md5 722a5c51aa611d9d967a79825faaef05 (md5sum checked). Verdict: PASS. Labels: 1 seed, CE, two states, preliminary.

### RULINGS (best_step/BEST_STEP.md)
- The contract states "none touched". Agreed: it measures one published code's arithmetic and says nothing about a step or about training. Obeyed.

### Earlier findings of this role
- M1 fixed: L14 cites the CPU smoke (2.96e-06 and 3.03e-06, checked in held/E9R.u1/smoke_r02.log L28, L62) and E9R.u1 revision 1 (L67, L69), and says what this run adds (same GPU path and gradients, the run's states, one flag changed). L57-L58 give tried-before and movement history; L56 gives what will be produced.
- M2 fixed: L7 names the decision still open, E9R.u1 revision 1's TF32 attribution and DF103 open point (2) (both checked: theory/inbox/E9R.u1.md L69, knowledge/facts/DF103.md L19).
- W1 fixed: L7 says (b) or (c) is recorded by the fact job as a difference with a request.

### First item: closed, not tried
closed/INDEX.md and closed/SUMMARY.md hold no entry on what rounding does to an optimizer's memory. E9R.u1.u1 (covered by E9R.u1 revision 1, no run) bounds the gap's effect and does not change the flag. No GPU replay of SOAP's memory with TF32 off is in knowledge/ASSETS.md or in the E9R held logs seen; soapmem/ and bench/e9ru1_soapmem.py do not exist yet.

### Row
- R-H0p PASS: no theory object is treated as a choice; end state (a) is read only as "TF32 in the optimizer step" (L10); no optimizer is a bar.
- R-H9 PASS: nothing moves to closed/. The task is the tracked follow-up of difference 2 of records/facts/e9ru1_mem.json.
- R-H14 PASS: new unit, no STATUS.json entry, no directory move.
- R-H5 PASS: M1 and M2 fixed; replay_soap.pt (md5 e7be0973, checked) is reused.
- R-H1 PASS: a_k uses E9R.u1's weights and m_arm the replay's live record; Verification 1 stops the reading if the feed is not the replay. The script is not written yet; the code role checks it (bso.tf32_set in bench/bso.py also switches cudnn and the precision setting).
- R-H3 PASS: no truncation. R-H4 N/A: no optimizer is a reference for a bar.
- R-H11 PASS: 1 seed, CE, two states, preliminary.

### Wording (non-blocking)
- L13 cites theory/THEORY.md:623 for row 7b; that row is at L630 now (L623 was row 7c at the draft revision's head).
- L15 and L56 cite knowledge/ASSETS.md:396 for replay_soap.pt; the row is at L397.
- L21's per-tensor values come from a script that was not saved; the note says "CPU read" (the knowledge role's R-H12).

DECISION: whether the TF32 attribution in E9R.u1 revision 1 and open point (2) of DF103 are recorded as measured or withdrawn
QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | - **Next decision this changes:** whether the TF32 attribution in E9R.u1 revision 1
VERDICT: PASS
R-H0c: not_tried
ROW: PASS
