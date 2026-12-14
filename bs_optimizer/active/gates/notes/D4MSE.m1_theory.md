# D4MSE.m1: theory audit (dispatcher fork of the theory expert, job 20261214-054559_D4MSE.m1_audit_5a14, HEAD b8c110a1)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md, contract_md5 9ad6de850aa8ac8ae1698893185e4ff1 (md5sum checked). No signature line: the verdict goes in the job's record.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md | the question is about the two gain vectors as formed, not about the jointly best (gain, scale)

RULINGS (BEST_STEP §0-§1, §8): no damping, radius, fraction or trust level as an input; no partial sum as a result; nothing about more than one step or the final loss. Obeyed: Phi_1 is named a truncation, the comparison is one step at fixed states, r_lin is named linearised, the last line claims nothing about training, the best step or R.

## R-H0p: premise check, whole contract (PASS)
- Objects claimed: two predictable-form memory gains (oracle readings on D) as stepped on published SOAP's operator; s_b as the corollary's line scale of the batch steps (order 1); real loss on A as the reading. No option treats the cap as a choice; a step with r_lin(s_b) >= 1 is "left R or unclassified" and counted; no reference is a bar; no kernel mode or trust level.
- A3's gains: Theorem 4.9(5) gives g*_{G~,c} proportional to 1/c, so at s_b,A3 they are not the weighted target for the step taken (s_b,A3/c* = 0.93, 0.86, 0.73, 0.56). The contract says this (L23) and asks only about the vectors as formed; the pooled gain has no scale in it. Checked size on D (saved gain arrays, CPU read only, full-data gains through the arrays' Gram form; in-sample oracle, Phi_1, not a design's estimator): with step length and per-tensor gains chosen together, Phi_1 at k = 150, 300, 500, 550 is -0.833, -0.359, -0.0903, -0.0273 (A3s -0.722, -0.336, -0.0770, -0.0237); with step length and one pooled gain together -0.738, -0.296, -0.0780, -0.0207 (A2s -0.671, -0.280, -0.0743, -0.0177). So A3s is 7-15% short of its form's joint optimum and A2s 5-15% short of its own: the limitation is not one-sided. No contract change.

