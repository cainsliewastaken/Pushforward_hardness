# LSORD — closed audit, rev 1 (closed dispatcher fork, job 20261214-003545_LSORD_audit_623e, 2026-12-14)

HEAD: f0220de
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 9983828d5ef33f01e2fbda98682e9263 (verified)
VERDICT: BLOCK (M1 CE contrast is not an order contrast; M2 decision rule reads line-search rounding at cap-set states)
Read: the contract whole; closed/INDEX.md and closed/SUMMARY.md; request R23; facts DF24, DF49, DF50, DF54; knowledge/INDEX.md and ASSETS.md by grep; `bench/oh1.py` line_min and, at 8b899a1, the jvp and line branches; `bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json` (CPU read); the v2 run jsons (keys only); theory note LSORD_theory.md. No run, no GPU, no commit.

## RULINGS
BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a truncation and a design choice of the scale rule (contract L8).
BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed: one step only, no end-loss reading (contract L8, L14).

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R-H0c closed: not tried. OH1 is closed (owner, 2026-12-13; closed/INDEX L16)
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | Two code differences other than order, both counted
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | "keep": Z ≤ −2 SE, or all batches give identical scales (cap-set) with δ > 0.

## First item: R-H0c, already tried?
Not tried. No closed or held item compares scale orders at one state, direction and cap.
OH1 (closed by the owner, scope "this task only, no research avenue") had order-k arms only as end-loss arms (DF54, confounded; DF49 and DF50 on published SOAP). The v2 line arm computes no jvp scale per step (`oh1.py` at 8b899a1 takes one branch or the other), so no saved log holds the per-step pair.
P1 rev 6.2 never ran; P1 rev 12.2 compared R estimates (F21), not orders.
OH4 (on hold) is a diagonal model of SOAP's step, a different question; its revive condition is not triggered.
DF24 is the nearest measurement. The contract states what it holds correctly: u_c cap-set at k = 60 and 100 with equal (i) and (ii); at k = 300, 500 the stored dh_ii against dh_i are −0.0113 / −0.0108 and −0.0023 / −0.0012; one scale batch per state, pool optimum, no finite k ≥ 2, MSE only. The difference stated can change the answer.

## Row
R-H9 PASS: nothing is closed by this contract. R23 (b) and the unsettled part of R23 (a) stay recorded in knowledge/SUMMARY.md (REQUESTED) and in the contract (L58, L59).
R-H14 PASS: no STATUS.json entry for LSORD or R23; a new item, no move back.
R-H5 PASS: not a repeat; Lookups and Needed? present; DF24 cited with the difference; MSEgap_B and BESTGAIN state files exist and are reused.
R-H1 FAIL (M1): the MSE objects are what the text says; the CE pair is not.
R-H3 PASS: k is a parameter (2, 4, 8).
R-H4 N/A: no published-optimizer baseline in this contract.
R-H11 PASS: seed 5 only, labelled preliminary (L37).

## Findings
M1 (must). On cross-entropy, jvp against line at order k changes two things at once. The jvp arm minimises the Gauss–Newton quadratic (den = Σp·z1² − (Σp·z1)² in the CE branch), while `line_min` minimises the exact softmax cross-entropy of the output series. The contract's list of differences other than order (L29) omits this. So a CE verdict cannot answer the order question of R23 (a) or the decision at L11. Fix: add the arm "line at k = 1" on CE (loss evaluations only) and decide the order against it; report jvp against line k = 1 separately. MSE is unaffected (check E2).

M2 (must). `line_min` does not return `top` when the loss falls to the cap: it returns the golden-section midpoint of [lo, top], about 6e-7 of top below it. The jvp arm is clipped to exactly `top`. At a cap-set state D is then a small negative number whose ratio to its SE is that of the directional derivative (stored at MSE k = 60: dh −2.139, SE 0.026), so D ≤ −2 SE can hold from rounding and veto "raise" (L57) under δ = 0. With exact equality, "raise" (L56: 0 ≥ 2·0) and "keep" (0 ≤ −2·0) both hold at δ = 0. u_c is cap-set at MSE k = 60 and 100 (DF24), so the case occurs. Fix: set η_k = top when the argmin is the end point; treat equal scales as "same step" (D = 0 exactly) with its own reading at δ = 0.

