# D1 rev 1.1, round 1 (closed row) — contract bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md, md5 a2a132ad57530bc0ad17f82d9961bddf; closed_admin:cm fork, 2026-11-30
RULES_AT: 1919c28 HEAD: cec40e3 FRAME_DIFF: read
(Frame read: CHARTER appendix +20 / SWARM_SETUP +30 since 1919c28, incl. "Structural vs wording vs code", "One pass per directory per task", "The active admin runs the audit pipeline", "R is not the focus", "Do not optimize for one problem", "Login-GPU runs as a class". Brief from active_admin:am3, socket 1205759 = ROSTER active role at HEAD 7e83b13; am2 retired.)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md, md5 a2a132ad57530bc0ad17f82d9961bddf

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim, from held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L191: - Anything about more than one step or about the final loss.
- L9/L19 obeyed: one labelled estimate ρ̂₃₂(u) caps every η and the s_A grid (contract L27); no fraction; r_lin never a cap. L21/L22 obeyed: O4 scales and d_ref = −G_D⁺g_D are labelled order-1 stand-ins ("set-D Φ₁ reference, a stand-in", L11), not the best step. L23 obeyed: m^Mu named "stand-in for Theorem 10's conditional-mean gradient ḡ; M-a fixed-β, not the theory's prior" (L9). L191 obeyed: "One step only; nothing about the end loss" (L2); MF3's −0.1462 is motivation, per step, not equal-flop.

