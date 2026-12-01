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
