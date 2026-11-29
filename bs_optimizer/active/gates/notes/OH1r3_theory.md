# Gate note: OH1-r3 (OH1 v3) — theory admin, instance theory_admin3, 2026-11-29

- **Audited:** `$SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md`, rev 6.1, md5 135e73b2cca29a8f657ee5e2f3f23b9a. The run must use a committed copy with the same text (the contract pin, CHANGES 28).
- **Code read:** `held/oh1/v3/oh1.py`, md5 14479047485b9a949d81a3a9d996a0f4: the xsep path (lines 332 and 390–393) and pi1.
- **Calibration:** PASS this session (`$SCRATCH/hn_logs/held/theory_admin3/calibration.md`).
- **Earlier rounds:** rev 3 FAIL and rev 4 FAIL (R-H3 only). Details in `$SCRATCH/hn_logs/held/theory_admin3/gate_oh1_v3.md`; the noise analysis is in `oh1_v3_noise.md` there.
- **Authorship:** this instance did not write the contract or the code.

## R-H0a: what the theory already answers (unchanged since rev 3)
- **Not decided: the end loss after 600 steps.** BEST_STEP §8, verbatim: "Anything about more than one step or about the final loss." It is measured.
- **Answered (a computation, done): the cost per step.** It is counted, and T4 checks it against logged flops to within 0.2F.
- **Answered: the scale for a given u.** DESIGN O4, verbatim: "$\min_\eta\Phi_1(\eta u)$ is attained at $$\eta^*=-\frac{\bar g\cdot u}{u^\top Gu}$$".
- **Answered in direction only: the jsub cut.** BEST_STEP Theorem 12, verbatim: "the noisier a mode's reading, the less the step follows it". So a scale read on fewer sequences, not shrunk, follows more noise. The theory gives no magnitude over 600 steps.
- **M3's setting.** DESIGN §2, verbatim: "$d_t$ is a function of $\mathcal I_t$, and $\theta_{t+1}=\theta_t+d_t$". It holds with xsep=1. I checked the code:
  - the scale's sequences come from `ys.draw(min(a["jsub"], B), gsep)`, using their own generator, 7070+seed;
  - `xnext` is not called under xsep;
  - the training batches are unchanged.

## Delta, revs 5–6.1
- **R-H3: fixed.** The missing truncations are now stated. QUOTE: "**pi1's prior is the last estimate (persistence)** [truncation: no transport of these second moments between steps]". λ's pi1 averaging (lamavg=pi1) is stated as not derived and equal across arms. The orders ktr, gdeg and kedge are parameters, fixed at 1, and any other value raises (B2).
- **R-H00 and R-H8 (the noise step): done.**
  - Arms 7–8 are the lean=0 twins of arms 1–2.
  - The rule is: n = ⌈2(σ_r/0.005)²⌉; θ = max(0.01, 2·SE); "not resolved" is a possible outcome.
  - Non-blocking: QUOTE "σ_r is the spread of the lean=1 − lean=0 end differences, with the seed effect paired out." The 0.006 cut-off and the n formula are written for the per-run σ_r. That is the sd of the paired differences divided by √2. Applying them to the sd of the differences itself is conservative: it only adds seeds. State the √2.
- **Flop reconciliation: the worker's figure is correct, and my "about 2e12" was wrong.**
  - Step 1 is 600 × (8.87 + 6.00 + 9.32 + 6.45) F × 1.51e8 = 2.78e12 per seed, so 8.3e12 for 3 seeds.
  - The lean=1 lines are reused as arms 1–2 of the main run. So the new cost of the noise step is only arms 7–8: 600 × 15.77F × 1.51e8 × 3 = 4.3e12.
- **(b2), cadence of λ and the samp GG basis together (CODE_AUDIT F4): PASS on my row.**
  - λ and the samp basis are both estimates of G, so (b2) still names the operator.
  - Rev 6.1 states correctly that (b2) holds only under SOAP's zero-reading GG decay, and decides only "do not thin the sampled reading under SOAP's GG averaging".
  - Whether (b2) stays in the rule is the active admin's ruling.
- **Disclosed constants (owner rules 833f6be and 18ab70d): PASS.**
  - b2=0.95, pf=10 and the zero-reading decay come from published SOAP; their open derivation is DESIGN §1 item 3. etol and nback are in control arm 4 only.
  - Non-blocking (R-S2): "do not depend on their values" for (a) and (b1) overstates. Those differences are measured at fixed values of the constants, and their sizes may still interact with the constants, as (b2)'s does. Better wording: "are measured at SOAP's values".

## Prediction (unchanged where not stated; seed 5, end/floor)
| arm | step 600 (90% range) |
|---|---|
| 1 | 1.337 (1.315–1.36) |
| 6 | 1.345 (1.325–1.37) |
| 2 | 1.352 (1.33–1.375) |
| 3 | 1.347 |
| 4 | 1.347 |
| 5 | 1.349 |
| 7 (lean=0 twin of 1) | equal to arm 1 within ±σ_r |
| 8 (lean=0 twin of 2) | equal to arm 2 within ±σ_r |
| SOAP | 1.3604 |

