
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


---
## P7 rev 2: knowledge admin k5, round 5 (2026-11-30), R-H0p on the whole contract, then each round-4 finding, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 287b48e67919….
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r5.md`) drafted the audit below (`drafts/r5/P7_knowledge.md`); I own the verdict. Flop convention: matrix products only, `series_flops` (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`). I re-read the cited lines for the items I rely on: line 57 attributes AF2's 0.038–0.241 to `bso_diag/ce-soap-0.02.log`, rate 0.02, "along SOAP"; AF2 is Adam's `ce-adam-0.003.log`, rate 0.003, untuned (adam/FACTS.md AF2): confirmed. Line 36: the heading reads "the kernel's drift" while lines 38–41 measure the CE Gauss–Newton matrix G on D (ΨᵀH_ℓΨ/n, not K = ΨΨᵀ/n, so on CE its drift mixes K's with the softmax Hessian's). The stand-in is named in the body but labelled as the kernel: confirmed R-H2.

# P7 rev 2: knowledge-row audit, round 5 (knowledge admin k5 sub-auditor, 2026-11-30)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 287b48e67919a63b9bce83fce6af2baf (checked; starts 287b48e6), 180 lines. Header L1: "# Proposal P7 (rev 2): the late-phase step. ..."; L2 "Status: rev 2 answers round 1 of its audits (t6, c4, k5, a4 on rev 1 md5 37b358a9…; all four blocked)". Owner's direction (verbatim, CHARTER L394; contract L5): "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest." Read as an expectation to measure.
Read: BEST_STEP.md in full (md5 3840590332a7191c9955fa8656912262, 199 lines); BRIEF_r5.md incl. "Round 5 additions"; RULINGS.md; CHARTER owner lines 391–395; the last k5 section of `active/gates/notes/P7_knowledge.md` (round 4); soap/FACTS F2, F5, F10, F16–F20, KG1; adam/FACTS AF1, AF2; RUNS.md (grep; Flags and Divergences sections in full); DESIGN §3 (O1–O3), M2 scope note; ESTIMATORS E8–E10; MEMORY_GAIN header and §7; `bench/bso.py`:245–270, `bench/oh1.py`:175–190, `bench/diag.py` chi, `bench/a1s1b_red.py` flops(); logs `bso_A1s3_r1/s150.log`, `s500.log`:15, `bso_diag/ce-soap-0.02.log`. Searched `bso_*`, `dbg_*`, `node/` for lanczos / principal angle / eigengap / delta_G / kernel drift / v_pool: no hits. STATUS.json: no P7 entry. Not read: other roles' notes, audit_calibration/, other admins' held/ folders.

RULINGS:
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeyed.** Every direction is scaled inside the root-test estimate with the owner-allowed 0.999·ρ̂ guard (contract L9, CHARTER L391), read "cap-set" (CHARTER L395). The lagged kernel is a design stand-in under the owner's "Allow, labelled" (CHARTER L393).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees ... (what a method with perfect memory could track)." **Obeyed.** (m-T), (m-K) are named stand-ins (L11); (ref) is explicitly "not the batch best step's room and not d*" (L73).
- **L14:** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeyed.** No CE d* asserted; (ref) is a stand-in for Theorem 10.4's full-data order-1 room.
- **L19:** "The only cap is the edge of the region of convergence: "there should be no ball or anything similar"." **Obeyed** (L9, L63).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed** as a statement rule; the design use of G_{k−L} is the owner's "Allow, labelled" (L6, L10, L68 "[stand-in: kernel lag L]"), with its error measured (O3 excess, E9 residual, L70–72). The round-4 OWNER QUESTION is answered.
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." **Obeyed.** ḡ projected onto range(G_{k−L}) before the solve, residual logged (L69, E9).
- **L23:** "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." **Obeyed.** Scores on F; errors by bootstrap; no per-mode weight; Theorem 7 shrinkage not used.
- **L24:** "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions" ..." **Obeyed.**
- **§8 L189:** "The per-mode form of the expected residual for cross-entropy." **Obeyed** (L13: the pooled weight-basis gain "on CE ... has no theory counterpart"). The planned fact at L160 does not repeat the label (minor).
- **§8 L190:** "A rate of convergence ... a closed form with finitely many terms of $\bar E$ ..." **Obeyed.** 24→32 is "a spread" (L43, L52).
- **§8 L191:** "Anything about more than one step or about the final loss." **Obeyed** (L14, L29: "the theory decides nothing about training per flop (L191); F17 ...").

## 1. R-H0p on the whole contract: PASS
- **R and its edge:** region = root-test estimate {ρ̂ > 1} at orders 24 and 32, guard 0.999·ρ̂ labelled, cap-set reads labelled, two-cap agreement "a self-consistency spread, not a bound" (L9, L30–31). Item 1(d) m is "outputs-only root test; on CE not the transport radius (DESIGN M2)" (L43), matching DESIGN L48's t6 scope note. Allowed.
- **Best step / batch best step:** (ref) = −G_k⁺g_D at its line optimum, "a stand-in for the full-data best step's order-1 room (Theorem 10.4's case), not the batch best step's room and not d*" (L73). BEST_STEP L159: "When $\mathcal I$ determines the targets ... $d_B$ is the full-data best step." Allowed. Ratios to (ref) are not bounded by 1 (L74) — correct, no theorem bounds them.
- **Φ_k:** (o), (ref) are order-1 [O1]; O3 excess labelled "[theory: O3; Φ₁, R dropped]" (L71), matching DESIGN O3 "[exact for Φ₁ on ℝ^P, Ω=0]". Allowed.
- **χ_k and the gain:** (m-T) uses MEMORY_GAIN §7's predictable pooled gain with its truncations listed (L66, matching §7 item 5). Not called χ_k; §8 L189 label at L13. Allowed. Note: §7 is "design guidance, not theory" (MEMORY_GAIN header); the contract lists "MEMORY_GAIN §4, §7" under "Theory relied on" (L157). Theory row.
- **Reference optimizers:** SOAP's step (r0), its direction at s_A (r1), side by side; "no bar and no rankings" (L15). Allowed.
- **Errors of estimates:** TF32 floor, eigengap, probe bootstrap, one D redraw, plug-in block bootstrap, 24→32 spread (L46–52); decision precision ±20% with KG1's 1e-4 nats floor (L28). Allowed.
- **Divergence classification:** no training run; "Any non-finite value is a software bug or 'left R or unclassified' (E10; H1 §3.2)" (L76). Consistent with E10 item 5 (ii)/(i). Each direction's s_A and ρ̂24/ρ̂32 are needed per direction to separate (i) from (ii); "at both caps" (L63) implies them, but the logged fields are not listed (minor; code row).
- **Owner decisions:** cap = edge obeyed; no bar obeyed; older work redone: F20's θ_500 corners are "reproduced as a check, not re-measured as new" (L90) — redone ✓; P4's corners reused (L67) are concurrent-round work, not older work, so not a contradiction (provenance: R-H12). OH1: no OH1 code runs (L97).

