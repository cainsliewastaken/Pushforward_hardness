# E9R.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-024302_E9R.u1_audit_4c48, HEAD 13edff0)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 602b6a6fc298360da4038cc6582ca912 (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; four non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | SOAP's λ is not saved (its m has the current gradient inside, weight 0.1), so the difference of the two λ, which is what counts, is not known.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the contract splits a memory's removed share; it claims nothing about the best step, R or the series.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: the identity is algebra on stored gradients; no statement about training outcome or about what a transport term is worth.

## First item, R-H0b: PARTLY_MEASURED, answered correctly (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds. Opened: DF66, DF20, F23 and F20 (lines), muon.py L34–L36, THEORY.md §2.8, bench/d1_scale.py (pins, replay), bench/a1late.py (TF32 and replay lines), the saved states on disk.
- DF66's shares and bufonly rows match the contract (0.102 / 0.0587, 0.0315 / 0.0172; 0.0932 / 0.0235). The λ_Muon algebra recomputes (0.630, 0.732; −0.46, −0.31 in ln; gaps 0.55, 0.61).
- Muon's c_t agrees with muon.py L35–L36 and DF66's 0.9025 buf + 0.0975 g.
- Per-call weights and gradients of either arm: not saved anywhere (Muon states are every 10 steps without gradients; DF20's states are four steps). The two replays are needed.
- Where a memory's null part comes from is not measured by any fact; F23 and F20 give the share only.
- Reuse missed (finding 1): DF20's states (ASSETS L62, L185, L187) hold gB and SOAP's state at k = 150 and 500.

## Observation from saved data (this audit; CPU on the login node, seconds; debug, preliminary, 1 seed; script not kept)
|p|/|a| for SOAP, p = m − 0.1 gB, on the 12 Muon-group tensors: m = bso_A1s3_r1/s{150,500}/tensors/m.pt, gB = bso_D4/repro_r22/states/state_k{150,500}.pt. |m| = 0.059826, 0.065058 (DF66's |a|).
- λ_SOAP = 0.8987 (θ_150), 0.9075 (θ_500).
- ln λ_SOAP − ln λ_Muon (DF66's stand-in g) = 0.355 against half-gap 0.275 at θ_150; 0.215 against 0.305 at θ_500. So λ does not carry at both states on these numbers; it is still 0.355 of 0.55 and 0.215 of 0.61.

## Row
- R-H0p PASS: end states say what may be logged; no theory object is a choice.
- R-H0b+ PASS: the λ_Muon prediction ranges contain DF66's stand-in values; no fact measures D̄ (labelled judgement).
- R-H2 PASS: factors computed from the run's own gradients; checks 2 and 3 tie them to the saved m, buffer and DF66's rows.
- R-H11 PASS: "1 seed (5), CE, two states, one synthetic bench, preliminary".
- R-H12 PASS: inputs named by md5 or fact, output folder named; commit recorded at the run.
- R-H14 PASS: new task; no move.
- R-H15 PASS for the contract: it is the task for DF66's open difference.
- R-S1 PASS. R-S2: finding 4.

## Findings (non-must)
1. L13, L33: cite DF20's states as reused. gB there is SOAP's g_{k+1}, so λ_SOAP is computable without a replay (values above), and the SOAP replay can be checked against θ and gB at both states.
2. L8: (b) says "another single factor carries"; nothing says which state prints if ln D̄ and another factor (Γ, C_n or C_g) both carry at both states. State the precedence in the code and the contract.
3. L67–L70: Lookups lists no products (WORKER_GUIDE §4): say whether the per-call θ_{t−1} and g_t of both arms are written to disk, with path and contents, so the ASSETS row can be planned; no movement-history line.
4. L8: end state (a) would let the share be logged as a displacement reading on the strength of a difference between two optimizers at two states of one seed; say the licence is preliminary.

## Owed in the knowledge directory (not contract findings)
- knowledge/SUMMARY.md has no "Unexplained differences" bullet for DF66's SOAP-against-Muon share; it should end COVERED: E9R.u1.
- A planned ASSETS.md row for e9ru1_mem when the contract is approved.

# E9R.u1: knowledge delta audit of the revision (dispatcher fork, job 20261214-025047_E9R.u1_audit_f800, HEAD e53940b)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 b769b2bc8c5b06dbe02628ce8fc04f1e (md5sum checked), diffed against 602b6a6f (commits 0a13361, 2ec4003). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; three non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | The result does not license logging the removed share as a reading of weight displacement: two arms at two states do not show that the other factors stay constant.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed.

## First item, R-H0b: PARTLY_MEASURED, answered correctly (PASS)
DF66 (shares and bufonly rows; "Open" at L24) still the only fact with the quantity; no knowledge commit since 13edff0 adds one. Per-call weights and gradients are saved nowhere, so the two replays are needed.

## Earlier findings (602b6a6f) on the revision
- 2 (precedence of end states): met; C is a set and exactly one state prints.
- 4 (licence from two arms at two states): met; the licence is dropped, and one seed is labelled preliminary.
- 1 (DF20 states not listed as reused): not addressed.
- 3 (no products line in Lookups): not addressed; L13 says per-call weights and block gradients are made, without a path.

## Revised items
- R-H0p PASS: end states say what is recorded; no theory object is a choice.
- Verification 4: the 1e-8 bound on a float64 recompute agrees with DF66's g_sub residuals (1.15e-14, 1.14e-13).
- Predictions: 0.899, 0.908 and "carries at θ_150 and not at θ_500" match this note's section above (debug, preliminary, 1 seed).
- R-H2, R-H11, R-H12, R-H14 PASS as before. R-H15: it is the task for DF66's open difference.

## Findings (non-must)
1. Stop condition: (d) tests Δ_k < 0.1 at either state, so it also prints "no gap" for a reversed gap (Δ_k < 0, Muon's share the larger), and re-records DF66's gap as a stand-in product even if the other state keeps its gap. Print the sign and record per state.
2. "SOAP's λ is not saved ... is not known" is out of date: it follows from F20's m and DF20's gB (0.899, 0.908), which the Predictions section cites; list DF20's states as reused.
3. Lookups: name the products (per-call θ_{t−1}, g_t, batch of both arms; path, contents) so the ASSETS row can be planned.

## Owed in the knowledge directory (not contract findings)
- knowledge/SUMMARY.md still has no "Unexplained differences" bullet for DF66's SOAP-against-Muon share; it should end COVERED: E9R.u1.
- A planned ASSETS.md row for e9ru1_mem when the contract is approved.

# E9R.u1: knowledge delta audit of the second revision (dispatcher fork, job 20261214-025438_E9R.u1_audit_0cde, HEAD 0ab91a8)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 7b1521196bc33240d55b27c57a2fd072 (md5sum checked), diffed against b769b2bc (2ec4003..5ecdc16: decision, stop condition, verification 6, one prediction line). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; two non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | (d) "no gap" if both states are none; (e) "gap differs between states: θ_150 <class>, θ_500 <class>" if the two classes are not equal

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed.

## First item, R-H0b: PARTLY_MEASURED, answered correctly (PASS)
DF66 is still the only fact with the quantity ("Open" in DF66); the facts added since e53940b do not measure a memory's null part. The replays are still needed.

## Earlier findings (b769b2bc)
- 1 ((d) covered a reversed or one-state gap): met. Each state is classed present / reversed / none; (d) needs none at both; (e) and (f) keep the why open. The classes and states (a)-(f) are exhaustive and exclusive. DF66's gaps recompute to 0.553 and 0.605.
- 2 (λ_SOAP "is not known"; DF20's states not listed as reused): not addressed.
- 3 (no products line in Lookups): not addressed.

## Revised items
- R-H0p PASS; R-H2, R-H11, R-H12, R-H14 PASS as before. R-H0b+ PASS: predictions unchanged but for the end-state line, which keeps the debug-reading label.
- R-H15: the contract is the task for DF66's open difference.

## Findings (non-must)
1. L33: "the difference of the two λ ... is not known" is out of date against the Predictions section (0.899, 0.908; debug, preliminary, 1 seed); list DF20's states (gB, SOAP state at k = 150, 500) as reused.
2. Lookups: name the products (per-call θ_{t−1}, g_t, batch of both arms; path, contents) so the planned ASSETS row can be written.

## Owed in the knowledge directory (not contract findings)
- knowledge/SUMMARY.md's DF66 share bullet ends REQUESTED: the request file; it should end COVERED: E9R.u1 once the task is open.
- A planned ASSETS.md row for e9ru1_mem when the contract is approved.

# E9R.u1: knowledge delta audit of revision 1, written after run e9ru1_mem (dispatcher fork, job 20261214-115709_E9R.u1_audit_cd7e, HEAD 99422f7b)
Contract: bs_optimizer/theory/inbox/E9R.u1.md, contract_md5 c8a1ba696a591cffafefd4a74ee1b36e (md5sum checked), diffed against 7b152119 (5ecdc163..f8447f7f). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; four non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | **End state (b): several factors, Γ and C_n.** The nearest carry line is more than 0.09 in the logarithm away

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: the reading splits a stored memory's removed share only.

## First item, R-H0b: MEASURED, answered correctly (PASS)
DF103 holds every factor for both arms at θ_150 and θ_500 and reads no end state; no fact reads one. No further run is asked, and none is needed: the reading is arithmetic on DF103's saved factors.

## Numbers checked (login-node CPU, seconds; read only; the few-line check scripts were not kept)
- Factor table, gaps, δ/Δ and end state recomputed from DF103's factors: agree, except 1/C_g at θ_150 (finding 1). Γ and C_n carry at both states, λ at θ_150 only.
- From replay_soap.pt and the saved m: Σc_t g_t against the replay's own memory 0.00203 / 0.00209; that memory against the saved m 0.00022 / 0.00021; β1 = 0.89 or 0.91 gives 0.080–0.087; weights against gradients one call off give 0.45–0.50. All agree.
- smoke_r02.log L28, L62: 2.96e-06, 3.03e-06. DF66's and DF103's cited lines hold what the contract says.

## Items
- R-H0p PASS: the change of Verification 2 and 6 after the run is stated as such; the identity, thresholds, order of end states and predictions are unchanged.
- R-H2 PASS: the split quantity is stated as that of Σc_t g_t, with its distance from SOAP's saved m; the TF32 attribution is labelled as not isolated.
- R-H11 PASS (1 seed, preliminary). R-H12 PASS: results.json and replay_soap.pt by md5; the commit is in DF103. R-H14 PASS: no move.
- R-H15 PASS for the contract. R-S1, R-S2 PASS.

## Findings (non-must)
1. 1/C_g at θ_150 is ln(4.69531/15.8005) = −1.213, not −1.214 (with −1.213 the row sums to the gap 0.597).
2. "SOAP's λ is not saved" and "per-call weights ... no saved output has them" are out of date: DF103 has λ_SOAP (0.898646, 0.907465) and ASSETS.md has replay_soap.pt, replay_muon.pt and results.json.
3. Lookups: DF103, the source of the reading, and the run's products are not listed.
4. End state (b) names Γ and C_n, and no task or request asks what sets either (a Γ why-request was written outside its job's write set by 20261214-114728_E9R.u1.u3_draft_31df and quarantined). File it through a proper job.

## Owed in the knowledge directory (not contract findings)
- DF103, its INDEX line and the knowledge/SUMMARY.md share bullet still say no end state: once this revision is signed they record end state (b), Γ and C_n, with "Verification 2 changed after the run".
- The same bullet still ends REQUESTED; it should end COVERED by the open task for Γ and C_n, when one exists.
