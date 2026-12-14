# Theory ruling: do DERIV S2/S4 and S5COMMON cover A1 stage 3? (job 20261214-012035_A1_followup_5b44, HEAD 338c4c7)

Unaudited. No run, no GPU. Numbers cited are preliminary (1 seed, CE, stand-ins).

It replaces the A1 part of `theory/inbox/2026-12-14_0010_theory-admin_A1-stage3-ruling.md`, which held A1 on DERIV and said no pending decision needed the remainder. Its OH4 part (OH4's settle condition stands on its own) is unchanged.

## Ruling
**No. They do not cover stage 3. The part left that a pending decision needs is the operator part.** A contract for that part is requested from active.

Stage 3 is A1 plan item 4: SOAP's fraction of the reference's decrease; the split of the gap into information, operator and order, each as loss; and which order predicts SOAP's own decrease.

What the two named items are:
- **DERIV S2** is a derivation. Its identity is `theory/THEORY.md` Proposition 5.3 and Proposition 5.5(2). It measures nothing.
- **DERIV S4** is the per-flop objective on the order-1 step (drafted: `theory/inbox/2026-12-14_0106_propose-next_theory.md`). It takes each candidate's decrease as an input, not yet measured, and states that no best step is computed.
- **S5COMMON** (rev 1.4) reads real-loss pair differences of published SOAP, D3, D4 and D6 at four CE states, seed 5. These change the scale, the gain and the transport. No arm replaces SOAP's operator by a closer Gauss–Newton solve. It has no ladder and no reference step.

## Stage 3 item by item

| Item | State | Needed by a pending decision? |
|---|---|---|
| information part | measured (F20); S5COMMON adds the designs' own gain and transport arms | — |
| operator part | **not established** (F20) | **yes** |
| SOAP's fraction of the reference's decrease | stand-in ratios only; no converged reference (F18 INCONCLUSIVE; C10 closed) | no |
| order part (orders above 1) | orders 2–3 accepted no step (F19); not read | no |
| which order predicts SOAP's decrease | read at two states (F19, F20); state-dependent | no |
| more states, seeds, MSE | P5, owner's hold | no |

## Why the operator part is left and is needed
- F20's operator effect rests on corner c, which is not a solve of the Gauss–Newton system: its CG residual is large and SOAP's first moment has a part in the null directions of G (§2.8). At θ_150 its sign is undetermined. F20's own list before c or O is cited: project m onto range(G), use a minimum-residual or best iterate, read residuals at several iteration counts.
- The drafted S4 input table has "Δ* and cross term per operator class | open | M-op". So no operator candidate can be ranked against the scale, gain and transport candidates.
- DERIV names M-op as **missing** (contract rev 1.10, measurements table). No contract for it is in `active/`. P7i2 (the lag rule) and D1 (Muon's direction) give inputs to it, not the value per operator class.
- `theory/THEORY.md` §9 keeps Δ* per structure class open (row O3-a). The theory gives the class's cost (§5.11a, §5.11b) and not its decrease.
- Decision it changes: whether DERIV's next design piece is an operator piece or one of the memory and scale pieces (charter §3, stage 4: neither direction is dropped without the owner). F20 set memory first without an established operator value.

## What the requested contract has to fix (theory's conditions)
1. Value per class = the noisy decrease (Proposition 5.10, Proposition 5.11), or the measured real-loss decrease of each step at its own predictable scale inside R. cos²_G alone, and D₁·δcos²_G, do not give it (Proposition 5.11).
2. One common ḡ across classes, projected onto range(G) before any G⁺ solve (§2.8). G⁺ by CG is a truncation with the iteration count printed; null directions are not moved.
3. Each step is scaled and capped by one rule; a capped step is labelled "cap-set", not "inside R".
4. Reuse the saved states (S5COMMON's four CE states) and F20's tensors. No new reference step: the batch best step is never computed (BEST_STEP §0), and C10 stays closed.
5. It is an order-1 comparison at single states; nothing about more than one step (BEST_STEP §8).

## Parts not requested (recorded, not closed)
- **Fraction of a converged reference.** DERIV S4 ranks candidates against each other, so the common D̄ cancels. Needed if a contract decides on how much of the attainable one-step decrease is left.
- **Order part.** Needed if a design proposes a direction of order above 1. It would need a solver that moves from d_(1) on the edge.
- **More states, seeds, MSE.** P5, on the owner's hold.
None of these is a closure; A1 keeps them.

## Records (not theory's files)
- A1 `blocked_on` ("ruling: …") is answered: not covered; next = the operator contract.
- OH4's task record still holds on "A1 state DONE". OH4 no longer waits on A1 stage 3 (the note above, closed follow-up).

FOLLOW-UP: A1 -> request: active contract for the operator part of stage 3 (M-op)
