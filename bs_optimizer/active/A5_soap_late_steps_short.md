# A5. Explain why SOAP's late steps on CE are short of their line optimum

**Status:** proposed (opened by the knowledge admin, 2026-11-28). Not audited, not approved to run.

## What is unexplained (knowledge F3)
At CE rate 0.02, from step 505 on, the line optimum of SOAP's actual step is 1.9 up to 8 times the step SOAP takes (the grid top), against 0.59–1.33 mid-run. The linear decay of the rate is the obvious suspect; no theory account is recorded.

## Why it matters
If SOAP under-steps late in training at its tuned rate, part of its accuracy per flop is lost to its schedule. BEST_STEP Theorem 5 defines the best step at each state, with no schedule. The rate schedule is one of the settings TOOLS.md T1 could determine.

## Plan
To be written as a contract. It must first re-measure F3 at the tuned rate (0.025) and at 3 seeds.
- **The contract:** `active/inbox/2026-11-29_worker_A5-contract-v1.md`. Active audit: BLOCK on one line, the `edge_lin` grid cap (`audits/a5_v1_active.md`).
- **Its scope:** explanation only (charter §3 stage 3). No setting is tuned. A tail-rate design would be a separate stage-4 proposal, and would need the owner's view (OH6).

## Overlaps (active admin, 2026-11-29)
- **A6:** A5's stage 1 produces F3 on CE at the tuned rate. A6 cites it and does not rerun it. F3 on MSE stays in A6.
- **A3:** A3's stage 2a measures the same SOAP-CE line optima at the same rate and seeds (reworded 2026-11-29 after `audits/backlog_fix_active2.md` Step 3).
  - **A5 supplies SOAP-CE line optima to A3.** A3 adds its own m(d) evaluations at A5's saved checkpoints.
  - If A3 runs first, it supplies A5 only if it uses A5's protocol: a disjoint scoring set, A5's checkpoint spacing, and A5's grid.
  - The "no `edge_lin` cap" in A6's and A3's notes holds for A5 only once **A5 v2 removes the cap** (v1 is blocked on it).
