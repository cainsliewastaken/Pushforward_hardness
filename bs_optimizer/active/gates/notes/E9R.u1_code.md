# E9R.u1: code review (dispatcher fork of the code expert, job 20261214-031146_E9R.u1_code_review_ba97, HEAD bb4cce6)
Reviewed: held/E9R.u1/code_r01/ (MD5SUMS md5 f1da78d593c26ff1c8b0d4dee9dc1ba8; e9ru1_mem.py md5 b788ab5c4a49ce05f070c4e632a89a90, `md5sum -c` OK). Contract: bs_optimizer/theory/inbox/E9R.u1.md, md5 7b1521196bc33240d55b27c57a2fd072 (checked; the script cites it).

## RULINGS (best_step/BEST_STEP.md) touched
No damping, radius or fraction as an input of a step; no partial sum as a result; nothing about more than one step is proved. Obeyed: the script computes no step, series, R or loss change. It splits one linear functional (the null share of a memory) along two replayed trajectories and prints it as a measurement.

VERDICT: PASS (no must finding; three non-blocking notes)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | The removed part is entirely the rotation of the null directions since each past gradient was taken.

## Theory-to-code trace (R-H1)
- Weights c_t: SOAP 0.1*0.9^(k+1-t), c_1 = 0; Muon 0.9025*0.05*0.95^(k-t), c_{k+1} = 0.0975 (`weights`). SOAP: soap.py (md5 d90c23e2) stores exp_avg in the current basis and, at every update_preconditioner, projects it back, refreshes Q and projects again (L274, L307), so in weight coordinates it is a plain EMA of raw gradients; the first call is skipped. Muon: buf.lerp(g, 0.05), then g.lerp(buf, 0.95), as the contract states. Verification 2 tests both against saved memories; the smoke gives 3e-6 (SOAP) and 1.2e-7 (Muon) against the replay's own state.
- Rows: theta_mu row t-1 is theta_{t-1}, theta_full_before_call[k+1] is theta_k (asserted equal to row k). a = c @ G, p = the first k terms.
- N_theta = v - Limit(theta)(v); Limit, lin_proj, make_project are taken by ast from e9r_rounds.py (36cef7cb) and d1_scale.py (ac3bb8cf), both equal to the repo files.
- Factors Dbar, Gamma, C_n, 1/C_g, lambda, s = |N p|/|a|, d_t over q,k,v,o with |theta_k| in the denominator: as the identity. Product against s is checked to 1e-10, and the five log differences against the gap to 1e-9.
- Replays: SOAP loop as a1late.py replay() L401-L426 (same rate schedule, betas, frequency 10, pool of 600); Muon loop as d1_scale.py replay() from state_00000 (md5 pinned, no optimizer state), rate via muon_set_lr with K = 600, TF32 on; g_t is copied before opt.step().
- Verification 1-5 and the end states: V1 halts before any factor; any V2-V5 failure halts with no end state; classes at +-0.1, carry at delta/gap > 1/2, order d, e, f, a/b/c, as the Stop condition.
- PREDICT keys E9RU1_REPRO_MAX, E9RU1_LAMBDA_MU_150/_500, E9RU1_DLND_150/_500 match the contract's metric names; smoke keys carry SMOKE_.

## Real-mode paths the smoke does not run
Checked on the login node CPU (read only, md5s verified): theta_150/500, m.pt, and D1's states 150/500 have the keys and shapes the V1 and V2 comparisons index, and the state metadata the asserts require. V3: the unrounded E9R shares (0.102026, 0.031550, 0.093202, 0.023456) are within 0.19% of the contract's reference values, inside the 1% tolerance. Tokens are in [0, 254], so the int16 batch copy is exact.

## Run
The staged smoke (held/E9R.u1/smoke_r02.log) ends SMOKE_E9RU1 OK in 191 s for 61 calls; its solves take about 3.5 s per block pair and 12 are needed in real mode too, so 501 calls fit well inside 12 min. RUN line: cwd bench after the install map, output bso_E9Ru1/mem does not exist (and an existing folder is refused), YLOSS/YSEED/YDEV as the script requires. bench/e9ru1_mem.py does not exist yet, so the install overwrites nothing.

## Non-blocking notes
1. Whether the replays reach the saved states within 1e-5 is not testable on CPU; if not, the run halts at V1 and no number is read.
2. The run leaves replay_soap.pt and replay_muon.pt (per-call theta and g_t of mu, a few hundred MB each); the knowledge role should list them in ASSETS.md.
3. The PREDICT lines are in the contract file (theory/inbox/E9R.u1.md); node/predict_score.py reads only active/gates/notes/<ID>_theory.md, and no E9R.u1_theory.md exists at bb4cce6. Without such a note the run is not scored by script and theory must score it before the next run. Not part of this diff.

## Re-sign after BENCH.f4 changed bench/e9ru1_mem.py (dispatcher fork of the code expert, job 20261214-054106_E9R.u1_followup_a010, HEAD 02761ead)
Reviewed: bs_optimizer/bench/e9ru1_mem.py md5 efa25aa213de0d5af41c102b9791fa68 against the signed b788ab5c4a49ce05f070c4e632a89a90 (commit 7c8c9e8c). One line of 506 differs, L33: the PINS entry for d1_scale.py goes from ac3bb8cf to 850e0f11951bdf1ad85d67ac25e2d13d, which is bench/d1_scale.py at HEAD (D1 code_r02, commit 611c8b87).

The pin admits a changed d1_scale.py, so the code taken from it was compared. e9ru1_mem takes by ast lin_proj, _sylv, make_project, mask, to64 and POOL_MD5, MUON_DIR, MUON_STATES, SOAP_FILES, ARM, K_RUN, and nothing else from that file. ast.dump of these 11 nodes is equal, in the same order, between 7c8c9e8c and HEAD (login node CPU, shifter). The D1 rev 2.9 additions (CUT, TOL_PROJ, ProjectorResidual, pair_columns, cell, DirectProj, the readout2_state and main changes) are not in the extract lists and are not executed. e9r_rounds.py still matches its pin 36cef7cb9dc64849226f6f9b4e9ee940. yardstick_seq.py, bso.py and the contract (md5 7b1521196bc33240d55b27c57a2fd072) are unchanged since the install.

Every path of the signed runs (smoke and real) computes as before. The only differences in output are the recorded md5s of e9ru1_mem.py and bench/d1_scale.py, and traceback line numbers inside the extracted functions.

RESIGN: PASS efa25aa213de0d5af41c102b9791fa68
