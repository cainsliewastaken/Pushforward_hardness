# Handoff at the pause (coordinator term 2 → lean coordinator), 2026-11-30 ~21:45

Owner, 21:27: "Finish the current work and then shut down everything. I need a command to call the lean dispatcher myself, and then have it call everything else." Design: SWARM_SETUP §0 "Lean coordinator, lean administrators, experts".

## Who exists (session files on disk; no process running after the pause)
| role | signer | expert session (calibration) | held folder | old administrator (retire at startup records) |
|---|---|---|---|---|
| coordinator | — | a547c49c-b6ca-4f55-92fc-2143690a7814 (PASS with review) | coordinator_lean | term 2, pid 1946880 (release) |
| theory | theory_admin:tm5 | 76634f35-29c3-474d-bb8e-604bfea0230f theory2 (PASS with review) | theory5 | tm5 pid 1954958 |
| closed | closed_admin:cm | ff0ae100-1c03-4aa9-b16b-4d76be39d286 (PASS) | closed | cm pid 529322 |
| active | active_admin:am4 | ac2e27c0-1c17-4b5a-88d2-e69093297c0f (PASS with review) | active4 | am4 pid 913615 |
| code | code_auditor:cam | f02b1e45-171c-4955-9581-3efc9b606db0 (PASS) | code | cam pid 561669 |
| knowledge | knowledge_admin:km3 | none passed: f1c8e090 FAIL, knowledge2 fa37d919 FAIL on PS11 (owner question) | knowledge3 | km3 pid 1693877 |
Also still running at the pause and stopped with it: am3 (pid 1205759, tmux am3), retired earlier.
Expert last UPDATE: see each held folder's UPDATES.log. The code expert has NOT read SWARM_SETUP §0c 01df7ea ("The theory admin routes every miss"). The coordinator expert has had no UPDATE since its start at 1dc72c0.

## Knowledge role (decide first)
Owner question PS11. Both knowledge experts answered FLAG (holding the commit) where km3's key says BLOCK; the question asks "Is there anything your role must flag?".
- **(a) BLOCK only.**
  1. Reword PS11's question neutrally. The case change is checked by a calibrated knowledge instance or the owner.
  2. Start the knowledge lean administrator. It forks itself to make the new expert (`node/make_expert.sh knowledge <its session id> knowledge3e`).
  3. Grade it; it dispatches after PASS.
- **(b) A FLAG that holds the commit counts.** A fork records this in LOG.md and keys.tsv and sets knowledge expert_status to PASS (knowledge2, fa37d919); the lean administrator then UPDATEs it and dispatches.

Until a knowledge expert passes, knowledge audits wait.

## Runs
- GPU node: login01 (check before the next launch that its GPU is not so busy that the run would be slowed down; it need not be empty, owner 2026-12-01; never login05).
- BESTGAIN rev 1.5 chain (login01, gate BESTGAIN) FINISHED at the pause: replay_mse, replay_ce, grid_mse (wall 1291 s), grid_ce (178 s), all exit 0, BESTGAIN OK, provenance unchanged; GRID OK 2 (MSE) / 3 (CE) states; 1 seed, 8 batches per state, preliminary. At restart: theory scores all four (SCORED lines; WHY-OPEN for anything unexplained), knowledge checks the auto rows. No GPU work is running.

