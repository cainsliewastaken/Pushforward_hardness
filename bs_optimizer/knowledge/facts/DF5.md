# DF5. P7i2 at CE θ_500: lag error ê of a lagged operator solve grows with the lag; the side-of-0.2 decision was not delivered
Area: designs

Run p7i2_solve_k500. CE, seed 5, 1 state (k = 500 on published SOAP's CE trajectory, rate 0.025), **preliminary and descriptive** (P7i2 rev 1.5). ê is an estimate of the lag error; the lagged operator is a labelled stand-in. No ρ̂ computed (r(F,c32) is a correlation readout).
- Solves to tolerance ~1e-4, none capped, every leg resolved. τ = 1e-6: ê = 0.0008430959320752901 (L = 0, 2324 iterations), 0.1254536329230441 (L = 5, 2508), 0.5552342023428534 (L = 10, 2530), 0.9302367013592233 (L = 30, 2693); f_δ 0.005465 / 0.006328 / 0.008305 / 0.01491. τ = 1e-4: ê = 0.3050420837427306 (L = 0), 0.3188932945141142 (L = 5), 0.35337094251056334 (L = 10), 0.4928594561115935 (L = 30).
- Re-reads at tol/10 move ê by 2.7941660551533253e-07 (L = 0) and 3.322254608084663e-05 (L = 10); detector PASS.
- Side unresolved at L = 5, 10, 30: every τ = 1e-4 side is excluded by W12 (ê(0, τ) = 0.305 > 0.05). Class: near-null spectrum, q 0.0596 / 0.07683 / 0.1331.
- These ê are read at 6 projection rounds. At k = 400 the 6-round ê at L = 5 exceeds the 200-round one by 0.36 (DF72), so they are not to be read as ê(L) (theory, P7i2_theory.md).
- G-product flops 1.95e+14; nonfinite 0.

Run: `$SCRATCH/hn_logs/bso_P7i2/solve_k500/` (6bcdcdf; contract rev 1.4). Scored: f0, fgrows, ehat_L10, sameside10, proj, cost held; side missed (decision quantity not delivered). **Open** (cause named). WHY-OPEN: the two-τ agreement rule plus W12 made the side undecidable whenever ê(0, 1e-4) > 0.05; TEST `active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md`. COVERED: P7i2.

Records (contracts, submissions and runs this fact was taken from): `2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md`