Both findings match theory's M1 and M2 (LSORD_theory.md); checked here against the code, not taken from that note.

## rev 2 (closed dispatcher fork, job 20261214-004328_LSORD_audit_4865, 2026-12-14)

HEAD: c7041d8 (job); b14d77c at the time of writing
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d6e6765a2536e2b23fd6616009552dd7 (verified)
VERDICT: PASS
Read: the rev 2 contract whole; closed/INDEX.md rows C8 to OH5 at HEAD (the rest as held); `bench/oh1.py` batch_loss_grid and line_min at HEAD; knowledge/facts/DF24.md; the Unexplained-differences line for R23 in knowledge/SUMMARY.md. No run, no GPU.

RULINGS as above, unchanged: BEST_STEP L21 and §8 L191 are obeyed (contract L6 to L8).

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So the order is decided between line arms only: order k against the line arm at k = 1
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | A batch with |η_k − η_L1| ≤ 1e-5·top is "same step"
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R-H0c closed: not tried. OH1 is closed (owner, 2026-12-13; closed/INDEX L16)

First item, R-H0c: PASS. Not tried. The OH1 row (closed/INDEX L16) reads "closed (owner, 2026-12-13)", scope this task only, no revive condition: as the contract states. LSORD compares line scales by order at OH1 v4 states, which is not a rerun of an OH1 arm. OH4's revive condition (a contract that uses a diagonal model's decrease or stability to choose a step) is not met: the line scale here is on the output series. C9 and A1-T-rootlin are untouched: the root test is used as a labelled cap estimate and is not studied.

Earlier findings.
M1 fixed: the order-1 arm of the decision is the line search at k = 1 (L30, L42, L57), same loss, cap and batch; jvp is reported with no decision. `batch_loss_grid` takes zs = [z0, z1], so k = 1 needs no new code path.
M2 fixed: L43 sets a line scale to top within 1e-5 of it, and L58 gives equal steps at δ = 0 their own reading "same". The threshold is above line_min's midpoint offset (25 golden-section steps from the last log interval leave about 6e-7 of top).

Row: R-H9 PASS (closes nothing; R23 (b) stays REQUESTED, L61). R-H14 PASS (no move back). R-H5 PASS (not a repeat; DF24 cited with what differs; states reused). R-H1 PASS (objects are what the text says). R-H3 PASS (k is a parameter). R-H4 N/A. R-H11 PASS (seed 5, preliminary, L38). R-H0p on this row: PASS (both caps are root-test estimates, neither called R; no end-loss reading).

Not blocking, for whoever records the outcome: under L59 a loss whose states are all "indeterminate" reads "keep order 1". That is the default staying in place, not a result that order k gives nothing; it does not close R23 (a) or the order question (R-S2).

## rev 3 (closed dispatcher fork, job 20261214-050144_LSORD_audit_76b3, 2026-12-14)

HEAD: 763ab69 (job); 0ed709a at the time of reading
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 5ae6957913da717b90930fc18e4a5ed2 (verified)
VERDICT: PASS
Read: the rev 3 contract whole and its diff from rev 2; closed/INDEX.md whole at HEAD; knowledge/facts/DF69.md; knowledge/INDEX.md and ASSETS.md LSORD lines; the R23 bullet of knowledge/SUMMARY.md; LSORD_theory.md (PREDICT and SCORED lines); bench/run_lsord.sh and the imports of the files it runs; bso_LSORD/mse_wrap/provenance.txt; git log 13edff0..16ac3d0 on the WC_FILES and the contract; node/done.txt. No run, no GPU.

