# Tb.u6: why the auxiliary rate that is best over training is not the one-step best (MF3 against DF70)

Drafted by the theory expert (job 20261214-033139_Tb.u6_draft_986a). Opened by `bs_optimizer/records/facts/tb_ce.json`, difference 3. Derivation and lookup only: no run, no code. Unaudited. Sibling of Tb.u4 (same record, difference 5), which this note relies on.
HEAD: c543bcc.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)
Muon is a reference point measured to understand a scale effect; no ranking.

## Restatement
Goal: the highest accuracy per flop, no bar. On CE the tuned auxiliary rate 0.16 gives the lowest 600-step end loss (MF3), while the aux part's line optimum at states 150 and 500 is at 0.36 and 0.72 of the step taken (DF70). This task asks what of that difference one-step theory can explain, and whether anything is left to test that no open task already tests.

## Decision (R-H00)
Next decision: whether a new test of this difference is opened now, or it stays with R8's end-loss part (requested, Tb.u4's triggers T1–T3) and with the open P6_aux WHY (Tb, `tb_ce_k300`).
Precision: yes or no, from existing records; one sign is read (the loss with the aux part at s = 1 against s = 0), no magnitude.
Effort: small (this note).
Result: **no new test.** It stays where it is (rule below).

## Needed? (R-H0a–c)
R-H0a theory: partly. Theory gives the one-step scale along a direction (Theorem 2.4, `theory/THEORY.md` L157–L159) and nothing about more than one step or the final loss (`theory/THEORY.md` L848; `../best_step/BEST_STEP.md` L191).
R-H0b knowledge: partly. MF3 has the end losses against the rate (`knowledge/facts/MF3.md` L1, 3 seeds). DF70 has the one-step parts at states 150 and 500 (`knowledge/facts/DF70.md` L10–L12, 1 seed). No fact links a one-step reading to the end loss at any rate.
R-H0c closed: not_tried. No closed direction asks this.
Open elsewhere: the P6_aux WHY-OPEN stays with Tb until k = 300 (`knowledge/facts/DF70.md` L30); Tb.u1 reads why s = 1 passes the line optimum; Tb.u4 holds R8's end-loss part with revive triggers (`theory/inbox/Tb.u4.md` L37–L42).

## The premise (R-H0p): two different objects
- The one-step reading is a multiplier s on the call's auxiliary rate at one state, one batch, after the linear decay. MF3's 0.16 is the initial rate of a 600-step run. A different rate gives different states from step 1 on.
- The theory states no relation between the two (L848). So the difference contradicts no statement, and no one-step statement predicts agreement.

## Per-step causes, in the CHARTER's order (L409)
1. **Readout: was the wrong line read?** s_line(d_a) is read along d_a from θ, without the Muon part. The aux rate's one-step dependence with the Muon part taken is s ↦ L(θ + d_μ + s·d_a) [exact: d_a is linear in the call's aux rate at a fixed state; `theory/inbox/Tb.u4.md` L30]. DF70 has that line at s = 0 and s = 1: dec(d) − dec(d_μ) = −2.817e-2 at state 150 and −5.366e-4 at state 500 (arithmetic of the point values). So on F the loss at s = 1 is above the loss at s = 0. **[truncation: the line unimodal on [0, 1] and beyond]** its minimum is then below s = 1. At state 150 the reading is large against the recorded spread of dec(d) (sd 0.0019); no SE of the difference itself is recorded, and at state 500 it is not shown resolved. So reading d_a alone does not produce the difference at state 150. The multiplier's value is not needed for this decision; Tb.u1's output gives it at order 1 (Tb.u4 item 2).
2. **Estimator: batch noise.** One batch per state. For batch steps against their mean direction the common line scale is s_b = c_u/(1+V) ≤ c_u [exact for Φ₁; R dropped] (`theory/THEORY.md` L512–L515). It gives no reason for a population of batches to want a larger scale than the mean step. Whether these two batches are typical is not measured.
3. **Cap.** None of the line optima is cap-set and s = 1 is inside 0.999·ρ̂₃₂ (`knowledge/facts/DF70.md` L19; ρ̂ is a root-test estimate).
4. **Code.** Replay 0.0 and d_μ + d_a = d (Tb's scoring of tb_ce); no code cause is in sight. Tb.u1's checks test the split again.
5. **Target.** The one-step object is the loss after this step; the tuned rate's object is the loss after 600 steps. The theory has only the first (L848). This note does not diagnose a path effect: the step-level causes of the P6_aux WHY are still being tested (k = 300, Tb.u1).

## What follows for designs
Our step's scale stays the theory's one-step scale (Theorem 2.4; the cap at the edge of R). A rate tuned over training on a reference optimizer is not a target for it, and Muon's 0.16 is not carried into any design. One measured case where one-step line optima did worse over training is SOAP's (F17, `knowledge/INDEX.md` L31; 3 seeds, oracle, preliminary); it is not a Muon reading and is not transferred.

## Reading rule and revive
The difference stays **recorded, not explained**, inside R8's end-loss part (requested). It is taken up again when any of these holds:
- Tb.u4's T1, T2 or T3 (`theory/inbox/Tb.u4.md` L39–L41);
- (T4) Tb.u1's output shows s*_{a|μ} ≥ 1 at state 150 on CE. That would contradict item 1 at order 1; the all-order line s ↦ L(θ + d_μ + s·d_a) is then measured (one login-GPU diagnostic) before anything is said about the premise.

## Done means
This note is signed; Tb.u6 closes as a deferral with T1–T4. No run.

## Lookups
Theory relied on: Theorem 2.4, the Corollary of Proposition 5.10, §9. Facts: MF3, DF70; F17. Tried before: Tb, Tb.u1, Tb.u4 (draft). Movement: third reading of R8 (Tb, Tb.u4, this); recorded as a deferral, no new attempt.
