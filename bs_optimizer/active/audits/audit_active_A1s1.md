# Active-directory audit: A1 stage 1 contract v1 (`proj/A1_stage1_contract.md`)

Auditor role: active-directory (charter §7), calibrated this session. I did not write the contract. Files read in full: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, STATUS.json, CLAUDE.md, CAL14_contract.md, every file in active/, closed/ and knowledge/, theory/README.md and TOOLS.md, and bench/runq.sh, check_repro.sh, sweep0b.sh, soap_published.py (step and refresh logic), bso.py `run_soap`, series.py (header and recurrences), tf_check.py `radius`.

```
VERDICT: BLOCK (blocking: R-H6, R-H8, R-H10)
```

## Hard items in my remit

**R-H5 Not a repeat: PASS.**
- knowledge F8 `lbmin` is the nearest earlier object. The contract (lines 59–64) gives what differs and why it can change the answer: R by the root test rather than the linearised estimate, where F8's MSE-50 note shows that estimate cutting every capped step below SOAP's decrease; a converged solve with a Theorem 6 or 8 check; several starts; a check that D is large enough; and new states, because the rates are now tuned (F8 used 0.02 and 0.01, so these are different states, not a rerun).
- OH6 (derivative-of-the-gap solve) is not duplicated. OH6 is waiting for "R from the series (root test), a proper constrained solve", and TOOLS.md T1 says $d^*$ must be computed with R by the root test "before item 5 is read". So this stage comes before OH6 and does not repeat it (see improvement 6 on sharing the code).
- No overlap with A2, A3 or A4. Nothing in closed/ covers it: C6 is about the baseline and C8 is the rejected plan v2.
- The A1 direction file's stage-1 plan (A1 lines 35–40) matches this contract, and the sufficiency criterion it asked for is supplied (contract lines 14–21).

**R-H6 Theory-backed reason: FAIL (MALA cross-check criterion; the main computation is backed).**
- The main computation is backed. $d^*$ is the charter §2 bench reference, BEST_STEP Theorem 5 and Theorem 10.4. $\mathcal D$ uses the explicit root-test form of BEST_STEP §5 (Cauchy–Hadamard). The checks are Theorem 6.1 for an interior point and Theorem 8.2's $\nu$ at the edge. The finite-$K_{\rm rt}$ estimate is stated as a truncation and $K_{\rm rt}$ is a parameter (lines 25, 57). The linearised rate is labelled an estimate (line 26).
- **The failure (line 41):** "Their mean must approach $d^*$ (BEST_STEP Theorem 5.3)". Theorem 5.3 needs (U). BEST_STEP §5.1 says (U) fails at an interior best step of this architecture when there is no penalty. The single-head attention rotation $W_Q\to W_QO$, $W_K\to W_KO$ leaves the outputs unchanged, so it gives a smooth set of tied steps, and §9 saw such a tied set on the transformer. Under ties, Theorem 5.4 places the limit points in the closed convex hull of $S^*$, which need not be in $S^*$. So the stated pass criterion contradicts the theory it cites, and running it would produce a predictable "surprise". The same point affects the decision rule (line 92): a spread of $d$ over the starts is expected under ties and does not show that the solver failed. Only a spread in loss does.

