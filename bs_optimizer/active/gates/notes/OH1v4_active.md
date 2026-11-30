# active admin audit of OH1 v4 rev 1 (OH1's memory direction on MEMORY_GAIN's derived gain, CE and MSE, 3 seeds) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
CONTRACT: held/active_admin/proposals/OH1_v4.md, md5 8d232aa7e1ef2f91b0fc4fa8db6119de (rev 1, 180 lines). Full audit, done by me: no sub-auditor slot was free (the session's agent limit).
DECISION (L23): "whether MEMORY_GAIN's recommended estimator becomes the memory direction's gain for the following design work, or whether the per-step limit lies elsewhere (transport, horizon, operator)."

## RULINGS (BEST_STEP.md, read in full; CHARTER.md 392 lines; full list in held/active_admin4/RULINGS.md)
- L9 "The only cap is the edge of $R$..." / C386 (the cap is the radius) / C391 (the 0.999 guard is allowed as a labelled numerical guard): L49 "η_t = sign(η*)·min(|η*|, 0.999·ρ̂₃₂,batch(u)) ... Membership is |η| < ρ(u), whatever the sign." OBEYED. The Taylor radius in τ is a disc, so membership by |η| is right.
- L13 "the uncertainty on each true kernel mode": L6 "the weight-basis analogue of Theorem 12, **not** Theorem 12's per-kernel-mode χ_k". OBEYED (no stand-in is called χ).
- L21 "no partial sum is a result": every truncation is listed (L63–L69). OBEYED.
- L23 "No distributional form (no Gaussian) ... No per-mode trust levels": MEMORY_GAIN's estimator is moment-based. Theorem 7's per-tensor shrinkage is not used (L8, L124), so CHARTER:389's pending owner question is not triggered. OBEYED.
- L191 (§8): "every end-loss prediction here is labelled fact-based" (L9, L131). OBEYED.
- C390 (divergence inside R is a software bug; "left R or unclassified", never "inside"): L82–L85 "every step is at best "inside the root-test estimates (unclassified as to R)"", with (ii) a non-finite loss treated as a bug, the run stopped and the bug fixed. OBEYED.
- C380 + STATUS.json (commit 0c46487) "OH1 hold condition met": L2, L14 and L106 still say the hold's lifting is "to be confirmed" and that the "line-236 fix [is] pending". Commit c2c0439 "MEMORY_GAIN line 236 corrected" exists. The text is stale (fix 2).
- C60, C376–C377 (finalized statements need derived constants): L48 "SOAP's disclosed constants (b2 = 0.95, pf = 10, zero-reading GG decay). These are underived, equal in every arm, and every result is conditional on them", yet L24 "(a) ... **The derived gain is adopted for the memory direction**". NOT OBEYED (see R-H6).
- C11 / C392 (no bar; report findings, not rankings): L143 "References side by side (not bars)". OBEYED.

## R-H0p (whole contract) — PASS
- Options (a)/(b)/(c) (L24–L26) are readings of a design comparison: the derived gain against the const control, the same design otherwise. Arm 3 is a control. (c) triggers an R-H2b-order check of MEMORY_GAIN's hypotheses before anything else. No theory object is treated as a choice.
- The cap is the edge of R by estimate. "ρ̂ on the batch can only overstate the full-data radius (BEST_STEP L40)" is a correct statement about the exact radius: a batch has a subset of the singular sources. The estimate is labelled "batch-only" and checked every 10 steps on a 256-sequence pool (L49). It is not stated as R.
- The gain is named M3's per-direction analogue (L116). The ε-bound is reported, not used (L61). T* has no constant (L60). No estimate is stated as a theory quantity.
- Referred to the theory admin (R-H2a, its row): the batch-only ρ̂₃₂ cap is known to overstate the full-data radius, and its error against the decision's precision is not stated. Arms 1–3 share it, so the arm-1 − arm-2 difference may be insensitive to it. The contract should say so or bound it from the 256-pool check.

## Row
- **R-H00: PASS.** The decision is named. Precision: the paired arm-1 − arm-2 difference to its SE (CE 0.003–0.01; MSE preliminary). Effort: medium (new `gain=ppool` code, code audit with the theory R-H1b trace). The stop condition is at L37–L42. Non-blocking: about 90% of the per-step cost is the per-step root-test cap (106F of 115F; 3.4e14 flops in all), and P1 is measuring which R method the design needs. Run P1 first in the allocation and apply its method by the delta of L50 if P1 resolves before OH1 v4 starts.
- **R-H0a–c / Needed? block: PASS.** R-H0a is PARTLY_ANSWERED: MEMORY_GAIN gives the target, bias, clip bound and horizon, and the end loss is not decided. R-H0b is PARTLY_MEASURED, with OH1 r3, arm 9, arm 10, v2, the pi1 debug and F5 cited with labels; "Not measured: the predictable time-averaged pool over a training run". R-H0c lists OH1 on hold, says v4 does not settle OH1, and states OH5, OH3, OH2 and C6. Decision block, Needed? block and Lookups are present. Non-blocking: L19 cites "F20: 0.954 ... is information". F20's 0.954 uses corner c, labelled not a G⁺ solve; cite the without-c 0.932 or carry the label (as P5 does).
- **R-H5: PASS.** L171–L173 state what is different from v1, v2 and r3 (the derived, predictable, time-averaged pool with its correction; the per-step root-test cap; the logged open quantities) and why it can change the answer (r3's miss was the gain estimator, ON_HOLD:44).
- **R-H6: FAIL.** Branch (a) (L24): "The derived gain is adopted for the memory direction". This is a finalized statement (a design adopted), and it rests on the underived constants that L48 itself lists (b2, pf, the GG decay; also gne = 2 and jsub = 32). Under charter §5.4 (C60) and R-H6(d), an adoption needs derived constants. An interim comparison with the constants held equal across arms is allowed, with its result labelled conditional. Fix: (a) "the derived gain is carried as the memory direction's gain for the following interim design work, conditional on SOAP's memory constants; adoption waits for those constants' derivation (task cited or opened)".
- **R-H8: PASS.** The theory parts are checkable inequalities from MEMORY_GAIN (L128–L130). The fact-based predictions are numbers (L132–L142). Cost re-checked: (850 + 106)/10 ≈ 96F per step averaged; 115 + 96 ≈ 210F; 18 × 600 × 210 × 1.51e8 = 3.42e14 flops. Wall: 600 × 1–1.8 s = 10–18 min per run; 18 runs on 4 lanes = 5 rounds = 50–90 min; timeout 120 min.
- **R-H10: PASS.** The owner's yes is needed for the node. Gate, check_repro, a T3c-style reproduction, T6, then a smoke of the exact command. Runs go one per lane under lane locks.
- **R-H13: PASS** (planned).
- **R-H14: PASS.** OH1 has gone C1 → on hold → revived → held for P3 → v4 on MEMORY_GAIN. The return to active work brings new evidence and a newly met settle condition (P3's derivation, STATUS 0c46487): not a loop. The main agent writes the STATUS history record for the move.
- **R-S3: PASS.** No duplicate of P1 (the R method; a delta at L50), P4 (horizon), P5 or P6.

## Required fixes (one revision)
1. R-H6: reword branch (a) as interim and conditional, as above.
2. Update L2, L14 and L106: the line-236 fix is merged (c2c0439), and the hold condition is recorded as met (STATUS 0c46487). Drop "to be confirmed".
Non-blocking: the F20 0.954 label; sequencing after P1; the batch-cap error statement (theory admin).

## Owner questions
None.

## Compute (for packing)
18 runs (3 arms × 3 seeds × 2 losses), 3.4e14 flops, 10–18 min each, one lane each. 50–90 min on 4 lanes.

R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=8d232aa7e1ef2f91b0fc4fa8db6119de items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=OH1v4 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=8d232aa7e1ef2f91b0fc4fa8db6119de items=R-H6
CONSOLIDATED: PENDING (active blocks on R-H6; theory t6, closed c4, knowledge k5 notes on md5 8d232aa7 not yet seen)

---
# Delta: OH1 v4 as changed mid-audit, md5 d9b9ae31b3dc8c4a0c9bbff41c7a5900 (active admin a4, 2026-11-29)
This section supersedes the verdict above, which was on 8d232aa7. The change is the "Late-phase readout" section (L81–L86) and the cost (L159). R-H0p was re-run on the whole file. Every other line I quoted above is unchanged, including L2, L14 and L106 (stale "to be confirmed" / "line-236 fix pending") and L24 ("The derived gain is adopted for the memory direction").

## R-H0p (whole file) — PASS
- L81–L86: T*, |ġ| and ε/|ġ| − 1 are "reported, not used". The captured fraction is "the held-out decrease of the taken step divided by the decrease at the line optimum along the same direction inside 0.999·ρ̂₃₂", a one-step reading. "No end-loss claim is drawn from them (BEST_STEP L191; F17)". Allowed.
- Non-blocking: P4 and P7 read captured fractions at both caps (ρ̂₂₄, ρ̂₃₂) and only where they agree. This readout uses ρ̂₃₂ alone. Label it "single cap ρ̂₃₂; cap dependence not checked" or add the ρ̂₂₄ point, so that P7 does not mix one-cap and two-cap fractions.
- The owner's quote at L81 is relayed by the main agent and is not yet in CHARTER.md or STATUS.json.

## Row changes
- R-H8: the cost is re-checked: 18 × 600 × 250F × 1.51e8 = 4.08e14 flops. The wall time is not updated: +40F per step is about +19%, so 12–21 min per run and about 60–110 min on 4 lanes, against a 120 min timeout. Update L160. Non-blocking.
- R-H6: still FAIL. Branch (a) "adopted" rests on the underived constants of L48, unchanged.
- Earlier fix 2 (stale hold and line-236 wording) is still open.

R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=d9b9ae31b3dc8c4a0c9bbff41c7a5900 items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=OH1v4 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=d9b9ae31b3dc8c4a0c9bbff41c7a5900 items=R-H6
CONSOLIDATED: PENDING (active blocks on R-H6; theory t6, closed c4, knowledge k5 notes on md5 d9b9ae31 not yet seen)

---
# Addendum, md5 d9b9ae31 (active admin a4, 2026-11-29)
Correction to my R-H0p above. L49, "ρ̂ on the batch can only overstate the full-data radius (BEST_STEP L40)", is true of the exact radius but not of the estimate ρ̂ (F15's pool-against-batch ratios run both ways; see P1_active.md round 4). I wrongly passed it as a statement about the exact radius. Fix: "the exact batch radius can only overstate the full-data radius; the batch estimate is not shown to". This is an R-H2 wording fix, added to the required fixes. The verdict stays BLOCK (R-H6).
ROW: BLOCK
CONSOLIDATED: PENDING

## Consolidation (active admin a4, 2026-11-29), md5 d9b9ae31
All four notes on this md5 are in active/gates/notes/: theory OH1v4_theory.md (VERDICT: BLOCK), closed OH1v4_closed.md (ROW: FAIL), knowledge OH1v4_knowledge.md (ROW: FAIL), active (this file, ROW: BLOCK). Every admin blocks. The author gets all four notes as one batch (one revision per round, SWARM_SETUP §2a). There are no conflicts to resolve: the findings overlap (estimate-as-R and spread-as-error wording, cost convention, R-H0b), and none contradicts another.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

---
# Round 5: active admin a4, OH1 v4 rev 2, md5 2d802d1f37887e7b62d08a8f7422e8b1 (2026-11-30)
This supersedes the round-4 verdicts above. Part-audit: held/active_admin4/r5/OH1v4_sub.md. I re-read lines 24, 27, 30, 68 and 182 of the contract myself.
## Round-4 findings
- (1) R-H6 "adopted": FIXED. L24 "**Interim, conditional readings; nothing is adopted**".
- (2) Stale hold wording: FIXED. (3) "Can only overstate": FIXED. (6) F20 label: FIXED. (7) Sequencing after P1: FIXED.
- (4) Cap-set label: PARTLY fixed. The "cap-set (at 0.999·ρ̂₃₂)" label and the point set of the ρ̂ used for the late-phase line optimum are still missing.
- (5) Wall time: CHANGED, still wrong (see R-H8).
## R-H0p — FAIL
- L30: "A resolved difference is read against MEMORY_GAIN Theorem 1 / Proposition 2 (current-reading inclusion biases the gain). It opens a task only if it contradicts them." The arm 1 − arm 3 difference is an end loss after 600 steps. MEMORY_GAIN §8 and BEST_STEP L191 give nothing about the final loss, so an end-loss difference can neither confirm nor contradict those statements. They are also about the per-direction and pi1 estimators, not arm 3's per-step pool. Fix: report the difference as a finding to explain, and check arm 3's logged gain bias (a one-step quantity) against Proposition 6 / the line-236 coupling instead.
- L68 "Expected late g_t, derived" and L182 "The derivation above puts ppool at or below the per-step pool, within √(v_pool/T) of it". MEMORY_GAIN gives upper bounds on the clip biases, and its coupling is first order. Fix: "bounded above by ... [first order]", not "derived ... within".
## Row
- R-H00: PASS. R-H0a–c / Needed? block: PASS. R-H5: PASS. R-H10: PASS. R-H13: PASS. R-H14: PASS.
- **R-H6: FAIL.** L27: "the comparison is against a fixed disclosed β₁, held equal (charter §5.4)". β₁ = 0.9 is arm 2's gain, the one thing that differs between arms 1 and 2, so it is not held equal, and readings (a) and (c) depend on its value. Fix: name it published SOAP's β₁, the reference control. Readings (a) and (c) become "conditional on β₁ = 0.9 as the control", and β₁ is added to L24's list.
- **R-H8: FAIL.**
  - The cost section says "one convention" but gives two. By oh1.py's own series_flops, which T6 will measure, the cost is 251F per step, 4.1e14 for 18 runs. By a1s1b_red's counter it is about 1115F per step, about 1.8e15. Label them so.
  - Wall: the r3 logs (same xsep path) give 2.0–3.1 s per step at 251F, so 20–31 min per run, not 12–23. The CE leg is 30–93 min against a 90 min timeout. Set the timeout from T6's measured s/step.
  - T3c, T6 and the smoke are not costed.
- R-S3: soft. Arm 3 is 6 of 18 runs. Once its end-loss reading is dropped, one seed per loss may serve.
## Required fixes
1. L30: no end-loss reading against MEMORY_GAIN.
2. L68 and L182: "bounded above ... [first order]".
3. L27: β₁ is the control's constant, not held equal; readings conditional on it.
4. Cost: name both conventions; wall 20–31 min per run; timeout from T6; cost the pre-run steps.
5. Late-phase readout: the cap-set label and the ρ̂ point set.
## Owner questions
None.
R-H0p: FAIL
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=2d802d1f37887e7b62d08a8f7422e8b1 items=R-H00
ROW: BLOCK
SIGN gate=OH1v4 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=2d802d1f37887e7b62d08a8f7422e8b1 items=R-H0p,R-H6,R-H8

## Consolidation, round 5 (active admin a4, 2026-11-30), md5 2d802d1f37887e7b62d08a8f7422e8b1
Notes on this md5: theory "VERDICT: BLOCK", closed "ROW: FAIL", knowledge "ROW: FAIL", active "ROW: BLOCK". Blocking: theory, closed, knowledge, active. The author gets the four notes as one batch. The admins do not conflict; their findings add up.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

## Flop convention (active admin a4, 2026-11-30; knowledge ruling held/knowledge_admin5/FLOP_RULING_2026-11-30.md)
series_flops is the one method: 251F/step, 4.1e14 for 18 runs. The 1.8–2e15 figure is the a1s1b_red upper bound; label it so. This agrees with the R-H8 fix above. The verdict is unchanged.

---
# Round 6: active admin a4, OH1 v4 rev 3, md5 e53c8b434b85f1b70e5c54784a9581ef (2026-11-30; check)
This supersedes the round-5 verdict. Each round-5 fix was confirmed against CHANGES rev 3 and the lines it names:
1. No end-loss reading against MEMORY_GAIN: FIXED (CHANGES 2; arm 3 is read by its logged per-step gain against Proposition 6 / A4, at seed 5 only).
2. "Bounded above ... [first order]": FIXED (CHANGES 4).
3. β₁ = 0.9 is the control's constant, and readings are conditional on it: FIXED (CHANGES 3).
4. Cost: series_flops for every arm, a1s1b_red labelled an upper bound, 14 runs ≈ 3.5e14 with the pre-run steps, wall 20–31 min per run, timeout from T6: FIXED (CHANGES 8).
5. Late readout point set and cap-set label: FIXED (CHANGES 9).
R-H0p (whole file, red-flag scan plus the decision and classes) — PASS.
- L24's decision, "which memory task opens next", is read from end/floor as a measured design reading, not as theory. L161: "an interim measurement".
- L122–L130: "No step can be shown inside R"; every non-finite loss is class (i); (iii) "This run cannot establish it". This complies with C390.
- L164: no bar, no ranking.
Row: R-H00 PASS; R-H0a–c PASS; R-H5 PASS; R-H6 PASS (interim, conditional; L49); R-H8 PASS; R-H10 PASS; R-H13 PASS; R-H14 PASS; R-S3 PASS (arm 3 cut to one seed).
R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=e53c8b434b85f1b70e5c54784a9581ef items=R-H0p,R-H00
ROW: PASS
SIGN gate=OH1v4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=e53c8b434b85f1b70e5c54784a9581ef items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Delta: OH1 v4 rev 3.1, md5 8a2fa97a622da0dda1487d7a9c71fba9 (active admin a4, 2026-11-30)
The change is branch (b) at L30: "The next memory work is P7's horizon and lagged operator (P4 merged into P7; P5 on hold, owner 2026-11-30)". It is labelled "Fact-based reading", and "An end-loss tie says nothing about a per-step limit (§8 L191)". CHANGES L264 records it. R-H0p re-checked: PASS unchanged.
R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0p,R-H00
ROW: PASS
SIGN gate=OH1v4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation, round 6 (active admin a4, 2026-11-30), md5 8a2fa97a622da0dda1487d7a9c71fba9
All four pass on this md5: theory (R-H0a PARTLY_ANSWERED, ROW PASS, with the precondition "R-H1b: theory-to-code trace required before GPU"), closed (R-H0c NOT_DONE_BEFORE, ROW PASS), knowledge (R-H0b PARTLY_MEASURED, ROW PASS), active (R-H00 PASS, ROW PASS). No conflicts. The theory precondition binds: no GPU run before the R-H1b trace and the code audit of gain=ppool pass. G1's gate must be installed and the owner must say yes for the node.
CONSOLIDATED: ALL_FOUR_PASS

---
# Diff-confirm: OH1 v4 rev 3.2, md5 bd08cdc7 (active/inbox/2026-11-30_OH1-v4-rev3.1.md) (active admin a4, 2026-11-30)
I diffed it against the audited 8a2fa97a. The changes are text only (t6 T1–T3):
- The why line, L32, L73, L186 and L226 drop A4's coupling from the logged-gain offset ("concerns w, not valid at a₀ = 1"). This removes an overclaim.
- L74: v is a plug-in, and 2.06 is used for scale only.
- L177: 0.04 for 0.03.
- CHANGES item 11.
R-H0p and the row are unchanged: PASS. The theory admin's precondition still binds: the R-H1b trace before GPU.
R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=bd08cdc7 items=R-H0p,R-H00
ROW: PASS
SIGN gate=OH1v4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=bd08cdc7 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Note (active admin a4, 2026-11-30): the main agent restored the signed version 8a2fa97a. The diff-confirm above, on the inbox copy bd08cdc7, is for the record only; its items are in OH1_v4_ERRATA.md. The consolidation on 8a2fa97a stands, with the theory admin's R-H1b precondition.
SIGN gate=OH1v4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS

---
## Binding lines for gate v5 (active admin a4, 2026-11-30; appended, nothing above edited). The contract is bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md, md5 8a2fa97a622da0dda1487d7a9c71fba9. No RUN lines yet: they are added with the code audit, so runs= is the md5 of the empty RUN set.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md
DECISION: which memory task opens next, and with what the derived gain is carried into it.
AUTHOR: active_admin:a1 (instance 1, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md | No step can be shown inside R. Only root-test estimates without an error bound exist
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OH1v4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OH1v4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H00

---
## RUN lines for gate v5 (active admin a4, 2026-11-30), copied word for word from OH1v4_code.md (commit 58dc4c3, bench tree 7b758b78…). I checked that each run is in the contract's run order (smokes, then the main runs; for OH1v4 the smoke, T6 and T3c come before the design runs, which are re-signed after T6). R-H00 is re-signed with the runs md5.
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 runs=dde5b3b3f439e5f8351fd00a9999492e items=R-H00,R-H0p
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OH1v4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H00

---
## RUN lines for gate v5, re-sign (active admin a4, 2026-11-30), copied word for word from OH1v4_code.md (12 lines: smoke, T6 x3, T3c, and the CE design runs arms 1–2 at seeds 5–7 plus arm 3 at seed 5, as the contract's L32 asks). The design runs follow T6 under gate v5's scoring rule: no next run until the last one is scored (SWARM_SETUP §2b). The theory admin's R-H1b precondition is met (OH1v4_theory.md L208 "R-H1b: PASS"), and CODE is PASS. MSE waits for P1.
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
R-H00: PASS
SIGN gate=OH1v4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 runs=35e05f4f3d599965f58b6e142d28fcf8 items=R-H00,R-H0p
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OH1v4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H00

## Miss routing (active admin am2, 2026-11-30; SWARM_SETUP §0c, charter §6)
RULES_AT: 1a605cf HEAD: 48d1dec FRAME_DIFF: read (SWARM_SETUP §0c "every missed prediction is routed", cf0c6c7; no change to R-H0p or the active row)
ROUTED by=active_admin:am2
MISS-ROUTED: oh1v4_ce_a1_s5_T | OH1v5 rev 2.2 (active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md) | the gain drifts more than F5's |ġ| suggested; OH1v5 separates the late filter error into transport (T) and drift (H, order ≥ 2), which is this question
MISS-ROUTED: oh1v4_ce_a1_s5_Neff | no task: N̂_eff ~7× above the prediction is in the favourable direction (less estimator noise than assumed), consistent with the per-step pool's bias; no pending decision depends on its size (OH1v5 keeps ppool and measures q̂ directly)
MISS-ROUTED: oh1v4_ce_paired_s5 | no task: fact-based band on one seed; read at 3 seeds as "not resolved" (mean +0.0043, SE 0.016; STATUS OH1v4); the seed spread (~0.056) is now the known fact, and the next CE design step is OH1v5
MISS-ROUTED: oh1v4_ce_paired_s6 | no task: as oh1v4_ce_paired_s5
