# RUN.u1: which term of the batch's order-2 line model moves the scale on the pooled-gain direction u1 (MSE, k = 60 and k = 500), and whether a large set makes the same move

Drafted by the theory expert's dispatcher fork (job 20261214-045231_RUN.u1_draft_00f2). Opened by the record of `knowledge/inbox/2026-12-14_0345_theory_LSORD.u2.md`, difference 1 (fact DF74). Unaudited; nothing has been run.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Every order here is a truncation and a design choice of the scale rule, not the best step. Every cap is a root-test estimate, not R. One step per state, MSE, 1 seed (5): preliminary.

## Decision (R-H00)
Next decision: what a design that raises the line order on the pooled-gain direction would have to estimate better, read for O4-a: (A) a large independent set's order-2 model makes the same move as the batch's: the move belongs to the state and direction, a better batch estimate of the coefficients does not remove it, and order 1 stays on u1 on that ground; (B) it does not: the move is the batch sample's, and an order above 1 on u1 is taken only with the deciding coefficient read on more or independent data. LSORD.u2's decision (keep order 1 on u1) is not reopened by either.
Precision: per resolved state, the fraction of the changed batches on which the large set's correction has the batch's sign, against the two thresholds of "Reading rule" (0.9, 0.5), and the count of changed batches each term decides.
Effort: small. One new short script that reuses `lsord_onestep.py`'s functions, one code audit, a login-GPU run of a few minutes, no allocation.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.6 (theory/THEORY.md:177) gives the order-2 line model, so the move is fixed by three numbers per batch (Identity below). The theory gives no sign or size for a_2 or b_12 at a state, and the open row is theory/THEORY.md:901.
R-H0b knowledge: partly. DF74 has the signs of the move and of F's secant (knowledge/facts/DF74.md:12, :15) and records the cause as open (knowledge/facts/DF74.md:26). The saved file of the parent run holds scales, caps and per-sequence decreases, not the coefficients a_j, b_jl (`bench/lsord_onestep.py`, `run_dir`'s return), so this is not answered by saved output.
R-H0c closed: not_tried. LSORD.u1 (closed/INDEX.md:37, on hold) is the several-step order question, another object.

## Premise (R-H0p)
The difference holds in the saved output (DF74): under C-des, 13 batches shorten at k = 60 and 62 lengthen at k = 500, and D is resolved negative at both (−0.0049125, SE 0.0016; −6.79686e-05, SE 2.9e-05). No claim here is about the best step, R, training or the end loss. The set F is a stand-in for the full data.

## Identity (exact for the order-2 output series of one batch)
With r_0 the batch residual at θ, z_j the Taylor coefficients of the outputs along u1, N = batch × positions, a_j = r_0·z_j/N, b_jl = z_j·z_l/N (Theorem 2.6):

  φ_2(η) − φ_1(η) = η² a_2 + η³ b_12 + ½ η⁴ b_22,
  its derivative = η · S(η),  S(η) = 2a_2 + 3 b_12 η + 2 b_22 η².

t1 = 2a_2 (residual curvature, signed), t2 = 3 b_12 η (cross term, signed), t3 = 2 b_22 η² (≥ 0, always shortens). At the order-1 scale η_1 the sign of S(η_1) says which way the order-2 terms push: S > 0 shortens, S < 0 lengthens. It is not by itself η_2 − η_1 (φ_2 can have two local minima; at a cap-set η_1, φ_1' < 0 there), so the agreement of sign(η_2 − η_1) with −sign(φ_2'(η_1)) is counted, not assumed.

## Method
States k = 60, 100, 300, 500 of `$SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states` (same files and md5s as `run_lsord.sh`), direction u1 only, the same 64 batches of 32 (seeds 71000–71063) and F = 2048 (seed 71900), TF32 off for draws, float64 series and loss. Input: `bso_LSORD/mse/lsord_mse.pt` (md5 be6b7aff1df042f01b402faa5153959a) for η_1, η_2, η_jvp and the caps. C-des decides; C-arm is not read.

1. Per batch: z_0, z_1, z_2 by `series.taylor(.., 2)`; a_1, a_2, b_11, b_12, b_22.
2. The same five coefficients over all of F (chunked sums, same normalisation): a_j^F, b_jl^F, S_F.
3. At each batch's stored η_1: t1, t2, t3, S, φ_1'(η_1) = a_1 + b_11 η_1, and S_F(η_1) from F's coefficients.

