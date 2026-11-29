# Knowledge-admin check: A4 v1 (proposal not to create A4), numbers only

Auditor role: knowledge admin. I did not write the proposal. Read-only; no programs run. HEAD c1fcdce.

Item: `active/inbox/2026-11-29_worker_A4-v1.md`, md5 31adc3920d6a2ed83f6087a9b672657e (checked, matches).

Sources: the `closed/README.md#c6` table, `knowledge/soap/FACTS.md` F1c (CE and MSE tables; MSE seed-5 cells), and `bench/bso.py` l.150–200 and l.385–405.

VERDICT: **PASS**. Every quoted number matches its source, and the flop-counting description matches the code.

| Quote (proposal line) | Source | Check |
|---|---|---|
| variant 1.3459 vs published 1.3680 at CE 0.03 (l.17) | C6 l.16; F1c seed 5, CE 0.03 = 1.3680 | match |
| variant 1.3502 vs published 1.4699 at CE 0.04 (l.17) | C6 l.17; F1c seed 5, CE 0.04 = 1.4699 | match |
| variant seed-5 best 1.3459 (l.17) | lowest CE cell in C6's table (0.02 is 1.3652; 0.05 is 1.4640; 0.06 is 1.4807) | match, among the rates C6 lists |
| published seed-5 best 1.3604 at 0.025 (l.17) | F1c CE, seed 5, 0.025 = 1.3604 (0.02 1.3642, 0.03 1.3680) | match |
| variant 10.60 / 10.67 vs published 14.53 / 23.21 at MSE 0.02 / 0.025, seed 5 (l.19) | C6 l.22–23; F1c MSE seed 5: 0.025 = 23.2068, 0.02 = 14.53 (F1c rounded line) | match |
| 4.78e11 vs 3.75e11 per 600 steps (l.18) | C6 l.26; `check_repro` ARM line (published 3.75e+11) | match |
| `run_bso` charges $10(m^3+n^3)+4(m^3+n^3)$ per refresh (`bso.py` l.192) | l.192: `flops += 10*(m^3+n^3) + 4*(m^3+n^3)` at each refresh, $k>1$ and $(k-1)\bmod pf=0$ | match |
| `run_soap` charges $4(m^3+n^3)$ per refresh, and 10 only at $k=1$ (l.401–402) | l.401–402: `if k == 1 or k % pf == 0: flops += (10 if k == 1 else 4)*(m^3+n^3)` over 2-D shapes | match |
| A1 uses the published class: `a1s1a.py` l.42, `stepgap.py` l.179, `run_soap` l.385–411 (l.15) | `stepgap.py` l.179 `from soap import SOAP`; `run_soap` l.387–390 loads `third_party/soap` | match (the `a1s1a.py` line was not rechecked; it is not a number) |

Note (not blocking): "partly the counting rule" (l.18) is accurate, but the refresh term is not the whole 1.03e11 gap. The per-step rotations are counted differently as well:
- `run_soap` counts `4*rot_flops` per tensor per step (l.400);
- `run_bso` counts `len(src)*rot_flops` in the accumulation (l.199), plus further rotation charges at l.293 and l.315.

Whoever reopens A4 should reconcile both terms. The proposal's item 4 ("keep the flop-count difference") should name l.199, l.293 and l.315 next to l.192.

Labels: the C6 numbers are seed 5 only and preliminary; F1c is cited with its MSE tuned rate preliminary. The proposal produces no facts, so there is nothing to merge into `knowledge/`.
