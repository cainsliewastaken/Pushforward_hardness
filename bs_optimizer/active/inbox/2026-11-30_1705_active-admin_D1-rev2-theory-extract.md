# D1 rev 2 — theory extract for the tm4 pre-check (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
Contract: `active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md`. Every theory statement D1 relies on; "new" = no theory statement.
1. O4, DESIGN L102–103 [exact for Φ₁]: "min_η Φ₁(ηu) is attained at η* = −ḡ·u/(uᵀGu)". Pairs used: (m^Mu, G_B), (m^Mu, G_D), (g_D, G_D). Unit: u = d_k, s = 1 is Muon's step.
2. G for CE, DESIGN L78: "G = ΨᵀH_ℓΨ/n ... [truncation: the loss expanded to order 2 in the output change]". G_μ = P_μG_DP_μ is the block restriction (new code; Tb's mask, tb_split.py 196477a5…).
3. E11 items 1–2, ESTIMATORS L138–140 [exact for Φ₁, R dropped]: ê = 1 − cos²_G(u, d), d = −G⁺ḡ, under (H1)–(H3) (L134–136). It is applied with ḡ := P_μm^X on G_μ, giving c²_op(X) = cos²_{G_μ}(P_μu_X, d_m^X), d_m^X = −G_μ⁺P_μm^X (new code). This is the fraction of the order-1 decrease available from X's own memory that X's direction keeps.
4. Q_op = c²_op(Mu)/c²_op(SOAP) at k ∈ {150, 500}, on different trajectories (new readout). Record only: cos²_{G_D}(u, −G_D⁺m^Mu) and cos²_{G_D}(u, −G_D⁺g_D).
5. E11 item 4, L142–143: an inexact solve gives ĉ² = c²·D/(D − δ₀) ≥ c². Q's multiplicative bias is (1 − f_SOAP)/(1 − f_Mu), f = δ₀/D. f̂ = [Φ₁(d_250) − Φ₁(d_1000)]/(−Φ₁(d_1000)) is a spread, not a bound; k counts only if f̂ ≤ 0.1 and the residual is ≤ 0.1.
6. E9, L80: the CG right-hand side is projected onto range(G). (H1) holds exactly for g_D on CE (range(H_ℓ)); for m^X it holds after the projection, and the projected norm is printed. (H3) uᵀGu > 0 is checked.
7. E10 L90, BEST_STEP L9, L19: the cap is the edge of R. ρ̂₃₂ is a labelled estimate, never "inside R" (CHARTER L390, L401).
8. BEST_STEP §8 L191: nothing about the end loss; one-step readings only.
9. Stand-ins [new labels]:
   - m^Mu, the step-(k+1) input: Muon-group g_{k+1}.lerp(buf, 0.95) after buf.lerp_(g_{k+1}, 0.05) (muon.py L35–36) ⊕ aux exp_avg/(1 − 0.8^{k+1}).
   - m^SOAP, SOAP's first moment (F20 `m.pt`). Both are M-a stand-ins for Theorem 10's ḡ (BEST_STEP L153–157), not the theory's prior; no gain target is read.
   - Set D stands for the full data.
10. Polar map: **new / no statement** (DSCOUT L27). Q_op only measures it; (op-Mu) triggers drafting the statement.
11. Rules: rule (1) reads R(η) from item 1 against the real-loss s_A, ending "otherwise (u)"; rule (2) reads Q_op ± 2 SE (items 3–5), ending "otherwise (u2)". The delta-method SE and sd/√4 are standard statistics.
