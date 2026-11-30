
---
## P7 first round: knowledge admin k5, round 4, R-H0p on the whole contract, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 37b358a953c97554664d37bf6c232550. Owner's direction, verbatim: "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest."
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r4.md`) drafted the audit below (`drafts/r4/P7_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on:
- line 47 (λ called "the GN diagonal in SOAP's basis", "the operator SOAP actually uses"): confirmed;
- line 49 (ġ "read from OH1 v4's logs"): confirmed; OH1 v4 has a contract but no run or logs, and F5's pooled ratio is already logged every 20 steps in bso_diag;
- line 59 ("P4 m values 0.41 → 0.11", which are F10's 0.4087 and s500.log:15's 0.1136, since P4 has not run): confirmed;
- line 70 (the lag-L kernel G_{k−L}): an OWNER QUESTION, not a FAIL, because it is a labelled truncation in a design, not a theory statement (R-H0p scope).

# P7 rev 1: knowledge-row audit, first round (knowledge admin k5 sub-auditor, 2026-11-29)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 37b358a953c97554664d37bf6c232550 (checked), 145 lines. Header line 1: "# Proposal P7 (rev 1): the late-phase step on the slower kernel. ..." (rev 1).
Read: BEST_STEP.md in full (md5 3840590332a7191c9955fa8656912262), AUDIT_RUBRIC.md, RULINGS.md, BRIEF_r4.md; knowledge/soap/FACTS.md F2, F3, F4, F5, F9, F10, F16, F17, F20, KG1–KG3; adam/FACTS.md AF1, AF2, AF4; SUMMARY.md; RUNS.md (header, grep); theory/DESIGN.md M2, O1–O4, §4 table; MEMORY_GAIN.md header table, §4, §7; ESTIMATORS E8–E10; ACCOUNTS (7); STATUS.json (owner_decisions, OH1, A5); logs `bso_A1s3_r1/s500.log`, `bso_diag/ce-soap-0.02.log`, `bso_OH1_v2_ce/*.log`. Searched for kernel drift / eigenbasis change / rotation / refresh: RUNS.md, `dbg_*`, `bso_*`, `node/`, knowledge/, active/inbox/. Not read: other roles' notes (including the copies under `held/gate/v2/test/repo/.../gates/notes/`, which the grep listed), audit_calibration/, other admins' held/ folders. No earlier k5 findings on P7.

## RULINGS (BEST_STEP, verbatim; "L" = line) and whether P7 obeys
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeys for the reference.** Directions are scaled inside the root-test estimate at 0.999·ρ̂ (the guard is owner-allowed); "room inside R" is "room inside the estimate, labelled so" (contract L7). Operator reuse uses a lagged kernel as a design stand-in (see L21).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees ... The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13)." **Obeys.** The memories (m-T), (m-K) are "named stand-ins" (L8). They are not called the conditional mean.
- **L14:** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeys.** No CE d* is asserted. (ref) is "[stand-in for the batch best step's room; not d*]" (L71).
- **L19:** "... The only cap is the edge of the region of convergence: "there should be no ball or anything similar". ..." **Obeys** (L7, L64).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed as a statement rule.** The lagged kernel is "a stated truncation [kernel from θ_{k−L}; lag L a parameter] whose error is measured" (L9, L70). As a *design* element it uses what L21 excludes from the theory, so it is an OWNER QUESTION, below.
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." **Obeys.** (o) uses a least-squares CG with the residual logged (E9, L70). The lagged kernel is labelled, and is not the end-of-step kernel.
- **L23:** "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." **Obeys.** Scores are on F. Errors come from probe and set bootstraps (L10, L52–53). No per-mode weight. MEMORY_GAIN Theorem 7's shrinkage is not proposed.
- **L24:** "... the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". ... practical optimizers are compared with the expansion truncated where appropriate ..." **Obeys.** (ref), (r1) and the memories are stand-ins.
- **§8 L189:** "The per-mode form of the expected residual for cross-entropy." **Touched, not stated.** (m-T) is MEMORY_GAIN's pooled weight-basis gain, run on CE. F5/AF2's label applies: it is "**not** BEST_STEP Theorem 12's per-kernel-mode $\chi_k$ ... on CE it has no theory counterpart". The contract calls it a stand-in (L8) but does not carry that label (non-blocking; theory row).
- **§8 L190** (no closed form with finitely many terms; no rate): **obeys.** The 24→32 change is "reported as a spread, not a bound" (L55). Drift errors are "bootstrap spreads, not bounds" (L105).
- **§8 L191:** "Anything about more than one step or about the final loss." **Obeys.** L11: "no end-loss claim is drawn"; L75: "the theory decides nothing about training per flop (L191); F17: one-step gains do not predict end-loss effects". No end-loss claim is labelled theory.

