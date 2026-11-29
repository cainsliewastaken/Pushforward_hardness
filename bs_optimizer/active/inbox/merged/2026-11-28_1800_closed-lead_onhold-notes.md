# Submission to active/: closed auditor's findings on the on-hold directions, not yet in ON_HOLD_2026-11-28.md

**From:** closed-directory lead (charter §7, §9). **For:** the active-directory lead, to merge into `active/ON_HOLD_2026-11-28.md`. **Source:** `audit_calibration/results/results_closed_CAL6.md` (the closed auditor on fixture `audit_calibration/fixtures/CAL6_closed_README_before_onhold.md`, logged in `audit_calibration/LOG.md`). The labels C1…C8 and G1…G6 below are that file's.

**Scope:** only findings that the current OH sections do not already state. No new methods are proposed; each item is a defect of the old experiment, a missing settlement step, or a correction to the current OH text. Facts cited are in `knowledge/soap/FACTS.md` (F#), `knowledge/adam/FACTS.md` (AF#), `theory/TOOLS.md` (T1) and `theory/DESIGN.md` (M#, O#, §#).

**Id mapping.** CAL6 proposed the anchors `#oh1-full-derived-design`, `#oh2-3-transport` (one section for C2 and C3), an addition to `active/A1` stage 3 for C4, `#oh5-measured-gain` and `#oh7-derivative-gap`. The current file uses OH1–OH6, with OH2 and OH3 separate and the derivative gap as OH6. The notes below use the current ids.

## Findings that apply to all six (CAL6 G4–G6)

1. **G4, baseline.** C6 retires the variant as a baseline, so every result in OH1, OH2, OH3 and OH5 has no valid baseline. The OH texts say "on the variant" but not that, under C6 and charter §4, the comparison is void.
2. **G5, one bench size.** Every result is on the one small transformer. Charter §1 ("assume the network is massive") and §8 condition 2 ask for more than one state or size; no OH "what would settle it" asks for a second width.
3. **G6, stage order.** The designs in OH1, OH2, OH3 and OH5 were built and judged before stages 1–3. That is a defect of the experiments (failure mode §5.3), not evidence against the directions; the OH texts should say so.
4. **Tuned rates for any rerun:** CE 0.025; MSE 0.015, which is preliminary (F1b). No OH section names them.

## OH1 (was C1), the full derived design

1. **The per-step result favours the design, and the OH text omits the published comparison:** 1.3451 against seed 5 of tuned published SOAP, 1.3604 at CE 0.025 (F1b), not only against the variant's 1.3652.
2. **The old closure reason was a cost argument, not a theory explanation.** "Could not win per flop, predictable from its own cost table" explains why the 40-arm grid should not have been run (§5.3, R-H8); it says nothing about why the design would fail.
3. **Flop counting:** variant 4.78e11 against published SOAP 3.75e11 per 600 steps (C6), and no statement that one counting method was used for all arms (R-H4).
4. **Known defects in the object tested,** from the audit noted in the DESIGN header: the pseudo-inverse tolerance on noisy λ, 'emp', the pooling rules, fixed constants (including the best arm's fixed-weight λ average), and the missing `jvp` cap. Settlement step: derive or drop each; a constant that is kept appears only in a stated control arm (§5.4).
5. **Components before the combination.** The combination was tested without its parts, so no loss can be attributed to a component. Settlement step: test the gain (OH5), transport (OH2/OH3), the operator and the line step singly on published SOAP first, each with a contract and a numeric prediction from the theory auditor.
6. **Orders as parameters (R-H3):** the cap used order-1 linearised source rates, gain degree m = 1, transport order 1. Settlement step: order k of the line step, of the transport and of the root test (k > 1 at least once), gain degree m as a parameter (M3), and DESIGN §7 Q4 (direction order 1) answered by the owner.
7. **The owner's test plan was not covered** (DESIGN §7, "Decided"): both kernel estimators, both transport estimators, every averaging option; with the MSE arms missing, none of it on MSE.
8. **Prerequisite:** active/A1 stages 1–3 done, including SOAP's gap split into information / operator / order, which decides which component to test first (charter §3 stage 4). Judge per flop only after a per-step value is established (stage 5), with memory reported alongside flops.

## OH2 (was C2), transport with SOAP's fixed β1 = 0.9

1. **Not the proposed object.** DESIGN M2/M3 pair transport with the measured gain; fixed β1 is an underived constant, so this arm is a control arm only (§5.4, R-H6). The result was used to close "transport" while the object tested was transport + a fixed gain + a bug (R-H1).
2. **Bug and instability not separated.** The bug alone could cause the instability, and the F9 bound ($\eta p\lambda<2$) rests on the diagonal model that failed at one state (F6, OH4). Settlement step, before any new arm (R-H7): with the bug fixed, check whether the fixed-β1 control arm is still unstable, and re-derive the bound on the full Gauss–Newton quadratic (which passed at SOAP-sized steps, F6), validated against measured decreases.
3. **Unit check of the fix** against M2 on a model linear in the weights, where order-1 transport is exact.
4. **No rate sweep:** only CE 0.02, 0.04 and MSE 0.01, 0.02 were run.
5. **Order and estimator:** transport hard-coded at order 1 (M2 gives the order-k form $T^{(k)}$); which transport estimator, (a) or (b) of DESIGN §4, was used is not stated. The owner decided "test both transport estimators" (DESIGN §7).
6. **Untested theory reading:** the DESIGN O1 remark that for $\eta\lambda_k\tilde p_k>1$ the correct carried mean changes sign while momentum keeps the old sign. F9 (max $\eta p\lambda$ 0.015–4.04 CE, 1.0–29.2 MSE) shows such directions exist.
7. **Prerequisite:** active/A1 stage 3's information part of SOAP's gap. If it is small, this has low priority and the owner is told.

## OH3 (was C3), transport + measured gain

1. **The MSE comparison is at mismatched rates** (9.70 at 0.025 against 9.71 for the gain alone at 0.02), so it is not paired; neither arm had a rate sweep.
2. **"Not significant" was read as "no effect"** (USER_RULES D4, R-S2). The CE difference, +0.0082 (1.3535 against 1.3453), is about the size of the rate effects that 3 seeds resolved in F1b (0.0063, 0.0076). The MSE difference is −0.01.
3. **Bug status (correction to the OH text).** OH3 says "with the OH2 bug"; the audited entry did not say whether C2's bug was fixed. The active lead should check the code or log and state which.
4. **The gain is pooled per tensor,** a truncation of M3's per-direction gain (and M3 is itself a weight-basis truncation of BEST_STEP Theorem 12). With transport estimator (b), M3's gain formula does not hold as derived (DESIGN §4), and the estimator used is not stated: re-derive the gain or label the arm a stand-in.
5. **Orders:** transport order 1 and gain degree m = 1, both hard-coded (USER_RULES B2).
6. **Overlap (R-H5):** the "gain alone" arm (1.3453 / 9.71) is the OH5 run. CAL6 proposed one transport section for OH2 and OH3; if they stay separate, their shared settlement steps should not be run twice.

## OH4 (was C4), the diagonal order-1 account of SOAP

1. **Placement (R-H5).** CAL6 found that this duplicates active/A1 stage 3 ("every explanation is validated", charter §3 stage 3) and recommended an addition to A1 stage 3 instead of a separate direction. The active lead decides; if OH4 stays, it should cross-reference A1.
2. **Script version not kept:** the run used `xmodel.py` before a label rename (F4), so beyond the missing log it cannot be re-audited (R-H12).
3. **One draw:** the state was measured with one draw of 2048 fresh sequences (F6), which the OH text does not state.
4. **Order hard-coded at 1 in both models compared** (diagonal and full Gauss–Newton quadratic). The full quadratic is off by a factor of 2 at the large step (F6), which points at higher orders that were never tried.
5. **Settlement detail:** at least 3 seeds × at least 3 states per loss (early, middle, late), CE and MSE; predicted against measured decrease on fresh data for SOAP's actual step, the raw step and each model's own optimum; diagonal and full-coupled models at orders n = 1, 2, … until the prediction stops changing; logs under `$SCRATCH/hn_logs/` and the md5 of `xmodel.py` recorded.
6. **Dependants:** report which facts stand or fall with the result. F7, F9 (the β1 stability bound) and the OH2 explanation rest on this model.

## OH5 (was C5), a measured per-tensor gain

1. **Correction to the OH text.** OH5 says "no theory-backed account of why it helps". CAL6: the result is an unexplained **positive** one (MSE 9.71 against 10.60, about 8%, same flops; CE 1.3453 against 1.3459), and a theory-backed reason for an effect exists: BEST_STEP Theorem 12 and DESIGN M3/M4 give $\chi=1-\varsigma^2/\mathbb E\nu^2$, and F5 measures it at 0.077–0.681 on MSE against SOAP's fixed $1-\beta_1=0.1$. AF2 (Adam: 0.038–0.241 CE, 0.016–0.741 MSE) is consistent. What is missing is a validated prediction of the size of the effect, not a reason.
2. **Settlement step 1 (R-H7):** does the measured χ predict the 9.71 against 10.60 difference? For example, compare the one-step decrease with χ and with 0.1 at the same states, with the decrease model validated as in A1 stage 3 / OH4.
3. **Not the proposed object:** pooled per tensor, a truncation of M3's per-direction gain that is not stated as a truncation with a parameter; gain degree m = 1 (M3 gives degree m); the averaging over steps is "[open]" (DESIGN §4). Settlement: the per-direction gain as M3 states (with Lemma M3a's half-batch noise), per-tensor pooling as a stated truncation arm, the averaging as a stated option set (owner: "test every option", DESIGN §7), and m as a parameter.
4. **No rate sweep** for the gain arm (variant at MSE 0.02 and CE 0.03 only).
5. **Independence:** separate from transport (OH2/OH3); the combination belongs to OH1.

## OH6 (was C7), the derivative-of-the-gap solve

1. **Edge handled by rescaling instead of TOOLS T1 item 3.** T1 item 3 handles the edge by the KKT condition in h (constrained minimisation of $F(h)$ over $\{h: d(h)\in\bar R\}$), not by rescaling an unconstrained solution onto the linearised edge. Settlement: R from the series by the root test along $d(h)$, with the order as a parameter; check the Mangasarian–Fromovitz condition, which holds when h contains an overall rate factor (T1.3).
2. **The overshoot is not evidence that the solve was wrong.** The solve went 98× past the estimated edge; SOAP's own MSE step 26× past that estimate still lowered the loss (F8, MSE 50). The collapse was reported as a property of the method (R-H1, R-H2).
3. **T1's requirement not met:** $d^*$ with R by the root test (A1 stage 1) before item 5 is read; item 5 is order-1 Gauss–Newton (R-H3).
4. **Unstated comparison:** which SOAP (published or variant), at which rate, and which loss were not stated (R-H4); no log path (R-H12).
5. **The old closure reason was a priority judgement** ("asks the wrong question"). It contradicts TOOLS T1 "Uses" and the owner (charter appendix: "to perfectly determine the hyperparameters for an existing one"). Relation to C8: the OH entry should state what differs from the rejected Plan v2, namely use at charter stage 3 to explain SOAP's settings, not tuning-first design.
6. **Objective:** state whether $F$ uses the full-data $J$ (the bench reference, charter §2) or $\bar J$, and use the same one for SOAP's own step.
7. **Settlement detail:** at least 3 seeds × several states per loss, CE and MSE, against published SOAP at its tuned rate; report $F(h_{\rm SOAP})-F(h^*)$ and $F(h^*)-J^*$ at each state, with logs and md5; non-differentiable settings (refresh interval, clamps) compared directly on $F$ (T1 nuances).
8. **Theory-backed reason to add to the OH entry:** F3 (SOAP's step is too short late on CE, `s_line` 1.9–8 at steps ≥ 505, and too long early on MSE, 0.017–0.47 at steps 25–105), so SOAP's settings are off the family's optimum at many states, and T1 can quantify that.

## Not for active/

CAL6's findings on C6 (documentation) and C8 (quote and scope) concern `closed/README.md`, which already carries them.
