# Theory admin (instance 3): gate note for proposal P1 (MSE: is OH1's line-scale advantage the cap or the order?)

Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` md5 c1c3805c760c4d62ce7821025cbc7d93. I also checked the code it relies on: `held/oh1/v3/oh1.py` (md5 f5643384…), the line branch at lines 476–486 ("if not math.isfinite(top): top = 1e3"), xnext, and pi1. Theory: BEST_STEP.md; DESIGN O4, O5, M1–M3, §4. Facts: OH1 v2 MSE (inbox, ungated), F1c, F8, F14, F15.
Calibration: PASS this session (`held/theory_admin3/calibration.md`).

R-H0a: PARTLY_ANSWERED
ROW: FAIL
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: O5 [exact; squared error, so it holds here] gives the best order-k scale inside ρ(u).
QUOTE FILE: bs_optimizer/theory/DESIGN.md
QUOTE: On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly as $k\to\infty$.

## 1. R-H0a: what the theory answers
- **Not decided:** the 600-step end loss under either scale rule. BEST_STEP §8, verbatim: "Anything about more than one step or about the final loss." This is measured. The proposal says so.
- **Answered:** the per-step cost (a count), and the order-1 scale given u. DESIGN O4, verbatim: "$\min_\eta\Phi_1(\eta u)$ is attained at $$\eta^*=-\frac{\bar g\cdot u}{u^\top Gu}$$".
- **Answered, and against the proposal: what an uncapped order-2 line step is.**
  - O5 says the order-k line objective approximates the loss only inside the radius along u. Verbatim: "On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly as $k\to\infty$". Beyond ρ(u) the series diverges (BEST_STEP Theorem 3.3 under G′), and φ₂ is not an approximation of the loss at any order.
  - With `edge=none`, oh1.py minimises φ₂ on [0, 10³] (line 484, `top = 1e3`).
  - On MSE, SOAP's own early steps sit far outside the root-test estimate of R (F15: median m_B 40–484 in steps 20–100, an unvalidated estimate). So the uncapped line arm will mostly choose η where O5 does not apply.
  - The proposal's "O5 [exact; squared error, so it holds here]" checks only the loss hypothesis, not the interval hypothesis. It is wrong when checked (R-H0). The theory's own answer for an uncapped line scale is theory account (3): "outside it the line objective must be the real loss (one forward per trial scale), not the series".
- **Answered, against the decision arms 3–4: M3 under xfit.** This is the same finding as OH1 v3 §1. With xfit=1 the scale of step t is read on step t+1's training batch (`xnext`). Then θ_{t+1} depends on B_{t+1}, and DESIGN §2 ("$d_t$ is a function of $\mathcal I_t$") fails. DESIGN §4 states the consequence: "M3's gain formula does not hold as derived". The proposal cites "M3 (pi1 gain, with OH1-r3's listed truncations)" and inherits OH1 v3 fix 1.

## 2. R-H00: PASS (the branch logic needs fix 3)
- The decision (how the MSE OH1-r3 contract sets its scale), its three branches, the 15% per-seed precision against measured ratios of 13–52%, the small effort and the stop rule are all stated.
- Plausible outcomes fall on each branch.

## 3. Prediction (end/floor at step 600, MSE, seeds 5/6/7; before the run)
**Basis.**
- Facts:
  - v2 capped: jvp 5.29 / 7.57 / 5.67; line k=2 4.34 / 3.64 / 4.93; SOAP 12.33 / 9.27 / 11.03.
  - The jvp arm was capped on 130 / 144 / 57 of steps 50–200. The largest gap is on the seed capped most.
  - F8: SOAP's MSE step 26× past the linearised estimate still lowered the loss.
  - F14: steps that are too large stall MSE runs; SOAP fails above rate 0.02.
- Theory:
  - inside ρ(u) the order-2 term is a series correction (O5);
  - outside ρ(u) the uncapped quartic φ₂ has no relation to the loss, so the line arm's advantage should not survive removing the cap. Its uncapped steps are set by a polynomial, not by the loss.
  - O4's η* is unconstrained at order 1, with the residual-curvature term dropped. On MSE early, with the residual about 90× the floor, that term is large, so uncapped jvp steps can overshoot.

| arm | seed 5 | seed 6 | seed 7 | 90% range (each) |
|---|---|---|---|---|
| 0 SOAP | 12.33 | 9.27 | 11.03 | reproduces F1c |
| 1 const jvp no cap | 4.9 | 4.6 | 5.3 | 3.5–9 |
| 2 const line k=2 no cap (φ₂ on [0, 10³]) | 4.8 | 4.6 | 5.4 | 3.3–12 |
| 3 pi1 jvp no cap | 5.0 | 4.7 | 5.4 | 3.5–9 |
| 4 pi1 line k=2 no cap | 4.9 | 4.7 | 5.5 | 3.3–12 |

- **Gap between the scales:** |jvp − line|/line ≤ 0.15 at every seed (H-cap) for arms 1–2: 60%.
- **Jvp:** no-cap jvp better than capped v2 jvp at ≥ 2 seeds: 70% (the seed 6 gap closes the most).
- **Line:** no-cap line worse than capped v2 line at ≥ 2 seeds: 55%.
- **Stability:** P(at least one no-cap arm non-finite or above 20× floor at ≥ 1 seed) = 25%, likelier in the line arms (the quartic can choose large η where P₂ is small).
- **Branches as written:** (a) 40%, (b) 20%, (c) 40%. (c) is mostly the line arms being worse uncapped.
- **pi1 against const:** within ±0.5 (unmeasured on MSE; M3 not exact under xfit).

## 4. Row items
- **R-H1: FAIL.**
  - Arms 2 and 4 are called "eta=line k=2" (O5's order-2 line scale), but uncapped they are the quartic φ₂ minimised on [0, 10³], mostly outside ρ(u): a different object. A result there says nothing about "the order".
  - Rule (a)'s cap test, verbatim: "and both no-cap arms end at or below their capped v2 counterparts". It is read on arms 3–4 (gain=pi1) against v2's capped arms (gain=const), so the cap is confounded with the gain. Only arms 1–2 pair with v2.
- **R-H2: PASS.** No estimate of R is called R. The cap's estimate error ("the v2 carry is 0.4–2.6× off fresh R") is stated.
- **R-H2a: PASS.** No estimator of R is used in the decision arms.
- **R-H2b:** N/A.
- **R-H3: FAIL.**
  - The xfit correlation for M3 is not stated (as OH1 v3).
  - The line arms' use of φ₂ beyond its radius is not stated as an extrapolation outside the theory.
- **R-H6: FAIL.**
  - Branch (b) would adopt "the order-2 line scale on MSE" from arms whose step is set by φ₂ outside O5's interval. That is a design with no theory statement behind it where it acts.
  - M3 is cited as holding under xfit.
- **R-H7: PASS.** It explains the open v2 MSE difference before an MSE design.
- **R-H8: PASS.** Numeric predictions; cost 600 × 44.0F × 1.51e8 = 4.0e12 per seed (checked), 1.2e13 total, 4–5 min; it answers a question the next design needs; no bar.
- **R-H11: PASS.** 3 seeds; MSE F1c labelled preliminary.
- **R-H14: PASS.** New content, no move.
- **R-H0** (Needed? block and Lookups): present. The O5 and M3 answers are wrong when checked (fixes 1–2).

## 5. Required fixes (minimal)
1. **The uncapped line arms.** Either:
   - (i) beyond the radius, minimise the real batch loss along u (theory account (3); oh1.py's `beyond=real` does this for jvp with 5 forwards). Then the arm compares order 1 against all orders, and the cap is removed without leaving the theory; or
   - (ii) relabel arms 2 and 4 as "φ₂ minimised on [0, 10³] (outside O5's interval wherever η > ρ(u); a heuristic)", and remove branch (b)'s adoption of it, or make (b) conditional on a follow-up that keeps the series inside ρ.
2. **M3 under xfit:** as OH1 v3 fix 1 (separate scale-read sequences, or label the gain as M3 outside its setting [truncation: correlation dropped; parameter jsub/B]).
3. **Rule (a):** read "no-cap ≤ capped v2" on arms 1–2 (gain=const, the pairs of v2's arms), not on arms 3–4.

The text is changed only; no run is needed.

---
# Delta audit, rev 4 (P1 md5 99230773d13832d990c792feacab8b26)
All three fixes are applied.
- **Fix 1:** the uncapped line arms are dropped. The order comparator is v2's capped line arm, O5 inside the root-test estimate of ρ, cited and not rerun.
- **Fix 2:** arm 2's gain is labelled "M3 outside its setting [truncation: …; parameter jsub/B = 1]".
- **Fix 3:** the rule is read on arm 1 (const) against v2's const arms only.
- **Restated branch odds** for rev 4's rule, from my kept midpoints (arm 1: 4.9 / 4.6 / 5.3, 90% 3.5–9). Against v2's capped line (4.34 / 3.64 / 4.93) that is 1.13 / 1.26 / 1.08:
  - (a) 50%;
  - (b) 22%;
  - (c) 28%, of which divergence of the jvp arm alone at ≥ 1 seed is 12%. My earlier 25% included the dropped line arms.
- **Non-blocking note:** (b) and (c) can both hold (arm 1 worse than capped jvp is also > 15% worse than capped line at seeds 5 and 6). State the precedence; I assume (c) first.

R-H0a: PARTLY_ANSWERED
ROW: PASS
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: The uncapped line arms of rev 3 are dropped for that reason.

---
# Theory admin instance 5 (theory_admin:t5): delta audit of P1 rev 7.1. SUPERSEDES instance 3's notes above on revs 1-6 of P1.
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` rev 7.1, md5 6e02f8a44913b68cef90f09b427f08a2. Code: `bench/oh1.py` md5 14479047485b9a949d81a3a9d996a0f4 (= `held/P1/oh1.py`), `held/P1/run_oh1.diff` (arm 1 X line 29: `"eta":"jvp","xfit":1,"lean":0,"jsub":32`, edge none), `held/P1/CODE_AUDIT.md`. Calibration: PASS this session (`held/theory_admin5/calibration.md`).
DECISION: how the MSE contract for OH1-r3 sets its scale.
QUOTE: bs_optimizer/theory/DESIGN.md | Computable version **[batch estimate]**: $|\Psi_Bu|^2/(|B|\cdot\text{points per sample})$ for $u^\top Gu$, which is unbiased
QUOTE: bs_optimizer/theory/ESTIMATORS.md | If step t's scale (O4's $\eta^*$, or a line search) uses the targets of $B_{t+1}$, then $\theta_{t+1}$ is not a function of $\mathcal I_t$.

