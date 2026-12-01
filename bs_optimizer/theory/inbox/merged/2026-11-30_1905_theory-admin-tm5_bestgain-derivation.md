# BESTGAIN derivation: the per-step best gain for the design's actual step (draft for tmB)

Proposer: theory_admin:tm5 (fork), 2026-11-30, for BESTGAIN (active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md, md5 823d8b5f…). Not merged, not signed: BESTGAIN's theory row and this note's check belong to tmB (FORK_CHECKLIST item 7). Nothing may rest on it until checked (WORKER_GUIDE §1(b)).
Marks: [exact …], [truncation: what, parameter], [open], [reading: facts, preliminary]. BEST_STEP rulings obeyed: no distributional form (L23; only second moments below); no fraction or damping input (L9, L21; the 0.999 guard is the owner's labelled numerical guard, CHARTER L171); one step only (L191); kernel at θ_t, R dropped where stated (L21–22: truncations, never "the best step").

## 0. Setting and objects
- Tensor-level memory as OH1 v4 (DESIGN M3, MEMORY_GAIN Th 5/§10): prior mean m⁻ (predictable), reading x̂ = x + ξ, innovation ν = x̂ − m⁻ = x̃ + ξ, x̃ = x − m⁻; P = Cov(x̃ | 𝓘_{t−1}), Σ = Cov(ξ), S = P + Σ; x ∈ range(G) (E9 after projection).
- Direction with gain g: u(g) = −G̃⁺(m⁻ + gν) = a + g b, a = −G̃⁺m⁻, b = −G̃⁺ν.
- The design's scale (bench/oh1.py md5 d627076d, L1044–1071, eta=jvp, xfit): c(g) = min(η̂(g), r·ρ̂(u(g))), η̂(g) = −x_F·u / (uᵀĜ_F u) read on the step's fresh xsep sequences F (x_F = x + ε_F, Ĝ_F = G + noise); r = 0.999 (labelled guard); ρ̂ = the design cap: MSE the 256-pool ∪ xsep root test (capset=pool, L130–140), CE the root test over the xsep rows (L995; DESIGN §8). ρ̂ depends only on the direction: ρ̂(su) = ρ̂(u)/s for s > 0 (BEST_STEP Th 3.1, homogeneity; exact for the root test's limsup, [truncation: finite order kR] as computed).

## 1. Target theorem BG1′ [exact, by definition; one step]
For a predictable g (a function of 𝓘_{t−1}), let J̄_t(g) = E[J(θ_t + c(g)u(g)) | 𝓘_{t−1}]. If g° minimises J̄_t over the admissible g, then J̄_t(g°) ≤ J̄_t(g₀) for every fixed g₀, at every step t. Proof: g₀ is admissible. ∎
- It is a statement about the conditional expectation at one state, not about the realised loss or training (BEST_STEP Th 10 is likewise an expectation; §8 L191). Its content is the FORM of g°, below. An estimate ĝ of g° can lose to g₀ (estimation error).
- It replaces BG2's object: MEMORY_GAIN §10.3(b)'s g† = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) is the minimiser of J̄ at a FIXED predictable c, a different object whenever the design's scale depends on g (which it does: c(g) above).

## 2. Order 1, uncapped, noiseless scale [exact for Φ₁ given u; truncation: order 1, R dropped, kernel at θ_t]
With η*(u) = −x·u/(uᵀGu) (the oracle O4 scale, DESIGN O4), Φ₁(η*u) = −½ (x·u)²/(uᵀGu) for each realisation. With u = a + g b:
  f(g) := (x·u)²/(uᵀGu) = (α + gβ)² / (A + 2gB + g²C), α = x·a, β = x·b, A = aᵀGa, B = aᵀGb, C = bᵀGb.
- Per realisation, the stationary point is g_r = (αB − βA)/(βB − αC) [exact algebra: f′ ∝ (α+gβ)[(βA − αB) + g(βB − αC)]]. With the scale optimised, g only chooses the DIRECTION in span{a, b}; g_r is the coefficient ratio of the G-projection of d_GN = −G⁺x onto span{a, b} (DESIGN O3: max over u in a subspace of (x·u)²/uᵀGu). Its length no longer costs anything: this is the difference from fixed c, where a larger g also lengthens the step and pays ½c²g²C.
- J̄(g) = −½ E[f(g)] is a ratio of random quadratics: not quadratic in g, no closed-form minimiser in general [open beyond this].
- Mean-field reading [truncation: E[f] replaced by E[N]/E[Q]; first order in the fluctuations of α, β, B; cross term E[B] = −E[aᵀGG̃⁺ν] = 0 since E[ν | 𝓘_{t−1}] = 0]: with E[α] = −m⁻ᵀG̃⁺Πm⁻ (x̃ mean zero), E[β] = −tr(ΠG̃⁺P) (E[x̃νᵀ] = P), E[C] = tr(G̃⁺GG̃⁺S), A deterministic,
  g_mf = E[β]A / (E[α]E[C]) = g†(c) · c / η*(a),   η*(a) = m⁻ᵀG̃⁺Πm⁻ / (m⁻ᵀG̃⁺GG̃⁺m⁻)   (the O4 scale of the prior-mean direction).
  So g_mf = g† exactly when the fixed c equals the O4 scale of the prior direction; in particular at G̃ = G (η*(a) = 1, O4's identity) with c = 1. Otherwise g_mf/g† = c/η*(a): the uncapped c(g) target is LARGER than fixed-c g† when the logged c exceeds η*(a), smaller when it is below. [truncation as stated; the Jensen gap E[N/Q] − E[N]/E[Q] is O(Var(Q)/E[Q]²) and is [open] as a number.]
- Where it breaks: E[α] → 0 (prior mean orthogonal to the gradient in the G̃⁺ metric; cos(m⁻, x) ≈ −0.12 at k=150 on CE per D4's reading is near this regime), E[C] dominated by Σ (noise share near 1), and when Var(Q)/E[Q]² is not small (few directions dominate C).

## 3. With the cap [exact piecewise; truncation: order 1 inside, Φ₁ is not the loss beyond ρ (E7)]
c(g) = min(η*(u(g)), rρ̂(u(g))). Let û = u/‖u‖. When the cap binds, the step is rρ̂(û)·û: its LENGTH is set by the radius along the direction, independent of g's scaling of u; only û(g) matters. So
  J̄_cap(g) = E[ rρ̂(û)(x·û) + ½ r²ρ̂(û)² ûᵀGû ]   on {g : η*(u(g)) ≥ rρ̂(u(g))},   J̄ = −½E[f(g)] elsewhere.
- J̄ is continuous at the switch (the two forms agree where η* = rρ̂) and has a kink there [exact]. The minimiser over g lies in the uncapped region at a stationary point of §2, or in the capped region at a stationary point of J̄_cap, or at the kink; at the kink the one-sided condition is that of ESTIMATORS E10 item 2 for a fixed direction, here in the one parameter g [exact as a necessary condition; Th 8's multipliers are for the full space].
- Mechanism (direction only): increasing g mixes in b = −G̃⁺ν, which carries the reading noise ξ in all directions incl. those that move source inputs fast; the radius along û(g) falls (BEST_STEP Th 3.2: ρ(û) ≥ 1/max_u r_u(û), and r_u grows with the components that move sources) — so in the capped region the step SHORTENS with g, and J̄_cap rises with g once ρ̂(û(g)) falls faster than the slope x·û improves. [exact as a monotonicity statement only where ρ̂(û(g)) is decreasing in g; that it decreases is [reading] below, not proved.]
- Computable at a saved state: everything here, given x (full-data or pool gradient), G products, and ρ̂ recomputed per g (BESTGAIN rev 1.4 S3); m⁻ and signed ν are needed to form u(g) (K3: not in the msegap_B saves; M1 saves them).

## 4. The design's noisy scale [numerator: exact; denominator: truncation, first order]
With η̂ = −x_F·u/(uᵀGu) (exact G in the denominator), Φ₁(η̂u) = −½(x·u)²/(uᵀGu) + ½(ε_F·u)²/(uᵀGu) for each realisation [exact algebra, x_F = x + ε_F]. If ε_F is independent of (x, u) given 𝓘_{t−1} with Cov Σ_F (fresh sequences, xsep; E1/E12),
  J̄(g) = −½ E[ ((x·u)² − uᵀΣ_F u) / (uᵀGu) ]   [exact, second moments only].
So the scale's noise penalises directions with large uᵀΣ_F u relative to uᵀGu — again the noisy b part, i.e. large g. In the mean-field form, C → E[C] and the numerator loses g²tr(G̃⁺Σ_F G̃⁺… ) terms: g_mf shifts DOWN [truncation: mean-field].
- Noise in the denominator (uᵀĜ_F u from xsep): first order, E[1/Q̂] ≈ 1/Q · (1 + Var(Q̂)/Q²) [truncation: delta method, first order]; breaks when Q̂ can approach 0 (near-null u; den ≤ 0 is the code's es = 0 branch, L1063).

## 5. Sign reproduction [reading: facts, 1 seed, 1 batch per state, preliminary]
Facts (MSEgap_theory.md L858–872, scored; msegap_B_s5): u_c (g = 0.10) − u1 (ppool) one-step real-loss difference: k=60 −1.0626 (both cap-set), k=100 −1.8044 (u_c cap-set, η 0.0475 vs η* 0.0773; u1 NOT cap-set, η = η* = 0.00751), k=300 +0.0156, k=500 +0.0093; radius 2.4–3.8× and η* 4–10× larger under g = 0.10 early. gaincheck: fixed-c g† 0.225 at k=300 [estimate].
- k=100 is the sharpest: the derived-gain step is uncapped yet its O4 scale is 10× smaller than the fixed-gain step's capped scale. In §2/§4 terms the large-g direction has (x·u)² small relative to uᵀGu (noise in b inflates C and uᵀΣ_F u, ACCOUNTS (4)), so f(g) is far below its value at g = 0.10: the uncapped c(g) objective itself, not the cap, favours the small gain there. Consistent with BG1′ with c(g) [qualitative].
- k=60: both cap-set; the cap mechanism of §3 (radius along û(g) 2.4–3.8× smaller at the derived gain) gives the shorter step [qualitative, consistent].
- k=300, 500: both uncapped; the derived gain wins slightly. Under §2's mean-field, g_mf = g†·c/η*(a): with g† 0.225 and the measured win of g ≈ 0.47 over 0.10, the reading requires c/η*(a) ≳ 1.5–2 (the c(g) target above g†) or a Jensen/noise effect — [open: not computed; needs η*(a), i.e. m⁻].
- So the c(g)+cap objective explains the sign at k=60 and k=100 qualitatively and is compatible with k=300/500 under a condition that the saved data cannot test (m⁻ not saved, K3). Fixed-c g† cannot explain k=100 or k=300 (BESTGAIN S3; MSEgap L866–870). No quantitative J̄(g) was computed here: it needs x and G products on the pool and m⁻ — BESTGAIN's M1 replay saves exactly these.

## 6. What this note claims, and what it does not
- Claims: BG1′ [exact, trivial]; the per-realisation optimum of §2 [exact for Φ₁, oracle scale]; the mean-field relation g_mf = g†·c/η*(a) [truncation]; the capped form and kink condition of §3 [exact piecewise]; the exact noisy-numerator correction of §4.
- Does not claim: any closed form of g° beyond mean-field; that ρ̂(û(g)) decreases in g (a reading); anything about training or end loss (L191); CE per-mode statements (L189).
- For tmB to check: the stationary-point algebra and its geometric reading (§2); E[B] = 0 and the mean-field relation incl. the Π and G̃ placement (§2); continuity at the kink and E10's one-sided condition in g (§3); the exactness and independence hypothesis of §4's numerator term and the den = 0 branch; that §5 stays a reading.
