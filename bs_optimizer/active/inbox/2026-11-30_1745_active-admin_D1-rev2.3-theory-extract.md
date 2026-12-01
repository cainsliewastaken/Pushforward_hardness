# D1 rev 2.3 — theory extract of the changes for tm4 (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
Contract: `active/inbox/2026-11-30_1745_active-admin_D1-o4-scale-on-muon-rev2.3.md`. Rev 2.2's extract (cc3aad41…) stands for everything else.
1. "Below 0.5" (S3; new code): all three points η̂, η̂ ± 2SE_η at ≤ −2 SE_paired(Z), **and** either s_A ∉ the band or Z(s_A) (clipped into the band) ≤ −2 SE_paired. Otherwise indeterminate. "Above" unchanged.
2. Why: for a concave ΔL_F the three points bound the band's minimum (enough for "above"); the band's maximum is bounded only with the s_A point.
3. Rule (2) (S4; exact linear statistics): V₂ = c²_Mu − 2c²_SOAP with SE(V₂) = √(SE_Mu² + 4SE_SOAP²), and V_½ = 2c²_Mu − c²_SOAP with SE(V_½) = √(4SE_Mu² + SE_SOAP²). They are read only when c²_SOAP ≥ 2 SE. Then Q ≥ 2 ⟺ V₂ ≥ 0 and Q ≤ 0.5 ⟺ V_½ ≤ 0. No truncation (independent trajectories).
4. Q_op and its delta-method SE_Q: printed readouts only. Q_op is the operator's kept fraction at full information for its own memory, not a per-flop value under noise.
5. Quarter SEs have 3 dof; 2 SE is a convention (t₃ ≈ 86% two-sided).
