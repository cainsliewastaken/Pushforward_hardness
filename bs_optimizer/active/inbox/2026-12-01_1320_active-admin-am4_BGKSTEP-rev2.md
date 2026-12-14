# BGKSTEP rev 7 — over 100 steps from the one shared start θ_0, does the per-step best gain lose to the fixed gain 0.1, and is that a per-step item or a path effect? Read per loss. (active admin as proposer, active_admin:am4 (expert fork), 2026-12-01)
Status: rev 8, unsigned draft. It records readouts that exist in facts and what they already decide on CE (§"Needed?", §"Decision"; CHANGES rev 8). Rev 7 answered the stop of the plan at bgkstep_ce_run (exit REPRO_FAIL; §"The stop at bgkstep_ce_run"): the label reruns as bgkstep_ce_run2, and the smoke as bgkstep_smoke2. Source and design: the theory admin's test request `active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md` (tm5, committed 3f98726). The request fixes the start, K, the fitter, the four arms, the replay check and the predictions. This contract fixes what tm5 left to the active side (§"Choices made by the proposer") and adds no prediction.
- **Parallel with BGPRIOR** (owner, 2026-12-01: "why can't these be run in parallel? your a swarm you can do multiple things at once"; CHARTER appendix "Tests run in parallel"). BGPRIOR reads the per-step causes at saved states; this task reads them along four trajectories from θ_0. Neither waits for the other, and their within-state results are read together (request L195). GPU runs stay one at a time on the one GPU node, each with its RUN NOTICE.
- **Label rule.** Gate id = task id (gate_check.py L731–L736: `[A-Za-z0-9][A-Za-z0-9_-]{0,63}`). Run labels match `[A-Za-z0-9][A-Za-z0-9_.-]{0,127}`, lower case with the task prefix, as BESTGAIN/BGPRIOR. Task id: **BGKSTEP** (BESTGAIN, K steps).

**Why question.** At one shared prior, ppool's ĝ beats g = 0.1 for one step at all five BESTGAIN states:
- J̄(ĝ) − J̄(0.1) on MSE: k=100 −0.658 (SE 0.065), k=300 −0.0171 (0.0020);
- on CE: k=60 −0.0079 (0.00076), k=100 −0.0030 (0.00066), k=300 −0.00013 (2.6e-5).
- Sources: BESTGAIN_theory.md L387–L388; design fact r3 `2026-12-01_1345_active-admin-am4_BESTGAIN-grid-design-fact-r3.md`; seed 5, 8 batches, preliminary.

On the arms' own runs from θ_0 the fixed gain is lower:
- MSE: +7.36 / +6.69 × floor at 600 steps; the gap opens at steps 50–80 and peaks at 80–100.
- CE: the fixed gain leads from step 10, and the two arms tie at step 600 (knowledge DF35; DF42: paired mean +0.0043, SE 0.0163). So the CE several-step question is about the first 100 steps only.

ĝ and the greedy g†_t are stand-ins for the per-step best gain and keep their own names. Does the per-step choice that wins at each state still lose over 100 steps? If so, is the cause per-step (target, estimator, readout, code; CHARTER L426) or a path effect? The answer is taken separately for each loss.

## The stop at bgkstep_ce_run (rev 7)
- **Cause: the node, not the code or the contract.** The pre-run check_repro could not start its container: `FAILED to find volume "from": //global/cfs` … `FAILED to setup image` (`$SCRATCH/hn_logs/check_repro_2026-12-14_165439_2302405_Rqoy_login13.log` L1–L5; `node/bgkstep_ce_run.done`: exit=REPRO_FAIL). run_task.py ended the label before its command, so no arm ran and `bso_BGKSTEP/bgkstep_ce_run/` does not exist. The next two checks on the same node printed REPRO OK 1.3642 (`check_repro_2026-12-14_173131_391474_PvMJ_login13.log`, `check_repro_2026-12-14_174719_510294_9mZo_login13.log`).
- **No saved output answers it:** no CE trajectory under the four arms exists. So the label is not dropped.
- **Fix:** the rerun is **bgkstep_ce_run2**, with the same arms, loss, seed, minutes and memory. A contract revision changes the md5 that run_bgk.sh pins, and run_bgk.sh needs a passed smoke with its own md5, so the smoke also reruns, as **bgkstep_smoke2**. bgkstep_mse_a12 (exit 0, pass marker, DF88) is not rerun. Later labels keep their names and order.
- **Scoring:** the PREDICT lines of `BGKSTEP_theory.md` that name bgkstep_ce_run are scored on bgkstep_ce_run2; the theory admin renames the label there (ranges unchanged) and commits it before bgkstep_ce_run2 starts. No prediction was tested by the stopped label.

## Decision (R-H00)
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design (BESTGAIN, BGPRIOR, D4, D6, DERIV S2)? Or is it a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
- **Next decisions it changes, per loss:**
  1. Whether the memory design's next item stays a one-step item (BGPRIOR's (a)/(b): the gain, the free-sign step, or the gain range; or the carried prior's form, D6, D4) or goes to theory as new mathematics (a target that counts the state a step leaves; outside BEST_STEP §8 L191).
  2. Whether DERIV's and PERFLOP's one-step readouts stand as design targets (owner answer section 4(a)).
