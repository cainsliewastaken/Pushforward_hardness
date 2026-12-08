# DF3. BESTGAIN rev 1.5, CE replay: OH1 v4 arms 1 and 2 reproduced exactly; five states saved
Area: designs

State replay (run bestgain_replay_ce). CE, seed 5. Arm 1 = ppool, arm 2 = const 0.1.
- Arm 1 to k = 300, 30 held-out points against `bso_OH1_v4_ce/ce_s5_a1.json`: worst rel diff 0; per-step η/η̂*/ρ̂ 1.08e-15; differences > 1e-06: 0. Hooks exact (memory = m⁻ + g ν, max diff 0; u as logged, max |diff| 0).
- Arm 2 to k = 100, 10 held-out points against `ce_s5_a2.json`: worst rel 0, 8.72e-16. Hook memory check max diff 1.18e-07 / 1.63e-07 (relative).
- Saved states (logged η̂* = η; ρ̂₃₂; class), capped 0 at each: a1 k = 60 (0.0076686; 0.01666; U), k = 100 (0.01157; 0.020957; U), k = 300 (0.0031741; 0.069808; U); a2 k = 60 (0.02593; 0.026366; L), k = 100 (0.016162; 0.02591; U). These are DF1's states.

Run: `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce_wrap/`, node log `$SCRATCH/hn_logs/node/bestgain_replay_ce.log` (2a10fdf). Scored: held. **Explained** (exact reproduction).
