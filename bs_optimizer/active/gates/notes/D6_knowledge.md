# D6 rev 1 — knowledge admin audit (knowledge_admin:km2), round 1
Contract: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D6-GN-diag-transport-rev1.md, md5 bae5efbeb6f5f239826ad7a9e7e1e63c (verified).
RULES_AT: 1a605cf HEAD: d17b696 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +9 (owner answers incl. L401 "R is not the focus", L408 single-problem, L409 5W weighting / summaries via Edit), SWARM_SETUP +12; none changes this verdict.

RULINGS:
- BEST_STEP l.9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the scale is O4's η* capped at the R estimate (root test, order 24, labelled estimate, L19); no fraction or trust level.
- BEST_STEP l.21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order-1 GN, diagonal, 4-reading λ̃ are stated truncations/stand-ins (L20), not called the theory's step.
- BEST_STEP l.23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: no distributional model; β₁ = 0.9 fixed and equal across arms (disclosed interim constant).
- BEST_STEP l.191 (§8): "Anything about more than one step or about the final loss." Obeyed: one-step only; no end-loss claim; T0's stability condition is a derivation to be submitted to theory/inbox, nothing rests on it until merged (L17).

## Items
- **R-H0p: PASS.** Each object in BEST_STEP terms: the transported prior m + G̃d is DESIGN M2's transport at order-1 GN, diagonal in SOAP's basis — a named truncation/stand-in ("Truncations: order 1, GN …, diagonal in SOAP's basis, 4-reading λ̃", L20); G̃ "a stand-in for diag G, as F9" (L19); the cap is "the R estimate (root test, order 24, labelled estimate)" (L19); classification "a step outside the R estimate is classified 'left R or unclassified', never 'inside'; a divergence inside R is a software bug" (L34). No gain is called Theorem 11/12's (MEMORY_GAIN "gain unchanged here", L41). No reference optimizer is a bar; branches compare against SOAP's own one-step decrease as a measured quantity.
- **R-H0b: PARTLY_MEASURED — PASS.** Search: F6 (diagonal order-1 model fails validation at one state, coupling dominates), F7, F9 (ηpλ: CE 0.02 max 0.015–4.04; MSE 0.01 max 1.0–29.2; diagonal-model bounds 38 / 2), F20, OH2/OH3 (ON_HOLD L66–98; OH2 "was C2", closed/SUMMARY L53), OH1 v1 grid trans=exact (re-implementation, C6), OH1 v5 (on hold), RUNS.md (C2/soapT blow-ups classed undetermined, (ii-b)/(i) for the known bug). Nothing measures transport on published SOAP, bug fixed, at a fixed state. The contract cites F9 with its numbers and stand-in label verbatim ("CE rate 0.02 max 0.015–4.04; MSE 0.01 max 1.0–29.2; λ a 4-reading stand-in for diag G; preliminary", L12), states the diagonal-model caveat (F6/OH4, L11), and quotes OH2's settle condition verbatim ("the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds", ON_HOLD L84) and says D6 does not settle it (L13). What differs and why it can change the answer is stated (L42). One label slip (W3).
- **R-H0b+: PASS (with W1, W2).** Estimators vs measured values: G̃ is F9's 4-reading stand-in with its error measured 4 vs 16 readings at one state (L19); the S-energy share with ηλ̃p̃ > 1 is predicted from F9's ranges (L24), consistent with F9's maxima. Cost against [FL1] (knowledge/soap/FACTS.md (FL1)): F = 1.51e8 ✓ (FL1 §1: 150994944); SOAP 4.14 F/step ✓ (FL1 §3); replays 2×500×4.14 = 4.14e3 F ✓; one-step 512 × 73.64 F = 3.77e4 F ✓ as written. But the per-(batch, arm) cost omits the R estimate the cap needs: the order-24 root test is series_flops(24) = 72.0 F (FL1 §4; F21 design cost "k24 72.0"), per direction, i.e. per (batch, arm): +512 × 72.0 = 3.69e4 F, and the 4-reading G̃ is not costed. Corrected total ≈ 4.1e3 + 512 × 145.6 ≈ 7.9e4 F ≈ 1.2e13 flops (about 1.9× the stated 6.3e12). Still minutes on one lane; the decision does not depend on it: WORDING (W1). "2.9 ms per F, OH1v4 T6" (L27): not found in the OH1 v4 T6 outputs ($SCRATCH/hn_logs/bso_OH1_v4_T6/) or RUNS.md; give the log line or label it an estimate (W2).
- **R-H2: PASS.** "R estimate (root test, order 24, labelled estimate; R is not the focus, CHARTER L401)" (L19); no estimate called R.
- **R-H11: PASS.** "1 seed, 2 states, 2 losses, one bench: preliminary, single-problem. Conditional on fixed β₁ = 0.9 and the 4-reading G̃." (L46).
- **R-H12: PASS (plan).** Outputs to $SCRATCH/hn_logs/bso_D6/ per label, "md5s, commit, clean tree, ALLDONE" (L35); replay pinned to F1c seed-5 held-out values (L19); state files read by printed md5 (L34). W2 is the one untraced number.
- **R-H14: PASS.** "new item (child of DSCOUT D6); OH2/OH3 stay on hold. Stuck loop: no." (L43). No move of OH2/OH3 proposed.
- **R-S1: PASS with W5.** GN is not called curvature ("residual curvature dropped" refers to the term beyond GN, correct). "ηλ_k p̃_k" (L1, L11) indexes SOAP's weight-basis directions in M1; say "weight-basis direction k" there (λ_k elsewhere in BEST_STEP/DESIGN is a kernel-mode eigenvalue).
- **R-S2: PASS.**

## Findings (none blocking; all WORDING)
- W1 (WORDING): add the R-estimate cost (series_flops(24) = 72.0 F per evaluation, [FL1] §4) and the 4-reading G̃ cost to the one-step line; total ≈ 7.9e4 F ≈ 1.2e13 flops. Cite [FL1] for F and SOAP's 4.14 F.
- W2 (WORDING): "2.9 ms per F, OH1v4 T6": give the log path/line or label it an estimate.
- W3 (WORDING): F20's 0.954 is the memory share in nats averaged over θ_150 and θ_500 (per-state shares 0.983, 0.872), not "at CE θ_150"; carry F20's labels (1 seed; O at θ_150 undetermined in sign, corner c a stand-in; edge-bound).
- W4 (WORDING): the cost line's unit "1 F = 1.51e8 flops" should cite [FL1].
- W5 (WORDING): R-S1 wording above.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Here $\eta p$ is SOAP's per-direction step size and $\lambda$ an estimate of diag G in SOAP's basis from 4 sampled-output readings
DECISION: whether the next memory design (DSCOUT's D4 line and its successors) carries the GN-diagonal transport term, and with which stability guard derived, not tuned.
R-H0b: PARTLY_MEASURED
SIGN gate=D6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0b
ROW: PASS
SIGN gate=D6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
