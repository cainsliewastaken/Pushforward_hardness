# Active admin audit: A2 contract v1 (2026-11-29)

**Item:** `active/inbox/2026-11-29_worker_A2-contract-v1.md`, md5 aba548ce228c561596229610e15fa079 (verified).
**Auditor:** active admin. Read-only; this file is the only one written.
**Scope:** R-H00 first, then R-H5, R-H8 and R-H10 (R-H13 and R-H14 briefly). Proportionate: this is a small task of about 30 min.

```
VERDICT: PASS. It may run only after the srcR m(d) path is fixed and code-audited (see "Dependency").
```

## R-H00, decision value: PASS
- **The decision:** whether "SOAP's step capped by $1/m$" (DESIGN O5 with the Theorem 3.2 radius) is recorded as a stage-4 candidate for MSE. The outcome is recorded only; nothing is built here.
  - The object tested is the right one for that design. The design caps at $S=\{m<1\}$, and the task measures membership in $S$.
  - Branch B ("both leave $S$ alike") is labelled correctly: "not decided by one-step membership in $S$", never a statement about R.
- **Is the outcome open?** Yes. The worker gives branch B about 65%, and prior facts point the same way (F8 MSE 50, where capping at the estimated R cut every direction; F2's `edge_lin` ≈ 60 at a rate that does not fail). That still leaves about 35% for an outcome that changes the record, and the cost is small. Not a tangent.
- **What it is worth:** the potential gain is about 6% of MSE end ÷ floor at 600 steps, stated as an indication only (best rate chosen after the fact).
- **Precision fits the decision:** a classification per pair. $m$ to ±20%, so the uncertified path is enough, and no certification (C10).
- **Stop rule:** the 4 pairs over steps 1–150, then one branch is read. No extension inside the contract.
- **Note (non-blocking):** a design is unlikely to come from this. Branch A only *records* a stage-4 candidate, and its contract waits for A1 stages 1–3 (charter §3). The contract says this, so the value claim is not overstated.

## R-H5, not a repeat; Needed? and Lookups: PASS
- **Needed? block, checked:**
  - R-H0a: BEST_STEP §8 does not decide multi-step or final-loss failure. Only $m$ along a step is a computation, and it is used as one.
  - R-H0b: no $m$ exists at any MSE state. F2, F3 and F8 are estimates at a rate that does not fail.
  - R-H0c: C6, C9 and C10 respected; OH2 is a different object.
- **The §3 log reading is reasonable and changes the plan:** a plateau, not a blow-up, so the window is steps 1–150. It is submitted as a fact candidate for the knowledge admin. I spot-checked it against the stated json fields only through the table's internal consistency; the knowledge admin checks the numbers.
- **Overlap:** none with A1-T-rootlin (F2's and F8's own states at MSE 0.01, not the failing rates), A6 (decreases at tuned rates) or A5 (CE).
- **Lookups:** complete.

## R-H8, predictions and cost: PASS
- **Predictions:** theory slots P1–P7, to be filled before the run. The worker's expectations are numeric (median $m_B$ of order 10 in the fine runs; branch B about 65%).
- **Cost, in flops and wall time; arithmetic checked:**
  - $m_B$: 1200 evaluations × about 3e10 flops ≈ 3.6e13 flops, about 2 min;
  - $m_P$: 240 evaluations × 2.5e11 flops ≈ 6e13 flops, about 3 min;
  - training: 8 × 9.4e10 flops;
  - total: about 1e14 flops and about 10 min, at most about 30 min with the allowance.
- **Gate:** a hard stop at 1 h, and a smoke projection.

## R-H10, compute: PASS
- One login node, through `runq.sh`, after the A1 lock is released.
- Smoke test first (1 run, 5 steps).
- No Slurm; the owner's yes.
- The reproduction gate (held-out at steps 10–150 equal to F1c at 4 decimals) is a good guard.

## R-H13 and R-H14: PASS
- R-H13: `REPRO OK` first, clean tree, provenance identical at start and end.
- R-H14: A2 has no moves.

## Dependency (srcR m(d) is being debugged)
- This contract imports `srcR.py` (pinned at md5 ac8f2526…) and possibly `a1s1b_red.py`'s wrappers. It runs only after the debugged m(d) path:
  - passes its own code checks;
  - is committed. `bench/a1s1b_red.py` has uncommitted edits now, so the clean-tree abort would fire;
  - and the pinned md5s in this contract are updated to the fixed versions (a delta note, not a new audit, unless the interface changes).
- `bench/a2_steps.py` gets its code audit after that.

## Active-directory fix that is mine (listed; not made in this audit)
- `active/A2_explain_mse_instability.md` is stale. It cites F1b (superseded by F1c). Its Plan names "the root-test radius along SOAP's actual steps" as a candidate measurement, which contradicts C9 and charter §2.
- Update it to point to this contract: $m$ from source zeros; root test not used.
