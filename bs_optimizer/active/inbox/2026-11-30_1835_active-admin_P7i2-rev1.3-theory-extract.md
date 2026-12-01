# P7i2-why rev 1.3 — theory extract (for the theory master)
1. u_L(δ) = −(G_{k−L} + δI)⁻¹ḡ by CG on the CE GN operator, δ = τ·λ_max (30 power iterations); ê(L, τ) by E11 (G_k-norm), ê ≤ true value.
2. Stop: relative residual ≤ tol = 1e-4; caps 2000 (τ = 1e-4, 1e-6), 10000 (τ = 1e-8); tol/10 check |Δê| ≤ 0.01 at τ = 1e-6, L = 0, 10.
3. τ per L: L = 5, 30 {1e-4, 1e-6}; L = 0, 10 add 1e-8. Side of 0.2 decided on {1e-4, 1e-6} only, both resolved and the same side, else unresolved.
4. The 1e-8 leg only classifies the solver (near-null against (b)); a cap-set 1e-8 leg never voids the decision.
5. If ê(L) is unresolved, DERIV keeps refresh L [open]. Labels: 1 seed, k = 500, CE, preliminary; not a closure of D5.
