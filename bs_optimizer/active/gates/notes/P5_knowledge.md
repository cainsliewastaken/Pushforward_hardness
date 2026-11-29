# Knowledge admin gate: P5, P2's information/operator split on MSE (`held/active_admin/proposals/P5_split_on_mse.md`, rev 1), 2026-11-29
Calibration: PASS this session.

**R-H0b: not measured.** F20 is CE only. No MSE split exists.
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "**Labels:** measured; **1 seed (5), 2 states (CE θ_150 and θ_500, published SOAP, rate 0.025), CE only, preliminary**."

**Citations checked:**
- F14 holds (failures above 0.02).
- AF4 holds (Adam lower on CE, higher on MSE at equal flops).
- OH1 v2 holds (order-2 line ahead per step on MSE).
- F1c MSE 0.015 holds (preliminary).

**Row items:**
- **R-H2: one fix.** QUOTE: "early MSE steps of SOAP sit far outside the root-test estimate (median m 40–484 at steps 20–100, at failing rates)". F15's medians at failing rates are 157–484; 40.9 is a fine run (seed 5, rate 0.04), and the fine runs span 0.837–171. Those pairs are at rates 0.02–0.05, not at the tuned 0.015. Fix: "fine runs 0.837–171, failing runs 157–484 (F15, rates 0.02–0.05, steps 20–100, root-test estimate not validated this far out)".
- **R-H11 PASS.** Labelled 1 seed, 2 states, preliminary, MSE (large seed spread, F1c). Add "MSE preliminary" to the fact name.
- **R-H12: fix.** Lookups say "As P2". Name the facts: F1c, F14, F15, AF4, F20, and `active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`. Pin the MSE θ_150 and θ_500 state md5s and state that their held-out losses reproduce F1c's MSE seed-5 values. If corner a is rescaled into the region, the fact must say so (P5 already plans this).
- **R-H14 PASS.**
- **R-S1 PASS.**
- **R-S2 PASS.**

R-H0b: NOT_MEASURED
ROW: PASS
