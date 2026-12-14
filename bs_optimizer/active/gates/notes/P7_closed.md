# P7 rev 1 (late-phase step) — closed admin c4 (closed_admin:c4), first-round audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md` (md5 37b358a953c97554664d37bf6c232550, checked). Done by the admin itself; the session's agent limit left no slot for a sub-auditor. Owner, verbatim: "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest."

RULINGS:
- L9 / L19 (the only cap is the edge of R) — OBEYED. Every direction is scaled inside 0.999·ρ̂ at both caps, and "room inside the estimate" is labelled (L7, L64, L102).
- L13 (the batch best step uses what a perfect memory could track) — the memory directions are named stand-ins (L8), OBEYED. The room reference is mislabelled; see R-H0p 2.
- L21 "No frozen-kernel statements" / L22 "the kernel is the one at the end of the step" — OBEYED. Operator reuse is a design truncation [kernel from θ_{k−L}, L a parameter] whose error is measured (L9, L70), not a theory statement. The owner's own statement points at it, so no owner question is needed.
- L23 (no distributional form; the metric is the expected loss on all the data) — OBEYED. Scores are on F; errors are bootstraps (L10, L51–55).
- L191 (§8) — OBEYED. One-step decreases and a drift rate only; the per-flop choice is labelled "a one-step decrease per step-flop; the theory decides nothing about training per flop" (L75).
- Owner decisions: cap = edge — obeyed; no bar — obeyed (L15); OH1 code not run (L16); older work — none reused.

## R-H0p (whole contract) — FAIL
1. What the options and readings claim. T, K and L are design parameters. The drift rate is measured before it is used (L37 gating), so the owner's "should be changing the slowest" is treated as a hypothesis to test, not as theory: allowed. "Room" is the room inside the root-test estimate, read only where the two caps agree within ±0.1 (L73): allowed. The 24→32 change is a spread (L55): allowed.
2. **FAIL, the reference's theory object is misnamed.** L71: "(ref) the room reference: the line optimum inside the estimate of the full-information order-1 direction −G_k⁺ g_D (F20's corner d object) [stand-in for the batch best step's room; not d*]".
   - g_D is the gradient on 1024 fresh sequences standing for the full data. Its line optimum is a stand-in for the **full-data** best step's order-1 room (BEST_STEP Theorem 10.4's case, charter §2 "the computable reference ... the full-data best step"), not for the batch best step.
   - The batch best step uses the conditional mean given what the step saw (§7, Theorem 10.1). Its room is in general smaller than full information's.
   - So "captured fraction" (L73) would be read as a fraction of the batch best step's room while it is a fraction of the full-information room.
   - Fix: relabel L71 (and L20, L102–103 where they lean on it) as "stand-in for the full-data best step's order-1 room (Theorem 10.4 case)".
3. Non-blocking wording.
   - The title (L1) and L24 ("a late-phase step that uses the slower kernel") assert the slower kernel before item 1 has measured it. Write "uses the kernel's measured drift".
   - L28 "All three are set by the drift rate": T is set by the gain drift ġ (L49), which is not a kernel quantity. Write "by the drift rates (kernel and gain)".

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** What was tried before on late steps, and how P7 differs:

| Prior work | What it did | Does P7 repeat it? |
|---|---|---|
| A5 stage 1, F16 (3 seeds) | Real-loss line optimum along SOAP's own step, uncapped grid, "membership in R not checked"; k_x 495 | No. P7 builds other directions (memory, operator reuse), capped at the estimate. |
| A5 stage 2, F17 (seeds 5, 7; seed 6 inadmissible; a5_tail.py not code-audited) | Greedy tail line optimum on fresh C, uncapped; end/floor raised by 0.0046 / 0.0057 against F1c; interpretation open | No. P7 runs no training, and F17 is cited as the reason no end-loss claim is drawn (L11, L75). |
| F3 (rate 0.02, one seed) | s_line 1.9–8 from step 505 | Cited as context (L87). |
| OH6 (closed notes item 8: F3 motivates T1 at late states) | Derivative of the gap | Not touched; P7 does not tune SOAP's settings. |
| OH1 v2 line k=2, OH1 v4 | Design line step / memory gain over training | Not run; ġ is read from v4's logs. |
| closed/ (C6, C8, C9, C10, C11) | — | Nothing on late steps. |

  Note for the knowledge admin (from my relabel list, R5 extended): F16's and F17's line optima were uncapped. Under E10 item 4, F17 measures a stand-in that may have left R. It is evidence about that oracle, not about steps of the theory's kind. P7 cites it only to avoid end-loss claims, which is consistent.
- **R-H9: N/A** (no closure). **R-H14: PASS** (new task).
- **R-H5: PASS.** Decision, Needed? and Lookups are present.
  - Spot checks against the files:
    - F2: CE edge_lin 1.41 → 0.05 at 505; MSE 59.6 → 0.04;
    - AF1: 0.03 at 505;
    - F3: s_line 1.9–8 from 505;
    - F16: k_x 495 at 3 seeds;
    - F17: seeds 5 and 7, seed 6 inadmissible;
    - s500.log:15: m 0.113636.
  - Cost arithmetic: item 1 is 4·30·96 + 20·24·96 + 20·106·32 = 1.25e5 F ≈ 1.9e13 flops (contract 1.8e13); item 2 is 14·1.1e12 + 4·7e12 ≈ 4.3e13 per state, 1.7e14 over 4 states. Both check.
  - Non-blocking: (a) item 2's (m-T) needs ġ from OH1 v4's logs (L49), which are not yet gated. State in the stop condition that (m-T) waits for them or is reported "not resolved". (b) Add OH6 to "Tried before".
