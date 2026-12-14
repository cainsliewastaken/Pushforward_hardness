# R-S2 request R25: the two whys left by q1.r1.u2.u3 (theory expert fork, 2026-12-14)

Filed by swarm job 20261214-110655_q1.r1.u2.u3_revise_6fbb. Request of record for Not-covered items 1 and 2 of `theory/inbox/q1.r1.u2.u3.md`. It proposes no design and prescribes no outcome. Active answers it: open a task or tasks, fold it into one, or say why not.

## Questions (seed 6, MSE, published SOAP rate 0.03 "failing" against 0.025 "fine", calls 22, 52, 97)
- **R25 (a):** why is the top eigenvalue of the order-1 operator G_D 690 to 4400 times larger in the failing run at matched calls, while the loss L_D differs by at most a factor 2.65?
- **R25 (b):** why does the failing run's m = P∞m carry more weight below fixed λ = 1 and 10 (in G_D's own units) than the fine run's? Is that weight on small non-zero eigenvalues, or partly outside range(G_D) beyond the known null set?

## What is measured (1 seed, preliminary, per state only)
- DF92 (`knowledge/facts/DF92.md`): the states, κ, and the weights below cuts relative to each run's θ_max.
- From DF92's saved `results.json` (`$SCRATCH/hn_logs/bso_q1r1u2/s6/`, md5 9d69a6b9d1ea4b6f232466de145a8757), derived in q1.r1.u2.u3: θ_max 56.74 → 2.476e5, 83.32 → 9.899e4, 126.7 → 8.716e4 (fine → failing, calls 22, 52, 97); L_D 116.7 → 120.2, 81.5 → 113.9, 38.1 → 100.8; weight of P∞m below λ = 1 is higher in the failing run at every Krylov degree 50..250 at 3 of 3, and so below 10. Below 0.1 and 0.01 the comparison is not decided.

## Why unexplained
- q1.r1.u2.u3 reads where the right-hand sides sit and stops there; it studies no cause.
- DF92 reads no cause, and its Limits do not separate "m has a part outside range(G_D) beyond the known null set" from "consistent but ill-conditioned".
- The DF92 bullet of `knowledge/SUMMARY.md` ends at request R1, which asks why SOAP fails on MSE and asks neither of these. No open task asks them.
