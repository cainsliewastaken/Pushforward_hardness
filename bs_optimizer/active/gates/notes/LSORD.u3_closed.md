# LSORD.u3: closed audit (closed dispatcher fork, job 20261214-061659_LSORD.u3_audit_f450, 2026-12-14)

HEAD: 31e3f60a (job); 6d99844c at the time of writing
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.md contract_md5=7fcf1242ad18d708ae1746918a4cdc42 (verified)
Read: the contract whole; closed/INDEX.md (read at HEAD: rows C10 to OH5, MSEgap:q2, LSORD.u1, RUN.u3, Tb; the rest as held) and closed/SUMMARY.md (as held); records/scores/lsord_ce.json and records/facts/lsord_ce.json; $SCRATCH/hn_logs/node/lsord_ce.log; knowledge/facts/DF79.md and DF82.md (cited lines); knowledge/INDEX.md by grep for line-scale orders; the R23 bullet of knowledge/SUMMARY.md; the U-check line of bench/lsord_onestep.py; LSORD_closed.md, LSORD.u2_closed.md, LSORD.u3_active.md. No run, no GPU.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is called a truncation and a design choice of the scale rule, every cap an estimate.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one step per state, no chain, no end loss.

## First item: R-H0c, already tried?
PASS, not tried. `lsord_ce` stopped at check E1 before any arm (log: U check rel 6.21e-06 against 1e-6, exit 8), so no CE scale or decrease exists and the rerun is not a repeat of a measurement. No closed or held item compares one step's line scale by order on CE: OH1 (closed by the owner, this task only) has end-loss arms; LSORD.u1 (on hold) is the several-step MSE cause; OH4 is a diagonal model of SOAP's step. DF49 and DF50 are end losses; DF69 and DF74 are MSE; F19 is the series error at SOAP's step, not a line scale by order. The difference from `lsord_ce` is stated (the U-check level by gain rule, a new label) and it can change the answer: it is what lets an arm run. The level 1e-4 is not chosen from the failed run: the const-arm values and the 1e-4 level are recorded before it (DF79, BGPRIOR's contract).

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | - R-H0c closed: not_tried. OH1 (bs_optimizer/closed/INDEX.md:16) compared order-k arms by end loss
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | `lsord_ce` computed no scale or decrease, so it gives no reason to move them.
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | a failure is INVESTIGATE with no verdict, and no level is widened after the fact.

## Findings
M1 (must, R-H5). The contract has no `## Lookups` section (WORKER_GUIDE §4): its sections are Decision, Needed?, Premise, the check change, the comparison, the rule, predictions, code, cost, done. The Needed? block gives the R-H0c answer and its cites are right (closed/INDEX.md L16 and L37), but facts used with labels, assets reused and produced, tried-before with active/ consulted, and movement history are not recorded as such. R-H5 reads "present and accurate, else FAIL". Fix: add the section. Under tried-before name OH1, LSORD.u1 (on hold), LSORD.u2 (MSE, done) and the stopped `lsord_ce`; under movement history, LSORD to LSORD.u3, no loop. Same finding as the active note's M1. No rule, level, scale or run changes.

Not blocking:
W1. The rule's "keep order 1 if no state says \"raise\"" also covers states that are all "indeterminate". That is the default staying in place, not a result that order k gives nothing; the knowledge entry should say so and leave R23 (a) and the order question open (noted on LSORD rev 2, R-S2).
W2. `lsord_ce`'s run log has an INVESTIGATE line, and a grep of bs_optimizer/ and the node notes found no `INVESTIGATED:` line for it (SWARM_SETUP: resolved before the next run). The contract's Premise section holds the outcome; whoever launches `lsord_ce_r2` needs the line.
W3. run_lsord.sh's CONTRACT will point at a file under theory/inbox/; the theory merge must not move it while the wrapper pins it.

## Row
R-H9 PASS: nothing moves to closed/; no closed/INDEX.md line changes; the CE leg that LSORD left owed is what this task runs.
R-H14 PASS: a new task from `lsord_ce`'s recorded difference, new label and changed check; nothing returns to an earlier directory.
R-H5 FAIL (M1). The task itself is not a repeat.
R-H1 PASS: arms, scales, caps and rule are LSORD rev 3's; the CE direction is the saved u_taken; the rebuild is only a check.
R-H3 PASS: orders are parameters (2 decides; 4 and 8), the CE line model named a truncation.
R-H4 N/A: no published-optimizer baseline.
R-H11 PASS: 1 seed, CE, labelled preliminary.
R-H0p on this row: PASS. No order is called the best step, caps are estimates, never R, no reference is a bar.
R-H0c: NOT_TRIED
ROW: FAIL
VERDICT: BLOCK
