# Fact draft (from P1): cheap estimates of the edge of R against the order-32 pool-and-batch root test, CE and MSE

Drafted by knowledge admin k5, 2026-11-30, from the P1_rough output. P1 is a design task (the cap estimator), so this goes to `active/inbox` as an observation, per the P1 contract (line 53). It is also kept here because it carries facts about published SOAP's steps (one of the two directions). It merges into `knowledge/soap/FACTS.md` as F21 after the theory admin's SCORED line for P1_rough.

## F21 (draft). Cheap estimates of ρ(u) against the order-32 pool-and-batch root test, along SOAP's step and the order-1 GN direction (measured; P1 rev 12.2)

**Labels**
- **Estimate-relative:** every number is a ratio ρ̂_candidate / ρ̂_ref.
- ρ̂_ref is the order-32 root test on 256 held-out sequences plus the step's batch. It is an estimate with no error bound against R at these points (ACCOUNTS (7)). It is never R.
- 1 seed (5); published SOAP at F1c settings (CE 0.025, MSE 0.015), replayed bit-exact to states k ∈ {10, 50, 150, 300, 500}.
- Directions: SOAP's step and the order-1 batch GN line direction −G_B⁺g_B (CG 64, least squares per E9).
- 4 batches per state, so 40 points per loss.
- **Preliminary.**

**Provenance:** `$SCRATCH/hn_logs/bso_P1_rough/`, run via runq on nid003861 under gate=P1.
- Run checks: `REPRO OK` 1.3642; `PROVENANCE UNCHANGED` (5 doc-only commits since start).
- Script md5s:
  - `p1_rough.py` 17d03d05…;
  - `run_p1.sh` 8d2a3376…;
  - `a1s1b_red.py` 974d947d…;
  - `rootR.py` 2b5086e0…;
  - `series.py` 3ee90f93…;
  - `stepgap.py` 8d397113…;
  - `bso.py` 6e264a04….
- Contract: `active/inbox/2026-11-30_P1-cheap-R-rev12.2.md`, md5 294b7e53884f96d1b11de82705ce623c.
- Outputs: `summary.log` f2bdc327…, `summary.json` a85740af….

**Ratios ρ̂_m / ρ̂_ref.** "Out" counts points outside [1/2, 2]; every out was > 2, i.e. the candidate overstated the reference.

| loss, direction | r_lin (excluded) | k12 | k24 | carry | k32 (batch) |
|---|---|---|---|---|---|
| CE, all 40 | median 1.158, max 2.036, out 1 | 2.152, 3.746, out 22 | 1.061, 1.818, out 0 | 1.148, 3.251, out 2 | 1.013, 1.829, out 0 |
| MSE, SOAP's step (20) | 1.142, 2.145, out 2 | 2.153, 5.543, out 11 | 1.048, 4.678, out 1 | 1.575, 22.57, out 7 | 1.00, 4.532, out 1 |
| MSE, GN direction (20) | 1.71, 28.15, out 9 | 5.617, 89.06, out 16 | 5.011, 76.49, out 12 | 3.985, 1120, out 12 | 4.867, 75.84, out 12 |

- **MSE by state (k32):** medians 17.16 (k = 10), 11 (50), 2.827 (150), 1.191 (300), 0.9978 (500). The large ratios are early.
- **Design cost per step** (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3.
- **Choice under the contract's rule:** none passes, so k32 stays. Non-finite values: 0.

**Against F15** (pool/batch ρ̂ medians 1.09 / 1.54 / 0.58 / 2.18 along SOAP's step, MSE failure pairs):
- Along SOAP's step, the batch-only k32 here (median 1.00, max 4.53) lies in the range F15 suggests.
- Along the GN direction early in MSE training, the batch-only estimate overstates the pool-and-batch reference by up to 75.84×. No earlier fact measured that.

*Interpretation (open, one seed):* on MSE early in training, a batch-only root test is not a reliable cap estimate along a GN-preconditioned direction, while on CE order 24 or 32 on the batch stays within a factor 2 of the reference at all 40 points.
