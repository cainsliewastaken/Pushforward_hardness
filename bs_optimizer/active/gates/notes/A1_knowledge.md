# A1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-020407_A1_audit_5fe9, HEAD 920dc23)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md, contract_md5 f2e8c14f88c52b7ddcfaf2e3642bc8b7 (md5sum checked). No signature line: the verdict goes in the job's record.

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | built from the gradient's own batch (not predictable), the raw batch gradient

## RULINGS (BEST_STEP, verbatim; the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 directions are labelled, no reference or best step is built, nothing is claimed past one step (L9). The δ values (L40, L41) are labelled design constants of the stand-in operators; whether outcome (C) may rest on them is the theory and active rows' (charter §5 (4)).

## First item, R-H0b: PARTLY_MEASURED; the verdict word is right, its grounds are incomplete and one is false (FAIL)
INDEX.md and ASSETS.md read whole by the expert this fork holds; rows added since (DF57 to DF63) read at HEAD. Opened: F8, F12, F20, F21, F22, DF8, DF58, KG2, FL1; bench/stepgap.py; $SCRATCH/hn_logs/bso_gap/ce.log, mse.log.
- The run's answer (one-step decrease per operator class on SOAP's own m, predictable operator, root-test cap, SE, per flop): not measured, not planned. D1's planned d1_ehat (c²_op, Muon and SOAP against their own memories) is a different quantity, as L30 says.
- What has been measured on a common gradient, all one draw per state, no SE, linearised cap, commit not recorded:
  - F8's gn_L column against its soapP_L column (the same 1024-sequence gradient, CG Gauss–Newton against SOAP's preconditioner): CG is above SOAP's preconditioner at CE 50, 150, 300, 500 (11.4 / 108 / 34 / 41 against 6.1 / 70 / 21 / 29). L24 cites only the batch-only pcgB arms, which point the other way.
  - bso_gap/ce.log and mse.log hold arms F8 never recorded: kdiag_L, the Gauss–Newton diagonal in SOAP's basis on the same gradient (ce.log L8, L34, L60, L86: 6.79 / 77.58 / 25.91 / 32.72 times SOAP's decrease), and gn_it4, gn_it16, gn_it64 and pcg_it4, 16, 64 with their residuals. At CE 150 gn_it4 / 16 / 64 give 81.11 / 107.99 / 83.02 (ce.log L37, L39, L41): these are the contract's CG-k counts, and P(iii)'s question in a first form.
  - F20 corners b and d (the same g_D: SOAP's preconditioner against CG(250) Gauss–Newton, a solve with residual 0.05 / 0.07): d − b = −0.0024 at θ_150 (edge-bound) and +0.0061 at θ_500. L24 names only corner c.
- So L24's "no diagonal or Kronecker class" is false for the diagonal: a Gauss–Newton diagonal in SOAP's weight basis was measured (not the coordinate diagonal of L40, which is still unmeasured; Kronecker built from partial traces is unmeasured).
- The task is still a measurement: SOAP's own m, a predictable operator set, one cap and scale rule, SE, the coordinate diagonal, the Kronecker stand-in, identity and per-flop cost are all new, and each can change the reading of the above.
- Products: the four states exist (DF8; md5s of L34 re-computed and equal). Nothing else on disk holds per-class directions or per-sequence losses. PASS.

## Row
- R-H0p PASS: the outcomes choose a design piece from one-step readings; SOAP's operator is the current one, not a bar.
- R-H0b+ PASS: the cap estimate is labelled; F21 is quoted for the CE batch root test. See W2.
- R-H2 PASS: the cap is called an estimate, "cap-set (estimate; may have left R)".
- R-H11 PASS: CE, 1 seed, preliminary (L9, L58).
- R-H12 PASS: state md5s, run folder and code paths named; commit and provenance are the gate's.
- R-H14 PASS: a new contract superseding an unrun, unaudited draft.
- R-H15 N/A: the run compares operator classes of our own stand-ins with SOAP's piece; no new difference between optimizers is shown by a fact yet.
- R-S1 PASS. R-S2: W1.

## Findings
Must:
1. L24 (Needed?, R-H0b) and L78 (Tried before): state what has been measured on a common gradient: F8's gn_L against soapP_L (CG above SOAP's preconditioner at CE 50, 150, 300, 500), the unrecorded kdiag_L and gn_it / pcg_it arms of bso_gap/ce.log (a Gauss–Newton diagonal in SOAP's basis included), and F20's corner d against b, each with what it lacks. Drop "no diagonal or Kronecker class" for "no coordinate-diagonal or Kronecker-factor class". The answer stays "partly" and the task stays a measurement.
Wording:
- W1, L24: pcgB is CG preconditioned by the Gauss–Newton diagonal in SOAP's basis (bench/stepgap.py L220–L229), not by "SOAP's diagonal". L7: F20's "mostly in its gradient estimate" is a readout on 2 states, 1 seed, not decided under E12.
- W2, L44: F21's factor-2 agreement was measured with the step's own batch, along SOAP's step and the batch Gauss–Newton direction; this cap set is 32 sequences of seed 31001 and four of the classes are other directions, so say the factor is carried over, not measured here.
- W3, L48: 4.462 F is theory/THEORY.md §10's count (FL1 calls it unaudited); FL1's logged figure is 4.14, theory's count of the same code 4.136.

## For knowledge (not the contract's fix)
OWED: F8 does not record the kdiag_L, gn_it and pcg_it arms of bso_gap/ce.log and mse.log | knowledge | none

## Delta audit, rev 2 (knowledge expert fork, job 20261214-021807_A1_audit_f96d, HEAD 2d7b328)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md, contract_md5 d6f66d6b3c855a67262750e2ee13a0d4 (md5sum checked). The verdict goes in the job's record.

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | No coordinate-diagonal or Kronecker-factor class has been read

## RULINGS (BEST_STEP, verbatim; the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 directions labelled, no reference or best step built, nothing claimed past one step, no damping in a deciding arm (the damped arms are records outside the test).

## First item, R-H0b: PARTLY_MEASURED (PASS)
- The must finding of the first audit is met. The contract now states the common-gradient readings: F8's gn_L against soapP_L (checked against F8's table), the kdiag_L, gn_it4/16/64 and pcg_it4/16/64 arms of $SCRATCH/hn_logs/bso_gap/ce.log (md5 cdbed3d34eb07482c49b4da045b0362d checked; every quoted number and "above soapP_L" statement checked against the log's lines), F20's corners d and b, and what each lacks. "no diagonal or Kronecker class" is dropped.
- The run's answer (one-step decrease per operator class on SOAP's m, predictable operator, root-test cap, SE, per flop) is still neither measured nor planned. D6's Gauss–Newton diagonal is in SOAP's basis and enters the transport of m, not the operator.
- Products: the four states exist (md5s re-computed, equal to the contract's). No record holds per-class directions or losses.
- W1, W2, W3 of the first audit: applied (pcgB's preconditioner and F20's labels; F21's factor carried over; the three SOAP costs, FL1's 4.14 logged and 4.462 as executed).

## Row
- R-H0p PASS; R-H0b+ PASS (cap estimate labelled; see N1); R-H2 PASS ("cap-set (estimate; may have left R)"); R-H11 PASS (CE, 1 seed, 4 states, preliminary); R-H12 PASS (state md5s, run folder, log md5 named; commit and provenance are the gate's); R-H14 PASS (revision with changed content); R-H15 N/A (no fact yet shows a new difference between optimizers); R-S1 PASS; R-S2 PASS.
- Numbers checked: all-in costs and their ratios (series_flops(32) = 106.33 F against FL1); compute 1.7e5 F = 2.6e13 flops; 2.9 ms per F from OH1v4MSE_theory.md L116 (3.09 s / 1073.6 F).

## Wording notes (no round)
- N1: the projection check prints ‖ĝ_b − m_b‖/‖m_b‖; F23 [F23] measured the removed part of SOAP's m at θ_150 as 0.082 of ‖m‖ (other batch, 1 seed). Cite it and compare the printed value.
- N2: "No coordinate-diagonal ... class" means a diagonal of G. Adam's step is a coordinate diagonal of squared gradients [AF1, AF3], a different operator.

VERDICT knowledge: PASS

## mop_smoke_cpu outcome (job 20261214-025923_A1_fact_dcd3, HEAD ac982db)
NOT-A-RESULT: mop_smoke_cpu | cut-size CPU code smoke of mop.py (1 state, 1 scored and 2 calibration batches, 64 F sequences, k <= 4; no value is read); reached MOP DONE but the wrapper was killed before MOP SMOKE OK (done: exit=KILLED); scored check

## Delta audit, rev 3 (knowledge expert fork, job 20261214-051731_A1_audit_2024, HEAD bb162fa9)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md, contract_md5 5954e1ad3bd1bcb35bdbb7b427d6f47f (md5sum checked). Lines 1-83 are identical to rev 2 (commit 2bfd2778, md5 d6f66d6b3c855a67262750e2ee13a0d4); only the Rev 3 section is new. The verdict goes in the job's record.

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | **R-H0b:** measured, by `mop_ce` itself

## RULINGS (BEST_STEP, verbatim; the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: rev 3 reports one-step readings of order-1 directions, builds no reference or best step, and says nothing over more than one step (L92).

## First item, R-H0b: MEASURED (PASS)
- The run the contract asks for has finished (RUNS.md row mop_ce, L578) and its fact is DF78 [DF78], with INDEX line and ASSETS rows. Deciding the task from the saved output, with no rerun, is what R-H0b asks. No further product is needed: per-class directions and per-sequence losses are held (ASSETS, DF78).
- mop_smoke_cpu needs no rerun for this decision: it measured nothing (NOT-A-RESULT above); its log has no INVESTIGATE or NONFINITE line, SOAP rebuild 3.10653e-05, done exit=KILLED. The unprinted pass marker is stated as a departure (L87).

## Row
- Numbers of L88 and L91 checked against $SCRATCH/hn_logs/node/mop_ce.log: md5 c50b74d2, results.json md5 5c681eea, mop.py md5 66773455 all equal; SOAP arm 0.001481 (SE 0.000122); CG-64 ratio 1.497 per step, 0.4527 per flop, c* 165.8 / 165.3 F, c* - c_R 59.5 / 59.01 F, above at k = 150 and 550; the other classes' verdicts and the four printed keys as stated; outcome line (B) (log L264). PASS.
- R-H0p PASS: (B) is read by the pre-registered rule, CG-64 is labelled an unconverged iterate and not selected, the scope is bounded (L92).
- R-H0b+ PASS: the printed ||g^ - m||/||m|| at k = 150 (0.080 to 0.083) agrees with F23's removed share 0.082 of ||m|| [F23] (N1 of the rev 2 audit). Cap estimate labelled as before.
- R-H2 PASS. R-H11 PASS (CE, 1 seed, 4 states, preliminary). R-H12 PASS (log, output folder, md5s named; see N4). R-H14 PASS. R-H15 N/A (operator stand-ins of our own design against SOAP's operator stand-in; no new difference between published optimizers). R-S1 PASS. R-S2 PASS (see N3).

## Wording notes (no round)
- N3, L88: "theory's four predictions hit" are the theory role's four lines; only MOP_CG_PHI_VIOL rests on theory (A1_theory.md L95-L98), and the outcome (B) tests no theory statement (A1_theory.md, "Scope" line).
- N4, L88: name the run's commit (3f86f562 at start, d09db744 at end, doc-only between), as DF78 does.
- N5, L90: "its knowledge fact is still to be written" is out of date; it is DF78 (written 05:16, after rev 3).

## Follow-up (not the contract's fix)
The pre-registered (B) rule sends c* to DERIV (L15, L91); at this HEAD no file under theory/, active/ or ASSIGNMENTS.json records it outside this contract.

OWED: DERIV takes A1's (B) break-even all-in cost c* 165.8 / 165.3 F of the CG-64 direction (DF78) and decides whether a cheaper form is designed | active | none

VERDICT knowledge: PASS