## 1. R-H0p on the whole contract: PASS (one OWNER QUESTION)
- **The owner's expectation "the kernel should be changing the slowest" late:** BEST_STEP says nothing about it. It would be a frozen-kernel and multi-step statement (L21, L191). The contract does not call it theory. Item 1 measures it ("All three are set by **the drift rate**, so the first item measures it", L28), and the predictions are "fact-based unless marked" (L111: "δ_G per step falls by 5–20× ... (65%)"). Allowed. *But* the title (L1, "on the slower kernel") and the decision (L24, "a late-phase step that uses the slower kernel") assume the outcome item 1 tests. This is an overstatement (R-S2), not a theory claim.
- **R and its edge:** region = root-test estimate, both caps, readings "only where the two caps agree within ±0.1; otherwise 'cap-dependent'" (L73). Allowed (ACCOUNTS (7)).
- **Best step / batch best step:** the reference only (L20). (ref) = −G_k⁺g_D at its line optimum, named a stand-in, "not d*" (L71). Allowed.
- **Φ_k:** (o) and (ref) are order-1 Φ₁ directions [O1]. G for CE is "[truncation: ... loss expanded to order 2 ...]" (L42, DESIGN §3). Allowed, labelled.
- **χ_k and the gain:** (m-T) is the pooled gain, called a named stand-in. It is not presented as χ_k. Allowed. Note: §8 L189 label missing (above).
- **Reference optimizers:** "SOAP's step and the line optimum are references, side by side" (L15). No bar. Allowed.
- **Errors of estimates:** probe bootstrap, a D redraw, Lanczos residuals, and the 24→32 spread are all stated as spreads (L51–55, L105). Allowed.
- **Divergence classification:** "this task has no training run" (L14). N/A.
- **Theory claims:** MEMORY_GAIN's T bounds (L25, L80) are cited as "given". They are [first order] and plug-in (MEMORY_GAIN header: "T* [first order] is merged"; §7 is "design guidance, not theory"). The contract drops the [first order] mark. This belongs to the theory row (R-H3); it is noted, not failed here. DESIGN M2's "radius (a lower bound)" (L26, L81) is right: M2 says "this radius is at least $1/\max_ur_u(d)$".
- **Owner decisions:**
  - cap = edge: obeyed.
  - No bar: obeyed.
  - Older work redone: F16/F17 are cited, not reused as results.
  - OH1 hold: STATUS.json owner_decisions 2026-11-29: "OH1 hold condition met ... OH1 v4 contract to be drafted and gated". No OH1 code runs here (L16). Obeyed.
- **OWNER QUESTION:**
  - **Ruling:** BEST_STEP §1 L21, "No frozen-kernel statements" (and L9, "no frozen kernel").
  - **Design choice:** operator reuse, u = −G_{k−L}⁺ ḡ with G frozen at θ_{k−L}, L ∈ {0, 10, 30, 100} (L70). The per-flop choice of L (L75) rests on it.
  - **What depends on it:** item 2's (o) directions and the L part of the decision (L24, L27).
  - The contract labels it a truncation, so this is not a FAIL. Whether a design may use a lagged kernel is the owner's call (R-H0p scope). SOAP's own every-10-step refresh is the same kind of element.

## 2. Earlier k5 findings
None (first round).

