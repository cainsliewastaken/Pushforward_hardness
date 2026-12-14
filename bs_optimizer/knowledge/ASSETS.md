# Reusable outputs: saved states, readings, reference runs

One row per reusable product a run left. Check here (and in approved contracts) before any run that would remake a state, trajectory, reading or baseline (R-H0b). Each row: path | what it holds | loss, seed, rate, step(s) | run | fact. "State" = a saved training state as the fact describes it; where the fact does not name the file inside the folder, the folder is given. Contents are only what the fact states. Run ids written with braces (`a{1,2}_s5`) stand for every combination.

## SOAP and the set-up (facts F, KG, FL)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_soap_ce.log` | log of end ÷ floor per rate (F1 source ᵃ) | CE, seed 5, rates 0.003–0.1, 600 steps | bso_soap_ce | F1 |
| `$SCRATCH/hn_logs/bso_soap_mse.json` | json table: held-out trajectories per rate; last-3 mean ÷ floor at 0.003, 0.01, 0.02, 0.05, 0.1, 0.3 | MSE, seed 5, 600 steps | bso_soap_mse | F1, F1b, F1c |
| `$SCRATCH/hn_logs/bso_controls_{ce,mse}.json` | json table of end losses (F1 source ᶜ) | CE and MSE, seed 5, several rates, 600 steps | bso_controls | F1 |
| `$SCRATCH/hn_logs/bso_A1_sweep0/` | sweep json files, 3 seeds (superseded, matched by F1c) | CE, MSE, seeds 5–7, rates as F1b, 600 steps | bso_A1_sweep0 | F1b |
| `$SCRATCH/hn_logs/bso_A1_sweep0b/` (7 files incl. `mse_s{5,6,7}.json`) | reference trajectories: field `hl` = [step, cumulative flops, held-out loss] every 10 steps; end ÷ floor per rate; flop totals (3.753e11 at 600 steps) | CE and MSE, seeds 5, 6, 7, all F1c rates, 600 steps | bso_A1_sweep0b | F1c, F14, FL1 (used as reference by F15, F16, F17, F21, F22) |
| `$SCRATCH/hn_logs/bso_A1_sweep0b/sweep_summary.py` output | derived means, paired differences, SEs | as above | bso_A1_sweep0b | F1c |
| `$SCRATCH/hn_logs/bso_diag/` (e.g. `mse-soap-0.01.log`) | per-checkpoint readings: edge_lin, edge_rt, s_line, frac, χ, ηpλ | CE rate 0.02, MSE rate 0.01 (and CE 0.06, MSE 0.03), seed 5, steps 5–585 | bso_diag | F2, F3, F5, F9 (MSE 0.01 `s_best` reused by DF77) |
| `$SCRATCH/hn_logs/bso_gap/` | readings: one-step decrease ratios per candidate direction | CE and MSE, seed 5, rate 0.02 (CE), steps 50, 150, 300, 500 | bso_gap | F8 |
| `$SCRATCH/hn_logs/bso_A1s1a_pilot/` | saved state θ_150 (weights; reproduces F1c held-out 3.050065); ρ̂ readings, saved norms; L-BFGS readings | CE, seed 5, rate 0.025, step 150; D seed 31001, F seed 31002 (TF32-on draws) | bso_A1s1a_pilot | F10–F13 (state reused by F18, F19, F20) |
| `$SCRATCH/hn_logs/bso_A2_plateau/` (`extract_out.txt`, extraction script) | readings extracted from F1c json: held-out MSE in time, upward moves | MSE, seeds 5–7, rates 0.02–0.3, steps 10–600 | bso_A2_plateau | F14 |
| `$SCRATCH/hn_logs/bso_A2_steps/` + `$SCRATCH/hn_logs/held/a2/analyze_a2.py` | per-step readings m_B, m_P, ΔL_P for 8 runs (4 pairs) | MSE, seeds 5–7, pair rates, steps 1–150 | bso_A2_steps | F15 |
| `$SCRATCH/hn_logs/bso_A5_line_r2/` | per-checkpoint line-search readings (s_A, G_tail on sets A and B) | CE, seeds 5, 6, 7, rate 0.025, k ≡ 5 mod 10 (60 per seed) | bso_A5_line_r2 | F16 |
| `$SCRATCH/hn_logs/bso_A5_tail/` + scripts `$SCRATCH/hn_logs/held/a5/` (`a5_tail.py`) | stage-2 oracle runs: end ÷ floor, s_C per step | CE, seeds 5, 6 (not admissible), 7, rate 0.025, steps 495–600 | bso_A5_tail (a5_tail) | F17 |
| `$SCRATCH/hn_logs/bso_A1s1b_rt/` | solver end points (4 starts) with L_D, L_F, ρ̂ readings | CE, seed 5, rate 0.025, θ_150; D 31001, F 31002 (TF32 off) | bso_A1s1b_rt | F18 (consumed by F19, F20) |
| `$SCRATCH/hn_logs/bso_A1s2_full_r6/` | series values Φ_n at SOAP's step (n = 1–6), ladder rungs d_(1)–d_(3) | CE, seed 5, rate 0.025, θ_150 | bso_A1s2_full_r6 | F19 |
| `$SCRATCH/hn_logs/bso_A1s3_r1/state500/` | saved state θ_500 (weights; held-out 2.5505597591400146 = F1c) | CE, seed 5, rate 0.025, step 500 | bso_A1s3_r1 | F20 |
| `$SCRATCH/hn_logs/bso_A1s3_r1/` (`results.json`) | json table: four corners' decreases, s_A, m, CG residuals, I/O/X, series at corners; records `matmul_allow_tf32_in_state_loop: true` | CE, seed 5, rate 0.025, θ_150 and θ_500; A seed 31021, F 31002 | bso_A1s3_r1 | F20 |
| `$SCRATCH/hn_logs/held/P2/CODE_AUDIT.md` + `cgchk.py` (`project`) | code audit of corner c; projection tool onto range(G_D) for the corner-c redo | CE, seed 5, θ_150, θ_500 | bso_A1s3_r1 | F20 |
| `$SCRATCH/hn_logs/bso_P1_rough/` | ratio readings ρ̂_candidate/ρ̂_ref per point (40 per loss); states replayed bit-exact | CE 0.025 and MSE 0.015, seed 5, k ∈ {10, 50, 150, 300, 500} | bso_P1_rough | F21 |
| `$SCRATCH/hn_logs/bso_D3/` (d3_states, d3_repro, d3_onestep; `d3.log`) | saved states at six steps (states rebuilt bit-exact against them); cos(m, g_D) readings | CE, seed 5, rate 0.025, k = 105, 150, 305, 500, 545, 585 | d3_states, d3_repro, d3_onestep | F22 |
| `$SCRATCH/hn_logs/bso_OH1_v2_ce`, `bso_OH1_v2_ce_s6_r3`, `bso_OH1_v2_ce_s7_r3`, `bso_OH1_v2_mse_s{5,6,7}` | published-SOAP arm end losses reproducing F1c | CE 0.025 and MSE 0.015, seeds 5–7, 600 steps | bso_OH1_v2_* | F1c |
| `$SCRATCH/hn_logs/bso_OH1_v4_{ce,mse}/summary_v4.txt` | per-step flop breakdown per arm (series_flops convention) | CE and MSE, OH1 v4 arms 1, 2 | bso_OH1_v4_ce, bso_OH1_v4_mse | FL1 |
| `$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md` | the flop ruling (matrix products only) | all | — | FL1 |
| `$SCRATCH/hn_logs/held/oh1/v3/dbg/t7*.log`, `t3c*.log` | CPU debug logs giving CE floors 1.7920 and 1.8440 | CE, seed 5, CPU | — | header |
| `bso_A1Tasym_check/` | A1-T-asym check (check.json, pred.json; position-0 functions and ρ̂) | CE, seed 5, θ_150 | A1Tasym_check | DF57, KG2 |
| `$SCRATCH/hn_logs/held/admins/theory5/E9_spotcheck/` (`e9_spotcheck.py`, `e9_spotcheck_output.txt`) | CPU float64 spot-check script and output: range(G) projection of m, g_D, corner c, corner d with the installed projector (`bench/a1late.py` L323–L393); gauge residuals, LayerNorm cosines, removed norm shares | CE, seed 5, rate 0.025, θ_150 | (no run id in fact) | F23 |
| `$SCRATCH/hn_logs/bso_B2_repro_pins/{cls,lm,dyn}_NVIDIA_A100-PCIE-40GB.pin` | BENCH2 reproduction pins (end held-out value, GPU, bench2.py md5, log md5); set by b2_pin, matched once by b2_repro on the same GPU; valid for that GPU name only | CIFAR-100 (CE), FineWeb-Edu (CE), KS_var (MSE); seed 5, SOAP 0.003, K = 30 | b2_pin | F24, F25 |
| `$SCRATCH/hn_logs/bso_B2_{cls,lm,dyn}/repro/2026-12-14_*/` (repro.log, repro.json, provenance.txt) | SOAP 30-step lines: held-out at steps 0 and 30, flops, F/step, s/step, SETTINGS with data-file md5s; no state saved | as above | b2_pin | F24 |
| `$SCRATCH/hn_logs/bso_B2_{cls,lm,dyn}/repro/2026-12-14_13*/` (repro.log, repro.json, provenance.txt) and node log `$SCRATCH/hn_logs/node/b2_repro.log` | the second run of the three SOAP 30-step lines, compared with the pins; no state saved | as above | b2_repro | F25 |
| `$SCRATCH/hn_logs/bso_B2_{cls,lm,dyn}/timing_2026-12-14_*/` (soap/adam/muon .json and .log, provenance_timing.txt) and node log `$SCRATCH/hn_logs/node/b2_timing.log` | timing lines: s/step, F/step, s/eval, setup, held-out at steps 0 and 50, SETTINGS with data-file md5s; GPU occupancy before the run (node log); no state saved | CIFAR-100 (CE), FineWeb-Edu (CE), KS_var (MSE); seed 5, SOAP 0.003, Adam 0.002, Muon 0.02 / aux 0.016, K = 50 | b2_timing | F26 |

