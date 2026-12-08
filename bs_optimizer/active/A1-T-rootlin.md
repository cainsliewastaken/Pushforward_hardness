# A1-T-rootlin. The linearised edge against R from the exact source zeros, at F2's state and F8's capped points (weak fact M3; F8 depends on it)

**Status:** proposed. Not audited, not approved to run. **Audited by all four admins before it runs.**
- Raised by the theory admin after A1 stage 1a, 2026-11-28, and recorded by the active admin.
- Retitled and rescoped by the active admin on 2026-11-28, after the owner's decision "Yes, use source zeros".
- Revised again the same day after the backlog audits (`audits/backlog_2026-11-28_{theory,closed,knowledge}.md`).

**Previous title (superseded 2026-11-28):** "Root-test R against the linearised R (weak fact M3; F8 depends on it)". That scope compared the root test with the linearised estimate. Under charter §2, R is computed from the exact source zeros, and the root test is a cross-check only. That comparison was between two estimators, so the task is rescoped.

## Needed? (R-H0; answered by the proposer, the active admin, before the task is sent to audit)

- **R-H0a, theory:** the theory gives the answer as a computation, not as a sign.
  - BEST_STEP Theorem 3 and `theory/THEORY.md §1` (formerly H1_removable_sources) (merged H1, md5 f2788f61…) give R on this model exactly as $\{\hat m<1\}$:
    - E1, $\{\hat m<1\}\subseteq R$, with no hypothesis;
    - E2: equality up to the boundary at an LNf source when ${\rm head}\cdot\bar h\ne0$;
    - inner LayerNorm: [open], decided per point by monodromy.
  - Whether a given capped step lies inside is therefore a computation of $\hat m$ at that step. The task computes it; it estimates nothing.
  - The linearised rates and the root test are not theory objects. They are the old caps being checked and a cross-check.
  - $m$ (Theorem 3) against $\hat m$ (H1): both exact, compared as computed numbers.
