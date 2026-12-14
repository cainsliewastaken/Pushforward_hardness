# Tb.m1.u1: why the sign of "block solve against Muon's step" differs by group, and what the aux group's information loses to (batch noise or memory)

Drafted by the theory expert's dispatcher fork (job 20261214-121415_Tb.m1.u1_draft_3df3, HEAD c9a14ccf). Opened by `bs_optimizer/records/facts/tbm1_gpu2.json`, difference 2. MEASURE-ONLY. Muon is a reference point, not a bar; no rankings. MSE, seed 5, state 500, 1 run, preliminary.

Why question: why does the block solve on the step's own information keep more than Muon's step on the matrix group (0.2822 against 0.0939) but less than Adam's diagonal step on the aux group (0.0459 against 0.1103), and which part of the aux group's information (batch noise or memory) loses?

## Decision (R-H00)
Next decision: the first change a per-group design contract makes to the vector (aux) group's information: a change against batch noise (the average and its gain, Theorem 4.9(5), 4.13(2)), or a change against staleness (transport, Theorem 3.2, or a shorter window).
Precision: at state 500, the fresh-batch corner under the step's own operator placed on one side of the midpoint (K00+K10)/2 by its 90% bootstrap interval on F, on the same side for three independent draws.
Effort: small (one script of about 200 lines on saved states, rays and tensors; one CPU smoke; one login-GPU run of about 10 minutes; no replay, no training step).
Stop condition: one pass at state 500, aux group only. No matrix corner, no state 150 (its rays are cap-set), no CE, no second seed, no rise of the CG count.

## Needed? (R-H0a–c)
R-H0a theory: partly. Proposition 5.2 gives the cost of an estimate's error under G⁺ (`theory/THEORY.md` L493) and Proposition 5.3 splits information from operator for any symmetric PSD operator (L496–L497). Items 1 and 2 below give the sign relation. No statement gives the sizes of the noise and memory parts at a state.
R-H0b knowledge: partly. DF106 has the four corners (`knowledge/facts/DF106.md` L14–L16) and states that the run does not say why the sign differs or which part loses (L20). DF81 split noise from lag for SOAP's first moment on CE, in the step and Euclidean metrics (`knowledge/facts/DF81.md` L1): another optimizer, loss, window and metric, and no kept fraction.
R-H0b products: reused: Tb.m1's saved tensors `$SCRATCH/hn_logs/bso_Tbm1/mse_r1/s500/tensors/{g_B,u_a,v_a,d_lin}.pt` (checked against `s500/results.json`, md5 b9f7722066e77194a5b74566f17e74e0), MF3's `state_00500.pt` (md5 476acf40dad8c10126ba8e717d38bc61), Tb's `r_a.pt`, `g_D.pt`, `d.pt` (md5 as `theory/inbox/Tb.m1.m1.md` and `bench/tb_m1.py` pin them). Made, because not saved: batch gradients of fresh batches at θ_500, and the steps built on them.
R-H0c closed: not_tried. The Tb row of the closed index asks no noise-or-memory question (`closed/INDEX.md` L39).

## The premise (R-H0p)
The two comparisons are measured with intervals (DF106): matrix 0.2822 against 0.0939, aux 0.0459 against 0.1103, each a fraction of its own group's ray. The CG residuals of the two solves are 0.0746 and 0.0102, so "block solve" is the 250-iteration iterate [truncation]. The premise holds as a statement about these objects.

## Derivation: what sets the sign
Symbols, local, per group: ĝ the step's information, x the D-set gradient, G the group's block of G_D, P̃ the step's operator, v = −G⁺ĝ, d = −P̃ĝ, r = −G⁺x. Π ĝ is written ĝ.

**1. The block solve's order-1 kept fraction is a property of the information alone [exact for Φ₁, exact solves].** By Theorem 2.5, the scaled decrease of z over that of r is cos²_G(z, r). For z = v this is cos²_{G⁺}(ĝ, x). No operator of the step enters. For z = d it is cos²_G(P̃ĝ, G⁺x), which holds both. So at order 1 the block solve beats the step iff the information's cos² with x in the G⁺ metric exceeds the step's cos² with the ray.

