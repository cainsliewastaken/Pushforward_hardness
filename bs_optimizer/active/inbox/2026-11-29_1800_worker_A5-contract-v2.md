# A5 contract v2: why SOAP's late CE steps are short of their line optimum, and whether that costs end loss

Worker submission, 2026-11-29. Task file: `active/A5_soap_late_steps_short.md`. Status: **draft v2 for a delta audit. Only tiny smoke runs have been made; the real runs need the owner's yes.** Nothing here has been audited.

**Changes from v1** (audits `active/audits/a5_v1_{active,closed,knowledge,theory}.md`):
1. **Grid (all four admins, required fix):** the line-grid top is 64, with no cap. `edge_lin` is a cross-check column only and never enters the grid.
2. **Label (theory admin, F2):** every line optimum, $\eta^{\rm line}$ included, is named "the real-loss line optimum along SOAP's step (membership in R not checked)". It is not called T1's family-best.
3. **No $m(d)$ (main agent's instruction, 2026-11-29):** the exact-R addendum is left out entirely. A5 uses no `srcR` code, so the v1 citation of `a1s1b_red.py`'s working-tree md5 (knowledge fix 3) is gone.
4. **Facts (knowledge fixes 1 and 2):**
   - the new fact **complements** F3 (a different rate and different states), and does not supersede it;
   - the F3-log computation is now a script with an md5 (`bench/a5_f3log.py`), and its output has an md5;
   - the stage-1 trigger compares a summed one-step estimate with an end-loss threshold, so it is stated as a trigger only.
5. **Code:** `bench/a5_line.py` and `bench/run_a5_line.sh` are written and smoke-tested. Costs are updated from the measured time per checkpoint.

## Decision (R-H00; first, owner 2026-11-28)

- **Next decision this changes:** whether the step size along SOAP's own direction late in training goes onto the stage-4 design list (concretely: a per-state rate on published SOAP's direction in the tail of training, such as DESIGN O4's $\eta^*$ at one Jacobian–vector product per step), or is recorded as explained and dropped. A secondary consequence: if the tail is worth a lot, the baseline's linear-decay shape (only its peak rate was swept, F1c) becomes a question for the owner under R-H4.
- **Precision that decision needs:** coarse. The answer only has to say whether the end-loss value of fixing the tail is above or below **0.0063 in end loss ÷ floor**, at 3 seeds. That is the smallest paired difference F1c resolved between neighbouring rates (0.02 against the tuned 0.025, standard error 0.0022).
- **Expected effort: small.** One measure-only script (written; smoke passed) and about 3 min of login-node GPU for stage 1. Only if stage 1 triggers it, stage 2 needs one more script and about 3 min.
- **Stop condition:**
  - Stop after **stage 1** if the estimated tail value $G_{\rm tail}$, scored on an independent set, is below 0.0063 × floor on the mean of 3 seeds. Then record A5 as explained: the shortfall is the schedule's tail, and its estimated one-step value is below the threshold.
  - **The trigger compares unlike quantities:** $G_{\rm tail}$ is a summed one-step estimate, while 0.0063 is an end-loss difference. It only decides whether stage 2 runs; no conclusion about end loss rests on it.
  - Otherwise run **stage 2** once, and stop after it whatever it shows.
  - Not in scope, even if it stays open: why the line-optimal rate falls slowly over training. No plausible answer to it changes the decision above.

**Restatement (charter §6).** The goal is the highest accuracy per flop (charter §1), with tuned published SOAP as the reference point. The object here is not $d^*$. It is **the real-loss line optimum along SOAP's step (membership in R not checked)**, a stand-in that is never called best. It would be TOOLS T1 item 4's family-best for the one setting "overall rate" only after an R check, and this contract makes no R check. Stage: charter §3 stage 3 (why the existing optimizer does what it does), restricted to the scale along SOAP's own direction.

## What is explained already (worker computation from an existing log; unaudited)

**[exact] identity.** Published SOAP with weight decay 0 makes the step $\eta_k u_k$, where $u_k$ does not depend on this step's rate (`soap.py` lines 178–192: `step_size = group["lr"]`·bias corrections; `p.add_(norm_grad, alpha=-step_size)`). So
$$s_{\rm line}(k)=\eta^{\rm line}_k/\eta_k,\qquad \eta_k=\eta_0\,(1-(k-1)/K),$$
where $\eta^{\rm line}_k$ is the rate of the real-loss line optimum along $u_k$ (membership in R not checked). "SOAP's late steps are short" therefore splits into a mechanical part (the linear decay goes to 0) and the behaviour of $\eta^{\rm line}_k$.

**Computation.** `bench/a5_f3log.py` (md5 275f7c1359fed4e8454bdae221fcca9b) reads only the JSON:
- command: `python3 a5_f3log.py $SCRATCH/hn_logs/bso_diag/ce-soap-0.02.json`;
- input md5 c65f843ce928f44068750ac05a96539d (the input JSON's md5 is also printed in the output);
- output: `$SCRATCH/hn_logs/dbg_a5_f3log/out.txt`, md5 0177a3f5ede1e524b7acdd67a5b482fa.

The values are from F3's run: seed 5, rate 0.02 (untuned), so preliminary. In F3's own run, the grid was capped by `edge_lin`, and $s$ was chosen and scored on the same set.

| k | 105 | 205 | 305 | 405 | 485 | 505 | 525 | 545 | 565 | 585 |
|---|---|---|---|---|---|---|---|---|---|---|
| decay $\eta_k/\eta_0$ | 0.827 | 0.660 | 0.493 | 0.327 | 0.193 | 0.160 | 0.127 | 0.093 | 0.060 | 0.027 |
| $s_{\rm line}$ | 0.878 | 0.677 | 0.68 | 1.33 | 0.826 | 1.89 | 2.09 | 2.57 | 6.51 | 8 (grid top) |
| $\eta^{\rm line}_k/\eta_0$ | 0.726 | 0.447 | 0.336 | 0.433 | 0.160 | 0.302 | 0.265 | 0.240 | 0.390 | ≥0.213 |

**Reading (preliminary):** $\eta^{\rm line}$ falls slowly, to about 0.2–0.4 of $\eta_0$ from step 305 on, and the linear decay crosses below it near step 500. That accounts for $s_{\rm line}$ going from about 1 to 8. So the open question is **"does the tail below $\eta^{\rm line}$ cost end loss?"**

**First size estimate, from the same output:** $G(k\ge505)=\sum20\,(L(1)-L(s_{\rm line}))=0.067444$ nats, which is 0.036625 × floor. Its defects:
- it is biased upward: $s$ was chosen and scored on the same set;
- the grid was pinned at 8 at step 585;
- it is **[truncation: one step at a time, additive over steps, interpolated over 20-step gaps]**.

BEST_STEP §8 covers nothing about more than one step or the final loss. The knowledge admin has confirmed these values (`a5_v1_knowledge.md`).

## Needed? (R-H0; answered by the proposer before the task is sent to audit, owner 2026-11-28)

- **R-H0a, theory:**
  - $s_{\rm line}=\eta^{\rm line}/\eta_k$ follows exactly from homogeneity in the rate.
  - $\eta^{\rm line}_k$ is a one-dimensional minimisation of $J(\theta+\eta u_k)$ (TOOLS T1 items 1–2 with $h$ = an overall rate factor), which the theory gives as a computation. The task computes it, with $J$ estimated on 1024 fresh sequences. That is a sample estimate of a population expectation, with no finite exact form on this streaming bench; it follows the charter §2 convention.
  - Whether the tail costs **end** loss is not decided by the theory:
    - BEST_STEP §8 lists it as not proved;
    - T1's nuances mark a setting's effect on later steps [open];
    - DESIGN §4 / M4 needs hypotheses that are not established here.
  - **So:** stage 1 computes what the theory gives; stage 2 measures what it does not decide.
- **R-H2 / R-H2a, R:**
  - No line point is checked against R, and every reported line optimum carries the label "membership in R not checked".
  - `edge_lin` (the linearised source rate on the training batch, order 1) is printed as a cross-check column only. It never limits the grid or a choice (closed/SUMMARY: the linearised estimate is not a cap).
  - The exact check (Theorem 3.2's $\{m<1\}$) is left out of this contract by the main agent's decision (2026-11-29).
  - The decision does not depend on it. Stage 2 measures end loss, which needs no R. R would only change the label of stage-1 numbers, as the theory admin accepted (`a5_v1_theory.md`, R-H2a).
- **R-H0b, knowledge:**
  - F3 is one seed (5), at the untuned rate 0.02, with same-set scoring and an `edge_lin`-capped grid: **preliminary**.
  - The new measurement is at the tuned rate 0.025 and 3 seeds, scored on an independent set, with an uncapped grid. These are different states from F3's, so it gets a **new id that complements F3** (assigned by the knowledge admin at merge); F3 gets a pointer note.
  - No fact measures the end-loss effect of the tail.
  - F1c's tuned end losses are reused for pairing and reproduction, not re-measured.
- **R-H0c, closed:** C8 and OH6 are respected (closed audit: PASS on both). The grid-cap repeat flagged in v1 is removed (change 1). C6, C9 and C10 do not apply.
- **So the task is:** a computation of what the theory gives (stage 1) plus a measurement of what it does not decide (stage 2, conditional).

## What is measured

**Common to both stages:**
- Published SOAP (`soap.py` md5 d90c23e2…, unmodified), CE, $\eta_0$ = 0.025 (tuned, F1c), betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay, K = 600, seeds 5, 6, 7.
- Training stream: `bso.make_pool(600)`, copied into `a5_line.py` (`bso.py` is not imported, because other agents are editing it). Reproducing F1c's held-out losses checks that the copy is equal.
- Line losses are computed in float64 on the cast of the float32 state.

**Stage 1: `bench/a5_line.py` (md5 b8847d2ce66aa857708d210857065c6b), measure-only; wrapper `bench/run_a5_line.sh` (md5 0096dc8674cc3ad5d494efe406654a63).**
- **Checkpoints:** every $k$ with $k\bmod10=5$ (60 per run), never a basis-refresh step.
- **Sets:** A (generator 41000+seed) and B (42000+seed), 1024 fresh sequences each. The script asserts they share 0 sequences with each other, with the training pool and with the held-out set (smoke: all 0).
- **Grid:** $s\in\{64\cdot10^{-3(1-i/44)}\}_{i=0..44}\cup\{1\}$, so $s\in[0.064,64]$, with **no cap**. The range is a disclosed measurement choice, not a design constant. An argmin at either end is flagged `lo` / `hi` and reported as a bound.
- **Per checkpoint:**
  - $\eta_k$, $|d|$, and `edge_lin` (cross-check only);
  - $s_A=\arg\min L_A$ and $\eta^{\rm line}_k=s_A\eta_k$ (membership in R not checked);
  - $L_B(0)$, $L_B(1)$, $L_B(s_A)$;
  - the mirror pair: $s_B=\arg\min L_B$, with $L_A(0)$, $L_A(1)$, $L_A(s_B)$;
  - the time taken.
- **Derived per seed:**
  - the crossover $k_x$: the first checkpoint from which $s_A>1$ at every later checkpoint;
  - $G_{\rm tail}=\sum_{k\ge k_x}10\,(L_B(1)-L_B(s_A))$, in nats and ÷ floor **[truncation: one-step, additive, interpolated over 10-step gaps]**;
  - $G_{\rm tail,A}$ (the same on A) and the bias $G_{\rm tail,A}-G_{\rm tail}$ (P4);
  - the whole-run sum on B.
- **Reproduction:** the held-out loss every 10 steps must match `$SCRATCH/hn_logs/bso_A1_sweep0b/ce_s{seed}.json` (the rate-0.025 arm) to a relative difference ≤ 1e-6. Otherwise the script prints `REPRO MISMATCH` and exits 5.
- **Wrapper:**
  - aborts if `YOUT` is not empty, if `bs_optimizer/` has uncommitted changes, or if this node's `check_repro` log does not show 1.3642;
  - provenance START/END (git commit, md5s of the wrapper, `a5_line.py`, `series.py`, `yardstick_seq.py`, `soap.py` and the three reference JSONs; host, GPU, image);
  - each seed runs under `timeout 15m`, followed by an import-md5 check;
  - it prints `A5 STAGE1 OK`.
- **Trigger:** stage 2 runs if the mean over seeds of $G_{\rm tail}$/floor is ≥ 0.0063 (a trigger only, see Decision).

**Stage 2 (conditional): the tail at its line optimum, as an oracle diagnostic.** It is **not a design**: the rate choice uses 1024 fresh sequences per step. It is unchanged from v1 except for the uncapped grid and the label:
- **Before $k_x$:** identical to stage 1.
- **From $k_x$ to 600:** after each `opt.step()`, choose $s_C$ on a new fresh set C (stream 43000+seed), on the same uncapped grid, and set $p\leftarrow p_{\rm old}+s_Cd$. This equals setting that step's rate to $s_C\eta_k$.
- **Report:** end ÷ floor (mean of the last 3 held-out evaluations), with $\Delta$ = F1c tuned − stage 2, paired per seed, shown next to $G_{\rm tail}$.
- **Decision rule:** $\Delta\ge0.0063$ on all three seeds → the tail is a design target with that ceiling (a ceiling, since it includes 32× the information). Otherwise → stop.
- **Code:** its script is written only if stage 1 triggers it, and gets a code audit before it runs.

Both stages compare SOAP against itself at the same rate and seeds, so R-H4's flop matching does not apply.

## Predictions

The theory admin's predictions P1–P8 are in `active/audits/a5_v1_theory.md`; the changes in v2 do not alter the quantities. The worker's expectations are unchanged from v1:

| # | Quantity | Worker's expectation |
|---|---|---|
| P1 | $\eta^{\rm line}_k/\eta_0$ at k = 105 / 305 / 505 / 585 | about 0.6 / 0.3 / 0.25 / 0.2 (±50% over seeds) |
| P2 | $k_x$ per seed | 455–515 |
| P3 | $s_A$ at k = 585 | 7–12, inside the grid |
| P4 | same-set bias $G_{\rm tail,A}-G_{\rm tail}$ | 10–40% of $G_{\rm tail,A}$ |
| P5 | $G_{\rm tail}$ ÷ floor, scored on B, mean of 3 seeds | 0.015–0.04 (triggers stage 2) |
| P6 | reproduction of F1c | exact |
| P7 | stage 2 $\Delta$ per seed | 0.3–1 × $G_{\rm tail}$ |
| P8 | does the stage-2 rule pass? | more likely yes than no; low confidence |

## Cost (measured; the real runs need the owner's yes)

Flops are counted as `bso.py` does: $F$ = one forward pass on a 32-sequence batch = 1.51e8, and one loss evaluation on 1024 sequences = $32F$ = 4.83e9.
- **Smoke** (login31, seed 5, `YKSTOP=20`, 2 checkpoints; `$SCRATCH/hn_logs/dbg_a5_smoke1/`):
  - exit 0, `REPRO OK` (the held-out losses at k = 10 and 20 match F1c to ≤ 1e-6), sets disjoint, `A5LINE OK`;
  - **0.42 s per checkpoint** (94 float64 evaluations of 1024 sequences, plus `edge_lin`);
  - 5.5 s wall in all.

| Item | Flops | Wall (login31, A100) |
|---|---|---|
| Stage 1, per seed: 60 checkpoints × 94 × 32F, plus SOAP | 2.7e13 measure + 3.75e11 SOAP (about 73× one SOAP run) | about 25 s of checkpoints, about 13–16 s of SOAP training (F1c logs), and about 10 s of start-up: **about 50 s** |
| Stage 1, 3 seeds (wrapper) | about 8.3e13 | **about 2.5–3 min** (each seed under `timeout 15m`) |
| `bench/check_repro.sh` (charter §9, before the run) | 3.75e11 | about 20 s |
| Stage 2 (conditional), 3 seeds: about 120 tail steps × 47 × 32F per seed | about 8e13 | about 3 min |

- **Where:** one login node, through `bench/runq.sh`. The lock was held by other debug runs during this session, so the launch may have to wait.
- **No Slurm.**

## Done means, and verification

- **Stage 1 done:**
  - the wrapper prints `A5 STAGE1 OK`: 3 seeds reproduced, the sets disjoint, imports matched, and `PROVENANCE UNCHANGED`;
  - per seed, `ce_s{5,6,7}.json/.log`, and `provenance.txt`, under `$SCRATCH/hn_logs/bso_A5_line/`;
  - the per-checkpoint table and $k_x$, $G_{\rm tail}$, P1–P5.
- **Submissions:**
  - to `knowledge/inbox/`: the fact complementing F3 (a new id at merge, every line optimum labelled "membership in R not checked"), and the F3-log computation above, if F3 gets the pointer note;
  - to `active/inbox/`: the A5 result, with the trigger outcome.
- **Stage 2 (if triggered):** its own script and code audit, then $\Delta$ per seed with the same provenance, under `$SCRATCH/hn_logs/bso_A5_tail/`.
- **Verification:**
  - reproduction against F1c's JSON;
  - the disjointness assertion;
  - the A/B bias pair;
  - the grid-end flags;
  - `edge_lin` printed for comparison only.

## Coordination (for the main agent)

- **A6:** its F3-on-CE re-measure should cite A5's fact (active admin's note). A6's own re-measures should also avoid `diag.py`'s same-set scoring and its `edge_lin` cap.
- **A1 stage 3:** different objects ($d^*$ against the scale along SOAP's own direction); no overlap.
- **A3** uses the same uncapped grid convention (active admin), so the two re-measurements of line optima are comparable.
- **Not committed by this worker:** `bench/a5_line.py`, `bench/a5_f3log.py`, `bench/run_a5_line.sh`. The wrapper aborts on an unclean tree, so they must be committed before the real run.

## Lookups

- **Theory relied on:**
  - TOOLS T1 items 1–2 with $h$ = the overall rate. Hypotheses: $d$ is linear in $h$ (`soap.py`, weight decay 0) and differentiable. Item 4's name is not used, because R is not checked.
  - T1 nuance: effects on later steps are [open].
  - BEST_STEP §8: nothing about more than one step or the final loss.
  - DESIGN §4 / M4: hypotheses not established, so not used.
  - DESIGN O4: named only as the possible follow-up design.
  - New mathematics submitted: none.
- **Facts used:**
  - F3 (preliminary: 1 seed, untuned rate, same-set scoring, `edge_lin`-capped grid);
  - F1c (3 seeds; the threshold 0.0063 and SE 0.0022; reference JSONs for reproduction);
  - F2 (`edge_lin` late; estimate, preliminary; context only);
  - C6's flop count.
- **Facts this task will produce:**
  - a new fact complementing F3: CE at 0.025, 3 seeds, independent-set scoring, uncapped grid, membership in R not checked;
  - the $\eta^{\rm line}_k$ trajectory and $k_x$;
  - $G_{\rm tail}$ and the A/B bias;
  - if run, stage 2's paired $\Delta$ (an oracle ceiling).
- **Tried before:**
  - `closed/` C6, C8, C9, C10;
  - `ON_HOLD` OH1 and OH6 (the owner's view of where this use of T1 fits is still to be asked by the main agent);
  - `active/` A1, A3, A6.
  - What is different from F3, and why it can change the answer: the tuned rate, 3 seeds, independent-set scoring and no grid cap. Together they remove the upward bias and the pinning in the 0.037 × floor estimate on which the threshold comparison would otherwise rest. Stage 2 adds the end-loss measurement that F3 never had.
- **Movement history checked:** A5 has no `history` in `STATUS.json`. Stuck loop: no.
- **Not read in full by this worker:** `BEST_STEP.md` (sections 3, 6 and 8 read) and `USER_RULES.md` (searched only).
