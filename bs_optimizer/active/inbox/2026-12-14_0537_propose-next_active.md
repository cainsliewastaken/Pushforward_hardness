# D6 will not launch from its record as it stands: give it a blocker code can act on, and its contract and code fields (active role; job 20261214-053740_NONE_propose_next_8d46, HEAD 162baa8b)

Unaudited. No run, no training, no GPU. State read at 05:43 PST on 2026-12-14. A record change only (`SW/tasks/D6.json`, the coordinator's); no contract, code or ruling on D6's object changes. No new experiment is proposed.

## What is wrong
- D6 is at CODE_PASS with `next` "RUN NOTICE for D6 rev 4.8". Its record has no `contract`, `md5`, `code_dir`, `run_specs` or `install_map`.
- Its `blocked_on` is the text "queued after S5COMMON readout (dependency not yet checked)".
- Code skips a task with `blocked_on` (`node/swarm/pipeline.py` L357, and `run_rows` at L760), and D19 skips it too (`node/swarm/swdebt.py` L63). I found nothing that clears such a text when S5COMMON ends: only a fired revive trigger (`sources.py` L322) and, for "until revise:" texts, a new contract (`pipeline.py` L193).

## The dependency, checked: it is real
- `bench/s5c_readout.py` L490–L494 exits with STATE MD5 MISMATCH unless the installed `d6_onestep.py` is the one that wrote the saved replay states (3798cd92, installed now).
- D6 code_r50 installs `d6_onestep.py` 96a505e7. So installing it before `s5c_readout15_ce_s5` ends would make that readout refuse, and DERIV's state decision waits on that readout.
- The same holds for any rerun of that readout. So D6 installs only after S5COMMON has no readout left to run.
- The rest of r50 reverts nothing: its `wrap_common.sh` equals the installed one (7cf5f346); `run_d6.sh` goes 64913aa2 to 142656cc.

## Proposed record
- `contract`: `bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md`, md5 c82b7b9872ea5f962ab28a6b129ee5f4 (file matches; ALL_FOUR_PASS, `active/gates/notes/D6_active.md` L231).
- `code_dir`: `held/D6/code_r50/` (delta audit, `active/gates/notes/D6_code.md` L308 onward).
- `blocked_on`: "install after S5COMMON's last readout has ended", cleared by code on that event, or by the coordinator at it.
- Run plan as the contract has it: `d6_test_etaD_cpu` (login CPU), then `d6_onestep48_ce_s5` (GPU, about 8–12 min by the contract's estimate) only if the TEST gives T1 or T2.

## Decision value (R-H00)
Unchanged and not reopened: D6 decides whether the D4 line carries the GN-diagonal transport term (`active/inbox/2026-12-13_2354_propose-next_active.md` L17–L19). S5COMMON's D6-a against D6-b is a per-flop pair on 8 batches and also adds the sampled backward, so it does not replace D6's 64-batch contrast at a common scale.

## Also seen
At 05:43 `s5c_smoke15_cpu`, which comes before the readout, had waited about 37 min on the CPU run lock with no log yet. It is the first link to DERIV's state decision and to D6, so it is worth starting ahead of the other CPU smokes (`SW/PRIORITY`, the coordinator's).

PROPOSE: ruling | D6 | replace D6's unchecked text blocker with "install after S5COMMON's last readout" (dependency confirmed: d6_onestep.py md5 check) and record its signed contract, md5 and code_r50 so code can launch it | bs_optimizer/active/inbox/2026-12-14_0537_propose-next_active.md

## Follow-up: the record to write (active, job 20261214-054523_D6_followup_5217, HEAD 0a889a14)

Unaudited; no run. Checked again at this HEAD; this section supersedes the run-time statements above where they differ.

**State now.** S5COMMON is RUNNING: `s5c_smoke15_cpu` ended exit 0 (`$SCRATCH/hn_logs/node/s5c_smoke15_cpu.done`); `s5c_readout15_ce_s5` is the one run left. Its refusal is at `bench/s5c_readout.py` L491–L494. Installed `bench/d6_onestep.py` is md5 3798cd92db19f40ff355d1a233ea1d10; the replay states D6 reads are present with their pinned md5s, and `states_wrap/provenance_replay.txt` ends D6 OK.

**One correction to the proposal.** No code clears a text `blocked_on` on this event. The only code release is a HELD task's `hold.trigger` (`node/swarm/sources.py` `src_triggers`), and it moves the task to PROPOSED, which would drop D6's CODE_PASS. `run_requires` holds runs, not installs. So the text blocker stays, reworded, and the coordinator clears it when S5COMMON reaches DONE.

**Fields for `SW/tasks/D6.json`** (the coordinator's; md5s recomputed here, `md5sum -c MD5SUMS` in code_r50 all OK):
```json
{
 "contract": "bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md",
 "md5": "c82b7b9872ea5f962ab28a6b129ee5f4",
 "passed": {"closed": "c82b7b9872ea5f962ab28a6b129ee5f4", "theory": "c82b7b9872ea5f962ab28a6b129ee5f4", "knowledge": "c82b7b9872ea5f962ab28a6b129ee5f4", "active": "c82b7b9872ea5f962ab28a6b129ee5f4"},
 "code": true,
 "code_dir": "held/D6/code_r50/",
 "diff_md5": "0fc189bc0675077559608dd434307696",
 "code_pass": "0fc189bc0675077559608dd434307696",
 "install_map": [{"file": "bench_d6_onestep.py", "to": "bs_optimizer/bench/d6_onestep.py"}, {"file": "run_d6.sh", "to": "bs_optimizer/bench/run_d6.sh"}],
 "plan": ["d6_test_etaD_cpu", "d6_onestep48_ce_s5"],
 "run_specs": {
  "d6_test_etaD_cpu": {"label": "d6_test_etaD_cpu", "where": "cpu", "lane": 0, "mem_mib": 0, "minutes": 30, "command": "env -u GATE CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 ./run_d6.sh test $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_test_etaD_cpu"},
  "d6_onestep48_ce_s5": {"label": "d6_onestep48_ce_s5", "where": "gpu", "lane": 0, "mem_mib": 4096, "minutes": 20, "command": "GATE=D6 ./runq.sh d6_onestep48_ce_s5 env YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep48_ce_s5 $SCRATCH/hn_logs/bso_D6/d6_test_etaD_cpu"}
 },
 "blocked_on": ["install after S5COMMON's last readout has ended (coordinator clears at S5COMMON DONE)"],
 "next": "install code_r50 once blocked_on is cleared, then d6_test_etaD_cpu"
}
```
`wrap_common.sh` is left out of `install_map`: the staged file equals the installed one (7cf5f346). The `minutes` values are choices made here, not contract figures. Not checked here: whether `gate_check.py` accepts the GPU line at the post-install tree (the code audit asks for a signature at that tree and R-H1b).