## Adam and Muon (facts AF, MF)

No saved weights or optimizer states (θ_k files) are recorded in the Adam and Muon facts. The reusable outputs are measured end/floor cells that later facts cite instead of rerunning.

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_P6_muon/auxcheck_ce/` | end/floor cells (per seed), cited by MF3 step A | CE, seeds 5/6/7, lr_M 0.02, aux 0.01/0.04/0.08, 600 steps | P6_aux_ce | MF1, MF3 |
| `$SCRATCH/hn_logs/bso_P6_muon/auxcheck_mse/` | end/floor cells (per seed), cited by MF3 step A | MSE, seeds 5/6/7, lr_M 0.02, aux 0.005/0.02/0.04, 600 steps | P6_aux_mse | MF1, MF3 |
| `$SCRATCH/hn_logs/bso_P6_muon/sweep_ce/` | end/floor cells (per seed), lr_M 0.02 cell cited by MF3 | CE, seeds 5/6/7, lr_M 0.005–0.08, aux 0.02, 600 steps | P6_sweep_ce | MF1, MF3 |
| `$SCRATCH/hn_logs/bso_P6_muon/sweep_mse/` | end/floor cells (per seed), lr_M 0.02 cell cited by MF3 | MSE, seeds 5/6/7, lr_M 0.005–0.08, aux 0.01, 600 steps | P6_sweep_mse | MF1, MF3 |
| `$SCRATCH/hn_logs/bso_P6_muon/{auxgrid,lrgrid,settle}_{ce,mse}/` | end/floor cells (per seed); tuned pairs used by MF2 | CE/MSE, seeds 5/6/7, grids in MF3, 600 steps | P6_auxgrid_*, P6_lrgrid_*, P6_settle_*, P6_agrepro_* | MF3 |
| `$SCRATCH/hn_logs/bso_P6_muon/eqflop_{ce,mse}/` | end/floor cells (per seed) at equal flops | CE aux 0.16 / MSE aux 0.08, seeds 5/6/7, lr_M 0.02/0.04/0.08, 723 steps | P6_mf2_ce, P6_mf2_mse | MF2 |
| `$SCRATCH/hn_logs/bso_A3_sweep_r2/`, `$SCRATCH/hn_logs/bso_A3_ext1/` | Adam end/floor cells (per seed); tuned rates used by AF4 and as Adam per-step reference in MF3 | CE 0.001–0.04, MSE 0.0005–0.03, seeds 5/6/7, 600 steps | (no run id in fact) | AF3 |
| `$SCRATCH/hn_logs/bso_A3_eqflop_r2/` | Adam end/floor cells (per seed) at equal flops; per-seed values used by MF2's paired differences | CE 0.015/0.02/0.03, MSE 0.007/0.01/0.015, seeds 5/6/7, 828 steps | (no run id in fact) | AF4 |
| `$SCRATCH/hn_logs/bso_diag/` | Adam diagnostic logs (`edge_lin`, `s_line`/`s_best`, `frac`, pooled gain), e.g. `mse-adam-0.003.log` | CE/MSE, seed 5, rate 0.003 | (no run id in fact) | AF1, AF2 |

## Our designs, facts DF1–DF21

### Saved states
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce_wrap/` (file names not in the fact) | state, OH1 v4 CE arm 1 (ppool) at k = 60, 100, 300; logged η̂* = η, ρ̂₃₂, class per state; capped 0 [DF1's states; DF1 uses the arm's carried prior m⁻ at the state] | CE, seed 5, OH1 v4 arm 1, k = 60 / 100 / 300 | bestgain_replay_ce | DF3 (used by DF1) |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce_wrap/` (file names not in the fact) | state, OH1 v4 CE arm 2 (const 0.1) at k = 60, 100; logged η̂* = η, ρ̂₃₂, class | CE, seed 5, OH1 v4 arm 2, k = 60 / 100 | bestgain_replay_ce | DF3 |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_mse_wrap/` (file names not in the fact) | state, OH1 v4 MSE arm 1 (ppool) at k = 100, 300; logged η̂* = η, ρ̂₂₄, ρ̂₃₂, class; capped 0 | MSE, seed 5, OH1 v4 arm 1, k = 100 / 300 | bestgain_replay_mse | DF4 (used by DF2) |
| `$SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/` | θ_150 with D6's shadow readings (148; g_a, g_b) | CE, seed 5, published SOAP rate 0.025, K 600, k = 150 | d6_replay_ce_s5 | DF7 (read by DF6) |
| `$SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/` | θ_500 with D6's shadow readings (201; g_a, g_b); same weights as S5COMMON's k = 500 file | CE, seed 5, rate 0.025, K 600, k = 500 | d6_replay_ce_s5 | DF7 (read by DF6) |
| `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/` | states θ_150, θ_300, θ_500, θ_550 with shadow gain readings (148 / 150 / 200 / 50) and T2CLIP counts; TF32 on | CE, seed 5, published SOAP rate 0.025, K 600, k = 150 / 300 / 500 / 550 | s5c_replay_ce_s5 | DF8 |
| node log `$SCRATCH/hn_logs/node/d3_states.log` (state folder not in the fact) | states θ_105, θ_305, θ_545, θ_585 saved with SOAP's step (held-out loss and lr per state) | CE, seed 5, published SOAP rate 0.025, k = 105 / 305 / 545 / 585 | d3_states | DF11 |
| `$SCRATCH/hn_logs/bso_D4/repro_r22/` state_k150, state_k300, state_k500, state_k550 (+ results.json manifest) | saved states from which SOAP's call is rebuilt (θ and d_SOAP checked at k = 150); TF32 on | CE, seed 5, published SOAP rate 0.025, k = 150 / 300 / 500 / 550 | d4_repro_ce | DF20 |
| `$SCRATCH/hn_logs/bso_D4/repro_mse_r1/` state_k150, state_k300, state_k500, state_k550 (+ results.json manifest, pool_hashes.json) | saved states from which SOAP's call is rebuilt (θ, θ_{k+1}, batch gradient, SOAP's optimizer state); TF32 on; pool md5s in DF73 | MSE, seed 5, published SOAP rate 0.015, k = 150 / 300 / 500 / 550 | d4mse_repro_s5 | DF73 |

