# Tb.m1.u1 audit, active role (job 20261214-122259_Tb.m1.u1_audit_d335)

CONTRACT: bs_optimizer/theory/inbox/Tb.m1.u1.md, contract_md5 6345020dc0b1449579a67a897125df6c (md5sum checked, HEAD f53c4e5b). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; no run. VERDICT: PASS.

DECISION: the contract's own, "Decision (R-H00)": "the first change a per-group design contract makes to the vector (aux) group's information: against batch noise or against staleness."

QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | S = K10 − K00 is the aux group's information shortfall under its own operator.
QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | Stop condition: one pass at state 500, aux group only.

## Checked
- Numbers against $SCRATCH/hn_logs/node/tbm1_gpu2.log, state 500: K00/K10/K01 aux 0.1103/0.5639/0.0459, matrix K00/K01 0.0939/0.2822; cos2 0.1670, 0.0331, 0.0463, 0.0815; no line of d, r, u, v cap-set. Midpoints 0.337 and 0.523 follow.
- Sigma w^2 = 0.111 (about 9 batches, mean age 4) and 0.030 for Muon's blended buffer (bench/tb_m1.py M) close by hand. 3 x 48 + 1 = 145 batch gradients; 4 block solves and 12 line searches match the corners listed.
- Inputs: d_lin.pt is float64, so gate 2's 1e-8 is reachable; u_a, v_a float64, g_B float32; their md5s are in s500/results.json.
- Reading rule signs: T > 0 means K_f nearer K10, so L > N (memory). A cap-set corner cannot give "all three", so the row falls to undetermined.

## Items
- R-H00 PASS: the two readings lead to different first changes (averaging and gain, or transport / shorter window); precision is a side of the midpoint, no more; effort small (about 4 GPU-minutes, no allocation).
- R-H0a-c PASS (Needed? block; reused products listed with md5; DF81 and MCOS named with what differs; Tb row of closed/INDEX.md L39 asks no noise-or-memory question). R-H5 PASS (Lookups present; new corner). R-H14 PASS (new measurement from a recorded difference). R-S3 PASS (one run).
- R-H6 PASS: constants listed as underived; the midpoint means "the larger part", three draws and 90% are conventions; labels say preliminary. R-H8 PASS: three numeric PREDICT ranges, stated as guesses the theory does not decide.
- R-H10 PASS (login GPU through run_task.py, CPU smoke first). R-H13 N/A here (run_task.py runs check_repro at launch).

## Non-blocking (for the merge and the code role)
1. N and L are one order of removal: noise is removed at theta_k with no staleness. A "noise" reading bounds what transport alone could reach (K_f). A "memory" reading does not show that more averaging of the stale m-hat gains nothing: the stale noise-free corner is not measured. Say "more averaging is not taken first".
2. L also holds the coupling of P-tilde with m-hat: v-hat is built from the batches in m-hat and from none of the fresh ones (Proposition 5.3, a scale read on the same batch). Transport or a shorter window does not by itself remove it; name it among L's parts.
3. The "why does the sign differ by group" half is answered as the identity of items 1-2 (information cos2 against step cos2). Why the matrix group's information is nearer x stays item 4's untested guess. Record the difference's cover as partial for that half.
4. "DF106 has the four corners (L14-L16)": those lines hold the aux rows only.

## Correction to the DECISION line above (it shortened the contract's words inside quotation marks)

DECISION: Next decision: the first change a per-group design contract makes to the vector (aux) group's information: a change against batch noise (the average and its gain, Theorem 4.9(5), 4.13(2)), or a change against staleness (transport, Theorem 3.2, or a shorter window).
