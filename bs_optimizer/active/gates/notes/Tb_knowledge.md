# Tb — knowledge admin note (gate Tb, T-b rev 1, first full round)

Auditor: knowledge_admin:km (fork of the calibrated knowledge master; brief COORD term 2, sender socket checked against committed ROSTER.json at ce54a22). Date 2026-11-30.
Contract: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md, md5 6da1cc4c877c053c2d11e3b60f79380d (verified before the audit).
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
Frame diff read: CHARTER appendix (node 62316800 approval, "signed work moves at once", node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs; R-S2 COVERED/REQUESTED). Neither changes this audit; §0c's R-S2 rule is applied below.

## RULINGS (verbatim from $SCRATCH/hn_logs/held/masters/knowledge/RULINGS.md; touched by the contract)
- L191: "- Anything about more than one step or about the final loss." — OBEYED: "Nothing about the end loss is claimed (BEST_STEP L191)" (R-H0a line); the rate dependence is cited as fact (MF1), not theory.
- L24: "the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"" — OBEYED: "the order-1 ray −G_D⁺g_D (F20's corner-d object, a stand-in, never d*)".
- L21: "No damping value, radius or fraction as an input. … The infinite series is the result; no partial sum is a result." — OBEYED: restricted rays labelled "[stand-in: order 1; …]"; the 0.999·ρ̂₃₂ guard "labelled cap-set" (owner guard ruling, CHARTER L391/L395).
- L9 / L19 (the only cap is the edge of R) — OBEYED: line optima "inside {ρ̂₃₂ > 1}", an estimate, cap-set labelled; no cap option.
- Owner "no bar" (CHARTER §1, L363) and "no rankings" (L392) — OBEYED: "Muon is a reference point measured to understand why it works (L11, L392: no rankings)".

## R-H0p (whole contract): PASS
- The task computes, at fixed states of published Muon, how its one-step decrease splits between the Muon group (2-D matrices) and the auxiliary Adam group. In BEST_STEP terms that is a decomposition of a reference optimizer's step against a stand-in for the order-1 part of the full-data best step (Theorem 10.4's case, as F20). The theory allows it: no theory object is offered as a design option, no estimator is called the theory's quantity, no end loss is called theory.
- Published Muon stays unmodified: "published Muon (`muon.py` 94073fa1…, unmodified, `run_muon`)"; "Groups: μ = the 2-D matrices Muon updates; a = the auxiliary Adam group (charter §4's split, as P6)". The "group split" is a split of the analysis, not a change of which tensors Muon handles, so no variant label is needed (checked against the brief's concern).

## R-H0b (first item): PARTLY_MEASURED (contract says NOT_MEASURED per group; correct for the per-group quantity)
Searched: knowledge/muon/FACTS.md at HEAD (only MF1; MF2/MF3 not yet filed), knowledge/RUNS.md (P6_smoke_ce L361, P6_sweep_ce/mse L365–366, P6_aux_ce/mse L375–376; no per-group or step-split row), $SCRATCH/hn_logs/bso_P6_muon/ (auxcheck_ce, auxcheck_mse, replay, smoke_ce, sweep_ce, sweep_mse: end losses only), held/ (no Muon per-group split; the hits for "share" are SOAP/OH1 proposals). The per-group one-step split is not measured; the end-loss rate dependence it seeks to explain is measured (MF1 label). Verdict PARTLY_MEASURED because the motivating quantity is measured and cited, the split is not.
Numbers quoted, checked:
- "by 0.19 on CE": MF1 label, 1.4028 − 1.2105 = 0.1923. Correct.
- "about 3.9× on MSE": 13.4774 / 3.4709 = 3.883. Correct.
- "at most 0.1045 / 3.26 for lr_M (MF1, P6 rev 7.1 L7–L8)": MF1 CE means 1.4359 − 1.3314 = 0.1045; MSE 14.3109 − 11.0513 = 3.2596; P6 rev 7.1 L7 says "at most 0.1045 on CE (0.02→0.08) and 3.26 on MSE (MF1)". Correct, and the line pointer is right.
- Text finding T1 (for the author, not blocking): on MSE the aux effect is given as a factor ("about 3.9×") and the lr_M effect as a difference ("3.26"). Put both in the same unit: aux 13.4774 − 3.4709 = 10.0065 against lr_M 3.2596, or factors 3.88 against 14.3109 / 11.0513 = 1.29. The claim (aux moves the end loss more) holds either way. Also say the two grids differ in span (aux 0.01–0.08 CE, 0.005–0.04 MSE; lr_M 0.005–0.08).
- "MF1 (end losses only; \"not a tuned Muon\")" matches the MF1 label; "MF3 (pending, P6 rev 7.1)" correct (no MF3 in FACTS.md at HEAD); start condition "only after MF3 exists with a settled rate pair" stated.

## R-H0b+: N/A
No design estimator with a measured counterpart. The restricted solves −(G_D)_{μμ}⁺ g_{D,μ} use g_D, for which F20's CG converged (residual 0.053 / 0.072, corner d), not m (corner c, 3.41); E9 projection and residual logging are stated. The replay check against MF3's logged held-out values at steps 10 and 20 (1e-6) is the right comparison with a measured value.

## Row
**R-H2: PASS.** "inside {ρ̂₃₂ > 1} with the 0.999·ρ̂₃₂ guard (labelled cap-set)"; "restricted rays are stand-ins"; "never d*".
**R-H11: PASS.** "1 seed, 2 states per loss, preliminary"; the produced fact is planned with that label. Any per-group design rule from it stays preliminary (charter §3 seeds) — see R-S2.
**R-H12: PASS (planning).** Fact to `knowledge/inbox/` with F20's pipeline (`a1s3_split.py` dd0ce4ed…), replay rule, bootstrap errors; md5s of the new script at commit.
**R-H14: PASS.** New item; it depends on P6's MF3 and does not repeat P6 (P6 rev 7.1 non-goals: "it does not explain why the auxiliary rate's best lies so high"). No duplicate in active/ found.
**R-S1: PASS.** "group" for parameter groups; no "mode" misuse.
**R-S2: FAIL (soft; reported, owner decides).** Finding K1 for the author:
- R8 asks why Muon's END loss depends on the aux rate. T-b measures one-step shares at one rate pair (MF3's). F17 (knowledge/soap/FACTS.md) shows that one-step decreases do not predict end-loss effects on this bench ("the one-step, additive estimate of F16 does not predict the end-loss effect, not even its sign"), and F20 repeats the caution. The contract does not cite F17, and its "Why it can change the answer: if one group carries the decrease, a per-group rule is a design decision with a measured basis" reads a one-step share as the basis for a rule whose effect is over many steps (BEST_STEP L191: the theory gives nothing there).
- At a single rate pair the split cannot show how changing the aux rate moves the outcome. Required text fix: cite F17 in Lookups; state that the split answers "which group carries the one-step decrease at the tuned pair", and that it is a partial answer to R8 (the rate dependence over training stays open unless a later step links the two).
**Coverage (SWARM_SETUP §0c):** once T-b is open, the `knowledge/SUMMARY.md` "Unexplained differences" bullet for R8 (why Muon's end loss depends far more on its auxiliary Adam rate than on lr_M; `active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md` §R8) may be marked `COVERED: Tb` for its one-step part; per K1 the end-loss part is covered only partly. Not edited here (the master's housekeeping fork does that when the task opens).

