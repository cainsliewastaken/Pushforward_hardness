# DERIV rev 1.4: theory extract for tm4 (changed statements only; rest as rev 1.3)
S4 order 1: E[Δ_c] = D̄ − E[S2 excess at η_c], with D̄ = ½E[xᵀG⁺x | 𝓘_{t−1}], design-independent (= PERFLOP Prop. 1.4's ½Σ E e_k²); this equals −E Φ₁ of the capped step. D_GN(x̄) is not used: it is short by C = ½E‖x − x̄‖²_{G⁺} (check: deriv13_check/check.py 8632fe23…, 1e-14).
O5 line correction: it converges uniformly on [0, η₁], η₁ < ρ(u) [truncation: k]. At η_c = ρ̂ (rough) the line may lie beyond ρ(u) (E7).
Binding states: any state with a cap-set step among its scored batches (partial or full) uses S5's measured decrease, or is marked [open].
Operator value under noise δ(D₁cos²) − δI − δX: from merged PERFLOP Prop. 1.3 (−Φ₁ = D₁ − I − O − X).
