# S5COMMON — knowledge admin note, round 1 (rev 1, md5 3665935ce05a4387127ddda082fd1861)
Auditor: knowledge_admin:km3 (fork of the calibrated knowledge master). Brief from the active master am3 (socket 1205759, checked against ROSTER.json). Contract: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md, md5 3665935ce05a4387127ddda082fd1861 (verified with md5sum; committed at 35c0b7d).

RULES_AT: cb34432 HEAD: e06d508 FRAME_DIFF: read
Frame diff since cb34432: CHARTER +1 line, "Rankings of published optimizers are not results" (owner, 2026-11-30). The contract obeys it: S is the reference only (L28), and the ranking is among our candidates with S as a yardstick.

## RULINGS (from held/masters/RULINGS_current.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed. L27: "a cap-set step is \"cap-set (rough ρ̂)\", never \"inside R\"".
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." Not claimed. The reference d_GN is labelled "a stand-in; order 1, kernel at θ" (L3).
- L23: "No distributional form (no Gaussian) is assumed." Obeyed for the theory. The t₇ tail at L36 is labelled "E12 (e) convention ... under normal units", a reading convention and not a theory claim.
- L189: "The per-mode form of the expected residual for cross-entropy." Not claimed. The candidates' gains (D4 g*_I, 5W; D6 g_a, g_b) are per-tensor design estimators on CE.
- L191: "Anything about more than one step or about the final loss." Obeyed: one-step Δ₁ only.
- E12 (theory/ESTIMATORS.md, merged 80d187e) governs the readout. Obeyed: two-term SE (L36), (d) resolvability printed (L37), a pair settled only at |U| > 2 SE.

## R-H0p: PASS
In BEST_STEP terms:
- Each candidate is one of our design steps (stand-ins for the batch best step of §7), built at common states, batches and F.
- S, published SOAP, is the yardstick.
- d_GN is the order-1 stand-in.
- ρ̂ is a rough estimate of R, and capped steps are "cap-set (rough ρ̂)".
No theory object is offered as a design option; no estimate is read as R; no reference is a bar; there is no §8 claim. Single problem, 1 seed, CE only, preliminary (L3).

## R-H0b: NOT_MEASURED (the verdict is right; part (b) fails, see STRUCTURAL K1)
**(a) States and tensors.**
- θ_150: md5sum gives 9fd7c9601cce8b81fea396943c7a8da1 at $SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/theta_150.pt, which matches L19 and F18/F20.
- θ_500: md5sum gives abecb63c0f48c130eec4fb0405605ad8 at $SCRATCH/hn_logs/bso_A1s3_r1/state500/tensors/theta_500.pt, which matches L19 and F20 ("held-out loss 2.5505597591400146 equals F1c's at that state exactly").
- k = 300 and 550 do not exist as saved SOAP states with optimizer state. The contract generates all four states by replay (L17–L19; RUN PLAN step 2, pass `REPLAY OK k=10,20` and `STATE SAVED k=… md5=…`) and uses the two md5s as repro anchors. That is stated, so it is not a finding.
- The θ_150/θ_500 files hold θ only, not SOAP's state, as D6 rev 4.6 L20 says. The replay is needed and is planned.

**(b) Flop counts under FL1.** FAIL; see K1 (STRUCTURAL) and W1.
Traceable:
- S 4.14 (FL1 item 3).
- jvp 3.0 and perseq 3.0 (FL1 item 5, CE "jvp 3.0", "perseq 3.0").
Tagged [model] at L46 and acceptable as tags until S1's counts merge:
- G̃⁺ products ≈ 2;
- G̃d 2.5;
- the D6 shadow at 5.5 F/step (L55).

**(c) Seed disjointness.** Each set is drawn by its own torch.Generator seed (yardstick_seq.py L78–89, `draw(n, gen)`). The sets are:
- batches 41000–41063;
- D 31001;
- ρ̂ pool 31003;
- F 31021;
- the training pool 555 + 1000·(SEED − 5) = 555 (bso.py L64–67);
- the held-out set 77 + SEED (yardstick_seq.py L97).

All seeds differ, so overlaps can only be chance coincidences of whole 32-token sequences (V 256). The contract checks and prints the overlaps of F, set D, the ρ̂ pool and the batches (L21, L74; stop marker `OVERLAP`, L64). That covers the claim. It does not include the training pool or the held-out set (W2).

