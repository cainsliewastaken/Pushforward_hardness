# Tb.u2: why do Tb's block-restricted order-1 rays converge by 250 iterations on MSE and not on CE?

Drafted by the theory expert (job 20261214-022400_Tb.u2_draft_5387). Opened by `bs_optimizer/records/facts/tb_smoke_mse.json`, difference 2. Unaudited.
HEAD: d106372.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state: a stand-in. Nothing is a statement about the best step, R or training.

## Restatement
Goal: the highest accuracy per flop, no bar. Tb reads Muon's step against block-restricted order-1 rays r_x = −(G_D)_xx⁺g_{D,x}. On CE those rays were unconverged at 250 CG iterations and on MSE converged (DF28, DF65). This task tests the cause; Tb's full stages only label it.

## Decision (R-H00)
Next decision: how Tb's full-size ray fractions on CE are read: (i) raise the CG iteration count in a revision of Tb, or (ii) remove the restricted-ray fraction from Tb's outcome (a), because more iterations cannot deliver it (a structural revision, taken together with Tb's gap G1).
Precision: the CE/MSE spectrum ratio ρ₅₀ (below) to a factor of 3 around the thresholds 1/10 and 1/3; the order-1 decrease change to the contract's 20 %.
Effort: small (one script of about 80 lines that reuses `stepgap.Gv` and saved states; four GPU runs on the login node, no replay, no new states).
Stop condition: the two rows C1 and C2 below read at N = 64 and N = 1024; no third size, no preconditioner trial.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theory gives (below) the CG iterate's decrease as a quadrature over Ritz values, the bound of the CE decrease, and that g lies in range(G) (Lemma 4.11, `theory/THEORY.md` L415), so the null space is not the cause. It does not give how g's energy is spread over the restricted operator's eigenvalues at a state: that is computed.
R-H0b knowledge: partly. DF28 (`knowledge/facts/DF28.md` L11) and DF65 (`knowledge/facts/DF65.md` L11) have residuals, decreases at 64 and 250 and iterate norms, smoke size, state 150, 1 seed. No Ritz values or CG coefficients were saved. DF41 uses Lanczos for drift, not for this spectrum.
R-H0b products: θ_150 of each loss reused (`bso_Tb/smoke_{ce,mse}/replay/tensors/theta_150.pt`, md5 from the replay manifest); sets D seed 31001 drawn TF32 off as Tb draws them (reused seeds); CG coefficients made, because they were not saved. Tb's planned full runs (`bso_Tb/ce/`, `mse/`) compute the same rays at N = 1024 but save no coefficients and have not run.
R-H0c closed: not_tried. No entry of closed/ or the hold list asks why a CG solve converges on one loss and not the other.
So the task is: a computation, at saved states, of the quadrature the theory defines.

## What theory gives
1. [exact, exact arithmetic] CG from 0 on Gu = −g after k iterations has Φ₁ decrease Δ_k = ½ Σ_{j≤k} α_j|r_{j−1}|². With the Lanczos matrix T_k built from the CG coefficients (diagonal 1/α_j + β_{j−1}/α_{j−1}, off-diagonal √β_j/α_j), Δ_k = ½|g|² Σ_j w_j/θ_j, θ_j the Ritz values of T_k, w_j the squared first components of its eigenvectors. So "which eigenvalues carry the decrease" is read from the solve itself, at no extra matrix product. In floating point without reorthogonalisation it is a quadrature approximation **[truncation: Krylov degree k]**.
2. [exact] With A = H^{1/2}Ψ/√n and b = H^{+1/2}r/√n (r the output gradient, in range(H)): g^⊤G⁺g = |Π_A b|² ≤ |b|². For softmax and label y, r^⊤H⁺r = 1/p_y − 1. So on CE ½g^⊤G⁺g ≤ B := ½·mean over positions of (1/p_y − 1), also for each block restriction; on squared error the same bound is the loss itself. The CE bound is not tied to the loss and is large where p_y is small.
3. Theorem 2.3 (L153): a component of the ray along a small eigenvalue λ costs λ per unit of squared length, so it can be long and still carry decrease; CG reaches such components last.

The hypothesis under test (gap G2, "near-null tail"): on CE a large part of Δ sits at Ritz values far below θ_max, further down than on MSE. A second, separable question: is that because of CE's output Hessian H (its eigenvalues are small where p is near 0 or 1), or because of the network state (Ψ)?

## Already answered from the logs (no run)
- Not the arithmetic of the solve: the true residual equals the recursive one to the 3 printed digits at 64 and 250 on both losses (`bso_Tb/smoke_{ce,mse}/s150.log`, RAY lines; float64, TF32 off), the operator is symmetric to 6e-16, and CG did not stop early.
- On CE, Δ_250 = 6.45 (μ) and 6.72 (a) nats while the loss on D is 2.830 (results.json `theta.L.D`). CE loss is ≥ 0, so no step lowers it by that much: these rays are far outside where Φ₁ is the loss (ρ̂₃₂ 0.022 and 0.045, DF28). On MSE Δ_250 = 7.1 and 4.7 against a loss of 10.98.

## Method
`bench/tb_u2_ritz.py`, new. State θ_150 (replay tensors, md5 checked against the replay manifest), D = `ys.draw(YN, seed 31001)`, TF32 off, float64; groups by `bso.muon_split`. For x in {μ, a}: the CG of `stepgap.cg` (`bench/stepgap.py` L94) with the block mask of `tb_split.py`'s `restricted`, the same recursion, saving α_j, β_j, |r_j| and Δ_k. Two operators on the CE state:
- arm `H`: the Gauss–Newton product as in `stepgap.Gv` (L73);
- arm `Hc`: the same with H replaced by the centring matrix I − 11^⊤/V over the V outputs (no p-weighting; the right-hand side g_D unchanged). It is a diagnostic operator, never a step.
MSE state: arm `H` only (H = I).
Output per (loss, x, arm, N): Δ_k at k = 32, 64, 128, 250, 500, 1000 (where run); θ_max, θ_min; ρ₅₀ := θ₅₀/θ_max, θ₅₀ the Ritz value at which Δ_k summed from θ_max downward reaches Δ_k/2, at the last k; B (CE) and Δ_k/B.
Checks, before anything is read: (i) Δ_k from T_k's quadrature equals Δ_k from the α sum to 1e-6 relative; (ii) at N = 64, Δ_64 and Δ_250 of arm `H` equal the smoke logs' `dec1` to 1e-3 relative. A failure is a code fault.
N = 64 (the observed facts' size) runs to k = 1000; N = 1024 (Tb's full size) to k = 250.

## Reading rule
The thresholds are reading conventions, not theory. Both groups must agree, else "mixed".
- C1, tail: q := ρ₅₀(CE, H)/ρ₅₀(MSE) at the same N and k = 250. q ≤ 1/10: the tail reading is supported. q ≥ 1/3: rejected. Between: undecided. Where CE is unconverged its ρ₅₀ is biased upward, so q is biased toward rejection.
- C2, weighting: h := ρ₅₀(CE, Hc)/ρ₅₀(CE, H). h ≥ 10 and `Hc` converged (Δ change 64→250 ≤ 20 %): CE's output weighting H is the cause. h ≤ 3 and `Hc` unconverged: not H; the CE state's Ψ. Otherwise mixed.
- C3, what Tb does: at N = 64, |Δ_1000 − Δ_500|/Δ_1000 ≤ 20 % on CE: decision (i), with the smallest saved k whose Δ is within 20 % of Δ_1000. Above 20 %: decision (ii). If the two groups differ ("mixed"), each group's fraction follows its own row. Whether Δ_250 exceeds the loss on D is printed as a label (`over_loss_<x>_<N>`) and enters no rule: Tb's fraction is a ratio of real-loss decreases on F, each ray at its own line optimum (`bench/tb_split.py` L31, L472-L515; DF28), so the ray's order-1 Δ at s = 1 does not enter it.
Labels: 1 seed, one state per loss (150), preliminary; block-restricted order-1 stand-ins. The MSE and CE states belong to different trajectories, so C1 compares (loss, trajectory) pairs; only C2 isolates one factor.

## Predictions (before the run)
Basis: the DF28 and DF65 readings (decrease still growing by half between 64 and 250 on CE, by 8 % on MSE) and item 1; the location of the CE mass is not derived. C2 is a guess with a mechanism, not a theory result.
- P1 (75 %): q ≤ 0.1 at N = 64, both groups.
- P2 (55 %): h ≥ 10 and `Hc` converged.
- P3 (55 %): CE Δ still changes by more than 20 % from 500 to 1000 iterations at N = 64 in both groups, so decision (ii).
- P4 (exact up to rounding): check (i) holds.

PREDICT: tb_u2_read | q_mu_64 | 0.001 0.1 | Tb.u2 P1
PREDICT: tb_u2_read | q_a_64 | 0.001 0.1 | Tb.u2 P1
PREDICT: tb_u2_read | h_mu_64 | 10 10000 | Tb.u2 P2
PREDICT: tb_u2_read | h_a_64 | 10 10000 | Tb.u2 P2

## Done means
`tb_u2_ritz.py read` prints the checks, then `q_<x>_<N>`, `h_<x>_<N>`, `chg_<x>_<N>` (the C3 change), `over_loss_<x>_<N>` (label), B and the outcome of C1, C2, C3; the result is scored and submitted as a fact.

## Run and cost
Login GPU, lane 0, no allocation, no replay. Per CG iteration about 4F on D (§5.11b row 2). N = 1024: 3.6e12 per solve (Tb's own estimate), 6 solves ≈ 2.2e13; N = 64 to k = 1000: ≈ 9e11 per solve, 6 solves ≈ 5.4e12; total ≈ 2.7e13 flops. Times are estimated from the smoke's RAY seconds (16–45 s per 250 iterations at N = 64).
Code: `bench/tb_u2_ritz.py` and a wrapper `bench/run_tbu2.sh` (on `wrap_common.sh`; YLOSS, YN, YCGIT, YOUT; the replay directory and its results.json md5 pinned: CE 8e64ebbcf47c9873323653e925ee56e5, MSE 9e87595fd3b14da50fba4a5d739c02d8). Code role checks the CG loop against `stepgap.cg` and the T_k formulas (R-H1b). `tb_split.py` and `stepgap.py` are not edited.

## Lookups
Theory relied on: Theorem 2.3, Lemma 4.11 (hypotheses hold: finite logits, gradient and operator on the same D); items 1–2 above are stated and proved here (standard CG–Lanczos identity; a projection bound). Facts: DF28, DF65 (smoke, 1 seed, preliminary); DF27 (other solves that did not converge, lagged operator; not this question). Assets reused: the Tb smoke replays.
Tried before: none. Different: the spectrum of this solve, and one factor test on H. Why it can change the answer: it decides between more iterations and dropping the fraction.
Movement history: new task from fact difference 2; no stuck loop.