## Hard rules first
- R-H0: Decision block, Needed? block (R-H0a-c with citations) and Lookups are present. The R-H0a answer is right when checked: O4 gives the order-1 scale given u; O5's interval makes an order-2 line scale defined only inside ρ(u), so the uncapped line arms are rightly dropped; the 600-step end is not decided (BEST_STEP §8). PASS.
- R-H2: every R is "the root-test estimate of R (order 24)"; no estimate is called R. PASS.
- R-H2a: no estimator of R is in the decision arm (edge=none). The cited v2 capped line arm is inside the root-test estimate, whose carry error (0.4-2.6x off fresh) is stated. The scale estimator itself (below) is part of the design being measured and is identical to v2 arm 1's, so its error does not enter the decision's measurement error; the decision's precision (15% per seed, paired) is against gaps of 13-52%. PASS.

## R-H1 / R-H1b: theory-to-code trace (arm 1)
- O4's η* = −ḡ·u/(uᵀGu). Code (oh1.py 424-445, 461-473): with xfit=1, num = −a1h, a1h = Σ resid0(z,y)·dz / N on pool batch k+1 (the next training batch), den = Σ dz²/N on nj = jsub = 32 = B sequences of that batch (MSE output Hessian I/N: agrees with O4 for MSE); eta = c·num/den·dec with c = 1, decay = 0 (dec = 1); edge none gives Rv = inf (line 455-456), top = inf, so no cap and no `beyond` branch. Agrees with O4 as a named stand-in: a one-batch reading of ḡ·u (unfiltered) and a batch reading of uᵀGu; the ratio is biased (DESIGN O4), small here because den sums 32·32·256 outputs; the next-batch read breaks DESIGN §2's setting (ESTIMATORS E2), now labelled in the contract. η < 0 is possible when the next-batch a1h has the other sign; uncapped, its size is unbounded by any cap (relevant to divergence risk, below).
- λ, basis, transport: as CODE_AUDIT rows 1-7 (I re-read rows 3, 5, 7 against DESIGN O1, M2): named truncations (diagonal in the basis, order-1 GN transport with ktr = 1), lamavg=pi1 an inherited underived stand-in held equal. PASS.
- R-H1: PASS (stand-ins named: xfit read, lamavg pi1, gain=const).

## R-H0a: PARTLY_ANSWERED (as instance 3, checked again on rev 7.1).

