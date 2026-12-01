# S5COMMON rev 1: theory extract (statements read)
Pair criterion (DERIV S4): i ranks above j per flop iff U_ij = C_jΔ₁(d_i) − C_iΔ₁(d_j) ≥ 0, with D̄ cancelling [exact at order 1, kernel at θ].
Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) per sequence on F (seed 31021), with d fixed independently of F; U is linear in the readings.
SE: E12 (b) two-term, B = 8 batches crossed with |F| = 1024, batch term 7 dof; settled at |U| > 2 SE (E12 (e) convention; 15 pairs per state, ties expected).
Estimation sets are disjoint from F and from the scored batches: ρ̂ pool (seed 31003; rough R, cap-set steps "may have left R"), set D (seed 31001; D4 x, Π, c*), D4 Σ̂ from batches 41008–41063 (55 dof).
D6 priors: m̂_{k−1} = exp_avg after step k−1 ÷ (1 − β₁^{state["step"]}), rotated into Q_k; plus G̃d_{k−1} with G̃ from the λ state before batch k. Gains are the ppool shadow's g_a, g_b (stand-ins).
Cap-set states: U is also computed on the per-sequence real-loss decreases (W17). MSE is held (R-H7). Run-level claims: none (L191).
Costs C_i: FL1-convention step counts, tagged count or [model]; S1's exact counts replace them.
