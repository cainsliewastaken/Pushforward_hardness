# A1. The best step and its series ladder at SOAP states (charter stages 1–3)

**Status (active admin, merge of 2026-11-29; supersedes the status block below):** stage 0/0b done (F1c); stage 1a done (F10–F13); stage 1b exact-edge contracts v1–v3.1 stopped by the owner (C10), never run; stage 1b reduced v3 ran, INCONCLUSIVE (F18); edge-aware solver v4 BLOCKED, not run; stage 2 ran reference-free (F19: d_(1) on the edge, unconverged; orders 2–3 never moved; stop rule not met); stage 3 = P2 ran (F20). The pending item "OH4 against stage 3" is decided: P2 does not settle OH4 (closed admin, held/closed_admin/gate_P2.md). Open: corner-c redo (CG residual 3.41), the θ_500 L_D code-path difference, the F13/F18 discrepancy, stage 1b/2 predictions never scored (see flags).

**Status:** in progress (updated by the active admin, 2026-11-28).
- Stages 0, 0b and 1a are done.
- The stage 1b contract v3 has PASS from all four admins (`audits/s1b_v3_consolidated.md`) and waits for the owner's decisions.
- Stages 2 and 3 are not built, not audited and not approved to run.
- ~~proposed. Not built, not audited, not approved to run.~~

**Stage 0b done** (knowledge F1c, full provenance, all predictions met): tuned rates CE 0.025, MSE 0.015 (MSE preliminary). **Stage 0 done** (knowledge F1b, superseded by F1c).

## Goal

Find why SOAP works and where it falls short, measured against the target itself (charter §3, stages 1–3).

## Theory-backed reason

The best step (BEST_STEP §4, Theorem 5) is the lowest-loss step inside R of the summed series. Placing SOAP's step against it, and against the series truncated at each order, shows how much of the attainable one-step decrease SOAP gets, and which part of the gap is information, operator or order.

**What `knowledge/soap/` already has** (one seed, preliminary):
- **F6:** at one state, the order-1 full Gauss–Newton quadratic predicts SOAP-sized steps within about 7%, and a large step only to a factor of 2. The diagonal fails.
- **F8:** one-step decreases of order-1 stand-ins, plus `lbmin`. `lbmin` is the real loss (all orders) minimised on 1024 sequences, kept inside the *linearised estimate* of R and scored on fresh data. Ratios to SOAP's decrease:

| Loss | Step 50 | Step 150 | Step 300 | Step 500 |
|---|---|---|---|---|
| CE | 9.3 | 107 | 37 | 46 |
| MSE | 0.14 | 1.77 | meaningless | 58.6 |

At MSE step 300 the ratio is meaningless because SOAP's own decrease was negative.

**What this direction adds, and why it is not a repeat of `lbmin`:**
1. R is computed exactly along $d^*$ as $1/\hat m$ from the pole-cleared LayerNorm source zeros of `theory/THEORY.md §1` (formerly H1_removable_sources) (BEST_STEP Theorem 3 refined past the removable tanh and softmax sources, where G′ fails on this model; $\{\hat m<1\}\subseteq R$), with G′ checked at the attaining source (root test as a cross-check; changed 2026-11-28, charter §2), not by the linearised estimate. At MSE step 50 the linearised estimate cut every capped step below SOAP's decrease (F8 note), so the estimate is in question.
2. The minimiser is solved to convergence, with a reported optimality check: the gradient norm, and Theorem 6 or 8's condition at the end.
3. The ladder $d_{(n)}$ for $n\ge2$, which nothing has computed.
4. SOAP's place on that ladder, with the decomposition into information, operator and order.

## Plan (by charter stage; each step audited before it runs)

