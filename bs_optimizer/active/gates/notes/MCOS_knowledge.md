# MCOS rev 1: knowledge audit (knowledge role, dispatcher fork, job 20261213-235657_MCOS_audit_903d)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 78f2379f771493a24b1d2fd4dc3eb61a
HEAD: 491832e
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Not touched: no step is taken and no cap is read.
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no theory result is claimed.
L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: the estimators need independent groups only.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: the reading is of the memory at a state.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole); F4, F5, F20, F22, F23, KG1, DF9, DF10, DF21; the results.json files of bso_D3/d3_onestep and bso_D4/onestep_r22; the R20 request and the 2331 proposal.
- The split MCOS computes (unbiased |ḡ|², one-batch noise energy, ρ) is held by no fact and no file I opened. The d3_onestep results keep u_norm, m.u, g_D.u, uGDu and cos(m, g_D), not |m| or |g_D|. So the run is new.
- Held already at one of the six states, and not cited: DF21 (bso_D4/onestep_r22, b3d866d, k = 150, published SOAP 0.025, the same D, seed 31001, TF32 off): |g_D| 0.1572, |m⁻| 0.07717, cos(m⁻, g_D) −0.1229, half-split error of g_D 0.3338 of |g_D − m⁻| = 0.1835. DF21 calls g_D "x" (the mean of the two D-half gradients, bench/d4_onestep.py L696–L698).
- F5 (pooled gain on SOAP's m, stand-in) and F4 (|m − ḡ|²/|ĝ − ḡ|² = 0.20, rate 0.02, step 105, no saved log) read the same memory by other measures.
- Products. repro_r22 state_k150 and state_k500 exist; both md5s in the contract match the files. No saved state at 105, 305, 545 or 585 holds exp_avg, so the replay is needed. D4 rev 2.6/2.7 plans x_groups at k = 150 and 500 (8 group means of the same D; ASSETS planned row).

## M1 (must). DF21 is missing, and the premise it contradicts is quoted
L19 says F22 and F20 hold the cosine only and repeats F22's "|m|, |g_D|, |ĝ| are not measured". L53 repeats F22's reading that a cosine near 0.05 fits |m| about 20 times |ḡ| if batch noise dominates. DF21 has |m⁻| = 0.07717 against |g_D| = 0.1572 at θ_150: the memory is about half the size of g_D, not 20 times it. (m = 0.9 m⁻ + 0.1 ĝ, so m itself is not in DF21; its size is not expected to differ by that factor.)
Fix: list DF21 with these numbers in R-H0b knowledge and in Lookups; drop or correct the "20 times" sentence; use |g_D| = 0.1572 as a second check at k = 150.

## M2 (must). The reading rule, against the held numbers (R-H0b+, R-H2)
L39 sets Q = |m|² − c²/S, the energy of m off ḡ, and L46–L47 decide on it. It leaves out the part of m − ḡ that lies along ḡ. When m has almost no projection on ḡ, that part is the largest one.
Derived here from DF21 (my arithmetic, one half split, so rough; not a fact): noise energy of g_D = (0.3338 × 0.18345)² = 0.0038; S about 0.021; σ² about 0.12; V = σ²/19 about 0.0063; |m⁻|² = 0.0060; m⁻·g_D = −0.0015.
- The contract's ratio on m⁻: ρ = V/Q about 1.1, which reads "noise".
- The whole gap: |m⁻ − ḡ|² = |m⁻|² − 2 m⁻·ḡ + S about 0.030, so the noise share of it is about 0.21, which is under the contract's own 0.25 line for "old gradients".
So on data already held the two measures order the design's next item in opposite ways, and the contract takes the one that drops the larger term. The run's m is after ĝ (cos 0.049, not −0.12), which does not change that m·ḡ is far below S.
Fix: print |m − ḡ|² (unbiased: |m|² − 2c + S) and either decide on V against it, or state from the theory why the along-ḡ part is neither noise nor old gradients. The theory auditor owns the rule's form. |m − ḡ|²/σ² then also compares with F4's 0.20, which should be cited.

## Row
R-H2: FAIL (M2: the ratio stated as deciding "noise or old gradients" covers only the part off ḡ).
R-H11: PASS. One seed, one loss, one trajectory, labelled preliminary.
R-H12: PASS. State paths and md5s are right; F = 1.51e8 flops agrees with FL1 and F1c (3.753e11 / (600 × 4.14)); outputs carry provenance.txt.
R-H14: PASS. First contract for R20.
R-H15: PASS. No new optimizer difference. The R20 bullet of knowledge/SUMMARY.md stays REQUESTED until this contract is approved, then becomes COVERED: MCOS.
R-S1: PASS. "Mode" is not used.
R-S2: PASS apart from M1 and M2; the counts are labelled a convention.
R-H0p on this row: PASS. No reading is called a theory result and no optimizer is treated as a bar.

## Wording (non-blocking)
W1. The run makes exp_avg and gB at 105, 305, 545 and 585, which no saved state has, and L59 says no states are saved. Saving them (small) would spare the next replay.
W2. D4's planned x_groups (8 groups of 128 from D) can be got from MCOS's 32 D groups if these are consecutive blocks; saving the group means lets the two share one product.
W3. After approval knowledge adds an ASSETS planned row for $SCRATCH/hn_logs/bso_MCOS/results.json.

## Owed by knowledge (F22's reading against DF21)
OWED: F22 rewrite its reading that a cosine near 0.05 needs |m| about 20 times |g| in the light of DF21's norms at state 150 | knowledge | none

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | F22 and F20 have the cosine only.
QUOTE: bs_optimizer/knowledge/facts/DF21.md | |x| 0.1572, |m⁻| 0.07717
QUOTE: bs_optimizer/knowledge/facts/F22.md | a cosine near 0.05 needs only $|m|\approx20|\bar g|$
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (M1, M2)

# MCOS rev 2: knowledge audit (knowledge role, dispatcher fork, job 20261214-000604_MCOS_audit_a1ad)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 c93864b76ea171639b2dd23ba42f8197
HEAD: 6d363c5
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Not touched: no step is taken and no cap is read.
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no theory result is claimed.
L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: the estimators need independent groups only.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: the reading is of the memory at a state.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole at the rev 1 audit; the rows added since); F4, F22, DF6, DF9, DF21, DF62, DF63, DF64; bso_D4/onestep_r26/results.json (norms, x_groups md5s).
- The split (unbiased |ḡ|², one-batch noise energy, noise share of |m − ḡ|², and that share in the step's metric) is held by no fact or file at the contract's six states. The run is new, and ρ_M, which decides, needs the 96 groups and the G products that nothing saved holds.
- Held and cited by the contract: F22 and F20 (cos), DF21 (norms at 150), F4, F5, DF6, DF9.
- Held and not cited (all made after the contract was written): run d4_onestep_ce_r26 [DF63, DF64]. It has |g_D| and |m⁻| at k = 150 and 500 (500: 0.09506, 0.08177, cos 0.0189), the x half-split and noise share of g_D, and the 8 D group means at k = 150, 300, 500, 550 (x_groups_k<k>.pt, ASSETS made row). See W1–W3.
- Products. repro_r22 state_k150 and state_k500: reused. 105, 305, 545, 585 have no saved exp_avg, so the replay is needed. D group means at 150 and 500: already made by D4, not "planned".

## The two blocking findings of the rev 1 audit
- M1 (DF21 missing, "20 times" quoted): met. R-H0b and Lookups give DF21's numbers, the sentence is corrected, and |g_D| and |m⁻| are checks at k = 150.
- M2 (the deciding ratio dropped the part of m − ḡ along ḡ): met. E = |m|² − 2c + S covers the whole error, ρ_M = V_M/E_M decides, ρ_Q is printed only, and E/σ² is set against F4's 0.20.

## Row
R-H0b+: PASS. The estimates are compared against held values (cos from F22, norms from DF21, E/σ² against F4).
R-H2: PASS. The stand-ins (G at order 2 on 256 sequences, P with ĝ, σ² at θ_k) are named; the reading is labelled as one.
R-H11: PASS. One seed, one loss, one trajectory, labelled preliminary.
R-H12: PASS. State paths and md5s were checked at the rev 1 audit and are unchanged; F = 1.51e8 flops agrees with FL1; outputs carry provenance.txt.
R-H14: PASS. First contract for R20.
R-H15: PASS. No new optimizer difference. The R20 bullet of knowledge/SUMMARY.md becomes COVERED: MCOS when this contract is approved.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. The thresholds are labelled a convention and the limit of the states is stated.
R-H0p on the whole contract: PASS on this row. No reading is called a theory result, no optimizer is treated as a bar, no option is closed.

## Wording (non-blocking; apply with the RUN-line note; no decision, arm or estimator changes)
W1. L29 and L73: D4's group means are made (`$SCRATCH/hn_logs/bso_D4/onestep_r26/x_groups_k150.pt` md5 7262183ee3a8a4cc641c490c42b3a945, `x_groups_k500.pt` md5 c28f7f31bbaf962c0ae452f7e4c45235). MCOS need not make them for D4; it should check that the mean of each four consecutive D groups equals D4's x_j at k = 150 and 500.
W2. L40: add at k = 500 the checks |g_D| = 0.09506 and |m⁻| = 0.08177 (results.json of onestep_r26).
W3. R-H0b knowledge and Lookups: cite DF63 and DF64 (run d4_onestep_ce_r26, code d4_onestep.py md5 29675253). DF62 (late propagation error q̂ of the memory filter on OH1 v4 logs) is a stand-in reading of the lag on design states, not on SOAP's.
W4. The run makes exp_avg and gB at 105, 305, 545 and 585; L73 saves no states. Saving those two (small) would spare the next replay.
W5. After approval knowledge adds an ASSETS planned row for $SCRATCH/hn_logs/bso_MCOS/results.json.

## Owed by knowledge (F22's reading against DF21)
OWED: F22 rewrite its reading that a cosine near 0.05 needs |m| about 20 times |g| in the light of DF21's norms at state 150 | knowledge | none

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | D4 rev 2.6/2.7 plans 8 group means of D at k = 150 and 500
QUOTE: bs_optimizer/knowledge/ASSETS.md | 8 group means of the gradient per tensor over D
QUOTE: bs_optimizer/knowledge/facts/DF63.md | cos(m⁻, x) −0.1229, 0.0082, 0.0189, 0.1053
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS

# MCOS: run outcome, mcos_smoke (knowledge role, dispatcher fork, job 20261214-030218_MCOS_fact_a5df)
A CPU code smoke of the contract's script on a tiny model (T = 8, V = 32, D = 16, 2 blocks, B = 4; states 15, 25, 35), not the bench model or the six states the contract reads. It exited 0 with MCOS OK and REPLAY rel 0 at k = 15 and 35 ($SCRATCH/hn_logs/node/mcos_smoke.log). Its cos and ρ values are not readings; no fact and no ASSETS row.
NOT-A-RESULT: mcos_smoke | CPU code smoke on a tiny model (D = 16; states 15, 25, 35); checks that the script and the replay run, measures nothing the contract reads

# MCOS: run outcome, mcos_ce (knowledge role, dispatcher fork, job 20261214-053502_MCOS_fact_98fe)
Archived as DF81 (knowledge/facts/DF81.md). F22 rewritten against the measured norms; the earlier version is in knowledge/history/.
DONE: F22 rewrite its reading that a cosine near 0.05 needs |m| about 20 times |g| in the light of DF21's norms at state 150 | bs_optimizer/knowledge/facts/F22.md:12
