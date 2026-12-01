# bs_optimizer

Before any work here, in this order:
1. Read CHARTER.md, ../best_step/BEST_STEP.md and ../feature_learning/NERSC/fl_experiments/USER_RULES.md in full (workers on active tasks: also WORKER_GUIDE.md), then STATUS.json, the last entries of PROGRESS.md, and the parts of knowledge/, active/, closed/ and theory/ that your task touches.
2. Write your restatement (CHARTER section 6) and wait for it to be checked.
3. Before your first GPU run, run bench/check_repro.sh; it must print REPRO OK.

Exception (owner, 2026-11-30, SWARM_SETUP §0 "Lean coordinator, lean administrators, experts"): the lean coordinator and the lean administrators skip steps 1–3; their calibrated expert sessions hold that reading, and every rule-bearing job runs as a fork of the expert.

CHARTER.md outranks every other note in this folder.