- **σ_r:** 0.005 (0.003–0.011); P(σ_r ≤ 0.006) = 55%.
- **Differences:**
  - arm 6 − arm 1: +0.008 ± 0.010;
  - arm 2 − arm 6: +0.010 ± 0.010 (gne ties λ and the basis cadence).
- **Branches at n = 3:** P(b1) = 40%, P(b2) = 40%, P(a) = 35%. "Not resolved" is likely if σ_r > 0.006.
- **Instability:** P(any non-finite value in a decision arm) = 5%.

## Row
- R-H1: PASS
- R-H2: PASS
- R-H2a: PASS
- R-H2b: N/A (before the run)
- R-H3: PASS
- R-H6: PASS
- R-H7: PASS
- R-H8: PASS
- R-H11: PASS
- R-H14: PASS
- R-H00: PASS
- R-H0 (Needed? and Lookups present and correct): PASS

QUOTE FILE: $SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md
QUOTE: **Its setting holds only with `xsep=1`** (rev 4): each training batch B_t is a fresh uniform draw, independent of the targets and of the earlier batches, and θ_{t+1} depends on B_t and on the separate scale sequences S_t, not on B_{t+1}.

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
# Delta audit, rev 6.3.1 (CONTRACT.md md5 4de83f9c62304830a4e2fa91e042bb4e; theory admin 3)
- **The decision now rests on (a) against (b1) only (arm 6 − arm 1).** Rule: (b1) if D > θ; (a) if D < θ − 2·SE; otherwise "not resolved"; θ = max(0.01, 2·SE).
  - Sound: every outcome is distinct and noise-aware, and "not resolved" routes no effort.
  - (b2) is now a conditional number that opens the GG-averaging task if it exceeds θ. That is consistent with my rev 6.1 point that (b2) depends on the underived decay rule. PASS.
- **Both wording notes are folded in.**
  - QUOTE: "σ_r = sd(lean=1 − lean=0 end differences over the 6 pairs: arms 1 and 2 × 3 seeds) / √2, since each run carries noise σ_r." This is correct and matches the n formula.
  - "Measured at SOAP's values" is used for (a) and (b1).
- **Restated odds for the new rule.** D = arm 6 − arm 1 is predicted at +0.008, with sd 0.006 for the prediction and SE about 0.004 for the measurement once n is set by step 1. So θ = 0.01 and (a) needs D < 0.002.
  - P(b1) = 40%;
  - P(a) = 20%;
  - P(not resolved) = 40%.
- **The reported (b2), arm 2 − arm 6:** +0.010 ± 0.010, with gne tying the λ and samp-basis cadences. So P(> θ, which opens the GG-averaging task) = 45%.
  - The contract's line 206 carries the worker's 35% from my earlier λ-only figure (+0.007). My figure for the tied cadence is +0.010.
- **Other row items:** unchanged (PASS).

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
DIAG arm 10 (arm 1, xsep=0, so the scale is read on the NEXT training batch via xfit, as v2; gain=pi1 kept; seed 5, 600 steps): predicted 1.490 (90% 1.45–1.52), P(≤ 1.37) = 10%. Reasoning: R-H2b cause (1) is the per-direction clipped pi1 gain (mean χ ≈ 0.47, so u is noise-filled and η* shrinks 3–10× from k≈50). xsep only changes where â₁ and uᵀGu are read, and both reads are unbiased and independent of u, so the curve should track arm 1 (1.4971). The xfit pre-fit of the next reading along u touches one direction per step: a few 1e-3 either way. Reading rule (rev 6.4 appendix) checked: sound, with σ_r ≈ 0.003, far below the 1.37 cut. Wording fix: arm 10 reads on the NEXT training batch (xfit), not "the training batch". The cap is tested by neither arm (T4 ruled it out to k=100).

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
DIAG scored (seed 5, step 600): arm 10 (xsep=0) 1.4987, my prediction 1.490 (1.45–1.52): held; xsep has no effect (arm 10 equals arm 1 within σ_r). Arm 9 (gain=pool) 1.3741, my prediction 1.345 (1.33–1.37): missed narrowly; direction held (it recovers 75% of the gap). Reading: "the gain estimator" (1.374 is about 1.3 σ_r above the 1.37 cut and about 40 σ_r below arm 10). Remaining +0.042 against v2: opens after k≈100, so not the cap. It points to the pooled gain staying at 0.15–0.27 against an effective 0.1 for const (M4: the gain should decay). Step 2: gain=pool [stated truncation], edge=none, xsep=1, control arm 3 (const) kept. Details in held/theory_admin3/oh1r3_miss.md.

R-H0a: PARTLY_ANSWERED
ROW: PASS