RULINGS as above, unchanged: BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." and §8 L191, "Anything about more than one step or about the final loss." Both obeyed (contract L6 to L8).

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R-H0c closed: not tried. OH1 is closed (owner, 2026-12-13; closed/INDEX L16)
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | MSE is read (keep order 1, DF69; rev 3 section).
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So `lsord_mse` is not rerun.

First item, R-H0c: PASS. The remaining run, lsord_ce, has not been made (no done.txt line, no bso_LSORD/ce). No closed or held item compares scale orders per step on CE: OH1 closed (this task only, end-loss arms); LSORD.u1 (on hold, closed/INDEX L37) is the several-step cause on MSE, a different question; OH4 is a diagonal model. DF49 and DF50 are end losses, DF69 and DF74 are MSE.

Rev 3 changes. Not rerunning lsord_mse: PASS. git log over the twelve WC_FILES and the contract is empty between 13edff0 and 16ac3d0, the python chain (lsord_onestep, oh1, yardstick_seq, series, rootR, bso) lies inside WC_FILES, so exit 5 came from other files under bench/. Rerunning would repeat DF69. The wrapper change is the code role's to check.

Row: R-H9 PASS (closes nothing; R23 stays REQUESTED). R-H14 PASS (no STATUS.json entry, no move back). R-H5 PASS (MSE is cited from DF69 and not remade; CE not measured). R-H1 PASS (scales, caps and arms unchanged from rev 2). R-H3 PASS (k is a parameter). R-H4 N/A. R-H11 PASS (1 seed, preliminary). R-H0p on this row: PASS (the decision and the reading are per step; caps called estimates, never R).

Not blocking (wording): the Lookups (L31) and L11 do not name closed/INDEX L37, LSORD.u1, or DF74. "keep order 1" on MSE is the per-step reading only; the several-step order-2 effect (DF49) stays on hold there, with its revive condition (a design contract whose order choice depends on it). A design that cites MSE order 1 for a several-step or end-loss reason meets that condition.

## rev 4 (closed dispatcher fork, job 20261214-062126_LSORD_audit_a610, 2026-12-14)

HEAD: 04358232 (job); 56dc67f2 at the time of writing
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d43fa9a79492990560590bb6ef2489f7 (verified)
VERDICT: BLOCK (M1: the Lookups section is gone)
Read: the rev 4 contract whole; rev 3's Lookups (git show b5f1fcbc); closed/INDEX.md rows C11, OH1, OH2, OH1v5, A6, LSORD.u1 at HEAD (the rest as held); knowledge/facts/DF69.md; knowledge INDEX, ASSETS and SUMMARY LSORD lines; LSORD_theory.md PREDICT and SCORED lines; theory/inbox/LSORD.u3.md; records/facts/lsord_ce.json; theory/THEORY.md at the cited lines. No run, no GPU.

RULINGS as above, unchanged: BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." and §8 L191, "Anything about more than one step or about the final loss." Both obeyed (contract L6 to L8).

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R-H0c closed: not tried. OH1 (`closed/INDEX.md:16`) compared order-k arms by end loss
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So this task does not plan the same rerun: LSORD.u3 carries the CE contrast
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R23 (a): under neither cap is order 2 ahead on u_c, so one step does not explain OH1 v2's end losses; it stays open (LSORD.u1). R23 (b) stays REQUESTED.

First item, R-H0c: PASS. Not tried. OH1 (closed/INDEX L16, closed by the owner, this task only) compared order-k arms by end loss; LSORD.u1 (L37, on hold) is the several-step cause. Rev 4 reads saved output and runs nothing. The CE leg is not dropped: LSORD.u3 is drafted (theory/inbox/LSORD.u3.md, label lsord_ce_r2) and the contract keeps R23 (a)'s CE leg owed, so this is no duplicate and no closure.

Row: R-H9 PASS (closes nothing; R23 stays REQUESTED, LSORD.u1 stays on hold). R-H14 PASS (no STATUS.json entry for LSORD; no move back). R-H5 FAIL (M1). R-H1 PASS (the MSE verdict is DF69's, rev 3's rule unchanged; states named a stand-in). R-H3 PASS (k is a parameter). R-H4 N/A. R-H11 PASS (4 states, 1 seed, preliminary). R-H0p on this row: PASS (per-step reading only; no end-loss reading; no cap called R).

