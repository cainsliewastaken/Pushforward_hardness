# OHCE rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD e6e3b5e). Gate ID OHCE. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: e8962f3 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md, md5 c3f52a2304838ec41cfc607fd91f4e30

Frame diff read (1919c28..HEAD, CHARTER +28, SWARM_SETUP +31), incl. "Rankings of published optimizers are not results" (896bca6), "R is not the focus", "Structural vs wording vs code", "One pass per directory per task", "A task is never dropped because writing fails", "Reading the theory, and workers as forks", §0c "Every missed prediction is routed". None changes the closed row's items; the miss-routing rule bears on R-H14 (below).

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L13: the gain is named "a stand-in for its information term (PERFLOP Prop 1.3–1.4)" (contract L6); the batch best step is the reference, not the gain. Obeyed. L189: the contract nowhere calls ppool's gain Theorem 12's χ_k on CE; it is "MEMORY_GAIN Thm 5 estimator, a per-tensor stand-in for DESIGN M3's gain" (L3). Obeyed. L191: "The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result" (L6); R-H0a says Thm 10 "says nothing about 600 steps" (L25). Obeyed.

## R-H0p (whole contract, in BEST_STEP terms): PASS
- Why-question (L3): why ppool's derived gain does not resolve against the fixed gain (g = 0.1) on CE at 3 seeds, and what the ~250 F/step pays for. A charter §3 stage-3 explanation task from existing logs; no theory object is a design option. Allowed.
- Item 1 (L9): corrects its own premise: both arms cost ~250 F/step (253.4 vs 248.9, summary_v4.txt L4, L274); the gain's own cost is rot +1.5 and perseq +3.0 = 4.5 F/step (L5 vs L275: rot 2.2/0.7, perseq 3.0/0.0); series_x 106.2, pool 87.5, late 46.4 are shared. One counting rule for both arms ("series_flops convention", L4, L274). Checked verbatim. Allowed.
- Item 2 (L10–14): per-phase energy-weighted g_t medians, all checked verbatim (0.3271/0.502/0.4064; 0.1376/0.1864/0.1496; 0.09552/0.1196/0.09486 at L32, L122, L212; L61, L151, L241; L90, L180, L270). "Within 0.02 of const" holds (max |0.1196 − 0.1| = 0.0196). A log reading of the stand-in's level, not χ_k. Allowed.
- Item 3 (L15): bind32 0.273/0.192/0.141 (L6, L96, L186) checked; the cap is the logged "cap-set at 0.999 rho^_32" estimate and the contract reads the capped split through PERFLOP's reading rule (PERFLOP L30, A7), not as a loss property. Unbound share 73–86% = 1 − 0.273 … 1 − 0.141. Allowed.
- Decision (L19–20): sign of the paired k = 100/300 held-out differences per E12 (a), seed as the unit, 2 dof; end-loss reading "stays fact-based". E12 is merged (theory/ESTIMATORS.md L166). Allowed.
- Stop condition (L22): four outcomes incl. (iii) "an early advantage that persists but is unresolved at 3 seeds" and (iv) "otherwise undecided", so an unresolved contrast is not forced into "no effect". Allowed.
- No bar (no published optimizer compared), no distributional model, no estimator called the theory's quantity, no §8 claim as theory, no closure language.
- But see W1: the why-question's own wording, "give no end-loss benefit" (L3), reads an unresolved contrast as no effect (R-S2; USER_RULES D4). The scored record says "a fact-based tie that does not resolve the gain choice" (OH1v4_theory.md L233). Wording only, since the stop condition keeps the unresolved branches.