- **R-H1: FAIL.** The (ref) object is not what the text says it is (R-H0p 2). The other objects are named stand-ins: (r1) is F20's corner a; I_K is P4's; the gain is MEMORY_GAIN's pooled gain; λ is the GN diagonal in SOAP's basis, used only as a drift readout, not as OH4's model.
- **R-H3: PASS.** GN on D, CE expanded to order 2 (DESIGN §3), kernel lag L, Lanczos 30 iterations and finite K are all stated with their parameters.
- **R-H4: PASS.** SOAP's step and its line optimum are side-by-side references; no per-flop verdict against an optimizer.
- **R-H11: PASS.** 1 seed, 4 states, CE, preliminary, in the fact names (L142–143).

Required fix: relabel (ref) as the full-data best step's order-1 room (Theorem 10.4 case), and adjust the readings that cite it.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | [stand-in for the batch best step's room; not d*]
QUOTE: bs_optimizer/closed/README.md | **Scope:** only the certification of the exact edge of R
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H0c
SIGN gate=P7 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 5: P7 rev 2 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 287b48e67919a63b9bce83fce6af2baf (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r5/P7.md`. I re-read L5–6, L23, L26–27, L39 and L68 myself, together with CHARTER L393 and DESIGN L78. All findings below are upheld.

RULINGS: L9/L19 OBEYED. L21/L22 ("No frozen-kernel statements"; "the kernel is the one at the end of the step"): the lagged G is labelled [stand-in: kernel lag L] (L6, L68), but see R-H0p P1–P2. L32 (BEST_STEP: K = ΨΨᵀ/n, the kernel): see R-H0p P2. L191 OBEYED. Owner decision, CHARTER L393: "with its error measured against the current kernel at each lag; that error sets L".

## Round-4 findings
All five are fixed, including the blocking (ref) relabel: L73 now names the full-data best step's order-1 room (Theorem 10.4 case).

## R-H0p (whole contract) — FAIL
- **P1. Departs from the owner's ruling on L.**
  - L23: T, K and L are each "chosen by the per-flop trade-off of measured one-step decreases".
  - L26: "At each L, the lagged operator's error against G_k is reported beside the decrease".
  - The owner's ruling (CHARTER L393): "its error measured against the current kernel at each lag; that error sets L". L6 quotes the ruling without its last clause.
  - Fix: set L from the measured error, or put the departure to the owner as an OWNER QUESTION.
- **P2. A stand-in is called the kernel.**
  - L5: "The slower kernel is the owner's expectation. Item 1 tests it".
  - L39 measures the drift of G, the Gauss–Newton matrix on D. For CE that is G = ΨᵀH_ℓΨ/n (DESIGN L78, [truncation: loss order 2]), whose drift includes the softmax Hessian H_ℓ. The kernel of BEST_STEP L32 is K = ΨΨᵀ/n.
  - Fix: add a ΨᵀΨ/n (or K) drift readout, or relabel item 1 as the drift of the CE GN stand-in, and drop "tests it".

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9: N/A.** **R-H3, R-H4, R-H11, R-H14: PASS.**
- **R-H5: PASS.** The F20 ratios, F18, s500.log:15, F2/AF1, F5/AF2, F16 and the cost (about 6.5e14) check.
  - Non-blocking: add OH1 v2's line step to Tried before; L55's edge_lin label is wrong; L15's "OH1 hold lifted by P3" is the main agent's reading, not the owner's words.
- **R-H1: FAIL.**
  - P2 above.
  - L68: "on the best memory gradient ḡ from (m)". A stand-in is called "best". The contract also does not say which memory supplies ḡ, or whether it is chosen on set A or on the scoring set F; it must be chosen on A.
- Further non-blocking notes (N1–N9) are in the sub-audit, e.g. L10 does not label G_k as the start-of-step kernel.

Required fixes: R-H0p P1 (L set by the error, or an owner question), P2 (kernel vs G), R-H1 (no "best"; name ḡ's source and selection set).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | At each L, the lagged operator's error against G_k is reported beside the decrease
QUOTE: bs_optimizer/CHARTER.md | with its error measured against the current kernel at each lag; that error sets L.
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=287b48e67919a63b9bce83fce6af2baf items=R-H0c
SIGN gate=P7 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=287b48e67919a63b9bce83fce6af2baf items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 6: P7 rev 3 (P4 merged as item 3) — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 ecec34f603af61446a84ef417b4a3f8d (checked). Read in full by the admin itself.

RULINGS:
- L9/L19 OBEYED (cap-set labels, L10).
- L21/L22 OBEYED by the owner's ruling: lag L is a labelled stand-in, and its error sets L (L7, L11).
- L32 OBEYED: the kernel's drift is read through ΨᵀΨ/n, and G is labelled the CE GN stand-in (L12, L37–38).
- L13, L23, L189, L191 OBEYED.

## Round-5 findings — all fixed
- **P1:** "L is the largest lag with e(L) < 0.2" (L19), set by the error, as charter L393 requires. The 0.2 is the disclosed ±20% precision (interim, §5.4).
- **P2:** δ_K on ΨᵀΨ beside δ_G (L37–38); "item 1 reads it" (L6).
- **R-H1:** no "best". ḡ is "the memory gradient ... with the larger decrease on A" (L62), and every choice is made on A (L56).
- Non-blocking items: OH1 v2's line step is in Tried before (L100, L171); edge_lin is labelled linearised (L96); "recorded met" (L14).

## Item 3 (from P4): P4's round-4 and round-5 findings are carried
- "Transport-valid" is gone: L86 reads "outputs-only; not the CE transport radius", and L128 reads "inside the estimate".
- The late readout's labels are preliminary (L29).
- The window spread is "not attributed to E5, whose size is open", and a per-sequence bootstrap is given for every K (L77–79).
- Facts and theory lists are complete (L159–165: AF4, F2, F3, F16, F18, DESIGN M3–M4, MEMORY_GAIN).

## R-H0p (whole contract) — PASS
- T_avg = T* has no constant, and its precision is [first order] (L22–23).
- K is set by measured decrease per flop and is labelled conditional where cap-set (L25).
- (ref) is the full-data stand-in, read as a ratio, with no bound by 1 claimed (L63–64).
- No multi-step claim (L27). No rankings.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** A5/F16/F17 tested the scale only, and F17's optima were uncapped (L99). OH6, OH1 v2's line step and OH2/OH3 are distinguished (L100–101). P4 is merged.
- **R-H9: N/A.** **R-H14: PASS** (P4 folded in on the owner's decision; new content). **R-H1, R-H3, R-H11: PASS.** **R-H4: N/A.**
- **R-H5: PASS.** Cost: item 2 is 11 × (1.2e11 + 1.65e12) + 1.8e13 + 3.6e12 ≈ 4.1e13 per state, 1.6e14 for 4 states. The total with item 1 (3.7e13) and item 3 (2e14) is about 4e14, which checks.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | **L is the largest lag with e(L) < 0.2** (the decision's ±20% precision, disclosed).
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0c
SIGN gate=P7 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Binding lines (gate v5, NOTE_FORMAT.md; G1 INSTALL.md §3), closed_admin:c4, 2026-11-30. The contract is the committed inbox copy, md5 ecec34f603af61446a84ef417b4a3f8d; the verdicts are unchanged from my last round above.
DECISION: T_avg, K and L for the late-phase design, each by its own rule
QUOTE: bs_optimizer/closed/SUMMARY.md | No stand-in called "best": `s_line`, the diagonal model's optimum
R-H0c: NOT_DONE_BEFORE
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0c
ROW: PASS
SIGN gate=P7 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

---
# Round 7: P7 rev 4 (= T-c; L read by the scaled lagged step's error ê(L), converged solve) — closed admin cm (closed_admin:cm, fork of the calibrated closed master), first full round, 2026-11-30
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md, md5 ee09516ddd54f0794d30dfe3e42bb477 (checked). Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD.
RULES_AT: 1919c28 HEAD: 4f2c24e FRAME_DIFF: read
(Frame diff 1919c28..HEAD read: CHARTER +3 lines (node 62316800 approval scope; signed work moves at once; node for OH1v4_MSE, which names T-c), SWARM_SETUP §0c. None changes the closed row or R-H0p.)

RULINGS: (verbatim, BEST_STEP.md md5 3840590332a7191c9955fa8656912262)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
- L9/L19: OBEYED. The cap stays the edge of R: k = 400 at min(η*, 0.999·ρ̂₃₂) [cap-set], reported separately (rev 4 L25); "Nothing is tightened past the cap" (L14); rev 3 L10's general rule (every direction inside the estimate at the guard, decreases at the guard labelled cap-set) stays signed (rev 4 L4).
- L21/L22: OBEYED under the owner's ruling (CHARTER L393). u_L = −G_{k−L}⁺ḡ is "[stand-in: kernel lag L]" (L24), and its error against G_k sets L (L11). See the R-H1 text note on "current kernel".
- L191: OBEYED. One-step quantities only (ê, e, dec_F at three saved states); no end-loss or multi-step claim; the per-flop figure (L44) is rev 3's one-step decrease per flop.
- Owner decisions: cap = edge, obeyed. No bar, obeyed (no optimizer comparison). Lagged reuse labelled, obeyed. Why-question lesson (CHARTER L397), obeyed (L3). Older work, none reused.

## Round-6 findings (rev 3)
Round 6 (c4) passed rev 3 with no open finding (this note L121–136), and none is reopened by rev 4's changes.

## R-H0p (whole contract): PASS
1. Why-question (L3): why the realised late decrease barely moves with L while e(L) grows 0.037 → 2.30. The three candidate answers are (i) O4's line scale removes the low-curvature excess, (ii) the 250-iteration CG stand-in, (iii) noise. In BEST_STEP terms these are properties of order-1 stand-ins (O3/O4, a lagged GN stand-in), not of the best step. It is allowed, and it answers the owner's lesson.
2. Rule (L11): "L = the largest grid lag with ê(L) < 0.2", ê(L) = [Φ₁(η*_L u_L) − Φ₁(u_0)]/(−Φ₁(u_0)). This is the lagged operator's error at the step it actually takes, measured against the current G_k (CHARTER L393: "that error sets L"); 0.2 is rev 3's disclosed ±20% interim precision (§5.4). Allowed. It is not a theory object treated as a design choice: L is a design parameter.
3. Fallback "L = 10 stands" where unresolved (L14): rev 3's scored result, labelled preliminary. Allowed; no claim beyond it.
4. "The solve's error in ê is not bounded by its residual (G is ill-conditioned); readings are labelled 'solver-limited at residual r'" (L26). No residual is treated as an error bound. Allowed.
5. The held identity is "**not** relied on: it is not merged into theory/" (L17). Correct (WORKER_GUIDE §1(b)).
Non-blocking (for the theory/active masters): L3 "The lagged directions are interior there" should say "inside the order-32 root-test estimate (m32 0.21–0.68, item 2)". That is how P7_theory.md L223–225 states it, and the owner's 11-29 ruling never calls a step "inside" on an estimate alone.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** What was done before, and whether rev 4 repeats it:

| Prior work | What it did | Does rev 4 repeat it? |
|---|---|---|
| P7 rev 3 item 2 (RUNS.md L382, p7_item2; SCORED missed, commit 71664c4) | e(L) at the unscaled CG(250) direction, k ∈ {150, 400, 500, 550} × L ∈ {0, 5, 10, 30, 100}; CGLS residual 0.117–0.209 at L = 0 | Same states and lags (subset), but a different object (ê at the O4-scaled point) and a different solver (residual < 0.05, cap 2000). Stated at L44: "Different: a converged solve, and the error of the scaled step. Why it can change the answer: at 500 the per-flop figure of L = 30 is 2.86× that of L = 10 ... rev 3's rule may be reading the unscaled object". The SCORED line's own R-H2b left cause (1), the CG stand-in, "not ruled out" (P7_theory.md L223). A legitimate re-computation whose difference can change L. |
| P7 items 1 and 3 (p7_item1, p7_item3) | drift, T_avg, K | Not touched (L4). |
| P4 (retired, merged into P7 item 3; STATUS P4 "done, merged") | transport/K | Not touched. |
| P5 (on hold, ON_HOLD#p5: "measuring something we already know") | info/operator split on MSE | No. Rev 4 asks a why-question (L3) and is not a re-measurement of a known split. |
| A5 / F16 / F17 (SOAP late CE steps vs line optimum, uncapped) | scale along SOAP's step | No. Rev 4 is about the lagged operator's error, not SOAP's scale. |
| F3 (s_line late) | context | Not used. |
| closed/ C6, C8, C9, C10, C11; ON_HOLD OH1–OH6 | — | Nothing on lagged operators. C10 (edge certification) is not touched: no edge is certified. |

- **R-H9: N/A** (no closure; the fallback keeps rev 3's L, preliminary).
- **R-H14: PASS.** STATUS.json P7 has no move history (status "done", items 1–3 scored). Rev 4 is new content (new rule, new solver) on a task that never left active/. Not a loop. Text note: L45 "P7 active, no move" should say STATUS lists P7 "done" and rev 4 reopens it, for the coordinator's STATUS update.
- **R-H5: PASS.** Decision, Needed? and Lookups are present (L9–20, L41–45). Checked:
  - RUNS.md L382 = p7_item2; commit 71664c4 = "SCORED p7_item2 missed ...".
  - P7_theory.md L223–235 holds the e(L) numbers. At k = 500 the values are e(5) 0.0369, e(10) 0.180, e(30) 2.30 (RUNS L382), so "0.037 to 2.30" holds.
  - CHARTER L391 (guard), L393 (lagged reuse), L395 (cap-set reading); `a1late_state.py` md5 c823921c… matches the bench file; `bso_P7_item2/out/tensors/` is empty (L18, true); theory housekeeping L44 is the scaled-excess proposal (L17, true).
  - Cost: 1.8e13/(5×250) = 1.44e10 per iteration (rev 3 L138); 12 × 800 × 1.44e10 + 2.1e13 ≈ 1.6e14; at the 2000 cap ≈ 3.7e14. Both check.
- **R-H1: PASS with a text note.** u_L, u_0 "[stand-in: kernel lag L]"; ḡ is rev 3 item 2's memory gradient; G_k is the CE GN stand-in by rev 3 (round 6 note L106, unchanged). Text: L11 "measured against the current kernel (L393)" should read "against the current G_k (the CE GN stand-in; CHARTER L393)", so the round-5 P2 conflation does not return. It quotes the owner's ruling, so not blocking.
- **R-H3: PASS with a text note.** Order 1 (Φ₁, O3/O4), kernel lag L, CGLS residual target and cap, and the grid are stated. Rev 3 L82's "[truncation: start kernel; R dropped where η* ≥ ρ̂₃₂]" and L10's cap-set rule carry over (L4).
  - Text: a converged solve may move u_L toward the edge at 500/550 (P7_theory.md L223: "A converged solve ... may reach the edge"). State that any (k, L) at 500/550 whose η*_L reaches 0.999·ρ̂₃₂ is cap-set and handled as k = 400 (L25), and that an L resting on one is "conditional on the cap estimate", as rev 3 L25 does for K.
- **R-H4: N/A** (no optimizer baseline or per-flop comparison against a reference).
- **R-H11: PASS.** "1 seed, preliminary" on the produced fact (L43); the fallback L = 10 is "preliminary" (L14); item 2 is cited as 1 seed, preliminary (L18).

Text-only notes to the author (SWARM_SETUP §2a; confirm against the diff, no full round): (1) L3 "interior", labelled as inside the order-32 estimate; (2) L11 "current kernel", read as G_k (CE GN stand-in); (3) the cap-set rule at 500/550 for ê, and "conditional on the cap estimate" for an L resting on one; (4) L45 movement line vs STATUS "done".

DECISION: L for the late-phase design, read by ê(L), the error of the scaled lagged step
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | L = the largest grid lag with ê(L) < 0.2
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | **Different:** a converged solve, and the error of the scaled step.
R-H0c: NOT_DONE_BEFORE
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0c
ROW: PASS
SIGN gate=P7 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

---
# Round 8: P7 rev 5 (= T-c; L read from the real-loss shortfall r(L) of the capped step, paired bootstrap, converged solves) — closed admin cm (closed_admin:cm, fork of the calibrated closed master), delta round (SWARM_SETUP §2a: R-H0p on the whole revision, then the rev-4 notes against the diff), 2026-11-30
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md, md5 b6e52d3fed5673cf167afe6d48c54f4f (checked); previous rev 4 ee09516ddd54f0794d30dfe3e42bb477. Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD 683a814.
RULES_AT: 1919c28 HEAD: f4e00a4 FRAME_DIFF: read
(Frame diff 1919c28..HEAD read: CHARTER +3 lines (node 62316800 approval scope; signed work moves at once; node for OH1v4_MSE), SWARM_SETUP §0c (standing jobs by forks). None changes the closed row or R-H0p.)

RULINGS: (verbatim, BEST_STEP.md md5 3840590332a7191c9955fa8656912262)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
- L9/L19: OBEYED. The scale is the line optimum on [0, 0.999·ρ̂₃₂(u)) with the guard labelled (rev 5 L7, L11); every (k, L) whose optimum reaches the guard is "cap-set" and read at that scale (L25); an L resting on one is "conditional on the cap estimate" (L14). No cap option, no fraction as an input.
- L21/L22: OBEYED under CHARTER L393 (lagged reuse, labelled). u_L "[stand-in: kernel lag L]" (L24); "the current operator is G_k, the CE Gauss–Newton stand-in (rev 3), never the theory's kernel" (L7). ê is labelled "[O3 + O4; Φ₁, R dropped; at η*_L ≈ 0.1–1, outside ρ̂₃₂ ≈ 0.007]" and "does not set L" (L26).
- L191: OBEYED. One-step decreases at saved states only; no end-loss or multi-step claim.
- Owner decisions: cap = edge, obeyed; no bar, obeyed (no optimizer comparison); lagged reuse labelled, obeyed; why-question lesson (CHARTER L396), obeyed (L3); older work, none reused.

## R-H0p (whole revision): PASS
1. Why-question (L3): why the realised decrease of the lagged direction moves "up to +24% ... within about one bootstrap sd" while e(L) grows 0.037 → 2.30; candidate answers (i) the capped step at s ≈ 0.003–0.005 never reaches the order-1 scale at which e(L) measures the lag's excess, (ii) the CG-250 stand-in, (iii) noise. All three concern stand-ins (order-1 model, lagged GN stand-in, solver), not the best step. Allowed.
2. Rule (L11): "L = the largest grid lag whose shortfall r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) has its 90% paired-bootstrap upper bound below 0.2". r(L) is the real-loss shortfall of the step the design takes, relative to the current-G_k direction at its own capped line optimum: the lagged operator's error "as the step uses it, measured against the current G_k (L393)", which is what the owner's ruling says sets L. u_0 is labelled the current-operator direction (a stand-in, not d*). L is a design parameter, not a theory object. Allowed.
3. The bound (L12): a 90% paired bootstrap over F's 2048 sequences, the same sequences for every L. It is a sampling error of Δ_F on F against the data, i.e. a genuine error of the estimate given the steps, not a self-consistency spread called an error. The self-consistency quantities are used only as "not resolved" flags, not as errors: r moving > 0.04 between iterate 1000 and final, and the CGLS residual, stated "(Euclidean; it does not bound the G⁺-norm error)" (L24). Allowed. Text note (non-blocking): the bootstrap covers F only; the scale chosen on A (1024 sequences, seed 31021), the single seed and the single trajectory are not in it. Label the half-width "F-sampling, given the steps fixed on A".
4. Fallback "L = 10 stands" where unresolved (L14): rev 3's scored result, labelled "preliminary, conservative". Allowed.
5. E11 "pending its commit: not relied on" (L17, L41): correct under WORKER_GUIDE §1(b).

## Rev-4 notes (round 7, this note L196) against the diff
- (1) "interior" → **FIXED.** L3: "inside the order-32 root-test estimate (m32 0.45–0.67 at k = 500/550, L ≤ 30; item 2)". Checked in `$SCRATCH/hn_logs/bso_P7_item2/out/results.json` (md5 3c2cd0b7…, RUNS.md L382): o-direction cap-32 m32 at k=500 L=0/5/10/30 0.670/0.675/0.674/0.449, at k=550 0.458/0.456/0.452/0.454. Text: the upper end is 0.675 (k=500, L=5), so "0.45–0.68".
- (2) "current kernel" → **FIXED.** L7: "the current operator is G_k, the CE Gauss–Newton stand-in (rev 3), never the theory's kernel"; L11: "measured against the current G_k (L393)".
- (3) cap-set at 500/550 and "conditional on the cap estimate" → **FIXED.** L25: "Every (k, L) whose line optimum reaches 0.999·ρ̂₃₂ is labelled cap-set and read at that scale"; L14: "An L that rests on a cap-set reading is 'conditional on the cap estimate'". k = 400's cap-set values check against results.json: cap 32 m32 0.989/0.981/0.983 at L=0/5/10; cap 24 L=10 m24 0.628.
- (4) movement line vs STATUS → **FIXED as written, now stale.** L44: "P7 in active/ (STATUS "done"; rev 5 reopens it)"; L4 likewise. STATUS.json at HEAD f4e00a4 lists P7 "contract_pending_audit" ("rev 4 ... in four-admin audit"), changed by the coordinator at c950fb9 after round 7. Text: "STATUS: contract_pending_audit (rev 4); rev 5 replaces rev 4". No loop either way.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** The changed parts against the record:
  - P7 rev 3 item 2 (RUNS.md L382, p7_item2; SCORED missed, 71664c4) measured dec_F at the capped line optimum for the same k ∈ {400, 500, 550} × L ∈ {0, 5, 10, 30, 100}, with CG-250 (residual 0.117–0.253 at k = 500/550) and unpaired bootstrap sd. Rev 5 re-measures these cells. Stated at L43: "**Different:** the shortfall of the capped step the design takes, paired, with converged solves. **Why it can change the answer:** at k = 500 the per-flop figure of L = 30 is 2.85× that of L = 10 (item 2), and rev 3's rule reads e(L) at a scale the step never reaches". Checked: results.json per_flop at k=500 L=10 1.342e-13, L=30 3.828e-13 (ratio 2.852), L=100 7.678e-13 (L23 "7.7e-13 against 3.8e-13" holds). Label change stated at L18 ("CG-250, unpaired" → "residual < 0.05, paired"). With unpaired sds of 10–30% of dec_F, item 2 could not resolve r against 0.2, so the repeat can change L. A legitimate re-measurement.
  - Rev 4 (blocked; never ran): no run to repeat.
  - Items 1 and 3, P4 (merged into P7 item 3; STATUS P4 "done", history 1), P5 (on hold, ON_HOLD#p5): not touched. A5 / F16 / F17 (SOAP's scale): not touched. closed/ C6, C8–C11, OH1–OH6: nothing on lagged operators.
- **R-H9: N/A** (no closure; the fallback keeps rev 3's preliminary L).
- **R-H14: PASS.** P7 has no move history in STATUS.json; rev 5 is new content (new rule, converged solver, paired bootstrap) after item 2's scored miss. Not a loop. (Movement text: note (4) above.)
- **R-H5: PASS with text notes.** Decision (L9–14), Needed? (L16–20), Lookups (L40–44) present. Checked: RUNS.md L382 = p7_item2; "up to +24%" = k=500 dec_F 0.001446 (L=0) → 0.001796 (L=10), boot sd 2.9e-4 (about 1.2 sd); dec_F(100)/dec_F(0) at 500 = 0.000754/0.001446 = 0.52 (L29 "about half"); e(L) at 550 0.00999 → 0.444 (L3 "0.010 → 0.444"). Text: L18's "residual 0.117–0.252 at L ≤ 30" holds at k = 500/550 (0.117–0.253), but at k = 400, L = 30 it is 0.399 (results.json cg_residuals/250). Qualify it "at k = 500/550", or give 0.117–0.399.
- **R-H1: PASS.** Every object is named. u_L, u_0 are stand-ins (L24); G_k is the CE GN stand-in (L7); Δ_F is the real loss on F; ê is a labelled order-1 diagnostic that does not set L (L26). Nothing is called the best step or R.
- **R-H3: PASS.** Order 1 direction, kernel lag L, CGLS target 0.05 and cap 2000, grid, cap-32/24 finite K and the 0.999 guard are stated; ê "Φ₁, R dropped" is labelled.
- **R-H4: N/A** (no optimizer baseline or per-flop comparison against a reference).
- **R-H11: PASS.** Produced fact "(1 seed, preliminary)" (L42); fallback L = 10 "preliminary" (L14); item 2 cited "1 seed, preliminary" (L18).

Text-only notes to the author (SWARM_SETUP §2a; confirm against the diff, no full round): (a) L4/L44 movement line, now STATUS "contract_pending_audit"; (b) L3 m32 range "0.45–0.68"; (c) L18 residual range qualified "at k = 500/550" (0.399 at k = 400, L = 30); (d) L12 half-width labelled "F-sampling, given the steps fixed on A".

DECISION: L for the late-phase design, read from r(L), the real-loss shortfall of the capped lagged step against the current-G_k step
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md | L = the largest grid lag whose shortfall r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) has its 90% paired-bootstrap upper bound below 0.2
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md | **Different:** the shortfall of the capped step the design takes, paired, with converged solves.
R-H0c: NOT_DONE_BEFORE
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H0c
ROW: PASS
SIGN gate=P7 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

---
# Round 9: P7 rev 5.1 (= T-c; text-only revision of rev 5) — closed admin cm (closed_admin:cm, fork of the calibrated closed master), text-only confirmation (SWARM_SETUP §2a), 2026-11-30
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c5321869b3ab7f76327a2af0af6 (checked); previous rev 5 b6e52d3fed5673cf167afe6d48c54f4f. Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD 1a41f3c.
RULES_AT: 1919c28 HEAD: 1a41f3c FRAME_DIFF: read
(Frame diff 1919c28..HEAD read: CHARTER +3 lines (node 62316800 approval scope; signed work moves at once; node for OH1v4_MSE), SWARM_SETUP §0c. Unchanged since round 8; none touches the closed row or R-H0p.)

## Rev-5 notes (round 8, this note L249) against `diff rev5 rev5.1`
- (a) movement line → **CONFIRMED.** rev 5.1 L44: "P7 in active/ (STATUS contract_pending_audit (rev 4); rev 5.1 replaces rev 4)"; L4: "STATUS: contract_pending_audit (rev 4); rev 5.1 replaces rev 4." STATUS.json at HEAD 1a41f3c: P7 "contract_pending_audit". Matches.
- (b) m32 range → **CONFIRMED.** rev 5.1 L3: "(m32 0.45–0.68 at k = 500/550, L ≤ 30; item 2)". results.json (bso_P7_item2/out, cap 32, o-direction) k=500 L=0/5/10/30 0.670/0.675/0.674/0.449, k=550 0.458/0.456/0.452/0.454: range 0.449–0.675.
- (c) residual range → **CONFIRMED.** rev 5.1 L18: "residual 0.117–0.253 at k = 500/550, L ≤ 30; 0.399 at k = 400, L = 30". results.json cg_residuals/250: k=500 0.209/0.253/0.192/0.238, k=550 0.117/0.177/0.152/0.178, k=400 L=30 0.399.
- (d) half-width label → **CONFIRMED.** rev 5.1 L12: "It is F-sampling only, given the steps fixed on A: conditional on A (seed 31021), ḡ, one state per k and one seed (preliminary)."

## Other changed lines (rev 5.1 CHANGES L48–61), each checked against the diff
- L1–2 header, RULES_AT: bookkeeping. OK.
- L3 s range "s ≈ 0.0026–0.0052" (knowledge N3): results.json cap-32 s_A at k=500 L≤30 0.00518/0.00503/0.00487/0.00263, k=550 0.00335/0.00333/0.00322/0.00293 → 0.00263–0.00518. Verbatim-consistent. OK.
- L4 status line also cites rev 5's delta round (theory, closed, knowledge PASS; active BLOCK; findings text). Matches this note's round 8 and the commit history. OK.
- L11 rule bound "paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound)" (theory T1): makes rev 5's ambiguous "90% paired-bootstrap upper bound" exact; same threshold 0.2, same data, same decision. Clarification, not a rule change. OK.
- L11 "[stand-in for the design's scale rule]" on the A line search (theory T3): a label. OK (R-H1 strengthened).
- L12 r < 0 reading (theory T4): "r < 0 beyond it is a result to explain (R-H7 ...), not by itself a reason to prefer stale operators." A reading rule, consistent with R-H7; adds no option. OK.
- L14 / L25 checkpoint "last checkpoint before the final iterate (1000, else 250, else 64)" (active 2): defines the stability flag for solves that converge before iterate 1000, which rev 5 left undefined; same 0.04 threshold, same "not resolved" outcome. Closes a gap; no change to the decision or the measured objects. OK.
- L17, L41 E11 "committed 31d8cd8; ê diagnostic only, L does not rest on it": 31d8cd8 exists and merges E11 into theory/ESTIMATORS.md (L122 at HEAD). OK.
- L24 (H1) stated "ḡ ∈ range(G) for the G of each solve" (active 4; E11, E9): a hypothesis made explicit; the existing "(H1) not shown" flag covers its failure. OK.
- L26 "ê ≤ e ... exact for an exact u_0; with the converged u_0, up to the δ₀ estimate" (theory T5): a qualification of a diagnostic that does not set L. OK.
- None of the changes alters the decision, the method (objects, solver, data, grid, threshold) or a hard item's substance; no full re-audit needed on the closed row.

## R-H0p (changed lines): PASS
The changed lines add labels (stand-in, F-sampling, preliminary), make the bound's quantile exact, state (H1), and qualify ê; none treats a theory object as a design option, reads an estimate or spread as an error of the quantity (the half-width is now explicitly F-sampling only, conditional on A, ḡ, one state, one seed), uses a reference as a bar, or makes a §8 claim. The r < 0 reading routes an unexplained sign to R-H7 instead of a design preference. Rulings L9/L19/L21/L22/L191 as in round 8: obeyed.

## Row (re-sign on rev 5.1)
R-H0c NOT_DONE_BEFORE as in round 8 (the re-measured item-2 cells carry their difference and reason, rev 5.1 L43, unchanged). R-H9 N/A; R-H14 PASS (movement line now matches STATUS.json); R-H5 PASS (all four text notes fixed; cited numbers checked above); R-H1 PASS; R-H3 PASS; R-H4 N/A; R-H11 PASS ("one seed (preliminary)" now also in L12).

DECISION: L for the late-phase design, read from r(L), the real-loss shortfall of the capped lagged step against the current-G_k step
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md | has its paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound) below 0.2
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md | **Different:** the shortfall of the capped step the design takes, paired, with converged solves.
R-H0c: NOT_DONE_BEFORE
SIGN gate=P7 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0c
ROW: PASS
SIGN gate=P7 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

---
# P7 closing contract (decided from saved output, no run) — closed audit, dispatcher fork, job 20261214-055230_P7_audit_9471, HEAD dbbe9abb, 2026-12-14
Contract: bs_optimizer/active/inbox/2026-12-14_P7.md, md5 8da77736c8b4d5f7f617f996b20be970 (checked). 

RULINGS: (BEST_STEP.md, the two the contract touches)
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
- L22: OBEYED. Every lagged or current operator in the contract is a labelled stand-in (L16, L39). L191: OBEYED. One-step readings and per-step flop counts only; no end-loss claim.

### R-H0p (whole contract): PASS
The options are "P7 gets a run" or "P7 ends from saved output". Neither makes a claim about R, the cap or the best step, and no optimizer is a bar (L3, L16). Withdrawing L = 10 removes a stand-in's reading from the design inputs; it sets no new L (L39).

### Already tried (R-H0c first): NOT_DONE_BEFORE
No closed or held entry decides P7 from these outputs. No run is asked for, so nothing is repeated. closed/INDEX.md L27: P7 on hold, revived when P7i2 reaches DONE. The swarm task record has P7i2 DONE (signed no-run contract 3dfcbaa9, DF72) and P7 HELD -> PROPOSED on that trigger, so the hold's condition is met. (STATUS.json's P7i2 entry still says running; it is stale.) The closed review of p7i2_solve_k400_t6 asked that P7i2 DONE not be read as settling item 2: the contract says item 2's L is not read (L25) and leaves ê(L) to P7i2.m1 (RUNNING) and P7i2.u2.

### Row
- R-H9: PASS. This ends a task from saved output; it closes no direction. Items 1 and 3 are scored measurements (DF41, DF43; 1 seed, preliminary). Item 2's remainder is narrow: a lag of the matrix-free full Gauss–Newton solve saves no product (a count, not a negative run), so it needs no seeds. Reuse of a separately built operator stays open (L28-L37, L46) with a stated trigger. No §8 closure and no owner approval is owed for that. Precedent for the index line: rows Tb and RUN.u3 ("not a research closure").
- R-H14: PASS. Record history: HELD (owner review, prompt 64) -> PROPOSED (trigger) -> DRAFTED. New since the hold: DF72, P7i2 DONE, and the §5.11b counts. Not a loop.
- R-H5: PASS. Decision, Needed? and Lookups are present. No new run. Facts are cited and reused; DF5's iteration counts, DF41's drift and horizon, DF43's K = 1, F20's 0.0193 / 0.0028 and the three results.json md5s check. The §-line citations are right at 2e92ddc4.
- Follow-up of every gap: ê(L) -> P7i2.m1, P7i2.u2. Reused structured operator -> O3-a with the L46 trigger, which also covers the 11-30 revive condition (a design reusing a lagged operator or needing L). Seen against fresh batches -> R21 (held, TRIGGER label bgprior_align exists). Squared-error split -> q1.r1. Drift with and without transport -> O2-d (theory's open row). Lag of SOAP's own statistics (P7i2's left-open) -> the L46 "reuses an operator built at earlier steps" trigger. No gap is dropped.
- R-H1: PASS for the closed row. Lagged operators are named stand-ins; the F20 split is labelled a readout.
- R-H3: PASS. Point 3 is labelled a count on bench shapes; no truncation is read as the target.
- R-H4: N/A (no optimizer comparison).
- R-H11: PASS. L3: every number is 1 seed, preliminary, one-step.

### Wording (non-blocking)
- W1 (L7): "it was never measured" overstates. L = 10 is rev 3 item 2's reading under e(L) < 0.2 at k = 500 and 550 from unconverged CG-250 solves (DF40), kept as rev 5.1's fallback (DF27). Say "read only from unconverged stand-in solves, never resolved".
- W2 (L54): the index line should read "done from saved output; not a research closure (no direction closed); items 1 and 3 preliminary, item 2's L not read", with the L46 trigger (a design sets another refresh interval or reuses an operator built at earlier steps) as its reopen condition. Most "Left open" bullets name carriers, not conditions.
- W3 (L23, L44-L49): the CE operator part that F20 leaves unestablished has no carrier named here. The operator-class test on CE states (active/inbox/2026-12-14_A1_Mop_contract.md) is the live one; name it.
- W4 (L60): the movement line omits P7's earlier STATUS "done" before rev 4.

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7.md | P7 was held, not closed; no entry decides it from these outputs.
QUOTE: bs_optimizer/active/inbox/2026-12-14_P7.md | Nothing here sets an L.
DECISION: whether P7 gets a run of its own or ends DONE from saved output, and whether L = 10 stays a design input.
R-H0c: NOT_DONE_BEFORE
ROW: PASS
