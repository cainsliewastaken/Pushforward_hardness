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
