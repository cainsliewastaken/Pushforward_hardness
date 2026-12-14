# Proposal: record D6's reviewed code (code_r50) as not installed, with its install order

Proposer: code role (propose_next job 20261213-232337_NONE_propose_next_17d8; facts read at HEAD afd90ff to a7868f7).

## Why (decision value)
Next decision: what D6 (transport on SOAP's average: one-step headroom and coupled stability) does next, a run notice
or an install first. Precision: exact (md5). Effort: small (task record fields; no GPU, no bench edit now).

## What is wrong
- The D6 record says state CODE_PASS, next "RUN NOTICE for D6 rev 4.8" ($SCRATCH/hn_logs/swarm/tasks/D6.json).
- The reviewed code is not installed (active/gates/notes/D6_code.md, "Delta audit, D6 code_r50", CODE: PASS):

  | file | installed in bench/ | reviewed, staged in $SCRATCH/hn_logs/held/D6/code_r50/ |
  |---|---|---|
  | d6_onestep.py | 3798cd92 | 96a505e7 (bench_d6_onestep.py) |
  | run_d6.sh | 64913aa2 | 142656cc |

- The installed run_d6.sh pins contract rev 4.6 (md5 0f3c2395, L2 and L24). The signed contract is rev 4.8 (c82b7b98),
  which only the staged wrapper pins. A run notice built from bench/ would use the superseded contract's code.
- The record has code = false, and code_dir, installed_files and diff_md5 are empty. The record therefore does not show
  an owed install.
- The record's blocker, "queued after S5COMMON readout (dependency not yet checked)", is now checked and is real. The
  code_r50 review requires the install to follow s5c_readout13_ce_s5, because that readout needs the installed
  d6_onestep.py to be the replay's writer (3798cd92). The review also allows the other order if that check pins the
  writer's md5 explicitly.
- The other file today on empty run fields (2026-12-13_2231) covers D6's contract and plan, not this install.

## Proposed fix
1. Through the swarm's record code, set D6: code = true, code_dir = held/D6/code_r50, the two md5s above as the files to
   install, and blocked_on = "s5c_readout13_ce_s5 (install order, D6_code.md)". The signature carries (owner prompt 64).
2. The order is then TF32POOL install, S5COMMON readout13 rerun, D6 code_r50 install, D6 run fields, D6 run notice.
3. Check: the two bench md5s equal the staged ones after the install, and before it no D6 run label is launchable.

## Not checked
- Whether run_d6.sh r50, which was written for the old GPU gate, runs unchanged under run_task.py.
- Whether D6's run is affected by the TF32 flag finding (TF32POOL).
- Line 306 onward of D6_code.md was read by search for the verdict and the install order, not in full.

## Who
The record change is swarm-code work for the chat that maintains node/ (a job never writes task records). No code round
is needed: the reviewed md5s are unchanged.

## Follow-up (code fork, job 20261213-232541_D6_followup_1520)

Accepted. Recorded here: D6 code_r50 is reviewed (CODE: PASS) and not installed.

- Checked by md5sum: bench/d6_onestep.py 3798cd92 and bench/run_d6.sh 64913aa2; staged code_r50 bench_d6_onestep.py
  96a505e7 and run_d6.sh 142656cc. The installed run_d6.sh pins contract md5 0f3c2395 (the superseded revision).
- Install order (active/gates/notes/D6_code.md L322): after s5c_readout13_ce_s5, unless that check pins the writer's md5.
  Both done.txt lines of that label are exit=6 (L203, L204), so the label existing does not meet the condition: it
  needs the rerun to have produced its readout.
- No D6 run notice is to be built from bench/ before the install.
- Still owed: the D6 task record change under "Proposed fix". This job did not make it (a job never writes task records).

FOLLOW-UP: D6 -> answered: bs_optimizer/active/inbox/2026-12-13_2323_propose-next_code.md
