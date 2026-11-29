# Proposal P3 (rev 2): derive the memory estimator, the gain and the averaging of the second moments, from BEST_STEP §7 (theory task, no GPU) (active admin as proposer, 2026-11-29)
Status: rev 2 answers the batch of all four audits (`active/gates/notes/P3_{closed,knowledge,theory,active}.md`; see CHANGES). On completion the derivation goes to `theory/inbox/`, and it is audited by the theory admin before anything rests on it.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the batch best step (BEST_STEP §7, Theorem 10), whose information is the conditional mean given what the step saw. Stage: charter §3 stage 4 (design), the memory direction ("guess the kernel and the uncertainty… find the cheapest way to do it well").

## Decision (R-H00)
- **Next decision this changes:** which gain and second-moment averaging the memory direction's design uses. That is the memory direction's next design (OH1 v4 and later); OH1 stays on hold until this derivation is audited (owner, 2026-11-29, option 2). The options:
  - (i) a per-direction estimator, once one with a stated small bias exists;
  - (ii) the per-tensor pooled ratio (`gain=pool`) as the derived choice, with its truncation stated;
  - (iii) a derived averaging, e.g. shrinkage of per-direction estimates toward the pool, with a weight from Theorem 12 applied to the second moments.
- **Why now** (all inputs unaudited or preliminary, labelled):
  - **F20** (P2; 1 seed, 2 states, CE; preliminary): 0.954 of the averaged one-step split is information (I 0.0636 / 0.0193 nats against O 0.0011 / 0.0028 at θ_150 / θ_500).
  - **The OH1-r3 step-1 miss** (+0.16 at arm 1, seed 5; R-H2b in `held/theory_admin3/oh1r3_miss.md`, unaudited as a fact). Mean χ of the per-direction clipped pi1 estimator was 0.41–0.58 across seeds (arm 1, `bso_OH1_v3_ce`, `res[0].diag[].chi`: 0.412–0.491 / 0.448–0.584 / 0.420–0.489), against F5's pooled 0.046–0.224 (CE).
  - **The two diagnostics** (OH1-r3 deltas 1–2, run 15:20–15:22, `bso_OH1_v3_ce/ce_s5_a9.json` and `ce_s5_a10.json`; seed 5, unaudited):
    - gain=pool ends at 1.3741 (end/floor), with mean χ falling 0.37 → 0.15 (source: held/theory_admin3/oh1r3_miss.md; one seed, preliminary). Predicted 1.345 (1.33–1.37); just outside the range.
    - pi1 with xfit in place of xsep ends at 1.4987. Predicted 1.47 (1.43–1.50).
    - So the per-direction estimator carries about 0.12 of the 0.16 miss, and xsep is cleared. Pool is still 0.04 behind v2's 1.332 (const, capped, xfit), so the estimator is not the whole story.
  - **DESIGN §0 item 3**, verbatim: "Still open: the time-averaging of the second-moment estimates, and the averaging of the kernel estimate".
- **Order of work** (active instance 2, fix 1): the diagnostic favours branch (ii) or (iii), so item 3 (is the pool the derived estimator, and under what assumption) is done first, then items 1–2.
- **Precision that decision needs** (theory fix 1). The step uses χ̂ν, not χ̂, so the quantity that sets the step is **the effective weight of the reading, w = E[χ̂ν²]/E[ν²]**, the slope of the update on the innovation.
  - Required: the bias of w below about 0.05 where true χ ≈ 0.
  - For scale: the measured per-direction mean χ̂ is 0.41–0.58; the theory admin's simulation of single readings gives w = 0.49–0.64 at χ = 0.
  - E[χ̂] is reported as well, but the decision rests on w.
