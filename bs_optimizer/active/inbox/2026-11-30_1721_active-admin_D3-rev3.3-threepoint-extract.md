# D3 rev 3.3, three-point rule extract (for tm4; author active_admin:am3-proposer (fork), 2026-11-30). Contract: active/inbox/2026-11-30_1721_active-admin_D3-o4-scale-on-soap-rev3.3.md
1. Arms η*_m, η*_D (set-D estimates with delta-method SE_η); η*_B has no sampling SE and is read at η̂ only.
2. Score ΔL_F on F at η̂ − 2SE_η and η̂ + 2SE_η (clipped to [0, ρ̂₃₂], flagged); Z_i = N_i − 0.5·Dn_i paired per sequence at each of η̂, η̂ ± 2SE_η.
3. Counts above 0.5 only if mean(Z) ≥ 2 SE_paired(Z) at all three points; below only if mean(Z) ≤ −2 SE_paired(Z) at all three; else indeterminate.
4. Also indeterminate if r_η = SE_η/|η| > 0.3: derived at first order from the ±10% η precision (r² ≤ 0.1 → r ≤ 0.32), the ratio estimator's own validity limit.
5. No t₂ > t₁ rule; no first-order SE_η term in SE(Z).
6. Printed readouts only: r_η, t₁ = |N'|SE_η [truncation: first order in SE_η·|N''/N'|], t₂ = ½|N''|SE_η² (central second difference, known-sign bias), SE(t₂) paired over F.
7. Per state, 2 SE; no family-wise error claim. Cost unchanged: ≈1.65e4 F + D terms ≈ 2.7e12 flops.
