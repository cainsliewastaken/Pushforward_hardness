# A5 contract v1: why SOAP's late CE steps are short of their line optimum, and whether that costs end loss

Worker submission, 2026-11-29. Task file: `active/A5_soap_late_steps_short.md`. Status: **draft for the four-admin audit; nothing has run; the real runs need the owner's yes.** Nothing here has been audited.

## Decision (R-H00; first, owner 2026-11-28)

- **Next decision this changes:** whether the step size along SOAP's own direction late in training goes onto the stage-4 design list (concretely: a per-state rate on published SOAP's direction in the tail of training, such as DESIGN O4's $\eta^*$ at one Jacobian–vector product per step), or is recorded as explained and dropped. A secondary consequence: if the tail is worth a lot, the baseline's linear-decay shape (only its peak rate was swept, F1c) becomes a question for the owner under R-H4.
- **Precision that decision needs:** coarse. The answer only has to say whether the end-loss value of fixing the tail is above or below **0.0063 in end loss ÷ floor**, at 3 seeds. That is the smallest paired difference F1c resolved between neighbouring rates (0.02 against the tuned 0.025, standard error 0.0022). Below it, fixing the tail is worth less than what rate tuning itself moves, and is not a design priority.
- **Expected effort: small.** It needs one measure-only script (about 120 lines, derived from `bench/diag.py`), about 10–15 min of login-node GPU for stage 1, and, only if stage 1 triggers it, about 10 min more for stage 2. It needs no reference step and no exact-R solve.
- **Stop condition:**
  - Stop after **stage 1** if the estimated tail value $G_{\rm tail}$ (defined below), scored on an independent set, is below 0.0063 × floor on the mean of 3 seeds. Then record A5 as explained: the shortfall is the schedule's tail and is worth less than the threshold.
  - Otherwise run **stage 2** once, and stop after it whatever it shows. Report the measured end-loss gain against the threshold.
  - Not in scope, even if it stays open: why the line-optimal rate falls slowly over training (see "What is explained already"). No plausible answer to it changes the decision above.

**Restatement (charter §6).** The goal is the highest accuracy per flop (charter §1), with tuned published SOAP as the reference point. The reference object used here is not $d^*$. It is the line optimum of SOAP's own step on fresh data: a stand-in, never called best, which is TOOLS T1's family-best step for the one setting "overall rate" (T1 item 4). Stage: charter §3 stage 3 (why the existing optimizer does what it does), restricted to the scale along SOAP's own direction.

## What is explained already (worker computation from an existing log; unaudited)

**[exact] identity.** Published SOAP with weight decay 0 makes the step $\eta_k u_k$, where $u_k$ does not depend on this step's rate (`soap.py` lines 178–192: `step_size = group["lr"]`·bias corrections; `p.add_(norm_grad, alpha=-step_size)`). So the line optimum in units of SOAP's step is
$$s_{\rm line}(k)=\eta^{\rm line}_k/\eta_k,\qquad \eta_k=\eta_0\,(1-(k-1)/K),$$
with $\eta^{\rm line}_k$ the rate that minimises the fresh-data loss along $u_k$. "SOAP's late steps are short" therefore splits into a mechanical part (the linear decay goes to 0) and the behaviour of $\eta^{\rm line}_k$.

**From F3's own log** (`$SCRATCH/hn_logs/bso_diag/ce-soap-0.02.json`, md5 c65f843c…; seed 5, rate 0.02, the untuned rate; preliminary), $\eta^{\rm line}_k/\eta_0=s_{\rm line}\cdot(1-(k-1)/600)$:

| k | 105 | 205 | 305 | 405 | 485 | 505 | 525 | 545 | 565 | 585 |
|---|---|---|---|---|---|---|---|---|---|---|
| decay $\eta_k/\eta_0$ | 0.827 | 0.660 | 0.493 | 0.327 | 0.193 | 0.160 | 0.127 | 0.093 | 0.060 | 0.027 |
| $s_{\rm line}$ | 0.878 | 0.677 | 0.68 | 1.33 | 0.826 | 1.89 | 2.09 | 2.57 | 6.51 | 8 (grid top) |
| $\eta^{\rm line}_k/\eta_0$ | 0.726 | 0.447 | 0.336 | 0.433 | 0.160 | 0.302 | 0.265 | 0.240 | 0.390 | ≥0.213 |

