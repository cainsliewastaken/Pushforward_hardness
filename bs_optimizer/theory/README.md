# Theory for this project

`../../best_step/BEST_STEP.md` is the one theory reference. Everything here builds on it and never contradicts it. Each statement is marked [exact] / [truncation: …, parameter] / [open].

- `TOOLS.md`: tools that use the explicit best step: T1, the derivative of the gap (exact statements and nuances); T2, other applications, listed but not yet derived.
- `DESIGN.md`: derivations M1–M4 (memory: the residual's law moved by a step, transport, the scalar gain, the half-batch noise lemma, the gain over time) and O1–O6 (the unconstrained order-1 step, its exact forms, the G-norm error, the scale of a direction, the order-k line step with the R cap, the ellipsoid cap). It was audited twice. Its §§4, 7 and 8 describe the design on hold as OH1 (`../active/ON_HOLD_2026-11-28.md`), not a current plan.
- `H1_removable_sources.md`: removable poles in the bench transformer. Under (N_LN), tanh and softmax poles are removed by the parameter-free LayerNorm (G′ fails there). The exact radius past them is $1/\hat m$, from the pole-cleared LayerNorm zeros: $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$ [exact]. G′ holds at final-LN zeros (E2) [exact], and boundary membership at final-LN zeros is decided (E3). G′ at inner-LN zeros is [open]. Merged 2026-11-28 (audit `../active/audits/s1b_v3_theory.md`).
- `ESTIMATORS.md` (merged 2026-11-29, theory admin): estimators of the theory's quantities, checked against their definitions:
  - E1: ς² from one batch with |B|−1 degrees of freedom [exact];
  - E2: a scale read on the next training batch breaks M1–M3's setting [exact];
  - E3: the clipped single-reading gain's bias and effective weight, 0.15/0.48 and 0.36/0.64 at χ = 0 [exact under a Gaussian model];
  - E4: ratios of sums and pooling [truncation];
  - E5: re-evaluated past-batch gradients are not unbiased [exact; size open];
  - E6: decrease against the number of readings [truncation];
  - E7: a series line model outside its radius [exact];
  - E8: rays compared inside a binding region [open].
  - E10: the cap is the edge of R, part of the target and not an option; whether it binds is computed; a step inside R cannot diverge, and every divergence is classified (left R, or inside R: estimator, numerics, or a contradiction under R-H7) [exact] (merged 2026-11-29, theory admin instance 5).
- `ACCOUNTS.md` (merged 2026-11-29): theory accounts of measured results (A3, A5, A2, the OH1-r3 gain miss, A1 stage 3), all [open], from `inbox/merged/2026-11-29_theory-admin_accounts-A2-A3-A5.md` and the theory admin's after-run notes; corrections C1–C4 (admissible A5 seeds, the 2–9% label at F20's corners, three scored OH1 measurements, the provenance-flagged step-1 runs) merged from `inbox/merged/2026-11-29_1600_theory-admin5_corrections-knowledge-flags.md` (theory admin instance 5).
- **History, not theory:** `inbox/merged/2026-11-28_2200_worker_A1-T-asym-derivation.md` (worker, 2026-11-28; the A1-T-asym derivation of the read-out series' singularities and the root test's response). Filed under closed task C9 (`../closed/README.md#c9`), with C9's status unchanged. It was never audited by the theory admin and no statement of it is adopted here; the estimator facts in use are H1 §4 (Lemma E0 bias factors, the Darboux prediction) and ACCOUNTS (7) (the measured 24→32 changes). Merged as history by theory admin instance 5, 2026-11-29.
