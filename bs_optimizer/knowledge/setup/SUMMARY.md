# Experimental set-up: summary (regenerated from the facts (`knowledge/facts/`, `Area: setup`) by the knowledge admin)

Facts about the bench, the data sets, the flop count and the measuring tools, rather than about one optimizer. Use this page to find things; take every number from the fact it cites [FL1, KG1, KG2, KG3].

## Cost on the BENCH2 problems (timing lines; preliminary)

- On a shared login A100, one 50-step run each: s/step SOAP 0.0336 / 0.1425 / 0.0468, Adam 0.0129 / 0.0587 / 0.0189, Muon 0.0195 / 0.0940 / 0.0250 on CIFAR-100 / FineWeb-Edu / KS_var; F/step between 3.0000 and 3.1750, SOAP's factor update not counted; wall time is not a flop count [F26, FL1].

## How flops are counted

- Matrix products only, in units of F = one forward pass on the batch (150994944 flops); elementwise arithmetic and held-out evaluation are not counted; wall time is not a flop count [FL1].
- Per step: SOAP 4.14 F, Adam 3 F, Muon 3.44 F; SOAP's figure is the count `run_soap` logs, not the matrix products published `soap.py` executes [FL1].
- OH1 v4 per step, design only: CE about 119.5 F, MSE about 969.9 F [FL1].

## Implementation choices in `bench/bso.py` (the re-implementation's code, not published SOAP)

Read from `bench/bso.py` as of commit 1d382e4; the commit the bso.py grid runs used is not recorded [DF54]. First stated in the theory file's old section on these choices (`bs_optimizer/theory/THEORY.md` as of commit bb998bf). The constants are in the code at the lines given and are not measured numbers.

- Pseudo-inverse rank rule (L354-L356): a direction whose eigenvalue estimate is not above the larger tensor dimension × the float type's machine epsilon × the largest eigenvalue estimate is treated as null and not moved; the control option `epsrel` replaces this rule by a relative floor (L352-L353); the capped `gncap` preconditioner applies the same tolerance to its shifted denominator (L385-L386) [DF54].
- The old theory section says the unconstrained order-1 step diverged at step 1 without the rank rule; no fact or run log recording that divergence was found, so it stands as a statement, not a measurement [DF54].
- Line search of the `line` rate (L405-L419): a log-spaced grid of step scales spanning six decades up to just under the estimated radius along the direction (the margin is a numerical guard on the estimate, not part of the theory's step), with a fallback upper end when that estimate is infinite [DF54].
- Golden-section refinement (L420-L426): a fixed number of iterations between the neighbours of the best grid point; the returned scale is zero if no grid value is below the starting loss; every objective evaluation enters the flop count (L428) [DF54].
- The batch-only radius and its measured scope are recorded under F21, not repeated here [F21].

## Known gaps (open)

- Whether the 1024-sequence set D stands for the data: never checked; differences below about 1e-4 nats are not read [KG1].
- The root test has no validated error bound against R anywhere; its 24→32 gap (a self-consistency spread) is up to 12.5% at edge and solver points, against 2–9% at SOAP-sized steps [KG3, F18].
- The F13 path and the F18–F20 path give different losses at the same state and set seeds; KG2 gives the TF32 flag when the sets are drawn as the probable cause, from reading the code. `knowledge/SUMMARY.md` records that cause as found by the D1 diagnostic `d1_gpu_replay_diag` (in `knowledge/RUNS.md`), but KG2 has not been updated to say so. Numbers from the two paths are not compared [KG2].
