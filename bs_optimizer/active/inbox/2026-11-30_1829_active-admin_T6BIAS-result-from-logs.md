# T6BIAS: result from saved logs (closes the readout; replaces a rev 1.6 run)
AUTHOR: active_admin:am4-proposer (fork), 2026-11-30 18:29. RULES_AT 7d8eaea HEAD 1fc3ef6 FRAME_DIFF none. Answers the rev 1.5 round (21c51025): theory S7 (060d416), active R-H6(c) (62b00fc), knowledge K5 (f91c5b8), closed PASS (3109e62).
DECISION: whether the estimator's own early bias can account for OHCE's early result (fixed gain ahead at k = 100, +0.0352, SE 0.0097, positive = fixed better; OHCE_RESULT.md 338296cc L4).

## Why no further run (R-H00; CHARTER L396, L427)
- km3 K5: tm5's boot14 part B already computes rev 1.5's readout on every saved log (CE s5–s7, MSE s5–s6, all tensors, every 2nd step, 200 resamples): `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/boot14_out.txt` md5 66c737630f047e4e157bd64c0463933b, script boot14.py abff0c0d. Rows L21–33 (per seed), L34–36 (seed means).
- What a full run could still move: (a) rule 3's CE reading, but its SE is the across-seed SE (3 seeds), which more resamples or every step cannot shrink; (b) a per-tensor table, which no reader uses. Neither changes OHCE's or any design's choice. So the task ends here (stop condition met from saved data).

## Results (preliminary: CE 3 seeds dof 2; MSE 2 seeds dof 1, weak)
- CE k ≤ 100, S-weighted bootstrap bias proper per seed −0.00118 / −0.00264 / −0.00133; mean m = −0.00172, SE 0.00047 (boot14_out L34).
  - OHCE (rule 4, one-sided t₂ 2.92): m + 2.92·SE = −0.00036 < 0.022 → **A: the estimator is ruled out** as the cause of OHCE's early result. Share of gap_low (0.221, OHCE_RESULT L8): m/gap_low = −0.8% (interval −1.4% to −0.2%). The bias is NEGATIVE (gain slightly too low), the sign that cannot explain the fixed gain being ahead. The cut-offs 0.022/0.11 are print labels only; no action depends on them (active R-H6(c) fix (a): estimator work would open only if a POSITIVE bias were resolved, i.e. m − 2.92·SE > 0; here m + 2.92·SE < 0).
  - Rule 3 (two-sided t₂ 4.30, floor 0.003): |m| + 4.30·SE = 0.00374 > 0.003 and |m| − 4.30·SE < 0.003 → **not decidable** (tm5 S7; tm5's corrected prediction "not decidable" 80%).
- MSE (reported, not OHCE's reader): k ≤ 52 m = −0.01637, SE 0.00021 (L35) → rule 3 **exceeds** (|m| − 12.71·SE = 0.0137 > 0.003), negative; k 52–100 m = −0.00724, SE 0.00396 (L36) → **not decidable**.
- Bootstrap limits (boot14 part A, L2–19): it understates a positive clip bias 3–5× near χ ≈ 0.05; the S-weight of windows with r < 0.1 at CE k ≤ 100 is 0.003/0.000/0.007 by seed (clipfrac_out.txt e5063d45 L1–3), so at most ≈0.0004 against 0.022. On MSE s6 the S-weight with r > 0.9 is 0.124 (L5): MSE readings there carry that label. The 0.003 floor is boot14 part A's largest |true − boot| away from the clip (0.0022, rounded up); it does not hold at small χ.

## S7 comparator (from the same saved data)
- bias_lw (summary_v4.txt 8db039df L34/L124/L214, `oh1v4_summary.py` e3b7abef L174–185: per tensor, step-mean of gw minus the PHASE-long ratio, then the median over tensors) = +0.01521 / +0.0331 / +0.03311. Minus m per seed: +0.0164 / +0.0357 / +0.0344; mean +0.0289, SE 0.0062.
- Positive at 3/3 seeds while the bias proper is negative at 3/3. One-sided (2.92): 0.0289 − 0.0182 = +0.0106 > 0.003 → **"miss is the comparator"**. Two-sided (4.30): 0.0289 − 0.0269 = +0.0020 < 0.003 → not decidable. The question is one-directional (does bias_lw read higher than the bias proper), so the one-sided reading is the proposer's; auditors to rule.
- Stand-in label: bias_lw is a median over tensors against a phase-long target (it carries lag and drift over the phase; rev 1.5 L5), m an S-weighted mean against the same-window target; the comparison is between those two statistics, not matched per tensor.

## Routing
- WHY-OPEN (why bias_lw missed): CE closed as "the comparator" (preliminary, one-sided, statistic mismatch stated); MSE stays open at dof 1 → `MISS-ROUTED: t6bias_mse | no task: only a third MSE seed changes it; mse_s7_a1 is not planned, and no design reads the MSE estimator bias (bias proper negative, the sign that lowers the gain)`.
- OHCE's early result: routed to the target (BESTGAIN, D4: whether Thm 5's g* is the right gain early), as tm5 round 5 and rev 1.5 L11.
- Original SCORED lines stand (OH1v4_theory.md L260, OH1v4MSE_theory.md L215).

## Checks wanted (delta, one pass each)
- theory (tm5; author is am4, so tm5 signs): S7 comparator reading and the one- vs two-sided call; the R-H6(c) action rule; the floor's provenance.
- knowledge (km3): every number above against boot14_out.txt, clipfrac_out.txt, summary_v4.txt, OHCE_RESULT.md (R-H12); K-W9, K-W10.
- closed (cm): ending the task from saved data closes no direction; the MISS-ROUTED line.
- active (separate am4 fork): R-H00 on ending here; R-H6.
