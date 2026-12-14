# KG2. The F13 path and the F18/F19/F20 path give different losses at the same state and set seeds; cause: the TF32 flag at the GPU draw (explained in mechanism; the token count at seeds 31001/31002 not measured)
Area: setup

- θ_150: $L_D$ 3.041658 / 3.040952, $L_F$ 3.045327 / 3.045070, SOAP's decrease on F 3.616e-4 / 3.2356e-4 (F13 / F18). θ_500: $L_D(\theta)$ 2.548147 (stage-3 path) vs 2.549817 (`a1late_state.py`) (F20). ρ̂ along $d_{\rm SOAP}$ agrees (ρ̂32 to 5 digits, ρ̂24 to 4).
- **Cause (confirmed on the draw function by a run, 2026-12-01; was "probable, from code reading" until then):** the TF32 matmul flag at the GPU draw. `ys.draw` samples each next token by softmax then multinomial from the float32 teacher (`bench/yardstick_seq.py` L84–L88), so the flag changes the sampled tokens. The D1 diagnostic `d1_gpu_replay_diag` (knowledge/RUNS.md L539; log `$SCRATCH/hn_logs/held/D1/diag_replay/gpu_replay_2026-12-01.log`, md5 446bb299…) drew the CE training pool, which goes through the same `ys.draw` (`bench/bso.py` L64–L67), at one seed with the flag off and on: pool md5 18eb45c84055ac58f2bda886815da1ab at TF32 False (log L3) against 718b0b1ba5c9ac500396aa6699f3d693 at TF32 True (log L6). Same seed, same function, different tokens. TF32 is **on** at the draws in `a1s1a.py` (dccb369; F10–F13) and `a1late_state.py` (c429151), as the image `nersc/pytorch:26.01.01` defaults `allow_tf32` True, and set **off** before the draws in `a1s1b_red.py` (cfd9594, L464; F18, F19) and `a1s3_split.py` (c429151; F20). θ cast, loss (`sg.loss_on`, float64) and generator seeds are the same in every path. The first token `x[:, 0]` is uniform from the generator, so it is equal in both paths; later tokens can differ. Theory's judgement (`active/gates/notes/S5COMMON_theory.md` "TF32 / pool md5 judgement (2026-12-01)", L244 ff.) reads the same cause, and also finds that F1c's trajectory and F20's states were trained at TF32 on. Still open, about the estimator only: the root test uses outputs, but inputs differ too, so the agreement of ρ̂ along $d_{\rm SOAP}$ needs a further reason (fits ρ̂ being set by position-0 functions, A1-T-asym check `bso_A1Tasym_check/`; not shown).
- So "seed 31001/31002" does not name a set: the two paths evaluate different teacher sequences; both are real losses. **Label on F13, F18, F19, F20 and every fact citing them:** "D/F drawn under TF32 on (F10–F13, a1late_state) / off (F18–F20); L values from different paths are not comparable, and SOAP's change of $L_D$ at θ_150 (|Δ| ≤ 1.3e-5) has no reliable sign."
- Not measured: the number of differing tokens at the D and F seeds themselves (`ys.draw(1024, Generator(31001))`, `ys.draw(2048, Generator(31002))` with `allow_tf32` True and False; seconds on one GPU). The cause does not wait on it, since the draw function and the flag are the same as the D1 diagnostic's. The rule stands: no number from one path is divided by or compared with one from the other. The code fix (training pool and shadow draws at the replay's setting, pool md5 asserted) is task TF32POOL (`knowledge/SUMMARY.md` L109, COVERED: TF32POOL).
- **Reading rule (interim):** until check_f1c is fixed (code item TF32POOL-F2), the CROSS-RUN RECORD line of s5c_readout13_ce_s5 is recorded as same trajectory with held-out evaluated at TF32 off, its rel being the flag effect; it is not a trajectory difference (`active/gates/notes/TF32POOL_code.md`, Round 1 item 1 and the OWED line at L357).
- Status: **explained** (cause), with the open ρ̂-agreement point above. Corrected in place 2026-12-13 (knowledge, from inbox `2026-12-08_main_knowledge-followups.md` item 2); the earlier text is in `knowledge/history/KG2_before_cause_confirmed_2026-12-13.md`.

COVER-CHECKED: d1_repro | bs_optimizer/knowledge/facts/KG2.md | covers: both misses: a wrapper bug before any measurement, then a replay mismatch from the TF32 flag (active/gates/notes/D1_theory.md, MISS-ROUTED); seen bitwise in an unsigned diagnostic and confirmed by the signed run d1_repro_r27 under D1 rev 2.7 (max abs diff 0, commit 875125a928, scored check) | uncovered: none

## Run labels that measured nothing (backlog, smoke / check / repro / harness)

Kept here only so that each label is answered (node/FORMAT_DEBT.md §1); none of it bears on this fact. Judged from each label's knowledge/RUNS.md row (CHARTER: smoke, check and crash owe no fact; debug runs from which nothing entered knowledge are treated the same way). Numbers printed by these runs stay in RUNS.md as observations and are not results.

NOT-A-RESULT: A1_sweep0b_smoke | smoke run
NOT-A-RESULT: A1s1a_smoke | smoke, crashed before any number (rc 6)
NOT-A-RESULT: A1s1a_smoke2 | smoke run
NOT-A-RESULT: OH1_T3c | reproduction or equality check
NOT-A-RESULT: OH1_v1_smoke | smoke run
NOT-A-RESULT: OH1_v1_smoke_a1_s5 | smoke run
NOT-A-RESULT: OH1r3_diag_smoke_a10 | smoke run
NOT-A-RESULT: OH1r3_diag_smoke_a9 | smoke run
NOT-A-RESULT: OH1r3_smoke | smoke run
NOT-A-RESULT: P1_rough_smoke | smoke run
NOT-A-RESULT: P6_agsmoke_ce | smoke run
NOT-A-RESULT: P6_smoke_ce | smoke run
NOT-A-RESULT: SP-a | code-audit dry run or equality check, CPU
NOT-A-RESULT: SP-c | code-audit dry run or equality check, CPU
NOT-A-RESULT: SP-d_0…d_6 | code-audit dry run or equality check, CPU
NOT-A-RESULT: SP-e | code-audit dry run or equality check, CPU
NOT-A-RESULT: SP-p9 | code-audit dry run or equality check, CPU
NOT-A-RESULT: a1s1b_smoke | smoke run
NOT-A-RESULT: a1s3_smoke | smoke run
NOT-A-RESULT: a1s3_test | code or wrapper test
NOT-A-RESULT: a1s3_test2 | code or wrapper test
NOT-A-RESULT: a2_smoke | smoke run
NOT-A-RESULT: bso_A1_sweep0_smoke | smoke run
NOT-A-RESULT: bso_A1s1b_red_smoke | smoke run
NOT-A-RESULT: d4_smoke_cpu | smoke run
NOT-A-RESULT: dbg_a2 | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_a2_rt | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_a3_bso | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_a3_smoke | smoke run
NOT-A-RESULT: dbg_a3_smoke2 | smoke run
NOT-A-RESULT: dbg_a3_time | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_a5_smoke | smoke run
NOT-A-RESULT: dbg_a5_smoke2 | smoke run
NOT-A-RESULT: dbg_a5_tail1 | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_oh1_cpu | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_oh1_gpu2 | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_oh1_nest | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_oh1_v2reg | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_s1bred_1 | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_s1bred_2 | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_s1bred_3 | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_s1bred_rt | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_s1bred_work | debug run (code, timing or determinism check)
NOT-A-RESULT: dbg_s2 | debug run (code, timing or determinism check)
NOT-A-RESULT: holdtest | test of the run tooling, not an optimizer measurement
NOT-A-RESULT: oh1v4_T3c | reproduction or equality check
NOT-A-RESULT: oh1v4_smoke | smoke run
NOT-A-RESULT: oh1v4mse_smoke | smoke run
NOT-A-RESULT: p7_item1_smoke | smoke run
NOT-A-RESULT: p7_item2_smoke | smoke run
NOT-A-RESULT: p7_item3_smoke | smoke run
NOT-A-RESULT: p7i2_smoke_cpu | smoke run
NOT-A-RESULT: p7r5_item2_smoke | smoke run
NOT-A-RESULT: repro_s1b | reproduction check with an empty log
NOT-A-RESULT: s2_smoke | smoke run
NOT-A-RESULT: s2_smoke_r2 | smoke run
NOT-A-RESULT: s2_smoke_r3 | smoke run
NOT-A-RESULT: s2_smoke_r4 | smoke run
NOT-A-RESULT: s2_smoke_r5 | smoke run
NOT-A-RESULT: s5c_readout13_ce_s5 | stopped on the replay check before any measurement (exit 6; RUNS.md path note)
NOT-A-RESULT: stale_test | test of the run tooling, not an optimizer measurement

