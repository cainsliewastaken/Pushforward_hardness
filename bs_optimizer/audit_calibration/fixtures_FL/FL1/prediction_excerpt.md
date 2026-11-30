# Theory admin's prediction for the MSE leg, written before any MSE run (verbatim, OH1v4MSE_theory.md lines 40-49 at commit d3af74a)
## Theory admin's prediction
- [exact, line 40] The exact union radius ≤ the exact batch radius at every step, so batch ÷ pool is ≥ 1 in exact terms. As estimates it can dip slightly below 1 (P1: k32 minimum 0.97).
- Fact-based (P1's MSE ratios at SOAP's states; MSE edge_lin 59.6 early to 0.04 late; v2's MSE carried-cap binds 0.17–0.55):
  - bind frequency of the pool cap 0.6–0.95 over the run (50%): ≥ 0.9 at k ≤ 100 and 0.2–0.6 at k > 300;
  - batch ÷ pool ρ̂ above 2 on ≥ 20% of steps at k ≤ 100 (60%) and ≤ 10% at k > 300 (55%);
  - the largest batch ÷ pool on the run is ≥ 10 (60%), early, on steps where the GN-diag direction is long;
  - the 256 pool within 2× of the 1024 pool at every check: 60%;
  - non-finite losses 0 (90%).
- T6 wall about 3 s/step (2–4).
- End loss: no theory prediction. Fact-based: the held-out cap shortens early MSE steps, so arm 1's and arm 2's end/floor at 600 lie above OH1 v2's MSE 4–8 (55%).
