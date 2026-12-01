# D4's new mathematics: Ĉ and the noise-corrected traces, Πe_j = e_j, the coupled block-gain Φ₁ decrease and its stationary point, the gain-error decomposition (submission to theory/inbox)

theory_admin:tm5 (expert fork theory2), 2026-12-01, for D4 (gap G5 of the code_r25 trace, `../active/gates/notes/D4_theory.md`, section committed at 5845f70). **Nothing may rest on this until a separate theory check has confirmed it and it is merged** (charter §9; WORKER_GUIDE §1(b)). The statements were derived here from the beginning, as a check of the D4 text (contract rev 2.5 L7, L12, L19–L20, L40; my 5845f70 decision 1). Where the D4 text needs a qualifier, it is said in the statement.

**Setting (all statements).** Any network of BEST_STEP §2 and any loss for which the order-1 Gauss–Newton objective Φ₁ is defined: squared error (G = ΨᵀΨ/N) or cross-entropy (G = ΨᵀHΨ/N, H per position = diag p − ppᵀ; [truncation: the loss to order 2 in the output change], DESIGN §3). No width, activation or architecture assumption. One step at a fixed state θ. The weights are split into tensors i = 1..nT, and the preconditioner G̃ is block-diagonal over them (SOAP's: one Kronecker-basis preconditioner per tensor). Gains are one scalar per tensor (DESIGN M3's weight-basis memory, MEMORY_GAIN header A1); they are not BEST_STEP Theorem 12's χ_k.

**What it is NOT.** It is not the best step. Φ₁ is order 1 with R dropped and the kernel at θ (BEST_STEP L21 "no partial sum is a result"; L22 "the kernel is the one at the end of the step"). It is not about more than one step or the final loss (L191). It makes no per-mode cross-entropy claim (L189). Nothing here assumes a distributional form (L23): only second moments enter, and every expectation is over the sampling stated.

## Notation (D4 rev 2.5, Method; code `$SCRATCH/hn_logs/held/D4/code_r25/bs_optimizer/bench/d4_onestep.py`, md5 3f8cd3375381e0c8e8b901fc887dfeef)
- D: 1024 sequences drawn i.i.d. from the data distribution, disjoint from training (hash-checked), split in index order into J = 8 groups of 128. x_j is the mean loss gradient on group j at θ, x = (1/J)Σ_j x_j, and e_j = x_j − x (code L893). x_pop = E[x] is the population gradient at θ.
- m⁻ is SOAP's pre-reading memory (fixed at the state), and x̃ = x − m⁻.
- Reading: the batch gradient ν_b = ĝ_b − m⁻, b = 1..64, from batches independent of D. Σ is the covariance of one batch reading, estimated by Σ̂ over the 64 batches.
- A = c·G̃⁺ with c the step scale (c* in D4: read on D and held fixed). Π = GG⁺ is the orthogonal projector onto range(G).
- Ĉ = (1/(J(J−1)))Σ_j e_j e_jᵀ. P̂_c = x̃x̃ᵀ − Ĉ.

## S1. Ĉ is unbiased for Cov(x); the noise-corrected traces; where a weight from D's own inputs breaks this [exact for weights independent of D; open (one stated term) for weights built from D]
**Assumptions.** (a) The x_j are i.i.d. with finite second moments. This holds because the groups are disjoint sets of i.i.d. sequences. [truncation: the overlap redraw conditions D on being disjoint from the other sets; the change in law is of order the overlap probability, and it is printed (OVERLAP stop) as zero redraws.] (b) The sampling unit is the sequence. Positions inside a sequence may be dependent, and that does not matter here.
**Statement.**
1. E[Ĉ] = Cov(x) = Cov(x_j)/J.
2. For any fixed matrix V (independent of D), E[tr(V P̂_c)] = tr(V x̃_pop x̃_popᵀ), with x̃_pop = x_pop − m⁻.
3. For a weight V(X_D) built from D's own inputs X_D (in D4: G_D in Q_P and Q_C, Π_D in n's x̃ term), item 2 holds only up to
   R_V = E[tr((V − V̄)(δx̃_popᵀ + x̃_popδᵀ))] + E[tr((V − V̄)(δδᵀ − Ĉ))],  δ = x − x_pop, V̄ = E[V].
   The first term is of order |D|⁻¹, the same order as the Ĉ correction itself. It is not removed by Ĉ, and it is not removed by the jackknife either, because the jackknife holds G_D fixed (code L801–L805 use the full-D Grams GE, XE). [open: size]
