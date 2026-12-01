# Muon: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-30)

Use this page to find things; take every number from the fact it cites [MF3, MF1].

## What it is and what it does on the bench

- Published Muon (`SingleDeviceMuonWithAuxAdam`, unmodified), lr_M and its auxiliary Adam rate tuned jointly at 3 seeds, 600 steps, both pairs settled in round 1: CE lr_M 0.04, aux 0.16 (mean 1.1957); MSE lr_M 0.04, aux 0.08 (mean 2.5458). MF3 supersedes MF1 as the tuned record; MF1's cells remain as measured [MF3, MF1].
- Neither pair is preliminary under the contract's 1-SE rule, but the lr_M choice is narrow on both losses: 0.04 against 0.02 is +0.0029 (se 0.0024) on CE and +0.1182 (se 0.0992) on MSE, 2 of 3 seeds each [MF3].
- The auxiliary rate matters far more than lr_M: at lr_M 0.02, CE goes from 1.4028 to 1.1986 across aux 0.01 to 0.16, and MSE from 13.4774 to 2.6641 across aux 0.005 to 0.08 [MF3].
- The two rates interact on MSE: aux 0.16 gives 8.4938 at lr_M 0.04 but 2.9650 at lr_M 0.02 [MF3].
- Training flops per 600-step run are 3.116e11, against SOAP's 3.753e11 (ratio 0.8303), matrix products only [MF3].

## Side by side (per step, 600 steps each; not equal-flop, which is MF2, not yet a fact; numbers per flop, not a ranking)

- CE: Muon 1.1957; SOAP 1.3419; Adam 1.3748 [MF3].
- MSE: Muon 2.5458; SOAP 10.8754; Adam 16.2942 [MF3].
- Muon minus SOAP per step: CE −0.1462 (se 0.0097), MSE −8.3296 (se 0.8448), all 3 seeds [MF3].

## Unexplained, and the open task that covers it

- Why the auxiliary Adam rate moves Muon's end loss far more than lr_M does: no task explains it; P6 only measured it [MF3]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R8)
- Why Muon's end loss per step is below SOAP's on both losses at the tuned pairs (Muon minus SOAP CE −0.1462, se 0.0097; MSE −8.3296, se 0.8448; 3/3 seeds; not equal-flop): no task asks why [MF3]. REQUESTED: active/inbox/2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md (R9)
- Why the MSE end loss depends on the interaction of lr_M and the aux rate (aux 0.16: 8.4938 at lr_M 0.04, 2.9650 at lr_M 0.02): no task asks why [MF3]. REQUESTED: active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md (R11)
