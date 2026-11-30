# Proposal P7 (rev 1): the gain's averaging horizon from SOAP's own second moment, read along published SOAP on CE (active admin as proposer, 2026-11-29)
Status: rev 1, for the four audits and the code audit. No GPU time is used before the gate record `active/gates/P7.md` exists. P7 runs published SOAP only (no OH1 code), so the owner's hold on OH1 (ON_HOLD:36) does not apply to it; its result feeds OH1 v4 after P3.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the batch best step (BEST_STEP §7, Theorem 10), whose information is the conditional mean given what the step saw, with the per-mode gain χ_k of Theorem 12. Stage: charter §3 stage 4 (design), the memory direction: "find the cheapest way to do it well". Memory is the second concern: "assume the network is massive", so every extra stored tensor counts.

## Decision (R-H00)
- **Next decision this changes:** which averaging horizon T_avg the memory design's gain uses (OH1 v4, after P3), and whether the design needs any extra pass or stored tensor to get the noise variance.
- **Why it is cheap.** SOAP already stores the theory's noise variance. In SOAP's eigenbasis, its second moment v and first moment m give, per weight-basis direction q, **ς̂_q² = v_q − m_q², which is Theorem 11's ς_k²** (the variance of the batch reading about its mean). So
  χ̂_T = 1 − Σ_{t∈T}(v_q − m_q²) / Σ_{t∈T} ν_q²
  is Theorem 12's χ_k, up to the averaging over the horizon T alone. Nothing else is estimated, and the |B|-spread pass of ESTIMATORS E1 (one extra backward per sequence group) is not needed.
- **The options:**
  - (i) T_avg = 32; (ii) 64; (iii) 128; (iv) 256 steps (ratio of sums, ESTIMATORS E4).
- **Rule.** Along one published-SOAP CE run (rate 0.025, F1c's tuned rate), compute χ̂_T for each T on every tensor, every 10 steps from step 105 on. Adopt the **smallest T whose run-mean χ̂_T, pooled per tensor and energy-weighted as F5, lies inside F5's CE range 0.046–0.224**. Since ς̂² = v − m² is exact by Theorem 11, the adopted T fixes the gain completely; the design then reads ς² from v at no memory cost.
- **Precision that decision needs:** the bias of the effective weight w (P3's quantity) below about 0.05 where χ ≈ 0. E4 gives a clip bias of order √(2/T), so the four T values bracket that level (0.25, 0.18, 0.125, 0.088 before the 0.4 factor of P3's prediction).
- **Expected effort: small.** One SOAP run with an added readout, one seed, plus a summary script.
- **Stop condition:** the table of run-mean χ̂_T per T and per tensor, the adopted T, and the per-direction distribution at that T.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: Theorem 12, χ_k = σ_k²/(σ_k² + ς_k²); Theorem 11 gives ς_k² as the variance of the batch reading; E4 gives the ratio of sums with clip bias of order √(2/T) (ESTIMATORS E4, line 57).
  - Not given: which T meets 0.05 on this bench, since σ_k² drifts. That is measured here.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F5 (knowledge/soap/FACTS.md line 106): pooled gain along SOAP, CE rate 0.02, 0.046–0.224; MSE 0.077–0.681. One seed, untuned rate.
  - The per-direction gain has been read before only by pi1 (two halves): the debug run reached 1.8978 against const's 1.7572, and OH1-r3 step 1 gave mean χ̂ 0.41–0.58. No reading from v exists.
- **R-H0c, closed: NOT_DONE_BEFORE.** OH5 (a measured per-tensor gain in place of β₁) is on hold for want of an account (ON_HOLD line 89); P7 supplies a cheaper reading of its noise term, not the account. C8 is not touched.
- **So the task is:** a measurement of the horizon that the theory leaves open.

## Method
- Harness: published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, md5 d90c23e2…, unmodified), driven by `bench/bso.py` (md5 567a977a…) through `bench/soapT.sh`, CE, rate 0.025, seed 5, 600 steps, linear decay, as F1c.
- Readout (`bench/p7_vstat.py`, new, read-only hooks on the optimizer state):
  - every 10 steps from 105: per tensor, in SOAP's current eigenbasis, v_q, m_q² and the innovation ν_q = ĝ_q − m_q (the batch reading against the prior, as DESIGN M3);
  - ratio of sums over the last T readings for T ∈ {32, 64, 128, 256}; χ̂ clipped at 0 as in `bso.pool`;
  - per tensor, the energy-weighted pool as in F5, and the per-direction histogram (20 bins) at each T.