## 2. Earlier k5 findings (round 4, `active/gates/notes/P7_knowledge.md` L115–121)
1. P4 m values → F10 / s500.log:15: **fixed** (L43: "m along SOAP's single step is 0.4087 at θ_150 (F10) and 0.1136 at θ_500 (`s500.log`:15). P4 plans this displacement version; it has not run").
2. ġ from OH1 v4 logs; F5/AF2 missing: **fixed in substance** (L24, L44: ġ and v_pool from SOAP's replay with the predictable estimator; L57 F5/AF2 in "Facts it must agree with"; L152 smoke prints (e)'s gain against F5). New citation error in the fix itself: see R-H0b.
3. λ as "the operator SOAP actually uses": **fixed** (L42: "SOAP's second moment v in its basis (what SOAP uses), and separately the sampled-output estimate of diag G in SOAP's basis (F9's stand-in for the GN diagonal)").
4. Labels on the drift fact and on the choice: **fixed** (L160 "1 seed (5), CE only, preliminary"; L32 "The choice rests on one trajectory (1 seed, CE): preliminary and interim").
5. "Slower kernel" assumed: **fixed** (L5, L27, L103).
6. OWNER QUESTION on the lagged kernel: **answered** by the owner, "Allow, labelled" (CHARTER L393; commit 6e8c730 exists: "owner allows labelled lagged-kernel reuse in designs (P7)"); the contract applies it (L6, L10, L68–72).

## 3. The row
- **R-H0 (Decision, Needed?, Lookups): PASS.** "## Decision (R-H00)" L22 (decision L23, precision L28, effort L33, stop L34); "## Needed? (R-H0)" L78 with "So the task is:" L98; "## Lookups" L156 with "New mathematics: none" L157.
- **R-H0b: FAIL.**
  - "Not measured: the kernel drift; ġ along SOAP at the tuned rate with the predictable estimator; long-memory and lagged-kernel decreases at late states" (L93): **true** after the search (no lanczos/angle/eigengap/δ_G/v_pool in any `bso_*`, `dbg_*`, `node/` log; RUNS has no such row; F5 is rate 0.02 with a current-reading estimator, `diag.py`:154).
  - F20 numbers (L90): ratios to corner d check: θ_500 8.715e-4/0.02314 = 0.0377 ✓, 0.000984/0.02314 = 0.0425 ✓; θ_150 3.2356e-4/0.06659 = 0.0049 ✓, 0.001883/0.06659 = 0.0283 ✓. L74: b/d at θ_150 0.06896/0.06659 = 1.036 ✓; F18 pcg2 0.10638/0.06659 = 1.60 ✓.
  - F10 0.4087 ✓ (F10 table), `s500.log`:15 "m 0.113636" ✓. F16 k_x 495 at seeds 5, 6, 7 ✓. Root tests "1.6–1.8 s each, `s150.log`" ✓ (1.63–1.75 s, `s150.log`:15–18). `bso.py`:252 is the pool branch ✓; `oh1.py`:183–184 the pool branch ✓; both use the current reading ✓.
  - **FAIL, L57:** "F5/AF2's pooled χ̂ trajectory (`bso_diag/ce-soap-0.02.log`; stand-in E4; rate 0.02, seed 5, preliminary; CE 0.046–0.224 / 0.038–0.241)". 0.038–0.241 is AF2, Adam's first moment as prior, Adam rate 0.003 (untuned), log `bso_diag/ce-adam-0.003.log` (RUNS row 32; adam/FACTS L3, L23–26), not SOAP's log at rate 0.02. Same at **L91**: "F5/AF2: the pooled gain along SOAP (rate 0.02, ...)" — AF2 is along Adam. The label and log of AF2 are wrong.
  - Minor, carried from round 4: L55 "(linearised, order 8, ...)" conflates `edge_lin` (linearised, batch) with `edge_rt` (order-8 root test) (F2 L64).
  - Repeat: F20's (r0), (r1), (ref) at θ_500 are re-measured as a check; the label that changes is stated (same state and set draw, new script) ✓.
