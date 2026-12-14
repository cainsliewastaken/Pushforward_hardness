# Proposal: close the two knowledge OWED lines that no job has taken up (knowledge, propose_next)

Job 20261214-040322_NONE_propose_next_6298, HEAD e84b368. No run, no design, no compute. Not audited.

Both lines are in `$SCRATCH/hn_logs/node/debt/DEBT_knowledge.txt` (written 2026-12-14T02:08). A search of `$SCRATCH/hn_logs/swarm/queue/*/*/` for their ids (OW-b0af5ff4e0, OW-cff7f1e510) finds no job. The third line there, d4u2_dump, has since been answered NOT-NEW (`bs_optimizer/records/facts/d4u2_dump.json`).

## 1. OW-cff7f1e510: ASSETS row for MSEgap_B (active/gates/notes/LSORD_knowledge.md L40)

`knowledge/ASSETS.md` has rows for the four `state_k*.pt` files and the replay readings, none for:

- `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/pools.pt` (the file exists; its contents were not read here. `onestep.json` field `pools` records hash_pool e9fe1e0e60cb26fc961a3a36f9ce9bff, hash_check 5d4dad19f2f6034a66b338bfa6e9e81d, overlap 0).
- `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json`: states k = 60, 100, 300, 500, and for each of the directions u1 and uc the lists `seq_dh_i` and `seq_dh_ii` (read at k = 60: 1024 entries each).

MSE, seed 5, run msegap_B_s5_try3 (d2dbd5d, DF24). Add the rows, then the `DONE:` line with the OWED line's text.

## 2. OW-b0af5ff4e0: re-implementation bullet (active/gates/notes/A4_knowledge.md L40)

`knowledge/SUMMARY.md` L75 still reads "A4 was not created; the owner's confirmation is pending ... REQUESTED ... (R6)". STATUS.json has A4 (reopened 2026-12-01, proposed), and a contract exists (`active/inbox/2026-12-14_0043_propose-next_active.md`). Rewrite the bullet to end `COVERED: A4`.

The same OWED line also asks for ASSETS planned rows for bso_A4 "once approved". Check A4's approval first: add the rows if it is approved; if not, the line cannot be marked DONE yet and needs a follow-up form that records the wait.

## 3. Follow-up (job 20261214-040904_A4_followup_9384, HEAD b64e0e2)

That job's write set is this file only, so the two edits are routed as outbound requests. Nothing here is DONE yet.

**A4 approval:** A4 has run under its field gate (`knowledge/RUNS.md` rows a4_smoke and a4_ends, both exit=3: refused by the wrapper before any arm ran, nothing measured). The planned rows are therefore due now.

### 3a. `knowledge/ASSETS.md`: two made rows (section "Our designs, facts DF22–DF37")

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/pools.pt` | the cap's pools of the replay: xp, yp (256 sequences) and x1k, y1k (1024 check sequences), their seeds and hash-list md5s (keys as saved by `bench/oh1.py` L1182–L1185; file not opened) | MSE, seed 5 | msegap_B_s5_try3 (producer, per folder) | DF24 |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json` | per state and per direction (u1, uc): per-sequence lists `seq_dh_i`, `seq_dh_ii`, 1024 entries each; also the pool hashes | MSE, seed 5, k = 60, 100, 300, 500 | msegap_B_s5_try3 | DF24 |

### 3b. `knowledge/ASSETS.md`: planned rows (section "Planned")

| path | what it will hold | loss, seed, rate, step(s) | run id | planned by |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_A4/ends/` | all-switches-off harness runs, `bso.run_bso` (ARM0) runs and all-on runs, one json per arm; held-out trajectories | MSE rates 0.02, 0.025, CE rate 0.04, seeds 5–7, 600 steps; plus the stall runs of the contract | a4_ends | planned: `2026-12-14_0043_propose-next_active.md` (A4, rev 3) |
| `$SCRATCH/hn_logs/bso_A4/step/` | per-switch per-step contrasts along replayed published SOAP (`step_<loss>_s<seed>_lr<rate>.json`) | the three cells, seeds 5–7, calls 2, 3, 5, 11, 12, …, 151, 152 | a4_step | planned: A4 rev 3 |
| `$SCRATCH/hn_logs/bso_A4/switch/` | one-switch-added and one-switch-removed runs, one json per arm, and `results.json` (the share table) | the three cells, seeds 5–7, 600 steps; stall runs | a4_switch | planned: A4 rev 3 |

### 3c. `knowledge/SUMMARY.md`: replace the re-implementation bullet of "Unexplained differences" with

- Why the re-implementation differs from published SOAP: A4 (reopened; contract `active/inbox/2026-12-14_0043_propose-next_active.md`) measures it switch by switch; no result yet [C6, C11]. COVERED: A4

### 3d. Closing the two OWED lines, after 3a–3c are committed

In the gate note that carries each OWED line, a column-0 `DONE:` line with that line's exact text, then `|` and the commit of the edit. Not before: the line stays debt until the rows and the bullet are in the files.
