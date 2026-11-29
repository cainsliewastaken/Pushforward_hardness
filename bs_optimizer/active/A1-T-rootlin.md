# A1-T-rootlin. Root-test R against the linearised R (weak fact M3; F8 depends on it)

**Status:** proposed (raised by the theory admin after A1 stage 1a, 2026-11-28; recorded by the active admin). Not audited, not approved to run. **Audited by all four admins before it runs.**

## Scope
Explain why, at CE θ_150 (rate 0.025, seed 5), the root-test R is at or below the linearised R near the edge [F12], while F2 found it above (about 1.15–1.3×, one state, order 8, batch of 32). Separate the three differences: the state (step 105 at rate 0.02 against step 150 at 0.025), the order (8 against 24/32), and the data (a 32-sequence batch against $D$ of 1024). Then say whether F8's capped steps, at their own states, were inside the root-test R. Not in scope: re-measuring F8's decreases (that is A6), the edge solves (A1 1b).

## Why the theory missed (`audits/a1s1a_theory_after.md`, M3)
- The prediction used F2's ratio as a constant. Measured, the ratio of $1/\hat\rho_{\rm root}$ to the top linearised rate is 0.99–1.03 at SOAP's step, 0.99–1.09 at the `lbmin` start and 1.19 at pcg2 [F10, F12]: the opposite sign to F2's.
- The theory gives no sign for this ratio, so the miss lies in the fact used (one state, preliminary), not in the theory.
- It matters because F8 and `stepgap.py` `ceiling` both cap steps at the linearised edge; if that edge is outside R, F8's ratios may include steps beyond R (F8 note, knowledge admin).

## What would settle it
1. A written prediction of the ratio at F2's own state for each of the three differences, before any run (theory admin).
2. Root tests, at orders 8, 24 and 32, on a 32-sequence batch and on $D$, along: F2's steps at its state; SOAP's step and the pcg2/`lbmin` points at θ_150 (saved in the 1a `tensors/`). This isolates order and data from state.
3. Root tests of F8's capped points at their states, if they can be rebuilt from logged inputs (F8's provenance decides; otherwise rebuilt under A6's definitions).
4. Labels: 1 seed, preliminary, unless repeated at seeds 6 and 7; the result goes to `knowledge/inbox/` as a fact, with notes on F2 and F8.

## Compute
- Root tests only, at the pilot's measured 1.4 s (order 24) / 2.1 s (order 32) per test at N = 1024 (less at order 8 and on 32 sequences); on the order of 10–40 tests plus rebuilding states (published SOAP runs of 150 steps, about 20 s each). Minutes on one login node, through `bench/runq.sh`, under the owner's compute rules. Re-projected from a smoke test in the contract.

## Depends on / blocks
- Uses: F2, F8 (preliminary), F10, F12; BEST_STEP Theorem 5; the 1a code (`rootR.py`, `validate_rootR.py`).
- Its order choice should follow A1-T-asym where that is settled first; if it runs first, it states orders 24/32 as a truncation and flags (e) as in 1a.
- **Blocks reuse of F8's numbers** (A6, A5), and the use of `ceiling`'s linearised cap as a stand-in for R anywhere.
- Coordinate with A6 (F2 and F8 re-measurement at the tuned rates): this task tests R only; A6 must not repeat the same root tests.