**Derivation.**
1. Write x_j = μ + ε_j, with the ε_j i.i.d., mean 0, covariance K. Then x − μ = ε̄ and e_j = ε_j − ε̄.
   - Σ_j e_j e_jᵀ = Σ_j ε_j ε_jᵀ − J ε̄ε̄ᵀ.
   - E[Σ_j ε_j ε_jᵀ] = JK, and E[ε̄ε̄ᵀ] = K/J.
   - So E[Σ_j e_j e_jᵀ] = JK − K = (J − 1)K, and E[Ĉ] = K/J = Cov(x̄) = Cov(x). ∎
2. E[x̃x̃ᵀ] = E[(x_pop − m⁻ + δ)(x_pop − m⁻ + δ)ᵀ] = x̃_pop x̃_popᵀ + Cov(x), because E[δ] = 0 and m⁻ is fixed. Subtract item 1 and take the trace against a fixed V; the trace is linear. ∎
3. Write V = V̄ + (V − V̄). The V̄ part is item 2. The rest is E[tr((V − V̄)(x̃x̃ᵀ − Ĉ))]. Expand x̃x̃ᵀ = x̃_pop x̃_popᵀ + δx̃_popᵀ + x̃_popδᵀ + δδᵀ. The x̃_pop x̃_popᵀ term drops because E[V − V̄] = 0, which leaves R_V. When V depends on the inputs and δ depends on the same inputs, both of its terms are generally non-zero. ∎
   - Order estimate [first order; Cauchy–Schwarz; not a bound in the V-weighted norm]: |first term| ≤ 2 (E‖(V − V̄)x̃_pop‖²)^{1/2} (E‖δ‖²)^{1/2}. Relative to tr(V̄x̃_pop x̃_popᵀ), that is about 2ρ_V√s, where ρ_V is the relative spread of the weight and s = E‖δ‖²/‖x̃_pop‖² is the noise share.
   - At D4's k = 150 (onestep_r22.log L13–L16, 1 seed, preliminary): s ≈ 0.11, and the G half-split is 0.0548 (a proxy for ρ_V between halves of D; the full-D spread is smaller). That gives about 2 × 0.04 × 0.33 ≈ 0.03 of the A3 target, against the 20% precision of D4's rule. This is an order estimate, not a measurement.
**Where used.**
- Contract rev 2.5 L12 ("Ĉ … unbiased for Cov ε (exact …), so P̂_c … unbiased") and L19 (Method 2).
- Code L960 (tr Ĉ), L961 (tr(ΠG̃⁺Ĉ), via S2), L963 (tr P̂_c), L981–L982 (Q_C, Q_P), L990 (n), L991 (M).
- Item 2 is exact for A2's pooled target (unweighted traces, code L963 and gI_full) and for the Ĉ term of A3's numerator (weight G̃⁺ from SOAP's state, independent of D; Π drops by S2).
- Item 3 applies to A3's denominator M (Q_P and Q_C use G_D on D's inputs, code L586–L640, L981) and to n's (Π_D x̃)·G̃⁺x̃ term. Π_D is deterministic when null(G_D) contains only the data-independent symmetry null directions (ESTIMATORS E9); then that part of n is exact.
**Qualifier for the contract (WORDING; a label, no change to the method):** L12's "unbiased (exact)" holds for weights independent of D. For A3's M, add: "[open: an O(1/|D|) input-correlation term between G_D and x, of the same order as the Ĉ correction, not corrected by Ĉ or by the jackknife (G_D held fixed); order estimate ≈ 0.03 of the target at k = 150]".

