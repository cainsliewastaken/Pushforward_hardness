## Code review of held/RUN.u1/code_r01/ (diff md5 e2d1ff7415e72ffd784b001c202596bb), contract theory/inbox/RUN.u1.md md5 241859ed648fc78f09791ac84d4971cd, code, 2026-12-14, HEAD bb162fa9, job 20261214-051731_RUN.u1_code_review_434f

VERDICT: PASS. No must finding.

RULINGS:
- BEST_STEP §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the code adds no constant to a step; line order 2 is the object asked about and is labelled a truncation; caps are read from the parent run and labelled root-test estimates; 0.9 and 0.5 are printed as readout conventions.
- BEST_STEP §8 non-result: "Anything about more than one step or about the final loss." Obeyed: one step per state, nothing is trained.

Files: MD5SUMS lists runu1_coeffs.py (5e31f814) and run_runu1.sh (1fd1bf2d); both match, and neither exists in bench/ yet. No existing file is changed.

R-H1 object identity and theory-to-code trace (runu1_coeffs.py):
- z_0, z_1, z_2: series.taylor(p64, u64, x, 2) in float64 (line 50). Coefficient j of the recursion uses orders <= j only, so these are the first three of the parent's order-32 series.
- a1, a2, b11, b12, b22 (lines 51-53, divided by N = batch x positions, line 70): the loss in oh1.batch_loss_grid is 0.5 * sum over outputs, mean over batch and positions, so r0.z_j / N and z_j.z_l / N are Theorem 2.6's a_j and b_jl. Then phi_2 - phi_1 = eta^2 a2 + eta^3 b12 + eta^4 b22 / 2, as the contract's Identity.
- t1, t2, t3, S, S_F, phi_1', phi_2' (lines 113-118): 2 a2, 3 b12 eta_1, 2 b22 eta_1^2, their sum, the same with F's sums (normalised by the total N over the 64 chunks of 32), a1 + b11 eta_1, phi_1' + eta_1 S. All as contract lines 30-37 and 46.
- Changed set, deciding term, T1FRAC, T3SHARE (median of |t3/S|), AGREE, reading thresholds (lines 119-169) match contract lines 53-56. move uses the stored eta_1, eta_2, which already carry the parent's same-step rule.
- C1 (lines 71-82) repeats the parent's order of rules: line_scale(k) = oh1.line_min on zs[:k+1] with the end-point rule, then the same-step snap; tolerance 1e-5 x stored cap; NaN fails. C2 (lines 83-90) reads the parent's D["Cdes"]["L1"][0] over F at batch 0 with the same per_seq_loss. C3 (lines 70, 97, 190-200): finite coefficients, parent md5, state md5s against the parent's meta.
- Saved-file fields used (meta loss/seed/smoke/batches/F/states; raw k<k>_u1 eta, top, D) are the ones lsord_onestep.main and run_dir write.
- No readout is printed before every state's checks have run (line 204).

Wrapper (run_runu1.sh): same pattern as bench/run_lsord.sh; every refusal precedes wc_begin; contract md5 and pins checked. The six pinned md5s were recomputed here and match (lsord_mse.pt be6b7aff, four states, soap.py d90c23e2). The grep list passes C1/C2/C3, STATE, T1FRAC, T3SHARE, AGREE, READING, INVESTIGATE and RUNU1 lines. bash -n passes. run_specs commands agree with the wrapper's mode and device checks; mem_mib 6000 on the GPU label.

Run here: the held script's CPU smoke (login CPU, 4 threads, RUNU1_SMOKE=1, modules from bench/, output to a temp folder since removed): exit 0, "RUNU1 OK mse: 1 states (smoke: C3 only, no reading)", wall 1 s. It imports, loads the parent file and state, reads the stored fields, computes and saves. Its C1/C2 differences are expected (CPU draws) and are not judged. The wrapper itself was not run (it needs the installed, committed files). C1 and C2 are first tested on the GPU run; a failure exits 8 before any reading.

Non-blocking:
1. node/predict_score.py reads column-0 PREDICT lines of RUN.u1_theory.md committed before the run start. The two predictions sit bulleted in the contract (lines 59-60) and no RUN.u1_theory.md exists, so they will not be scored by script; the theory role scores by hand, or writes them into its note before the run. Not a property of this diff.
QUOTE: bs_optimizer/theory/inbox/RUN.u1.md | - C3: every coefficient finite; `lsord_mse.pt` and state md5s as stated.
