# A1Trootlin — closed admin (closed_admin:cm, fork of the calibrated closed master), first full round, 2026-11-30
Contract: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md, md5 3ef698c1e29e90edf3df205b571d850c (checked, 52 lines). Brief: COORD term 2 (socket 1946880), checked against ROSTER.json.
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
(Frame diff 1919c28..4c80307: CHARTER +3 lines (L398 node approvals; signed work moves at once; node for OH1v4_MSE), SWARM_SETUP +17 (§0c standing jobs). None changes the closed row's items; the contract cites L397 (factor 2) and L398 (new allocation needs the owner's yes) correctly.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: "- **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." OBEYED: L7 "the cap is the edge of R (BEST_STEP L9, L19; E10)"; ρ̂ and 1/m̂ are estimates or bounds of that edge, not a radius input.
- L19: "- Definition: "its the best step within the radius of convergence." The region can be open: ... The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free." OBEYED (same).
- L21: "- No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." OBEYED: the factor 2 is a precision of the decision (owner, CHARTER L397), not a step input.
- L186: "- Whether a step with $\max_ur_u=1$ is in $R$ when an output singularity on the unit circle is a branch point or an essential singularity." Touched via the G′ labels; OBEYED for "inside" (L49: inside only if inside {m̂<1}); NOT fully obeyed for "beyond R" (see R-H0p item 3).
- L191: "- Anything about more than one step or about the final loss." OBEYED: L17 "No end-loss or multi-step claim."

## R-H0p (whole contract): FAIL (one reading rule)
1. Why question (L3) and decision (L10): which estimate of ρ(u) the MSE design's cap uses (the pool root test or 1/m̂), at the owner's factor 2. The cap is the edge of R; the question is the precision of its estimate (E10 "What remains open"). Allowed.
2. Readings (L12): "ρ̂ < ½·(1/m̂) means the estimate is more than 2× below R at that point, whatever G′ says" (valid: H1 E1 [exact] gives 1/m̂ ≤ ρ); "within [½, 2]·(1/m̂) at a point where G′ is shown at the attaining (final) LayerNorm means within factor 2" (valid: H1 E2 [exact] at LNf, inner LN [open] §3.5); "ρ̂ > 2·(1/m̂) where G′ is not shown is not decided" (valid). Allowed. Gap (text-only): no reading for ρ̂ in [½, 2]·(1/m̂) where G′ is NOT shown (should be "not decided"), and none for ρ̂ > 2·(1/m̂) where G′ IS shown (should be "not within factor 2").
3. FAIL: the F2/F8 verdicts. Stop condition L14: "F2 and F8 each marked "stands", "falls" or "not decided" as statements about R", with no rule given; prediction L30: "F2's steps at k ≤ 85 lie outside {m̂ < 1} (55%): F2 "stands" as a statement about R there." Outside {m̂ < 1} is outside a guaranteed subset of R (H1 E1), not outside R: it equals "beyond R" only where G′ is shown at the attaining LayerNorm (H1 E2; inner LN open, BEST_STEP L186). Read as written, this states a lower bound as the quantity and classifies a step as having left R from it. Charter appendix (2026-11-29): a step that may have left R is "left R or unclassified". The why question itself (L3: "or are the steps beyond R?") turns on this reading.
4. Labels (L49): "no point called "inside R" unless inside {m̂ < 1}". Correct for "inside", but there is no matching rule for "beyond R" (item 3).

