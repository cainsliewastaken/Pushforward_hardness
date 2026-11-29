# Closed-admin delta audit: A1-T-asym contract v3 (`proj/A1-T-asym_contract_v3.md`)

Role: closed admin (charter §7). I passed v1 and v2 (`calib/asym_v1_closed.md`, `calib/asym_v2_closed.md`). I did not write v3. I ran no code and edited no file except this one.
Read: v3 in full (the header, the change table, §§0–1, §3 D0 and §§4–7, Lookups), `STATUS.json`.

```
VERDICT: PASS (no blocking items; two non-blocking notes)
```

## R-H14: new content, not a stuck loop

**PASS.** v3 follows the v2 blind check, which landed in branch D3. It does what v2's D3 required: it explains the miss before anything else runs (charter §6). The new content is:
- the position-0 split: one key, so attention there is linear;
- the coherence of one duplicated position-0 function;
- complex ζ;
- the new estimators E4w and E4c;
- the dropped competing-terms reading;
- B1–B3 fixed;
- the CPU diagnostic D0 on saved data;
- new frozen predictions (PR3, S1–S3).

v2's frozen predictions are kept and scored as frozen, and there is no re-scoring. `STATUS.json` A1-T-asym is still proposed, with no `history`. Nothing has moved between directories.

## Does it say what changed, and why that can change the answer?

Yes.
- The header table gives each check result against its frozen prediction.
- The change table gives each change with its source and the section where it is applied.
- Lookups line 330 says why: "the 1a and check data are explained by mechanisms v2 assumed away". §1(a) shows how. C4 passed by counting sequences, but about 6 identical copies of one function carry 0.99999 of $n_{32}^2$. That removes v2's competing-terms reading and changes the leading case, PR3, and the $\delta$ options offered to 1b.

## Does it repeat closed or on-hold work?

No.
- `closed/`: nothing on coefficient asymptotics.
- OH6: Lookups still says "covers part 1 of its settle conditions only".
- F2 is not used.
- D0 and §5 reuse saved 1a data and directions. Orders above 32 have still not been run.
- No conflict with C6 or C8: published SOAP at 0.025, no tuning, no optimizer.

## Earlier notes

- **NB1 (OH6 part 1 only): still applied** (Lookups).
- **NB3 (θ_150 only): still applied.** §0 scope says "1 seed, 1 state, preliminary throughout". §6 "Cannot" includes other states, seeds or losses, and its heading says "θ_150, seed 5, preliminary".
- **NB2 (infeasibility under H-lc): still applied in substance.**
  - T2(c) is "under H-lc only" (§2.6).
  - §6 lists verifying H-lc as something v3 cannot deliver.
  - No outcome in §7 makes $\hat\rho<1$ into a certificate.
  - v3's §7 no longer restates the 1b label, though. See N1.

## Scores (my items)

- R-H14 Stuck loop: PASS.
- R-H5 Not a repeat: PASS.
- R-H9 Closing: PASS. Nothing is closed. Every 1b option goes to the owner, as do $\delta$ and the 1% target.
- R-H1 Object identity: PASS. $\rho$ is not computed, and no stand-in gets a theory name.
- R-H3 Truncations: PASS. The orders are parameters, and E1's 2.2% bound is stated with its conditions (α = ½, beats covered).
- R-H4 Baseline: PASS. Published SOAP, CE 0.025.
- R-H11 Seeds and states: PASS. One seed, one state, labelled preliminary.

## Non-blocking

- **N1 (NB2 carry-forward).** Add one line to §6 or §7 saying that under either 1b option, infeasibility stays "outside R under H-lc (checked to order $K$)", as in v2 D1/D2. Then 1b cannot read the order-128 result as a certificate.
- **N2 (R-H14 guard).** "§5, S1 fails at ≥ 2 points: D3 again" would be the second D3 in a row. A further miss of this kind should go to the owner with the measured spreads before any contract v4 is written. A v4 also needs content that is new compared with v3, not a re-fit of the same mechanisms. This keeps a predict, miss, revise cycle from running without the owner's view.
