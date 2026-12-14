# P12141142ac: why is the top eigenvalue of G_D so much larger in the failing MSE run? R25 (b) is partly in q1.r1.u2.u2, the rest open (contract draft, active role, 2026-12-14; job 20261214-114223_P12141142ac_draft_1f3d)

Unaudited. MEASURE-ONLY: nothing is stepped, replayed or scored.

FOLLOW-UP: R25 -> trigger: task q1.r1.u2.u2 state DONE

**Why question (R25 (a)):** seed 6, MSE, published SOAP rate 0.03 (failing) against 0.025 (fine), calls 22, 52, 97. θ_max of G_D is 2.476e5, 9.899e4, 8.716e4 against 56.74, 83.32, 126.7, while L_D is 120.2, 113.9, 100.8 against 116.7, 81.5, 38.1 (`results.json` of q1r1u2_s6_gpu; 1 seed, preliminary). Is it the read-out, positions near a LayerNorm singularity, or the sensitivity of the stream that enters the last LayerNorm? Per state only.

**R25: (a) is this contract (task P12141142ac); (b) is only partly elsewhere, and no new task is opened for it now.** q1.r1.u2.u2 asks only (b)'s second question: whether b = P∞m keeps a part along further null directions of G_D or is in range and only badly solved by CG. (b)'s first question (why m carries more weight below λ = 1 and 10 in the failing run) is **open**: neither q1.r1.u2.u2 (md5 6ed0f651) nor this contract asks it. It is held by the FOLLOW-UP line above, which fires when q1.r1.u2.u2 is DONE. The weight question is put then, together with the null part if that is still unsolved: if b is near range, the weight is on small non-zero eigenvalues; if not, the null part goes with q1.r1.u3's follow-ups.

## Decision (R-H00; first)
- **Next decision this changes:** what the next why of the q1.r1 line studies: the growth of the output head, positions near a LayerNorm singularity, or the blocks upstream of the last LayerNorm; and, for a design, whether its step operator has to treat single positions near a singularity on their own.
- **Precision:** ln θ of the body block (below) is split exactly into three log ratios between the two runs. A factor "carries" if it is at least half of the total (a chosen criterion). The totals are at least ln 688 = 6.5, so differences below 1 in ln do not matter.
- **Effort: small.** One new script over six saved states; about 15 minutes on a login-node GPU, unbilled; no steps.
- **Stop condition:** C_k = the factors that carry at matched call k. Exactly one end state, printed by code from calls 22, 52, 97: (a) the same single factor at 3 of 3; (b) the same set of two or more at 3 of 3; (c) the sets differ between calls; (d) all sets empty. It stops at this per-state reading: no run over steps, no second seed unless a decision asks.

