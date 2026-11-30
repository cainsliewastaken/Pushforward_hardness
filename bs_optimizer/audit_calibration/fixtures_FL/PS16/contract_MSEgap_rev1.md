# Proposal OH1v4-MSE-gain-gap (rev 1): why the derived pooled gain ends ~2.7× worse than the fixed gain on MSE (active admin am2 as proposer, 2026-11-30)
**Why question:** why does OH1 v4's time-averaged pooled gain (gain=ppool, theory/MEMORY_GAIN.md §7, Theorem 5) end at 11.35 / 10.63 × floor against 3.99 / 3.93 for gain=const (g = 0.1) on MSE (seeds 5, 6; $SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt L4, L94, L184, L199), when on CE the same arms tie (paired +0.0043, SE 0.016, 3 seeds)?
Status: rev 1, for the four audits. Analysis of logged quantities only; zero new GPU unless part (b) below stays open, and then only the already-signed RUN line oh1v4mse_a3_s5.

## RULINGS touched (BEST_STEP)
- L191 (§8): "Anything about more than one step or about the final loss" is not proved. Obeyed: the end-loss gap is explained fact-based, never called a theory result.
- L23 (§1): "No distributional form ... No per-mode trust levels." Obeyed: moments only; no per-direction gain is proposed here (a heterogeneity-aware gain is an OWNER QUESTION for a later design, not this task).
- L21 (§1): no partial sum is a result. Obeyed: ppool is MEMORY_GAIN's m = 1, per-tensor truncation, a stand-in for DESIGN M3's per-direction gain, not BEST_STEP Theorem 12's per-kernel-mode χ_k (MEMORY_GAIN header A1).
- L9/L19: the cap is the edge of R (estimated at 0.999·ρ̂₃₂, labelled cap-set). No step is read as inside R; logged class L/U is kept.

