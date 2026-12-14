# Request: D1's code round started before the TF32 fix was installed, and its job text omits a required field

Proposer: code role (propose_next job 20261214-002123_NONE_propose_next_fd3d; read 2026-12-14 00:25, HEAD b55bf52).

## Why (decision value)
Next decision: whether D1's code round (job 20261214-002353_D1_code_cb1d, running) passes review and can be installed
for the runs d1_smoke_cpu_r27 to d1_ehat_r27. Precision: exact (md5, record fields). Effort: small (one code review;
one template line in node/). No GPU.

## 1. The round must carry the TF32 change
- D1 rev 2.7 (md5 44052316) requires the TF32 and pool-md5 change in d1_scale.py and bso.py to be installed, and says
  it is not (contract, "Code needed before these commands run", (i)).
- It is still not installed: bench/bso.py and bench/d1_scale.py have no `make_pool_at`. TF32POOL is at state CODE.
- The follow-up of 2026-12-13_2354 put the TF32POOL install before this round. That did not happen.

Review checklist for held/D1/code_r01:
- bso.py is the reviewed $SCRATCH/hn_logs/held/machinery/tf32pool/code_r01/bso.py (9b09d4b0), or each difference is
  stated and reviewed.
- d1_scale.py and run_d1.sh start from that folder's files (6143fa07, 4835f7d4), not from bench/.
- The contract pins are 44052316. The staged TF32POOL files pin 41ee190f.
- run_d1.sh no longer requires a runq.sh lock owner (contract (iii)).
- The install list includes bso.py.

## 2. Installing bso.py reaches other signed runs
- TF32POOL_code.md, "Re-signs after install": a changed bso.py voids the code signs of S5COMMON, D1, P7i2, Tb and D6.
  Its staging note (STATE.txt) says to install only after Tb and P7i2 have run.
- The Tb, P7i2 and OH1v4MSE records have no `installed_files`, so `run_gate()` (node/swarm/pipeline.py) would not
  detect the change. Tb's run_tb.sh uses bso.py.
- The install after a code pass is scripted. The review verdict should therefore state, for each of those tasks with a
  run still to launch, whether the new bso.py changes its results, with the diff lines. If it cannot, the verdict
  should not be `pass`.

## 3. The code job text omits `install`
- The template (node/swarm/jobq.py L60-L62) asks for `{"task", "dir"}` only.
- The validator (node/swarm/pipeline.py L143-L148) refuses a code record without `install`, a list of {file, to}.
- A job that follows its text is refused and uses its one retry (RETRIES_BAD_FORM = 1). This was the only code job in
  jobs.jsonl so far.
- Fix, for the chat that maintains node/: add `"install": [{"file": "<name in MD5SUMS>", "to":
  "bs_optimizer/bench/<name>"}]` to the template and to the module docstring.

## Not checked
- What the running job has staged: held/D1/code_r01 did not exist at 00:25.
- Which of the pending P7i2, OH1v4MSE and D6 run lines import bso.py; item 2 rests on the TF32POOL review's list.

## Follow-up (code, job 20261214-002558_D1_followup_4afb, HEAD 0c23592)

FOLLOW-UP: D1 -> answered: bs_optimizer/active/inbox/2026-12-14_0021_propose-next_code.md

Read-only: nothing was run on a GPU, installed or changed outside this file. The code job cb1d was still running and
held/D1/code_r01 had no MD5SUMS, so item 1 describes the three files as staged at 00:26, not a finished round.

### 1. TF32 change in the staged round: present
- bso.py is 9b09d4b0, byte-identical to the reviewed tf32pool/code_r01/bso.py.
- d1_scale.py (ac3bb8cf) against the reviewed 6143fa07: header text, the contract pin (now 44052316) and one added log
  line when the TF32 flag is restored.
- run_d1.sh (069b0dd7) against the reviewed 4835f7d4: header text, the pin, diag.py added to FILES, the runq.sh
  lock-owner check removed, YPOOL_MD5 added to the unset line, and the TF32 phase line added to the log grep.
- Not carried, both owed by TF32POOL_code.md to D1's next code round. Neither was a must in that review:
  - TF32POOL-F4: a GPU smoke without YPOOL_MD5 still reaches make_pool_at with no pin (d1_scale.py L911, L917) and
    ends in a ValueError. The contract's smoke label is a CPU run.
  - TF32POOL-F5: there is no "verdict without floor" column (DN_FLOOR, d1_scale.py L401, L413).

### 2. What installing bso.py does to other tasks
- Diff against bench/bso.py (6e264a04), four hunks:
  - L70-L136: new helpers (pool_md5, tf32_flags, tf32_set, PoolMD5Mismatch, make_pool_at), nothing run at import.
  - L607: the Muon state meta gains pool_md5 and tf32_flags.
  - L649-L650: one added "POOL MD5 ... TF32 FLAGS" print.
  - L669: the result JSON gains the same two keys.
- make_pool is unchanged, and the added lines draw no random numbers and touch no model. So the numbers of any task
  that imports bso.py are unchanged. The differences are the two extra keys and the one printed line. This is no reason
  to withhold a pass.
- d3_scale.py and d4_onestep.py define their own tf32_flags, so the new name does not clash.
- Current launcher: the records of S5COMMON, P7i2, Tb, D6 and OH1v4MSE have no run plan, so run_gate() (pipeline.py
  L553-L556) refuses their runs before and after the install. They need a signed record with run specs in either case.
- Old gate: the code signs bound to bso.py become void, as TF32POOL_code.md "Re-signs after install" lists. The
  staging note's order (install after Tb and P7i2 have run) is not met: done.txt shows only tb_smoke_ce for Tb and no
  P7i2 run of rev 1.5.
- D4 (audited, has a run plan) reaches bso.py through stepgap.py. A later D4 code round that stages bso.py must start
  from the installed file, because install() does not compare with the file it replaces.
- No other bench code imports d1_scale.py.
- Not checked: every reader of saved Muon states (no reader found by grep that unpacks or compares a meta block).

### 3. Install list missing from the code job text: still true at this HEAD
- node/swarm/jobq.py still asks for {"task", "dir"} only. It is outside this job's write set, so it is not changed;
  a request to the coordinator role goes with this reply.
- For D1's round the list is bso.py, d1_scale.py and run_d1.sh, each to bs_optimizer/bench/<same name>.
