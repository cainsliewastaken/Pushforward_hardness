# P7i2-why rev 1.2 — theory extract (for the theory master)
1. Valuation by E11: ê(L) = 1 − cos²_{G_k}(u_L, d), d the L = 0 solve to 0.05 residual, so ê ≤ true value (E11 item 4); no separate information term.
2. Solver: δ = τ·λ_max(G_{k−L}) (G-eigenvalue units); u_L(δ) = −(G_{k−L} + δI)⁻¹ḡ by CG on the SPD CE GN operator (Av "G", ΨᵀH_ℓΨ/n), ḡ projected (E9).
3. f_δ = ‖δ(G_{k−L} + δI)⁻¹ḡ‖/‖ḡ‖ [truncation: δ]; τ ∈ {1e-4, 1e-6 primary} at all L, 1e-8 at L = 0, 10 (cap 5000).
4. Per (L, τ): iterations, residual, stop logged; cap-set values unresolved; ê side of 0.2 counts only if equal at every τ; ê(0, τ) printed.
5. ḡ = m-T/m-K memory direction chosen on A (a1late.py L1112–1116), in range(G_k) only after E9; G on set D, scoring on F; any r(L) comparison by E12.
6. Labels: 1 seed, k = 500, CE, preliminary; not a closure of D5.
