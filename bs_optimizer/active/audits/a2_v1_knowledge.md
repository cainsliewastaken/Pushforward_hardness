# Knowledge-admin audit: A2 contract v1 (SOAP's MSE failures against Theorem 3.2's subset S)

Auditor role: knowledge admin. I did not write the contract. Read-only. I ran no programs, only `grep`, `sed` and `awk` over the logs. HEAD c1fcdce.

Item: `active/inbox/2026-11-29_worker_A2-contract-v1.md`, md5 aba548ce228c561596229610e15fa079 (checked, matches; untracked).

Logs checked: `$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s{5,6,7}.json`. Their md5s match the contract: a9c0fb6c…, f2552509…, 70bcfd39….

VERDICT: **PASS** on my items. The §3 reading should go to `knowledge/inbox/` as a fact, under the conditions below.

## R-H0b (already measured?): PASS

- No fact gives $m$ at any MSE state, or compares failing and fine runs. The contract describes the facts correctly:
  - F2 gives only `edge_lin` (an estimate), at MSE 0.01 and 0.03, seed 5.
  - F3 gives MSE 0.01 `s_line` 0.017–0.47 at steps 25–105, a stand-in.
  - F8 is the MSE 50 note.
  - F1c gives the end losses.
- **The worth figures** (l.9) match F1c's per-seed cells:
  - seed 5 at 0.03: 10.9529;
  - seed 6 at 0.025: 8.7015;
  - seed 7 at 0.015: 11.0251.

  Their mean is 10.23, against 10.8754 at the tuned rate, about 6%. It is labelled post hoc.

## §3 trajectory reading against the logs: CONFIRMED

Every number in the §3 table matches the `hl` field, to the printed digits:

| Pair | 20 | 50 | 100 | 600 |
|---|---|---|---|---|
| s6 0.025 → 0.03 | 117.49 → 120.25 | 83.08 → 114.28 | 36.07 → 100.04 | 11.11 → 32.69 |
| s7 0.02 → 0.025 | 121.05 → 121.64 | 109.99 → 115.38 | 81.36 → 98.06 | 15.33 → 34.64 |
| s5 0.04 → 0.05 | 125.16 → 129.49 | 102.75 → 126.87 | 55.04 → 123.62 | 14.22 → 83.51 |
| s5 0.02 → 0.025 | 126.79 → 126.09 | 116.70 → 116.61 | 87.82 → 93.55 | 18.56 → 29.65 |

- Step 300 of the milder pair: 29.58 against 39.10. Matches.
- **No upward 10-step move in steps 10–150 in any of the four failing runs.** I checked every consecutive pair. Upward moves in that window occur only at rates 0.1 and 0.3 (all seeds) and at seed 7, rate 0.04 (step 60, +0.28).
- Seed 6 at 0.04, steps 290 / 300 / 310: 45.97 / 51.72 / 54.79. Matches.
- **One addition the fact should carry.** The failure is **not monotone in the rate**. Seed 5 is bad at 0.02 and 0.025 but fine at 0.03 and 0.04 (end 13.97 and 14.22), then fails at 0.05. Seed 6 is better at 0.05 (23.35) than at 0.03 and 0.04. This is consistent with a delayed, seed- and rate-dependent escape from the early plateau, not with a threshold. It is already visible in F1c's table, but F1c's interpretation says "fails abruptly", which reads as a threshold in time.

## Should the reading go to `knowledge/inbox/`? Yes, as a SOAP fact (next free F id), with three conditions

1. **Measured part.** The held-out trajectories of the four pairs at steps 20, 50, 100, 300 and 600, the no-upward-move check over steps 10–150, and the rate non-monotonicity above.
   - Source: the three json files, with their md5s.
   - The extraction must be recorded as a command or script with its md5, not "read off by hand" (R-H12). A `sed`/`awk` one-liner over `hl` is enough.
2. **Interpretation part, marked as such.** "The failures are plateau stalls (a delayed escape from held-out ≈ 100–125), not blow-ups." Label it 3 seeds, one run per cell, so each pair is 1 seed and the pattern is preliminary.
3. **A note on F1c's interpretation**, not a change to F1c's numbers. "Abruptly" refers to the end loss across neighbouring rates. In time, the failing runs stall and then fall slowly. The A2 summary line in `knowledge/soap/SUMMARY.md` is then regenerated from this.

I will merge it when the worker submits it. It does not wait for the A2 run.

## R-H2 / R-H11 / R-H12 for the planned run: PASS

- **R-H2.** A step with $m\ge1$ is labelled "outside S (membership in R undecided)", never "outside R" (l.25). $m$ is labelled uncertified. `edge_lin` and the root test are not computed.
- **R-H11.** Each pair is one seed. The pattern counts as a 3-seed result only if all three seeds agree (l.137). This is correct.
- **R-H12.** Provenance is as sweep0b (md5s, commit, clean tree, START/END, REPRO OK). The reproduction gate matches F1c's json values at steps 10–150 to 4 decimals. The logs go to `$SCRATCH/hn_logs/bso_A2_steps/`.

## Notes (not blocking)

- **N1.** l.85: F2's `edge_lin` "agreed with the root test at a SOAP-sized step in F12". F12's agreement is at CE θ_150, not on MSE. Say "(at CE θ_150 only)". The expectation is not a prediction anyway.
- **N2.** l.9 cites 10.95, 8.70 and 11.03, which are F1c's rounded cells. Cite them as [F1c].
