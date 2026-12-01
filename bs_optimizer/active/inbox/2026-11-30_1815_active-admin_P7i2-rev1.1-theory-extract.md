# P7i2-why rev 1.1 — theory extract (for the theory master)
1. Valuation by E11: u_L = −G_{k−L}⁺ḡ exists for any RHS; ê(L) = 1 − cos²_{G_k}(u_L, d) prices the dropped part as operator error (G_k-norm). No separate information term.
2. Operator: CE GN G = ΨᵀH_ℓΨ/n (a1late.py L256–261 → stepgap.Gv L73–87); damped LSQR on H_ℓ^{1/2}Ψ_D (keeps logit-shift components), or MINRES-QLP on G.
3. Spectral cut [truncation: τ]: τ ∈ {1e-4, 1e-6 (primary), 1e-8}·λ_max(G_{k−L}); f(τ) = ‖P_{σ<τ}b‖/‖b‖; decision quantity ê(L) of u_L(τ); plateau rule diagnostic only.
4. Classes: (a) 6→50 projection rounds lower f by ≥ 2×; (b) f stable in τ within 1.25×; near-null f rises as τ shrinks. Constants disclosed.
5. (o) excluded by the code path (cg_r5 calls no rho_of). Any r(L) comparison by E12, paired per sequence on F, L = 0 control.
6. Labels: 1 seed, k = 500, CE, ḡ fixed on set D, preliminary; not a closure of D5.