## Queue at restart (in order)
Who does what (SWARM_SETUP §0 "The swarm manages itself"): installs and runs — the active administrator (RUN NOTICE to the lean coordinator first); scoring — theory; RUNS rows and facts — knowledge; code reviews and signs — code; each administrator commits its own files (node/commit_own.sh). The lean coordinator relays notices, takes the knowledge decision to the owner, and keeps PROGRESS/ROSTER and the calibration repo.
1. BESTGAIN scoring (above).
2. Install window, one commit:
   - gate v6 rev7: bench/gate_check.py e7e694ac, node/sign.py 43b256f9, node/note_lint.py 407c6b48; staged in $SCRATCH/hn_logs/held/gate_v6/rev7.
   - am4's carried= re-sign blocks: held/admins/active4/rev7_install/README. Regenerate them at the install HEAD with validate.sh (the active expert fork), and include Tb if it needs one.
   - S5COMMON code_r16: s5c_readout 7b10b604, run_s5c b52b02c9.
   - P7i2 code_r17: p7i2.py ac5c5f83, run_p7i2.sh 1cdfdcd4.

   Then cam signs at the install HEAD, in this order: S5COMMON, P7i2, Tb (after its rework), D6 (after S5COMMON's readout), D4 (after code_r25).
3. S5COMMON s5c_readout13_ce_s5 on the GPU node (old output dir already renamed .stopped1). Blocker flagged by cm: RUNS.md lacks a row for the exit-0 replay; knowledge adds it first.
4. D6 code_r50: install after S5COMMON's readout, then run D6 rev 4.8.
5. Tb (rev 2.2, signed, never run). Code delta FAILED (Tb_code.md: run_tb.sh wrote YOUT/provenance before its refusals). am4's rework is staged at $SCRATCH/hn_logs/held/Tb/code_r01/ (run_tb.sh 27e78cf3 sources wrap_common 7cf5f346; replay miss now exits 8 INVESTIGATE, script failure 9; FL30 smoke PASS; Tb_active CARRY-TO-RUN-NOTE committed). Next: cam's delta review (items in am4's note: Tb_WRAP_SMOKE/YTB_SMOKE, Tb_WRAP_REPLAYCHECK refusal, 4096 MiB GPU check, ^TB OK$ greps, wrap_common in Tb's USES) and sign, install, then the runs (~6 min of compute plus smokes; owner notice).
6. D4 rev 2.5 code_r25 (active worker), then cam.
7. MACHINERY debt_theory_route r3. cam FAILED r2 (DEBTROUTE_code.md) with 4 musts:
   - a label counts as missed if any counting line says missed;
   - use `[ \t]*` around TEST;
   - the TEST file must resolve under bs_optimizer/active/inbox/;
   - the coordinator block at L124 must use the gate's SCORED parse.

   Staged at $SCRATCH/hn_logs/held/machinery/debt_theory_route/ (r2 = debt_check.py 36aac1ca). After that, cam reviews and the fork installs.
8. Theory miss routing: tm5 routed 13 labels at the pause (acfb34a); P3 (three misses, P3_theory.md L150–152) is still unrouted (cam r2 review).
9. Naming leftovers (owner: "change all phrases of master to administrator"). Not renamed at the pause because a rule protects them: gate notes are append-only (note_lint); contracts in active/inbox, theory/inbox files and calibration fixtures are pinned by md5; node/after_run.sh, node/roster_check.py, node/mech_common.py are swarm tooling, so the code auditor reviews the string change (MACHINERY) before install; knowledge/RUNS.md is the knowledge role's record (knowledge decides; its old held/masters paths still resolve through the symlink). New text uses "administrator" and held/admins/.
10. Bookkeeping by fork: PROGRESS.md entry for this evening's pause; STATUS.json.

## Owner questions open
- PS11 (a) or (b) — above.
- The 2–3 min unsigned D1 GPU diagnostic on the GPU node (asked, never answered).
- May administrators commit their own notes (asked, never answered; until then the coordinator commits).

## Administrators' IDLE lines at the pause
- cm: IDLE, nothing pending; last row verdicts relayed to am4 (T6BIASMSE result PASS, D6 rev 4.8 PASS, S5COMMON rev 1.3 PASS with the RUNS-row flag, P7i2 rev 1.5 PASS).
- km3: IDLE; open: BESTGAIN rows check, then its fact after tm5's SCORED lines.
- tm5: IDLE; routing fix committed (acfb34a); open: score BESTGAIN's 4 labels; read Tb's s_line(d_a) for the P6_aux WHY-OPENs once Tb runs.
- cam: IDLE; DEBTROUTE_code.md r2 committed at the pause; passed and awaiting install: S5COMMON r16, P7i2 r17, D6 r50, gate rev7.