- **Expected effort: medium.** One derivation, about one agent session, plus the theory audit. No GPU.
- **Stop condition:** a statement with proof, hypotheses and mark, in `theory/inbox/`, giving:
  1. the bias and variance of E[χ̂] and of w for the single-reading estimate 1 − ς̂²/ν̂² at **χ > 0** (clipped), with their variances, and the effect of pi1's time averaging, under **both** noise readings (χ = 0 is already given by ESTIMATORS E3; the unclipped case is exact, w = χ whenever ς̂² is unbiased (Theorem 11, E1), and item 1 must reproduce it):
     - (a) the two-halves ς̂² of M3a (1 degree of freedom);
     - (b) Theorem 11's within-batch ς̂² from the spread of the |B| per-sequence contributions (|B| − 1 degrees of freedom);
  2. ESTIMATORS E4's [open] estimator: an estimator of χ_k (per weight-basis direction, and per kernel mode where Theorem 12 applies) whose bias in w is O(1/T_avg) over an averaging horizon T_avg (a parameter), with the condition on the drift of σ_k² for it to hold;
  3. what the per-tensor pool drops beyond E4's equal-SNR truncation (E4 already gives that the pool is exact as the gain of the summed reading, and a truncation per direction under equal SNR within the tensor).
  - **Truncations stated (M3, R-H3):** one scalar reading per direction; the conditional mean affine in the reading, Theorem 13 degree m (a parameter; items 1–2 are derived for m = 1 and say what m > 1 adds); off-diagonal covariance between directions dropped; the basis fixed between refreshes; pi1's prior is the last estimate (persistence); λ averaged by the same rule (lamavg=pi1, not derived, DESIGN §4).
  - Item 3 is done first. If item 2 cannot be derived, the task stops with items 1 and 3 and a statement of what is missing.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED** (theory admin 3).
  - **Given:**
    - Theorem 12: χ_k = σ_k²/(σ_k²+ς_k²) exactly, as a ratio of expectations.
    - **Theorem 11 gives ς_k² within one batch**, verbatim: "For fixed targets, $\hat e_k$ is unbiased with variance $c_B(\langle u^2\rangle-e_k^2)$". So ς² is estimable from the spread of the |B| per-point (or per-sequence) contributions, with |B| − 1 degrees of freedom. The 1-dof two-halves reading (M3a) is the code's choice, not the theory's limit. oh1.py's `ashr=2` already uses the spread for a₁.
    - M3: χ = 1 − ς²/E[ν²], with "Both quantities on the right are moments of things the step sees".
    - **theory/ESTIMATORS.md E1, E3, E4 and theory/ACCOUNTS.md (4)** (merged 4a440d6): E3 [exact under a Gaussian model] gives E[χ̂] and w at χ = 0 for both readings (two halves 1 − 2/π ≈ 0.363 / 2/π ≈ 0.637; within-batch 0.151 / 0.484); E4 gives the pool as exact for the gain of the summed reading and as a per-direction truncation under equal SNR, with a ratio-of-sums clip bias of order √(2/T); E1 gives ς² unbiased from one batch.
  - **Not given:** item 1 at χ > 0 with variances and after pi1's time averaging (E3 [open]); item 2, E4's [open] estimator with its horizon and drift condition; item 3's residual beyond the equal-SNR truncation. So the task is a derivation of only these.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F5 measures the pooled per-tensor gain along SOAP (one seed, untuned rates). Verbatim: "- **CE, rate 0.02:** 0.046–0.224." MSE 0.077–0.681.
  - Not measured: the per-direction distribution of χ, and any estimator's bias.
  - OH1-r3's step-1 jsons log only the mean χ. The OH1-r3 step-1 result and the diagnostics are our design's results; they are to be filed in `active/inbox/` by the main agent and cited there as unaudited. Until then they are cited by run directory.
- **R-H0c, closed: NOT_DONE_BEFORE.**
  - OH5 (a measured per-tensor gain in place of β₁). ON_HOLD line 89, verbatim: "no theory-backed account of why it helps"; line 91, verbatim: "**What would settle it:** that account first (charter stage 3), then published SOAP at 3 seeds." The closed-admin note at line 163 (CAL6) disputes that wording.
  - This derivation is the estimator part of that account, so it serves OH5's settlement without settling it.
  - Closed-admin note 3 asks for "the per-direction gain as M3 states (with Lemma M3a's half-batch noise), per-tensor pooling as a stated truncation arm"; that matches items 1 and 3.
  - OH3: the same. C8 is not touched.
- **So the task is:** a derivation of what the theory leaves open. No measurement.

## Predictions (written before the derivation)
**Theory admin 3** (`active/gates/notes/P3_theory.md`; Gaussian readings, by simulation; exact formulas expected):

| ς̂² | true χ | E[χ̂] clipped | w |
|---|---|---|---|
| two-halves, 1 dof | 0 | 0.36 | 0.64 |
| two-halves, 1 dof | 0.1 | 0.38 | 0.66 |
| two-halves, 1 dof | 0.3 | 0.41 | 0.70 |
| 31 dof (Theorem 11) | 0 | 0.16 | 0.49 |
| 31 dof (Theorem 11) | 0.1 | 0.18 | 0.52 |
| 31 dof (Theorem 11) | 0.3 | 0.22 | 0.60 |