Prior use of these seeds:
- 31021 is F20's set A (1024 sequences, the line-optimum fitting set) and D4 rev 2.2's scoring set A (L8: "|A| = 1024 sequences (seed 31021)"). S5COMMON scores on the same set as D4, which keeps the two comparable.
- 41005 was A5's set A at seed 5 (a5_line.py L92).
None of these is a training seed of the replayed SOAP run, so F is not in the training batches by construction, short of chance coincidences.

**(d) Cited numbers.**
- D3/D4/D6 protocols (L12):
  - D3 rev 3.6: late states k ∈ {500, 545, 585}; F 2048 sequences, seed 31002 (L8, L11).
  - D4 rev 2.2: late states k = 300, 500, 550 (L7); 64 batches, seeds 41000–41063 (L21); set A seed 31021 (L8).
  - D6 rev 4.6: k = 150 and 500 (L20); 64 batches, seeds 61000–61063 (L22).
  All match. "None has run yet": RUNS.md has no D3, D4, D6 or DERIV row; matches.
- Sigma-hat dof (L23): 56 readings, 55 dof; arithmetic OK.
- Cost section:
  - "ρ̂ k32 on 256 (≈ 106 F, series_flops, OH1 log)" (L56) is wrong. series_flops(32) = 106.3 F is per 32-sequence batch (FL1 item 4). On the 256-sequence pool it is 106.3 × 8 = 850.4 F (FL1 item 5, MSE capset pool, computed from oh1.py L1001–1005).
  - "2.9 ms/F (3.09 s / 1073.6 F)" (L58): 1073.6 appears in the OH1 v4 jsons, not in summary_v4.txt; give the file and key (W3).
  See W1.

**(e) Already recorded?** No fact or observation holds Δ₁ per candidate at common states, batches and F.
- F20 is the only cross-candidate split: stand-in corners, preliminary, 1 seed, 2 states.
- F18–F20's one-step decreases are "not decided under E12" (km3 label, 2026-11-30).
- D3, D4 and D6 have not run.
Searched: knowledge FACTS (F18–F21, FL1), RUNS.md, active/inbox (D3 rev 3.6, D4 rev 2.2, D6 rev 4.6), held/.

