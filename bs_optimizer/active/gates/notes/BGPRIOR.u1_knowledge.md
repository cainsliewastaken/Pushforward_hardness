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

## Re-audit of the revision (dispatcher fork, job 20261214-062413_BGPRIOR.u1_audit_1b5c, HEAD c46e8854)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u1.md md5 cce31e4340f71723efc4390de8672ee5
DECISION: what made the sign of α (DF82): the previous step's scale (slope estimate, curvature estimate, order) or the direction G̃⁺m⁻ having moved away from the previous step

### RULINGS (best_step/BEST_STEP.md)
- §1 "No damping value, radius or fraction as an input ... no partial sum is a result." Obeyed: nothing is set; the order-1 terms are a stated truncation and the remainder is read.
- §8 "Anything about more than one step or about the final loss." Obeyed: one previous step per state; no claim about training.

### First item, R-H0b
INDEX.md, ASSETS.md and SUMMARY.md read; DF82, records/facts/bgprior_align.json and the CR56.r1 contract at HEAD (md5 fbf9934ec6bfa63947e5b8cd4333b919) opened; newer design facts DF56-DF85 judged from their INDEX lines.
- The measurement (S, H0, Q, H0x, Qx, the split of alpha) is not measured: no fact holds it. PASS.
- Earlier M1 (cap): met. L19 cites the step records and L12 removes the cap from the decision.
- Earlier M2 (products): the products, labels, paths and "made, because BESTGAIN holds step k only" are now listed. The sharing statement is false at HEAD (M1 below).

R-H0b: FAIL (M1)

### M1 (must): the shared replay described here does not exist
L21 and L25 say CR56.r1 plans the same replay, reuses this task's states through a REUSE branch, and that cr56_replay is launched after bgpu1_replay and replays nothing. CR56.r1 was revised after this revision (c71f7f3a, 06:31, against 54ca2ebd, 06:23). It now runs cr56_trace, a full replay of the same two runs (per step theta_j, g_j, T_j, chi_j), has no run cr56_replay, and says no run is shared (its Method item 1). Fix (text only; no decision, method or run of this task changes): state that CR56.r1's cr56_trace replays the same two runs separately, and why its output does not serve this read (it records no xe, ye, lambda-hat, basis or u_taken at k-1); delete the REUSE, "one replay run" and cr56_replay sentences.

### Row
R-H0b+: PASS. eta -0.004 to 0.038 matches the BESTGAIN replay step records; alpha is checked against DF82 (BGPU1_ALPHA_REPRO_MAX); the sign convention matches DF82 L6.
R-H2: PASS. The cap is called an estimate and the curvature terms a truncation.
R-H11: PASS. L91 labels the fact 1 seed (5), CE, preliminary; DF82 and DF1 are labelled.
R-H12: PASS with W1.
R-H14: PASS. New task on DF82's open difference; no return move.
R-H15: PASS. records/facts/bgprior_align.json difference 1; knowledge/SUMMARY.md has the bullet.
R-S1: PASS with W2.
R-S2: PASS. One previous step, CE, one seed; MSE, other seeds and end loss are not read (L91).

### Non-blocking
W1. Done means names output paths and md5s but not the code commit (R-H12).
W2. The remainder term is still named R, the symbol for the region of convergence.
W3. ASSETS.md line numbers: the five state files are L217-L221 (contract: L216-L220); bso_BGPRIOR/align/ is L281 (contract: L280, which is a planned BGKSTEP row).

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | CR56.r1 reuses it by its own REUSE branch (SAVE OK for both arms), so `cr56_replay` is launched after `bgpu1_replay` and replays nothing.
QUOTE: bs_optimizer/active/inbox/2026-12-14_CR56.r1.md | BGPRIOR.u1's replay saves selected steps only and cannot serve this read, so no run is shared
ROW: FAIL
VERDICT: BLOCK

## Re-audit of the second revision (dispatcher fork, job 20261214-063854_BGPRIOR.u1_audit_adea, HEAD 69304d9d)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u1.md md5 f3d3cc961f3eb3ac05c683a1064cb351
DECISION: what made the sign of α (DF82): the previous step's scale (slope estimate, curvature estimate, order) or the direction G̃⁺m⁻ having moved away from the previous step

### RULINGS (best_step/BEST_STEP.md)
- §1 "No damping value, radius or fraction as an input ... no partial sum is a result." Obeyed: nothing is set; the order-1 terms are a stated truncation and the remainder is read.
- §8 "Anything about more than one step or about the final loss." Obeyed: one previous step per state; no claim about training.

### First item, R-H0b
The only changes since md5 cce31e43 are the two Needed? lines on CR56.r1 (git diff 54ca2ebd..899fd2c1). CR56.r1 at HEAD (md5 fbf9934ec6bfa63947e5b8cd4333b919) opened; INDEX lines DF83-DF86 and the BGPRIOR rows of ASSETS.md checked: none holds S, H0, Q, H0x, Qx or the split of alpha; bso_BGPRIOR_u1 does not exist.
- Earlier M1 (the shared replay that did not exist): met. L21 and L25 now say cr56_trace replays the same two runs separately and why its output does not serve this read; this matches CR56.r1 L47 and its RUN lines L84-L85.
- The states at k-1 are made here and by nobody else; the states at k are remade as the check against ASSETS L217-L221, stated as such.

R-H0b: PASS

### Row
R-H0b+: PASS. Unchanged text; eta range and alpha target checked in the previous rounds.
R-H2: PASS. The cap is called an estimate and the curvature terms a truncation.
R-H11: PASS. The fact is labelled 1 seed (5), CE, preliminary; DF82 and DF1 are labelled.
R-H12: PASS with W1.
R-H14: PASS. New task on DF82's open difference; no return move.
R-H15: PASS. records/facts/bgprior_align.json difference 1; knowledge/SUMMARY.md has the bullet (L86).
R-S1: PASS with W2.
R-S2: PASS. One previous step, CE, one seed.

### Non-blocking
W1. Done means names output paths and md5s but not the code commit (R-H12).
W2. The remainder term is still named R, the symbol for the region of convergence.
W3. ASSETS.md line numbers: the five state files are L217-L221 (contract: L216-L220); bso_BGPRIOR/align/ is L281 (contract: L280, a planned BGKSTEP row).
W4. bgpu1_replay and cr56_trace replay the same two runs; one replay carrying both hooks would save one replay of about 10 min. Their products differ, so this is optional.

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | That trace records θ_j, g_j, T_j and χ_j per step and lacks `xe`, `ye`, λ̂, the basis and `u_taken` at k−1, so it cannot serve this read.
QUOTE: bs_optimizer/active/inbox/2026-12-14_CR56.r1.md | BGPRIOR.u1's replay saves selected steps only and cannot serve this read, so no run is shared
ROW: PASS
VERDICT: PASS