**2. The measured records obey this [truncation: order 1, R dropped, CG 250].** cos² of v: 0.1670 (matrix), 0.0331 (aux); of d: 0.0463, 0.0815 (`$SCRATCH/hn_logs/node/tbm1_gpu2.log`, KEPT lines at state 500). So the sign difference is: the matrix group's information is nearer x in the G⁺ metric than its step is to the ray, and the aux group's information is farther. Why the step's operator differs from G⁺ in effect: G⁺ lets an error of ĝ count the same in every mode (Proposition 5.2); P̃ measures the same error in M = P̃GP̃ (Proposition 5.3), which counts a mode by what P̃ passes. The theory gives no sign for which is larger at a state.

**3. What the aux information holds [exact].** ĝ = m̂ = Σ_j w_j g_{k+1−j}, w_j = 0.2·0.8^j/(1−0.8^{k+1}) (β₁ = 0.8, `bso.AUX_BETAS`): Σw² ≈ 0.111, about 9 batches, mean age 4 steps. Write g_{k+1−j} = x(θ_{k−j}) + ξ_j. Then m̂ − x = Σw_j (x(θ_{k−j}) − x(θ_k)) + Σw_j ξ_j + (x(θ_k) − x): staleness, batch noise (with the seen-batch correlation of Lemma 3.5(3)), and D's own noise. The same weights on **fresh** batches read at θ_k, m_f = Σ_j w_j g(B′_j; θ_k), have the noise without the staleness and without the seen-batch term [exact: unbiased for the population gradient at θ_k; the noise covariance at θ_k stands in for that of the past states, truncation]. So the corner m_f separates the two without any past state.

**4. Why noise is the first suspect (a guess, not a result).** The matrix group's blended buffer M has Σw² ≈ 0.030 (about 33 batches) against the aux moment's 0.111 (about 9), so the aux information carries about four times the noise energy per unit of one batch's, and G⁺ counts it in full. Against that, the noise energy of one batch is not known to be equal in the two groups.

## Object (R-H1)
Aux group at θ_500, call k+1 = 501, as Tb.m1: x, r, G, Π (6 rounds), the range projection, the line rule `tb_split.line_dir` (A-set line inside 0.999 ρ̂₃₂, scored on F), K(z) = dec_F(z)/dec_F(r). P̃ is the step's own diagonal, lr_aux/(√v̂+1e-10), held fixed for every input (it includes the batch's g_B², as labelled in Tb.m1).