**R-H8 Predictions and cost before the run: FAIL (cost is unbounded and partly unsupported).**
- **Predictions:** the CE predictions are numbers (≥ 9 / 107 / 37 / 46). The MSE predictions are numbers only by reference to F8 (≥ 0.14 / 1.77 / 58.6, with step 300 meaningless). The rest is qualitative. That is acceptable because the theory auditor adds its own numbers.
- **The question it answers:** the case for compute is clear. It is the reference that charter stage 1 requires, without which stages 2–3 cannot run, and T1 item 5 (OH6) needs it. F8 already shows a large one-step gap (CE 9–107× SOAP), so what is new is (a) whether the root-test edge binds at SOAP states, (b) the converged value with optimality checks, and (c) the object that stages 2–3 measure distances to. The contract does not say which outcome would change stage 2, a required item of the charter §6 checklist. Lines 90–93 cover only the failure branches.
- **Cost failures:**
  1. **N doubling has no limit.** Lines 20–21 say: "If either test fails, N is doubled again". There is no cap and no cost for this branch. The contract itself expects it to fail at step 50 (line 71). On CE with $P=82\,144$ weights against $1024\times32=32\,768$ labelled positions, the in-sample/fresh gap of a converged full-set minimiser may need several doublings.
  2. **The ρ cost is underestimated.** "about 64 forward-equivalents per ρ evaluation" (line 76) counts only the linear layers. In `bench/series.py`, `cmul` and `cmm` (the attention products, `stanh`, `sexp`, `spow`) are $O(K^2)$: at $K=32$ that is 561 products per operation, against 2K = 64 for the linear terms. The real figure lies between about 64 and 560. The ρ stability test also needs $K_{\rm rt}$ = 16, 24 and 32 at every accepted point.
  3. **The edge solve is not specified.** It is a minimisation in 82 144 dimensions through the radial retraction, and the contract names neither the algorithm nor a source for "about 50 ρ evaluations". Any L-BFGS-type solve needs ρ at every iterate and line-search point, so hundreds of evaluations, not 50. Whether ρ is differentiated (Theorem 8 / (S) gradient) or held fixed per iterate is not stated.
  4. **The starts are not costed.** The `lbmin` and pcg2 starts must be recomputed at the new tuned-rate states, and their script is not in `bench/`: F8 cites `bench/stepgap.py`, which is absent from `proj/bench/`.
  5. **The total is unchecked.** It is "roughly $10^{15}$ flops" (line 80). Points 2–3 can raise it by about an order of magnitude, and point 1 makes it unbounded.

**R-H10 Compute: FAIL (run mode, exact command, where the reproduction check runs).**
- **Run mode is undecided.** Lines 81–82: 8 states at 20–40 min each is "several hours… a candidate for an interactive Slurm allocation". Several hours of GPU work is not a short login-node run, and the global rules put "anything real" on Slurm. The contract has to pick the mode. If it is Slurm, the owner's yes and the account are needed (charter §6), and nothing in the contract or STATUS records them.
- **No exact command.** No script, command or runq label is named; line 50 only says "a script with recorded md5s". So "a smoke test of the exact command first" cannot be checked. The script does not exist in `bench/` yet.
- **Reproduction check location.** `check_repro.sh` compares at exactly 4 decimals "ON PURPOSE: … another GPU type … reports FAIL". If the work runs in a compute-node allocation, the check has to run there, in that session (R-H13), and a FAIL caused by the GPU type has to be explained before work goes on. The contract is silent on this.
- **One lock against four GPUs.** USER_RULES A9 says to use all 4 GPUs of an interactive node, and charter §9 says one run through the single `runq.sh` lock. The contract does not reconcile these, for example with one locked run that spreads the states over 4 GPUs. This needs the owner if Slurm is chosen.
- Satisfied: runs through `runq.sh` after `check_repro.sh` (line 50); interactive, not sbatch (line 81); one login node.

**R-H13 Reproduction: N/A before the run.** The contract commits to `check_repro.sh` (line 50); see R-H10 for where it must run.

## Soft items

- **R-S1 Vocabulary: PASS.** "Mode" and "curvature" are not misused. The starts are named stand-ins, never "best" (line 55).
- **R-S2 Scope: PASS.** It says "Global optimality is not guaranteed" and that the spread is reported (line 40).
- **R-S3 Effort: PASS.** One worker, seed 5 first, measurement only. A one-state pilot first is recommended (improvement 8).

## Required fixes (minimal)

