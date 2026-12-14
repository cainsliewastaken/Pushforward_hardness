# DF2. BESTGAIN rev 1.5, MSE: derived ĝ beats g = 0.1 one step at both OH1 v4 arm-1 states; per-step best g is about 0.5–0.6
Area: designs

One scalar gain g (run bestgain_grid_mse). Labels as DF1 (seed 5, 1 seed, 8 batches per state, F 2048 seed 31021, **preliminary**, shared prior m⁻, cap 0.999·ρ̂₃₂). States: OH1 v4 MSE arm 1 (ppool) at k = 100, 300, replayed exactly (DF4); cap set is the pool.

Rows: state k. Columns as DF1, plus J̄ at the argmin.

| k | argmin g | bracket; 2-SE union | resolved | J̄(0) | J̄(0.1) | J̄(ĝ) | J̄(argmin) | J̄(1) | J̄(ĝ) − J̄(0.1) (SE) | (ii) vertex (SE) | cap-set |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 | 0.62 | [0.595, 0.645]; [0.52, 0.72] | no | −0.1258 | −0.2740 | −0.9323 | −1.0057 | −0.7514 | −0.6583 (0.0648) | 0.762 (0.033) | 81 of 176 |
| 300 | 0.525 | [0.5, 0.55]; [0.45, 0.55] | yes (g†_step in [0.45, 0.55]) | −0.003397 | −0.009495 | −0.02661 | −0.02799 | −0.02342 | −0.01712 (0.00201) | 0.426 (0.017) | 0 of 152 |

- ĝ beats g = 0.1 at both states, beyond 2 SE.
- (ii) fit at k = 100 excluded g = 0, 0.05, 0.1, 1.0 (curvature a 1.14, SE 0.093); none at 300.
- η̂* < 0 cells 0 and den ≤ 0 cells 0 at both. BG2 (stand-in) g† 36.4 / 12.26, "agree: no".
- Flops 5.23e13 (346288 F).

Run: `$SCRATCH/hn_logs/bso_BESTGAIN/grid_mse/` (2b86be8). Scored: missed (both decision readouts at k = 100 reversed: ĝ better, best gain about 0.6; k = 300 sign and curvature held, bracket above the band, nothing excluded); MISS-ROUTED covers the BG2 part only (diagonal stand-in, error of order 1/c). **Open.** WHY-OPEN: the prior m⁻, not the gain target, sets the sign; TEST as DF1. On the arms' own MSE trajectories the fixed gain ends lower and is better in MSEgap B's one-step readings at k = 60/100: `knowledge/SUMMARY.md` R14, REQUESTED.
- Per-batch scale sign (from `knowledge/inbox/merged/2026-12-07_1800_main_theory-merge-facts.md`, merged 2026-12-08) (theory MEMORY_GAIN §11.2 scope note): mixed at 0/22 and 0/19 gains (k = 100, 300; no negative scale in 176 and 152 cells). Cap-set cells 81/176 (k = 100), 0/152 (k = 300).

Records (contracts, submissions and runs this fact was taken from): `2026-12-07_1800_main_theory-merge-facts.md`

COVER-CHECKED: bestgain_grid_mse | active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | covers: the prior m⁻ setting the sign of the derived-minus-fixed gain difference at shared MSE states, by BGPRIOR (unsigned draft, audit blocks open; not yet run) | uncovered: the arms' own-memory MSE sign turn past k = 100 | REQUESTED: active/inbox/2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md
