# D1 rev 1.1 — theory extract for the tm4 pre-check (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
Contract: `active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md`. Every theory statement D1 relies on, verbatim or as labelled; "new" = no theory statement.
1. O4, DESIGN L102–103 [exact for Φ₁]: "min_η Φ₁(ηu) is attained at η* = −ḡ·u/(uᵀGu), uᵀGu = (1/n)|Ψu|²". Used with three (ḡ, G) pairs: (m^Mu, G_B), (m^Mu, G_D), (g_D, G_D).
2. G for CE, DESIGN L78: "G = ΨᵀH_ℓΨ/n ... [truncation: the loss expanded to order 2 in the output change]".
3. E11 items 1–2, ESTIMATORS L138–140 [exact for Φ₁, R dropped]: "ê := [Φ₁(η*u) − Φ₁(d)]/(−Φ₁(d)) = 1 − cos²_G(u, d)", d = d_GN = −G⁺ḡ; hypotheses (H1) ḡ ∈ range(G), (H2) ḡ ≠ 0, (H3) uᵀGu > 0 (L134–136).
4. E11 item 4, L142–143: an inexact reference u₀ gives ê_c ≤ ê, "errs toward accepting the direction". D1 reads ĉ² = 1 − ê_c with d_ref = CG on G_D, so each ĉ² overstates cos²_G; Q = ĉ²(Muon)/ĉ²(SOAP) has a bias of unknown sign (ê − ê_c = δ₀(1 − ê)/(D − δ₀), δ₀ not printed).
5. E9, ESTIMATORS L80: CG's right-hand side is projected onto range(G) (H1). (H1) holds exactly for g_D on CE (per-point g sums to 0 over classes, so it lies in range(H_ℓ)); the projection is a numerical safeguard. The m^Mu pairs need only (H3), checked.
6. E10 L90 and BEST_STEP L9, L19: the cap is the edge of R. ρ̂₃₂(u) is a labelled root-test estimate (finite K), never "inside R". CHARTER L390 (divergence classes) and L401 (rough R suffices).
7. BEST_STEP §8 L191: nothing about the end loss. D1's readings are one-step only.
8. Stand-in [new label, not theory]: m^Mu = Muon's memory, i.e. Muon-group Nesterov input g.lerp(buf, 0.95) after buf.lerp_(g, 0.05) (muon.py L36–37) ⊕ aux Adam exp_avg/(1 − 0.8^t), the step-(k+1) input: the saved state holds buf after step k, and g = batch k+1's gradient, t = k+1. A fixed-β estimate standing in for Theorem 10's conditional-mean ḡ (BEST_STEP L153–157). It is not the theory's prior, and no gain target is read.
9. Stand-in: η*_D and d_ref use set D (1024 sequences) as the full data [stand-in for the full-data Φ₁; sampling SE from quarters].
10. Polar map: **new / no statement** (DSCOUT L27). Nothing predicts Muon's ĉ². D1 only measures it.
11. Rules that read theory quantities: rule (1) reads R(η) built from O4's η* (item 1) against the real-loss s_A, with branch precedence ending "otherwise (u)". Rule (2) reads Q = ĉ²(Muon)/ĉ²(SOAP) from item 4, counted only at residual ≤ 0.1 and a 250→1000 Φ₁ spread ≤ 10% (a spread, not a bound), ending "otherwise (u2)".
12. Delta-method SEs: standard statistics, not a theory statement.
CHANGES (rev 1.1, WORDING): items 4, 5, 8 per tm4's pre-check.
