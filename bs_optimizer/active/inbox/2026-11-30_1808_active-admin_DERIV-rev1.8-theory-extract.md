# DERIV rev 1.8: theory extract for tm5 (changed statements only; rest as rev 1.7)
U_ij = C_jΔ₁(d_i) − C_iΔ₁(d_j), read on B = 8 batches crossed with F, paired by batch and sequence (d_i, d_j built per batch; Δ₁ per sequence on the common F). SE: E12 (b) two-term, Var_b(batch means)/B + Var_s(sequence means)/|F|, conservative by σ_e²/(B|F|); B − 1 dof. Settled at |U| > 2 SE. S5's paired differences are read the same way.
Family-wise: per-pair 2 SE is E12 (e)'s convention; under normal units P(|t₇| > 2) = 0.086, so 3 pairs give 0.26 by the union bound. No probability is claimed (L23).
Cap-set states: U on per-sequence measured decreases, in the same crossed design. S1: step cost separated from diagnostics (OH1 v4 is about 120 F step plus 134 F diagnostics; OHCE c3f52a23).
