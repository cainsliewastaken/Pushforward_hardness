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
