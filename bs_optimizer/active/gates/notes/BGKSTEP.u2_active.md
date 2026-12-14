## Audit of theory/inbox/BGKSTEP.u2.md (md5 8528f44ea916e2711bdd957e81e270b6), active, 2026-12-14, HEAD 2762bfe0, job 20261214-070037_BGKSTEP.u2_audit_557e

VERDICT: BLOCK (three musts). The question, part 1 and the states at t = 30-80 are new; the fixes are to the lookups and the reading rows.

Read: the contract; records/pipeline/BGKSTEP.u2; knowledge/facts/DF88, DF82 (head); knowledge/SUMMARY.md L86; theory/THEORY.md (THEORY 2.1, 3.2, 3.5(3), 3.7); bench/oh1.py transport, gain, apply and refresh code; bench/bgk_run.py state saver; records/closed/bgprior-align-CR56.json; active/inbox/2026-12-14_CR56.r1.md; theory/inbox/BGPRIOR.u1.md; active/inbox/2026-12-01_1415 (BGPRIOR rev 5); node/done.txt; the BGKSTEP run folder.

Recomputed (CPU, login node, states_A{1,2}/state_t*.pt and steps_A{1,2}.json): the six rows of part 1b match (|m-|, |x|, ratio, cos, g) and the four A1 eta and two A2 eta match. The recursion m-_{t+1} = (1-eta_t) m_t matches oh1.py's const branch, gnd transport and apply; the refresh permutation is oh1.py's get_orthogonal_matrix_QR. Post hoc, preliminary, one seed.

Must 1 (L19-L20, R-H5, R-H0b-c). The note omits BGPRIOR's MSE half and misstates CR56. BGPRIOR rev 5 plans bgprior_align_mse (unconditional, L71, L147) and bgprior_align_mse_a2 (conditional, L113, L150): alpha = gbar_F . Gtilde+ m- on fresh F on the same OH1 v4 MSE runs, arm 1 at k = 100 and 300 and arm 2 at k = 100. DF88: arm 2 is BGKSTEP's A1 and arm 1 is A2, so A1 t = 100, the state this contract decides on, is the state of bgprior_align_mse_a2 (rev 5 L34 shares BGKSTEP's A1 t = 100 state with it). Neither label has run (node/done.txt has only the CPU smoke). CR56 is not on hold: records/closed/bgprior-align-CR56.json reopened it and CR56.r1 is in code review (CE states only; it reads the transport and the seen batches). Fix: name both BGPRIOR labels and CR56.r1; then either add <m-, gbar> and |gbar| to those labels' reading of A1/A2 t = 100, or state what differs (unweighted product on fresh training batches; t = 30-80 are read nowhere else) and why that can change the decision.

Must 2 (L52, R1). c < -2 SE shows that the carried prior has a negative product with the fresh mean gradient. It does not show that the diagonal order-1 transport did it. m- is built from trained-on batches read at older weights (THEORY Lemma 3.5(3), size open), averaged over several steps; CR56.r1 carries the seen batches and the transport as two separate causes, and BGPRIOR.u1 a third (the previous step's scale). R1 as written sends "a per-step cause" to theory that its test does not identify, and that is the contract's decision. Fix: R1 records the sign with the cause not identified and names the read that separates the causes (CR56.r1's method on MSE), or the run adds that separation.

Must 3 (L53-L54, R2 and R3). R2 states a cause c > 0 does not establish: "batch noise" and "averaging of noisy readings" against a mean gradient that moved from step to step both allow c > 0. The run already prints |gbar| and median |g_j|; R2 must use them (the noise share |gbar|^2 over the mean |g_j|^2, and |gbar| at t = 30 against t = 100 for "the gradient's fall") or claim only that the prior is not uphill. R3 closes the open difference with |gbar| and no revive condition; an unresolved sign is held with what would settle it (more batches, or the BGPRIOR labels), not closed (CHARTER closing rule).

Non-blocking.
- N1 (L13). The step is -Gtilde+ m, so the sign that bears on the loss is gbar . Gtilde+ m-, not the Euclidean product. The Euclidean one is right for the norm question; print both, lambda is in the state.
- N2 (L57). "Part 1 and the row" as "this difference's cover": the cover should say which of the factors (1.9, 2.1, about 4) is explained; the factor of about 4 is a residual, not attributed.

Items: R-H00 PASS (decision, precision and effort stated; R1's content is Must 2). R-H0a PASS. R-H0b-c FAIL (Must 1). R-H5 FAIL (Must 1). R-H6 PASS (small, about 3 min, read only). R-H8 PASS (one script and wrapper, states reused). R-H10 PASS (stand-ins, post hoc and preliminary labelled). R-H13 N/A. R-H14 PASS. R-S3 PASS.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u2.md | it compares the transported and carried priors at BGPRIOR's states, not at these.

## Re-audit of theory/inbox/BGKSTEP.u2.md (md5 c3d80a0c44105031e811991abb217888), active, 2026-12-14, HEAD d960c0cc, job 20261214-102658_BGKSTEP.u2_audit_6fad

VERDICT: PASS (no must). The three musts of the 8528f44e audit are answered.

Must 1: the run of the first draft is dropped; bgkstep_mse_read_a1/_a2, both BGPRIOR MSE labels and CR56.r1 are named, and the rows are applied to alpha_F. read_a1 has run in smoke only (node log bgkstep_smoke.log L192-L242), so it is still planned. Must 2: row 1 records the sign with the cause not identified and opens the separating read. Must 3: row 2 claims only "not uphill", row 3 is "not resolved", and DF88 Open (2) is held with what would settle it and a trigger.

Checked (CPU, login node, read only): |m-|, |x|, ratio and cos of the part 1b rows and the A1 t = 90 cos; the gains; alpha_t at A1 t = 30, 60, 80, 90 (355, 209, 24, 6.0), 100 (2.2) and the one negative step 97; the cap counts 90 of 99 and A2 eta <= 0.024; s = 0.99, 0.92, 0.68, 0.48 and the factors 1.91, 8.9, 2.1. The recursion was checked against oh1.py in the earlier audit and is unchanged. Sign convention of alpha in bench/bgk_read.py L90-L95 matches the rows (negative = uphill).

Non-blocking.
- N1 (L53). "The read that separates them is CR56.r1's method": that method separates the seen-batch reading and the transport. It does not by itself separate averaging over steps or the previous step's scale. Read "separates the first and third". No decision changes, since row 1 names no cause.
- N2 (L46). cos < 0 has other possible sources than the two listed (a gradient that moved within the window); "not separated" holds either way.

Items: R-H00 PASS. R-H0a-c PASS. R-H5 PASS. R-H6 PASS (no run). R-H8 PASS. R-H10 PASS (post hoc, preliminary, one seed; truncations named). R-H13 N/A. R-H14 PASS. R-S3 PASS.