Inputs ĝ: m̂ (saved step), x (exact), g_B (the step's batch alone), m_f^ρ for draws ρ = 1, 2, 3 (48 fresh batches of 32 sequences each, seeds 31131, 31132, 31133, weights w_j renormalised over j = 0..47 [truncation: tail weight 0.8^48 = 2.2e-5]; float64, TF32 off).
Operators: diag, z = −P̃ĝ; block, z = the CG iterate (250 from 0) of G z = −Πĝ.
Corners: diag: K00 (m̂), K10 (x), K(g_B), K_f^ρ. Block: K01 (m̂), 1 (x, the ray), K(g_B), K01_f^ρ.
Records per corner: cos²_G(z, r) on D; for block corners R = 1/cos² − 1, the G⁺ error energy of the input over its signal [truncation: order 1, CG 250]; the CG residual; cos of the mean of all 144 fresh batch gradients with x (a draw check).

## Reading rule (decided on real loss, state 500)
S = K10 − K00 is the aux group's information shortfall under its own operator. By definition S = N + L with N = K10 − K̄_f (batch noise at this averaging) and L = K̄_f − K00 (memory: staleness and the seen-batch term). Per draw, the contrast T^ρ = K_f^ρ − (K00 + K10)/2 on F.
- **noise**: all three T^ρ have 90% intervals wholly below 0.
- **memory**: all three wholly above 0.
- otherwise **undetermined**, with N and L printed per draw.
The block operator is read the same way with S′ = 1 − K01 and T′^ρ = K01_f^ρ − (1 + K01)/2, and reported beside; it answers the question's second sentence for G⁺ but decides nothing about the design. A cap-set line makes its corner unreadable.
The midpoint is "the larger of the two parts", not a threshold on a fraction. Labels: 1 seed, one state, MSE, preliminary; the ray's D is 1024 sequences (32 batches), about 3.6 times m_f's effective count, so its own noise is not negligible [truncation]; block-restricted stand-ins, never d*.

## Predictions (before the run; guesses from items 3 and 4, not derivations)
- P1 (65%): under diag the row is noise: K̄_f below (K00+K10)/2 ≈ 0.337.
- P2 (70%): under block the row is noise: K̄01_f below 0.523.
- P3 (60%): the average helps against one batch under diag: K(g_B) below K00.

PREDICT: tbm1u1_gpu | Kf_diag_a_500 | 0.08 0.45 | Tb.m1.u1 P1
PREDICT: tbm1u1_gpu | Kf_block_a_500 | 0.02 0.5 | Tb.m1.u1 P2
PREDICT: tbm1u1_gpu | KgB_diag_a_500 | 0.0 0.11 | Tb.m1.u1 P3

## What each outcome changes
- noise: the per-group contract's first piece for the vector group is its averaging and gain, under its diagonal operator; a longer window is named with its added lag, which this run does not measure.
- memory: the first piece is transport or a shorter window; more averaging is not taken.
- undetermined: both parts are named; the contract says which it tests first and why.
Nothing here is a statement about training, the end loss, the best step or R.

## Method
`bench/tb_m1u1.py` (new), `bench/run_tbm1u1.sh` (new, on `wrap_common.sh`; pins this file's md5 and the inputs' md5s; refuses a gated run unless `GATE` = `Tb.m1.u1`; no `wc_check_runq`), `bench/smoke_tbm1u1.sh` (new). Functions of `tb_m1.py` (projector, operator, solve) are copied or imported, the code role's choice; `tb_m1.py`, `tb_split.py`, `stepgap.py`, `bso.py`, `muon.py` are not edited. The fresh sets use seeds 31131–31133, disjoint from D, F, A, the pool and Tb.u6's 31111.
Gates, before any reading (a failure is exit 8, INVESTIGATE): (1) state params equal Tb's theta_500.pt bitwise; (2) −P̃m̂ rebuilt equals the aux part of the saved `d_lin.pt` to 1e-8 relative; (3) the lines of r_a, saved u_a, saved v_a and d_a reproduce K00, K10, K01 of Tb.m1 to 1e-3; (4) the weighted-mean routine returns a constant input unchanged to 1e-12; (5) every block iterate descends for its own right-hand side.
Smoke (CPU, saved state, N = 64, 3 fresh batches per draw, CG 20): gates 1, 2, 4, 5; output "SMOKE: not usable".

## Done means
The run prints the gates, each corner's K with its interval, cos², R and residuals, N and L per draw for both operators, `ROW a diag <noise|memory|undetermined>`, `ROW a block <...>`, `PRED <key> = <value>` for `Kf_diag_a_500`, `Kf_block_a_500`, `KgB_diag_a_500`, and `TBM1U1 OK`.

## RUN PLAN
| label | command (in bs_optimizer/bench/) | where | minutes | MiB | pass |
|---|---|---|---|---|---|
| tbm1u1_smoke_cpu | `env -u GATE CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 ./smoke_tbm1u1.sh` | cpu, lane 0 | 15 | 0 | SMOKE OK |
| tbm1u1_gpu | `env YDEV=cuda YLOSS=mse YOUT=$SCRATCH/hn_logs/bso_Tbm1.u1/r1 YCONMD5=$(md5sum < ../theory/inbox/Tb.m1.u1.md \| cut -c1-32) ./run_tbm1u1.sh` | gpu, lane 0 | 20 | 4096 | TBM1U1 OK |

## Cost
Login GPU, no allocation. Four block solves of 250 iterations (about 25 s each in `tbm1_gpu2`), about twelve line searches (about 4 s each), 145 batch gradients: about 4 minutes.

## Lookups (WORKER_GUIDE §4)
- Theory relied on: Theorem 2.4, Theorem 2.5, Theorem 3.2, Lemma 3.5(3), Proposition 5.2, Proposition 5.3, §2.8 (`theory/THEORY.md`).
- Facts used: DF106, DF81 (1 seed, preliminary).
- Tried before: Tb.m1 (four corners, no noise/memory split); MCOS (SOAP, CE, Euclidean and step metric). Different: fresh-batch corner under both operators, read in kept real-loss decrease. Why it can change the answer: it decides which of two different design pieces the vector group needs.
- Stuck loop: no. Movement: new measurement from a recorded difference.

## Constants and labels
Constants (disclosed, not derived): the midpoint rule, three draws, 48 batches per draw, the 90% interval, seeds 31131–31133, CG 250, 6 projection rounds, gate tolerances.
