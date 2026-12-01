# P7i2-why rev 1 — theory extract (for the theory master)
1. u_L = −G_{k−L}⁺(Pḡ(θ_k)) exists by CG only under (H1) (E11); CG's residual floor is the non-range part (E9/E11).
2. (o) excluded by code path: cg_r5 (a1late.py L1251–1296) calls no rho_of; NaN ρ̂₃₂ only on finished capped iterates.
3. Dropped fraction f_L = ‖res_LSQR‖/‖Pḡ‖, min-norm least squares on Ψ_D(θ_{k−L}) [truncation: finite iterations, stop rule stated].
4. (a) symmetry leftovers: f_L falls ≥ 2× from 6 to 50 projection rounds and ends < 0.05; (b) genuine null: flat (×1.25) and > 0.05.
5. Deterministic at fixed states (no sampling SE); any later r(L) comparison by E12, paired per sequence on F, L = 0 control.
6. Labels: 1 seed, 1 state (k = 500), CE, preliminary.