## STRUCTURAL
- **K1 (R-H0b (b), R-H0b+; same finding as the active note's S-A2).** The per-flop ranking, which is the decision (L6), divides by C_i "step only" (L39–L45): D3 7.14, D6-a 10.1, D6-b 12.6 F. Yet L27 makes D3, D6-a and D6-b capped steps, η_c = min(η̂, ρ̂(u)), and D4-A3's c* comes from O4 on set D.
  - Under FL1 item 5, the per-step cap estimate is design cost. OH1 v4's design-only 119.5 F on CE includes 106.2 F for the per-step order-32 root test, and on MSE the 256-pool cap is about 850 F per step.
  - F21 records the alternatives' design costs per step: r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3 F.
  - With any of these except r_lin (which F21 marks "excluded"), the capped candidates cost 10–100× their listed C_i. U_ij = C_jΔ₁(d_i) − C_iΔ₁(d_j) at 15% precision would then rank differently.
  - Fix: add the cap estimator each capped candidate would use at run time to C_i, citing F21's row or FL1 item 5. Name the estimator (k32 on the batch, carry, or the 256 pool). Alternatively, rank uncapped and cap-set separately, and say so.

## WORDING
- W1: The cost section's ρ̂ line (L56) is ≈ 850.4 F per evaluation on 256 sequences (FL1 item 5), not ≈ 106. The readout total is then about 192 × (13 + 850.4 + 96) + 7.4e3 ≈ 1.9e5 F ≈ 2.9e13 flops, about 9 min of compute at 2.9 ms/F. It still fits the login-GPU lane, so this is not structural for this row; the active admin's R-H00/R-H10 cost line should carry the corrected figure.
- W2: Add the training pool (seed 555) and the held-out set (77 + SEED) to the printed overlap check, as a5_line.py L92–100 did.
- W3: Cite the source of "3.09 s / 1073.6 F" (the json file and key).
- W4: L22 "r_lin/k32 (F21)": F21 labels r_lin "excluded" (CE max factor 2.036). Name k32 as the rough ρ̂, or cite r_lin with its label.
- W5: State that F (31021) is D4's set A and F20's set A, and that 41005 was A5's set A, so readers do not take them for new draws.

## Rest of the row
- R-H0b+: FAIL. This is K1: the design cost the ranking reads is compared against FL1/F21 and omits the cap's cost.
- R-H2: PASS. ρ̂ is "rough R ... labelled an estimate" (L22); cap-set steps are never "inside R" (L27); non-finite values are classified per E10 and L390 (L64).
- R-H11: PASS. "1 seed, CE only ..., single problem: preliminary" (L3).
- R-H12: PASS, with W1 and W3. State md5s match; new states get md5s printed (`STATE SAVED k=… md5=…`); the overlap print and cost tags are printed (L74, L46). The C_i figures are K1.
- R-H14: PASS. New item; DERIV's child readout; stuck loop: no.
- R-S1: PASS. No "mode" or "curvature" misuse; gains are per tensor.
- R-S2: PASS. Predictions are labelled "proposer, fact-based" (L48), and false settles are expected and reported (L36).

VERDICT: BLOCK (knowledge row). STRUCTURAL K1 (cap cost missing from C_i); 5 WORDING.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | η_c = min(η̂, ρ̂(u)), and a cap-set step is "cap-set (rough ρ̂)", never "inside R"
DECISION: DERIV S4's per-flop ranking of the candidates below, at 15% precision
R-H0b: NOT_MEASURED
SIGN gate=S5COMMON role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km3 contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0b
ROW: BLOCK
SIGN gate=S5COMMON role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.1 delta audit (knowledge_admin:km3, 2026-11-30)
Contract: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md, md5 10825c24d56f8ec7e7ec0dfb7bcbbaff (verified by md5sum). Diffed against rev 1 (3665935c…).
RULES_AT: cb34432 HEAD: 29a65b6 FRAME_DIFF: read (CHARTER +3 lines: rankings of published optimizers are not results; per-step causes first; every open why gets a test. SWARM_SETUP +1: WHY-OPEN lines. Rev 1.1 obeys them: S is a yardstick, "not a result about SOAP"; the readout is one-step.)

R-H0p (whole rev 1.1): PASS. The decision reads the real-loss ΔL_F; Δ₁ is a labelled order-1 prediction [truncation: order 1, kernel at θ]. "This ranks one step at these states, not training per flop (§8 L191)". Cap-set steps "may have left R, and are classified (E10, L390)". k32 is named a rough estimate; r_lin is never a cap. D4's oracle arms are not ranked. The false-settle figure is labelled an E12 (e) convention, not a probability claim. S is uncapped and a yardstick only.

K1 (rev 1: cap cost missing from C_i). Partly closed; one new STRUCTURAL item (K2).
- 106.3 F against 850.4 F: 106.3 F is one order-32 root test on the step's own batch: F21's design-cost row (soap/FACTS.md L539, "k32 106.3"), FL1 item 5 (L581, "series_flops(32) = 106.3 F"; L589, CE "series_flops 106.2 ... the per-step order-32 root test for the cap (rint=1)"). 850.4 F = 106.3 × 8 is the same test on the 256-sequence pool, which only the MSE OH1 design uses (FL1 L590; oh1.py L1001–1005). S5COMMON is CE, so 106.3 F is the right charge for a batch k32 cap. The 850.4 F pool ρ̂ is correctly kept out of C_i as a readout-side classification. PASS.
- D3: D3 rev 3.6 (93809a46) L28: "one ρ̂₃₂(u) per state ... (batch k32, F21/P1's choice; labelled estimate)". C_D3 = 4.14 + 3.0 + 106.3 = 113.4 matches its own cap. PASS.
- OH1 CE: per-step batch k32 (FL1 L589). Matches the "as the OH1 CE design does" claim. PASS.
- **K2 STRUCTURAL (R-H0b/R-H12, cost charged ≠ the design's cap): D6.** D6 rev 4.6 (0f3c2395, signed ALL_FOUR_PASS, D6_active.md L124–125), L22: "capped at the root-test R estimate (order 24; labelled estimate; R is not the focus, CHARTER L401)". F21's cost for k24 is 72.0 F (L539). Rev 1.1 caps D6-a/b at batch k32 and charges 106.3 F: C_D6a 116.4, C_D6b 118.9. Under D6's own cap they would be 82.1 and 84.6. The deciding pairs P1 = (D3, D6-a) and P2 = (D3, D6-b) divide by these: C_D6a/C_D3 is 1.026 with the k32 charge and 0.724 with D6's k24, a 29% shift against the 15% precision the decision needs. A common cap for all capped candidates (k32 or k24 alike) moves the P1/P2 cost ratios by about 1% only (k32: 116.4/113.4 = 1.026; k24 for all: 82.1/79.1 = 1.038). So which reading is meant decides P1/P2. Rev 1.1 does not say it, and calls D6-a/b "a stand-in for D6's design" without naming the cap as a difference.
  Fix, either: (a) cap D6-a/b with D6's order-24 root test on the batch and charge 72.0 F; or (b) declare one common cap for every capped candidate as a protocol choice (the cap is separable from what D3 and D6 test), say D6 rev 4.6 L22 specifies k24, and label P1/P2 "at the common k32 cap". Note for (b): F21's CE row has k24 inside [1/2, 2] at all 40 points (max 1.818) at 72.0 F, as k32 is (max 1.829) at 106.3 F. On CE the cheaper k24 meets the owner's factor-2 tolerance (L397/L401). That choice is the theory/active rows' (R-H2a), not decided here.
- Ranking capped and uncapped together: fine once C_i is right (S uncapped at 4.14).

W1–W5 (rev 1): all applied.
- W1: "classification ρ̂ on 256: 850.4 F"; total ≈ 2.2e5 F.
- W2: overlap print covers the training pool (seed 555) and the held-out set (77 + SEED). The cited a5_line.py L92–100 is the overlap-check pattern (pool kP, held-out kH).
- W3: "3.09 s per 1073.6 F step, OH1 v4 MSE T6 log, OH1v4MSE_theory.md L116". Checked: L116 reads "3.09 s/step ... F/step 1073.6", so 2.88 ms/F.
- W4: k32 named the rough estimate; r_lin "never a cap (F21: excluded)".
- W5: 31021 = D4's and F20's set A; 41005 was A5's set A (a5_line.py L92: 41000 + SEED); D4's 41000–41007 recur.

Numbers in the diff:
- Contract md5s: D3 93809a46, D4 2c432af8, D6 0f3c2395 match md5sum. RUNS L447 is p7r5_item2.
- Total recomputed: per (state, batch, candidate) 13 + 106.3 + 850.4 + 96 + 32 = 1097.7 F; × 192 = 2.108e5; + 2.3e3 + 4.4e3 + 0.7e3 = 2.18e5 F; × 1.51e8 = 3.29e13 flops. Matches "≈ 2.2e5 F ≈ 3.3e13". Wall 2.18e5 × 2.88 ms ≈ 10.5 min, matching "≈ 11 min".

Row on what changed:
- R-H0b: NOT_MEASURED stands. D3, D4 and D6 run within-task on their own protocols, and none has run; F20 is preliminary with stand-in corners.
- R-H0b+: N/A (no design estimator compared with a measured fact here).
- R-H2: PASS. ρ̂ labelled a rough estimate; cap-set steps classified.
- R-H11: PASS. 1 seed, CE only, single problem: preliminary.
- R-H12: FAIL, K2 (D6-a/b's charged cost is not traceable to D6's signed cap). Otherwise PASS.
- R-H14: PASS. Rev 1.1 changes content.
- R-S1: PASS.
- R-S2: PASS.

WORDING:
- N1: "late bias 0.002–0.008, changes no gain used" (L37). Its source, DERIV_theory.md L487, gives "CE 0.002–0.008 at k > 300". Give that k range and the source. At k = 150 (a scored state) the range does not apply (S5COMMON_active.md L68 flags the same).
- N2: the readout cost charges the 106.3 F cap to all 6 candidates. Only D3, D6-a and D6-b are capped, so this overstates by about 3 × 32 × 106.3 ≈ 1.0e4 F (about 5%). Conservative; say so.

VERDICT: BLOCK (knowledge row). STRUCTURAL K2 (D6-a/b's cap and cost are not the cap D6 rev 4.6 specifies, and this decides P1/P2 at the 15% precision). K1 closed for D3. W1–W5 applied. 2 WORDING (N1, N2).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md | Its design cost of 106.3 F is in C_i (F21's row)
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H0b: NOT_MEASURED
SIGN gate=S5COMMON role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km3 contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H0b
ROW: BLOCK
SIGN gate=S5COMMON role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.2 delta audit (knowledge_admin:km3, fork, 2026-11-30)
RULES_AT: cb34432 HEAD: 2596fd0 FRAME_DIFF: read (CHARTER appendix: rankings of published optimizers not results; per-step causes first; every open why gets a test (WHY-OPEN); theory/knowledge admins propose; SWARM_SETUP WHY-OPEN line. None changes this row's items for S5COMMON: the ranking is of our own designs, and no diagnosis leads with path effects.)
Contract: active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md, md5 5dc5493c44e83fa2b9ba741dd553c219 (md5sum checked; committed at 2596fd0). Diff read against rev 1.1 (10825c24…).

R-H0p (whole rev 1.2): PASS. The caps are each design's own labelled root-test estimates ("a rough R estimate is enough", L401); cap-set steps "may have left R and are classified (E10, L390)"; r_lin never a cap. The Bonferroni rule is labelled "E12 (e)'s normal-units convention, not a probability claim (L23)". D6 readings and P1–P3 are labelled "conditional on the ppool gain: open T6BIAS and BESTGAIN", and no D6-vs-D3 design conclusion is drawn until BESTGAIN reports, so no stand-in gain is read as Theorem 12's χ_k. No bar; the ranking is of our own candidates (not a published-optimizer ranking). Nothing leads with path effects.

K2: CLOSED. D6 rev 4.6 (active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md L22): "capped at the root-test R estimate (order 24; labelled estimate; R is not the focus, CHARTER L401)". F21 (knowledge/soap/FACTS.md, design cost per step): "k24 72.0, … k32 106.3". Rev 1.2 L43: "D6-a/b: order-24 root test, 72.0 F (D6 rev 4.6; F21)"; D6-a 10.1 + 72.0 = 82.1, D6-b 12.6 + 72.0 = 84.6. D3: "k32 root test on the step's own batch, 106.3 F (D3 rev 3.6; F21)", build 113.4 as rev 1.1 (checked there).
N2: APPLIED. "The cap is charged only to capped candidates. S and the D4 arms are uncapped"; the per-batch builds 4.14 (S) + 113.4 (D3) + 7.14 + 12.1 (D4 arms) + 82.1 + 84.6 carry caps only on D3 and D6.
N1: APPLIED. "The late bias 0.002–0.008 is at k > 300. At k = 150 the logged bias_lw is printed beside the D6 rows" (matches DERIV_theory.md L487).

Dropping the 256-pool ρ̂: STRUCTURAL as a change (it changes the cost class, as cm W6 classed it), but it removes no needed check. In rev 1.1 it was "a readout-side classification check, not part of C_i", i.e. a reference for classifying cap-set steps. The run is CE only, and on CE F21 gives the order-32 pool-and-batch reference against each candidate's own cap: k24 median 1.061, max 1.818, out 0 of 40; k32 (batch) median 1.013, max 1.829, out 0 of 40. Both stay within the owner's factor 2 (L397) at every measured CE point, so each design's own estimate is an adequate rough R for the classification (L401). WORDING W1 below: the drop rests on F21's CE row and does not carry to MSE (MSE along GN: k24 out 12/20, max 76.49; k32 out 12/20, max 75.84).

Recomputed cost: per state × batch, builds 4.14 + 113.4 + 7.14 + 12.1 + 82.1 + 84.6 = 303.5 F; scoring 6 × (96 + 32) = 768 F; 1071.5 F. × 32 = 3.43e4 F; + 2.3e3 + 4.4e3 + 0.7e3 = 4.17e4 F; × 1.51e8 flops/F = 6.29e12 flops. Matches "≈ 4.2e4 F ≈ 6.3e12 flops". Wall 4.17e4 × 2.9 ms ≈ 121 s, matching "≈ 2 min of compute".
New test rule: |t₇| > 2.64 for FWER 0.10 over 3 pairs (two-sided α 0.0333 each; the t₇ 0.9833 quantile is ≈ 2.65): consistent, labelled a convention.

Row on what changed:
- R-H0b: NOT_MEASURED stands (no candidate has run; F20 preliminary with stand-in corners).
- R-H0b+: N/A (no design estimator compared with a measured fact; the ppool gain is labelled conditional on T6BIAS/BESTGAIN).
- R-H2: PASS (own-cap estimates labelled rough; cap-set steps classified).
- R-H11: PASS (1 seed, CE only, single problem: preliminary).
- R-H12: PASS (cap costs traced to F21 and the signed D3/D6 contracts; S5COMMON_theory.md L111–112 cited for the conditional label).
- R-H14: PASS (rev 1.2 changes content).
- R-S1: PASS. R-S2: PASS.
- Standing triggers: none new. The ppool gain question is covered by T6BIAS and BESTGAIN.

WORDING:
- W1: say the dropped 256-pool check rests on F21's CE row (own caps within factor 2 at all 40 CE points), and that an MSE extension would need it back (F21 MSE GN direction, out 12/20).

VERDICT: PASS (knowledge row). K2 closed; N1 and N2 applied; 1 WORDING (W1).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md | D6-a/b: order-24 root test, 72.0 F (D6 rev 4.6; F21).
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H0b: NOT_MEASURED
SIGN gate=S5COMMON role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km3 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H0b
ROW: PASS
SIGN gate=S5COMMON role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

(format only, knowledge_admin:km3, 2026-11-30, coordinator request; no verdict change)
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | - **Design cost per step** (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3.

## Rev 1.3 delta (knowledge_admin:km3, 2026-11-30; contract 2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md, md5 d247152572e4988bb68a4a529859bc6a, verified)
RULES_AT: e804811 HEAD: a519f0d FRAME_DIFF: read (CHARTER +4: GPU-node rule, restart line; SWARM_SETUP restart line 400k; none touches this row)
- R-H0p (whole rev 1.3): PASS. The self-numerator problem (O4 survey 516ce0dc + addendum e1a28978; s5c_readout.py L363–379, L336–343) is removed, not labelled away: D3 and D6-a/b now take the independent numerator ḡ_D (set D, seed 31001), directions and denominators unchanged. Capped steps stay "cap-set (estimate; may have left R)", never read as answers; P1/P2 enter S4 only after BESTGAIN. D6 readings remain conditional on the ppool gain (BESTGAIN). No ranking of published optimizers (S is a yardstick).
- Already measured? NOT_MEASURED at common states with an independent scale. The cited inputs check: D3's η*_D/s_A 0.76–1.23 (our D3 fact; D6 W12); the D6 TEST (capped 0/32 at η_D, 4 CPU-stream batches, no SE; held/D6/test_etaD). Neither gives per-flop pairs on common batches.
- R-H0b+ / R-H12, states (item 3): the four reused states match by md5sum and by replay.log's STATE SAVED lines: k150 5cdec3c8e22cdb2cd93a933d38d86dd5, k300 ce8098602bb46a914919a7dd4d81d90f, k500 e5fc3049803e01c81a104c6176cd5674, k550 2458422d398713503f5bdca2caeb74a1 (bso_S5C/s5c_ce_s5/states/, replay.log L18–26; k=150 and k=500 STATE MATCHES F20, max rel 0.00e+00; provenance_replay.txt "S5C REPLAY OK", PROVENANCE UNCHANGED; ALLDONE 489 s). The saved shadow lines (g_a, g_b medians per state) are in the same log, so the D6 shadow is read from the states as stated. PASS.
- R-H12, cost (item 5): recomputed 304 F builds + 9 readings × 128 F = 1456 F per (state, batch); × 32 = 4.66e4 F; + ḡ_{D1}, ḡ_{D2} ≈ 4 × 1e2 F + Σ̂ 0.7e3 F → ≈ 4.8e4 F ≈ 7.2e12 flops; wall ≈ 4.8e4 × 2.9 ms ≈ 2.3 min (OH1v4MSE_theory L116). Matches. The cap depends on u only, so one cap per (candidate, state, batch) serves both halves. PASS.
- Seeds: s5c_readout.py L87–88, L206–220: F 31021, D 31001, scored 41000–41007, Σ̂ 41008–41063, each its own torch.Generator on DEV (GPU, TF32 off), training pool 555 + 1000(SEED−5), held-out 77+SEED; overlap printed (L228–231). Unchanged from rev 1.2 apart from D's second use as the numerator set; D₁/D₂ are index halves of one fixed draw. Disjoint. PASS.
- R-H2: PASS (cap labels as estimates). R-H11: PASS (1 seed, CE, single problem, preliminary). R-H14: PASS (new content). R-S1, R-S2: PASS.
- W1 (rev 1.2): applied (rev 1.3 L31).
- Standing triggers: none new.
- Knowledge debt (for after the hold): the successful replay s5c_replay_ce_s5 exit=0 (done.txt L199/L200, login01) has no RUNS row; L501 is the stopped exit=143 attempt (done.txt L194).

WORDING:
- W2: the States line cites "done.txt L194" for the replay; L194 is the stopped exit=143 attempt. The successful run is done.txt L199/L200.
- W3: "the readout's generator" for D₁/D₂: name it (GPU torch.Generator, TF32 off, s5c_readout.py L206–208), since D6's TEST drew on the CPU stream.
- W4: c_num is charged per step in C_i while ḡ_D is one draw per state in the run; say C_i prices a design's per-step fresh numerator (≈48 F for 512 sequences under FL1), not the run's compute.

VERDICT: PASS (knowledge row). No STRUCTURAL; 3 WORDING (W2–W4).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | - **Design cost per step** (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3.
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H0b: NOT_MEASURED
SIGN gate=S5COMMON role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km3 contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H0b
ROW: PASS
SIGN gate=S5COMMON role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.5 audit (knowledge role, job 20261214-025937_S5COMMON_audit_6d59, HEAD ac982db)
Contract: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md, md5 d5fd9c9c6979a74acd9e94b4f712de57 (md5sum checked). Read against rev 1.4 (da7d046987297deb6463448ba0d22034).

### RULINGS
- "The only cap is the edge of $R$" (BEST_STEP): obeyed for the theory. The 0.999·ρ̂_24 factor is on a root-test estimate; capped steps keep rev 1.4's label "cap-set (estimate; may have left R)".
- "Anything about more than one step or about the final loss" is not proved: obeyed ("one step (not training per flop)").
- "No distributional form (no Gaussian)": no claim made.

### R-H0p (whole contract): PASS
D3, D4, D6 are our design steps and S is a yardstick. Δ is a one-step real-loss decrease. ρ̂ is an estimate of R's edge, not R. No bar; the per-flop multiple of S is stated as a count from the cost table. Single problem, 1 seed, CE only, preliminary.

### Already measured? No (the contract is correct)
INDEX.md and ASSETS.md changes since 436eb78 read; DF8, DF63, DF67, F21 opened.
- Products needed: the four s5c_ce_s5 states (DF8, reused; replay.log L18-26). No replay.
- U_ij at common states, batches and F: no fact holds it. s5c_readout13_ce_s5 stopped before any reading (S5COMMON_theory.md L233). bso_S5C/ holds no other readout output.
- DF6, DF9, DF10, DF63, DF64: stand-in decreases or a different protocol; none paired with S on this F.
- DF67 (match not cited by the contract): on the same trajectory and steps (published SOAP, CE seed 5, rate 0.025, k = 150, 300, 500, 550), at SOAP's scale c, the uniform gain that maximises the batch-mean Φ₁ decrease on D is 0.329 / 0.348 / 0.426 / 0.501, and the one-block pooled oracle gain is 0.207 / 0.131 / 0.087 / 0.067. It differs from D6's candidate in scale (c, not O4), prior (m⁻), batches (64), order-1 Φ₁ on D. So it is not a U reading and does not replace the run.

### R-H0b+ : PASS with W1
The D6 gain the readout uses is the shadow's ppool g_a, saved in the states: medians 0.161 / 0.156 / 0.102 / 0.095 at k = 150 / 300 / 500 / 550 (DF8; replay.log L18-26). DF67's best uniform gain at these step numbers is about 2 to 5 times that. The D6 label says BESTGAIN read the gain on OH1 v4 states, "not on these", and that "a better gain is not excluded". A measurement on this trajectory's states exists. W1: cite DF8's medians and DF67 in the D6 label, with DF67's limits (oracle, order 1, scale c), so that an unsettled or lost D6 pair is read as "D6 at its coded ppool gain". The label already limits the claim, and the method and decision do not change, so this is wording.
The cap change for D3 (ρ̂_24): F21's CE row gives k24 median 1.061, max 1.818, 0 of 40 outside [1/2, 2], at 72.0 F. Matches.
C_i recomputed: 79.14 / 82.1 / 84.6 without c_num, 127.14 / 130.1 / 132.6 with 48; 161.44 / 130.1 = 1.241. All match theory/THEORY.md's totals to rounding.

### Other rows
- R-H2: PASS. R-H11: PASS (every row labelled 1 seed, CE only, single problem, preliminary). R-H14: PASS (new content; TF32POOL installed at a6e4444). R-H15: N/A until the readout runs. R-S1, R-S2: PASS.
- R-H12: PASS with W2, W3. W2: "s5c_readout13_ce_s5 ended with exit 6 and left no score": it has a SCORED line (missed, nothing measured; S5COMMON_theory.md L233, routing corrected L284); say "measured nothing". W3: name the gated readout's output directory, and restate the facts and assets the run will produce (the Lookups section of rev 1.4 is not restated).
- Knowledge follow-up, not on the contract: ASSETS.md's planned row for s5c_readout13_ce_s5 takes the new label s5c_readout15_ce_s5 when this revision is approved.

VERDICT: PASS (knowledge). No must finding; 3 wording (W1-W3).
QUOTE: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md | No U_ij has been read: s5c_readout13_ce_s5 ended with exit 6 and left no score.
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms

## Rev 1.5 re-audit (knowledge role, job 20261214-030734_S5COMMON_audit_2737, HEAD 8524404)
Contract: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md, md5 ac4fb739435108c3d5916181102ae291 (md5sum checked). Diff against d5fd9c9c (97834e6 to 8ef4184): the R-H0b line on s5c_readout13_ce_s5, a new Lookups section, the CHANGES text. No change to method, arms, caps, C_i, predictions or decision.

### RULINGS
- "The only cap is the edge of $R$" (BEST_STEP): obeyed for the theory; the 0.999·ρ̂_24 factor is on a root-test estimate (unchanged text).
- "Anything about more than one step or about the final loss" is not proved: obeyed ("one step (not training per flop)").
- "No distributional form (no Gaussian)": no claim made.

### R-H0p (whole contract): PASS
D3, D4, D6 are our design steps and S is a yardstick; Δ is a one-step real-loss decrease; ρ̂ is an estimate of R's edge. No bar, no ranking of published optimizers. 1 seed, CE only, single problem, preliminary. The new Lookups section adds no claim.

### Already measured, made or planned? No
Knowledge changes since the earlier section (ac982db to HEAD): DF68 (opened) with its ASSETS rows, one SUMMARY bullet, q1.r1's planned s7/s5 row. DF68 is MSE, seeds 6, published SOAP's information/operator split; none of D3, D4, D6 and no U_ij. The earlier section's matches (DF6, DF9, DF10, DF63, DF64, DF67) are unchanged. The four s5c_ce_s5 states are reused (ASSETS.md L60, L205-L208, checked at HEAD).

### Earlier findings
- W2: fixed. The line now says s5c_readout13_ce_s5 measured nothing, scored missed (S5COMMON_theory.md L233, L284: both lines checked).
- W3: fixed. Lookups names the gated readout's output directory, logs, the fact owed and the smoke directories.
- W1 (wording, not applied, non-blocking): the D6 label still cites no measured value for this trajectory's gain. DF8: shadow ppool medians 0.161 / 0.156 / 0.102 / 0.095 at k = 150 / 300 / 500 / 550; DF67: best uniform gain 0.329 to 0.501 at the same step numbers (oracle, order 1, scale c, 1 seed). Cite both when a D6 row is read.
- Follow-up for the knowledge role, not on the contract: ASSETS.md L239's planned row takes the label s5c_readout15_ce_s5 when this revision is approved.

### Rows
R-H0b+: PASS with W1. R-H2: PASS. R-H11: PASS. R-H12: PASS (facts, lines and asset paths cited in Lookups checked). R-H14: PASS. R-H15: N/A until the readout runs. R-S1, R-S2: PASS.

VERDICT: PASS (knowledge). No must finding; 1 wording (W1).
QUOTE: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md | No U_ij has been read: s5c_readout13_ce_s5 measured nothing: it was scored missed, stopped before any reading
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms

## s5c_smoke15_cpu outcome (knowledge, 2026-12-14)

NOT-A-RESULT: s5c_smoke15_cpu | CPU wrapper smoke of S5COMMON's replay and readout (GATE unset, cut sizes, runq and repro stubbed; exit 0, S5C SMOKE OK; $SCRATCH/hn_logs/node/s5c_smoke15_cpu.log, commit b8c110a1 to d2962a65, doc-only changes); the contract reads no value from it; its smoke states and readout files under $SCRATCH/hn_logs/bso_S5C_smoke/ are not reusable products (CPU trajectory, held-out 3.029 against F1c's 3.050 at k = 150), so no fact and no ASSETS row
