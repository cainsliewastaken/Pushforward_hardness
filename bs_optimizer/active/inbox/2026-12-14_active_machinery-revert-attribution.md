MACHINERY: revert-attribution

# MACHINERY contract (active role; job 20261214-124103_NONE_followup_05d3, HEAD 0d841b1c; source `active/inbox/2026-12-14_1219_propose-next_active.md`)

Tooling only: no run, no GPU, no training, no theory quantity (R-H1 does not apply). Nothing is staged or installed by this job.

## Who builds it
No swarm job can: `node/swarm/jobq.py` refuses any write set in or above `bs_optimizer/node/` (commit 50f20216; "changes to it go through the owner's coordinator chat"). So the owner's coordinator chat stages it, tests it and installs it.

The request asks for an audit by a separate code instance before install. The owner said on 2026-12-13, in that same commit message: "The audits are for actual swarm work, so optimizer development. Your stuff does not require audits." This contract therefore does not require one; the coordinator chat may still run it.

## Cause, checked against the two job transcripts and quarantine copies
| writer | file (under `active/inbox/`) | how it was written | why it was not seen as its write | writer end | reverted |
|---|---|---|---|---|---|
| `E9R.u1.u1_revise_5f86` | `..._1205_theory_why-task-request-E9R.u1-gamma.md` | `R=...; cat > "$R"` | the target starts with `$` | 12:07:22, `ok` | 12:07:20, by `E9R.u1.u3_draft_31df` |
| `Tb.m1_fact_7b06` | `..._knowledge_R-H15-DF106-information-request.md` | literal `cat > active/inbox/...`, in a command that also edits other files by a Python heredoc | the file was already gone, and `transcript_writes` keeps a Bash target only if the file exists | 12:14:15, `ok` | 12:14:10, by `MCOS.u2_followup_cd43` |

Correction to the request: the second case is not missed because of the Python heredoc. Its request file was written by a literal redirect; the existing-file filter dropped it.

Timing, from the quarantine copy's mtime (whole seconds) against the writing call:
- E9R: call 12:05:45.666 to 12:05:45.979, mtime 12:05:45 (0.67 s before the call starts).
- Tb.m1: call 12:13:25.630 to 12:13:26.305, mtime 12:13:26 (inside).
- So the slack on each side of the window is 2 s. A smaller slack below 1 s would miss the E9R case.

## Fix 1: attribute a reverted file by name and time
1. `post_job_diff` and `clean_orphans` log in `cleaned.jsonl`, besides today's fields: the reverted file's `mtime`, its quarantine copy (`copy`), and `new` (it was untracked). Read the mtime before restoring.
2. A job owns a reverted or stray path if one of its write-capable tool calls, after its `t0`, names the basename and the call-to-result window (with the slack) holds the mtime. Write-capable: Edit, Write, NotebookEdit, MultiEdit (by `file_path`), and a Bash command that has a write form (`>` or `>>` other than to `/dev/null` or a file descriptor, `tee`, `sed -i`, `cp`, `mv`, Python `open` with `w` or `a`, `write_text`). No existing-file filter on this test.
3. Both orders, in `own_violations`: writer ends first (the path is still in the tree), and writer ends later (scan `cleaned.jsonl` entries newer than its `t0`). `reap_batch` uses the same test.
4. The owning writer ends `bad_form`. Its problem line gives the quarantine path and says: file a request as an outbound item, do not write the file yourself. Consequence: its own write set is restored and the job retries, so its good work is redone, as for any write outside the set today. Mark the entry with `owner`.
5. A revert with no `owner` (or more than one claimant) raises a coordinator debt line in `swdebt.py` naming the path and the copy. It clears when a `new` path exists at HEAD (also under `inbox/merged/`), or when the coordinator appends an acknowledgement to `SW/cleaned_ack.jsonl`. A modified tracked file clears only by acknowledgement.

A name built at run time (for example with `$(date)`) is not in the command, so it is not attributed; item 5 still reports it.

## Fix 2: a cited inbox path must exist
1. At `commit_job` (added lines only; a new file counts whole) and in `runrec.validate_fact`, take every `<role>/inbox/*.md` path cited after `REQUESTED:` or `filed as` / `filed in`.
2. It passes if it is at HEAD (in `inbox/` or `inbox/merged/`) or in the job's write set and written. Otherwise append it to `SW/missing_cites.jsonl` with the job and role. It does not refuse the job.
3. A `swdebt.py` row raises a line for the citing role until the path exists. The row reads only that file and tests existence: no per-cycle text scan (owner 2026-12-13).

## Tests (`node/swarm/tests`, CPU, login node)
- Replay of both cases from fixture transcripts with the times above: each writer is blamed, in both orders.
- A reader is not blamed: `Read`, and `cat <file> 2>/dev/null`, while another job's file is in flight.
- Two claimants: no owner, one coordinator line.
- An unattributed revert gives the line; the acknowledgement clears it.
- A cited path present only under `inbox/merged/` passes; a missing one is recorded and clears once it exists.
- The existing swarm suites and the rule self-test run, each reported with pass and fail counts.

## Boundaries
`node/swarm/swarmd.py`, `runrec.py`, `swdebt.py` and `tests/` only. No change to gate notes, canonical files, STATUS.json or ROSTER. Kill no process; restart the dispatcher only with the owner's yes.

## Not covered
- A reader whose Bash command has a write form, names the file, and is running at the moment of the write would be blamed with the writer; item 5 then reports two claimants.
- The two lost files are handled elsewhere (source file, "Answers"); this contract restores nothing.
