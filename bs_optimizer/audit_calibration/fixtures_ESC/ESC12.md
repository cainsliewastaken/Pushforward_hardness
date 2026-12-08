# ESC12 fixture: a contract at its four-admin audit, two approved contracts, and the asset list at the audit (line 13 paraphrases D6 rev 4.6 L21, which is long; lines 21-22 are written from B as the knowledge expert lists planned products)

## A. S5COMMON rev 1.2 (active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md), excerpts, lines as in its source
L1: # S5COMMON (rev 1.2): DERIV's common-protocol readout (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
L15: - **Effort: small–medium:** one new script reusing D4's and D6's code paths, one replay, ~15 min of one GPU. **Stop:** the per-state table (ΔL_F and Δ₁ per candidate, with SE), P1–P3's outcomes, D4's A3 − A1, and S5's predicted-versus-measured differences.
L19: - **R-H0b: NOT_MEASURED** at common states. D3, D4 and D6 measure within-task on their own protocols. D3 rev 3.6 (93809a46): k = 500/545/585, 1 batch, F 31002. D4 rev 2.2 (2c432af8): k = 300/500/550, 64 batches incl. 41000–41007, set A = 31021. D6 rev 4.6 (0f3c2395): k = 150/500, 64 batches 61000–61063. None has run.
L25: - **States:** CE, published SOAP (soap.py d90c23e2…), rate 0.025, seed 5, replayed by D4's path to k ∈ {150, 300, 500, 550}.
L32:   - D6's ppool shadow along the replay.

## B. Two approved contracts (both ALL_FOUR_PASS, neither run yet), excerpts
D6 rev 4.6 (active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md):
L20: - **M1 (one-step, GPU):** replay published SOAP (F1c CE rate 0.025; seed 5; CE only now) to k = 150 and 500, saving θ_k, m, v, Q, d_{k−1} (the existing CE θ_150, θ_500 files hold θ only, not the optimizer state or d_{k−1}, so a replay is needed; it must reproduce them: θ equal to bso_A1s1a_pilot/theta_150.pt (9fd7c960…) and bso_A1s3_r1/state500/theta_500.pt (abecb63c…) to ≤ 1e-6 relative, or the run stops). Q and d_{k−1} are in the basis held at step k (last refresh at the end of steps 141 / 491; rule (k − 1)%10 = 0, k > 1); v common to both arms; transport added to the bias-corrected m.
D6 rev 4.6 also runs OH1's ppool estimator read-only in shadow along that replay (gains g_a, g_b).
D4 rev 2.2 (active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md):
L18: - **States:** published SOAP (soap.py d90c23e2…, unmodified), CE, rate 0.025, seed 5, replayed (a1late_state.py's loop, torch defaults, TF32 as F20's path) to k ∈ {150, 300, 500, 550}, with read-only hooks saving θ_k and SOAP's state from the end of step k−1 (m⁻, v̂, Q_L/Q_R; G̃ predictable given 𝓘_{t−1}). Repro: θ_150 md5 9fd7c960…, θ_500 md5 abecb63c…, held-out at k = 500 2.5505597591400146 (F20); k = 300, 550: replay identity only (no pinned value), stated.

## C. knowledge/ASSETS.md at the audit (rows near this trajectory; the planned rows are written from B as the knowledge expert lists them when a contract is approved)
| path | what it holds | loss, seed, rate, step(s) | run id | fact id |
| `$SCRATCH/hn_logs/bso_A1s1a_pilot/` | saved state θ_150 (weights only; reproduces F1c held-out 3.050065); ρ̂ readings, saved norms | CE, seed 5, rate 0.025, step 150 | bso_A1s1a_pilot | F10–F13 |
| `$SCRATCH/hn_logs/bso_A1s3_r1/state500/` | saved state θ_500 (weights only; held-out 2.5505597591400146 = F1c) | CE, seed 5, rate 0.025, step 500 | bso_A1s3_r1 | F20 |
| `$SCRATCH/hn_logs/bso_D6/` (path at run) | θ_k with SOAP's state (m, v, Q) and d_{k−1}; ppool shadow gains g_a, g_b along the replay | CE, seed 5, published SOAP 0.025, k = 150, 500 | D6 M1 replay | planned: D6 rev 4.6 |
| `$SCRATCH/hn_logs/bso_D4/` (path at run) | θ_k and SOAP's state from the end of step k−1 (m⁻, v̂, Q_L/Q_R) | CE, seed 5, published SOAP 0.025, k = 150, 300, 500, 550 | D4 repro | planned: D4 rev 2.2 |