- **R-H0b, knowledge: not measured** at the points in scope.
  - F2 holds only estimates: `edge_lin` and the order-8 `edge_rt` on the batch, at CE rate 0.02 and MSE rate 0.01, one seed.
  - The F8 note says F8's points "were not root-tested". Whether they lie beyond R is this task.
  - No fact gives $\hat m$ at any F2 or F8 point. This changes the label from "inside the *estimated* R" to inside or outside the exact $\{\hat m<1\}$, and that can change the answer: at θ_150, 0.999 of the linearised edge along pcg2 already lies outside the root-test estimate [F12].
  - The θ_150 points (SOAP's step, pcg2, `lbmin`, check-1) are **not** measured here. A1 stage 1b Phase A computes them (contract v3 §4), and this task cites that fact once merged.
- **R-H0c, closed:** checked C6, C9, `closed/SUMMARY.md` line 21, OH1 and OH6.
  - **Not tried.** C9 closed the root test as the edge, and this task opens no estimator study: the root test is a cross-check that blocks nothing.
  - **The linearised cap as R** is already barred by charter §2 and `closed/SUMMARY.md` line 21. This task does not bar it again. It only settles the status of the old facts F2 and F8, which used that cap.
  - **C6:** F2 and F8 used published SOAP (below), not the `bso.py` re-implementation.
  - **OH1 and OH6:** the result is evidence for them ("estimated R in question"), not their settlement.
- **So the task is:** a computation of what the theory gives ($\hat m$, exactly) at points no fact covers, to settle whether F2's and F8's capped steps were inside R.

## Scope
- **Question:** were F2's steps and F8's capped steps inside $\{\hat m<1\}$?
  - R is computed as in `theory/THEORY.md §1` (formerly H1_removable_sources): $\hat m$ from the pole-cleared LayerNorm source zeros, certified by argument-principle counts, with G′ checked at the attaining source by residue or monodromy.
  - At a G′-inconclusive point the label is "in $\{\hat m<1\}$ (a subset of R)", not "inside R".
- **Where:**
  - (a) F2's steps at F2's own states: CE rate 0.02 and MSE rate 0.01, along the run at the F2 checkpoints (step 105 first);
  - (b) F8's capped points (pcg2_L, `lbmin` and the other capped directions) at F8's own states (CE and MSE at steps 50, 150, 300 and 500, where defined).
- **Which SOAP produced the states (C6):**
  - both are runs of **published SOAP**, `$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py` (betas (0.9, 0.95), weight decay 0, precondition frequency 10), driven by `bench/diag.py` (F2, logs `$SCRATCH/hn_logs/bso_diag/`) and `bench/stepgap.py` (F8, logs `$SCRATCH/hn_logs/bso_gap/`);
  - neither uses the `bso.py` re-implementation;
  - the rates (CE 0.02, MSE 0.01) are untuned (the tuned rates are CE 0.025 and MSE 0.015 [F1c]), so these are F2's and F8's own states, not tuned states;
  - the contract confirms the md5s of `soap.py`, `diag.py` and `stepgap.py` at run time from the logs, or labels the states "rebuilt" if they are not recorded.
- **Report, per point** (theory R-H1, so that two objects are never mixed):
  - (i) per source and per source type, the linearised $r_u$ against the exact $r_u$;
  - (ii) $m$ (Theorem 3) against $\hat m$ (H1), both exact;
  - (iii) the in/out status of the step against $\{\hat m<1\}$. This is the answer F2 and F8 need.
- **Data:** on the step's own 32-sequence training batch, and on $D$ (1024 sequences) as a parameter. If the batch is a subset of $D$, then $\hat m_{\rm batch}\le\hat m_D$ exactly, since sequences do not share sources. The contract states which applies.
- **The root test** (orders 8, 24, 32) is reported only as a cross-check. A disagreement with $\hat m$ is a property of the estimator (C9) and blocks nothing.
- **Not in scope:**
  - the θ_150 points: those come from A1 1b Phase A, cited, not recomputed;
  - re-measuring F2's or F8's decreases (A6);
  - the edge solves (A1 1b);
  - any study of the root-test estimator (C9).

## Why the theory missed (`audits/a1s1a_theory_after.md`, M3)
- The prediction used F2's ratio as a constant. Measured, the ratio of $1/\hat\rho_{\rm root}$ to the top linearised rate is 0.99–1.03 at SOAP's step, 0.99–1.09 at the `lbmin` start and 1.19 at pcg2 [F10, F12]: the opposite sign to F2's.
- **Restated 2026-11-28 (R-H2b, cause (1)):** both sides of that ratio are estimates. The theory gives the edge exactly ($\hat m$). So the open question is not a ratio of estimators. It is whether the old capped steps were inside the exact edge, and that is a computation.
- It matters because F8 capped its steps at the linearised edge. If that edge lies outside R, F8's ratios may include steps beyond R (F8 note, knowledge admin).

## What would settle it
1. **A prediction before any run.** The theory admin wrote one in `audits/backlog_2026-11-28_theory.md` §2 (1 seed, preliminary). It is scored after the run.
2. **$\hat m$ at F2's steps**, with certified counts and G′ at the attaining source, on the batch and on $D$. The report gives (i)–(iii) of the Scope, with the root test at order 8 as a cross-check only.
3. **$\hat m$ at F8's capped points** at their states, if they can be rebuilt from logged inputs. F8's provenance decides; otherwise they are rebuilt under A6's definitions and named as rebuilt states.
4. **Labels:** 1 seed, preliminary, unless repeated at seeds 6 and 7. The result goes to `knowledge/inbox/` as a fact, with notes on F2 and F8.

## Compute
- **Per point:** $\hat m$ evaluations with certified counts, using the 1b code (`srcR.py`). Contract v3 §9 gives about 9e11 flops and 4 s per $\hat m$ evaluation, and about 1.95e13 flops and 90 s per certified count on $D$, expected. Less on 32 sequences.
- **Points:** on the order of 10–40, plus rebuilding states. A rebuild is a published-SOAP run of up to 500 steps, under a minute each.
- **Rough total:** 0.3–1.2 h on one login node, through `bench/runq.sh`, under the owner's compute rules. The contract re-projects it from a smoke test, in flops and wall time.

## Depends on / overlaps
- **Uses:**
  - F2, F8 (preliminary), F10, F12, F1c;
  - BEST_STEP Theorem 3 and condition (S);
  - `theory/THEORY.md §1` (formerly H1_removable_sources) (merged);
  - the 1b code (`srcR.py`, `validate_srcR.py`), which must have passed its exact-side checks in A1 1b Phase A (outcome O3 not triggered);
  - `rootR.py`, for the cross-check only.
- **Order of work:** it runs after A1 1b Phase A has validated the code, and it cites Phase A's θ_150 results (the new exact-$\hat r$ fact id) rather than recomputing them. The earlier dependence on A1-T-asym is void: A1-T-asym is closed (`closed/README.md#c9`).
- **Blocks reuse of F8's numbers** (A6, A5).
- **Overlap with A6, in full.**
  - **What A6 does:** it re-measures F2–F9 at the **tuned** rates (CE 0.025, MSE 0.015 [F1c]) with 3 seeds and saved logs.
  - **What this task does:** it works at F2's and F8's **own** untuned states (CE 0.02, MSE 0.01), at seed 5. It computes only R ($\hat m$) at those steps, and none of their decreases.
  - **No duplicate:** A6 does not repeat these $\hat m$ evaluations, and this task does not re-measure the decreases.
  - **Dependence in A6's direction:** A6's re-measurement of F8 (capped directions) must take its cap from the exact $\{\hat m<1\}$ (charter §2), not from the linearised edge, whatever this task finds. So A6's F8 part does not wait for this task's answer, but it needs the 1b code validated.
  - **What this task adds for A6:** whether the *old* F8 numbers can be read as "inside R" at all. Until then they are not reused (A5, A6).
  - **Recording the dependence:** A6's file is the knowledge admin's. The main agent asks the knowledge admin to record this dependence there.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorem 3 (3.1 homogeneity, 3.2 lower bound), (S), and §8 (boundary undecided);
  - `theory/THEORY.md §1` (formerly H1_removable_sources) E1, E2, Corollary and §4 counts (merged; inner-LN G′ [open]).
  - New mathematics: none.
- **Facts used:**
  - F2 and F8 (preliminary; estimated R);
  - F10 and F12 (preliminary; root-test estimates);
  - F1c (tuned rates);
  - the A1 1b Phase A fact, once merged.
  - Facts this task will produce: $\hat m$ and the in/out status at F2's and F8's points, to `knowledge/inbox/`, preliminary.
- **Tried before:**
  - C9 (root test not the edge; no estimator study);
  - C6 (published SOAP only; F2 and F8 used published SOAP);
  - `closed/SUMMARY.md` line 21 (no linearised R as a cap);
  - OH1 and OH6 (evidence only);
  - A1 1b (the θ_150 points, cited);
  - A6 (decreases at the tuned rates; overlap above).
  - **What is different:** the exact R at F2's and F8's points, which no fact has. **Why it can change the answer:** the linearised cap can lie outside R (F12 at θ_150).
- **Movement history checked:** A1-T-rootlin (STATUS.json: proposed, no moves; rescoped in place). Stuck loop: no.