## Answerable by the theory (R-H0a): PARTLY_ANSWERED (PASS)
THEORY L518-L528 gives s_b = c_u/(1+V) and Phi_1 at it, which is arithmetic on saved records (the contract's table; recomputed here, all entries agree). The real loss at s_b (order above 1) is not given by any statement, and the contract measures that.

## Theory-to-code (R-H1, R-H1b: PASS)
- Arms: bench/d4_onestep.py forms d = -s((1-g_i) G~+m- + g_i G~+x^_b) per tensor with g = the leave-one-out g*_I (A2) and the coupled solve over c* (A3), and saves that g per batch: the contract's d_b(s) with results.json's `g`.
- Scale: the code stores phi1 = xd + dGd/2 at c*, so xd = phi1 - dGd/2 and the multiplier on c* is -mean xd / mean dGd: the corollary's s_b = L/Q with gains held fixed. r_lin is homogeneous in the step at fixed theta.
- Set A independent of D; s_b is read on D. The check (Method 4) is an identity on saved decreases.

## Other rows
R-H00 PASS (the next design's gain target; D4MSE undecided at a common scale; one small replay-free run). R-H2 PASS. R-H2a PASS: the SE proxy is labelled unproved and a state where the two readings differ is indeterminate; the band rule is rightly not applied, the claim being conditional on the realised s_b. R-H2b PASS: the P7 miss is first traced to the stand-in (common scale), which this tests. R-H3 PASS. R-H6 PASS (constants disclosed). R-H7 PASS. R-H8 PASS (numbers, marked as fact-based; flops and wall given: 4 x 64 x 4 loss passes of 32 F = 32768 F). R-H11 PASS (L88). R-H14 PASS. R-S1, R-S2 PASS.

## Wording, not blocking (for the code and the readout)
- W1, L40: the parent's rule subtracted bias_jk from z' (z'_c); this rule names the SE proxy but not the bias term. The parent's bias_jk was -0.00089, -0.00044, 0.00025 against SE(z') 0.017, 0.0083, 0.0015 at k = 300, 500, 550 (at most 17% of the SE). Print z' with the c* bias_jk subtracted beside the reading, and read a state where the two differ as indeterminate; the same for the 1e-4 floor (THEORY §8(d)).
- W2, L59-L60: the record of either branch should say that A3s carries the gains solved for c*, not g*_{G~,s} at its own scale, and that the weighted gain is a labelled design choice, not the theory's step (owner; THEORY, "Use in a design").

## Prediction (theory, before the run)
- Exact (identity): Phi_1 on D at s_b reproduces the table and each arm's Phi_1 decrease there is at least that at c*. No real-loss inequality follows from it.
- Fact-based guesses, not theory (at c* the real loss and Phi_1 agreed in order at k = 150, 300, 500): T1 A2s's real decrease resolves at k = 300, 500, 550 (85%); T2 A3s - A2s > 0 at k = 300 (85%) and k = 550 (70%), and below 0.2 of A2s's decrease at k = 500 (80%); T3 rule outcome undecided (65%), "not ahead" at >= 2 states (15%), "5W ahead" at >= 2 states (20%).

R-H0a: PARTLY_ANSWERED
VERDICT: PASS
ROW: PASS

## Scores
SCORED: d4mse_own_smoke_cpu | contract L68 and L58 smoke (check 4, an altered dec stops, s_b two ways, Phi_1 at s_b below c*); no prediction names this label | exit 0, SMOKE OK, D4OWN OK; tiny check reproduces at 2 of 2 states, both negative tests exit 2, s_b agrees to 5e-16, Phi_1 at s_b below c* ($SCRATCH/hn_logs/node/d4mse_own_smoke_cpu.log L22-L24, L55-L61, L82) | held | check | tiny model, CPU; no P1-P6 or T1-T3 is scored from it
SCORED: d4mse_own_s5 | contract P1-P4, P6 (L51-L56); this note's identity prediction and T1-T3 | P1: A2, A3 at c* reproduce D4MSE's per-batch decreases at 4/4 states (max rel 1.3e-11). P2: A2s at k=500 0.0688 (SE 0.0035), resolved. P3: A2s at k=300 0.276 (SE 0.008). P4, T2: A3s - A2s = 0.0629, 0.0054, 0.0056 at k=300, 500, 550, 0.0054 below 0.2 x 0.0688. P6, T3: rule outcome undecided, 0 '5W ahead' and 0 'not ahead' of 3. T1: A2s resolves at k=300, 500, 550. Identity: Phi_1 on D at s_b equals the contract's table and is below Phi_1 at c* for both arms at 4/4 states ($SCRATCH/hn_logs/node/d4mse_own_s5.log L23-L29, L38-L69) | held | 1 seed (5), squared error, preliminary; conditional on D; k=150 is cap-set with 31 (A2s) and 64 (A3s) of 64 batches left R or unclassified
SCORED: d4mse_own_s5 | contract P5 (L55): k=300 indeterminate, k=500 'not ahead', k=550 '5W ahead' | k=300 indeterminate (held); k=500 indeterminate: z' = -0.0084, SE 0.0029 gives 'not ahead', SE with Var_jk at c* 0.0093 gives indeterminate; k=550 indeterminate: z' = 0.00163, SE 0.00090 (1.8 SE) ($SCRATCH/hn_logs/node/d4mse_own_s5.log L47, L57, L67) | missed | cause readout: fact-based guesses (60%, 40%), not theory; k=500's side is set by the unproved D-draw proxy of the SE and k=550 is short of 2 SE on A. This note's W1 (subtract c*'s bias_jk from z') is not printed by the script; by hand with -0.00089, -0.00044, 0.00025 no state's verdict changes
MISS-ROUTED: d4mse_own_s5 | no task: P5 are single-state probability guesses and no theory statement predicts the side; the undecided overall outcome was itself predicted (P6, T3 held). The contrast A3 - A2 at own scales stays open and goes into the D4 gap entry with what would settle it (more states or a larger D), as the contract states (L61)
