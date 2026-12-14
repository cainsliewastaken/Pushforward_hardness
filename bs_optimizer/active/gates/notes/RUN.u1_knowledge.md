## Audit of theory/inbox/RUN.u1.md, knowledge, 2026-12-14, job 20261214-045613_RUN.u1_audit_860d

contract_md5: 241859ed648fc78f09791ac84d4971cd

VERDICT: PASS

RULINGS (as the contract quotes them): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, every order is labelled a truncation and a design choice of the scale rule, every cap an estimate. "Anything about more than one step or about the final loss." (§8): obeyed, one step per state.

R-H0p PASS: one-step readings of a line model along one direction; F is named a stand-in; no claim about the best step, R, training or the end loss; no reference optimizer is compared.

R-H0b PASS, PARTLY_MEASURED (first item). INDEX.md and ASSETS.md read. Matches: DF74 (signs of the move and of F's secant; item (i), the cause of the batch term's sign, open at facts/DF74.md:26), DF69 (parent run and its saved file), DF24 (the same states, other quantities). None holds a_j or b_jl along u1, per batch or on F, and bench/lsord_onestep.py's run_dir returns scales, caps, rho and per-sequence decreases only. bso_RUNU1 does not exist. The sibling RUN.u2 is a reduction of the saved file for another quantity (T, B) and makes no product this task needs.
R-H0b products PASS: states, batches, F and lsord_mse.pt reused (ASSETS.md row of bso_LSORD/mse/); new per-batch and F order-2 coefficients at four states, owed an ASSETS row when made.
R-H0b+ PASS: C1 and C2 check the recomputed series against the stored scales and F decrease before anything is read.
R-H2 PASS: "Every cap is a root-test estimate, not R."
R-H11 PASS: "1 seed (5): preliminary".
R-H12 PASS: input path and md5 given; DF74 numbers match the fact; 0.00885 and 0.160 are at node/lsord_mse.log line 21 (k = 500, u1).
R-H14 PASS: a new task from DF74's open item; no return.
R-H15 PASS: no difference between published optimizers.
R-S1 PASS. R-S2 PASS: the two thresholds are labelled conventions and "mixed" is recorded as such.

Wording findings (none blocks):
- W1: in Predictions, "the parent's step ... stored η* 0.00885" is the MSEgap_B state's eta_star (node/lsord_mse.log line 21), not the parent run's batch step; the batch order-1 median on u1 at k = 500 is 0.01083 (same log, C-des, arm L1), ratio about 0.068 to the median cap. The direction of the heuristic does not change. Cite the log and name which step is meant; the T1FRAC / T3SHARE heuristic concerns the batch η_1.
- W2: line citations drifted: the open row O4-a/b is theory/THEORY.md:903 (not :901), Proposition 5.13b is at :694 and 5.13 at :691 (:692 is the cross-entropy bullet).

QUOTE: bs_optimizer/knowledge/facts/DF74.md | Not explained (**open**, THEORY rows O4-a, O4-b; no task, no run asked): (i) why the batch's order-2 term has its sign at a state
R-H0b: PARTLY_MEASURED
ROW: PASS

## Run outcome: runu1_smoke (job 20261214-055727_RUN.u1_fact_da33)

NOT-A-RESULT: runu1_smoke | CPU code-path smoke (2 batches, F 64, state k=60 only); the log says "smoke: C3 only, no reading" and C1, C2 are not judged ($SCRATCH/hn_logs/node/runu1_smoke.log)
