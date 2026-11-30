# Muon: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-30)

Use this page to find things; take every number from the fact it cites [MF1].

## What it is and what it does on the bench

- Published Muon (`SingleDeviceMuonWithAuxAdam`, unmodified) is a reference point, tuned at 3 seeds at 600 steps: CE 0.02 (mean 1.3314); MSE 0.02 (mean 11.0513), preliminary [MF1].
- Its auxiliary Adam rate is fixed per loss (CE 0.02, MSE 0.01) and not swept, so MF1 is conditional on it [MF1].
- Training flops per 600-step run are 3.116e11, against SOAP's 3.753e11 (ratio 0.8303), matrix products only [MF1].

## Side by side (numbers per flop, not a ranking)

- CE: Muon 1.3314 at 3.116e11; SOAP 1.3419 at 3.753e11; Adam 1.3225 at 3.714e11 (828 steps) [MF1].
- MSE (preliminary): Muon 11.0513; SOAP 10.8754; Adam 11.9150 [MF1].
- Per step, CE: Muon minus SOAP is −0.0105 (se 0.0018), all 3 seeds; this is not an equal-flop comparison [MF1].

## Unexplained, and the open task that covers it

- Why Muon's CE end loss per step is below SOAP's: an active/ task is needed (P6's equal-flop stage, MF2, covers only the comparison) [MF1].
