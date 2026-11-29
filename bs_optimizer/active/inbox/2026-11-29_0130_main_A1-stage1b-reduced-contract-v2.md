# A1 stage 1b (reduced): the lowest loss inside Theorem 3's guaranteed region, at one SOAP state

Written by the main agent (worker role, charter §7 hybrid rule), 2026-11-29. Replaces the edge-certification plan of contracts v1–v3.1 (stopped by the owner, `closed/README.md` C10). **v2** applies the v1 audits (`active/audits/s1b_reduced_{active,theory,knowledge,closed}.md`): the name and labels (knowledge K-B1, closed R-H11), the edge label and the active-set check (theory F1, F2), the lower-bound reading, the inconclusive branch, the flop figure and the end-point check (active notes), and the provenance pins (knowledge notes). Unaudited as v2.

## Decision (R-H00)
- **Next decision this changes:** whether the gap between SOAP's one-step decrease and the attainable one at this state is large enough to be worth explaining with the ladder (stage 2) and the information/operator/order split (stage 3), and whether the lowest point found is limited by the edge of S (below). The result is a **lower bound** on the attainable one-step decrease, since S is a subset of R (in this model R can be larger, `theory/H1_removable_sources.md`).
- **Precision that decision needs:** the attainable decrease on D to about 10% relative; "on the edge or not" as a yes/no. Not the edge of R to better than a few percent.
- **Expected effort: medium**, because the code for $\max_u r_u$ exists (`bench/srcR.py`, uncertified path) and the starts and state are saved; one solve per start on one login node.
- **Stop condition:** a lowest-loss point whose decrease on D is stable to 10% across the starts, with the optimality check below passing or failing clearly. No further tightening.
- **Inconclusive branch:** if the starts disagree by more than 10%, or the check neither passes nor fails clearly, the run stops and the result goes to the owner as inconclusive, with the numbers. It is not tightened by a new task.

## Needed? (R-H0a–c)
- **Theory:** BEST_STEP Theorem 5 defines the best step; Theorem 3.2 gives $\{\max_ur_u<1\}\subseteq R$ exactly, by homogeneity $r_u(sd)=s\,r_u(d)$ (Theorem 3.1). The theory does not give the minimiser; it is computed. The region is a guaranteed subset of R, not R (in this pre-LN model R can be larger, `theory/H1_removable_sources.md`).
- **Knowledge:** F8's `lbmin` and the stage 1a pilot used the linearised or root-test estimate of R and an unconverged solve; by the owner's decision older work is redone, not reused (charter §2). Facts F10–F13 give the starts only.
- **Closed:** C9 (root test as the edge) and C10 (exact-R certification) are respected: the root test is not used, and no certification is attempted.
- **So the task is:** a computation of the minimiser of the real loss on a guaranteed subset of R.

## What is computed
- **State:** CE, published SOAP at rate 0.025, seed 5, $\theta_{150}$ (`$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/theta_150.pt`, md5 from that run's manifest). **Data:** D (seed 31001, 1024 sequences) for the solve, F (seed 31002, 2048 sequences) for scoring, as in 1a.
- **Region:** $S=\{d:\ m(d)<1\}$ with $m(d)=\max_u r_u(d)$ over all sources (tanh, attention softmax denominators, LayerNorm variances), $r_u=1/|\tau_u|$, $\tau_u$ the nearest complex zero of each source's input found by `srcR.py`'s Newton with series seeds (no argument-principle count, no G′ test). **[exact as a definition; the numerical root-finding is not certified, labelled as such]**
- **Solve:** minimise $L_D(d)$ over $S$ by L-BFGS (as in `a1s1a.py`), with feasibility kept by exact homogeneity: when an iterate has $m(d)\ge 1$, it is replaced by $d/(m(d)(1+10^{-3}))$. Starts: 0, $d_{\rm SOAP}$, `lbmin`, pcg2 (the saved 1a starts, each rescaled into $S$ the same way).
- **Optimality check:** interior if $m<0.999$ at the end, then $\|\nabla L_D\|$ relative to its start value; on the edge otherwise, then a non-negative least-squares fit of $-\nabla L_D$ on the gradients $\nabla r_u$ of the active sources (those within $10^{-3}$ of $m$; condition (S) as in `srcR.py`), reporting the relative residual and the multipliers (as `a1s1b.py`'s `nnls`). A single angle against $\nabla m$ is not used, since it fails wrongly when sources are near-tied.
- **End-point check against a missed zero:** at each end point, one argument-principle count on the circle $|\tau|=1$ (`srcR.circle_count`, no second circle): no source zero inside means the end point is in S. This is a check of the one reported point, not a certification of the region.
- **Edge label:** if the attaining source at the end is a tanh or attention-softmax source, the point is labelled "on the edge of S only; R is larger there" (H1 Corollary: those poles are removable in the outputs).
- **Reported:** per start, $L_D$, $L_F$, $m$, edge yes/no, the optimality check, which source type attains $m$; SOAP's decrease on D and on F as absolute numbers (on D it was an increase, F13) and on F as a fraction of the lowest found. **Name:** "lowest found in {m<1} (Theorem 3.2 subset of R; zeros by Newton, not certified; stand-in for the best step; 1 seed, 1 state, preliminary)". Every fact it produces carries "1 seed, 1 state, preliminary". Never "d*".

## Predictions (frozen when this file is committed)
- **Theory admin** (`active/audits/s1b_reduced_theory.md`, for this region): the edge is active (95%), set by a final-LayerNorm zero next to a tanh1 pole (75%); lowest $L_D$ about 2.78 (decrease 0.26 nats); decrease on F about 0.11; SOAP's decrease on F about 0.3% of it; the optimality check passes at 2 or more of 4 starts (55%). (Its earlier 2.78 was for the larger region $\{\hat m<1\}$; the theory admin restates it for S.)
- **Main agent:** the four starts agree on $L_D$ to within 0.05 nats (60%).

## Cost and compute
- From the 1a pilot and the 1b code audit's re-projection: one $m(d)$ evaluation on D about 3 s; L-BFGS at most 200 iterations per start with a few evaluations each: about 0.5–1 h in total for 4 starts; about 5e14–1.5e15 flops (corrected by the active audit). One login node through `runq.sh`, no Slurm. A smoke test first (N = 64, 5 iterations), whose projection gates the run. Hard stop at 2 h (a `timeout` around the program, with partial results written per start). A short code audit of the changed code and the caps before the smoke test.
- Needs the owner's yes before it runs (longer than a light run).

## Provenance
- As in `run_a1s1a.sh`: clean tree, check_repro end/floor 1.3642 with a log newer than the HEAD commit, md5s of every script, input and this contract at start and end, the import subset check. Pinned: the 1a `results.json` (b4d0304246309797baa13dc571fe59bc) and this contract's md5; the wrapper aborts if either differs.

## Lookups
- Theory: BEST_STEP Theorems 3.1, 3.2, 5, condition (S); `theory/H1_removable_sources.md` (why S is a subset). Facts: F10–F13 (starts). Tried before: C9, C10, F8, the 1a pilot. Movement history: A1 (STATUS.json). Code reused: `bench/srcR.py` (`evaluate` with `certify=False`, `theorem3_inv_m`), `bench/a1s1a.py` (L-BFGS, starts).
