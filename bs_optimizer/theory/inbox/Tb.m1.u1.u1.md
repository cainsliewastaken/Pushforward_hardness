# Tb.m1.u1.u1: what the matrix group's information loses to at state 500 (batch noise or memory)

Drafted by the theory expert's dispatcher fork (job 20261214-124741_Tb.m1.u1.u1_draft_d7f8, HEAD a49d3aaa). Opened by `bs_optimizer/records/facts/tbm1m1_dirs.json`, difference 1. MEASURE-ONLY. Muon is a reference point, not a bar; no rankings. MSE, seed 5, state 500, 1 run, preliminary.

Why question: under Muon's own map the exact D gradient keeps 0.5252 of the matrix group's block ray and the step keeps 0.0939: is that loss batch noise at the averaging of Muon's buffer, or memory (staleness and the trained-on batches)?

## Decision (R-H00)
Next decision: the first change a per-group design contract makes to the matrix group's information under a polar (Muon-type) rule: a change against batch noise (more averaging) or a change against memory (transport, Theorem 3.2, or a shorter window).
Precision: at state 500, the fresh-batch corner under Muon's rule placed on one side of the midpoint (K00+K10r)/2 by its 90% bootstrap interval on F, on the same side for three independent draws.
Effort: small (one script of about 150 lines on saved states, rays and tensors, reusing the parent's functions; one CPU smoke; one login-GPU run of about 5 minutes; no replay, no training step).
Stop condition: one pass at state 500, matrix group only. No state 150 (rays cap-set), no CE, no second seed, no rise of the CG count.

## Needed? (R-H0a–c)
R-H0a theory: partly. Proposition 5.2 counts an estimate's error under G⁺ (`theory/THEORY.md` L494) and Proposition 5.3 splits information from operator for a fixed symmetric operator (L498). Neither covers an input-dependent rule or gives the size of the noise and memory parts at a state.
R-H0b knowledge: partly. The corners K00, K01, K10r at state 500 are measured (`knowledge/facts/DF106.md` L10, L12, L13). DF113 states that which part of the matrix group's information loses is not measured. Item 2 below shows that K10r is one memoryless reading at the noise level of Muon's buffer; it is one draw, and no output holds the spread of the corner over draws.
R-H0b products: reused: `$SCRATCH/hn_logs/bso_Tbm1/mse_r1/s500/tensors/{g_B,w_mu,v_mu}.pt` (checked against `s500/results.json`, md5 b9f7722066e77194a5b74566f17e74e0), MF3's `state_00500.pt` (md5 476acf40dad8c10126ba8e717d38bc61), Tb's `r_mu.pt`, `g_D.pt`, `d.pt` (md5 as `bench/tb_m1.py` pins them). Made, because not saved: batch gradients of fresh batches at θ_500 and the steps built on them.
R-H0c closed: not_tried. The Tb row of the closed index asks no noise-or-memory question (`closed/INDEX.md` L39). Tb.m1.u1 splits the aux group only.

## The premise (R-H0p)
The loss is measured: 0.0939 [0.0910, 0.0967] against 0.5252 [0.5198, 0.5306], both fractions of the same ray. K10r is Muon's rule on the exact D gradient, so the row is read under the rule itself and no linear operator is assumed (Tb.m1.m1 item 2).

## Derivation
Symbols, local, matrix group: T the published map (five Newton–Schulz steps, rate and shape factor), M the step's blended buffer, x the D-set gradient at θ_500, d = T(M) the step, r the block ray, K(z) = dec_F(z)/dec_F(r) at z's own line optimum.

**1. The weights of M [exact].** M = 0.95 (0.95 m + 0.05 g_B) + 0.05 g_B, so M = Σ_{j≥0} w_j g_{k+1−j} with w_0 = 0.0975 and w_j = 0.045125·0.95^{j−1} for j ≥ 1 (up to the start-up cut at j = k). Σw² = 0.0304: 32.9 batches in effect, weighted mean age 18 steps. T is homogeneous of degree 0 up to its 1e-7, so Σw does not matter.

**2. M's noise is that of x [exact for second moments].** x is the mean over 32 batches (1024 sequences) of per-sequence gradients at θ_k. M_f := Σ_j w_j g(B′_j; θ_k) with fresh batches B′_j has the same mean as x and covariance Σw²·C = 0.0304 C against x's C/32 = 0.0313 C, C one batch's covariance: ratio 0.97. So K10r = K(T(x)) is a reading of the memoryless corner at M's own averaging. It follows that the loss 0.5252 to 0.0939 is not batch noise at this averaging **if x's draw is typical** [truncation: equal first two moments do not fix the law of dec_F(T(·)); one draw, its spread not measured]. The run measures that spread with three further draws.

**3. The split [definition].** S = K10r − K00 = N + L, with N = K10r − K_f (batch noise at this averaging, against x) and L = K_f − K00, K_f = K(T(M_f)). L holds staleness, the correlation of the trained-on batches with θ_k (Lemma 3.5(3)) and Nesterov's extra weight on g_B's past; T has no second-moment state for matrices, so no operator coupling enters. From item 2, N is near 0 in expectation and the run tests that.

**4. What the run does not reach.** N and L are one order of removal (noise removed at θ_k, no staleness). A memory reading does not show that more averaging of the stale buffer gains nothing. Whether averaging beyond 33 batches raises the corner above K10r is not asked: x has no larger companion here.

## Object (R-H1)
Matrix group (12 tensors) at θ_500, call k+1 = 501, as Tb.m1: x, r, G, Π (6 rounds), line rule `tb_split.line_dir` (A-set line inside 0.999 ρ̂₃₂, scored on F).
Rule: T(y) = −lr_M·max(1, rows/cols)^(1/2)·NS5(y) per tensor, NS5 the published `zeropower_via_newtonschulz5` on y in float32 (bfloat16 inside), as Tb.m1's w_mu.
Corners: K00 = d (saved); K10r = T(x) (saved w_mu); K_gB = T(g_B); K_f^ρ = T(M_f^ρ), ρ = 1, 2, 3, each M_f^ρ from 192 fresh batches of 32 sequences (seeds 31141, 31142, 31143; w_j of item 1 renormalised over j = 0..191 [truncation: tail weight 0.9025·0.95^{191}, about 5e-5]; gradients float64, TF32 off).
Record, deciding nothing: under the block solve, K01 (saved v_mu) and K01_f^ρ (CG, 250 from 0, on G z = −Π M_f^ρ) with L′^ρ = K01_f^ρ − K01. No N′ is read there: the ray is built from x, so x has no noise against its own ray.
Records per corner: K with its 90% paired bootstrap on F, cos²_G(z, r), cap flag; cos of the mean of all fresh gradients with x (a draw check).

## Reading rule (state 500, on real loss)
Per draw, T^ρ = K_f^ρ − (K00 + K10r)/2 on F.
- **noise**: all three T^ρ have 90% intervals wholly below 0.
- **memory**: all three wholly above 0.
- otherwise **undetermined**, with N^ρ and L^ρ printed per draw.
A cap-set line makes its corner unreadable. The midpoint means "the larger of the two parts". Labels: 1 seed, one state, MSE, preliminary; block-restricted stand-ins, never d*.

## Predictions (before the run; P1 rests on item 2's second moments, P2 and P3 are guesses)
- P1 (80%): the row is memory: K_f near K10r.
- P2 (60%): one batch alone keeps less than the midpoint 0.31.
- P3 (55%): under the block solve the fresh buffer keeps more than K01 = 0.2822.

PREDICT: tbm1u1u1_gpu | Kf_muon_a_500 | 0.35 0.7 | Tb.m1.u1.u1 P1
PREDICT: tbm1u1u1_gpu | KgB_muon_500 | 0.0 0.31 | Tb.m1.u1.u1 P2
PREDICT: tbm1u1u1_gpu | Kf_block_a_500 | 0.28 0.85 | Tb.m1.u1.u1 P3

## What each outcome changes
- memory: the per-group contract's first piece for the matrix group is against memory (transport or a shorter window); more averaging is not taken first.
- noise: x's draw was not typical; the first piece is averaging, and the draw spread of the corner is recorded as large, so that later corner readings on MSE use more than one D draw.
- undetermined: both parts named; the contract says which it tests first and why.
Nothing here is a statement about training, the end loss, the best step or R.

## Method
`bench/tb_m1u1u1.py` (new), `bench/run_tbm1u1u1.sh` (new, on `wrap_common.sh`; pins this file's md5 and the inputs' md5s; refuses a gated run unless `GATE` = `Tb.m1.u1.u1`; no `wc_check_runq`), `bench/smoke_tbm1u1u1.sh` (new). Functions are imported or copied from `tb_m1.py` and, if installed, `tb_m1u1.py`, the code role's choice; no existing bench file is edited.
Gates, before any reading (a failure is exit 8, INVESTIGATE): (1) state params equal Tb's theta_500.pt bitwise; (2) published `muon_update` on the saved g_B and momentum buffer reproduces the matrix part of Tb's saved d to 1e-3 relative; (3) T(g_D) equals saved w_mu to 1e-8 relative, and the lines of r_mu, d_mu, w_mu, v_mu reproduce K00, K10r, K01 of Tb.m1 to 1e-3; (4) Σ_j w_j g_j equals the momentum recursion on a fixed random sequence of 192 small tensors to 1e-12; (5) every new block iterate descends for its own right-hand side.
Smoke (CPU, saved state, N = 64, 4 batches per draw, CG 20): gates 1, 2, 4, 5; output "SMOKE: not usable".

## Done means
The run prints the gates, each corner's K with its interval and cos², N and L per draw, L′ per draw, `ROW mu <noise|memory|undetermined>`, `PRED <key> = <value>` for `Kf_muon_a_500`, `KgB_muon_500`, `Kf_block_a_500`, and `TBM1U1U1 OK`.

## RUN PLAN
| label | command (in bs_optimizer/bench/) | where | minutes | MiB | pass |
|---|---|---|---|---|---|
| tbm1u1u1_smoke_cpu | `env -u GATE CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 ./smoke_tbm1u1u1.sh` | cpu, lane 0 | 15 | 0 | SMOKE OK |
| tbm1u1u1_gpu | `env YDEV=cuda YLOSS=mse YOUT=$SCRATCH/hn_logs/bso_Tbm1.u1.u1/r1 YCONMD5=$(md5sum < ../theory/inbox/Tb.m1.u1.u1.md \| cut -c1-32) ./run_tbm1u1u1.sh` | gpu, lane 0 | 20 | 4096 | TBM1U1U1 OK |

## Cost
Login GPU, no allocation. 577 batch gradients, three block solves of 250 iterations (about 30 s each in `tbm1_gpu2`), about eleven line searches (about 4 s each): about 4 minutes.

## Lookups (WORKER_GUIDE §4)
- Theory relied on: Theorem 2.5, Theorem 3.2, Lemma 3.5(3), Proposition 5.2, Proposition 5.3, §2.8 (`theory/THEORY.md`). Items 1–2 are proved here.
- Facts used: DF106, DF113 (1 seed, preliminary).
- Tried before: Tb.m1 (corners without a noise/memory split), Tb.m1.u1 (the split, aux group only). Different: the matrix group under Muon's rule, with the buffer's own weights. Why it can change the answer: it decides which of two design pieces the matrix group needs.
- Stuck loop: no. Movement: new measurement from a recorded difference.

## Constants and labels
Constants (disclosed, not derived): the midpoint rule, three draws, 192 batches per draw, the 90% interval, seeds 31141–31143, CG 250, 6 projection rounds, gate tolerances.
