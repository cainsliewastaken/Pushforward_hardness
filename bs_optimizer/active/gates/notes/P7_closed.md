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