Reading (one seed, untuned rate, so preliminary): $\eta^{\rm line}$ falls slowly, to about 0.2–0.4 of $\eta_0$ from step 305 on. The linear decay crosses below it near step 500. That accounts for $s_{\rm line}$ going from about 1 to 8 without any change in $\eta^{\rm line}$'s trend. So the open question is not "why short" but **"does the tail below $\eta^{\rm line}$ cost end loss?"**

**Size, as first estimated from the same log.** Over the checkpoints $k\ge505$, $\sum 20\,(L(1)-L(s_{\rm line}))=0.0674$ nats, which is 0.037 × floor. It is far above the 0.0063 threshold, but it has three known defects, which stage 1 fixes or labels:
- $s_{\rm line}$ is chosen and scored on the same 1024 sequences, so the gain is biased upward;
- the grid is pinned at its top (8) at step 585;
- it is an additive one-step sum **[truncation: one step at a time, additive over steps, interpolated between checkpoints 20 steps apart]**. It ignores each step's effect on later steps, which BEST_STEP does not cover (§8: "Anything about more than one step or about the final loss").

The computation (run on the login node with `python3`, reading the JSON only):
```
for row in rows: dec=1-(k-1)/600; eta_line=dec*s_best; c=L1-Lbest; G += 20*c if k>=505
```

## Needed? (R-H0; answered by the proposer before the task is sent to audit, owner 2026-11-28)