## R-H0c (first): NOT_DONE_BEFORE
- OH1v4 gate notes: OH1v4_theory.md L219–233 score the CE runs (gain level, bind, T*, N̂_eff, end/floor, paired s5/s6/s7); L233 reads the 3-seed paired result as branch (b), "a fact-based tie that does not resolve the gain choice", with 2-SE resolution about ±0.032. No per-phase held-out contrast and no account of why is given. OH1v4_active.md "Miss routing" routes oh1v4_ce_paired_s5/s6 as "no task" ("the next CE design step is OH1v5"); OHCE reopens it on the owner's request ("do we know why? that should be a task", contract L2), a new owner decision, so the "no task" routing is superseded, not contradicted.
- RUNS.md L370 onwards (oh1v4_ce rows): end/floor, cap bound and gain per run; the k = 100/300 per-arm held-out values and their paired differences (contract item 4) are not in any row or note. Not measured.
- OH1 on hold / OH1v4 done: STATUS OH1 "superseded by the OH1v4 entry"; OH1v4 "done … paired gain difference unre[solved]"; closed/SUMMARY's "OH1 partly met" and closed/REVIEW_2026-11-30.md record the same unresolved CE result without an account. Not settled there.
- OH1v5 (rev 2.5; STATUS on_hold_inconclusive): its why-question is the late filter error q > 0 (rev 2.4 L4, item 0 q̂), not the early-phase gain against const; STATUS records "item 0 debug: CE not resolvable at this cost". Different question; see W2.
- MSEgap (rev 5.2 signed): MSE only (over-gain diagnosis, arms A/B, lag as a first-order computation). Its MSEgap_theory.md L34 reads CE s5 late χ ≈ 0.1 as context, no CE contrast. Not settled there.
- D4 (5W gain target on SOAP), D6 (transport), DERIV (stages S0–S5), MEASERR (E12, the reading rule used here): none asks why ppool ties const on CE.
- MEMORY_GAIN Corollary 4 (pooling forced under M4's decay) and §7 explain the estimator's design, not the CE end-loss tie; ESTIMATORS E3/E4 are estimator-noise statements. F5 (pooled gain along SOAP) is cited.
- OH5 (on hold; measured per-tensor gain on the bso.py variant): its CE result is also a near tie, 1.3453 against the variant's 1.3459 at rate 0.03 (ON_HOLD L118), and its settle step 1 asks whether the measured χ predicts the difference. Not cited (W3). OHCE does not settle OH5 (different code: published SOAP via oh1.py vs the C6 variant; different gain estimator).
- closed/ C6, C8–C11: not touched. closed/SUMMARY "what must not be repeated": no item repeated (no run; no comparison at mismatched rates; no closure from one seed).
- So: a computation from existing logs that no note, row or fact has done. NOT_DONE_BEFORE.

## Row
- R-H9: PASS. No closure language; outcomes (iii)/(iv) keep the derived gain open on CE. Any design choice drawn from (i)/(ii) carries the 3-seed, one-bench, preliminary label (W4).
- R-H14: PASS. "Movement history: new item; stuck loop: no" (L37). Reopening a "no task" miss routing on the owner's explicit request is a new owner decision (charter §8: a return with something new is not a loop).
- R-H5: PASS with W2–W3. Lookups present (L36–37) and the cited log lines are accurate (all 17 summary_v4.txt lines spot-checked); OH1v5's CE item-0 "not resolvable at this cost", OH1v4_theory L233's ±0.032 resolution, OH5's CE tie and arm 3 (per-step pool, 1.3681, RUNS L372) are not cited.
- R-H1: PASS. "gain=ppool (MEMORY_GAIN Thm 5 estimator, a per-tensor stand-in for DESIGN M3's gain)" (L3); the cap is the logged root-test estimate; E12 contrasts are measurement quantities.
- R-H3: PASS. No truncation parameter is set; the log fields (g_ew, bind32 at 0.999 ρ̂32, series_flops) keep their labels.
- R-H4: PASS. One flop-counting convention for both arms (series_flops, L4/L274); published SOAP's direction in both arms; no reference used as a bar; "at SOAP's flops (… stand-in)" not used for a claim.
- R-H11: PASS. "3 seeds, one bench, preliminary" (L3, L8); outcomes read per E12 at 3 units, 2 dof.

## Findings
STRUCTURAL: none.
- W1 WORDING (R-S2, USER_RULES D4; L1, L3): "ties" / "give no end-loss benefit" reads the unresolved paired contrast as no effect. Write "does not resolve against" (OH1v4_theory.md L233: "a fact-based tie that does not resolve the gain choice"), and keep the 2-SE resolution (about ±0.032, sd 0.028 across seeds) beside the mean +0.0043.
- W2 WORDING (R-H5): cite OH1v5's CE item-0 debug, "CE not resolvable at this cost" (STATUS OH1v5), and OH1v4_theory.md L233's note that the 3-seed 2-SE resolution (about ±0.032) is coarser than the decision's stated precision, and say what that implies for the k = 100/300 contrasts: outcome (iv) is a likely, stated result, not a failure of the task.
- W3 WORDING (R-H5): cite OH5's CE near-tie (1.3453 vs 1.3459, rate 0.03, on the bso.py variant; ON_HOLD L118) and arm 3 (per-step pool, 1.3681; RUNS L372), and say OHCE does not meet OH5's settle step (different code and estimator).
- W4 WORDING (R-H9/R-H11; L19, L22): label any design consequence of (i) or (ii) "CE, one bench, 3 seeds, preliminary; not a closure of the derived gain on CE".

QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md | The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md | gain=ppool (MEMORY_GAIN Thm 5 estimator, a per-tensor stand-in for DESIGN M3's gain)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md | an early advantage that persists but is unresolved at 3 seeds
QUOTE: bs_optimizer/active/gates/notes/OH1v4_theory.md | a fact-based tie that does not resolve the gain choice
DECISION: for the memory design (DERIV S2/S4; D4, D6 build on ppool), whether the early-phase gain (k ≤ 300) is worth its 4.5 F/step on CE, or a fixed gain does as well there.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OHCE role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0c
ROW: PASS
SIGN gate=OHCE role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
