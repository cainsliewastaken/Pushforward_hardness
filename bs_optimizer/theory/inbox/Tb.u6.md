# Tb.u6: why the auxiliary rate that is best over training is not the one-step best (MF3 against DF70)

Drafted by the theory expert (job 20261214-033139_Tb.u6_draft_986a); revised for the active audit of md5 1f7fc922 (job 20261214-034124_Tb.u6_revise_1388): the batch-noise cause now has a test, run `tbu6_ce`; revised for the active audit of md5 06e2f92b (job 20261214-035204_Tb.u6_revise_2baf): every call starts from a fresh deep copy of the saved state. Opened by `bs_optimizer/records/facts/tb_ce.json`, difference 3. Sibling of Tb.u4 (same record, difference 5).
HEAD: 3d5dd19.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)
Muon is a reference point measured to understand a scale effect; no ranking.

## Restatement
Goal: the highest accuracy per flop, no bar. On CE the tuned auxiliary rate 0.16 gives the lowest 600-step end loss (MF3), while the aux part's line optimum at states 150 and 500 is at 0.36 and 0.72 of the step taken (DF70). This task asks what of that difference one-step theory can explain, and tests the one per-step cause no open task reads: that the one batch behind DF70's reading is not typical.

## Decision (R-H00)
Next decision: whether DF70's one-step sign for the aux part (at s = 1 the aux part raises the F loss when the Muon part is taken) is a statement about the step rule at that state, so that item 1 below stands, or only about the one batch read.
Precision: the sign of a mean over fresh batches, at 2 SE; no magnitude.
Effort: small (one new script on the helpers of `bench/tb_split.py`, one login-GPU run of minutes).
No outcome opens a test of the end loss: no statement of the theory reaches it (`theory/THEORY.md` §9, L862 at 3d5dd19; `../best_step/BEST_STEP.md` L191).

## Needed? (R-H0a–c)
R-H0a theory: partly. Theory gives the one-step scale along a direction (Theorem 2.4, `theory/THEORY.md` L157–L159), the line scale of batch steps against that of their mean direction (`theory/THEORY.md` L512, not where one batch lies among them), and nothing about more than one step or the final loss (`theory/THEORY.md` L862).
R-H0b knowledge: partly. MF3 has the end losses against the rate (`knowledge/facts/MF3.md` L1, 3 seeds). DF70 has the one-step parts at states 150 and 500 (`knowledge/facts/DF70.md` L10–L12, 1 seed, one batch per state). No fact reads these parts on a second batch, and none links a one-step reading to the end loss.
R-H0c closed: not_tried. No closed direction asks this.
Open elsewhere: the P6_aux WHY-OPEN stays with Tb until k = 300 (`knowledge/facts/DF70.md` L30); Tb.u1 reads why s = 1 passes the line optimum, on the same one batch per state; Tb.u4 holds R8's end-loss part.

## The premise (R-H0p): two different objects
- The one-step reading is a multiplier s on the call's auxiliary rate at one state, after the linear decay. MF3's 0.16 is the initial rate of a 600-step run. A different rate gives different states from step 1 on.
- The theory states no relation between the two (§9). So the difference contradicts no statement, and no one-step statement predicts agreement.

## Per-step causes, in the CHARTER's order (L409)
1. **Readout: was the wrong line read?** s_line(d_a) is read along d_a from θ, without the Muon part. The aux rate's one-step dependence with the Muon part taken is s ↦ L(θ + d_μ + s·d_a) [exact: d_a is linear in the call's aux rate at a fixed state]. DF70 has that line at s = 0 and s = 1: dec(d) − dec(d_μ) = −2.817e-2 at state 150 and −5.365e-4 at state 500 (arithmetic of the point values; 1 seed, preliminary). So on F, for that batch, the loss at s = 1 is above the loss at s = 0. **[truncation: the line unimodal on [0, 1] and beyond]** its minimum is then below s = 1. At state 150 the reading is large against the recorded spread of dec(d) (sd 0.0019); at state 500 it is not shown resolved. So reading d_a alone does not produce the difference at state 150, for that batch.
2. **Estimator: batch noise.** DF70 has one batch per state. The quantity the step rule has at a fixed state and optimizer state is the mean over fresh batches b,
   Δ(k) = E_b [ L_F(θ_k + d_μ^b + d_a^b) − L_F(θ_k + d_μ^b) ],
   positive when the aux part at s = 1 raises the loss. The batch result of Proposition 5.10's corollary compares line scales of a batch population with its mean step's; it says nothing about where one batch lies in the population. **This is the cause tested here** (below).