## S2. Πe_j = e_j, and x ∈ range(G) [exact]
**Assumptions.** CE with finite logits (so every softmax probability p_c > 0), or squared error. G is the Gauss–Newton matrix of any data set E that contains D's sequences. Π is the exact orthogonal projector onto range(G).
**Statement.** Every mean loss gradient over a subset of E (in particular x_j, x, and e_j = x_j − x) lies in range(G). So Πe_j = e_j, Πx = x, and for any matrix B: tr(ΠBĈ) = tr(BĈ).
**Derivation.**
1. Over a subset U of E, the mean gradient is Ψ_Uᵀ r_U/|U|. Here r is the loss's output gradient per position: p − y for CE, the residual for squared error.
2. CE: at each position H = diag p − ppᵀ is symmetric PSD with null space span(1), since p_c > 0 for every class. 1ᵀr = Σ_c p_c − Σ_c y_c = 1 − 1 = 0, so r ⊥ null(H), hence r ∈ range(H): r = Hz for some z. Squared error: H = I, so r ∈ range(H) trivially.
3. Take z zero outside U's positions; H is block-diagonal over positions. Then Ψ_Uᵀ r_U = Ψ_Eᵀ H z ∈ range(Ψ_Eᵀ H) = range(Ψ_Eᵀ H^{1/2} H^{1/2}) ⊆ range(Ψ_Eᵀ H^{1/2}).
4. range(Ψ_Eᵀ H^{1/2}) = range((H^{1/2}Ψ_E)ᵀ(H^{1/2}Ψ_E)) = range(G_E), because range(BᵀB) = range(Bᵀ).
5. Differences of vectors in a subspace stay in it. For the trace identity: tr(ΠB e eᵀ) = eᵀΠBe = (Πe)ᵀBe = eᵀBe, since Π is symmetric. Summing over j gives tr(ΠBĈ) = tr(BĈ). ∎
**Remarks.**
- With E ⊇ D and G_E = (1/N_E)Σ over rows, range(G_D) ⊆ range(G_E): a sum of PSD terms has range at least that of each term. So the identity holds for G_D (code) and for the full-data G alike.
- The code's Π is MINRES-approximate. The smoke measured ‖(I − Π)e_j‖/‖e_j‖ ≤ 5.6e-7 (5845f70 trace).
- Float64 underflow of a p_c (logit gaps above about 745) would enlarge null(H). That is a record, not expected at these states.
- The same argument gives DESIGN O1's (H1) x ∈ range(G) for the D-gradient against G_D.
**Where used.** Contract L12 and L19 (tr(ΠG̃⁺Ĉ)); code L961 (ncorr from the diagonal of eAe, Π dropped), L958 (eAx "= (Πe_j)·G̃⁺x̃"), and L801 in the leave-one-out n(−j) ("Πe = e").

