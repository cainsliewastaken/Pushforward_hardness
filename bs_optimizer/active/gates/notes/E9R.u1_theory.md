# E9R.u1: theory note (scores)

Contract: `theory/inbox/E9R.u1.md` (md5 7b1521196bc33240d55b27c57a2fd072). Scores are kept here so the signed contract stays unchanged.

## Scored
Run `e9ru1_mem`: exit=9, "E9RU1 INVESTIGATE: verification failed (V2 SOAP k=150 0.00198; V2 SOAP k=500 0.00204); no end state" (limit 0.001). So no end state is read and E9R.u1's why stays open. 1 seed, preliminary. Log: `$SCRATCH/hn_logs/bso_E9Ru1/mem/log.txt` (md5 0483f8833245ac377feb77cf6c42d674); `results.json` (md5 6c7acfd83152a963d9eddbad10efc323). The script halted before printing the λ and DLND keys; their values below are from the ROW lines. The λ_Muon values use the Muon rows only, whose checks V2–V4 pass. The DLND values also use the SOAP rows, which failed V2.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | - `E9RU1_REPRO_MAX` in [0, 1e-5] (85%).

SCORED: e9ru1_mem | PREDICT E9RU1_REPRO_MAX 0 1e-5 | E9RU1_REPRO_MAX = 0 | held | the replays' theta_150 and theta_500 equal the saved states (log.txt L11)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | - λ_Muon with the real batch: `E9RU1_LAMBDA_MU_150` in [0.5, 0.85], `E9RU1_LAMBDA_MU_500` in [0.6, 0.9] (70%); basis: DF66's stand-in rows.

SCORED: e9ru1_mem | PREDICT E9RU1_LAMBDA_MU_150 0.5 0.85 | lambda (Muon, k=150) = 0.602778 | held | log.txt L45
SCORED: e9ru1_mem | PREDICT E9RU1_LAMBDA_MU_500 0.6 0.9 | lambda (Muon, k=500) = 0.736421 | held | log.txt L81

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | - ln D̄_SOAP − ln D̄_Muon: `E9RU1_DLND_150` and `E9RU1_DLND_500` in [0.2, 1.5] (55%); basis: a step-size judgement

SCORED: e9ru1_mem | PREDICT E9RU1_DLND_150 0.2 1.5 | ln(0.213821/0.263547) = -0.209 | missed | opposite sign: SOAP's weighted displacement over the window is the smaller one; SOAP row failed V2 at 0.00198 (log.txt L27, L45)
SCORED: e9ru1_mem | PREDICT E9RU1_DLND_500 0.2 1.5 | ln(0.0458928/0.0522556) = -0.130 | missed | opposite sign, as at 150; SOAP row failed V2 at 0.00204 (log.txt L63, L81)

The misses are of a judgement ("Not derived" in the contract). No THEORY.md statement is contradicted.
