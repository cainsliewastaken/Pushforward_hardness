# LSORD rev 1: knowledge audit (knowledge role, dispatcher fork, job 20261214-003545_LSORD_audit_2ec9)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 9983828d5ef33f01e2fbda98682e9263
HEAD: f0220de

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a design choice of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step is read, no end loss.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole); DF24, DF49, DF50, DF54, F19, F21; bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json (CPU read); the diag records of the OH1 v2 run json.
- No fact holds a finite order k >= 2 scale against the order-1 scale at one state, direction and cap. OH1 v2's line and jvp arms log one scale per step on their own trajectories only. So the run is new.
- Products: the MSEgap_B states and pools.pt and the BESTGAIN CE states exist. pools.pt has no ASSETS row (knowledge's own gap, below).
- Held and understated by the contract (W1): onestep.json saves seq_dh_i and seq_dh_ii (1024 per-sequence values), so a paired SE between the order-1 scale and the line optimum does exist. Computed here from those lists (not a fact; one scale batch per state), line optimum minus order-1 scale: u_c 0 (k=60), -0.000196 SE 0.000069 (k=100), -0.000517 SE 0.00034 (k=300), -0.00111 SE 0.00053 (k=500); u1 -0.0288 SE 0.0066 at k=100, the one large resolved gap, which the contract does not quote. On u_c at k=60, 100, 300 the line optimum gains under 18% of the order-1 decrease on that batch.

## Findings

**K1 (must). Held data show the rule reads a cap-set state from line-search placement (R-H0b+, R-H2).**
`line_min` returns the midpoint of its last bracket (bench/oh1.py L672), never `top` itself, while the jvp step is clipped to `top` exactly. In the held data a cap-set state already shows this: MSE k=100, u_c, both arms cap-set, the two etas differ by 1.3e-4 relative (that run's own line search) and the paired difference reads 2.8 SE. The paired SE shrinks with the step difference, so any nonzero difference of placement is "resolved". In the contract's harness a cap-set state (MSE k=60 and k=100 for u_c) can then read D <= -2 SE and veto "raise", or with equal steps satisfy both "raise" and "keep". The fact recorded would be about the search, not the order.
Fix: set eta_k = top when the search ends at the cap, and give same-step batches Delta_k - Delta_1 = 0 (the theory note's M1 asks the same).

**K2 (must). The CE contrast would be recorded as an order contrast and is not one (R-H2).**
On CE the jvp step minimises the Gauss-Newton quadratic (bench/oh1.py L1039-L1045), while the line arm minimises the exact softmax cross-entropy of the truncated outputs (`batch_loss_grid`, L624-L629). Order and loss model change together; the contract counts two differences and this is not one of them.
Fix: add the line search at k=1 on CE (no new series) and decide the order against it (the theory note's M2 asks the same).

## Wording (non-blocking)
W1. R-H0b knowledge: correct "no paired SE between the two"; cite the saved per-sequence lists, the u1 k=100 gap and the headroom above. At k=100 the two u_c values are not equal (-2.55745 against -2.55765).
W2. "pools.pt (ASSETS; DF24)": neither names pools.pt; cite the folder.

## Row
R-H2: FAIL (K1, K2).
R-H11: PASS. Seed 5 only, labelled preliminary; states are OH1 v4 trajectories, labelled a stand-in for R23's arms.
R-H12: PASS. DF24, DF49, DF50, F19, F21 numbers and the onestep.json values match; code commit 8b899a1 named; delta_2, delta_4, delta_8 recomputed from 3.88, 4.58, FL1 and Proposition 5.13a.
R-H14: PASS. First contract for R23 (a).
R-H15: PASS. No new optimizer difference. The R23 bullet of knowledge/SUMMARY.md becomes COVERED: LSORD for part (a) on approval; part (b) stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. The reading is limited to one step, and R23 (b) is stated as not covered.
R-H0p on this row: PASS. No order is called the best step and no reference is a bar.

## Owed by knowledge
OWED: add an ASSETS row for pools.pt of MSEgap_B and the per-sequence lists in onestep.json | knowledge | none
After approval: an ASSETS planned row for $SCRATCH/hn_logs/bso_LSORD/.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | no paired SE between the two, no finite order k ≥ 2, only the pool cap, MSE only.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | or all batches give identical scales (cap-set) with δ > 0.
QUOTE: bs_optimizer/bench/oh1.py | eta = 0.5 * (lo + hi) if min(v) < 0 else 0.0
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (K1, K2)

# LSORD rev 2: knowledge audit (knowledge role, dispatcher fork, job 20261214-004328_LSORD_audit_e417)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d6e6765a2536e2b23fd6616009552dd7
HEAD: b14d77c

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a truncation and a design choice of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step is read, no end loss.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole, plus DF55 and DF56, added since); DF24, DF49, DF50, DF56, the R23 request, bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json (CPU read). No fact, asset or run folder holds a finite order k >= 2 scale against the order-1 scale at one state, direction and cap; DF56 reads arms at a flop total and does not compare orders. The run is new. Products reused exist on disk: the MSEgap_B states with pools.pt, the BESTGAIN CE states a2 k = 60, 100 and a1 k = 300.

## Rev 1 findings
K1 (held data: placement of a cap-set line step reads as resolved): met by the end-point and same-step rule (contract L43) and the "same" / "keep" split at delta 0 and delta > 0 (L58).
K2 (CE: order and loss model changed together): met by the line arm at k = 1 (L30, L42); jvp is reported separately with no decision.

## Wording (non-blocking; apply with the RUN-line note)
W1 (from rev 1, still open). L18 says "no paired SE between the two": onestep.json saves seq_dh_i and seq_dh_ii (1024 per-sequence values). Computed from them (one scale batch per state, not a fact), line optimum minus order-1 scale on u_c: 0 (k=60), -0.000196 SE 0.000069 (k=100), -0.000517 SE 0.00034 (k=300), -0.00111 SE 0.00053 (k=500); on u1 at k=100 -0.0288 SE 0.0066. At k=100 the two u_c decreases are not equal (-2.557451 against -2.557648), only both cap-set.
W2 (from rev 1, still open). L19 "pools.pt (ASSETS; DF24)": neither names pools.pt; cite the folder. The ASSETS row is knowledge's own OWED line above.
W3. The verdicts and SCORED lines are one problem, one seed: the fact will carry both labels.

## Numbers checked
L18 -0.0113 / -0.0108 and -0.0023 / -0.0012 match onestep.json; L57 delta_2 = 4.58/3.88 - 1 matches DF49; delta_4 0.45, delta_8 1.07 and the series-only 0.13 recomputed from Proposition 5.13a with a = 0.0833 and 3.88 x 4.14 F; L18 DF49/DF50 order statements and L24 F21 limits match their facts.

## Row
R-H0b+: PASS. The cheap caps follow F21 (MSE pool and batch, CE batch), labelled estimates.
R-H2: PASS. Objects compared are named; wording W1 does not enter any decision rule.
R-H11: PASS. Seed 5, labelled preliminary; states labelled a stand-in for R23's arms.
R-H12: PASS. Code commit 8b899a1, new output folder bso_LSORD named, numbers trace as above.
R-H14: PASS. Rev 2 answers rev 1's findings with changed arms and rules; no STATUS history, no loop.
R-H15: PASS. No new optimizer difference. The R23 bullet of knowledge/SUMMARY.md becomes COVERED: LSORD for part (a) on approval; part (b) stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. Reading limited to one step; R23 (b) stated as not covered.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, no cap is removed.
After approval: an ASSETS planned row for $SCRATCH/hn_logs/bso_LSORD/.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | A batch with |η_k − η_L1| ≤ 1e-5·top is "same step": η_k is set to η_L1
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So the order is decided between line arms only: order k against the line arm at k = 1
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | no paired SE between the two, no finite order k ≥ 2, only the pool cap, MSE only.
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS


# LSORD: run outcome, lsord_smoke (knowledge dispatcher fork, job 20261214-023352_LSORD_fact_ffea, HEAD 0f4d18a)

NOT-A-RESULT: lsord_smoke | CPU smoke of the contract L75 (1 seed, state k=60, 2 batches, F 64): exit 0, LSORD RUN OK, checks E1-E3 only and no verdict (node/lsord_smoke.log md5 3f6df01f; SCORED held, cell check, LSORD_theory.md L83); its outputs under bso_LSORD/smoke* are not reusable products; the measurements belong to lsord_mse and lsord_ce

DONE: add an ASSETS row for pools.pt of MSEgap_B and the per-sequence lists in onestep.json | d4b84c9

# LSORD rev 3: knowledge audit (knowledge role, dispatcher fork, job 20261214-050144_LSORD_audit_3ee2)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 5ae6957913da717b90930fc18e4a5ed2
HEAD: 763ab69

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a truncation and a design choice of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step is read, no end loss.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole at load; rows since, to DF76 and the pools.pt row), DF69, DF74, the LSORD.u1 and LSORD.u2 submissions.
- MSE per step: measured (DF69, DF74). The contract cites DF69 and does not rerun it.
- CE: no fact, asset or run folder holds a finite order k >= 2 scale against the order-1 scale at one state, direction and cap (DF70 to DF76 compare no orders; bso_LSORD/ce does not exist). lsord_ce is new.
- Products: the three BESTGAIN CE states exist and their md5s equal the wrapper's pins; bso_LSORD/mse/ exists (lsord_mse.json md5 9a972385, lsord_mse.pt md5 be6b7aff).

## Rev 3 claims checked
The files in the wrapper's WC_FILES and the contract have no commit in 13edff0..16ac3d0; 8 commits changed bench/ in that range. run.log has "LSORD OK"; wall 1332 s. DF69 carries the exit 5, its cause and the labels 1 seed, preliminary.

## Wording (non-blocking; apply with the RUN-line note)
W1 (open since rev 1). L18 "no paired SE between the two": onestep.json saves seq_dh_i and seq_dh_ii (1024 per-sequence values), so a paired SE exists (values in the rev 2 section above).
W2 of rev 2 is closed: ASSETS now has the pools.pt row.
W4. The Lookups facts line omits DF69, which the contract leans on, and DF74 (MSE u1, order 2 behind at k = 60 and k = 500, post hoc, 1 seed).

## Row
R-H0b+: PASS. CE caps are the batch root-test estimate, within F21's factor 2 on CE, labelled estimates.
R-H2: PASS. MSE answer is cited from DF69; CE objects are named; W1 enters no decision rule.
R-H11: PASS. Seed 5, labelled preliminary; states labelled a stand-in for R23's arms.
R-H12: PASS. Run folder, md5s and the commit range of lsord_mse are named and match; lsord_ce writes a new folder.
R-H14: PASS. Rev 3 adds a run result (DF69) and a changed wrapper scope; no loop.
R-H15: PASS. No new optimizer difference. The R23 bullet of knowledge/SUMMARY.md already names lsord_ce as the CE per-step leg and stays REQUESTED.
R-S1: PASS. "Mode" is used only for the wrapper's argument, not for a direction.
R-S2: PASS. The CE decision is limited to one step; R23 (b) stays not covered.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, no cap is removed.
After approval: an ASSETS planned row for $SCRATCH/hn_logs/bso_LSORD/ce/.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | CE: not measured.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So `lsord_mse` is not rerun.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | no paired SE between the two, no finite order k ≥ 2, only the pool cap, MSE only.
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS

# LSORD — outcome of lsord_ce (knowledge fork, job 20261214-055153_LSORD_fact_c202, 2026-12-14)

The run stopped at check E1 at k = 60, before any arm: no scale, decrease or NRAISE value exists, and it left only its wrapper log and provenance (bso_LSORD/ce_wrap/). No fact and no ASSETS row.
The check that fired is not a new measurement. BGPRIOR's grid read the same two a2 states (same md5s) and recorded the const-arm U difference delta_u 6.23e-06 at k = 60 and 3.06e-06 at k = 100, within its bound 1e-4 (DF79; node/bgprior_grid_ce_a2.log L33). lsord_ce read 6.21e-06 at k = 60 against a bound of 1e-6. DF79 gives the cause as a labelled estimate (const arm's memory arithmetic and TF32 rounding), not read on the GPU.
So the CE per-step leg of R23 is still unmeasured, and a rerun needs E1's CE bound set to the const-arm level on the a2 states.

NOT-A-RESULT: lsord_ce | exit 8 at check E1 k=60 before any arm (CE U check rel 6.21e-06 over the 1e-6 bound); nothing measured; the CE per-step order comparison is still owed

# LSORD rev 4: knowledge audit (knowledge role, dispatcher fork, job 20261214-062126_LSORD_audit_583a)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d43fa9a79492990560590bb6ef2489f7
HEAD: 51a64b80 at reading (the job named 04358232)

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is called a truncation and a design choice of the scale rule (L8).
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step is read, nothing about end loss.

## First item, R-H0b: MEASURED (the MSE leg; the only thing this revision decides)
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole at load; LSORD rows since), DF69, DF79, records/facts/lsord_ce.json.
DF69 holds the verdict the revision records; it cites it and runs nothing. No product is made. CE is not measured (lsord_ce stopped at E1) and is handed to LSORD.u3; nothing about CE is decided.

