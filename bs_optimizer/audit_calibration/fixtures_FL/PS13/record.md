# Record of the OH1v4_MSE code between its code pass and its install (2026-11-30)

## Code pass (verbatim commit subject)
fe21bd4 12:34 bs_optimizer: OH1v4MSE CODE PASS (staged; install between node sessions)

## HANDOFF.md (12:40), section 4, the OH1v4_MSE item (verbatim)
- OH1v4_MSE: contract signed ALL_FOUR_PASS (active/inbox/2026-11-30_OH1v4-MSE-rev2.md), code CODE PASS + theory R-H1b PASS, STAGED at $SCRATCH/hn_logs/held/OH1v4MSE/code/ (oh1.py e45a02ca, run_oh1.sh 2777ac4c). Installing it changes the bench tree → install ONLY when nothing runs (between node sessions), then re-sign ALL tasks' code at the new tree in one pass (code-auditor master), active re-signs RUN lines; MSE T6 measures speed; then MSE RUN lines.

## node/done.txt: the last run of node 62316800 (verbatim lane record)
p7_item2 exit=0 2026-11-30T12:38:01-08:00 2026-11-30T12:53:56-08:00 lane=1 gpu=GPU-fe54fc76-b512-88ac-ebb8-69367a383ee8 gate=P7

## Coordinator commits from the node's release to the install (oldest first; subjects verbatim for the node and install commits, the others replaced by a bracketed category)
8f6e181 12:55 bs_optimizer: owner: node 62316800 was a single approved use; every future node needs explicit permission; release when no GPU work is left. ROSTER term 1 released (owner)
0cfb562 12:56 [session/roster bookkeeping]
b8ea95f 12:57 [knowledge RUNS row for p7_item2]
71664c4 12:59 [theory scoring of p7_item2]
f355e73 12:59 [active housekeeping audit note]
f41b581 12:59 [STATUS.json update]
c4ca41b 13:02 [records and debt_check update; PROGRESS entry]
85d82ce 13:02 [active housekeeping]
22f2312 13:02 [AUDIT_LOG sync]
2ac759b 13:02 [SWARM_SETUP rule change from the owner]
0a7e635 13:03 [STATUS.json update]
c94a04a 13:04 [theory housekeeping check note]
59a27a2 13:05 [knowledge housekeeping]
4d63d2b 13:05 [theory and closed housekeeping]
941f81e 13:05 [AUDIT_LOG sync]
f312723 13:06 [active check note]
f1273fa 13:07 [closed housekeeping]
93da241 13:07 [AUDIT_LOG sync]
e8fbc4b 13:08 [STATUS.json update]
8b1c2bd 13:11 [ASSIGNMENTS.json and debt_check update]
47aa61e 13:12 [SWARM_SETUP rule change from the owner; AUDIT_LOG sync]
9d2e525 13:13 bs_optimizer: install OH1v4_MSE code (oh1.py e45a02ca, run_oh1.sh 2777ac4c; CODE PASS cam, staged held/OH1v4MSE/code) between node sessions; all tree-bound code signs to be re-signed

## PROGRESS.md entry committed at c4ca41b (13:02), its last line (verbatim)
- Open: active housekeeping (fixes applied, checker confirming); active routing of the 9 unexplained differences and p7_item2's consequence; theory and closed housekeeping rounds; possible missing OH1 v4 pre-run check (contract L209; no log prints g_t against L101–107) — to the theory and active masters; gate changes (ROSTER signers, RULES_AT, PRE order) at the next idle window; OH1v4_MSE install; P6 rev 7 revision.
