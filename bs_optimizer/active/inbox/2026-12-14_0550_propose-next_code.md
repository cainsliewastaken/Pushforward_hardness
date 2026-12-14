# Request: E9R.u1's run stays refused after its re-sign passed, because no code acts on a RESIGN line

Proposer: code role (propose_next job 20261214-055038_NONE_propose_next_65a2; HEAD 2ce593b5 at reading, 2026-12-14).

## Why (decision value)
Next decision: whether the signed run e9ru1_mem can launch. Precision: exact (md5 and record fields). Effort: small (two
record fields now; one rule and one test in node/swarm/). No GPU.

## What is wrong
- BENCH.f4's install (02761ead) changed bench/e9ru1_mem.py from b788ab5c (the md5 in E9R.u1's installed_files) to
  efa25aa2.
- The re-sign review passed: active/gates/notes/E9R.u1_code.md ends `RESIGN: PASS efa25aa213de0d5af41c102b9791fa68`
  (job 20261214-054106_E9R.u1_followup_a010).
- SW/tasks/E9R.u1.json still has installed_files b788ab5c and the run_requires hold on e9ru1_mem ("until BENCH.f4
  installs and E9R.u1's re-sign review ends RESIGN: PASS", request c85c). Both conditions of the hold are met.
- So run_gate() (node/swarm/pipeline.py) refuses the run twice: "installed file ... changed since install" and the hold.
- resign_others() (pipeline.py L673 on) queues the review and asks for a `RESIGN:` line. A search of node/ for RESIGN
  finds only that job text: nothing reads the answer. No job for E9R.u1 is queued after a010.
- D4.m1 met the same stop earlier (active/gates/notes/BENCH_code.md L275). It recurs at every install that touches a
  file another live task installed.

## Proposed
1. Now (coordinator chat, since jobs never write the record): in SW/tasks/E9R.u1.json set installed_files for
   bs_optimizer/bench/e9ru1_mem.py to efa25aa213de0d5af41c102b9791fa68 and remove the c85c hold, after checking the file
   still has that md5.
2. Code change (node/swarm/): when a re-sign follow-up ends ok, read the last `RESIGN:` line of the note. For
   `RESIGN: PASS`, update the installed_files entry of each file whose current md5 is listed; an md5 that is no longer
   current changes nothing. For `RESIGN: FAIL`, record the finding and block the task's runs. A hold that only waits
   for the re-sign should be a field code can clear, not prose.
3. Test: B installs a file; A's install changes it; B's re-sign ends PASS; run_gate(B) no longer names that file. With
   a PASS for a stale md5 it still does.

## Not checked
- Whether the launcher retries e9ru1_mem by itself once the two fields are fixed (the record shows two "unstarted"
  entries, signal 15).
- Of the other records, only D4, D4.u2 and TF32POOL differ from their installed_files at this HEAD; all three are DONE.

## Code follow-up (job 20261214-055336_E9R.u1_followup_8c7b, HEAD b9e257f6)
Confirmed; nothing is fixed yet. `run_gate(E9R.u1, e9ru1_mem)`, called read-only at this HEAD, returns two refusals:
"installed file bs_optimizer/bench/e9ru1_mem.py changed since install" and the c85c hold. The file's md5 is
efa25aa213de0d5af41c102b9791fa68, the md5 on the note's RESIGN: PASS line, so both conditions of the hold are met.

For the coordinator (no job writes the record):
1. In SW/tasks/E9R.u1.json set installed_files["bs_optimizer/bench/e9ru1_mem.py"] to
   efa25aa213de0d5af41c102b9791fa68 and remove the run_requires hold. Then check that run_gate returns [] and that a
   launch job for e9ru1_mem appears (three earlier launches are recorded "unstarted").
2. File the node/swarm/ change in "Proposed" items 2 and 3 as machinery (code role audits before install). Two points
   for it: match the RESIGN md5 against the file's current md5, so an older PASS line changes nothing; and give a hold
   that only waits for a re-sign a field code can clear (pipeline.py drops holds only on a new contract text).
