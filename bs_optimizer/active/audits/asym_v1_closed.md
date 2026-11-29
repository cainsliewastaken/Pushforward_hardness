# Closed-admin audit: A1-T-asym contract v1 (`proj/A1-T-asym_contract_v1.md`)

Role: closed admin (charter §7). I did not write this contract. I ran no code and edited no file except this one.
Read:
- the contract and `active/A1-T-asym.md`;
- refreshed `STATUS.json`;
- `active/ON_HOLD_2026-11-28.md` (OH6 and the closed admin's notes on it);
- `closed/SUMMARY.md` and `closed/PLAN_v2_rejected.md`;
- a grep of `closed/`, `theory/` and `knowledge/` for root-test, order and asymptotics work;
- `knowledge/soap/FACTS.md` notes on F2, F10 and F12.

```
VERDICT: PASS (no blocking items; three non-blocking notes)
```

## Has this been done before?

No.
- `closed/` and its SUMMARY have nothing on coefficient asymptotics or the choice of root-test order. Plan v2 (C8) only says R comes from the root test.
- `theory/DESIGN.md` marks the root test as "a finite-$k$ estimate of a limsup" and goes no further. TOOLS T1 only requires R by the root test.
- **F2** measured `edge_rt` from an order-8 test on a 32-sequence batch, at another rate and state. The contract cites it as history only and calls it not comparable, which matches the FACTS note under F10.
- The 1a contract v5 only set a 24/32 tolerance of 5% (branch e). It derived nothing about the estimator.
- The 1a data are reused, not rerun. Orders above 32 are new. The contract states what is different and why it can change the answer (F-est: a factor of 2.5 for $d_{\rm SOAP}$, and the 3–5% acceptance of on-edge points). R-H5 is met.
- **Overlap with A1-T-rootlin** (both active, both proposed, no history): L2 bears on its ratio. The contract declines that task's measurements and shares only the lemma through `theory/inbox/`. This is not a duplicate. The main agent must tell A1-T-rootlin's worker, as the contract asks.

## OH6 and C6/C8

- **OH6.** Its "what would settle it" has three parts: (1) R from the series by the root test; (2) a proper constrained solve (TOOLS T1 item 3, KKT/MF); (3) the owner's view. The closed-admin notes add 3 seeds, several states, CE and MSE.
  - This task touches part (1) only. It supplies $K_{\rm rt}$, the estimator and $\delta$, all as parameters and at one state and one seed.
  - It does not attempt (2) or (3) and claims nothing about OH6's outcome, so it does not meet or contradict an OH6 condition.
  - The wording in Lookups ("which this task supplies") overstates this a little. See NB1.
- **C6:** the baseline is published SOAP at 0.025 (F1c), and no re-implementation is used. No conflict.
- **C8:** no tuning of SOAP by the derivative, and no optimizer is built. No conflict.

## Stuck loop

None.
- `STATUS.json` A1-T-asym: proposed, no `history`.
- A1's `next` is "A1-T-asym first; then 1b".
- D3 (C3 fails) leads to a v2 derivation with a delta audit. It does not return to an earlier directory unchanged.
- §5 is bounded: one series per point, $K_{\max}$ 128, re-projected and audited if larger.

## Scores (my items)

- **R-H9 Closing: PASS.** Nothing is closed. D2′ and D3 go to the owner or to a revised contract, and nothing is chosen in the contract.
- **R-H14 Stuck loop: PASS.**
- **R-H5 Not a repeat: PASS.** See above.
- **R-H1 Object identity: PASS.**
  - The reference $\rho$ (Cauchy–Hadamard) is kept apart from the estimator $\hat\rho_K$, and R itself is not in question.
  - No point gets a $d^*$ name.
  - Linearised rates are used only to name sources.
  - See NB2.
- **R-H3 Truncations: PASS.** $K_{\rm rt}$, $W$, $f$, the gap $g$ and the $O(1/k)$ corrections are parameters. H-iso, H-far and H-lc are stated and checked per point. The linearised source inputs are labelled.
- **R-H4 Baseline: PASS.** Published SOAP, CE 0.025, F1c. A flop comparison does not apply (this measures the estimator).
- **R-H11 Seeds and states: PASS.** All numbers are labelled "1 seed, 1 state, preliminary". See NB3.

## Non-blocking

- **NB1 (R-H5, OH6).** In Lookups, change "OH6 needs the root test with the order as a parameter, which this task supplies" to "supplies one ingredient of OH6's condition (1), at one state and seed; OH6 still needs the constrained solve, the owner's view, and 3 seeds × several states". Then no later reader takes this task as progress toward settling OH6.
- **NB2 (R-H1/R-H3; carry into the 1b contract).** D1 certifies infeasibility by $\hat\rho_K<1$ at points whose C2 profile is H-lc. T2(c) gives $\hat\rho_K\ge\rho$ only if $\log n_k$ is convex out to $\infty$. C2 checks orders up to 32, or up to 128 with §5.
  - Label any such certificate "outside R under H-lc (checked to order $K$)", not "outside R".
  - Closed lesson (SUMMARY): no stand-in check may be used as R.
- **NB3 (R-H11).** $K_{\rm rt}$ and $\delta$ come from one state. D1 and D2 should say they hold for 1b at $\theta_{150}$ only. They must be re-checked, at least by the C2 profile, before they are used at the other 7 states, at other seeds, or for MSE (A2).
