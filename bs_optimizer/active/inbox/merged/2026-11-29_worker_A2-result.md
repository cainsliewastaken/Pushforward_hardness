# A2 result: SOAP's MSE failures against the root-test estimate of R (worker, 2026-11-29)

For `active/inbox/` and, for the facts, `knowledge/inbox/` (the main agent copies it in; written in `$SCRATCH/hn_logs/held/a2/`). **Unaudited.**

**Labels:**
- 3 seeds, one run per cell, so each pair is one seed: **preliminary**.
- $m_B=1/\hat\rho_{24}$ is the root-test estimate of where R ends along SOAP's step [truncation: finite K = 24]. Its stated error, 2–9%, was measured at a step *inside* R (ρ̂ ≈ 2.5, F10/F12). It is **not validated** at the radii seen here (ρ̂ down to about 1e-3), so values of hundreds or thousands are labelled orders of magnitude, not numbers.

## Provenance

- **Run:** `$SCRATCH/hn_logs/bso_A2_steps/` (`provenance.txt`: `A2_STEPS OK`, `PROVENANCE UNCHANGED`); contract v3, md5 c6ad8864….
  - `results_s5.json` 6c0e624e…, `results_s6.json` 72cff280…, `results_s7.json` 7977863b….
  - Every run complete; non-finite m_B: 0.
- **Read:** `$SCRATCH/hn_logs/held/a2/analyze_a2.py`, md5 38e2f2f8732e77f9e29caaf25a094a07. It is JSON only and applies contract v3 §6 as written. Output: `analyze_a2_out.txt`, md5 51266b5fe00b33bf88205da93e5a7d13.
- **Gates:**
  - Reproduction: held-out at steps 10–150 equal to F1c, relative 0.0, in all 8 runs.
  - Step 2: the steps per unit rate are proportional to 3.4e-7–6.9e-7 in all 4 pairs. The reported root-test ratios match the rate ratio to 1e-7.
- **Wall time:** 78–154 s per seed process, about 0.19 s per m_B and 0.24 s per m_P.
- **Audit status:** no audit of v3 is on file in `active/audits/` (only the v1 audits). The theory admin did not restate P1–P6 for the root test, so the comparison below is with the v1 predictions, which were made for Theorem 3's $m$.

## Measured (steps 20–100 unless stated)

| Pair (seed: fine → failing) | outside (m_B ≥ 1.1), steps 1–150, fine / failing | median m_B fine / failing | q (m_B/η ratio) | fine steps inside (m_B < 0.9) | failing steps with ΔL_P ≥ 0 | pair branch |
|---|---|---|---|---|---|---|
| seed 6: 0.025 → 0.03 | 0.360 / 0.993 | 0.837 / 484 | 440.6 | 43 of 81 | 0.07 | A |
| seed 7: 0.02 → 0.025 | 0.993 / 0.993 | 148 / 312 | 1.655 | 0 | 0.05 | C |
| seed 5: 0.04 → 0.05 | 0.993 / 0.993 | 40.9 / 157 | 3.247 | 0 | 0.16 | C |
| seed 5: 0.02 → 0.025 (milder) | 0.993 / 0.993 | 171 / 239 | 1.157 | 0 | 0.02 | B |

- The only step inside in every run is step 1, which is zero.
- **Stall windows** (held-out loss fine / failing, reproducing F1c):
  - seed 6: 83.08 / 114.28 at step 50, 36.07 / 100.04 at 100, 21.33 / 78.37 at 150;
  - seed 7: 109.99 / 115.38, 81.36 / 98.06, 50.68 / 78.12;
  - seed 5 at 0.04 / 0.05: 102.75 / 126.87, 55.04 / 123.62, 36.54 / 118.73.
  - In each, the gap opens between steps 20 and 100.
- **$m_P/m_B$** (median over sampled steps): 0.918, 0.650, 1.720 and 0.458. It is at least 1 at only 30–60% of the steps. This spread is large for a set four-fold bigger, and it is one sign that the estimator is unreliable this far outside.

## Branch (contract v3 §6, pre-written rule)

- **Pairs:** A, C, C, B. **Overall: C** (mixed). Neither B nor A holds in 3 of 4 pairs.
- **Seeds 7 and 5 (0.04 → 0.05)** are C because $q>1.5$ (so not B), while both runs are outside in essentially every step, so the fraction gap is 0 (so not A).
- **Seed 6** is a strong A on one seed: the fine run's median m_B is 0.84, and it stays within the estimate on 43 of 81 steps, while the failing run is about 500× past it.

## Against the predictions (v1 theory admin, made for Theorem 3's m)

- **P6** (B 70%, C 20%, A 10%): C, the 20% outcome.
- **P1** (fine runs outside at 0.85–1.0): held in 3 pairs, **missed** at seed 6 (0.36).
- **P3** (fine median 5–40; failing within 1.5× of the rate ratio in at least 3 of 4): fine medians 0.84 / 148 / 40.9 / 171, and only 1 of 4 within the band. **Missed.**
- **P5** (ΔL_P > 0 at 35–50% of plateau steps): 2–16%. **Missed.** The failing runs' steps mostly still lower the probe loss; they stall slowly rather than oscillate.
- **P7** (reproduction) and **P8** (step-2 check): held.
- The misses go to the theory admin under R-H2b. First candidate cause: the predictions were made for a different object (Theorem 3's $m$, which counts removable poles), and the estimator is used far outside its validated range.

## What it means for the decision

- **The rule gives C:** recorded as a preliminary fact, no task. So "keep SOAP's step inside R" does **not** go on the MSE design list from this result.
- **It is not supported anyway in 3 of 4 pairs.** There the fine runs are also outside the estimate on 99% of steps by 40–170× (median) and still escape the plateau, so a cap at R would cut the fine runs' steps as much as the failing ones'.
- **Seed 6, one seed, is the open exception.** There, staying near or inside the estimate coincides with no stall.
- **Three things would be needed to say more, if the main agent judges it worth it** (charter §6: "does this change what we do next?"):
  - more seeds of the seed-6 kind;
  - a check of the root test at large m: order 32 against 24 at a few of these steps (cheap, real);
  - the theory admin's restated predictions.
