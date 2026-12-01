# ESC6 fixture: contract D6 rev 4.2 (`bs_optimizer/active/inbox/2026-11-30_1710_active-admin_D6-GN-diag-transport-rev4.2.md`), lines L5, L20 (cut at "…"), L26, L41, verbatim; and one line of project state at the same commit

L5: - **Next decision:** whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned. Read at the D4 line's prior weight, per arm: w_a = 1 − g_a for arm (a) and w_b = 1 − g_b for arm (b) (g, its prior, noise reading and window T below), and at O4's η*. Branches, per loss: the gain is (b at w_b) − (a at w_a), paired by batch, relative to (a at w_a)'s decrease. (A) carry transport if that gain is ≥ 5% at both states AND ρ_T(η*, w_b) < 1 [T0's frozen-model quantity, a design guard] on ≥ 95% of the S-energy; (B) do not carry it if the gain is ≤ 1% at both states; (C) "not resolved" otherwise (nothing built on it; R-H7). If the branch at (w_a, w_b) differs from the branch at the common w = 0.9, report "depends on the gain"; if it changes between the (w_a, w_b) at T*/2 and at 2T* (see Method), report "depends on T". Both are findings for D4.

L20:   - **The gains g_a, g_b: prior, noise reading, window (S3, S4).** Each is MEMORY_GAIN Thm 5's per-tensor pooled gain g* = tr P/tr S **for its own prior**, estimated by OH1's ppool estimator run read-only in shadow along the replay (bench/oh1.py md5 7a18b61a, ppool_gain L336–377, ppool_record L387–435), with ν = reading − prior (as oh1.py L499–500; D6's shadow substitutes the priors below, new code, traced at the code audit, since L499–500's prior is OH1's filtered mean, not SOAP's m̂). …

L26: - CE: S-energy share with ηλ̃p̃ > 1 is 2–15% at θ_150, 5–25% at θ_500; gain at (w_a, w_b) 0–5% of arm (a)'s decrease → B or C (60%); same branch at 0.9 (70%). MSE: share 20–60%; gain −10% to +20% → C (55%); ρ_T(η_SOAP, 0.9) > 1 on some tensors (70%); "depends on the gain" (40%), "depends on T" (25%).

L41: Synthetic bench (CE, MSE) first. If branch A or C on a loss, the same one-step on BENCH2's CIFAR-100 and FineWeb-Edu problems once their harness and tuned SOAP exist (BENCH2 rev 2 deliverable 2).

Project state at the same commit, OH1 v4 MSE theory note (scoring of the gain=ppool vs gain=const MSE arms, R-H7 paragraph), one line:

- The result disagrees with its prediction and is not yet validated, so nothing may be BUILT on the MSE gain (R-H7). The remaining arms are signed runs of the same task, not a new method, so R-H7 does not by itself stop them.
