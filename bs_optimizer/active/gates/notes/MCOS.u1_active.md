## 2026-12-14: active audit of MCOS.u1 (job 20261214-060100_MCOS.u1_audit_407a)

Contract theory/inbox/MCOS.u1.md, contract_md5 1516af3daf3621dc2e94494007b593b3, read whole. Active forked at HEAD 023ae250.

**Checked.** records/facts/mcos_ce.json difference 1 ("opened": MCOS.u1) asks the question of MCOS.m1 (md5 80c684f5..), which was drafted first: the duplicate holds. Cited lines MCOS.m1:42-45, :51 and DF81.md:37 are right; THEORY.md:899 is the Theorem 7.1 line, the multi-step line is :900. The sd values of L31 reproduce from V, S, r_eff. The per-state (E, S, c, SE) lines were read in $SCRATCH/hn_logs/node/mcos_ce.log.

**VERDICT: BLOCK** (1 must). The closing as a duplicate is sound; the added limit is not.

M1 (R-H6, R-S2). L31 says the noise of m along g is not in the saved output, takes it as V/r_eff (the average direction), and on that scale calls the late positive past share unresolved and the factor 60 "not resolved as a number" (L32-L35: item 4 "should be read as unresolved", to go into MCOS.m1's merge text). The saved output does give it, to first order: with S's jackknife SE, u.Sigma.u = SE_S^2 n/(4S), so sd_a^2 = S2 SE_S^2 n/(4 S^2), n = 96, S2 = 0.05263 (it also holds the noise-noise term of Var S, so it errs large). That gives sd_a = 0.033, 0.030, 0.031, 0.058, 0.070, 0.089 at k = 105..585, not 0.05..0.21. Then a_past = (a-0.1)/0.9 is +0.16 at k = 545 (2.0 sd from 0, 3.2 from -0.09) and +0.43 at 585 (4.3 sd from 0, 5.2 from -0.09); only k = 500 (+0.03, 0.4 sd from 0) is unresolved from zero. At 585 (1-a)^2 = 0.27 is known to about 35% (1 sd), so the factor 60 is rough, not unresolved. The same three audits of MCOS.m1 (active, closed note's W2 pointing here, knowledge W1) have this: active and knowledge computed these values. Also L33: the lag along g is computed as (1-a)^2 S/sigma^2 from a and S; its uncertainty is that of a, not of a difference of E/sigma^2 and the noise share.
Fix: drop the limit section, or restate it with the SE_S-based sd: positive past share seen at 545 (about 2 sd) and 585 (about 4 sd), not at 500; factor 60 rough.

R-H00: PASS. R-H0a-c: PASS (DF81 and THEORY cited; line number above, soft). R-H5: PASS. R-H6: FAIL (M1). R-H8, R-H10, R-H13: N/A (no run). R-H14: PASS. R-S3: PASS.

QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The noise of $m$ along $\bar g$ is not in `results.json`.

## 2026-12-14: active audit of MCOS.u1, revised version (job 20261214-063458_MCOS.u1_audit_24b7)

Contract theory/inbox/MCOS.u1.md, contract_md5 7b6e97a70d3a35b8d03c25058d8d333a, read whole, with its diff from 1516af3d. HEAD 9c0084cb.

**Recomputed** from $SCRATCH/hn_logs/bso_MCOS/ce/results.json (md5 cf4f5dce): sd(a) = 0.033, 0.030, 0.031, 0.058, 0.070, 0.089; (a-0.1)/sd = -2.45, -2.35, -2.61, 0.43, 2.01, 4.29; with the SE from estimating g in quadrature the last two are 1.88 and 3.59; 2 sd(a)/|1-a| = 0.067, 0.061, 0.063, 0.132, 0.184, 0.347. All as printed. The formula follows from var S = 4 g'Cg/n to first order and var of m's noise along g = S2 g'Cg/|g|^2. L41 is right: MCOS.m1 L44 says S has no recorded SE and results.json holds one.

**My M1** (the noise scale of a, and the two "unresolved" readings): fixed. The limit now uses the SE_S-based sd, reads the positive past share as seen at 585, marginal at 545 and not at 500, and the factor 60 as rough and resolved.

**Cited lines** checked against MCOS.m1 md5 1e224e94 (L42, 43, 44, 45, 51) and THEORY.md (L9, L248).

**Rows:** R-H00 PASS (yes or no on a separate measurement or design change; nothing run). R-H0a, R-H0b, R-H0c PASS. R-H5 PASS. R-H6 PASS. R-H8, R-H10, R-H13 N/A (no run). R-H14 PASS. R-S3 PASS. The duplicate holds: records/facts/mcos_ce.json difference 1 is MCOS.m1's question.

**Not required** (nothing is merged from these lines)
- L26 "The lag is not proportional to the rate (L44)" is older than MCOS.m1's revision, whose answer is now "not decided", by range: at k = 105-305 |l|/phi is level (0.19, 0.19, 0.21); the departure is at k >= 500. The sentence holds only over the six states taken together. Its conclusion (cause [open], the decay not excluded) agrees with MCOS.m1.
- L11 calls MCOS.m1 unaudited; it has audits now.

QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The saved jackknife SE of $S$ gives it.
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | MCOS.u1 closes as a duplicate of MCOS.m1.

**VERDICT: PASS**
