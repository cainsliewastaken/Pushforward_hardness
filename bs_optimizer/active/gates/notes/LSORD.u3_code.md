# LSORD.u3: code review of held/LSORD.u3/code_r01 (code expert fork, job 20261214-064353_LSORD.u3_code_review_9d23, 2026-12-14)

HEAD: 7c4dde39 (job); 87978b14 at the time of writing
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.md md5 f561ea5731eee103e3a480cedb91d636 (recomputed)
Staged: $SCRATCH/hn_logs/held/LSORD.u3/code_r01/ (diff md5 96d9cb646136750fbcb625ad7dc496f4 = md5 of MD5SUMS); lsord_onestep.py 0c9333a0, run_lsord.sh 9825a2d8, both match MD5SUMS; bash -n passes.
VERDICT: PASS (no must finding)

## RULINGS (best_step/BEST_STEP.md)
L21 (no partial sum as a result) is obeyed: the orders stay truncations of the scale rule. §8 L191 (nothing about more than one step) is obeyed: one step is read. No computed quantity changes.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | 1e-4 is a disclosed convention

## Change against the installed files, by full diff
- lsord_onestep.py: U_TOL = {ppool: 1e-6, const: 1e-4} (the dict of bgprior_align.py L56); CE branch of check_e1: an absent or other gain_rule stops with INVESTIGATE; U is bad unless du <= U_TOL[rule]; the E1 line prints rule and level; the returned dict carries gain_rule and u_tol; docstring. MSE branch, arms, scales, caps and decision rule: unchanged.
- run_lsord.sh: CONTRACT and CONMD5 = this contract; mode ce writes ce_r2 and ce_r2_wrap; header comments. Nothing else.
This is contract "Code" items 1 and 2.

## Trace (R-H1, R-H1b)
The changed quantity is a consistency check, not a theory object: du = max |rebuilt u - u_taken| / max |u_taken| over all tensors, as before. No arm uses the rebuild (dirs = u_taken).

## Run here (login CPU, no GPU; a reading of the code, not a result)
Imported the staged module (YDEV=cpu, YLOSS=ce), loaded the three pinned CE states, called check_e1:
- saved gain_rule: const at a2 k=60, 100; ppool at a1 k=300; step_log eta_star present and reproduced to rel 9.9e-05, 1.9e-04, 5.0e-04.
- as staged, U check 3.45e-04, 4.73e-04, 2.60e-04 misses on CPU and stops with exit 8 (the contract says CPU misses).
- gain_rule "other" stops with exit 8 and names the known rules.
- with U_TOL raised in memory only, the pass path returns at all three states and the dict is JSON-serialisable.
The run left a __pycache__ in code_r01/; I removed it.

## Launch path (lsord_ce_r2, run_task.py)
- State md5s and contract md5 equal the wrapper's pins; the contract is tracked; bso_LSORD/ce_r2 and ce_r2_wrap do not exist; bench has no uncommitted change.
- The install waits for runs in flight (pipeline.install, runs_in_command). RUN.u1's run imports lsord_onestep: none of the names runu1_coeffs.py uses (load_states, per_seq_loss, line_scale, TF32Off, md5f, rel, fin, stop, constants) changes, and it does not call check_e1. LSORD is DONE, so its installed run_lsord.sh being replaced stales no live task.

## Non-blocking
N1. The GPU U values at these states (a2 about 6e-06 and 3e-06, a1 k=300 0) are taken from the contract's cites (DF79, DF82, node/bgprior_align.log), not read here. A miss stops before any arm.
N2. CE code after E1 has not run on GPU. It is unchanged from the reviewed 793a6983.
N3. Wording: lsord_onestep.py L2 still names the parent contract and its md5.
N4. Pre-existing: du = max(du, x) drops a NaN x, so a NaN rebuild would pass E1. It touches only the check; the arms' E3 finiteness checks are separate.
N5. The PREDICT lines are in the contract and no LSORD.u3_theory.md exists; node/predict_score.py reads theory notes, so the scoring of lsord_ce_r2 falls to the theory scoring job.
N6. lsord_ce (exit 8) has no gate condition here; the active audit's request for its INVESTIGATED line stands.

CODE: PASS
