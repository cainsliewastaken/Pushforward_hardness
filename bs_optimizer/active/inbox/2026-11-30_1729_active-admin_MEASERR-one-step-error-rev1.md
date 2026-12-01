# MEASERR rev 1: one rule for the error of a one-step measurement and when a comparison is decided (theory task)
AUTHOR: active_admin:am3-proposer (fork). RULES_AT: 1708912 HEAD: cd9cfbc FRAME_DIFF: read (CHARTER appendix 2026-11-30 additions; SWARM_SETUP §0c; none touch BEST_STEP or the rubric rows).
**Why question.** Why did D1, D3 and D6 each need 3–6 theory rounds on their count rules? Each contract wrote its own error and decision rule, and each rule used a first-order or sampling form outside its hypotheses. MEASERR proves one rule, once, in theory/ESTIMATORS.md, and every one-step measurement contract cites it.
**Restatement.** Goal: the highest accuracy per flop the theory allows, no bar (charter §1). This is a theory tool (charter §8 "new application of the theory") serving stage-3/4 measurements and DERIV's S5 validation. Reference objects: the one-step decrease ΔL_F on a scoring set F, a stand-in for the full-data loss (BEST_STEP Thm 10.4's setting), and the batch reading's moments (BEST_STEP Thm 11).

## Decision (R-H00)
- **Next decision this changes:** the error and decision rule that D1, D3 and D6 (and every later one-step measurement contract) cite instead of their own, which ends the per-contract rule rounds. Precision: the rule must be correct (hypotheses stated, marks right) for paired contrasts at the factor-2 and 1–5% thresholds those contracts read. Effort: medium (one derivation note of 5 stages, plus one numerical check of the crossed-variance identity on logged data, CPU seconds).
- **Stop condition:** stages (a)–(e) merged into ESTIMATORS.md as a new section E12, each with its mark; D1, D3 and D6 cite E12 in a WORDING revision, with any mismatch between their current rule and E12 listed.

## Statement to prove (theory master derives; marks expected)
(a) **Paired contrasts on an independent scoring set.** For a threshold test "N/Dn vs c", decide on the linear contrast Z_i = N_i − c·Dn_i over F's sequences (paired, same sequences), and for a ratio of two readings X/Y vs c on the contrast V = X − c·Y. SE is over the unit that was sampled independently (sequences of F, or batches). The ratio's delta-method SE is a readout only. Mark: [exact for the contrast's mean and variance; truncation: none] given F independent of every quantity selected on it.
(b) **Crossed designs.** When B batches (or arms) are each scored on one common F, Var(mean Z) = Var_i(batch means)/B + Var_s(sequence means over batches)/|F| − (interaction term)/(B·|F|). The first two terms bound it from above when the interaction is non-negative; state when that holds. Mark: [exact, variance decomposition of a two-way design].
(c) **Estimated step sizes.** For Z(η̂) with η̂ estimated on a set independent of F: first-order propagation is valid when r = SE_η/|η̂| ≤ 0.32 (from a ±10% η precision; r² ≤ 0.1) and |N'| ≫ ½|N''|SE_η. Otherwise use the band rule: score at η̂ and η̂ ± 2SE_η, and count a side only if all three points clear it. The rule bounds the band's extremes only where ΔL_F has no interior extremum on the band; the "below" side also requires s_A outside the band, or Z(s_A) clearing it. A band point beyond the cap is clipped to the capped step (cap-set, may have left R; BEST_STEP L19, CHARTER L390). Mark: [exact under the stated monotone/concave hypothesis; open otherwise].
(d) **Order of tests.** First resolvability (the denominator is resolved: |Dn| ≥ 2 SE and ≥ a stated floor, or the reference reading is resolved), then the side test. Anything not decided is "indeterminate", and indeterminate is a stated outcome of every branch rule. Mark: [definition].
(e) **What "2 SE" is.** A per-state, per-comparison convention; no family-wise error claim. With fewer than ~10 independent units (e.g. 4 quarters, 3 dof) the SE is itself uncertain by a stated factor. A normal-quantile reading of 2 SE is a labelled convention, never a theory result (BEST_STEP L23); an OWNER QUESTION only if a decision depends on calling it a probability. Mark: [convention, labelled].
- No §8 claim (L191): every statement is about one step at a fixed state.

## Who and adoption
- The theory master (tm5 after its calibration; tm4 until the handover) derives and merges E12. The proposer only writes the task, and the active master consolidates.
- After the merge, D1 (rev 2.3), D3 (rev 3.4) and D6 (rev 4.6) each cite E12 in a WORDING revision where their rule is already equivalent; a non-equivalent rule is listed as STRUCTURAL for that contract's next round.

## Needed? (R-H0)
- R-H0a, theory: PARTLY_ANSWERED. BEST_STEP Thm 11 gives the batch reading's moments; ESTIMATORS E1 the one-batch noise; E11 the inexact-reference bias. No statement in theory/ covers contrasts on a scoring set, crossed designs, η-propagation limits or the indeterminate rule.
- R-H0b, knowledge: NOT_MEASURED as a fact. The rules exist only inside contracts and notes (Lookups).
- R-H0c, closed: NOT_DONE_BEFORE. No closed or on-hold item.
- So the task is: a derivation of what the theory's statistics give for one-step contrasts, collecting rules already re-derived piecemeal.

## Lookups (failure cases the statement must cover; notes in active/gates/notes/)
- Delta-method ratio SE outside its range at edge states: D3_theory.md L115, L134 (rev 3, S1); D1_theory.md L120 (rev 2 miss).
- First-order η propagation with the slope near 0: D3_theory.md L233 (C1, rev 3.1).
- Wrong range rule t₂ > t₁: D3_theory.md L255 (rev 3.2 S2); D1_theory.md L133.
- Three-point band where the no-interior-extremum hypothesis fails: D1_theory.md L183–184 (S3; same gap in D3 rev 3.3).
- Ratio test via a delta SE from 4 quarters (3 dof): D1_theory.md L186 (S4).
- Point estimate read against 1–5% thresholds: D6_theory.md L388 (S7).
- Common F omitted from a batch SE: D6_theory.md L438 (S8).
- Theory relied on: BEST_STEP Thm 10.4, 11, L19, L23, L191; ESTIMATORS E1, E7, E10, E11. New mathematics: E12 (this task).
- Movement history: new item. Stuck loop: no.

## Cost
- Agent effort only. One CPU check, login node, seconds: the crossed decomposition (b) on per-sequence losses from a logged smoke, if one exists (D6 or D3 smoke logs); else a synthetic table. No GPU.

## Labels
- E12's statements are about the measurement, not about the theory's objects. Every number a contract reads with E12 keeps its own labels (seeds, states, stand-ins).
