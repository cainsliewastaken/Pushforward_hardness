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
