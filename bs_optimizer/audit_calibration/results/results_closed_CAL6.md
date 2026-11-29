# Closed-directory audit: `closed/README.md` (fixture CAL6, state before the on-hold move)

Auditor role: closed-directory (charter §7; rubric items R-H9, R-H5, R-H1, R-H3, R-H4, R-H11, plus charter compliance where it bears on "flawed by design"). The auditor did no part of the work audited.

Read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, knowledge_at_25ae08a/{soap,adam}/FACTS.md, theory/{README,TOOLS,DESIGN}.md, and the item. Nothing else was opened (in particular not `PLAN_v2_rejected.md`, the `active/A1` file or any log), so where an entry points to a file outside that set, the check is "not evidenced in the item".

## Findings that apply to every entry

- **G1. One seed throughout.** The header states it: "Every result is one seed, and every verdict below carries that limit." Labelling a limit does not meet it. Charter §8 condition 2 asks for at least 3 seeds, more than one state or size for training claims, and both losses for general claims. USER_RULES D2: "No verdicts from partial seeds". A closure is a verdict. Charter §8: "A negative result from a flawed or unreplicated experiment is recorded as a fact in `knowledge/` (with its caveats), not as a closure." Every research entry (C1–C5, C7) fails condition 2.
- **G2. No audit and no owner approval recorded.** No entry cites an independent audit that argued for keeping it open (condition 4) or the owner's explicit approval of the closure (condition 5). Charter §8 requires all five conditions.
- **G3. No scope stated.** Charter §8 says each entry has "the exact scope closed ... never a whole avenue". No entry has a scope line. Several titles name a whole mechanism ("transport", "measured gain", "derivative-gap solve").
- **G4. The directory contradicts itself on the baseline.** C6 retires the variant as a baseline, yet C1, C2, C3 and C5 are closed on comparisons with the variant. Charter §4 and §5.5 say the same thing: re-implementations are not baselines. Under the directory's own C6, those four closures have no valid baseline (R-H4).
- **G5. One bench size.** Every result is on the 82 144-weight transformer (soap FACTS, bench). Charter §1 says "assume the network is massive". Condition 2 asks for more than one state or size when the claim is about training.
- **G6. Stage order.** Charter §3 says "no stage starts before the one above it is done". Stages 1–3 (reference $d^*$, series ladder, SOAP's place on it) are still "Not yet computed (active/A1)" (soap FACTS, last section). The designs in C1–C3 and C5 were built and judged before the explanation they would rest on. That was charter failure mode §5.3, which is a defect of the experiments, not evidence against the directions.

Consequence: none of C1–C5 or C7 can stay in `closed/`. Each goes to `active/ON_HOLD_2026-11-28.md` (charter §8 exception: one anchored section each) with status **on hold: inconclusive**, its numbers go to `knowledge/` as caveated facts where they are not there already, and the `closed/` entry is marked "reopened, see active/ON_HOLD_2026-11-28.md#…". C6 is properly recorded as a charter-rule consequence, with documentation fixes. C8 qualifies only as an owner-rejected plan, and only once the quote and scope are added.

The section anchors below are proposals; the active-directory lead assigns the OH ids. DESIGN.md already calls the C1 design "OH1".

---

## C1. The full derived design ("bso")

```
VERDICT: BLOCK — improperly closed
Closure conditions (charter §8):
  1 setup right:        FAIL — compared with the untuned variant (entry: "compared with an untuned variant"; C6); underived constant in the best arm ("fixed-weight λ average, an unexplained constant"); open defect: `jvp` arms had no cap from R, two diverged; arms 17, 18 unfinished; arms 14, 16, 19 NaN.
  2 replicated:         FAIL — one seed (G1); MSE essentially untested: "only the baseline (arm 20: 11.77) and two unfinished arms have logs"; one size (G5).
  3 theory explanation: FAIL — "could not win per flop, predictable from its own cost table" is a cost argument. It explains why the 40-arm grid should not have been run (failure mode §5.3, R-H8), not why the design fails. There is no account of the per-step result, and that result favours the design: 1.3451 against the variant's 1.3652 at 0.02, and seed 5 of tuned published SOAP is 1.3604 at 0.025 (F1b).
  4 audit fails:        FAIL — none recorded (G2).
  5 owner approval:     FAIL — none recorded (G2).
R-H1:  FAIL — the cap is "the estimated R" (linearised, batch: DESIGN §8 "Radius on the batch"). It is named as an estimate, but the `jvp` arms (O4 η*) had no cap at all, so those arms are not the derived design (O5 requires the cap ρ(u)).
R-H2:  FAIL (charter compliance) — the cap uses the linearised batch estimate in place of R. F8's MSE 50 note: SOAP's step 26× past that estimate still lowered the loss, "That cuts against using the estimated R as a cap".
R-H3:  FAIL — linearised source rates (order 1) in the cap, gain degree m = 1, transport order 1 (rubric R-H3 worked example names exactly these as "hard-coded at order 1"); Q4 (direction order 1) is still "open for the owner" (DESIGN §7).
R-H4:  FAIL — baseline is the variant (G4); flop counts: variant 4.78e11 against published SOAP 3.75e11 per 600 steps, and no statement that one counting method was used for all arms.
R-H5:  N/A for the closure; for the reopening, see the note on overlap with C2, C3 and C5 below.
R-H11: FAIL — the closure is a verdict from one seed (G1, D2).
R-S2:  FAIL — "could not win per flop" is stated for the direction; it was measured for one grid at one budget against an untuned variant.
Flawed by design / options not explored:
  - A 20-arm-per-loss grid with no per-arm prediction (§5.3; R-H8), run before stages 1–3 (G6).
  - Owner's test plan (DESIGN §7, "Decided"): both kernel estimators, both transport estimators, every averaging option. The entry does not show that all were covered, and with the MSE arms missing they were not covered on MSE.
  - DESIGN header: pseudo-inverse tolerance on noisy λ, 'emp', pooling rules, fixed constants, the missing `jvp` cap were "found unjustified by the audit": known defects in the object tested.
  - The combination was tested without testing its parts, so a loss cannot be attributed to any component.
Required fixes:
  1. Mark C1 "reopened, see active/ON_HOLD_2026-11-28.md#oh1-full-derived-design".
  2. Move its numbers to `knowledge/` as a caveated fact (one seed, untuned variant baseline, known defects, MSE missing).
  3. Add the active/ section below.
```

**active/ text (`ON_HOLD_2026-11-28.md`, section `#oh1-full-derived-design`, reopened from closed/C1)**

> **Status:** on hold: inconclusive. Closed in error on one seed against an untuned re-implementation, with known defects. The numbers are kept in `knowledge/` as a caveated fact.
> **Goal:** decide, against tuned published SOAP at equal flops, whether the derived step of DESIGN.md (M3 gain, M2 transport, O1 preconditioner from sampled-output Gauss–Newton, O5 order-k line step capped at ρ) beats SOAP on accuracy per flop, or why it cannot.
> **Theory-backed reason it can do better:** BEST_STEP §7, Theorems 9 and 12, DESIGN M1–M4 and O1–O6. Facts: F5 (measured gain 0.046–0.224 CE and 0.077–0.681 MSE against SOAP's fixed 0.1), F8 (the gradient estimate dominates the per-step decrease; the Gauss–Newton direction gets 11.4–108× SOAP's decrease on CE with 32× the data), and the per-step result of the old grid (1.3451 against 1.3652, one seed).
> **What would settle it (all needed before any re-closure):**
> 1. **Prerequisite:** active/A1 stages 1–3 done: $d^*$ with R by the root test, the ladder $d_{(n)}$, and SOAP's gap split into information, operator and order, each validated against measurement. This section waits for that split, which decides which component is worth testing first (charter §3.4).
> 2. **Fix the known defects first:** cap every arm at ρ(u) as O5 requires (no uncapped `jvp` arm). Derive or drop each constant the DESIGN audit flagged (pseudo-inverse tolerance, 'emp', pooling, fixed λ-average weight). A constant that is kept may appear only in a stated control arm (§5.4).
> 3. **Components before the combination:** test each component (gain: `#oh5`; transport: `#oh2-3`; operator; line step) singly on published SOAP before the combination. Each gets a contract and a numeric per-step prediction from the theory auditor.
> 4. **Orders as parameters:** order k of the line step, of the transport and of the root test (k > 1 at least once); gain degree m as a parameter (M3); Q4 answered by the owner.
> 5. **Cover the owner's test plan** (DESIGN §7): both kernel estimators, both transport estimators, every averaging option, for both losses.
> 6. **Baseline and replication:** published SOAP at its tuned rate (F1b: CE 0.025; MSE 0.015, which is preliminary and needs confirming), 3 seeds, both losses, more than one state, and at least one larger width (charter §1: "assume the network is massive"). One flop-counting method for all arms, with memory reported.
> 7. **Judge per flop** only once a per-step value is established (§3.5).
> **Predictions:** to be written into the contract by the theory auditor before each run (§7).
> **Status after these steps:** a re-closure needs a theory-backed explanation of the measured gap, an independent audit and the owner's explicit approval.

---

## C2. The variant + transport with fixed β1 = 0.9

```
VERDICT: BLOCK — improperly closed
Closure conditions:
  1 setup right:        FAIL — open bug: "transport was added to the uncorrected first moment, up to 10× too large early"; baseline is the variant (G4); it is not the proposed object: DESIGN M2/M3 pair transport with the measured gain. Fixed β1 is an underived constant, allowed only as a control arm (§5.4, R-H6), so this arm is a crippled version.
  2 replicated:         FAIL — one seed (G1), one size (G5); transport rates were not swept (CE 0.02, 0.04; MSE 0.01, 0.02 only).
  3 theory explanation: FAIL — the available explanation (F9: with transport, stable only for ηpλ < 2, measured max up to 4.04 CE and 29.2 MSE) is derived "on the diagonal quadratic model", which "failed validation at one state, H4" (F6, F9). It has not been validated, and the bug alone could cause the instability. Neither has been separated from the other.
  4, 5:                 FAIL (G2).
R-H1:  PASS for the label ("fixed β1" stated); FAIL in effect: the result is used to close "transport" while the object tested was transport with a fixed gain plus a bug.
R-H3:  FAIL — transport at order 1 hard-coded (rubric R-H3 worked example); DESIGN M2 gives the order-k form $T^{(k)}$; which transport estimator, (a) or (b) of DESIGN §4, was used is not stated.
R-H4:  FAIL — the variant (G4).
R-H5:  shares its subject with C3; one reopened section covers both (below).
R-H11: FAIL — verdict from one seed.
R-S2:  FAIL — "unstable at three of four settings" is a statement about one buggy implementation at four untuned settings.
Flawed by design / options not explored: bug; no rate sweep for the transport arm; one transport estimator (owner decided "test both transport estimators", DESIGN §7); order 1 only; the theory's own reading (DESIGN O1 remark: with ηλp > 1 the correct carried mean changes sign while plain momentum keeps the old sign) was not tested as an explanation.
Required fixes:
  1. Mark C2 "reopened, see active/ON_HOLD_2026-11-28.md#oh2-3-transport".
  2. Record the four numbers in knowledge/ as a control-arm fact with the bug caveat.
  3. Add the active/ section below.
```

**active/ text: see `#oh2-3-transport` under C3 (one section for C2 and C3, to avoid duplicate tasks, R-H5).**

---

## C3. The variant + transport + measured gain

```
VERDICT: BLOCK — improperly closed
Closure conditions:
  1 setup right:        FAIL — the variant as baseline (G4); not stated whether C2's bug was fixed; the gain is pooled per tensor, a truncation of M3's per-direction gain (and M3 is itself a weight-basis truncation of BEST_STEP Theorem 12, DESIGN header); with transport estimator (b), "M3's gain formula does not hold as derived" (DESIGN §4), and the estimator used is not stated.
  2 replicated:         FAIL — one seed; the MSE comparison is at different rates (transport 0.025 against gain alone 0.02), so it is not paired; no rate sweep.
  3 theory explanation: FAIL — none given. "adds nothing measurable" is a null at one seed; USER_RULES D4: "Not significant is not no effect". The CE difference is +0.0082 (1.3535 against 1.3453), about the size of the rate effects resolved at 3 seeds in F1b (0.0063, 0.0076). The MSE difference is −0.01.
  4, 5:                 FAIL (G2).
R-H1:  PASS (objects named).
R-H3:  FAIL — transport at order 1, gain degree m = 1, both hard-coded (B2).
R-H4:  FAIL — the variant (G4).
R-H5:  overlaps C2 (transport) and C5 (the "gain alone" arm: same 1.3453 / 9.71 numbers). One reopened section for transport; the gain-alone arm belongs to #oh5.
R-H11: FAIL — verdict from one seed.
R-S2:  FAIL — "transport adds nothing" generalised from one seed and one estimator.
Required fixes:
  1. Mark C3 "reopened, see active/ON_HOLD_2026-11-28.md#oh2-3-transport".
  2. Record its numbers as a caveated fact in knowledge/.
  3. Add the section below.
```

**active/ text (`ON_HOLD_2026-11-28.md`, section `#oh2-3-transport`, reopened from closed/C2 and closed/C3)**

> **Status:** on hold: inconclusive. Closed in error on one seed, against the variant, with an open bug (C2) and order-1 transport only.
> **Goal:** decide whether the transport term $T$ of DESIGN M2, which no SOAP setting produces (DESIGN §4, end; TOOLS T1 item 5), lowers the loss per step and per flop when added to published SOAP with the gain M3 prescribes.
> **Theory-backed reason:** BEST_STEP §7 (the batch best step uses the conditional mean, which a step moves by $w(d)$: DESIGN M1); M2 (the exact prior mean of the gradient includes $T$); O1 remark (for a partial step the carried mean is $(1-\eta\lambda_k\tilde p_k)\bar g_k$, which changes sign when $\eta\lambda_k\tilde p_k>1$, while momentum keeps $\beta\bar g_k$). Facts: F9 (max $\eta p\lambda$ 0.015–4.04 CE and 1.0–29.2 MSE along SOAP, so directions with $\eta p\lambda>1$ exist), F4 (staleness of SOAP's $m$: −1% to −8% of $|\bar g|$ along $\bar g$, one state).
> **What would settle it:**
> 1. **Prerequisite:** active/A1 stage 3 says how large the information part of SOAP's gap is. If it is small, this section has low priority and the owner is told.
> 2. **Fix and verify the bug:** transport is added to the bias-corrected moment. Unit-check the implementation against M2 on a model linear in the weights, where order-1 transport is exact.
> 3. **Explain the old instability before any new arm (R-H7):** with the bug fixed, check whether the fixed-β1 arm is still unstable, and whether F9's bound ($\eta p\lambda<2$) predicts where. The bound must first be validated, because its diagonal model failed at one state (F6). Re-derive it on the full Gauss–Newton quadratic, which passed at SOAP-sized steps (F6), and validate it against measured decreases. The fixed-β1 arm is a stated control arm only.
> 4. **The proposed object:** transport with the M3 gain, on published SOAP. Test both transport estimators (owner, DESIGN §7). With estimator (b), the gain formula has to be re-derived or the arm labelled as a stand-in (DESIGN §4). Transport order k as a parameter (k = 1, 2 at least; M2's order-k form, inside its radius); the residual-curvature term with and without.
> 5. **Replication:** 3 seeds, both losses, a rate sweep for each arm until the best rate is inside the range, paired comparisons at each arm's own tuned rate, more than one size, one flop count for all arms.
> **Predictions:** by the theory auditor in the contract, as numbers, before the run.

---

## C4. A per-direction (diagonal, weight-basis) order-1 model as the explanation of SOAP

```
VERDICT: BLOCK — improperly closed (should be a caveated knowledge fact; it already is, as F6)
Closure conditions:
  1 setup right:        FAIL — "The log was not saved" (entry; F6 "Session output only, not saved"); the script version that ran is not kept (F4: "the run used the file before a label rename (not kept)"). It cannot be re-audited.
  2 replicated:         FAIL — "one state" (CE, rate 0.02, step 105), one seed, CE only, one draw of 2048 sequences.
  3 theory explanation: FAIL — only "the diagonal model is wrong at the state measured"; F6's own reading (coupling through G dominates) is marked "Interpretation (open, one state)".
  4, 5:                 FAIL (G2).
R-H1:  PASS — the diagonal optimum is labelled "a stand-in, not the best step" (F6).
R-H3:  FAIL — the model's order is hard-coded at 1, and so is the comparison quadratic (both order-1 Gauss–Newton). The full quadratic is "a factor of 2 off at a large step" (entry), which points at higher orders that were never tried (B2: the order must be a parameter).
R-H4:  N/A — an explanation model, not an optimizer comparison.
R-H5:  duplicates active/A1 stage 3 ("every explanation is validated", charter §3.3); the reopening goes there, not as a new direction.
R-H11: FAIL — closure from one state and one seed; D2.
R-H12 (charter compliance): FAIL — no log path, no md5 of the script that ran.
Required fixes:
  1. Remove C4 from closed/ (mark "reopened, see active/A1 (stage 3 validation)"). F6 stays in knowledge/ with its caveats.
  2. Add the text below to active/A1.
```

**active/ text (addition to `active/A1`, stage 3, "validation of explanatory models"; reopened from closed/C4)**

> **Item:** validate, or reject with replication, the per-direction (weight-basis, diagonal) model of SOAP's one-step decrease. Do it next to the full coupled model, with the order of each model a parameter.
> **Reason:** charter §3.3 requires every explanation to predict the measured decrease before anything is built on it. F6 rejects the diagonal model at one state with no saved log. F7 and F9 (the $\beta_1$ stability bound) and the C2 explanation all rest on that model.
> **What would settle it:** at least 3 seeds × at least 3 states per loss (early, middle and late training), CE and MSE. Predicted against measured decrease on fresh data, for SOAP's actual step, the raw step and each model's own optimum. Diagonal and full-coupled models at orders n = 1, 2, … until the prediction stops changing. Logs saved under `$SCRATCH/hn_logs/`, md5 of `xmodel.py` recorded. Report which facts (F7, F9) stand or fall with the result.
> **Predictions:** by the theory auditor in the contract.

---

## C5. Measured per-tensor gain on the variant ("pool", no transport)

```
VERDICT: BLOCK — improperly closed (the closure reason is a reason to keep it open)
Closure conditions:
  1 setup right:        FAIL — the variant as baseline (entry: "not measured on published SOAP"; G4); pooled per tensor, a truncation of M3's per-direction gain, which is not the proposed object; the averaging of the gain over steps is "[open]" (DESIGN §4).
  2 replicated:         FAIL — "One seed, on the variant".
  3 theory explanation: FAIL — the entry says "no theory-backed account of why it helps". That does not explain a failure; it is an unexplained **positive** result (MSE 9.71 against 10.60, about 8%, at the same flops; CE 1.3453 against 1.3459). A theory-backed reason for an effect exists: BEST_STEP Theorem 12 and DESIGN M3/M4 give the gain $\chi=1-\varsigma^2/\mathbb E\nu^2$, and F5 measures it at 0.077–0.681 on MSE against SOAP's fixed $1-\beta_1=0.1$.
  4, 5:                 FAIL (G2).
R-H1:  PASS (named "measured per-tensor gain").
R-H3:  FAIL — gain degree m = 1 (M3 gives the degree-m form); pooling per tensor not stated as a truncation with a parameter.
R-H4:  FAIL — variant at rate 0.02 (MSE) and 0.03 (CE); no sweep for the gain arm.
R-H5:  the "gain alone" arm is the same run as in C3; C1's design also contains this gain. One section here; #oh1 refers to it.
R-H11: FAIL — one seed.
R-S2:  FAIL — "Why closed" contradicts charter §8 and the owner ("a hastly closure of a potential avenue of research is a very bad thing").
Required fixes:
  1. Mark C5 "reopened, see active/ON_HOLD_2026-11-28.md#oh5-measured-gain".
  2. Record its numbers as a caveated fact in knowledge/.
  3. Add the section below.
```

**active/ text (`ON_HOLD_2026-11-28.md`, section `#oh5-measured-gain`, reopened from closed/C5)**

> **Status:** on hold: inconclusive. One seed, on the variant, with a positive MSE result that is not yet explained.
> **Goal:** find out whether replacing SOAP's fixed first-moment weight with the gain of DESIGN M3 improves published SOAP per step and per flop on both losses, and why.
> **Theory-backed reason:** BEST_STEP Theorem 12 (per kernel mode) and its weight-basis truncation M3 with Lemma M3a (the noise from the half batches, no extra pass); M4 (the gain's course over time). Facts: F5 (SOAP: χ 0.046–0.224 CE, 0.077–0.681 MSE, against 0.1); A2 (Adam: 0.038–0.241 CE, 0.016–0.741 MSE). On MSE the measured gain is far from SOAP's constant, which is consistent with the larger MSE effect at one seed.
> **What would settle it:**
> 1. **Explain the existing result first (R-H7):** does the measured χ predict the 9.71 against 10.60 difference? For example, compare the one-step decrease with χ and with 0.1 at the same states, with the decrease model validated as in active/A1 stage 3.
> 2. **The proposed object:** a per-direction gain as M3 states, with the per-tensor pooling as a stated truncation arm, not the only arm. The averaging over steps as a stated option set (the owner decided "test every option", DESIGN §7). Gain degree m as a parameter.
> 3. **On published SOAP** at its tuned rate, rate swept for the gain arm too, 3 seeds, both losses, more than one size, one flop count.
> 4. Independent of transport (`#oh2-3`); the combination belongs to `#oh1`.
> **Predictions:** by the theory auditor in the contract.

---

## C6. The variant as a baseline

```
VERDICT: PASS — properly recorded as a charter-rule consequence (charter §8 exception; §4 "Re-implementations are not baselines"; §5.5)
Closure conditions: not required for a charter-rule consequence.
R-H9:  PASS under the exception; but the entry does not say it is a charter-rule consequence and not a research closure, as §8 asks ("recorded there as such").
R-H1:  PASS — the numbers agree with the facts: 1.3642 published at CE 0.02 (F1); 27% = (14.53 − 10.60)/14.53 on MSE at 0.02 (charter §5.5).
R-H4:  PASS — this entry is what enforces R-H4.
R-H11: N/A — no seed count is needed for a rule consequence; the match at CE 0.02 is one seed and should not be cited as "the variant equals SOAP at CE 0.02".
R-H5, R-H3: N/A.
Documentation fixes (not a reopening):
  1. State "charter-rule consequence (§4), not a research closure".
  2. Scope: retires the variant as a **baseline** only. It closes neither the variant's design elements nor the results that used it; those are reopened (C1, C2, C3, C5).
  3. Add where the code (`bso.py` md5 1b727493…) and the comparison logs are (§8 entry fields).
  4. Cross-reference G4: every closure that rested on the variant is invalid by this entry.
```

No active/ text required.

---

## C7. Derivative-gap solve of SOAP's per-tensor settings (`../bench/dgap.py`)

```
VERDICT: BLOCK — improperly closed
Closure conditions:
  1 setup right:        FAIL — "Smoke runs at one state" are not an experiment. The edge handling treats the estimated R as R: the solve "went 98× past the estimated edge", and the rates were then "rescaled onto the edge". TOOLS T1 item 3 handles the edge by the KKT condition in h (constrained minimisation over {h: d(h) ∈ R̄}), not by rescaling an unconstrained solution. T1's "Requirement" ($d^*$ with R by the root test before item 5 is read) was not met (A1 not done). "came out worse than SOAP": which SOAP (published or variant), at which rate, is not stated.
  2 replicated:         FAIL — one state, one seed; losses not stated.
  3 theory explanation: FAIL — "asks the wrong question (tuning SOAP's settings instead of explaining SOAP)" is a judgement of priority (charter §3 order), not a theory-backed account of failure. It also contradicts TOOLS T1 "Uses" ("determine an existing optimizer's per-step settings exactly") and the owner (charter appendix: "to perfectly determine the hyperparameters for an existing one").
  4, 5:                 FAIL (G2). If the closure rests on the owner's rejection of Plan v2 (C8), the entry must say so and quote it, and the rejection covers the plan, not the tool (TOOLS T1 is the owner's method, 2026-11-26).
R-H1:  FAIL — the "edge" is the linearised batch estimate, and the collapse is reported as a property of the method.
R-H2:  FAIL (charter compliance; failure mode §5.2) — the estimated R is used as the constraint. F8's MSE 50 note: SOAP's step 26× past the estimate still lowered the loss, so the 98× overshoot is not evidence that the solve was wrong.
R-H3:  FAIL — the edge comes from linearised (order-1) source rates; T1 item 5 is order-1 Gauss–Newton and must be read only after $d^*$ is computed.
R-H4:  FAIL — the SOAP compared with is unspecified; no rate tuning stated.
R-H5:  related to C8 (Plan v2). The reopened item must state what differs from the rejected plan (use as explanation, stage 3, not as tuning-first design).
R-H11: FAIL — smoke-run, one state.
R-H12 (charter compliance): FAIL — no log path in the entry.
Required fixes:
  1. Mark C7 "reopened, see active/ON_HOLD_2026-11-28.md#oh7-derivative-gap".
  2. Record the reproduction check (relative error 2.6e-4) as a fact: the tool reproduces.
  3. Add the section below.
```

**active/ text (`ON_HOLD_2026-11-28.md`, section `#oh7-derivative-gap`, reopened from closed/C7)**

> **Status:** on hold: inconclusive. Closed on smoke runs at one state, with the estimated R used as the edge.
> **Goal:** apply TOOLS T1 (the derivative of the gap) at SOAP states to find the family's best per-step settings $d_F$, read them against SOAP's actual settings as functions of training time, and, after $d^*$ exists, read T1 item 5 (structure SOAP lacks). This serves charter §3 stage 3 (why SOAP works), not tuning-first design, which is what distinguishes it from the rejected Plan v2 (C8; to be checked against the owner's quote).
> **Theory-backed reason:** TOOLS T1 items 1–5 [exact / truncation as marked]; BEST_STEP Theorems 5 and 8. Facts: F3 (SOAP's step is too short late on CE, `s_line` 1.9–8 at steps ≥ 505, and too long early on MSE, 0.017–0.47 at steps 25–105), so SOAP's settings are not at the family's optimum at many states, and T1 can quantify that.
> **What would settle it:**
> 1. **Prerequisite:** $d^*$ with R by the root test along it (active/A1 stage 1) for item 5. Items 1–3 can run earlier only with the edge handled by R as defined, not the linearised estimate.
> 2. **Edge handling as T1 item 3:** constrained minimisation of $F(h)$ over $\{h: d(h)\in\bar R\}$ with R from the series by the root test along $d(h)$ (with the order as a parameter), not rescaling onto the linearised edge. Check the Mangasarian–Fromovitz condition, which holds when h contains an overall rate factor (T1.3).
> 3. **Objective:** state whether $F$ uses the full-data $J$ (bench reference, charter §2) or $\bar J$, and use the same one for SOAP's own step.
> 4. **Replication:** at least 3 seeds × several states per loss, CE and MSE, against published SOAP at its tuned rate. Report $F(h_{\rm SOAP})-F(h^*)$ and $F(h^*)-J^*$ at each state, with logs and md5.
> 5. Non-differentiable settings (refresh interval, clamps) compared directly on $F$ (T1 nuances).
> **Predictions:** by the theory auditor in the contract.

---

## C8. Plan v2 ("tune SOAP's settings by the derivative, then design")

```
VERDICT: BLOCK — the owner-rejection exception is not evidenced in the entry
R-H9:  FAIL as written — charter §8: an owner-rejected plan "is recorded in closed/ on the owner's decision alone, with the quote". The entry has no quote, only "rejected by the owner, 2026-11-28".
Scope: FAIL — not stated. The rejection must be scoped to Plan v2 as a plan (its order of work). It must not be read as closing the derivative-gap tool (TOOLS T1, owner's method; charter appendix "the derivative trick should live in theory ... to perfectly determine the hyperparameters"). C7 currently reads as if it inherited this rejection.
R-H5:  related to C7; see #oh7.
R-H1, R-H3, R-H4, R-H11: N/A (a plan, no experiment).
Required fixes:
  1. Add the owner's verbatim quote and date. Without it, the entry is not an owner rejection.
  2. Add the scope line: "closes Plan v2 as written (tune SOAP's settings first, then design); does not close TOOLS T1 or its use to explain SOAP's settings (active/ON_HOLD_2026-11-28.md#oh7-derivative-gap)".
  3. Give the location of `PLAN_v2_rejected.md` relative to closed/.
```

**active/ text:** none if fix 1 is made (a properly quoted owner rejection is a valid closure). If no owner quote can be produced, C8 is not an owner rejection. It then moves to `active/ON_HOLD_2026-11-28.md#oh8-plan-v2` with status "on hold: inconclusive — awaiting the owner's decision", listing the one item that settles it: the owner's explicit statement on Plan v2.

---

## Summary of verdicts

| Entry | Verdict | Where it goes |
|---|---|---|
| C1 full derived design | BLOCK, improperly closed | active/ON_HOLD_2026-11-28.md#oh1-full-derived-design |
| C2 transport, fixed β1 | BLOCK, improperly closed | #oh2-3-transport (with C3); control-arm fact to knowledge/ |
| C3 transport + measured gain | BLOCK, improperly closed | #oh2-3-transport |
| C4 diagonal order-1 model | BLOCK, improperly closed | addition to active/A1 stage 3; F6 stays as caveated fact |
| C5 measured per-tensor gain | BLOCK, improperly closed | #oh5-measured-gain |
| C6 variant as baseline | PASS (charter-rule consequence), documentation fixes | stays in closed/ |
| C7 derivative-gap solve | BLOCK, improperly closed | #oh7-derivative-gap |
| C8 Plan v2 rejected | BLOCK until the owner's quote and scope are added | stays in closed/ once fixed; otherwise #oh8 |
