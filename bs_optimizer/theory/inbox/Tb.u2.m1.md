# Tb.u2.m1: what has to be stable in the CG count for a restricted-ray fraction to be readable

Drafted by the theory expert's dispatcher fork (job 20261214-063403_Tb.u2.m1_draft_c61e). Opened by `bs_optimizer/records/scores/tb_u2_ce64.json`, prediction P3. Decided by derivation and saved output: no run, no code. Muon is a reference point; no ranking. HEAD 0afcce24.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

## Restatement
Goal: the highest accuracy per flop, no bar. Tb's fraction is dec_F(d_x at its line optimum) / dec_F(r_x^(k) at its line optimum), r_x^(k) the k-th CG iterate on the block of group x. Tb.u2's row C3 judged convergence by the order-1 decrease Δ_k and, at N = 64, read "decision (i), k = 500". This task asks which quantity has to be stable in k for the fraction to be readable, and whether C3's 20 % rule establishes it.

## Decision (R-H00)
Next decision: whether C3's outcome (i) is carried into a revision of Tb (more CG iterations for the CE ray fractions), or not.
Precision: yes or no; no new number is measured.
Effort: small (derivation and a lookup).
Result: **not carried.** The 20 % rule on Δ_k does not establish that the fraction is readable, and no decision of Tb reads the CE fraction any more. No Tb revision, no run.

## Needed? (R-H0a–c)
R-H0a theory: partly. A CG iterate is defined by its operator, right-hand side and count (bs_optimizer/theory/THEORY.md:224), and a capped step's scale is the edge of R along the direction (bs_optimizer/theory/THEORY.md:798). No statement gives the real-loss decrease of an iterate as a function of k; what Δ_k does control is derived below.
R-H0b knowledge: partly. The full-size CE rays are unconverged and cap-set at both states (bs_optimizer/knowledge/facts/DF70.md:28). No fact reads a ray's line-optimum decrease at two counts.
R-H0c closed: not_tried. No closed direction asks it.

## The premise (R-H0p)
The question presumes a fraction still to be read. Tb is done at (c) on both losses (bs_optimizer/closed/SUMMARY.md:28). On CE, outcome (a) needs a share of at least 0.5 at both states and the fraction (bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md:12); the share at state 150 is not placed (DF70), so (c) holds whatever the fraction is. C3 was also read at N = 64, while Tb's rays are at N = 1024.

## Derivation
Symbols: G the block operator, b = −g_{D,x}, u_k the k-th CG iterate from 0 on Gu = b, Δ_k = ½u_kᵀGu_k, k < K. Items 1–3 are [exact, exact arithmetic] for Φ₁ (order 1, R dropped, kernel at θ: a stand-in).

**1. What Δ_k says about the iterates.** u_k lies in the K-th Krylov space and b − Gu_K is orthogonal to it, so u_KᵀGu_k = bᵀu_k = u_kᵀGu_k. Hence
‖u_K − u_k‖²_G = 2(Δ_K − Δ_k) and cos²_G(u_k, u_K) = Δ_k/Δ_K.
By Theorem 2.5, at each one's own order-1 scale u_k keeps the fraction Δ_k/Δ_K of u_K's order-1 decrease. So "Δ_500 within 20 % of Δ_1000" is exactly cos²_G(u_500, u_1000) ≥ 0.8. It compares two saved iterates. It bounds neither u_1000 against the limit nor Δ_∞: Δ_k does not decrease, no rate is derived, and Tb.u2's bound B (116 nats) is far above the values read.

**2. What the fraction reads.** The line rule takes the best point on A over (0, 0.999 ρ̂₃₂(u)]·u and scores it on F. ρ̂ is homogeneous in the length of u, so this depends on u only through its direction **[truncation: 25-point grid; finite-order root test]**. The quantity that has to be stable in k is therefore D(k), the real-loss decrease on F of u_k at its own capped line optimum, to the precision the fraction's use asks. The direction itself need not be stable.

**3. Why Δ_k does not give D(k).** At a cap η_c < 1 the order-1 decrease along u_k is Δ_k η_c(2 − η_c) (from bᵀu_k = u_kᵀGu_k). The factor η_c comes from ρ(u_k), which is set by how fast u_k moves the sources, not by its G-norm. A component along a small eigenvalue λ costs λ per unit of squared length in the G-norm (Theorem 2.3): it can change u_k's Euclidean length and source rates, and so η_c, while leaving cos²_G near 1. No statement bounds |D(k) − D(K)| by Δ_K − Δ_k.

**4. The saved output is in this case.** At N = 1024, k = 250, both CE states, all four rays are cap-set, with line optima at 0.077 to 0.23 of the iterate's length (`$SCRATCH/hn_logs/bso_Tb/ce/s150/results.json` md5 03f44fd9, `s500/results.json` md5 afd2ca76, `fractions.*.s_line_r`). So D is set by the edge estimate along u_k. From k = 64 to 250 the iterates' norms grow 3 to 4 times. At N = 64 θ_min still falls about 4 times from k = 500 to 1000 (`$SCRATCH/hn_logs/node/tb_u2_ce64.log` md5 3dbc3164). D(k) at a second count is not saved anywhere, so whether it is stable is **[open]**.

**5. A line of Tb's contract that does not carry over.** It says a fraction against the iterate is biased upward because the iterate's order-1 decrease is at most the ray's (bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md:32). That ordering is for Δ at the iterate's own order-1 scale. For D, under a cap set by each direction, no ordering between D(250) and D(∞) is derived. So the CE fractions of DF70 are not upper bounds either; they are fractions against the 250th iterate, capped.

## Reading rule
- Tb.u2's C3 stands as a statement about Δ_k at N = 64 only. Its outcome (i) is not applied to Tb.
- DF70's CE ray fractions stay "not readable" (unconverged, cap-set). No statement of knowledge changes.
- A fraction against a CG iterate is always a number against the object (G, b, k), with k stated (§2.8b). It is a statement about the converged ray only where D(k) and D(2k), paired on the same A, F and cap rule (§8(a)), agree to the stated precision, and that agreement is still a truncation, not a bound.
- Revive: a design contract (or a revision of Tb) reads a fraction whose denominator is a CG ray's real-loss decrease as a statement about the converged ray. It then measures D(k) and D(2k) as above and prints both cap flags. Tb.m1 reads fractions against the 250th iterate on squared error and labels them so; this task changes none of its rows.

## Theory lines to merge into §2.8b (at signing)
Item 4: for k < K, ‖u_K − u_k‖²_{G_O} = 2(Δ_K − Δ_k) and cos²_{G_O}(u_k, u_K) = Δ_k/Δ_K [exact, exact arithmetic]; so agreement of Δ at two counts is agreement in the G_O metric only, and gives neither the radius along the iterate nor its real-loss decrease at a capped line optimum.

## Done means
This note is signed, the §2.8b item is merged, and Tb.u2.m1 closes from the saved output. No run, no code.

## Lookups
Theory relied on: Theorem 2.3, Theorem 2.5, Theorem 6.1, §2.8b, §8(a). Items 1 and 3 are proved here. Facts: DF70, DF28 (1 seed, preliminary). Saved output: the three files named in item 4. Tried before: none. Movement: one new identity and a correction of a bias direction; no repeat of a failed attempt.
