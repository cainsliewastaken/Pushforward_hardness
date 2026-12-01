# T6BIAS: result from saved logs, rev 1.1 (closes the readout; replaces a rev 1.6 run)
AUTHOR: active_admin:am4-proposer (fork), 2026-11-30 18:36. RULES_AT 7d8eaea HEAD 7188caa FRAME_DIFF none. Revises rev 1 (999391c0, 1dfa779) after its round: active PASS (6571bcb), knowledge PASS (f846b9e), theory PASS (tm5, 188ba98), closed BLOCK S1 (cm).
DECISION: whether the estimator's own early bias can account for OHCE's early result (fixed gain ahead at k = 100, +0.0352, SE 0.0097, positive = fixed better; OHCE_RESULT.md 338296cc L4).

## Why no further run (R-H00; CHARTER L396, L427)
- km3 K5: tm5's boot14 part B already computes rev 1.5's readout on every saved log (CE s5–s7, MSE s5–s6, all tensors, every 2nd step, 200 resamples): `$SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/boot14_out.txt` md5 66c737630f047e4e157bd64c0463933b, script boot14.py abff0c0d. Rows L21–33 (per seed), L34–36 (seed means).
- What a full run could still move: (a) rule 3's CE reading, but its SE is the across-seed SE (3 seeds), which more resamples or every step cannot shrink; (b) rev 1.5 L15's per-tensor table, which no reader uses. Neither changes OHCE's or any design's choice. So the task ends here with its stop condition narrowed: the per-tensor table is dropped, the seed-mean readout is the result.

## Results (preliminary: CE 3 seeds dof 2; MSE 2 seeds dof 1, weak)
- CE k ≤ 100, S-weighted bootstrap bias proper per seed −0.00118 / −0.00264 / −0.00133; mean m = −0.00172, SE 0.00047 (boot14_out L34).
  - OHCE (rule 4, one-sided t₂ 2.92): m + 2.92·SE = −0.00036 < 0.022 → **A**: the estimator's bias is under 1% of the early gain gap and cannot account for OHCE's early result. Share of gap_low (0.221, OHCE_RESULT L8): m/gap_low = −0.8% (interval −1.4% to −0.2%). The bias is NEGATIVE (gain slightly too low), the sign that cannot explain the fixed gain being ahead; the sign survives the clip allowance only narrowly (m + 2.92·SE ≈ −0.0004, and with the ≈0.0003 clip allowance below ≈ −0.0001). The cut-offs 0.022/0.11 are print labels only; no action depends on them (estimator work would open only if a POSITIVE bias were resolved, m − 2.92·SE > 0; here m + 2.92·SE < 0).
  - Rule 3 (two-sided t₂ 4.30, floor 0.003): |m| + 4.30·SE = 0.00374 > 0.003 and |m| − 4.30·SE < 0.003 → **not decidable**.
- MSE (reported, not OHCE's reader): k ≤ 52 m = −0.01637, SE 0.00021 (L35) → rule 3 **exceeds** (|m| − 12.71·SE = 0.0137 > 0.003), negative; k 52–100 m = −0.00724, SE 0.00396 (L36) → **not decidable**.
- Bootstrap limits (boot14 part A, L2–19): it understates a positive clip bias 2.3–5.6× near χ ≈ 0.05 (part A ratios 0.18–0.44); the S-weight of windows with r < 0.1 at CE k ≤ 100 is 0.003/0.000/0.007 by seed (clipfrac_out.txt e5063d45 L1–3), so the allowance is at most 0.007 × 0.047 ≈ 0.0003 against 0.022. On MSE s6 the S-weight with r > 0.9 is 0.124 (L5): MSE readings there carry that label. The 0.003 floor is boot14 part A's largest |true − boot| away from the clip (0.0022, rounded up); it does not hold at small χ.

## S7 comparator (arithmetic on the cited lines; no script, no run)
- bias_lw (summary_v4.txt 8db039df L34/L124/L214, `oh1v4_summary.py` e3b7abef L174–185: per tensor, step-mean of gw minus the PHASE-long ratio, then the median over tensors) = +0.01521 / +0.0331 / +0.03311. Minus m per seed: +0.0164 / +0.0357 / +0.0344; mean d = +0.0289, SE 0.0062.
- Sidedness was fixed before this readout: tm5's round-6 S7 (T6BIAS_theory.md L252, committed 060d416 at 18:26:48, before rev 1 of this note at 1dfa779, 18:29:58): "if d − t·SE_d > 0.003 → "miss is the comparator (bias_lw's object), not the estimator" (closes the WHY-OPEN); if |d| + t·SE_d ≤ 0.003 → "estimator accounts for the logged miss"". The closing branch is one-directional because the miss being explained was bias_lw ABOVE the prediction; tm5's round-7 Ruling 1 (T6BIAS_theory.md L275, 188ba98) states it: one-sided t₂,0.95 = 2.92 for the closing branch, two-sided 4.30 for the |d| branch. It was not chosen after a two-sided test failed.
- One-sided: 0.0289 − 2.92·0.0062 = +0.0106 > 0.003 → **"miss is the comparator"** (CE). Two-sided would not decide (+0.0020 < 0.003). 3/3 seeds positive add nothing beyond the t-test (sign test p = 0.125).
- Stand-in label: bias_lw is a median over tensors against a phase-long target, m an S-weighted mean against the same-window target. Matched averaging (tm5 Ruling 2, L276; match.py 65dcd5df, match_out.txt 7bd98f9d): matched S-weighted d = +0.0292 SE 0.0068 (one-sided margin +0.0093), matched median +0.0310 SE 0.0066 (+0.0117); both > 0.003 one-sided, neither two-sided. The averaging mismatch moves d by < 0.002.

## Routing
- WHY-OPEN (why bias_lw missed), CE: closed as "the comparator" (preliminary, one-sided per the S7 rule fixed in advance; statistic mismatch stated and checked matched).
- MSE: `WHY-OPEN: oh1v4mse_T6_bias | readout (comparator object: median over tensors vs phase-long reference) vs estimator undetermined at 1 dof | TEST: bs_optimizer/active/inbox/2026-11-30_1832_theory-admin_t6bias-mse-comparator-test.md` (tm5, T6BIAS_theory.md L280). The free MSE check on the cited lines is undecidable at dof 1; the TEST recomputes per tensor from saved logs (CPU).
- OHCE's early result: routed to the target (BESTGAIN, D4: whether Thm 5's g* is the right gain early), as tm5 round 5 and rev 1.5 L11.
- Original SCORED lines stand (OH1v4_theory.md L260, OH1v4MSE_theory.md L215).

## CHANGES (rev 1 → 1.1)
1. STRUCTURAL (closed S1; theory, closed): the CE closure cites the S7 rule as fixed in advance (L252, 060d416 before 1dfa779) and tm5's round-7 Ruling 1, with both matched-averaging numbers (Ruling 2). Meets active W-A5 and tm5 W16.
2. WORDING (tm5 W18, cm W16): MSE "MISS-ROUTED no task" replaced by tm5's WHY-OPEN/TEST line; the free MSE check cited as undecidable at dof 1.
3. WORDING (cm W15): "stop condition met" → narrowed (per-tensor table dropped).
4. WORDING (cm W17): "ruled out" → "under 1% of the early gain gap".
5. WORDING (km3): "3–5×" → 2.3–5.6× (part A ratios 0.18–0.44); ≈0.0004 → derived 0.007 × 0.047 ≈ 0.0003; S7 is arithmetic on cited lines; the negative sign survives the clip allowance only narrowly.
6. WORDING: "Checks wanted" section removed (round routing goes in the gate notes).
