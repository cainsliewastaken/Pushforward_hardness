# Theory for this project

`../../best_step/BEST_STEP.md` is the one theory reference. Everything here builds on it and never contradicts it. Each statement is marked [exact] / [truncation: …, parameter] / [open].

- `TOOLS.md`: tools that use the explicit best step: T1, the derivative of the gap (exact statements and nuances); T2, other applications, listed but not yet derived.
- `DESIGN.md`: derivations M1–M4 (memory: the residual's law moved by a step, transport, the scalar gain, the half-batch noise lemma, the gain over time) and O1–O6 (the unconstrained order-1 step, its exact forms, the G-norm error, the scale of a direction, the order-k line step with the R cap, the ellipsoid cap). It was audited twice. Its §§4, 7 and 8 describe the design on hold as OH1 (`../active/ON_HOLD_2026-11-28.md`), not a current plan.
- `H1_removable_sources.md`: removable poles in the bench transformer. Under (N_LN), tanh and softmax poles are removed by the parameter-free LayerNorm (G′ fails there). The exact radius past them is $1/\hat m$, from the pole-cleared LayerNorm zeros: $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$ [exact]. G′ holds at final-LN zeros (E2) [exact], and boundary membership at final-LN zeros is decided (E3). G′ at inner-LN zeros is [open]. Merged 2026-11-28 (audit `../active/audits/s1b_v3_theory.md`).
