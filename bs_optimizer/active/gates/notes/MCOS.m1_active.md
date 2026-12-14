## 2026-12-14: active audit of MCOS.m1 (job 20261214-055413_MCOS.m1_audit_b595)

Contract theory/inbox/MCOS.m1.md, contract_md5 80c684f5426d187738bde13ae21fa5dd, read whole. Active forked at HEAD b9e257f6.

**Recomputed** from $SCRATCH/hn_logs/bso_MCOS/ce/results.json (md5 cf4f5dce): every table value of L32-39 and the point-5 values reproduce (|l|/phi at 585 is 0.80, contract 0.79: rounding). E - (Q + (1-a)^2 S) = 0. Code bench/mcos.py: m includes call k+1's batch, weight about 0.1, as L30 says.

**VERDICT: BLOCK**

QUOTE: bs_optimizer/knowledge/facts/DF81.md | V ≈ |m|² says that m's energy is about what independent batch noise alone would give

R-H00: PASS. Decision, precision and effort are named; no run. L14 gives "not ordered" (MCOS) as the reason for not running, which holds whatever this note finds; the T1/T2 revive conditions carry the content.
- R-H0a: PASS. theory/THEORY.md §9 (L899) has no multi-step statement; the question is read from saved output.
- R-H0b: FAIL. knowledge/facts/DF81.md is the record of this run: the c, S, sigma^2, E/sigma^2, rho_Q table, the derived c/S, the reading "V about |m|^2: m lacks the current gradient", and Open (1) with theory's transport reading. Neither L18 nor L69 cites it, and L18 says no record splits the rise. knowledge/SUMMARY.md:123 also carries this question (REQUESTED R20), uncited. What the note adds to DF81: the factoring of the fall into S/sigma^2 and (1-a)^2.
- R-H0c: PASS. Not in closed/ as far as this role's reading goes.
- R-H5: FAIL (same cause: Lookups not accurate).
- R-H6: FAIL on two claims that L62-63 would merge into THEORY.md.
  (1) L22 and L63 call the measured lag Theorem 3.2's transport term. Theorem 3.2's T_{t-1} is the change of the gradient of the PRIOR's loss (residual = posterior mean, E-bar_{t-1}) over one step, and g-bar_t there is Psi^T E-bar_t / n, which also moves by learning. So "g(theta_i) - g(theta_k) is minus the sum of the transport terms" is not Theorem 3.2 for the run's true mean gradient. What holds is the fundamental theorem of calculus on the true mean loss (true Hessian along the steps taken). Fix: say that, and name Theorem 3.2's term only as the prior's counterpart.
  (2) L44 and L63: "does not account for it through the rate", "not proportional to the rate", "falls only because the gradient does". The note's own numbers give |l|/phi = 0.19, 0.19, 0.21 at k = 105, 150, 305 (phi falls 1.68 times, |l| 1.54 times): over the range where S/sigma^2 carries the whole fall, lag proportional to the rate and lag following |g| are not separated. The departure is at k >= 500 (0.36, 0.51, 0.79), where the lag falls SLOWER than the rate. |l| = (1-a)|g| with a near 0 is bookkeeping, not a cause. Fix: state both ranges.
- R-H8, R-H10, R-H13: N/A (no run).
- R-H14: PASS (first task on the miss).
- R-S2 (soft): the SE of a (L30, L32-39) is from S and c only and omits the realisation noise of m along g. From S's jackknife SE (u.Sigma.u = SE_S^2 96/(4S), sd_a^2 = S2 u.Sigma.u / S) it is about 0.033, 0.030, 0.031, 0.058, 0.070, 0.089. Then a_past = 0.03 +- 0.06 at k = 500 is not resolved; the positive past share (L45) is seen at 545 (about 2 SE) and 585 (about 4 SE). The same noise is at most about 3% of (1-a)^2 S, so the split of L42-43 stands; L63's "second term the transport term" should still say it is an estimate that holds that noise. L44's |l| is the along-g part only, a lower bound at k >= 500 (L51).
- R-S3: PASS.

Required fixes: (1) cite DF81 and SUMMARY.md:123 in the Needed? block and Lookups and state what is new; (2) correct the Theorem 3.2 attribution in L22, L47 and the merge text; (3) restate the rate claim by range in L44 and L63.

## 2026-12-14: active audit of MCOS.m1, revised version (job 20261214-061505_MCOS.m1_audit_1cb1)

Contract theory/inbox/MCOS.m1.md, contract_md5 1e224e94cb3e5856a0b5642919d7970e, read whole, with its diff from 80c684f5. HEAD 1f2d4d5c.

**Recomputed** from $SCRATCH/hn_logs/bso_MCOS/ce/results.json (md5 cf4f5dce): the table, |l|, |l|/phi (0.194, 0.187, 0.211, 0.364, 0.513, 0.797), the point-5 values and E - (Q + (1-a)^2 S) = 0 reproduce. The new cited lines (DF81 L13, 29, 34, 37; SUMMARY.md L123; THEORY.md L248, L900) hold what they are cited for.

**My three required fixes**
1. DF81 and SUMMARY.md:123 are cited in R-H0b and Lookups, and what is new is stated. Done.
2. The lag is now stated by the fundamental theorem of calculus on the true mean loss, with Theorem 3.2's term named only as the prior's counterpart (also in the merge text). Done.
3. The rate reading is stated by range, neither supported nor rejected, in point 3, point 6 and the merge text. Done.

**Rows:** R-H00 PASS (decision, precision, effort; no run; the precision is met, 16.5 against 3.6). R-H0a, R-H0b, R-H0c PASS. R-H5 PASS. R-H6 PASS. R-H8, R-H10, R-H13 N/A (no run). R-H14 PASS. R-S3 PASS.

**Not required**
- Point 3 says S has no recorded SE. It has: results.json euclid SE S at each state (7.8e-4 at k = 105 to 1.35e-4 at k = 585), and the note's own table header uses it for the SE of a. The reading "weakly resolved at k >= 500" does not change.
- MCOS.u1's limit is not taken: with m's batch noise along g (sd(a) 0.058 at k = 500) the past share 0.03 there is not resolved in sign, so point 4's "from k = 500" holds only from 545; the factor 60 at k = 585 is rough (about 35%). The merge text prints no value of a, so nothing wrong is merged.
- Limits: the off-g lag bound "a twentieth at 105-305" is about a twelfth in energy at 305 on the note's own scale of 0.15.
- The age-by-age measurement is a hold (T1, T2); its closed/INDEX.md line is the closed role's.

QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | Whether the lag goes with the rate is not decided.
QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | Theorem 3.2's transport term is the prior's counterpart

**VERDICT: PASS**
