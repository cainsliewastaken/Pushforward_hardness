# A1 stage 1b (reduced): the lowest loss inside Theorem 3's guaranteed region, at one SOAP state

Written by the main agent (worker role, charter §7 hybrid rule), 2026-11-29. Replaces the edge-certification plan of contracts v1–v3.1 (stopped by the owner, `closed/inbox/2026-11-28_main_C10_exactR_stage1b.md`). Unaudited.

## Decision (R-H00)
- **Next decision this changes:** whether the gap between SOAP's one-step decrease and the attainable one at this state is large enough to be worth explaining with the ladder (stage 2) and the information/operator/order split (stage 3), and whether the attainable step is limited by the edge of R at all.
- **Precision that decision needs:** the attainable decrease on D to about 10% relative; "on the edge or not" as a yes/no. Not the edge of R to better than a few percent.
- **Expected effort: medium**, because the code for $\max_u r_u$ exists (`bench/srcR.py`, uncertified path) and the starts and state are saved; one solve per start on one login node.
- **Stop condition:** a lowest-loss point whose decrease on D is stable to 10% across the starts, with the optimality check below passing or failing clearly. No further tightening.

## Needed? (R-H0a–c)
- **Theory:** BEST_STEP Theorem 5 defines the best step; Theorem 3.2 gives $\{\max_ur_u<1\}\subseteq R$ exactly, by homogeneity $r_u(sd)=s\,r_u(d)$ (Theorem 3.1). The theory does not give the minimiser; it is computed. The region is a guaranteed subset of R, not R (in this pre-LN model R can be larger, `theory/H1_removable_sources.md`).
- **Knowledge:** F8's `lbmin` and the stage 1a pilot used the linearised or root-test estimate of R and an unconverged solve; by the owner's decision older work is redone, not reused (charter §2). Facts F10–F13 give the starts only.
- **Closed:** C9 (root test as the edge) and C10 (exact-R certification) are respected: the root test is not used, and no certification is attempted.
- **So the task is:** a computation of the minimiser of the real loss on a guaranteed subset of R.

## What is computed
- **State:** CE, published SOAP at rate 0.025, seed 5, $\theta_{150}$ (`$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/theta_150.pt`, md5 from that run's manifest). **Data:** D (seed 31001, 1024 sequences) for the solve, F (seed 31002, 2048 sequences) for scoring, as in 1a.
- **Region:** $S=\{d:\ m(d)<1\}$ with $m(d)=\max_u r_u(d)$ over all sources (tanh, attention softmax denominators, LayerNorm variances), $r_u=1/|\tau_u|$, $\tau_u$ the nearest complex zero of each source's input found by `srcR.py`'s Newton with series seeds (no argument-principle count, no G′ test). **[exact as a definition; the numerical root-finding is not certified, labelled as such]**
- **Solve:** minimise $L_D(d)$ over $S$ by L-BFGS (as in `a1s1a.py`), with feasibility kept by exact homogeneity: when an iterate has $m(d)\ge 1$, it is replaced by $d/(m(d)(1+10^{-3}))$. Starts: 0, $d_{\rm SOAP}$, `lbmin`, pcg2 (the saved 1a starts, each rescaled into $S$ the same way).
- **Optimality check:** interior if $m<0.999$ at the end, then $\|\nabla L_D\|$ relative to its start value; on the edge otherwise, then the angle between $-\nabla L_D$ and $\nabla m$ (from condition (S) as in `srcR.py`), which should be small if the point is a constrained minimum.
- **Reported:** per start, $L_D$, $L_F$, $m$, edge yes/no, the optimality check, which source type attains $m$; SOAP's decrease on D and F as a fraction of the lowest found. **Name:** "lowest found inside a guaranteed subset of R (stand-in for the best step)". Never "d*".

## Predictions (frozen when this file is committed)
- The theory admin's v2 predictions for the edge solve stand where they apply: lowest $L_D$ about 2.78 (decrease 0.26 nats); decrease on F about 0.11; SOAP's decrease is a small fraction of it (F10's order of magnitude, SOAP far inside the region).
- The lowest point is on the edge of $S$ (90%), set by a tanh1 or final-LayerNorm source.
- The four starts agree on $L_D$ to within 0.05 nats (60%).

## Cost and compute
- From the 1a pilot and the 1b code audit's re-projection: one $m(d)$ evaluation on D about 3 s; L-BFGS at most 200 iterations per start with a few evaluations each: about 0.5–1 h in total for 4 starts; roughly 1e14–3e14 flops. One login node through `runq.sh`, no Slurm. A smoke test first (N = 64, 5 iterations). Hard stop at 2 h.
- Needs the owner's yes before it runs (longer than a light run).

## Provenance
- As in `run_a1s1a.sh`: clean tree, check_repro end/floor 1.3642 from the current session, md5s of every script, input and this contract at start and end, the import subset check.

## Lookups
- Theory: BEST_STEP Theorems 3.1, 3.2, 5, condition (S); `theory/H1_removable_sources.md` (why S is a subset). Facts: F10–F13 (starts). Tried before: C9, C10, F8, the 1a pilot. Movement history: A1 (STATUS.json). Code reused: `bench/srcR.py` (`evaluate` with `certify=False`, `theorem3_inv_m`), `bench/a1s1a.py` (L-BFGS, starts).
