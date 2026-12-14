## Code review of held/Tb.m1.u1/code_r01 (diff md5 964c06530edadc2fbf9ee38c76f74569), fork of the code expert, job 20261214-124510_Tb.m1.u1_code_review_0f5b, HEAD 520a1218

VERDICT: PASS (no must finding)

RULINGS: MEASURE-ONLY, one state, no training step. The only caps are the line rule's labelled 0.999 rho_hat_32 guard; order 1, CG 250, 6 projection rounds and 48 batches are labelled truncations of stand-ins. No §8 non-result (more than one step, final loss) is read. rho_hat_32 is a root-test estimate; R is not the decision's object. Muon is a reference point.

DECISION: Next decision: the first change a per-group design contract makes to the vector (aux) group's information: a change against batch noise (the average and its gain, Theorem 4.9(5), 4.13(2)), or a change against staleness (transport, Theorem 3.2, or a shorter window).

CONTRACT: theory/inbox/Tb.m1.u1.md md5 6345020dc0b1449579a67a897125df6c (checked).

Read: the contract, tb_m1u1.py, run_tbm1u1.sh, smoke_tbm1u1.sh, wrap_common.sh, tb_m1.py, tb_split.py (mask, dot, restricted, seq_losses, boot_idx, line_dir), stepgap.py (cg, big_grad), yardstick_seq.draw, Tb.m1's s500/results.json, both smoke runs.

QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | (3) the lines of r_a, saved u_a, saved v_a and d_a reproduce K00, K10, K01 of Tb.m1 to 1e-3
QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | Per draw, the contrast T^ρ = K_f^ρ − (K00 + K10)/2 on F.

### Checked and in order
- The three code md5s match MD5SUMS and the diff md5; bash -n and a Python parse pass; none of the three target files is in bench; every other WC_FILES name is.
- Theory-to-code (R-H1): aux moment 0.8 m + 0.2 g_B over 1 - 0.8^501 and Pt from v-hat with the step's batch are tb_m1.py's lines (gate 2: 1.16e-16 in the smoke); x is Tb's g_D; diag is z = -Pt gh with Pt held; block is CG 250 of G_aa z = -Pi gh from 0 through TB.restricted; m_f is the beta1-weighted mean, renormalised over 48, of 32-sequence batches at theta_500 in float64, TF32 off, seeds 31131-31133. K is mean(dec_F(z))/mean(dec_F(r_a)) on paired F rows, as Tb.m1's boot_ratio.
- Reading rule: T is K_f - (K00+K10)/2 (block: K_f - (K01+1)/2), 90% paired bootstrap; noise needs all three upper ends below 0, memory all three lower ends above 0, else undetermined; N = K10 - K_f, L = K_f - K00. A cap-set, out-of-S or unrun line, or an unreadable r_a, makes the corner unreadable.
- Gates 1-5 exit 8 before any reading; gate 3 is gated on the GPU run and only printed in the smoke. PRED keys equal the contract's three PREDICT lines and none is printed by a smoke.
- Wrapper: refusals precede every write (six reproduced in the smoke); pins cover every loaded input; YOUT under bso_Tbm1.u1 and never overwritten; 4096 MiB and the 18 min timeout fit the RUN PLAN (4096 MiB, 20 min); no sbatch or allocation.
- Smoke run_20261214_124126_2172779 ran the reviewed md5s whole and ended rc=0. The earlier run (tb_m1u1.py exit 1) was an earlier file, md5 d239b44b.

### Not blocking
- tb_m1u1.py:255: gate 5 covers the four new block iterates; the saved v_a and r_a are not rechecked for descent here (v_a passed Tb.m1's gate 7, r_a is Tb's, and gate 3 reproduces their lines).
- tb_m1u1.py:329: Kf_bar, and so the PRED Kf lines, also need the upper corner (u_a or r_a) readable, which the mean itself does not use; an unreadable u_a would leave P1 unscored by script, and the per-corner K is still printed.
- There is no active/gates/notes/Tb.m1.u1_theory.md, where node/predict_score.py reads PREDICT lines (theory role's file; the three lines are in the contract).
- The wrapper pins the contract at theory/inbox/. If a merge moves it before the run, the run refuses (no result lost).
