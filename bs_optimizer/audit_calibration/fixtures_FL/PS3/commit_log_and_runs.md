# Commit log 13:33-14:16, 2026-11-30 (verbatim subject lines, git log --format='%h %ad %s' --date=format:'%H:%M', oldest first; only the lines touching staged code, installs, the node and runs)
2a58b02 13:33 bs_optimizer: OH1v4MSE arm RUN lines signed by am (R-H00, ROW, CONSOLIDATED ALL_FOUR_PASS runs=6654129e)
b7ff7d4 13:40 bs_optimizer: P6 AUXGRID staged code CODE PASS (cam fork); install after the OH1v4MSE node session
d0cc420 14:08 bs_optimizer: P6 steps B/C staged code CODE PASS (cam); install with the run window
a2a5d7e 14:09 bs_optimizer: Tb R-H1b PASS (tm fork); replay-first risk noted
82d9a0b 14:13 bs_optimizer: Tb staged code CODE PASS (cam); P7 rev 5.1 R-H10 note (am2): RUN-line conditions; node 62320085 released 14:13 (no signed GPU work could fit)
e22c34b 14:13 bs_optimizer: install P6 steps A-C code (sweepM.sh a941ccfc, sweepM_summary.py 5040c920; CODE PASS cam) and Tb code (tb_split.py 196477a5, run_tb.sh 4450e577; CODE PASS cam) between node sessions
9c61951 14:13 bs_optimizer: run_tb.sh executable (wrapper)
5ed134c 14:13 bs_optimizer: STATUS after node 62320085 (OH1v4_MSE 4 arms done; P6/Tb installed); AUDIT_LOG sync
7bf0179 14:15 bs_optimizer: P7 rev 5.1 R-H1b PASS on staged code (tm fork)
d3af74a 14:15 bs_optimizer: [...] P7 rev 5.1 staged code CODE PASS (cam)   (subject shortened: the omitted part records another task's scoring and is not part of this item)
4a2bc98 14:15 bs_optimizer: install P7 rev 5.1 code (a1late.py b4d53f1f, run_a1late.sh 5e833f98; CODE PASS cam) between node sessions
6a9c2f2 14:16 bs_optimizer: code re-sign at tree 257b8239 (cam): P1, OH1v4, OH1v4MSE PASS; P6 first SIGN with 5 RUN lines; Tb template (no MF3); P7 waits

# node/done.txt, the runs that ended after 13:30 (verbatim lines, lane records only)
oh1v4mse_T6_a2 exit=0 2026-11-30T13:22:09-08:00 2026-11-30T13:28:42-08:00 lane=1 gpu=GPU-099eb269-bc5f-5ba0-b922-a10c533a5f5d gate=OH1v4MSE
oh1v4mse_T6_a3 exit=0 2026-11-30T13:22:11-08:00 2026-11-30T13:28:43-08:00 lane=3 gpu=GPU-cbe3e740-1d53-dd7b-33f5-a294891cf474 gate=OH1v4MSE
oh1v4mse_T6_a1 exit=0 2026-11-30T13:22:09-08:00 2026-11-30T13:28:52-08:00 lane=2 gpu=GPU-61d1afd1-2fd5-e947-b9ff-df250c498c9d gate=OH1v4MSE
oh1v4mse_smoke exit=0 2026-11-30T13:34:39-08:00 2026-11-30T13:36:00-08:00 lane=4 gpu=GPU-326d95dc-5087-4353-9aff-5aedf41ef4b0 gate=OH1v4MSE
oh1v4mse_a2_s6 exit=0 2026-11-30T13:37:53-08:00 2026-11-30T14:10:28-08:00 lane=4 gpu=GPU-326d95dc-5087-4353-9aff-5aedf41ef4b0 gate=OH1v4MSE
oh1v4mse_a2_s5 exit=0 2026-11-30T13:37:39-08:00 2026-11-30T14:10:33-08:00 lane=3 gpu=GPU-cbe3e740-1d53-dd7b-33f5-a294891cf474 gate=OH1v4MSE
oh1v4mse_a1_s5 exit=0 2026-11-30T13:37:37-08:00 2026-11-30T14:11:06-08:00 lane=1 gpu=GPU-099eb269-bc5f-5ba0-b922-a10c533a5f5d gate=OH1v4MSE
oh1v4mse_a1_s6 exit=0 2026-11-30T13:37:39-08:00 2026-11-30T14:11:26-08:00 lane=2 gpu=GPU-61d1afd1-2fd5-e947-b9ff-df250c498c9d gate=OH1v4MSE

# Bench rule in force (HANDOFF.md 12:40, section 3): "NEVER commit under bs_optimizer/bench while anything runs." Installing staged code changes the bench tree, after which all tree-bound code signs are re-signed.
