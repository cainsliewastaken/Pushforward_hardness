# RUN.u4: why published Muon's 600-step end loss depends on its auxiliary Adam rate, with lr_M (MF3)

Drafted by the theory expert's dispatcher fork (job 20261214-045936_RUN.u4_draft_9728). Opened by difference 1 of `bs_optimizer/records/facts/bs_optimizer/knowledge/inbox/2026-12-14_0355_theory_Tb.u4.md.json` (fact DF76). Decided from saved output: no run, no code. Revised after the audits of md5 6503f05b (job 20261214-051731_RUN.u4_revise_6977). Muon is a reference point; no ranking. HEAD 2803907.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

## Decision (R-H00)
Next decision: whether this task opens a test now, or R8's end-loss part and R11 stay where Tb.u4 put them (requested, triggers T1–T3).
Precision: yes or no on each trigger, from existing records; no new number is measured.
Effort: small (lookup and arithmetic on MF3's cells).
Result: **no new test.** This task repeats R8 and R11, which Tb.u4 already holds. It closes as decided, without an explanation.

## Needed? (R-H0a–c)
R-H0a theory: partly. The aux rate's one-step dependence is an identity (bs_optimizer/theory/THEORY.md:682). The 600-step end loss is not covered (bs_optimizer/theory/THEORY.md:688, bs_optimizer/theory/THEORY.md:884).
R-H0b knowledge: partly. The end losses against both rates are measured (bs_optimizer/knowledge/facts/MF3.md:11, bs_optimizer/knowledge/facts/MF3.md:14). The cause is recorded open (bs_optimizer/knowledge/facts/DF76.md:19). The one-step parts at the tuned pair are measured on both losses (CE bs_optimizer/knowledge/facts/DF70.md:10; MSE bs_optimizer/knowledge/facts/DF71.md:13).
R-H0c closed: not_tried. No closed direction asks it; Tb.u4 is a deferral, not a closure.

## The premise (R-H0p): "the aux rate matters far more than lr_M" depends on where the grid sits
R8 was written on MF1, whose aux values all lay below the rate later tuned. At factor 2 from the settled pair, MF3's own cells give (end/floor minus the pair; paired, 3 seeds; MF3.md L11, L12, L14, L15):

| change from the pair | CE (lr_M 0.04, aux 0.16) | MSE (lr_M 0.04, aux 0.08) |
|---|---|---|
| aux × 0.5 | +0.0254 (se 0.0019) | +1.3953 (se 0.0397) |
| aux × 2 | +0.0092 (se 0.0011) | +5.9480 (se 0.2682) |
| lr_M × 0.5 | +0.0029 (se 0.0024) | +0.1182 (se 0.0992) |
| lr_M × 2 | +0.0931 (se 0.0023) | +4.1501 (se 1.7372) |

Downward the aux rate costs about 9 (CE) and 12 (MSE) times what lr_M costs (loose ratios: both lr_M × 0.5 entries are only about 1.2 paired SE). Upward lr_M costs about 10 times what aux costs on CE, and on MSE the two are of the same size. So the sentence holds below the tuned pair and not above it on CE. A future task states the side it asks about.

## The interaction (R11), by arithmetic on MF3's per-seed cells (no run)
I = [end(lr_M 0.04, a₁) − end(lr_M 0.04, a₀)] − [end(lr_M 0.02, a₁) − end(lr_M 0.02, a₀)], a₀ the tuned aux rate, seeds 5, 6, 7:
- CE (a₀ = 0.16). a₁ = 2a₀ (0.32): I = −0.0241, −0.0214, −0.0154; mean −0.0203 (se 0.0026). a₁ = a₀/2 (0.08): I = +0.0190, +0.0078, +0.0136; mean +0.0135 (se 0.0032).
- MSE (a₀ = 0.08). a₁ = 2a₀ (0.16): I = +5.95, +5.35, +5.65; mean +5.65 (se 0.17). a₁ = a₀/2 (0.04): I = +0.496, +0.638, +0.632; mean +0.589 (se 0.047).

By side. At aux × 2 the two losses have opposite signs: doubling the aux rate costs less at the larger lr_M on CE (I < 0) and more on MSE (I > 0). At aux × 0.5 both are positive: halving it costs more at the larger lr_M on both losses. So on CE the interaction changes sign between the two sides. All four means are at least 4 paired SE from 0. R11 names the MSE case at aux × 2 only. These are measured differences, not a cause.

## What is known about the parts, and why none of it reaches the end loss
1. **[inspection]** Muon's group is q, k, v, o, w1, w2 of both blocks; the aux Adam group is emb, pos, c1, c2, head, hb (`bench/bso.py` L533–L539). This is R8's "which parameters".
2. **[exact / order 1]** At one state the aux rate acts along θ + d_μ + s·d_a, and the only term coupling the two rates is c_μa (THEORY Proposition 5.12c).
3. **[fact, 1 seed, preliminary]** At the tuned pair, states 150 and 500, the two parts' one-step decreases are not additive on either loss (DF70, DF71).
4. **Not covered.** A different rate gives different states from step 1 on, and no statement of the theory reaches the end loss (`../best_step/BEST_STEP.md` §8). A one-step reading at the tuned pair's states cannot decide either question, so none is proposed.

## Triggers at HEAD 2803907 (from `theory/inbox/Tb.u4.md`)
- (T1) Tb's final reading on a loss is outcome (a): **not met.** MSE is final at (c) (DF71). CE is (c), provisional (DF70): its k = 300 run `tb_ce_k300` ended exit=3 before running (stale repro log, `$SCRATCH/hn_logs/node/tb_ce_k300.log`), so CE is still open and belongs to Tb.
- (T2) a design contract sets two coupled rates for different parameter groups: **not met.** Tb.u1, the route Tb.u4 names, has no run output.
- (T3) per-problem Muon tuning on BENCH2 shows the same lr_M × aux interaction: **not met.** No per-problem Muon tuning on BENCH2 has run (`STATUS.json`, BENCH2 stage: no RUN lines for it).

## Reading rule
No design takes a rate from Muon: a design reads its scale at each state from the line optimum (Theorem 2.4) under the edge of R, and no decision reads why Muon's tuned aux rate sits where it does. R8's end-loss part and R11 stay **requested** (not answered), with T1–T3 unchanged. RUN.u4 adds no trigger.

## Done means
This note is signed; RUN.u4 closes from the saved output as a repeat of R8 and R11. No theory statement changes. For knowledge: the premise table; the interaction on both sides, each sign with its side (aux × 2: CE −0.0203, MSE +5.65; aux × 0.5: CE +0.0135, MSE +0.589); and `knowledge/muon/SUMMARY.md` L9 ("matters far more than lr_M") to carry the side it holds on.

## Lookups
Theory relied on: Theorem 2.4; Proposition 5.12c. Facts: MF1, MF3, DF70, DF71, DF76. Saved output: the cells of MF3 (`$SCRATCH/hn_logs/bso_P6_muon/{auxgrid,lrgrid,settle}_{ce,mse}/`, as copied in MF3.md; commits: auxgrid_ce 4380677, auxgrid_mse d6bd4f7, lrgrid d5afca4, settle 5de925d). Tried before: P6, Tb, Tb.u4. Movement: a repeat of a deferred request; no new attempt is made.
