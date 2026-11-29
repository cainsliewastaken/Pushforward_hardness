# Knowledge-admin audit: A5 contract v1 (SOAP's late CE steps against their line optimum)

Auditor role: knowledge admin. I did not write the contract. Read-only. I ran no programs, only `grep`, `sed` and `awk` over the JSON. HEAD c1fcdce.

Item: `active/inbox/2026-11-29_worker_A5-contract-v1.md`, md5 34bf42416837288d9f2d16ef4fa53073 (checked, matches).

Sources:
- the F3 log `$SCRATCH/hn_logs/bso_diag/ce-soap-0.02.json` (md5 c65f843ce928f44068750ac05a96539d; matches the contract's c65f843c…);
- `knowledge/soap/FACTS.md` F1c, F2 and F3.

VERDICT: **PASS** on my items. Notes only.

## R-H0b (already measured?): PASS

**The η_line table** (l.25–29) matches the log at every listed checkpoint. I recomputed $s_{\rm best}$ and $(1-(k-1)/600)\,s_{\rm best}$ from the rows:

| k | s_best | η_line/η0 |
|---|---|---|
| 105 | 0.8777 | 0.726 |
| 205 | 0.6767 | 0.447 |
| 305 | 0.6803 | 0.336 |
| 405 | 1.327 | 0.433 |
| 485 | 0.8258 | 0.160 |
| 505 | 1.886 | 0.302 |
| 525 | 2.091 | 0.265 |
| 545 | 2.57 | 0.240 |
| 565 | 6.508 | 0.390 |
| 585 | 8 | 0.213 (grid top, so a bound) |

The reading "η_line falls slowly to about 0.2–0.4 of η0 from step 305; the decay crosses it near step 500" follows from these values. It is correctly labelled one seed, untuned rate, preliminary.

**The tail sum 0.0674 nats.** At k ≥ 505, $L_1-L_{\rm best}$ is 3.452e-4, 2.623e-4, 2.606e-4, 1.205e-3 and 1.299e-3. Their sum times 20 is 0.0674 nats, and 0.0674 / 1.84145 = 0.037 × floor. Both match.

**"Biased estimate" is correct, in sign as well.** `diag.py` takes $s_{\rm best}=\arg\min$ over the grid of $L_F$ and scores $L_1-L_{\rm best}$ on the same 1024 sequences. Each term is therefore ≥ 0 whenever $s=1$ is on the grid, and the minimum over about 45 points of a noisy function is biased upward.
- The grid cap $0.999/$`edge_lin` does not bind late: $s\cdot$`edge_lin` ≤ 0.15 at every k ≥ 505 in the log. The contract says ≤ 0.4, which is true. Only the top of 8 binds, at k = 585.
- The three defects listed (same-set bias, a pinned grid top, a one-step additive truncation) are the right ones, and the A/B split in stage 1 removes the first.

**Already measured?** No fact gives η_line at the tuned rate, or any end-loss effect of the tail. Re-measuring F3 changes three labels (1 → 3 seeds, untuned → tuned, same-set → independent-set scoring), each of which can change the threshold answer. That is a valid re-measurement.

## F1c's 0.0063 as the resolution: PASS

- F1c's paired table gives 0.02 against the tuned 0.025 as +0.0063 (SE 0.0022), and 0.03 as +0.0076 (0.0036). So 0.0063 is the smallest paired neighbour difference F1c resolved, at about 2.9 SE.
- It is a decision threshold, not a measured quantity of A5, and is used in end ÷ floor units. Stage 1 converts $G_{\rm tail}$ by ÷ floor, so the units are consistent.
- **Note.** $G_{\rm tail}$ is a summed one-step estimate [truncation, labelled], while 0.0063 is an end-loss difference. The stage-1 stop rule compares unlike quantities. This is proportionate for a go/no-go, since stage 2 measures the end loss directly. The A5 fact must state that the comparison is only a trigger.

## R-H2 / R-H11 / R-H12: PASS

- **R-H2.** `edge_lin` is labelled "estimate, cross-check only". A line point that is not checked is labelled "line optimum along d, possibly outside R". Never "inside R".
- **R-H11.** 3 seeds for every new number. F3 and F2 are cited as preliminary. Stage 2's gain is labelled an oracle ceiling (32× the batch data), not a candidate's value.
- **R-H12.**
  - Provenance is as sweep0b (commit, clean tree, md5s, host/GPU/image, START = END).
  - The reproduction gate is against F1c's `ce_s{5,6,7}.json`, to 1e-6 relative, with REPRO MISMATCH excluding a seed.
  - The disjoint-set assertion and grid-end flags are included.
  - The logs go to `bso_A5_line/` and `bso_A5_tail/`.

## Notes (not blocking)

1. **Fact ids.** The re-measurement is at rate 0.025 and F3 is at 0.02, which are different states. It gets a new id and does **not** supersede F3; F3 gets a pointer note. "Supersedes F3's CE part" (l.139, l.164) should read "complements". I assign the id at merge.
2. **Record the computation.** l.38–41 give the F3-log computation as pseudo-code "run with python3". If the 0.0674 number enters `knowledge/` (for example in F3's note), give the exact command and its md5 (R-H12). The values themselves are confirmed above.
3. **Uncommitted code.** l.52 cites `a1s1b_red.py` md5 930cbc38…, a working-tree version (`git status` shows the file modified). The addendum must pin whichever committed version it uses.
4. **A6 coordination (l.145).** A6's CE part of F3 should cite A5's fact. I will note that in A6 at the next knowledge merge.
