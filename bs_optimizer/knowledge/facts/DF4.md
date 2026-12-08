# DF4. BESTGAIN rev 1.5, MSE replay: OH1 v4 MSE arm 1 reproduced exactly to k = 300; two states saved
Area: designs

State replay (run bestgain_replay_mse). MSE, seed 5, arm 1 (ppool).
- 30 held-out points k ≤ 300 against `bso_OH1_v4_mse/mse_s5_a1.json`: worst rel 0; per-step η/η̂*/ρ̂ 1.71e-15; differences > 1e-06: 0. Hooks exact (max diff 0).
- Saved: k = 100 (η̂* = η 0.0075057, ρ̂₂₄ 0.012215, ρ̂₃₂ 0.012527, class U), k = 300 (0.018492, 0.094388, 0.091286, U); capped 0 at both. Training stream 19200 rows, 19200 unique. DF2 uses these states.

Run: `$SCRATCH/hn_logs/bso_BESTGAIN/states_mse_wrap/`, node log `$SCRATCH/hn_logs/node/bestgain_replay_mse.log` (5ff976d). Scored: held. **Explained.**