Checks (any failure: INVESTIGATE, exit 8, nothing read):
- C1: `oh1.line_min` on the recomputed series, with the stored cap and LSORD's end-point and same-step rules, returns the stored η_1 and η_2 to 1e-5 × cap on all 64 batches at all four states.
- C2: the loss on F at θ + η u1, for batch 0's stored η_1 at each state, reproduces the stored mean decrease to 1e-6 relative (F is the same set).
- C3: every coefficient finite; `lsord_mse.pt` and state md5s as stated.

Code: new `bench/runu1_coeffs.py` and wrapper `bench/run_runu1.sh` (the pattern of `run_lsord.sh`: every refusal before any write; launched by `node/swarm/run_task.py RUN.u1 <label>`). It imports `lsord_onestep` for `load_states`, `per_seq_loss` and the constants, and changes no existing file. Outputs: `$SCRATCH/hn_logs/bso_RUNU1/<mode>/` (new, never overwritten). CPU smoke: the first state, 2 batches, F 64, checks C3 only (CPU draws differ from the run's CUDA draws), no metric key.

Printed per state (k = 60: the batches with η_2 < η_1; k = 500: those with η_2 > η_1; k = 100, 300: all with η_2 ≠ η_1, readout only):
- n changed; the count with sign(η_2 − η_1) = −sign(φ_2'(η_1));
- the deciding term, per batch the largest |t_i| among those with S's sign: counts for t1, t2, t3; medians of t1/S, t2/S, t3/S;
- AGREE = fraction of changed batches with sign(S_F(η_1)) = sign(S);
- a_2^F, b_12^F, b_22^F beside the mean and sd of the batch values.

Metric keys, value last on the line: `T1FRAC k=500:` (share of changed batches decided by t1), `T3SHARE k=500:` (median |t3/S|), `AGREE k=60:`, `AGREE k=500:`.

## Reading rule
Per resolved state (60, 500): AGREE ≥ 0.9 reads (A); AGREE ≤ 0.5 reads (B); anything between reads "mixed", which changes no decision and is recorded as such. The two states are read separately and are not averaged. 0.9 and 0.5 are conventions of this readout, not theory constants. k = 100 and 300 decide nothing (D unresolved there). No claim about c* or the batch scales' offset from F's optimum: that is the sibling RUN.u2.

## Predictions (before the run)
Basis: at k = 500 the parent's step is far inside the cap estimate (stored η* 0.00885 against ρ̂32 0.160 on the state's check set, ratio 0.055), so each further order of the correction is expected smaller by about η/ρ. This is a truncation heuristic about coefficient size, not a theorem: Theorem 2.6 bounds no single coefficient. It fails if a_2 is small by cancellation in r_0·z_2.
- PREDICT: runu1 | T1FRAC k=500: | 0.75 1 | contract RUN.u1, Predictions (η/ρ heuristic)
- PREDICT: runu1 | T3SHARE k=500: | 0 0.2 | contract RUN.u1, Predictions (η/ρ heuristic)

No prediction for k = 60 (η_1 at the cap estimate: the three terms are of one order) or for AGREE at either state: the theory gives no sign of a_2 and no size of its batch noise against its large-set value.

## Done means
1. Checks C1–C3 pass; the run is scored (`held` / `missed` per PREDICT line; a miss is diagnosed, R-H2b).
2. A knowledge inbox fact with the table, the reading per resolved state, and the labels (post hoc direction choice, 1 seed, preliminary; caps are estimates). It updates DF74's open item (i) as answered in the sense above, or records "mixed" and leaves it open.
3. One sentence beside row O4-a in theory/THEORY.md §9, with the reading; the row stays open for other directions and losses.

## Run and cost
`bench/run_runu1.sh smoke` (login CPU), then `bench/run_runu1.sh mse` (login GPU, lane 0). Estimated GPU wall 5 minutes, at most 6000 MiB (the parent's gate): 256 order-2 series on 32 sequences, one on 2048 sequences per state, a few forwards. No allocation, no billed resource.

## Lookups
Theory relied on: Theorem 2.6 (theory/THEORY.md:177), Propositions 5.13, 5.13b (theory/THEORY.md:692), Theorem 6.1.
Facts: DF74, DF69 (preliminary, 1 seed, MSE).
Tried before: LSORD.u2 (reduction of saved output; it asked for no run and left this item open); LSORD.u1 (closed/INDEX.md:37, on hold, several steps). knowledge/ASSETS.md:178 lists the reused `bso_LSORD/mse/` output and no saved series coefficients for u1 at these states.
Reused product: the states, batches, F and `lsord_mse.pt`. New product: per-batch and F order-2 coefficients at four states (`bso_RUNU1/mse/`).
