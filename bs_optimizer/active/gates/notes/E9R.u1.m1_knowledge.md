# E9R.u1.m1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-103823_E9R.u1.m1_audit_92d0, HEAD 1b71fd15)
Contract: bs_optimizer/theory/inbox/E9R.u1.m1.md, contract_md5 d3eccf7fd3c3e169379005b8ad96538a (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; five non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.m1.md | R-H0b knowledge: partly. D̄ is measured at both states for both arms

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the note splits a measured weighted displacement; it claims nothing about the best step, R or the series.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: the split is algebra on saved series and the note says it is not an intervention.

## First item, R-H0b: PARTLY_MEASURED, answered correctly (PASS)
- INDEX.md and ASSETS.md read whole by the expert this fork holds. No fact holds the window/movement split. DF66 and F23 give removed shares only; e9ru1_mem has no fact or RUNS row yet. Step norms elsewhere (DF83: SOAP's |d| at F3's states; DF28: Muon's group norms at one smoke state) are other quantities.
- Products reused: replay_soap.pt, replay_muon.pt, results.json of the run e9ru1_mem (md5 sums as the note names them). Nothing is remade; no new run.

## Recompute (this audit; CPU float64 on the login node, seconds; script not kept)
From the two replay files: all eight D̄ values, the gaps, window and movement parts in both orderings, mean ages, the g_a shift and d_a part, the d ratios over ages 1 to 60 and the step and straightness rows agree with the note to the digits shown, except one cell (finding 2). ROW lines 27, 45, 63, 81 of log.txt carry the factors the note refers to (C_n and 1/C_g log-gaps exceed D̄'s at both states).

## Row
- R-H0p PASS: labelled an identity on measured series; D̄_SOAP < D̄_Muon is not read as a step-size or rank statement; no theory object is a choice.
- R-H0b+ N/A: no estimator of a measured quantity is designed.
- R-H2 PASS: D̄ and its parts are the defined sums on the run's own theta and g; SOAP's V2 failure (0.00198, 0.00204) is stated.
- R-H11 PASS: "1 seed (5), CE, states θ_150 and θ_500 ... preliminary".
- R-H12: run folder and md5 sums named, numbers reproduce; commit and script status missing (finding 1, wording).
- R-H14 PASS: new task; no move.
- R-H15 PASS for the contract: it accounts for D̄'s gap; the step-length difference it leaves open is recorded as open and is owed a bullet in knowledge/ (below).
- R-S1 PASS. R-S2: finding 3. R-S effort: no run.

## Findings (non-must, wording)
1. L29: name the commit of the run that wrote the files (b0ae430e, log.txt L3) and say that the table's script is not saved (R-H12).
2. L34: D̄(0.95,S) at k = 150 = 0.33807 keeps SOAP's t = 1 weight; with it set to zero, as L25 says, the value is 0.33803. No three-digit part changes.
3. L15: "D̄'s gap is the window" leaves out the movement part (+0.29, +0.46), which offsets 58 % and 78 % of the window part; the record should state both.
4. L72: the single-step difference (1.36 and 1.51 times) has no revive trigger (T1, T2 are about the decay and Verification 2); its record is the knowledge bullet below.
5. L71-L74: nothing states what the replay files can still give (per-call θ and g of both arms, 501 calls); they should get an ASSETS row.

## Owed in the knowledge directory (not contract findings)
- A fact and RUNS row for e9ru1_mem, carrying this split once signed.
- ASSETS.md rows for bso_E9Ru1/mem/replay_{soap,muon}.pt (theta_mu, g_mu, batches of calls 1..501; CE, seed 5) and results.json.
- knowledge/SUMMARY.md L80 still says E9R.u1 is "not yet run"; rewrite with the run's state, and add the step-length difference (SOAP's single step on q,k,v,o 1.36 and 1.51 times Muon's at θ_150, θ_500) as an Unexplained difference with a REQUESTED file.
