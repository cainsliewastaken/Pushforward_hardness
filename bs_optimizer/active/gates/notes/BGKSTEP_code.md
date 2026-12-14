# BGKSTEP — code role note

## Review of held/BGKSTEP/code_r01/ (MD5SUMS 348d0d1f11d3a1774cc6db4a10b436a7; code expert dispatcher fork, job 20261214-024029_BGKSTEP_code_review_7c3e, HEAD 8d3b3c3)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff (the file holds rev 5). Files: bgk_run.py ddb3dd58, bgk_read.py 6f4b9d64, signfit.py d56f681f, run_bgk.sh 35bdfbb3. Pins on disk match: oh1.py, bestgain_grid.py, bso.py, yardstick_seq.py, series.py, rootR.py, and the six BESTGAIN state and grid files of the readout check.

### R-H1 (objects and arithmetic): no defect found
- Arms: A1/A2 take the logged ARM dicts (md5-pinned); A3 forces the gain through ppool_gain (bgk_run.py L282-L287), g = 1 at the first Kalman step, g† chosen on xsep only (L355-L363) at the design's scale and two-sided cap; A4 fits on the step's xsep, caps the combined direction and replaces the applied step before apply (L393-L421), so the transport follows it; cond > 1e8 falls back and is counted.
- The hooks' copies of m-, nu, lambda^ follow oh1.py direction() (L313-L339); SCALE CHECK compares u, lambda^, eta*, rho^_32 and eta with oh1's at every step of every arm.
- signfit.py: r and H are the order-1 model of the loss for MSE and CE; the free, same-sign and family fits are the minima on their sets when cond(H) <= 1e8.
- bgk_read.py: U CHECK; fits and g† on xsep only; scoring on F; alpha = g_F.G~+m- with its per-sequence SE; e12_crossed with no floor; 2 SE and, on MSE, 3.18 SE counts; selgap = F change minus xsep change. The readout check's json keys ("i"/"info"/"0.100000", "ghat", "1.000000"; es, r32, J as a loss change) and state keys exist in the pinned files. The check itself has not run (GPU only).
- Code items (a)-(j): present. Every PREDICT key of BGKSTEP_theory.md is printed in the form "<key> = <value>".
- Wrapper: refusals precede writes; pass markers, the smoke-md5 check, the manifest chain and the mse_a4 condition match the contract. The interface matches the task record's run specs.