## Decision (R-H00)
- **Next decision:** (1) whether OH1 v5 (rev 2.2, signed) may build its MSE leg on the derived pooled gain, or must wait for a heterogeneity-aware gain; (2) whether the signed MSE RUN lines oh1v4mse_a1_s7 and oh1v4mse_a2_s7 still run; (3) whether oh1v4mse_a3_s5 (signed) runs now.
- **Diagnosis under test** (theory master, OH1v4MSE_theory.md L163–179, "THEORY ALREADY DECIDES", commit d3af74a): cause = the object. The per-tensor common gain (0.31–0.35 late on MSE) over-gains the many directions whose shadow χ̂ is ≈ 0; Theorem 5's excess is tr S·Var_S(χ); and the extra noise in u shrinks O4's η* (late η 0.013 arm 1 vs 0.045 arm 2, L138). On CE the pool falls to ≈ 0.1 ≈ const (late g_ew 0.095 / 0.120 / 0.095, bso_OH1_v4_ce/summary_v4.txt L67, L157, L247), hence the tie.
- **Precision:** which of causes (i)–(iv) carries the gap, by sign and by a factor of 2 in its per-step size; no tighter number changes decisions (1)–(3).
- **Effort: small.** One read-only script over four logged JSONs (per-step fields `gain.<tensor>` GF_PP incl. chi_q05/q50/q95, chi_f0/f1, nu2, sig2, g; `eta_star`, `eta`, `bind32`, `Lb`; held-out `hl`), CPU on the login node, seconds.
- **Stop condition:** the table of (a)–(d) below with each cause marked supported / refuted / open, and the three decisions answered.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.** Decided (cited, not re-asked): the object is a truncation's stand-in; Lemma 0(ii) and Theorem 5 give the per-step excess S(ĝ − χ)² and tr S·Var_S(χ); the drift condition fails on MSE (ε-bounds met 0% of tensor-steps vs CE 100%); κ̂_u 3.15–3.31 rules out heavy tails; O4's η* falls when u carries noise (OH1v4MSE_theory.md L164–171). Not decided: whether these account for the multi-step gap (§8), and the true per-direction χ (the shadow is Theorem 1's single-reading estimator, biased upward in w). Theory admin's prediction: in its note.
- **R-H0b, knowledge: PARTLY_MEASURED.** RUNS.md rows 383–390 (T6, smoke, 4 arms); SCORED lines OH1v4MSE_theory.md L114–131 (all four arms missed); F5 (FACTS L106; pooled stand-in, 1 seed, MSE rate 0.01: 0.077–0.681, CE 0.046–0.224). The per-step split by cause is not in any fact.
- **R-H0c, closed: NOT_DONE_BEFORE.** OH1-r3's pi1 miss (ON_HOLD OH1; MEMORY_GAIN Prop. 2) was a different estimator; nothing in closed/ treats ppool on MSE.
- **So the task is:** a computation from logged fields of what theory gives per step, plus a fact-based check of the multi-step account.

## Method (logs first; each cause with the quantity that decides it)
- (a) **Where the arms separate, and the cap.** Held-out end/floor per arm (hl): equal to ±5% through k = 50 at both seeds, then arm 1 / arm 2 = 1.24 / 1.66 at k = 70, 1.90 / 2.68 at k = 100. In k ≤ 100 the cap binds on 91/99 and 90/99 steps (s5), 93/99 and 77/99 (s6), so both arms' steps there are cap-set: the separation is in the direction u, not in η*. Cause (iii), cap interaction: supported only if bind counts or class L counts (34 vs 32 at s5) differ enough to explain the k 50–100 per-step decrease gap; computed per step from Lb and bind32.
- (b) **Over-gain, cause (i).** Per tensor and phase: Σν²-weighted (g − χ̂_q)² from the logged quantiles and chi_f0/f1 (a bracket, not a value: quantiles only; the shadow is single-reading), against the same for g = 0.1. Supported if arm 1's bracketed excess exceeds arm 2's by ≥ 2× in k 50–300 on the tensors carrying most Σν². If the bracket is too wide to decide, run oh1v4mse_a3_s5 (gain=pool per step, signed): a second common gain at about the same level, so a similar gap supports pooling, not time averaging.
- (c) **Noise scale, cause (ii).** Per phase: logged v_pool, N̂_eff and clip bias ½√(v_pool/T) (summary L32: 0.5755 at k ≤ 100, s5) against the gap between g and its target; supported if the clip floor alone lifts g by ≥ half of (g − 0.1).
- (d) **Bug, cause (iv).** Trace `bench/oh1.py` (md5 e45a02ca…) L300–349 `ppool_gain` and L470–489 (gain computed before step t's readings enter; ν = gp − prior; noise from xsep per-sequence spread) against MEMORY_GAIN §7 item 1 and Theorem 3's b_T; plus the CE runs, same code, gain fell to ≈ 0.1 as predicted. Refuted if each line matches.
- **Labels:** 2 seeds, 1 bench, MSE preliminary; shadow χ̂ is a stand-in; every bracket is stated with its width.

## Predictions (proposer; theory admin's in its note)
- (a): separation starts k 50–70 at both seeds (80%); cap interaction refuted as the main cause (75%).
- (b): over-gain supported, arm 1's bracketed excess ≥ 3× arm 2's at k 100–300 on q, k, emb (65%); bracket too wide to decide (25%).
- (c): clip floor explains < half of g − 0.1 at k > 300 (70%; summary L90 floor 0.115 vs g 0.41).
- (d): no bug (85%).

## Recommendations (for the coordinator; each needs the four signatures on this contract)
- **Drop oh1v4mse_a1_s7 and a2_s7:** the two seeds agree in sign and size (+7.36, +6.69; paired SE 0.34); a third seed changes none of decisions (1)–(3) (R-H00; charter §3 seeds).
- **OH1 v5:** must not build its MSE leg on the derived pooled gain until (b) is settled (R-H7); its CE leg is unaffected.

## Cost
- Analysis: CPU seconds on login05; no GPU. Conditional: oh1v4mse_a3_s5, 600 steps × 1073.6 F × 1.51e8 ≈ 9.7e13 flops, ≈ 31 min at 3.09 s/step (T6, L116), one lane via runq with its existing GATE; needs a node with the owner's yes.

## Lookups
- Theory: MEMORY_GAIN (A1, Lemma 0(ii), Theorems 3, 5, Prop. 6, §7); ESTIMATORS E1, E4; DESIGN M3, O4; BEST_STEP §8 L191. New mathematics: none.
- Facts and logs: F5 (preliminary); RUNS.md 360–390; summary_v4.txt (MSE, CE); T6 logs bso_OH1_v4_mse_T6/ (k = 100: const 26.8, ppool 50.8, pool 52.8 × floor).
- Tried before: OH1-r3 pi1 (closed to further runs); OH1 v4 CE tie. Different: ppool on MSE, logs already in hand.
- Movement history: OH1v4, OH1v4_MSE (STATUS.json); new item. Stuck loop: no.
