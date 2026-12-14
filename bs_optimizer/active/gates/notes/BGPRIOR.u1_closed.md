# BGPRIOR.u1: closed audit (closed role, dispatcher fork, job 20261214-060614_BGPRIOR.u1_audit_c61f)
CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u1.md md5 3809eb710b3dd2a091c0731ed4967e17
HEAD: 0cc62334
DECISION: which design item on the carried prior is studied next: the previous step's scale (slope estimate, curvature estimate, order or cap), or the direction G̃⁺m⁻ having moved away from the previous step

## RULINGS (best_step/BEST_STEP.md)
- §1 "No damping value, radius or fraction as an input ... no partial sum is a result." Obeyed: nothing is set; the order-1 terms are stated as a truncation and the remainder is read.
- §8 "Anything about more than one step or about the final loss." Obeyed: one previous step is read; nothing is claimed about training.

## First item, R-H0c: NOT_DONE_BEFORE
Searched closed/INDEX.md (rows OH1-OH5, OH1v5, CR56) and closed/SUMMARY.md, records/closed/bgprior-align-CR56.json, closed/inbox/bgprior-align_CR56.md, records/facts/bgprior_align.json, DF82, knowledge/INDEX.md and ASSETS.md (end slope, previous step, carried prior, BESTGAIN states, OH1 v4 logs), active/inbox/2026-12-14_CR56.r1.md. No entry reads the previous step's end slope S, or H0, Q, H0x, Qx at these states. The question is new. One part of it, whether the cap acted on the previous step, is already answered by saved logs (M2).

## Row
R-H9: PASS. Nothing is closed or shelved.
R-H14: PASS. New task on a new difference; no directory move. CR56 went held -> reopened once, with DF82 new.
R-H5: FAIL (M1, M2, M3).
R-H1: PASS. ce_s5_a1.json and ce_s5_a2.json have xfit=1, eta=jvp, jsub=32, trans=gnd, cap2=1, rcap=0.999, so eta = num/den on the step's xsep sequences and the carried prior includes the transport, as the contract uses them. Identities 1 and 2 re-derived: they hold.
R-H3: PASS. The curvature terms are stated as order 1 and the remainder is a printed term.
R-H4: N/A. No published optimizer is compared.
R-H11: PASS. L85 labels the fact 1 seed (5), CE, preliminary.
R-H0p on this row: FAIL only through M2 (L12 and L51 carry the cap, the edge of R, as a candidate cause and design item); no other option treats R or the cap as a choice.

## Required fixes
M1. CR56 is stated as on hold and not revived (L20, L88). It was reopened before this draft was committed (records/closed/bgprior-align-CR56.json, 023ae250, 06:00; this contract 1fca5727, 06:05), and CR56.r1 is now drafted (53477559, after this job's HEAD). CR56.r1 contracts the same replay: the same two runs and the same steps 59, 60, 99, 100, 299, 300 and 59, 60, 99, 100. It plans to reuse this task's states "if they exist", into its own folder otherwise. One product needs one run (R-H0b, R-H5). Fix: name CR56.r1; say which task makes the states, in which folder, and that the other reuses them; say what each reads differs (end-slope split here; seen batches and untransported prior there). The CR56.r1 audit should hold it to the same.
M2. L19 says the run's step records are every 10 steps and L67 says it is not known whether step 59 of arm 2 was capped. Both arms' jsons hold one record for each of 600 steps (res[0].info.steps_log: eta_star, eta, capped, rho32, g_ew, ...). Read here: capped = 0 at steps 59, 99, 299 of arm 1 and 59, 99 of arm 2, eta = eta_star at each; the cap in arm 2's steps 51-60 is step 51. So K = 0 at all five states before any run: cite the records in Needed?, drop the cap from the decision options and the outcomes (K stays as the code check), and remove the L67 cap prediction.
M3. Lookups (L87-L88) lacks the WORKER_GUIDE section 4 parts closed checks: the on-hold entries consulted (OH3, OH5, OH1v5 wait on BGPRIOR; CR56 as in M1), what is different, the reused and produced assets with paths (BESTGAIN states, the new k-1 and k states, the read's output), and the movement-history line.

## Non-blocking
W1. The remainder term is named R (L26, L48-L50), the project's symbol for the region of convergence; it also holds the residual-curvature part, not only higher orders. Rename it.

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | R-H0c closed: not_tried. CR56 (closed/INDEX.md L30, on hold until BGPRIOR is DONE) reads the prior
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | the BESTGAIN states hold step k only, and the run's step records are every 10 steps.
QUOTE: bs_optimizer/active/inbox/2026-12-14_CR56.r1.md | saving steps 59, 60, 99, 100, 299, 300 (arm 1, stop 300) and 59, 60, 99, 100 (arm 2, stop 100)
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
VERDICT: BLOCK