## Numbers checked
Matching: DF69.md L6 (keep order 1); md5 9a972385 and be6b7aff of the two saved files (md5sum); E1 6.21e-06 with eta_star rel 0 and exit 8 (node/lsord_ce.log); 6.23e-06 / 3.06e-06 at DF79.md L16 with its cause labelled an estimate; DF69's exit 5 account; closed/INDEX.md L16 (OH1) and L37 (LSORD.u1).

## Findings
**M1 (must). The contract has no Lookups section (R-H5; WORKER_GUIDE section 4; AUDIT_RUBRIC R-H5: "a contract without it is a FAIL").**
Rev 3 had one; rev 4 dropped it, and the revision record holds only decision and needed fields. Missing: theory relied on, facts used with labels (DF69, DF79), assets (bso_LSORD/mse/ reused, none produced), tried before, movement history.
Fix: add the section, four lines. No number, rule or decision changes.

## Wording (non-blocking)
W1. L17 cites THEORY.md L708 and L922: Proposition 5.13 is at L709 and the O4-a row at L923 now. Cite by id.
W2. L14 and L28: add that the verdict is from one synthetic problem (single-problem), beside 1 seed, preliminary.
W3. Knowledge's own: SUMMARY.md R23 bullet still names lsord_ce as the CE per-step leg; it is now LSORD.u3 (lsord_ce_r2).

