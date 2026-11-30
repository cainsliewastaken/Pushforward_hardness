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
