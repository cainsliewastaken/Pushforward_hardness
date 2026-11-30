# Proposal P6 (rev 7): published Muon with its auxiliary Adam rate tuned on this bench, then lr_M re-swept and the equal-flop numbers (active admin as proposer, 2026-11-30)
**Why question:** why does Muon's step (approximately the polar factor of the momentum; no estimate of G enters the update) do as well or as badly as it does against the computable reference d*? Before that can be asked, why does the auxiliary Adam's rate keep moving up on this bench? Stating MF1 needs a rate pair at which neither moves.
Status: draft, to all four admins. It continues P6 rev 6.1 (`P6_muon_reference.md`, md5 eb7b0b3a…, signed; it stays the record of the runs done) for the remaining steps. Everything not stated here is as in rev 6.1: the code (`run_muon`, published `SingleDeviceMuonWithAuxAdam`, muon.py md5 94073fa1…, unmodified), the parameter split, betas, provenance, the replay rule, classes and labels.

## What happened (node/P6_*.log; scored in P6_theory.md)
- **lr_M sweep:** best lr_M 0.02 inside the grid on both losses, with 0 diverged runs. The aux rate was CE 0.02, MSE 0.01 (AF3's torch-Adam rates).
- **Aux check (×0.5, ×2 at 3 seeds):** the rate moved and, after one repeat, would move again: CE to 0.08, MSE to 0.04 ("AUX RATE NOT SETTLED", node/P6_aux_{ce,mse}.log). By rev 6.1's rule (L48–50), MF1 cannot be stated "at the aux rate as stated".

## RULINGS (BEST_STEP.md, read in full; charter)
- **Charter §1 / line 392:** no bar and no rankings. MF2 is numbers side by side.
- **BEST_STEP L191:** end losses are fact-based; the theory decides none.
- **L24:** d* is the computable reference, not the best step.
- **Owner divergence classes (E10 item 5):** as rev 6.1 (replay rule; "left R or may have"; "undetermined at K = 24/32"; (iii) needs steps known inside R, which these tools cannot establish).
- **Published optimizer unmodified:** only the constructor's two rates (lr_M, aux lr) are set. No code inside muon.py changes.

## Decision (R-H00)
- **Next decision this changes:** MF1's rate pair per loss (the settings stage 3 places Muon's step at) and MF2's side-by-side numbers. Labelled **"published Muon, unmodified; tuned on this bench, aux rate tuned"**.
- **Step A (aux sweep)** at lr_M = 0.02 (the best lr_M on both losses):
  - grid: CE {0.02, 0.04, 0.08, 0.16}; MSE {0.01, 0.02, 0.04, 0.08}; 3 seeds (5, 6, 7);
  - edge rule as rev 6.1: if the best is at an end, extend by ×2 up to 3 rates.
- **Step B (lr_M re-sweep)** at step A's aux rate: lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08}, 3 seeds, edge rule.
- **Step C (consistency):** at step B's lr_M, the aux rate ×0.5 and ×2 at 3 seeds.
  - If neither is lower by more than 2 paired SE, the pair is settled.
  - Otherwise steps A–C repeat once from the new pair.
  - If still not settled, report "rates interact; pair not settled" with the full grid, and stop. There is no third round.
- **Best** means lowest seed-mean held-out end/floor. A neighbour within 1 paired SE is labelled "preliminary" (AF3 precedent).
- **MF2:** equal-flop runs at the settled pair, as rev 6.1 (3 rates × 3 seeds × 2 losses at K_M ≈ 723).
- **Precision:** 2 paired SE, the measured resolution. **Stop condition:** the pair per loss (or "not settled"), the grids, and MF2.

## Needed? (R-H0)
- **R-H0a: NOT_ANSWERED.** No theory sets optimizer rates.
- **R-H0b: PARTLY_MEASURED.** Rev 6.1's sweep and aux check (above), and AF3 (torch Adam's rates, betas (0.9, 0.999)). Nothing at aux betas (0.8, 0.95) beyond the check.
- **R-H0c: NOT_DONE_BEFORE.** Movement: P6 continuing, no move.

## R-H0p self-check
- The options are two constructor rates of a published optimizer. No theory object is an option, and nothing is called best-step.
- References are side by side, with no ranking. End losses are fact-based.
- Divergences use rev 6.1's classes; no estimate is called R.

## Predictions (fact-based)
- CE aux settles at 0.08 (55%); MSE at 0.04 (50%).
- lr_M stays 0.02 at the new aux rate (60%).
- The pair settles within one repeat on both losses (65%).
- 0 diverged runs at aux ≤ 0.08 (85%); ≥ 1 at CE aux 0.16 or above (35%).

## Cost (matrix products only, AF4's count, the same as series_flops' convention; FLOP_RULING 2026-11-30)
- A Muon step is 5.193e8 flops (logged), so a 600-step run is 3.12e11.
- **Step A:** 24 runs, plus ≤ 18 edge runs.
- **Step B:** 30 runs, plus ≤ 18.
- **Step C:** 12 runs.
- One repeat of A–C: ≤ 120 more.
- **MF2:** 18 runs at K_M 723 (3.74e11 each).
- **Expected:** about 66 + 18 runs ≈ 2.7e13 flops. **Worst case:** about 240 runs ≈ 7.6e13. Replays: ≤ 5.4e12 each, expected 0.
- **Wall:** rev 6.1's sweeps took about 3 min each (one grid, 3 seeds, one loss). Expected about 20 min on one lane, worst case about 60 min. Timeout 90 min.
- **Compute:** one lane of an owner-approved node (account, QOS and time asked at the request). The gate, then check_repro, then the runs (the rev 6.1 smoke covers the code; no code change).
- **Code:** `sweepM.sh` gains an `AUXGRID` mode (the aux rate as the swept variable, lr_M fixed). It goes to a code audit, and its md5 is added to the provenance blocks.

## Lookups
- **Theory:** none sets rates; BEST_STEP L24, L191; ESTIMATORS E10.
- **Facts:** AF3, AF4, F1c, rev 6.1's sweep and aux logs.
- **Facts produced:** MF1 "published Muon, unmodified; tuned on this bench, aux rate tuned; 3 seeds; MSE preliminary" and MF2, for `knowledge/inbox/`.
