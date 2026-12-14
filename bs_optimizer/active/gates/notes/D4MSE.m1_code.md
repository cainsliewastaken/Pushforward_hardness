# D4MSE.m1: code review

## Code review of held/D4MSE.m1/code_r01 (dispatcher fork of the code expert, job 20261214-060420_D4MSE.m1_code_review_3b9d, HEAD 66b5715b)

diff md5 4f17fe60d807f54414cc0c710d035dc3 (md5 of MD5SUMS; the three files match it): d4_ownscale.py dabbed13fd841277775687f4d51b912d, run_d4mse_own.sh 085fa769e0282d8648537bcdc757a92f, smoke_d4mse_own.sh f331e917ee321cd02bd225438cb53032. Contract md5 9ad6de850aa8ac8ae1698893185e4ff1 (recomputed; the wrapper pins it). Three new files; no bench file changes. Read only; nothing installed or rerun.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md | every per-batch decrease of A2 and A3 at c* equals results.json's `dec` within max(1e-6 nat, 1e-4 relative)

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: one-step readings at saved states; Phi_1 is printed as arithmetic on the records, r_lin as linearised; no claim about training, the best step or R.

### Theory to code (R-H1, R-H1b)
- Operator: state_parts (L72-L83) is bench/d4_onestep.py one_state's th64, Q, den = sqrt(exp_avg_sq) + 1e-8, Aop and m; Am = Aop(m), AR = Aop(sg.grad_on(th64, B[b])) as d4_onestep.py forms Am and ARs.
- Step: step (L86-L88) is the arm loop's d = -s((1-g_i) Am + g_i ARs[b]), with g from results.json per batch.
- Scale: the records store phi1 = xd + dGd/2 at c*; own_scale (L91-L98) takes xd = phi1 - dGd/2 and s_b/c* = -mean xd / mean dGd, the line scale of the batch steps (THEORY, corollary of Proposition 5.10). No product with G.
- Sets: build_sets draws A and the 64 batches with d4_onestep.py's seeds, TF32 off as cmd_onestep; md5s are asserted before any state is loaded.
- Check (Method 4): all four states are computed and checked before anything is read; a NaN difference fails the check (`not diff <= ...`).
- Rule: e12_crossed, e12_resolve (with and without the floor), e12_side and state_reading are the installed functions; z' = (loss_A2s - loss_A3s) - 0.2 (L0 - loss_A2s); proxy SE = sqrt(SE^2 + Var_jk at c*) from jk.Delta.var; k = 150 is outside the rule.
- r_lin(s_b) = r_lin(c*) s_b/c* per batch; batches with >= 1 counted as left R or unclassified; none dropped.

### Wrapper, smoke, run specs
- Input pins: onestep results.json c0e3bd46, replay results.json d00d80d2 and the four states equal the files on disk. $SCRATCH/hn_logs/bso_D4/own_mse_r1 does not exist.
- Every refusal precedes any write; a gated run needs YDEV=cuda, squared error, YOUT under bso_D4 and no size or hand-set input variable; exit 2 from the script is passed through; "D4OWN OK" only after exit 0, import subset check 0 and PROVENANCE UNCHANGED.
- Import list: every md5 the script logs is in WC_FILES or is soap.py.
- Smoke run_20261214_055759_1177895 ran the three staged md5s: SMOKE OK, check 4 max diff 0 at both tiny states, s_b from records equals s_b from a dense G (rel <= 4.4e-16), both negative tests stop before any reading, refusals write nothing. The bench dependencies it listed have the same md5s at HEAD.
- Environment of the full run matches the contract's Run specs; the pass lines match the RUN PLAN.

### Not a MUST
1. z' minus the c* bias_jk is not printed (theory audit W1, "for the code and the readout"). The signed rule has no bias term, so the code follows the contract; bias_jk is in the pinned results.json, and the readout can subtract it from the printed z' mean.
2. LABEL (L44-L45) drops the parent's clause "5W weighting a design choice, not the theory's step" and does not say A3s carries the gains solved for c* (theory W2, closed D1). The record of the outcome has to say both.
3. The A2_DEC and A3_DEC lines at k = 150 are decreases at a cap-set c*; the label is on the SCALE line above them and in results.json (cstar_cap_set), not on those lines. A readout quoting them attaches "cap-set (at 0.999·ρ̂32)".
4. results.json names the count of batches with r_lin(s_b) < 1 "inside"; it is the linearised estimate, not R.

CODE: PASS
