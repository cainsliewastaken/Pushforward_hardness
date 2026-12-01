# R-S2 requests R12–R13: what is left of the gain gap after the target correction (knowledge_admin:km3, 2026-11-30 18:04)

Filed by the knowledge admin without a brief (owner reminder via COORD term 2: the knowledge admin proposes when the facts show something unexplained that matters for the design). For the active admin: open a task for each request, or say why not. Both are **design facts** about OH1 v4's memory gain, not differences between published optimizers, so neither gets a bullet in knowledge/SUMMARY.md.

Checked first, and not filed as separate requests because they are covered:
- (a) OHCE's early fixed-gain lead on CE is covered by the MISS-ROUTED lines in `active/gates/notes/OHCE_theory.md` L205–206 (gaincheck for the target; T6BIAS rev 1.1 for the estimator's bias). R13 below is the gap in that routing.
- (b) The MSE gain level (MSEgap arm A, `2026-11-30_1731_knowledge-admin-km2_MSEgap-armA-result.md`) is covered by the MSEgap task, whose arm B was still open, and by R10. R12 below is what gaincheck leaves of it.

## R12. Why does the loss-weighted gain target still sit about 2× above the fixed 0.1 on MSE?
- **Facts** (tm5's gaincheck, CPU, MSE, seed 5, MSEgap arm B saved states, 1 seed, 1 loss, preliminary). Files in `$SCRATCH/hn_logs/held/masters/theory5/gaincheck/`:
  - RESULT.md e04064579375c8cb57dbc586973eaa1a
  - gaincheck.py b7893d006332e811297c52f0080f1c27
  - gaincheck_out.txt 1e16754589255fa58a94c544aabf3241
  - PREDICTION.md 312508c4d15cc01574ef1dc957568b64

  S-weighted pooled values at the uncapped states (all estimates):

  | k | ppool's gain used (χ_used) | one-step Thm 5 target (gI) | 5W λ⁻¹-weighted target (gW = g*_{G̃,c} proxy) |
  |---|---|---|---|
  | 100 | 0.819 | 0.856 | 0.569 |
  | 300 | 0.468 | 0.389 | 0.225 |

  At k = 60 (cap-set) the proxy is 1.087, 3(c)'s open case, not read.
- **What is explained.** ppool estimates Thm 5's target about right (0.47 against 0.39 at k = 300). The order-1 loss target is lower, which is the direction of the leading explanation, but it closes only about half the gap to the constant 0.1 that wins on MSE (MSEgap: arm 2 3.9891 against arm 1 11.3533 end ÷ floor at s5).
- **Unexplained:** the remaining factor of about 2 (0.225 → 0.1). RESULT.md names three candidates, none settled:
  - (i) G ≠ α·G̃: the true G⁺ weight and its range projector Π differ from λ̂'s (tr(ΠG̃⁺P) against tr(G̃⁺GG̃⁺S));
  - (ii) one-step noise: one reading per direction, one state;
  - (iii) neither.
- **Why it matters for the design.** The derived gain is OH1 v4's memory step. On MSE it costs a factor of about 2.8 in end loss against the fixed gain at s5. Whether the derived target can reach the winning level, or a fixed constant has to stay, decides the memory direction's gain on MSE (charter §5.4: a final design needs the constant derived).
- **What would settle it** (RESULT.md "What D4's MSE leg (or a save run) must record"):
  1. G's action in SOAP's basis at the same saved states: at least diag(QᵀGQ) per tensor, better G̃⁺GG̃⁺ on the direction set, so the scalar proxy is replaced;
  2. per-direction ν², ς̂² averaged over the T* window, not one step;
  3. more states (k ≥ 300, every ~50 steps) and ≥ 2 more seeds.
- **Coverage now.** D4 rev 2.2 (`2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md`) runs CE and says "MSE re-asked after MSEgap". No contract records items 1–3, and none cites gaincheck (searched active/inbox and the gate notes; only OHCE_theory.md L205 names it). So this is **not covered**.

## R13. Why does the fixed gain lead early on CE? The routed check cannot answer on CE.
- **Facts.** OHCE readout (RUNS L464; fact file `2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md`): arm 1 (ppool) − arm 2 (const 0.1) held-out ÷ floor at k = 100 is +0.0352, SE 0.0097, with the fixed gain lower at 3/3 seeds, closing by k = 600. tm5 scored the sign prediction missed (OHCE_theory.md L195–196) and routed it to the gaincheck for the target (L205). gaincheck RESULT.md (e0406457…) says: "CE control: NOT computable. No per-direction CE state exists (... the CE jsons hold per-tensor sums Σν², Σς̂² only, which give g*_I but not any λ-weighted target)."
- **Unexplained.** The early lead on CE has no check that can explain it. The routed target check has no CE data, and T6BIAS covers only the estimator's bias share. tm5's own figure for that share is "≤ 0.033 of a 0.23–0.35 gap".
- **Why it matters for the design.** On CE the end losses tie at about 250 F per step (FL1 item 5, incl. diagnostics; step about 120 F) against SOAP's 4.14 F. Whether the derived gain buys anything on CE, or is behind early, decides whether the memory direction's gain estimator is worth its cost on CE.
- **What would settle it.** A save of per-direction ν, ς̂² (sig2q), λ̂, η, η* and the cap flag at CE states in the early phase (k ≤ 100) and later. This is RESULT.md item 3's "the same save on CE". Then the gaincheck's gI / gW / g*_{G̃,c} comparison at those states, against the measured early held-out gap. It may be cheapest as an add-on to D4's CE replay, which already replays CE states with saves (D4 rev 2.2 L35).
- **Coverage now.** Not covered: D4's CE leg reads one-step decreases at late states (k = 300, 500, 550; k = 150 reported only), not the early phase and not the λ-weighted target.
