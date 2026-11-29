# A1 stage 1: contract v2 (worker submission, 2026-11-28)

v2 answers every required fix of the theory audit (`active/audits/audit_theory_A1s1.md`, T1–T7) and the active audit (`active/audits/audit_active_A1s1.md`, A1–A3), and adopts their improvements where marked.

## Restatement

- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5). On the bench it is computed for a finite data set $D$.
- **Stage** (charter §3): stage 1. Its prerequisite is met: published SOAP is tuned with full provenance (knowledge F1c: CE 0.025; MSE 0.015, preliminary).

## Scope and order (active improvement 8)

1. **Pilot:** one state end to end, **CE, step 150, seed 5**, on one login node.
2. **Then:** the results are compared with both sets of predictions, and every miss is explained (USER_RULES A16) before the other 7 states are proposed.
3. **The other 7 states** (CE 50, 300, 500; MSE 50, 150, 300, 500) are **not** approved by this contract. Their run mode is the owner's decision (§ Compute).
4. The MALA cross-check is **removed** from this contract (active A1, theory improvement). It needs its own contract, with Theorem 5.2's criterion on $\mathbb E_{\mu_\beta}J$ and on outputs $\hat Y$, because (U) fails under ties (BEST_STEP §5.1).

## States and indexing (active improvement 7; theory improvement "states vs refresh")

- **Indexing:** $\theta_k$ is the published-SOAP state after $k$ bench steps, and SOAP's step at it is bench call $k+1$. The run takes $\theta_{150}$ and $d_{\rm SOAP}=\theta_{151}-\theta_{150}$.
- **Refresh timing:** published SOAP refreshes its basis at the end of a call whose internal step is a multiple of 10. The internal step equals the call index minus one, since the first call only initialises. So refreshes come after the updates of calls 11, 21, …; call 151 updates with the basis of call 141's refresh, and then refreshes.
- **Check:** the script prints `state["step"]` before and after call 151, and checks that the update used the stored basis.

## What is computed

1. **The data $D$:** $N=1024$ fresh sequences, drawn by a generator used for nothing else. $L_D$ is the mean loss over $D$.
   - **The independent set $F$:** 2048 fresh sequences, used only for reporting, never for any choice: no start, line search or tolerance uses it (active improvement 5).
