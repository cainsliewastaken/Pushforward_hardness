# Knowledge-admin after-run check: A1 stage 1a pilot (contract v5)

Auditor role: knowledge admin (charter §7, §9). I did not write the submission. No runs, no edits except this file.

Read:
- `A1_stage1a_result.md`;
- `pilot/{results.json, run.log, validate.log, provenance.txt}`;
- `knowledge/soap/FACTS.md`;
- `bench/a1s1a.py` (local md5 5b9155a5…, the same as in the run's import list), lines 165–200, 425–450 and the `loss_on` calls, to confirm the dtypes.

VERDICT: **facts correct and traceable: yes, after four wording fixes (W1–W4).** No number is wrong beyond rounding, and every number traces to `results.json` or `run.log`.

## 1. Numbers against the logs

Every table entry matches `results.json` to its printed precision. I recomputed these:
- **1/ρ̂:** 0.3906 / 0.4087 on $D$, 0.3819 / 0.4079 on $F$.
- **The 24→32 changes:** −4.44%, −6.37%, −9.30%.
- **Decreases on F:** 3.6157e-4, 0.107644, 0.094011.
- **Ratios:** 297.71 and 260.01.
- **pcg2's step:** smax = 0.999/2.8141 = 0.3550.
- **Count of validated radii:** 19 = 8 order-32 records × 2 orders + 3 order-24 records.
- **Run-off values, gradient ratios and evaluation counts.**

**Dtype.** `a1s1a.py` at the logged md5 evaluates $L_D$, $L_F$ and L-BFGS on `th64`, the float64 cast of θ. So "float64" is backed by the code, although `results.json` records only the float32 default dtype. This matters: pcg2's $L_D$ is 2.878948 in float64 against 2.878934 in float32, a gap of 1.4e-5. That is the same size as SOAP's change on $D$ (+1.27e-5). So the sign of that change holds only because the loss is evaluated in float64.

Fixes:
- **W1 (wrong for F).** The submission says the radius is set by "tanh poles of block 1, then block 0, then the softmax of block 1". That order holds on $D$. On $F$ the order is tanh1 0.396, smx1 0.274, tanh0 0.259. Say "on $D$; on $F$ smx1 and tanh0 swap places".
- **W2 (rounding, inconsistent).** SOAP's rise on $D$ is 1.27e-5 (3.0416577 → 3.0416703). Write 1.3e-5, as the spread line already does, not 1.2e-5.
- **W3 (scope, R-S2).**
  - "No certified feasible point lowers $L_D$ below θ" should read "**among the points tested** (the zero step, SOAP's step, three check-1 points, two infeasible starts)".
  - "Both starts … lie outside the root-test R" holds at both orders only for pcg2 (0.839 / 0.839, stable). For lbmin it holds only at order 32 (1.0125 at 24, 0.918 at 32), and the 24/32 pair is unstable (9.3%, flag (e)). So lbmin's position relative to R is **undetermined** at these orders.
- **W4 (scope of the worker's reading 2).** "F8's capped steps were therefore partly outside R" does not follow. F8 used rate 0.02, stepgap's own draws and the line optimum, which is not always at the cap, and F8 was never root-tested. Write instead: "along the pcg2 direction at this state, 0.999 of the linearised edge is outside the root-test R; F8's points were not root-tested".

Not a fix:
- `run.log` has a third (e) flag (lbmin check 0, from the step-back). It repeats the start-lbmin values, so the two flags listed in the submission are complete.
- The bracket $L_F$ values are in `results.json` but not in the submission (outer: 3.0143 / 3.0030 / 3.0601). They are needed for F13 below.

## 2. Traceability

`provenance.txt`:
- **Commit:** dccb36975bb6…, branch bs-optimizer.
- **Clean tree:** the porcelain output after "must be empty:" is empty.
- **md5s:** 11 files are hashed, and they match the import lists at the start and end of `run.log`, `results.json` and `validate.log`. Five files match the md5s already cited in FACTS: stepgap 8d397113, diag e8510814, bso 1b727493, yardstick 4e4526aa and soap d90c23e2. `tf_check.py` matches the pinned e6ac4df6…. Its path is under `/global/homes/…` in provenance and `/global/u2/…` at import, which is the same file since the md5 matches.
- **Blocks:** the START and END blocks are identical, with `PROVENANCE UNCHANGED` and `A1S1A OK`.
- **Validation:** `VALIDATION PASSED`. It checked 12 coefficient md5s. The run and the check both used float32 as the default dtype. Full-array and saved norms differ by 1.3e-15.
- **check_repro:** `check_repro_2026-11-28_190902_login39.log`, on the same node 5 minutes before the run. Its SOAP arm at 0.02 gives end/floor 1.3642 = F1c seed 5. Provenance quotes only the ARM line, with no `REPRO OK` line, so the match was made by hand.
- **The state:** held-out loss 3.050065, the same as F1c's json (relative difference 0), on a different GPU (80 GB against 40 GB).
- **The data sets:** $D$ and $F$ share 0 sequences.

**Traceable: yes.** Suggestion for the next run: write `REPRO OK/FAIL` and the series/solve dtype (float64) into `provenance.txt` or `results.json`.

## 3. Drafted facts (ready to merge into `knowledge/soap/FACTS.md`; next free ids F10–F13)

Common provenance for F10–F13:
- **Labels:** measured; **1 seed (5), 1 state (CE θ_150, published SOAP, rate 0.025), preliminary** (USER_RULES D2), and kept out of explanations.
- **Logs:** `$SCRATCH/hn_logs/bso_A1s1a_pilot/` (`results.json`, `run.log`, `validate.log`, `provenance.txt`).
- **Commit and tree:** commit dccb369 on branch bs-optimizer, clean `bs_optimizer/` tree, `PROVENANCE UNCHANGED`.
- **md5s:** `a1s1a.py` 5b9155a5…, `run_a1s1a.sh` 68bfb046…, `rootR.py` 2b5086e0…, `validate_rootR.py` 2755019a…, `stepgap.py` 8d397113…, `series.py` 3ee90f93…, `diag.py` e8510814…, `bso.py` 1b727493…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…, `tf_check.py` e6ac4df6….
- **Host:** login39, A100 80GB PCIe, image ef965abd….
- **Reproduction check:** `check_repro_2026-11-28_190902_login39.log` (end/floor 1.3642 = F1c).
- **The state:** reproduces F1c's held-out loss 3.050065 exactly.
- **Data:** $D$ is 1024 fresh sequences (seed 31001) and $F$ is 2048 (seed 31002), with 0 shared. Losses and series are in float64, on the exact cast of the float32 state.
- **Radii:** accepted after `VALIDATION PASSED` (agreement with `tf_check.radius` to 1e-10).

### F10. SOAP's own step against the root-test R (measured; A1 stage 1a)

$\hat\rho$ is the root-test radius along SOAP's actual step $d_{\rm SOAP}=\theta_{151}-\theta_{150}$ (the step is at $\tau=1$), from the read-out coefficients at orders $K_{\rm rt}$ = 24 and 32 on the set. Above 1 means the step is inside R. $1/\hat\rho$ is reported under F2's `edge_rt` convention.

| Set | ρ̂ at 24 | ρ̂ at 32 | 1/ρ̂ at 24 | 1/ρ̂ at 32 | Change 24→32 |
|---|---|---|---|---|---|
| D | 2.5602 | 2.4465 | 0.3906 | 0.4087 | −4.4% |
| F | 2.6182 | 2.4514 | 0.3819 | 0.4079 | −6.4% (over the 5% tolerance: unstable) |

- SOAP's step is inside R on both sets, at about 0.4 of the distance to the edge along its own direction.
- The linearised rate of the same step on $D$ is 0.396 (top source), close to $1/\hat\rho$.
- **Top linearised sources** (an estimate):
  - on $D$: tanh1 0.396, tanh0 0.258, smx1 0.247;
  - on $F$: tanh1 0.396, smx1 0.274, tanh0 0.259.

  No LayerNorm source is in the top three.

### F11. `lbmin` decrease ratio at CE θ_150, under the A1 K4 definition (measured; **not the F8 quantity**)

**Definition (A1 K4), exactly:** the decrease on $F$ at `ceiling`'s step on $D$, capped at 0.999 of the linearised edge on $D$ (no line optimum, no line search on $F$), ÷ SOAP's own decrease on $F$; rate 0.025; `ceiling` seed 31003.

`ceiling` settings (`stepgap.py` 144–170):
- Adam at rates (1e-3, 3e-3, 1e-2), 1500 iterations each;
- minibatches of 256 from $D$;
- every 10 iterations, the edge is checked on $D$[:256] and the point projected to 0.999;
- the final rescale and the choice of rate use all of $D$.

**Value: 297.7** (0.10764 nats on $F$; $L_D$ 3.041658 → 2.831298).

- A stand-in, not an R-bounded optimum: the root test does not certify the point to be inside R (F12).
- F8 takes the line optimum on fresh data, with stepgap's own draws, at rate 0.02. F8's CE-150 value of 107 is a different quantity, so the two must not be compared as a change.
- A6 may reuse this value only if A6 adopts this definition.
- The denominator is small (F13).

### F12. Root-test R against the linearised edge (measured; same state, on $D$)

The rows are the points. The columns are the linearised rate of the top source (1 = the estimated edge), $\hat\rho_D$ at orders 24 and 32, and the reading.

| Point | Linearised rate | ρ̂_D at 24 | ρ̂_D at 32 | Reading |
|---|---|---|---|---|
| SOAP's step | 0.396 | 2.560 | 2.447 | inside; the two estimates agree (1/ρ̂ 0.39–0.41) |
| lbmin start (0.999 of the linearised edge) | 0.999 | 1.0125 | 0.9184 | **undetermined**: inside at 24, outside at 32; the pair differs by 9.3%, over the 5% tolerance |
| pcg2 start (2 PCG iterations, relative residual 1.03; line search on $D$ ended at the top of its grid, s = smax = 0.355 = 0.999 of the linearised edge) | 0.999 | 0.8389 | 0.8394 | **outside**, stable: R ends at about 0.84 of the linearised edge along this direction |

- Each L-BFGS run from 0, $d_{\rm SOAP}$ and lbmin had $\hat\rho_D$ = 0.20–0.21 at both orders after its first 25 iterations, so it had left R.
- *Interpretation (open):* the linearised estimate tracks the root test at SOAP-sized steps and overstates R near the edge along pcg2. That is one direction at one state.

### F13. SOAP's one-step decrease at CE θ_150, rate 0.025 (measured)

- **On F:** $L_F$ 3.045327 → 3.044965, a decrease of **3.616e-4 nats**.
- **On D:** $L_D$ 3.041658 → 3.041670, an **increase of 1.3e-5**. Its sign rests on float64 evaluation: the float32/float64 gap is about 1.4e-5 at the pcg2 point.
- Because SOAP's own decrease is small, the ÷-SOAP ratios at this state (F11: ×298; pcg2: ×260) are large partly because of the small denominator.
- For reference only, since the runs left R: at the first L-BFGS check, $L_F$ was 3.0143 (from 0), 3.0030 (from $d_{\rm SOAP}$) and **3.0601 (from lbmin, worse than θ)**, while $L_D$ fell to 2.16–2.27.

### Notes for existing facts (notes only, no changes)

- **F2:** add "At CE rate 0.025, step 150, with orders 24/32 on 1024 and 2048 sequences, $1/\hat\rho$ for SOAP's step is 0.39–0.41 (F10). This is a different rate, state, order and data from F2's order-8 batch value (0.24 at step 105, rate 0.02), so it is not a check of F2. At this state the linearised rate (0.396) and the root test agree for SOAP's step."
- **F8:**
  - add "F8's points were not root-tested. At CE θ_150, rate 0.025, 0.999 of the linearised edge along pcg2 lies outside the root-test R (ρ̂ 0.84), and the lbmin point is undetermined (F12). The 'inside the estimated R' qualifier therefore matters, and F8's ratios may include steps beyond R."
  - add "F11 is a different quantity from F8's lbmin column."

## 4. What is still unexplained in knowledge/ because of this result

1. **Why SOAP's step lowers $L_F$ but raises $L_D$**, by 3.6e-4 against −1.3e-5. This could be the noise of a single draw of the data, but it has not been measured. Seeds 6 and 7, or more draws, would tell.
2. **Why the linearised edge overstates R near the edge along pcg2 (F12) but not at SOAP's step.** No theory statement predicts the ratio (about 0.84).
3. **The 24/32 instability near the edge** (9.3% at the lbmin point against 4.4% at SOAP's step on $D$). It is unknown whether orders 24/32 can certify edge points at all. Stage 1b depends on this.
4. **Why SOAP, at its tuned rate, stops at about 0.4 of R** while R-capped directions on 1024 sequences gain about 300× SOAP's decrease. The F8 interpretation (gradient-estimate quality dominates) is untested at this rate, and the small denominator (F13) confounds the ratio.
5. **No interior or edge point of R is located.** Every L-BFGS run left R within 25 iterations, so the best step at this state is still not computed. This is a design finding for `active/` (A1 stage 1b), not a knowledge fact. "Not yet computed" in FACTS stays as it is.
6. **The lbmin-start L-BFGS run raised $L_F$ above θ's.** Outside R the $D$-fit overfits. This is not explained and is out of scope for a fact until a point inside R is found.