M1 (must). The contract has no `## Lookups` section: rev 4 removed rev 3's (theory, facts, tried before, movement history). AUDIT_RUBRIC R-H5 and SWARM_SETUP's audit text make a missing Lookups section a FAIL, and rev 3, cited at L3, is not the contract of record. Fix, a few lines: Theory (Theorem 2.6, Proposition 5.13, §8(d), cap = edge of R); Facts (DF69, DF79 with labels); assets reused (the ASSETS.md row of bso_LSORD/mse/; none produced); Tried before (closed/INDEX OH1 and LSORD.u1, and LSORD.u3 as the CE carrier); movement history (no STATUS.json entry; no loop). No rule, number or verdict needs to change.

Not blocking (wording): L17 cites THEORY.md:708 and :922, which at HEAD are lines 709 and 923. L30's "one step does not explain" rests on four OH1 v4 states, 1 seed (L28 says so); it is not the per-step pair at OH1 v2's own states, which LSORD.u1's hold still asks for. L28's "keep order 1" at delta = 0 is the default staying in place (states same, same, indeterminate, indeterminate), not a finding that order k gives nothing.

## rev 5 (closed dispatcher fork, job 20261214-062932_LSORD_audit_83e3, 2026-12-14)

HEAD: 647587f1
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 c7c983ae36f933b828d5663ffb94d30a (verified)
VERDICT: PASS
Read: the rev 5 contract whole and its diff from rev 4 (7206f21d..924ce74a); closed/INDEX.md rows OH1 and LSORD.u1; knowledge/facts/DF69.md, DF79.md; knowledge/ASSETS.md L183; theory/inbox/LSORD.u3.md; records/facts/lsord_ce.json; theory/THEORY.md at the cited lines as committed; md5 of the two saved lsord_mse files. No run, no GPU, no commit.

RULINGS as above, unchanged: BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." and §8 L191, "Anything about more than one step or about the final loss." Both obeyed (contract L6 to L8).

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - Tried before: OH1 (`closed/INDEX.md:16`; order-k arms compared by end loss, not one step's scale order) and LSORD.u1
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - Movement history: LSORD has no `STATUS.json` entry; revs 1 to 5 of this draft; stuck loop: no.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R23 (a): under neither cap is order 2 ahead on u_c, so one step does not explain OH1 v2's end losses; it stays open (LSORD.u1). R23 (b) stays REQUESTED.

First item, R-H0c: PASS. Not tried. OH1 (closed/INDEX L16, closed by the owner, this task only) compared order-k arms by end loss; LSORD.u1 (L37, on hold) is the several-step cause and its hold is neither met nor closed. The verdict reads saved output, no run. The CE leg is carried by the LSORD.u3 draft and stays owed.

Earlier finding. M1 (rev 4, Lookups missing) fixed: L38 to L43 give theory, facts with labels, the reused asset (ASSETS L183 is that row; md5 9a972385 / be6b7aff match), tried before and movement history. The diff changes the header, two theory line numbers and adds that section; no rule, number or verdict.

Row: R-H9 PASS (closes nothing; R23 stays REQUESTED). R-H14 PASS (no STATUS.json entry, no move back). R-H5 PASS (not a repeat; Lookups present and accurate). R-H1 PASS (the MSE verdict is DF69's; states named a stand-in). R-H3 PASS (k is a parameter). R-H4 N/A. R-H11 PASS (4 states, 1 seed, preliminary). R-H0p on this row: PASS (per-step reading only; caps are labelled estimates, L40; no end-loss reading).

Not blocking: the THEORY.md line numbers (L177, L709, L881, L923) hold in the committed file; an uncommitted edit in the working tree shifts the later ones (wording). "keep order 1" on MSE remains the per-step default reading (N7 of theory; my rev 3 note on LSORD.u1's revive condition stands).
