# Tb.m1.m1: what an input-dependent matrix rule's row is read on, and where the gap between u_μ and w_μ sits

Drafted by the theory expert's dispatcher fork (job 20261214-105817_Tb.m1.m1_draft_ed65). Opened by `bs_optimizer/records/scores/tbm1_gpu2.json`, prediction P4 (matrix group read "not separable", qualifier (iii)). MEASURE-ONLY. Muon is a reference point; no ranking, not a bar. State 500 decides; MSE, seed 5, 1 run, preliminary.

Question: on the same D gradient x_μ, Muon's five Newton–Schulz steps keep K10r = 0.5252 [0.5198, 0.5306] of the block ray's decrease, and the linear operator built from the step's buffer M keeps K10 = 0.1846 [0.1815, 0.1877]. How does the operator's effect depend on its input, and what object is a matrix row read on so that operator and information separate?

## Decision (R-H00)
Next decision: whether a per-group design contract may cite a matrix-group row of Tb.m1 at state 500, and which row.
Precision: the two corners K10r and K01 each placed above or below 0.5 by their 90% bootstrap intervals (both already measured). The direction record (Run) changes no verdict; shares to 0.01.
Effort: small (a derivation, saved fractions, and one CPU script of about 80 lines on saved tensors; no model evaluation).
Stop condition: one pass of the script. No new line search, no G product, no GPU.

## Needed? (R-H0a–c)
R-H0a theory: partly. Proposition 5.3 splits the order-1 shortfall for a symmetric PSD operator, and its E X = 0 needs a predictable one (bs_optimizer/theory/THEORY.md:490). §2.8b says an input-dependent iterate is not a linear operator applied to its right-hand side, for CG (bs_optimizer/theory/THEORY.md:219). No statement covers an input-dependent rule's corner; items 1–3 below do.
R-H0b knowledge: partly. The four corners at state 500 are measured (bs_optimizer/active/gates/notes/Tb.m1_theory.md:69); the range of h per tensor is saved (`$SCRATCH/hn_logs/bso_Tbm1/mse_r1/s500/results.json`, `h_range`). Where x_μ's content sits against M's singular directions is saved in no output.
R-H0c closed: not_tried. The Tb row of the closed index asks no input-dependence question (bs_optimizer/closed/INDEX.md:39).

## The premise (R-H0p)
The question takes "the matrix operator" to be an object besides the rule. Item 1 shows the linear one is not fixed by the step.

## Derivation
Symbols, per matrix tensor or for the whole group: M the blended buffer, z = T(M) the step Muon applies to it, x the D-set gradient, T(y) = −c N(y) the rule as a map (N the five Newton–Schulz steps on y/‖y‖, c the rate and shape factor), r the block ray. ν = ‖M‖, M = ν U diag(s) Vᵀ, h(s) = p^∘5(s)/s.

**1. A linear corner T_lin(x) is not a property of the rule [exact].** Write the step as z = −Pm with m = M taken as a vector and P symmetric PSD, m·Pm > 0. Put y₀ = Pm. Every such P is y₀y₀ᵀ/(m·y₀) + N₀ with N₀ symmetric PSD and N₀m = 0 (Cauchy–Schwarz in the P form gives N₀ ⪰ 0). Conversely, for any y with y·m = 0 and y·x > 0, N₀ = yyᵀ/(x·y) is such an operator and N₀x = y. So
{Px : P symmetric PSD, Pm = y₀} = y₀(y₀·x)/(m·y₀) + ({0} ∪ {y : y ⟂ m, y·x > 0}).
If x is not parallel to m this is a half-space of directions: the step alone fixes almost nothing about Px. Tb.m1's u_x is one member. A second, equally natural one: on the larger side of a non-square tensor, or the other side of a square one, Q_R = V h(S) Vᵀ (h(0) on the complement) satisfies Q_U M = M Q_R exactly, both being νU diag(s h(s)) Vᵀ, while Q_U x ≠ x Q_R in general. So K10 measures the rule together with a choice the rule does not make.

