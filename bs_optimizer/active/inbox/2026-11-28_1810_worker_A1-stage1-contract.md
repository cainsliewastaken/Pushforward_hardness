# A1 stage 1: contract v1 (worker submission, 2026-11-28)

## Restatement

- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5). On the bench, the full-data best step $d^*$.
- **Stage** (charter §3): stage 1, the reference. The prerequisite (a tuned published baseline) is knowledge F1b, with stage 0b re-establishing it with full provenance; this contract runs only after 0b reproduces F1b.

## What is computed

At states $\theta$ along published SOAP at the tuned rates (CE 0.025, MSE 0.015 preliminary), at steps 50, 150, 300 and 500 (none on a SOAP refresh step), seed 5 first:

1. **The data the step is judged on.** A fixed set $D$ of $N$ fresh sequences stands for the finite training set of BEST_STEP §4; it is the "data" of that section, so $R$, the loss and the best step are all on $D$.
   - Its loss is $L_D(\theta+d)=\frac1N\sum\ell$ over $D$.
   - $N=1024$ to start.
   - **Sufficiency criterion** (charter §2, "a large fixed set that stands for the data"):
     - $d^*$ is recomputed with $N=2048$;
     - the set counts as sufficient when the one-step decrease $L(\theta)-L(\theta+d^*)$ differs by less than 5% between the two sizes, both measured on an independent set of 2048 fresh sequences;
     - and when $L_D(\theta+d^*)$ agrees with the fresh-set loss to within 10% of the decrease.

     If either test fails, $N$ is doubled again. The 5% and 10% are stated tolerances, not derived ones; changing them needs the owner.
2. **R by the root test** (BEST_STEP §3 and Theorem 5's explicit $\mathcal D=\{d:\limsup_k|P_k(d)|^{1/k}<1\}$).
   - For a candidate $d$: the Taylor coefficients $P_k(d)$ of the outputs on $D$, $k=0..K_{\rm rt}$, in float64, from `bench/series.py` (exact recurrences).
   - The radius estimate $\rho(d)$ comes from the envelope fit of $\log|P_k|$ over $k\in[K_{\rm rt}/2,K_{\rm rt}]$, the method of `best_step/verification/tf_check.py`; $d\in\mathcal D$ when $\rho(d)>1$.
   - **[truncation: a finite-$K_{\rm rt}$ estimate of a limsup; $K_{\rm rt}$ is a parameter: 16, 24, 32.]** The estimate is accepted when $\rho$ changes by less than 5% from 24 to 32.
   - The linearised source rate is reported next to it as an *estimate*, never as $R$.
3. **The best step $d^*$** $=\arg\min_{d\in\bar{\mathcal D}}L_D(\theta+d)$.
   - **Interior candidates:** L-BFGS on the full set $D$ (deterministic), from four starts:
     - $0$;
     - SOAP's actual step;
     - the `lbmin` stand-in (knowledge F8);
     - the 2-iteration preconditioned Gauss–Newton step at its line optimum.

     A converged point (gradient norm below $10^{-6}$ of its start) with $\rho>1$ is an interior candidate. Theorem 6.1 is its check: zero gradient at an interior point.
   - **Edge candidates**, if every converged point has $\rho\le1$ or the lowest loss is approached at the edge:
     - minimise along the radial retraction $d\mapsto d\cdot\min(1,(1-\varepsilon_R)\rho(d))$;
     - $\rho$ is 1-homogeneous in $d$ by BEST_STEP Theorem 3.1, so this lands exactly on the estimated edge;
     - $\varepsilon_R=10^{-3}$, a stated margin;
     - report the edge stationarity residual of Theorem 8 in its radial form: $\nu=-\nabla L_D(\theta')\cdot\bar d\ge0$.
   - $d^*$ is the lowest-loss candidate. Global optimality is **not** guaranteed (the problem is nonconvex), so the spread over starts is reported.
   - **Cross-check with the explicit formula** at one state (CE, step 150): Langevin (MALA) samples of $e^{-\beta L_D}$ restricted to $\mathcal D$, at increasing $\beta$. Their mean must approach $d^*$ (BEST_STEP Theorem 5.3), or reveal a lower-loss region. **[truncation: finite $\beta$ and finite chains; $\beta$ and chain length are parameters.]**
4. **Reported per state:**
   - $L_D$, fresh-set loss and one-step decrease of $d^*$ and of SOAP's actual step;
   - their ratio;
   - $\rho(d^*)$, edge active or not, $\nu$;
   - the spread over starts;
   - the sufficiency test;
   - the cost in flops and wall time.

   Every number comes from a script with recorded md5s, run through `runq.sh` after `check_repro.sh`. The tree is clean, and provenance is recorded at the start and end (as `sweep0b.sh`).

## Objects, orders, repeats

- **Objects:** $d^*$ is the theory's object, computed on $D$ with $R$ by the root test. SOAP's actual step is the object compared with it. `lbmin` and the preconditioned Gauss–Newton step are used only as starts, and are named as such.
- **Series orders:**
  - the loss and the step use all orders (the real network on $D$, which equals the summed series inside $R$, BEST_STEP §5);
  - $R$ uses $K_{\rm rt}$, a parameter;
  - MALA uses $\beta$, a parameter.
- **Repeat check:** knowledge F8 has `lbmin`. What differs, and why it can change the answer:
  - $R$ by the root test, not the linearised estimate (F2 and F8's MSE-50 note show the estimate in question);
  - a converged solve with optimality checks;
  - several starts;
  - the sufficiency of $D$;
  - the tuned rates.

## Predictions (worker's; the theory auditor adds its own)

- $d^*$'s one-step decrease on the fresh set is at least `lbmin`'s at every state. As a multiple of SOAP's decrease (F8, measured at rates 0.02 and 0.01, so only indicative): CE at least about 9 / 107 / 37 / 46 at steps 50 / 150 / 300 / 500.
  - Reason: the root-test radius was larger than the linearised one in F2 (`edge_rt` below `edge_lin`), so the feasible set contains `lbmin`'s.
- The edge is active at the early states (CE 50; MSE 50 and 150) and not at the late ones (300, 500). Reason: F2's SOAP edge estimates fall over training.
- $N=1024$ passes the sufficiency test at the late states. It may fail at step 50, where the decrease is largest.

## Cost

Per state, roughly:
- the series to order 32 on 1024 sequences: about 64 forward-equivalents per $\rho$ evaluation, over about 50 evaluations in the edge solve;
- L-BFGS from 4 starts: about 4 × 200 full-set gradient evaluations ≈ 4 × 200 × 32 batch backward passes;
- the sufficiency rerun at $N=2048$.

That is roughly $10^{15}$ flops, an estimate to be refined by the smoke test.
- **Wall time:** about 20–40 minutes per state on an idle login-node GPU. 4 states × 2 losses is several hours at one seed; that is a candidate for an interactive Slurm allocation, which needs the owner's yes and the account.
- The MALA cross-check is separate and costed after the smoke test.

## Done means

- $d^*$ at the 8 states, with every reported quantity above and its sufficiency verdict.
- Facts about SOAP (its step against $d^*$) are submitted to `knowledge/inbox/`; the rest goes to A1.
- Any prediction that fails is handed to the theory auditor, which opens an active task.

## Decision rule

- If $d^*$ does not beat SOAP's step at some state, either the solver failed (the spread over starts shows it) or SOAP is near the best step there. The second would be a knowledge fact of its own, and stage 3 would explain it.
- If $\rho$ does not stabilise in $K_{\rm rt}$, the root test is not usable at that state; this is reported, and the owner decides.
