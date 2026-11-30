# MSEgap — closed admin (closed_admin:cm fork), four-admin audit round 1, 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md, md5 64eb1dc31028302c891d652167af6883 (checked)
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD bb21a57). Row: R-H0p, R-H0c first, then R-H9, R-H14, R-H5, R-H1, R-H3, R-H4, R-H11.

RULES_AT: 1919c28 HEAD: bb21a57 FRAME_DIFF: read
(Frame diff 1919c28..bb21a57: CHARTER +3 appendix lines (node approvals; 'signed work moves at once'; node for OH1v4_MSE), SWARM_SETUP §0c. None changes the closed row or R-H0p.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L191: obeyed — the end-loss gap is called "fact-based, never called a theory result" (contract L6) and R-H0a says the multi-step account is "Not decided" (L19). L189: obeyed — MSE only, and ppool is called "a stand-in for DESIGN M3's per-direction gain, not BEST_STEP Theorem 12's per-kernel-mode χ_k" (L8). L23: obeyed — moments only; the heterogeneity-aware gain is flagged as an OWNER QUESTION for a later design (L7). L21: obeyed — m = 1, per-tensor truncation named (L8). L9: obeyed — "the cap is the edge of R (estimated at 0.999·ρ̂₃₂, labelled cap-set). No step is read as inside R" (L9).

## R-H0p (premise, whole contract): PASS
Options and reading rules restated in BEST_STEP terms:
1. Why question (L2): why the time-averaged per-tensor pooled gain (a stand-in for M3's weight-basis gain, MEMORY_GAIN A1) ends 11.35/10.63 × floor against 3.99/3.93 for g = 0.1 on MSE (seeds 5, 6), while CE ties. A fact-based multi-step question, labelled so. Allowed. Numbers checked: summary_v4.txt L4 "end/floor 11.3533", L94 "10.6270", L184 "3.9891", L199 "3.9337" (bso_OH1_v4_mse); CE g_ew 0.09552 / 0.1196 / 0.09486 at bso_OH1_v4_ce/summary_v4.txt L67, L157, L247.
2. Diagnosis under test (L13): the theory master's "THEORY ALREADY DECIDES" (OH1v4MSE_theory.md L163–179) — per-step statements [exact: Lemma 0(ii), Theorem 5] plus a multi-step account the theory note itself leaves "fact-based" (L176–177 of that note). The contract tests only the fact-based part. Allowed; no estimator is taken for χ: the shadow χ̂ is "a stand-in" and every bracket is "stated with its width" (L29); part (b) says "a bracket, not a value: quantiles only; the shadow is single-reading" (L26).
3. Reading rule (a), cap (L25): cap interaction "supported only if bind counts or class L counts ... differ enough"; steps "cap-set", none read as inside R. Allowed (E10 classes kept; class L 34 checked at summary_v4.txt L32-region "left the estimate 34").
4. Reading rules (b)–(d): over-gain by bracketed excess (≥ 2×), clip floor vs (g − 0.1) (summary L90 "1/2 sqrt(v_pool) 0.1152" checked), bug by line trace against MEMORY_GAIN §7. Each names the quantity that decides it and keeps "open" as an outcome (L16). Allowed. Note for the theory admin (not my row): the theory note's item 1 lists the drift condition failing (lag bias 0.014–0.025) and Prop. 6's 4th-order uncorrelation "not shown"; neither is one of causes (i)–(iv). The a3 fallback (pool per step vs ppool) separates pooling from time averaging only if it runs.
5. Recommendation "Drop oh1v4mse_a1_s7 and a2_s7" (L38): a run-scheduling recommendation under R-H00, not a closure; the two-seed result stays "MSE preliminary" (L29). Allowed. Recommendation "OH1 v5 must not build its MSE leg on the derived pooled gain until (b) is settled (R-H7)" (L39): a hold, not a closure. Allowed.
No reference is used as a bar; no distributional form; no §8 claim as theory.

## R-H0c (FIRST): NOT_DONE_BEFORE
Checked:
- OH1-r3's gain miss and its diagnosis (ON_HOLD L47–49 at HEAD; STATUS.json L144, L154, L156 "OH1-r3 RUN lines are not to be run"; ESTIMATORS E3/E4; ACCOUNTS (4)): a different estimator (per-direction single-reading pi1, CE); its R-H2b diagnosis does not cover ppool on MSE. Not a repeat.
- P3 / theory/MEMORY_GAIN.md (§7, Theorems 3, 5, Corollary 4): gives the per-step excess and the drift condition, not the multi-step gap (§8 L191). The question is not answered there; the contract cites it as decided where it is (L19).
- OH1 v4 CE/MSE runs and SCORED lines: RUNS.md L383–390 (T6, smoke, the four MSE arms) and OH1v4MSE_theory.md L114–131 ("all four arms missed"): the per-step split by cause is in no fact or note. The task re-reads existing logs for a new quantity (per-step decomposition by cause), with zero new GPU except the already-signed a3_s5 line; what is new and why it can change the answer is stated (L22, L47). Not a repeat.
- closed/README C6, C8–C11; closed/SUMMARY at HEAD; ON_HOLD OH1–OH6, P5: no entry treats ppool on MSE. C11 D1 (λ permuted, not rotated, at refresh) applies to oh1.py's diagonal states but not to the gain readout the task decomposes.
- OH5 (a measured per-tensor gain in place of β₁, on hold): RELEVANT and NOT CITED — see R-H5.
- STATUS.json OH1v4 (L411) and OH1v4_MSE (L435) histories: a new item; no move proposed.
- It asks a why question (L2). Not flawed by design on the closed row.

## Row
- R-H9 (closing): PASS. Nothing is closed. "Drop ... s7" is a scheduling call on signed runs; the OH1 v5 hold is conditional on (b). Text-only: Lookups L47 "OH1-r3 pi1 (closed to further runs)" should read "superseded; its RUN lines are not to be run (STATUS.json L156)": OH1-r3 has no closed/ entry, and "closed" must not be used for it.
- R-H14 (loop): PASS. New item (L48); no move between directories.
- R-H5 (not a repeat; Lookups present and accurate): FAIL.
  - Lookups present (L44–48) and the cited numbers check (summary_v4.txt L4/L94/L184/L199, L32 "0.5755", L90 "0.1152"; CE L67/L157/L247; RUNS.md 383–390; F5 at FACTS L106–110 "MSE, rate 0.01: 0.077–0.681").
  - But the R-H0c answer (L21) and "Tried before" (L47) omit OH5, the on-hold direction on exactly this object: a measured per-tensor gain in place of the fixed gain 0.1. Its MSE result runs the other way: closed/SUMMARY.md L43 "the measured per-tensor gain gave 9.71 against the variant's 10.60 on MSE at rate 0.02 with the same flops" (ON_HOLD L119; 1 seed, on the variant, C6 caveat). OH5's settle step 1 (ON_HOLD L198) is a validated account of why a measured gain helps on MSE. An account of why the derived pooled gain hurts on MSE bears on it, and the contract must say how its causes (i)–(iv) square with OH5's positive MSE result: different direction (bso.py variant's SOAP vs OH1's design), no time averaging, rate 0.02 vs 0.01, one seed. It must also say whether its result changes OH5's settle conditions (no closure implication either way). WORKER_GUIDE §3.2: "a task that touches one must meet or address those conditions". Text-only fix.
- R-H1 (object identity): PASS. ppool named as "MEMORY_GAIN's m = 1, per-tensor truncation, a stand-in for DESIGN M3's per-direction gain, not BEST_STEP Theorem 12's per-kernel-mode χ_k" (L8); shadow χ̂ "a stand-in" (L29); cap "estimated at 0.999·ρ̂₃₂, labelled cap-set" (L9).
- R-H3 (truncations): PASS. m = 1 and per-tensor pooling (L8); finite K via ρ̂₃₂ (L9); quantile bracket width stated (L26, L29).
- R-H4 (baseline): N/A for a per-flop claim (none is made); the comparison is design arm against its own const arm, at equal code and flops (F/step 1085.6 vs 1081.1, summary L4, L184). No reference used as a bar.
- R-H11 (seeds and states): PASS, labelled — "2 seeds, 1 bench, MSE preliminary" (L29). Note: with the s7 lines dropped (L38), any cause found stays a 2-seed preliminary account. It must not be used to close or adopt a gain (charter §3 seeds; MSE seed variance is large, F1c). Decision (1) only holds the MSE leg back, which is consistent with that label.

## Required fixes (BLOCK; all text-only, SWARM_SETUP §2a)
1. Cite OH5 (ON_HOLD L113–119, L195–198; closed/SUMMARY L43) in R-H0c (L21) and Lookups (L47). Say how causes (i)–(iv) are reconciled with OH5's opposite MSE result (9.71 vs 10.60; 1 seed, variant, C6). Say whether the result bears on OH5's settle step 1. State that nothing here settles or closes OH5.
2. L47: replace "OH1-r3 pi1 (closed to further runs)" with "superseded; OH1-r3 RUN lines are not to be run (STATUS.json L156)".

DECISION: whether OH1 v5 (rev 2.2, signed) may build its MSE leg on the derived pooled gain, or must wait for a heterogeneity-aware gain
QUOTE: bs_optimizer/closed/SUMMARY.md | the measured per-tensor gain gave 9.71 against the variant's 10.60 on MSE at rate 0.02 with the same flops
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=64eb1dc31028302c891d652167af6883 items=R-H0c
ROW: FAIL
SIGN gate=MSEgap role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=64eb1dc31028302c891d652167af6883 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
VERDICT: BLOCK

# MSEgap rev 2 — closed admin (closed_admin:cm fork), full round (method changed), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md, md5 475ff2cb3409f5b88338a149cb67d4df (checked); previous rev 1 md5 64eb1dc31028302c891d652167af6883
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 1ce9609). Row: R-H0p, R-H0c first, then R-H9, R-H14, R-H5, R-H1, R-H3, R-H4, R-H11.

RULES_AT: 1919c28 HEAD: 1ce9609 FRAME_DIFF: read
(Frame diff 1919c28..1ce9609: CHARTER +3 appendix lines (node approvals; signed work moves at once; node for OH1v4_MSE), SWARM_SETUP §0c (+21: standing jobs, debt_check, misses routed to why-tasks). None changes the closed row or R-H0p.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L191: obeyed. The end-loss gap is "fact-based" (contract L12), and "the multi-step gap (§8)" is listed under "Not decided" (L19). L189: obeyed, since the contract is MSE only. L21: obeyed: "ppool is MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not BEST_STEP Theorem 12's χ_k" (L12). L9: obeyed: "the cap is the edge of R, estimated at 0.999·ρ̂₃₂, steps labelled cap-set, class L/U kept, none read 'inside R'" (L12). L23: obeyed as theory (no per-direction gain is proposed, and no law is called a result). Method (b), however, uses "moment-matched law [illustration]" (L26) to form a null; see R-H0p item 3.

## R-H0p (premise, whole rev 2): PASS
Options and reading rules, restated in BEST_STEP terms:
1. Why question (L2): why the derived, time-averaged per-tensor pool (a stand-in for M3's weight-basis gain) ends 11.35 / 10.63 × floor on MSE against 3.99 / 3.93 for g = 0.1 (seeds 5, 6), while CE ties. This is a fact-based multi-step question, labelled as such. Allowed. Checked: bso_OH1_v4_mse/summary_v4.txt (md5 c356eea4…) L4 "end/floor 11.3533", L94 "10.6270", L184 "3.9891", L199 "3.9337"; bso_OH1_v4_ce/summary_v4.txt L340 "mean 0.004346, SE 0.01626 (2 dof)".
2. The shadow χ̂ is "named MEMORY_GAIN Theorem 1's clipped single reading, never χ" (L6). The (g − χ̂)² comparison that read the shadow as χ is deleted (L6). This removes the estimator-for-χ reading. Allowed.
3. (b) "Single-common-gain null (heterogeneity)": "one common χ = the pool's unclipped ĝ_t, f = 31, logged κ_u, moment-matched law [illustration]; null sampling error by bootstrap over steps. Heterogeneity supported only where the logged spread exceeds the null's by more than that error; otherwise 'not supported' or 'not resolved'" (L26). The null is a modelled law, labelled an illustration, used in a diagnostic reading rule, not as theory. The quantiles q50/q95 of a clipped single reading depend on the law beyond its matched moments, so a "not supported" reading is conditional on the illustration. On the closed row this does not block: no outcome of (b) closes, adopts or shelves anything (Decision (3), L15, only proposes a new task if (b) is unresolved). NOTE for the theory admin, whose row owns this: if the null is judged a design choice under L23, it is an OWNER QUESTION. Either way, label (b)'s outcomes "conditional on the moment-matched illustration", and read "not supported" as "not resolved" wherever the decision in (3) would turn on it.
4. (a) cap: "supported only if bind / class-L differences track the per-step held-out gap" (L25). Steps are cap-set, and none is read as inside R. Allowed.
5. (c)–(f): clip bias, a bug traced against MEMORY_GAIN §7 / Theorem 3, step map (v) with arm 2's Σς̂² "a labelled stand-in" (L29), and lag (vi). Each names its deciding quantity and keeps "not resolved" as an outcome (L16). Allowed. A miss is not called a theory gap: (d) is the bug check of R-H2b, and causes (v)/(vi) are stand-in and estimator causes. Allowed.
6. Decision (2), "drop oh1v4mse_a1_s7 / a2_s7 ... 2-seed preliminary, a hold not an adoption" (L15), is run scheduling, not a closure. Allowed. "OH1 v5's MSE leg holds until (b) and (e) are resolved (R-H7)" (L35) is a hold. Allowed.
No reference is used as a bar. No §8 claim is made as theory. No new GPU run (L3, L38).

## R-H0c (FIRST): NOT_DONE_BEFORE
- OH5, now cited and reconciled. Contract L21: "OH5 (ON_HOLD L113–119, L195–198; closed/SUMMARY L43): a measured per-tensor gain gave 9.71 vs 10.60 on MSE (1 seed, re-implemented variant, C6 caveat) — the opposite sign. Reconciled in (b)/(e): OH5 used no transport, a per-step gain and SOAP's moments ... Nothing here settles or closes OH5; a cause found here is input to OH5's settle step 1." Checked at HEAD: ON_HOLD L113 "## OH5. A measured per-tensor gain in place of SOAP's fixed $\beta_1$", L119 "MSE, rate 0.02: 9.71 against the variant's 10.60, the same flops", L198 "Settlement step 1 (R-H7)"; closed/SUMMARY L43 matches. Addressed.
- OH1-r3 miss (STATUS.json L156 "superseded by the OH1v4 entry ... OH1-r3 RUN lines are not to be run"): a different estimator (pi1) and loss (CE); not a repeat.
- P3 / MEMORY_GAIN.md: gives the per-step excess (Lemma 0(ii), Theorem 5), not the multi-step gap. Cited as decided where it is (L19).
- OH1 v4 runs and SCORED lines: RUNS.md L383–390 (T6 a1–a3, smoke, the four MSE arms; checked) and OH1v4MSE_theory.md L114–131. The new method reads logged JSONs only (L24), for a split by cause that no fact or note has (L20 "Split by cause: not measured"). Not a repeat. The only further run named, a3_s5, is already signed (L15) and is not run by this contract.
- OH1v4MSE_theory.md L195 "R-H2b SUPERSEDED (MSE gain diagnosis)" is cited (L7), so heterogeneity is under test, not decided. Consistent.
- closed/README C6, C8–C11 and closed/SUMMARY: no entry covers ppool on MSE.
- STATUS.json: the item is new; no move. It asks a why question (L2).

## Rev 1 findings, against the diff
1. Cite and reconcile OH5: FIXED (L8 "closed 1–2 → OH5 cited and reconciled (R-H0c, Lookups)"; L21; L43 "Tried before: OH5 (on hold; opposite MSE sign, reconciled above)"). Text-only remainder (non-blocking): the stop condition (L16) lists "(a)–(f) ... and (1)–(3) answered" but not the OH5 applicability check that L21 promises. Add "and, for the cause(s) found, whether it applies to OH5's setting (no transport, per-step gain, variant, rate 0.02)". L21 omits the rate (OH5 is at MSE rate 0.02) and that OH5 ran on the bso.py variant, not OH1's design. Add both to the listed differences.
2. "OH1-r3 ... closed" → "superseded": FIXED (L21 "OH1-r3: superseded, RUN lines not to be run (STATUS.json L156)"; L43 "OH1-r3 (superseded)"). No remaining use of "closed" for OH1-r3.

## Row
- R-H9 (closing): PASS. Nothing is closed. L21 says "Nothing here settles or closes OH5". Dropping s7 is scheduling, labelled "a hold not an adoption" (L15).
- R-H14 (loop): PASS. "Movement history: OH1v4, OH1v4_MSE; new item. Stuck loop: no." (L43). No move proposed.
- R-H5 (not a repeat; Lookups present and accurate): PASS. Lookups are present (L40–43). Cited lines check: summary_v4 L4/L9/L67/L94/L99/L157/L184/L199; T6 summary L32 "g_t >= 0.4 on 99 steps (INVESTIGATE before the runs)"; OH1v4MSE_knowledge.md L84 "The clip bias bound at s5, k ≤ 100 is 0.06684"; OH1v4MSE_theory.md L195; AF2 MSE "0.016–0.741" (knowledge/adam/FACTS.md L26); RUNS.md 383–390; ON_HOLD and closed/SUMMARY lines above. One text-only, non-blocking fix: "clipb = ½√(v_pool/T*) (0.035–0.067)" (L27, L9). The arm-1 THEORY CHECKS medians are 0.06684, 0.03355, 0.03896 (s5) and 0.03473, 0.03225, 0.03272 (s6) (summary_v4.txt L34, L63, L92, L124, L153, L182), so the range is 0.032–0.067.
- R-H1 (object identity): PASS. ppool is a stand-in (L12). The shadow is Theorem 1's clipped single reading, "never χ" (L6). Arm 2's noise share is computed with "arm 1's Σς̂² as a labelled stand-in" (L29). The cap is estimated and labelled cap-set (L12).
- R-H3 (truncations): PASS. m = 1, per-tensor pooling (L12); phases as a stated split (L24); the illustration null is labelled (L26); "every bracket with its width" (L31).
- R-H4 (baseline): N/A. No per-flop or reference claim; the design arm is compared with its own const arm on the same code (F/step 1085.6 vs 1081.1, summary L4, L184).
- R-H11 (seeds and states): PASS, labelled "2 seeds, 1 bench, MSE preliminary" (L31). Dropping s7 keeps any found cause a 2-seed preliminary account: a hold, not an adoption (L15, L35).

## Non-blocking text fixes (to the author, with the next revision)
1. L16 / L21: add OH5 applicability to the stop condition; list the rate 0.02 and the bso.py variant among OH5's differences.
2. L9 / L27: clip-bias range 0.032–0.067 (summary L34–L182 medians).
3. L26: label (b)'s outcomes "conditional on the moment-matched illustration" (theory admin to rule whether it is an OWNER QUESTION).

DECISION: whether OH1 v5's MSE leg may build on the derived pooled gain; whether oh1v4mse_a1_s7 / a2_s7 run; whether any further run is needed
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | Nothing here settles or closes OH5; a cause found here is input to OH5's settle step 1.
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=475ff2cb3409f5b88338a149cb67d4df items=R-H0c
ROW: PASS
SIGN gate=MSEgap role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=475ff2cb3409f5b88338a149cb67d4df items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
VERDICT: PASS

# MSEgap rev 3 — closed admin (closed_admin:cm fork), delta round (SWARM_SETUP §2a), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md, md5 4afa633202febfe3239d4855600f46a2 (checked); previous rev 2 md5 475ff2cb3409f5b88338a149cb67d4df
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 791af03). R-H0p on the whole revision; rev 2 text notes 1–3 against the diff; R-H0c for the new readout runs R1/R2; the row on the changed parts.

RULES_AT: 1919c28 HEAD: 791af03 FRAME_DIFF: read
(Frame diff 1919c28..791af03: CHARTER +3 appendix lines (node 62316800 approval scope, signed work moves at once, node for OH1v4_MSE); SWARM_SETUP §0c +21 (standing jobs, debt_check, misses routed to why-tasks, node requests list gate pauses, run summaries read in full). Nothing touches the closed row's items or this audit.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
- Obeyed? L9/L21: obeyed (cap = edge of R, estimated at 0.999·ρ̂₃₂, steps "cap-set", none called "inside R", rev 3 L9). L23: obeyed. The null laws are "[illustration]", "outcomes conditional on them" (L9, L22). τ̂² is "a diagnostic only, no per-direction gain proposed" (L9), so MEMORY_GAIN Theorem 7's deferred OWNER QUESTION (trust-level reading) is not triggered. L189: obeyed (MSE only). L191: obeyed (the multi-step gap is "fact-based", L9; "the multi-step gap (§8)" is listed as not decided, L16).

## R-H0p (whole rev 3): PASS
- Options and readings, in BEST_STEP terms:
  - (a)–(f) are per-phase causes read from logs, each "supported / refuted / not resolved" (L13). None reads a run outside R as theory evidence.
  - (b) can only be "supported" or "not resolved", and "not resolved" leads to R1 (L22). There is no refutation from an underpowered null.
  - (e) has a stated refutable criterion and a derived η* ratio with its truncation "[truncation: G-weighting of the noise dropped]" (L25).
- The per-direction readout: "MEMORY_GAIN Theorem 3's predictable corrected χ̂_T … a stand-in for DESIGN M3's per-direction gain, not Theorem 12's χ_k" (L29). The weight-basis estimator is named a stand-in and not taken for χ_k. Its error is given: "block-bootstrap error, minimum detectable sd_S(χ) stated (target ≤ 0.13 at k 50–100)" (L29). It is predictable ("readings through t − 1 only", L29), so it is not the current-reading gain MEMORY_GAIN §7 item 4 rules out.
- The shadow stays "Theorem 1's clipped single reading" via R-H0a (L16) and rev 2's change list.
- No reference used as a bar; no §8 claim as theory; no distributional form as a result.

## Rev 2 text notes against the diff
1. CONFIRMED: rev 3 L13 "for each cause found, whether it applies to OH5's setting"; L18 "rate 0.02, bso.py variant, no transport, per-step gain, 1 seed, C6 caveat".
2. CONFIRMED: rev 3 L23 "(0.035–0.067 k ≤ 100; 0.032–0.067 all phases)". Checked against bso_OH1_v4_mse/summary_v4.txt (md5 c356eea4…): "clip bias bound" medians at L34, 63, 92, 124, 153, 182 = 0.06684, 0.03355, 0.03896, 0.03473, 0.03225, 0.03272, giving 0.032–0.067 over all.
3. CONFIRMED: rev 3 L22 "Conditional on the null laws."; L9 "outcomes conditional on them".

## R-H0c on the new readout runs R1/R2: NOT_DONE_BEFORE
- R1 = arm 1 (ppool), MSE, seed 5, 100 steps; R2 = arm 2, same shape (L30). These retrace the trajectories of oh1v4mse_T6_a1 / _a2 (knowledge/RUNS.md L383–384; also a1_s5 / a2_s5, L387, L389). The contract makes this explicit: the smoke "checks held-out at k = 10, 20 equal T6 mse_s5_a{1,2}.json to ≤ 1e-6 relative (read-only proof)" (L30).
- What is new and why it can change the answer: τ̂² and the predictable per-direction χ̂_T were never logged ("Split by cause, τ² and arm 2's noise: not measured", L17), and arm 2 logs "only g" (L25). R1 decides (b) when (b) is "not resolved" (L22); R2 removes the arm-2 noise stand-in in (e) (L25, L29).
- Earlier per-direction readings exist: OH1-r3's pi1 (RUNS L288, L298; CE; a current-reading clipped estimator) and the v4 shadow quantiles chi_f0/q50/q95 (Theorem 1, already logged and used in (b)). R1's estimator differs from both: it is predictable, corrected, and per MEMORY_GAIN Theorem 3. So R1 is not a repeat.
- OH5 is still reconciled (L18, L13). Nothing in closed/ (C6, C8–C11) or ON_HOLD is a readout of τ². The conditional R2 and the follow-up named outside the task (L32) are not runs of closed items.

## Row on the changed parts
- R-H9 (closing): PASS. Nothing closed or shelved. a3_s5 "not run" gives its reason (L12). Dropping s7 is "a hold, not an adoption" (L12).
- R-H14 (loop): PASS. New item; "Movement: OH1v4, OH1v4_MSE; new item; stuck loop: no" (L39).
- R-H5 (not a repeat; Lookups): PASS, with a text note. The Lookups are present (L38–39) and the R-H0c answer is right when checked. "Tried before" (L39) does not name the trajectories R1/R2 retrace (RUNS L383–384) or the earlier per-direction readings (pi1, RUNS L288/L298). Both differences are stated elsewhere (L17, L29–30).
- R-H1 (object identity): PASS. The χ̂_T stand-in is named (L29); ppool is "a stand-in for DESIGN M3's gain, not BEST_STEP Theorem 12's χ_k" (L9); arm 2's Σς̂² is bracketed (L25).
- R-H3 (truncations): PASS. T = 50, a parameter; EMA form; "[truncation: G-weighting of the noise dropped]" (L25); m = 1 per-tensor (L9).
- R-H4 (baseline): N/A. The design arm is compared with its own const arm on the same code; no per-flop claim.
- R-H11 (seeds and states): FAIL. Rev 2's labels line ("- Labels: 2 seeds, 1 bench, MSE preliminary; shadow and pool are stand-ins; every bracket with its width.", rev 2 L31) was deleted in rev 3, and no replacement labels the result. The causes (a)–(f) are to be marked "supported" from 2 seeds of logs (L13), and R1/R2 are 1 seed (seed 5), 100 steps (L30). Their outcome feeds decision (1) on OH1 v5's MSE leg (L12). The only label left covers the s7 drop ("2-seed preliminary", L12). Under R-H11 an unlabelled claim from fewer than 3 seeds is a FAIL.

## Required fix (text-only, SWARM_SETUP §2a: confirm against the diff, no full round)
1. Restore a labels line: "Labels: logs 2 seeds (5, 6), R1/R2 1 seed (5), 100 steps, 1 bench, MSE: preliminary; causes found are kept out of a final account until replicated; shadow, pool and χ̂_T are stand-ins; every bracket with its width."
## Non-blocking text note
2. L39 "Tried before": add "R1/R2 retrace oh1v4mse_T6_a1/_a2 (RUNS L383–384) with a read-only τ hook; earlier per-direction readings: OH1-r3 pi1 (RUNS L288, L298), the v4 shadow quantiles (Theorem 1)".

DECISION: whether OH1 v5's MSE leg may build on the derived pooled gain; whether oh1v4mse_a1_s7 / a2_s7 run; R1 when (b) is not resolved, R2 when (e) is not resolved
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | nothing here settles or closes OH5; a cause found is input to its settle step 1.
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=4afa633202febfe3239d4855600f46a2 items=R-H0c
ROW: FAIL
SIGN gate=MSEgap role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=4afa633202febfe3239d4855600f46a2 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
VERDICT: BLOCK (R-H11; one text fix)

# MSEgap rev 4 — closed admin (closed_admin:cm fork), full round (method changed: ablations), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md, md5 7db557aca2642b96ab1c9fa25bea8051 (checked); previous rev 3 md5 4afa633202febfe3239d4855600f46a2
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 85d522e). Full audit: R-H0p, R-H0c per arm (A vs OH5 / OH1 fixed-gain history; B vs earlier one-step tests; C = signed oh1v4mse_a3_s5), labels line, the row.

RULES_AT: 1919c28 HEAD: 85d522e FRAME_DIFF: read
(Frame diff 1919c28..85d522e: CHARTER +3 appendix lines (node 62316800 scope, signed work moves at once, node for OH1v4_MSE); SWARM_SETUP §0c (standing jobs, debt_check, misses routed, node requests with gate pauses, run summaries read in full). Nothing touches the closed row's items or the BEST_STEP rulings.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L191: - Anything about more than one step or about the final loss.
- Obeyed? L9/L21: obeyed. The cap is the edge of R, estimated at 0.999·ρ̂₃₂ (labelled); steps are "cap-set"; a non-finite value is "left R or unclassified, never 'inside R'" (rev 4 L10). L23: obeyed. "no distributional form; no per-mode trust level (all gains are one scalar per tensor)" (L10); rev 3's null laws are dropped (L7). L191: obeyed. "every end-loss prediction below is fact-based" (L10); R-H0a "does not decide the end loss of any arm (§8 L191)" (L18).

## R-H0p (whole rev 4): PASS
- Arm A (L23): fixed g = 0.41 is "a disclosed interim constant", and it is held against arms 1 and 2. The readings "level carries the gap / estimator carries it" are about the design's gain, not the theory. Allowed.
- Arm B (L24):
  - (i) O4's η*(u) is "exact for Φ₁" (a truncation of order 1, R dropped, then capped at 0.999·ρ̂₃₂ of its own u).
  - (iii) the line optimum of the real loss on [0, 0.999·ρ̂₃₂(u)) is E7's computation. Neither is called the best step.
  - Its reading separates direction (iii) from scale ((i) against (iii)) at shared states, so there is no cross-arm state confound.
  - Allowed.
- Arm C (L25): a window-lag reading of a signed arm. Allowed.
- ppool is "MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not Theorem 12's χ_k" (L10). No estimator is taken for χ_k, and no per-direction readout survives (L27).
- No reference is used as a bar, no §8 claim is made as theory, and no distributional model is used.
- Decision (2) (drop a1_s7/a2_s7) is "a hold, not an adoption" (L13).

## R-H0c per arm: NOT_DONE_BEFORE
- **C (window).** "No new code: the signed oh1v4mse_a3_s5 … C runs to 600 as signed" (L25, L26). At HEAD, oh1v4mse_a3_s5 has signed RUN lines (OH1v4MSE_code.md L112/L132/L155; OH1v4MSE_active.md L114) but no RUNS.md row; the MSE rows stop at a2_s6 (RUNS L383–390). It has no SCORED line either: OH1v4MSE_theory.md L157–159 rules "a3_s5 … should run". So C is the first run of a signed, never-run arm, not a repeat. Its T6 shape (100 steps) is RUNS L385, which C extends to 600.
  - Text note: L22 says "via runq with GATE=MSEgap" for all arms. C must run once, under one RUN label, either OH1v4MSE's signed line or a new MSEgap line. It must not be queued by both tasks.
- **A (gain level).** Every earlier fixed-gain arm used g = 0.1 (β₁ 0.9):
  - the OH1 grid gain=const (RUNS L19);
  - OH1 v2 and OH1-r3's const arms;
  - OH1 v4 arm 2 on CE and MSE (RUNS L389–390, "β₁ 0.9 control");
  - P1's fixed-gain MSE task, which never ran (ON_HOLD OH1 block).
  No run at g = 0.41 exists in RUNS.md, held/ or dbg_*. OH5 (ON_HOLD L113–119 in the working tree; closed/SUMMARY L43) is the measured per-tensor gain on bso.py's variant: MSE rate 0.02, 9.71 against 10.60, 1 seed, no transport. A is a fixed level on OH1 v4's code, so it is not OH5's object. The contract reconciles them: "arms A and C are its nearest analogues and are reported against it; nothing settles OH5" (L20), and the stop rule asks "whether it applies to OH5's setting" (L14). A does not claim to meet OH5's settle step (account first, then published SOAP at 3 seeds), and needs not.
- **B (direction vs scale at shared states).**
  - Earlier one-step tests at shared states are F20/P2 (CE, published-SOAP θ_150/θ_500), P7 items 1–3 (CE, published-SOAP states) and A5/F16 (CE SOAP tail). None is on MSE or on an OH1 v4 trajectory, and none compares a ppool direction with a const-memory direction. Not a repeat.
  - The replay of arm 1 to k = 500 retraces oh1v4mse_a1_s5 (RUNS L387). What differs and why is stated: the shadow const memory and the state saves (L24), and "every held-out point of the replay equals mse_s5_a1.json … to ≤ 1e-6 relative; any difference stops B" (L31).
- closed/ (C6, C8–C11) has no entry on the MSE gain gap. OH1-r3 is "superseded" (L20). STATUS.json: MSEgap is a new item.

## Labels (rev 3 fix)
- CONFIRMED: rev 4 L34 "Existing results '2 seeds, MSE preliminary'; every new arm '1 seed, preliminary'; A's constant and B's shadow state disclosed; ρ̂ a root-test estimate."
- NOT complete. R-H0b (L19) states "T6 to k = 100 (held-out: pool 52.78, ppool 50.83, const 26.82 × floor …), so per-step pooling vs windowed is answered to k = 100 (window not the cause there)". The same line reads "so η* does not set the step there" from T6's cap-set counts.
  - T6 is 1 seed and 100 steps, and RUNS.md logs it as "timing run, not a result … no ranking" (L383–385).
  - The labels line calls existing results "2 seeds", which is wrong for T6.
  - Two partial causal conclusions ("answered", "not the cause", "does not set the step") rest on an unlabelled 1-seed timing run. They narrow the why-question and set C's prediction (L25). That is R-H11.

## Row
- R-H9 (closing): PASS. Nothing is closed or shelved. "nothing settles OH5" (L20). Dropping s7 is "a hold, not an adoption" (L13). An arm "between" gets seed 6 (L15).
- R-H14 (loop): PASS. "Movement: new item; stuck loop: no (method changed)" (L40). The changes from rev 3 are real (ablations replace the log tests, L6–7).
- R-H5 (repeat; Lookups): PASS with a text note. The Lookups are present (L39–40), and R-H0c above holds when checked. "Tried before" (L40) does not name the fixed-gain history at g = 0.1 that A differs from, or the arm-1 trajectory B replays (RUNS L387). Both differences are stated elsewhere (L23, L24, L31).
- R-H1 (object identity): PASS. ppool is a stand-in (L10). The shadow is "oh1.py L450–455's update on the same readings and transport" (L24). O4 and E7 are named. The cap is labelled an estimate.
- R-H3 (truncations): PASS. m = 1 per tensor; O4 is order 1; the cap is at the root-test order 32. All are stated (L10, L24).
- R-H4 (baseline): N/A. The arms are compared with OH1 v4's own arms on the same code and seed. There is no per-flop claim, and no published-SOAP comparison is made.
- R-H11 (seeds and states): FAIL, text only. The T6-based conclusions above are unlabelled, and the labels line says "2 seeds" for results that include 1-seed T6 readings. The new arms are correctly "1 seed, preliminary" (L34). The one-seed design (L15) is justified by pairing, and it is used only for hold and gating decisions, not for adopting or closing.

## Required fix (text-only, SWARM_SETUP §2a: confirm against the diff)
1. L19 and L34: label the T6 readings "1 seed (5), 100 steps, T6 timing run (RUNS L383–385: not a result, no ranking), preliminary", and soften "answered to k = 100 (window not the cause there)" and "η* does not set the step there" to "suggested by T6 (1 seed, 100 steps)". Alternatively, drop them as conclusions and keep them as context for C's prediction.
## Non-blocking text notes
2. L22/L25: state that C runs once, under one RUN label (OH1v4MSE's signed oh1v4mse_a3_s5 line, or a new MSEgap line), and not under both gates.
3. L40 "Tried before": add the g = 0.1 fixed-gain arms (OH1 grid, v2, r3, v4 arm 2; RUNS L19, L389–390) that A differs from by level, and the arm-1 trajectory B replays (RUNS L387).

DECISION: whether OH1 v5's MSE leg may build on the derived pooled gain; whether oh1v4mse_a1_s7 / a2_s7 run; whether a design task on the step scale under a noisy memory is opened
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | arms A and C are its nearest analogues and are reported against it; nothing settles OH5.
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=7db557aca2642b96ab1c9fa25bea8051 items=R-H0c
ROW: FAIL
SIGN gate=MSEgap role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=7db557aca2642b96ab1c9fa25bea8051 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
VERDICT: BLOCK (R-H11; one text fix)

# MSEgap rev 5 — closed admin (closed_admin:cm fork), delta round (SWARM_SETUP §2a), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md, md5 dbefbfe35bfcf47f9c23cd4c90b4c07c (checked); previous rev 4 md5 7db557aca2642b96ab1c9fa25bea8051
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD e71f0c8). R-H0p on the whole revision; the rev 4 label fix; R-H0c for the changed arm C (ppool, T = 10, replacing the signed oh1v4mse_a3_s5); the row on the changed parts.

RULES_AT: 1919c28 HEAD: e71f0c8 FRAME_DIFF: read
(Frame diff 1919c28..e71f0c8: CHARTER +3 appendix lines (node 62316800 scope; signed work moves at once; node for OH1v4_MSE), SWARM_SETUP §0c. Nothing touches the closed row's items or the BEST_STEP rulings.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L191: - Anything about more than one step or about the final loss.
- Obeyed? L9/L21: obeyed. The cap is the edge of R, estimated at 0.999·ρ̂₃₂; non-finite values are "left R or unclassified; inside R would be a bug" (rev 5 L11). L23: obeyed. "one scalar gain per tensor in every arm; A's schedule is per tensor, not per direction" (L11). L191: obeyed. "every end-loss prediction is fact-based, none is theory" (L11).

## R-H0p (whole rev 5): FAIL (arm C's reading)
- A (L24): a per-tensor gain schedule taken from arm 1's logged phase medians, applied through the const memory (b1 = 1 − g), disclosed as an interim setting (L31). Its readings are about the design's gain. Allowed.
- B (L25): (i) O4's η* (order 1, value cited from E11, not measured); (ii) the real-loss line optimum on [0, 0.999·ρ̂₃₂(u)) searched on a disjoint 256 pool (E7). Neither is called the best step; g*_W is cited as PENDING with nothing resting on it before merge (L19). Allowed.
- ppool is "MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not Theorem 12's χ_k" (L11). No gain is taken for χ_k. Allowed.
- **C (L26): "C: window lag alone. ppool with a fixed window T = 10 (new `Tfix`; same estimator, current reading excluded, within-batch noise), against arm 1's T* (logged per tensor)."** Arm 1's window is T* = (2(1−g)²v_pool/ġ²)^{1/3}, re-set every `tre` steps (bench/oh1.py L113, L311–319; MEMORY_GAIN Theorem 3(iv) and §7 item 2's MSE optimum). It is logged at 7.4–223.6 per tensor for s5 k ≤ 100, and up to ~1100 later ($SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt L12–31, L41–45, L70–74). By MEMORY_GAIN Theorem 3(ii) (L193: "Var=(1−χ)² v/T") and (iii) (L218–220: clip bias ≤ ½ sd), cutting the window from T* to 10 also raises the estimate's sd and its upward clip bias by about √(T*/10): about 1–5× at the k ≤ 100 T* values and up to ~10× late. The logged clip-bias bound at T* is already median 0.067 (summary_v4.txt L34). So C changes the lag AND the gain's fluctuation and upward clip bias. The upward bias is the over-gain cause the task tests (A's "with arm 2" reading names "per-step fluctuation" as a cause, L24). Calling C "window lag alone" misstates a merged theory statement (theory/MEMORY_GAIN.md Theorem 3(ii)–(iii)). Its prediction, "between or with arm 1", cannot be read as lag, since a rise in fluctuation or clip bias gives the same outcome. Not allowed as labelled.
- No reference is used as a bar; no §8 claim is made as theory; no distributional model is used.

## Rev 4 label fix (R-H11): confirmed
- L20: "T6 indicated (1-seed timing run) that the per-step pool tracks ppool to k = 100; cap-set 91/99 vs 90/99 (s5, k ≤ 100)". The two rev 4 conclusions ("answered to k = 100 (window not the cause there)", "η* does not set the step there") are gone.
- L31: "Labels: existing results 2 seeds, MSE preliminary; every new arm 1 seed, preliminary; A's schedule, C's T = 10, B's shadow disclosed interim settings; ρ̂ a root-test estimate." "2 seeds" now covers only the a1/a2 runs at s5/s6 (RUNS L387–390); T6 is labelled separately at L20. Fixed.
- The non-blocking rev 4 notes are also fixed: C now runs under its own RUN label, gate MSEgap and its own OUT_V4 (CHANGES L8: "own RUN label, gate MSEgap, own OUT_V4"; L23), and "Tried before" (L37) names the g = 0.1 fixed-gain arms (RUNS L19, L389–390) and arm 1's trajectory (RUNS L387).

## R-H0c, changed arm C: NOT_DONE_BEFORE
- ppool at a fixed window T = 10 has not been measured. knowledge/RUNS.md at HEAD has no Tfix or fixed-window run. Ppool runs (oh1v4_ce_a1_*, oh1v4mse_a1_*, T6 a1) all use T*. Per-step pool runs (OH1-r3 arm 9 1.3741, RUNS L348; oh1v4_ce_a3_s5 L372; T6 a3 L385) have no window and include the current reading. F5 is a pooled stand-in along SOAP. So C is not a repeat; the differences from arm 1 are stated (L26).
- **Dropping the signed oh1v4mse_a3_s5** (L14: "do not run oh1v4mse_a3_s5 (C replaces it; three confounded differences)"). This is decision (2) of a contract with a reason: a3_s5's gain=pool differs from ppool in three ways (current reading, two-halves noise, per step; CHANGES L8, citing MEMORY_GAIN Theorem 1(a), §4). It is a change of plan, not a result and not a closure: the window question stays open through C. STATUS.json L440 (OH1v4_MSE next: "R-H7 decision on a1_s7, a2_s7, a3_s5") is consistent with a pending decision. Not R-H9. Non-blocking: the a3_s5 RUN line stays signed in OH1v4MSE_active.md L114. When the decision is taken, the coordinator records it there and in STATUS (withdrawn, with this reason) so the line does not remain pending.

## Row (changed parts)
- R-H9 (closing): PASS. Nothing is closed. a3_s5 and a1_s7/a2_s7 are "a hold, not an adoption" (L14), and OH5 is "nothing settles OH5" (L21).
- R-H14 (loops): PASS. New item, no move (L37: "Movement: new item; stuck loop: no").
- R-H5 (repeat; Lookups): PASS. Lookups present and accurate at HEAD (L37); C is not a repeat (above).
- R-H1 (object identity): FAIL. Arm C is labelled "window lag alone" (L26), but changing T from T* (7–1100) to 10 also changes the gain estimate's variance and upward clip bias (MEMORY_GAIN Theorem 3(ii)–(iii)). The arm compared is not what the text says it is.
- R-H3 (truncations): PASS. m = 1 per tensor, O4 order 1, cap at root-test order 32; T = 10 is a disclosed setting (L31).
- R-H4 (baseline): N/A. Internal arms on the same code and seed; no per-flop or published-SOAP comparison.
- R-H11 (seeds and states): PASS. Labels at L31, T6 labelled at L20, and arm "between" gets seed 6 (L16).
- Note for the theory and active admins (not my row): T = 10 is a disclosed underived constant whose value the C reading depends on (R-H6(c)). MEMORY_GAIN §7 item 2 gives the bounds T ≥ v_pool/ε², T ≤ ε/|ġ| − 1 from the run's own plug-ins.

## Required fix
1. Arm C (L26, and L8 "isolating the lag"): relabel it as "short window: less lag, larger gain fluctuation and upward clip bias (MEMORY_GAIN Theorem 3(ii)–(iii); clip-bias bound ½√(v_pool/10), against the logged 0.067 at T*)". Make the reading two-sided: "with arm 2" means lag carries the gap even though fluctuation rose; "with arm 1 / between" is not attributed to lag. Or change the arm so only the lag moves, for example T* with Theorem 3(iv)'s lag term −L_S ġ removed. Log the per-tensor sd and clip-bias bound at T = 10 next to arm 1's. This changes the method of arm C, so the theory admin re-checks it.

DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop a1_s7/a2_s7 and do not run oh1v4mse_a3_s5; (3) whether a design task on the gain's target or on O4's scale under a noisy memory is opened
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | **C: window lag alone.** ppool with a fixed window T = 10
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=dbefbfe35bfcf47f9c23cd4c90b4c07c items=R-H0c
ROW: FAIL
SIGN gate=MSEgap role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=dbefbfe35bfcf47f9c23cd4c90b4c07c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

---
# Rev 5.1 delta (closed admin cm fork, 2026-11-30): bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1v4-MSE-gain-gap-rev5.1.md, md5 c8c90794d2c7d437a50ff3c42ef194c6 (diff against rev 5, md5 dbefbfe35bfcf47f9c23cd4c90b4c07c)
RULES_AT: 1919c28 HEAD: c167b31 FRAME_DIFF: read
(Frame diff since 1919c28: CHARTER appendix +3 lines (node 62316800 approval, "Signed work moves at once", node for OH1v4_MSE); SWARM_SETUP §0c (standing jobs, debt_check, miss routing, failure-series calibration). None changes the closed row's items for this check.)

## Rev 5 finding (R-H0p, R-H1: arm C "window lag alone" confounded lag with spread and clip bias): RESOLVED
- Rev 5.1 L6: "Arm C DROPPED (tm; cm; am2 D1): the logged lag bias −(T+1)/2·ġ moves g by < 0.04 against a 0.2–0.6 gap, so the lag cannot carry a factor-2 share; and a fixed T = 10 is not the lag alone (it also changes the estimate's spread and clip bias ½√(v_pool/T)). Its cost, RUN label, OUT_V4 and `Tfix` code are removed."
- No live text still claims a lag-alone test. Why question L2: "(The window lag is no longer tested; see CHANGES.)". Method lists only A and B: L34 "run_oh1.sh `ARMSET=gap` (A, B; …)", Tfix gone; cost L39 "A: … B: …", 2 lanes. The one remaining "isolating the lag" is in the rev 5 change history (L12, under "## CHANGES (rev 5)"), superseded by L6; see text note 1.

## Reasons for dropping C (R-H9, R-H0p): PASS
- The lag is not read as closed. It is answered as a computation the theory gives (MEMORY_GAIN Theorem 3(iv), first order, with the run's logged plug-in ġ), the R-H0a route: compute what the theory gives, do not measure it. This agrees with MSEgap_theory.md L572: "whether the lag could move g toward 0.1 is decided, as a computation from Theorem 3(iv) and the logged lagbias: it cannot, at first order." Rev 5.1 L6 labels it "plug-in, preliminary". Nothing moves to closed/ and no on-hold entry changes, so R-H9 has no closure to judge.
- The window's other channel (spread and clip bias) stays under test: arm A's reading "with arm 2 → the per-step fluctuation or per-tensor dispersion of ppool's estimate carries it" (L30) covers it. The window question is therefore not left untested by omission.
- Decision (2), L18: "do not run oh1v4mse_a3_s5 (three confounded differences from ppool; the lag it would add is below the gap, rev 5.1)". This is a stated change of plan with its reason, not a result. The rev 5 block's non-blocking note stands: the coordinator records the a3_s5 RUN line (OH1v4MSE_active.md L114) as withdrawn with this reason when decision (2) is taken.

## Changed items (rev 5 → 5.1)
- L1–4 header, status, why question: bookkeeping and the lag sentence above. PASS.
- L6 arm C dropped: PASS (above).
- L7 arm A schedule: 50-step blocks of arm 1's logged per-step g medians in place of three phase medians; script bench/mse_gap_sched.py (new, read-only, md5 at commit); residual deviations stated. This refines the level schedule ablation, so its object is unchanged: a level schedule without the estimator. R-H0c: a block schedule of logged gains has never been run. Earlier fixed-gain arms are g = 0.1 (RUNS L19 (CE, now labelled so: "OH1 grid (gain=const) CE"), L389–390). Not a repeat. The cited phase values match summary_v4.txt (md5 c356eea4…): L9 0.7127, L38 0.626, L67 0.4102, L99 0.6999, L128 0.6024, L157 0.2995, i.e. "s5 0.71 / 0.63 / 0.41, s6 0.70 / 0.60 / 0.30" (L28). PASS.
- L8 / L29 arm A bias correction: "the const path's effective gain is (1 − b1)/(1 − b1^t) (oh1.py L454)" matches oh1.py L454 `chis.append((1 - b1) / (1 - b1 ** t))`. The per-tensor b1 is disclosed as new code, and the shared betas are at oh1.py L271/L408 as cited. The k ≤ 100 reading is labelled "bias-corrected level". A code-trace item for the code auditor and the theory admin. PASS on my row.
- L18 decision (2) wording: PASS (above).
- L34–39 code, pre-run, labels, cost: C removed consistently (2 smokes, 2 lanes; total 1.9e14 flops = 9.8e13 + 8.2e13 + 2.3e12 + 6.6e12, which checks). Labels L36: "existing results 2 seeds, MSE preliminary; every new arm 1 seed, preliminary; A's schedule, B's shadow disclosed interim settings". PASS.
- L42 Lookups: "RUNS L19 (CE)" label added; "Tried before" as rev 5. PASS.

## R-H0p (changed lines): PASS
- No theory object is treated as a design option. No estimator is taken for χ_k: ppool and the schedule are DESIGN M3 / MEMORY_GAIN §7 weight-basis per-tensor gains, and A tests "the level schedule without the estimator". No distributional model, no reference used as a bar, no §8 claim as theory. The lag reading is a first-order theory computation labelled preliminary.

## Row (changed parts)
- R-H0c: NOT_DONE_BEFORE (arm A's block schedule is new; B unchanged from rev 5, not a repeat; C removed).
- R-H9: PASS (nothing closed; a1_s7/a2_s7 "a hold, not an adoption", L18).
- R-H14: PASS (new item, no move; L42).
- R-H5: PASS (Lookups accurate at HEAD; RUNS L19 now labelled CE).
- R-H1: PASS (C's misnamed object removed; A and B named as what they are).
- R-H3: PASS (m = 1 per tensor; O4 order 1; first-order lag computation).
- R-H4: N/A (internal arms; no per-flop or published-SOAP comparison).
- R-H11: PASS (L36 labels; L24 "1-seed timing run"; L20 seeds rule, one seed per arm, labelled preliminary).

## Text-only notes (not blocking)
1. L12 (rev 5 change history) still reads "C is now ppool with a fixed short window, isolating the lag". Append "(superseded by rev 5.1 L6: C dropped)" so a reader of the history does not take it as live.
2. L6: label the lag reading "[first order]" next to "plug-in, preliminary", as Theorem 3(iv) is first order (MEMORY_GAIN §4 (iv)).

DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop a1_s7/a2_s7 and do not run oh1v4mse_a3_s5; (3) whether a design task on the gain's target or on O4's scale under a noisy memory is opened
QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1v4-MSE-gain-gap-rev5.1.md | Arm C DROPPED (tm; cm; am2 D1)
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=c8c90794d2c7d437a50ff3c42ef194c6 items=R-H0c
ROW: PASS
SIGN gate=MSEgap role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=c8c90794d2c7d437a50ff3c42ef194c6 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# Rev 5.2 delta (closed admin cm fork, 2026-11-30): bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md, md5 090e6bf1b5dbd359a3621ebb8bed9a23 (diff against rev 5.1, md5 c8c90794d2c7d437a50ff3c42ef194c6)
RULES_AT: 1919c28 HEAD: 6874afa FRAME_DIFF: read
(Frame diff 1919c28..6874afa read: CHARTER +3 owner node decisions (62316800 approved once; signed work moves at once; node for OH1v4_MSE); SWARM_SETUP §0c standing jobs and debt rules. Nothing touches BEST_STEP, R-H0p or the closed row's items.)

## Rev 5.1 text notes
- (a) L12 rev 5 history "isolating the lag": CONFIRMED. Rev 5.2 L15: "C is now ppool with a fixed short window, isolating the lag (superseded by rev 5.1: C dropped)".
- (b) lag reading labelled "[first order]": CONFIRMED. Rev 5.2 L9: "[first order, MEMORY_GAIN Theorem 3(iv); plug-in, preliminary; indicative only, since the drift condition fails on MSE]"; also L7. The added p95 (0.241 / 0.213, "at p95 it can on a minority of tensor-steps") reports the tail and keeps the window question open; it is not read as answered. PASS.

## Changed items (rev 5.1 → 5.2)
- L1, L3: rev number and status line. Bookkeeping. PASS.
- L5–7 CHANGES (rev 5.2): states the km2 N4 reason (block medians of g exactly 0 for b0.q, b0.k at s5 k 51–100 → 0/0 in the const path at oh1.py L454–455). Checked: oh1.py (md5 e45a02ca, HEAD) L452–455 const path: `ea.add_(Tr, alpha=... 1.0 - b1 ** (t - 1))`, `ea.mul_(b1).add_(gp, alpha=(1.0 - b1))`, `chis.append((1 - b1) / (1 - b1 ** t))`, `mh = ea / (1.0 - b1 ** t)`: with b1 = 1 both denominators are 0. The stated defect is real. PASS.
- L31 arm A method: from the const path with per-tensor b1 = 1 − g (bias-corrected) to the Kalman path with χ = the scheduled g (oh1.py L458–471: `prior = ea + Tr`, `nu = gp - prior`; ppool branch L470). This changes arm A's method; judged on substance:
  - Object: A now differs from arm 1 only in where g comes from (same prior, transport, update, init g = 1 at the first reading, L308–310 `return 1.0, f`). That is a cleaner ablation of "the level schedule without the estimator"; the decision rule (L22, unchanged) still reads A against arms 1 and 2. The decision is unchanged.
  - Constant (charter §5.4, R-H6 for the other roles): the schedule is not a free constant. It is the per-tensor 50-step block median of arm 1's logged g (inputs mse_s5_a1.json md5 a0bf2041…, mse_s6_a1.json md5 18d2a1a1…, both matching RUNS.md L387–388), with deviations reported (L31) and labelled a "disclosed interim setting" (L39). PASS.
  - χ naming (R-H0p, R-H1): "χ = the scheduled g" names the code's Kalman-path gain variable. L18 states: "ppool is MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not Theorem 12's χ_k", and "one scalar gain per tensor in every arm; A's schedule is per tensor, not per direction". It is not taken for χ_k. PASS.
  - g = 0 holds the transported prior: a defined, disclosed behaviour of the M3 update (memory = prior; reading ignored), with no floor. No theory object is changed. PASS.
  - R-H0c: no Kalman-path arm with a scheduled gain exists in RUNS.md at HEAD (no `sched` row; ppool rows are arm 1 at L387–388 and the CE v4 rows L370–378). Earlier fixed-gain arms are g = 0.1 on the const path (L45: OH1 grid, v2, r3, v4 arm 2; RUNS L19 (CE, re-implementation, transport bug flagged), L389–390). OH5 is still cited and reported against (L28). Not a repeat.
  - The bias-correction item is replaced by a code-trace item (L32: same prior, transport and update as ppool; g = 0 valid; logged g equals the schedule exactly). This is consistent with the new path; there is no bias correction in the Kalman path to trace. PASS.
- L37 code list and R-H1b trace text: updated to the Kalman-path branch. Consistent with L31. PASS.
- L45 Lookups: RUNS L19 now "(CE, on the bso.py re-implementation, transport bug flagged)". Matches the rev 5.1 request. PASS.

## R-H0p (changed lines): PASS
- No theory object is treated as a design option, and no estimator is taken for χ_k (L18). No distributional model; the per-tensor schedule is not a per-mode trust level (L18). No reference is used as a bar, and no §8 claim is presented as theory (L18 L191). The lag reading is a first-order, plug-in, preliminary computation, flagged indicative where its drift condition fails.

## Row (changed parts)
- R-H0c: NOT_DONE_BEFORE. Arm A's Kalman-path schedule is new; B is unchanged; C stays removed.
- R-H9: PASS. Nothing is closed; decision (2)'s drops are a hold, as stated and unchanged from 5.1.
- R-H14: PASS. New item, no move.
- R-H5: PASS. Lookups are present and accurate (L45).
- R-H1: PASS. The arm A object is stated (L31); the gain is named a stand-in (L18).
- R-H3: PASS. The truncations are labelled (m = 1, per tensor, first order).
- R-H4: N/A. No per-flop comparison with a published optimizer.
- R-H11: PASS. L39: "existing results 2 seeds, MSE preliminary; every new arm 1 seed, preliminary".

## Text-only notes (not blocking)
- None new.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md | applied through the Kalman path with χ = the scheduled g
R-H0c: NOT_DONE_BEFORE
SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0c
ROW: PASS
SIGN gate=MSEgap role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