- Truncations stated: one scalar reading per weight-basis direction; SOAP's eigenbasis refreshed every 10 steps and held in between; off-diagonal covariance dropped; constant moments over T (E4).
- Labels on the result: 1 seed, 1 loss, 1 bench size, preliminary (charter §3, seeds).

## Predictions (written before the run)
- **Theory admin:** to be added in its note.
- **Proposer:**
  - run-mean pooled χ̂_T: 0.31 (T=32), 0.24 (64), 0.19 (128), 0.16 (256); so T = 128 is adopted (60%), T = 256 (25%), T ≤ 64 (15%);
  - the per-direction distribution at T = 128 has median 0.12 and a tail above 0.5 on fewer than 5% of directions;
  - v − m² ≥ 0 on every direction (exact for an EMA pair with β₂ ≥ β₁ only approximately; the clip handles the rest).

## Cost
- One line: 600 steps × (4.14 F SOAP + 0.30 F readout) × 1.51e8 flops/F ≈ 4.0e12 flops.
- Wall: about 50 s on one A100, plus check_repro and a 20-step smoke of the exact command; about 4 min in all.
- Compute (R-H10): the login05 GPU through `bench/runq.sh`'s default lock, one line; the memory check of SWARM_SETUP §2 before it. No allocation is requested.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 10–12 (§7); DESIGN M3; ESTIMATORS E1, E4. New mathematics: none.
- **Facts used:** F1c (tuned CE rate 0.025, 3 seeds); F5 (pooled gain, preliminary); OH1-r3 step 1 (ACCOUNTS (4), unaudited as a fact).
- **Code:** `bench/bso.py` 567a977a…, `soap.py` d90c23e2…, `bench/soapT.sh`, `bench/p7_vstat.py` (new, md5 at commit).
- **Tried before:** pi1 and pool in `bso.py`; OH5 (on hold).
- **What is different, and why it can change the answer:** the noise term comes from SOAP's stored v, not from a two-halves split, so the horizon is the only free quantity.
- **Movement history:** new item. Stuck loop: no.

## Code-audit items (R-H1, R-H1b)
- Quantities the run computes, with the theory statement each stands for:
  - ς̂_q² = v_q − m_q² from SOAP's state, read in SOAP's current eigenbasis (`soap.py` keeps v rotated with the basis at each refresh): Theorem 11's ς_k²;
  - ν_q = ĝ_q − m_q: DESIGN M3's innovation;
  - χ̂_T = 1 − Σ_T ς̂² / Σ_T ν²: Theorem 12's χ_k, averaged over T (E4);
  - the energy-weighted pool per tensor: F5's estimator, as `bso.pool`.
- The readout hooks are read-only: the 20-step smoke must reproduce F1c's seed-5 held-out values at steps 10 and 20 to ≤ 1e-6 relative with the hooks on.
- A basis refresh resets nothing in the readout; readings that straddle a refresh are kept, with a flag.

## Pre-run checks (R-H10, R-H13)
- `bench/check_repro.sh` prints `REPRO OK` in the session.
- Smoke of the exact command (SMOKE=20), printing ς̂², ν² and χ̂_32 for three tensors.
- Gate record `active/gates/P7.md` with all four admins' verdicts and the code audit.

## Labels on the result
- 1 seed, CE only, one bench size: preliminary.
- The adopted T is conditional on SOAP's betas (0.9, 0.95), which set v's and m's horizons; disclosed.