2. **R by the root test** (BEST_STEP Theorem 5's $\mathcal D$).
   - $\hat\rho_X(d)$ on a set $X$: the Taylor coefficients $P_k(d)$ of the outputs on $X$, $k\le K_{\rm rt}$, in float64 (`bench/series.py`), chunked over 128 sequences. The estimate is the envelope fit of $\log|P_k|$ over $k\in[K_{\rm rt}/2,K_{\rm rt}]$ (`best_step/verification/tf_check.py` `radius`).
   - **[truncation: finite-$K_{\rm rt}$ estimate of a limsup; $K_{\rm rt}$ a parameter: 24 in the solve, 32 to verify.]**
   - $\hat\rho$ is homogeneous of degree −1 exactly ($P_k(sd)=s^kP_k(d)$); the envelope estimate only approximately. So after every retraction $\hat\rho$ is recomputed and the retraction repeated once (T7).
   - **Reported at every accepted point:**
     - $\hat\rho$ at $K_{\rm rt}=24$ and $32$;
     - $L_D$ at both edges (theory finding 5: LayerNorm branch points bias $\hat\rho$ high by 1.5–3%);
     - which source type sets the radius (the per-source rates of `series.py`, linearised, labelled an estimate).
3. **Interior candidates:** L-BFGS on $L_D$ in float64 over all 82 144 weights, at most 300 iterations, from 4 starts:
   - $0$;
   - $d_{\rm SOAP}$;
   - `lbmin` (`bench/stepgap.py` `ceiling`, rerun at this state on $D$);
   - the 2-iteration preconditioned Gauss–Newton step (`stepgap.py` `cg`), with its line search on $D$.

   **Check (Theorem 6.1):** a point is an interior candidate only when $\hat\rho_D>1$ and $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$. The gradient tolerance is a stated tolerance; $10^{-6}$ is not reachable reliably even in float64 at 300 iterations.
4. **Edge candidates** (T1, T2).
   - **Formulation:** minimise $f(d)=L_D(\theta+\mathrm{ret}(d))$, where $\mathrm{ret}(d)=d\cdot\min\big(1,(1-\varepsilon_R)\hat\rho_D(d)\big)$ and $\varepsilon_R=10^{-3}$.
   - **Algorithm:** L-BFGS in float64, at most 150 iterations. The gradient goes **through** $\hat\rho_D$ by automatic differentiation of the float64 series and of the envelope fit, which is differentiable almost everywhere. Since $f$ is constant along rays outside $\mathcal D$, its stationary points on the edge are the KKT points of BEST_STEP Theorem 8, not radial fixed points.
   - **Starts:** the retraction of each of the 4 starts; the spread of $L_D$ over them is reported.
   - **Check:** Theorem 8.1 with the aggregate constraint $g(d)=1/\hat\rho_D(d)=\max_ur_u(d)\le1$.
     - $g$ is homogeneous of degree 1, so $\nabla g\cdot d=g=1$ on the edge (Euler).
     - With several active sources, $\nabla g$ of the smooth envelope is the corresponding convex combination of the $\nabla r_u$.
     - The residual is $\mathrm{res}=|\nabla L_D(\theta')+\nu\nabla g(\bar d)|\,/\,|\nabla L_D(\theta')|$, with $\nu=-\nabla L_D(\theta')\cdot\bar d$ (Theorem 8.2).
     - **Pass: $\nu>0$ and $\mathrm{res}\le0.1$** (a stated tolerance).
     - **[truncation: a per-source NNLS (theory fix 2) needs the exact per-source rates $r_u$ under condition (S), which this contract does not compute. The aggregate $g$ is used in their place, and this is stated wherever the check is reported.]**
5. **Naming (T3):**
   - a candidate is called $d^*$ **only if** its check (3 or 4) passes;
   - otherwise the lowest-loss candidate is called "**lowest found (stand-in)**", in text and tables;
   - if the loss keeps falling along a run-off (CE has no penalty; BEST_STEP §4, §8), the report gives the best value found, the size of the change in `head`/`hb`, and the label "no best step found".
6. **R against the data (T4, active improvement 2):**
   - report $\hat\rho_F(d^*)$ on $F$, and $\hat\rho$ on $D'$ (N = 2048);
   - the theory predicts $\hat\rho_F<1$ at an edge-active $d^*$, since more data means more sources;
   - this is reported as a fact about the finite-data definition, not used to move $d^*$.
7. **SOAP's own step (T5, active improvement 6):** $\hat\rho_D(d_{\rm SOAP})$ and $\hat\rho_F(d_{\rm SOAP})$ at $K_{\rm rt}=24,32$. This also answers F2's open question about the true R against `edge_lin`, and serves A2.
8. **Sufficiency of $D$ (active A2-1):** $d^*$ is recomputed on $D'$ ($N=2048$). The verdict "sufficient" needs all of:
   - the decrease on $F$ differs by less than 5% between $N=1024$ and 2048;
   - $L_{D}(\theta+d^*)$ is within 10% of the decrease of $L_F(\theta+d^*)$;
   - $\hat\rho_F(d^*)$ is within the root-test tolerance (5%) of $\hat\rho_D(d^*)$.

   **N is capped at 2048 in this contract.** If the test fails at 2048, the work stops and goes to the owner.
9. **Reported:**
   - for $d^*$ (or the stand-in) and for $d_{\rm SOAP}$: $L_D$, $L_F$, the one-step decrease on $F$ and its ratio;
   - $\hat\rho$ on $D$ and $F$;
   - edge active or not; $\nu$; res;
   - the spread of $L_D$ over the starts;
   - the sufficiency verdict;
   - flops and wall time.

   **Every number is labelled "1 seed (5), 1 state, preliminary"** (T6). It is submitted to `knowledge/inbox/` as preliminary only, and no stage-3 explanation is built on it before seeds 6 and 7 at that state.

## Code and command (A3)

- **Script:** `bench/a1s1.py`, to be written. It reuses `series.py`, `stepgap.py` and `bso.py`. The root test and the edge solve go in `bench/rootR.py`, so that OH6 and A2 can reuse them.
- **Provenance:** md5s of `a1s1.py`, `rootR.py`, `series.py`, `stepgap.py`, `bso.py`, `yardstick_seq.py` and `soap.py`, and the git commit with a clean tree, recorded at the start and at the end; the run fails unless both blocks are identical (as `sweep0b.sh`).
- **Order on one login node:**
  1. `bench/check_repro.sh` must print `REPRO OK` on that node.
  2. Smoke test: `SMOKE=1 ./runq.sh A1s1_smoke env YLOSS=ce YSEED=5 YSTATE=150 YN=64 YKRT=8 YITERS=3 shifter --image=nersc/pytorch:26.01.01 python -u a1s1.py`.
  3. Pilot: `./runq.sh A1s1_pilot env YLOSS=ce YSEED=5 YSTATE=150 YN=1024 YKRT=24 shifter --image=nersc/pytorch:26.01.01 python -u a1s1.py`, and the same with `YN=2048` for the sufficiency rerun.

## Objects, orders, repeats

- **Objects:** $d^*$ is the theory's object on $D$, or a named stand-in if no check passes. The starts are named stand-ins.
- **Orders:** all orders in the loss. $R$ uses $K_{\rm rt}$, a parameter.
- **Repeat check (passed by the active audit):** what differs from F8's `lbmin`:
  - the root-test R;
  - a converged, checked solve;
  - several starts;
  - the sufficiency of $D$;
  - the tuned-rate states.

## Predictions

The theory auditor's are in `active/audits/audit_theory_A1s1.md` §"prediction"; they are carried over and scored after the pilot. The worker's v1 prediction 1 is **withdrawn** (theory finding 8: nothing bounds the fresh-set decrease).

Worker's prediction for the pilot (CE 150):
- the edge is active;
- $\hat\rho_F(d^*)<1$;
- the decrease ratio on $F$ is in the theory auditor's range (80–200).

## Cost (A2; theory finding 7)

- **One $\hat\rho$ evaluation** on 1024 sequences at $K_{\rm rt}=24$: about 300 forward-equivalents ($O(K^2)$ Cauchy products), about 1.3e12 flops, about 15–30 s. With the gradient through $\hat\rho$, about 3× that.
- **Edge solve:** about 150 iterations × about 1.5 evaluations × 3 × 1.3e12 ≈ 9e14 flops per start; 4 starts ≈ 3.5e15.
- **Interior L-BFGS:** about 2e13 flops.
- **The starts:** `lbmin` (1500 Adam iterations on 256-sequence minibatches) ≈ 1e14.
- **Pilot total** at $N=1024$: about 4e15 flops. The $N=2048$ rerun is about 2×.
- **So the pilot is about 1.2e16 flops, about 3–5 h of wall time** on an idle login-node GPU, with the smoke test to measure the real figure first. If the smoke test projects more than 6 h, the pilot is reduced to 2 starts (0 and the best of the other three by $L_D$ after retraction) and the owner is told.
- **Memory:** float64 coefficients to order 24 on 128-sequence chunks, about 0.6 GB per chunk for the outputs.

## Compute (A3)

- The pilot runs on one login node through `runq.sh`, after `check_repro.sh` on that node.
- The other 7 states (about 1e17 flops, about 25–40 h on a login node) are **not** run under this contract. The proposal for them goes to the owner: an interactive Slurm allocation (account, QOS, nodes, time) with the 4 GPUs used as one locked run over 4 states at a time (USER_RULES A9 against charter §9's single lock), and `check_repro.sh` run in that allocation. A 4-decimal mismatch caused by the GPU type there is explained (a new reference value for that GPU) before any state runs.

## Decision rule

**Branches:**
- **(a)** $d^*$ found, and it beats $d_{\rm SOAP}$: proceed to the remaining states, with the owner's decision on the run mode.
- **(b)** $d^*$ found, and it does not beat $d_{\rm SOAP}$, with $\hat\rho_D(d_{\rm SOAP})>1$: SOAP is near the best step at this state. This is a preliminary fact, to be confirmed at more seeds.
- **(c)** $\hat\rho_D(d_{\rm SOAP})<1$: SOAP's step lies outside R, so its decrease is not bounded by $d^*$'s. This is not evidence about the solver or about R (T5).
- **(d)** No check passes: the solver failed or no best step exists. The spread in **loss** over the starts says which; the spread in $d$ is expected under ties.
- **(e)** $\hat\rho$ does not stabilise from 24 to 32: the root test is not usable at this state; report it, and the owner decides.

**Effect on stage 2:**
- if the edge is active, the ladder solves $d_{(n)}$ must use the same constrained solve with the root-test R;
- if $d^*$ is interior, the ladder is unconstrained.

## Tolerances for the owner's review (disclosed, not derived)

- sufficiency 5% and 10%;
- $\hat\rho$ stability 5%;
- $\varepsilon_R=10^{-3}$;
- interior gradient $10^{-4}$;
- edge residual 0.1;
- the N cap of 2048;
- iteration caps 300 and 150.