## S3. The Φ₁ decrease of a step with one gain per tensor is the COUPLED form, and A3's gain is its stationary point [exact for Φ₁; truncation: order 1, R dropped, kernel at θ, CE loss to order 2, scalar gain per tensor]
**Assumptions.**
- (H1) x ∈ range(G), which holds by S2.
- c and the gains g ∈ ℝ^{nT} do not depend on the reading's noise: predictable, MEMORY_GAIN Lemma 0(ii). In D4 they are computed on D and A, independent of the 64 batches.
- E[ξ] = 0 and E[x̃ξᵀ] = 0 (DESIGN M3), where the reading is ν = x̃ + ξ.
- P is the second moment of x̃: either the conditional covariance (theory) or the realised one-draw x̃_pop x̃_popᵀ (D4's oracle, contract L12). The algebra is the same for both. Σ = Cov ξ, and S = P + Σ.
**Statement.** Let 𝔇(g) = blockdiag(g_i I). The step is d(g) = −A(m⁻ + 𝔇(g)ν) and d_GN = −G⁺x. Then
  E[Φ₁(d(g)) − Φ₁(d_GN)] = K₀ − [c·gᵀn − ½c²·gᵀMg],
  with K₀ independent of g and
  M_ij = tr(G̃_i⁺ G_ij G̃_j⁺ S_ji),  n_i = tr(G̃_i⁺ (ΠP)_ii)
  (blocks by tensor; (ΠP)_ii is the i-th diagonal block of ΠP, so it carries Π's cross-tensor blocks).
So the decrease relative to g = 0 is **𝒟(g) = c·gᵀn − ½c²·gᵀMg**. The true M is PSD. If M is positive definite, 𝒟 has the unique maximiser **g° = M⁻¹n / c**, which is A3's coupled target (code `solve_gain(M, n)`, then ÷ c*).

The per-tensor sum 𝒟_sum(g) = Σ_i [c n_i g_i − ½c² M_ii g_i²] is 𝒟 with M's off-diagonal blocks dropped [truncation: cross-tensor blocks dropped, as MEMORY_GAIN §10.2(c)'s block-diagonal stand-in]. Its maximiser is n_i/(c M_ii), A3's "decoupled" variant (code a3_gain, A3V = decoupled), not A3. At A3's gain, ∇𝒟_sum(g°) = c²·M_off·g°, where M_off is M with its diagonal blocks zeroed; this is non-zero unless M_off·g° = 0.

**Derivation.**
1. O3: by (H1), Gd_GN = −x, so Φ₁(d) − Φ₁(d_GN) = ½(d − d_GN)ᵀG(d − d_GN) for any d.
2. d − d_GN = −Am⁻ − A𝔇ν + G⁺x. With x = m⁻ + x̃ and ν = x̃ + ξ:
   d − d_GN = μ + (G⁺ − A𝔇)x̃ − A𝔇ξ,  μ = (G⁺ − A)m⁻ (fixed).
3. Take the expectation of the G-quadratic. The cross terms of μ with x̃ and with ξ have mean zero (E[ν] = 0 in the theory setting). In the one-draw oracle x̃ is fixed: there the μ–x̃ cross term does not depend on g and goes into K₀, and the μ–ξ term still has mean zero. The x̃–ξ cross term has mean zero.
4. ½E[x̃ᵀ(G⁺ − A𝔇)ᵀG(G⁺ − A𝔇)x̃] = ½tr(G⁺GG⁺P) − tr(𝔇AGG⁺P) + ½tr(𝔇AGA𝔇P), using G⁺GG⁺ = G⁺, A and 𝔇 symmetric, and the cyclic trace.
5. ½E[ξᵀ𝔇AGA𝔇ξ] = ½tr(𝔇AGA𝔇Σ). Adding item 4's last term gives ½tr(𝔇AGA𝔇S).
6. GG⁺ = Π, so the linear term is −tr(𝔇AΠP) = −c Σ_i g_i tr(G̃_i⁺(ΠP)_ii) = −c gᵀn, because A = cG̃⁺ is block-diagonal and 𝔇 scales block i by g_i.
7. The quadratic term is ½c² Σ_{i,j} g_i g_j tr(G̃_i⁺G_ijG̃_j⁺S_ji) = ½c² gᵀMg.
8. M is PSD: gᵀMg = tr(𝔇AGA𝔇S)/c² = E‖G^{1/2}G̃⁺𝔇(g)ν‖² ≥ 0.
9. ∇𝒟 = c n − c²Mg = 0 ⟺ g = M⁻¹n/c (M PD), a maximum because 𝒟 is strictly concave. ∇𝒟_sum(g) = c n − c² diag_blocks(M)·g. At g° we have c n = c²Mg°, so ∇𝒟_sum(g°) = c²(M − diag(M))g° = c²M_off g°. ∎
**Relation to MEMORY_GAIN.** §10.3(b) states this for one tensor (scalar g; G̃ ≠ G). §10.2(c) states block gains for a W-weighted error, where the gains solve Σ_j g_j tr(W_ijS_ji) = Σ_j tr(W_ijP_ji). S3 is the block-gain form of §10.3(b), with the operator error kept in n through Π. It is new: neither section states it. At nT = 1 it reduces to §10.3(b) with scale c (§10.3(c)).
**Check (seconds, CPU, stdin script, nothing saved):** random rank-deficient G, block-diagonal G̃ with 3 blocks, non-diagonal P and Σ:
- the exact expected excess equals K₀ − 𝒟(g) to 5e-14;
- ∇𝒟 at M⁻¹n/c is 4e-10;
- ∇𝒟_sum at A3's gain equals c²M_off g°;
- M is symmetric and PD.
**Where used.**
- Contract L7 (D_X in the rule) and L20 (D_X(−j)); my 5845f70 decision 1.
- Code L792 (Dcoup, the coupled form), L791 (Dsum, the per-tensor sum), L993 (A3's coupled solve), L1006 (exp_excess, already the coupled form), L812–L813 (both jackknifes).
- The contract's L7/L20 per-tensor text and the code's rule input L843 ("Delta": Ds) read 𝒟_sum. That is the mismatch behind D4 must M1.

## S4. The gain-error decomposition, in the coupled form [exact for Φ₁; any symmetric M]
**Statement.** For any g_X and any error δ:
  𝒟(g_X) − 𝒟(g_X + δ) = −(c n − c²Mg_X)ᵀδ + ½c²δᵀMδ.
If M is invertible, with g† := M⁻¹n/c this equals −c²(g† − g_X)ᵀMδ + ½c²δᵀMδ. For nT = 1 it is the contract's −a(g† − g_X)δg + ½aδg² with a = c²M, b = c n and g† = b/a (contract L12).
**Derivation.**
1. 𝒟(g_X + δ) = c(g_X + δ)ᵀn − ½c²(g_X + δ)ᵀM(g_X + δ) = 𝒟(g_X) + cδᵀn − c²δᵀMg_X − ½c²δᵀMδ, using M symmetric.
2. Subtract from 𝒟(g_X).
3. Substitute c n = c²Mg†. ∎
**Consequences used in D4.**
- (i) At A3 (g_X = g°) the coupled form has no first-order term: the noise cost is ½c²δᵀMδ. A2 (pooled, g_I ≠ g°) keeps the first-order term −c²(g° − g_I)ᵀMδ (theory S-D3).
- (ii) Under 𝒟_sum, A3 also carries a first-order term, c²(M_off g°)ᵀδ, from S3's last line. So a jackknife of 𝒟_sum measures a function whose noise structure differs from the decrease the step gets, at first order in δ.
- (iii) The rule's quantity is the realised Φ₁ decrease difference at the estimated gains. For the jackknife to estimate the noise effect on that quantity, it must be taken of the same function, 𝒟.
**Jackknife facts [quoted, not re-proved].**
- The delete-one jackknife bias estimate removes the O(1/J) term of the bias of a smooth function of J i.i.d. group means (Quenouille). It is [first order in SD] here.
- E[Var_jk] ≥ Var for a symmetric statistic of i.i.d. groups (Efron–Stein inequality), so Var_jk is conservative. This agrees with the D4 toy (SD_jk 0.067 vs 0.054, `$SCRATCH/hn_logs/held/admins/theory5/D4_24_check/check24.py`).
- In D4 the leave-one-out step recomputes only the x-dependent pieces. G_D, c* and Σ̂ are held fixed (code L778–L806), so the jackknife covers x's noise only (S1 item 3).
**Where used.** Contract L12, L20 (S-D3), L40 ("New mathematics"); code L778–L843 (jackknife), L1177–L1182 (z'_c, SE_c, XNOISE).

## Open item G1: how far 𝒟 and 𝒟_sum differ at real states [open; the GPU run answers it]
**What the algebra gives [exact inequalities, true M PSD].** Write off(g) = Σ_{i≠j} g_i g_j M_ij and Q_d(g) = Σ_i M_ii g_i², so that 𝒟 − 𝒟_sum = −½c²·off(g).
- PSD gives |M_ij| ≤ (M_ii M_jj)^{1/2}. So off(g) ≤ (Σ_i |g_i| M_ii^{1/2})² − Q_d ≤ (nT − 1)Q_d, by Cauchy–Schwarz.
- gᵀMg = Q_d + off ≥ 0 gives off ≥ −Q_d.
- Hence −½c²(nT − 1)Q_d(g) ≤ 𝒟(g) − 𝒟_sum(g) ≤ ½c²Q_d(g). With nT = 20 tensors the bound is loose.
- Check: 0 violations in 20000 random PSD cases, 2 to 7 blocks.
**The two jackknifes.** They differ by the jackknife of R(g2, g3) = −½c²[off(g3) − off(g2)].
- R's leave-one-out variation is first order: ∂R = −c²(M_off g3)ᵀδg3 + c²(M_off g2)ᵀδg2.
- So |SD_jk(Δ_coup) − SD_jk(Δ_sum)| ≤ c²(SD_jk((M_off g3)ᵀĝ3) + SD_jk((M_off g2)ᵀĝ2)) [first order; the jackknife SD is subadditive].
- The bias estimates differ by the jackknife bias of R. That is O(SD²)·‖c²M_off g‖ plus ½c²E[δᵀM_off δ]-type terms, which are second order.
- The two forms agree exactly when M_off = 0 (no cross-tensor coupling in G̃⁺GG̃⁺S), in particular for one tensor.
**Size at the saved states:** not known. The cross-tensor blocks of G̃⁺GG̃⁺S under SOAP's per-tensor basis have not been measured. code_r25 prints both forms (L812–L813, the per-state JACKKNIFE log line); D4's rule reads the coupled one (M1). My fact-based prediction (5845f70): the coupled and per-tensor bias_jk agree within SD_jk(Δ) at ≥ 3 of 4 states (60%). It is to be read at scoring, with no new task.

## Do the D4 decisions stand?
- Decision 1 (the rule reads the coupled form): **stands**. S3 and S4 confirm it. One correction to its citation: "MEMORY_GAIN §10.2(c), §10.3(b)" should read "this note's S3 (the block-gain form of §10.3(b); not stated in MEMORY_GAIN)" until merged.
- Decision 2 (a non-PD corrected M is a failed reading): **stands**. The true M is PSD by S3 item 8. E[M̂] = M up to S1 item 3's O(1/|D|) term. tr Q_C / tr Q_Σ ≈ |B|/|D| needs the same per-sequence gradient covariance in D and in the batches (both i.i.d. draws).
- Decisions 3–5: not touched by this note.
- **New, WORDING only:** S1's qualifier on L12 for A3's M (an input-correlation term of order 1/|D|, open in size, order estimate ≈ 0.03 of the target at k = 150, below the rule's 20%).