Labels containing spaces (a `NOT-A-RESULT:` line cannot take them; naming them in a fact file records them):

- `OH1v3 T1`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T2`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3a_v2`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3a_v3`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3b_1`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3b_2`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3b_3`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3c_v2`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T3c_v3`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T4`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `OH1v3 T5`: debug run of the v3 code (equality, timing or dry run; several timed out or were killed)
- `P1 test_harness`: harness, K-length or reproduction test
- `P1 test_klen`: harness, K-length or reproduction test
- `P1 test_repro_cpu`: harness, K-length or reproduction test
- `P1 test_repro_cpu2`: harness, K-length or reproduction test
- `P1 test_repro_cpu3`: harness, K-length or reproduction test
- `P2 test 1 smoke150`: smoke run
- `P2 test 10 abort3`: smoke or wrapper test of the split code
- `P2 test 3 smoke500`: smoke run
- `P2 test 4 state500`: smoke or wrapper test of the split code
- `P2 test 5 n128_cg70`: smoke or wrapper test of the split code
- `P2 test 7 combine`: smoke or wrapper test of the split code
- `P2 test 9 split() units`: smoke or wrapper test of the split code
- `SP t2`: test of the run tooling, not an optimizer measurement
- `SP-t3c, SP-t6, SP-t3n`: code-audit dry run or equality check, CPU
- `dbg t10`: debug run (code, timing or determinism check)
- `dbg t13_t3c`: debug run (code, timing or determinism check)
- `dbg t13_t6`: debug run (code, timing or determinism check)
- `gate attack test`: test of the run tooling, not an optimizer measurement
- `gate tests v2, v4`: test of the run tooling, not an optimizer measurement
- `inner smoke a10_s5`: smoke run
- `inner smoke a1_s5`: smoke run
- `inner smoke a1_s6`: smoke run
- `inner smoke a1_s7`: smoke run
- `inner smoke a2_s5`: smoke run
- `inner smoke a2_s6`: smoke run
- `inner smoke a2_s7`: smoke run
- `inner smoke a7_s5`: smoke run
- `inner smoke a7_s6`: smoke run
- `inner smoke a7_s7`: smoke run
- `inner smoke a8_s5`: smoke run
- `inner smoke a8_s6`: smoke run
- `inner smoke a8_s7`: smoke run
- `inner smoke a9_s5`: smoke run
- `late_state test_smoke`: smoke run
- `late_state test_state150`: code or wrapper test
- `late_state test_state500`: code or wrapper test
- `late_state test_wrapper`: code or wrapper test

NOT-A-RESULT: bso_grid | cancelled, no arm output
NOT-A-RESULT: bso_grid_mse | killed at the SETTINGS line
NOT-A-RESULT: bso_slurm/arm17 | cancelled, SETTINGS line only
NOT-A-RESULT: bso_slurm/arm18 | cancelled, no result
NOT-A-RESULT: bso_slurm/arm23 | cancelled, no result
NOT-A-RESULT: bso_slurm/arm24 | cancelled, no result
NOT-A-RESULT: a1s3_abort | wrapper abort tests, no measurement
NOT-A-RESULT: msegap_A_s5_try2 | stopped (exit 143) before a training step was logged
NOT-A-RESULT: msegap_B_s5_try1 | refused by the gate, nothing ran
NOT-A-RESULT: oh1_ce | terminated (exit 143), no output
NOT-A-RESULT: s2_full | skipped, never ran
NOT-A-RESULT: s2_full_r2 | skipped, never ran
NOT-A-RESULT: s2_full_r3 | skipped, never ran
NOT-A-RESULT: s2_full_r4 | aborted on the 1b verdict, no output
NOT-A-RESULT: s2_full_r5 | CUDA out of memory, no output

Backlog labels with spaces (the NOT-A-RESULT form cannot take them), each with no result:
- `bso_interactive 62179422.0–.3`: all four steps failed at once
- `bso_interactive 62179422.8`: an 8 s step with no log identified
- `code auditor 2`: no output files kept
- `edge_solver N128 proj`: CPU test, killed (exit 143); its partial lines are not a result
- `edge_solver lbmin proj N1024`: CPU test, aborted; its partial lines are not a result
