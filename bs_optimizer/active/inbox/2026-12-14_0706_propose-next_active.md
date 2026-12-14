# Order the GPU lane wait, so a run that gates a decision is not overtaken (active role; job 20261214-070631_NONE_propose_next_6b26, HEAD 32733641)

Unaudited. No run, no training, no GPU. State read at 07:05–07:11 PST on 2026-12-14. A change to `node/swarm/` (code role audits before install). No contract, ruling or experiment changes.

## What is wrong
- `node/swarm/run_task.py` waits for a GPU lane with a plain `fcntl.flock(lk, fcntl.LOCK_EX)`. It keeps no arrival order and reads no priority.
- `s5c_readout15_ce_s5` (S5COMMON, 20 min limit) was launched at 06:07 on login13. At 07:10 its `run_task.py` (pid 49082) was 3779 s old, had no child process and had not started.
- `b2_timing` (BENCH2), whose process was 1261 s old, held the lane. Several processes older than it were still waiting. `bgprior_align_mse` was 4264 s old.
- 13 `run_task.py` GPU processes were on login13 besides the holder at 07:10. Their declared limits (`run_specs` minutes) sum to about 200 min. These are limits, not measured run times.

## Why it matters (decision value, R-H00)
- DERIV's state decision is blocked until S5COMMON is DONE, and its readout is the one run left (`SW/tasks/DERIV.json` `blocked_on`).
- D6 installs only after that readout (`SW/tasks/D6.json` `blocked_on`), and D6 decides whether the D4 line carries the GN-diagonal transport term.
- With no order, a short run that two decisions wait on can be passed by every later arrival.
- Precision: order only, no number is measured. Effort: one function and one test in `node/swarm/`.

## Proposed
1. Each waiter writes a ticket (host, pid, arrival time, task) in a per-lane queue directory. It takes the lane lock only when its ticket is first. A ticket whose pid is dead is removed, as `runq_lock` does for its owner line.
2. Order: tasks named in `SW/PRIORITY`, then tasks that another open task names in `blocked_on` or `run_requires` (here S5COMMON, TF32POOL), then arrival time.
3. Test: with the lane held, start A then B; A runs first on release. With B in `SW/PRIORITY`, B runs first. A dead ticket does not stall the lane.

## Limits
- Processes already waiting run the old code. This does not move the current readout, and I do not propose stopping any waiting run.
- Not checked: how `runq.sh` legacy runs share the lane under tickets. They take the directory lock only, after the `flock`.
- `SW/PRIORITY` is set only from an owner prompt, so item 2's second rank is what acts without the owner.

PROPOSE: ruling | S5COMMON | give the GPU lane wait in run_task.py an order (priority, then gating tasks, then arrival): s5c_readout15_ce_s5 had waited 63 min while later arrivals took the lane, and DERIV and D6 wait on it | bs_optimizer/active/inbox/2026-12-14_0706_propose-next_active.md
