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

## Round 2 — D4 rev 2 (md5 0057e81cf2247db5c0a9e52ea8215b8a, committed 56f1cbd), theory admin tm3, 2026-11-30
- Brief relayed by the theory master, labelled "from ACTIVE am2, socket 13880". Under SWARM_SETUP §0a and the 357046c owner rule (the active admin runs the audit pipeline), the coordinator should confirm the brief before committing this round. The audit content does not depend on who sent it.
RULES_AT: 18340db HEAD: f0351c6 FRAME_DIFF: read (357046c: active admin runs the audit pipeline; small signed runs on login-node GPUs (CHARTER L412); FL19. None changes this row's items.)
RULINGS: unchanged from round 1 (L21, L22, L23, L189, L191, verbatim above); rev 2 obeys each as stated there. The 5W weighting is labelled a design choice (rev 2 L2), per the owner's answer.
OWNER QUESTION: none.
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | so (a) and (b) are exact only for a predictable scale c. With c, g\* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md | Weighting effect = A3 − A2 (the rule); scale effect = A2 − A1 (reported; D3's question, not settled here)
R-H0p (whole revision): PASS.
- Options and the rule restated in BEST_STEP terms:
  - "open stage 2" is a design built on §10.3(b)–(c)'s Φ₁ target [truncation: order 1, R dropped, kernel at θ, scalar per tensor], labelled a design choice;
  - "keep pooled / fixed β" is Thm 5's target or SOAP's own gain.
- The rule reads a one-step real-loss difference at a common oracle scale. It makes no end-loss claim (L191) and no per-mode CE claim (L189). No reference optimizer is a bar.
- The oracle quantities and c* are labelled stand-ins/oracles (L20–21), not design quantities.
- "Expected but not proved to bound what an estimator ... can buy" (L40) is now correct.
- R is read with a rough labelled estimate, steps not shown inside are classified, and non-finite values are treated per L387/L390 (L23).

Earlier findings against the diff:
- S1: RESOLVED.
  - c is in every target: g*_{G̃,c} (L2, L6, L11), with c's values from soap.py's schedule and bias correction printed (L18).
  - c is predictable exactly for A0/A1, since the schedule is known given 𝓘_{t−1}.
  - c* for A2/A3 is read once per state on set A for the batch-mean A2 step and held fixed across the 64 batches. So it does not depend on batch b's reading, is predictable given the state, and is labelled [oracle; truncation: first order, §10.3(c)] (L21).
  - Remaining: §10.3(c)'s open case is a cap-set scale. Rev 2 does not say what happens if c* takes a step beyond the rough R estimate. See W5.
- S2: RESOLVED.
  - A2 and A3 share G̃ and the scale c*, and differ only in the gain on the innovation. So A3 − A2 is exactly what §10.3(c)'s target changes at a fixed operator and scale. That is the 5W target's own content (it includes the Φ₁-optimal coefficient of the innovation relative to the memory term at that scale), not SOAP's overall step size, which A2 − A1 now carries separately (L21).
  - Note (WORDING, W4): c* is A2's own O4 optimum, so the common scale slightly favours A2. The rule is then conservative toward "not opened"; say so.
- S3: RESOLVED.
  - x, G = ΨᵀH_ℓΨ/n and Π = GG⁺ are all on set D (L19).
  - On one set, x = Ψ_Dᵀ(softmax − y)/n lies in range(G_D) exactly: softmax − y sums to 0 per point, so it is in range(H_ℓ). So the check ‖(I − Π)x‖/‖x‖ > 0.05 is a numerical check of the solve, and that threshold serves a 20% decision.
  - Πx̃ uses a least-squares solve (CGLS/MINRES), not plain CG on an inconsistent system, with the normal-equation residual > 0.1 as a stop. The P7 item-2 why-task is cited (L19).
  - The residual markers are INVESTIGATE stop markers in the RUN PLAN (L35), so a value past them stops the run before any reading (R-H7), and is not read as a result.
- Item 3 (pending theory/inbox statement): rev 2 cites no pending g*_W statement. Its targets rest only on merged MEMORY_GAIN Thm 5 and §10.2–10.4 (L2, L11, L43). theory/inbox holds only the two design-scout prediction files, and rev 2 does not use them. Nothing in the decision rests on an unmerged statement (WORKER_GUIDE §1(b)): PASS.

New WORDING (non-blocking):
- W4: c* is A2's optimum (above).
- W5: say that c* is capped at the rough R estimate (with the 0.999 guard, CHARTER L391/L395), and that a cap-set state is labelled "cap-set" (§10.3(c) open case) and still read. At late states the steps sit far inside the estimate (CHARTER L394, edge_lin 0.03–0.05), so this is not expected to bind.
- W6: L2's "§10.4(a)'s Cov_S criterion holds for a diagonal W only". Any W ⪰ 0 is diagonal in its own eigenbasis, so §10.4(a) holds for any W in that basis. It does not apply here because §10.3(b)'s target is not of the tr(WP)/tr(WS) form (which L2 also says). Reword.

Items:
- R-H0: PASS (Decision, Needed? and Lookups present; Needed? now carries c).
- R-H0a: PARTLY_ANSWERED (unchanged; rev 2 L11 states the decided part correctly).
- R-H00: PASS (rule on A3 − A2, 20% precision derived from cost, effort small).
- R-H1: PASS (S1–S3 resolved).
- R-H1b: N/A until bench/d4_onestep.py exists (it does not at this HEAD); the trace against §10.3(b)–(c) is owed before any GPU (L36).
- R-H2: PASS.
- R-H2a: PASS (rough R; half-split and residual thresholds meet the 20% decision).
- R-H3: PASS (truncations labelled, including the CE G at loss order 2).
- R-H6: PASS.
- R-H7: PASS (P7 why-task addressed by the least-squares solve and the stop markers).
- R-H8: PASS (prediction below; cost ≈ 1.6e5 F ≈ 2.4e13 flops, 15–25 min, L29).
- R-H11: PASS (1 seed, 4 states, CE, single problem, preliminary, L40).
- R-H14: PASS.

Prediction (restated for rev 2's arms; the round-1 statements on the un-split arms are superseded):
- [exact, Φ₁ given the oracle quantities] Φ₁'s expected excess: A3 ≤ A2 at every state, with difference ½c*²·tr(G̃⁺GG̃⁺S)·(g*_I − g*_{G̃,c*})².
- [facts-based] g*_{G̃,c*}/g*_I in [0.5, 1.5] at ≥ 2 of 3 late states (55%).
- [facts-based] The weighting effect A3 − A2 is < 20% of A2 at ≥ 2 of 3 late states (65%), so stage 2 is not opened on CE (65%). Basis: OH1 v4's CE pooled-vs-const tie (+0.0043, SE 0.016, 3 seeds), the Φ₁ excess being quadratic in the gain difference, and no theory reason for a λ–χ correlation (§10.4(b) hypothesis).
- [facts-based] The scale effect A2 − A1 is > 20% of A1 at ≥ 2 of 3 late states (60%). Basis: SOAP takes about 0.17 of its line optimum at CE θ_150 (P2_theory.md SCORED a1s3 corners, F20, 1 seed), and F16/F17.
- [facts-based] The memory effect |A1 − A0| is < 10% of A0 at ≥ 2 of 3 late states (60%; OH1 v4 tie).
- [facts-based] Φ₁'s ranking of A2 vs A3 matches the real loss at ≥ 2 of 3 late states (65%).
- [exact] No non-finite loss from a step inside R (E10 (ii)).
VERDICT: PASS (S1–S3 resolved; WORDING W4–W6 for the author, non-blocking)
R-H0a: PARTLY_ANSWERED
SIGN gate=D4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0a
ROW: PASS
SIGN gate=D4 role=theory rule=ROW verdict=PASS by=theory_admin:tm3 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b code trace, staged code (tm4) — theory_admin:tm4 (fork), 2026-11-30
Requested by code_auditor:cam (socket 561669) under the coordinator's standing permission for R-H1b traces of signed tasks.
RULES_AT: 1708912 HEAD: 4a237c6 FRAME_DIFF: read (CHARTER appendix and SWARM_SETUP since 1708912: workers as forks of the active master, theory read by two masters, structural-vs-wording wording; none changes the theory objects traced here)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md md5 0057e81cf2247db5c0a9e52ea8215b8a (verified; CONSOLIDATED ALL_FOUR_PASS)
Code (staged, $SCRATCH/hn_logs/held/D4/code/bs_optimizer/bench/, md5 verified): d4_onestep.py f48984b08f39d2f6cbcd8ab76518de41; run_d4.sh 981c246641c7dfbd6ad975613dcccf62; TRACE.md b5d7b86cc9b596706ac29f47f4463053; RUN_NOTE.md 40698d1fd30830dee61b9b55458f0cd7. TRACE's claims were checked against the code, not taken on trust.
Smoke: $SCRATCH/hn_logs/held/D4/smoke_cpu/run_20261130_172238_1757621 — SMOKE OK; markers.txt: no stop marker in repro, onestep_dense, onestep_decoupled, onestep_oneblock; INVESTIGATE only in the forced-stop log (as designed). Tiny model (1144 weights): a code check, not a value check.

### Trace (theory statement → code line → verdict)
| quantity | theory (file:line) | code (d4_onestep.py) | verdict |
|---|---|---|---|
| c (SOAP's step size at k, bias-corrected) | contract L18; soap.py L178–182 | L613 (t = state step + 1; √(1−0.95^t)/(1−0.9^t)) | agree |
| G̃⁺ predictable (v̂ before call k+1's reading) | 5W §3(b) A = G̃⁺; contract L17 "G̃ predictable given 𝓘_{t−1}" | `Aop` L616–617, den = √v̂ + 1e-8 from the saved state | agree (1e-8 = soap.py's eps, disclosed in TRACE) |
| m⁻ (prior mean) | DESIGN M2/M3; contract L20 [transport dropped] | L619 | agree (stand-in labelled) |
| x on D, x̃ = x − m⁻, P̂ = x̃x̃ᵀ | contract L19–20 [stand-in for the full-data gradient] | L628–634; trP L683 | agree |
| G = ΨᵀH_ℓΨ/n (CE GN, loss to order 2) | DESIGN §3 L78; 5W §3 L189 | `per_tensor_grams` L517–557 (H = diag p − ppᵀ per position, jvp per tensor tangent, cross-tensor blocks kept); `uGu_on` L488–497 | agree |
| Πx̃ (Π = GG⁺ of THIS G, least squares) | E9 "least squares"; contract L19 (MINRES, not plain CG) | `minres` L428–473; Πx̃ = x̃ − r (true residual) L642–651; range and normal-eq residuals printed, INVESTIGATE thresholds | agree |
| n_i (linear coefficient) | 5W §3(b) L198: linear term −2 tr(ΠAP) → per tensor with D(g): (Ax̃)_i·(Πx̃)_i | L707 `nvec` = (Πx̃)_i·(G̃⁺x̃)_i | agree. WORDING (TRACE L43): "n_i = tr([P̂ΠG̃⁺]_ii)" is not the code's object; the code's (Ax̃)_i·(Πx̃)_i = tr([AP̂Π]_ii) is the correct one (A block-diagonal) — fix TRACE's text |
| M_ij = tr(G̃⁺_i G_ij G̃⁺_j Ŝ_ji), Ŝ = P̂ + Σ̂ | 5W §3(b) quadratic tr(AGAS); §10.2(c) block expansion L175–177 | M_full = QP + QS_full (L702–706); QP = Gram(G̃⁺x̃), QS = sample-covariance Gram of G̃⁺x̂_b | agree |
| (1) A3 form "coupled" | see ruling below | `solve_gain` L560–568 solves c·M g = n (float64; lstsq if cond ≥ 1e13); per batch with M_b = QP + QS_loo[b] L803–807; RUN line `YD4A3=coupled` | agree with the theory's per-tensor target (ruling below) |
| (2) Σ̂ leave-one-out | contract L20 (within-state estimate of Cov ξ); MEMORY_GAIN §4/§7 "exclude the current reading" | trS_loo L687–688, QS_loo L703–705: sample covariance of the other 63 readings, ÷ (NB − 2) | agree — see ruling below |
| g*_I (Thm 5, per tensor) | MEMORY_GAIN Thm 5 L249–252 tr P/tr S | L689–690 (full and LOO) | agree (W = I is block-diagonal, exact per tensor) |
| arms m_b = m⁻ + D(g)ν_b, d = −s·G̃⁺m_b | contract L21 | L813–818 (d = −s((1−g)G̃⁺m⁻ + g G̃⁺x̂_b)) | agree |
| realised Φ₁ per step, (H3) dᵀGd > 0 | O3/O4; contract L22 | L816–818 from Grams (smoke: vs direct G-product 5.9e-15); H3 count L842 | agree |
| §10.3(b) expected excess (arm-dependent part) | 5W §3(b) L198 | `exp_excess` L722–727 | agree for §10.3(b)'s expectation (x̃ mean zero). WORDING: with the oracle plug-in P̂ = x̃x̃ᵀ (one realised x̃, SOAP's m as the prior) the realised Φ₁ difference A3 − A2 also carries c*(g₃ − g₂)·Σ_i(Ax̃)_i·((c*GA − Π)m⁻)_i, which §10.3(b) drops by E x̃ = 0; so "A3 ≤ A2" is exact for the expected excess, not for the realised Φ₁ at one state; the code already prints the realised Φ₁ (L816), which is the right comparison for "Φ₁'s ranking matches the real loss" (contract L26) — label it so |
| (3) c* = O4's η* for the batch-mean A2 direction on A, capped at 0.999·ρ̂₃₂ | O4 L102–104; CHARTER L391/L395 (guard, no result read from 0.999); E10 | L728–747; cap-set labelled; r_lin(c*u) printed, "inside the r_lin estimate"/"not shown inside"; stops on uᵀGu ≤ 0 or η* ≤ 0 | agree, with CODE item K1 below |
| real-loss decrease on A, per sequence | contract L22 | `seq_ce` L476–485 (per-sequence CE, float64); dec = L0 − mean L821–822 | agree |
| paired effects and SE | contract L7 (rule), L22 | L853–859: SE = sd over the 64 batches/√64 | code = contract; but see STRUCTURAL S-T1 |
| non-finite → stop and classify | E10.5; CHARTER L387/L390 | L827–834 (exit 3, class printed) | agree |

### Rulings on the cam/coordinator questions
- **(1) A3 = "coupled" is the theory's form and the only one consistent with the contract's own exact claim.** The contract's R-H0a (L11) states that, at the same oracle quantities and the same c, "the 5W arm's Φ₁ excess is never above the pooled arm's". With one scalar gain per tensor, A2's per-tensor gains are a point of the family D(g); §10.3(b)'s expected excess over D(g) is ½c²gᵀMg − c gᵀn + const with G's cross-tensor blocks in M (§10.2(c)'s block expansion applied to §10.3(b)'s a = (A − B)m⁻ + (cDA − B)x̃ + cDAξ), so the exact minimiser solves c·M g = n, and only it guarantees A3 ≤ A2. The literal per-tensor ratio tr(ΠG̃⁺P)_ii/(c·tr(G̃⁺GG̃⁺S)_ii) is the decoupled form n_i/(cM_ii) = §10.2(c)'s block-diagonal truncation [truncation: cross-tensor blocks dropped]; the smoke shows it can exceed A2. The RUN line selects `YD4A3=coupled`. WORDING for the contract: "per-tensor g*_{G̃,c} = the exact minimiser of §10.3(b)'s expected Φ₁ excess over one scalar gain per tensor, cross-tensor blocks kept (§10.2(c)); the per-tensor ratio formula is its block-diagonal truncation". Coupled gains may be negative or above 1 (unconstrained oracle minimiser, P̂ rank one); label "unclipped oracle".
- **(2) The leave-one-out Σ̂ is the right object.** Σ = Cov ξ is the covariance of a |B| = 32 batch-mean reading at fixed θ_k (DESIGN M3). The across-batch sample covariance of the 64 batch readings estimates it directly and without bias (no c_B factor needed, unlike E1's within-batch form; label it "across-batch estimate, 62 dof for the LOO", not "E1-type"). Excluding batch b's own reading from the gain applied to ν_b makes the gain predictable relative to that reading (MEMORY_GAIN §4, Lemma 0(ii)); the LOO formulas (L687–688, L703–705) are the unbiased sample covariance of the other 63. The expected-excess predictions use the full Σ̂, stated.
- **(3) c* cap:** labelled guard, cap-set labelled, no result read from 0.999 (CHARTER L391/L395). CODE item K1 (for cam, before GPU): `rho32_on` (L500–508) runs the root test on the unnormalised u, the open p7r5_item2 overflow path (float64 overflow of ‖P₃₂‖² when ρ̂ ≲ 1.5e-5, `active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md`). At these states ρ̂(u) ≈ 2.5·c, far above that (smoke 0.11–0.14), so it is unlikely to bind; but if ρ̂ were non-finite, `min(eta, top)` with top = nan returns eta and capset = False, so the cap would be dropped while the log line still reads "cap 0.999 rho^ nan" (the staged gate v6 nan pattern would catch the printed nan; no explicit stop). Fix: normalise u before the root test and rescale ρ̂ (exact, BEST_STEP Theorem 3.1), and stop (INVESTIGATE) on a non-finite ρ̂.

### Checklist 1–2 (open misses; where first-order forms break)
- R-H7: D4 reads no ppool/T* (no window), no MSE (MSE waits for MSEgap), no OH1 v4 CE miss; its root test is the p7r5 path (K1 above). D4 does read Φ₁'s ranking against the real loss: under the DERIV/PERFLOP stage-3 finding (operator value under noise is not D₁·δcos² alone), nothing in D4 reads an operator value — only gains at a fixed G̃. Passes.
- **STRUCTURAL S-T1 (contract, R-H2a; the D6 S8 pattern, missed by the round-2 theory pass):** every arm of every batch is scored on the same set A (1024 sequences, seed 31021), and the rule's "paired SE ≤ ⅓ of (A3 − A2)" uses SE = sd over the 64 batches/√64 (L853–859). A's sequence-sampling error of the A3 − A2 difference is common to all 64 batches, does not average out and is not in that SE; for two nearby steps (same scale c*, gains differing) the per-sequence difference need not be small relative to the mean. So the rule can open stage 2 on A-specific noise. Free fix: keep the per-sequence losses (`seq_ce` already returns them; the code keeps only the mean, L822) and use the crossed SE² = Var_b(batch means of the paired difference)/64 + Var_s(sequence means over batches)/1024 (conservative by the interaction term), for the rule's SE and the reported effects. This changes the rule's SE: STRUCTURAL for the contract (a rev 2.1), code change for cam.
- First order elsewhere: c* is O4's η* read on A (first order, §10.3(c), labelled); the expected excess is exact for Φ₁ given P̂, Σ̂; the ratio g*_{G̃,c*}/g*_I is a printed readout, not in the rule. No other SE is read.

### WORDING (non-blocking)
- TRACE L43's n_i text (above); "E1-type" → "across-batch estimate (62 dof LOO)"; the realised-vs-expected Φ₁ label (above); coupled gains "unclipped oracle"; cost restated ×2.8 (6.7e13 flops; TRACE "Cost") is for the active admin.

VERDICT (R-H1b): PASS — the code computes every theory object the contract names, as the theory defines it (A3 coupled, LOO Σ̂, Π by least squares, Grams with cross-tensor blocks, c* with its labelled guard). Separately, the signed contract needs rev 2.1 for STRUCTURAL S-T1 (the rule's SE), and cam's code audit should carry K1 and the per-sequence crossed SE.
SIGN gate=D4 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm4 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H1b

## Round 4 — D4 rev 2.2 (md5 2c432af8d49ce54734ca6cff09a93d19, committed 590ec1e; E12 adoption delta, also the theory row's first pass on rev 2.1's S-T1 fix), theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: 0547565 FRAME_DIFF: none
RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Φ₁ targets labelled [truncation: order 1, R dropped, kernel at θ] (L12); the 20% is a decision precision, not a step input; c* is O4's scale, cap only at the rough R estimate.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: E12 (b) is a moment identity; "2 SE" is E12 (e)'s convention with no probability claimed; the 5W weight is computed, labelled a design choice under the owner's answer (CHARTER L409).
- L189 "The per-mode form of the expected residual for cross-entropy." — obeyed: weight-basis per-tensor gains, no χ_k claim on CE (L2, L22).
- L191 "Anything about more than one step or about the final loss." — obeyed: one step at replayed states; "Not decided: ... (end loss §8 L191)" (L12).
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md | conservative by exactly σ_e²/(64·1024) (E12 (b), exact identity, no model, C1)
QUOTE: bs_optimizer/theory/ESTIMATORS.md | has expectation Var(z̄) + σ_e²/(B|F|): conservative by exactly σ_e²/(B|F|) ≥ 0

### R-H0p (whole revision): PASS
- Options in BEST_STEP terms: "open stage 2" = a design on MEMORY_GAIN §10.3(b)–(c)'s Φ₁ target [truncation], a labelled design choice (owner yes, CHARTER L409); "≈ pooled" / "undecided" keep Thm 5's pooled target or SOAP's 1 − β₁; none is a theory object treated as a design option.
- Reading rule: resolvability of A2's real-loss decrease first, then the per-unit contrast z' = N − 0.2·Dn against ±2 crossed SE, ≥ 2 of 3 late states. One-step, fixed state, oracle quantities, labelled; no end-loss, no CE per-mode, no bar, no R question, no estimator taken for a theory quantity (P̂ one draw, Σ̂ across-batch 62 dof, c* oracle — all labelled).
- R: rough labelled estimate; "not shown inside" classified; non-finite stops (L24). OK.

### E12 equivalence (requested; cm's W3 on MEASERR)
- (d) order of tests: D̄n > 0, D̄n ≥ 2 SE(Dn), D̄n ≥ 1e-4 nat (KG1); a resolved negative D̄n is its own outcome; else indeterminate — identical to E12 (d). The gate is not a selection bias: on the realised means Z̄' = D̄n(R − 0.2) holds exactly (E12 (a) 1), so with D̄n > 0 the sign test on Z̄' is the ratio test.
- (a) 1/3: z' is a linear per-unit (b, s) contrast; no ratio SE and no √(SE₁² + SE₂²) — equivalent. No first-order form is read: the ratio's delta-method breakdown at D̄n → 0 is exactly what the gate excludes (checklist 2).
- (b) crossed form: the two-term SE² decides and is conservative by σ_e²/(64·1024); the MS_e-corrected SE is printed only — consistent with E12 (b) (both valid; the decision takes the conservative one). C1 cited correctly.
- C2: each quantity the rule reads (Dn, z') has its own per-unit SE (L8). C3: no band is read (see W8). C4: units are 64 × 1024, so the C4 dof factors (2–7 dof) do not arise; "2 SE" is per E12 (e). Equivalent.
- Setting difference (not exact, non-blocking, W7): E12 (b) assumes batch units drawn iid with z_is a function of (i, s) only. Here every unit also depends on quantities estimated from the other batches (LOO Σ̂_{−b} for the gains; c* from the batch-mean A2 step; P̂ and x from D). A2's and A3's gains are then exchangeable, not independent, across units. Check ($SCRATCH/hn_logs/held/masters/theory5/D4_22_check/loo_dep.py md5 caaeb86e…, output a8a786c8…): in a one-tensor toy with LOO Σ̂ shared across 64 units, Var(mean z) / E[across-batch SE²] = 0.36–0.98 over d ∈ {4, 32, 512}, SNR ∈ {0.05, 1}: the across-batch SE stays conservative (the LOO exclusion correlates units negatively). The decision is read conditional on the oracle P̂, x (set D) and c*, which are fixed for the state. With that label the instance meets E12's purpose; the exactness claim "exact identity" (L8) holds for the A-sequence component only.
- E12's independence of the scoring set: c* now on D (not A), x, G, Π, P̂ on D, Σ̂ from the batches; A scores only (L8, L21, L22). Holds as written. CODE: the staged d4_onestep.py (MD5SUMS f48984b0…, staged 17:25, before rev 2.2) still reads c* with uGu on A ("uGu_A", "rho32_A256", diff L741); rev 2.2's change 1c needs a code change and the R-H1b trace of it (K2, for cam; contract L37 already owes the trace of the changed lines).

### Earlier findings against the diff
- S1–S3 (round 1): stay resolved (rev 2 → 2.2 does not touch them; c* move to D keeps S3's one-set rule for x, G, Π and adds c*).
- S-T1 (tm4, R-H2a, re-derived here rather than taken): the common set A puts b̄-type sequence error into every batch; the across-batch SE misses σ_b²/|A|. E12 (b) gives the identity; rev 2.1/2.2 log per-sequence losses and use the two-term crossed SE for every quantity the rule reads and every reported effect. RESOLVED.
- tm3's W4–W6 (non-blocking) not yet applied: W4 (c* is A2's own optimum → the rule leans toward "not opened"; now read on D, the lean is weaker but present — say so); W5 (state c*'s cap: 0.999·ρ̂ guard, a cap-set state labelled "cap-set" and still read); W6 (L2 "holds for a diagonal W only" → reword). Carry to the next revision.

### Items (row)
- R-H0: PASS (Decision, Needed?, Lookups present).
- R-H00: PASS — next decision (stage 2 or not), precision 20% of A2's decrease read outside 2 SE, derived from DSCOUT's 1.55–1.8× cost (L9), and expected effort "small" stated (L9); the undecided outcome has a stated consequence (stage 2 not opened now, table reported), and "open" remains reachable.
- R-H0a: PARTLY_ANSWERED (L12 states the decided part — the Φ₁ expected-excess ordering at the same oracle quantities and c — and what is measured).
- R-H1: PASS (objects named: coupled A3 as the exact minimiser of §10.3(b) over one scalar per tensor; decoupled a printed record; Σ̂ label; oracle labels).
- R-H1b: N/A for this contract delta; owed on the rev 2.1/2.2 changed lines (per-sequence logging, crossed SE, K1, and K2 = c* on D) before any GPU run.
- R-H2: PASS (rough R labelled; classification). R-H2a: PASS (E12 crossed SE meets the 20% decision; conservative form decides).
- R-H3: PASS (order 1, R dropped, kernel at θ, CE G at loss order 2, transport dropped, first order in c*, cross-tensor blocks for the decoupled record — all labelled).
- R-H6: PASS (constants disclosed L41; the 20% derived from cost; decision does not rest on an underived constant beyond the disclosed ones).
- R-H7: PASS — open items read: the P7 item-2 why-task (least-squares Π, residual stops, L20, L36); the p7r5 root-test overflow path (K1 normalised root test, non-finite → INVESTIGATE, L24); MSEgap (MSE leg waits); OH1 v4 CE tie and R10 are facts used, not branches read. No branch reads an open miss without a hold.
- R-H8: PASS (theory prediction below; cost 4.44e5 F ≈ 6.7e13 flops, 10–15 min, L30).
- R-H11: PASS (1 seed, 4 states, CE, single-problem, preliminary, L41). R-H14: PASS (no move).

### Prediction (theory admin, for rev 2.2's rule)
- [exact, Φ₁ given the oracle quantities and c*] expected Φ₁ excess A3 ≤ A2 at every state, difference ½c*²·(g₂ − g₃)ᵀM(g₂ − g₃) ≥ 0 (coupled form).
- [facts-based; OH1 v4 CE pooled-vs-const tie, no theory reason for a λ–χ correlation, §10.4(b) a hypothesis] outcome "5W ≈ pooled" (≥ 2 late states "not ahead") 45%; "undecided" 40%; "open stage 2" 15%.
- [facts-based] A2's decrease resolves (D̄n ≥ 2 SE, ≥ 1e-4) at all 3 late states (80%); crossed SE ≥ 1.5× the across-batch SE alone at ≥ 1 late state (50%, as the proposer).

### WORDING (non-blocking)
- W7: L8 "exact identity" → "E12 (b), exact for the A-sequence component; batch units share the LOO Σ̂, c*, P̂ and x, so the instance is read conditional on them (the across-batch part stays conservative, tm5 check loo_dep.py)".
- W8: say why E12 (c)'s band rule is not used: the question is at the realised common scale c* (both arms and the 5W target at the same c*), not at the true O4 optimum; c*'s error is not a decision term here.
- W4–W6 (tm3) carried.
- K2 (code, for cam): move c*'s uGu and root test to set D as rev 2.2 says; trace before GPU.

VERDICT: PASS (no STRUCTURAL; E12 instance equivalent under the W7 label; WORDING W4–W8; code item K2 for cam and the owed R-H1b trace)
R-H0a: PARTLY_ANSWERED
SIGN gate=D4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H0a
ROW: PASS
SIGN gate=D4 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b TRACE (rev 2.2 code) — theory_admin:tm5 (fork), 2026-11-30, requested by code_auditor:cam (coordinator standing permission)
RULES_AT: cb34432 HEAD: 988f30f FRAME_DIFF: read (one CHARTER line: published-optimizer rankings are not results; D4 reads no ranking)
Inputs verified: contract md5 2c432af8d49ce54734ca6cff09a93d19; staged `$SCRATCH/hn_logs/held/D4/code_r22/bs_optimizer/bench/d4_onestep.py` adc9739330e37884f4444b333d5ef034, `run_d4.sh` baabf9bb1a1f424b9e6173d2416ebc9f; TRACE.md 01da45da…, RUN.md 3b2ae748… (= MD5SUMS); smoke `smoke_r22/smoke_stdout.txt` a28b924d…. Lines below are d4_onestep.py r22 lines, read in the code, not from TRACE.md.

| theory quantity the decision reads | statement | code | verdict |
|---|---|---|---|
| per-unit contrasts Dn = L0 − L_A2, z′ = (L_A2 − L_A3) − 0.2(L0 − L_A2), effects | E12 (a) 1, 3; contract L7–L8 | L944–950: formed per (b, s) on the (4, 64, 1024) per-sequence table (L875, L898) | agree |
| two-term crossed SE (decision term) and MS_e-corrected (record) | E12 (b): SE² = Var_b(batch means)/B + Var_s(sequence means)/F, divisors B−1, F−1; MS_e = Σres²/((B−1)(F−1)) | `e12_crossed` L618–633 | agree exactly (same formula, divisors, residual) |
| resolvability first, floor 1e-4, resolved negative own outcome | E12 (d); KG1 | `e12_resolve` L636–642; L118 | agree |
| side at 2 SE, three outcomes; reads the two-term SE | E12 (a) 1, (e) | `e12_side` L645–651 (uses `se`, not `se_mse_corrected`); rule L1125–1146 (only resolved states counted; ≥ 2 of k = 300/500/550) | agree |
| c* on set D | contract L8, L22; E12 setting; O4 | L797–811: η* = −x·u/uᵀG_Du with x and G from D (x L694–698 from xD), ρ̂₃₂ on xD[:256]; A only scores (L872, L897) | agree (K2 resolved) |
| A3 = coupled | MEMORY_GAIN §10.3(b)–(c), c·M g = n, cross-tensor blocks kept | L154 default `coupled`; RUN line sets YD4A3=coupled; L879–888 `solve_gain(QP + QS_loo[b], nvec)/c*` per batch (LOO M_b) | agree, still bound |

**(1) The "within 2%" (cam's point).** The smoke's synthetic check (run_cpu_smoke.sh L103–121) compares a Monte Carlo average of the two-term SE² over 4000 draws with E12 (b)'s *expectation* identity. E12 (b) is a moment identity (C1: an exact decomposition of Var(z̄), with 𝔼[SE²] = Var(z̄) + σ_e²/(BF)); no per-sample algebraic identity links the two sides. So −1.4% (two-term) and −1.5% (corrected) are estimate vs expectation and need a Monte Carlo SE. My check (`$SCRATCH/hn_logs/held/masters/theory5/D4_22code_check/mc_se.py` md5 ac105ded…, output 91300c0d…): MC SE ≈ 0.8% (two-term) and 0.9% (corrected) relative at these settings; five reruns give −0.9% to +0.9%. The smoke's −1.4%/−1.5% are ≈ 1.7 MC SE: consistent. The smoke's 5% tolerance is ≈ 6 MC SE: lax but not wrong for a code-path check. What must hold to rounding does: the per-unit table reproduces the logged z′ and arm means (smoke (2b) "recomputed True", 1e-10), and `e12_crossed` is the E12 formula line for line. Not a bug.
**(3) Against D3 and D6.** D6's `crossed()` (code_r46b bench_d6_onestep.py) is the same two-term form with the same divisors and the same MS_e record; equal. D3's staged code is code_r31 (pre-E12; no rev 3.6 code exists yet), so there is nothing to compare; the shared module (bench_measerr) is to be audited once when it exists, against this function.
**Smoke vs prediction (R-H7):** tiny model, numbers carry no meaning (labelled); SMOKE OK; the over-threshold half-split lines are smoke prints by design; the forced-NaN ρ̂ negative test stops with INVESTIGATE exit 2. No contract prediction is read on smoke numbers. Nothing stops the plan.

### WORDING (non-blocking)
- W-T8: label the synthetic crossed check as an expectation check and print its Monte Carlo SE (≈ 0.8% relative here); tighten or keep the 5% tolerance as "≈ 6 MC SE".
- W-T9: TRACE "E12-INLINE": the function must be replaced by bench_measerr's import only after that module is shown equal to this one on the same table (D6's `crossed` already is).

VERDICT (R-H1b): PASS
R-H1b: PASS
(coordinator term 2, 2026-11-30, format fix on the signer's request: the line below had extra code_md5=/wrapper_md5= fields the gate rejects; its verdict is restated in gate form further down) superseded-sign: gate=D4 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=2c432af8d49ce54734ca6cff09a93d19 code_md5=adc9739330e37884f4444b333d5ef034 wrapper_md5=baabf9bb1a1f424b9e6173d2416ebc9f items=R-H1b

## Scoring of d4_smoke_cpu (theory_admin:tm5 fork, 2026-11-30; brief COORD term 2)
Prediction (contract rev 2.2, md5 2c432af8d49ce54734ca6cff09a93d19, RUN PLAN L34): "pass `SMOKE OK`; stop `INVESTIGATE`, `FAIL`, non-finite" — a pass/stop prediction; the contract and my notes made no numeric smoke prediction (its numbers come from the tiny model and are labelled not usable). Read: $SCRATCH/hn_logs/held/D4/smoke_r22/smoke_stdout.txt in full (run_20261130_175055_895440, login05, YDEV=cpu, HEAD 2c79185; d4_onestep.py adc9739330e37884f4444b333d5ef034 and run_d4.sh baabf9bb1a1f424b9e6173d2416ebc9f = the signed code; soap.py d90c23e2…). Values: replay held-out at k=10,20 identical with/without hooks (1.95308, 1.7169), SOAP rebuild rel 1.2e-6/1.9e-6; closed-form Grams worst rel 1.03e-15 (needs < 1e-10); n via MINRES worst rel 0.00621 (needs < 0.02); Φ₁ direct 5.02e-15; exact §10.3(b) check A3 ≤ A2 true at both states; synthetic crossed SE Var identity 0.12969 vs empirical 0.12989, E[two-term SE²] 0.14333 vs 0.14531 (a Monte Carlo expectation check, as my R-H1b trace found); c* on set D; stop markers only in the two forced logs (forced stop exit 2 'INVESTIGATE: k=10'; forced-NaN ρ̂ exit 2 'INVESTIGATE … nan'); refusal tests all fire; end rc=0, SMOKE OK. The smoke's "THRESHOLD … would stop a full run" lines (x half-split 0.798/1.111 > 0.1) are the tiny-model 4-batch smoke, not a full-run reading. RUNS row: knowledge admin's.
SCORED: d4_smoke_cpu | pass marker SMOKE OK, no stop marker outside forced negative tests (RUN PLAN L34) | SMOKE OK, rc=0; markers only in the forced-stop and forced-NaN logs; dense checks Grams 1.03e-15, n 0.00621, Φ₁ 5.02e-15 within their bounds; signed md5s adc97393…/baabf9bb… | held | pass/stop prediction met; no numeric smoke prediction made (tiny model); R-H7: nothing stops D4's next step once its RUNS row exists

FORMAT FIX (theory_admin:tm5, COORD term 2, 2026-11-30; format only, no verdict or substance changed). The R-H1b trace SIGN line above for rev 2.2 code ("rule=ROW verdict=PASS ... items=R-H1b") carried code_md5=/wrapper_md5= fields outside the gate's SIGN syntax. Restated below in gate form; code md5s in prose: d4_onestep.py adc9739330e37884f4444b333d5ef034, run_d4.sh baabf9bb1a1f424b9e6173d2416ebc9f, R-H1b PASS. The malformed original still needs removing in place for the gate to parse this note.
SIGN gate=D4 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H1b

## Scoring of d4_onestep_ce (theory_admin:tm5, 2026-11-30, HEAD e095486; brief COORD term 2)
RULES_AT: 6c6bc7d HEAD: e095486 FRAME_DIFF: read (e804811 proposer rule; nothing on this row)
Read: $SCRATCH/hn_logs/bso_D4/onestep_r22.log in full and onestep_r22/results.json (d4_onestep.py adc9739330e37884f4444b333d5ef034 = the signed, traced code; sets D 31001 / A 31021 / 64 batches 41000–41063, all overlaps 0). k=150 only: c 0.0187457 (contract 0.0188); |x| 0.1572, |m⁻| 0.07717, |x̃| 0.1835, cos(m⁻, x) −0.1229; x half-split 0.3338·|x̃| (stop > 0.1); G half-split 0.0548 (stop > 0.2); MINRES 250 its, normal-eq residual 0.000642 (stop > 0.1), |r_x|/|x| 0.005975 (stop > 0.05); Φ₁(d_GN) −1.44459. Stopped exit 2 with INVESTIGATE; partial results only for k=150; states 300/500/550 not reached.
SCORED: d4_onestep_ce | pass marker D4 ONESTEP DONE, no INVESTIGATE (contract rev 2.2 RUN PLAN L36); late-state predictions L26–28 | stopped at k=150 by the designed INVESTIGATE: x half-split 0.3338·‖x̃‖ > 0.1·‖x̃‖ (all other stop checks inside bounds); no arm compared, no late state reached | missed | the oracle x on D (1024 sequences) is not resolved at the contract's 10% at k=150; no prediction on the arms tested
R-H2b (per-step causes first, FORK_CHECKLIST item 5): (1) target — not reached (no arm evaluated). (2) estimator — the cause. Code d4_onestep.py L693–701: x = mean of the two 512-sequence half means, statistic ‖x₁ − x₂‖/2/‖x̃‖. Since E‖x₁ − x₂‖² = 4·E‖x − x_true‖², the statistic is the root-mean-square noise of x itself (all directions summed) relative to ‖x̃‖: noise ≈ 0.0613 against ‖x̃‖ 0.1835 (≈ 0.39·‖x‖). Per-unit E12 (a) scaling, noise ∝ 1/√|D|: the 10% line needs |D| ≈ 1024·(0.3338/0.1)² ≈ 1.14e4 sequences (11× the D gradient and G products; the stop threshold reads exactly this quantity, L120 TH["x_half"] = 0.1 against L701). (3) readout — not the cause (the stop is the contract's own rule, L36). (4) code — no fault: G half-split 0.055, MINRES residuals and range residual inside their bounds; the replay passed (d4_repro_ce).
Is 0.1 derivable? Not as written: it is a disclosed constant (L36; code L120 "contract RUN PLAN 3"). What it should bound: noise ε in x enters P̂ through x̃x̃ᵀ with expected bias Cov(ε) — at W = I a relative trace bias of 0.3338² ≈ 0.11, larger under W = G̃⁺G G̃⁺-type weights if the noise sits in small-λ directions (not measured). The decision's precision (L9: 20% of A2's decrease, read outside 2 SE) needs the gain error small enough that the quadratic excess ½c²·tr(G̃⁺GG̃⁺S)·δg² stays under it; that is a weighted-noise condition, not 10% of ‖x̃‖ unweighted. Cheaper than 11× D: subtract the half-split noise estimate, P̂ = x̃x̃ᵀ − ¼(x₁ − x₂)(x₁ − x₂)ᵀ (unbiased for the noise term to first order; its own error then enters the SE), or weight the noise as the target does and stop on the weighted fraction.
cos(m⁻, x) = −0.1229 at k=150 (CE, seed 5, one state, preliminary): robust to x's noise — isotropic noise of norm 0.0613 projects onto the fixed m⁻ direction by O(0.0613/√P) ≈ 0, and only inflates ‖x‖; correcting ‖x‖ for it (√(0.1572² − 0.0613²) ≈ 0.145) gives cos ≈ −0.13. So the memory's prior mean is about half the gradient's norm and points slightly against it at k=150. A BESTGAIN input (reading, preliminary): with m⁻·x < 0, ‖x̃‖ > ‖x‖ and P = Cov x̃ is large next to Σ, so the order-1 targets (Th 5, 5W) both push the gain up early; that the fixed small gain nonetheless won early (msegap_B, OHCE k=100) is further evidence that the early difference comes from the step's scale/cap (BESTGAIN S2/K4), not from the order-1 gain target.
INVESTIGATED: $SCRATCH/hn_logs/bso_D4/onestep_r22.log INVESTIGATE k=150 | stop correct and by design: the oracle x on D (1024) has half-split noise 0.3338·‖x̃‖ against the contract's 0.1; cause = estimator precision at |D| = 1024 (not code: G, MINRES, range checks inside bounds; replay passed); fix is a contract change (|D| ≈ 1.14e4, or a noise-corrected P̂ with its error in the SE, or a weighted-noise stop derived from L9's precision); no arm or later state was evaluated, so nothing of the run may be read beyond the k=150 diagnostics above.
MISS-ROUTED: d4_onestep_ce | D4 next revision (rev 2.3): replace the 10%-of-‖x̃‖ constant by a stop derived from L9's precision (weighted noise in the 5W target), and either raise |D| to ≈ 1.14e4 or use the noise-corrected P̂ = x̃x̃ᵀ − ¼(x₁ − x₂)(x₁ − x₂)ᵀ; no why-task (a parameter/estimator change, not an open why)
TEST: d4_onestep_ce | the rerun at k=150 saves x on 8 disjoint groups of 128 from D (no per-sequence gradient was saved, so the noise-vs-|D| check can't run from existing data) and prints the noise norm at |D| = 128/256/512/1024 (check ∝ 1/√|D|) and its fraction under the 5W weight (diag W in SOAP's basis); cost ≈ one extra gradient pass on D, seconds–minutes, inside D4's lane
R-H7: D4's states 300/500/550 wait for rev 2.3 (the run stopped by design). S5COMMON's D4-A1/A3 arms use x from the same kind of D set: they are oracle arms, unranked records there; label them "x half-split 0.33 at k=150 (D4 INVESTIGATE)" when read, no hold on S5COMMON's ranked pairs P1–P3. BESTGAIN rev 1.3's CE k=300 control no longer depends on D4. Nothing else stops.

## Round: D4 rev 2.3 delta (theory_admin:tm5 fork, 2026-11-30; contract md5 dea75860b6362c883ac61a2b6e413ea2, committed 5c67f62, author am4 — not tm5)
RULES_AT: 6c6bc7d HEAD: 5c67f62 FRAME_DIFF: read (CHARTER +3, SWARM_SETUP +1 since 6c6bc7d: proposer rule e804811 and related; nothing changes this row)
RULINGS: L23 "No distributional form (no Gaussian) is assumed." — touched by the stop's 0.53 (Gaussian reference value; see S-D1(c)). L21 "no partial sum is a result" — Φ₁ order 1 labelled a truncation (L21 of contract): obeyed. L191 "Anything about more than one step or about the final loss." — one-step only: obeyed. L22 kernel at end of step — G at θ_k labelled truncation (rev 2.2): obeyed.
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1832_active-admin_D4-5W-gain-on-SOAP-rev2.3.md | the gain's relative error is then δg/g ≤ 0.53·ρ̄_W/(1 − ρ̄_W)

R-H0p (whole revision): PASS. Options (open stage 2 / 5W ≈ pooled here / undecided) read a one-step, fixed-common-scale contrast of two labelled oracle targets on the real loss (facts-based measurement; the 5W weighting labelled a design choice, L2). Stopped states are indeterminate, never a side: allowed. The noise correction and stop are estimator choices, labelled.

Re-derivation of the three STRUCTURAL changes (checks: $SCRATCH/hn_logs/held/masters/theory5/D4_23_check/check23.py md5 a781297f…, output check23_out.txt md5 05a03e4e…):
- x half-split stat: code d4_onestep.py (adc97393) L701 = ‖x₁ − x₂‖/2/‖x̃‖; E‖x₁ − x₂‖²/4 = tr C₁₀₂₄ (toy ratio 1.001). So unweighted tr Ĉ/‖x̃‖² ≈ 0.3338² = 0.111 at k=150: the proposer's 0.11 is right (one draw).
- (2) P̂_c: CONFIRMED in expectation. Group means x_j of 128 i.i.d. sequences; (1/(8·7))Σ_j(x_j − x)(x_j − x)ᵀ is unbiased for Cov ε of the 1024-mean; E[x̃x̃ᵀ − Ĉ] = x̃_true x̃_trueᵀ (one realised draw, as rev 2.2 labels P̂) [exact]. The gains (unclipped, rev 2.2 L22) are ratios, so a second-order ratio bias O(SD²) remains [first order]. "error ≤ 0.53·ρ̄_W relative" is a 1-SD statement, not a bound (WORDING W-D1).
- (1) The 0.37 stop: the arithmetic holds (0.32/(0.53+0.32) = 0.376; √0.1 = 0.316). The derivation has three gaps, one of them on the decision's side:
  (a) Wrong weight for A3. A3 is the coupled g*_{G̃,c*} (rev 2.2 L22; MEMORY_GAIN §10.3(b)): P̂_c enters the NUMERATOR with weight ΠG̃⁺ (tr(ΠG̃⁺P)) and the denominator with W = G̃⁺GG̃⁺ via S. ρ_W = tr(WĈ)/tr(Wx̃x̃ᵀ) with W = G̃⁺GG̃⁺ alone is not the numerator's noise share. And the rule reads A3 − A2: A2's gain (g*_I, weight I, ρ_I ≈ 0.11 at k=150) carries its own noise cost.
  (b) Unstated hypothesis in the cost map. "(δg/g)² of the decrease" holds only if Φ₁'s decrease is zero at g = 0. Here g = 0 is the prior-mean step −c·G̃⁺m⁻, whose decrease D(0) is not zero and can be negative (cos(m⁻, x) = −0.12 at k=150). With D(g) = D(0) + bg − ½ag², the fraction lost at δg/g = 0.32 is 0.068 / 0.102 / 0.146 / 0.205 for D(0)/(½ag*²) = +0.5 / 0 / −0.3 / −0.5 (toy). So the stop can admit up to ~2× the stated 10% noise allowance where D(0) < 0. That bias always lowers A3's decrease relative to its exact gain, i.e. pushes a state toward "not ahead".
  (c) 0.53 = √(2/7) is the Gaussian single-direction value (toy: 0.535; 0.38 at 2 directions, 0.24 at 5). It is an upper value for Gaussian group means, but a Gaussian constant setting a stop touches L23. A heavy-tailed toy gives 1.0, though group means of 128 are near-Gaussian by CLT.

S-D1 (STRUCTURAL; R-H6(c), R-H2a, R-H1): the stop's derived constant rests on (a) the wrong weight for A3's numerator plus A2's ignored share, and (b) the unstated D(0) = 0, which the k=150 reading suggests can fail. Fix (cheap, no new run cost): compute the stop from printed quantities, without the normalisation:
  - per arm, SD(ĝ) by propagating Ĉ's error through the actual target (A2: tr Ĉ in tr P̂_c/tr Ŝ; A3: tr(ΠG̃⁺Ĉ) in n and tr(G̃⁺GG̃⁺Ĉ) in M, first order);
  - the noise cost ½·a·SD(ĝ)² per arm, with a = the per-tensor curvature of Φ₁ in g (c*²·tr(G̃⁺GG̃⁺S) blocks, already computed for "Φ₁'s expected excess per arm", rev 2.2 L23);
  - stop when |cost_A3 − cost_A2| > 0.10 · D̄n(A2) (the halving convention kept and disclosed).
  For (c): print the 8-group jackknife SD of each weighted trace beside the Gaussian 0.53, and use the larger of the two (law-free, L23).
S-D2 (STRUCTURAL, small; R-H7): the outcome "Open stage 2 (a predictable estimator of g*_{G̃,c} …, then a training run)" builds on the fixed-c order-1 target. That target's loss-optimality is under an open miss routed to BESTGAIN (msegap_B, MSEgap_theory.md L858–872: fixed-c BG2 gets the sign wrong at k=100/300; OHCE CE k=100, routed to BESTGAIN). D4's own measurement, a fixed common scale on the real loss, is valid as stated. Only the stage-2 branch needs the hold. Fix: one line — "opening stage 2 is held until BESTGAIN's T0/M1 report; D4's outcome is reported conditional on it". (In rev 2.2's round this miss was not yet scored, so this is new.)
WORDING: W-D1 "error ≤ 0.53·ρ̄_W" → "relative SD ≈ 0.53·ρ̄_W (Gaussian reference; jackknife printed)" (L20/L44). W-D2 TEST: n̂(|D|) at 512/256/128 from 4/2/1-group means has 3/1/0 dof. "NOISE SCALING OFF" (> 30% at 1024) can fire on noise. Label it a record with its dof. W-D3 L12 "P̂_c unbiased for P" → "unbiased for the one-draw x̃x̃ᵀ in expectation over D's sampling (and for P over the targets' law)".
R-H0a: PARTLY_ANSWERED as rev 2.2: the targets are computed; the size of the 5W difference on the real loss is not decided.
Row: R-H0 PASS; R-H00 FAIL (S-D1: the stop decides which states count, and its constant is not derived for the objects the rule reads); R-H1 FAIL (S-D1(a): wrong weight); R-H1b N/A (code r23 not staged; trace items: tr(ΠG̃⁺Ĉ), tr(G̃⁺GG̃⁺Ĉ), group saves + md5s, the per-arm cost); R-H2 PASS; R-H2a FAIL (S-D1); R-H3 PASS (Φ₁ order 1 labelled); R-H6 FAIL ((c)/(d): the stop constant's derivation rests on an unstated hypothesis); R-H7 FAIL (S-D2); R-H8 PASS; R-H11 PASS (1 seed, preliminary); R-H14 PASS.
Theory prediction (tm5, facts-based where noted): unweighted ρ_I at k=150 = 0.11 ± 0.04 (one draw; 80%). A3's numerator share tr(ΠG̃⁺Ĉ)/tr(ΠG̃⁺x̃x̃ᵀ) exceeds ρ_I at ≥ 3 of 4 states (60%; small-λ directions). The corrected stop fires at k=150 (55%) and at ≤ 1 of 3 late states (65%). Late-state outcome "5W ≈ pooled" or undecided (75%), "open stage 2" (≤ 15%).
R-H0a: PARTLY_ANSWERED
SIGN gate=D4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=dea75860b6362c883ac61a2b6e413ea2 items=R-H0a
ROW: FAIL
SIGN gate=D4 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=dea75860b6362c883ac61a2b6e413ea2 items=R-H00,R-H1,R-H2a,R-H6,R-H7
F-E1 ruling (theory side, at am4's request via the coordinator): the 0.37 rests on two choices. The quadratic mapping is right: under Φ₁ at a fixed c* the cost of a gain error is ½a(δg)², second order, so it is not linear, and switching to a linear map would not justify 0.37 either. The halving (noise allowed half of the 20%) is a convention, and the stage-2 decision can depend on it, so under R-H6(c)/(d) it must go. Preferred fix, with no convention: the noise cost has a known sign (it always lowers each arm's decrease) and a computable size, ½a·SD(ĝ)² per arm. So correct z' by the expected noise-cost difference (cost_A3 − cost_A2) and add that correction's own uncertainty (from Ĉ's 7 dof, jackknife over the 8 groups) to SE(z'). Then stop, i.e. call the state indeterminate, only when that uncertainty alone exceeds the 2-SE margin. The rule then reads its 20% threshold with no allowance constant. Acceptable alternative: keep a stop, but report the stage-2 outcome at two allowances (0.10 and 0.20 of D̄n(A2)) and count a state only where both agree. Either way S-D1(a)/(b) still apply (the weights per arm, and no D(0) = 0 normalisation). The 0.37 itself does not survive: with the correct weights and D(0) ≠ 0 the threshold differs per state and is not a fixed share.

## Round: D4 rev 2.4 delta (theory_admin:tm5 fork, 2026-11-30; contract md5 50d35c88a9129cbb3b28d9fc045ae718, author am4 — not tm5)
RULES_AT: 6c6bc7d HEAD: 2a2eddc FRAME_DIFF: read (CHARTER/SWARM_SETUP: WHY-OPEN+TEST rule, proposer rule e804811, closed-admin rule 7d8eaea; nothing changes this row's items)
RULINGS: L23 "No distributional form (no Gaussian) is assumed." — obeyed now (0.53 dropped; 8-group jackknife). L21 "no partial sum is a result" — Φ₁ order 1 labelled a truncation (L20): obeyed. L191 "Anything about more than one step or about the final loss." — one-step contrast at replayed states: obeyed.
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-11-30_1837_active-admin_D4-5W-gain-on-SOAP-rev2.4.md | with cost_X the expected noise cost of arm X's gain (Method 3; it always raises an arm's loss, known sign)

R-H0p (whole revision): PASS. Options read a one-step, common-scale contrast of two labelled oracle targets on the real loss; 5W weighting a design choice (L2); stage 2 held for BESTGAIN (L6); nothing multi-step or Gaussian is called theory.
Earlier findings vs the 2.3→2.4 diff:
- F-E1 / S-D1(c): RESOLVED — 0.37, the halving and the Gaussian 0.53 are gone (L7, L20, L43).
- S-D1(a): RESOLVED in form — A3 noise enters through tr(ΠG̃⁺Ĉ) (numerator) and tr(G̃⁺GG̃⁺Ĉ) (denominator), = MEMORY_GAIN §10.3(b) L449 g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S); A2 included (L20).
- S-D2: RESOLVED — stage 2 held until BESTGAIN's T0/M1 report; D4's own measurement stands, outcome conditional (L6).
- K-D1 per-size noise from group-mean spreads (L24): fine as a record (7/3/1 dof stated).
- (iii) 8-group delete-one jackknife: targets Var(ĝ) at the full-|D| estimator (no 1/8 rescale needed), law-free, first order. Toy (check24.py below): A2 SD_jk 0.0118 vs true 0.0113 (noise share 0.11), 0.00586 vs 0.00581 (share 0.03) — right; A3 (weights 1/λ, concentrated on noisy small-λ directions) SD_jk 0.086 vs true 0.058 and 0.0245 vs 0.0170 — overstated ~1.45× in SD (≈2× in variance).

S-D3 (STRUCTURAL; R-H2a, R-H1, R-H6(c)) — the noise correction as specified is not the error of the contrast, and it is biased toward "5W ahead". The fix I asked for in rev 2.3 (S-D1 fix "½·a·SD(ĝ)² per arm"; F-E1 "correct z′ by the expected noise-cost difference (known sign)") was incomplete — my error, carried into this revision:
  (1) ½a·δg² is the cost of a gain error only for an arm whose target is the Φ₁ minimiser g† = b/a. With D(g) = D(0) + bg − ½ag², an arm at target g_X ≠ g† has D(g_X) − D(ĝ_X) = −a(g† − g_X)·δg + ½a·δg². A2 (pooled, g_I ≠ g†) carries a FIRST-order term in δg. Its mean is a(g† − g_I)·bias(ĝ), O(SD²) with either sign (so "always raises an arm's loss, known sign", L7, is false for A2); its spread a|g† − g_I|·SD(ĝ_A2) is first order.
  (2) ĝ is computed once per state from D, so δg is common to all 64 × 1024 units: its realised effect is not in SE(z′) (E12 (b) sees batch/sequence spread only) and not in Var_jk of the estimated correction (that is the estimate's own noise, not the realised draw's). Toy (diag G̃ = G, 200 directions, flat reading noise, 8 × 128 groups; $SCRATCH/hn_logs/held/masters/theory5/D4_24_check/check24.py md5 1fe08d74…, output check24_out.txt md5 d0b776d8…): at noise share 0.11, SD of the realised (shift_A3 − shift_A2) = 0.054 vs the contract's correction SD ≈ |cost diff|·√(2/7) = 0.015; predicted a|g† − g_I|·SD(ĝ_A2) = 0.050 (it is the dominant term); at share 0.03, 0.026 vs 0.0012.
  (3) The correction's size is biased high: contract cost diff 0.0286 vs the true mean shift difference 0.0131 (share 0.11); 0.0022 vs 0.00085 (share 0.03) — from (1)'s missing term and A3's overstated jackknife SD. z′_c = z′ + (cost_A3 − cost_A2) therefore favours A3, i.e. the stage-2 side.
  Fix (law-free, no new run cost, same 8-group saves): for each arm evaluate the per-tensor Φ₁ decrease D_X at each leave-one-out gain ĝ_X(−j) (a and b already computed at fixed c*, rev 2.2 L23); correct z′ by the delete-one jackknife bias of (D_A3 − D_A2) and set SE_c² = SE(z′)² + Var_jk(D_A3 − D_A2) (the jackknife of the difference itself: carries the first-order term, both arms and their covariance). Toy: jackknife SD of D_A3 − D_A2 = 0.067 vs true 0.054 (share 0.11, conservative), 0.0263 vs 0.0259 (share 0.03). Print a_X, b_X, g†, ĝ_X per tensor; label the correction [first order in SD; Φ₁ truncation]. Remove "known sign" (L7). XNOISE-DOMINATED then compares SD_jk(D_A3 − D_A2) with SE(z′).
WORDING: W-D4 a_X is the same for both arms (same G̃, same c*): Φ₁'s curvature in g does not depend on the target — say so (L20). W-D5 Var_jk "from the same jackknife" (L7, L20): name it as the delete-one jackknife of the difference (covariance included), not the 2/7 + κ_g/8 moment form, which is printed only. W-D6 L12 "the 5W arm's expected Φ₁ excess is never above the pooled arm's" holds at the exact oracle targets; with estimated targets it is the jackknife-corrected statement.
R-H0a: PARTLY_ANSWERED (as rev 2.2/2.3: targets computed; the size of the 5W difference on the real loss not decided).
Row: R-H0 PASS; R-H00 PASS (decision, 20% precision, effort small with reason, stop); R-H1 FAIL (S-D3(1): correction is not the arm's noise effect for A2); R-H1b N/A (code_r24 not staged; trace items: group saves + md5s, tr(ΠG̃⁺Ĉ), tr(G̃⁺GG̃⁺Ĉ), leave-one-out targets, D_X at ĝ_X(−j), jackknife of the difference); R-H2 PASS; R-H2a FAIL (S-D3(2): SE_c omits the realised common-mode term, the dominant one); R-H3 PASS (order 1 in g, first order in SD labelled); R-H6 FAIL (S-D3(3): the correction is biased toward the stage-2 side; "known sign" underived); R-H7 PASS (S-D2 hold; T6BIAS CE closed, MSE test open, not read here); R-H8 PASS (numeric predictions, cost); R-H11 PASS (1 seed, preliminary); R-H14 PASS (new findings each round).
Theory prediction (tm5, facts-based): with the realised common-mode term in SE_c, late states read indeterminate at ≥ 2 of 3 (60%); outcome undecided 60%, "5W ≈ pooled" 25%, stage-2 case ≤ 10%; k=150 unweighted share 0.11 ± 0.04 (80%, unchanged); the A2 linear term exceeds |cost_A3 − cost_A2| at ≥ 2 of 3 late states (65%).
R-H0a: PARTLY_ANSWERED
SIGN gate=D4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=50d35c88a9129cbb3b28d9fc045ae718 items=R-H0a
ROW: FAIL
SIGN gate=D4 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=50d35c88a9129cbb3b28d9fc045ae718 items=R-H1,R-H2a,R-H6

## Round on rev 2.5 (7f2425ab), theory_admin:tm5 fork, delta (S-D3)
RULES_AT: 6c6bc7d HEAD: c593f06 FRAME_DIFF: read (CHARTER/SWARM_SETUP: WHY-OPEN+TEST, proposer, closed-admin rules; nothing changes this row's items)
RULINGS: L23 "No distributional form (no Gaussian) is assumed" — obeyed (delete-one jackknife, law-free; Gaussian 0.53 gone). L21 "no partial sum is a result" — Φ₁ correction labelled [truncation: Φ₁, first order in SD]. L191 — one-step only; obeyed.
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-11-30_1842_active-admin_D4-5W-gain-on-SOAP-rev2.5.md | the correction's sign is not assumed
- R-H0p (whole rev 2.5): PASS. Outcomes are one-step Φ₁/real-loss contrasts at replayed states, facts-based beyond Φ₁; stage 2 held for BESTGAIN; no theory object as an option; no Gaussian.
- S-D3: RESOLVED. L7: z'_c = z' − bias_jk(D_A3 − D_A2), SE_c² = SE(z')² + Var_jk(D_A3 − D_A2); L20: delete-one over the 8 groups, leave-one-out gains recomputed per arm per group, bias_jk = 7·(mean_j Δ(−j) − Δ), Var_jk = (7/8)Σ_j(Δ(−j) − mean)² — the standard delete-one forms; sign right (Δ = D_A3 − D_A2 = loss_A2 − loss_A3, same orientation as z'; bias = E[Δ̂] − Δ is subtracted). "Known sign" removed. Independence of the two SE terms: z' units are on set A (seed 31021, 64 batches), the jackknife groups are on D (c*, x̂ read on D, L8) — disjoint data, so adding variances is right (no covariance term).
- Toy check of the combined test (theory5/D4_25_check/check25.py md5 a5d1f72c…, output check25_out.txt md5 102a77f6…; not a bench fact): P(|z'_c − target| > 2 SE_c) = 0.040–0.070 over noise shares 0.05/0.11/0.25 and SE_A/SD(Δ) = 0.25/1/4, against 0.046 nominal; the uncorrected z' with SE_A only reaches 0.62 when the gain draw dominates. The 0.07 cases are where Var_jk (7 dof) dominates SE_c.
- WORDING (non-blocking): W-D7 — when XNOISE-DOMINATED (SD_jk(Δ) > SE(z')), read the state at t₇ = 2.36 (or a Satterthwaite dof for SE_c) instead of 2, which brings the toy's 0.07 back to nominal; otherwise label those states' rate "≈ 0.07 at 2 SE_c". W-D4–W-D6 present (L12, L8, L20).
- Rest of the row unchanged from rev 2.4 (D4_theory.md): R-H1, R-H1b (code trace owed on the changed lines, L36), R-H2, R-H2a, R-H3, R-H6, R-H7 (stage 2 held, BESTGAIN), R-H8 (predictions as my rev-2.4 row), R-H11 (1 seed CE, preliminary), R-H14: PASS.
R-H0a: PARTLY_ANSWERED
SIGN gate=D4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=7f2425ab1416f160ac78f567f01c947a items=R-H0a
ROW: PASS
SIGN gate=D4 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=7f2425ab1416f160ac78f567f01c947a items=R-H0p,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Scoring of d4_repro_ce (tm5, 2026-11-30)
Log $SCRATCH/hn_logs/node/d4_repro_ce.log (.done: exit=0), lane check d4_repro_ce_repro.log (REPRO OK 1.3642 on login03). Prediction: contract rev 2.2 (2c432af8, the revision that ran) RUN PLAN L35: replay with saves; pass `REPRO OK` (pinned values); stop on mismatch. Code d4_onestep.py adc97393… (my traced version), soap.py d90c23e2 (published, pinned); PINS OK; held-out at k=150 3.050064564 and k=500 2.550559759 equal F1c's logged/pinned values ("same"), θ and d_SOAP pins max |diff| 0 at k=150, 500; states k=150/300/500/550 saved with manifest md5s; PROVENANCE UNCHANGED (doc-only commits since start: 4). The printed "SOAP's call rebuilt from the saved state, rel 2.83e-06 … 2.62e-05" is the rebuilt-call consistency print, not the pin; the pins (θ, d_SOAP, held-out) are exact. The F1c reference here is the same run's trajectory replayed (D4 replays F1c seed 5), so the s5c wrong-reference issue does not apply.
SCORED: d4_repro_ce | pass REPRO OK on the pinned values (contract rev 2.2 RUN PLAN L35) | D4 REPRO OK, exit 0; PINS OK; held-out k=150 3.050064564, k=500 2.550559759 = pinned; θ/d_SOAP max |diff| 0; states 150/300/500/550 saved; provenance unchanged; log $SCRATCH/hn_logs/node/d4_repro_ce.log | held | reproduction passed as predicted

## code_r25: five theory decisions and the R-H1b trace (theory_admin:tm5, expert fork theory2, 2026-12-01)
RULES_AT: 100f12d HEAD: 8fda229 FRAME_DIFF: none
Read: contract rev 2.5 bs_optimizer/active/inbox/2026-11-30_1842_active-admin_D4-5W-gain-on-SOAP-rev2.5.md (md5 7f2425ab1416f160ac78f567f01c947a verified; INDEX has no rev 2.5 row, see gaps); D4_active.md (consolidation, CARRY-TO-RUN-NOTE), D4_code.md, this note; staged $SCRATCH/hn_logs/held/D4/code_r25/ (README, RUN.md, smoke_stdout.txt, diffs): d4_onestep.py 3f8cd3375381e0c8e8b901fc887dfeef and run_d4.sh ca1cc91a9ee08047c71048c952299c8f, both md5-verified against MD5SUMS; TF32POOL_code.md; S5COMMON_theory.md TF32 judgement; BGPRIOR rev 4 / BGKSTEP rev 1 rules. Line numbers below are the staged d4_onestep.py unless marked.
RULINGS: L21 "no partial sum is a result" — Φ₁ (order 1) and first order in SD stay labelled truncations: obeyed. L23 "No distributional form (no Gaussian) is assumed." — the jackknife is law-free; the t₇ = 2.36 record is a normal-units reading, kept a record (decision 4): obeyed. L191 "Anything about more than one step or about the final loss." — one step at replayed states: obeyed.
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | This decouples to (a) when W is block-diagonal [truncation: cross-tensor blocks dropped, when a block-diagonal stand-in is used].

### The five points
1. D_X per-tensor-summed vs coupled. DECIDED: the rule reads the COUPLED form; the per-tensor sum is a labelled record. Reason: the Φ₁ decrease of a step whose per-tensor gains are g is c*·gᵀn − ½c*²·gᵀMg with M's cross-tensor blocks kept (MEMORY_GAIN §10.2(c), §10.3(b); the expected-excess print exp_excess L1007ff already uses gᵀM_full g). The per-tensor sum Σ_i[b_i g_i − ½a_i g_i²], a_i = c*²M_ii (L790–791), is §10.2(c)'s block-diagonal truncation (QUOTE above). A3's coupled gain (L993, solve M g = n) is the stationary point of the coupled form, not of the per-tensor sum, so under the sum A3 also carries S-D3's first-order term −a(g† − g)δg, and bias_jk and Var_jk are taken of the wrong function. The "per-tensor" wording entered with my own rev-2.4 S-D3 fix text ("the per-tensor Φ₁ decrease D_X"), checked only on a single-block toy (check24/check25): my escape, carried into the contract. Whether the two forms differ materially at the saved states cannot be known before the GPU run; both are printed (L812–813), and the rule reads the coupled one whichever is larger. W-D4 still holds: the curvature c*²M is the same matrix for both arms.
2. Non-PD noise-corrected M. DECIDED: "not applicable" is right for the A3 ≤ A2 check, but the state's rule reading is a failed reading and must not count. A3 ≤ A2 is exact for the convex quadratic: the coupled solution minimises the expected excess only when M is positive definite (with n in its range), so where M is not PD the check is void (L1229 skips it, correctly). But the true M = blocks of tr(G̃⁺GG̃⁺S), S = P + Σ ⪰ 0, is PSD by construction; M̂ = Q_P − Q_C + Q_Σ (L982, L991) fails PD only if the noise correction Q_C exceeds Q_P + Q_Σ along some tensor-block direction. Expected size: Ĉ estimates the covariance of the 1024-sequence mean on D, Σ̂ that of one 32-sequence reading, so tr Q_C ≈ (32/1024)·tr Q_Σ ≈ 0.03·tr Q_Σ (Theorem 11 / E1 scaling, law-free), and Q_Σ from 64 readings is PD in the nT = 20 block space. A non-PD M̂ at a real state is therefore far outside its expected range (a code or arithmetic fault, or a reading that is not what it claims): A3's gain is then a saddle point and z'_c's correction a jackknife of an unbounded quadratic. Rule: such a state reads "indeterminate (M with P̂_c not positive definite)", stays in the 3 late states, counts for no side, and prints a column-0 INVESTIGATE line naming M's smallest eigenvalue, tr Q_C and tr Q_Σ; the script finishes the other states (no exit), so the data are complete and the gate holds the result until INVESTIGATED. Not exclusion (that would let 2 of 2 decide), not an immediate stop (that loses the other states). A per-tensor tr P̂_c < 0 (low-signal tensor, Ĉ's trace above |x̃_i|²) is NOT an anomaly: it is the unbiased estimate of a near-zero signal; it stays a printed record (gains unclipped, contract rev 2.2 L22).
3. Cost +7.5%. The contract's L31 "add < 1% (no new gradients or Gram products)" is false: code_r25 adds 8 tangents G̃⁺e_j to the forward-mode pass (K = 2 + 64 + 8 = 74 instead of 66 in per_tensor_grams L611ff, +12% of that part) and the GE/XE Grams (L626–629). Worker's total ≈ 4.8e5 F ≈ 7.2e13 flops (an estimate; the run prints FLOPS). Effect on decisions: none. D4 is a one-step oracle measurement; it reads no per-flop quantity from its own cost (the per-flop argument is DSCOUT L21's 1.55–1.8× for a predictable estimator, a property of the design, and PERFLOP's model is unchanged); the cost class stays small and the label stays < 1 h (RUN.md: 12–17 min estimate, 60-min timeout). Contract text (WORDING, a number restated from its source): L31 "≈ 4.44e5 F ≈ 6.7e13 flops (rev 2.2's count); … add < 1% (no new gradients or Gram products); cost unchanged from rev 2.4" → "≈ 4.8e5 F ≈ 7.2e13 flops (estimate): rev 2.2's 4.44e5 F plus ≈ 7.5% for the 8 group tangents G̃⁺e_j in the forward-mode Gram pass (+12% of that pass) and their Grams with x̃ and each other; the leave-one-out targets and D_X(−j) are scalar arithmetic; the run prints its FLOPS line".
4. 2 SE_c vs t₇. DECIDED: the rule theory signs is 2 SE_c, as written. E12 (e): the factor is a per-state convention the contract states, labelled, with no probability claimed (BEST_STEP L23); a t-quantile is a normal-units reading, and SE_c is not a 7-dof quantity anyway (SE(z')² has 63/1023 dof, Var_jk 7; their mix has a Satterthwaite dof between). Same convention as BGPRIOR rev 4 (L17, L88: 2 SE with 7 batch dof stated) and BGKSTEP rev 1 (L11, L31: 2 SE at 7 and 3 batch dof). My W-D7 stays what it was, WORDING: the t₇ side is a printed record (L153, L1184, L1192), and XNOISE-DOMINATED states carry the label "2-SE convention; toy false-side rate ≈ 0.07 here" (printed at L1192). The CARRY-TO-RUN-NOTE item W-D7 is discharged as "record only".
5. Exit 6 for both script failure and GPU-busy refusal. No theory consequence for the rule, one for scoring: a GPU-busy refusal (wrap_common.sh L80, before wc_begin) writes no $YOUT and no $YOUT.log and prints "ABORT: GPU … busy" only to the lane log, while a script failure leaves $YOUT.log with its INVESTIGATE/NONFINITE line. The two are told apart by those files, not by the exit code. A refusal is no measurement: it is not scored against any prediction (no "missed"), it gets a one-line record "refused before start (GPU busy), rerun the same RUN line", and it needs no R-H2b. The RUN NOTE must say so (WORDING). The automatic SCORED/MISS-ROUTED lines for runs with no result (CHARTER L421) would otherwise write "missed": see gap G2.

### R-H1b trace (contract rev 2.5 readout → staged code)
- Method 1, x on 8 groups: L888 group gradients on D in index order (8 × 128), L890 x = mean_j x_j, L893 e_j = x_j − x, L898 save x_groups_k<k>.pt with md5 into results.json before any stop of the state. AGREES (contract L18, L21).
- Method 2, P̂_c: L960 tr Ĉ per tensor (1/56 via NN = 8·7), L961 tr(ΠG̃⁺Ĉ) with Πe_j = e_j, L963 tr P̂_c = |x̃_i|² − tr Ĉ_i (A1/A2), L981–982 Q_C and Q_P = Q_P,raw − Q_C (A3 denominator), L990 n = n_raw − tr(ΠG̃⁺Ĉ) (A3 numerator), L991 M = Q_P + Q_Σ. Πe_j = e_j re-derived: e_j is a difference of mean CE gradients on rows of D, Ψ_Dᵀr/N with r = softmax − onehot summing to zero over classes at each position, so r ∈ range(H_D) and Ψ_Dᵀr ∈ range(Ψ_DᵀH_D) = range(G_D) [exact]; the smoke's ‖(I−Π)e_j‖/‖e_j‖ ≤ 5.6e-7 agrees. AGREES (contract L19, MEMORY_GAIN §10.3(b): target tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S)).
- Method 3, leave-one-out targets: L797 tr P_raw(−j) = |x̃ − e_j/7|² (x(−j) = x − e_j/7, exact), L798 Ĉ(−j) from deviations e_l + e_j/7 with 1/(7·6), L801 n(−j) = (Πx̃ − e_j/7)·G̃⁺(x̃ − e_j/7) − tr(ΠG̃⁺Ĉ(−j)), L803–804 Q_P(−j), Q_C(−j) by linearity of J in the tangent, then a3_gain(Q_P(−j) − Q_C(−j) + Q_Σ, n(−j))/c*; Σ̂ (full) and c* fixed. Re-derived term by term: AGREES. Jackknife forms L811: bias_jk = 7(mean − full), Var_jk = (7/8)Σ(·)²: AGREES (contract L20).
- D_X: L790–791 Dsum (per-tensor) and L792 Dcoup (coupled); L812–813 both jackknifed; L843 "Delta" = the per-tensor sum. MISMATCH with decision 1 (the contract text matches the code; both must change): must M1.
- Rule: L1171 z' per unit (LA2 − LA3) − 0.2(L0 − LA2) on A (contract L7); L1177–1181 z'_c = z' − bias_jk, SE_c² = SE(z')² + Var_jk (A and D disjoint, no covariance: agrees with my rev-2.5 round); L1182 XNOISE flag; L1183 side at RULE_K = 2 (L148); L1186 side only if A2's decrease is resolved (E12 (d)); L1404–1440 per-state rows, k = 150 reported, ≥ 2 of 3 counting. AGREES apart from M1 (reads "Delta") and M2 (non-PD states counted).
- TEST: noise_test L738–776, sizes 128/256/512 from 8/4/2 means with dof 7/3/1 and effective dof (r−1)(tr Ĉ_m)²/tr(Ĉ_m²); |D| = 1024 not estimated; shares L766–767. AGREES (contract L25, km3 W11).
- A3 ≤ A2 exact check: L1229, enforced only where M is PD: right as a code check (decision 2); the state's rule reading still needs M2.
- TF32 by phase: replay (cmd_replay, separate process): torch defaults, TF32 on, F20's path, L329 pool = make_pool at the default, flags logged (L383–385), pool hashes saved (L400–402) — matches the trajectory the states come from (d4_repro_ce.log L39/L41, TF32POOL table: NOT AFFECTED). Onestep: L1348 cuda.matmul.allow_tf32 = False for the process; D, A and the 64 batches drawn inside tf32_off with the flags logged (L1349–1364; KG2's off convention, as F18–F20 and D3); every product in float64 (TF32 acts only on float32 matmul), cudnn untouched and inert (no cudnn op in ys.fwd). Overlap check against the replay's own saved pool hashes (L1367) — the pattern TF32POOL M3 asks for. States loaded only after the manifest md5 check (L1339), and the wrapper pins repro_r22/results.json 4b6c066e (run_d4.sh L27, L70). AGREES.
- Pool md5 (TF32POOL M2, the code auditor's follow-up #10): code_r25 does NOT have it. D4's replay builds its pool at the default with no `POOL MD5 MISMATCH` assertion (L329). For this RUN line it is not needed: rev 2.5 runs no replay (it reuses repro_r22, whose pins θ, d_SOAP and held-out were bitwise at TF32 on), and the onestep stage reads saved, md5-pinned states. It stays OWED for any future D4 replay (repro stage or a new state set): gap G3.

### Verdict
R-H1b trace: FAIL, two musts (code, staged copy), both following contract changes:
- M1 (d4_onestep.py L843, L1177, L1182): the rule's Δ, bias_jk, Var_jk and the XNOISE comparison read the coupled jackknife (L813, Dc); the per-tensor one (L812, Ds) becomes the printed record ("Delta_pertensor_record"). The per-tensor a, b, g† print (L855ff) stays, labelled "[block-diagonal record; the rule reads the coupled form]".
- M2 (L1080, L1186, L1413–1420): where M_full's smallest eigenvalue ≤ 0, set the state's side to "indeterminate (M with P̂_c not positive definite)", count it for no side, keep it among the 3 late states, and print a column-0 line "INVESTIGATE k=<k>: M with P̂_c not positive definite (min eig …, tr Q_C …, tr Q_Σ …); state indeterminate" without exiting; the smoke keeps its tiny-model non-PD case as the negative test of this path.
Contract changes needed (exact text; for the active proposer):
- STRUCTURAL (estimator in the decision rule; area theory): L7 "with D_X the per-tensor-summed Φ₁ decrease of arm X at its gain (Method 3)" → "with D_X = c*·gᵀn − ½c*²·gᵀMg the Φ₁ decrease of arm X at its gains g, M's cross-tensor blocks kept (MEMORY_GAIN §10.2(c), §10.3(b); A3's coupled target is its stationary point)"; L20 "D_X(−j) = Σ_tensors D(ĝ_X(−j)) with a, b the per-tensor Φ₁ coefficients at fixed c* already computed (rev 2.2 L23)" → "D_X(−j) = c*·ĝ_X(−j)ᵀn − ½c*²·ĝ_X(−j)ᵀMĝ_X(−j) with n, M at fixed c* (full data, already computed); the per-tensor sum (cross-tensor blocks dropped) is printed as a record".
- STRUCTURAL (decision rule; area theory, active): add to L7 after "else indeterminate.": "A state where M with P̂_c is not positive definite reads indeterminate and prints INVESTIGATE (the corrected M is PSD in expectation, with tr Q_C ≈ (|B|/|D|)·tr Q_Σ, so a non-PD M is a failed reading, not a result); the run continues to the other states."
- WORDING: L31 cost as decision 3; RUN NOTE: exit 6 with "ABORT: GPU … busy" and no $YOUT.log = refused, not scored (decision 5); W-D7 discharged as record only (decision 4).
The contract's own text carries the per-tensor form, so my row PASS on 7f2425ab (above) no longer stands for R-H1 either: the decision rule's D_X is not the object the theory names. Signed below.
Theory admin's prediction (written before any GPU run; fact-based where marked): M with P̂_c positive definite at all 4 states (95%), tr Q_C/tr Q_Σ in 0.015–0.06 (80%; |B|/|D| = 0.031 law-free scaling, weighted traces); coupled and per-tensor bias_jk agree within SD_jk(Δ) at ≥ 3 of 4 states (60%, fact-based: the cross-tensor blocks of G̃⁺GG̃⁺ under SOAP's per-tensor basis are not measured); the outcome predictions of my rev-2.4/2.5 row are unchanged (undecided 60%, "5W ≈ pooled" 25%, stage-2 case ≤ 10%).

### Gaps seen and not closed here (owner 2026-12-01: each must be followed up)
- G1: the size of the coupled vs per-tensor difference at real states — answered only by the GPU run, which prints both (no new task; read at scoring).
- G2: the automatic score lines for runs with no result (CHARTER L421, node/after_run) cannot tell a GPU-busy refusal from a failed run; they would write "missed". To the code auditor / active (MACHINERY, with DEBTROUTE): add a refusal class keyed on "ABORT: GPU … busy" and no $YOUT.log.
- G3: D4's replay has no pool-md5 assertion (TF32POOL M2, follow-up #10). Owed before any future D4 replay; not owed for d4_onestep_ce_r25. To active (track in INDEX/ASSIGNMENTS) and code.
- G4: my own S-D3 text introduced the per-tensor D_X (an escape on the theory row, missed by my rev-2.5 PASS and by the single-block toy): for the coordinator, a calibration case for the theory role (CHARTER L433).
- G5: W-F2 — the new mathematics (Ĉ unbiasedness; the gain-error decomposition D(g_X) − D(ĝ_X) = −a(g† − g_X)δg + ½aδg², in the coupled form; Πe_j = e_j for CE gradients) is not in theory/. I ask for it now: the active worker files it to theory/inbox; I merge after an independent check.
- G6: INDEX.md has no row for D4 rev 2.3, 2.4 or 2.5 (L194–195 stop at rev 2.2): active housekeeping.
- G7 (record): Satterthwaite dof of SE_c is not printed; worth printing beside the t₇ record (WORDING, code).
ROW: FAIL
SIGN gate=D4 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=7f2425ab1416f160ac78f567f01c947a items=R-H1,R-H1b
LINE-REF CORRECTION (same fork, wording only; verdicts unchanged): in the section above, per_tensor_grams is L586 (tangent stack L598), the GE/XE Grams are L625–L626, the per-tensor a, b, g† print is L848 and exp_excess is L1006 (not "L611ff", "L626–629", "L855ff", "L1007ff").
FOLLOW-UP: FU-8acd9d12ce -> contract bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md

## Round: D4 rev 2.7 (md5 678a98daf381c894bacf5b4fd480e9d6) — theory expert fork (job 20261213-232335_D4_audit_34ac), 2026-12-13
RULES_AT: afd90ff (job HEAD). No theory row exists on rev 2.6 or 2.7; my last row (on rev 2.5) was FAIL (musts M1, M2).
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md (L1–L39 as at 796df37; L41–L46 "Run specs" added by 0d7947c).
No gate signature lines are written here: the verdict goes to code in the job's record block.

RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: order 1 is a labelled truncation; the 20% is a decision precision.
- L22 "the kernel is the one at the end of the step." — obeyed as a labelled truncation (kernel at θ).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: delete-one jackknife; one scalar gain per tensor, labelled a design choice.
- L189 "The per-mode form of the expected residual for cross-entropy." — obeyed: no per-mode claim.
- L191 "Anything about more than one step or about the final loss." — obeyed: one step at replayed states.
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.

### R-H0p (whole contract): PASS
The options are one-step, common-scale contrasts of two labelled stand-in gains on the real loss. A3 is the target of THEORY.md Theorem 4.9(5) [order 1, R dropped, kernel at θ, one gain per tensor], labelled a design choice; A2 is the pooled target (Theorem 4.6). Neither is called the best step; stage 2 stays held. A non-PD corrected M counts for no side. No bar, no R question, no multi-step claim.

### S-D4 (STRUCTURAL, must; R-H1, R-H2a): D_X is not the Φ₁ decrease of the arm at the replayed state
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | D_X = c*·gᵀn − ½c*²·gᵀMg the Φ₁ decrease of arm X at its gains g
- The arms step d = −c*·G̃⁺(m⁻ + D(g)ν_b) (A = G̃⁺, ν = x̃ + ξ, x = m⁻ + x̃). Averaged over the batch noise ξ, the g-dependent part of −Φ₁(d) at the state's x is c*·gᵀ(n + h) − ½c*²·gᵀMg, with n_i = (Πx̃)_i·(Ax̃)_i and h_i = (Ax̃)_i·(Πm⁻)_i − c*·Σ_j (Ax̃)_iᵀ G_ij (Am⁻)_j [exact for Φ₁].
- The contract's D_X drops h. h vanishes in Theorem 4.9(5)'s expectation over the law of x̃ (mean zero given the past). It does not vanish at the one realised x̃ of a replayed state, which is what z' is measured at. My rev-2 R-H1b trace above records this term ("§10.3(b) drops by E x̃ = 0").
- Consequence. bias_jk and Var_jk perturb the gains inside the wrong function. A3's gain maximises D_X, so its first-order gain noise cancels in D_X while the realised decrease keeps c*·hᵀδg; A2's first-order term is (n + h − c*Mg)·c*δg, not (n − c*Mg)·c*δg. SE_c then omits part of the common-mode draw that L7 says it carries, in either direction, and a state can count "ahead" or "not ahead" on gain noise. L12's "A3's expected excess is never above A2's" is a statement over the law, not about this state.
- Size: not known. ‖m⁻‖/‖x̃‖ = 0.42 at k=150 (onestep_r22), and c*·GG̃⁺ ≠ Π for SOAP's operator, so h is not small a priori.
- This is my own escape: the form came from my rev-2.4 S-D3 fix text and passed my rev-2.5 round; the toy that checked it had no prior mean m⁻.
- Fix, no new gradient cost. In L7 and L20: D_X = c*·gᵀ(n + h) − ½c*²·gᵀMg, "the g-dependent part of the arm's Φ₁ decrease at this state"; in D_X(−j) recompute h with x̃ replaced by x̃ − e_j/7 (h is linear in x̃, so it needs no noise correction). The gains stay as written (A3 stays Theorem 4.9(5)'s target). Πm⁻ is already in the code (d4_onestep.py L1033, staged r26); the Am⁻–Ax̃ Gram is in G0 (groups 0 and 1); the Am⁻–Ae_j products come from the same tangent pass. Print h per tensor, D_X with and without h, and as a record the gain solving c*·Mg = n + h. r26b is owed anyway (floor, contract pin), so the fix lands in that code round.

### Row
- R-H0 PASS: Needed? block present and answers the three.
- R-H0a PARTLY_ANSWERED: the two targets are computed; the size of their difference on the real loss is not decided by the theory.
- R-H00 PASS: decision, 20% precision, effort small, stop. The stage-2 hold makes the result conditional, not useless.
- R-H1 FAIL (S-D4). M1 (coupled form) and M2 (non-PD state indeterminate) are adopted in L7, L20, L38–L39 as I asked.
- R-H1b, staged r26 code (50a19ddd, not installed): M1 agrees (L843–L844 jackknife both forms; the rule reads the coupled one, L1211); M2 agrees (L1221–L1231, column-0 INVESTIGATE, no exit). The code prints "P^_c" for line 2a's "P̂_c": confirmed, same marker. The floor item and the pin are owed in r26b (STATE.txt), so e12_resolve is not traced here.
- R-H2 PASS: ρ̂ is a rough labelled estimate.
- R-H2a FAIL (S-D4: SE_c's error against the 2-SE reading). The floor wording agrees with THEORY.md §8(d).
- R-H2b PASS: d4_repro_ce and d4_onestep_ce are scored and the miss routed; no r26 run exists.
- R-H3 PASS: order 1, R dropped, kernel at θ, scalar per tensor, first order in SD, labelled.
- R-H6 PASS: cites the statements (now THEORY.md Theorems 4.6, 4.9, §8; the old file names are stale, wording) and facts; constants disclosed.
- R-H7 PASS: no open result bears on a fixed-operator, common-scale contrast beyond the held stage-2 branch.
- R-H8 PASS: predictions are numbers, cost stated.
- R-H11 PASS: 1 seed, CE, preliminary.
- R-H14 PASS: each version since 2.5 answers a new finding.

### Prediction (before any r26 run)
- Unchanged from my earlier rows: M positive definite at all 4 states (95%); tr Q_C/tr Q_Σ in 0.015–0.06 (80%); late-state outcome undecided (60%), "5W ≈ pooled" (25%), stage-2 case (≤ 10%).
- New, fact-based: |Σ_i h_i| > 0.2·|Σ_i n_i| at k=150 (60%), from ‖m⁻‖/‖x̃‖ = 0.42 and cos(m⁻, x) = −0.12 (1 seed, one state).

Wording, non-blocking: L7's "not ahead" also covers A3 worse than A2, so "5W ≈ pooled" should read "5W not ahead by 20%".

## Round: D4 rev 2.7 as issued (md5 16eac95a336563bb5079b39b963d66e2) — theory expert fork (job 20261213-204308_D4_audit_9229)
RULES_AT: 3db1f43 (job HEAD at issue).
Audited text: the contract as at 796df37. The working file is now 678a98da (0d7947c adds "Run specs", L41–L46; L1–L39 unchanged). My row on 678a98da (job 232335_D4_audit_34ac, above) read the same mathematics; this row covers 16eac95a only. No gate signature line is written: the verdict goes in the job's record.

RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: order 1 is a labelled truncation; the 20% is a decision precision.
- L22 "the kernel is the one at the end of the step." — kernel at θ, labelled.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: delete-one jackknife; one gain per tensor, a design choice.
- L189 "The per-mode form of the expected residual for cross-entropy." — no per-mode claim.
- L191 "Anything about more than one step or about the final loss." — one step at replayed states.
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | D_X = c*·gᵀn − ½c*²·gᵀMg the Φ₁ decrease of arm X at its gains g

### S-D4 (structural, must; R-H1, R-H2a)
- The decision rule's D_X (L7, L20) is not the g-dependent part of the arm's Φ₁ decrease at the replayed state. theory/THEORY.md Theorem 4.13 gives the linear term as c·gᵀr with r_i = n_i + h_i, h_i = (G̃⁺x̃)_i·(Πm⁻ − c·GG̃⁺m⁻)_i, Π = GG⁺. The contract keeps n_i only.
- h is zero in expectation over the law of x̃ (the step used by Theorem 4.9(5)), not at the one x̃ of a replayed state, where z' is measured.
- So bias_jk and Var_jk differentiate the wrong function: A3's first-order gain noise cancels in D_X while the realised decrease keeps c*·hᵀδg. SE_c omits part of the common-mode draw, in either direction, and a state can count "ahead" or "not ahead" on gain noise. Size not known: ‖m⁻‖/‖x̃‖ = 0.42 at k=150 (onestep_r22).
- Own escape: the form came from my rev-2.4 fix text.
- Fix, no new gradient cost: D_X = c*·gᵀ(n + h) − ½c*²·gᵀMg in L7 and L20, h recomputed leave-one-out (linear in x̃); gains unchanged; print D_X with and without h.

### Row
- R-H0 pass (Needed? block present, three answers). R-H0p pass: one-step, common-scale contrasts of two labelled stand-in gains; no bar, no multi-step claim. R-H0a partly answered: the size of the difference on the real loss is not decided by the theory.
- R-H00 pass: decision, 20% precision, effort small, stop.
- R-H1 and R-H2a FAIL (S-D4). The coupled form and the non-PD state (my earlier M1, M2) are in the text.
- R-H2 pass. R-H2b pass (earlier runs scored, miss routed). R-H3 pass (order 1, R dropped, kernel at θ, first order in SD). R-H6 pass (old theory file names are stale: wording). R-H7 pass. R-H8 pass. R-H11 pass (1 seed, preliminary). R-H14 pass.

### Prediction (before any r26 run)
- M positive definite at all 4 states (95%); tr Q_C/tr Q_Σ in 0.015–0.06 (80%); late-state outcome undecided (60%), "5W ≈ pooled" (25%), stage-2 case (≤ 10%).
- Fact-based: |Σ_i h_i| > 0.2·|Σ_i n_i| at k=150 (60%).

Row verdict for 16eac95a: block (S-D4).

## Round: D4 rev 2.8 (md5 c1c77993d0fbb6e14c9ea96851dbfaef), delta on S-D4 — theory expert fork (job 20261214-003003_D4_audit_0693), 2026-12-14
RULES_AT: 7554a52 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md (md5 verified).

RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: order 1 is a labelled truncation; the 20% is a decision precision.
- L22 "the kernel is the one at the end of the step." — kernel at θ, labelled truncation.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: delete-one jackknife; one gain per tensor, a design choice.
- L189 "The per-mode form of the expected residual for cross-entropy." — no per-mode claim.
- L191 "Anything about more than one step or about the final loss." — one step at replayed states.

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | h is zero only in expectation over the law of x̃, not at one replayed state

### S-D4: RESOLVED
- L7, L20: D_X = c*·gᵀ(n + h) − ½c*²·gᵀMg; h_i = (G̃⁺x̃)_i·(Πm⁻ − c*·GG̃⁺m⁻)_i. Both agree with THEORY.md Theorem 4.13(1) term by term. L12's b = c*·(n + h) agrees with Proposition 4.14. n stays noise-corrected; h is linear in x̃ and needs no correction (for G held fixed; the R_V term of Lemma 4.12(3) stays open and is unchanged by this revision).
- CHANGES 2 (h held at its full-data value in D_X(−j)): ACCEPTED; my S-D4 text "h recomputed leave-one-out" is withdrawn. z' is scored on set A at fixed gains, so it depends on D's noise through the gains only (and c*, held). The jackknife must perturb the argument of a fixed function. Recomputing h(−j) would add the error of the estimated coefficient to Var_jk and a δg·δh covariance to bias_jk, which z' does not carry. The estimation error of the held coefficient enters bias_jk only times the gain bias, one order higher. `Delta_hloo_record` and `Delta_noh_record` are records.
- A3 ≤ A2 exact check (L7): it is a statement about the form without h (code_r26 exp_excess: gᵀM g and gᵀ n), of which the coupled gain is the minimiser. r26b must leave that check on that form; on D_X with h it is not exact and would raise a false INVESTIGATE. L12 already says A3 is not the stationary point of D_X (wording for the code round).

### Row (delta over the 16eac95a / 678a98da rounds)
- R-H0 PASS: Needed? block and Decision block present; answers right.
- R-H0p PASS: one-step, common-scale contrasts of two labelled stand-in gains; stage 2 held; no bar, no R question, no multi-step claim.
- R-H0a PARTLY_ANSWERED: the targets are computed; the size of their difference on the real loss is not decided by the theory.
- R-H00 PASS: decision, 20% precision, effort small, stop.
- R-H1 PASS (the rule's D_X is now the arm's Φ₁ decrease at the state). R-H2a PASS (SE_c carries the first-order gain noise of both arms; the error left is higher order, first-order jackknife labelled).
- R-H1b N/A at this stage: h is not yet coded (staged r26, d4_onestep.py 50a19ddd, has no h). Owed on r26b before GPU time (contract RUN PLAN L39, trace item iv), including that the A3 ≤ A2 check stays on the form without h.
- R-H2, R-H2b, R-H3, R-H6, R-H7, R-H8, R-H11, R-H14 PASS: as in the 678a98da round; CHANGES 2.8 answers a new finding (not a loop).

### Prediction (before any r26b run; unchanged)
M positive definite at all 4 states (95%); tr Q_C/tr Q_Σ in 0.015–0.06 (80%); late-state outcome undecided (60%), "5W ≈ pooled" (25%), stage-2 case (≤ 10%); |Σ_i h_i| > 0.2·|Σ_i n_i| at k=150 (60%, fact-based, 1 seed, one state).

Wording, non-blocking: the coupled maximiser M⁻¹(n + h)/c* is not among the printed records (L22 prints the per-tensor g† = b/a only); L50 still says the new mathematics is to be filed (it is in THEORY.md 4.11–4.14); "not ahead" read as "5W not ahead by 20%".

Row verdict for c1c77993: pass.

## Scoring of d4_smoke_cpu_r26 (theory expert fork, job 20261214-005400_D4_score_judgement_d4ba, 2026-12-14; HEAD 9dcdfb5)
Prediction (contract rev 2.8, md5 c1c77993d0fbb6e14c9ea96851dbfaef, RUN PLAN 1): pass `SMOKE OK` with the forced cases; a pass/stop prediction, no numeric one (tiny model, numbers not usable). Read: $SCRATCH/hn_logs/node/d4_smoke_cpu_r26.log (login05, YDEV=cpu, HEAD 20fdf34, d4_onestep.py 29675253d61b7e15155e51c75a1d9915, run_d4.sh 61c7257a88069cbadffa9dd82dca58a1). Closed-form Grams worst rel 1.04e-15 (< 1e-10), n via MINRES worst rel 0.0062 (< 0.02), h against the dense G rel <= 2.06e-16, coupled jackknife against dense rel <= 1.81e-07; non-PD M at k=10 printed one INVESTIGATE line and the run went on; INVESTIGATE/nan elsewhere only in the forced logs; exit 0, SMOKE OK. R-H1b on h is not part of this scoring and stays owed before GPU time (round on rev 2.8).
SCORED: d4_smoke_cpu_r26 | contract rev 2.8 RUN PLAN 1: SMOKE OK | SMOKE OK, rc=0 (d4_smoke_cpu_r26.log L163-L164); dense checks within bounds (L66) | held | check | code smoke on a tiny model; measures nothing

## Scoring of d4_onestep_ce_r26 (theory expert fork, job 20261214-011817_D4_score_judgement_bedd, 2026-12-14; HEAD f91aded)

Log: $SCRATCH/hn_logs/node/d4_onestep_ce_r26.log (exit 0, `D4 OK`; L below = that log); R = $SCRATCH/hn_logs/bso_D4/onestep_r26/results.json. CE, 1 seed (5), 4 states of one trajectory (3 late), preliminary. Sign: dec = loss decrease, so dec < 0 is a loss increase; D_X is Φ₁'s decrease. r_lin is a linearised estimate: A3 is inside it on 0/64, 9/64, 21/64, 43/64 steps (k = 150, 300, 500, 550; L84, L149), so its real-loss readings are "left R or unclassified".

SCORED: d4_onestep_ce_r26 | M with P̂_c positive definite at 4/4 (95%) | min eig 0.01445, 0.01315, 0.01693, 0.01648 (R L864, L10210, L19560, L28926) | held | no INVESTIGATE line
SCORED: d4_onestep_ce_r26 | tr Q_C/tr Q_Σ in 0.015–0.06 (80%) | not measured: neither trace is saved or printed when M is PD (bench/d4_onestep.py L1276–1283) | check | no value; not a hit or a miss
SCORED: d4_onestep_ce_r26 | coupled and per-tensor bias_jk within SD_jk(Δ) at ≥ 3 of 4 (60%) | differences 2.9e-4, 2.5e-4, 2.3e-4, 1.8e-4 against SD 6.3e-4, 4.8e-4, 2.1e-4, 4.0e-4: 3 of 4 (L74, L139, L204, L269) | held | the two bias values themselves differ 3–5×
SCORED: d4_onestep_ce_r26 | |Σh| > 0.2·|Σn| at k=150 (60%) | Σh/Σn = −1.212/12.02 = −0.101 (R L1192–1193); later states −0.37, −0.61, −0.69 | missed | the forecast used Euclidean ‖m⁻‖/‖x̃‖ and cos(m⁻, x); h is contracted through G̃⁺ and GG̃⁺, where those do not give its size
SCORED: d4_onestep_ce_r26 | k=150 unweighted share tr Ĉ/tr(x̃x̃ᵀ) = 0.11 ± 0.04 (80%) | 0.1058 (L52) | held |
SCORED: d4_onestep_ce_r26 | A3 numerator share above the unweighted one at ≥ 3 of 4 (60%) | 4 of 4 (0.150/0.215/0.289/0.326 against 0.106/0.170/0.243/0.301; L52, L117, L182, L247) | held |
SCORED: d4_onestep_ce_r26 | late outcome indeterminate at ≥ 2 of 3 (60%; "5W ≈ pooled" 25%, stage-2 case ≤ 10%) | 0 of 3 indeterminate; "5W ~ pooled", 3 'not ahead' (L286–292) | missed | z'_c = −0.0017, −0.0072, −0.0073 against SE_c 0.00076, 0.00046, 0.00053: far outside noise, on the negative side. "Not ahead" understates it: A3 raises the loss at k = 500, 550
SCORED: d4_onestep_ce_r26 | g*_{G̃,c*}/g*_I in [0.5, 1.5] at ≥ 2 of 3 late (55%) | 0 of 3: one-block 3.3, 8.5, 7.7; trS-weighted per-tensor 4.2, 10.5, 9.7 (L113, L178, L243); k=150 1.02 | missed | see the WHY below
SCORED: d4_onestep_ce_r26 | |A3 − A2| < 20% of A2 at ≥ 2 of 3 late (65%), stage 2 not opened (65%) | 74%, 683%, 677% of A2 (R paired, weighting_A3_minus_A2 = −0.00143, −0.00711, −0.00719); stage 2 not opened (L292) | missed | first half missed: large and negative; second half held for a different reason than forecast
SCORED: d4_onestep_ce_r26 | |A2 − A1| > 20% of A1 at ≥ 2 of 3 late (60%) | 29%, 15%, 78% (R paired, scale_A2_minus_A1): 2 of 3 | held | sign: c* lowers the decrease at k=300, raises it at k = 500, 550
SCORED: d4_onestep_ce_r26 | |A1 − A0| < 10% of A0 at ≥ 2 of 3 late (60%) | 109%, 8%, 10.5% (L146–147, L211–212, L276–277): 1 of 3 | missed | k=300 A1 gains 0.0027 against 0.0013; k=550 is at the threshold
SCORED: d4_onestep_ce_r26 | A2's decrease resolves at all 3 late states (80%) | D̄n 0.00194, 0.00104, 0.00106, each ≥ 2 crossed SE and ≥ 1e-4 (L287, L289, L291) | held |
SCORED: d4_onestep_ce_r26 | crossed SE ≥ 1.5× across-batch SE at ≥ 1 late state (50%) | k=300 z': 0.000585 against 0.000277, 2.1× (L286) | held |
SCORED: d4_onestep_ce_r26 | Φ₁'s ranking of A2 vs A3 matches the real loss at ≥ 2 of 3 late (65%) | as coded (the form without h) 0 of 3: predicted A2 − A3 > 0 means A3 better, real A2 better (L153, L218, L283) | missed | the coded comparison is the expectation form. D_X with h (below) and the batch-mean Φ₁ change (L148–149) both order them as the loss does
SCORED: d4_onestep_ce_r26 | [exact] expected Φ₁ excess A3 ≤ A2 | yes at 4/4 (L88, L153, L218, L283) | held |
SCORED: d4_onestep_ce_r26 | [exact] no non-finite loss from a step inside R | no non-finite loss; (H3) violations 0 | held | R is not certified for the A3 steps (r_lin only)
Not scored: "the A2 linear term exceeds |cost_A3 − cost_A2|" (rev 2.4 form, replaced by the jackknife of the difference before the run; not printed).

**WHY (R-H2b: target, estimator, readout, code, then path).** The misses on the gain ratio, the weighting effect, the late outcome and the Φ₁ ranking are one fact: A3's step is worse than A2's on the real loss. Observed: D_X with h, D_A3 − D_A2 = −0.0009, −0.0036, −0.0076, −0.0072 (L74, L139, L204, L269), against the paired real A3 − A2 of −0.0010, −0.0014, −0.0071, −0.0072. Without h the same quantity is +0.0095, +0.0176, +0.0147, +0.0109 (L78, L143, L208, L273), the wrong sign at all four.
- target: the named cause. The 5W gain is Theorem 4.13(2)'s maximiser, which uses E h = 0 under E x̃ = 0 given the past. At these states h is not small and has one sign (Σh/Σn −0.10 to −0.69), so M⁻¹n/c is not the maximiser of the realised 𝒟.
- estimator: n and M are noise-corrected; XNOISE-DOMINATED only at k=550, where |z'_c| is 14 SE_c. readout: the rule's coupled D_X is the right object (rev 2.8); the coded ranking line used the form without h. code: the exact A3 ≤ A2 identity holds at 4/4 and the smoke's dense check passed.
- path (not tested): the agreement in size of D_X with the real difference is an observation at steps mostly outside the r_lin estimate (k=300: −0.0036 against −0.0014), not a validation of Φ₁ there.
No theory statement is contradicted: Theorem 4.13(2) is conditional on E x̃ = 0 and 4.13(3) already says M⁻¹n/c is not the realised-state maximiser. What is open is whether SOAP's m⁻ satisfies that hypothesis. Four states of one trajectory with Σh < 0 are not independent draws, but they are the first measured sign against it.

MISS-ROUTED: d4_onestep_ce_r26 | gain ratio, weighting effect, late outcome, Φ₁ ranking: one new theory task (target): under a prior with E[x̃ | past] ≠ 0, the maximiser of E[𝒟] with a gain on m⁻ as well as on ν, whether it is predictable, and whether it accounts for Σh/Σn = −0.10 to −0.69.
MISS-ROUTED: d4_onestep_ce_r26 | |Σh| size forecast and the A1-vs-A0 forecast: no task. Both were fact-based guesses with no theory statement behind them; the quantities are now measured at four states.
Gap (record): tr Q_C and tr Q_Σ are not saved for PD states; print them at the next touch of bench/d4_onestep.py (WORDING, code).
