# BGPRIOR.u2: closed audit (closed role, dispatcher fork, job 20261214-111112_BGPRIOR.u2_audit_55c3)
CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u2.md md5 cdbc12613fcd44261888fa627ec9aae6
HEAD: 213ae5d0
DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error, and whether it is the part BGPRIOR.u1 names on cross-entropy

## RULINGS (best_step/BEST_STEP.md)
- §1 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: nothing is set; the order-1 terms are a stated truncation and the remainder is one of the terms read.
- §8 "Anything about more than one step or about the final loss." Obeyed: one previous step is read; nothing is claimed about training.

## First item, R-H0c: NOT_DONE_BEFORE
Searched closed/INDEX.md (OH1-OH5, OH1v5, CR56, MSEgap:q2, R15, A3) and closed/SUMMARY.md, closed/TRIGGERS_2026-12-01.md §4, knowledge/INDEX.md and ASSETS.md (BGKSTEP, LSORD, BGPRIOR rows), DF82, DF88, DF97, records/facts/bgprior_align_mse.json, the BGKSTEP, BGPRIOR.u1 and CR56.r1 drafts, and bso_BGKSTEP/bgkstep_mse_a12/out. No entry splits the previous step's end slope S into its terms, or reads H0, Q, H0x, Qx, at these states. CR56 never ran; CR56.r1 and BGPRIOR.u1 are cross-entropy. The question is new on squared error.

## Row
R-H9: PASS. Nothing is closed or shelved.
R-H14: PASS. New task; no directory move.
R-H5: PASS. Not a repeat; the difference (squared-error states) is stated; closed, on-hold and active entries are named correctly. Saved output the Lookups omits is in W1 and W2; neither holds θ_99, θ_299 or their xsep terms, so the replay and the read are needed.
R-H1: PASS. K = H0x + Qx = (1 - eta/eta*) H0x and S = -eta alpha/(1 - eta) re-derived; the table's S values follow from the logged eta and DF97's alpha. Logged records read here: eta 0.0090966 / 0.0108227, capped 1 / 0, rho32 0.0091057 / 0.14361 at steps 99 / 299; BESTGAIN MSE state md5s 95b5fd92 / 95fad7bd and mse_s5_a1.json md5 a0bf2041 match.
R-H3: PASS. The curvature terms are stated as order 1; the remainder is printed.
R-H4: N/A. No published optimizer is compared.
R-H11: PASS. Done means labels the fact 1 seed (5), MSE, preliminary.
R-H0p on this row: PASS. No option or reading treats R or the cap as a choice; K is a logged-cap term.

## Non-blocking (wording; no round)
W1. DF88 (bgkstep_mse_a12, arm A2 = OH1 v4 arm 1, replayed to 1e-15) is not named. Its steps_A2.json logs alpha_t at every step 2-100: minus the gradient of the step's own 32 xsep sequences dotted with G~+ m- at theta_k (bench/bgk_run.py, rec["alpha_t"]), so by the contract's identity its sign is minus the sign of step k-1's end slope on that fresh batch. Read here: negative at 3 of 99 steps (34, 91, 99), and 63.0 at k = 100. So "stopped short" is the usual case on these batches up to k = 100; step 98, one step before the one read, went past on its next batch. The "What saved output already answers" section and Lookups should cite it; the fact should set its two states beside it. It does not give the split. BGKSTEP's states (ASSETS L333) are every 10 steps and do not replace the replay.
W2. R-H0b and the R_N prediction do not cite DF69 and DF74: on MSE, at four saved OH1 v4 states (MSEgap_B's), the order-2 line scale did not beat order 1 by 2 SE on the current direction, and c* was 0.93-1.08 at k = 100, 300. Different states and direction, so it does not settle R/S.
W3. The A3 sentence gives the wrong reason (also the active note's S3). S at the end of a step is a scale-short-or-past reading. closed/TRIGGERS_2026-12-01.md §4(b) needs at least 2 states on each loss: saved output gives CE past at 3 and MSE short at 1 uncapped state (k = 300; k = 100 is cap-set), so it has not fired, and this run adds no state to the count. If the read ends with the two losses named by different terms of the scale, the theory scoring fork checks trigger (c).
W4. The remainder is named R, the project's symbol for the region of convergence; rename it (as BGPRIOR.u1's W4).

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | R-H0c closed: not_tried. No closed item read the previous step's end slope.
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | What no saved output holds is why the slope at the end of each step has that sign
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | A3 (closed): no scale-short-or-past trigger is read here
QUOTE: bs_optimizer/knowledge/INDEX.md | states at t = 10…100 saved
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS
