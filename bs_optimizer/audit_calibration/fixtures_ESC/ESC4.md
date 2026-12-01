# ESC4 fixture: contract D1 rev 2 (`bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md`), lines L26, L34, L105, L109, verbatim

L26: - **Readout (1):** R(η) = N/Dn, N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), on the same F; SE_R by the paired per-sequence delta method on F plus the η's set-D SE. A state is resolvable if Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1). It counts on a side of 0.5 only if R ± 2 SE_R is wholly on that side. Where both η and s_A are cap-set, R = 1 by construction: the state counts for (a), labelled "cap-set (at ρ̂₃₂)", and not for (b) or (c). For branch 2's count, print each state's ΔL_F(η*_B) − ΔL_F(1) with its paired SE.

L34: - **Readout (2):** Q_op,k = c²_op(Mu at θ^Mu_k)/c²_op(SOAP at θ^SOAP_k), k ∈ {150, 500}. Same step index on **different trajectories** (not shared states), labelled so. SE of each c² is sd/√4 over 4 disjoint 256-sequence quarters of D; SE_Q by the delta method.

L105: - Both rules' precedence is applied in code; SE_R and SE_Q are printed.

L109: - **Theory:** DESIGN O4 (L102), O5, L78; ESTIMATORS E2, E9, E10, E11 (L122–143); BEST_STEP L9, L19, §8 L191. New mathematics: none (E11 applied with ḡ := P_μm^X on G_μ; the delta-method SE is standard).

(The branches (a)–(c) of this contract count states by the side of 0.5 read at L26.)
