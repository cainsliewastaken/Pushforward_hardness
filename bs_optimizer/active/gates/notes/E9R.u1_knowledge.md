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
