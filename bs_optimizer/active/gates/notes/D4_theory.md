# Gate note: D4 rev 1 (Theorem 5W's loss target for SOAP's operator vs the pooled target, one step, replayed CE states) — theory admin tm3, 2026-11-30
- **Audited:** bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md, md5 abf9c96228fba2e4319affd473ebde99 (42 lines; committed 39c32e0). Not the author. First full round. Calibration PASS (ROSTER theory signer theory_admin:tm3 at HEAD d17b696).

RULES_AT: 18340db HEAD: d17b696 FRAME_DIFF: read (CHARTER appendix: R is not the focus; structural vs wording; approval before the node; smokes on the login node; do not optimize for one problem; owner answer (1) 5W weighting allowed as a labelled design choice; SWARM_SETUP mirrors. None changes this row's items; the owner answer settles the L23 question for D4.)

RULINGS: (verbatim, from $SCRATCH/hn_logs/held/masters/theory3/RULINGS.md)
 21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
 22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
 23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
189: - The per-mode form of the expected residual for cross-entropy.
191: - Anything about more than one step or about the final loss.
- L21: obeyed. Φ₁ (order 1, R dropped, kernel at θ) is labelled a truncation throughout (L11, L19); no partial sum is called a result.
- L22: obeyed as labelled. G and Π are taken at θ_k ("kernel at θ" in Thm 5W's mark), a stand-in, not the end-of-step kernel; the contract cites the mark (L11).
- L23: the per-direction 5W weighting is a design choice the owner allowed (CHARTER appendix, owner answer (1)); the contract labels it so (L2). No distributional form is used (P̂ and Σ are moments).
- L189: obeyed. No per-kernel-mode CE claim; the weighting is per weight-basis direction and the target is a scalar per tensor (Thm 5W §10 'What it is NOT').
- L191: obeyed. One step only; no end-loss claim (L11).
OWNER QUESTION: none (the 5W weighting question was answered "yes" by the owner, 2026-11-30).
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | so (a) and (b) are exact only for a predictable scale c. With c, g\* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md | step d = −c·G̃⁺m_b at SOAP's scheduled rate c (predictable, so §10.3(b) is exact for Φ₁)

## R-H0p (premise check, whole contract)
- Option A, "open stage 2" (build a predictable estimator of g*_{G̃}): a design built on Thm 5W §10.3(b), an [exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar per tensor] target. Allowed as a labelled design choice (owner answer (1)); it is not the best step and not Thm 12's χ_k. The contract says so (L2, L11). PASS.
- Option B, "keep the pooled target (M-b) / fixed β (M-a)": Thm 5's target tr P/tr S, also a truncation [scalar per tensor, second moments]. PASS.
- Reading rule (L7): the 20% threshold on the real-loss one-step decrease, paired over 64 batches, at ≥ 2 of 3 states. It reads a one-step real-loss difference as the value of the weighting. A one-step quantity, not the end loss: allowed (L191 obeyed). But see S1/S2: as specified, the difference between the arms is not the weighting alone, so the reading rule's premise ("the comparison isolates the weighting", L18) does not hold. STRUCTURAL (R-H1), below.
- The oracle quantities (P̂ = x̃x̃ᵀ, Σ from 64 readings, x on F, G on 256 sequences) are labelled stand-ins (L18). "An upper limit on what any estimator of either target can buy" (L38) holds for Φ₁'s expected excess given these oracle quantities, not for the real loss. WORDING.
- The R reading (L21) uses a rough estimate, classifies any step not shown inside as "left R or unclassified", and treats a non-finite loss per L387/L390. Consistent with E10 and "R is not the focus". PASS.
- No reference optimizer is a bar; SOAP is the state source and the operator. PASS.
R-H0p: PASS on the premises of the options, FAIL on the reading rule's premise (S1/S2), so R-H0p FAIL.

## Findings
**S1 (STRUCTURAL, R-H1). The 5W arm's target omits the step's scale c.**
- The contract's arms step d = −c·G̃⁺m_b with c = SOAP's scheduled rate (L19) and cite §10.3(b) as exact for Φ₁. But §10.3(b)'s minimiser g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) is for the step −G̃⁺m. With a predictable scale c, the minimiser is g*_{G̃,c} = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) (MEMORY_GAIN §10.3(c), L454, quoted above).
- The contract writes the target without c everywhere it is defined (L2, L6, L11, L24). On this bench c = 0.025(1 − (k−1)/600) (bench/a1late_state.py:5): 0.0188 at k = 150, 0.0042 at k = 500 and 0.0021 at k = 550, a factor of 9 across the three states. So the uncorrected formula is off by a factor 1/c that changes between states.
- Fix: define the 5W arm's target as g*_{G̃,c} with the same c the arm steps with, and print both tr-ratios and c.

**S2 (STRUCTURAL, R-H1). With c in the target, the arms' difference is not the weighting alone.**
- The innovation part of the step is g·c·G̃⁺ν; the memory part c·G̃⁺m⁻ is fixed. g*_{G̃,c} absorbs any mismatch between c·G̃⁺ and G⁺ along the innovation (a step-size correction), while g*_I (Thm 5, the gradient-error target) does not see c or G̃ at all.
- So "5W minus pooled" at SOAP's c mixes (i) the 5W weighting and (ii) a scale correction of SOAP's step along the innovation. (ii) is D3's question (O4 scale along SOAP's step). L18's "the comparison isolates the weighting" is then false, and the decision (open a 5W gain estimator) could be taken on a scale effect.
- Fix (one of):
  - (a) Compare the two gains at a common, scale-free footing: report the excess split ½c²·tr(G̃⁺GG̃⁺S)·(g − g*_{G̃,c})², and also the target at c = c*, the oracle O4 scale of each arm's step, read on set A (predictable given the oracle; labelled).
  - (b) Add a third arm: g = g*_I with the oracle O4 scale. The weighting effect is then 5W minus (b), and the scale effect is (b) minus pooled.
  - Either way, state which difference the 20% rule reads.

**S3 (STRUCTURAL, R-H1 and R-H7). Π and the range hypothesis are not on one set.**
- §10.3's hypotheses include "x ∈ range(G)" (MEMORY_GAIN §10.3 'Hypotheses'). The contract takes x on set F (2048 sequences), G-products on 256 other held-out sequences, and Πx̃ "by E9's projection (a1s3_split.py, 250 CG iterations)" (L18). E9's projection removes the network's exact symmetry null directions only. Π = GG⁺ of the G actually used also has the data-limited null space of a 256-sequence G. So the numerator's Π and the denominator's G are not the same object, and x need not lie in range(G_256).
- This is the failure P7 item 2 just measured: after the symmetry projection, the right-hand side stayed 9–60% outside the range of the kernel used, and CG did not compute the contract's object. Its why-task is open (bs_optimizer/active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md). That bears on this method (R-H7).
- Fix: either
  - compute x and G (and Π) on the same set, or
  - project x̃ onto range(G) of the G used (CG on G with that G, printing the range residual ‖(I − Π)x̃‖/‖x̃‖),
  and add a stop marker INVESTIGATE when that residual exceeds a stated level. Print the CG residual.

**W1 (WORDING).** For CE, "G" is the Gauss–Newton ΨᵀH_ℓΨ/n [truncation: loss to order 2] (DESIGN §3; §10.3 setting). Say so in L18, and state (H3) (uᵀGu > 0) for the scored steps.
**W2 (WORDING).** "Upper limit on what any estimator of either target can buy" (L38): it is the upper limit for Φ₁'s expected excess given the oracle quantities, not for the real loss.
**W3 (WORDING, suggestion).** SOAP's own memory is m⁻ + (1 − β₁)ν with β₁ = 0.9 (a1late_state.py:88), i.e. g = 0.1. A reference arm at g = 0.1 places both targets against what SOAP does.

## Items
- R-H0: PASS. The Decision (L5–8), Needed? (L10–14) and Lookups (L40–42) blocks are present. The Needed? block's R-H0a answer is right as far as it goes (formulas decided, size not), but its formula omits c (S1).
- R-H0a: PARTLY_ANSWERED. Decided:
  - the two targets' formulas (with c, §10.3(c));
  - the exact Φ₁ excess of any gain, ½c²·tr(G̃⁺GG̃⁺S)·(g − g*_{G̃,c})² + const;
  - that the 5W arm's Φ₁ expected excess is never above the pooled arm's at the same c and the same oracle quantities;
  - g*_W < g*_I ⟺ Cov_S(w, χ) < 0 at W fixed (§10.4(a)).

  Not decided: the size of the difference on the real loss, and Cov_S's sign on this bench (§10.4(b) is a hypothesis). So the Φ₁ part is a computation, and only the real-loss part is a measurement.
- R-H00: PASS. The decision is named (L6), with precision 20% of the pooled decrease (L8), effort small and a stop condition. The precision matches the decision. Under S2, the 20% must apply to the weighting difference.
- R-H1: FAIL (S1, S2, S3).
- R-H1b: N/A now. bench/d4_onestep.py does not exist yet. The contract requires the theory admin's trace of every quantity against §10.3(b) before any GPU (L34); it is owed then, against §10.3(c) with c.
- R-H2: PASS. R is a rough estimate, labelled; there is no claim about the definition.
- R-H2a: PASS for R ("R is not the focus"). For the stand-ins (x on F, G on 256), the half-split errors are printed and have INVESTIGATE thresholds of 10% and 20% (L33); adequate for the 20% decision.
- R-H2b0 / R-H2b: N/A (no runs yet).
- R-H3: PASS with W1. The truncations are labelled: order 1, R dropped, kernel at θ, transport dropped (M2), oracle stand-ins, and §10.3(c) first order for η*. W1 adds the CE G.
- R-H6: PASS. It cites Thm 5/5W, DESIGN M2/O1–O4, E1/E9/E10 and the facts F5, F20, OH1 v4. Constants are disclosed (L38); the 20% threshold is derived from the cost (L8).
- R-H7: FAIL (S3). The open P7 item-2 why-task on range/projection bears on this method and is not addressed.
- R-H8: PASS. The prediction is below; the cost is 2.2e4 F ≈ 3.4e12 flops, 8–10 min (L28), at the SOAP 4.14F ruling; the question serves the next design (OH1 v5 settle item, D4 stage 2).
- R-H11: PASS. 1 seed, 3 states, CE, single problem, preliminary (L38).
- R-H14: PASS. A new item, child of DSCOUT; no cycle.

## Prediction (theory admin; for the object after the S1–S3 fixes, and as written)
- [exact, Φ₁ given the oracle quantities] At each state and each batch average, Φ₁'s expected excess for the 5W arm ≤ the pooled arm's, with difference ½c²·tr(G̃⁺GG̃⁺S)·(g*_I − g*_{G̃,c})². So the Φ₁ ranking is 5W ≥ pooled at all three states, with equality only if the two targets coincide.
- [facts-based] As written (c in the target, the arms not split): g*_{G̃,c}/g*_I outside [0.5, 1.5] at ≥ 2 of 3 states (60%). c falls 9× from k = 150 to 550, and SOAP's step is about 0.17 of its line optimum at CE θ_150 (P2_theory.md SCORED a1s3 corners, F20, 1 seed). So the 5W arm also corrects SOAP's scale, and its real-loss gain over pooled is ≥ 20% at ≥ 2 states (55%), mostly scale (D3's effect).
- [facts-based] With the scale split out (S2 fix), the weighting alone: g*_{G̃,c*}/g*_I in [0.5, 1.5] at all three states (60%), and the weighting's real-loss difference < 20% of the pooled decrease at ≥ 2 states (65%), so stage 2 is not opened on CE (65%). Basis: OH1 v4's pooled-vs-const CE tie (+0.0043, SE 0.016, 3 seeds), and the excess being quadratic in the gain difference. §10.4(b) gives no theory reason for a λ–χ correlation on squared error, and none is proved for CE.
- [facts-based] Φ₁'s predicted ranking agrees with the real-loss ranking at ≥ 2 of 3 states (70%) where the steps are inside the rough R estimate.
- [exact] No non-finite loss from a step inside R (E10 (ii)); a non-finite value is a code or arithmetic fault.

VERDICT: BLOCK (STRUCTURAL: S1, S2, S3; WORDING: W1–W3, non-blocking)
Required fixes: (1) S1, put c in the 5W target. (2) S2, separate the weighting from the scale (an oracle-O4-scale reference or a split) and say which difference the 20% rule reads. (3) S3, use one set for x and G, or project onto range(G) of the G used and print the residual with an INVESTIGATE marker; cite the P7 item-2 why-task.
R-H0a: PARTLY_ANSWERED
SIGN gate=D4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0a
ROW: FAIL
SIGN gate=D4 role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
