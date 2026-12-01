# D3 rev 3.1 theory extract (for tm4's pre-check; author active_admin:am3-proposer (fork), 2026-11-30)
Contract: active/inbox/2026-11-30_1705_active-admin_D3-o4-scale-on-soap-rev3.1.md. Verbatim statements the count and readouts rest on:
1. Objects: η*_B = −m·u/(uᵀG_B u) [estimate: batch of step k]; η*_m = −m·u/(uᵀG_D u) [mixed]; η*_D = −g_D·u/(uᵀG_D u) [set-D Φ₁ reference, a stand-in] — DESIGN O4 (L102–103), exact for Φ₁, R dropped; G with H_ℓ [truncation: CE G to order 2 in the loss, DESIGN L78]; new code bench/d3_scale.py.
2. Readout (labelled, not used for the count): R(η) = N/Dn, N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1) on the same F; SE_R by the paired delta method "[truncation: first order in SE_Dn/Dn]", printed only.
3. Count statistic: Z_i = N_i − 0.5·Dn_i over F's 2048 sequences (paired per-sequence terms); SE(Z) the paired sample SE, plus the η's set-D SE propagated through ΔL_F's slope.
4. Resolvable: Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1). For a resolvable state (Dn > 0), R > 0.5 ⟺ mean(Z) > 0 (algebra; no new mathematics).
5. Side: counts above 0.5 if mean(Z) ≥ 2 SE(Z); below if mean(Z) ≤ −2 SE(Z); else indeterminate.
6. Cap-set, per arm: an arm's R at a state is cap-set when that arm's η and s_A are both cap-set at ρ̂₃₂ (labelled estimate of the edge of R); counts for (a) labelled "cap-set (at ρ̂₃₂)" (CHARTER L395); not counted for (b-mem), (b-op), (c).
7. Diagnostic = a quantity computed at θ (ρ̂₃₂, rho_of, uᵀG_B u, uᵀG_D u, the η's): non-finite → code defect, INVESTIGATE; a loss at θ + ηu non-finite → class (i) "left R or unclassified" (E10 item 5). Never "inside R".
8. Thresholds 0.5 (factor 2 in R), 2 SE, 1e-4, ρ̂₃₂/2, 5 of 6: disclosed thresholds of an interim one-seed test (R-H6).
