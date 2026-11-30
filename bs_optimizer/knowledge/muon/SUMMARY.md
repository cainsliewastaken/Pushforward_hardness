# Muon: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-30)

Use this page to find things; take every number from the fact it cites [MF1].

## What it is and what it does on the bench

- Published Muon (`SingleDeviceMuonWithAuxAdam`, unmodified), lr_M swept at 3 seeds at 600 steps with the auxiliary Adam rate fixed: CE 0.02 (mean 1.3314); MSE 0.02 (mean 11.0513), preliminary. It is **not a tuned Muon**: the auxiliary rate moves the end loss far more (CE 1.2105 at aux 0.08; MSE 3.4709 at aux 0.04) and is not settled [MF1].
- Its auxiliary Adam rate is fixed per loss (CE 0.02, MSE 0.01) and not swept, so MF1 is conditional on it [MF1].
- Training flops per 600-step run are 3.116e11, against SOAP's 3.753e11 (ratio 0.8303), matrix products only [MF1].

## Side by side (numbers per flop, not a ranking)

- CE: Muon 1.3314 at 3.116e11; SOAP 1.3419 at 3.753e11; Adam 1.3225 at 3.714e11 (828 steps) [MF1].
- MSE (preliminary): Muon 11.0513; SOAP 10.8754; Adam 11.9150 [MF1].
- Per step, CE: Muon minus SOAP is −0.0105 (se 0.0018), all 3 seeds; this is not an equal-flop comparison [MF1].

## Unexplained, and the open task that covers it

- Muon is not tuned until its auxiliary Adam rate is swept jointly with lr_M; no comparison with SOAP or Adam is read until then [MF1].
- Why the auxiliary Adam rate moves Muon's end loss far more than lr_M does: no task explains it; the joint tuning (gate P6, contract rev 7 blocked for one fix round) only measures it [MF1]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R8)
- Why Muon's CE end loss per step is below SOAP's (Muon minus SOAP −0.0105, se 0.0018, 3/3 seeds; MSE within 2 paired SE), at a Muon that is not tuned: P6 decides only whether the difference survives tuning; no task asks why [MF1]. REQUESTED: active/inbox/2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md (R9)
