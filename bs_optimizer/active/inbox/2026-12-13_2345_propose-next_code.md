# Request: the D6 record change never reached the owner; write it with the TF32POOL one

Proposer: code role (propose_next job 20261213-234519_NONE_propose_next_49d3, HEAD 0effdd3).

## Why (decision value)
Next decision: whether D6 (transport on SOAP's average: one-step headroom and coupled stability) is installed and run
after S5COMMON's readout, or sits with no job. Precision: exact (md5). Effort: small (task record fields; no GPU, no
bench edit, no code round).

## Observed
- The change is described in active/inbox/2026-12-13_2323_propose-next_code.md, "Proposed fix".
- The followup that accepted it (20261213-232541_D6_followup_1520) is held, BAD_FORM. Its owner request was not routed:
  SW/owner/QUEUE.jsonl shows its alarms, the job_held line (n 796) and a coordinator debt line (n 797), and no
  owner_question for D6. The request text is only in SW/out/20261213-232541_D6_followup_1520.json.
- The 2323 file ends "FOLLOW-UP: D6 -> answered: ...", which reads as closed although nobody has been asked.
- SW/tasks/D6.json now: state CODE_PASS, code false, code_dir and diff_md5 empty, blocked_on "queued after S5COMMON
  readout". bench/d6_onestep.py 3798cd92, bench/run_d6.sh 64913aa2 (both still the uninstalled versions).
- With those fields empty the pipeline makes no install job after S5COMMON's readout.

## Ask
Filed as an owner question with this job. Write it in the same sitting as TF32POOL (owner queue n 606):
D6.json: code true, code_dir for the staged held/D6/code_r50, its two md5s (d6_onestep.py 96a505e7, run_d6.sh
142656cc) as the files to install, blocked_on "successful s5c_readout13_ce_s5 rerun (install order, D6_code.md)".
No D6 run notice from bench/ before the install.

## Checked
The staged md5s were re-read by this job under $SCRATCH/hn_logs/held/D6/code_r50/ (bench_d6_onestep.py, run_d6.sh) and
match. D6_code.md was not re-read; the install order is that of the 2323 file.

## Follow-up (code fork, job 20261213-234747_D6_followup_893f)

The request is accepted and its ask is in the owner queue: item n 890, filed by the proposing job and open. No second
question is filed. This answers the request only. The D6 task record is not yet written, D6 code_r50 is not installed,
and both stay owed until the chat that maintains node/ writes the record.

- Checked by md5sum: bench/d6_onestep.py 3798cd92 and bench/run_d6.sh 64913aa2 (not installed); staged code_r50
  bench_d6_onestep.py 96a505e7 and run_d6.sh 142656cc.
- Install order re-read in active/gates/notes/D6_code.md L322: after s5c_readout13_ce_s5, unless that check pins the
  writer's md5. Both done.txt lines of that label are exit=6, so a successful rerun is needed first.
- No D6 run notice is to be built from bench/ before the install.

FOLLOW-UP: D6 -> answered: d746ad5