- **R-H0b+: PASS (with a note).**
  - (e)'s gain is read against F5's range in the smoke (L152) and against F5/AF2 (L57) ✓; F20 and F10/s500 m values ✓ (L43, L90, predictions L124, L127 consistent with F20's corner d on the edge at θ_500, m 0.9857). F15 and pi1 rows: N/A (CE only; no pi1 gain).
  - Note: F5's estimator is the single-step current-reading pooled ratio (`diag.py`:154) at rate 0.02; (e) is the predictable time-averaged pool at 0.025. MEMORY_GAIN A4 / Theorem 1 put a current-reading gain above a predictable one, so a gap is expected; the contract should state that expected direction so a mismatch is readable. No mismatch computable before a run.
- **R-H2: FAIL.**
  - **L1, L36, L39, L160:** "The kernel's measured drift"; "Item 1 ...: the kernel's drift along SOAP's CE trajectory"; L5 "Item 1 tests it" (the owner's "the kernel should be changing the slowest"); planned fact "the Gauss–Newton kernel's drift". What is measured (L39–40) is δ_G with G the CE Gauss–Newton matrix on D, G = ΨᵀH_ℓΨ/n (DESIGN L78). The theory's kernel is K = ΨΨᵀ/n (BEST_STEP L32); DESIGN L29 identifies it with G = ΨᵀΨ/n (squared error). For CE, G's drift mixes the kernel's change with the softmax Hessian H_ℓ's change, so δ_G is a stand-in for the kernel's drift and is stated as it. The truncation label at L39 says what G is, not that its drift is not the kernel's.
  - Passes: "inside the root-test estimate" (L9, L63); (ref) "not d*" (L73); (c) objects named (L42); m outputs-only (L43); "conditional on the root-test estimate" (L30).
- **R-H11: PASS.** Labels: item-1 fact "1 seed (5), CE only, preliminary" (L160); item-2 fact "1 seed, 4 states, CE, preliminary" (L161); choice "preliminary and interim" (L32); F2/AF1 "one seed, untuned rates; preliminary" (L55). Minor: F20 (L90) and F16 (L61, "3 seeds") are cited without their own labels ("1 seed (5), 2 states, CE only, preliminary"; "one state sequence per seed, CE only, preliminary"); used for state choice and as a check, not as explanations.
- **R-H12: FAIL.**
  - Numbers entered trace to logs (above). 
  - **Planned provenance L154 is incomplete for inputs the numbers depend on:** (m-K) at θ_500 is "P4's corners ... reused, not recomputed, if P4 has run" (L67), but no P4 output (results file, corner tensors) or P4 script md5 is in the recorded list; the F20 outputs used as the reproduction check (`bso_A1s3_r1/combined.json` f70a8d3e…, `s500/results.json` 10aea5cc…, `state500/theta_500.pt` abecb63c…) are not pinned; the state builder (F20 used `a1late_state.py` c823921c…) is not listed if reused.
  - Minor: the cost constants 2.69e12 and 1.45e10 (L136) cite no log (they match `a1s1b_red.flops()` with F_TOK·T ≈ 4.7e6 per row).
- **R-H14: PASS.** STATUS.json has no P7 entry; L164 "new task. Stuck loop: no"; rev 2 is one revision for one round (L167).
- **R-S1: FAIL (soft).** L68 "the best memory gradient ḡ from (m)" and L125 "the best (m)": "best" applied to a stand-in (RULINGS L9 break). Use "the memory direction with the larger decrease on A".
- **R-S2: PASS.** Rev-1 overstatements removed (L5, L27); ratios above 1 acknowledged (L74).

## 4. Off-row
- **Flop convention (round-5 settlement):** the budget (L135–147) uses a1s1b_red's counter, which charges the whole forward at (K+1)(K+2)/2 per row, an upper bound about 5× at K = 32. Root tests are ≈ 4.5e14 of the 5.8e14 for item 2. Not a mixed comparison (the per-flop choice compares order-1 objects in F units, where both conventions give 3F), so not wrong; label the total "upper bound (a1s1b_red convention)". L147 "The rev-1 figure (1.9e14) used the oh1 convention" implies that figure was wrong; oh1's `series_flops` is the settled project convention.
- Arithmetic checks: item 1 20×2.69e12 = 5.4e13, 20×30×1.45e10 = 8.7e12, 20×24×1.45e10 = 7.0e12, total ≈ 7e13 ✓; item 2 14×(1.2e11+8.1e12) = 1.15e14, 4×500×1.45e10 = 2.9e13, ×4 states = 5.8e14 ✓; total 6.5e14 ✓. The float64 repeats are uncosted.
- "14 directions" (L144) is still not itemised (r0, r1, m-T, m-K, o×4, ref = 9).
- 20 displacement root tests vs 16 displacements (4 k × 4 Δ); state what the other 4 are.

VERDICT: BLOCK

Required fixes (minimal):
1. **L57, L91 (R-H0b):** split F5 from AF2: "F5: pooled χ̂ along SOAP, `bso_diag/ce-soap-0.02.log`, rate 0.02, CE 0.046–0.224; AF2: along Adam (prior Adam's first moment), `bso_diag/ce-adam-0.003.log`, rate 0.003 untuned, CE 0.038–0.241; both E4 stand-ins, current-reading estimator, preliminary". Fix L55's "linearised, order 8" (edge_lin is linearised; order 8 is edge_rt).
2. **L1, L5, L36, L39, L160 (R-H2):** name item 1's object as what it is: "drift of the CE Gauss–Newton matrix G = ΨᵀH_ℓΨ/n on D (kernel and softmax Hessian together; a stand-in for the kernel's drift)", or add probes of ΨᵀΨ/n (the kernel in weight space, DESIGN L29) beside G so the owner's expectation about the kernel is tested directly.
3. **L154 (R-H12):** record, if P4's corners are reused, P4's output file and tensor md5s and P4's script md5s; pin F20's `combined.json`, `s500/results.json` and `theta_500.pt` md5s used for the reproduction check; list the state builder's md5 if `a1late_state.py` is reused.
4. **L68, L125 (R-S1, soft):** replace "best memory gradient" / "the best (m)" with a non-"best" name.
5. Notes (not blocking): state the expected direction of (e) vs F5 (current-reading vs predictable estimator, rate 0.02 vs 0.025); label the budget as the a1s1b_red upper bound; itemise the 14 directions.

R-H0b: PARTLY_MEASURED
ROW: FAIL

---
## P7 rev 3 (md5 ecec34f6…; P4 folded in as item 3): knowledge admin k5, round 6, R-H0p on the whole contract, confirmation of the round-5 findings on P7 and P4, and the row on item 3, 2026-11-30
RULINGS: the verbatim block is in the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Method: one sub-auditor drafted it (`drafts/r6/P7_knowledge.md`); I own the verdict. I re-read the provenance at lines 149–156.
- The pins are present: a1s3_split.py "as modified", F20's combined.json and s500 results, theta_500.pt, the states, and the TF32 settings. The `"root_test_error": "2-9%"` string in a1s1b_red.py:50 is to be relabelled.
- Non-blocking notes:
  - a1s3_split.py carries the old md5 dd0ce4ed… "as modified". Record the modified file's md5 at commit; the start and end blocks also record it at run time.
  - The batch hash and the d_SOAP pin from P4 rev 6 should be restored.
  - runq.sh should go on the md5 list.
  - ACCOUNTS (7)'s "undetermined at K = 24/32" label should be carried at lines 74–75 (soft).

# P7 rev 3 (P4 merged as item 3): knowledge-row check, round 6 (knowledge admin k5 sub-auditor, 2026-11-30)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 ecec34f603af61446a84ef417b4a3f8d (checked; starts ecec34f6), 200 lines. Line numbers below are P7:n of this file.
Scope (knowledge admin, "check, not hunt"): (1) R-H0p on the whole contract; (2) each round-5 k5 FAIL/fix in `active/gates/notes/P7_knowledge.md` (L128–209) and `P4_knowledge.md` (L355–479), fixed or not; (3) the row on item 3 only.
Read: BRIEF_r5.md (incl. flop ruling), RULINGS.md, FLOP_RULING_2026-11-30.md, the contract, the two last k5 sections, BEST_STEP L28–34, DESIGN L29, MEMORY_GAIN §7 (L222–240), soap/FACTS F5, adam/FACTS AF2/AF4 headers, `bench/a1s3_split.py`:104–124 and :232–246. md5s checked: `a1s3_split.py` dd0ce4ed8420…, `a1late_state.py` c823921cdf1c…, `rootR.py` 2b5086e0a504…, `bso_A1s3_r1/combined.json` f70a8d3e012b…, `s500/results.json` 10aea5cc60b7…, `state500/tensors/theta_500.pt` abecb63c0f48… (all match the contract's pins). Search: newest `bso_*`/`dbg_*` is `bso_OH1_v3_ce` (2026-11-29 15:21); `bso_P7_late/` does not exist; no log holds I_K, seen-batch or memory-horizon readings. STATUS.json: no P7 or P4 entry. Not read: other roles' notes, audit_calibration/, other admins' held/.

RULINGS: (verbatim from `knowledge_admin5/RULINGS.md`, BEST_STEP line numbers)
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeyed.** 0.999·ρ̂ guard labelled (P7:10, owner answer), cap-set label (P7:10, P7:75); lagged operator is the owner's "Allow, labelled" stand-in (P7:7, P7:11, P7:62); no "best" on a stand-in (only theory objects at P7:63).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees ... It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13)." **Obeyed.** (m-T), (m-K)/I_K named stand-ins (P7:60–61, P7:71); (ref) "not the batch best step and not d*" (P7:63).
- **L14:** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeyed.** No CE d* asserted.
- **L15:** "Ties (§5.1): ... Tied steps are equally good references; the least-norm choice picks one when it is unique." **Obeyed.** No distance-to-d* reading; (o) projected onto range (E9, P7:62).
- **L19:** "Definition: "its the best step within the radius of convergence." ... The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free." **Obeyed** (P7:10, P7:56).
- **L20:** "It must hold for any network, any smooth loss including cross-entropy, and any regulariser used to stop overfitting ..." **Obeyed.** No MSE-only theorem applied to CE as theory (P7:13 §8 L189 label).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed.** Lag L set by measured error (P7:17–19, CHARTER 393); 24→32 a spread (P7:28, P7:53); E6/O4 side readings tagged (P7:82–83).
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." **Obeyed as labelled.** G_k "the start-of-step operator" (P7:11); O4 "[truncation: start kernel ...]" (P7:82).
- **L23:** "... No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." **Obeyed.** Scored on F; bootstrap errors; equal weights across batches, not per mode (P7:71).
- **L24:** "Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions" ..." **Obeyed.** Non-finite values "checked as a bug" / "(i) left R or unclassified" (P7:14).
- **§8 L189:** "The per-mode form of the expected residual for cross-entropy." **Obeyed** (P7:13).
- **§8 L190:** "A rate of convergence in $\beta$ (Theorem 5) or in $m$ (Theorem 13); a closed form with finitely many terms of $\bar E$ for a general law." **Obeyed** (P7:28, P7:53).
- **§8 L191:** "Anything about more than one step or about the final loss." **Obeyed** (P7:13, P7:27).
- Owner decisions: cap = edge kept; no bar ("no rankings", P7:14); older work redone (F20 reproduced as a check, P7:92); OH1 hold recorded met, no OH1 code (P7:14). Owner answers (0.999 guard, 24→32 spread, inside-R divergence a bug) respected.

## 1. R-H0p on the whole contract: PASS
- **R and its edge.** "every direction is scaled inside the root-test estimate at 0.999·ρ̂ ... No error bound against R exists at these points (ACCOUNTS (7))" (P7:10); two caps "a self-consistency spread, not a bound" (P7:28); item 1(d) and item 3 transport "outputs-only; not the CE transport radius (DESIGN M2)" (P7:41, P7:86); ρ̂₂₄-outside-ρ̂₃₂ label (P7:67). Allowed.
- **Best step / batch best step.** (ref) "a stand-in for the full-data best step's order-1 decrease (Theorem 10.4's case), not the batch best step and not d*" (P7:63); ratios above 1 not excluded (P7:64). Allowed.
- **Φ_k.** e(L) "[theory: O3; Φ₁, R dropped]" (P7:18); O4 readout "R dropped where η* ≥ ρ̂₃₂" (P7:82). Allowed.
- **χ_k and the gain.** (m-T) is MEMORY_GAIN §7's predictable pooled gain with its truncations (P7:45, P7:60); F5/AF2 E4 stand-ins (P7:95); §8 L189 label (P7:13). Allowed. Note (theory row): MEMORY_GAIN header L24 says §7 is "design guidance, not theory", but P7:158–163 lists MEMORY_GAIN §4, §7 under "Theory". Also §7's T* is $(2a/\dot\chi^2)^{1/3}$ with $a=(1-\chi)^2v/N_{\rm eff}$ (MEMORY_GAIN:234); P7:22 writes $(2(1-g)^2v_{\rm pool}/\dot g^2)^{1/3}$ with no $N_{\rm eff}$; it holds only if v_pool means v/N_eff, which P7:46 does not say.
- **Reference optimizers.** SOAP (r0), (r1) and corner a as Δ's zero point; "no rankings" (P7:14). Allowed.
- **Errors of estimates.** ±20% from F's per-sequence bootstrap, KG1 floor (P7:30); item 1 error list (P7:47–53); item 3 errors for every K, Δ(1) draw error, KG2 named (P7:76–80). Allowed.
- **Divergence classification.** No training run; non-finite → bug check, label "(i) left R or unclassified" (P7:14). Allowed.
- No OWNER QUESTION: L by its own error is the owner's ruling (CHARTER 393); equal weights are a stated design choice (P7:71).

## 2. Earlier k5 findings (round 5)
### P7 (`P7_knowledge.md` L201–208, fixes 1–5)
1. **AF2 misattributed to SOAP's log; edge_lin "order 8": fixed.** P7:93 "F5: pooled χ̂ along SOAP (`bso_diag/ce-soap-0.02.log`, rate 0.02, CE 0.046–0.224)"; P7:94 "AF2: along Adam (`bso_diag/ce-adam-0.003.log`, rate 0.003 untuned, CE 0.038–0.241)" (adam/FACTS L3, L23 ✓; soap/FACTS L106–109 ✓). P7:96 "edge_lin is linearised (no order)".
2. **"The kernel's drift" measured on the CE GN matrix: fixed.** P7:12 "item 1 reads the kernel's drift through ΨᵀΨ/n (the same nonzero spectrum). G's drift (G = ΨᵀH_ℓΨ/n on CE ...) is reported beside it, labelled the CE GN stand-in"; P7:37 δ_K on ΨᵀΨ ("no H_ℓ"); P7:167 planned fact names both. This is k5's own offered fix (ΨᵀΨ/n, DESIGN L29). Note (not blocking): the spectrum of ΨᵀΨ/n equals K's, but action drift on weight-space probes and weight-space principal angles (P7:37–39) are not invariant under a weight-space reparametrisation that leaves K fixed; the fact should say "kernel read in weight space (ΨᵀΨ/n)".
3. **P4 corners / F20 outputs / θ_500 not pinned: fixed.** P4 is merged, so no outside corners are reused (P7:3, P7:69). P7:152 pins `combined.json` (f70a8d3e…), `s500/results.json` (10aea5cc…), `theta_500.pt` (abecb63c…); P7:150 `a1late_state.py` (c823921c…). All checked against the files.
4. **"best" on stand-ins: fixed.** P7:62 "ḡ is the memory gradient ((m-T) or (m-K)) with the larger decrease on A"; the only "best" left are theory objects (P7:63, P7:159).
5. Notes: expected direction of (e) vs F5 stated (P7:95) ✓; budget by series_flops with the upper bound labelled (P7:135, P7:140) ✓; directions itemised (P7:57–63) ✓, but see off-row 1 (count).

### P4 (`P4_knowledge.md` L355–358 conditions and L198–205 fixes)
1. **TF32 off at the draws (KG2): fixed.** P7:80 "replay TF32 on; D, A, F, the 4096 set and fresh batches TF32 off, `a1s3_split.py`:106–107, 245 ... Generator seeds and the TF32 flag of each set are logged"; P7:154 "the TF32 settings". Checked: `a1s3_split.py`:232–234 replay loop under torch defaults, then `allow_tf32 = False`. Corner b is on F20's path; the I_32-vs-b difference carries KG2 named (P7:80, P7:84).
2. **F5 without its stand-in label: fixed.** The P4 phrase "the measured information SOAP's m holds" is gone (grep); P7:95 "F5 and AF2 are both E4 stand-ins with a current-reading estimator, preliminary"; P7:13 "§8 L189: the pooled gain on CE has no theory counterpart (F5's label)".
3. **Flop figure by series_flops: fixed.** P7:135 "Cost (series_flops, matrix products only; FLOP_RULING 2026-11-30)"; item 3 ≈ 2e14 (P7:139) matches k5's 1.5–2.1e14; total 3.7e13 + 1.6e14 + 2e14 ≈ 4e14 ✓; "a1s1b_red's counter, an upper bound, would give about 2e15; it is not used" (P7:140) ✓; the "5–7× low" claim is gone.
4. Other P4 round-5 fixes: "fraction" gone (grep) ✓; `a1s3_split.py`:119–122 cited (P7:73) ✓; generator seeds logged (P7:80) ✓; "gain over SOAP's direction" gone ✓; the not-edge-bound vs cap-set rule conflict resolved (P7:25 "Cap-set corners may carry it, labelled") ✓. **Not done (soft):** ACCOUNTS (7)'s "undetermined at K = 24/32" for corners where the two orders disagree on edge membership is not carried in item 3 (P7:74–75).

## 3. The row (item 3 only, P7:69–87, with the lines elsewhere that serve it)
- **R-H0b: PASS.** P7:90 "Not given: ... Δ(K). These are measured": true after the search (no I_K, seen-batch, K-window or 4096-set reading in any `bso_*`/`dbg_*`; `bso_P7_late/` absent; newest run 2026-11-29). c₀ = 4.14F (P7:73) = AF4 (3.753e11/600/1.510e8, adam/FACTS L83) ✓. "the K = 1 batch is SOAP's own gradient, `a1s3_split.py`:119–122" ✓ (`gB` copied after the backward at call STATE+1). P7:70 "K = 1 is the batch SOAP's step from θ_k uses (unseen). K ≥ 2 adds batches k, k − 1, …" ✓ against `state()` (θ_STATE is taken before call STATE+1, which reads batch slot STATE). Smoke check values 0.001883 / 0.06896 (θ_150), 0.000984 / 0.01709 (θ_500) (P7:148) = F20 ✓. Repeat: corners a, b reproduced as a check (P7:92, P7:148) with the label that changes stated ✓.
- **R-H0b+: PASS.** t6's "dec(1)/a at θ_500 is 1.5–5" (P7:127) contains F8's within-path 3.63 ✓. No gain estimator in item 3 (F5, AF2, pi1, F15: N/A). F20 corners and m values unchanged from round 5's check. P4's Flag 1 (θ_150 band 2–8 against F8's 8.03) is moot: no θ_150 band is stated.
- **R-H2: PASS.** I_K "[Stand-in: not the conditional mean of DESIGN M1–M2 ...]" (P7:71); "the target that order-k transport ... approximates only inside DESIGN M2's radius" (P7:72); transport "outputs-only; not the CE transport radius (DESIGN M2)" (P7:86); a choice resting on a cap-set corner "conditional on the cap estimate" (P7:25); E6 fit read in R-H2b order (P7:83). No R, χ_k or d* stated from an estimate.
- **R-H11: PASS.** "1 seed (5), CE only: preliminary and interim" (P7:29); produced fact "both 1 seed, CE, preliminary" (P7:169); seen-vs-fresh is "(E5's bias plus scatter)" without explanation (P7:84).
- **R-H12: PASS (notes).** Numbers trace (F20 files pinned and checked; AF4; code lines). Planned provenance P7:149–155 covers scripts, contract, check_repro, F20 files, state pins, TF32 settings, generator seeds (P7:80). Notes: (i) "the state and batch pins" (P7:153) gives no batch hash; P4 rev 6 recorded the replay indices with a token-tensor md5 and the d_SOAP pins (6c6fbf1a…, 76869d38…), which item 3's (r0)/corner a rests on; restore both. (ii) `a1s3_split.py` "(dd0ce4ed…, as modified)" (P7:150): dd0ce4ed is the unmodified file; record the modified md5 (start/end md5s cover it at run time). (iii) `runq.sh` (P7:147) is not in the md5 list.
- **R-S1: PASS.** "decrease", not "gain", for Δ(K); "cap-set" one term with the code's "edge-bound" defined (P7:75).
- **R-S2: PASS (note).** P7:79 "the window spread (disjoint K-windows by age) as an upper envelope": windows by age mix drift (age), scatter and E5; nothing shows the spread bounds dec_F(I_K)'s error. Say "reported as a spread; what it bounds is not shown" (P4 round 5's "limits nothing").

## 4. Off-row (brief)
1. "11 per state" (P7:57) and "11 directions" (P7:138): the list at P7:58–63 is r0, r1, m-T, m-K, o × 5 lags, ref = 10. Fix the count or name the 11th.
2. T* and N_eff (§1, χ note): define v_pool as v/N_eff or add N_eff (MEMORY_GAIN:234). Theory row.
3. Precision of the ranked quantity dec_F(I_K)/cost(K) for K ≥ 2 (seen batches, E5) is still stated only through Δ(1)'s draw error (P7:78); theory admin, R-H2a.

VERDICT: PASS

Required fixes (minimal; none is a hard-item FAIL on this row):
1. P7:153: give the replay batch indices with a token-tensor md5 and the d_SOAP pins (θ_150 6c6fbf1a…, θ_500 76869d38…), as P4 rev 6 did; P7:150 record the modified `a1s3_split.py` md5; add `runq.sh` to the md5 list.
2. P7:79: replace "as an upper envelope" with "reported as a spread; what it bounds is not shown".
3. P7:74–75: carry ACCOUNTS (7)'s "undetermined at K = 24/32" where ρ̂₂₄ and ρ̂₃₂ disagree on edge membership.
4. P7:57, P7:138: correct "11" to the itemised 10, or name the 11th direction.
5. (Notes) P7:167: "kernel read in weight space (ΨᵀΨ/n)"; P7:22/P7:46: N_eff in T* or v_pool defined as v/N_eff; P7:158–163: MEMORY_GAIN §7 is design guidance, not theory.

R-H0b: PARTLY_MEASURED
ROW: PASS

---
## Gate binding lines (knowledge admin k5, 2026-11-30; NOTE_FORMAT.md, G1 INSTALL.md §3). Contract md5 ecec34f603af61446a84ef417b4a3f8d; this appends to my last audit of this contract and changes no verdict.
DECISION: T_avg, K and L for the late-phase design, each by its own rule
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | SOAP's step is inside the root-test estimate on both sets, at about 0.4 of the distance to the estimated edge along its own direction.
R-H0b: PARTLY_MEASURED
SIGN gate=P7 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:k5 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0b
ROW: PASS
SIGN gate=P7 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

---
## Round 1 on rev 4 (full first round of this revision), knowledge admin knowledge_admin:km (fork of the calibrated knowledge master), 2026-11-30
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
Frame diff read: CHARTER (node 62316800 approval; "Signed work moves at once"; node for OH1v4_MSE, "T-c or P6 may use idle GPUs within the same node time if signed by then") and SWARM_SETUP §0c (standing jobs, debt_check). Neither changes this row; the node line bears on the contract's Compute bullet (L36), which quotes it correctly.
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md, md5 ee09516ddd54f0794d30dfe3e42bb477 (verified), 48 lines. Earlier rounds: this note (k5, rev 3 ecec34f6…, PASS).

### RULINGS (verbatim, $SCRATCH/hn_logs/held/masters/knowledge/RULINGS.md)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: "the cap is the edge of R, never an option; 0.999·ρ̂₃₂ is a labelled guard" (L7); "Nothing is tightened past the cap" (L14); k = 400 read "at the capped scale … [cap-set], reported separately" (L25).
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — obeyed for what it binds: the lagged operator is "**[stand-in: kernel lag L]**" (L24), never the theory's kernel; owner's lagged-kernel ruling (CHARTER L393, "its error measured against the current kernel at each lag; that error sets L") is what ê(L) measures, "under the current G_k" (L11).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Φ₁ is the order-1 objective, "[O3; Φ₁, R dropped]" (L10), used as a design error measure, not a result about the best step.
- L191 "Anything about more than one step or about the final loss." — obeyed: one-step quantities only (L7); predictions "fact-based" (L28).

### R-H0p (whole contract): PASS
- The decision option (L by rule ê(L) < 0.2) claims: the lagged operator is a labelled stand-in whose error is read against the current kernel (allowed: owner L393); the 0.2 is rev 3's disclosed precision (interim, charter §5.4); the cap stays the edge of R with the 0.999 guard labelled (allowed, CHARTER L391, L395). No reference optimizer, no bar, no end loss as theory, no Gaussian, no per-mode trust level. The theory master's held identity is explicitly "**not** relied on" (L17). The fallback "L = 10 stands" is labelled "preliminary, conservative" (L14). It opens with a why question (L3), as the owner asked (CHARTER L396).

### R-H0b (first): PARTLY_MEASURED — PASS
Searched: RUNS.md rows p7_item1_smoke, p7_item1, p7_item2_smoke, p7_item2, p7_item3_smoke, p7_item3; `$SCRATCH/hn_logs/bso_P7_item2/` (item2.log md5 0fef0d09…, out/results.json md5 3c2cd0b7…, both re-checked); F16, F17, F20, F21, KG2, KG3; P7_theory.md L223–245.
- What exists: item 2 measured e(L) (unscaled, O3 excess) and dec_F at the scaled point at k ∈ {150, 400, 500, 550} × L ∈ {0, 5, 10, 30, 100} with CG capped at 250 iterations. No reading of Φ₁ at the scaled point η*_L u_L exists, and `out/tensors/` is empty (checked: the directory has no files), so u_L must be recomputed — as the contract says (L18).
- The re-measurement of e(L) at {400, 500, 550} × {0, 5, 10, 30} states what changes and why: "a converged solve, and the error of the scaled step" (L44); the item-2 solves stopped at relative residual 0.117–0.252 (k = 400–550, L ≤ 30; results.json `cg_residuals` "250"), so the label changes from "CG-250 stand-in, solver-limited" to "converged to 0.05". Why it can change the answer: rev 3's rule reads e(L) (unscaled) while the realised decreases do not track it (P7_theory.md L231–235). Valid under R-H0b.
- Numbers quoted, checked against results.json / item2.log / notes:
  - "e(L) grows from 0.037 to 2.30 (k = 500/550)" (L3): k = 500 e(5) 0.0369, e(10) 0.1798, e(30) 2.2982; k = 550 e(5) 0.0100, e(10) 0.0369, e(30) 0.4439. The pair 0.037 → 2.30 is k = 500 (L = 5 → 30); at k = 550 e(30) is 0.444, not 2.30. **Text fix 1.**
  - "the realised one-step decrease barely moves with the lag up to L = 30" (L3): k = 500 dec_F (cap32) 1.4464/1.6211/1.7960/1.6457e-3 at L = 0/5/10/30 (boot sd 2.4–2.9e-4); k = 550 7.0845/7.2169/7.4412/8.7732e-4 (boot sd 1.6–1.7e-4). The changes are up to +24% and upward, each within about one bootstrap sd (as P7_theory.md L224, L230 read them). "Barely moves" should carry the sd. **Text fix 2.**
  - "The lagged directions are interior there" (L3): k = 500, 550, L = 0–30: smax not hit (no "hi"), m32 0.45–0.67 (item2.log L65–72, L84–91) ✓; consistent with the p7_item2 observation "(o) inside the region at k = 500/550".
  - "(m32 0.989/0.981/0.983, item 2)" at k = 400, L = 0/5/10 (L25): item2.log L44, L46, L48: 0.9893 / 0.9811 / 0.9827, all "hi" (cap-set) ✓. (At L = 10, cap24 is not cap-set, m32 0.6757 — the contract's reading uses cap32, as item 2's ratios do.)
  - "which gave L = 10 late" (L10): results.json L_chosen 0/0/10/10 at k = 150/400/500/550 ✓.
  - "RUNS.md L382, SCORED 71664c4, missed" (L43): RUNS.md L382 is the p7_item2 row ✓; `git log 71664c4` "SCORED p7_item2 missed" ✓; P7_theory.md L245 ✓.
  - "P7_theory.md L223–235" (L3) ✓ (the lag readings and the "e(L) bounds the error of the operator's object, not the realized one-step decrease" reading).
  - "at 500 the per-flop figure of L = 30 is 2.86× that of L = 10" (L44): results.json per_flop 3.8280e-13 / 1.3420e-13 = 2.852. **Text fix 3** (2.85×).
  - "rev 3 L138: 1.8e13 for 5 × 250 products" (L34): rev 3 L138 ✓; 1.8e13 / 1250 = 1.44e10 ✓. Rev 3 md5 ecec34f603af61446a84ef417b4a3f8d ✓; rev 3 L19 "L is the largest lag with e(L) < 0.2" ✓.

### R-H0b+: PASS (note)
- The design's estimates against what is measured: the contract's ê(L) and e(L) are to be read only where the solve reaches residual < 0.05, labelled "solver-limited at residual r" otherwise (L14, L26), which answers the measured CGLS caveat (item 2: 0.12–0.25 at L ≤ 30 late; up to 2.03 at k = 150, L = 100, RUNS.md L382).
- Iteration estimate "630–800" (L35): my geometric fit to item 2's 64/250 residuals at the 12 grid points gives about 400–780 iterations to 0.05 (k = 550, L = 30 ≈ 400; k = 400, L = 30 ≈ 780), so 630–800 is the upper part of the range; the 2000 cap and 35-min bound cover it. Note only: say "about 400–800".
- Prediction "ê(L) ≤ e(L)" (L31) is a theory statement (O3), for the theory master; nothing in the facts contradicts it.

### Rest of the row
- **R-H2: PASS.** "u_L = −G_{k−L}⁺ḡ **[stand-in: kernel lag L]**" (L24); "Φ₁ … [O3; Φ₁, R dropped]" (L10); cap "min(η*, 0.999·ρ̂₃₂) [cap-set]" (L25); "The solve's error in ê is not bounded by its residual (G is ill-conditioned); readings are labelled \"solver-limited at residual r\"" (L26). No estimate stated as the quantity.
- **R-H11: PASS.** "item 2 … 1 seed, preliminary" (L18); produced "ê(L) and e(L) at late CE states with converged solves (1 seed, preliminary)" (L43); "L = 10 stands … (rev 3's result, preliminary, conservative)" (L14).
- **R-H12: PASS (notes).** Inputs traceable: `a1late_state.py` c823921c… (L23), replay checked against item 2's logged L_D to 1e-6 (L23); item 2 files by path and RUNS row. The modified `a1late.py` md5 is not given (code audit item, L39) — record it at commit, with the run's provenance block.
- **R-H14: PASS.** "P7 active, no move. Stuck loop: no." (L45); P4 merged into P7 (CHARTER L396; ON_HOLD L208) is not reopened; rev 4 changes the L rule with new evidence (item 2's scored miss, 71664c4) — a change, not a loop.
- **R-S1: PASS.** "kernel lag L", "current kernel"; no weight-basis direction called a mode.
- **R-S2: PASS (note).** "barely moves" without the sd (fix 2) slightly overstates flatness; otherwise claims are scoped to one seed and three states.
- SUMMARY coverage: P7 is a design task; it covers none of the "Unexplained differences" bullets of knowledge/SUMMARY.md (all are optimizer differences: SOAP/Adam/Muon). No COVERED tag follows from it.

VERDICT: PASS (knowledge row). Text fixes for the author (confirm against the diff, no full re-audit): (1) L3: "e(L) grows 0.037 → 2.30 at k = 500 (L = 5 → 30); at k = 550, 0.010 → 0.444"; (2) L3: "barely moves" → "changes by up to +24%, within about one bootstrap sd"; (3) L44: 2.86× → 2.85×; note: L35 iteration range "about 400–800"; record `a1late.py`'s md5 at commit.

DECISION: L for the late-phase design, read by the lag error of the scaled step with a converged solve
QUOTE: bs_optimizer/knowledge/RUNS.md | CGLS relative residual after 250 iterations is 0.117–0.209 at L=0 and up to 2.03 at L=100 (k=150), above F20 corner d's 0.053/0.072, so e(L) and the (o) decreases carry solver error
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Both full-data corners reach the region's edge or stay near it
R-H0b: PARTLY_MEASURED
SIGN gate=P7 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0b
ROW: PASS
SIGN gate=P7 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round (delta), rev 5 — knowledge admin knowledge_admin:km (fork of the calibrated knowledge master), 2026-11-30 (SWARM_SETUP §2a: R-H0p on the whole revision, then earlier findings against the diff)
RULES_AT: 1919c28 HEAD: 0a17ea7 FRAME_DIFF: read
Frame diff 1919c28..0a17ea7: CHARTER +3 (node approval ruling) and SWARM_SETUP +17 (§0a–§0c), as read in the rev-4 round; nothing new; neither changes this row.
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md, md5 b6e52d3fed5673cf167afe6d48c54f4f (verified). Diffed against rev 4 (ee09516ddd54f0794d30dfe3e42bb477). Numbers checked against `$SCRATCH/hn_logs/bso_P7_item2/out/results.json` (md5 3c2cd0b7536d76dcc74e6ca4fa82f8d4, re-verified), item2 block, k = 400/500/550.

### RULINGS (verbatim, $SCRATCH/hn_logs/held/masters/knowledge/RULINGS.md)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: "the cap is the edge of R, never an option; the step's scale is its line optimum on [0, 0.999·ρ̂₃₂(u)), the guard labelled (L391, L395)" (rev 5 L7).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: ê is "a labelled order-1 diagnostic" that "does not set L"; "[O3 + O4; Φ₁, R dropped; at η*_L ≈ 0.1–1, outside ρ̂₃₂ ≈ 0.007]" (rev 5 Method).
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — obeyed for what it binds: "G_{k−L} is a labelled stand-in … the current operator is G_k, the CE Gauss–Newton stand-in (rev 3), never the theory's kernel" (rev 5 L7); CHARTER L393 followed (error against the current operator sets L).
- L23 "No distributional form (no Gaussian) is assumed." — obeyed: precision by a paired, nonparametric bootstrap over F's sequences.
- L191 "Anything about more than one step or about the final loss." — obeyed: "one-step quantities only" (rev 5 L7).

### R-H0p (whole revision): PASS
- L is now read from r(L) = 1 − Δ_F(u_L)/Δ_F(u_0), the real-loss shortfall on F of the step the design takes (line optimum on A inside [0, 0.999·ρ̂₃₂(u))). In BEST_STEP terms: a measurement of a stand-in direction's one-step real-loss decrease inside the root-test estimate of R, with the cap the edge of R and the 0.999 guard labelled; the theory does not decide it (E7), and the contract says so ("not decided by the theory … measured"). Allowed.
- ê kept beside it, labelled outside ρ̂₃₂ and not setting L (E7: Φ₁ beyond ρ(u) has no relation to the loss). Allowed as a diagnostic.
- ESTIMATORS E11 "pending commit, not relied on" (WORKER_GUIDE §1(b)). Allowed.
- 0.2 disclosed as rev 3's interim precision (charter §5.4); no end-loss claim; no reference optimizer as a bar. No owner decision contradicted.

### Earlier findings (rev-4 round, text-only) against the diff
- T1 (k = 550 e(30) is 0.444, not 2.30): **fixed.** Rev 5 L3: "e(L) grows 0.037 → 2.30 (L = 5 → 30; at k = 550, 0.010 → 0.444)". results.json: k = 500 e(5) 0.0369, e(30) 2.2982; k = 550 e(5) 0.0100, e(30) 0.4439. Matches.
- T2 ("barely moves" → up to +24%, within ~1 bootstrap sd): **fixed.** Rev 5 L3: "changes by up to +24% from L = 0 to 30, within about one bootstrap sd". results.json k = 500: dec_F L0 0.0014464, max L10 0.0017960 (+24.2%), L30 0.0016460; boot sd 2.37e-4–2.94e-4. Matches.
- T3 (2.85×, not 2.86×): **fixed.** Rev 5 Lookups: "the per-flop figure of L = 30 is 2.85× that of L = 10 (item 2)". results.json k = 500 per_flop L30 3.8280e-13 / L10 1.3420e-13 = 2.852. Matches.

### R-H0b (re-check of the new numbers): PARTLY_MEASURED — PASS
- Re-measurement states its label change: "Label changed: 'CG-250, unpaired' → 'residual < 0.05, paired'" (rev 5 R-H0b), and why it can change the answer (rev 3 reads e(L) at a scale the step never reaches). Item 2 measured dec_F per (k, L) unpaired with CG-250; no paired shortfall and no converged solve exist in the facts, RUNS.md (L382 p7_item2) or the P7 logs. `out/tensors/` empty: recomputation needed (true).
- Checked against results.json:
  - "unpaired bootstrap sd (1.3e-4–4.1e-4, 10–30% of dec_F)": sd 1.35e-4–4.12e-4 over k = 400/500/550, all L; ratio 9.7%–30.3%. Matches.
  - "item 2's dec_F(100) is about half dec_F(0)" (k = 500): 7.536e-4 / 1.4464e-3 = 0.52. Matches.
  - "per-flop at L = 100 is 7.7e-13 against 3.8e-13 at L = 30" (k = 500): 7.678e-13, 3.828e-13. Matches.
  - k = 400 "cap-set at L = 0, 5, 10 at cap 32 (m32 0.989/0.981/0.983) and at L = 0, 5 at cap 24 (L = 10: m24 0.628)": cap_set True at cap 32 for L 0/5/10, m32 0.989/0.981/0.983; cap 24 cap_set True at L 0, 5; m24(L10) 0.628. Matches.
  - "O4's η* ≈ 1 is ~130× beyond ρ̂₃₂ ≈ 0.007 at k = 500/550": smax (0.999·ρ̂₃₂ in units of u) 0.0076/0.0072 at L = 0; 1/0.0076 ≈ 131. Consistent.
- Text-only findings for the author (no change to the decision, method or a hard item; confirm against the diff, no full round):
  - N1: "m32 0.45–0.67 at k = 500/550, L ≤ 30" — results.json gives 0.449–0.675 (k = 500 L = 5: 0.675; L = 10: 0.674). Write "0.45–0.68".
  - N2: "CG-250 solves (residual 0.117–0.252 at L ≤ 30)" — that range holds at k = 500/550 (0.117–0.253; k = 500 L = 5: 0.2526); at k = 400 L = 30 the residual is 0.399 (k = 400 L = 5: 0.247). Scope the range to k = 500/550 or give 0.117–0.399 over the grid.
  - N3: "s ≈ 0.003–0.005" — s_A at k = 500/550, L ≤ 30 is 0.0026–0.0052 (k = 500 L = 30: 0.00263). Write "≈ 0.0026–0.0052" or keep "≈" with that range.
- "about 400–800" iterations is the contract's own geometric fit (labelled), not a fact; not checked further.

### R-H0b+: PASS
- The precision claim (paired half-width ≤ 0.10) is a prediction, stated with its probability ("≥ 8 of the 10 … (50%)"), not taken for measured. Item 2's unpaired sd of dec_F is 10–30% of dec_F, so an unpaired r would carry an sd of roughly 0.15–0.4; the pairing over the same F sequences is what the contract relies on to reach 0.10, and the smoke prints r with its half-width before the run — the right check. No design estimate is stated against a measured value it contradicts.

### Rest of the row (delta: unchanged unless stated)
- R-H2: PASS — ρ̂₃₂ "the order-32 root-test estimate", cap-set readings "conditional on the cap estimate"; G_k "the CE Gauss–Newton stand-in"; never R or the theory's kernel.
- R-H11: PASS — "(1 seed, preliminary)" on the produced result; L = 10 "preliminary, conservative" where unresolved.
- R-H12: PASS — item 2 cited with RUNS.md L382 and results.json; a1late.py "md5 recorded at commit".
- R-H14: PASS — "P7 in active/ (STATUS 'done'; rev 5 reopens it). Stuck loop: no (new rule and new solver after item 2's scored miss)": new evidence and a new contract version.
- R-S1: PASS. R-S2: PASS — "why" question with three named candidates; no overstatement found.
- SUMMARY bullets: covers none (as rev 4).

R-H0b: PARTLY_MEASURED
SIGN gate=P7 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H0b
ROW: PASS
SIGN gate=P7 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round (delta), rev 5.1 — knowledge admin knowledge_admin:km (fork of the calibrated knowledge master), 2026-11-30 (SWARM_SETUP §2a)
RULES_AT: 1919c28 HEAD: 1a41f3c FRAME_DIFF: read
Frame diff 1919c28..1a41f3c: CHARTER +3, SWARM_SETUP +17 (the node-approval ruling and §0a–§0c, read before); nothing new; neither changes this row.
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c5321869b3ab7f76327a2af0af6 (verified). Diffed against rev 5 (b6e52d3fed5673cf167afe6d48c54f4f). Numbers re-checked against `$SCRATCH/hn_logs/bso_P7_item2/out/results.json` (item2 block).

### Diff rev 5 → 5.1: text only — confirmed
Changed: header/RULES_AT/status lines; rule bound worded as "paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound)"; A line search labelled "**[stand-in for the design's scale rule]**"; precision qualified "F-sampling only, given the steps fixed on A … one seed (preliminary)" plus a reading of r < 0; stability check "between the last checkpoint before the final iterate (1000, else 250, else 64) and the final iterate"; "(H1) … ḡ ∈ range(G) for the G of each solve"; E11 "committed 31d8cd8; ê diagnostic only, L does not rest on it"; STATUS "contract_pending_audit (rev 4); rev 5.1 replaces rev 4"; CHANGES 1–12 appended. No new measurement, method, cost or decision; the checkpoint fallback only defines the stability comparison when a solve converges before 1000 iterates. No new number except the three below.

### R-H0p (whole revision): PASS
Unchanged premise; the added stand-in label on the A line search and the "F-sampling only, conditional" precision tighten it. Cap = 0.999·ρ̂₃₂ estimate, lagged kernel a labelled stand-in, no end loss as theory.

### Rev-5 text items against the diff and results.json
- m32: rev 5.1 "m32 0.45–0.68 at k = 500/550, L ≤ 30". results.json cap 32, (o) L ≤ 30 at k = 500/550: 0.6702, 0.6753, 0.6741, 0.4488 / 0.4575, 0.4561, 0.4524, 0.4538 → 0.449–0.675. FIXED.
- CG-250 residual: rev 5.1 "residual 0.117–0.253 at k = 500/550, L ≤ 30; 0.399 at k = 400, L = 30". results.json: 0.2086, 0.2526, 0.1917, 0.2377 / 0.1165, 0.1767, 0.1518, 0.1776 → 0.1165–0.2526 (0.253 is the correct rounding; my rev-5 "0.252" truncated); k = 400, L = 30: 0.3985. FIXED.
- Step scale: rev 5.1 "s ≈ 0.0026–0.0052". results.json s_A cap 32, L ≤ 30, k = 500/550: 0.005183, 0.005032, 0.004867, 0.002629 / 0.003353, 0.003327, 0.003221, 0.002926 → 0.0026–0.0052. FIXED.

### Rest of the row: unchanged from rev 5 (no new fact, number or citation touching R-H0b+, R-H2, R-H11, R-H12, R-H14, R-S1, R-S2). SUMMARY bullets: covers none.

R-H0b: PARTLY_MEASURED
SIGN gate=P7 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0b
ROW: PASS
SIGN gate=P7 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## P7 closure contract (md5 8da77736c8b4d5f7f617f996b20be970), knowledge audit, job 20261214-055230_P7_audit_8c7c, 2026-12-14

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched: the contract states nothing about R, the best step, training or end loss (its L16), and no run is planned. R-H0p: PASS. The decision is P7's closure and the withdrawal of an unmeasured L = 10; the lagged solves are labelled stand-ins and the θ_500 split is called a readout.

R-H0b (first): PARTLY_MEASURED, PASS. INDEX and ASSETS read whole when this expert was made; re-opened here: DF5, DF27, DF40, DF41, DF43, DF72, F20, and a grep of facts/ for refresh and stale.
- Item 1 is DF41, item 3 is DF43, item 2's L is not readable (DF27, DF40, DF5, DF72). No fact measures the decrease lost by a reused structured operator against its refresh interval, so "Left open" (point 3) is not a re-measurement. No run and no product is planned.
- The trigger is met: the swarm task state for P7i2 is DONE (signed no-run contract 3dfcbaa9). STATUS.json still shows P7i2 as running; that file's status is older than the task state.

Row.
- R-H0b+: N/A, no estimator is designed or run.
- R-H2: PASS. Checked against the facts: G drift 0.135 to 0.01843 and T_avg 7.398–14.56 (DF41); K = 1 (DF43); information 0.01931 and operator 0.002847 at θ_500 (F20); 2324 / 2508 / 2530 / 2693 iterations (DF5). DF72's θ_400 counts (2280 / 2503 / 2597 / 2790) point the same way. The saved results.json md5s for p7r5_item2, p7_item1 and p7_item3 match the files. Point 3's counts are theory §5.11b's, not facts.
- R-H11: PASS, the status line labels every number 1 seed, preliminary, one-step, CE.
- R-H12: PASS, numbers cite fact ids, which carry run folder and commit.
- R-H14: PASS, P7 leaves HELD on its recorded trigger (something new: P7i2 DONE).
- R-H15: PASS. No SUMMARY bullet names P7 as its cover; R21 stays requested. The two bullets on P7's lagged solves end in COVERED with P7i2, which is now DONE: that is a knowledge SUMMARY edit (move the cover to P7i2.m1, which the contract's "Left open" names), not a defect of this contract.
- R-S1: PASS.
- R-S2: reported, non-blocking. (a) L21 "K = 1 per flop at θ_150 and θ_500": DF43 says θ_500 is not resolved between K = 1 and 2.

Wording (non-blocking). The theory line citations are off, at the draft commit too: THEORY.md:532 for Proposition 5.11 is at L544; :367 for Proposition 4.7a is at L376; :770 for the open lag row is at L782 ("value of an operator lag $L$"); :907 for row O3-a is at L920.

Verdict: PASS.
