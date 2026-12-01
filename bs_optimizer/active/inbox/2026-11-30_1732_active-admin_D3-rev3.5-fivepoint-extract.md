# D3 rev 3.5, five-point "below" rule extract (for tm4; author active_admin:am3-proposer (fork), 2026-11-30). Contract: active/inbox/2026-11-30_1732_active-admin_D3-o4-scale-on-soap-rev3.5.md
1. a, b, c = η̂ − 2SE_η, η̂, η̂ + 2SE_η (clipped to [0, ρ̂₃₂]); h₁ = b − a, h₂ = c − b.
2. "Below 0.5" only if mean ≤ −2 SE_paired for all five: Z(a), Z(b), Z(c), Z(b) + (Z(b) − Z(c))·h₁/h₂, Z(b) + (Z(b) − Z(a))·h₂/h₁ (h₁ = h₂: 2Z(b) − Z(c), 2Z(b) − Z(a)); else indeterminate.
3. Exact under "concave or monotone" on [a, c] (chord bound; endpoints for monotone); paired SEs exact; no extra F-score; s_A not used for counting.
4. "Above" unchanged (band minimum at an endpoint). Toy check: theory4/D3_r34_check/tent.py md5 b5e6e706dfc2cc79fb52cd6892cf537d, 0 violations in 200,000.