3. **Cap.** None of the line optima is cap-set and s = 1 is inside 0.999·ρ̂₃₂ (`knowledge/facts/DF70.md` L19; ρ̂ is a root-test estimate).
4. **Code.** Replay 0.0 and d_μ + d_a = d (Tb's scoring of tb_ce); no code cause is in sight. The checks below test it again.
5. **Target.** The one-step object is the loss after this step; the tuned rate's object is the loss after 600 steps. The theory has only the first (§9). This note does not diagnose a path effect: step-level causes are still being tested (item 2 here, k = 300, Tb.u1).

## Test: `tbu6_ce`
States k = 150 and 500 of CE, seed 5, K 600, published Muon unmodified (`bso.muon_build`, `bso.muon_set_lr`).
1. Replay the run in `bso.run_muon`'s loop up to call 501 on the same pool and under the replay's flags (float32, TF32 on). Before calls 151 and 501, save a deep copy of the weights and of `opt.state_dict()` (`copy.deepcopy`: `state_dict()` returns the live tensors, which the later calls change). The replay runs to call 501 before any call of item 2.
2. At each state, for the pool's own batch and for 64 fresh batches of 32 sequences (`ys.draw` with a generator of its own, seed 31111 [disclosed choice], same flags): before **every** call copy the saved weights into the parameters and load a fresh `copy.deepcopy` of the saved optimizer state (`load_state_dict` uses the loaded momentum and Adam tensors as they are, so the call updates them in place), then set the call's rates (`bso.muon_set_lr`, k+1, K 600); take that one call, record d^b, split it by `bso.muon_split`. After the 64th fresh batch, repeat the pool-batch call in the same way.
3. On F (2048 sequences, seed 31002; float64, TF32 off; `tb_split.seq_losses`): per sequence, z_bs = loss(θ + d^b) − loss(θ + d_μ^b). Print Δ̂(k) = mean of z over the 64 fresh batches and F, its two-term SE (`theory/THEORY.md` §8(b): batches and sequences), the share of batches with a positive F mean, and the pool batch's value. Also the fresh-batch means of dec(d) and dec(d_μ).
Code checks (a failure is a code fault; nothing is read): θ_150, θ_151, θ_500, θ_501 of the replay equal the saved replay tensors bit for bit (`$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay`, results.json md5 8e64ebbcf47c9873323653e925ee56e5); the restored-state call on the pool batch gives θ_{k+1} bit for bit, both before the first fresh batch and again after the 64th (the second shows that the state did not drift over the fresh batches); the pool batch's mean of z equals DF70's dec(d_μ) − dec(d) (2.816835e-2 and 5.364861e-4) to 1e-8 absolute; d_μ + d_a = d to 1e-6 relative.
Keys: `auxs1_k150`, `auxs1_frac_k150`, `auxs1_k500`, `auxs1_frac_k500`.

## Predictions (fact-based from DF70, not theory)
Theory gives no sign or size for Δ.
PREDICT: tbu6_ce | auxs1_k150 | 0.003 0.06 | Tb.u6 test
PREDICT: tbu6_ce | auxs1_frac_k150 | 0.7 1.0 | Tb.u6 test
PREDICT: tbu6_ce | auxs1_k500 | -0.001 0.003 | Tb.u6 test

## Reading rule, per state; state 150 decides
- **Up** (Δ̂ ≥ 2 SE): item 1's sign holds for the batch population at this state. Batch noise is ruled out as the cause of the mean's sign; it is called the sign of a typical batch only if the share of batches with a positive F mean is above 0.5. The difference stays recorded under R8's end-loss part.
- **Down** (Δ̂ ≤ −2 SE): item 1's sign belongs to the pool batch. DF70 gets a scope note (one batch, not the step rule's sign); before Tb.u1's outcome is used for a design, the line s ↦ E_b L(θ + d_μ^b + s·d_a^b) is read on fresh batches.
- **Indeterminate** (anything else): recorded with the numbers; item 1 is stated for the pool batch only. No further run.
Labels: 1 seed, 2 states, one step, preliminary; F is a stand-in for the full-data loss; nothing about training.

## What follows for designs
Our step's scale stays the theory's one-step scale (Theorem 2.4; the cap at the edge of R). A rate tuned over training on a reference optimizer is not a target for it, and Muon's 0.16 is not carried into any design. One measured case where one-step line optima did worse over training is SOAP's (F17, `knowledge/INDEX.md` L31; 2 admissible seeds, oracle, preliminary, its reading of the cause open); it is not a Muon reading and is not transferred.

## Revive triggers for the end-loss difference
Recorded, not explained, inside R8's end-loss part (requested). It is taken up again when any of these holds:
- (T1) Tb's final reading on a loss is outcome (a) (after the k = 300 state and the MSE full run); CE is (c), provisional;
- (T2) a design contract sets two coupled rates for different parameter groups (this includes Tb.u1's outcome A leading to a two-scale design);
- (T3) per-problem Muon tuning on BENCH2 shows the same lr_M × aux interaction on another problem;
- (T4) per-problem Muon tuning on BENCH2 shows the aux rate, rather than lr_M, setting the end loss on another problem (R8's own question);
- (T5) state 150 reads Indeterminate here and a design contract, or Tb.u1's outcome as used by one, relies on item 1's sign: the estimator cause is then still open and is read again with more fresh batches.

## Run and cost
`tbu6_ce`: new `bench/tb_u6.py` with wrapper `bench/run_tbu6.sh`; login GPU, lane 0, about 5 minutes, ≥ 4096 MiB. Replay ≈ 3.1e11 flops (DF70); 65 batches and two F passes each at two states ≈ 2.6e12 (estimate). No allocation.

## Done means
The run prints the code checks, the keys and the reading per state; the result is scored against the predictions and submitted as a fact. Tb.u6 then closes with the reading and T1–T5.

## Lookups
Theory relied on: Theorem 2.4, the Corollary of Proposition 5.10, §8(b), §9. Facts: MF3, DF70; F17. Assets reused: the Tb CE replay tensors, `tb_split`'s F set and per-sequence loss. Tried before: Tb, Tb.u1, Tb.u4. Movement: third reading of R8 (Tb, Tb.u4, this); the new part is the batch-population test, which none of them runs.
