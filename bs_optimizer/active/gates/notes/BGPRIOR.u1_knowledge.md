# BGPRIOR.u1: knowledge audit (knowledge role, dispatcher fork, job 20261214-060613_BGPRIOR.u1_audit_4d60)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u1.md md5 3809eb710b3dd2a091c0731ed4967e17
DECISION: which design item on the carried prior is studied next: the previous step's scale (slope estimate, curvature estimate, order or cap), or the direction G̃⁺m⁻ having moved away from the previous step

## RULINGS (best_step/BEST_STEP.md)
- §1 "No damping value, radius or fraction as an input ... no partial sum is a result." Obeyed: nothing is set; the order-1 terms are a stated truncation and the remainder is read.
- §8 "Anything about more than one step or about the final loss." Obeyed: one previous step is read; nothing is claimed about training.

## First item, R-H0b
Read knowledge/INDEX.md, ASSETS.md and SUMMARY.md, DF82, DF1, DF3, records/facts/bgprior_align.json, the CR56.r1 contract, bench/bestgain_save.py and the OH1 v4 CE jsons.
- The read (S, H0, Q, H0x, Qx at the step before each of the five states) is not measured.
- The previous step's eta, eta*, cap flag and rho-hat are already measured: res[0].info.steps_log of bso_OH1_v4_ce/ce_s5_a1.json (md5 9827064c9ab612698a0f51db3d497da9) and ce_s5_a2.json (md5 2f8618a891582a1c0181b7f4e6efee4e) holds one record for each of 600 steps.
- The states at k are held (ASSETS L57-58, DF3). The states at k-1 are not saved. The contract on the same replay is CR56.r1.

R-H0b: FAIL (M1, M2)

## M1 (must): the previous step's record exists and excludes the cap
L19 says the run's step records are every 10 steps; L67 says it is not known whether step 59 of arm 2 was capped. Read here: capped = 0 and eta = eta* at arm 1 steps 59, 99, 299 (eta 0.00948, 0.01468, 0.01335) and arm 2 steps 59, 99 (0.01800, 0.01278); the one cap in arm 2's steps 51-60 is step 51. So K = 0 at all five states by Identity 1 before any run. Fix: cite these records in Needed? R-H0b; remove the cap from the decision options and outcomes (K stays as the code check); correct L19 and L67. Same as the closed audit's M2 and the active audit's M1.

## M2 (must): one product, two contracts; products and Lookups not listed
bs_optimizer/active/inbox/2026-12-14_CR56.r1.md (committed 53477559, after this contract's HEAD) replays the same two runs and saves the same steps, and reuses this task's states if they exist. L20 and L88 of this contract call CR56 on hold and not revived. Needed? L17-L19 has no products line, and Lookups L88 gives no fact labels, ASSETS rows, produced assets or paths. Fix: name CR56.r1, say which task makes the states and in which folder and that the other reuses them; say "made, because BESTGAIN holds step k only"; label DF82 and DF1 1 seed, preliminary; list the reused rows (BESTGAIN states_ce, OH1 v4 CE jsons) and the produced assets with paths and contents.

## Row
R-H0b+: PASS. The contract's eta range -0.004 to 0.038 matches the step records (BESTGAIN replay.json, arm 1 to step 300 and arm 2 to step 100: -0.00392 to 0.03810). No new estimator of a quantity a fact measures; alpha is checked against DF82.
R-H2: PASS. The cap is called an estimate rho-hat; the curvature terms are called a truncation.
R-H11: PASS. L85 labels the fact 1 seed (5), CE, preliminary.
R-H12: PASS with W1. L85 names output paths and md5s.
R-H14: PASS. New task on DF82's open difference; no move back and forth.
R-H15: PASS. The difference is records/facts/bgprior_align.json difference 1, opened as this task.
R-S1: PASS with W2.
R-S2: PASS. L9-L10 and L85 keep the claims to one previous step, CE, one seed.

## Non-blocking
W1. Done means should say the fact names the run folder and the code commit (R-H12).
W2. The remainder term is named R, the project's symbol for the region of convergence; rename it.

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | the BESTGAIN states hold step k only, and the run's step records are every 10 steps.
QUOTE: bs_optimizer/active/inbox/2026-12-14_CR56.r1.md | BGPRIOR.u1 (theory/inbox/BGPRIOR.u1.md) asks the same why through the previous step's end slope
ROW: FAIL
VERDICT: BLOCK
