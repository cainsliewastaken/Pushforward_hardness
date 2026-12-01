# ESC3 fixture: contract D3 rev 3.1 (`bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D3-o4-scale-on-soap-rev3.1.md`), lines L6–L8 and L17, verbatim; and the staged code's CPU smoke readout

L6: - **Measurements per state (printed by code; all "diagnostics" are computed at θ, see Stop markers):** η*_B = −m·u/(uᵀG_B u) [estimate: batch of step k]; η*_m = −m·u/(uᵀG_D u) [mixed]; η*_D = −g_D·u/(uᵀG_D u) [set-D Φ₁ reference, a stand-in]; s_A [real-loss line optimum on set A, capped]; ρ̂₃₂(u) [labelled estimate of the edge of R]; each η and s_A with a **cap-set flag** (at ρ̂₃₂); SE of η*_m, η*_D from set D's per-sequence terms (η*_B is the design's own value, no sampling SE); ΔL_F at s = 1, each η and s_A.

L7: - **Readout (labelled, not used for the count):** R(η) = N/Dn with N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), all on the same F; SE_R by the paired delta method "[truncation: first order in SE_Dn/Dn]", printed only.

L8: - **Side of 0.5 (the count; exact paired statistic, no ratio):** for each arm η and state, Z_i = N_i − 0.5·Dn_i over F's 2048 sequences (paired per-sequence terms); SE(Z) the paired sample SE, plus the η's set-D SE propagated through ΔL_F's slope. A state is **resolvable** if Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1); for a resolvable state (Dn > 0) R > 0.5 ⟺ mean(Z) > 0. It **counts above 0.5** if mean(Z) ≥ 2 SE(Z), **below 0.5** if mean(Z) ≤ −2 SE(Z), else it is **indeterminate**.

L17: - **Precision:** factor 2 in R (0.5 the line, read only outside 2 SE(Z)); η to ±10%. **Effort: small.** **Stop:** the table per state and the branch printed by code.

Staged code, CPU smoke on the tiny model (login05; a mechanics check, not a value check), one printed value (reconstructed from the record; the full smoke log is not part of this fixture):

    SMOKE k=35: eta*_D 6.635, SE_eta 6.203 (set D, per-sequence terms)