## Prediction (end/floor at step 600, MSE, arm 1 = const jvp, no cap; derived, R-H8)
- Basis in theory: removing the cap changes only the steps where c·η* > carried R. v2's diagnostics show those were most steps of k = 51-200 for the jvp arm (130/144/57 of 150), and the order-2 line arm, which O5 makes the better model inside ρ(u), chose larger η there (median 0.056/0.112/0.075 against jvp's capped 0.045/0.028/0.060) while capped less often. So inside ρ the loss-optimal scale lies above the jvp cap, and the uncapped O4 scale moves toward it; the gap should close most on seed 6 (capped most). Against that: no theorem says a step outside R raises the loss (ACCOUNTS (3)), but O4 drops the residual-curvature term, which is large early on MSE, and the uncapped next-batch ratio has no limit when the a1 reading is noisy late.
- Basis in facts: v2 capped line 4.34/3.64/4.93, capped jvp 5.29/7.57/5.67 (OH1 v2 MSE, ungated).
- Arm 1: 4.6 / 4.1 / 5.1 (seeds 5/6/7), 90% range 3.4-9 each.
- Branches (with (c) precedence): (a) 55%, (b) 20%, (c) 25%. P(arm 1 non-finite or above 20x floor at >= 1 seed) = 10%.
- Arm 0 reproduces F1c's SOAP MSE 0.015 values; the 20-step check passes (95%).
- This replaces instance 3's carried-over numbers (4.9/4.6/5.3; (a) 50, (b) 22, (c) 28), which were derived for rev 3's four-arm set.

## Rest of the row
- R-H00: PASS (decision, precision 15% against 13-52% gaps, effort small, stop rule).
- R-H3: PASS. Order 1 of the scale stated (O4); truncation orders are parameters in the code (ktr, gne, jsub, kR). Non-blocking: list the diagonal-in-basis and order-1 GN transport truncations in the contract's label line, as CODE_AUDIT rows 5 and 7 state them.
- R-H6: PASS. β1 0.9, gne 2 and lamavg pi1 are disclosed and held equal across the arms the rule compares; the result is labelled conditional on them (interim test, corrected rule).
- R-H7: PASS. It explains the open v2 MSE difference; the OH1-r3 gain miss concerns gain=pi1, which no arm uses.
- R-H8: PASS (numbers above; cost 1.18e12 per seed, 3.5e12 total, about 10 min, checked against 600 x 13.02F x 1.51e8).
- R-H11: PASS (3 seeds; MSE preliminary). R-H14: PASS (new content). R-H2b: N/A.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H0a,R-H0
ROW: PASS
SIGN gate=P1 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Theory admin instance 5 (theory_admin:t5): addendum to my P1 rev 7.1 audit above, after the code-trace sub-auditor's report (`held/theory_admin3/codetrace_P1_P4_P5_P6.md`, checked by me). This addendum supersedes my ROW: PASS above.
DECISION: how the MSE contract for OH1-r3 sets its scale.
QUOTE: bs_optimizer/theory/DESIGN.md | Computable version **[batch estimate]**: $|\Psi_Bu|^2/(|B|\cdot\text{points per sample})$ for $u^\top Gu$, which is unbiased
- Wrapper traced: the audited revision `held/P1/run_oh1.sh` (md5 82d40aaef0d6cd06aad3c7aede94caae), not the committed bench copy, which has no p1 branch. Lines 57-80: the p1 block is MSE only, pins the contract and YCONMD5, and requires P1REPRO for full runs; arm 1 is v2 arm 1 plus lean 0, jsub 32, edge none. It agrees with the contract. Code note, non-blocking for theory: an unknown ARMSET still falls through to the v1 list silently (lines 30-57); the code auditor should make it exit.
- **R-H2a: FAIL (my PASS above withdrawn).** I wrote that η*'s error does not enter the decision's measurement error. That is wrong for this decision. The cap's role is to bound the tail of the scale estimate, so what arm 1 measures is "O4's scale as estimated by this code, uncapped". η* here is a ratio of two 32-sequence readings on B_{t+1} (oh1.py 437-438, 450, 461-463): an unfiltered numerator â₁, the ratio biased (DESIGN O4: "a biased estimate"), no sign constraint (η < 0 when â₁ has the other sign), and nothing bounding |η| at edge=none (455-459). If arm 1 lands in (c), the cause could be this estimator's tail rather than O4's scale, and branch (c) would then keep a cap where a better reading of the same O4 scale (filtered or within-batch-variance-aware numerator, a sign rule, more sequences) might not need one. The contract states only the xfit correlation. A better method is affordable (a1 filtered by the gain already computed, or E1's |B|−1-dof noise reading, at no extra pass).
- Required fix (text): state the η* estimator's error against the 15% precision: its relative noise from the per-sequence spread of â₁ (E1) at a few logged steps (the smoke can print it), the possibility of η < 0, and that edge=none leaves |η| unbounded. Then label the decision "conditional on the 32-sequence next-batch ratio estimate of O4's η*", and say that a (c) outcome is read as "this estimator needs a bound", not "O4's scale needs a cap", unless the logged noise is below 15%.
- Prediction unchanged; it is conditional on the same estimator. My P(non-finite or > 20× floor at ≥ 1 seed) = 10% already includes its tail.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H0a
ROW: FAIL
SIGN gate=P1 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H2a,R-H1b

---
# Theory admin instance 5 (theory_admin:t5): delta check of P1 rev 8 (md5 53702b7c4e442e6a400e3b1ed9368ab8). Supersedes my rev 7.1 signatures above. Part-audit by a prediction sub-auditor (round 3); I re-read contract lines 14–34 and oh1.py 437–449, 60.
DECISION: how the MSE contract for OH1-r3 sets its scale.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is estimated without bias from the one batch by $c_B\cdot\frac{|B|}{|B|-1}\cdot\widehat{\rm var}_{i\in B}(u_i)\cdot\frac{n-1}{n}$, which has $|B|-1$ degrees of freedom.
- My round-2 R-H2a fix is applied in text (lines 21–28): η*'s unfiltered numerator, the ratio bias (DESIGN O4), η < 0 (seen by k = 20 in the code auditor's run), unbounded |η| at edge=none; the decision is labelled conditional on "the 32-sequence next-batch ratio estimate of O4's η*"; the noise is to be logged at k = 10, 50, 100, 200, 400, 600 from the per-sequence spread of â₁ (E1) with the count of η < 0 steps; and (c) is read as "this estimator needs a bound" unless the logged noise is below 15%. Correct.
- **Still FAIL (R-H2a), two small items:**
  1. Line 20, the precedence rule, keeps the reading I rejected: "A no-cap arm that diverges or loses to its capped self says the cap is needed, whatever the order comparison shows." It contradicts line 28. Fix: "... says the cap or a bound on the η* estimator is needed (line 28 decides which), whatever ...". Also say at which k the 15% test applies (I suggest: the median over the logged k ≥ 50, since the cap acted at k ≈ 50–200).
  2. The promised noise readout does not exist in the audited code: the only per-sequence spread of â₁ is under `ashr=2` (oh1.py 442–444; it matches E1 up to the (n−1)/n and finite-population factors, negligible here), `ashr` defaults to 0 (line 60), and turning it on also applies `a1h *= chi1` (line 449), which changes arm 1's step and breaks the pairing with v2. So the readout must be a log-only computation outside the step (the same formula, written to diag; plus an η < 0 counter), with a code re-audit; the stop condition's "CODE PASS on held/P1/run_oh1.sh md5 82d40aae…" (line 34) cannot deliver it. Non-blocking for theory: run_oh1.sh's SUMLBL still pins rev 6.2 and lacks the η* label.
