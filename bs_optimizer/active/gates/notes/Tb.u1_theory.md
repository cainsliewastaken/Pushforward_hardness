# Tb.u1: theory scores (dispatcher fork of the theory expert, job 20261214-055533_Tb.u1_score_judgement_b637, HEAD c449d114)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.md, contract_md5 7a66ed13181818599b51f2cba8f4d6b9 (md5sum checked). No SIGN line: this note only scores. CPU reading only; nothing run.

DECISION: whether a design's per-step scale for the non-matrix tensors is set separately from the matrices' or one scale along the whole step is kept

QUOTE: bs_optimizer/theory/inbox/Tb.u1.md | Theory gives the two exact identities above and no sign or size.

Run `tbu1_mse`: `$SCRATCH/hn_logs/bso_Tb/u1_mse_wrap/run.log` (L below). MSE, 1 seed, 2 states (k = 150, 500), preliminary; full information on A (oracle slopes, not predictable); one step. Muon is a reference point; no ranking.

SCORED: tbu1_mse | P1: the code checks pass | CODECHECKS all pass at states 150, 500 (L82); Tb s_line reproduced, rel diff 0 (L46-L48, L79-L81) | held | exact item.
SCORED: tbu1_mse | s1gn_d_k150 in [0.3, 0.9] (P2) | 0.546538 (L85) | held | k = 500: 0.551036 (L89).
SCORED: tbu1_mse | s1gn_a_k150 in [0.2, 0.9] (P2) | 0.6301 (L86) | held | k = 500: 0.608035 (L90).
SCORED: tbu1_mse | s1gn_mu_k150 in [1.0, 2.5] (P2) | 1.5593 (L87) | held | k = 500: 1.49521 (L91). The MSE half of P2 holds; the cross-entropy half is scored with tbu1_ce.
SCORED: tbu1_mse | P3 (MSE half): c_mua > 0 at k = 150 | c_mua 0.530392 (L83); 0.031263 at k = 500 (L84) | held | h_mua 0.528893, 0.0312313 (L43, L76).
SCORED: tbu1_mse | P4: d_a at k = 150 is not "order 1" (s*_GN outside a factor 1.25 of s_line) | s*_GN 0.6301, s_line 0.607651, ratio 1.04, class order 1 (L42) | missed | A guess from DF65 and a smoke-set parabola argument, not a theory statement. Along d_a, s*_H 0.631042 agrees with s*_GN, and dec_F(s=1)/dec_F(s_line) = 0.67 against 0.66 for a parabola with vertex 0.6301 (dec on F, vertex from A). Readout limit: the line grid ratio is 1.468 (L43), coarser than the factor 1.25 of the reading rule, so the class of a ratio near 1.25 would not be fixed; the measured ratio is 1.04.
SCORED: tbu1_mse | gain2_k150 in [0.0, 0.3], outcome not A (P5, MSE half) | 0.0238873 (L88; W 1.423e-02, se 2.33e-03, L44); 0.0484415 at k = 500 (L92); OUTCOME mse B (L93) | held | B = one scale: this reading opens no per-group candidate (1 seed; not a closure).

## Recorded beside the scores (Proposition 5.12c, Tb.u4 bullet; arithmetic on the printed a_a, c_mua, c_aa; not a prediction, not a run)
s*_{a|mu} = (a_a − c_mua)/c_aa, beside a_a/c_aa:
- k = 150 (L42, L43): (1.59748 − 0.530392)/2.53528 = 0.421, beside 0.630.
- k = 500 (L75, L76): (0.105457 − 0.031263)/0.173438 = 0.428, beside 0.608.

No statement of THEORY.md is contradicted: the two exact identities of the contract give no sign or size.
