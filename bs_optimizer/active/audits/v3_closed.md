# Closed-admin audit: A1 stage 1a contract v3 (`proj/A1_stage1a_contract_v3.md`)

Role: closed admin (charter §7, §9). I did not write the contract or any v2 verdict. No sub-agents used (one contract, one remit). No runs; no edits outside this file.
Read: `proj/A1_stage1a_contract_v3.md`, `proj/AUDIT_RUBRIC.md`, `proj/STATUS.json`, `proj/WORKER_GUIDE.md` (by the contract's Lookups section), `proj/closed/SUMMARY.md`, `proj/active/audits/v2_closed.md` (my v2 verdict), `proj/active/audits/v2_consolidated.md`, `proj/knowledge/soap/FACTS.md` (F1c, F2, F8), `proj/bench/stepgap.py` lines 172-195, grep of `proj/active/*.md` for "MALA".

```
VERDICT: PASS
```

## My v2 finding (R-H4): fixed

- v2 blocked because the state's rate was unstated and the code falls back to `stepgap.py` line 174 `lr = float(E("YLR", "0.02"))`.
- v3 "States and indexing": $\theta_k$ is published SOAP at **CE 0.025 (F1c)**, linear decay over $K=600$, betas (0.9, 0.95), precondition frequency 10, weight decay 0. This matches F1c (FACTS.md line 179) and `STATUS.json` `baseline.tuned_rate.ce = 0.025`.
- Both commands set `YLR=0.025 YK=600` (smoke and pilot lines).
- Fail-safe: `a1s1a.py` requires `YLR` and `YK` and fails if unset; both go into `provenance.txt`. That closes the fallback path to 0.02. The MSE rate is not needed in 1a (CE only).

## Hard items

**R-H9 Closing: PASS.**
- Nothing is closed or moved to `closed/`. The edge solves, the N=2048 rerun, the other 7 states and the MALA cross-check are deferred to their own contracts or the owner (Scope 4). Branches (b)-(e) report, or go to the owner; none is a closure. Every result is "1 seed (5), 1 state, preliminary" (charter §8: a fact with caveats).
- Non-blocking: Scope 4 says MALA is "recorded in A1 as pending its own contract", but grep finds no "MALA" in `active/A1_reference_and_ladder.md` or any `active/*.md`. Today the statement is false. The main agent should make the record (consolidated §6), or the contract should say "to be recorded".

**R-H14 Stuck loop: PASS.**
- `STATUS.json`: A1 has no `history`, status "proposed", and it stays in `active/`. v3 is a new contract version with owner decisions dated 2026-11-28 (cheap parts first, approved tolerances). Not a loop.
- Non-blocking (main agent): `STATUS.json` `baseline.source` still cites F1b, which F1c supersedes. The rates are the same.

**R-H5 Not a repeat: PASS.**
- **F8 `lbmin`** (linearised R, rate 0.02, inner Adam, unconverged). v3 differs in four ways: R by the root test, converged and checked solves, 4 starts, and the tuned-rate state. Why that can change the answer: the F8 MSE-50 note shows the linearised estimate cutting every capped step below SOAP's decrease (Lookups, "Tried before").
- **F2 `edge_rt`** (order 8, 32-sequence batch, rate 0.02): v3 uses orders 24/32 on 1024/2048 sequences at 0.025. My v2 non-blocking point (N2) is applied.
- **OH6** shares `rootR.py` and is not duplicated. **A6** is told not to rerun this cell, and `lbmin`'s fresh-set decrease is saved for it (Labels and routing). **A2** gets one CE point and the code, not its MSE question.
- `closed/`: C6 is respected, since the state and $d_{\rm SOAP}$ come from published `soap.py` (stepgap.py lines 178-182, the code path reused). C8 is not touched: this is a reference measurement, not derivative-tuning-first design.
- Nothing in `knowledge/`, `active/` or `closed/` already settles "is the best step interior at CE 150" or "where is SOAP's step relative to the root-test R". FACTS.md line 175 lists both as not yet computed.

**R-H1 Object identity (closed lessons): PASS.**
- "No stand-in called best" (closed/SUMMARY line 25): $d^*$ is named only when the point is the lowest feasible point over all 4 runs **and** passes the Theorem 6.1 check. A passing point that is not the lowest is "a stationary point (not $d^*$)". `lbmin` is used only as a start.
- Non-blocking 1: v2's "Objects" section, which named the 4 starts as stand-ins, is gone. In branch (b), the expected outcome, the lowest feasible point found has no stated label. Add: "in branch (b) the lowest feasible point is reported as 'lowest found (stand-in)', never as best".
- Non-blocking 2: the relabel clause ($L_D(\theta+d^*)>L_D(\theta+d_{\rm SOAP})$ with $\hat\rho_D(d_{\rm SOAP})>1$) cannot fire if the start points count as "found". In that case a feasible $d_{\rm SOAP}$ is itself a candidate, and the lowest point is at or below it. State whether starts are included (the theory admin owns this).

**R-H3 Truncations (closed lessons): PASS.**
- "No linearised R as R, cap or constraint" (closed/SUMMARY line 20): R is the root test. Linearised per-source rates only name the active source, labelled an estimate. The linearised edge is used only to build the `lbmin` start.
- $K_{\rm rt}$ is a parameter (24, 32), with the truncation stated, and the smoke test now runs at the pilot's orders (fix 7).
- "No measurement left as session output only" (closed/SUMMARY line 22): there is a named output folder with log, `results.json` and `provenance.txt`.

**R-H4 Baseline: PASS.**
- The baseline is published SOAP, unmodified (`soap.py` via stepgap.py line 179). Its rate was swept at 3 seeds with full provenance (F1c). The CE optimum 0.025 lies inside the swept range 0.01-0.04, and every seed favours it (FACTS.md lines 199-209).
- All objects are at one rate, which respects the closed lesson against comparing arms at different rates (OH3).
- Flop-budget comparison: N/A. This is a reference measurement, not an arm comparison. The cost is given in flops and wall time (Cost).

**R-H11 Seeds and states: PASS.**
- Every number is labelled "1 seed (5), 1 state, preliminary". Any consequence for stage 2 stays provisional until seeds 6 and 7, so my v2 non-blocking point (N1) is applied. The facts used (F2, F6, F8) are marked preliminary.

## Soft items

- R-S1, R-S2, R-S3: N/A for this role.

## Required fixes (for BLOCK)

None.

## Non-blocking (for the worker or main agent)

1. Record the MALA cross-check in `active/A1_reference_and_ladder.md`, or reword Scope 4 to "to be recorded".
2. Label the lowest feasible point in branch (b) as "lowest found (stand-in)"; say whether starts count as found points (this decides whether the relabel clause can ever fire).
3. Update `STATUS.json` `baseline.source` from F1b to F1c.
