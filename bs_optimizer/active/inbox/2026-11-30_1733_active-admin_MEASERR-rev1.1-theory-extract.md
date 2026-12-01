# MEASERR rev 1.1 theory extract
(a) R ratio of means over F; decided only when mean Dn > 0; threshold → Z_i = N_i − c·Dn_i; ratio → V = X − c·Y; SE over the sampled unit; shared units → per-unit contrast V_u = c₁,u − k·c₂,u, SE = sd_u/√n_u (n_u − 1 dof), never √(SE₁²+k²SE₂²); delta SE readout only. [exact]
(b) z_is = μ + a_i + b_s + e_is: Var(z̄) = σ_a²/B + σ_b²/|F| + σ_e²/(B|F|); two-term SE² conservative by σ_e²/(B|F|), unbiased with MS_e/(B|F|). [exact moment identity]
(c) Band always, a,b,c = η̂ ∓ 2SE_η, η̂. Above: Z(a),Z(b),Z(c) > +2SE [exact, concave or monotone]. Below: Z(a),Z(b),Z(c), 2Z(b)−Z(a), 2Z(b)−Z(c) < −2SE [exact, concave; endpoints cover monotone]; clipped-spacing weights at the cap; kink straddle → indeterminate unless both scored. r_max = √(contract η precision). Propagation through N invalid where SE_η ≳ 2|N'/N''|. Check: theory/inbox/*_MEASERR_tent_check.py.
(d) Dn > 0, ≥ 2SE, ≥ floor (KG1 ~1e-4 default) first; else indeterminate; min-over-units statistics decided as counts or out of scope. [definition]
(e) 2 SE per-state convention, no family-wise claim, dof factor stated; never a probability claim (L23). [convention]
Scope: one step, fixed state (L191).
