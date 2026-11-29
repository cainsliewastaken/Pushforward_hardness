# Closed-admin audit: A1 stage 2 ladder contract v1 (draft)

Contract: `$SCRATCH/hn_logs/held/2026-11-29_main_A1-stage2-ladder-contract-v1.md`, md5 0eba50815d20fd70bebe0ac29cb67f5c (checked on Perlmutter, matches).
Role: closed admin. I did not write it. Read-only. This file is written to `$SCRATCH/hn_logs/held/`, not into the repo, because a stage 1b run checks that nothing under `bs_optimizer/` changes.
Proportionate audit (charter §6, "Against tangents"): my items only.

```
VERDICT: PASS (no blocking item; 2 non-blocking notes)
```

## R-H0c first: PASS
- **Not a repeat.** No earlier work computed $d_{(n)}$ for $n\ge2$ (A1, "What this direction adds", item 3). F6 is a different object at a different state: the order-1 Gauss-Newton quadratic at CE rate 0.02, step 105. F8 and `lbmin` used the linearised R, and the contract redoes them rather than reusing them.
- **C6:** respected. The state comes from published SOAP at rate 0.025, θ_150, from the 1a manifest.
- **C9:** respected. Neither the root test nor `taylor`'s `r_lin` is used ("discarded").
- **C10:** respected. There is no certification: S is the Theorem 3.2 subset, with uncertified Newton zeros, labelled as in 1b, plus only the single end-point count that 1b already uses.
- **On hold:** none is settled or contradicted. OH4 is correctly distinguished: full coupling and orders up to 6 here, while OH4's settle condition belongs to stage 3. OH6 is not touched. OH1's note 6 asks for orders as a parameter, and here $n$ is a parameter.
- **Flawed by design? No.** The theory defines $\Phi_n$ but does not evaluate its minimisers (minimiser convergence is [open], DESIGN §1), so they have to be computed. The objective is fully coupled, the region does not depend on $n$, and the stop and inconclusive rules keep the task bounded. The dependency on stage 1b is explicit: the contract returns to the main agent if 1b is inconclusive.

## Other items
- **R-H1: PASS.** The name is "$d_{(n)}$: lowest found of $\Phi_n$ in {m<1} [truncation: order n] ... stand-in; 1 seed, 1 state, preliminary". It is never "best" or "d*".
- **R-H3: PASS.** Every reported number carries [truncation: order n]. Charter §2 is quoted: truncations are rungs, not the target.
- **R-H4: PASS** (published SOAP, tuned CE rate).
- **R-H5: PASS** (Lookups present and accurate).
- **R-H9: N/A.**
- **R-H11: PASS.**
- **R-H14: PASS** (a new stage, no moves).

## Non-blocking notes
- **N1 (start (b) is $d_{\rm lo}$).** Picking the lower-$\Phi_n$ start among the chain and $d_{\rm lo}$ biases $d_{(n)}$ toward the 1b point, so the distance column can look small because of where the solve started. Report each start's distance to $d_{\rm lo}$ and its decrease separately, so that "the ladder ends near the 1b point" is read from the chain start (a) as well.
- **N2 (the 1.2 margin in the series code check)** is a proposer constant. The contract already asks for the theory admin's endorsement, and it is a code-check threshold, not a design constant (R-H6 is not engaged). It is noted for the theory admin.