VERDICT: PASS (knowledge row). Hard items pass; soft R-S2 finding K1 and text finding T1 go to the author.

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it.
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | the one-step, additive estimate of F16 does not predict the end-loss effect, not even its sign
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | No per-group measurement exists in knowledge/, RUNS.md or held/.
R-H0b: PARTLY_MEASURED
SIGN gate=Tb role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H0b
ROW: PASS
SIGN gate=Tb role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 2 (delta), rev 2 — knowledge_admin:km (fork of the knowledge master), 2026-11-30 ~13:45
RULES_AT: 1919c28 HEAD: fe695f5 FRAME_DIFF: read
(Frame diff 1919c28..fe695f5: CHARTER +3 (node-approval ruling) and SWARM_SETUP +17 (§0a–§0c), both read earlier; nothing else.)
Contract: `bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md`, md5 fbb1131ab1f110f97ac02cb526b528a6 (verified); diffed against rev 1 (6da1cc4c…). Delta round per SWARM_SETUP §2a.

RULINGS (touched, from `$SCRATCH/hn_logs/held/masters/knowledge/RULINGS.md`): L191 "Anything about more than one step or about the final loss." — rev 2 L7 "The split is a measurement of one step, not a theory result", L20 "nothing about the end loss (L191)"; OBEYED. L24 best step never computed — "a stand-in for the order-1 part of the full-data best step, never d*" (L7); OBEYED. Owner "no bar" / no rankings — L7 "Muon is a reference point … no rankings"; OBEYED.

