# P7i2-why rev 1.4 — theory extract (for the theory master)
1. u_L(δ) = −(G_{k−L} + δI)⁻¹ḡ by CG on the CE GN operator, δ = τ·λ_max, τ ∈ {1e-4, 1e-6}; no 1e-8 leg. ê(L, τ) by E11 (G_k-norm), ê ≤ the true value.
2. Stop: relative residual ≤ 1e-4; cap 5000 at both τ. Convergence detector: tol/10 re-read (cap 6500) at τ = 1e-6, L = 0 and 10, |Δê| ≤ 0.01.
3. Side of 0.2 at L = 5, 10: both τ legs resolved and on the same side, else unresolved (DERIV keeps L [open]). Cap-set or timed-out legs are unresolved.
4. Recorded, never decides: final residual r and tm5's guide bound |Δê| ≤ ε/(1 − ε), ε ≤ r‖ḡ‖/(2√δ‖u‖_{G_k}).