## R-H0c: NOT_DONE_BEFORE (PASS)
- C9 (closed/README.md, A1-T-asym): "What stays closed: the A1-T-asym task itself, i.e. studying or stabilising the estimator so that it can serve as the edge." The contract does not study or stabilise the root test. It measures the estimate's error against the theory's radius at the factor the decision needs (L19). C9's own relabel names this as what an error against R requires ("An error against R needs a reference radius such as 1/m̂"). Not a repeat of the closed scope.
- C10 (certifying the exact edge for the reference step): the certification parts are dropped (L4: "argument-principle counts, monodromy at inner LayerNorms ... are dropped (R-H2a)"; L26 "m̂ uncertified"). Different precision (factor 2) and different points. Not a repeat.
- closed/SUMMARY "No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint" [F8, OH1, OH6]: respected. The linearised estimate appears only as F2's and F8's recorded values (L18, L23 iii), which are being checked against 1/m̂, not used as a cap.
- F2 (knowledge/soap/FACTS.md L62–76: "these are estimates of R (linearised, batch only)") and F8 (L148–158: lbmin "kept inside the *linearised estimate* of R ... not checked by the root test"): no 1/m̂ exists at their points (checked; F21 L496–502 is estimate-relative, "It is never R"). The task fills that gap.
- STATUS.json A1-T-rootlin: status proposed, no 'history' (no moves); next "rescope after the 1b contract: compare the linearised edge with exact source zeros (not the root test)". Rev 2 rescopes in place (L4, L46). Rev 1 (`active/A1-T-rootlin.md`) never ran.
- OH6 (needs R from source zeros for the derivative-of-the-gap solve): not touched or settled here; no conflict.
- A6 (active/A6_remeasure_soap_facts.md L19–22): "A1-T-rootlin computes $\hat m$ at F2's and F8's **own** untuned states ... A1-T-rootlin's answer settles only whether the **old** F8 numbers can be read as inside R". This is a planned split, not a duplicate; the contract does not cite it (R-H5, text-only).

## Row
- **R-H9: N/A (PASS).** No closure. F2 and F8 marked "falls" or "not decided" would be relabels of facts, which is the knowledge admin's to merge, not a closure.
- **R-H14: PASS.** A1-T-rootlin is in active/ with no moves; rescoped in place with new content (rev 2, F21 cited). No cycle.
- **R-H5: PASS with text-only findings.** Decision, Needed? and Lookups present (L9–20, L42–46). The repeat analysis is stated: L45 "Different: an error against the theory's radius at factor 2 on MSE ... Why it can change the answer: if the pool estimate is more than 2× below R early, OH1 v4's MSE step is capped far short of its target." Text-only: (a) cite A6 (L19–22 there) in "Tried before"; (b) L3's "40–480× beyond the root-test estimate (F15)" should carry F15's label ("values in the hundreds are orders of magnitude, not numbers", FACTS L363); (c) F8's MSE 300 row is "—" (FACTS L166, SOAP's decrease negative), so the 16 F8 points include one state whose ratios F8 calls meaningless; say so.
- **R-H1: FAIL.** Same object error as R-H0p item 3: "outside {m̂ < 1}" is used as "beyond R" (L30, the F2 "stands" verdict) without the G′ condition. Every other object is named correctly: ρ̂ "an estimate (finite K)" (L49); 1/m̂ "lower bound on ρ(u)" where G′ is not shown (L49); F21 "estimate-relative" (L18).
- **R-H3: PASS.** L26: "finite K (24, 32); a 256-sequence pool for the data's inputs (§2); m̂ uncertified".
- **R-H4: N/A (PASS).** No optimizer comparison. States are along published SOAP (F1c settings; F2 replayed with published SOAP and matched against logs, else "rebuilt, not matched": L24). FACTS L116 records that diag.py's bias correction differs from published SOAP, so a mismatch is likely and correctly routed to "not decided".
- **R-H11: PASS.** L49 "1 seed, preliminary"; the fact produced is labelled "(1 seed, preliminary)" (L44).

VERDICT: BLOCK (R-H0p item 3, R-H1)
Required fixes:
1. Add a reading rule for "beyond R": a step (or a capped direction) is "beyond R" only where it is outside {m̂ < 1} and G′ is shown at the attaining LayerNorm, so that 1/m̂ = ρ (H1 E2). Outside {m̂ < 1} with G′ not shown is "not decided (left R or unclassified)". State how F2 and F8 are marked "stands / falls / not decided" by that rule, and correct prediction L30 to match.
2. Text only: complete L12's readings (within [½, 2] with G′ not shown → not decided; > 2× with G′ shown → not within factor 2); cite A6 in Lookups; label F15's 40–480× as orders of magnitude; note F8's MSE 300 state.

QUOTE: bs_optimizer/closed/README.md | What stays closed: the A1-T-asym task itself, i.e. studying or stabilising the estimator so that it can serve as the edge.
R-H0c: NOT_DONE_BEFORE
SIGN gate=A1Trootlin role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0c
ROW: FAIL
SIGN gate=A1Trootlin role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