- **R-H0a, theory:**
  - $s_{\rm line}=\eta^{\rm line}/\eta_k$ follows exactly from homogeneity of the step in the rate (above).
  - $\eta^{\rm line}_k$ is TOOLS T1 item 2's minimiser for $h$ = an overall rate factor. That is a one-dimensional minimisation of $J(\theta+\eta u_k)$, and the theory gives it as a computation. The task computes it, with $J$ estimated on fresh sequences: a sample estimate of a population expectation, which has no finite exact form on this streaming bench. This is the charter §2 convention ("a large fixed set that stands for the data").
  - Whether the tail costs **end** loss is not decided by the theory. BEST_STEP §8 lists "anything about more than one step or about the final loss" as not proved. T1's nuances mark a setting's effect on later steps [open]. The only schedule statement, DESIGN §4 / M4 (step size falling like $\chi_t\sim1/t$), needs $q_t=0$ and constant $\varsigma^2$, which are not established here, so it cannot support a prediction.
  - **So:** stage 1 is a computation of what the theory gives ($\eta^{\rm line}$ along SOAP's steps). Stage 2 is a measurement of what it does not decide (the end-loss consequence).
- **R-H2a (exact before estimate), for the one estimator involved, the R check:**
  - The line points are checked against R only by the linearised source rate `edge_lin` **[estimate, cross-check only]**. At seed 5, rate 0.02, $s\cdot$`edge_lin` ≤ 0.4 at every late checkpoint (F2, F3 log).
  - The exact check is Theorem 3.2's subset $\{m<1\}\subseteq R$, together with Theorem 3.1's homogeneity: one evaluation of $m(d)$ per checkpoint covers the whole grid, since $m(sd)=s\,m(d)$. Its code (`bench/a1s1b_red.py`, `m_of`; the current file is md5 930cbc38…, while the smoke log of the earlier chain records 43908f32…) does not yet finish: in the reduced 1b debug run it stopped with `EvalTimeout` after 120 s in the Newton stage, at N = 64 rows, along $d_{\rm SOAP}$ at $\theta_{150}$ (`$SCRATCH/hn_logs/dbg_s1bred_1/run.log`). So it is not available now at a known cost.
  - Proposal: once A1's `m_of` runs within a stated time, add $m(d)$ at the farthest late point per seed (3 evaluations). That is an addendum, and A5's decision does not wait for it. Reason: stage 2's end-loss measurement needs no R, and an outside-R line point would change only the label of a stage-1 number ("line optimum along $d$, possibly outside R"), not the decision.
- **R-H0b, knowledge:**
  - F3 measures this at one seed (5), at the untuned rate 0.02, with the same-set bias and the grid cap: **preliminary**. Re-measuring changes its label to 3 seeds at the tuned rate 0.025 (F1c), scored on an independent set. That can change the answer, because the threshold comparison above rests on F3's biased one-seed sum.
  - No fact measures the end-loss effect of the tail: **not measured**.
  - F1c gives the tuned end losses that stage 2 is paired with, with the same seeds and trajectory; they are not re-measured.
- **R-H0c, closed:**
  - C8 (Plan v2, "tune SOAP's settings by the derivative, then design"; scope: that plan as the method). A5 tunes nothing and designs nothing. It explains one SOAP behaviour at stage 3, which is the use C8's scope leaves open (`closed/README.md` C8; OH6 note 5).
  - OH6 (the derivative-of-the-gap solve of SOAP's settings) cites F3 as its theory-backed reason (OH6 note 8). A5 is not that solve: it uses one setting (the overall rate), is one-dimensional, and has no constrained solve. See "Tried before" for OH6's settle conditions.
  - C6, C9, C10 do not apply.
  - **So the task is:** a computation of what the theory gives (stage 1) plus a measurement of what it does not decide (stage 2, conditional).

## What is measured

**Common to both stages:**
- Published SOAP (`soap.py` md5 d90c23e2…, unmodified), CE, $\eta_0$ = 0.025 (tuned, F1c), betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay $\eta_0(1-(k-1)/600)$, K = 600.
- Seeds 5, 6, 7; training pool `bso.make_pool(600)`.
- The trajectory is the one `bso.run_soap` follows; a measure-only script must reproduce it exactly (check below).
- Losses on the fresh sets are evaluated in float64 on the cast of the float32 state (as `a1s1a.py`), since late differences are about 1e-4 nats.

**Stage 1: SOAP's own run, measure-only.** New script `bench/a5_line.py`, derived from `diag.py` and with its unused readouts removed (stability, gain, the order-8 root test).
- **Checkpoints:** every $k$ with $k\bmod10=5$ (60 per run). These are never a basis-refresh step, and the spacing is twice F3's, so the tail sum is better resolved.
- **Sets:** two fresh sets of 1024 sequences, A (seed 41000+seed) and B (seed 42000+seed), used for nothing else. The script asserts they share 0 sequences with each other, with the training pool and with the held-out set.
- **Grid:** $s\in\{\text{top}\cdot10^{-3(1-i/44)}\}_{i=0..44}\cup\{1\}$, with top = min(64, 0.999/`edge_lin`). The range is a disclosed measurement choice, not a design constant. It is raised from F3's 8 because step 585 was pinned there.
- **Per checkpoint:**
  - $\eta_k$ and `edge_lin` (cross-check only);
  - $s_A=\arg\min L_A$ and $\eta^{\rm line}_k=s_A\eta_k$;
  - $L_B(0)$, $L_B(1)$, $L_B(s_A)$;
  - $s_B=\arg\min L_B$ and $L_A(s_B)$, giving the size of the same-set bias in both directions;
  - a flag when $s_A$ is at either end of the grid.
- **Derived:**
  - the crossover $k_x$: the first checkpoint from which $s_A>1$ at every later checkpoint, per seed;
  - $G_{\rm tail}=\sum_{k\ge k_x}10\,(L_B(1)-L_B(s_A))$, signed, in nats and ÷ floor **[truncation: one-step, additive, interpolated over 10-step gaps]**;
  - the same sum over the whole run, for the record.
- **Reproduction check:** the script also records `ys.held(p)` every `EVAL` steps, as `bso.run_soap` does. It must reproduce the tuned rate-0.025 held-out losses in `$SCRATCH/hn_logs/bso_A1_sweep0b/ce_s{5,6,7}.json` to a relative difference ≤ 1e-6. Otherwise it prints `REPRO MISMATCH` and that seed's numbers are not used.
- **Trigger:** stage 2 runs only if the mean over seeds of $G_{\rm tail}$/floor is ≥ 0.0063.

**Stage 2 (conditional): the tail at its line optimum, as an oracle diagnostic.** This is **not a design**: the rate choice uses 1024 fresh sequences per step, which no optimizer has.
- **Before $k_x$:** identical to stage 1. $k_x$ is fixed per seed from stage 1.
- **From $k_x$ to 600:** after each `opt.step()`, with $d$ the step taken, draw a new fresh 1024-sequence set C (stream seed 43000+seed). Choose $s_C$ on the same grid and set $p\leftarrow p_{\rm old}+s_C d$. This equals setting this step's rate to $s_C\eta_k$, since SOAP's state (moments, basis) does not depend on the rate.
- **Report:**
  - end loss ÷ floor (mean of the last 3 held-out evaluations, as F1c);
  - $\Delta$ = F1c tuned value − stage-2 value, paired per seed;
  - $\sum s_C$ statistics;
  - and the stage-1 $G_{\rm tail}$ next to $\Delta$. Their ratio shows how far the one-step additive estimate carries over the steps (the [truncation] above).
- **What the gain mixes:** a gain mixes "size along SOAP's direction" with "information about the size" (32× the batch data). It is a ceiling on what a per-state tail rate can recover, not a candidate's value.
- **Decision rule:**
  - if $\Delta\ge0.0063$ on all three seeds: report the tail as a design target with that ceiling. The main agent then decides whether to propose a tail rate at about 2–3 F per step (DESIGN O4, batch estimate) as a new direction, and flags the baseline-schedule question to the owner.
  - otherwise: record that the tail costs less than rate tuning resolves, and stop.

Both stages compare SOAP against itself at the same rate and seeds. No arm is an accuracy-per-flop candidate, so R-H4's flop matching does not apply. The costs are reported below anyway.

## Predictions (slots for the theory admin; worker's own expectations in the last column)

| # | Quantity | Theory admin's prediction and basis | Worker's expectation (basis: the F3 log, scaled to rate 0.025) |
|---|---|---|---|
| P1 | $\eta^{\rm line}_k/\eta_0$ at k = 105 / 305 / 505 / 585, mean of 3 seeds | | about 0.6 / 0.3 / 0.25 / 0.2, the absolute line-optimal rate being a property of the state (F3 values × 0.02/0.025); spread over seeds ±50% |
| P2 | crossover $k_x$ per seed | | 455–515 (where $1-(k-1)/600$ falls below about 0.2–0.25) |
| P3 | $s_A$ at k = 585 | | 7–12, inside the new grid (top 64) |
| P4 | same-set bias: $(L_A(1)-L_A(s_A))-(L_B(1)-L_B(s_A))$, summed over the tail | | 10–40% of the A-scored sum |
| P5 | $G_{\rm tail}$ ÷ floor, scored on B, mean of 3 seeds | | 0.015–0.04: triggers stage 2 |
| P6 | reproduction of F1c held-out losses | | exact (deterministic runs, as F1c's 42/42 matches) |
| P7 | stage 2: $\Delta$ per seed | | positive, 0.3–1 × $G_{\rm tail}$ (some of the one-step gain is lost to the steps' effect on later steps) |
| P8 | stage 2: does the decision rule pass (≥ 0.0063 on all three seeds)? | | more likely yes than no; low confidence, since BEST_STEP §8 gives nothing to derive it from |

A miss on P1–P3 or P5–P7 is first answered with "does this change what we do next?" (charter §6). P4 and P6 are checks of the measurement.

## Cost (flops and wall time; the real runs need the owner's yes)

$F$ is one forward pass on a 32-sequence batch, about 1.7–2.0e8 flops: published SOAP's 3.75e11 per 600 steps (C6) ÷ 600 = 6.25e8 per step, about $3F$ plus rotations. One loss evaluation on 1024 sequences costs $32F$, about 6e9.

| Item | Flops | Wall (A100, login node) |
|---|---|---|
| Stage 1, per seed: 60 checkpoints × about 94 evaluations × 32F, plus SOAP | about 3.3e13 (about 90× one SOAP run) | 3–5 min (`diag.py`: 30 checkpoints of 47 float32 evaluations plus order-8 series took 44 s; float64 and twice the evaluations) |
| Stage 1, 3 seeds | about 1.0e14 | 10–15 min; worst case 45 min (each seed under `timeout 15m`) |
| Smoke: the exact stage-1 command, `YSMOKE=1` (2 checkpoints, 20 steps) | about 1e12 | under 1 min |
| `bench/check_repro.sh` (charter §9, before the first GPU run) | one SOAP run | about 1 min |
| Stage 2 (conditional), per seed: about 120 tail steps × 47 × 32F | about 3e13 | 2–4 min |
| Stage 2, 3 seeds | about 1e14 | 10 min; worst case 45 min |

- **Where:** one login node at a time, through `bench/runq.sh` (the project lock). The A1 reduced-1b chain uses login31 under that lock, so A5 waits for it.
- **No Slurm, no allocation.** The owner's yes is needed for the stage-1 run and, separately, for stage 2.
- **Audits:** the contract and the new script (code audit) are the main cost in tokens.

## Done means, and verification

- **Stage 1 done:** for 3 seeds, `REPRO OK` on the held-out losses; the per-checkpoint table and $k_x$, $G_{\rm tail}$, P1–P5 values; a log and JSON under `$SCRATCH/hn_logs/bso_A5_line/`, with provenance as in `sweep0b.sh` (commit, clean tree, md5s of `a5_line.py`, `bso.py`, `yardstick_seq.py`, `series.py`, `soap.py`; host, GPU, image; start and end blocks identical).
- **Submissions:** the facts to `knowledge/inbox/`: F3 re-measured, superseding it at this rate and these seeds (new id from the knowledge admin), and the $\eta^{\rm line}$ trajectory. The A5 result, with the decision-rule outcome, to `active/inbox/`.
- **Stage 2 done (if triggered):** $\Delta$ per seed with the same provenance, under `$SCRATCH/hn_logs/bso_A5_tail/`, submitted the same way.
- **Verification:** reproduction against F1c's JSON; the disjoint-set assertion; the A/B bias pair (P4); and the grid-end flags (a pinned $s_A$ is reported as a bound, not a value).

## Coordination (for the main agent)

- **A6** plans to re-measure F3 with the unchanged `diag.py` at the tuned rates. A5's stage 1 covers F3 on CE at the tuned rate with independent-set scoring. A6's F3-on-CE part should cite A5's fact rather than rerun it; F3 on MSE stays in A6.
- **A1 stage 3** will place SOAP's step against $d^*$ at a few states. A5 measures only the scale along SOAP's own direction, at every 10th step, so there is no overlap in objects.
- **A3** (Adam against SOAP on line optima) waits for a tuned Adam; there is no overlap.

## Lookups

- **Theory relied on:**
  - TOOLS T1 items 1, 2 and 4, with $h$ = the overall rate. Hypotheses: $d$ is linear in $h$ (checked in `soap.py`, weight decay 0) and differentiable. Item 2's interior condition is checked by the linearised cross-check only, until `m_of` runs (see R-H2a).
  - T1 nuance: effects on later steps are [open].
  - BEST_STEP Theorem 3.1 (homogeneity, $r_u(sd)=s\,r_u(d)$) and 3.2 ($\{m<1\}\subseteq R$), for the addendum.
  - BEST_STEP §8: nothing about more than one step or the final loss.
  - DESIGN §4 (the schedule row, M4: hypotheses not established, so not used).
  - DESIGN O4 is named only as the possible follow-up design; it is not used here. O5 is for squared error and is not used on CE.
  - New mathematics submitted: none; the homogeneity identity is one line from the code.
- **Facts used:**
  - F3 (preliminary: 1 seed, untuned rate, same-set scoring, grid cap);
  - F1c (3 seeds; tuned rate 0.025; the paired SE 0.0022 and difference 0.0063 set the threshold);
  - F2 (`edge_lin` late ≤ 0.05; estimate, preliminary);
  - C6's flop count (3.75e11 per 600 steps; one seed, from `bso.py`'s counter).
- **Facts this task will produce:** F3 re-measured at CE 0.025 × 3 seeds, independent-set scoring (supersedes F3's CE part); the trajectory of $\eta^{\rm line}_k$ and $k_x$; $G_{\rm tail}$; and, if run, stage 2's paired $\Delta$ (a fact about SOAP's schedule tail).
- **Tried before:**
  - `closed/` C6, C8, C9, C10 (none settles this question);
  - `active/ON_HOLD_2026-11-28.md`:
    - OH6, whose settle conditions are R from the exact source zeros, a proper constrained solve, and the owner's view. A5 is a 1-D unconstrained line search along SOAP's step: T1.3's Mangasarian–Fromovitz condition holds for an overall rate factor, and the exact R check is the addendum above. **The owner's view of where this use of T1 fits is still needed. Flagged here, and the main agent should ask.**
    - OH1, whose design included O4's rate. A5 runs no part of it.
  - `active/` A1, A3, A6 (see Coordination); STATUS.json histories.
  - What is different from F3, and why it can change the answer: the tuned rate, 3 seeds, scoring on an independent set (it removes the upward bias of the 0.037 × floor estimate that would otherwise decide the threshold), a grid that is no longer pinned, and the end-loss measurement F3 never had.
- **Movement history checked:** A5 has no `history` in `STATUS.json` (never moved); OH6 and C8 histories read. Stuck loop: no.
- **Not read in full by this worker:** `BEST_STEP.md` (sections 3, 6 and 8 read) and `USER_RULES.md` (searched only). The auditors should check the citations against them.