**2. The corners that are properties of the rule [definition, justified by 1].** A rule is a map T(g; σ) of the direction estimate g at its other state σ. The two factors are the input g ∈ {m, x} and the map ∈ {T, G⁺}:
K00 = K(T(m)), K10 = K(T(x)), K01 = K(G⁺m), K11 = K(G⁺x) = 1.
No linear form of T enters. For Muon's matrices T has no other state: K10 := K10r. For the aux group σ is Adam's second moment and T(·; σ) the diagonal, so Tb.m1's K10_a stands as read (σ includes the batch with weight 0.05, as labelled there). The exact G⁺ corners are order-1 stand-ins here: r and v_x are 250-iteration CG iterates.

**3. The order-1 split survives [exact for Φ₁, pointwise].** For any three vectors d, u, r:
Φ₁(d) − Φ₁(r) = ½‖d − u‖²_G + ½‖u − r‖²_G + ⟨d − u, u − r⟩_G + (x + Gr)·(d − r).
It is the expansion of a quadratic; no linearity of the rule is used. With d = sT(m) and u = sT(x) these are I, X and O of Proposition 5.3 plus the ray's solve error. Lost for a nonlinear T: I = ½ηᵀMη with a fixed M, and E X = 0 (already unavailable in Tb.m1, P̃ being read on the batch). N is homogeneous of degree 0 up to the 1e-7 in ‖y‖ + 1e-7, so each corner is compared at its own line scale, which is what K does.

**4. How the linear form depends on its input [exact].** u = −c Q x has, along M's i-th singular direction on the smaller side, the part h(s_i) U_iᵀx. h runs from 1.6–2.8 at its smallest to 484.9 = 3.4445⁵ at s → 0 on the 12 tensors at state 500. On M itself the product s·h(s) is N's value per direction. On another input the factor h(s_i), set by M's weakness in direction i, multiplies content that M's weakness does not describe. T(x) instead takes x's own singular directions, each at about the same value. So the gap between u_μ and w_μ is set by how x's content is spread over s_i. The sizes are not derivable; the Run records them.

## Reading rule
- The matrix row is read on (K00, K10r, K01) with K10r in K10's place in Tb.m1's table: K10r = 0.5252 [0.5198, 0.5306] above 0.5, K01 = 0.2822 [0.2792, 0.2852] below (label `G+`, residual 0.0746) gives **information**, the same row as aux. K00 = 0.0939.
- **Disclosed:** this rule is changed after the numbers were seen. Items 1–2 do not use the numbers. Tb.m1's own row "not-separable" stands as that contract's reading; a design contract cites the new row from this note.
- The margin over 0.5 is 0.025, and 0.5 is a convention. 1 seed, one batch, one state, MSE, preliminary. State 150 is record only (cap-set rays).
- "information" means: the exact D gradient under Muon's own map keeps at least half of the block ray's decrease; the block solve on Muon's blended buffer does not. No other operator or memory is tested. It is not a statement that Muon's map is good, and nothing about training or the end loss.
- K10 (the linear form on x) is cited only as a number about that one linear operator.