### Reference states and logs used as inputs
| `bso_A1s1a_pilot`, `bso_A1s3_r1/state500` | F20's θ_150, θ_500 and d_SOAP, pins for the D3 replay | CE, seed 5, rate 0.025, k = 150 / 500 | (F20's runs) | DF11 |
| `bso_OH1_v4_ce/ce_s5_a1.json`, `ce_s5_a2.json` | OH1 v4 CE logged trajectories (reference for the replay) | CE, seed 5, arms 1 / 2 | (OH1 v4 runs) | DF3 |
| `bso_OH1_v4_ce/ce_s{5,6,7}_a1.json` | OH1 v4 CE arm-1 logs (per-step gain readings) | CE, seeds 5, 6, 7, arm 1 | (OH1 v4 runs) | DF15, DF16, DF17, DF18, DF19 |
| `bso_OH1_v4_mse/mse_s{5,6}_a1.json` | OH1 v4 MSE arm-1 logs (reference for DF4's replay; per-step gain readings) | MSE, seeds 5, 6, arm 1 | (OH1 v4 runs) | DF4, DF13, DF14, DF16, DF17, DF18, DF19 |
| `bso_OH1_v4_mse/summary_v4.txt` | logged bias_lw (−0.02395 / −0.0648) | MSE, seeds 5, 6 | (OH1 v4 runs) | DF13 |

### Saved readings / result files
| `$SCRATCH/hn_logs/bso_BESTGAIN/grid_ce/` (json) | one-step J̄(g) grid per state, η̂* per batch at g = 0 (`i.info["0.000000"].es`), fits; per-batch J at g = 0.1 not saved | CE, seed 5, k = 60 / 100 / 300 | bestgain_grid_ce | DF1 |
| `$SCRATCH/hn_logs/bso_BESTGAIN/grid_mse/` (json) | one-step J̄(g) grid per state, fits | MSE, seed 5, k = 100 / 300 | bestgain_grid_mse | DF2 |
| `$SCRATCH/hn_logs/bso_P7i2/solve_k500/` | ê(L, τ) solve readings | CE, seed 5, rate 0.025, k = 500 | p7i2_solve_k500 | DF5 |
| `$SCRATCH/hn_logs/held/D6/test_etaD/` | η_self, η_D, dec readings per batch and arm | CE, seed 5, k = 150 / 500 | d6_test_etaD | DF6 |
| `$SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5/` | 64-batch one-step readings, gains, branch | CE, seed 5, k = 150 / 500 | d6_onestep_ce_s5 | DF9 |
| `$SCRATCH/hn_logs/bso_D3/d3_onestep/` | one-step readings at six states | CE, seed 5, rate 0.025, k = 105–585 | d3_onestep | DF10 |
| node log `$SCRATCH/hn_logs/node/d3_repro.log` | ρ̂₃₂, ρ̂₂₄, s_A, dec_F at θ_150 | CE, seed 5, k = 150 | d3_repro | DF12 |
| `$SCRATCH/hn_logs/held/T6BIASMSE/check_k100/` | comparator readings | MSE, seeds 5, 6, k ≤ 100 | t6biasmse_check_k100 | DF13 |
| `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS_res_check/` (`match_mse.py`, `match.py`) | comparator readings | MSE seeds 5, 6, k ≤ 52; CE seeds 5, 6, 7, k ≤ 100 | t6bias_match_mse_tm5, t6bias_match_tm5 | DF14, DF15 |
| `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/jack_out.txt` | jackknife bias and logged b medians by phase | CE s5, s6; MSE s5 | t6bias_jack_tm5 | DF16 |
| `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS13_check/boot13_out.txt` | synthetic and log bootstrap biases | model; CE s5, MSE s5 | t6bias_boot13_tm5 | DF17 |
| `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/boot14_out.txt` | synthetic and log bootstrap biases | model; CE s5–7, MSE s5–6 | t6bias_boot14_tm5 | DF18 |
| `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/clipfrac_out.txt` | clip S-weights and window lengths | CE s5–7, MSE s5–6, k ≤ 100 | t6bias_clipfrac_tm5 | DF19 |
| `$SCRATCH/hn_logs/bso_D4/onestep_r22/` (partial results.json) | readings printed before the stop at θ_150 | CE, k = 150 | d4_onestep_ce | DF21 |

## Our designs, facts DF22–DF37
| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/state_k{60,100,300}.pt` | saved states on arm 1's (ppool) replayed trajectory; used as inputs by t12feas and gaincheck (contents per file not stated in the facts) | MSE, seed 5, k = 60, 100, 300 | msegap_B_s5_try3 (producer, per folder); consumed by t12feas, gaincheck_tm5 | DF22, DF23 (DF24) |
| `$SCRATCH/hn_logs/held/masters/theory5/BESTGAIN_audit/t12feas_out.txt` | readings: gW per state, floored variants, Neff, top-0.1% share | MSE, seed 5, k = 60, 100, 300 | t12feas | DF22 |
| `$SCRATCH/hn_logs/held/masters/theory5/gaincheck/RESULT.md` | json-like table of pooled gains (ppool, gI, gW, proxy) and tm5's own scoring | MSE, seed 5, k = 60, 100, 300 | gaincheck_tm5 | DF23 |
| `$SCRATCH/hn_logs/bso_MSEgap_B/` (node/msegap_B_s5.log, summary_gap_s5.txt) | readings: paired u_c − u1 at η* and line optimum; replay end/floor | MSE, seed 5, k = 60, 100, 300, 500 | msegap_B_s5_try3 | DF24 |
| `bso_OH1_v4_mse/mse_s5_a1.json`, `mse_s5_a2.json` (`$SCRATCH/hn_logs/bso_OH1_v4_mse/`) | logged trajectories incl. held-out `res[0].hl` every 10 steps; reference for replays (MSEgap A/B) and DF35's table; proposed replay reference for the several-step test | MSE, seeds 5 (and 6 for DF35), 600 steps | OH1 v4 MSE runs | DF24, DF26, DF35, DF36 |
| `bso_OH1_v4_ce/ce_s{5,6,7}_a{1,2}.json` (`$SCRATCH/hn_logs/bso_OH1_v4_ce/`) | logged trajectories incl. held-out `res[0].hl`; inputs to OHCE readout and DF35; replay reference for ce_s5_a1/a2 and the several-step test | CE, seeds 5, 6, 7, 600 steps | OH1 v4 CE runs; consumed by ohce_readout | DF25, DF32, DF35, DF36 |
| `$SCRATCH/hn_logs/held/OHCE/` (ohce_readout.log, OHCE_RESULT.md) | readings: paired arm differences, d_g, ḡ, flops, cap-set shares | CE, seeds 5–7, k = 100, 300, 600, end | ohce_readout | DF25 |
| `$SCRATCH/hn_logs/bso_MSEgap_A/` (summary_gap_s5.txt) | arm A trajectory and end/floor; schedule check | MSE, seed 5, 600 steps | msegap_A_s5_try3 | DF26, DF37 |
| `$SCRATCH/hn_logs/bso_P7r5_item2/` (item2.log) | readings: lagged solve residuals and r(L) | CE, seed 5, rate 0.025, k = 400, 500, 550 | p7r5_item2 | DF27 |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/` (results.json, s150.log, replay.log) | smoke readings: group norms, s = 1 decreases and shares, line optima, ray residuals | CE, seed 5, Muon lr_M 0.04 / aux 0.16, state 150 (smoke sizes) | tb_smoke_ce | DF28 |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/` (replay/results.json, s150/results.json, s150.log, replay.log, provenance.txt; s150/tensors: d, g_D, r_μ, r_a, line and F per-sequence loss files; replay/tensors: θ_150/151/300/301/500/501) | smoke readings at state 150: group norms, s = 1 decreases and shares, line optima, ray residuals; saved Muon step, set-D gradient and rays | MSE, seed 5, Muon lr_M 0.04 / aux 0.08 (smoke sizes) | tb_smoke_mse | DF65 |
| `$SCRATCH/hn_logs/bso_Tb/ce/` (combined_ce.json; replay/results.json and tensors theta_{150,151,300,301,500,501}.pt; s150/, s500/: results.json and tensors d, g_D, r_mu, r_a, line_* and F_seq_losses_{s1,line}) | published Muon replay states (tensor contents not opened for this row) and, at states 150 and 500, s = 1 decreases and shares with bootstrap intervals, line optima, restricted rays (unconverged, cap-set), per-sequence F losses; state 300 captured, not analysed | CE, seed 5, lr_M 0.04, aux 0.16, k = 150, 300, 500 | tb_ce | DF70 |
| `$SCRATCH/hn_logs/bso_Tb/mse/` (combined_mse.json; replay/results.json and tensors theta_{150,151,300,301,500,501}.pt; s150/, s500/: results.json and tensors d, g_D, r_mu, r_a, line_* and F_seq_losses_{s1,line}) | published Muon replay states (tensor contents not opened for this row) and, at states 150 and 500, s = 1 decreases and shares with bootstrap intervals, line optima, restricted rays (converged; cap-set at 150), per-sequence F losses; state 300 captured, not analysed | MSE, seed 5, lr_M 0.04, aux 0.08, k = 150, 300, 500 | tb_mse | DF71 |
| `$SCRATCH/hn_logs/bso_Tb/u6_ce/` (results.json; tensors/F_seq_losses_k150.pt, F_seq_losses_k500.pt) | per-batch means of z for 64 fresh batches and the pool batch, two-term SE, fresh-batch step norms, mean decreases; per-sequence F losses (tensor contents not opened for this row) | CE, seed 5, Muon lr_M 0.04 / aux 0.16, states 150, 500; fresh seed 31111, F 31002 | tbu6_ce | DF84 |
| MF3's json `ce_s5_l0.04.json` and MF3 saved states 150/300/500 (folder not stated in the fact) | Muon reference trajectory (held-out hl) and saved states used as replay reference by Tb | CE, seed 5, lr_M 0.04, states 150, 300, 500 | MF3 (producer); consumed by tb_smoke_ce | DF28 |
| `grid_mse/grid_k100.json` (BESTGAIN; folder not stated in the fact) | grid of J̄(g) per batch-mean at MSE k = 100 (J(0.1) − J(1.0) = 0.47740); reference for BGPRIOR's SCALE CHECK and near-readout PREDICT lines | MSE, seed 5, k = 100 | BESTGAIN grid | DF33, DF34 |
| grid_ce s5 (BESTGAIN; path not stated) | J̄(g) means only (per-batch J table not saved) | CE, seed 5 | BESTGAIN grid | DF38 (entry 4) |
| saved F20 θ_150 tensors (path not stated here) | weights at state 150, proposed input for E9 spot-check | CE, seed 5, rate 0.025, k = 150 | F20 | DF38 (entry 6) |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/pools.pt` | the replay's cap pools: xp, yp (256 sequences) and x1k, y1k (1024 check sequences), with their seeds and hash-list md5s (keys and sizes as saved by `bench/oh1.py` L1182–L1185; file not opened) | MSE, seed 5 | msegap_B_s5_try3 (producer, per folder) | DF24 |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json` | per state and per direction (u1, uc): per-sequence lists `seq_dh_i`, `seq_dh_ii`, 1024 entries each; also the pool hashes | MSE, seed 5, k = 60, 100, 300, 500 | msegap_B_s5_try3 | DF24 |

## Our designs, facts DF39–DF55

No fact in DF39–DF55 saves a parameter state (θ_k) or an optimizer state. The reusable outputs they record are result files, readings and scripts:

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_OH1_v4_mse/` (summary_v4.txt, per-run json, logs) | json table of end losses, per-phase cap-set counts, gain medians, pool-check ratios; the summary with the paired verdict | MSE, seeds 5, 6, 600 steps | oh1v4mse_a1_s5, oh1v4mse_a1_s6, oh1v4mse_a2_s5, oh1v4mse_a2_s6 | DF39 |
| `$SCRATCH/hn_logs/bso_P7_item2/` | readings at replayed published-SOAP states: lagged-direction dec_F, e(L), CG residuals, (ref) ray | CE, seed 5, rate 0.025, k = 150, 400, 500, 550 | p7_item2 | DF40 |
| `$SCRATCH/hn_logs/bso_P7_item1/` (results.json) | readings: K and G drift (rand / Lanczos) per Δ, m32, g_next, T_avg, F5-type pool, rotation-zero check | CE, seed 5, rate 0.025, k = 50, 150, 300, 500 | p7_item1 | DF41 |
| `$SCRATCH/hn_logs/bso_OH1_v4_ce/` (summary_v4.txt, per-run json) | json table of end losses, bind shares, gain medians; also the source of the 3-seed early readout ohce_readout | CE, seeds 5, 6, 7 (arm 3: seed 5), 600 steps | oh1v4_ce_a1_s5, oh1v4_ce_a2_s5, oh1v4_ce_a3_s5, oh1v4_ce_a1_s6, oh1v4_ce_a2_s6, oh1v4_ce_a1_s7, oh1v4_ce_a2_s7 | DF42 |
| `$SCRATCH/hn_logs/bso_P7_item3/` (item3.log) | readings: I_K_w, fresh-batch and S4096 dec_F with bootstrap sd | CE, seed 5, rate 0.025, θ_150 and θ_500 | p7_item3 | DF43 |
| `$SCRATCH/hn_logs/held/P3/p3_sim2.py` and its output | CPU model-simulation script (not bench) and MC tables G1–G3 | model, no bench seed | p3_sim2 | DF44 |
| `$SCRATCH/hn_logs/held/P3/p3_sim.py` and its output | CPU Gaussian-model simulation script (not bench) and MC tables A–F | model, no bench seed | p3_sim | DF45 |
| `$SCRATCH/hn_logs/bso_OH1_v3_ce/` arm 9 json | end loss; pooled-gain and η readings at 60 checkpoints | CE, seed 5, 600 steps | OH1r3_diag_a9_s5 | DF46 |
| `$SCRATCH/hn_logs/bso_OH1_v3_ce/` arm 10 json | end loss; pi1 χ̂ and η readings at 60 checkpoints | CE, seed 5, 600 steps | OH1r3_diag_a10_s5 | DF47 |
| `$SCRATCH/hn_logs/bso_OH1_v3_ce/` arms 1, 2, 7, 8 json | end losses (6 decimals), pi1 χ̂ and η readings at 60 checkpoints | CE, seeds 5 (_r2), 6, 7, 600 steps | OH1r3_s1_a{1,2,7,8}_s5_r2, _s6, _s7 | DF48 |
| `$SCRATCH/hn_logs/bso_OH1_v3_ce/failed_provchange_1506/` | first-attempt seed-5 results (same ends as _r2 to 6 decimals; provenance flag) | CE, seed 5, 600 steps | OH1r3_s1_a{1,2,7,8}_s5 (first attempts) | DF48 |
| `$SCRATCH/hn_logs/bso_OH1_v2_mse_s{5,6,7}/` | test_oh1.py summary tables (end, @Fsoap, F→soap, flops, cap) incl. a published-SOAP arm at rate 0.015; per-arm json (mse_s*_a*.json) with `hl` (held-out and flops) and `diag` every 10 steps; no saved states | MSE, seeds 5, 6, 7, 600 steps | oh1_v2_mse_s5, oh1_v2_mse_s6, oh1_v2_mse_s7 | DF49 |
| `dbg_oh1_v2a/v2.log` (folder as cited, no full path in the fact) | debug readings: carried/fresh cap-estimate ratio 0.35–2.83 | not stated | not stated | DF49 |
| `$SCRATCH/hn_logs/bso_OH1_v2_ce/`, `bso_OH1_v2_ce_s6_r3/`, `bso_OH1_v2_ce_s7_r3/` | summary tables as DF49 incl. a published-SOAP arm at rate 0.025 | CE, seeds 5, 6, 7, 600 steps | oh1_v2, oh1_v2_ce_s6_r3, oh1_v2_ce_s7_r3 | DF50 |
| `$SCRATCH/hn_logs/bso_controls_mse.json` | json table: end per rate for published SOAP and three variant arms; `hl` held-out/flops history; `diag` gain readings (cited by F1, C6) | MSE, seed 5, rates 0.015–0.03, 600 steps | bso_controls_mse | DF51 |
| `$SCRATCH/hn_logs/bso_controls_ce.json` | json table as DF51 (cited by F1, C6) | CE, seed 5, rates 0.03–0.06, 600 steps | bso_controls_ce | DF52 |
| `$SCRATCH/hn_logs/bso_soapT_{ce,mse}_*.json` | json: end and held-out history per arm | CE 0.02/0.04, MSE 0.01/0.02, seed 5, 600 steps | bso_soapT_ce_0.02, bso_soapT_ce_0.04, bso_soapT_mse_0.01, bso_soapT_mse_0.02 | DF53 |
| `bs_optimizer/closed/logs/soapT_transport_test.log` | logged gain at 10/50/100% for the soapT arms (also cited by DF51) | as above | bso_soapT_* | DF53 |
| `$SCRATCH/hn_logs/bso_slurm/` (per-arm json and logs) | json `res[0].end`, `hl` (held-out, flops per evaluation), logged gain; used for @F0 | CE (arm 20 MSE), seed 5, 600 steps | bso_slurm arm0–16, 19, 20 | DF54 |
| `closed/C1_bench_snapshot/bso.py` | code snapshot of the earlier login-node start (not shown to be the code that ran) | — | — | DF54 |
| `$SCRATCH/hn_logs/bso_OH1_v3_T6/` (t6.log, t6.json, info.txt) and `$SCRATCH/hn_logs/node/OH1_T6.log` | timing and finiteness check of three OH1-r3 arms (gain = pi1): F/step, end/floor at k = 100, pi1 mean χ̂ and η at 10 checkpoints; no saved state named in the fact | CE, seed 5, 100 steps | OH1_T6 | DF55 |

## Our designs, facts DF57–DF61
| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_OH1_v4_mse_T6/` (mse_s5_a{1,2,3}.json, logs, summary_v4.txt) | per-step logs as the OH1 v4 MSE runs, 100 steps | MSE, seed 5, OH1 v4 arms 1–3 | oh1v4mse_T6_a1, oh1v4mse_T6_a2, oh1v4mse_T6_a3 | DF61 |
| `$SCRATCH/hn_logs/bso_OH1_v4_T6/` (ce_s5_a{1,2,3}.json, logs, summary_v4.txt) | per-step logs as the OH1 v4 CE runs, 100 steps | CE, seed 5, OH1 v4 arms 1–3 | oh1v4_T6_a1, oh1v4_T6_a2, oh1v4_T6_a3 | DF60 |
| `$SCRATCH/hn_logs/dbg_a5_f3log/out.txt` | per-checkpoint s_line and loss differences re-read from the F3 diagnostic logs | CE, seed 5, rate 0.02, k = 5–585 | dbg_a5_f3log | DF59 |
| `$SCRATCH/hn_logs/held/P2/debug/dbg_soap.py` | script rebuilding SOAP's step in float32 / float64 (no saved output) | CE, seed 5, θ_150 | P2 debug dbg_soap | DF58 |

## Our designs, fact DF62

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/held/OH1v5/code/debug_run{1,2}/` (item0_*.out, oh1v5_q.py) | per-tensor late q̂, block SEs, gains and branch verdicts from OH1 v4 arm-1 logs | CE seeds 5–7, MSE seeds 5, 6, steps 301–600 | oh1v5_item0_ce_debug, oh1v5_item0_mse_debug, oh1v5_item0_ce_debug_r24, oh1v5_item0_mse_debug_r24 | DF62 |

## Our designs, fact DF63 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_D4/onestep_r26/x_groups_k<k>.pt` | 8 group means of the gradient per tensor over D (1024, seed 31001, split 8 × 128) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 (repro_r22 states) | d4_onestep_ce_r26 | DF63 |
| `$SCRATCH/hn_logs/bso_D4/onestep_r26/perseq_k<k>.pt` | per-sequence losses (per the BENCH.f1 audit notes; arms × batches not stated in the fact) | as above | d4_onestep_ce_r26 | DF63 |
| `$SCRATCH/hn_logs/bso_D4/onestep_r26/results.json` (+ `provenance.txt`, node log `node/d4_onestep_ce_r26.log`) | per arm and tensor a, b, ĝ, jackknife gains, n, h; per state arm decreases on A (seed 31021), contrasts, rule outcome; no weights or optimizer state | as above | d4_onestep_ce_r26 | DF63; used again by DF64 (per-batch dGd, phi1, dec of A1–A3 and cstar.uGu_D: V, s_b, own-scale Φ₁) |
| `$SCRATCH/hn_logs/bso_D4/dump_u2/gain_k{150,300,500,550}.pt` | arrays of Φ_b(g) per state: names, c, c*, g_A0, xd_m, xd_b, Gmm, Y, C, 64 leave-one-batch-out and the one-block g*_I, per-batch and mean Φ₁ changes of A0 and A1; no weights (D4.u2; read by d4u2_split) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 (repro_r22 states; batches 41000–41063, D seed 31001) | d4u2_dump | DF63 (same numbers; replay with save; HEAD 6c28d53 to 7035dd9, d4_onestep.py md5 14a855ac) |
| `$SCRATCH/hn_logs/bso_D4/dump_u2/` other files: x_groups_k<k>.pt, perseq_k<k>.pt, results.json, provenance.txt (+ node log `node/d4u2_dump.log`) | second copies of the onestep_r26 products; results.json equal to it apart from paths, timing and the gain_dump record | as above | d4u2_dump | DF63 |
| `$SCRATCH/hn_logs/bso_D4/dump_m1u1/gain_k{150,300,500,550}.pt` | the dump_u2 gain arrays (equal to them) plus Gmx, h_c, n_raw, n_corr, trP_raw, trP, trSigma_full, trSigma_loo, xAxt, e_b, u_b, range_resid_xt, resid_x; no weights (D4.m1.u1; input of d4m1u1_split) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 (repro_r22 states; batches 41000–41063, D seed 31001) | d4m1u1_dump | DF63 (same numbers; replay with larger save; start commit 41718b07, d4_onestep.py md5 3e6387fd) |
| `$SCRATCH/hn_logs/bso_D4/dump_m1u1/` other files: x_groups_k<k>.pt, perseq_k<k>.pt, results.json, provenance.txt (+ node log `node/d4m1u1_dump.log`) | x_groups and perseq equal to onestep_r26's tensors; results.json equal to it apart from paths, timing, the gain_dump record and the added per-state targets M, tr_QC, tr_QSigma (no fact reads them) | as above | d4m1u1_dump | DF63 |
| `$SCRATCH/hn_logs/node/d4u2_split.log` | readings per state: best uniform gain g_u° with SE, one-block gain, A1 − A0 Φ₁ contrast, per-tensor gains and shares k_i, per-tensor maximiser of the batch-mean Φ₁ decrease (printed only; no file written) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 | d4u2_split | DF67 |

## Our designs, fact DF66 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_E9R/rounds/` (results.json, log.txt; node log `node/e9r_rounds.log`) | per-row e_r table (r = 1, 2, 6, 12, 50, 200) against the direct P_mu limit for SOAP's m, the Muon-arm right-hand side and buf alone, g_D, corner d; reference checks; no vectors | CE, seed 5, θ_150 and θ_500 (SOAP 0.025; Muon lr_M 0.04 aux 0.16) | e9r_rounds | DF66 |
| `$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16/state_?????.pt` | saved published-Muon training states every 10 steps (0–600): params, momentum_buffer, exp_avg, exp_avg_sq, adam_step (input of `bench/d1_scale.py` MUON_STATES and of e9r_rounds) | CE, seed 5, lr_M 0.04, aux 0.16 | (MF3's lrgrid_ce run) | MF3 (read by DF66) |

## Our designs, fact DF68 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_q1r1/s6/states/s6_r{0.025,0.03}_k{22,37,52,77,97}.pt` | 10 published-SOAP states at read calls: θ, SOAP's step, SOAP's optimizer state before the call, batch gradient, rate, TF32 flag, v recomputed in the current basis; replay equals F1c exactly | MSE, seed 6, rates 0.025 and 0.03, calls 22, 37, 52, 77, 97 | q1r1_s6_gpu | DF68 |
| `$SCRATCH/hn_logs/bso_q1r1/s6/corners/s6_r*_k*.pt` (7 files) | scaled steps per scored point, per-sequence S-set decreases and loss at θ (the pair bootstrap, not run, can be computed from them) | MSE, seed 6, rate 0.025 calls 22, 37, 52, 97; rate 0.03 calls 22, 52, 97 | q1r1_s6_gpu | DF68 |
| `$SCRATCH/hn_logs/bso_q1r1/s6/results.json` (+ run.log, provenance.txt) | per state: decreases a1, a, b, c, d, a_v, line scales, CG residuals, shares, root-test bands, inside-R reach points; `complete` false | as the corners | q1r1_s6_gpu | DF68 |
| `$SCRATCH/hn_logs/bso_q1r1u1/s6/corners/s6_r*_k*.pt` (3 files) | per-sequence decreases on S of a1, a, b, a_v at the states DF68's run did not score; completes the 10 states with DF68's 7 corner files | MSE, seed 6, rate 0.025 call 77; rate 0.03 calls 37, 77 | q1r1u1_s6_gpu | DF91 |
| `$SCRATCH/hn_logs/bso_q1r1u1/s6/split.json` (+ run.log, provenance.txt) | per state decreases and root-test bands; per call failing − fine δa1, h_P, h_info, h_scale with bootstrap SE | MSE, seed 6, rates 0.025/0.03, calls 22, 37, 52, 77, 97 | q1r1u1_s6_gpu | DF91 |
| `$SCRATCH/hn_logs/bso_q1r1/s7/states/s7_r{0.02,0.025}_k{22,37,52,77,97}.pt` | 10 published-SOAP states at read calls (contents as the seed 6 states); replay equals F1c exactly | MSE, seed 7, rates 0.02 and 0.025, calls 22, 37, 52, 77, 97 | q1r1_s7_gpu | DF99 |
| `$SCRATCH/hn_logs/bso_q1r1/s7/corners/s7_r*_k*.pt` (10 files) | scaled steps per scored point, per-sequence S-set decreases and loss at θ | as the states | q1r1_s7_gpu | DF99 |
| `$SCRATCH/hn_logs/bso_q1r1/s7/results.json` (+ run.log, provenance.txt) | per state decreases a1, a, b, c, d, a_v, line scales, CG residuals, shares, root-test bands; per call failing − fine differences with bootstrap SE; `complete` true | as the states | q1r1_s7_gpu | DF99 |
| `$SCRATCH/hn_logs/bso_LSORD/mse/` (`lsord_mse.pt`, `lsord_mse.json`) | per state (k60…k500) and direction (u_c, u1): per-batch scales per arm, raw η_jvp, caps (top), ρ̂, and per-sequence F decreases D; E1 values, set overlaps; reads the MSEgap_B states; no new parameter state | MSE, seed 5, k = 60, 100, 300, 500; batches 71000–71063, F seed 71900 | lsord_mse | DF69 (re-read by DF74) |
| `$SCRATCH/hn_logs/bso_LSORD/ce_r2/` (`lsord_ce.pt`, `lsord_ce.json`) | per state (k60, k100, k300), direction u_taken: per-batch scales per arm (jvp, L1–L8) under both caps and per-sequence F decreases; reads the BESTGAIN states_ce; no new parameter state | CE, seed 5, k = 60, 100 (arm 2), 300 (arm 1); 64 batches from seed 71000, F seed 71900 | lsord_ce_r2 | DF95 |
| `$SCRATCH/hn_logs/bso_RUNU1/mse/` (`runu1_mse.pt`, `runu1_mse.json`) | per state: order-2 line-model coefficients a1, a2, b11, b12, b22 per batch and over F on u1, with per-batch readings (tables in the json); reads MSEgap_B states and `bso_LSORD/mse/`; no new parameter state | MSE, seed 5, k = 60, 100, 300, 500; 64 batches from seed 71000, F seed 71900 | runu1 | DF96 |

## Our designs, fact DF72 (made 2026-12-14)
| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_P7i2/solve_k400_t6/` (solve.log, out/results.json, provenance.txt) | ê(L, r) readings at projection rounds r = 6, 20, 50, 200 for L = 0, 5, 10, 30, τ = 1e-6, with f_δ, CG residuals, line readings on set F; no ê(L) resolved at L > 0 | CE, seed 5, published SOAP 0.025, k = 400 | p7i2_solve_k400_t6 | DF72 |
| `$SCRATCH/hn_logs/bso_P7i2/solve_k400_t6/out/tensors/` | `d_k400.pt` (L = 0 solve d); per L = 0, 5, 10, 30: `p7i2_u6_*`, `p7i2_gbar6_*`, `p7i2_gbar200_*`, and `p7i2_dseqF_*_c{24,32}.pt` (file names; contents of dseqF not stated in the log); no state file | as above | p7i2_solve_k400_t6 | DF72 |
| `$SCRATCH/hn_logs/bso_P7i2.m1/dproj/` (solve.log, out/results.json, provenance.txt; out/tensors/ per L = 0, 5, 10, 30: `p7i2m1_gbardir_L*.pt`, `p7i2m1_ub_L*.pt`) | ê(L) with a direct projection, correction-solve checks; the projected right-hand side ḡ_dir and projected lagged solution u_b per lag; no state file | CE, seed 5, published SOAP 0.025, k = 400, τ = 1e-6 | p7i2m1_dproj | DF100 |

## Our designs, fact DF78 (made 2026-12-14)
| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_Mop/ce/out/` `directions_k{150,300,500,550}.pt` | per state: the directions of the operator classes (SOAP predictable operator, identity, diagonal, Kronecker, CG-4/16/64) at the DF8 states (keys not stated in the log) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 | mop_ce | DF78 |
| `$SCRATCH/hn_logs/bso_Mop/ce/out/` `perseq_k{150,300,500,550}.pt`, `results.json` (+ `../mop.log`, `../provenance_run.txt`) | per-sequence F-loss decreases per class and batch; per-state table, scales, cap-set counts, verdicts | as above | mop_ce | DF78 |

## Our designs, fact DF79 (made 2026-12-14)
| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2/` (grid_k60.json, grid_k100.json; + `../grid_ce_a2_wrap/`: grid.log, gridcheck.out, provenance) | one-scalar gain grid J̄(g) per state, per-batch η̂* and ρ̂₃₂, fits; reads the BESTGAIN states_ce/a2 states; reference for BGPRIOR part 1's arm-2 SCALE CHECK | CE, seed 5, OH1 v4 arm 2, k = 60, 100 | bgprior_grid_ce_a2 | DF79 |

## Our designs, fact DF81

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_MCOS/ce/` (results.json, table.txt) | per state: |m|, |m⁻|, |g_D|, |ĝ|, cos, S, c, σ², E, V, ρ_M, ρ_E, ρ_Q with jackknife SEs, Euclidean and step metric | CE, seed 5, published SOAP 0.025, k = 105, 150, 305, 500, 545, 585 | mcos_ce | DF81 |
| `$SCRATCH/hn_logs/bso_MCOS/ce/x_groups_k150.pt`, `x_groups_k500.pt` (md5 369f5b120cecc999b81a7f48bbace654, 154a2c9b8b5af8a160143f4ee25f7992) | D's 8 group means of the gradient (128 sequences each), in d4_onestep's x_groups layout; equal to D4's to max rel 6.51e-16 | CE, seed 5, rate 0.025, k = 150, 500 | mcos_ce | DF81 |

## Our designs, facts DF107 on

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_A4/ends/` | 26 endpoint runs, one json per run (arm, end, floor, held-out trajectory `hl`), provenance.txt, run.log: harness all switches off (6 runs), `bso.run_bso` unchanged (11), harness all switches on (9); plus the endsum keys | MSE 0.02/0.025 and CE 0.04, seeds 5-7, 600 steps; stall runs MSE (6, 0.03), (7, 0.025), (5, 0.05) | a4_ends_r2 | DF107 |
| `$SCRATCH/hn_logs/bso_A4/step/` | 9 step json files (per switch and call: step norms, cosine, published's F decrease, paired contrast with SE; v rotated against permuted at each refresh; replay difference, pool md5), provenance.txt, run.log; no weights or optimizer states saved | MSE 0.02/0.025 and CE 0.04, seeds 5-7; calls 1 (switch a), 2, 3, 5, 11, 12, 21, 22, …, 151, 152 | a4_step_r2 | DF117 |

## State files on disk: what each one holds (read from the files themselves)

Rows: every saved state file under the run folders above. Columns: path | contents (step and top-level keys; "weights only" = parameters, no optimizer state). In the D4 files `state` is SOAP's optimizer state; in the D6 and S5COMMON files `sopt` is SOAP's optimizer state and `gains` the shadow readings. The facts and rows above say which run made each file.

| path | contents |
|---|---|
| `$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/theta_150.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_A1s3_r1/state500/tensors/theta_500.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a1/state_k100.pt` | step 100; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a1/state_k300.pt` | step 300; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a1/state_k60.pt` | step 60; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2/state_k100.pt` | step 100; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2/state_k60.pt` | step 60; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_mse/state_k100.pt` | step 100; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_BESTGAIN/states_mse/state_k300.pt` | step 300; keys: k, seed, loss, names, shapes, b1, theta, xe, ye, xsep_hashes, n_xsep, hook_check, gain_rule, tens, window, step_log, arm, K, kstop, ref, ref_md5, code |
| `$SCRATCH/hn_logs/bso_D3/d3_states/res/state105/tensors/theta_105.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_D3/d3_states/res/state305/tensors/theta_305.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_D3/d3_states/res/state545/tensors/theta_545.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_D3/d3_states/res/state585/tensors/theta_585.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_D4/repro_r22/states/state_k150.pt` | step 150; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_r22/states/state_k300.pt` | step 300; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_r22/states/state_k500.pt` | step 500; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_r22/states/state_k550.pt` | step 550; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_mse_r1/states/state_k150.pt` | step 150; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_mse_r1/states/state_k300.pt` | step 300; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_mse_r1/states/state_k500.pt` | step 500; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D4/repro_mse_r1/states/state_k550.pt` | step 550; keys: k, names, theta, lr_call, batch_rows, batch_x_md5, batch_y_md5, gB, theta_next, state, held |
| `$SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states/state_k150.pt` | step 150; keys: k, theta, sopt, gains, names, seed, lr, K, smoke |
| `$SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states/state_k500.pt` | step 500; keys: k, theta, sopt, gains, names, seed, lr, K, smoke |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/state_k100.pt` | step 100; keys: k, seed, loss, names, shapes, theta, u1, uc, xe, ye, basis, chi, eta_star, eta, top, rho24, rho32, capped, rcap, kR, kR2, jsub, g_shadow |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/state_k300.pt` | step 300; keys: k, seed, loss, names, shapes, theta, u1, uc, xe, ye, basis, chi, eta_star, eta, top, rho24, rho32, capped, rcap, kR, kR2, jsub, g_shadow |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/state_k500.pt` | step 500; keys: k, seed, loss, names, shapes, theta, u1, uc, xe, ye, basis, chi, eta_star, eta, top, rho24, rho32, capped, rcap, kR, kR2, jsub, g_shadow |
| `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/state_k60.pt` | step 60; keys: k, seed, loss, names, shapes, theta, u1, uc, xe, ye, basis, chi, eta_star, eta, top, rho24, rho32, capped, rcap, kR, kR2, jsub, g_shadow |
| `$SCRATCH/hn_logs/bso_MSEgap_B/smoke_a2_s5_states/state_k10.pt` | step 10; keys: k, seed, loss, names, shapes, theta, u1, uc, xe, ye, basis, chi, eta_star, eta, top, rho24, rho32, capped, rcap, kR, kR2, jsub, g_shadow |
| `$SCRATCH/hn_logs/bso_MSEgap_B/smoke_a2_s5_states/state_k20.pt` | step 20; keys: k, seed, loss, names, shapes, theta, u1, uc, xe, ye, basis, chi, eta_star, eta, top, rho24, rho32, capped, rcap, kR, kR2, jsub, g_shadow |
| `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/state_k150.pt` | step 150; keys: k, theta, sopt, gains, names, seed, lr, K, smoke |
| `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/state_k300.pt` | step 300; keys: k, theta, sopt, gains, names, seed, lr, K, smoke |
| `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/state_k500.pt` | step 500; keys: k, theta, sopt, gains, names, seed, lr, K, smoke |
| `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/state_k550.pt` | step 550; keys: k, theta, sopt, gains, names, seed, lr, K, smoke |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay/tensors/theta_150.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay/tensors/theta_151.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay/tensors/theta_300.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay/tensors/theta_301.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay/tensors/theta_500.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay/tensors/theta_501.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay/tensors/theta_150.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay/tensors/theta_151.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay/tensors/theta_300.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay/tensors/theta_301.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay/tensors/theta_500.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay/tensors/theta_501.pt` | weights only (20 tensors) |
| `$SCRATCH/hn_logs/bso_q1r1/s6/states/s6_r{0.025,0.03}_k{22,37,52,77,97}.pt` (10 files) | keys: th, dS, pre (SOAP's optimizer state), gB, lr_call, tf32, v_ex, rate, k (from the saving code `bench/q1r1_parts.py`) |
| `$SCRATCH/hn_logs/bso_q1r1/s7/states/s7_r{0.02,0.025}_k{22,37,52,77,97}.pt` (10 files) | keys as the seed 6 q1r1 states (same saving code `bench/q1r1_parts.py`) |

## Planned: products of approved or pending contracts that have not run yet

Rows: one per product (or per group from one run label) that a contract will make. Columns as above; the last cell names the contract (file in `active/inbox/`, revision, task status when listed). When the run finishes, the knowledge expert turns the row into a made row with its fact id. A planned row is not a result: it says only what will exist, so a new contract that needs the same product reuses it or says what it lacks.

| path | what it will hold | loss, seed, rate, step(s) | run id | planned by |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s7_a1.json` (+ log, provenance) | per-step log: held-out loss every 10 steps, per-step η, ρ̂₂₄/ρ̂₃₂ pool and batch-only, bind flags, gain, flops; the 1024-pool checks; no state file | MSE, seed 7, OH1 v4 arm 1 (ppool), 600 steps | oh1v4mse_a1_s7 | planned: `2026-11-30_OH1v4-MSE-rev2.md` (OH1v4_MSE, approved) |
| `$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s7_a2.json` (+ log, provenance) | as above | MSE, seed 7, OH1 v4 arm 2 (g 0.1), 600 steps | oh1v4mse_a2_s7 | planned: OH1v4-MSE rev 2 |
| `$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s5_a3.json` (+ log, provenance) | as above | MSE, seed 5, OH1 v4 arm 3, 600 steps | oh1v4mse_a3_s5 | planned: OH1v4-MSE rev 2 |
| path not stated | one-step readings per state: dec_a, dec_b, gain, Z^A, Z^B four ways, cap-set counts per arm, per-sequence F losses; reads the d6_replay states | CE, seed 5, SOAP 0.025, k = 150, 500; 64 batches 61000–61063 | d6_onestep48_ce_s5 | planned: D6 rev 4.8 (no RUN line yet) |
| `$SCRATCH/hn_logs/bso_P7i2/solve_k400_t3/` | ê(L, τ = 3e-7) for L = 0, 5, 10 | as above | p7i2_solve_k400_t3 | planned: `2026-12-14_P7i2.md` (P7i2; theory, scoring p7i2_solve_k400_t6: τ = 3e-7 cannot resolve ê(L) unless the τ = 1e-6 leg is admitted) |
| `$SCRATCH/hn_logs/bso_D1/d1_ehat_r27/` | per-quarter c²_op for Muon and SOAP on block μ, Q_op, SE, CG residuals | CE; Muon at k = 150, 500; SOAP at θ_150, θ_500 (rate 0.025) | d1_ehat_r27 | planned: D1 rev 2.7 |
| `$SCRATCH/hn_logs/bso_BGKSTEP/ce_run/` | states at t = 10, 20, …, 100 per arm (θ, m⁻, SOAP basis, λ̂, ppool window, ĝ vector); per-step logs | CE, seed 5; arms A1 = OH1 v4 arm 2 (g 0.1), A2 = arm 1 (ppool), A3 greedy, A4 free-sign; 100 steps | bgkstep_ce_run | planned: `2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md` (BGKSTEP, pending audit) |
| `$SCRATCH/hn_logs/bso_BGKSTEP/ce_read/` | readout tables at t = 10…100 at the A1–A3 states | CE, seed 5; 8 batches 41000–41007, F 2048 seed 31021 | bgkstep_ce_read | planned: BGKSTEP rev 1 |
| `$SCRATCH/hn_logs/bso_BGKSTEP/{bgkstep_mse_a3a,bgkstep_mse_a3b,bgkstep_mse_a4}/` | A3 states at t = 10…100 and per-step rows; A4 trajectory and per-step logs (conditional) | MSE, seed 5, 100 steps | bgkstep_mse_a3a, _a3b, _a4 | planned: BGKSTEP rev 6 |
| `$SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a{1,2,3}/` | readout tables at each arm's states t = 10…100 | MSE, seed 5; 4 batches 41000–41003 | bgkstep_mse_read_a1, _a2, _a3 | planned: BGKSTEP rev 1 |
| `$SCRATCH/hn_logs/bso_BGPRIOR/align/` (summary.json, lineopt.json; + `../align_wrap/`: align.log, provenance) | per state α, SE(α), cos_G, fitted-direction and g = 0.1 / 0.5 / 1 losses and contrasts; per batch c_a, c_b, cond(H), scales, cap-set flags; line-optimum readout s_A, V | CE, seed 5, arm 1 k = 60, 100, 300, arm 2 k = 60, 100 (reads states_ce) | bgprior_align | DF82 |
| `$SCRATCH/hn_logs/bso_BGPRIOR/align_mse/` (summary.json, lineopt.json; + `../align_mse_wrap/`: align_mse.log, provenance) | per state α, SE(α), cos_G, fitted-direction and g = 0.1 / 0.5 / 1 losses and contrasts; per batch c_a, c_b, cond(H), scales, cap-set flags; line-optimum readout s_A, V | MSE, seed 5, arm 1 k = 100, 300 (reads states_mse) | bgprior_align_mse | DF97 |
| `$SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2/` (state_k100.pt, pools.pt, replay.json; + `../states_mse_a2_wrap/`: save.log, provenance) | saved state at k = 100 (keys as the BESTGAIN states) and the pools; replayed trajectory to k = 100; the saved step is cap-set (class U) | MSE, seed 5, OH1 v4 arm 2 (g 0.1), k = 100 | bgprior_replay_mse_a2 | DF108 |
| `$SCRATCH/hn_logs/bso_BGPRIOR/grid_mse_a2/` (grid_k100.json; + `../grid_mse_a2_wrap/`: grid.log, gridcheck.out, provenance) | one-scalar gain grid J̄(g) of the DF108 state (13 points), per-batch design scales and ρ̂₃₂, BG2 stand-in fit | MSE, seed 5, OH1 v4 arm 2 (g 0.1), k = 100 | bgprior_grid_mse_a2 | DF118 |
| paths not stated | tuned references per problem (SOAP and Adam 5 rates × 3 seeds, Muon grids), timing lines; scout one-step measurements at 2 states per problem | CIFAR-100 (CE), FineWeb-Edu (CE), KS_var (MSE); K = 1000 | not stated | planned: `2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md` (BENCH2, pending audit); the harness is installed as `bench/bench2.py`, its pins are made (F24) and its timing lines are made (F26); tuned references and scout measurements are not |
| `$SCRATCH/hn_logs/bso_q1r1/s5/` | states, corners and results.json as bso_q1r1/s6 (DF68) | MSE, seed 5 rates 0.02, 0.025, 0.04, 0.05; calls 22, 37, 52, 77, 97 | q1r1_s5_gpu | planned: `2026-12-13_q1.r1.md` v2 (q1.r1) |
| `$SCRATCH/hn_logs/bso_A4/switch/` | published + one switch and variant − one switch, one json per arm, and the share table | the three cells, seeds 5–7, 600 steps; stall runs published + x at MSE (seed 6, 0.03), (seed 7, 0.025), (seed 5, 0.05) | a4_switch | planned: `2026-12-14_0043_propose-next_active.md` (A4 rev 4, md5 ba68fee6) |

Not a product: the folder of the killed first `a4_smoke` launch was renamed from `$SCRATCH/hn_logs/bso_A4/smoke` to `$SCRATCH/hn_logs/bso_A4/smoke_killed_0232`, contents unchanged (job 20261214-044756_A4_followup_17c6). Older notes that name `bso_A4/smoke` mean this folder; a `bso_A4/smoke` made by a later launch holds different files.

## Made, no fact yet

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_D1/d1_repro_r27/` (results.json; `tensors/` empty) | replay check 150 → 160 at TF32 on with the pool md5 check: max\|diff\| 0, commit 875125a928; no saved state | CE, Muon lr_M 0.04, aux 0.16, seed 5 | d1_repro_r27 | none (scored check, owes no fact; cause recorded in KG2) |

## Our designs, fact DF80 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_D4/onestep_mse_r1/` x_groups_k<k>.pt, perseq_k<k>.pt, gain_k<k>.pt, results.json, provenance.txt | 8 group means of x on D; per-sequence F-loss arrays; the arm arrays (dump of the gain solve); per-state targets, contrasts and rule lines; no new parameter state (reads DF73's) | MSE, seed 5, published SOAP 0.015, k = 150, 300, 500, 550 | d4mse_onestep_s5 | DF80 |

## Our designs, fact DF83 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_q1m1/mse_s5_l0.01.json` | per-checkpoint uncapped line readings of published SOAP's step (rows: s_A, s_B, losses on sets A and B, |d|, edge_lin), held-out trajectory to step 105; no saved state | MSE, seed 5, published SOAP 0.01, steps 5, 15, …, 105 | q1m1_line_s5 | DF83 |

## Our designs, fact DF85 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_Tb/u1_mse/` (results.json; tensors/ d, u2, line_{d,mu,a,two}, F_seq_losses at k150 and k500) | slopes, GN and Hessian curvatures of Muon's step and group parts, per-aux-tensor parts, line optima, two-scale step; per-sequence F losses (tensor contents not opened for this row); no new parameter state | MSE, seed 5, Muon lr_M 0.04 / aux 0.08, states 150, 500 | tbu1_mse | DF85 |
| `$SCRATCH/hn_logs/bso_Tbu2/ce64/` (results.json, run.log, provenance.txt) | per solve (arms H and Hc, groups μ and a): CG α, β, residual norms and decrease for 1000 iterations, snapshots at k = 32–1000 (decrease, residuals, Ritz extremes, ρ50); no saved vectors or tensors | CE, seed 5, published Muon state 150 (Tb CE smoke replay), D 64 (seed 31001) | tb_u2_ce64 | DF86 |
| `$SCRATCH/hn_logs/bso_Tbu2/mse64/` (results.json, run.log, provenance.txt) | per solve (arm H, groups μ and a): CG α, β, residual norms and decrease for 1000 iterations, snapshots at k = 32–1000 (decrease, residuals, Ritz extremes, ρ50); no saved vectors or tensors | MSE, seed 5, published Muon state 150 (Tb MSE smoke replay), D 64 (seed 31001) | tb_u2_mse64 | DF90 |
| `$SCRATCH/hn_logs/bso_Tbu2/ce1024/` (results.json, run.log, provenance.txt) | per solve (arms H and Hc, groups μ and a): CG α, β, residual norms and decrease for 250 iterations, snapshots at k = 32–250 (decrease, residuals, Ritz extremes, ρ50); no saved vectors or tensors | CE, seed 5, published Muon state 150 (Tb CE smoke replay), D 1024 (seed 31001) | tb_u2_ce1024 | DF104 |

## Our designs, fact DF87 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/node/d4m1u1_split.log` | per state the six factors of g_u°/ḡ_I with jackknife SE, h/n, g_u° at c*, needed sets and changes of ln; also repeats d4u2_split's lines; no file written by the script | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 (reads dump_m1u1) | d4m1u1_split | DF87 |

## Our designs, fact DF88 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/out/states_A1/state_t{10,…,100}.pt`, `states_A2/…` | saved states of both arms every 10 steps; keys t, arm, seed, loss, names, shapes, theta, Q, mm, nu, mh, lam, m_weight (carried prior), u_taken, g, ghat, window, xe, ye, xsep_hashes, step | MSE, seed 5; A1 = OH1 v4 arm 2 (g 0.1), A2 = arm 1 (ppool); t = 10, 20, …, 100 | bgkstep_mse_a12 | DF88 |
| same `out/`: `steps_A{1,2}.json`, `heldseq_A{1,2}.pt`, `pools.pt`, `train_hashes.pt`, `manifest.json` | per-step g, η*, taken η, cap-set flag, ρ̂₃₂, α_t; held-out trajectory `hl` and diag rows; per-sequence held-out losses every 10 steps (512 sequences); pools and training hashes | as above, steps 1–100 | bgkstep_mse_a12 | DF88 |

## Our designs, fact DF89 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_E6S/ce/e6s_ce.json` | per state: N, signals, r0, rm, R_W, s′ per metric (M, P̃, I, M on half the G set) with SEs, per-batch and per-chunk terms, ĝ per tensor, per-tensor r for W = P̃; seeds; rule outcomes (no weights or gradients) | CE, seed 5, OH1 v4 arms 1 (k = 60, 100, 300) and 2 (k = 60, 100), BESTGAIN states | e6s_ce | DF89 |

## Our designs, fact DF94 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_E6S/mse/e6s_mse.json` | per state: the same table as DF89's CE file (N, signals, r0, rm, R_W, s′ per metric with SEs, per-batch and per-chunk terms, ĝ and per-tensor r; rule outcomes; no weights or gradients) | MSE, seed 5, OH1 v4 arm 1 (k = 100, 300), BESTGAIN states | e6s_mse | DF94 |

## Our designs, fact DF92 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_q1r1u2/s6/vectors/s6_r{0.025,0.03}_k*.pt` (7 files) | per state the right-hand sides b and the CG 250 iterates u for P6m, P∞m (m with the known null set removed by a direct solve) and g_D, float64, per tensor | MSE, seed 6, rate 0.025 calls 22, 37, 52, 97; rate 0.03 calls 22, 52, 97 (states of DF68) | q1r1u2_s6_gpu | DF92 |
| `$SCRATCH/hn_logs/bso_q1r1u2/s6/results.json` (+ run.log, provenance.txt) | per state and b: CG α, β, residuals at 64 and 250, quadrature κ and small-Ritz weights, ρ, δ6, projector SVD readings | as above | q1r1u2_s6_gpu | DF92 |

## Our designs, fact DF93 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_D4/own_mse_r1/` perseq_k{150,300,500,550}.pt, results.json, provenance.txt (+ node log `node/d4mse_own_s5.log`) | per-sequence F-loss arrays of A2, A3 at c* and at their own s_b (64 batches); per state the scales, r_lin at s_b, contrasts and rule lines; no parameter state, no step vectors (reads DF73's states and DF80's results.json) | MSE, seed 5, published SOAP 0.015, k = 150, 300, 500, 550 | d4mse_own_s5 | DF93 |

## Our designs, fact DF98 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_S5C/s5c_readout15_ce_s5/out/` results.json, perseq_k{150,300,500,550}.pt (+ `../readout.log`, `../provenance_readout.txt`) | per state and candidate (S, D3-gD, D4-A1, D4-A3, D6-a, D6-b; numerator halves): per-sequence arrays on F, dL_F, order-1 prediction, SE, scales, ρ̂ records, cap-set counts, pair results; no parameter state (reads DF8's states) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 | s5c_readout15_ce_s5 | DF98 |

## Our designs, fact DF101 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_q1r1u3/s6/replay_r0.025.pt`, `replay_r0.03.pt` | published-SOAP replays: per call the weights θ_{t−1} and batch gradient g_t (row t−1 of `theta` and `g`), calls 1–97; replay equals F1c at the gate points | MSE, seed 6, rates 0.025 and 0.03, calls 1–97 | q1r1u3_s6_gpu | DF101 |
| `$SCRATCH/hn_logs/bso_q1r1u3/s6/results.json` (+ log.txt) | per rate and call (22, 37, 52, 77, 97): s_p, s, the five factors, D̄ over q, k, v, o alone, d_t and null fraction by age, |N dS|/|dS|; per call the δ_f and end state | as above | q1r1u3_s6_gpu | DF101 |

## Our designs, fact DF102 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_Tb/u1_ce/` (results.json; tensors/ d, u2, line_{d,mu,a,two}, F_seq_losses at k150 and k500) | slopes, GN and Hessian curvatures of Muon's step and group parts, per-aux-tensor parts, line optima, two-scale step; per-sequence F losses (tensor contents not opened for this row); no new parameter state | CE, seed 5, Muon lr_M 0.04 / aux 0.16, states 150, 500 | tbu1_ce | DF102 |
| `$SCRATCH/hn_logs/bso_Tbm1/mse_r1/` (s150/, s500/: results.json and tensors g_B, d_lin, u_mu, u_a, v_mu, v_a, w_mu, line_*) | gradient of batch k+1, linear form of Muon's step, operator-on-D-gradient vectors u_x, block-solve vectors v_x (CG 250), Muon's rule on the D gradient w_mu, per-group kept fractions and Proposition 5.3 terms (tensor contents not opened for this row); no new parameter state | MSE, seed 5, Muon lr_M 0.04 / aux 0.08, states 150, 500 | tbm1_gpu2 | DF106 |

## Our designs, fact DF103 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_E9Ru1/mem/replay_soap.pt`, `replay_muon.pt` | per call t = 1..501: θ_{t−1} and g_t of the Muon block group (theta_mu, g_mu) and the batch (x, y); full θ before calls 101, 141, 151, 451, 491, 501; the optimizer's memory at k = 150, 500 (live_memory); replays equal the saved θ_150, θ_500 exactly | CE, seed 5; published SOAP 0.025 and published Muon lr_M 0.04, aux 0.16; calls 1..501 (TF32 on) | e9ru1_mem | DF103 |
| `$SCRATCH/hn_logs/bso_E9Ru1/mem/results.json` (+ log.txt) | per arm and state: s, the five factors, d_t and \|n_t\|/\|g_t\| by age, verification readings; no end state (complete = false) | CE, seed 5, k = 150, 500 | e9ru1_mem | DF103 |

## Our designs, fact DF105 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_BGPRIOR_u1/states_ce/a1/state_k<k>.pt` (+ replay.json; `../../states_ce_wrap/`: logs, provenance) | OH1 v4 arm-1 states: m-, nu, lambda^, v^, Q, u, g per tensor and diag(Q^T G Q) (as the log prints), saved as the BESTGAIN states; k = 59, 99, 299 are the steps before k = 60, 100, 300 | CE, seed 5, OH1 v4 arm 1, k = 59, 60, 99, 100, 299, 300 | bgpu1_replay | DF105 |
| `$SCRATCH/hn_logs/bso_BGPRIOR_u1/states_ce/a2/state_k<k>.pt` (+ replay.json) | as above, arm 2 | CE, seed 5, OH1 v4 arm 2 (g 0.1), k = 59, 60, 99, 100 | bgpu1_replay | DF105 |

## Our designs, fact DF109

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_MopD/ce/out/` `stats_k{150,300,500,550}.pt` | per state: the diagonal of G by tensor from set O (`D32`), from set L = 1024 sequences (`DL`) and from each half of L (`DL1`, `DL2`), sampled-output estimates; Kronecker factors and ranks per tensor from set O (`kron32`) and set L (`kronL`) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 (DF8 states) | mop_diag_ce | DF109 |
| `$SCRATCH/hn_logs/bso_MopD/ce/out/` `directions_k{150,300,500,550}.pt` | per state: calibration and scored directions of identity, diag-32, kron-32, diag-L, kron-L | as above | mop_diag_ce | DF109 |
| `$SCRATCH/hn_logs/bso_MopD/ce/out/` `perseq_k{150,300,500,550}.pt`, `results.json` (+ `../mop_diag.log`, `../provenance_ce.txt`) | per-sequence F losses and decreases per arm; per-state table, scales, cap-set counts, D records, outcome letters | as above | mop_diag_ce | DF109 |

## Our designs, fact DF110 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_D1/d1_scale_r27/results.json` | per state: η*_B, η*_m, η*_D with SE, s_A and its grid loss, Dn, N(η*_B), R readouts, ρ̂₃₂, cap-set flags, rule (1) record | CE, Muon lr_M 0.04, aux 0.16, seed 5, k = 100, 150, 300, 500, 540, 580 | d1_scale_r27 | DF110 |
| `$SCRATCH/hn_logs/bso_D1/d1_scale_r27/tensors/d_m_<k>.pt` | Muon's step d (k → k+1) and its momentum memory m, per tensor (no weights) | as above, six states | d1_scale_r27 | DF110 |

## Our designs, fact DF111 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_D6/d6_test_etaD_cpu/out/etad_test.json` | per state, batch and arm: η*_D, SE, r_η, cap flag, admission, outcome T1; reads the d6_replay states; no state file | CE, seed 5, published SOAP 0.025, k = 150, 500; 4 batches 61000–61003; D seed 63000; CPU | d6_test_etaD_cpu | DF111 |

## Our designs, fact DF112 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_q1r1u3m1/s6/results.json` (+ log.txt) | per rate and call (22, 37, 52, 77, 97): the factors L, S, Z, W of D̄, also \|g_t\|-weighted and over q, k, v, o; per step j = 1–96: \|u_j\|, rate, \|u_j\|/lr_j, cos with the previous step; no state file | MSE, seed 6, rates 0.025 and 0.03 | q1r1u3m1_s6_cpu | DF112 |

## Our designs, fact DF113 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_Tbm1/m1_r1/results.json` (+ run.log, provenance.txt) | per matrix tensor and pooled: q_x, q_u, q_w, q_e, the curve (q_i, s_i, h(s_i), cumulative shares of x, u, w), the two commutation residuals; no state or tensor file | MSE, Muon lr_M 0.04, aux 0.08, seed 5, states 500 and 150 | tbm1m1_dirs | DF113 |

## Our designs, fact DF114 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_Tbu2/mse1024/` (results.json, run.log, provenance.txt) | per solve (arm H, groups μ and a): CG α, β, residual norms and decrease for 250 iterations, snapshots at k = 32–250 (decrease, residuals, Ritz extremes, ρ50); no saved vectors or tensors | MSE, seed 5, published Muon state 150 (Tb MSE smoke replay), D 1024 (seed 31001) | tb_u2_mse1024 | DF114 |

## Our designs, fact DF115 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_BGPRIOR_u1/read/summary.json` (+ `../read_wrap/`: read.log, provenance) | per state: α, S, H₀, Q, H₀ˣ, Qˣ with SEs, N, C, R, K, c, cS, the split of ∇L_F·a_⊥, outcome, η, ρ̂₃₂; reads DF105's states; no state file | CE, seed 5, OH1 v4 arm 1 k = 60, 100, 300, arm 2 k = 60, 100 | bgpu1_read | DF115 |

## Our designs, fact DF116 (made 2026-12-14)

| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
|---|---|---|---|---|
| `$SCRATCH/hn_logs/bso_q1r1u3m1u1/s6/results.json` (+ log.txt) | per rate and call (22, 37, 52, 77, 97): M2, κ, N̄, D̄; M2 by null family (q/k, v/o, LayerNorm, mean) and B, D², H of q/k and v/o, whole and per layer; by age n_t^f/\|g_t\| and d_t; singular values of q, k, v, o over block norm; no state file | MSE, seed 6, rates 0.025 and 0.03 | q1r1u3m1u1_s6_cpu | DF116 |