### Must: the MSE trajectory labels cannot finish inside their limits (R-H10)
- bgk_run.py L383 adds one design cell (a second kR = 32 series on pool + xsep) at every step of every arm; L357-L361 adds nine more per step in A3. The contract's cost row counts no SCALE CHECK cell and takes a selection cell as 0.4 of a grid cell [its own assumption]. On flops a selection cell is a whole grid cell: the series is 99% of it (held/BGKSTEP/check_r02/mse_a4.log and check_r01/mse_read.log), and one hook cell costs as much as oh1's whole step (check_r01/mse_a12.log: A1 hooks 2.908e11 for 2 cells, oh1's run 2.935e11 for 2 radius steps).
- Measured: oh1 MSE 5.0 s/step (bestgain_replay_mse.log, 300 steps in 1497 s); a grid cell <= 3.9 s (bestgain_grid_mse, about 330 cells in 1291 s).
- At 3.7 s per cell (estimate from those logs, no new GPU run): mse_a12 = 200 x 8.7 s = 29 min against 17 stated, killed by run_task.py at 25.5 min; mse_a3 = 100 x 42 s = 70 min against 31 stated, above the 46.5-min limit and run_bgk.sh L137's 55 min. At 2.5 s per cell mse_a3 is still 50 min. mse_a12 is the first GPU label, so the plan stops there and leaves a non-empty folder that the wrapper refuses to reuse.
- The other MSE labels fit, by the same estimate: read_a2 about 32 min (limit 40.5), read_a1/a3 about 30 (37.5), mse_a4 about 21 (22.5). CE labels not measured on the GPU.
- Fix (the minutes and the split are contract fields, so the active role revises with the code round): state about 30 min or more for mse_a12; split mse_a3 (70 min is past the contract's 55-min split line), which needs resume support in bgk_run.py, or raise its limit with the owner's yes for a run over 1 h. Dropping the duplicate cell of g† in A3 (cells[gd] is the same cell as L383's) saves about a tenth and does not by itself solve it.

### Non-blocking
1. The CE checks of check_r01 ran an earlier bgk_run.py (a7d72979); the MSE cross-arm path of mse_a3 was not exercised (check_r02/mse_a34 stopped on a check-harness cadence mismatch, KeyError 2, not reachable through run_bgk.sh). The planned bgkstep_smoke runs both with the installed bytes.
2. The smoke prints wall time per arm, not per cell, and no GPU peak memory (contract §Cost); a CPU smoke cannot give the latter.
3. For A4, oh1's own per-step record (eta, cls, pool and late readouts) describes the design step, not the applied free-sign step; bgk_run's step line has the applied eta and its cap flag. Read A4 from the latter.

CODE: FAIL

DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Read for a loss only if all of these hold for that loss

## Review of held/BGKSTEP/code_r02/ (MD5SUMS dfff415401f57aa89131de0fe9451581; code expert dispatcher fork, job 20261214-025803_BGKSTEP_code_review_854d, HEAD 575d481)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff (unchanged since the r01 review). Files: bgk_run.py 77d1516e, bgk_read.py 5bc7f067, signfit.py d56f681f (unchanged), run_bgk.sh 894c29da; md5sum -c OK. bash -n and a Python parse are OK. Pins on disk match: oh1.py, bestgain_grid.py, bso.py, yardstick_seq.py, series.py, rootR.py. I ran no model code; R-H1 rests on the r01 review plus the diff r01 to r02.

### R-H1 on the diff: no defect found
- A3 (bgk_run.py L399-L402): the taken step's es, r32, eta and cap flag are the selection's own cell at g+. The gain used is checked against g+ (L400), u by du_max, and es, rho^_32 and eta against oh1's taken step by scale_check. Item (c) still holds.
- A4 (L403-L404, L478-L494, L662-L665): no extra design cell; es, rho^_32, eta and the cap flag come from oh1's steps_log, which is written before opt.apply (oh1.py L1122-L1197), so they describe the design step, as the printed header says. u and lambda^ are still checked. The contract asks for the recomputed SCALE CHECK at A1 and A2 only (cause 1). fill_design runs before the step print, the state saves and steps_A4.json.
- CELL TIME and GPU PEAK lines (L175-L181; bgk_read.py L209, L269) and the wrapper's grep are logging only. This answers code.3. code.4 is answered by the A4 header line.

### Must: code.1 is still open for two labels, and a third is at risk (R-H10)
Estimates from the earlier GPU logs named in the r01 section; no new GPU measurement. run_task.py L113-L117 kills a run at 1.5 x the stated minutes.
- bgkstep_mse_a12: about 29 min against 17 stated, killed at 25.5 min. It is the first GPU label. The cost is the SCALE CHECK cell of A1 and A2 (bgk_run.py L397-L398), which the contract requires at every step.
- bgkstep_mse_a3: about 64 min against 31 stated; limit 46.5 min, and run_bgk.sh L137 stops python at 55 min. The nine selection cells per step (bgk_run.py L370-L376) are the design's scale and cap at each grid point, as the contract requires. The contract splits a label projected above 55 min.
- bgkstep_ce_run: about 19 to 21 min against 13 stated, limit 19.5 min (the code job's estimate; my own rough count from 1.4 s/step and 0.5 s/cell agrees).
- I see no further change under the signed contract that would bring the first two inside their limits. The fix is a contract revision (minutes; mse_a3 split, or the owner's yes for a run over 1 h) and then code: run_bgk.sh pins the contract md5 (L51), and a split needs resume support in bgk_run.py. The request is filed (job 20261214-025732_BGKSTEP_followup_6ded, running at this review). A further code round before that revision has nothing it can change.

### Non-blocking
1. The code job reports 3-step CPU checks of r02; their logs are not under held/BGKSTEP (check_r01 and check_r02 are of the earlier round's bytes). bgkstep_smoke runs the installed bytes.
2. run_requires states about 2.9 h; with the estimates above the total is near 4 h, so the owner's yes should be asked on the revised figure (in the filed request).

CODE: FAIL

## Review of held/BGKSTEP/code_r04/ (MD5SUMS 1a6e3f435e52d560c8dfeec405eaf909; code expert dispatcher fork, job 20261214-030734_BGKSTEP_code_review_4b6c, HEAD 8524404)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff (unchanged since the r01 and r02 reviews). Files: bgk_run.py 5bb47467, bgk_read.py 559384ac, run_bgk.sh cccc2cd6; md5sum -c OK, bash -n OK. signfit.py is no longer staged: bench/signfit.py 5e16f371 (installed by BGPRIOR, a573bb6) is imported and pinned. All other run_bgk.sh pins match the files on disk.

### Change against r02 (r03 is byte-identical to r02 plus its signfit.py): no defect found
- bgk_run.py L449-L475: order1() is moved here from the r02 signfit.py; fits() wraps the installed fit_span(), and above cond 1e8 returns free=None with same and family on the boundary lines, so A4 still takes the design step and counts it. This is the contract's shared fit module (§New code: the later code round imports the installed one).
- CPU check on the login node (mine, not the code job's): 6000 random 2x2 cases including rank-one and near-singular ones, the new fits() against the r02 fits(): free is None in the same cases, q at free, same and family agrees to 2.3e-10 relative (cond <= 1e8); order1() identical for MSE and CE. Model code was not run.
- bgk_read.py L109-L116 and run_bgk.sh L71: the two calls and the pin. No other line of the three scripts changed. R-H1 on the trajectory and readout code rests on the r01 review and the r02 review of its diff.

### Must: the run cost found in r01 and r02 is unchanged (R-H10)
- Contract, run specs and the costly cells (bgk_run.py L376 nine selection cells per step in A3; L398 the SCALE CHECK cell in A1 and A2) are as at the r02 review. swarm_run.py L140 limits a run to 1.5 x the stated minutes.
- Estimates from the earlier GPU logs named in the r01 section, no new timing: mse_a12 about 29 min against 17 stated (limit 25.5); mse_a3 about 64 min against 31 (limit 46.5; run_bgk.sh L138 stops it at 55); ce_run about 19 to 21 min against 13 (limit 19.5).
- mse_a12 is the first GPU label: installed as it is, the plan would stop there with a non-empty folder.
- No code change under this contract removes it. The fix is the contract revision (minutes; mse_a3 split in two labels; owner's yes on the new total), then code (new contract md5 pin; resume support). Both are already requested: coordinator follow-ups 20261214-030052_BGKSTEP_followup_4de8 (revise) and 20261214-030337_BGKSTEP_followup_7b54 (hold further code rounds until it lands).

CODE: FAIL

## Review of held/BGKSTEP/code_r11/ (MD5SUMS f074c6dd83a044c485bd8fb6d1a63644; code expert dispatcher fork, job 20261214-034913_BGKSTEP_code_review_7432, HEAD d77d07f)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 39000479615a09dc4cf25068d97f3655 (rev 6). Files: bgk_run.py 37b50252, bgk_read.py 1b976ce9, run_bgk.sh e7af1bb8. Read end to end (the three files, not only the diff). The code job's CPU checks (held/BGKSTEP/check_r03) ran these bytes.

### What agrees
- Run specs (records/pipeline/BGKSTEP/revise_39000479.json) match run_bgk.sh: ten labels, the two A3 labels, outputs and order. CONMD5 and the pins (oh1, bestgain_grid, bso, yardstick_seq, series, rootR, signfit, soap) match the files on disk.
- A3 split: a3a stops after step 50; a3b replays at a3a's md5-pinned g+, checks theta and m- at t = 50 to 1e-9 before any selected step, saves t = 60..100, and reads A1 and A2 from bgkstep_mse_a12 (theory W17). The reader joins the two sources and refuses a state held by both.
- Every PREDICT key of BGKSTEP_theory.md is printed by the label that names it, including the renamed bgkstep_mse_a3b lines.
- Arms, order-1 fits, design scale and two-sided cap, contrasts, counts at 2 and 3.18 SE, alpha, selgap, the readout check and the mse_a4 condition agree with the contract, apart from the item below.
- Cost: from the earlier GPU logs, every label is inside 1.5 x its stated minutes (no new timing).

### Must: the fixed-gain arm cannot pass its 1e-6 checks on a GPU (R-H1; a check that stops the plan at its first label)
- oh1.py forms A1's u from mh = ea/(1 - b1^t), ea updated in place (L498-L503, L567-L568). bgk_run.py L342-L344, L357 and L404 form it as m- + w nu from separately computed m- and nu. The two memories differ by float32 rounding, 1.18e-7 to 1.63e-7 relative (HOOK CHECK lines of the arm 2 replays).
- Trajectories run with TF32 on (check_repro logs: cuda.matmul.allow_tf32 True, TORCH_ALLOW_TF32_CUBLAS_OVERRIDE 1), so project_back rounds its operands to a 10-bit mantissa and a 1e-7 input difference is not preserved. BGPRIOR rev 5 set its const-arm U CHECK level to 1e-4 for this reason (theory's CPU estimate there 1.3e-5 to 3.5e-5).
- My CPU emulation (operands rounded to 10 bits; the saved A1 state of check_r03/a12, t = 2; memory perturbed by 1.2e-7 and 1.6e-7 relative) gives max |du|/max |u| = 4.3e-5 and 4.6e-5. No GPU reading of this quantity exists. The CPU smoke cannot show it: without TF32 the same check reads 2.87e-7.
- So bgk_run.py L563 (scale_check, A1: u, and then eta* and rho^_32 computed from that u) would stop bgkstep_mse_a12 with "SCALE CHECK failure (A1)" after A1's 100 steps and before A2 runs. bgk_read.py L82-L85 (U CHECK, tol 1e-6) would likewise stop bgkstep_mse_read_a1 and bgkstep_ce_read at A1's states, and bgkstep_ce_run stops at A1 too.
- Fix, code only, contract unchanged: for the const arm, form in the hook also mh in oh1's own order from copies (e = ea.clone(); e.add_(Tr, alpha=1 - b1^(t-1)) if Tr; e.mul_(b1).add_(gp, alpha=1 - b1); mh = e/(1 - b1^t)); use u_of(mh) as the SCALE CHECK's u (L404); save mh in A1's state files and use it in bgk_read.py's U CHECK where present. The readout designs keep m- + g nu. The arm 2 replays' HOOK CHECK found u formed from mh equal to oh1's exactly (max |diff| 0). A2, A3 and A4 use oh1's own order already (prior + g nu) and read 0.

### Non-blocking
1. The owner's yes of prompt 93 covered about 2.9 h; the contract asks 229 min before any GPU label (contract §Cost). Not a code item.
2. bgkstep_mse_read_a2 is about 32 min by the per-cell estimate against 27 stated (limit 40.5); bgkstep_mse_a3b about 41 against 40 (limit 60, wrapper 55).

CODE: FAIL

DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | SCALE CHECK at every step of A1 and A2

## Review of held/BGKSTEP/code_r12/ (MD5SUMS b3f2ce58a4a0c5a72d1cadbbf4867a34; code expert dispatcher fork, job 20261214-040610_BGKSTEP_code_review_4165, HEAD 6bc8291)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 39000479615a09dc4cf25068d97f3655 (unchanged since the r11 review). Files: bgk_run.py d5cd6138, bgk_read.py db176f71, run_bgk.sh e7af1bb8 (byte-identical to r11); md5sum -c OK, bash -n OK, Python parse OK. Pins on disk match: oh1.py, bestgain_grid.py, bso.py, yardstick_seq.py, series.py, rootR.py, signfit.py.

### The r11 must is closed
- bgk_run.py L346-L352: for the const arm the hook forms mh from a clone of exp_avg in oh1.py's own operations and order (oh1.py L498-L505: add T with alpha 1 - b1^(t-1), mul b1, add gp with 1 - b1, divide by 1 - b1^t). exp_avg itself is not touched.
- L413-L414: the SCALE CHECK's u is u_of(mh) for A1, so eta* and rho^_32 of the recomputed cell come from it too; A2, A3, A4 keep m- + g nu. L433: mh is saved in A1's states. bgk_read.py L81-L84: the U CHECK of A1 uses the saved mh.
- CPU check of the code job with TF32 input rounding emulated in SOAP's project and project_back (held/BGKSTEP/check_r04, drv.py): the r11 bytes read u 4.79e-05 and stop with "SCALE CHECK failure (A1)"; the r12 bytes read u, lambda, eta*, rho^_32 and eta all 0 for A1 and A2, and the readouts of A1 and A2 pass (READOUT OK). The r11 failure agrees with the 4.3e-5 to 4.6e-5 of the r11 review. No GPU reading exists.
- Rest of the three scripts: the diff r11 to r12 is these lines only; the r11 review's end-to-end agreement stands. The added work is one clone per tensor per A1 step, so the stated minutes are unaffected.

### Non-blocking
1. For A1 the U CHECK no longer touches the saved m- and nu, and the A1 readouts build their designs from m-. My CPU load of check_r04/code_r12_run/states_A1/state_t3.pt: m- + g nu against mh, max relative difference 1.19e-7, so they agree there. A later round may print that difference in bgk_read.py's U CHECK (memory level, not through project_back).
2. The smoke does not emulate TF32, so it cannot show this class of check failure; on a GPU the first reading is bgkstep_mse_a12's SCALE CHECK A1.
3. The owner's yes of prompt 93 covered about 2.9 h; the contract asks 229 min before any GPU label (r11 item, not a code item).

CODE: PASS

DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | SCALE CHECK at every step of A1 and A2

## Review of held/BGKSTEP/code_r13/ (MD5SUMS 050f0673e4315b7d6ccc2c8094da5070; code expert dispatcher fork, job 20261214-125448_BGKSTEP_code_review_372a, HEAD 645b508c)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 7b4e9b6344804ae17bf3e20849637414 (rev 8). Files: run_bgk.sh 4ab33ed5; bgk_run.py d5cd6138 and bgk_read.py db176f71, byte-identical to r12 and to the installed bench files. md5sum -c OK, bash -n OK. No model code was run.

### What agrees
- The diff against r12 (= installed bench/run_bgk.sh, e7af1bb8) is only the two label renames (spec, ORDER, smoke branch, refusal texts, smoke path, bgkstep_ce_read's three sources, header comments) and CONMD5. This is contract CHANGES rev 7 item 1. The contract diff 39000479 to 7b4e9b63 changes no arm, reading, stop rule, command, minutes or memory, so the r11/r12 end-to-end agreement of the Python files stands.
- Run specs of the task record (bgkstep_smoke2, bgkstep_ce_run2 and the eight other labels of the plan) match the wrapper's labels and the contract's RUN PLAN. No .py or .sh under bench or node still names an old label except the installed run_bgk.sh that this replaces.
- Reuse of bgkstep_mse_a12 (not rerun): its provenance ends "BGKSTEP OK (bgkstep_mse_a12)", its MANIFEST line names $SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/out/manifest.json and the md5 on disk matches (7130188e); it ran the same bgk_run.py, bgk_read.py and signfit.py. Neither Python file checks the contract md5 of a source manifest, and the wrapper asks earlier labels only for their pass marker.
- Smoke chain: GPU labels now need ${ROOT}_smoke/bgkstep_smoke2/provenance.txt with the md5 of the four source files; the old smoke folder is left untouched and the new one does not exist yet. ce_run2's output folder does not exist.
- Plan gate (node/swarm/pipeline.py run_gate): the plan lists a12, smoke2, ce_run2, ...; a12 is exit 0 and FOLLOWED; the stopped bgkstep_ce_run is not in the plan and does not block.
- Pins on disk match: oh1, bestgain_grid, bso, yardstick_seq, series, rootR, signfit, soap.py. Bench installs since a12 add other tasks' files and touch none of these. BGKSTEP_theory.md already carries the bgkstep_ce_run2 PREDICT lines.

### Non-blocking
1. bgk_run.py and bgk_read.py docstrings still cite contract md5 39000479. Contract rev 7 keeps the files unchanged; wording only.
2. Not a code item: the task's run_requires still quotes a yes for about 2.9 h, while the contract states 229 min (244 with mse_a4) and a12 took 38 min against 32.

CODE: PASS

DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Code: `bench/run_bgk.sh` only (the two labels in its spec, order, smoke branch, smoke path and bgkstep_ce_read's sources; the pinned contract md5)
