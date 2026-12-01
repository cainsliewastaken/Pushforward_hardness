# MEASERR rev 1.1: one rule for the error of a one-step measurement and when a comparison is decided (theory task)
AUTHOR: active_admin:am3-proposer (fork). RULES_AT: 1708912 HEAD: eaeae91 FRAME_DIFF: read (no change touching BEST_STEP or the rubric rows). Supersedes rev 1 (cd731796). Coordinator ruling (COORD term 2): MEASERR is the single home of the count rule.
**Why question.** Why did D1, D3, D6 and DERIV each need 3–8 theory rounds on their count rules? Each wrote its own error and decision rule, using first-order or sampling forms outside their hypotheses. MEASERR proves one rule once, as ESTIMATORS E12, and every one-step measurement contract cites it by section.
**Restatement.** Goal: the highest accuracy per flop the theory allows, no bar (charter §1). A theory tool (charter §8) serving stage-3/4 measurements and DERIV S5. Objects: the one-step decrease ΔL_F on a scoring set F, a stand-in for the full-data loss (BEST_STEP Thm 10.4); F's sequences are iid draws from the data distribution [truncation: n → ∞, as E1's c_B label]; the batch reading's moments (Thm 11).

## Decision (R-H00)
- **Next decision:** the error and decision rule that D1, D3, D6 (and every later one-step contract) cite instead of their own. Precision: correct, with hypotheses stated and marks right, for paired contrasts at the factor-2 and 1–5% thresholds those contracts read. Effort: medium (5 stages plus a CPU check; justified, not "small").
- **Stop:** (a)–(e) merged as ESTIMATORS E12, each with its mark; D1, D3, D6 cite E12 by section; a citing contract whose rule is not equivalent gets a STRUCTURAL round.

