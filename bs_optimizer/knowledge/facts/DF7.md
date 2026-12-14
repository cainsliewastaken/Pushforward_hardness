# DF7. D6 replay of published SOAP (CE, seed 5, rate 0.025, K 600) reproduces F1c's trajectory and F20's θ_150, θ_500 exactly; two states saved with shadow readings
Area: designs

State replay (run d6_replay_ce_s5, the exit-0 attempt; the exit-6 attempt is not a result). Replay matches at k = 10, 20; θ_150 and θ_500 match F20, max rel 0.00e+00. Saved: θ_150 (148 shadow readings; g_a median 0.161 [0.102, 0.399], g_b median 0.159) and θ_500 (201 shadow readings; g_a median 0.120 [0.074, 0.242], g_b median 0.119). Same weights as S5COMMON's k = 500 file (DF8); the files differ only in shadow readings (201 against 200). DF6 reads these states.
Run: `$SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/` (3109e62). Scored: held. **Explained.**

COVER-CHECKED: d6_replay_ce_s5 | bs_optimizer/knowledge/facts/DF7.md | covers: the miss: the first attempt was refused before computing (wrapper bug, fixed); the rerun under the same label held and is this fact | uncovered: none