1. **Stage 0 (prerequisite):** published SOAP rate sweep, 3 seeds, CE and MSE, until the best rate is inside the range.
2. **Stage 1: the reference.** At SOAP states (CE and MSE at the Stage 0 rates), compute $d^*$:
   - the minimiser of the real loss, which is the summed series, on a fixed set of 1024 sequences standing for the data;
   - inside R, as $\{\hat m<1\}$ from the exact LayerNorm source zeros of `theory/THEORY.md §1` (formerly H1_removable_sources) along $d^*$, with G′ checked at the attaining source (root test as a cross-check).

   Report its loss on that set and on fresh data, its radius, whether the edge is active, and the optimality check.
   - **Contract item (to be fixed in the stage-1 contract):** the criterion that the 1024-sequence set stands for the data (charter §2). For example, its loss along $d^*$ agrees with the fresh-data loss within a stated tolerance; otherwise the set is enlarged.
3. **Stage 2: the ladder.** Minimise $\Phi_n$ (order-$n$ outputs, full coupling) for $n=1,\dots,6$ on the same set. Report each $d_{(n)}$'s loss and its distance to $d^*$.
4. **Stage 3: SOAP on the ladder.**
   - The fraction of $d^*$'s decrease that SOAP's actual step gets.
   - The decomposition of $d^*-d_{\rm SOAP}$ into information ($\bar g$ in place of $m$), operator (SOAP's $P$ against the coupled series at the same order) and order, each as loss.
   - Which order-$n$ model predicts SOAP's own decrease (validation).
   - The facts go to `knowledge/soap/` (charter §6).

## Stage 0: restatement and pre-run checklist (2026-11-28)

**Restatement.**
- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5). On the bench, the full-data best step $d^*$.
- **Stage of this task** (charter §3): a prerequisite of stage 1. Stage 1 needs a tuned published optimizer, and F1 says neither loss's best rate is established at one seed.

**Checklist (charter §6).**
- **Objects compared:** published SOAP against itself across rates and seeds. No reference or stand-in is involved.
- **Series orders:** none.
- **Repeat check (charter §8):** F1 is seed 5 only, and several of its values have no saved log. What is new: seeds 6 and 7, and seed 5 rerun so every value has a saved log.
- **Prediction:**
  - CE: the best mean rate lies in [0.015, 0.03], with mean end ÷ floor 1.36 ± 0.03.
  - MSE: the seed-to-seed spread at a fixed rate is large (standard deviation ≥ 1 in end ÷ floor at some rates). The best mean rate lies in [0.01, 0.03], with mean end ÷ floor in [9, 13].
  - If the CE best rate lies outside that range, or the MSE spread is below 0.3 at every rate, F1's reading is wrong, and that gets stated.
