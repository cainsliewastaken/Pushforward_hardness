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

---

# E9R knowledge audit, revision round (dispatcher fork of the knowledge expert, job 20261214-015621_E9R_audit_9669, HEAD 7ac3cc2)
Supersedes the BLOCK above, which was on contract_md5 9428a04a690cccafe95024cbcb2904d8. Revised contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 88d141ac0d4fa4fa5bf97c4f5c5bd17a (md5sum checked).

VERDICT: PASS

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | Not measured anywhere: the distance to the limit; D1's block projector P_mu on D1's own θ and memory.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed, as above.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: no such claim.

## First item, R-H0b: PARTLY_MEASURED, answered correctly (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds; grep for E9R in RUNS.md and node/done.txt: no run, and $SCRATCH/hn_logs/bso_E9R does not exist. F23 and P7i2's depth columns are cited and reused. The distance to the limit and D1's P_mu on D1's own states are not measured. Reused states are on disk and listed.

## The two earlier must findings
1. D1's inputs: met. Muon arm uses the saved params and momentum_buffer of state_00150/00500 (md5 4e756b89…, ee55b7be… checked against the files); 0.9025 buf + 0.0975 g is muon_step's formula (lerp 0.05, then 0.95). SOAP arm uses SOAP_FILES, D1's own θ and m. The only stand-in, the CPU-drawn g batch, is named and lies outside what is projected away (checked by the script). The teacher weights are drawn on the CPU generator (yardstick_seq.py init), so "same teacher" holds.
2. Reference: met. P_∞ is solved directly by SVD, with constraint residuals and monotone e_r checked; no lower-bound branch remains.

## Other rows
- R-H0p PASS: end states choose a code action.
- R-H0b+ PASS: predictions agree with F23 (2.7e-3) and P7i2's depth columns.
- R-H2 PASS: stand-in named, reference converged by construction, factor-2 precision stated.
- R-H11 PASS: "1 seed (5), CE, two states, preliminary".
- R-H12 PASS: inputs pinned by md5 (a1late.py, d1_scale.py match), output folder named; the script's commit is recorded at the run.
- R-H14 PASS: a content revision of the first contract on E31; no move.
- R-H15 N/A: no comparison between optimizers. R-S1 PASS. R-S2 PASS.

## Wording (non-blocking)
- W1, L45 and L50: say that E9R_MU_E6_MAX reads the with-g Muon rows, and list the g_sub check (≤ 1e-6) among the checks that stop an end state, so a failed g check cannot leave end state (a) resting on the SOAP rows alone.
- W2, L71: the requested ê at 50 rounds is not the limit (50 is still moving, L12); ask for it at the direct projection, or label it a 50-round reading.

## Still owed in the knowledge directory (not a contract finding)
- ASSETS.md row for what the P6 saved states hold; P7i2's depth columns into E9R's fact when it is written.

---

# E9R knowledge audit, round 3 (dispatcher fork of the knowledge expert, job 20261214-020736_E9R_audit_964c, HEAD 58d89ac)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 137c7da16cf97b1633e34942b2129e7a (md5sum checked). Scored on the whole contract; the change since 88d141ac is the q1.r1 row and paragraph and three lines under Left open. No signature line: the verdict goes in the job's record.

VERDICT: PASS

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | Not measured anywhere: the distance to the limit; D1's block projector P_mu on D1's own θ and memory.
QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | **q1.r1: not covered and not held.**

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the rounds are a labelled truncation; no claim about the best step, R or the series.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: no such claim.

## First item, R-H0b: PARTLY_MEASURED, answered correctly (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds; no E9R row in node/done.txt or RUNS.md, and $SCRATCH/hn_logs/bso_E9R does not exist. One new reading is near the question and does not answer it: q1.r1 prints `m_outside_range_share` (CPU smoke 0.1426, MSE, its own projector, 10-iteration CG), the share P_6 removes, not the distance of P_6 from the limit. CE, P_mu and D1's states are not in it.

## Changed text, checked against code and records
- bench/q1r1_parts.py (md5 08d00e33…, commit 5b10459): 6 rounds (L186), mP = project(m) (L404), c solved on mP (L409), the other corners on dS or g_D. "Not a G+ solve" at true residual > 0.2 (CG_ACCEPT). The states are saved by the read code.
- Item 2 at theory/THEORY.md §2.8 and item 3 at knowledge/facts/F23.md:10 ("Not re-checked"): both there. THEORY.md L207 does say every installed caller is cross-entropy only.
- make_project callers in bench/: a1late.py, d1_scale.py, p7i2.py, q1r1_parts.py. The caller table now holds all four (p7i2_cg.py calls none).

## Other rows
- R-H0p PASS: the end states choose a code action on D1; q1.r1 is stated as not covered.
- R-H0b+ PASS: predictions agree with F23 (2.7e-3) and P7i2's depth columns.
- R-H2 PASS. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H12 PASS: a1late.py and d1_scale.py md5 still match. R-H14 PASS: content revision, no move. R-H15 N/A. R-S1 PASS. R-S2 PASS with W3.

## Wording (non-blocking)
- W1 (still open), L48: say E9R_MU_E6_MAX reads the with-g Muon rows and list the g_sub check (≤ 1e-6) among the checks that stop an end state (L44 only says no Muon row is read).
- W2 (still open), L74: 50 rounds is not the limit; ask for ê at the direct projection, or label it a 50-round reading.
- W3, L36: "only its CPU smoke has run" is out of date. A q1.r1 GPU run for seed 6 started 2026-12-14 02:07:03 (login13, $SCRATCH/hn_logs/bso_q1r1/s6), 23 s before this revision was committed. E9R's arms and end states do not change. The L75 request ("before the shares i, o are read") is a CPU computation on the saved states and can still be made before anyone reads them.

## Seen for other items (not E9R findings)
- q1.r1 seed 6, first log line of corner c (run still going at 02:08): true CG residual 2.83 after 250 iterations, "NOT A G+ SOLVE". A reading of a running job, not a fact yet.
- knowledge/ASSETS.md has no q1.r1 row (planned or made: states and corners under bso_q1r1/) and none for what the P6 saved states hold. Both rows are owed by the knowledge role.
