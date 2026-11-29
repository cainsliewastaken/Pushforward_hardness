# Fact submission: SOAP's MSE failures above rate 0.02 are plateau stalls, not blow-ups (worker, A2, 2026-11-29)

For `knowledge/soap/FACTS.md`, the next free F id (assigned by the knowledge admin). Asked for in `active/audits/a2_v1_knowledge.md` ("Should the reading go to `knowledge/inbox/`?"). It does not wait for the A2 run.

**Labels:**
- **measured**, from existing logs, nothing rerun;
- 3 seeds, one run per (seed, rate) cell, so **each pair below is one seed: preliminary** (USER_RULES D2);
- the interpretation is marked separately.

## Source and extraction

- **Logs:** `$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s{5,6,7}.json`, the F1c sweep (provenance as F1c: commit e4910df, published SOAP md5 d90c23e2…, `bso.py` 1b727493…). The field `hl` holds the triples [step, cumulative flops, held-out MSE] every 10 steps, on 512 held-out sequences; floor 1.28.
- **md5s:**
  - `mse_s5.json` a9c0fb6cf1e25e3021ed3687fa3335ba;
  - `mse_s6.json` f255250964aaf4cf1ff6ee0b38ca76f1;
  - `mse_s7.json` 70bcfd390e445f7d4005707c4acf4dac.
- **Extraction:**
  - script `$SCRATCH/hn_logs/bso_A2_plateau/extract.sh`, md5 788cc68dcd3b1b045d72d054fc0ce10c. It is read-only (`tr`, `grep`, `awk`), and it prints the json md5s first.
  - output `$SCRATCH/hn_logs/bso_A2_plateau/extract_out.txt`, md5 41968a7f0af0b1bbb98833a18e300b01.
  - The command, exactly:

```bash
cd $SCRATCH/hn_logs/bso_A1_sweep0b
for s in 5 6 7; do
  tr '{' '\n' < mse_s$s.json | grep -E '"lr0": [0-9.]+\}' | while read -r line; do
    lr=$(echo "$line" | grep -oE '"lr0": [0-9.]+' | awk '{print $2}')
    echo "$line" | grep -oE '\[[0-9]+, [0-9.e+]+, [0-9.]+\]' | tr -d '[],' |
      awk -v s=$s -v lr=$lr 'BEGIN{up=""} {h[$1]=$3; if ($1<=150 && $1>10 && $3>prev) up=up sprintf(" %d(+%.4f)",$1,$3-prev); prev=$3}
        END{printf "seed %s rate %-6s h20 %.2f h50 %.2f h100 %.2f h300 %.2f h600 %.2f | up(10-150):%s\n", s, lr, h[20], h[50], h[100], h[300], h[600], (up==""?" none":up)}'
  done
done
```

## Measured

**1. Held-out MSE (raw, floor 1.28) in the four pairs** (fine rate → failing rate, same seed):

| Pair | step 20 | step 50 | step 100 | step 300 | step 600 | F1c end ÷ floor |
|---|---|---|---|---|---|---|
| seed 6: 0.025 → 0.03 | 117.49 → 120.25 | 83.08 → 114.28 | 36.07 → 100.04 | 13.98 → 42.09 | 11.11 → 32.69 | 8.7015 → 25.5671 |
| seed 7: 0.02 → 0.025 | 121.05 → 121.64 | 109.99 → 115.38 | 81.36 → 98.06 | 22.25 → 45.55 | 15.33 → 34.64 | 12.0001 → 27.1079 |
| seed 5: 0.04 → 0.05 | 125.16 → 129.49 | 102.75 → 126.87 | 55.04 → 123.62 | 26.23 → 103.62 | 14.22 → 83.51 | 11.1451 → 65.3068 |
| seed 5: 0.02 → 0.025 (milder) | 126.79 → 126.09 | 116.70 → 116.61 | 87.82 → 93.55 | 29.58 → 39.10 | 18.56 → 29.65 | 14.5319 → 23.2068 |

**2. No upward 10-step move** in the held-out loss over steps 10–150 in any of the four failing runs. Over all MSE cells, upward moves in that window occur only:
- at rates 0.1 and 0.3, at every seed;
- at seed 7, rate 0.04: step 60, +0.2822.

**3. The failure is not monotone in the rate** (end ÷ floor [F1c]):
- **Seed 5** is worse at 0.02 (14.5319) and 0.025 (23.2068) than at 0.03 (10.9529) and 0.04 (11.1451), then fails at 0.05 (65.3068).
- **Seed 6** is better at 0.05 (18.2686) than at 0.03 (25.5671) and 0.04 (23.8333).
- At step 100, seed 6 is at 80.12 at rate 0.05, against 100.04 at 0.03 and 99.87 at 0.04.

## Interpretation (open; one seed per pair, preliminary)

- The failures are **plateau stalls, not blow-ups**. In the three clear pairs the failing run stays on the early plateau (held-out about 100–125) far longer than the fine run: the gap opens between steps 20 and 100. It then falls slowly to step 600 without making up the gap.
- The milder pair (seed 5, 0.02 → 0.025) has no early stall. It descends more slowly and flattens later.
- Together with item 3, this is consistent with a delayed escape from the early plateau whose timing depends on the seed and the rate. It is not consistent with a rate threshold.

## Note to F1c's interpretation (a note only; F1c's numbers are unchanged)

F1c's *Interpretation (open, task A2)* says SOAP "fails abruptly and seed-dependently on MSE above about 0.02". "Abruptly" holds for the end loss across neighbouring rates: single runs reach 1.6–5.9× the loss at the next rate down. In time, the failing runs stall on the early plateau and then fall slowly, with no blow-up in steps 10–150. The failure is also not monotone in the rate (item 3). The A2 line of `knowledge/soap/SUMMARY.md` is to be regenerated from this by the knowledge admin.

## Used by

The A2 contract v2 (`active/inbox/2026-11-29_1700_worker_A2-contract-v2.md`), §3: its measurement window is steps 1–150.