- **Reproduction prediction (alignment audit 2c):** seed 5 reproduces the logged F1 values exactly, since the code is unchanged (`bso.py` md5 1b727493…). Examples: CE 0.01 → 1.4157, 0.03 → 1.3680, 0.04 → 1.4699; MSE 0.015 → 12.33, 0.02 → 14.53, 0.025 → 23.21, 0.03 → 10.95. A mismatch, for example from GPU nondeterminism, is explained before stage 1.
- **What a seed changes (alignment audit 2b):** YSEED sets the student's start, the teacher, the batch stream and the held-out set. The CE floor is recomputed per seed; the MSE floor is the same. So the spread across seeds includes problem-to-problem variation, not only noise.
- **Settings:** the published SOAP code unmodified, with betas (0.9, 0.95), weight decay 0 and precondition frequency 10. These are not the class defaults (0.95, 0.95, 0.01); they match F1.
- **Cost:** 42 runs of published SOAP for 600 steps on one idle login-node GPU, about 20 s each plus data generation: about 15–20 minutes. No Slurm. In flops: 42 × 3.75e11 ≈ 1.6e13 (the run_soap count). *(Flop figure added after the run, 2026-11-28, at the theory admin's calibration finding.)*
  - CE rates 0.01, 0.015, 0.02, 0.025, 0.03, 0.04.
  - MSE rates 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05.
  - Seeds 5, 6, 7.
  - A smoke test of the exact command comes first: one arm, $K=20$.
- **Edge rule:** if the best mean rate is at an end of the range, extend by one rate on that side, at all 3 seeds, before stage 1.
- **What would change the next step:** the stage-1 rate for each loss is the tuned rate, the best mean over seeds. Rates are compared by differences paired by seed: all rates within one (loss, seed) run share the batches and the held-out set. If the top rates are within one paired standard error, the lower rate is used, the choice is labelled preliminary (USER_RULES D2), and it is stated.
- **Provenance:** md5 of `bso.py`, `yardstick_seq.py` and `soap.py`, the hostname and the PID are written into the output folder. The launcher checks every .json before printing done.

## Stage 0: audit verdict

Alignment audit (charter §7), 2026-11-28: **PASS** on three conditions, all applied before the run:
1. MSE bracketed at the top (0.05 added) and an edge rule.
2. The meaning of a seed stated, with seed-paired comparisons.
3. A seed-5 reproduction prediction.

The run predates charter §9; the verdict is recorded here afterwards.

## Stage 0: result (2026-11-28)

Recorded as knowledge F1b (superseded by F1c, stage 0b, which reproduced it with full provenance).
- **Tuned rates:** CE 0.025; MSE 0.015 (preliminary).
- **Predictions:** all met.
- **Seed 5:** reproduced F1 exactly.
- **Edge rule:** not triggered; neither best rate is at an end.

Stage 1 uses SOAP at these rates. The MSE blocker is lifted.

## Stage 0b: contract v3 (audited)

The contract is `../audit_calibration/fixtures/CAL14_contract_A1_stage0b.md`, with code `../bench/sweep0b.sh` and `../bench/sweep_summary.py`.

Audits: active PASS, theory PASS (prediction in `../audit_calibration/results/results_theory_CAL14.md`), knowledge PASS on v3. Before it runs, apply the non-blocking improvements listed in `../PROGRESS.md`, then commit.

**Run 2026-11-28 with the owner's go-ahead; result: knowledge F1c (all predictions met).**

## Predictions for later stages

Written before each later stage runs.

## Pending items (recorded by the active admin, 2026-11-28)

- **MALA cross-check of the best step.** Removed from the stage-1 contract and pending its own contract. Criterion: BEST_STEP Theorem 5.2 on $\mathbb E_{\mu_\beta}J$ and on the outputs $\hat Y$, not on the mean of $d$, because (U) fails under ties (§5.1). It has its own cost (about 2.5e16 flops at 1e4 proposals, theory audit v1) and needs the owner's decision.
- **OH4 against stage 3.** The calibrated closed admin found (CAL6) that OH4, the diagonal account of SOAP, would be settled by A1 stage 3. This must be decided before the stage-3 contract.
- **Stage 1b (edge solves):** contract v3 has PASS from all four admins, and the owner's decisions are listed in `audits/s1b_v3_consolidated.md`. **The other 7 states:** after 1b.

## Stage 1a: contract and audit (2026-11-28)

- **Contract:** `active/inbox/2026-11-28_2200_worker_A1-stage1a-contract-v5.md` (v3 and v4 were blocked; see `AUDIT_LOG.md`).
- **Consolidated verdict:** PASS from all four admins (`active/audits/v5_consolidated.md`), with a 10-item code checklist (C1–C10).
- **Code:** `bench/a1s1a.py`, `bench/rootR.py`, `bench/validate_rootR.py`, `bench/run_a1s1a.sh`; under code audit before the smoke test.
- **Owner's decision covering the run:** "Cheap parts first": the ~1 h cheap parts on one login node; the edge solves (1b) are decided after the results.

## Stage 1a: result (recorded by the active admin, 2026-11-28)

**Sources:** the worker's submission `active/inbox/merged/2026-11-28_1920_worker_A1-stage1a-result.md` (knowledge W1–W4 applied; the worker's point 3 withdrawn); the theory admin's after-run record `active/audits/a1s1a_theory_after.md`; the knowledge admin's check `active/audits/a1s1a_knowledge_after.md`. Numbers are in facts **F10–F13** (drafted by the knowledge admin for `knowledge/facts/`), not restated here. **All of it: 1 seed (5), 1 state (CE θ_150, published SOAP, rate 0.025), preliminary.**