- **CE: part of the answer is known before the run (DF82; 1 seed, preliminary).** At A2's states α on F is −0.556515 (SE 0.0638) at k = 60 and −1.20842 (SE 0.052) at k = 100, both resolved below 0, and condition (iv) allows at most 1 such window readout. So, given that A2 replays the logged run (cause 1), CE has no path reading and no indeterminate outcome: it is per-step, and row 5 (carried prior) is the row that holds if rows 2–4 do not. The CE labels decide only which of rows 2–5 is CE's row, and so CE's next item. They are kept (active's R-H00 call): rows 2, 3 and 4 route to another next item than row 5 (the free-sign step, the gain range, the gain, against the prior's form), and no saved output holds their counts of 10. The CE labels are bgkstep_ce_run2 (25 min) and bgkstep_ce_read (20 min).
- **Precision the decisions need.** Signs and counts, not sizes:
  - the sign of each cross-arm held-out difference at K = 100 and at step 10 (the MSE gap at 80–100 is +23 / +44 × floor at two seeds, far above the early ±4 band);
  - the counts of readouts, out of 10, at which a within-state contrast is **resolved: |mean| ≥ 2 SE with the E12 (b) crossed SE (E12 (e) convention); no nat floor on contrasts** (E12 (d)'s floor applies only to a decrease D̄n and is under review, theory/inbox 2026-12-01_1315_theory-admin_T6clip-and-E12floor.md);
  - on MSE (3 batch dof), the SE multiple that decides each condition is set in §"Per-step causes" (M3);
  - sizes to a factor of 2.
- **Expected effort: medium.**
  - New code: one trajectory runner, one readout script and one wrapper around the installed oh1.py, bestgain_grid.py and bestgain_save.py. None of the three is edited (§"New code").
  - GPU: 229 min in 8 labels, plus a conditional ninth label of 15 min, each label ≤ 40 min (§"Cost").
  - Medium because the MSE readouts dominate and cannot go below 4 batches without losing the SE.
- **Stop condition.**
  - The per-step table of each arm: gain used, η̂* and its sign, cap-set flag, ρ̂₃₂, α_t, and for A3 the F contrast at g†_t against 0.1 on the step's batch, J̄_F(g†_t) − J̄_F(0.1).
  - The readout table at t = 10, …, 100 at each read arm's own state: contrasts with SEs, and counts.
  - The cross-arm held-out table.
  - The outcome row of §"Outcome table, read per loss", one for MSE and one for CE.
  - Nothing beyond that is run.

## Per-step causes, in order (CHARTER L426), and the reading that separates each
Per-step readings come first. The path reading is a separate reading with its own mark. It is made only after every per-step reading below has been ruled out in writing, **for that loss**.
1. **Code (replay and checks).**
   - A1 and A2 reproduce the logged held-out of OH1 v4 arm 2 / arm 1 (seed 5) at t = 10, …, 100, bitwise on the float32 json values (relative ≤ 1e-9; the maximum relative difference is printed).
   - They also reproduce every logged diag row (η, χ, R, capped at k = 10…100 in mse/ce_s5_a{1,2}.json).
   - The pool hashlist equals the logged POOLS md5s.
   - SCALE CHECK at every step of A1 and A2: the runner's own u, η̂* and ρ̂₃₂ at the arm's g equal oh1.py's taken step to ≤ 1e-6 relative.
   - Any failure is a code fault: stop.
2. **Target: sign handling of prior and reading, and the gain range** (tm5 item 4; theory M4). At each read arm's own state:
   - the sign contrast J̄(free) − J̄(same-sign);
   - the gain-range contrast J̄(same-sign) − J̄(family). "Family" is the design's one-scale step with g ∈ [0, 1]; "same-sign" allows any g ≥ 0, so it reads g > 1.
   - Both are fitted on the same order-1 model on the readout batch's xsep (numerator and Ĝ by JVP on the same xsep sequences, BGPRIOR M2). Each is capped as a whole and scored on F (BGPRIOR M1).
   - On trajectories: A4 against A2 (same memory) and against A3.
3. **Target: the gain at the design's scale and cap.** At each read arm's own state:
   - the arm's **own rule** against 0.1: J̄(ĝ_t) − J̄(0.1) at A2's states; J̄(g†_t) − J̄(0.1) at A3's states (g† selected on xsep, scored on F); J̄(g†_t) − J̄(0.1) at A1's states, where g†_t is the greedy choice at A1's state;
   - the prespecified J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) (BGPRIOR M4) are **readouts**.
4. **Estimator.**
   - (a) The gain's estimator: at A2's states, ĝ_t beside the xsep-selected g†_t (the contrast J̄(ĝ_t) − J̄(0.1) is cause 3's own-rule reading at A2).
   - (b) The greedy selection's winner's curse: the selection-to-F gap, F loss change minus xsep loss change at g†_t (loss change = after minus before; positive = xsep more optimistic), per step of A3 and per readout batch.
   - (c) The carried prior: α on F (ḡ_F·G̃⁺m⁻) at every read state, and the per-step proxy α_t on the step's xsep. "α < 0" means resolved: α_F + 2·SE_seq < 0, with SE_seq the per-sequence SE over F (BGKSTEP_theory.md owed item (2); no floor; α is not a loss). The point count (n_alpha_negpt_*) and α_t are readouts only.
5. **Readout.**
   - Every reading is a paired contrast with its E12 (b) crossed SE, never a level (BESTGAIN_theory.md L404–L421 readout caution).
   - F (2048, seed 31021) only scores.
   - The cross-arm difference is taken per sequence, on F and on F1c's held-out, with its sequence SE, and labelled "no batch or seed component; 1 seed".
- **Path effect (last; a separate reading, per loss).** Read for a loss only if all of these hold for that loss, each stated in writing in the result note, with every condition read at the states of that loss.
  - (i) Replay and checks pass (cause 1).
  - (ii) The sign contrast J̄(free) − J̄(same-sign) is resolved < 0 at no readout in the loss's window (MSE t = 50…100; CE t = 10…100), at A2's states and at A3's states.
  - (iii) At the arm's own states, its OWN rule beats 0.1 at ≥ 7 of 10 readouts, for both:
    - A2: J̄(ĝ_t) − J̄(0.1) resolved < 0;
    - A3: J̄(g†_t) − J̄(0.1) resolved < 0 (g† selected on xsep, scored on F).
    - The prespecified J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) are readouts.
  - (iv) In the window, at A2's states and at A3's states each, α on F is resolved < 0 at ≤ 1 readout (cause 4(c)).
  - (v) The cross-arm difference grows positive, for both A2 and A3: d_<arm>_A1 at t = 100 minus d_<arm>_A1 at t = 50 > 0, and d_<arm>_A1 at t = 100 > 0, each at 2 SE_seq. SE_seq is the SE of the paired per-sequence difference over F1c's 512 held-out sequences (for the growth, of the per-sequence value at t = 100 minus that at t = 50), ÷ floor.

  A loss reads path only if (i) and (iv) hold and (ii), (iii) and (v) hold for BOTH A2 and A3. Anything else is "per-step cause not exhausted: no path reading" for that loss.
  - **MSE counting (3 batch dof).** A condition that needs a resolved within-state effect ((iii)) is counted at 3.18 SE (the `_t3` counts). A condition or outcome row that reads a per-step cause ((ii), (iv), and the gain and carried-prior rows of §"Outcome table") is counted at 2 SE. This way a per-step cause is not missed, and a path reading is not made on a 3-dof false positive. (v) has no batch or seed component, so no `_t3` count: it is counted at 2 SE_seq on both losses. On CE (7 dof) every condition is counted at 2 SE.
  - **A4 gets no path reading.** Its own states are not read. On CE the free-sign step at A2's and A3's states (J̄(free) − J̄(own rule)) is printed as a readout; no outcome row reads it.

## Arms
Request L72–L85. All four arms share the batch stream, F, F1c's held-out and the xsep sets. All start from θ_0 with m⁻ = 0, and K = 100 sits inside OH1 v4's 600-step schedule: each arm stops after step 100 with the run's own kstop, so the learning-rate schedule is the logged one.
- **A1, fixed g = 0.1:** OH1 v4 arm 2's ARM line, unchanged (gain=const).
- **A2, ppool ĝ:** OH1 v4 arm 1's ARM line, unchanged (gain=ppool).
- **A3, greedy g†_t, "greedy in the design family [0, 1]":**
  - Arm 1's ARM line with the Kalman update (ea ← prior + g ν, oh1.py L506–L536) at g = g†_t.
  - g†_t is chosen before the step from the step's own batch reading on its xsep sequences, over the grid below, by the design's scale and two-sided cap (bestgain_grid.py design()/design_cap() arithmetic). It is never chosen on F or F1c.
  - At t = 1, g = 1, as ppool's init (oh1.py L520).
  - Its censoring count (g† = 1, and g† = 0) is printed per loss: `censor_top_A3` and `censor_bot_A3`, as percentages of steps.
- **A4, free-sign:**
  - Memory rule = A2's (ppool ĝ, unchanged; confirmed by theory, BGKSTEP_theory.md L40). So A4 differs from A2 only in how the step combines prior and reading.
  - The step is c_a·a + c_b·b, with a = −G̃⁺m⁻ and b = −G̃⁺ν.
  - The two coefficients are fitted on the step's xsep (order-1 2×2 on xsep, Ĝ by JVP on the same xsep). The two-sided cap is applied to the combined direction.
  - A 2×2 Gram with condition number > 1e8 falls back to the design step at ĝ; each fallback is printed and counted.

## Choices made by the proposer (request "Open for the active proposer", items 1–5)
1. **Readout batches and cadence.**
   - Cadence t = 10, 20, …, 100 (10 readouts), as in the request.
   - Batches: CE 8 (seeds 41000–41007 with their xsep), E12 (b) crossed SE with 7 batch dof; MSE 4 (seeds 41000–41003), 3 batch dof (confirmed by theory, BGKSTEP_theory.md L42).
   - Every MSE count is printed both at 2 SE (`n_*`) and at 3.18 SE (`n_*_t3`, the t₃ 0.975-quantile). Which one decides each path condition is set in §"Per-step causes" (MSE counting).
   - No nat floor on contrasts (§"Decision", precision); bgk_read.py does not call `measerr.resolve` or `d4_onestep.e12_resolve` on contrasts.
   - Read arms: A1, A2 and A3, at both losses. A4's own states are not read; A4 is read as a trajectory and through the free-sign contrast at the other arms' states.
2. **A4 on MSE: conditional** (theory's saving, BGKSTEP_theory.md L48). The condition, as the note gives it: bgkstep_mse_a4 runs only if J̄(free) − J̄(same-sign) is resolved < 0 at ≥ 2 MSE readouts, read at A1's, A2's and A3's MSE states. The keys are n_free_vs_same_neg_A1 + n_free_vs_same_neg_A2 + n_free_vs_same_neg_A3 ≥ 2, printed at 2 SE by the three MSE readout labels.
   - The wrapper applies it as a code rule: it reads those three printed counts from the md5-pinned outputs of bgkstep_mse_read_a1/a2/a3.
   - If the condition is not met, it prints `BGKSTEP SKIPPED (bgkstep_mse_a4): condition not met (n_free_vs_same_neg sum = <n>)` and exits 0 without running. Nothing depends on this label (it is last in the plan).
   - The PREDICT line for d_A4_A1_t100 is then not scored and is recorded as "not run, by the condition".
3. **Greedy grid.**
   - Points: {0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.6, 0.8, 1.0} (9 points). The request's 0.45 is replaced by 0.5 so that the prespecified contrast point g = 0.5 (BGPRIOR M4) lies on the grid.
   - The MSE brackets of BESTGAIN ([0.45, 0.55] at k=300, [0.52, 0.72] at k=100) keep 0.5 and 0.6 inside. The range stays [0, 1], the design's gain range, with no g > 1 point (confirmed by theory, BGKSTEP_theory.md L41).
   - g > 1 is read within state by the gain-range contrast (cause 2), not by the grid.
   - On CE, A3 carries the label "greedy in the design family [0, 1]" and its censoring count is printed (theory M4). Censoring is labelled, not a stop.
4. **Code: a wrapper; oh1.py untouched.**
   - The installed oh1.py (d627076d) is in the code notes' USES of 8 tasks (BESTGAIN, D1, D3, D4, D6, P7i2, S5COMMON, Tb). Editing it would void those code signatures.
   - The new gain modes are read-only hooks around the installed oh1.py, as bestgain_save.py (109dd186) already does: it monkeypatches OH1.direction and update_preconditioner, read-only.
   - Review size: about 4 new files, about 700–900 lines, plus the code auditor's R-H1b traces (§"New code"). No other task needs a re-sign.
5. **TF32 and the replay tolerance.**
   - Trajectories run at the image default (TF32 on), the setting the OH1 v4 runs used (TF32POOL_code.md L21). The runner prints the flags (cuda.matmul, cudnn, float32_matmul_precision, NVIDIA_TF32_OVERRIDE, TORCH_ALLOW_TF32_CUBLAS_OVERRIDE).
   - F, the readout batches and their xsep are drawn with TF32 off, as bestgain_grid.py L179–L180 (TF32Off). Readouts score F at bestgain_grid.py's TF32 setting.
   - Pool check: if TF32POOL's `bso.make_pool_at` is installed when this code round starts, the runner calls it with tf32 on and the logged pool md5. Otherwise it compares the run's own POOLS hashlist with the one logged in mse_s5_a{1,2}.json / ce_s5_a{1,2}.json.
   - Replay: bitwise on the float32 json values (relative ≤ 1e-9; the maximum relative difference is printed) at t = 10, …, 100, plus the logged diag rows (cause 1).
   - A replay failure prints `INVESTIGATE: REPLAY MISMATCH`; a pool failure prints `INVESTIGATE: POOL MD5 MISMATCH`. Either exits non-zero.

## Self-dependent estimates (CHARTER L435: flagged, then judged)
- A3's g†_t is selected on the step's xsep, and the scale numerator reads the same xsep, so the xsep loss change at g†_t is optimistic. This is by design: the design's own scale reads xsep, and F never selects. The bias is printed as the selection-to-F gap (cause 4b), a readout: it has positive expectation by design and decides nothing. Its consequence is read on F, by condition (iii) and outcome row 4.
- Readout g†_t is selected on each readout batch's xsep and scored on F, which is hash-disjoint. The same-sign, family and free-sign fits use xsep only. No reading is selected and scored on the same set (BGPRIOR M1, M4).

## Readings and predictions
- **Sign convention, as the request.** Cross-arm differences are arm − A1, held-out ÷ floor (F1c's 512-sequence held-out, as the logged runs); positive means A1 (g = 0.1) is lower. Within-state contrasts are on F; negative means the named rule lowers the loss more than 0.1.
- **Keys.** BGKSTEP_theory.md L71 defines the key conventions (d_*, d01_05, d01_10, selgap, dth_rel, dm_rel). Every key named in that note's PREDICT lines is printed exactly as `<key> = <value>`, including the `_t3` variants on MSE. `selgap` is the gap of cause 4(b) (the note's rev 2 audit at md5 625a40c1 supersedes its first definition; the n_selgap_pos ranges are unchanged). The readings of this contract also print n_ghat_pos_A2, n_gdag_pos_A3, dd_A2_A1_t50_t100, dd_A3_A1_t50_t100, se_d_<arm>_A1_t100 and se_dd_<arm>_A1_t50_t100 for A2 and A3, and n_selgap_pos_A2 (a readout) and n_alpha_neg_A3 (read by condition (iv) and the carried-prior row).
- **Predictions.** They are the theory admin's, written before the run in `active/gates/notes/BGKSTEP_theory.md` (PREDICT lines L74–L127 at 605fe11; `node/predict_score.py` reads only that file). This contract keeps no copy. Marks: a line is held if the printed value lies in its range; a label is held only if every PREDICT line of it holds.
- **Pattern tables** (theory: BGKSTEP_theory.md owed item (1), mark rule):
  - Each pattern table is scored as one prediction per loss: the modal row. It is held only if the outcome row recorded for that loss under this contract's rules is that row; an indeterminate outcome is a miss.
  - Modal rows: MSE path (45%); CE per-step (50%). "Per-step" is rows 2–5 of the outcome table (row 1 is a replay or check failure).
  - **The CE modal row is known before the run (DF82; §"Decision"):** it is recorded as known and is not scored as a prediction, whatever CE's labels print. The theory admin marks it so in `BGKSTEP_theory.md`. The MSE modal row is scored.
  - The theory admin scores them by hand, quoting each condition (i)–(v).
- **Readouts with no prediction** are printed with their keys and reported; none decides an outcome row on its own. They are:
  - the prespecified contrasts where the note has no line;
  - the per-step logs;
  - the point α counts and α_t;
  - the `_t3` counts on MSE wherever they are not the deciding count.

## Outcome table, read per loss
A CE outcome says nothing about MSE, and vice versa. Each loss gets its own row and its own routing of the WHY-OPENs it answers: MSE → oh1v4mse_*, bestgain_grid_mse; CE → bestgain_grid_ce, ohce_*. Exactly one row is recorded per loss: the rows are read in the order below, and the first one that holds is the loss's row (replay or check failure, sign, gain range, gain target or estimator, carried prior, path, indeterminate).
1. **A replay or check failure (cause 1):** a code fault; it is named and fixed before any other row is read.
2. **Per-step, sign handling:**
   - J̄(free) − J̄(same-sign) resolved < 0 at ≥ 5 of 10 readouts at A2's or A3's states;
   - and A4 ≤ A1 at K, with A2 > A1 at K (replay; same memory as A4) and A3 > A1.
   - Then: BGPRIOR's (b) over steps; the next item is the free-sign step or the prior's form (D6, D4); one-step targets stay valid.
3. **Per-step, gain range (g > 1, outside the design family):**
   - J̄(same-sign) − J̄(family) resolved < 0 at ≥ 5 of 10 at those states, and the sign contrast not.
   - Then: the next item named is the gain range, not the free-sign step; one-step targets stay valid.
4. **Per-step, gain target or estimator at the design's own scale and cap:**
   - the arm's own rule against 0.1 resolved > 0 at ≥ 4 of 10 readouts of A2 (J̄(ĝ_t) − J̄(0.1), key n_ghat_pos_A2) or of A3 (J̄(g†_t) − J̄(0.1), key n_gdag_pos_A3), counted at 2 SE on both losses. 4 is the complement of (iii)'s 7 of 10, so (iii) cannot then hold.
   - Then: the next item is the gain (BGPRIOR's (a)); one-step targets stay valid.
5. **Per-step, carried prior:**
   - α on F resolved < 0 (cause 4(c)) at more than 1 window readout at A2's or A3's states, and rows 2–4 do not hold.
   - Then: the next item is the prior's form (D6, D4); one-step targets stay valid.
6. **Path effect** (conditions (i)–(v) for that loss): to the owner with the decomposition, and to theory as new mathematics.
7. **Indeterminate** (no row above holds): seed 6, on that loss only.
- **CE:** rows 6 and 7 are excluded by DF82 (§"Decision"): condition (iv) fails at A2's states. Row 5 is the known fallback when rows 2–4 do not hold.
- **MSE:** the same rows, read at MSE's states. With A4's MSE trajectory conditional, the MSE sign row reads the within-state sign contrast at A2's or A3's states (A1's is a readout), plus A4 against A1 at K when bgkstep_mse_a4 ran.

## Seeds: what one seed supports
Seed 5 only (as in the request), preliminary.
- **It supports:**
  - the replay (exact or not);
  - the sign of an MSE cross-arm difference in the 50–100 window, where the two logged seeds give +23 / +44 against an early band of ±4;
  - within-state counts at the arm's own states (their SEs are batch and sequence SEs at a fixed state).
- **It does not support:**
  - a CE cross-arm size, or a CE sign near 0 (A2 − A1 at k=100 is +0.018 / +0.052 / +0.036 over seeds 5–7, a seed spread as large as the predicted A4 and A3 effects);
  - anything used to close or adopt (CHARTER §3 seeds).
- **Second-seed trigger** (seed 6, on the loss concerned only):
  - an indeterminate outcome for that loss (request L163; it cannot occur on CE, DF82);
  - or a CE cross-arm sign at K that the outcome table uses and whose per-sequence 2-SE interval includes 0, or whose size is below 0.034 (the seed-5-to-6 spread of A2 − A1 at k=100, request L38);
  - or before any claim that closes or adopts something.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - THEORY.md Theorem 4.10(2) [exact for Φ₁, order 1] gives the reachable set of the one-scale family, and that the free-sign set contains every single-sign step at a state.
  - Lemma 4.1(2) and Theorem 4.6 give a predictable gain's per-step excess.
  - Nothing in BEST_STEP or theory/ covers more than one step (§8 L191).
  - So the within-state readings are computations of one-step quantities at measured states, and the cross-arm trajectory differences are measurements of what the theory does not decide.
- **R-H0b, knowledge: PARTLY_MEASURED.** Already measured, cited and not re-measured as new (all 1 seed, preliminary; "A1" and "A2" are this contract's arms, which are OH1 v4's arm 2 and arm 1):
  - the logged trajectories of OH1 v4 (MSE seeds 5, 6; CE seeds 5–7; knowledge DF35, DF39, DF42);
  - A1's and A2's MSE trajectories to step 100, replayed by this contract's own bgkstep_mse_a12 (DF88);
  - the shared-state one-step grids of BESTGAIN rev 1.5, at A2's states on the contract's F (31021) and batch seeds: CE k = 60, 100 on the 8 batches 41000–41007 (DF1: J̄(0.1), J̄(ĝ), J̄(1.0), J̄(ĝ) − J̄(0.1) with SE); MSE k = 100 on 8 batches that include this contract's 41000–41003 (DF2, the same quantities). States and grids: `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a1/state_k{60,100}.pt`, `states_mse/state_k100.pt`, `grid_ce/`, `grid_mse/`;
  - the gain grid at A1's CE states k = 60, 100, same batches and F (DF79);
  - α on F, the free-sign, same-sign and family fits and g = 0.1, 0.5, 1.0 with their contrasts, by `signfit.py`, on 8 batches and the same F: CE at A2's and A1's states k = 60, 100 (DF82); MSE at A2's state k = 100 (DF97);
  - saved states: CE, both arms, k = 59, 60, 99, 100 (DF105); MSE, A1's state at k = 100 (DF108; its grid and alignment have not run);
  - msegap_B's own-memory one-step readings (DF24: fixed better at k=60 and 100 by −1.06 and −1.80; ppool better at k=300 and 500);
  - MSEgap arm A (`gain=sched` replaying arm 1's per-tensor gain values: end ÷ floor 11.6658 against arm 1's 11.3533; DF26). The end gap is carried by the gain values, not by ppool's adaptivity; 1 seed.

  **Known readouts among this contract's** (not predictions; the labels print them again so that all 10 readouts of a count come from one code path):
  - CE, A2, t = 60, 100: α on F resolved < 0 at both (DF82); J̄(free) − J̄(same-sign) resolved < 0 at neither (0; +0.000350, SE 0.000318); J̄(same-sign) − J̄(family) resolved < 0 at t = 100 only (−0.00108538, SE 0.000252); J̄(ĝ) − J̄(0.1) resolved < 0 at both (DF1); J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) resolved > 0 at both (DF82).
  - CE, A1, t = 60, 100: α on F +0.121933 (SE 0.0279) and −0.133575 (SE 0.0253) (DF82); no condition reads α at A1's states.
  - MSE, A2, t = 100 (DF97, 8 batches): α on F = 51.325 (SE 1.53), downhill; the free, same-sign and family fits are one direction. The contract's MSE readouts use 4 of those batches, so their contrasts need not equal DF97's or DF2's; α has no batch part.
  - The readout check (§"Sets and stops") stays on DF1 and DF2 through the grid jsons. DF82's and DF97's values are not added to it (no code or stop rule changes); the result note prints them beside the labels' values.

  Not measured anywhere (searched knowledge/INDEX.md, facts/ and ASSETS.md, RUNS.md, active/inbox observations, `held/`, `$SCRATCH/hn_logs/bso_BESTGAIN`, `bso_MSEgap_B`, and R14_R16_PLAN's data search):
  - any trajectory under a greedy or free-sign gain rule;
  - any readout at A3's states;
  - A1's and A2's readouts at the other cadence steps (CE t = 10…50 and 70…90; MSE t = 10…90, and A1 at t = 100), beyond msegap_B's k = 60, 100 (1 batch, 1024 pool).

  The replay of A1/A2 re-runs logged steps on purpose: it is the code check (label: a check, not a new measurement).
- **R-H0c, closed: NOT_DONE_BEFORE.** OH1-r3 (pi1) and the OH1 v4 arms are different rules, and so are the per-step pooled-gain trajectories on CE (OH1 v4 arm 3, DF42; OH1-r3 arm 9, DF46: neither selects g on xsep). Nothing in closed/ or on hold takes several steps under a greedy or free-sign gain. OH5 (on hold; its revive question is why the derived gain beats fixed 0.1 in one step and loses over the arms' runs) is half answered by this task and is not settled here. Section 5 of tm5's owner answer was a plan that never ran, and it is replaced (request L188–L195).
- **So the task is:** computations of one-step quantities at the states four rules reach, plus a fact-based measurement of the trajectories (end and window losses are fact-based, BEST_STEP §8 L191), each read per loss.

## Knowledge requests answered (R-S2)
- **R14 (`2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md`): answered IN PART.** This task covers its uncovered part, the several-step chain:
  - items 2, 3, 5 and 6 in full;
  - item 1, with θ_0 as the shared start instead of a saved mid-run state. The MSE gap forms at steps 50–80, and only θ_0 is shared by both own trajectories (request L28–L30, L65–L66);
  - item 4 in part: MSE up to k = 100, not past it, so msegap_B's sign turn between k = 100 and 300 is not covered; CE to k = 100, as asked.

  R14's per-state part is BGPRIOR's.
- **R15, R16, R17:** not answered here. They are answered of record in `2026-12-01_1340_active-admin-am4_followup-answers.md` (INDEX row; R16's triggers also in closed/TRIGGERS_2026-12-01.md §4). This task's outputs are checked against R16 trigger (c).

## Lookups
- **Theory relied on:**
  - THEORY.md Theorem 4.10(2) (order 1, exact for Φ₁), Lemma 4.1(2), Theorem 4.6;
  - Theorem 6.1's classification (left R or unclassified), §8(a)4, (b), (e);
  - DESIGN O4 (scale), M3 (Kalman update);
  - BEST_STEP §8 L191, §1 L21–L23;
  - THEORY.md §8(d) (no nat floor on contrasts).

  New mathematics: none.
- **Facts used:** DF35, DF39, DF42, DF46 (OH1 trajectories; preliminary); DF88 (bgkstep_mse_a12); DF1, DF2 (BESTGAIN grids; preliminary); DF79, DF82, DF97 (BGPRIOR readouts at shared states; preliminary); DF105, DF108 (saved states); DF24 (msegap_B, 1 batch); DF26 (MSEgap arm A, 1 seed).
- **Assets reused:** the BESTGAIN states CE arm 1 k = 60, 100 and MSE arm 1 k = 100, and `grid_ce/`, `grid_mse/` (readout check). **Products made:** the states at t = 10…100 and the readout tables of §"RUN PLAN".
- **Tried before:** BESTGAIN rev 1.5 (one step, shared prior); BGPRIOR (one step, saved states, in round); MSEgap A/B; tm5's owner answer section 5 (a plan, replaced). What is different: several steps from θ_0 under four rules, with readouts at the rules' own states.
- **Movement history:** new item (STATUS entry BGKSTEP). Stuck loop: no; rev 2 answers a first-round block with new content.
- **Rulings obeyed:**
  - cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R" (BEST_STEP L9, L19; E10 item 5);
  - no Gaussian: moments and contrasts only (L23);
  - no per-mode weights: one scalar g per step, or two coefficients per step;
  - end losses are fact-based (§8 L191);
  - no forecast of the loss from initialization or early training: the trajectories are read, never extrapolated;
  - no ranking of published optimizers: none is run.

## Sets and stops
- **Sets.**
  - The training stream, the xsep per batch and the pools are those of the logged runs (checked by the pool check and the replay).
  - F = 2048 sequences, seed 31021. Readout batches 41000–41007 (MSE 41000–41003), with their xsep. F1c's 512-sequence held-out is used for the cross-arm reading and the replay only.
  - Every set is hash-checked disjoint from the others (bestgain_grid.py L193–L203's check, reused). A shared hash prints `INVESTIGATE: OVERLAP` and stops.
- **Readout check (DF1, DF2; in bgkstep_ce_read and bgkstep_mse_read_a2; not in smokes).** At A2's states CE t = 60, 100 and MSE t = 100:
  - θ_t and m⁻ equal those of the saved BESTGAIN state (read by md5);
  - per batch (CE 41000–41007; MSE 41000–41003), η̂* and ρ̂₃₂ at g = 0.1, ĝ and 1.0 equal `grid_k<t>.json` `i.info[g].es` and `.r32` to ≤ 1e-6 relative;
  - CE only (same batches): J̄(0.1), J̄(ĝ), J̄(1.0) equal DF1's (the json's `i.info[g].J`) to ≤ 1e-5 nat (THEORY.md §8(d), the carry between code paths). MSE batch means do not coincide (4 of 8), and per-batch J was not saved.
  - The differences are printed. A failure prints `INVESTIGATE: READOUT MISMATCH` and stops.
- **Stop markers:**
  - `INVESTIGATE: REPLAY MISMATCH`, `INVESTIGATE: POOL MD5 MISMATCH`, `INVESTIGATE: OVERLAP`, `INVESTIGATE: READOUT MISMATCH`;
  - `INVESTIGATE` on any non-finite value, a U-check or SCALE CHECK failure, or η̂* NaN. Inside the estimate a non-finite value is a code fault; a step that may have left R is labelled "left R or unclassified" (E10 item 5);
  - a refusal.

  wrap_common's exit 6 (GPU busy) is a retry, not a result.
- **Pass markers.** Each label prints `BGKSTEP OK (<label>)` last, after `REPLAY OK` (A1, A2), `KSTEP OK <arm>` per trajectory arm (both A3 labels print `KSTEP OK A3`; a3b also prints `REPLAY OK (A3)`), and `READOUT OK <arm>` per read arm. The conditional label prints `BGKSTEP SKIPPED (bgkstep_mse_a4): …` and exits 0 when its condition is not met.
- **A3 in two labels (MSE only; CE's A3 stays inside bgkstep_ce_run2).**
  - bgkstep_mse_a3a runs A3 for steps 1–50 with the selection, saves its states at t = 10…50, its per-step rows and the g† of every step.
  - bgkstep_mse_a3b starts again from θ_0, replays steps 1–50 with the g† values a3a recorded (no grid; one design cell per step, for the SCALE CHECK), and checks its t = 50 state (θ and m⁻) against a3a's to relative ≤ 1e-9, the replay tolerance of cause 1, printing the maximum relative difference. A failure prints `INVESTIGATE: REPLAY MISMATCH` and stops. It then selects for steps 51–100 and saves the states at t = 60…100.
  - bgkstep_mse_a3b prints every A3 trajectory key over the whole run: the cross-arm keys, dth_rel and dm_rel, and censor_top_A3 / censor_bot_A3 over the selected steps 2–100 (steps 2–50 from a3a's recorded g†).
  - PREDICT lines of `BGKSTEP_theory.md` that name the label bgkstep_mse_a3 are scored on bgkstep_mse_a3b; the theory admin renames the label there (ranges unchanged) and commits it before a3b starts.
- **Smokes.** They run on login CPU, before any GPU label, and are scored and given RUNS rows.
  - They are one run, bgkstep_smoke2 (§"RUN PLAN"). Each of the nine GPU labels runs with YSMOKE=1: 3 steps (a3a: steps 1–2; a3b: replay of steps 1–2, state check at t = 2, step 3), 1 readout at t = 2, F cut to 256, 2 batches.
  - Each smoke prints every key above and the per-cell wall time.
  - The RUN NOTE recomputes the cost table from the smoke's per-cell times. Any label projected above 55 min is split before the node request.

## Cost (series_flops convention; walls from the logs on login01, the swarm's last GPU node; arithmetic checked by theory, BGKSTEP_theory.md L47)
Measured rates:
- MSE 5.1 s/step (bestgain_replay_mse, 300 steps in 25.4 min on login01, node/done.txt; OH1 v4 MSE on a compute node: 3.33 s/step);
- CE 1.4 s/step (bestgain_replay_ce, 400 steps in 9.4 min);
- grid cell (one g × one batch: scale, cap with ρ̂₃₂, F score): MSE 3.7 s (grid_mse 1291 s / 352 cells), CE 0.5 s (grid_ce, 360 cells in 3.6 min).
- A selection cell (scale + cap + xsep loss, no F score) is taken as 0.4 of a grid cell [assumption, ±50%; the smoke measures it].

Labels in RUN PLAN order (MSE answered earliest; theory's order, BGKSTEP_theory.md L49–L57):

| # | label | content | wall (min) | cumulative | GPU memory |
|---|---|---|---|---|---|
| 1 | bgkstep_mse_a12 | A1, A2, 100 steps, replay, states saved; one design cell per step per arm | 32 | 32 | ≤ 6 GB |
| 2 | bgkstep_ce_run2 | A1–A4, 100 steps each, replay A1/A2, states saved at t = 10…100 | 25 | 57 | ≤ 4 GB |
| 3 | bgkstep_mse_read_a2 | 10 readouts × 4 batches × (6 + 3.6 + 1 ĝ) cells × 3.7 s | 27 | 84 | ≤ 6 GB |
| 4 | bgkstep_mse_read_a1 | 10 readouts × 4 batches × (6 + 3.6) cells × 3.7 s | 25 | 109 | ≤ 6 GB |
| 5 | bgkstep_mse_a3a | A3 greedy, steps 1–50 with selection (9 cells per step), states at t = 10…50 | 35 | 144 | ≤ 6 GB |
| 6 | bgkstep_mse_a3b | replay of steps 1–50 at a3a's recorded g† (no grid), t = 50 state check, selection for steps 51–100, states at t = 60…100 | 40 | 184 | ≤ 6 GB |
| 7 | bgkstep_mse_read_a3 | as read_a1 | 25 | 209 | ≤ 6 GB |
| 8 | bgkstep_ce_read | 3 arms × 10 readouts × 8 batches × (6–7 scored + 9 × 0.4 selection cells) | 20 | 229 | ≤ 4 GB |
| 9 | bgkstep_mse_a4 (conditional, §Choices 2; theory puts the condition at 20%) | A4 free-sign: 5.1 s + ≈ 1 cell per step | 15 | 244 | ≤ 6 GB |

**Total: 229 min ≈ 3.8 h unconditional; 244 min ≈ 4.1 h if bgkstep_mse_a4 runs; expected ≈ 232 min** (±40%).
- **Measured:** bgkstep_mse_a12 ran in 38 min (2278 s; 10.8 and 11.8 s/step) against 32 stated.
- **Basis of the changed rows** (rev 6): the rev 5 figures for labels 1, 2 and A3 (17, 13 and 31 min) left out the design cell the hooks add at every step of every arm, and A3's nine per step. The code review's estimates from earlier GPU logs, with no new timing, are ≈ 29 min (a12), ≈ 19–21 min (ce_run) and ≈ 64 min (A3 in one label). The minutes above are set from those estimates; the smoke and each label's printed wall time replace them.
- **Owner's yes:** the yes given for BGKSTEP (prompt 93) covered ≈ 2.9 h. This revision asks 229 min (244 with mse_a4), which is above it. No GPU label of this revision starts before the owner confirms the new total.
- **Flops:** not estimated here. The code round computes them from the code with oh1.series_flops and prints them per label; the wall figures above come from logged runs and do not depend on them.
- **GPU memory:** bounds from BESTGAIN's runs (`node/bestgain_*.log` peak lines), to be printed by the smoke.
- **Class:** each label is within the login-GPU class (≤ 1 h, CHARTER L415). The total needs the owner's yes, asked by the lean coordinator with this table.
- **Node:** the swarm's one GPU node, never login05, on a GPU free enough that the run is not slowed (CHARTER L432 as changed at def7b26).
- **Shared GPU.** The labels are GPU-bound. On a GPU shared with another job at half throughput each label roughly doubles: bgkstep_mse_a3b ≈ 80 min, which is above the 55-min split line, and the total ≈ 7.6 h (≈ 8.1 h with mse_a4). So the active administrator checks nvidia-smi before each label, states in the RUN NOTICE why the GPU will not slow the run, and waits rather than launch on a busy GPU.

## RUN PLAN (the exact commands; the code round implements this interface)
Every command runs in `bs_optimizer/bench/` through `node/swarm/run_task.py` (lane lock, check_repro, `GATE`), not through runq.sh, so run_bgk.sh makes no runq-owner check. The first argument of run_bgk.sh is the run label; the second is the output root. Each label writes `<root>/<label>/` (new or empty) and reads earlier labels' outputs under the same root by md5.

| # | label | command | minutes | mem_mib | where | lane |
|---|---|---|---|---|---|---|
| 0 | bgkstep_smoke2 | `YDEV=cpu CUDA_VISIBLE_DEVICES= YSMOKE=1 ./run_bgk.sh bgkstep_smoke2 $SCRATCH/hn_logs/bso_BGKSTEP_smoke` | 30 | 0 | cpu | 0 |
| 1 | bgkstep_mse_a12 | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP` | 32 | 6144 | gpu | 0 |
| 2 | bgkstep_ce_run2 | `YDEV=cuda YLOSS=ce YSEED=5 ./run_bgk.sh bgkstep_ce_run2 $SCRATCH/hn_logs/bso_BGKSTEP` | 25 | 4096 | gpu | 0 |
| 3 | bgkstep_mse_read_a2 | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_read_a2 $SCRATCH/hn_logs/bso_BGKSTEP` | 27 | 6144 | gpu | 0 |
| 4 | bgkstep_mse_read_a1 | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_read_a1 $SCRATCH/hn_logs/bso_BGKSTEP` | 25 | 6144 | gpu | 0 |
| 5 | bgkstep_mse_a3a | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_a3a $SCRATCH/hn_logs/bso_BGKSTEP` | 35 | 6144 | gpu | 0 |
| 6 | bgkstep_mse_a3b | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_a3b $SCRATCH/hn_logs/bso_BGKSTEP` | 40 | 6144 | gpu | 0 |
| 7 | bgkstep_mse_read_a3 | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_read_a3 $SCRATCH/hn_logs/bso_BGKSTEP` | 25 | 6144 | gpu | 0 |
| 8 | bgkstep_ce_read | `YDEV=cuda YLOSS=ce YSEED=5 ./run_bgk.sh bgkstep_ce_read $SCRATCH/hn_logs/bso_BGKSTEP` | 20 | 4096 | gpu | 0 |
| 9 | bgkstep_mse_a4 | `YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh bgkstep_mse_a4 $SCRATCH/hn_logs/bso_BGKSTEP` | 15 | 6144 | gpu | 0 |

- **bgkstep_smoke2** runs the nine labels below in this order with `YSMOKE=1` (§"Sets and stops", Smokes), each into its own folder under the smoke root; the mse_a4 step runs in the smoke whatever its condition. It prints `BGKSTEP OK (bgkstep_smoke2)` last. Its 30 minutes are stated; the first smoke took about 18 minutes (`node/bgkstep_smoke.log`).
- **Order:** MSE first, so the loss that carries the owner's question is answered earliest. The MSE replay comes first (code check); the CE replay second (it exercises the A3/A4 hooks cheaply); then the MSE readouts at A2's and A1's states; then A3 (in two labels) and its readouts; then the CE readouts; and the conditional MSE A4 last.
- **Dependencies:** each label needs every earlier label of the plan to have exited 0 with its pass marker. A readout label also needs its arm's trajectory label, and reads that label's saved states by md5. bgkstep_mse_a3b reads bgkstep_mse_a3a's g† values and t = 50 state by md5; bgkstep_mse_read_a3 reads both A3 labels' states by md5 (t = 10…50 from a3a, t = 60…100 from a3b). bgkstep_mse_a4 also reads the three MSE readout outputs for its condition.
- bgkstep_mse_a12 (done) > bgkstep_smoke2 > bgkstep_ce_run2 > bgkstep_mse_read_a2 > bgkstep_mse_read_a1 > bgkstep_mse_a3a > bgkstep_mse_a3b > bgkstep_mse_read_a3 > bgkstep_ce_read > bgkstep_mse_a4

## New code (code auditor's review; nothing is installed before its CODE PASS; oh1.py, bestgain_grid.py, bestgain_save.py and bso.py unchanged)
- **`bench/bgk_run.py` (new): the trajectory runner.**
  - Read-only hooks around oh1.OH1.direction / update_preconditioner (bestgain_save.py's pattern), and oh1.run_oh1 with the logged ARM lines and kstop=100.
  - A3's per-step selection and A4's free-sign step, as hooks.
  - State saves at t = 10…100: θ, m⁻, SOAP basis, λ̂, the ppool window, the ĝ vector.
  - Replay and pool checks; per-step logs, including J̄_F(g†_t) − J̄_F(0.1) for A3.
  - Per-sequence held-out losses at t = 10…100 for every arm, saved for condition (v) (bgkstep_mse_a3b reads A1's from bgkstep_mse_a12's output by md5), with the dd and se_d keys.
- **`bench/bgk_read.py` (new): readouts at saved states.**
  - Imports bestgain_grid.py's design()/design_cap()/scoring and the E12 (b) SE functions read-only.
  - Same-sign, family and free-sign fits come from the shared fit module.
  - It does not call `measerr.resolve` or `d4_onestep.e12_resolve` on contrasts: "resolved" is |mean| ≥ 2 SE (or 3.18 SE for `_t3`) with the E12 (b) crossed SE, and no floor.
- **Shared fit module.** The free/same-sign/family order-1 fit is the one BGPRIOR's bgprior_align.py needs (BGPRIOR M1–M3). Whichever code round comes first writes it as `bench/signfit.py`, and the other imports it (one review for both).
- **`bench/run_bgk.sh` (new):** sources wrap_common.sh (7cf5f346); refusals come before any write; CONMD5 pins this contract; takes `<label> <output root>` as in §"RUN PLAN" (including bgkstep_ce_run2, which bgkstep_ce_read reads, and the two A3 labels: a3b resumes by replay from a3a's md5-pinned output, not from a saved optimizer state), runs under run_task.py (no wc_check_runq), and accepts YSMOKE=1 only for bgkstep_smoke2; it holds the code rule for bgkstep_mse_a4's condition (§Choices 2).
- **Code-audit items (R-H1, R-H1b; theory's trace items (a)–(e), BGKSTEP_theory.md L44, carried):**
  - (a) A1 and A2 are the logged runs: the held-out at t = 10…100 is bitwise equal, and every logged diag row (η, χ, R, capped at k = 10…100) matches.
  - (b) The pool hashlist equals the logged POOLS md5s.
  - (c) A3's taken step = design_cap(u(g†_t)), with g† selected on xsep only.
  - (d) A4's 2×2 fit uses Ĝ by JVP on the same xsep as the numerator; the cap is applied to the combined direction; cond > 1e8 falls back, and the fallback is counted.
  - (e) Every key in BGKSTEP_theory.md's PREDICT lines is printed exactly as `<key> = <value>`.
  - (f) No `resolve` / `e12_resolve` call on any contrast.
  - (g) The sets are disjoint, and the stop markers reach the gate (gate v6 stop words).
  - (h) The mse_a4 condition reads the three md5-pinned readout outputs, skips with exit 0 and prints the SKIPPED line.
  - (i) The readout check of §"Sets and stops" runs against the md5-pinned BESTGAIN states and grid jsons.
  - (j) selgap = F loss change minus xsep loss change; SE_seq of (v) is the paired per-sequence SE.

## CHANGES (rev 8; against rev 7, md5 ff025e24)
1. **R-H0b and Lookups:** DF79, DF82, DF97, DF105, DF108 and DF88 cited; their readouts marked known; "none is measured yet" removed.
2. **CE outcome:** DF82 excludes CE's path and indeterminate rows; the CE labels decide only among rows 2–5 and are kept; the CE modal row is known and not scored; "per-step" is rows 2–5.
3. Arms, sets, readings, conditions, outcome rows, stops, PREDICT ranges, commands, minutes and memory are unchanged. Code: none beyond rev 7's `bench/run_bgk.sh` edit (item 1 of the list below), which is still owed and pins this revision's md5.

## CHANGES (rev 7; against rev 6, md5 39000479; earlier lists are in git at those versions)
1. **STRUCTURAL (stopped plan):** bgkstep_ce_run → bgkstep_ce_run2 and bgkstep_smoke → bgkstep_smoke2 (§"The stop at bgkstep_ce_run"). Code: `bench/run_bgk.sh` only (the two labels in its spec, order, smoke branch, smoke path and bgkstep_ce_read's sources; the pinned contract md5). bgk_run.py, bgk_read.py and signfit.py are unchanged.
2. Arms, sets, readings, conditions, outcome table, PREDICT ranges, minutes and memory are unchanged. The measured walls of bgkstep_mse_a12 and the first smoke are recorded.

Areas touched: code (1: run_bgk.sh), active (1: labels), theory (1: the PREDICT label of the rerun).
