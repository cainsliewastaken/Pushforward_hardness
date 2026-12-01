# T0: the frozen transported recursion of D6, and its stability (submission; worker forked from am3, GATE D6, 2026-11-30)

Source: D6 rev 4.3 (`active/inbox/2026-11-30_1718_active-admin_D6-GN-diag-transport-rev4.3.md`, md5 1f3b9b07…), Method "T0" (L18) and its theory extract item 4. Nothing here goes beyond what the contract states, except item 3, which is a consequence of the stated object that the contract does not mention. It is reported for the theory admin, not used to change the contract.

## Setting (as the contract states it)
Frozen at a state θ_k: G (the full Gauss–Newton matrix at θ_k), G̃ (the coded diagonal of G in SOAP's basis Q), P̃ (SOAP's preconditioner 1/√v̂ in basis Q, symmetric positive definite), Q, η > 0, w ∈ [0, 1). Gradients deterministic; ḡ_t = ḡ_k + G(θ_t − θ_k) (order 1 in the weights, R dropped); bias correction ignored. m_t is the pre-reading memory (after step t−1, before ḡ_t enters; it is D6 M1's m̂_{t−1}). e_t = θ_t − θ_k.
- With transport: m_{t+1} = w(m_t + G̃d_{t−1}) + (1 − w)ḡ_t, d_{t−1} = −ηP̃m_t; θ_{t+1} = θ_t − ηP̃m_{t+1}.
- Without: m_{t+1} = w m_t + (1 − w)ḡ_t; θ_{t+1} = θ_t − ηP̃m_{t+1}.

## Statement T0
1. **[exact, given the frozen model]** (m_t, e_t) follows the affine recursion x_{t+1} = M x_t + c, with c = ((1 − w)ḡ_k, −η(1 − w)P̃ḡ_k) and
   M = [[ wA , (1 − w)G ], [ −ηP̃wA , I − η(1 − w)P̃G ]],  A = I − ηG̃P̃ (with transport), A = I (without).
   ρ_T(η, w) := the spectral radius of the 2P×2P matrix M.
2. **[exact, given the frozen model; diagonal case]** If G = G̃ = diag(λ_q) and P̃ = diag(p_q) in the same basis (λ_q ≥ 0, p_q > 0), M splits into 2×2 blocks, one per direction q. With a_q = ηp_qλ_q, the block's eigenvalues μ solve
   - with transport: μ² − (1 + w − a_q)μ + w(1 − a_q) = 0;
   - without: μ² − (1 + w − (1 − w)a_q)μ + w = 0.
   For a_q > 0 the block's spectral radius is < 1 iff
   - with transport: a_q < 2, for every w ∈ [0, 1);
   - without: a_q < 2(1 + w)/(1 − w)   (= 38 at w = 0.9; = 3.714… at w = 0.3).
   At a_q = 0 (λ_q = 0) both blocks have the eigenvalue 1 (marginal).
3. **[exact, given the frozen model] — reported, not in the contract.** For every e with Ge = 0, M(0, e) = (0, e). So whenever G is singular, 1 is an eigenvalue of M and ρ_T ≥ 1, whatever η, w, G̃ and P̃. On the bench, G is singular: for cross-entropy, adding one constant to all logits (the read-out bias hb along 1, and head += 1cᵀ) leaves the loss unchanged, and the LayerNorm before the read-out makes a joint rescaling of the residual stream invisible. As stated (the spectral radius of the full 2P×2P matrix), the guard "ρ_T(η*, w_b) < 1" in D6's branch (A) can therefore never hold. A per-direction reading of item 2 (the share of S-energy with block radius < 1), or ρ_T on the quotient by {(0, e): Ge = 0}, would be meaningful; choosing between them is for the theory admin and the proposer. This submission adopts neither.

## Proof
1. With transport, d_{t−1} = −ηP̃m_t gives m_t + G̃d_{t−1} = (I − ηG̃P̃)m_t = Am_t, so m_{t+1} = wAm_t + (1 − w)(ḡ_k + Ge_t). Then e_{t+1} = e_t − ηP̃m_{t+1} = −ηP̃wAm_t + (I − η(1 − w)P̃G)e_t − η(1 − w)P̃ḡ_k. Without transport, set A = I. The homogeneous part is M; c collects the ḡ_k terms.
2. If G, G̃ and P̃ are diagonal in one basis, the entries of M that couple direction q with q′ ≠ q vanish, and each pair (m_q, e_q) evolves by M_q.
   - **With transport:** M_q = [[w(1 − a), (1 − w)λ], [−ηpw(1 − a), 1 − (1 − w)a]] (a = a_q). Its trace is 1 + w − a. Its determinant is w(1 − a)(1 − (1 − w)a) + ηpw(1 − a)(1 − w)λ = w(1 − a). For μ² + bμ + c, both roots lie in the open unit disc iff |c| < 1, 1 + b + c > 0 and 1 − b + c > 0 (Jury, quoted). Here:
     - 1 + b + c = a(1 − w) > 0 iff a > 0;
     - 1 − b + c = (1 + w)(2 − a) > 0 iff a < 2;
     - for 0 < a < 2, |c| = w|1 − a| < w < 1.
   - **Without transport:** trace 1 + w − (1 − w)a, determinant w(1 − (1 − w)a) + w(1 − w)a = w. Here:
     - 1 + b + c = (1 − w)a > 0 iff a > 0;
     - 1 − b + c = 2(1 + w) − (1 − w)a > 0 iff a < 2(1 + w)/(1 − w);
     - |c| = w < 1.
   - At a = 0 the characteristic polynomial is (μ − 1)(μ − w).
3. M(0, e) = (wA·0 + (1 − w)Ge, −ηP̃wA·0 + e − η(1 − w)P̃Ge) = (0, e) when Ge = 0. ∎

## Hypotheses and marks
- [truncation: order 1 (Φ₁): ḡ_t linear in θ_t − θ_k, R dropped; kernel, G̃, preconditioner, basis Q, η and w frozen at θ_k (η* frozen per state, though it depends on m); deterministic gradients; bias correction ignored (1 − β₁^k ≈ 1 at k = 150, 500)].
- G̃ is a 4-reading sampled estimate of diag G in SOAP's basis (a stand-in); item 2 needs G̃ = G diagonal, which holds only in the synthetic check.
- A design guard (CHARTER §5.4), not a statement about training: nothing about more than one step of the real dynamics (BEST_STEP L21, L191).
- Check (D6 RUN PLAN item 2, `d6_t0_check_cpu`): bench_d6_onestep.py `t0check` scans a on a synthetic diagonal at w = 0.3 and 0.9 and prints the a at which the block radius crosses 1, against 2 (with) and 2(1 + w)/(1 − w) (without). It also prints item 3's eigenvalue 1 on a synthetic singular G.

## Status
Items 1 and 2 are proved as stated. Item 3 shows that the contract's guard, read as the full-matrix ρ_T, cannot be met. That is a contradiction with D6 rev 4.3's branch (A) as written, sent to the theory admin.
