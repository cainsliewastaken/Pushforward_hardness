# Design ledger: the choices in our optimizer's step

Owner, 2026-12-14 (prompts 150-151): "How can we better design this to be more focused on the actual questions we need
to answer. As it sounds, none of this is really going to help us get a better optimizer. It seems like you are just
getting tunnel vision on existing optimizers that don't help at all. I think we need a better prompt for the experts wrt
proposing new tasks." / "yes, put them in and park the why tasks".

What this file is for. Every task serves a row here: it changes that row's choice, or answers a question that chooses
between the row's named options. Code checks it:
- a proposal (`propose_next`) names a row, `DS-<n>: ...`, or proposes a new one, `DS-new: <change>` (code appends the
  row as a candidate and commits it);
- an unexplained difference or a missed prediction becomes a task only when its answer would change a row's choice;
  otherwise it is recorded PARKED in the fact or score record and gets no task;
- a task inherits its parent's row one level deeper; a task more than 2 levels below its row's design task is created
  PARKED. A parked task gets no jobs; `unpark` with a row id brings it back.
- A published optimizer (SOAP, Adam, Muon) is measured only as a reference beside a design arm (CHARTER §1).
- A design choice is decided by a full training run of accuracy per flop, not by one-step readings: BGKSTEP's derived
  gain won one step at a time and ended +24.01 × floor behind the fixed gain over its own MSE run at t = 100 [DF88].

Rows are kept by the coordinator and by code (DS-new). A row's status is one of: open (the decision is being worked on),
candidate (proposed, no test yet), decided (with the deciding fact).

| id | choice in our step | current setting | options | evidence so far | what decides it | status |
|---|---|---|---|---|---|---|
| DS-1 | Memory: how the carried prior m⁻ and the new reading combine (the gain, and what is carried) | OH1 v4: fixed gain 0.1 (arm 1); derived pooled gain ppool (arm 2) | fixed 0.1; derived per step; a larger fixed level (one-step best 0.33-0.50 [DF67]); a prior that is damped or sign-corrected when the previous step overshot | derived gain ends behind on MSE (11.35 against 3.99 × floor [DF39]), ties on CE [DF42]; the gain's level carries the MSE gap [DF26]; the fixed arm's carried-prior norm falls 31.3 → 1.84 while the derived arm's stays 11.5-24.6 [DF88]; the prior's sign is set by the previous step going past F's line minimum [DF115] | why the derived gain wins per step and loses over its own run, then a full run of the change that answer points to | open (first, owner 2026-12-14) |
| DS-2 | Step scale: the numerator of the scale along the step | self-projection numerator, capped | self-projection; the independent numerator η_D | self-projection is cap-set and raises the F loss [DF9, DF10]; η_D is never capped and lowers it (4 batches) [DF6] | a full run with η_D against the current scale | open |
| DS-3 | Transport of the prior to the new state | off in OH1 v4 | none; order-1 GN-diagonal transport (D6) | transport arms (b) decrease 3-15% more than (a) at η_D, no SE [DF6]; transport with the pooled gain ends far lower on MSE at two rates, blows up with the fixed gain [DF51, DF53] | D6's comparison, then a full run | open |
| DS-4 | Operator: lagged operator and its projection | 6-round projection; lag L = 10 fallback | lag L; 6-round against direct projection; damping of the Kronecker operator | direct projection needed (ê 0.29 / 0.71 at L = 5 / 10) [DF66, DF100]; lag error grows with L [DF40] | the per-flop value of a lagged operator at the chosen projection, in a full run | open |
| DS-5 | The SOAP-basis base: second-moment handling in the basis | `bso.py` variant (permuted second moment) | permuted second moment; M∘M rotation; published SOAP's handling | the variant ends below published SOAP on CE (1.350 / 1.310 / 1.336 against 1.470 / 1.428 / 1.458), mixed on MSE [DF107]; permuted beats rotated per step at 132 of 135 reads [DF117] | which handling choice is needed for the variant not to stall (A4.u3) | open |
| DS-6 | The update's form per flop (DERIV) | - | DERIV's derivation stages | theory §5 | DERIV's state decision | open |
| DS-7 | One step scale or one per parameter group | one scale | one scale; two scales (matrix / aux groups) | two scales gain little: W/dec 0.024 / 0.048 on MSE (outcome B, one scale) [DF85]; indeterminate on CE [DF102] | - | decided: one scale [DF85] |
| DS-8 | Order of the line scale | order 1 | order 1; order 2 | LSORD: keep order 1 | - | decided: order 1 (LSORD) |
| DS-9 | Batches re-read per step | K = 1 | K seen batches | per flop K = 1 at both states [DF43] | - | decided: K = 1 [DF43] |
