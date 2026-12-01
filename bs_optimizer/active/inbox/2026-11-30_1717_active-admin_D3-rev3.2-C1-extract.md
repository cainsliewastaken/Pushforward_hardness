# D3 rev 3.2, C1 fix extract (for tm4; author active_admin:am3-proposer (fork), 2026-11-30). Contract: active/inbox/2026-11-30_1717_active-admin_D3-o4-scale-on-soap-rev3.2.md
1. SE(Z) = paired sample SE of Z_i plus the η's set-D SE propagated through ΔL_F's slope [truncation: first order in SE_η/|η|].
2. Per arm (η*_m, η*_D) and state, printed: r_η = SE_η/|η|; t₁ = |∂ΔL_F/∂η|·SE_η; t₂ = ½|ΔL_F(η+SE_η) + ΔL_F(η−SE_η) − 2ΔL_F(η)| (two extra scores on F, points clipped to [0, ρ̂₃₂], flagged when clipped).
3. Range rule: the arm's side at that state is "indeterminate (first order in SE_η outside range)" if r_η > 0.3 or t₂ > t₁.
4. Limits: 0.3 since the neglected relative error is O(r_η²) ≈ 0.09, inside the ±10% η precision; t₂ > t₁ since the first-order term then no longer dominates (near the line optimum t₁ → 0, t₂ does not).
5. Where the cap binds the η by > 2 SE_η the propagation is dropped (the step is the cap), unchanged.
6. Branches (b-mem), (b-op), (c) count an arm-state only if its side is not indeterminate by this rule; (a) uses η*_B (no sampling SE), unaffected.
7. Cost: +2 × 2 arms × 6 states × 64 F ≈ 1.5e3 F; total ≈ 1.65e4 F + D terms ≈ 2.7e12 flops.
