# BGPRIOR.u2: knowledge audit (knowledge role, dispatcher fork, job 20261214-111112_BGPRIOR.u2_audit_af35, HEAD 8422e1ed)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u2.md md5 cdbc12613fcd44261888fa627ec9aae6
DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error, and whether it is the part BGPRIOR.u1 names on cross-entropy

## RULINGS (best_step/BEST_STEP.md)
- §1 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: nothing is set; the order-1 terms are a stated truncation and the remainder is one of the terms read.
- §8 "Anything about more than one step or about the final loss." Obeyed: one previous step per state; no claim about training.

## First item, R-H0b
Read: knowledge/INDEX.md, ASSETS.md, SUMMARY.md; DF97, DF82, DF4, DF88, DF69, DF74; records/facts/bgprior_align_mse.json; res[0].info.steps_log of bso_OH1_v4_{mse,ce}/*_s5_a1.json; bso_BGKSTEP/bgkstep_mse_a12/out/steps_A2.json; node/done.txt for BGPRIOR.u1.
- H0, Q, H0x, Qx at step k-1 and the split of S on F are not measured: no fact or step record holds them. steps_log has eta, eta*, cap flag and rho-hat only. PASS.
- Products: the states at k-1 (99, 299) are saved nowhere (BESTGAIN states_mse and the BGKSTEP states hold step k only, or t = 10, 20, ..., 100); they are made here, and the states at k are remade as the check against ASSETS.md (state_k100, state_k300). BGPRIOR.u1's replay (done.txt exit=0) holds CE states only. BGPRIOR part 3 is arm 2. No second run makes these products. PASS.
- One related saved reading is not cited (W1).

R-H0b: PASS

## Row
R-H0b+: PASS. The table (L24-L30) agrees with the step records: eta, eta*, capped, eta/eta*, eta/rho32; steps 50-99 capped 0.88. The reproduction target is DF97's alpha (51.325, 1.33397). The md5s of mse_s5_a1.json, align_mse/summary.json and the two BESTGAIN states agree with the files.
R-H2: PASS. The cap is called an estimate of R's edge and the curvature terms a truncation.
R-H11: PASS. Done means labels the fact 1 seed (5), MSE, preliminary; DF97 and DF82 are labelled. DF4 carries no label in Lookups (it is a 1-seed replay).
R-H12: PASS. Done means names output paths, md5s and code commit.
R-H14: PASS. New task on a difference DF97 left open; no return move.
R-H15: PASS. records/facts/bgprior_align_mse.json difference 1 is opened as this task; knowledge/SUMMARY.md carries the bullet.
R-S1: PASS with W2.
R-S2: PASS. One previous step, two states, one seed; no training run; later states, arm 2 and end loss are listed as not read.

## Non-blocking
W1. bso_BGKSTEP/bgkstep_mse_a12/out/steps_A2.json (md5 36b5528a0b64e4f39ea703e7e4dcfa81; DF88's run, which replays this arm to 1e-15) holds alpha_t at k = 100 = 63.000 on that state's 32 xsep sequences (bench/bgk_run.py L376-L378). By the contract's identity this is the end slope of step 99 on another 32-sequence set, S_x = -eta alpha_t/(1-eta), about -0.578, beside -0.4712 on F. It does not split into N, C, R, K, so the task stands. The fact should set it beside S at k = 100 and L35-L36 and L91 should name it.
W2. The remainder term is named R, the symbol for the region of convergence (same as BGPRIOR.u1 W2); rename it.
W3. DF69 and DF74 (1 seed) read order-2 against order-1 line scales at OH1 v4 MSE states k = 100, 300 (the step at k, not k-1). They bear on the BGPU2_R_N prediction and are not cited.
W4. L36 cites DF97.md L10, which holds the k = 100 row only; k = 300 is L11.

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | BESTGAIN's MSE states hold step k only, not k−1
QUOTE: bs_optimizer/knowledge/facts/DF97.md | | a1 k100 | 51.325 | 1.53 | 0.2115 | 0.0159693 | 0 of 8 |
ROW: PASS
VERDICT: PASS
