# DF9. D6 one-step at CE θ_150, θ_500, 64 batches: every arm is cap-set on most batches and raises the F loss at the self-memory scale; branch (C) at both weightings
Area: designs

Run d6_onestep_ce_s5. CE, seed 5, 2 states, 64 batches, **preliminary**. F 2048 (seed 31002), drawn at TF32 on (GPU): not the same F as F18–F20, D3 or D4; compare only within D6 (RUNS.md TF32 label block (a)). G̃ from 4 readings (seeds 62000–); cap 0.999·ρ̂₂₄ (unit-direction estimate; may have left R). Conditional on the scale's numerator: η* uses the self-memory O4 numerator ⟨mix, u⟩, so the decreases are capped-step readouts.
- Cap-set of 64 (a09 / awa / b09 / bwb): k = 150 64 / 60 / 64 / 60; k = 500 53 / 56 / 52 / 56.
- One-step dec (positive = decrease): k = 150 s 0.001201, a09 −0.034311, awa −0.015714, b09 −0.031398, bwb −0.01506; k = 500 s 0.00080618, a09 −0.060467, awa −0.058455, b09 −0.059934, bwb −0.058741.
- At (w_a, w_b): dec_a −0.01571 (SE 0.0017) at k = 150, −0.05845 (SE 0.0025) at k = 500; Z^A > 0 by 2 SE (0.00144, SE 0.00015; 0.002637, SE 0.00015); Z^B not < 0 by 2 SE (0.000811, SE 0.00011; 0.0002988, SE 7.5e-05).
- Branch CE (C) at (w_a, w_b) and at w = 0.9, C/C/C at 90/95/99%; "depends on T" not resolved (rescale check fails).
- Gains: g_a median 0.161 [0.102, 0.399] (k = 150), 0.120 [0.074, 0.242] (k = 500); |g_a − g_b| median 0.003 / 0.002, max 0.051 / 0.020. Guard share min 1.0000 / 0.9968, holds at 90/95/99% at both. Share ηλ̃p̃ > 1: 0.0066 / 0.0105.

Run: `$SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5/` (464a60e; contract rev 4.6). Scored: branch held (via the dec_a precondition); gains, T*, guard held; S-energy missed (MISS-ROUTED: proposer's facts-based range, read at capped η); "depends on T" held as "not resolved". **Explained** for the sign (self-projection numerator inflates the scale to the cap where the arms raise L_F; confirmed by DF6). Transport is unanswered here; it is D6 rev 4.7/4.8 (COVERED: D6).

COVER-CHECKED: d6_onestep_ce_s5_Senergy | bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md | covers: the miss: a facts-based range read at a capped scale; D6 rev 4.8 keeps the readouts and replaces the numerator of the scale, so the share is re-read there (task open, not yet run) | uncovered: none
COVER-CHECKED: d6_onestep_ce_s5_branch | bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md | covers: the scale confound, explained by DF6 (d6_test_etaD); the transport question it left open is the question of D6 rev 4.8 (task open, not yet run) | uncovered: none