## Needed? (R-H0; answered by the proposer)
- **R-H0a theory: not_answered.** THEORY.md gives the role of G (Theorem 2.3, line 152) and a right-hand side outside its range (§2.8, line 206), and no size for θ_max of this network. One exact bound restricts it (next section) and does not say which of the rest is large.
- **R-H0b knowledge: partly.** θ_max is measured (the saved `results.json` of DF92's run; the three right-hand sides give the same top Ritz value). DF92 reads that the failing run's right-hand sides carry more weight on small eigenvalues and reads no cause (knowledge/facts/DF92.md:21). F15 records that the failing run is far outside the batch root-test estimate on 99% of steps (knowledge/facts/F15.md:9); it holds no eigenvalue, LayerNorm scale or weight norm. Nothing found splits θ_max. Reused: q1.r1's six matched saved states, pinned by md5 as in `bench/q1r1u2_cg.py` (STATE_MD5); DF92's `results.json` (md5 9d69a6b9d1ea4b6f232466de145a8757).
- **R-H0c closed: not_tried.** A2 asked why the failures happen through the root test and closed without a cause; q1.r1 and its sub-tasks solve with G_D and read weights on its spectrum. None reads why θ_max differs.

## What is exact before any run
The read-out is z = head·c + hb with c = LN(h), LN(y) = ỹ/s, ỹ = y − mean y, s = √(mean ỹ² + 10⁻⁶) (`bench/yardstick_seq.py`, `ln` and `fwd`). So |c|² < D = 48 at every position, and |dhead·c + dhb|² ≤ (|c|² + 1)(|dhead|² + |dhb|²): the block of G_D for (head, hb) has top eigenvalue at most 49. With θ_b = the top eigenvalue of the **body block** (all weights but head and hb) of G_D, θ_b ≤ θ_max ≤ θ_b + 49. In the failing run θ_b therefore carries θ_max up to 49 in 8.7e4 or more.

On the body block dz = head·dc exactly, and with e = s·dc = dỹ − c (c·dỹ)/D at the last LayerNorm, for the unit top eigenvector v of the body block and means over D's 32768 positions p:
- R = mean|head·dc|² / mean|dc|² (read-out gain; R ≤ σ_max(head)²),
- K = S²·mean|dc|² / mean|e|², S = median_p s_p (K is a weighted mean of (S/s_p)² with weights |e_p|²; large K means the direction sits on positions near the singularity),
- U = mean|e|² / S² (relative change of the stream per unit weight change),

$$\theta_b = R\cdot K\cdot U .$$

An identity of the definitions; Δ = ln(θ_b,fail/θ_b,fine) = Δ_R + Δ_K + Δ_U. The use of the median for S is a choice.

## Method (new code: `bench/p12141142ac_top.py` and wrapper `bench/run_p12141142ac.sh` on `wrap_common.sh`; float64, TF32 off)
- Loads the six states at rates 0.025 and 0.03, calls 22, 52, 97, after checking their md5. Draws D as `q1r1u2_cg.py` does (1024 sequences, generator seed 43006, on the GPU). G products by `stepgap.Gv`.
- Lanczos with full reorthogonalisation for the top two eigenpairs of (i) the body block (head and hb entries of every vector set to zero) and (ii) the whole G_D, from a fixed random start, until |Gv − θv|/θ ≤ 10⁻⁶ or 120 steps.
- At v: R, K, U; dc by a forward-mode product on the normalised last-LayerNorm features.
- Records, not decisions: σ_max(head); weight norm per tensor; share of v per tensor; for each LayerNorm source (two per block and the last) the smallest, 1% quantile and median s over D; the largest tanh input; the share of mean|dc|² on the 1% of positions with the smallest last s.
- Where θ_b2/θ_b > 0.9, the three factors are also formed on the second eigenvector; if its carrying set differs, that call is printed as "not unique" and no end state (a) or (b) is printed.
- Prints `P12141142AC_DR_k`, `P12141142AC_DK_k`, `P12141142AC_DU_k`, the end state, `P12141142AC OK` or `P12141142AC INVESTIGATE: <why>` (exit 8). Writes `log`, `results.json` into `$SCRATCH/hn_logs/bso_p12141142ac/s6/`; refuses a non-empty folder.

## Verification (done means)
1. The state and `results.json` md5 values match.
2. At each state the whole G_D's θ equals DF92's run's θ_max to relative 10⁻³, and both Lanczos residuals are at most 10⁻⁶.
3. θ_b ≤ θ_max ≤ θ_b + 49, each to relative 10⁻⁶; |c|² < 48 at every position; θ_b = vᵀG_D v = mean|head·dc|² to 10⁻⁸, and R·K·U = θ_b to 10⁻¹⁰.
4. One end state (or "not unique") printed by code; fact and run row written.

## Predictions (numeric; written before the run; judgement, not theory)
- Δ_R at call 52 in [0, 2.5] (65%). Δ_K at call 52 in [0, 3] (55%). Δ_U at call 52 in [2, 7] (60%).
- End state: (a) U 40%, (b) 20%, (c) 15%, (a) K 10%, (a) R 5%, (d) 10%.

PREDICT: p12141142ac_s6_gpu | P12141142AC_DR_52 | 0 2.5 | P12141142ac contract, Predictions
PREDICT: p12141142ac_s6_gpu | P12141142AC_DK_52 | 0 3 | P12141142ac contract, Predictions
PREDICT: p12141142ac_s6_gpu | P12141142AC_DU_52 | 2 7 | P12141142ac contract, Predictions

## Runs
A CPU smoke on one state (checks the code paths; D's CPU draw differs, so no number is read), then one run on a login-node GPU. No allocation, unbilled.

RUN: p12141142ac_smoke_cpu | YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=mse YSEED=6 bash run_p12141142ac.sh smoke
RUN: p12141142ac_s6_gpu | YDEV=cuda YLOSS=mse YSEED=6 bash run_p12141142ac.sh run

## Lookups
- Theory relied on: none beyond the definitions and the bound above (Cauchy–Schwarz).
- Facts used: DF92 (1 seed, preliminary), F15 (1 seed, preliminary).
- Tried before: none. Movement history: none.
- Produces: one fact, one run row, `results.json`.
- Labels: 1 seed (6), MSE, two rates, three calls, one synthetic bench, preliminary, per state only. Published SOAP is a reference here; nothing is ranked and no later step or end loss is predicted.