## Statement to prove (theory master derives; marks expected)
(a) **Paired contrasts.** R is the ratio of means over F; the contrast decides it only when mean Dn > 0. Threshold N/Dn vs c → paired Z_i = N_i − c·Dn_i over F; a ratio X/Y vs c → V = X − c·Y. SE over the independently sampled unit. For a contrast of two quantities sampled on the same units (quarters, sequences), form it per unit, V_u = c₁,u − k·c₂,u, and take SE = sd_u/√n_u with n_u − 1 dof; never √(SE₁² + k²SE₂²), which assumes zero covariance. The ratio's delta SE is a readout only. [exact; F independent of everything selected on it]
(b) **Crossed designs** (B batches × one common F; model z_is = μ + a_i + b_s + e_is, batches drawn independently of F; exchangeable batches and sequences): Var(z̄) = σ_a²/B + σ_b²/|F| + σ_e²/(B|F|). The empirical variances of batch means and of sequence means each contain a σ_e² share, so the two-term SE² = Var_i(batch means)/B + Var_s(sequence means)/|F| is conservative in expectation by exactly σ_e²/(B|F|) (always ≥ 0), and unbiased with the MS_e/(B|F|) correction. [exact, moment identity, no law]
(c) **Estimated step sizes; the band rule always applies.** η̂ from a set independent of F; a = η̂ − 2SE_η, b = η̂, c = η̂ + 2SE_η.
- Two separate limits: η̂'s own first-order SE is valid for r = SE_η/|η̂| ≤ r_max, with r_max = √(the citing contract's η precision) (r² ≤ precision; ±10% → 0.32), a contract parameter, not a fixed number. Propagation of SE_η through N fails where SE_η ≳ 2|N'/N''|; no contract uses propagated SE for a decision.
- **Above:** count "above" only if Z(a), Z(b), Z(c) all clear +2 SE. [exact under concavity or monotonicity on the band: the min is at an endpoint]
- **Below:** count "below" only if Z(a), Z(b), Z(c), 2Z(b) − Z(a) and 2Z(b) − Z(c) all clear −2 SE. [exact under concavity on the band; the endpoints cover the monotone case] At the cap, with clipped spacing, use the spacing weights of the five-point form.
- **Cap kink:** a band straddling the kink of min(η̂, ρ̂) is indeterminate unless both sides are scored on the real loss; clipped points are cap-set, may have left R (BEST_STEP L19; CHARTER L390).
- Second-order bias ½N''SE_η² has a known sign; it is printed and is not a decision term.
- Verifier: theory/inbox/2026-11-30_1733_MEASERR_tent_check.py (copy of tm4's tent.py, md5 b5e6e706). Independent re-derivation by the next theory master (tm5).
(d) **Order of tests.** Resolvability first: mean Dn > 0, ≥ 2 SE, and ≥ a floor (default KG1's ~1e-4 nat, soap/FACTS.md KG1; a contract parameter). Then the side test. Otherwise "indeterminate", a stated outcome of every branch. Statistics taken as a minimum over units (e.g. D6's min over 64 batches) are decided as counts of units, or are out of E12's scope. [definition]
(e) **"2 SE":** a per-state, per-comparison convention; no family-wise claim. With few independent units the SE is itself uncertain by a stated factor (3 dof: about ×1.7 at the 90% level, labelled convention). A normal-quantile reading is a labelled convention, never a theory result (BEST_STEP L23); an OWNER QUESTION only if a decision depends on calling it a probability. [convention]
**Scope:** one step at a fixed state; no §8 L191 claim. End-loss SEs (F1c paired, 2 dof) are outside E12.

## Who and adoption
- The theory master (tm5 after calibration; tm4 until then) derives and merges E12. The proposer only writes the task; the active master consolidates.
- D3, D1 and D6 cite E12 by section. The theory master, not the proposer, judges each one's equivalence and records it in that task's CARRIED line. The rule is implemented once as a shared bench module imported by D3 and D1, audited once by the code auditor.
- After the merge, relabels by the knowledge admin: F18/F19/F20 comparisons "not decided under E12" until an SE over F exists; F8/F11/F12 "readout only".

## Needed? (R-H0)
- R-H0a, theory: PARTLY_ANSWERED. Thm 11 (batch-reading moments), E1, E4, E11.4 exist; contrasts on F, crossed designs, the band rule and the indeterminate order are not in theory/.
- R-H0b, knowledge: NOT_MEASURED as a fact. Existing practice to align with: P7 rev 5/5.1's paired bootstrap (P7_theory.md L392); OH1v5's per-seed block SE (OH1v5_closed.md L129–130); KG1's floor.
- R-H0c, closed: NOT_DONE_BEFORE. Related lesson: C9 / ACCOUNTS (7), where a self-consistency spread was read as an error bound.
- So the task is: a derivation collecting rules re-derived piecemeal.

## Lookups (failure cases; notes in active/gates/notes/)
- Delta ratio SE at edge states: D3_theory.md L115, L134; D1_theory.md L120. Ratio test from 4 quarters (3 dof): D1_theory.md L186. Separate SEs combined as √(SE₁² + k²SE₂²) on shared units: D1 rev 2.3 S6 (D1_theory.md L208–285).
- First-order η propagation, slope near 0: D3_theory.md L233. Wrong t₂ > t₁ rule: D3_theory.md L255; D1_theory.md L133.
- Three-point band where no interior extremum fails; the s_A clause fails: D1_theory.md L183–184; D3 rev 3.4.
- Second-order bias of known sign: D3 rev 3.2 (D3_theory.md L240–290).
- Point estimate against 1–5% thresholds: D6_theory.md L388. Common F omitted: D6_theory.md L438. Crossed-SE conservatism σ_e²/(B|F|) and MS_e: D6 rev 4.6 (D6_theory.md L469–513). Min-over-batches guard: D6 S6.
- Cap kink of min(η̂, ρ̂): DERIV rev 1.2 S4 (DERIV_theory.md L69–130).
- Theory relied on: BEST_STEP Thm 10.4, 11, L19, L23, L191; ESTIMATORS E1, E4, E7, E10, E11. New mathematics: E12. Movement history: new item; stuck loop: no.

## Cost
- Agent effort. One CPU check, seconds, login node: (b)'s decomposition on the per-sequence losses of D6's staged smoke (input: $SCRATCH/hn_logs/held/D6/code/smoke/, per-sequence loss file with its md5 named at check time; output: theory/inbox note table); and tent_check.py for (c). No GPU.

## Predictions (theory admin, tm4)
(a) exact, 90%. (b) exact moment identity, conservative by σ_e²/(B|F|), exact with MS_e, 90%. (c) first-order valid where SE_η ≪ 2|N'/N''|, 85%; above side exact under concave/monotone, 80%; below side five-point exact for concave (60%) or [open] (40%); cap kink indeterminate unless scored. (d) definition with Dn > 0, 95%. (e) labelled convention with a dof factor, 90%. E12 merged with at least one part [open], 70%.

## CHANGES (rev 1.1)
1. STRUCTURAL (active S1, R-H6; tm4 S1): band rule always; r_max a contract parameter; the propagation limit stated separately.
2. STRUCTURAL (tm4 S2): above three-point; below five-point; s_A dropped; tent check cited.
3. STRUCTURAL (tm4 S3): resolvability needs mean Dn > 0.
4. STRUCTURAL (tm4 S4): all failure cases in Lookups and in (b)–(d) (cap kink, min-over-units, MS_e, second-order bias).
5. STRUCTURAL (cm W3, coordinator): adoption by section; equivalence judged by the theory master; one shared bench module.
6. STRUCTURAL (tm4 D1 rev 2.3 S6): per-unit contrast SE in (a); never combine separate SEs.
7. WORDING: tm4 W1–W4 (ratio of means, (b) interaction text, F n→∞ label, stop consistency); km2 W1–W3 (KG1 floor, check files, scope and relabels); cm W1–W2 (P7 bootstrap, OH1v5 block SE; C9/ACCOUNTS (7)); active W1–W3 ((b) exchangeability, floor as a parameter, effort medium).
