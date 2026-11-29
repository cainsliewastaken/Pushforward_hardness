# A1 stage 1b (reduced): the lowest loss inside the root-test estimate of R, at one SOAP state

Written by a worker for the main agent (charter §7 hybrid rule), 2026-11-29. **v3** applies the owner's rule of 2026-11-29 (charter §2, R-H2a): R is computed by the simplest method that meets the decision's precision. That is the real root test (`bench/rootR.py`, as in `bench/a1s1a.py`) at orders 24 and 32, with its error stated (2–9%), against the ~10% the decision needs. `srcR.py` and the complex source zeros are dropped. They were also too slow: one $m(d)$ took over 150 s at N = 64 (`$SCRATCH/hn_logs/dbg_s1bred_{1,2,3}`), against the 3 s v2 assumed. v2 (md5 ec5da57a1851184b592102040dde4463) is otherwise kept: decision, starts, solve loop, stop rule, reporting. **Unaudited as v3.**

## Decision (R-H00)
- **Next decision this changes:** whether the gap between SOAP's one-step decrease and the attainable one at this state is large enough to explain with the ladder (stage 2) and the information/operator/order split (stage 3), and whether the lowest point found is limited by the edge of the region (below).
- **Precision that decision needs:** the attainable decrease on D to about 10% relative; "on the edge or not" as a yes/no. The root test's 2–9% error on R is inside this; R to better than that is not needed.
- **Expected effort: medium**, because the root test and the starts exist (`bench/a1s1a.py`) and one root test on D costs about 2.5 s (1a pilot log). One login node.
- **Stop condition:** a lowest-loss point whose decrease on D is stable to 10% across the starts, with the optimality check below passing or failing clearly. No further tightening.
- **Inconclusive branch:** if the starts disagree by more than 10%, or the check neither passes nor fails clearly, the run stops and the result goes to the owner as inconclusive, with the numbers. It is not tightened by a new task.

## Needed? (R-H0a–c)
- **Theory:** BEST_STEP Theorem 5 defines the best step on R. The theory does not give the minimiser; it is computed. The region here is an estimate of R by the root test, not a proved subset.
- **Knowledge:** the 1a pilot used the root test at orders 24/32 on the same state (F10–F13 give the starts); its solve was not converged. By the owner's decision older work is redone, not reused (charter §2).
- **Closed:** C9 (the root test as the edge) is superseded for this task by R-H2a (owner, 2026-11-29): the root test is the stated method, with its error. C10 (exact-R certification): none is attempted.
- **So the task is:** the minimiser of the real loss on the root-test estimate of R, solved to an optimality check.