R-H0p (whole revision): PASS. Published Muon unmodified (L26 "`muon.py` 94073fa1…, unmodified"); the group split is applied to the captured step only (L27 "d_μ = P_μ d, d_a = P_a d"). The new outcome map (a)/(b)/(c) decides only whether a design task is opened, and (a) says "no per-group rule is adopted from T-b alone (1 seed; F17)" — no theory object treated as an option; ρ̂₃₂ labelled "[truncation: finite K = 32, root-test estimate of R]" with cap-set/E8 labels (L29); rays labelled stand-ins (L30); non-finite classified per E10 item 5 (L32).

Earlier findings against the diff:
- **K1 (soft, R-S2): FIXED.** rev 2 L3: "This is a partial answer to R8: it explains the step at one pair; the rate dependence over training stays open (F17: one-step decreases do not predict end-loss effects here)"; F17 added to Lookups (L48) and "a partial answer to R8" to Labels (L53); outcome (b) keeps "R8's end-loss part stays open".
- **T1 (text): FIXED.** rev 2 L3: "by 0.19 on CE (1.4028 → 1.2105) and 10.01 on MSE (13.4774 → 3.4709), against at most 0.1045 and 3.26 for lr_M; the two grids differ in span". Checked: 1.4028, 1.2105, 13.4774, 3.4709 appear in MF1's 2026-11-30 label (`knowledge/muon/FACTS.md` L24); 13.4774 − 3.4709 = 10.0065; lr_M spans: CE 1.4359 − 1.3314 = 0.1045, MSE 14.3109 − 11.0513 = 3.2596 (MF1 tables). All differences now, one unit; grid spans noted.

New numbers / references checked: `run_muon` at `bench/bso.py` L521 (matches); `stepgap.cg` at `bench/stepgap.py` L94 (matches); cost arithmetic 7.2e12 + 8.85e12 + 2.9e10 ≈ 1.61e13 per state, ×4 = 6.43e13, + 6.2e11 ≈ 6.5e13 (consistent). R-H0b answer unchanged and still true: no per-group measurement in knowledge/, RUNS.md (P6_aux rows are end losses against the aux rate) or held/.

New findings: none. No finding changes the decision, the method or a hard item, so no full re-audit (§2a).

Coverage (§0c): unchanged from round 1 — once open, the R8 bullet may be marked `COVERED: Tb` for its one-step part only; the end-loss part stays REQUESTED.

VERDICT: PASS (knowledge row, delta).

QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | This is a partial answer to R8: it explains the step at one pair; the rate dependence over training stays open (F17: one-step decreases do not predict end-loss effects here).
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | No per-group row in knowledge/, RUNS.md or held/.
R-H0b: PARTLY_MEASURED
SIGN gate=Tb role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H0b
ROW: PASS
SIGN gate=Tb role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 3 (delta), rev 2.2 (knowledge_admin:km fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: d139462 FRAME_DIFF: read
Contract: active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, md5 8d32940bed856ac2b553a5ff10d6c772 (verified). Diffed rev 2 (fbb1131a…) → rev 2.1 (bd693528…) → rev 2.2.
- R-H0p (whole revision): PASS. Published Muon unmodified; the group split is analysis only; outcome (b) now "answered provisionally (1 seed, preliminary; a fact with caveats)", not a closure; non-finite values "class (i) \"left R or unclassified\" unless the step is shown inside R (inside {ρ̂₃₂ > 1} is not shown inside R …)"; no end loss called theory.
- rev 2 → 2.1 (CHANGES 1–6, not signed by me before): text and decision-gating only — (a)'s ray fraction gated on r_a converged and d_a not cap-set, 90% bootstrap straddle → (c), "closes" → "answered provisionally", E10 classification, per-direction 1 < 0.999·ρ̂₃₂ log. No new number, fact citation or measurement; my items unaffected (labels on ρ̂ and preliminary status improved, R-H2, R-H11).
- rev 2.1 → 2.2 (CHANGES 7–8), as stated: L12 reordered, "(a) aux share ≥ 0.5 at both states **and** d_a's fraction of r_a (scale removed) ≥ 0.5: the non-matrix group carries Muon's decrease with a good direction. Open a design task … (1 seed; F17). The fraction is read only where r_a is converged … where it cannot be read, the fraction condition is undecided and the outcome on that loss is (c)."; L33 cite "(E10 L101)" → "(E10 L102)". Checked: theory/ESTIMATORS.md L102 at HEAD is E10 item 5's [exact] bullet ("… On real weights the bench network has no real …"), the right line. Plus header/Status lines (rev number, RULES_AT, lineage).
- Earlier findings K1, T1: still fixed (text unchanged since rev 2). No new findings.
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | No per-group row in knowledge/, RUNS.md or held/.
R-H0b: PARTLY_MEASURED
SIGN gate=Tb role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0b
ROW: PASS
SIGN gate=Tb role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

Format-only addition by knowledge_admin:km2 at the coordinator's request (term 2, 2026-11-30): the task's decision text, verbatim from the contract, so the gate finds it in this note; no verdict is changed and the signed lines above are the retired km's, committed before its retirement.
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).

