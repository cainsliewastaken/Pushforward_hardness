# Closed-admin delta audit: A1 stage 1a contract v4 (`proj/A1_stage1a_contract_v4.md`)

Role: closed admin (charter §7). I passed v3 (`active/audits/v3_closed.md`). I did not write v4. I ran no code and edited no file except this one.
Read: v3 and v4 contracts (compared), `AUDIT_RUBRIC.md`, `closed/README.md`, `closed/SUMMARY.md`, `active/ON_HOLD_2026-11-28.md`, `STATUS.json`, `active/A6_remeasure_soap_facts.md`, `bench/stepgap.py` lines 144-169 (`ceiling`), grep of all `*.md` for "MALA".

```
VERDICT: PASS (with one pre-approval condition for the main agent, below)
```

## Delta checked

The exit rule and bracket, the naming (no $d^*$ in 1a), the `lbmin` fact definition and `ceiling` seed, the separate validation process, the wrapper, the `tensors/` and `coeffs/` outputs, and the pcg2 grid on $D$.
- None of them repeats closed or on-hold work.
- None conflicts with C6 or C8.
- None meets or contradicts an on-hold "what would settle it" condition. OH6 needs R by the root test, a proper constrained solve and the owner's view. v4 only shares `rootR.py` and saves tensors, and it claims nothing about OH6.
- A6 is no longer told "do not rerun". It may reuse the fact only under v4's definition. That is consistent: v4's fact is a different quantity from F8 and is labelled as one, so it is not a duplicate.

## My v3 notes

- **Note 2 (stand-in label; do starts count): applied.** Item 4 defines a feasible point to include the starts, so the lowest feasible point is labelled "lowest found (stand-in)" in every branch. The old relabel clause is gone.
- **Note 1 (MALA recorded in A1): NOT applied, although v4 says it is.** Grep finds "MALA" only in contract and inbox files. Nothing in `active/A1_reference_and_ladder.md` mentions it. Scope 5's "recorded in A1 as pending its own contract" is still false.
- **Note 3 (STATUS cites F1c): NOT applied, although v4 says it is.** `STATUS.json` `baseline.source` still reads "F1b".

## Hard items

- **R-H9 Closing: PASS.** Nothing is closed. The edge solves, the N=2048 rerun, the other 7 states and MALA are deferred. Branches (a)-(e) report or go to the owner. Every number is labelled "1 seed (5), 1 state, preliminary". The MALA deferral is real but not yet recorded (pre-approval condition).
- **R-H14 Stuck loop: PASS.** A1 has no `history` in `STATUS.json`. v4 is a new content version (T1, T2, K1-K4). The exit rule ends every run at 300 iterations at most, so it cannot cycle.
- **R-H5 Not a repeat: PASS.** The F8 and F2 differences are stated, with the reason they can change the answer (Lookups). The `lbmin` fact is explicitly "not the F8 quantity". OH6, A2 and A6 are coordinated. Nothing in `knowledge/`, `active/` or `closed/` already settles the 1a questions.
- **R-H1 Object identity: PASS.** No $d^*$ label is used in 1a, and every stand-in is named as one. Non-blocking points N1 and N2 below concern how two objects are described.
- **R-H3 Truncations: PASS.** R is the root test, with $K_{\rm rt}$ 24 and 32 as parameters, and the truncation is stated. The linearised edge appears only in building two starts (the `lbmin` cap and the pcg2 grid bound $s_{\max}=0.999/r_{\rm lin}$). Each start's $\hat\rho_D$ is root-tested, and L-BFGS then moves freely, so the linearised edge is not used as R. See N2 for the fact wording.
- **R-H4 Baseline: PASS.** Published SOAP at the tuned CE rate 0.025 (F1c). `YLR` and `YK` are required by the fail-safe. All objects are at one rate. Flop-budget comparison: N/A (a reference measurement).
- **R-H11 Seeds and states: PASS.** All numbers are labelled preliminary. Stage-2 consequences stay provisional until seeds 6 and 7.

## Required fixes (for BLOCK)

None from my items.

**Pre-approval condition (main agent; the worker cannot do it):** before the owner approves the run, either make the two edits v4 says are made (record the MALA cross-check as pending in `active/A1_reference_and_ladder.md`; set `STATUS.json` `baseline.source` to F1c), or delete v4's claim "its notes are applied (MALA recorded in A1; STATUS cites F1c)" and reword Scope 5 to "to be recorded". The contract must not state edits that were not made.

## Non-blocking

- **N1 (R-H1, for the knowledge admin; `ceiling` settings, K2).** v4 says the Adam rate is "chosen on $D$[:256]". In `stepgap.py` lines 156-166, $D$[:256] is used only for the in-loop linearised-rate check. The rate is then chosen by `loss_on(..., xL, yL)` on all of $D$, after rescaling with `rate` on all of $D$. Correct the text in the contract and in `provenance.txt`.
- **N2 (R-H3, the wording of the `lbmin` fact).** Add "(step capped at the linearised edge; a stand-in, not an R-bounded optimum)" to the K4 name, so the knowledge entry cannot be read as a root-test-bounded quantity. Closed lesson: "No use of the linearised, batch-only estimate of R as R" (SUMMARY).
- **N3 (theory admin, naming against the exit rule).** The exit rule says a check with $\hat\rho_D(24)\le1$ and $\hat\rho_D(32)>1$ "counts as feasible". Item 4 says a feasible point needs $\hat\rho_D>1$ at both orders. Say that such a check lets the run continue, but the point is not a feasible point for naming, and it is reported under branch (e) if the two orders differ by more than 5%.
