# G1: install the GPU gate (v5) with the code auditor's fixes
Author: main agent, 2026-11-30. Infrastructure; produces no knowledge and no theory claim.

## Why
Charter §10 says unsigned runs are refused before GPU time, but bench/runq.sh has no gate check and bench/gate_check.py does not exist (active a4, round 5). The held v5 gate is sound but would refuse every task, and has one hole (code auditor, $SCRATCH/hn_logs/held/code_auditor3/GATE_V5_INSTALL_AUDIT.md).

## Decision (R-H00)
Whether the swarm may request GPU time at all: no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed. Precision: the gate's attack suites pass and it admits a correctly signed fixture built from today's real note and RUNS.md formats. Effort: small (one worker, CPU only, about an hour).

## Needed? (R-H0)
- R-H0a: no theory question; N/A. R-H0b: nothing measured; N/A. R-H0c: gate v1–v4 history in held/gate/; v5 not installed; not closed or on hold.

## Work (exactly the code auditor's fixes, on a copy in held/G1/, then one commit)
1. gate_check.py: RUNS.md row pattern accepts extra cells after the five (`\|.*\Z`); note parsing accepts the verdict lines as the admins write them today, or NOTE_FORMAT.md is updated and the admins told — the worker states which, with one real note as fixture.
2. runq.sh writes a node/done.txt line with gate=ID; runner_v4 adds gate=ID; the gate scores every done.txt run tagged with its gate id.
3. EXTERNAL.json: add the third_party/muon pin (md5 94073fa1…, upstream f98f1cacc026).
4. Repro: check_repro.sh unique log name (mktemp, keeping `_<host>.log`), exactly one ARM line, host/GPU/md5/sha256 trailer, keeping its "REPRO OK (…; log …)" line; runq END line gets pid and host; new bench/repro_ok.sh used by the 14 wrappers listed in the audit.
5. Install in one commit with nothing running: gate_check.py and runq.sh → bench/; runner_v4.sh and DIGEST.sh → bs_optimizer/node/; EXTERNAL.json and AUDITORS.json (current instances t6, t7, c4, k5, a4, code3) → active/gates/; the 7 ungated wrappers in WRAPPERS.txt deleted or wrapped.
6. The "RUNS.md row without a run" check (gate_check.py:537–539) applies only to labels that appear in runq.log; rows for CPU/login or wrapper-test runs (host cell CPU or login, or no runq.log label) are accepted, since SWARM_SETUP §2b requires a row for every run of any kind (knowledge k5). Fixture: a task with a CPU-only row (like P3's p3_sim/p3_sim2) must open.
7. Not in scope: ~/.claude/hooks/swarm_task_gate.py (outside the project; the owner is asked separately).

## Done means
All attack suites pass (incl. new cases: 11-cell RUNS rows; a runq.sh-direct run without a RUNS row is refused next time); a fixture task signed in today's note format opens, and a fixture with CPU-only RUNS rows opens; an unsigned one is refused; code auditor CODE: PASS on the exact files; one local commit.

## Lookups
held/gate/v5/*, GATE_V5_INSTALL_AUDIT.md, REPRO_FIXES.md (code auditor), SWARM_SETUP §2b, charter §10.

## Cost and compute
CPU only on login05, seconds-long tests. No GPU, no Slurm.

## CHANGES
- rev 1.1 (main agent, 2026-11-30): item 6 added (knowledge k5: the log-without-a-run check would refuse a complete ledger); Done-means fixture added.
