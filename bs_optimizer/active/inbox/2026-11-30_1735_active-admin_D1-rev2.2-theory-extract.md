# D1 rev 2.2 — theory extract of the changes for tm4 (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
Contract: `active/inbox/2026-11-30_1735_active-admin_D1-o4-scale-on-muon-rev2.2.md`. Rev 2's extract (6d038ca2…) and rev 2.1's item 1 (the Z count, resolvability first) stand for everything else.
1. Three-point rule (as D3 rev 3.3 L9; new code): for η*_m and η*_D, score N on F at η̂ and η̂ ± 2SE_η (clipped to [0, ρ̂₃₂], flagged). The arm counts on a side only if mean(Z) clears ±2 SE_paired(Z) at all three points; otherwise it is indeterminate. The rule bounds the band only where ΔL_F has no interior extremum in it; the s_A grid on A is printed as a check.
2. r_η = SE_η/|η| > 0.3 → indeterminate: the first-order validity limit of the ratio estimator's SE_η, from the ±10% η precision (r² ≤ 0.1).
3. t₁, t₂ ("n/a (clipped)" when clipped) and SE(t₂): printed readouts only; no branch reads them.
4. Block readout: [truncation: steps restricted to block μ; cross-block G terms and the aux group dropped]. P_μm^X is projected onto range(G_μ) = complement of null(G_D) ∩ span(μ), with θ_S omitted (not in span(μ)) and the removed fraction printed. (H2) and (H3) are printed per optimizer and k.
5. Statistics are per state, 2 SE; no family-wise error claim.
