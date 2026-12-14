# E9R: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-014655_E9R_audit_7f43, HEAD 9124f99)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 9428a04a690cccafe95024cbcb2904d8 (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: BLOCK (two must findings)

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | Not measured anywhere: 1, 2, 12 rounds; D1's block projector P_mu; the convergence rate.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the contract claims nothing about the best step, R or the series. The δ-damped solve it reads back is P7i2's labelled stand-in, not a theory object.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: no such claim.

## First item, R-H0b: PARTLY_MEASURED; the contract's answer is incomplete (FAIL)
INDEX.md and ASSETS.md read whole by the expert this fork holds. Opened: F23, F20, DF5, THEORY.md §2.8, the E9 request file, the E9 spot-check output, P7i2 solve_k500 results.json, bench/d1_scale.py, D1 rev 2.7, the P6 saved states.
- F23 (2.678e-3, one second application at θ_150 on m): matches the spot-check output. Cited correctly; used as the reproduction check. Good.
- The e_r table, P_mu, and 1/2/12 rounds: not measured. The run is still needed.
- The convergence rate IS partly measured. P7i2 solve_k500 results.json (md5 a601192a, the file the contract cites) has `projection_depth/sym_null_20_minus_50_rel` and `one_more_round_at_50_rel` besides the 6-minus-50 column. ḡ_L under P_full at L = 5 / 10 / 30: 20-to-50 = 6.7e-4 / 1.31e-3 / 3.04e-3 against 6-to-50 = 1.34e-3 / 2.58e-3 / 6.20e-3; one round at 50 still moves 1.5e-5 / 2.9e-5 / 6.5e-5. So 6→20 and 20→50 each carry about half of the 6→50 distance, and the sequence has not stopped at 50.
- Product: the contract says D1's readouts have no saved inputs ("only `d1_repro` has run") and puts SOAP's m in place of D1's Muon memory. D1's inputs exist. bench/d1_scale.py L58–L61 pins `bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16/state_00{100,150,160,300,500,540,580}.pt`; muon_step (L331–L362) builds m^Mu from the saved `params`, `momentum_buffer`, `exp_avg` and the batch-(k+1) gradient. The files are on disk (md5 prefixes of 100, 150, 300, 500, 540, 580 equal the contract's D1 rev 2.7 L75 list; the k = 150 and 500 files hold `momentum_buffer` with 12 tensors and `params`). One CPU forward and backward per state gives D1's own θ and m^Mu, so P_mu can be read on the object D1 solves with.
  - SOAP's m is not a neutral substitute: it is another optimizer's memory (β1 0.9 against Muon's 0.95 momentum) at other weights, and the projected part of a first moment comes from how far θ moved under its gradients (THEORY §2.8).

## Numbers checked
- Read-back table (L = 0, 5, 10, 30): ‖ḡ_6 − ḡ_50‖, f_δ at 6/20/50, ê at 6 rounds match results.json; drops 0 / 5 / 11 / 19% recompute.
- Md5s of θ_150, θ_500, the six F20 vectors, P7i2's results.json, a1late.py and d1_scale.py match.
- P7i2's solve_k500 tensors hold only `dseqF`: "u_L, d, ḡ and the lagged states were not saved" is right.

## Row
- R-H0p PASS: end states choose a code action; no theory object is treated as a choice.
- R-H0b+ PASS: predictions for e_6 and e_12/e_6 agree with F23 (2.7e-3) and with P7i2's depth columns.
- R-H2 FAIL (finding 2).
- R-H11 PASS: "1 seed (5), CE, two states, preliminary".
- R-H12 PASS: inputs named by md5, output folder named, script new in bench/.
- R-H14 PASS: first contract on E31; no move.
- R-H15 N/A: no comparison between optimizers.
- R-S1 PASS. R-S2: see finding 1 ("Not measured anywhere: ... the convergence rate") and W1.

## Findings
Must:
1. L12–L13, L31, L41: D1's inputs are on disk (the P6 saved states) and are not listed. Use D1's own θ and m^Mu (through muon_step's formula, TF32 off on CPU is enough at this precision) for the P_mu rows, at least at k = 150 and 500, and read end state (a)/(b) on them. SOAP's m can stay as a second row. If the stand-in is kept, state why the saved states are not used.
2. L39, L9: e_r is measured against P_200, and P7i2's own depth columns show slow convergence. The contract takes "the estimated remaining distance of the reference" from one difference ‖P_201 a − P_200 a‖ without saying how (one difference gives no remaining distance without a rate), and it does not say which end state may be printed when the e_r are lower bounds: "max e_6 ≤ 0.01" (end state (a)) cannot follow from a lower bound. State the estimator (e.g. from P_50, P_100, P_200, with the P7i2 columns cited) and that (a) is not printed on lower bounds; or use a reference that is converged by construction (a direct projection).
Wording (non-blocking):
- W1, L41: "SOAP's m ... for P7i2's ḡ": P7i2's ḡ is m-K with K = 1, the batch gradient at θ_500 (results.json gbar; p7i2.py L226), not SOAP's m, and this task computes nothing for it. Drop it.
- W2: P7i2_theory.md L349 already scores "6→50 rounds lower the symmetry-null part > 2×" as not lowered (L = 0 1.00×, L = 10 1.06×); cite it beside the table.

## For the knowledge role's own directory (not a finding on this contract)
- knowledge/ASSETS.md has no row for what the P6 saved states hold (params, momentum_buffer, exp_avg, every 10 steps, CE lr_M 0.04 aux 0.16 seed 5); L46 lists those folders only as end/floor cells. The row is owed; it is probably why the states were missed.
- P7i2's depth columns are in no fact (DF5); they should be added when E9R's fact is written.
