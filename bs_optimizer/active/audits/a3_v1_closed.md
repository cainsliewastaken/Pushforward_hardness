# Closed-admin audit: A3 contract v1

Contract: `active/inbox/2026-11-29_worker_A3-contract-v1.md`, md5 12f81ad0a159b9a6b9e4386f5c916a2a (checked on Perlmutter, matches).
Role: closed admin. I did not write it. Read-only. Before writing this file I checked that no stage 1b process is running: `s1b_red_chain.log` has ended, and there are no matching processes on login31.
Proportionate audit (charter §6, "Against tangents"): my items only.

```
VERDICT: PASS (no blocking item; 2 non-blocking notes)
```

## R-H0c first: PASS
- **C6:** respected.
  - Adam is published `torch.optim.Adam`, unmodified, with its published defaults; only the rate is swept, as for SOAP.
  - SOAP is published SOAP through the F1c harness (`bso.py opt=soap`, `soap.py` d90c23e2…). No re-implementation is a baseline.
- **C9, C10:** respected. There is no root test and no linearised cap: `edge_lin` and `edge_rt` are dropped. The guaranteed segment $1/m(d)$ is one uncertified Theorem 3 evaluation at 4 checkpoints, labelled "inside the guaranteed subset of R", never "the edge". This is the use reduced stage 1b makes of it, with no certification.
- **OH3:** respected. Its lesson (no comparison of arms at different rates) is the reason Adam is tuned first. OH3 itself (transport + gain) is not touched.
- **OH5:** not touched. AF2 and F5 are not used, and the gain $\chi$ is not measured.
- **Not a repeat.** Stage 2a re-measures AF1 and F3 but states three label changes: 1 to 3 seeds, untuned to tuned rates, and the linearised cap replaced by no cap plus $1/m(d)$. It also says why each can change `s_line`: exact homogeneity, and the pinned grid top of 8. That meets R-H5 and charter §8.
- **Flawed by design? No.**
  - What the theory gives is computed, not measured: line homogeneity, O4 and O5.
  - What it does not decide is measured: the tuned rates and `frac` at the tuned states.
  - The equal-flop comparison uses one counting convention for both optimizers ($K_A\approx827$ against 600). Stage 2b is conditional and gets its own delta contract.

## Other items
- **R-H1: PASS.** `s_line` is a stand-in and is never "best". $L_F$ is named an estimate of the full-data loss. The constrained minimiser on $[0,1/m(d))$ is reported next to the uncapped one.
- **R-H3: PASS.** O4 is labelled order 1 with R dropped, and the order $k=1..8$ of O5 is a parameter. O5's use on CE is flagged for the theory admin.
- **R-H4: PASS.** Both optimizers are tuned (3 seeds, both losses, best rate inside the range by the extension rule) and compared at equal flops, with memory reported.
- **R-H5: PASS.** **R-H9: N/A.**
- **R-H11: PASS** (3 seeds; MSE still preliminary per F1c).
- **R-H14: PASS** (A3: proposed, no moves).

## Non-blocking notes
- **N1 (OH6 and C8 are not cited).** Stage 2's decision ("whether a correction of the step's overall scale is worth opening as a design task") touches OH6 (the derivative-of-the-gap solve of SOAP's settings, whose $h$ contains an overall rate factor, ON_HOLD OH6 note 1) and the rejected Plan v2 (C8, tuning settings first, then design).
  - A3 is not a repeat of either. It measures the line factor of each actual step at charter §3 stage 3, with no derivative solve over $h$.
  - Add both to Lookups "Tried before" with that one-line difference.
  - If stage 2b leads to a scale-correction design task, that task must state how it differs from OH6's rate factor and from C8.
- **N2 (the interpretation clause).** "AF1's pattern is recorded as a consequence of the untuned rate and the schedule" when `frac` ≥ 0.9 is an interpretation. The knowledge admin should mark it as such in AF5/F14, separate from the measured numbers (charter §8).