- **Item 2:** the ratio of time sums Σς̂²/Σν̂² over T steps has a clip bias at χ = 0 of roughly 0.4·√(2/T). Bias < 0.05 needs T ≳ 130 steps per direction. That is longer than σ_k² can be assumed constant, which forces pooling across directions or kernel modes (80%).
- **Item 3:** the per-tensor pool is exact for the mean gain under equal SNR within the tensor (70%). Otherwise it is the energy-weighted average χ, which over-gains the low-SNR directions when applied per direction.
- **Unclipped:** unbiased in the ratio only to first order. It has negative χ̂ at large noise; it does not follow noise, but it is high-variance.

**Proposer:**
- Item 1: E[χ̂] at χ = 0 is 0.3–0.5 for 1 dof (75%; the theory admin's 0.36 is inside). The measured 0.41–0.58 is after pi1's time averaging and kurtosis rule, so it should match only in order of magnitude.
- Item 2: pooling across directions or time is forced (70%).
- Item 3: the pool is exact under equal SNR (65%).
- The diagnostic's pool at 1.374, still 0.04 behind v2, suggests item 3's "what it drops" is not negligible. P(the derivation names a second term that pooling misses, e.g. the basis rotation or the drift of σ_k² between refreshes) = 50%.

## Cost
No GPU. One agent session for the derivation, then the theory admin's audit. A seconds-long CPU check by simulation on synthetic draws (login node, no allocation) is allowed, not required.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 9–13 and §7–§8; DESIGN M1–M3, M3a and §0 item 3. New mathematics: this derivation, to `theory/inbox/`.
- **Facts used:**
  - F5 (pooled gain along SOAP; preliminary);
  - F20 (P2; 1 seed, 2 states, CE; preliminary);
  - the OH1-r3 step-1 result and the R-H2b (`held/theory_admin3/oh1r3_miss.md`; unaudited);
  - the pool and xfit diagnostics (labels `OH1r3_diag_a9_s5`, `OH1r3_diag_a10_s5` in `$SCRATCH/hn_logs/runq.log` 15:20–15:22; files `bso_OH1_v3_ce/ce_s5_a9.json`, `ce_s5_a10.json`; unaudited). Item 3 is checked against these.
- **Tried before:** OH5 and OH3 (on hold); the pi1 and pool estimators in bso.py (`pi1_update`, `pool`), analysed in part by ESTIMATORS E3–E4 and ACCOUNTS (4) (χ = 0 and the pool identity); the rest is not derived.
- **What is different:** a derivation in place of a chosen estimator.
- **Movement history:** OH5, OH3 (on hold; not moved). Stuck loop: no.

## CHANGES (rev 2, 2026-11-29; one revision for the batch of four audits, SWARM_SETUP §2a)
1. **Theory fix 1 (R-H00):** the precision is stated on the effective weight w = E[χ̂ν²]/E[ν²], and w is added to stop items 1–3.
2. **Theory fix 2 (R-H0a):** Theorem 11 gives ς² within one batch with |B| − 1 dof. Item 1 now covers both readings.
3. **Knowledge fix 1:** χ range 0.41–0.58 across seeds; precision scale stated as about 0.4–0.6.
4. **Knowledge fix 2:** the OH5 quotes (lines 89 and 91) are verbatim and separate, with the CAL6 dispute noted.
5. **Knowledge fix 3:** P2 cited as F20.
6. **Knowledge fix 4:** the OH1-r3 results are our design's, for `active/inbox/` (main agent), labelled unaudited.
7. **Active fixes 1–3 (non-blocking):**
   - the order is item 3 first;
   - the diagnostic runs are named in Lookups.
8. **New input:** the diagnostics' results (pool 1.3741, xfit 1.4987) are added to "why now", with one proposer prediction about item 3.
9. All admins' predictions are in the contract.


## CHANGES (rev 2.1, main agent, 2026-11-29)
- Removed the two lines that planned OH1-r3 step 2 on gain=pool before the derivation (closed and active admins: they contradict the owner's hold); line 7 now names OH1 v4 and later. Nothing else changed.
## CHANGES (rev 2.2, main agent, 2026-11-29)
- Closed R-H0c(a)/R-H5, active R-H0a/R-H0, theory fix 1: Needed? block cites ESTIMATORS E1/E3/E4 and ACCOUNTS (4); the stop condition keeps only what they do not give.
- Closed R-H3: M3's truncations stated, degree m a parameter (items derived for m = 1).
- Closed R-H5: 0.11 → 0.15 with its source.
- Theory non-blocking: the exact unclipped result (w = χ when ς̂² is unbiased) is a reference item 1 must reproduce.
