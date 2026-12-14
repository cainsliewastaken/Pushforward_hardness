## code review of held/BGPRIOR/code_r01 (diff md5 9b9674a917903889d2f33cdb4d004348), contract f9721c2a9d7cd86389e5f17272744337, job 20261214-025315_BGPRIOR_code_review_531e

### RULINGS (BEST_STEP.md, as quoted in BGPRIOR_theory.md L8, L9, L12; obeyed by the code?)
- "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Code: design steps and fits carry the design's two-sided guard at 0.999 rho^_32, printed "cap-set", never "inside R". Obeyed.
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Code: the order-1 fits only choose coefficients (labelled truncation in summary.json); every scored J is the real loss on F. Obeyed.
- §8 "Anything about more than one step or about the final loss." Code reads one step at saved states only. Obeyed.

### Files
bgprior_align.py 0c45e127, signfit.py 5e16f371, run_bgprior.sh 968729b3 (MD5SUMS agree); CONMD5 in the wrapper = the contract's md5 at HEAD; bestgain_grid.py 109620eb, bestgain_save.py 109dd186, oh1.py d627076d unchanged.

### Estimators (R-H1): quantity, definition, code, agree?
- u(g) = -G+(m- + g nu_b), one back-projection: bgprior_align.py L214-L216 = bestgain_grid.py L170-L171; pinv tolerance L201-L204 = grid L162-L165. Agree.
- nu_b: two-halves gradient, P(g^) - m- (L345-L351 = grid L206-L212). Draws under TF32 off with the grid's seeds, jsub = B checked (L493-L503, L579). Agree.
- eta*^, rho^_32 of design steps (L385-L393): numerator and point set as grid design() L224-L253. CE den is the same expression in another multiplication order (finding 1).
- alpha = gbar_F . G+ m-, per-sequence JVP and SE, cos_G (L271-L294); the F-gradient value agrees in the smokes (54.3061 = 54.3061). Agree.
- H, r on span{a, b} by JVP on b's xsep sequences (L255-L268, L354-L357) [truncation order 1]. Agree (oh1.py L1037-L1048).
- free / same-sign / family fits (signfit.py L41-L86), cond guard 1e8, ca_count, rules (b), (a), delta_s, floor flag, outcome, decision, part-3 condition (L89-L133): match contract L81-L83 and L114-L121.
- contrasts: bg.e12_crossed over (8 batches, F). "0.1 beaten" from d01_05, d01_10 at 2 SE. Agree.
- U CHECK levels by saved gain_rule, SCALE CHECK at g 0, 0.1, 1.0 to 1e-6 with state-md5 match, gates on GPU only (L224-L236, L297-L328). Agree.
- line optimum (readout): 25-point log grid per sign to 0.999 rho^_32 on A, V = sign(s_A)(eta* - s_A), SE from batches and 4 quarters, key as specified; runs after summary.json is written and is read by no rule (L447-L490, L594-L613). Finding 2.

### Contract trace items
1 two-sided cap: oh1.py L1076-L1080 = design_cap (bestgain_grid.py L125-L128); fitted directions use design_cap(1.0, r32) on the whole direction (L375-L377). 2 done above. 3 done; a and b enter the fits only. 4, 5 signfit.py as above. 6 overlaps incl. A and the cap pool (L506-L520). 7 pool is loaded, hash list checked against the saved one (L557-L561); replay keeps bestgain_save.py's own pool check. 8 MSE smoke 45 s on login CPU. 9 every PREDICT key of BGPRIOR_theory.md L99-L120, L223-L227 is printed as written; gbest_lo_k<k> from gridcheck (L158); predict_score reads the number after the key. 10 as 1. 11 State.u_check and gridcheck L136-L145 use the saved g. 12 signfit.py L99-L107. 13 as above; smoke printed a3b_opposite_sides = 0. 14 run_bgprior.sh L154-L167: BGKSTEP OK, REPLAY OK, keycheck, md5s printed, else replay (finding 3).

### Wrapper
Refusals precede writes (wrap_common); chain on "BGPRIOR OK" matches the run order; not-run record when part 3's condition is false; gridcheck accepts exit 3 only for the STATE U CHECK lines at const states within 1e-4. Run specs in the task record match the modes' argument counts. Replay-behind provenance files exist and name bestgain_save.py 109dd186.

### Checks run
The author's smoke logs ($SCRATCH/hn_logs/held/BGPRIOR/dbg_code_r01/) read: align, align_mse, grid_ce_a2, grid_mse_a2, replay, align_mse_a2 end BGPRIOR OK. Added one login-CPU run (dbg_review_r01/align.log, 61 s): CE align against the CPU-made grid_ce_a2 json: SCALE CHECK at a2 k60 1.74e-7, k100 6.81e-8 (level 1e-6). The a1 comparisons against GPU-made jsons differ on CPU (other draws) and are readouts there. No GPU run; the GPU SCALE CHECK against the arm-1 jsons is first exercised by the gated labels.

### Findings (none a must)
1. bgprior_align.py L268: (pr*d1*d2) rounds unlike the grid's pr*(dz**2). pr*(d1*d2) and the matching product of means would give the grid's bits; the CPU check above passes at 1e-6 as written.
2. bgprior_align.py L458-L459: s_A is a grid point (neighbours a factor 1.47 apart) and V's SE has no term for that. This is Tb's s_line grid, as the contract names it, and no rule reads it; a fact from it should say so.
3. bgprior_align.py L108: keycheck does not test that a BGKSTEP state uses bestgain_save.py's step index (theory's wording item); the contract's item 14 does not ask for it and BGKSTEP has not run.
4. run_bgprior.sh L66: the 7-state task decision is printed only by the conditional modes; the unconditional labels print per-loss outcomes. The plan launches the conditional modes in either case.

Verdict on code_r01: PASS.
CODE: PASS

DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | u(g) for the design steps at g ∈ {0, 0.1, 0.5, 1.0}, for the SCALE CHECK and for u(0.1) is one back-projection

Line citations corrected (checked by grep): the oh1.py step scale is L1033-L1057 (not L1037-L1048) and the two-sided cap is L1075-L1078 (not L1076-L1080).