## R-H0p (whole contract)
- Readout (1) (L13–L14): R(η) = real-loss decrease ratio on F along Muon's own u, η*_B/η*_m/η*_D O4 stand-ins, capped at ρ̂₃₂, cap-set states labelled and excluded from (b)/(c); divergence: "a non-finite loss at a scored step → "left R or unclassified" (E10 item 5)" (L40). Allowed (mirrors D3 rev 2/3, which passed this row).
- Muon and SOAP as reference points: no bar, no ranking read as a finding; MF3 per-step difference labelled "per step, not equal-flop" (L2). Allowed. Published Muon replayed by bso.muon_build / muon_replay.py 26b90140… (P6's pinned path; muon.py 94073fa1…, L36–37 match the Nesterov input as quoted, checked). Allowed.
- **Readout (2) / decision (2) (L6, L15–L16): FAIL (STRUCTURAL S1).** Decision (2) reads Q as "(2) whether the polar operator is where Muon's step-level gain sits" and branch (op-Mu) sends D2's polar-map statement to drafting. But the object measured is not the polar operator: u is "Muon's composite step (Muon group + auxiliary Adam group)" (L8), and Q compares it with SOAP's direction on another trajectory ("Same step index, **different trajectories**, labelled so (not shared states)", L15). Q therefore carries (i) the auxiliary-Adam group's share of the direction (exactly what Tb, signed and unrun, splits by group) and (ii) the state difference between two trajectories (different loss level and kernel at the same k). The label "different trajectories" is printed, but the reading rule still attributes the ratio to the polar operator. Same pattern as MSEgap rev 5 arm C (a reading labelled as isolating one cause while two move). R-H0p (a reading that misstates what the object is) and R-H1 (object compared is not what the text says).
- Rule (1)(c) "keep Muon's scale" from 1 seed: not a closure in substance, but unlabelled (W1 below).

## R-H0c (first among the row): NOT_DONE_BEFORE
- P6 / MF3 / MF2: the six states are P6 lrgrid_ce states (lr_M 0.04, aux 0.16, seed 5), md5s f6ff4d45…, 4e756b89…, d96052fb…, ee55b7be…, 8347bc1c…, 45cbe4f5… — all six checked equal on disk; state_00110/00160 exist for the replay check. MF3 (knowledge/muon/FACTS.md L112–L118, L223) and MF2 (preliminary, L242–L251) cited with labels. P6 measured end losses only; no one-step quantity at these states. Not a repeat.
- Tb (rev 2.2, signed ALL_FOUR_PASS, no RUNS.md row, not run): shares states, splits s = 1's decrease by parameter group; D1 reads scale and E11 direction quality for the whole step. Different quantities; stated (L22). Not a repeat (but see S1: D1's reading needs Tb's split).
- D3 (SOAP twin; my rows: rev 1 BLOCK, rev 2 PASS; rev 3 at 1645 in inbox): D1 reuses D3's readout and rules, sets D/A/F seeds, cap and divergence rule. Consistent. D1 re-reads SOAP's direction only for readout (2) at F20's θ_150/θ_500, a quantity D3 does not compute (D3 reads scale, not ĉ²). Not a repeat.
- F20 (corner d = −G_D⁺g_D at θ_150/θ_500, CG 250): D1 redoes d_ref at 64/250/1000 iterations with one procedure for both directions; difference and reason stated (L26). Allowed.
- P7 rev 5.1 item 2 (knowledge/RUNS.md L447, run done): u_0 = −G_k⁺ḡ by CGLS at SOAP's k = 400/500/550 converged at every L = 0 (4 of 15 solves converged overall; NONFINITE 5). Same kind of reference solve at θ_500, different sets and quantity (r(L), ê(L)); not a repeat, but not cited (W3).
- R9 (active/inbox/2026-11-30_1449_active-admin-am2_R9-answer.md): "NOT NEEDED NOW … not a closure"; trigger = MF3 beyond 2 SE at an interior pair AND P6 stage 3 + Tb + F20 not accounting for it. D1 says MF3 meets the first condition (true: −0.1462, se 0.0097, both rates interior) and that it answers the step-level part in part; R-H14: a deferral, not a move, and MF3 is new evidence — not a loop. R11 is "COVERED IN PART by Tb; rest NOT NEEDED NOW", not "not needed now" (W2).
- closed/: C6 (no re-implemented baseline: published Muon/SOAP used), C8–C11 untouched; closed/SUMMARY "must not be repeated": r_lin as R/cap/constraint — obeyed ("r_lin is reported, never a cap.", L27); one-step results not read as end-loss — obeyed. ON_HOLD: OH4 (diagonal model) not used (G products full, not diagonal); OH6 not touched (no settings solve). P5 lesson: a why-question is stated (L2).

## Row
- R-H9 PASS: no closure; branches (b)/(c) route or keep, (u) undecided; R9 not closed. Wording W1.
- R-H14 PASS: new item (child of DSCOUT rev 2); R9 deferral reopened on new evidence (MF3).
- R-H5 PASS with WORDING: Lookups present ("Tried before: Tb, D3, R9/R11 answers, A5, P6."); R11's status misstated (W2); P7 item 2 missing (W3).
- R-H1 FAIL: S1 (decision (2) attributes Q to the polar operator; measured object is the composite step on another trajectory). Readout (1)'s objects are named stand-ins: PASS.
- R-H3 PASS: order 1 (O4, Φ₁, H_ℓ to order 2) stated; K = 32 and CG iterations 64/250/1000 as parameters.
- R-H4 PASS: published Muon at MF3's pair (unmodified, P6 path) and published SOAP at F1c's 0.025 (F20 states); per step, not equal-flop, labelled; no per-flop claim.
- R-H11 PASS with WORDING: "1 seed, CE, single-problem, preliminary" (L49); seeds 6–7 only on (a)/(op-Mu). MF3's lr_M 0.04 is barely resolved against 0.02 (FACTS L210: +0.0029, se 0.0024, 1.2 SE) — W4.

## Findings
- S1 STRUCTURAL (R-H0p, R-H1; contract L6, L15–L16): decision (2) / rule (2) read Q as the polar operator's share; Q compares Muon's composite step (polar Muon group + auxiliary Adam group) with SOAP's on a different trajectory.
  Fix (text-only possible): restate decision (2) and branch (op-Mu) as "Muon's composite direction at its own states keeps ≥ 2× SOAP's order-1 fraction at its states (operator, aux-group share and trajectory state together)", and make drafting D2's polar-map statement conditional on Tb's group split showing the Muon group carries the difference (or compute ĉ² for the Muon-group block of u alone beside the composite); keep the "(same)" reading two-sided likewise.
- W1 WORDING: rule (1)(c) "keep Muon's scale" needs "1 seed, preliminary; not a closure of the O4-scale line" (as D3 rev 3 L14).
- W2 WORDING: L22 says R11 is answered "not needed now"; R10–R11 answer says "COVERED IN PART by Tb; rest NOT NEEDED NOW".
- W3 WORDING: cite P7 rev 5.1 item 2 (RUNS L447): L = 0 reference solves at SOAP's k = 400/500/550 converged; lagged ones mostly did not — bears on readout (2)'s residual gate at θ_500.
- W4 WORDING: label the states' lr_M 0.04 as "barely resolved against 0.02 (MF3 L210)".

QUOTE: bs_optimizer/closed/SUMMARY.md | {sq}
QUOTE: {C} | (2) whether the polar operator is where Muon's step-level gain sits
QUOTE: {C} | Muon's composite step (Muon group + auxiliary Adam group)
QUOTE: {C} | Same step index, **different trajectories**, labelled so (not shared states)
DECISION: {dec}
R-H0c: NOT_DONE_BEFORE
{K % ("R-H0c","NOT_DONE_BEFORE","R-H0c")}
ROW: FAIL
{K % ("ROW","FAIL","R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11")}
