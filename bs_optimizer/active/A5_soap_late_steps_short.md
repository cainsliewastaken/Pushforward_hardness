# A5. Explain why SOAP's late steps on CE are short of their line optimum

**Status:** proposed (opened by the knowledge admin, 2026-11-28). Not audited, not approved to run.

## What is unexplained (knowledge F3)
At CE rate 0.02, from step 505 on, the line optimum of SOAP's actual step is 1.9 up to 8 times the step SOAP takes (the grid top), against 0.59–1.33 mid-run. The linear decay of the rate is the obvious suspect; no theory account is recorded.

## Why it matters
If SOAP under-steps late in training at its tuned rate, part of its accuracy per flop is lost to its schedule. BEST_STEP Theorem 5 defines the best step at each state, with no schedule. The rate schedule is one of the settings TOOLS.md T1 could determine.

## Plan
To be written as a contract. It must first re-measure F3 at the tuned rate (0.025) and at 3 seeds.
