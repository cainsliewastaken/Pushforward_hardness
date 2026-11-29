# OH1 v2 results, CE and MSE, 3 seeds: facts for active/ (knowledge admin, 2026-11-29)

**Label (main agent decision):** ungated, no prior prediction (active admin, retroactive R-H00/R-H8 FAIL). Seeds 6/7 on CE are `bso_OH1_v2_ce_s6_r3` / `_s7_r3`; the `_s6`/`_s7` dirs are a broken first attempt and are excluded. One run per seed, preliminary. For the active admin to merge into `active/ON_HOLD_2026-11-28.md#oh1`; the SOAP-arm reproductions are already a note on F1c.

**Labels:** CE, published SOAP 0.025 as the reference point; one run per seed, design constants as in the v2 contract (gain=const, rint 10, gne 2 are disclosed settings). "R" in these arms is the **root-test estimate** (order 24, fresh every 10 steps, carried in between as R·|z₁(u)|; the v2 debug found the carry 0.4–2.6× off fresh R), never R. Columns from `bench/test_oh1.py summary`: end = end ÷ floor; @Fsoap = held ÷ floor at SOAP's total flops (3.75e11); F→soap = flops to reach SOAP's end ÷ SOAP's flops (inf = never); flops = total ÷ SOAP's.

**Provenance.**
- Seed 5: `$SCRATCH/hn_logs/bso_OH1_v2_ce/` — host nid200345; commit 5b3ebbe, clean tree at start and end, `PROVENANCE UNCHANGED`, `ALLDONE`. md5s `run_oh1.sh` ad444bfc…, `oh1.py` 79edf874…, `test_oh1.py` b91e6a56…, `bso.py` 567a977a…, `series.py`, `rootR.py` 2b5086e0…, `yardstick_seq.py`, `runq.sh` 11222653…, `check_repro.sh` 13415379…, `soap.py` d90c23e2…. `summary.txt` 4a500d78…. **No `REPRO OK` line in the provenance**; the cited `check_repro_2026-11-29_123355_nid200345.log` shows 1.3642.
- Seeds 6, 7: the directories named in the brief (`bso_OH1_v2_ce_s6`, `_s7`) have **no summary.txt and no END block** in provenance (commit 00b1eac) — not used. The reruns `bso_OH1_v2_ce_s6_r3` / `_s7_r3` are complete: commit 8b899a1, clean, `PROVENANCE UNCHANGED`, `ALLDONE`; `run_oh1.sh` e5453687… (the YLOSS switch; differs from seed 5's launcher), `oh1.py` 79edf874… (same); no `REPRO OK` line (logs `check_repro_2026-11-29_134811_nid001005.log` and `_134814_nid001397.log` show 1.3642); `summary.txt` 848067ae… and 07d8aaa8…. Included on the main agent's decision (2026-11-29); the concurrent two-node run is within allocation 62254066, granted by the owner.

| Arm | seed | end | @Fsoap | F→soap | flops | steps at cap |
|---|---|---|---|---|---|---|
| SOAP 0.025 | 5 / 6 / 7 | 1.3604 / 1.3168 / 1.3486 | 1.3595 / 1.3160 / 1.3478 | 0.98 | 1.00 | 0 |
| jvp, xfit | 5 / 6 / 7 | 1.3321 / 1.2900 / 1.3016 | 1.6000 / 1.5270 / 1.5660 | 3.36 / 3.04 / 2.91 | 3.88 | 37 / 40 / 43 of 600 |
| jvp, xfit, beyond=real | 5 / 6 / 7 | 1.3863 / 1.3400 / 1.3455 | 1.6750 / 1.5826 / 1.6160 | inf / inf / 4.07 | 4.53 / 4.25 / 4.20 | 326 / 185 / 161 |
| line k=2, xfit | 5 / 6 / 7 | 1.3309 / 1.2964 / 1.3281 | 1.6467 / 1.5649 / 1.6052 | 3.90 / 3.74 / 3.97 | 4.58 | 41 / 33 / 60 |
| jvp, xfit, decay | 5 / 6 / 7 | 1.3712 / 1.3180 / 1.3371 | 1.5940 / 1.5211 / 1.5597 | inf / inf / 3.23 | 3.88 | 40 / 32 / 36 |

- At SOAP's flop budget every design arm is at 1.52–1.68 against SOAP's 1.32–1.36; the best design arms reach SOAP's end loss at 2.91–3.97× SOAP's flops, and end 0.03–0.05 below SOAP's end at 3.88–4.58× its flops.
- The v2 contract's per-flop criterion ("reaches SOAP's end with fewer flops than SOAP") is not met by any arm at any seed.

## MSE, seeds 5, 6, 7 (`$SCRATCH/hn_logs/bso_OH1_v2_mse_s{5,6,7}/`)

Provenance: commit 8b899a1, clean tree at start and end, `PROVENANCE UNCHANGED`, `ALLDONE`; `oh1.py` 79edf874…, `run_oh1.sh` e5453687…; no `REPRO OK` line in provenance (cited check_repro logs show 1.3642). SOAP rate 0.015 (F1c tuned, MSE preliminary). Same arm settings and "R" label as above (root-test estimate, carried).

| Arm | end (s5 / s6 / s7) | @Fsoap | F→soap | flops | steps at cap |
|---|---|---|---|---|---|
| SOAP 0.015 | 12.3312 / 9.2698 / 11.0251 | 12.3072 / 9.2496 / 11.0062 | 0.98 | 1.00 | 0 |
| jvp, xfit | 5.2880 / 7.5699 / 5.6717 | 23.0247 / 22.0220 / 16.0514 | 1.49 / 2.46 / 1.55 | 3.88 | 328 / 217 / 100 |
| jvp, xfit, beyond=real | 10.1750 / 12.2223 / 3.9863 | 30.2185 / 34.3541 / 14.2902 | 2.18 / inf / 1.21 | 4.06 / 5.04 / 4.13 | 90 / 577 / 127 |
| line k=2, xfit | 4.3353 / 3.6367 / 4.9297 | 25.0708 / 13.6129 / 18.1510 | 1.53 / 1.30 / 1.68 | 4.58 | 198 / 87 / 92 |
| jvp, xfit, decay | 6.2797 / 11.1753 / 6.9086 | 19.9609 / 47.7213 / 15.0193 | 1.42 / inf / 1.42 | 3.88 | 135 / 302 / 90 |

- At SOAP's flop budget every design arm is above SOAP's end loss on MSE at every seed; at 600 steps the jvp and line arms end at 3.64–7.57 against SOAP's 9.27–12.33, at 3.88–4.58× SOAP's flops. No arm reaches SOAP's end within SOAP's flops (F→soap ≥ 1.21).
