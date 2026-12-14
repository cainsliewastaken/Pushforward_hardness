# DF8. S5COMMON replay of published SOAP (CE, seed 5, rate 0.025, K 600) reproduces F1c and F20's states exactly; four states saved with shadow gain readings
Area: designs

State replay (run s5c_replay_ce_s5, the exit-0 attempt; the killed exit-143 attempt is not a result). Trained at the image default TF32 on, as F1c (RUNS.md TF32 label block (b)). Replay matches at k = 10, 20; θ_150, θ_500 match F20, max rel 0.00e+00 (reference file hash matched).
- Saved (shadow readings; g_a median [range]; T2CLIP): k = 150 (148; 0.161 [0.102, 0.399]; 2/20), k = 300 (150; 0.156 [0.058, 0.382]; 3/20), k = 500 (200; 0.102 [0.070, 0.271]; 10/20), k = 550 (50; 0.095 [0.051, 0.169]; 7/20).

Run: `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/` (59d9dc1). Scored: held. **Explained.**

COVER-CHECKED: s5c_replay_ce_s5 | active/gates/notes/S5COMMON_theory.md | covers: the missed line is the attempt the coordinator stopped (exit 143, no prediction tested); the rerun under the same RUN line passed (this fact) | uncovered: none
COVER-CHECKED: s5c_readout13_ce_s5 | active/gates/notes/S5COMMON_theory.md | covers: missed line and WHY-OPEN: check_f1c compared held-out at TF32 off with F1c's value logged at TF32 on (note's corrected MISS-ROUTED), the flag cause in the SUMMARY bullet COVERED: TF32POOL; the readout itself has measured nothing and its rerun waits for the TF32POOL pool fix | uncovered: none
