# Closed-admin audit: A1 stage 1 contract v2 (`proj/A1_stage1_contract_v2.md`)

Role: closed admin (charter §7, §9). I did not write the contract or either v1 audit. Read: CHARTER.md §7–§9, AUDIT_RUBRIC.md, STATUS.json, closed/README.md, closed/SUMMARY.md, all of active/ (A1, ON_HOLD_2026-11-28.md incl. merged closed-admin notes, audits/audit_theory_A1s1.md, audits/audit_active_A1s1.md, inbox), knowledge/soap/FACTS.md (F2, F8, F1c), knowledge/SUMMARY.md; spot-checked v1 `A1_stage1_contract.md` line 11, `bench/stepgap.py` line 174, `bench/runq.sh`.

```
VERDICT: BLOCK (blocking: R-H4)
```

## Hard items

**R-H9 Closing: PASS.**
- The contract closes nothing and proposes no move to `closed/`. Branches (b) "preliminary fact, to be confirmed at more seeds", (d) and (e) "the owner decides" are not closures (charter §8).
- The MALA cross-check is removed to "its own contract" (v2 Scope item 4), not closed. Non-blocking: it is not yet listed anywhere in `active/` (grep: no "MALA" in `active/A1_reference_and_ladder.md` or `theory/`). The active admin should record it in A1 so it does not fall through.
- The 7 deferred states are deferred, not dropped (Scope item 3).

**R-H14 Stuck loop: PASS.**
- STATUS.json: A1 has no `history` (never moved), status "proposed". v2 is a contract revision inside `active/`, not a directory move.
- Even read as a resubmission after v1's BLOCK, it brings a new contract version answering T1–T7 and A1–A3 (v2 header). That is "something new" (R-H14).

**R-H5 Not a repeat: PASS.**
- Nearest done work: F8 `lbmin` at CE 150 (ratio 107). Differences stated (v2 "Repeat check") with why they can change the answer: R by the root test vs the linearised estimate, which F8's MSE-50 note shows cutting every capped step below SOAP's decrease; a converged, checked solve (Theorems 6.1/8); several starts; sufficiency of D. These alone suffice, independent of the rate.
- F2 `edge_rt` (order-8 root test, batch only, rate 0.02) is the nearest earlier root test. v2 item 7 computes $\hat\rho$ of SOAP's step on D and F at K=24/32, stated as answering F2's open question. Different set, order and state; can change the answer. Non-blocking: say so in the Repeat check list.
- `closed/`: C6 (re-implementation as baseline) is respected (states are published SOAP, v2 States). C8 (rejected Plan v2) is not touched: this is a stage-1 reference measurement, not tuning-first design. OH6 is not duplicated; it waits on exactly this root-test R and constrained solve, and v2 puts that code in `bench/rootR.py` for reuse.
- No overlap with A2–A6 or OH1–OH5.

**R-H1 Object identity (closed lessons): PASS.**
- "No stand-in called best" (closed/SUMMARY): v2 item 5 names $d^*$ only when check 3 or 4 passes, else "lowest found (stand-in)"; starts (0, $d_{\rm SOAP}$, `lbmin`, GN-CG) are named stand-ins ("Objects").
- Branch (b) "SOAP is near the best step" is conditional on $d^*$ found and $\hat\rho_D(d_{\rm SOAP})>1$; branch (c) blocks the misreading of v1 theory finding 4.

**R-H3 Truncations (closed lessons): PASS.**
- "No linearised R as R, cap or constraint" (closed/SUMMARY, F8, OH1, OH6): R is the root test; linearised per-source rates appear only to name the active source, labelled an estimate (item 2). `lbmin` (linearised cap, stepgap `ceiling`) is used only as a start and is retracted by the root test (item 4).
- $K_{\rm rt}$ is a parameter (24/32); the aggregate-$g$ replacement of per-source NNLS is labelled a truncation wherever reported (item 4).

**R-H4 Baseline: FAIL.**
- The contract's claimed difference from F8 includes "the tuned-rate states" (Repeat check, line 96), and the restatement cites F1c CE 0.025. But v2 never states the rate of the state it runs at: "States and indexing" defines $\theta_k$ as "the published-SOAP state after $k$ bench steps" with no rate, and the smoke and pilot commands set only `YLOSS=ce YSEED=5 YSTATE=150`.
- v1 stated it explicitly (`A1_stage1_contract.md` line 11: "published SOAP at the tuned rates (CE 0.025, MSE 0.015 preliminary)"); v2 dropped it.
- The code v2 reuses defaults to the untuned F8 rate: `bench/stepgap.py` line 174 `lr = float(E("YLR", "0.02"))`. If `a1s1.py` follows that convention, the exact command runs at 0.02 (F1c: +0.0063, SE 0.0022, worse than 0.025 paired over 3 seeds), i.e. F8's untuned state, and the pilot's comparison of $d^*$ with SOAP's step is against an untuned SOAP.
- Flop budget comparison: N/A (a reference measurement, not an arm comparison); cost is given in flops and wall time.

**R-H11 Seeds and states: PASS.**
- Every number labelled "1 seed (5), 1 state, preliminary", submitted as preliminary only, no stage-3 explanation before seeds 6 and 7 (item 9).
- Non-blocking: "Effect on stage 2" (edge active ⇒ constrained ladder) is a method choice that could be read off the one-seed pilot. State that it is decided only after the states and seeds that stage 1 will cover.

## Soft items (not my remit; noted)

- **R-S1, R-S2, R-S3:** N/A for this role.
- Closed lesson "No measurement left as session output only" (OH4, OH6): v2 names no output/log folder for `a1s1.py`; `runq.sh` writes only one line per run to `runq.log`. Flag for the knowledge admin (R-H12): name the log folder under `$SCRATCH/hn_logs/`.

## Required fixes (for BLOCK)

1. **R-H4.** In "States and indexing", state that $\theta_k$ is from published SOAP at the tuned rate (CE 0.025, F1c; MSE 0.015 preliminary for later states). Add `YLR=0.025` to both the smoke and pilot commands, and have `a1s1.py` print the rate in its provenance block, so the run cannot fall back to stepgap's 0.02 default.