## What is computed
- **State:** CE, published SOAP at rate 0.025, seed 5, $\theta_{150}$ (`$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/theta_150.pt`, md5 from that run's manifest). **Data:** D (seed 31001, 1024 sequences) for the solve, F (seed 31002, 2048 sequences) for scoring, as in 1a.
- **Region:** $S=\{d:\hat\rho_{32}(d)>1\}$, $\hat\rho_K$ = `rootR.radius_from_norms` on the per-order norms of the output Taylor coefficients along $d$ on D (`series.taylor`, orders 0..32, chunks of 256), as 1a's root test. $\hat\rho_{24}$ (prefix) is reported, and the 24/32 gap with it. $m(d)=1/\hat\rho_{32}(d)$. **[estimate of R: finite-order root test, error 2–9%, labelled as such]**
- **Solve:** minimise $L_D(d)$ over $S$ by L-BFGS (as in `a1s1a.py`). Feasibility is kept by rescaling: when an iterate has $m\ge1$, it is replaced by $d/(m(1+10^{-3}))$. The root test is homogeneous only approximately ($\hat\rho(sd)=\hat\rho(d)/s$ up to its floor and fit), so $\hat\rho$ is re-checked after every rescale, with up to 3 rescales. An iterate still outside is not accepted (revert). Starts: 0, $d_{\rm SOAP}$, `lbmin`, pcg2 (the saved 1a starts, each rescaled into $S$ the same way). Caps: 200 iterations per start, stall below 1e-7 nats over 10 iterations, 3 reverts in a row.
- **Optimality check:**
  - Interior if $m<0.97$ at the end (a rescale aimed at $m=0.999$ lands at $m=0.98$–$0.997$ in the smoke, since the root test is homogeneous only approximately, so points within its own error of the edge count as on the edge): $\|\nabla L_D\|$ relative to its value at the start, pass ≤ 1e-4, fail ≥ 1e-2, inconclusive between.
  - On the edge otherwise: a **line check** only, the gradient of $L_D$ against the direction $d$. Pass if $\cos(\nabla L_D,d)\le-10^{-3}$ (the loss still falls outward, so the edge binds on the line). Fail if $\ge+10^{-3}$ (a point inside on the line is lower). Inconclusive between. $L_D$ at $0.98d$ and $0.99d$ is reported. No gradient of the region is used, so the tangential part of $\nabla L_D$ is not tested: this is not a full KKT check. An edge point whose tangential $\lvert\nabla L_D\rvert$ exceeds $10^{-2}\,\lvert\nabla L_D(\theta)\rvert$ is labelled "not converged along the edge" (theory check, 2026-11-29).
- **End-point check:** the root test at orders 24 and 32 at each end point; in S means $\hat\rho_{32}>1$. $\hat\rho_{24}$ and the gap are reported.
- **Edge label:** "on the edge of {ρ̂₃₂>1} (root-test estimate of R, error 2–9%)". The source the linearised rates of `series.taylor` rank first is reported as an estimate only.
- **Reported:** per start, $L_D$, $L_F$, $m$, $\hat\rho_{24}$, edge yes/no, the optimality check; SOAP's decrease on D and on F as absolute numbers (on D it was an increase, F13) and on F as a fraction of the lowest found. **Name:** "lowest found in {ρ̂₃₂>1} (root-test estimate of R at order 32, order 24 reported, error 2–9%; stand-in for the best step; 1 seed, 1 state, preliminary)". Every fact it produces carries "1 seed, 1 state, preliminary". Never "d*".

## Predictions (frozen when this file is committed)
- **Theory admin:** to be restated for this region before the run. Its v2 numbers were for $\{m<1\}$ by source zeros: edge active (95%); lowest $L_D$ about 2.78 (decrease 0.26 nats); decrease on F about 0.11; SOAP's decrease on F about 0.3% of it; check passes at 2 or more of 4 starts (55%).
- **Main agent:** the four starts agree on $L_D$ to within 0.05 nats (60%).

## Cost and compute
- **Measured:** smoke test (N = 64, 5 iterations, 4 starts) on login31, 2026-11-29: 36 s wall (26 s in the program). Projected full run, worst case (200 iterations per start, no early stop): 1.16 h and 4.4e15 flops. Basis: 2.0 root tests and 2.6 L-BFGS closures per iteration, times one root test on 1024 rows at 2.48 s and one gradient at 0.05 s (`$SCRATCH/hn_logs/dbg_s1bred_rt2/results.json`, `projection`). The flops count `series.taylor` at order 32 as 561 forwards per token, an upper estimate. One root test on D (N = 1024) about 2.5 s (1a pilot log). Per iteration: one root test, plus one per rescale.
- Worst case: 4 starts × 200 iterations × (1–2 root tests + L-BFGS evaluations). One login node through `runq.sh`, no Slurm. The smoke test's projection gates the run (≤ 2 h). Hard stop at 2 h (`timeout`, partial results written per start). A short code audit of the changed code first.
- Needs the owner's yes before it runs (longer than a light run).

## Provenance
- As in `run_a1s1a.sh`: clean tree, check_repro end/floor 1.3642 with a log newer than the HEAD commit, md5s of every script (`rootR.py` in place of `srcR.py`), input and this contract at start and end, the import subset check. Pinned: the 1a `results.json` (b4d0304246309797baa13dc571fe59bc) and this contract's md5; the wrapper aborts if either differs.

## Lookups
- Theory: BEST_STEP Theorem 5, §3 (R). Rule: charter §2 R-H2a. Facts: F10–F13 (starts). Tried before: C9 (superseded here by R-H2a), C10, F8, the 1a pilot, contract v2 and its srcR timings. Movement history: A1 (STATUS.json). Code reused: `bench/rootR.py`, `bench/series.py` (`taylor`), `bench/a1s1a.py` (root test, L-BFGS, starts).