## Run (direction record; decides nothing above)
`bench/tb_m1m1.py` (new) and `bench/run_tbm1m1.sh` (new, on `wrap_common.sh`, pins this file's md5 and the inputs below). CPU, float64, states 500 (scored) and 150 (record).
Inputs (saved): MF3 `state_00500.pt` (md5 476acf40dad8c10126ba8e717d38bc61), `state_00150.pt` (c176aa2a0187f2fdb846b7d02418cf15); Tb `bso_Tb/mse/s{150,500}/tensors/g_D.pt` (500: 7c920aa65345b91097c7e641c2f8e377; 150: f2218ef907a6532f22c0df143635bde8); Tb.m1 `bso_Tbm1/mse_r1/s{150,500}/tensors/{g_B,u_mu,w_mu}.pt`, checked against each state's `results.json` manifest (500: md5 b9f7722066e77194a5b74566f17e74e0).
Per matrix tensor: M = 0.05 g_B + 0.95 (0.95 m + 0.05 g_B); x = g_D's tensor; (s_i, U_i) on the smaller side, as `tb_m1.py` `q_of`; rank q_i = (i − ½)/n with s ascending.
Gate (exit 8 if missed): −cQx rebuilt from these reproduces u_mu to 1e-8 relative per tensor (c, Q as `tb_m1.py`).
Outputs per tensor and pooled over the 12 (no bands, no grouping of modes):
- q_x, q_u, q_w: the mean of q_i weighted by ‖U_iᵀx‖², ‖U_iᵀu‖², ‖U_iᵀw‖²;
- q_e: the mean of q_i weighted by h(s_i)‖U_iᵀx‖² (the exact split of the order-1 slope x·u);
- the curve (q_i, s_i, h(s_i), cumulative shares of x, u, w) in results.json;
- ‖Q_U M − M Q_R‖/‖Q_U M‖ and ‖Q_U x − x Q_R‖/‖Q_U x‖ (item 1 on the saved x).
Pooled q_z = Σ over tensors and i of q_i‖U_iᵀz‖², divided by Σ‖z‖².

## RUN PLAN
| label | command (in bs_optimizer/bench/) | where | minutes | MiB | pass |
|---|---|---|---|---|---|
| tbm1m1_dirs | `env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 YOUT=$SCRATCH/hn_logs/bso_Tbm1/m1_r1 ./run_tbm1m1.sh` | cpu, lane 0 | 5 | 0 | TBM1M1 OK |

## Predictions (before the run; guesses from items 1 and 4, not derivations)
- P1 (70%): u_μ's length sits lower in M's ordering than x_μ's (q_u < q_x), by at least 0.15.
- P2 (60%): w_μ's length sits above u_μ's (q_w > q_u).
- P3 (60%): x_μ's content sits in the upper half (q_x > 0.5).

PREDICT: tbm1m1_dirs | qx_minus_qu_mu_500 | 0.15 0.7 | Tb.m1.m1 P1
PREDICT: tbm1m1_dirs | qw_minus_qu_mu_500 | 0.0 0.6 | Tb.m1.m1 P2
PREDICT: tbm1m1_dirs | qx_mu_500 | 0.5 0.95 | Tb.m1.m1 P3

The script prints `PRED <key> = <value>` for the three keys, then `TBM1M1 OK`.

## What each outcome changes
No verdict depends on it. P1 held: the linear transplant moves the step toward M's weak directions, which is item 4's mechanism at this state; recorded in knowledge. P1 missed: item 4's identity still holds, but the gap is not an ordering effect in s; the per-tensor curves are recorded and the row is unchanged.

## Theory lines to merge into §5, after Proposition 5.3 (at signing)
For a rule that is a map T(g) of its direction estimate, a linear P̃ with P̃m = −T(m) is not determined by the step: with x not parallel to m, {P̃x : P̃ symmetric PSD} fills a half-space (yyᵀ/(x·y), y ⟂ m) [exact]. The operator and information corners are T(x) and G⁺m; the order-1 split Φ₁(d) − Φ₁(r) = ½‖d − u‖²_G + ½‖u − r‖²_G + ⟨d − u, u − r⟩_G + (x + Gr)·(d − r) holds for u = T(x) with any T [exact for Φ₁]; E X = 0 and a fixed information metric do not.

## Done means
The note is signed, the §5 lines are merged, the run prints `TBM1M1 OK`, its PREDICT lines are scored, and the matrix row "information" with its labels is recorded in knowledge.

## Lookups
Theory relied on: Theorem 2.3, Theorem 2.5, Proposition 5.3, §2.8b. Items 1 and 3 are proved here. Facts: DF71 (1 seed, preliminary); Tb.m1's saved output `tbm1_gpu2`. Tried before: Tb.m1 (qualifier (iii), no operator verdict). Different: the corner is defined on the rule's map. Movement: one lemma and a readable matrix row; no repeat.
