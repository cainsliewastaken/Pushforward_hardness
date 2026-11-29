# OH1 v2 plan (worker, 2026-11-29; to be finalised once the v1 CE numbers are in)

**Cost per piece**, in F (one forward pass on the batch), counted the same way as `oh1.py`. A SOAP step is 4.2F; a v1 design step is about 81F.

| Piece | Cost per step |
|---|---|
| order-24 root test on the full batch | **72F** (it also supplies the order-4 line coefficients) |
| sampled-output backward (λ) | 2F |
| jvp scale (u^T G u) | 3F |
| line grid, about 113 evaluations | 1.8F |
| exact transport | 3F |
| extra rotations | < 0.5F |
| order-k series without the root test | (2k+1)F, about 9.5F at k = 4 and 5.1F at k = 2 |

**Cut first: the root test.**
- Compute R every n steps (`rint`, a control setting; n = pf = 10 gives 7.2F per step).
- In between, carry the cap as an output-space radius, ρ_out = R·|z_1(u)|. A new u gets η ≤ ρ_out/|z_1(u)|, with z_1 taken from the jvp already computed [truncation: the radius moved to a new direction].
- Before using it, check on saved states: the drift of R over 10 steps, and order 12 (30F) against order 24.
- The sub-batch option is rejected (up to 2.5× off).

**Then: drop the grid line step.** The v1 step sits at the cap on 99% of steps, so the order-4 grid mostly confirms the cap.
- Use O4's η* (order 1, a jvp, 3F), capped at R.
- Keep an order-2 line step (5.1F) as the one higher-order arm.
- Halve the λ cost with `gne`=2 (1F per step).
- Target: about 13–16F per step (3–4× SOAP). That pays only if a design arm reaches SOAP's 600-step loss in under 1/4 of SOAP's steps; the v1 `F->soap` column decides that.

**Order-1 noise in the line step: cross-fit on a fresh batch.**
- u = −λ⁺m is built from the batch that m read, so a_1 = m·u on that batch counts the batch noise, amplified by λ⁺ in small-λ directions, as decrease.
- DESIGN's two in-batch answers do not remove this:
  - the filtered gradient: m·u is unbiased only if χ and λ are exact;
  - shrinkage: it needs a per-direction noise estimate that is independent of u.
- So all a_j and b_jl are evaluated on the next batch B_{t+1}. Those points are independent of u, so the estimate of J(θ+ηu) is unbiased.
- Extra cost: 0F, since the series moves to that batch and B_{t+1} still serves as the next step's gradient batch.
- Control arm: shrinkage on the current batch, a_1 = m·u − Σ_k χ_k² ς_k²/λ_k (the posterior noise variance M3 implies). It costs 0F.

**The A5 late-step finding.** A greedy one-step η makes the end loss worse. v2 adds linear decay (`decay`=1) on the line or jvp scale as a stated control arm (open in DESIGN: no schedule is derived beyond M4).

**Code changes** (`oh1.py`; new options, defaults keep v1 unchanged):
1. `rint`: R every n steps, with the ρ_out carry and its log.
2. `xfit`: series and jvp on pool batch k+1.
3. `a1`='shrink' arm.
4. `gne`: λ every n steps.
5. `decay` applied to the line step.
6. `ngrid` (0 = O4 η* only).
7. `YCHK` also prints R(n-step carry) against R(fresh), and order 12 against order 24.

**v2 arms** (CE, seed 5; MSE added once a CE arm has a per-step win):
- SOAP 0.025;
- the best two gains from v1 (likely const and pool), each with jvp+cap+xfit+rint 10;
- the same with the order-2 line step;
- one shrink control;
- one decay control.

Debug before submission: the 100-step timing and the CHK errors.