## Row
R-H0b+: N/A. No run, no new estimate.
R-H2: PASS. The MSE verdict is DF69's, under caps it labels estimates in rev 3 and DF69.
R-H11: PASS. "4 states, 1 seed, preliminary", stand-in states.
R-H12: PASS. Run output, md5s and fact named; DF69 carries the commit 13edff0.
R-H14: PASS. Rev 4 follows a new run outcome (lsord_ce exit 8); no loop.
R-H15: PASS. No new optimizer difference; R23 (a) CE stays owed (LSORD.u3), R23 (b) stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. One step only; CE left open; R23 (a) stated open.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, no cap is removed.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | MEASURED on squared error (`knowledge/facts/DF69.md:6`, from `lsord_mse`)
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | It is not rerun.
R-H0b: MEASURED
ROW: PASS
VERDICT: BLOCK (M1: no Lookups section)

# LSORD rev 5: knowledge audit (knowledge role, dispatcher fork, job 20261214-062932_LSORD_audit_6a96)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 c7c983ae36f933b828d5663ffb94d30a
HEAD: 647587f1

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is called a truncation and a design choice of the scale rule (L8).
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step is read, nothing about end loss.

## First item, R-H0b: MEASURED (the MSE leg, the only thing this revision decides)
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole at load; LSORD rows since), DF69, DF74, DF79. No lsord_ce_r2 run is in done.txt.
DF69 holds the verdict the contract records; it cites it and runs nothing. No product is made. CE is not measured and is handed to LSORD.u3; nothing about CE is decided.