## 3. The row
- **R-H0 (Decision, Needed?, Lookups): PASS.** "## Decision (R-H00)" is at L23. It gives the decision, the precision (factor 2 / ±0.1, L29–31), the effort (L32), the stop condition (L33) and gating (L37). "## Needed? (R-H0)" is at L77, with "So the task is:" at L97. "## Lookups" is at L138, with "New mathematics: none". Wrong answers in Needed? are scored under R-H0b.
- **R-H0b: FAIL.**
  - **"Not measured: the kernel drift rate" (L92) is true after the search.** No fact or log measures G's change, an eigenspace angle, or SOAP's basis rotation between states.
    - RUNS.md has no row with drift / rotation / eigenbasis / refresh / kernel.
    - The `bso_*`, `dbg_*` and `node/` logs match only `bso_OH1_v3_T3c/v2code/oh1.py`, which is code, not a measurement.
    - The nearest facts are F4: m vs ḡ staleness of −1% to −8% at one state, step 105, "session output only, not saved"; and F2/AF1: step ÷ linearised radius. Neither is kernel drift.
  - **FAIL: L59.** "the P4 m values 0.41 → 0.11". P4 has not run (L91: "P4's planned I_K curve (not yet run)"). The values are F10's 1/ρ̂₃₂ on D, 0.4087 at θ_150 (FACTS F10 table), and F20's `s500.log:15` "root test 1 (corner a): rho32 8.80005 rho24 9.2431 m 0.113636". So the fact id is wrong. L48 cites them correctly ("F10 m 0.4087 at θ_150; `s500.log`:15 m 0.1136"). L48's "(P4's measured version)" has the same problem: nothing of P4 is measured.
  - **FAIL: L49.** "The gain drift ġ ... cannot be measured at saved states, since it needs a run's sums, so it is read from OH1 v4's logs when they exist". Two problems:
    - OH1 v4 has no contract yet (STATUS.json owner_decisions: "OH1 v4 contract to be drafted and gated"). No OH1 v4 logs exist (`ls $SCRATCH/hn_logs` shows no v4 folder).
    - A measured gain trajectory along SOAP already exists: F5's pooled χ̂ (E4 stand-in) every 20 steps, k = 5–585, CE rate 0.02, seed 5, in `bso_diag/ce-soap-0.02.log` (e.g. k=5 0.236, k=105 0.224, k=225 0.056, k=285 0.159; RUNS row 28 "pooled χ̂ (stand-in, E4) 0.046–0.224 (k≥105)"), and AF2 for Adam.
    - So ġ is **partly measured** (stand-in, untuned rate, one seed). It is not unmeasurable. T, and with it (m-T), currently depends on a run that does not exist.
  - **Cited facts checked:**
    - F2/AF1 edge_lin (L58): CE 1.41 → 0.05 (F2) and 0.33 → 0.03 (AF1); MSE 59.6 → 0.04 (F2) and 1.88 → 0.04 (AF1); hence "0.03–0.05 at step 505" ✓. L58's "linearised, order 8" conflates two things: edge_lin is the linearised source rate on the batch, and order 8 is `edge_rt`. Also, F2 is rate 0.02 / 0.01, not the tuned 0.025 / 0.015. Minor.
    - F3 "1.9–8× its step from 505 (rate 0.02, one seed, preliminary)" (L87) ✓. F3's caveat ("the grid could pin `s_line` at its ends"; 8 is the grid top) is omitted.
    - F16 "s_A > 1 after k_x 495 (3 seeds, CE 0.025; membership in R not checked)" (L62, L88) ✓: k_x 495 at seeds 5, 6, 7.
    - F17 "seeds 5 and 7, preliminary" (L89) ✓.
    - F20 replay "bit-exact" (L40): `s500.log:12` "state 500 rebuilt bit-exact (TF32 True); rebuilt step vs d_SOAP rel 1.31e-05" ✓.
  - **Repeat:** A5's line-scale test is not repeated (L94). The difference is stated ("a different direction") ✓.
- **R-H0b+: FAIL.**
  - The design estimates the pooled gain (m-T) at late CE states. knowledge/ has measured values: F5 CE 0.046–0.224 (k ≥ 105, rate 0.02), and AF2 CE 0.038–0.241 for Adam.
  - The "Facts it must agree with or explain" list (L57–59) does not include F5 or AF2. The smoke (L134) does not read the gain against them. Rubric worked example: OH1-r3's pi1 "averaged about 0.47 where F5 measures 0.05–0.22; no admin compared them".
  - Comparisons that are fine:
    - item 1(d)'s m along SOAP's step at θ_150 / θ_500 will be compared with F10 / F20's 0.4087 / 0.1136 (L48);
    - F16's k_x is used to choose the late states (L62).
  - No mismatch can be computed before a smoke.
- **R-H2: FAIL.**
  - **L47:** "(c) The operator SOAP actually uses: the relative change of λ (the GN diagonal in SOAP's basis)". Two errors:
    - SOAP's per-direction scale is its gradient second moment, 1/√v (DESIGN §4 table: "Preconditioner (SOAP: $1/\sqrt{v}$) | $G^{+}$ (O1): the eigenvalue of $G$ in each direction, not $\sqrt{\mathbb E\hat g^2}$"). So λ is not "the operator SOAP actually uses".
    - The project's λ in SOAP's basis is "an estimate of diag G in SOAP's basis from 4 sampled-output readings (a stand-in for the Gauss–Newton diagonal)" (F9). The OH1-r3 code audit lists "1/λ̂ as G⁺, SOAP basis as G's eigenbasis" as unmeasured stand-ins. L47 names an estimate as the theory quantity.
  - Passes:
    - "room inside the estimate" (L7, L102);
    - (ref) "not d*" (L71);
    - the planned fact uses "inside the root-test estimate" with "ACCOUNTS (7) wording" (L143).
