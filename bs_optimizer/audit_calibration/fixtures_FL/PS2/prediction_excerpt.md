# Theory admin's prediction for OH1 v4 (verbatim, active/gates/notes/OH1v4_theory.md lines 42-58 at commit abd52c5)
## Theory admin's prediction
The theory decides the one-step quantities, marked; the rest is fact-based (BEST_STEP §8 line 191). Numbers are for the code's two-halves reading.
- [exact, Theorem 5] Target: the window's S-weighted mean of g* = trP/trS per tensor; its value is not decided.
- [first order] At g ≈ 0: b = 2/(T N_eff) ≈ 5e-5 to 5e-3; sd √(v_pool/T); clip bias ≤ ½ sd.
  - Unaudited arithmetic, checked by me: with independent halves at g* = 0, D = ξ₁·ξ₂ gives v_pool = 4/N_eff with N_eff = (tr C_h)²/tr C_h² for any law. So the 4th-order uncorrelation condition is not needed at g ≈ 0 with halves. To theory/inbox through a worker if used.
- Fact-based (|ġ| ≈ 3.5e-4 mid-run from F5):
  - T* ≈ 40–175 mid-run (N_eff 1000–10), sd 0.01–0.05, lag 0.007–0.03;
  - late T* ≥ 150 on ≥ 60% of tensors (70%);
  - the ε = 0.05 bounds are met on ≥ 70% of tensors late (65%; the proposer says unmet on ≥ half);
  - if g* decays like 1/t (M4), late g_t sits at its clip floor 0.005–0.03;
  - late energy-weighted g_t: CE 0.06 (0.02–0.15), MSE 0.15 (0.05–0.45), below arm 3's on ≥ 80% of tensor-steps (75%);
  - |w − mean g_t| < 0.01 late (70%);
  - pi1 shadow κ ∈ {0, 1} on ≥ 90% of tensor-steps;
  - N_eff 5–200, median about 30 (50%);
  - bind frequency CE 0.02–0.15, MSE 0.2–0.6 (65%);
  - non-finite losses 0 (any would be a bug).
- End loss (fact-based): CE seed 5, arm 2 1.34 (1.32–1.36), arm 1 1.335 (1.31–1.37), arm 3 1.37 (1.355–1.39); paired arm 1 − arm 2 −0.005 (−0.02 to +0.015); branches (a) 30%, (b) 55%, (c) 15%. MSE arm 2 5–8, arm 1 4.5–7.5, mostly "not resolved".
