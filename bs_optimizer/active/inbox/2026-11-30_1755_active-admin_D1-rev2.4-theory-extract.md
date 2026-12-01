# D1 rev 2.4 — extract of the change for tm4 (AUTHOR active_admin:am3-proposer (fork), 2026-11-30); contract `active/inbox/2026-11-30_1755_active-admin_D1-o4-scale-on-muon-rev2.4.md`; rev 2.3's extract (f5c7595b…) stands otherwise.
1. "Below 0.5" (five-point rule; new code): with a, b, c = η̂ − 2SE_η, η̂, η̂ + 2SE_η, Z(a), Z(b), Z(c), 2Z(b) − Z(a) and 2Z(b) − Z(c) must all have mean ≤ −2 SE_paired. With clipped spacings h₁, h₂ the weights become h₁/h₂ and h₂/h₁. Otherwise indeterminate; s_A is not used.
2. Hypothesis: ΔL_F is concave or monotone on the band. Under concavity, max ≤ max(Z(b), 2Z(b) − Z(c), 2Z(b) − Z(a)) [exact]; under monotonicity the max is an endpoint. "Above" (three-point minimum) is unchanged.
3. Exact paired SEs of linear combinations on F, no propagation. The rule is exact for linear ΔL_F and conservative under curvature. tm4's toy (tent.py b5e6e706…) gives 0 violations in 200,000.
4. Rule (2): rev 2.3's V₂ and V_½ are unchanged.