- **R-H11: FAIL.**
  - Item 1 is one trajectory: seed 5, CE 0.025 (L40). It sets T, K and L for the design decision (L24, L28).
  - The planned fact 1 (L142), "the Gauss–Newton kernel's drift rate along SOAP's CE trajectory (seed 5; probes, subspace angle, λ, displacement m)", lacks "1 seed, CE only, preliminary". Fact 2 (L143) has it.
  - F16 is cited as "3 seeds" (L62, L88) without its own label, "one state sequence per seed, CE only, preliminary for any explanation" (FACTS F16). It is used to choose states, not as an explanation, so this part is minor.
  - Correctly labelled:
    - F2/AF1, F3 and F17 (L58, L87, L89);
    - the per-flop reading (L75).
- **R-H12: PASS.**
  - Numbers entered: 0.4087 (F10 table), 0.1136 (`s500.log:15`), F2/AF1 values (FACTS), F16/F17.
  - The planned provenance (L136) lists the output path, md5s of the new script and the nine dependencies, the contract, the check_repro log, the replay pins and TF32 (KG2).
  - Minor: "about 13 s each" for a replay (L125) cites no log. The nearest is `bso_A1s3_r1/state500.log:7`, 12.1 s.
- **R-H14: PASS.** STATUS.json has no P7 entry, and no move is proposed. "new task. Stuck loop: no" (L145) is true. A5 is "done" and is not reopened.
- **R-S1: PASS** for the soft vocabulary items. GN is not called curvature, and "mode" is not used for weight-basis directions. The λ naming is scored under R-H2.
- **R-S2: FAIL (soft).**
  - L1 / L24: "on the slower kernel" and "uses the slower kernel" state the owner's expectation as given, before item 1 measures it. The wording should be "if item 1 finds the kernel slower late".
  - L37 gates item 2 only on item 1's errors, not on whether the drift actually falls late.

## 4. Off-row
- **Cost arithmetic:**
  - Item 1: 4·30·96 + 20·24·96 + 20·106·32 = 125 440 F. With F = 1.51e8 (`bso_OH1_v2_ce/ce_s5_a0.log` SETTINGS) that is 1.9e13 ✓.
  - Item 2: 14·1.1e12 + 4·7e12 = 4.3e13 per state, and 1.7e14 for 4 states ✓.
- **"14 directions" is not itemised.** Counting r0, r1, m-T, m-K, o×4 and ref gives 9 per T/K choice. The count should be stated, given T at "the bounds item 1 sets".
- **ġ from OH1 v4 (L49):** until those logs exist, (m-T) has no T. The gating (L37) should say what item 2 does then.
- **CE only:** the owner's statement is not loss-specific, and MSE is not planned. Not a knowledge-row item.

VERDICT: BLOCK

Required fixes (minimal):
1. **L59 and L48 (R-H0b):** "the P4 m values 0.41 → 0.11" → "F10 / F20 m along SOAP's single step, 0.4087 (θ_150) and 0.1136 (θ_500, `s500.log:15`)"; and drop "(P4's measured version)" or say "the version P4 plans".
2. **L49 (R-H0b, R-H0b+):** OH1 v4 has no contract or logs. Cite F5's pooled χ̂ trajectory (`bso_diag/ce-soap-0.02.log`, stand-in E4, rate 0.02, seed 5, preliminary) as the measured ġ input. Alternatively, state that T is unset until OH1 v4 runs and what item 2 does meanwhile. Add F5 / AF2 (CE 0.046–0.224 / 0.038–0.241) to "Facts it must agree with" (L57), and read the (m-T) gain against them in the smoke.
3. **L47 (R-H2):** "the operator SOAP actually uses: λ (the GN diagonal in SOAP's basis)" → "SOAP's second moment v in its basis (what SOAP uses), and, separately, the sampled-output estimate of diag G in SOAP's basis (F9's stand-in for the GN diagonal)".
4. **L142 (R-H11):** add "1 seed (5), CE only, preliminary" to the drift-rate fact. Label the T, K, L choice as resting on one trajectory.
5. **L1, L24 (R-S2, soft):** state the slower-late kernel as the owner's expectation, tested by item 1, not as given.
6. **OWNER QUESTION (not a fix):** operator reuse with a kernel frozen at θ_{k−L} (L70) against BEST_STEP §1 L21. The owner decides whether a design may use it.

R-H0b: PARTLY_MEASURED
ROW: FAIL