## Re-check against the reorganized knowledge files (2026-12-14, job 20261214-012447_Tb_followup_b508)
Written and signed by a dispatcher fork of the knowledge expert, under the signing name of this note's earlier rounds. HEAD 6b9dfda; contract rev 2.2 unchanged (md5 8d32940bed856ac2b553a5ff10d6c772). No earlier line is changed.
RULINGS: as round 1 above (BEST_STEP L191, L24, L21, L9/L19; owner "no bar" and no rankings); contract unchanged, all obeyed.
The files quoted in round 1, knowledge/muon/FACTS.md and knowledge/soap/FACTS.md, are no longer committed. Their facts are now knowledge/facts/MF1.md, MF3.md and F17.md.
- R-H0p (whole contract): PASS, contract unchanged.
- R-H0b stays PARTLY_MEASURED. INDEX.md and ASSETS.md read whole. The motivating end-loss rate dependence is measured (MF1) and the tuned pair is settled (MF3), so the contract's MF3 wait is over. The one new Tb measurement is DF28, a CE smoke at smoke sizes that says itself it answers neither T-b's decision nor R8; the per-group split at full size is not measured (ASSETS.md planned rows tb_ce, tb_mse; no such run folder in $SCRATCH/hn_logs/bso_Tb/).
- R-H0b+: N/A, as before (no design estimator with a measured counterpart). DF28 reports both restricted rays unconverged at smoke size; that is carried to the real runs' residual readout, not a knowledge-row fail.
- R-H2, R-H11, R-H12: PASS (stand-in, truncation and preliminary labels unchanged; DF28 names its run folder and commit).
- R-H14: PASS (running the signed task; no move). R-H15: PASS (MF1 carries COVER-CHECKED lines naming Tb rev 2.2 for the one-step part and a REQUESTED file for the end-loss part). R-S1: PASS. R-S2: PASS (K1 fixed in rev 2; F17 still states that one-step readings do not predict end-loss effects).
- Open, not blocking this row: DF28's G1 (if dec(d) at s = 1 is not resolved above zero at full size, the share map can only give outcome (c)) is for active and theory.
VERDICT: PASS (knowledge row, unchanged).

QUOTE: bs_optimizer/knowledge/facts/MF1.md | **Not tuned:** the aux rate moves the end loss far more than lr_M.
QUOTE: bs_optimizer/knowledge/facts/F17.md | one-step additive estimates don't predict end-loss effects, not even the sign.
QUOTE: bs_optimizer/knowledge/facts/DF28.md | Smoke numbers at smoke sizes (N 64, NA 64, NF 128, smoke=True), not a T-b measurement
R-H0b: PARTLY_MEASURED
SIGN gate=Tb role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0b
ROW: PASS
SIGN gate=Tb role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-H15,R-S1,R-S2

# Outcome of tb_ce_k300: knowledge dispatcher fork, job 20261214-050356_Tb_fact_5388, 2026-12-14

NOT-A-RESULT: tb_ce_k300 | launch refusal: exit 3 on "ABORT: log .../check_repro_2026-12-14_123642_1022833_O9Hz_login13.log is older than the last bs_optimizer/bench commit" before computing ($SCRATCH/hn_logs/node/tb_ce_k300.log L48, md5 124ed5a3; node/done.txt L252-L253); no output folder, no product; the k = 300 state is still due

# Outcome of tb_ce_k300, second launch: knowledge dispatcher fork, job 20261214-053309_Tb_fact_27b6, 2026-12-14

NOT-A-RESULT: tb_ce_k300 | launch refusal: the second launch (node/done.txt L257-L258, exit 3) stopped before computing on "ABORT: first call .../bso_Tb/ce does not end with TB OK" ($SCRATCH/hn_logs/node/tb_ce_k300.log L52, md5 a0d9ebd3; this log replaced the first launch's, md5 124ed5a3); no output folder, no product; the k = 300 state has not been measured