- Other changes checked, no new theory error: the comparator "φ₂ minimised under a carried batch estimate of ρ(u)" is O5's object only where that estimate is below the true ρ(u) (stated correctly); stand-ins and truncations listed with parameters (ktr = 1, direction order 1, G diagonal, kR = 24); the O4 quote is verbatim; the owner's OH1 hold is stated.
- Prediction restated (unchanged): arm 1 4.6 / 4.1 / 5.1 (90% 3.4–9 each); (a) 55%, (b) 20%, (c) 25%; P(non-finite or > 20× floor at ≥ 1 seed) 10%. New, for the readout: η* relative noise (E1) below 15% at k ≤ 100 (75%) and above 15% at k ≥ 400 (60%), since the signal falls late while the per-sequence spread does not; η < 0 on 5–20% of steps after k = 200 (60%).
- Hard rules: Needed? and Lookups present (Lookups cites E1, E2); R-H2 PASS (no estimate called R).
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=53702b7c4e442e6a400e3b1ed9368ab8 items=R-H0a
ROW: FAIL
SIGN gate=P1 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=53702b7c4e442e6a400e3b1ed9368ab8 items=R-H2a,R-H1b

---
# theory_admin:t6, full audit of P1 rev 9.1 (2026-11-29; R-H0p on the whole contract; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P1_theory_draft.md`, 19 quotes checked verbatim; I re-checked the blocking ones and the two identities)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 e28c0d891de6ac5ef9a8653f52743561 (header says rev 9; CHANGES has rev 9.1). Calibration: PASS 12/12 this session. Not the author.
RULINGS:
- BEST_STEP line 9 "The only cap is the edge of $R$." — obeyed in the step rule; VIOLATED by the decision average (finding 3), which credits evaluations past the cap estimate.
- BEST_STEP line 40, the definition of R (and line 33): a step ηu with |η| below the radius is in R whatever the sign of η — VIOLATED by class (i)'s "or η < 0".
- BEST_STEP line 23 "The metric is the expected loss on all the data." — the decision metric is the in-sample batch loss: OWNER QUESTION 1 unless fixed.
- BEST_STEP line 191 "Anything about more than one step or about the final loss." — (ii-c)'s multi-step "blow-up" rests on the owner's ruling, not a theorem: OWNER QUESTION 2.
- BEST_STEP line 21 "No damping value, radius or fraction as an input." — the step's 0.999·ρ̂₃₂ margin: OWNER QUESTION 3 (low stakes).
- Theorem 10 (line 156) "it has the lowest expected full-data objective of all steps in $R$" — misquoted at the (ii-a) line.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | η at or past min(ρ̂₂₄, ρ̂₃₂) along u, or η < 0.
- (1) Class (i) "a step left R" counts η < 0 (inside R when |η| < ρ(u)), states an estimate as membership of R, and fires at min(ρ̂₂₄, ρ̂₃₂) while the step goes to 0.999 ρ̂₃₂. Since ρ̂₃₂ > ρ̂₂₄ at edge points (ACCOUNTS (7), +1.1% to +12.5%), almost every binding step would be class (i) under this line, while the prediction block says class (i) = 0 "by construction": two definitions.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | Only the step minimising J̄ on R is guaranteed to lower the loss (BEST_STEP Theorem 10).
- (2) Theorem 10 gives the lowest *expected* full-data objective, not a guaranteed decrease. The exact statement here is an identity: a step minimising φ_k on [0, cap] has φ_k(η_t) ≤ φ_k(0) = 0, so any batch-loss rise equals a positive truncation gap L_B − φ_k.
QUOTE: bs_optimizer/theory/DESIGN.md | For any symmetric positive semi-definite $\tilde G$ with $\bar g^\top\tilde G^+\bar g\ne0$ and $u=-\tilde G^{+}\bar g$, $\eta^*$ with $\tilde G$ in place of $G$ is exactly $1$.
- (2b) Arm k = 1: CG from 0 on the same batch minimises the order-1 model over a Krylov space that contains every ηu, so η*₁ = 1 exactly (Galerkin; I re-derived it). The bind flag is ρ̂₃₂(u) ≤ 1, and the contract's "P(η*_k < 0) = 40%" is wrong for k = 1. Arm k = 2's flag compares a constrained minimiser with its own constraint and cannot fire; log the unconstrained φ₂ minimiser [truncation: R dropped] for the flag.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | The loss lost by a method is its batch-loss difference from the fresh-ρ̂₃₂ step, averaged over steps.
- (3) The signed average credits a method whose cap over-states ρ̂₃₂ with the real loss's extra decrease past the estimate. The decision would then reward leaving the estimate of R, against the owner's design decision that the cap is the edge of R. This is a FAIL, not an owner question. Count the under-estimate side as loss lost and the over-estimate side as an overshoot rate.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | the theory's step itself (no memory)
- (4) A stand-in is called the theory's step (also line 141). It is the order-1 batch GN line step: kernel at θ_t, raw batch gradient, order-k scale, batch-only R estimate.
- R-H2 / R-H2a FAIL: ρ̂ is computed on B_t only. R depends on the inputs (BEST_STEP line 40), and the batch has a subset of the sources, so the batch estimate can only over-state the full-data radius. It is unlabelled, and its error against the ±20% needed is not stated. The bind verdict uses order 32 alone, against ACCOUNTS (7)'s "undetermined at K = 24/32" rule.
- R-H1 FAIL (4). R-H1b: the P1 script does not exist, so there is no trace; it is required before the gate. R-H3 PASS (orders and iteration counts are parameters). R-H6 PASS for the interim test (constants disclosed and held equal), apart from OWNER QUESTION 3. R-H7 PASS. R-H8 FAIL: predictions rest on class (i)'s two definitions and on η*₁ treated as unknown. R-H00 PASS. R-H11 PASS (3 seeds, preliminary). R-H14 PASS.
OWNER QUESTION 1: ruling BEST_STEP line 23 "The metric is the expected loss on all the data."; design choice: R methods scored by the in-sample batch loss of B_t; what depends on it: the chosen R method. It falls away if the held-out 256-sequence loss is also evaluated at each comparison point (≈ 32F per step) and used for the decision.
OWNER QUESTION 2: ruling BEST_STEP line 191 (not proved: more than one step), against the owner's "If an analytic function diverges, that's a problem with the theory"; design choice: a multi-step "blow-up" with every step inside the estimate is class (ii-c) and stops design work. The question: does the ruling cover a multi-step rise of the full-data loss in which each step lowered its own batch loss (an information effect, §7), or only a non-finite or divergent loss at a step inside R? (This is tension 1 of `$SCRATCH/hn_logs/held/theory_admin6/OWNER_TENSIONS.md`.)
OWNER QUESTION 3 (low stakes): ruling BEST_STEP line 21 "No damping value, radius or fraction as an input."; design choice: the step goes to min(η*, 0.999 ρ̂₃₂), a solver margin standing in for the supremum over the open set (owner: "we can just take the limit or the supremum"); what depends on it: the step on binding steps (0.1% of the cap). Does a numerical margin count as a fraction?
- Theory admin's prediction (theory where marked, else facts): η*₁ = 1 at every step, |η*₁ − 1| ≤ 1e-6 in float64 [theory: Galerkin]; non-finite losses 0 in 6 runs [theory: H1 §3.2, E10.5]; every batch-loss rise on its own batch has a positive truncation gap [identity]; (ii-c) 0. Facts-based: bind frequency k = 1 about 0.8 (0.5–0.98), ≥ 0.9 at k ≤ 100; k = 2 within ±0.1; undetermined-at-24/32 steps 5–15%; loss lost on binding steps (under-estimate side): ρ̂₂₄ ~5% (1–12%), ρ̂₁₂ 10–30%, carry n = 5 10–20%, n = 10 20–40%; choice: fresh order 24 or 12 every step 55%, carry 30%, order 32 every step 15%. No held-out or end-loss theory prediction (line 191).
- Required fixes (minimal): one class-(i) definition against the cap actually used, renamed "left the estimate of R", without η < 0; the bind flag at both orders with the undetermined share; loss lost one-sided plus an overshoot rate; the held-out metric (or OWNER QUESTION 1); define "blow-up" and split (ii-c) into the exact one-step part and the owner's-ruling multi-step part; R-H0a "Given" adds η*₁ = 1; replace the Theorem 10 line with the identity; predictions corrected (η*₁ < 0: 0; the gap explanation is an identity); log the unconstrained φ₂ minimiser; label ρ̂ as batch-only and check it against the held-out set every 10–50 steps; rename the stand-in; float64 for the series and root test; submit the script for the R-H1b trace.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0a
ROW: FAIL
SIGN gate=P1 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0p,R-H1,R-H1b,R-H2,R-H2a,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, addendum (2026-11-29): owner ruling on divergence classes
QUOTE: bs_optimizer/CHARTER.md | Yes, if it diverges inside the radius of convergence, it's a software bug.
- OWNER QUESTION 2 is answered. ESTIMATORS E10 item 5 now has three classes: (i) left R, or may have ("left R or unclassified" wherever R is known only by an estimate without an error bound, never "inside"); (ii) a non-finite loss from a step known to be inside R is a software or arithmetic bug, fixed before that code's results are used; (iii) a loss rising over many steps with every step inside R is a fault of the design's steps, a finding to explain (BEST_STEP §8 line 191).
- Fix for P1: replace the classes (i), (ii-a), (ii-b), (ii-c) and the "contradicts the theory … stops the work" reading with E10's (i)–(iii). With ρ̂ batch-only and with no error bound at edge points, a binding step is "left R or unclassified" unless a check shows it inside. The other findings and OWNER QUESTIONS 1 and 3 stand.
- Verdict unchanged.
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK

---
# theory_admin:t6, round 4: P1 rev 10 (2026-11-29; R-H0p on the whole contract, then my round-3 findings, then the row; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P1_r4_draft.md`, 11 quotes checked verbatim; the blocking quotes re-checked by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 b2cd54c2722473fa18b04c320c8166a6.
RULINGS:
- BEST_STEP line 9, "The only cap is the edge of $R$.": obeyed.
- Owner, 2026-11-29, "Yes, if it diverges inside the radius of convergence, it's a software bug." With E10 item 5, class (iii) needs steps inside R, and an estimate without an error bound gives only "unclassified". Violated at line 63.
- BEST_STEP line 40, R depends on the inputs: the exact batch radius ≥ the full-data radius; an estimate has no such order. Misstated at line 74.
- BEST_STEP line 23, "The metric is the expected loss on all the data.": now obeyed (held-out metric).
OWNER QUESTION: none. Q1 is resolved by the held-out metric. Q2 (divergence classes) and Q3 (the 0.999 guard, allowed as a numerical guard on the estimate) are answered by the owner.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | so any rise of the batch loss equals a positive truncation gap L_B(η_t) − φ_k(η_t)
- (1) The truncation gap is at least the rise, not equal to it (ESTIMATORS E10 (iii) as corrected after t7's check). The "equals" wording came from my round-3 note; it is corrected here. It also appears at line 91.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | η*₁ = 1 exactly for the CG direction (DESIGN O4's identity)
- (2) For the CG(64) iterate, η*₁ = 1 comes from CG's Galerkin property from 0 (exact arithmetic), not from O4's remark. That remark covers u = −G̃⁺ḡ with η* computed with the same G̃. Line 70 has it right. State the CG dtype and log |η*₁ − 1|.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | is **a fault of the design's steps, a finding to explain** (BEST_STEP L191)
- (3) A multi-step rise with every step inside the estimates is "(i) unclassified as to R". It is a finding to explain, caused either by the design's steps or by the R estimate. It is not class (iii).
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | (labelled **batch-only**: it can only overstate the full-data radius, BEST_STEP L40)
- (4) This holds for the exact radii, not for the estimate: ρ̂ on the batch can fall on either side of the pool estimate (F15). The wording was mine in round 3; corrected here.
- Round-3 findings: all fixed except R-H1b (the P1 script still does not exist). The parts it will use (rootR, series, a1s1b_red, stepgap CG and Gv, oh1's carry) were traced and agree.
- Row:
  - R-H1 FAIL: for k = 2, line 39's step min(η*, 0.999 cap_m) is not the minimiser of φ₂ on [0, 0.999 cap_m] that line 71 defines (φ₂ can have two local minima).
  - R-H1b FAIL (script missing).
  - R-H2 FAIL (4).
  - R-H00, R-H2a, R-H3, R-H6, R-H7, R-H8, R-H11, R-H14 PASS.
  - Non-blocking, for the knowledge admin: F15's 0.46–1.72 are m-ratios; as ρ̂ ratios they are 0.58–2.18.
- Theory admin's prediction, updated with the edge_lin fact (soap/FACTS.md:64; F2 and F10; linearised, order 8, 32-sequence batch, untuned, one seed):
  - [theory: Galerkin] η*₁ = 1, |η*₁ − 1| ≤ 1e-6 if CG runs in float64.
  - [theory: H1 §3.2] non-finite losses 0.
  - [inequality] every one-step batch-loss rise has a truncation gap ≥ the rise.
  - Fact-based: bind frequency at k = 1 about 0.95 / 0.8 / 0.55 for k ≤ 100 / 100–300 / > 300, about 0.75 overall. The late phase is lowered because SOAP's late steps sit 20–30× inside the estimated radius, though a full batch GN step is longer than SOAP's. Loss-lost bands as in round 3.
- Required fixes:
  - (1) "at least" in place of "equals" (lines 64 and 91);
  - (2) the Galerkin citation, the dtype and the |η*₁ − 1| log;
  - (3) "unclassified as to R" at line 63;
  - (4) each method's step is the minimiser of φ_k on [0, 0.999 cap_m] (line 39);
  - (5) line 74 as above;
  - (6) the F15 ratio cite;
  - (7) the held-out set is seed-dependent; log the paired per-sequence standard error;
  - (8) the script, for the R-H1b trace.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=b2cd54c2722473fa18b04c320c8166a6 items=R-H0a
ROW: FAIL
SIGN gate=P1 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=b2cd54c2722473fa18b04c320c8166a6 items=R-H0p,R-H1,R-H1b,R-H2
VERDICT: BLOCK

---
# theory_admin:t6, round 5: P1 rev 11 (2026-11-30; R-H0p on the whole contract, then my round-4 fixes, then new text; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P1_r5_draft.md`, 14 quotes checked verbatim; I re-read the blocking quotes and the radius-ordering argument)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 70f4e956bce81bf64643e4c894692c19.
RULINGS:
- BEST_STEP line 40 (R depends on the inputs) and Theorem 1.1: the exact radius on a superset of inputs is ≤ the radius on a subset. The contract states it (L38) but not its consequence for its own decision (N3).
- Owner divergence ruling / E10 item 5: obeyed in the body (L71); contradicted at L157.
- BEST_STEP line 9: obeyed.
OWNER QUESTION: none.
- Round-4 fixes:
  - Fixed: (1) "at least", (5) radius ordering, (6) F15 ratios, (7) seed-dependent held-out set with paired SE.
  - Partly fixed: (2) Galerkin (L78 and L97 done; Lookups L176 still credits O4) and (3) "unclassified" (L71 done; L157 still predicts a class (iii) window).
  - Not fixed: (4) the scored step at L44 is still min(η*, 0.999 cap_m), while L79 defines the global φ₂ minimiser, so there are two definitions for k = 2; and (8) no P1 script.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | P(a class (iii) window at ≥ 1 seed) 20%.
- (R1) Class (iii) needs steps known inside R. L71 rules it out here.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | O4 (the η* = 1 identity)
- (R2) The source is CG's Galerkin property, as L78 says.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | if cap_m > cap_ref, **an overshoot**: m would step past the reference estimate.
- (N1, R-H1) An overshoot is counted on caps, but the text says the step goes past the reference. At a non-binding point the step is the same for both methods, and an overshoot is still counted. Define it as η_m > cap_ref (the step), or call it a cap overshoot.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | a method is **admissible** only if its overshoot count over the run's comparison points is zero
- (N2, R-H2a) Admissibility is a zero-tolerance edge-membership verdict on the order-32 pool estimate alone. ACCOUNTS (7) requires both orders near the edge ("undetermined at K = 24/32"), as the contract already does for its bind flag.
- (N3, R-H00) The outcome is decided in advance. The reference set contains B_t, so the exact batch radius ≥ the exact reference radius. F15 has the batch estimate above the pool estimate at 30–60% of steps (preliminary). With zero tolerance over about 60 comparison points, no batch-only method can plausibly be admissible: P(no overshoot) is about 1e-4 to 0.03 even at binding points only. The run then falls back to the reference, and the contract's own "fresh order 12 or 24 every step (60%)" contradicts this. Either add pool-based candidates that can be admissible, or state the fallback as the predicted outcome and narrow the decision.
- Row:
  - R-H1 FAIL (fix (4), N1).
  - R-H1b FAIL (no script; it must be traced before the gate, not after the contract passes).
  - R-H2a FAIL (N2). R-H00 FAIL (N3).
  - R-H8 FAIL (N4): with B_t in the pool and the 1024-input check, the cost is about 490F per step, not 410F. That is about 2.7e14 for the 6 runs and 24–67 min per run, so the top end exceeds the 120-min timeout.
  - R-H2, R-H3, R-H6, R-H7, R-H11, R-H14 PASS.
- Prediction changes:
  - "No admissible method at this reference" in ≥ 5 of 6 runs (about 90%), replacing the method-choice prediction.
  - [exact] the batch radius ≥ the reference radius.
  - |η*₁ − 1| ≤ 1e-6 in float64, allowing for CG's floating-point drift.
  - Bind frequency and loss-lost bands as in round 4.
- Required fixes:
  1. Score the step defined at L79 (L44).
  2. L157 and L176 as above.
  3. The overshoot defined on steps (N1), with both orders and "undetermined" (N2).
  4. Candidates that can be admissible, or the fallback stated as predicted and the decision narrowed (N3).
  5. The cost and timeout (N4).
  6. The P1 script, traced before the gate.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=70f4e956bce81bf64643e4c894692c19 items=R-H0a
ROW: FAIL
SIGN gate=P1 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=70f4e956bce81bf64643e4c894692c19 items=R-H0p,R-H00,R-H1,R-H1b,R-H2a,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 6: P1 rev 12, full audit, done directly (2026-11-30; the contract is 56 lines)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 fc25194a3f124094032af21547e47a2d. Rewritten on the owner's decision of 2026-11-30: "a relatively accurate guess on R is more than enough".
RULINGS:
- BEST_STEP line 9, "The only cap is the edge of $R$.": obeyed. Only the estimator of the edge is chosen, never whether to cap.
- BEST_STEP line 40, the definition of R, target-free: obeyed (every estimate along u, no targets; "the exact batch radius is at least the full-data radius" is stated correctly, with no order claimed for the estimates).
- BEST_STEP line 191: obeyed (no training run).
- Owner, divergence classes: obeyed ("(i) left R or unclassified"; non-finite = bug check).
- Owner, 2026-11-30, the rough guess: the factor-2 tolerance is disclosed as the owner's.
OWNER QUESTION: none.
R-H0p: PASS
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | - **Rule:** the cheapest candidate with ρ̂_m/ρ̂_ref in [1/2, 2] at every point is chosen. If none passes, 5 stays. Every candidate's worst ratio is reported.
- In BEST_STEP terms, the option is an estimator of ρ(u), judged against another estimate (order 32 on pool ∪ batch), labelled as an estimate with no bound against R, at the owner's tolerance. No theory object is an option, no spread is a bound, and nothing is called R.
- A consequence for the owner to see, not a FAIL: on the over side a factor-2 tolerance lets a step go up to 2× past the reference estimate of the edge, so outside R as estimated. That is class (i) material under E10, and the owner's tolerance covers it.
- Round-5 findings: the dropped parts (score, overshoot rule, bind frequency, cost) fall with the rewrite. The carried labels are fixed: edge_lin linearised, the Galerkin source (L26, CG from 0), the series_flops convention, GATE in the command.
- Row:
  - R-H0 PASS.
  - R-H0a: PARTLY_ANSWERED (E10 gives the cap; nothing in theory/ gives a cheap estimate's precision).
  - R-H00 PASS (the decision is the design's cap estimator; the precision is the owner's factor 2; effort small).
  - R-H1 PASS (all estimates named; the reference is an estimate).
  - R-H1b: conditional PASS at the contract stage; p1_rough.py goes to the code audit and my trace before the gate (L47).
  - R-H2 PASS. R-H2a PASS (the candidates' error against the needed factor 2 is exactly what is measured).
  - R-H3 PASS (K, carry order 1 and the CG count are parameters).
  - R-H6 PASS (factor 2 disclosed as the owner's; 0.999 guard owner-allowed).
  - R-H7 PASS.
  - R-H8 PASS: cost by series_flops, 9 × 106F + about 214F + 192F ≈ 1.4e3F per point, 1.7e13 flops, consistent. One non-blocking note on predictions follows.
  - R-H11 PASS (one seed, preliminary). R-H14 PASS (each revision new).
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | - Order 24 passes everywhere (80%; 24→32 spread 1–12.5% at solver points); order 12 passes (55%); the carry passes (50%); r_lin fails at ≥ 1 early point (65%); a batch-only candidate leaves [1/2, 2] at ≥ 1 MSE point (55%; F15's 2.18); non-finite values 0 (95%).
- Non-blocking, text-only (to the author): "order 24 passes everywhere (80%)" uses the 24→32 spread, but candidate 3 is batch-only and the reference is pool ∪ batch. Its ratio is dominated by the batch-vs-pool difference (F15 up to 2.18, medians), not by the order. It is inconsistent with the contract's own 55% for a batch-only failure.
- Theory admin's prediction:
  - [exact] the exact batch radius ≥ the exact reference radius, since the reference set contains B_t, so every batch-only candidate is biased upward in exact terms.
  - Fact-based (F15, F10, F2; one seed): order 24 on the batch passes at every one of the 80 points: 45%. Order 12: 35%. The carry passes: 25% (v2's carried estimates scatter 0.35–2.83 around fresh). r_lin fails at ≥ 1 point: 60%. "None passes" (candidate 5 stays): 40%. Every failing ratio is above 1 (batch over the reference) on ≥ 80% of failures: 70%. Non-finite values: 0 (95%).
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=fc25194a3f124094032af21547e47a2d items=R-H0a
ROW: PASS
SIGN gate=P1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=fc25194a3f124094032af21547e47a2d items=R-H0p,R-H00,R-H1,R-H2,R-H2a,R-H8

---
# theory_admin:t6, round 6 delta: P1 rev 12.1 (2026-11-30; diff from fc25194a: candidate 1's line and CHANGES only)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 6e338d5c7b64d70873faa566cfa19938.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | measured only as an estimate against the order-32 reference, never used as a cap or constraint in this task.
- No theory claim is added, and R-H0p still passes.
- Text-only, to the author for a diff-confirm (closed admin's area too): the rule (L21) picks "the cheapest candidate" for the design's cap, so if r_lin passed it would be chosen as a cap, which closed/SUMMARY:24 forbids. State that candidate 1 is reported but excluded from the choice, or that choosing it needs a reopening under closed/.
- PASS stands.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=6e338d5c7b64d70873faa566cfa19938 items=R-H0a
ROW: PASS
SIGN gate=P1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=6e338d5c7b64d70873faa566cfa19938 items=R-H0p,R-H00

---
# theory_admin:t6, diff-confirm: P1 rev 12.2 (md5 294b7e53884f96d1b11de82705ce623c, 2026-11-30)
- Confirmed as asked: r_lin is excluded from the choice (L21, closed/SUMMARY:24); the factor-2 over-side is stated as E10 class (i) material (L22); the order-24 prediction is tied to F15's batch-vs-pool gap (L41). Nothing else changed in meaning. PASS stands.
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0a
ROW: PASS
SIGN gate=P1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0p,R-H00,R-H8

---
# theory_admin:t6, R-H1b theory-to-code trace: P1 rev 12.2 code (2026-11-30; done directly)
Traced: `$SCRATCH/hn_logs/held/P1/code/bs_optimizer/bench/p1_rough.py` (md5 d9a390ea1abfb4eaaeea23d4458b5608) and `run_p1.sh` (md5 53fd78b412a96bd679e9674d59f6348e), against contract md5 294b7e53884f96d1b11de82705ce623c, with the worker's TRACE.md.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/P1/code/bs_optimizer/bench/p1_rough.py | CHOOSABLE = ["k12", "k24", "carry", "k32"]
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/P1/code/bs_optimizer/bench/p1_rough.py |     sqR = sqP + sq[32]
- **Root test (candidates 2, 3, 5).** sq_norms (lines 258–270) sums squared per-order output-coefficient norms from series.taylor in float64. rho (273–275) passes their square roots to rootR.radius_from_norms on the prefix of orders 0..k. This is BEST_STEP §5's Cauchy–Hadamard root test on finitely many terms, an estimate [truncation: finite K; envelope fit], labelled batch-only. It agrees with the definition, as a1s1b_red.rho_of.
- **Candidate 1, r_lin.** 1/max of the per-source linearised rates from the order-1 pass (lines 401–406): F2's edge_lin object [truncation: linearised; batch-only]. It is excluded from the choice (CHOOSABLE, line 51), as closed/SUMMARY:24 requires. Note: it includes the bench's removable tanh/softmax sources (H1), so it is expected to under-state the radius; this is reported, not used.
- **Candidate 4, carry.** ρ̂₃₂(s)·|z₁(u_s)|/|z₁(u_j)| (lines 416–419) is the contract's formula and oh1.py's [truncation: carry order 1; batch-only]. Open choice: the lag 6–9 is the late half of a 10-step window, so the carry is read at its oldest. That is a conservative reading of "every 10 steps"; label the result "carry at lags 6–9 (worst half of the window)". Non-blocking.
- **Reference (TRACE item 5).** Summing squared norms over pool and batch, then the root test (lines 423–428), is the root test on the union of the two input sets. Its limsup is the larger of the two sets' rates, so it estimates the union's radius, which is exactly min(radius_pool, radius_batch) (BEST_STEP line 40; Theorem 1.1, the outputs of all points). That is the object the contract names ("on 256 held-out sequences plus the step's batch"): not "roughly" the smaller radius, but the union radius by definition. Consequence, already in my round-6 prediction: in exact terms every batch-only candidate's ratio is ≥ 1. The pool-only ρ̂₃₂ is logged, which suffices to read it.
- **Ratios and rule.** ratio = est/ρ̂_ref32 (lines 436–446); the rule is the cheapest choosable candidate inside [1/2, 2] at all 80 points, ordered by series_flops (carry 10.6F < k12 30.5F < k24 72F < k32 106F). This matches the contract's "cheapest"; the contract's list order is printed too. Non-blocking: make the contract's "cheapest first" list match the series_flops order.
- **Divergence classes.** A non-finite value anywhere is labelled "(i) left R or unclassified", checked as a software or arithmetic bug before use, and the choice is withheld (lines 282–287, 114–115). This agrees with ESTIMATORS E10 item 5 and the owner's ruling.
- **Directions.** d_SOAP from the replay; u_GN = −G_B⁺g_B by CG from 0 (64 iterations) with g_B at θ_j on B_j, so it lies in range(G_B) (E9 met) and the true residual is logged. A labelled stand-in, never "the step".
- **Open choices:**
  - 4 consecutive replay steps per state: sound (SOAP's step exists only for its own batch);
  - the new held-out pool draw (seed 31041), with its token md5 logged: sound;
  - flops by series_flops only, per the ruling: sound.
- **Replay check:** bit-exact against F1c's logged held-out loss, and against pinned tensors where they exist (CE θ_150, θ_500). Equal to what is available.
R-H1b: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0a
ROW: PASS
SIGN gate=P1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0p,R-H1,R-H1b,R-H2,R-H8

---
# theory_admin:t6, gate v5 binding lines (2026-11-30; append only, per NOTE_FORMAT.md and G1 INSTALL.md §3)
DECISION: which estimate of ρ(u) the design's cap uses, on both losses (OH1 v4 and later design steps).
QUOTE: best_step/BEST_STEP.md | The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level
R-H0a: PARTLY_ANSWERED
SIGN gate=P1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0a
ROW: PASS
SIGN gate=P1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0p,R-H1,R-H1b,R-H2,R-H8
SCORED: P1_rough_smoke | runs to completion, all outputs finite, wrapper OK | P1 SMOKE OK; p1_rough.py ce/mse and summarize exit 0; nonfinite 0, flags 0 (node/P1_rough_smoke.log) | held | smoke only: its CHOICE line is labelled "SMOKE: not a result"
SCORED: P1_rough_choice | t6: "none passes" 40% (modal: some candidate passes, 60%); order 24 passes at every point 45%; proposer: order 24 passes 50%, order 12 40%, carry 35% | CHOICE [final]: none passes, candidate 5 (k32) stays; complete, 0 nonfinite (bso_P1_rough/summary.log) | missed | my modal outcome missed (I gave "none passes" 40%); the proposer's 50%/40%/35% also missed. CE alone would have passed for k24 and k32 (0 of 40 outside); MSE fails them all
SCORED: P1_rough_direction | t6: [exact] every batch-only candidate ≥ the reference in exact terms; failing ratios above 1 on ≥ 80% of failures (70%); a batch-only candidate leaves [1/2, 2] at ≥ 1 MSE point (proposer 55%) | every out-of-band ratio is above 2, none below 1/2; MSE k32 up to 75.8×, k24 76.5×, k12 89×, rlin 28× (13/40 outside for k24 and k32); worst on the GN direction at early states (MSE state 50: k32 median 11) | held | the direction follows from BEST_STEP line 40: the union's radius is the minimum over its inputs, and on MSE held-out inputs set a much smaller radius than the 32-sequence batch
SCORED: P1_rough | t6: "none passes" 40% (modal: some candidate passes); failures batch-above-reference (70%) | none passes, k32 stays; every out-of-band ratio is above 2, MSE up to 76×; 0 nonfinite | missed | the modal choice missed; the direction held (detail lines P1_rough_choice, P1_rough_direction)

## Miss triage (owner PS12 rule) — theory_admin:tm5, 2026-11-30
Per-step causes first. P1_rough_choice and P1_rough missed only the modal choice ("some candidate passes" 60%); the outcome was "none passes, candidate 5 (k32) stays". Cause = the ESTIMATOR's batch-only reading: on MSE every batch-only root-test candidate overstated the order-32 pool-and-batch reference by more than 2× at 13 of 40 points (up to 75.84×), mostly along the order-1 GN direction at early states; CE alone would have passed (0 of 40). The direction (batch-only ≥ reference, exact) held (P1_rough_direction, L392). Explained at theory/DESIGN.md L209 (scope note from F21). The decision P1 served was taken: k32 stays, and OH1 v4's MSE leg caps at a held-out pool (STATUS.json P1 = done, next "F21 used by OH1v4_MSE (held-out cap)"). Target, readout and code ruled out (L391–L393). Nothing open bears on a current decision.
MISS-ROUTED: P1_rough_choice | no task: explained at theory/DESIGN.md L209 (batch-only root test overstates the reference > 2× on MSE early); decision taken (k32 stays; held-out cap in OH1v4_MSE)
MISS-ROUTED: P1_rough | no task: same cause as P1_rough_choice above; direction held (P1_rough_direction); task done