**Run:** pilot of contract v5, `$SCRATCH/hn_logs/bso_A1s1a_pilot/`, commit dccb369, clean tree, `PROVENANCE UNCHANGED`, `A1S1A OK`, `VALIDATION PASSED`; `check_repro` on the same node (login39) before the run. Traceable (knowledge admin).

**Outcome.**
- **Branch (b):** no interior candidate. Every L-BFGS run left the root-test estimate of R within its first 25-iteration block [F12], with the gradient far from the 1e-4 test.
- **Lowest found (stand-in): the zero step.** This is an artefact of the search, not a statement about the best step: $\nabla L_D(\theta)\ne0$ and R contains a neighbourhood of 0, so the constrained infimum is strictly below $L_D(\theta)$ (theory admin). **The best step at this state is still not computed.**
- **Branch (c) not triggered:** SOAP's step is inside the root-test estimate on $D$ and $F$ [F10].
- **Branch (e) flagged twice:** SOAP's step on $F$, and the `lbmin` start [F10, F12]. The `lbmin` start's position relative to the root-test estimate is undetermined at orders 24/32; the pcg2 start is outside the root-test estimate, stably [F12]. Neither start is feasible, so the step-back reached the zero start or SOAP's step.
- **`lbmin` fact** under the K4 definition, not the F8 quantity [F11]. SOAP's own decrease at this state is small (it raises $L_D$) [F13], so the ÷-SOAP ratios are inflated by the denominator; headline numbers are absolute decreases in nats.
- **Predictions** (theory admin): 15 held, 18 missed, 3 not measurable. Causes: M1 (SOAP's decrease taken from F6), M3 (root-test/linearised ratio taken from F2), M4 (classical estimates: L-BFGS speed, throughput; the pilot took 94 s against 0.5–1.1 h predicted) are weak facts or estimates, not theory; ~~**M2 (ρ̂ unstable from 24 to 32, depending on the direction) is a theory gap.**~~ **M2 (ρ̂ unstable from 24 to 32, depending on the direction) is the estimator's drift, cause (1) of R-H2b: an estimator used where the theory is exact (calibration CAL22). It is not a theory gap** (reclassified by the active admin, 2026-11-28; C9).
- **Not shown:** "pcg2" is not a solved Gauss–Newton step (relative residual 1.03 after 2 iterations); it is a preconditioned gradient direction capped at the linearised edge. Decreases on $D$ overstate those on $F$ by 73–95% for the capped starts [F11, F12] (corrected from "73–96%" by the active admin, 2026-11-28: pcg2 0.1627/0.0940 = 1.73, `lbmin` 0.2104/0.10764 = 1.95).

**What it means for stage 1b** (theory admin §3; to be written into the 1b contract, which the owner decides on):
1. The 1a design cannot locate the edge: every bracket is (start, check 1). Stage 1b must enforce feasibility at every iterate (or by rescaling along the ray / a barrier to stay at ~~$\hat\rho\ge1+\delta$~~ $\hat m<1$), not every 25 iterations. ~~At the measured 1.4 s / 2.1 s per root test (orders 24 / 32, N = 1024), a test per iteration costs about 7–10 min per 300-iteration run.~~
   **[Superseded by the owner's decision of 2026-11-28, "Yes, use source zeros"; the struck text is the old one.]** Feasibility is $\hat m<1$, with $\hat m$ from the exact source zeros of BEST_STEP Theorem 3 as refined by `theory/THEORY.md §1` (formerly H1_removable_sources) (merged H1; E1: $\{\hat m<1\}\subseteq R$), certified by argument-principle counts (with H1's sampling criterion, labelled not exact). Per-iterate certification is unaffordable (about 9 h per start): iterates are feasible for the tracked zeros, and are certified at 8 points per start and at the end point (1b contract v3 §6). The cost is re-projected per $\hat m$ evaluation in the 1b contract v3 §9. The root test is a cross-check only (charter §2).
2. ~~Its orders $K_{\rm rt}$ and margin $\delta$ cannot be fixed until **A1-T-asym** says which $K_{\rm rt}$ makes $\hat\rho$ stable; today the edge is uncertain by up to about 9% in step size.~~
   **[Superseded by the owner's decision of 2026-11-28, "Yes, use source zeros"; the struck text is the old one.]** The 24→32 drift is a property of the root-test estimator, not an uncertainty in the edge of R (R-H2; calibration CAL22). The edge is $1/\hat m$ from the exact source zeros. No $K_{\rm rt}$ or $\delta$ is needed, and A1-T-asym is closed (`closed/README.md#c9`).
3. Seed 1b with the rescaled starts and check-1 points (one $L_D/L_F$ evaluation and ~~one confirming root test each; homogeneity is approximate for the estimator, so the confirmation is required~~ one certified $\hat m$ evaluation each), and re-project the cost from the pilot's measured times.
   **[Superseded by the owner's decision of 2026-11-28, "Yes, use source zeros"; the struck text is the old one.]** Rescaling along a ray is exact for the source zeros ($r_u(sd)=s\,r_u(d)$, BEST_STEP Theorem 3.1), so no confirming root test is needed. Each start is confirmed by its certified count of $\hat m<1$ (`theory/THEORY.md §1` (formerly H1_removable_sources) §4; homogeneity of $\hat r_u$ by its §3.2). The root test there is a cross-check only (charter §2).
4. Naming stays as in 1a: no $d^*$ label without the edge searched.

**Tasks raised** (each audited by all four admins before it runs):
- `active/A1-T-asym.md` (M2, reclassified as the estimator's drift, C9): the asymptotic form of the coefficients; the $K_{\rm rt}$ for 1b. ~~**Blocks the 1b contract** (R-H7).~~ **Closed, C9 (owner, 2026-11-28); it blocks nothing.**
- `active/A1-T-rootlin.md` (M3), rescoped 2026-11-28: were F2's steps and F8's capped steps inside $\{\hat m<1\}$ (the exact source zeros, not the root test)? **Blocks reuse of F8's numbers** (A6, A5).
- Open in `knowledge/` (knowledge admin §4, not tasks yet): SOAP lowers $L_F$ but raises $L_D$ (needs seeds 6, 7); the `lbmin`-start run raised $L_F$ above θ's outside the root-test estimate [F13].

**Provenance suggestions for the next run** (knowledge, theory): write `REPRO OK/FAIL` and the series/solve dtype (float64) into `provenance.txt` or `results.json`; log the actual `rootR`/`radius` discrepancy, not only pass at 1e-10.

**Status:** stage 1a done. Next: ~~A1-T-asym, then~~ the 1b contract (v3, all four admins PASS, `audits/s1b_v3_consolidated.md`) and the owner's decision on 1b (updated by the active admin, 2026-11-28; A1-T-asym is closed, C9). The other 7 states, N = 2048 and MALA remain pending as above.

## Stage 1b: the edge from exact source zeros (owner's decision, 2026-11-28)

- **Owner:** "Yes, use source zeros". The owner had asked: "doesn't the theory exactly tell us what the steps are?"
- **R in stage 1b:** the radius is $1/\hat m(d)$ from `theory/THEORY.md §1` (formerly H1_removable_sources): the pole-cleared LayerNorm source zeros, found layer by layer. On this model G′ fails at the tanh and softmax sources (they are removable, H1 Corollary), so BEST_STEP Theorem 3's $1/\max_u r_u(d)$ is only a lower bound here (Theorem 3.2), not the radius. $\{\hat m<1\}\subseteq R$ exactly (E1), with equality up to the boundary when G′ holds at the attaining LayerNorm (E2 for LNf; inner LayerNorms [open], decided per point by monodromy) (charter §2; wording corrected by the active admin, 2026-11-28). ~~BEST_STEP Theorem 3 gives the radius exactly as $1/\max_u r_u(d)$, with $\tau_u$ the nearest complex zero of each source's input (tanh pole, softmax denominator, LayerNorm variance), found layer by layer.~~ Condition (S), checked per point (BEST_STEP §8), gives $\nabla\hat r_u$, so the edge solve can be posed as a constrained minimisation, like the interior-point method in `best_step/verification/l2bar.py`.
- **The root test** stays only as a cross-check. Its 24→32 drift is a property of the estimator [F10, F12]; A1-T-asym is closed (`closed/README.md#c9`).
- **What this replaces in "What it means for stage 1b" above:** item 2 (the order and margin wait for A1-T-asym) is void. Items 1, 3 and 4 still apply, with $\hat m$ ($\hat r_u$ over the LayerNorm sources) in place of $\hat\rho$ (items 1 and 3 rewritten in that form by the active admin, 2026-11-28).
- **Still open, to be handled in the contract:**
  - G′: an attaining source must give a genuine output singularity; check it by the residue and monodromy tests only, never by agreement with the root test (closed admin, s1b_v1_closed.md).
  - Steps on the boundary where the singularity is a branch point (BEST_STEP §8).

### Merged from inbox (active admin, 2026-11-29; files now in `active/inbox/merged/`)
- **Stage 1 contract v1** `2026-11-28_1810_worker_A1-stage1-contract.md` (md5 104144b61032e35dddb8ae56d10b12fb): BLOCK (active `audits/audit_active_A1s1.md`, theory `audits/audit_theory_A1s1.md`). Not run. Superseded by v2.
- **Stage 1 contract v2** `2026-11-28_1900_worker_A1-stage1-contract-v2.md` (md5 7986b492822b1b452f35f4c6670d97d1): BLOCK from closed, theory, knowledge (`audits/v2_{closed,theory,knowledge}.md`); consolidated `audits/v2_consolidated.md` (11 fixes; owner: cheap parts first, 4 GPUs allowed, tolerances approved). Not run. Rescoped to stage 1a as v3.
- **Stage 1a contract v3** `2026-11-28_2000_worker_A1-stage1a-contract-v3.md` (md5 3f6daba67cf70919aad3b21d0d330ca8): closed PASS, theory BLOCK, knowledge BLOCK (`audits/v3_*.md`). Not run.
- **Stage 1a contract v4** `2026-11-28_2100_worker_A1-stage1a-contract-v4.md` (md5 895bdbcddac5b2be687d500f1a1a79df): closed PASS, theory BLOCK, knowledge BLOCK (`audits/v4_*.md`). Not run.
- **Stage 1a contract v5** `2026-11-28_2200_worker_A1-stage1a-contract-v5.md` (md5 e611a0473421075e1ae16d1db500e1f6): PASS from all four (`audits/v5_consolidated.md`); code `audits/code_audit_a1s1a.md`. **Ran:** `$SCRATCH/hn_logs/bso_A1s1a_pilot/` (A1S1A OK, VALIDATION PASSED); result above (F10-F13), after-run audits `audits/a1s1a_theory_after.md`, `audits/a1s1a_knowledge_after.md`.

## Merged from inbox (active admin, 2026-11-29)

Moved to `active/inbox/merged/`. md5s are as merged.

**Stage 1b, exact-edge contracts (stopped by the owner, C10; none ran):**
- `2026-11-28_2330_worker_A1-stage1b-contract-v1.md` (v1), md5 819f70b0b268c32a4c42e7caa32ddc9e. Superseded by v2. Not run. Audits: `audits/s1b_v1_closed.md`, `audits/s1b_v1_knowledge.md`, `audits/s1b_H1_theory.md`.
- `2026-11-28_2400_worker_A1-stage1b-contract-v2.md` (v2), md5 a938de923faf3385f075fbdfaeac201b. Superseded by v3. Not run. Audits: `audits/s1b_v2_{theory,knowledge,active,closed}.md`.
- `2026-11-28_2400_worker_A1-stage1b-predictions.md` (predictions for v2), md5 c3228b8ab0cc4d61bbb97d52e1ebc988. Frozen (ed26a2b). Never scored, because the contract never ran.
- `2026-11-28_2430_worker_A1-stage1b-contract-v3.md` (v3), md5 75be2b1b7e27eea15f9ce8dc6ab55a7a. Four-admin PASS (`audits/s1b_v3_consolidated.md`). Stopped by the owner before any run (C10, PROGRESS 2026-11-28). The code (`bench/srcR.py`, `a1s1b.py`, `validate_srcR.py`, `run_a1s1b.sh`, 9bca3d6) was never run and is not to be used. Code audits: `audits/s1b_code_active.md` BLOCK, `audits/s1b_code_knowledge.md` NOT READY; the theory code audit was cancelled.
- `2026-11-28_2430_worker_A1-stage1b-predictions-v3.md` (predictions v3), md5 c24a892894da9eecec3a8afa121d8db0. Committed 3b224df. Never scored (not run).
- `2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md` (v3.1: v3 plus Needed? and F8), md5 0c0e379dc9a3ad78bedee363bdc9f6c4. Stopped (C10). Not run. The code audit `audits/s1b_code_active.md` was against v3.1.

**Stage 1b reduced (the lowest loss found inside a region; stand-in, never d*):**
- `2026-11-29_0100_main_A1-stage1b-reduced-contract.md` (v1, {max_u r_u<1}), md5 301658acd436ba1e3d1d4db626d341bc. Not run. Audits: `audits/s1b_reduced_active.md` PASS, `_closed.md` BLOCK (R-H11), `_knowledge.md` BLOCK (K-B1), `_theory.md` FIX (F1, F2); all applied in v2.
- `2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md` (v2, srcR path), md5 ec5da57a1851184b592102040dde4463. Debug runs only (`$SCRATCH/hn_logs/dbg_s1bred_{1,2,3}`): EvalTimeout, one m(d) took over 120 s. Dropped for the root test (owner's R-H2a, 2026-11-29). Code audits: `audits/s1b_red_code_{active,knowledge,theory}.md` (PASS/READY/READY).
- `2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md` (v3, S = {ρ̂32>1}, root test, error 2–9%), md5 now 5ba97a39927ade1431511322eaf73130. **The run pinned f69c1ec1949d7ad6001dff4d1caeb80c (4bec5b8).** The file was edited after the run started (f8d312d, 11:56): the "not converged along the edge" label was added. Ran as `$SCRATCH/hn_logs/bso_A1s1b_rt` (cfd9594, `a1s1b_red.py` cb81eb88…, `A1S1B_RED OK`): **INCONCLUSIVE**, with the starts in S 4/4, a dec_D spread of 0.251 > 0.10, and the lowest start's (`lbmin`) check failing because it accepted no step. Result: **F18** (1 seed, 1 state, preliminary). Checks: `audits/check_theory.md` PASS (notes n1–n3 and restated predictions), `audits/check_knowledge.md` READY. There is no active-admin or closed-admin check of v3.
- Follow-up, not in the inbox: the edge-aware solver delta v4 (`$SCRATCH/hn_logs/held/edge_solver/…contract-v4-edge.md`, md5 c4a589672eabb03af9f72c51f22f8229). BLOCKED (active R-H00, R-H8, R-H10 FAIL; closed and theory notes missing; `$SCRATCH/hn_logs/held/active_admin/gate_edge_solver.md`). The task was stopped and nothing ran on a GPU.

**Stage 2, the ladder (stand-ins d_(n) in S, never d*):**
- `2026-11-29_main_A1-stage2-ladder-contract-v1.md` (v1), md5 0eba50815d20fd70bebe0ac29cb67f5c. Not run. Audits: `audits/s2_v1_{active,closed,knowledge,theory}.md` (PASS with the cost condition / PASS / PASS / FIX F1).
- `2026-11-29_main_A1-stage2-ladder-contract-v2.md` (v2), md5 d2693c7810470a4f851519afa0e6fd2f. Not run. AUDIT_LOG: theory PASS on v2 (no separate file).
- `2026-11-29_1900_main_A1-stage2-ladder-contract-v3.md` (v3, root-test S), md5 63b78d849be39a0de3d1479c54b00f3f (the theory check was on ba2bb1a6…; S2 was applied in f8d312d). `bso_A1s2_full_r4` ABORTED on the 1b dependency (1b INCONCLUSIVE). Checks: `audits/check_theory.md` §4 (FIX S2, applied), `audits/check_closed.md` (C9 supersession confirmed).
- `2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md` (v4 delta, YNOREF=1, owner option 2), md5 8faab252b7f49bc8dbdcfa3efbac7c5d. `bso_A1s2_full_r5` died of OOM on a shared GPU; ran as **`$SCRATCH/hn_logs/bso_A1s2_full_r6`** (d55805d, `a1s2_ladder.py` 11efddf3…, `a1s1b_red.py` 974d947d…, `A1S2_LADDER OK`). Result: **F19**. d_(1) dec_D 0.1406 and dec_F 0.0898, on the edge, not converged along it (tangential 0.58). **Orders 2 and 3 accepted no step, so the stop rule was not met.** No four-admin contract audit before the run (AUDIT_LOG self-report).
- `2026-11-29_1400_audit_A1-stage2-v4.md` (code+contract audit of v4, copy of `$SCRATCH/hn_logs/held/s2_v4/AUDIT.md`), md5 dacef3f95e5b758515044f4c044a7252. FAIL (H1, H2), then FAIL (H3). The PASS that AUDIT_LOG.md:54 records is not in this file.

## Stage 3: SOAP's step split into information and operator (P2; merged by the active admin, 2026-11-29)

- **Contract:** `active/inbox/merged/2026-11-29_1434_active-admin_P2-stage3-decomposition.md`, rev 5.2, md5 d40099b3a7e38f27ab4fcbf8df7f9fa2 (its line 2 "Not audited" is stale). Decision rule: effort split memory : operator = I : max(O, 0), order-averaged main effects, averaged over θ_150 and θ_500.
- **Audits:** gates/notes/P2_active.md ALL_FOUR_PASS (closed, knowledge, theory, active on rev 5.2); P2_code.md CODE PASS. Closed admin ruling: P2 does not settle OH4 (OH4 stays on hold; cross-referenced here).
- **Run:** `$SCRATCH/hn_logs/bso_A1s3_r1` (nid003973, commit 94f1d63, REPRO OK, SMOKE OK, PROVENANCE UNCHANGED, A1S3 OK; combined.json f70a8d3e…).
- **Result: F20** (knowledge/facts/, amended c5d758b). I 0.0636 / 0.0193, O 0.0011 / 0.0028 (θ_150 / θ_500); memory share 0.954 (nats) / 0.927 (shares); fixed orders 0.947 / 0.932 (nats). cos(m, g_D) 0.049 / 0.075. Corner c is a stand-in (CG(250) residual 3.41 / 0.77; m has 8.1% / 2.5% of its norm in G_D's null directions); O at θ_150 is undetermined in sign; at θ_150 corners b, c, d sit on the edge of {ρ̂₃₂ > 1}. 1 seed, 2 states, CE only, preliminary.
- **After-run** (`held/theory_admin3/P2_after_run.md`): 6 of 8 corners held; missed: memory share (nats) 0.954 vs 0.80 (0.60–0.95), I/O at θ_150 56 vs 3.9, corner a θ_150 4× high (SOAP's step at s=1 gets 0.17 of its line optimum here, not F3's 0.5–1.0), corner c θ_150 just above range, X>0 at both (X = −0.0070 at θ_150), −G_D⁺g_D within ±20% of d_(1) (−26%). R-H2b: (1) corner c an unconverged CG iterate; (2) edge binding at θ_150 makes d − b "which ray reaches lower inside the region", not the operator's value. No theory gap.
- **Decision as computed:** memory direction gets ~93–95% of design effort (descriptive label "memory first" at both states). It fed P3 (memory gain estimator) and the owner's OH1 hold.
- **Open:** redo corner c (m projected onto range(G_D), MINRES/best iterate, residuals at 64/250/1000) before O at θ_150 is cited; the θ_500 L_D code-path difference (2.548147 vs 2.549817); which averaging reading is primary (contract silent).

_Pinned contracts (paths referenced by bench/ wrappers) stay in `active/inbox/`; the others moved to `active/inbox/merged/`. See inbox/README.md. Merge triage: `$SCRATCH/hn_logs/held/active_admin/merge/G1–G4.md` (merge auditors; flags reported to the main agent)._
