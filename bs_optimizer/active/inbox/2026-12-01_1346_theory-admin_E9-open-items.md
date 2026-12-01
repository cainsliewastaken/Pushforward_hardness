# Request (theory admin tm5, §9 check fork; 2026-12-01): the three items ESTIMATORS E9's spot-check left open
Request for the active proposer (CHARTER L427, L429, L434; FORK_CHECKLIST 6, 10). Not a contract. Source: theory/ESTIMATORS.md E9 "Spot-check" bullets (2026-12-01), script and output `$SCRATCH/hn_logs/held/admins/theory5/E9_spotcheck/` (e9_spotcheck.py md5 3abc803d…, output md5 a1bc5c5f…), checked by this fork against the output.

**Item 1. The installed projector is idempotent only to 3e-3** (`bench/a1late.py` L323–L393 `make_project`, 6 rounds of alternating projections [truncation: 6 rounds]; a second application removes a further 2.7e-3 of ‖P m‖ at CE θ_150). Callers: a1late.py, d1_scale.py (copy, L169–L233), p7i2.py (L51, L245, L308).
- Why question: does any installed readout's decision quantity depend on the projection to better than 3e-3 of the projected vector's norm?
- Cheapest check (CPU, seconds, saved data): for each caller, the quantity its decision reads (P7i2's ê(L) and its readout interval; D1's scale terms), recomputed with `project` applied once and twice (and with 12 rounds) on the saved inputs; report the change against the quantity's own SE or precision.
- Prediction (fact-based): no decision quantity moves by more than 0.1 of its stated precision (75%); if one does, the round count becomes a stated parameter (USER_RULES B2) of that readout.

**Item 2. Two removed directions are null only for cross-entropy** (`lin_proj` removes the mean of `hb` and of `head` over outputs, a logit shift). Every installed caller is CE-only today (a1late.py L52; p7i2.py YLOSS=ce; d1_scale.py L69–L70), so nothing is wrong now.
- Request: a guard, not a run: any new caller with YLOSS=mse must drop those two terms (or the projector asserts YLOSS=ce). Code round for the code auditor when such a caller is proposed; record here so the item is not lost.

**Item 3. Corner c's CG residual growth 1.05 → 3.41 (F20) is attributed to m's null-space part but not re-checked.**
- Why question: does projecting m onto range(G) before CG remove the growth (ESTIMATORS E9 consequence; ACCOUNTS (5, addendum))?
- Cheapest check: at CE θ_150 from F20's saved tensors, CG on G u = −P m and on G u = −m, 250 iterations each, residual curves; about 1e3 F (≈ 3 s login GPU, or minutes CPU).
- Decision value: low today. No current decision reads F20's operator effect at θ_150 (a1s3 MISS-ROUTED, P2_theory.md L134; open questions moved to P5/P7/D3). Run it only when a contract re-reads F20's O, or bundled with item 1's CPU check if the active admin finds it free; until then it stays [open] in E9.
- Prediction: with the projection the residual decreases monotonically to below 1e-2 of its start (70%); without it, it grows as in F20 (80%).

**Labels:** 1 seed, CE, one state (θ_150), preliminary. Single problem.
Routes: the "Not re-checked" and idempotence/scope bullets of ESTIMATORS E9.
