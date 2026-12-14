# Experimental set-up: summary (regenerated from the facts (`knowledge/facts/`, `Area: setup`) by the knowledge admin)

Facts about the bench, the data sets, the flop count and the measuring tools, rather than about one optimizer. Use this page to find things; take every number from the fact it cites [FL1, KG1, KG2, KG3].

## How flops are counted

- Matrix products only, in units of F = one forward pass on the batch (150994944 flops); elementwise arithmetic and held-out evaluation are not counted; wall time is not a flop count [FL1].
- Per step: SOAP 4.14 F, Adam 3 F, Muon 3.44 F; SOAP's figure is the count `run_soap` logs, not the matrix products published `soap.py` executes [FL1].
- OH1 v4 per step, design only: CE about 119.5 F, MSE about 969.9 F [FL1].

## Known gaps (open)

- Whether the 1024-sequence set D stands for the data: never checked; differences below about 1e-4 nats are not read [KG1].
- The root test has no validated error bound against R anywhere; its 24→32 gap (a self-consistency spread) is up to 12.5% at edge and solver points, against 2–9% at SOAP-sized steps [KG3, F18].
- The F13 path and the F18–F20 path give different losses at the same state and set seeds; KG2 gives the TF32 flag when the sets are drawn as the probable cause, from reading the code. `knowledge/SUMMARY.md` records that cause as found by the D1 diagnostic `d1_gpu_replay_diag` (in `knowledge/RUNS.md`), but KG2 has not been updated to say so. Numbers from the two paths are not compared [KG2].
