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
