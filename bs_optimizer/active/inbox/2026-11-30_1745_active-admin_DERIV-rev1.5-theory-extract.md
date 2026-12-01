# DERIV rev 1.5: theory extract for tm5 (changed statements only; rest as rev 1.4)
D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}] is common only at the same θ_t and 𝓘_{t−1}; its absolute value is [open], with no estimator. On squared error it equals Prop. 1.4's ½ΣEe_k²; on CE there is no per-mode form (L189).
Ranking: (D̄−e_i)/C_i ≥ (D̄−e_j)/C_j ⇔ D̄(C_j−C_i) ≥ e_iC_j − e_jC_i. Equal cost: compare e only [exact]. Dominance (e_i ≤ e_j, C_i ≤ C_j): i first [exact]. Otherwise (C_j > C_i): i first iff D̄ ≥ D*_ij = (e_iC_j − e_jC_i)/(C_j − C_i). Settled if D*_ij ≤ 0, or if the one-sided bound D̄ ≥ Δ₁(d_k) = −Φ₁(d_k) (linear in x, unbiased, per-sequence SE) exceeds D*_ij at 2 SE. Else the pair is [open].
Continuous-choice stationarity needs the level D/C; its absolute value is [open]. It is used only to order nearby choices, decided pairwise.
S5 tie threshold: the error of predicted vs measured paired differences of decrease on one reference set; D̄ and ½tr(G⁺Σ_D) cancel.
