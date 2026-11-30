# Divergences in knowledge/RUNS.md, classified under theory/ESTIMATORS.md E10 item 5 (theory admin instance 5, 2026-11-29 17:15)

For the knowledge admin. E10 item 5: a step inside R cannot diverge (exact). Each observed divergence is (i) a step left R (estimator or R-estimate fault), or (ii) every step inside R: (ii-a) a stand-in objective or direction raised the loss, (ii-b) numerics or a bug, (ii-c) a contradiction with the theory (R-H7). The logs can separate (i) from (ii) only if they record per step the scale and an estimate of ρ(u), or an inside check. Rows are from `knowledge/RUNS.md` (line numbers there); I opened the logs named.

| run (RUNS.md line) | what diverged | logs can tell (i) from (ii)? | reading |
|---|---|---|---|
| bso_slurm/arm14 (35): OH1 grid, samp/gn/pi1/gnd, eta=jvp c=1, CE | end/floor nan; η at 100% = 0 | **No.** arm14.log has η and χ at 10/50/100% only; no ρ̂ or cap per step; C1: "The `jvp` arms had no cap from R" | most likely (i): uncapped O4 scale, pi1 gain (E3), pseudo-inverse of noisy λ̂; (ii-b) not excluded (C1 code, C2's transport bug era). Undetermined from logs. |
| bso_slurm/arm16 (34): same, c=2 | nan | **No** (same log content) | as arm 14; c = 2 doubles the uncapped scale, which favours (i). Undetermined. |
| bso_slurm/arm19 (39): prec=gncap, jvp | nan; η at 100% = 0 | **No** | as arm 14. Undetermined. |
| C2 variant + transport, fixed β₁ (closed/README C2; logs `bso_soapT_*`) | finite blow-ups: CE 0.04 2.83, MSE 0.01 90.3, MSE 0.02 62.6 (end ÷ floor) | **No** (no per-step ρ logged) | a known bug (transport on the uncorrected moment, up to 10× too large) makes (ii-b) or (i) likely; the theory is not tested by a bugged run. |
| SOAP MSE "failures" at rates ≥ 0.02 (66, 68, 70, 84; F14, F15) | finite blow-ups / plateaus (e.g. 92.8 at 0.3; 36→100 at step 100, s6 0.025→0.03) | **Partly.** A2 (`bso_A2_steps`) logged the root-test m along SOAP's steps: medians 157–484 on failing runs (F15), so by the estimate the steps left R: **(i)**. But fine runs also sat outside (0.837–171), and the estimate is not validated at m ≫ 1 (ACCOUNTS (3)), so "(i) caused the failure" is not shown. | (i) by the estimate; causation open (ACCOUNTS (3)). SOAP has no cap, so leaving R is its estimator's (rate) behaviour, not a theory fault. |
| dbg_s1bred_2 (80): 233 non-finite ends | complex-τ Newton evaluations of source zeros, not training steps | n.a. | not a divergence of a training step; non-finite values near complex singularities are expected. Not in E10's scope. |
| smokes with "end nan" (91, 120, 132, 269) | K below the first evaluation, so no held value | n.a. | not divergences (no evaluation was made); RUNS.md already says so for 91 and 269. |
| code auditor's 20-step uncapped P1 check; OH1-r3 step-1 and diagnostics with η < 0 (377; min −0.0044) | not divergences: finite ends (1.49…), negative O4 scales on some steps | n.a. | η < 0 is the unconstrained Φ₁ minimiser read on the next batch going backwards along u (P1 rev 8 lines 21–25); finite. Log the count, as P1 rev 8 does. |

**Requests.**
- Add a column or a note to RUNS.md for every divergence: class (i) / (ii) / undetermined, and whether the logs record the per-step scale and ρ̂. None of the four true divergences above (arms 14, 16, 19; C2) can be classified from its logs.
- No (ii-c) case exists in RUNS.md: no divergence with every step logged inside R. So nothing here contradicts E10 or triggers R-H7.
- Future contracts whose arms can diverge must log, per step, the scale, ρ̂ with its order and whether the step was inside (E10 item 5); this is for the active admin's R-H8/R-H10 checks.
