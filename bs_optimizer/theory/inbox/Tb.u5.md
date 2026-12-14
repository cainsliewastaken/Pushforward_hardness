# Tb.u5: why published SOAP's late CE steps are short of their line optimum while tuned Muon's whole step at state 500 is longer than its own

Drafted by the theory expert (job 20261214-033139_Tb.u5_draft_7f6c). Opened by `bs_optimizer/records/facts/tb_ce.json`, difference 2. Unaudited. A derivation from saved output: no run, no code.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

SOAP and Muon are reference points measured to understand a scale effect; no ranking. CE only.

## Decision (R-H00)
Next decision: whether this difference calls for a measurement or a design change (a schedule factor or a per-optimizer correction on a design's scale), or none.
Precision: the sign of (rate used − line-optimal rate) at the compared states; levels to a factor 1.5.
Effort: small (arithmetic on the saved A5 output and on DF70; CPU, seconds).
Result: **none.** A design takes its scale per step from the line optimum (Theorem 2.4) with no schedule factor, so the mechanism below does not enter it.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theory gives the one-step scale of a direction (`theory/THEORY.md` L157) and nothing about more than one step, so nothing about which fixed rate and schedule end best (`theory/THEORY.md` L848). The split in item 1 is an identity.
R-H0b knowledge: partly. F3 (`knowledge/facts/F3.md`), F16 (`knowledge/facts/F16.md`) and DF70 (`knowledge/facts/DF70.md`) measure s_line. None writes it as a line-optimal rate against the schedule, and none compares the two optimizers.
R-H0c closed: not_tried. A3, the nearest closed row (Adam, CE against MSE, `closed/INDEX.md` L24), was closed without its line-optimum test.

## Derivation
1. **[exact]** At a fixed network and optimizer state the published step is linear in the rate (weight decay 0: `bench/a5_line.py` L104 for SOAP, `bench/bso.py` L554–L555 for Muon, whose two rates are scaled together). So with η_k = η0·φ_k the rate used (φ_k = 1 − (k−1)/600, linear decay) and η†_k the line-optimal rate along the same step,
   s_line(k) = η†_k / η_k = (η†_k/η0) / φ_k.
   "Short" means φ_k < η†_k/η0; "long" means φ_k > η†_k/η0. The sign at one state is a comparison of the schedule with one number of that state and direction.
2. **SOAP [measured, saved A5 output, 3 seeds 5, 6, 7, η0 = 0.025; preliminary as F16].** η†_k is the field `eta_line` (= s_A·η_k) of `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s{5,6,7}.json` (md5 85436eb1, 0ab8f6ba, 32c2adc6). Medians of 10 checkpoints per band:

   | steps | η†/η0, seeds 5 / 6 / 7 | φ in the band | checkpoints short, of 10 |
   |---|---|---|---|
   | 105–195 | 0.59 / 0.56 / 0.61 | 0.83–0.68 | 0 / 2 / 0 |
   | 205–295 | 0.42 / 0.40 / 0.49 | 0.66–0.51 | 2 / 1 / 1 |
   | 305–395 | 0.29 / 0.34 / 0.37 | 0.49–0.34 | 2 / 1 / 1 |
   | 405–495 | 0.25 / 0.29 / 0.24 | 0.33–0.18 | 3 / 5 / 5 |
   | 505–595 | 0.26 / 0.24 / 0.30 | 0.16–0.01 | 10 / 10 / 10 |

   η† falls by about 2 to 2.5 over the run and then holds near 0.25·η0, while φ goes on to 0. The late s_line (1.7 to 2.4 at step 505, 34 to 40 at step 595) is mainly the schedule: η† at steps 505–595 ranges over less than a factor 3 while φ falls by a factor 16.
3. **Muon [measured, DF70, 1 seed, preliminary; `knowledge/facts/DF70.md`].** s_line(d) 0.3522 at state 150 (φ = 0.75) and 0.5287 at state 500 (φ = 1/6). So η†/η0 = 0.264 and 0.088 by item 1.
4. **The comparison.** At the same stage of the schedule (φ ≈ 0.16–0.18), SOAP's η†/η0 is 0.22 to 0.31 (step 495, three seeds), above φ: short. Muon's is 0.088, below φ: long. Both optimizers' η†/η0 fall between the early and the late state (SOAP 0.59 → 0.26, Muon 0.264 → 0.088). The difference is the level: relative to its own tuned η0, Muon's line optimum is 2.5 to 3.5 times lower than SOAP's, so the same decay has not yet brought Muon's rate below it.

## What this does not explain, and why no task follows
- **Why the tuned η0 sits where it does** (about 1.7 times SOAP's line-optimal rate near step 150, about 4 times Muon's at state 150). η0 is chosen by the end loss over 600 steps (F1c, MF3); BEST_STEP §8 reaches nothing of that, and F17 found that taking SOAP's tail steps at their line optimum raised the end loss. No design reads η0.
- **Why η† falls over the run.** It is the line optimum of a noisy step along the optimizer's own direction (Proposition 5.10's s* is its expected-value counterpart); its change over steps is not derived. No decision reads it, since a design reads its scale at each state.
- **Limits of the readings.** Not like for like: other trajectories; SOAP's line optimum is on an uncapped grid with membership in R not checked (F16), Muon's is inside 0.999·ρ̂32 and not cap-set (DF70). Muon has one seed and two states. CE only. The numbers carry no statement about the loss after more than one step.

## Reading rule and revive triggers
Closed as decided: the difference is the decay schedule against each optimizer's line-optimal rate in units of its own η0: above the schedule's factor for late SOAP (short), below it for Muon at state 500 (long), per item 1. It opens again if (T1) a design contract multiplies its per-step scale by a schedule factor (`bench/bso.py` `decay=1`, or `eta='sched'` on a design arm), or (T2) Tb's k = 300 or MSE full run gives an s_line that item 1 cannot state (a capped or uncomputable line optimum on the whole step).

## Done means
This note is signed; Tb.u5 closes from the saved output; the knowledge record cites items 1–4 for the SOAP/Muon line of `knowledge/SUMMARY.md`. R16 (Adam) is not answered here.

## Recompute (CPU, seconds)
`python3 -I -c` over the three json files: for each row, `eta_line / 0.025`, grouped into the bands of item 2; `s_A > 1` counts the short checkpoints.

## Lookups
Theory relied on: Theorem 2.4, Proposition 5.10. Facts: F1c, F3, F16, F17, DF70, MF3. Tried before: A3 (closed, not run), A5. Movement: first contract for this difference.
