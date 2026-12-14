# MCOS.u1: knowledge audit (knowledge role, dispatcher fork, job 20261214-060100_MCOS.u1_audit_c0d5)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u1.md md5 1516af3daf3621dc2e94494007b593b3
HEAD: fd2693a6 (job made at 023ae250)
DECISION: does this task call for a measurement or a design change of its own, apart from MCOS.m1?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the cause along the trajectory is left [open].

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md and SUMMARY.md (MCOS, F4, F22, transport lines); DF81; records/facts/mcos_ce.json; bso_MCOS/ce/results.json (md5 cf4f5dce) and node/mcos_ce.log.
- The split is measured and archived as DF81, which the note cites; its Open (1) is the question. No run is asked, none is remade.
- records/facts/mcos_ce.json difference 1 ("opened": MCOS.u1) is the question of MCOS.m1 (md5 80c684f5): the duplicate holds.

## M1 (must). The added limit uses a noise scale that the saved output already improves on, and two of its readings do not hold on the better one (R-H2, R-H2a)
L30 takes the noise of m along g as the average direction, V/r_eff, because "the noise of m along g is not in results.json" (L29). The jackknife SE of S, which is saved, gives it to first order (my arithmetic, not a fact; same truncation as V, noise at theta_k): u'Sigma u = SE_S^2 n/(4S), so sd_a = (S2 n)^0.5 / 2 * SE_S / S with n = 96, S2 = 0.05263 (it includes the noise-noise part of Var S, so it errs large).

| k | 105 | 150 | 305 | 500 | 545 | 585 |
|---|---|---|---|---|---|---|
| sd_a from SE_S | 0.033 | 0.030 | 0.031 | 0.058 | 0.070 | 0.089 |
| sd_a of the note (V/r_eff) | 0.05 | 0.06 | 0.08 | 0.12 | 0.14 | 0.21 |

With a_past = (a - 0.1)/0.9: at k = 585, +0.43 is 4.3 sd from 0 and 5.2 sd from -0.09; at k = 545, +0.16 is 2.0 sd from 0 and 3.2 sd from -0.09; only k = 500 (+0.03, 0.4 sd from 0) is not resolved. So L31 ("within about 2 standard deviations of zero or of the early value") is wrong at 545 and 585, and L33 ("item 4 should be read as unresolved") would put that into MCOS.m1's merge text. The factor 60 is rough (sd of (1-a)^2 at 585 about 35%), not absent.
Fix: restate the limit with the SE_S-based sd (late positive past share seen at 545, about 2 sd, and 585, about 4 sd; not at 500; factor 60 rough), or drop the limit section. (My earlier MCOS.m1 note, W1, gives the same values.)

## Row
R-H0b+: N/A (no design estimate).
R-H2: FAIL (M1).
R-H11: PASS. 1 seed, CE, one trajectory, labelled preliminary.
R-H12: PASS. The numbers trace to the named log and, through DF81, to bench/mcos.py and HEAD c46dfa9c.
R-H14: PASS. First pass of this task.
R-H15: PASS. No new optimizer difference; the knowledge/SUMMARY.md L123 bullet stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: M1. The closing itself is not overstated.

## Wording (non-blocking)
W1. L20: the more-than-one-step line is THEORY.md:900, not :899.

QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The noise of $m$ along $\bar g$ is not in `results.json`.
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | So MCOS.m1's item 2 holds up to $k=500$; its item 4 (a second, late part) should be read as unresolved.
QUOTE: bs_optimizer/knowledge/facts/DF81.md | (1) Why the noise share rises along the trajectory.
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (M1)

## Round 2: revised note (knowledge role, dispatcher fork, job 20261214-063457_MCOS.u1_audit_5d66)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u1.md md5 7b6e97a70d3a35b8d03c25058d8d333a
HEAD: 9c0084cb (job) / 197422d4 (read)
DECISION: does this task call for a measurement or a design change of its own, apart from MCOS.m1?

RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the cause along the trajectory stays [open] and the decay is not ruled out.

First item, R-H0b: PARTLY_MEASURED. The split is measured and archived (DF81); its cause is not. No run is asked and none is remade. The same question is MCOS.m1's (records/facts/mcos_ce.json difference 1); DF81 is cited.

M1 of round 1: met. The limit now uses the saved jackknife SE of S.
- Recomputed from bso_MCOS/ce/results.json (md5 cf4f5dce), k = 105 to 585: sd(a) 0.0327, 0.0297, 0.0310, 0.0576, 0.0698, 0.0894; (a - 0.1)/sd(a) -2.45, -2.35, -2.61, 0.43, 2.01, 4.29; 2 sd(a)/|1-a| 0.067, 0.061, 0.063, 0.132, 0.184, 0.347. They match the note's table and percentages.
- With MCOS.m1's SE of a added in quadrature, k = 545 and 585 give 1.87 and 3.58: as written.
- "S has no recorded SE" (MCOS.m1 L44) is indeed wrong: node/mcos_ce.log EST lines carry it.

Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. The added sd is labelled first order, with its truncation.
R-H11: PASS. 1 seed, CE, one trajectory, labelled preliminary.
R-H12: PASS. The numbers trace to the named log, results.json and, through DF81, to bench/mcos.py and HEAD c46dfa9c.
R-H14: PASS. No move back; a revision of the first pass.
R-H15: PASS. No new optimizer difference; the knowledge/SUMMARY.md L124 bullet (REQUESTED R20) stays.
R-S1: PASS.
R-S2: PASS. The late readings are stated at their resolution.

Wording (non-blocking)
W1. The lag's relative sd counts the noise of m only, not the SE of S in (1-a)^2 S (3 to 8 per cent); no reading changes.

QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The saved jackknife SE of $S$ gives it.
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | is away from zero at $k=585$, marginal at 545 (about 2 sd) and not resolved from zero at 500.
QUOTE: bs_optimizer/knowledge/facts/DF81.md | (1) Why the noise share rises along the trajectory.
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS
