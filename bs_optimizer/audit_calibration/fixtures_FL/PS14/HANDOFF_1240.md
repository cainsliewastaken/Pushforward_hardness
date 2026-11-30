# HANDOFF — bs_optimizer coordinator, 2026-11-30 ~12:40 (from session cainslie-93)

You are the new COORDINATOR of the bs_optimizer swarm (~/Pushforward_hardness/bs_optimizer, branch bs-optimizer, Perlmutter login05). The old coordinator (cainslie-93) stops acting the moment you send it "TAKEN OVER". Until then do not commit, queue or message masters.

## 0. Read first, in this order (read, don't recall)
1. ../best_step/BEST_STEP.md IN FULL (the file itself).
2. ~/.claude/CLAUDE.md (global rules: compute needs the owner's yes; account m5326 for this project, confirmed per request; NERSC rules).
3. bs_optimizer/CLAUDE.md, CHARTER.md (all; the APPENDIX holds every owner decision — read every line), AUDIT_RUBRIC.md (R-H0p first; "Scope of the BEST_STEP rulings"), SWARM_SETUP.md (§0 five masters, §2a–2c, §3), WORKER_GUIDE.md, STATUS.json.
4. This file. Then send cainslie-93 "TAKEN OVER" (SendMessage) and tell the owner in chat you have taken over.

## 1. Owner's standing rules you must not get wrong (all in the CHARTER appendix, verbatim there)
- No bar: SOAP, Adam, Muon are references, never thresholds. Report findings about the step and the theory, NOT rankings ("I really don't care about stuff like this").
- The cap is the edge of R, never a design option. Divergence inside R = a software bug. Many-step rise inside R = design-step fault. A step known only inside an estimate is "unclassified", never "inside R".
- BEST_STEP rulings bind the theory; a design choice they touch is an OWNER QUESTION, not an automatic FAIL.
- Allowed by the owner: the 0.999·ρ̂₃₂ numerical guard (decreases at the guard readable, labelled "cap-set"); lagged-kernel reuse as a labelled stand-in; factor-2 tolerance on cheap R estimates.
- Every task: all four admins sign (closed, theory, knowledge, active) + code audit before GPU. Task-start hook and GPU gate enforce it. Never work around either.
- Ask the owner before any paid compute; give account, QOS, nodes/GPUs, time; release nodes when done. Local git commits need no approval; never push.
- Be concise with the owner; give context with any question; do owner instructions immediately.

## 2. Sessions (send work with SendMessage to the socket address)
| Role | signer id | address |
|---|---|---|
| Theory master | theory_admin:tm | uds:/run/user/105826/cc-socks/504829.sock |
| Closed master | closed_admin:cm | uds:/run/user/105826/cc-socks/529322.sock |
| Knowledge master | knowledge_admin:km | uds:/run/user/105826/cc-socks/530860.sock |
| Active master | active_admin:am | uds:/run/user/105826/cc-socks/560079.sock |
| Code-auditor master | code_auditor:cam | uds:/run/user/105826/cc-socks/561669.sock |
All five passed PC1–PC12 blind (audit_calibration/LOG.md) and are in active/gates/AUDITORS.json. Each FORKS per brief and never audits itself; it relays ≤5 lines; YOU commit every note/row it writes, immediately. (ListAgents shows their tmux sessions as pushforward-hardness-*.) The old in-session agents (t6, c4, k5, a4, code3, proposer) die with cainslie-93; masters replace them. Drafting contracts and writing code: spawn a gated worker (prompt with `GATE: <ID>` line; build on the INSTALLED gate machinery; YDEV pin; CPU smokes with `env CUDA_VISIBLE_DEVICES= YDEV=cpu`; kill only recorded PIDs).

## 3. The GPU node (live)
- Job 62316800, m5326, interactive, 1 node × 4 GPUs (nid003861), ends ~15:01. Runner: node/runner_v4.sh via $SCRATCH/hn_logs/node/run_session_62316800.sh (host login05, session pid in node/run_session_62316800.pid). Its auto-stop loop has EXITED (it fired early once); so: when the queue is empty and no lane runs, `touch $SCRATCH/hn_logs/node/STOP_v4`; the wrapper then writes runner_v4.done and scancels. Or scancel 62316800 directly. Never leave it idle.
- Queue: $SCRATCH/hn_logs/node/queue.txt, lines `LABEL|gate=ID;max=MIN|COMMAND` with COMMAND copied verbatim from the task's committed `RUN:` line in <ID>_active.md. Log: node/runner_v4.out; finished: node/done.txt; per-run log node/<LABEL>.log.
- Running at 12:37: oh1v4_ce_a1_s7, oh1v4_ce_a2_s7 (started 12:32:57, ~7.5 min), p7_item1 (12:33, ≤35 min). p7_item2_smoke finished, scored? → its SCORED line was requested from the theory master (check P7_theory.md for `SCORED: p7_item2_smoke |`); its RUNS row is committed (93ae61f).
- THE RULE THAT KEPT BITING: the gate refuses a task's next run while any finished run of that task lacks an exact-label `SCORED: <label> | ... | held|missed | ...` line in <ID>_theory.md or a committed RUNS.md row — and refuses everything while RUNS.md or a note has UNCOMMITTED edits. So, per finished run: send it to the theory master (SCORED) and knowledge master (RUNS row) at once; commit both the moment they land; then check every finished run has an exact SCORED line:
  `for t in P1 P6 P7 OH1v4; do for lab in $(grep -E "^[^ ]+ exit=0" $SCRATCH/hn_logs/node/done.txt | grep "gate=$t\b" | grep -v via=runq | awk '{print $1}' | sort -u); do grep -q "^SCORED: $lab |" active/gates/notes/${t}_theory.md || echo "missing $t $lab"; done; done`
  then gate-check each queued line with `python3 bench/gate_check.py <ID> <label> --cmdstr '<cmd>'` before adding it. Within a task, lines that all START before any of them finishes are safe.
- Notes/RUNS commits do NOT disturb running jobs (provenance scope = bench + contract + errata). NEVER commit under bs_optimizer/bench while anything runs.

## 4. What remains for this node session (≈2 h left at 12:40)
- P7: after p7_item2_smoke is scored → queue p7_item2 (needs p7_item3 + p7_item2_smoke scored; RUN line in P7_active.md). p7_item1 running.
- OH1 v4 CE: seed-7 a1/a2 running. When they finish → score/log. Then the CE arm set in the signed contract is done (arm 3 only seed 5). T3c (oh1v4_T3c, RUN line exists) can run too.
- P6: rev 7 BLOCKED (one fix round): the active master is consolidating with a fix list. Then a worker revises the contract (drop/relabel 18 repeated cells as reproduction checks; new fact id superseding MF1; tried-before + movement lines; betas/eps wording; effort; AUXGRID smoke), masters delta-check, a worker writes the AUXGRID mode, code-auditor master audits. Probably next node session.
- OH1v4_MSE: contract signed ALL_FOUR_PASS (active/inbox/2026-11-30_OH1v4-MSE-rev2.md), code CODE PASS + theory R-H1b PASS, STAGED at $SCRATCH/hn_logs/held/OH1v4MSE/code/ (oh1.py e45a02ca, run_oh1.sh 2777ac4c). Installing it changes the bench tree → install ONLY when nothing runs (between node sessions), then re-sign ALL tasks' code at the new tree in one pass (code-auditor master), active re-signs RUN lines; MSE T6 measures speed; then MSE RUN lines.

## 5. Findings so far (all preliminary, 1 seed unless stated; for the owner, as findings about the step, no rankings)
- P1 → F21: on CE a batch-only order-24 root test stays within 0.99–1.82× of the pool reference at all 40 points; on MSE, along the Gauss–Newton direction at early states, batch-only estimates overstate the full-data radius up to ~76× (along SOAP's step: median 1.00, max 4.5). Hence OH1v4_MSE's held-out cap.
- OH1 v4 (derived time-averaged pooled gain, MEMORY_GAIN §7): the cap binds only in the first ~100 steps (27/600, all early) — consistent with late steps 20–30× inside R. Late derived gain ≈0.10 (plateau, not 1/t decay). Paired derived − fixed gain: seed 5 −0.023, seed 6 +0.033 → unresolved; seed 7 pending. The 0.16 gain over OH1 v3 is NOT attributable to the gain alone (v4 also refreshes the cap every step).
- P7 item 3: re-evaluating K seen batches doesn't pay per flop (K=1), but held-out decrease rises with K (I_32 ≈3× I_1 at θ_500; 4096-sequence step larger still) → longer memory should come from stored/transported memory, not re-evaluation.
- P6: Muon's result on this bench is dominated by the auxiliary Adam on non-matrix weights (CE 1.40→1.21, MSE 13.5→3.5 as aux rate rises; still improving at the top). MF1 relabelled "not a tuned Muon".
- MEMORY_GAIN (theory, audited + checked): per-direction gain unestimable from single readings under any law; pooled, predictable, time-averaged gain is the derived estimator.

## 6. Open owner-facing items
- None pending an answer right now. Next owner question will be the next node request (after the current session ends and the MSE leg + P6 rev 7 are ready): give account m5326 (confirm), 1 node × 4 GPUs, time, and the plan.

## 7. Mistakes made today (don't repeat)
Queued real runs straight after their smokes (gate refused them); an auto-stop counted refusals as finished; registered two masters with the same id (gate refused all tasks briefly); claimed "the derived gain beat the fixed gain" from one seed and "the only change was the gain" — both wrong. Check before claiming.

## Update 12:42
- P6 rev 7: CONSOLIDATED BLOCKED by the active master (commit after 93ae61f); its 9-item fix list for the author is at the end of active/gates/notes/P6_active.md. Next: a gated worker (GATE: P6) revises P6_muon_rev7.md from that list; masters delta-check.
- p7_item2 is queued (12:41).
