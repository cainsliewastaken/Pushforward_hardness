# DERIV rev 1.2: theory extract for tm4 (changed statements)
S2 (tm4's text). For d̂ = −η̂·Ĝ⁺(m⁻ + gν), expected given 𝓘_{t−1} (Thm 9 per batch; Thm 10.2 average), the excess over d_GN(x̄) is the sum of:
- info: ½𝔼(x̂−x)ᵀW(x̂−x), W = η̂²Ĝ⁺GĜ⁺ (5W §3(b)), P = 𝔼x̃x̃ᵀ of the transported prior [exact, second moments, predictable g, η̂, Ĝ];
- operator (+scale): E11 at u_op = −Ĝ⁺x vs d_GN = −G⁺x, plus ½(η_c − η*(u_op))²u_opᵀGu_op [exact for Φ₁; (H1)–(H3)];
- cross: 𝔼(x̂−x)ᵀAG(A−B)x [exact identity; sign not fixed; zero only if Ĝ = G; measured or bounded, never dropped];
- scale at η_c = min(η̂, ρ̂(u)), ρ̂ rough (L401). Order k is valued on O5's line model along u (exact on [0, ρ(u))). Φ₁ at η* ≥ ρ̂ is not used (E10).
Marks: [exact for Φ₁ with predictable η̂, g, Ĝ; truncation: order 1 outside the line scale, kernel at θ (L22), CE loss to order 2; batch-read η̂ → first order]. CE information term per tensor only (L189). Order k with R beyond O5 is [open].
S3: ς̂² [exact]; χ̂ [truncation: first order in T^{-1/2} and drift; finite 4th moments], with measured plug-ins; η* bias [open]; M-op = cos²_G(−Ĝ⁺ḡ, −G⁺ḡ) at a common ḡ (E9).
S4 (CE only): max (D_c − S2 excess)/(S1 cost); objective [truncation: order 1 outside O5's line scale; kernel at θ]; stationarity = equal marginal decrease per flop = achieved D/C [exact given S1–S3, continuous choices]; L, T carry [model: amortised; §8 L191]. MSE [open] until MSEgap is scored with R-H2b. Optimality over a run [open] (L191).
S5: S2 vs measured one-step decreases (D3 including cap-set states, D4, D6) before S4 is used.
Precision (R-H00): about 15% in predicted decrease per flop. Ties are decided by memory; if S5's error is above 15%, the ranking holds only to that error.
