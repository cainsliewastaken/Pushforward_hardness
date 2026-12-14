# Request: cover for the gaps left by the owner-closed tasks OH1, A3, A6 (knowledge, R-H15)

Filed by the knowledge role (swarm job 20261214-010154_SUMMARY-COVERS_followup_a63e, HEAD e3524a7). Source: `knowledge/inbox/2026-12-14_0058_propose-next_knowledge.md` and the rows OH1, A3, A6 of `closed/INDEX.md`. It proposes no design and no run, and reopens nothing: the three closures (owner, 2026-12-13) stand. The active role's `active/inbox/INDEX.md` row is left to the active role.

**Asked of the active role**, for each of (a)–(c): a task, or "not needed, owner's closure" on record.

## (a) Adam against its line optimum, CE and MSE (was A3)

- Question: why is Adam often short of its line optimum on CE but not consistently on MSE?
- Facts: at the untuned rate 0.003, seed 5, one run per loss, CE `s_line` is 0.75–8 with `frac` 0.17–1.00; MSE `s_line` is 0.22–5.9 with `frac` −32.6 to 1.49 (AF1; `frac` is a readout only, no SE). SOAP on the same kind of reading is short late on both losses (F3). The tuned rates are CE 0.02 and MSE 0.01, the latter preliminary (AF3). Line optima at the tuned rates were not run.
- Why unexplained: A3 was closed because it had no why question, not because this was answered. Its row allows a revival only as a new task with a why question tied to a design decision.

## (b) The 2026-11-28 grid's component effects and NaN arms (was OH1)

- Question: what produces the differences between the grid's arms (trans=none, prec=emp), and what are the three NaN endings?
- Facts (DF54: re-implementation era, seed 5, one run per arm, preliminary, confounded by pi1 and the transport bug; no comparison with published SOAP): end ÷ floor 2.4066 with trans=none against 1.3961 with trans=gnd; 1.7389 and 1.7628 with prec=emp against 1.4024 and 1.3961 with prec=gn; arms 14, 16, 19 end NaN, divergence class undetermined, conditional on the self-memory numerator (its effect was measured in DF6, DF9, DF10).
- Why unexplained: no per-step scale or ρ̂ was logged, and the arms are confounded. OH1 was closed as superseded by OH1v4 and its successors. DF54's line-order result is not part of this item; it is in R23.

## (c) F4 has no saved log (was A6)

- Question: does F4's reading (error energy ratio 0.20 of SOAP's first moment against the batch gradient; CE, rate 0.02, step 105) hold with a saved record and more seeds?
- Facts: F4 is session output only, not saved, one state (F4). F6 and F7 are not part of this item: they stay under OH4, on hold.
- Why unexplained: A6 was closed as superseded, on the ground that each consumer measures its own facts; its row names no consumer of F4. A task that needs it re-measured states so as a new task.

## STATUS.json disagrees with closed/INDEX.md

`STATUS.json` still reads `on_hold_inconclusive` for OH1, A3 and A6, while `closed/INDEX.md` marks all three "closed (owner, 2026-12-13)". Status is written by code, so it is not edited by hand here. While it reads that way, a count of open tasks taken from `STATUS.json` treats a `COVERED:` ending that names one of them as still covered.