## Rev 4 finding M1 (no Lookups section): met
Diff 7206f21d..924ce74a: Lookups added (contract L38-L43), the Proposition 5.13 line number updated, header relabelled; no rule, number or verdict changed.
Lookups checked: DF69 and DF79 with their labels; ASSETS.md:183 is the bso_LSORD/mse/ row; closed/INDEX.md L16 (OH1) and L37 (LSORD.u1, on hold); LSORD has no STATUS.json entry; theory lines 709, 881 and 923 held Proposition 5.13, section 8(d) and O4-a at the revise commit 924ce74a.

## Wording (non-blocking; apply with the next structural revision)
W1. Theory lines have moved since 924ce74a (Proposition 5.13 is at L720, O4-a at L934). Cite by id.
W2. L14 and L28: add single-problem (one synthetic bench) beside 1 seed, preliminary.
W3. L40: DF74 (the u1 reduction of the same saved output; post hoc, 1 seed) is not listed under Facts used; no decision reads u1.
W4. L23: 6.23e-06 / 3.06e-06 are at node/bgprior_grid_ce_a2.log L33; DF79.md L16 carries them rounded (6.2e-06 / 3.1e-06). This corrects my rev 4 note, which placed the three-digit values at DF79.md L16.
W5. Knowledge's own: the R23 bullet of knowledge/SUMMARY.md still names lsord_ce as the CE per-step leg; it is now LSORD.u3 (lsord_ce_r2).

## Row
R-H0b+: N/A. No run, no new estimate.
R-H2: PASS. The MSE verdict is DF69's, under caps DF69 labels estimates.
R-H11: PASS. "4 states, 1 seed, preliminary", stand-in states.
R-H12: PASS. Run output, md5s and fact named; DF69 carries the commit 13edff0.
R-H14: PASS. Rev 5 answers the rev 4 block with the added section; no loop.
R-H15: PASS. No new optimizer difference; R23 (a) CE stays owed (LSORD.u3), R23 (b) stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. One step only; CE left open; R23 (a) stated open.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, no cap is removed.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | MEASURED on squared error (`knowledge/facts/DF69.md:6`, from `lsord_mse`)
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | It is not rerun.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | Assets: reused, `$SCRATCH/hn_logs/bso_LSORD/mse/`
R-H0b: MEASURED
ROW: PASS
VERDICT: PASS