1. **R-H6.** Either take the MALA cross-check out of this contract (it is already "costed after the smoke test", so it gets its own contract), or restate its criterion as Theorem 5.4 / 5.6: the mass concentrates on the set of best steps, and the least-norm element when it is unique. Change the decision rule so that solver failure is read from the spread in **loss** over the starts, not the spread in $d$.
2. **R-H8.**
   - Cap $N$, for example at one further doubling to 4096. If the cap is reached, stop and report to the owner.
   - Give the cost of the doubling branch.
   - Name the edge-solve algorithm, its expected number of ρ evaluations, and whether ρ is differentiated. Give the cost per ρ evaluation with its $O(K_{\rm rt}^2)$ term, to be measured in the smoke test.
   - Add the cost of recomputing the starts.
   - Add one line on which stage-1 result changes stage 2 (for example, edge active means the ladder solves must be constrained by the root test).
3. **R-H10.**
   - Choose the run mode: the smoke test on one login node through `runq.sh`; the full run in an interactive allocation only after the owner's yes and the account.
   - Name the script and the exact `runq.sh` command, with a smoke test of exactly that command.
   - Run `check_repro.sh` on the GPU where the work runs, and say what a 4-decimal mismatch from the GPU type triggers.
   - State the single-lock versus 4-GPU arrangement for the owner.

## Improvements (non-blocking)

1. **Wrong homogeneity statement (line 38).** "ρ is 1-homogeneous in $d$ by Theorem 3.1" is wrong as written: the radius is homogeneous of degree −1, $\rho(sd)=\rho(d)/s$. Theorem 3.1 is about $r_u$, and the property follows directly from $P_k(\tau d)=\tau^kP_k(d)$ (§3). The retraction formula itself is correct.
2. **R is checked only on D.** R depends on the inputs, and more sequences means more sources. The sufficiency test checks the decrease and the loss but not R. Also report $\rho(d^*)$ on the independent 2048-sequence set.
3. **The worker's prediction reasoning does not hold (lines 68–69).**
   - F2's `edge_rt` was an order-8 root test along **SOAP's** step on the **32-sequence batch**. It says nothing about the root-test radius along `lbmin` on 1024 sequences.
   - Even if the feasible sets nest, $d^*$ minimises $L_D$, not the fresh loss. A converged $d^*$ can overfit D more than an unconverged inner Adam solve, so "fresh decrease ≥ lbmin's" does not follow. Pass this to the theory auditor.
4. **CE with no penalty.** A best step may not exist (BEST_STEP §4, §8, Theorem 6.3), so a minimising sequence may run off to the edge. State what is reported then: the best value $J^*$, per BEST_STEP §0.
5. **The starts must not use the independent set.** The pcg2 start "at its line optimum" was set on fresh sequences in F8. Its line search must not use the independent 2048-sequence evaluation set.
6. **Share the code with OH6 and A2.**
   - Write the root-test ρ and the constrained solve as reusable `bench/` code, so that OH6 does not build them again.
   - Also report $\rho$ (root test, on D) of **SOAP's actual step** at each state. It is nearly free here, it answers the open item of F2 (true R against `edge_lin`), and it is A2's candidate measurement.
7. **Define the state indexing.** For example: $\theta_k$ is the state after $k$ steps, and SOAP's step at it is step $k+1$. In published SOAP the first call is skipped, and the basis refresh comes **after** the update when the internal step is a multiple of 10 (bench steps 11, 21, …, 51, …). The claim "none on a SOAP refresh step" is true only under a stated convention.
8. **Label and stage the results.**
   - Label every stage-1 number "1 seed, preliminary" (USER_RULES D2, R-H11) until seeds 6 and 7 are run.
   - Run one state end to end first (CE 150 is suggested), compare it with the predictions, and only then the other 7. This follows the rule to explain before going on.
9. **Memory.** float64 Taylor coefficients to order 32 on 1024 × 32 × 256 outputs take about 2.2 GB for the outputs alone, plus every activation. State the chunking, because the login-node GPU is shared.
10. **Tolerances.** The 5% and 10% sufficiency tolerances, the 5% ρ stability tolerance, $\varepsilon_R=10^{-3}$ and the gradient tolerance $10^{-6}$ are disclosed and not derived. That is acceptable for measurement tolerances, as the contract says, but the owner should be shown them.
