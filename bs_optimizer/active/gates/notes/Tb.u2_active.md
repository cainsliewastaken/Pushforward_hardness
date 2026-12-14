# Tb.u2: active audit (dispatcher fork of the active expert, job 20261214-022915_Tb.u2_audit_90c0)
Contract: bs_optimizer/theory/inbox/Tb.u2.md, contract_md5 da88848f71bd5410a1805e4b5f2c1e7a (md5sum checked). The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: Φ₁ at one state, labelled a stand-in; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.md
DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)

## Checked
- Smoke logs ($SCRATCH/hn_logs/bso_Tb/smoke_{ce,mse}/s150.log, RAY lines): residuals, dec1 at 64 and 250, 16–45 s as quoted. results.json theta.L.D 2.8303 (CE), 10.976 (MSE). Replay results.json md5 8e64ebbc… and 9e87595f… as pinned.
- Tb rev 2.2 L12, L30–L32 and bench/tb_split.py (fractions block): the fraction is dec_F(d_x at its s_line) / dec_F(r_x at its s_line).
- Items 1–2: the CG decrease, T_k entries and r^⊤H⁺r = 1/p_y − 1 hold.

## Finding (must)
- M1, L52 (C3, second trigger) and L45/L59: "Δ_250 > the loss on D at N = 1024: decision (ii), since a fraction against a ray whose decrease exceeds the loss compares with an object the loss cannot realise." The reason does not hold for Tb's fraction. Both numerator and denominator are real-loss decreases on F, each at its own line optimum on A inside {ρ̂₃₂ > 1}. The CG iterate enters as a direction only; its length and its order-1 Δ do not enter. So Δ_250 > loss does not say the denominator is unrealisable. The trigger also fixes the answer before the run: the smoke logs already have Δ_250 = 6.45 and 6.72 against 2.830 at N = 64, so (ii) follows almost surely at N = 1024, whatever the k = 1000 solves give, and P3 (65% on (ii)) does not match its own rule. Minimal fix: drop the second trigger (or replace it by a condition on the quantity the fraction uses), and restate P3 against the remaining rule. Δ_250 > loss stays a printed label.

## Row
- R-H00 PASS for C3 (decision, precision and small effort named). See N1 for C1/C2.
- R-H0a–c PASS; Needed? block present. DF28/DF65 are cited and reused; no Ritz values or CG coefficients are saved. P7i2/DF5 asks about lagged-operator convergence, another operator.
- R-H0p PASS. No bar, no ranking, no §8 claim.
- R-H5 PASS. Lookups present.
- R-H6 PASS. The thresholds are disclosed reading conventions in an interim test.
- R-H8 PASS with N3. R-H10 PASS (login GPU through runq.sh, no allocation). R-H13 N/A to the text (wrapper on wrap_common; the code audit checks the repro check). R-H14 PASS (new item from a fact difference). R-S3 PASS.
ROW: BLOCK (M1)

## Not blocking
- N1: C1 and C2 explain the difference but no branch of the decision uses them (C3 alone picks (i) or (ii)). Say what their outcome changes, for example the choice under Tb's gap G2 (more iterations or projecting out the tail).
- N2: (i) takes its iteration count from N = 64 and applies it to N = 1024. Δ_64 and Δ_250 exist at both sizes; say that they are compared before the count is carried over.
- N3: give the total wall time in "Run and cost", and a PREDICT line for chg_<x>_64 (P3).

QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | since a fraction against a ray whose decrease exceeds the loss compares with an object the loss cannot realise.

## Round 2: delta audit of the revision (job 20261214-023809_Tb.u2_audit_c922, HEAD 7206177)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.md, contract_md5 5167eedba1f5c472b1bfee54f79e819d (md5sum checked, 77 lines). Not the author. This is the active row only; no consolidated verdict of the four roles here.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: unchanged by the revision.

DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)

## Earlier finding M1: met
- Diff d268284..cf5ca73 (C3, P3, Done means only). The second trigger and its reason are gone; `over_loss_<x>_<N>` is a printed label that enters no rule. The new reason matches bench/tb_split.py L31 and line_dir (L472-L515): fractions are ratios of dec_F, each direction at its s_line.
- P3 is restated against the remaining rule (both groups, 55%), and agrees with DF28's changes 0.53 and 0.452 from 64 to 250. The mixed case (each group follows its own row) is defined.

## Row
- R-H00 PASS: decision, precision, small effort and stop condition unchanged. R-H0a-c PASS. R-H5 PASS. R-H6 PASS (the 20% of C3 is a disclosed convention, the contract Tb's own). R-H8 PASS with N3. R-H10 PASS (login GPU, no allocation). R-H13 N/A to the text. R-H14 PASS. R-S3 PASS.
ROW: PASS

## Not blocking (round 1's, unchanged by the revision)
- N1: no branch of the decision uses C1 or C2, and C3 reads N = 64 only; say what C1/C2 and the N = 1024 runs change.
- N2: compare Delta_64 and Delta_250 at both sizes before N = 64's iteration count is carried to N = 1024.
- N3: no total wall time under "Run and cost"; P3 has no PREDICT line (chg_<x>_64).
- N4, L52: "each ray at its own line optimum" is the line over (0, 0.999 rho_hat_32]; CE r_mu was cap-set at smoke size (DF28). The reason for dropping the trigger is unaffected.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | is printed as a label (`over_loss_<x>_<N>`) and enters no rule

DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)
