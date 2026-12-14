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
