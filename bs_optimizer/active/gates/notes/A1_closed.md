# A1: closed gate note

## Audit of the rev 1 operator contract (dispatcher fork of the closed expert, job 20261214-020407_A1_audit_2e35)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md, contract_md5 f2e8c14f88c52b7ddcfaf2e3642bc8b7 (md5sum checked), HEAD 920dc23. Read: the whole contract; active/A1_reference_and_ladder.md; theory/inbox/2026-12-14_A1_stage3_ruling.md; active/inbox/2026-12-14_A1_Mop_contract.md (rev 2); closed/INDEX.md and SUMMARY.md; the OH4 section of the hold file; facts F6, F8, F9, F12, F20, F22, F23, DF8, DF27, DF28; theory/THEORY.md §5.14; DERIV rev 1.10's M-op row; D1 rev 2.7. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: order-1 directions, real loss, one step, nothing called the best step. The δ values of the diagonal and Kronecker builds are design constants, labelled, not theory. CG's null directions beyond the known ones: N2 below.

### First item, R-H0c: not tried (PASS)
- No closed entry asks which operator class gives more one-step decrease per flop at SOAP states. C10 (certifying the edge of R for a reference step) is not reopened: no reference step is built. C9 is untouched: the root test is used as the cap, as the charter allows. C6 is not touched: the SOAP arm is an operator read from saved states and checked against soap.py, not a baseline run.
- OH4 is on hold and not settled by the diagonal arm; the contract says so.
- F8, F20, D1 (c²_op on one block, own memory) and P7i2 (lag) do not hold the answer: the contract's account of what differs stands.
- The four S5COMMON states exist with the md5s the contract pins (md5sum on the files).
- No move to closed/: A1 keeps the reference fraction, the order part and more states, seeds and MSE (R-H9 N/A; R-H14 PASS).

### Row
R-H0p PASS on the closed role's reading (outcome (C) selects no piece and leaves dropping the operator direction to the owner). Needed? present. R-H1 PASS (the SOAP arm is named and checked; Kronecker and set O are stand-ins). R-H3 PASS (CG k and projection rounds are parameters). R-H4 PASS (published soap.py rebuild check at rate 0.025). R-H11 PASS (1 seed, 4 states, preliminary). R-H5 FAIL: M1.

### M1 (must): the superseded file is described at a version that no longer exists, and the revision made to it is lost
- L5 supersedes active/inbox/2026-12-14_A1_Mop_contract.md as "rev 1 ... unaudited, not run". At HEAD that file is rev 2 (commit fdeea9a, job 20261214-015951_A1_followup_27ed, one minute before this draft's commit). Rev 2 answered item A1-Mop-cap-cost: the marginal test's cost is all-in, with the root-test cap in every class's cost including SOAP's, and the cap-free contrast is a record labelled a stand-in that decides nothing.
- This draft (L51, L53–L54) decides outcome (A) on the cap-free per-flop reading, the reading rev 2 removed from the decision. It does not mention rev 2, and L79's departures say nothing about it. Superseding the file would leave that item recorded as answered by a contract that no longer counts.
- theory/THEORY.md §5.14, Objects and (a)–(b): a candidate's cost includes its cap, the no-cap rows are a cost floor of a stand-in, and a cost that varies between steps enters as its expectation.
- Minimal fix: name the file as rev 2 and A1-Mop-cap-cost; either take its all-in cost as the deciding cost, or state why the cap-free cost decides here against §5.14 (for theory to judge), keeping the other as the record; update Predictions (i) and outcome (B)'s c* to the cost chosen.

### Notes (wording or record; none blocks)
- N1, L79: CG-1 (in the superseded file) is also dropped; the list of departures names only the NS-k arms.
- N2, L36 and L42: the CG arms solve G_O u = ĝ_b with ĝ_b not in range(G_O). This is what left F20's corner c unsolved (F20, F23). The arms are still real-loss readings of a k-iteration rule, so print the residual at each k (as written) and do not let outcome (C) read a CG arm whose residual grows as that operator class's value.
- N3, L24: the ratios 13.6/10.7/7.3 are CG iterations 1/2/8 at k = 150 against 14.8, not values at k = 150, 300, 500. F8 also has CG Gauss–Newton on the 1024-sequence gradient above SOAP's preconditioner on it (gn_L peak 108/34/41 against soapP_L 70/21/29 at CE 150/300/500). That half is the nearer prior reading for an operator piece and should be cited with it (one draw, no SE, peak over iterations).
- N4, L75–L78 (WORKER_GUIDE §4): the facts have no labels, and active/A1's open corner-c redo is not said to be kept or replaced.

DECISION: whether DERIV's next design piece is an operator piece (which class) or a memory or scale piece
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | The cap is left out of the primary per-flop reading
VERDICT: BLOCK (M1; N1–N4 wording)
R-H0c: not_tried
ROW: FAIL

## Audit of the rev 2 operator contract (dispatcher fork of the closed expert, job 20261214-021807_A1_audit_47e0)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md, contract_md5 d6f66d6b3c855a67262750e2ee13a0d4 (md5sum checked), HEAD 2d7b328. Read: the whole contract; its diff from rev 1 (acbe57c..2bfd277); the rev 1 section above; closed/INDEX.md; facts F8, F20; theory/THEORY.md §5.14; lines 8, 34, 60, 86 of $SCRATCH/hn_logs/bso_gap/ce.log (md5 as the contract states). No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: no damping in a deciding arm (the two damped arms are records outside the test), order-1 directions read on the real loss, one step, nothing called the best step. ĝ_b need not lie in range(G_O): stated, with the arm labelled when the solve does not converge.

### First item, R-H0c: not tried (PASS)
- Unchanged from rev 1: no closed or held entry asks which operator class gives more one-step decrease per flop at SOAP states. C10 and C9 are not reopened (no reference step; the root test is the cap). OH4 stays on hold and is not settled by the diagonal arm. q1.r1 (MSE rate failures) and A4 ask other questions.
- The identity arm and the two damped record arms added at rev 2 repeat no closed item.
- No move to closed/: A1 keeps the reference fraction, the order part, more states, seeds, MSE and the corner-c redo (R-H9 N/A; R-H14 PASS: rev 2 is a new contract version).

### Rev 1 findings
- M1 fixed: the superseded file is named as rev 2 (commit fdeea9a, A1-Mop-cap-cost), its all-in cost is the deciding cost, the cap-free contrast is a labelled record that decides nothing, and outcomes (A)/(B), c* and Predictions (i)/(ii) are restated on the all-in cost. This agrees with THEORY §5.14 (a)-(b): the cap is part of a candidate's cost.
- N1 done (CG-1 named in the departures). N2 done (an unsolved CG arm is labelled and not counted in outcome (C)). N3 done (F8's gn_L and pcgB ratios agree with the F8 table; the unrecorded log arms are cited with log path and md5, kdiag_L ratios agree with lines 8/34/60/86). N4 done (fact labels; corner-c redo stays with A1).

### Row
R-H0p PASS on the closed role's reading (no outcome drops the operator direction or rejects a class; dropping it is left to the owner; capped steps are labelled "may have left R"). Needed? present and accurate for the entries checked. R-H1 PASS (SOAP arm named a stand-in, rebuild checked against soap.py; Kronecker and set O stand-ins). R-H3 PASS (CG k and projection rounds are parameters). R-H4 PASS (published soap.py, no re-implemented baseline run). R-H5 PASS (Lookups present; differences from F8, F20, D1, P7i2 and the superseded file stated). R-H11 PASS (1 seed, 4 states, preliminary).

DECISION: whether DERIV's next design piece is an operator piece (which class) or a memory or scale piece
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | Its all-in cost (root-test cap in every class's cost, SOAP's included) is adopted as the deciding cost
VERDICT: PASS
R-H0c: not_tried
ROW: PASS

## Audit of rev 3, no further run (dispatcher fork of the closed expert, job 20261214-051731_A1_audit_28c5)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md, contract_md5 5954e1ad3bd1bcb35bdbb7b427d6f47f (md5sum checked), HEAD bb162fa9. Read: the whole contract; the rev 2 section above (md5 of the file at 2bfd2778 is d6f66d6b3c855a67262750e2ee13a0d4, and def5198f removes no line of it); $SCRATCH/hn_logs/node/mop_ce.log (lines 3, 11, 31-36, 250-274; md5 as stated, as is results.json's), mop_smoke_cpu.log and .done; node/done.txt L228, L249; records/scores/mop_ce.json; records/facts/mop_ce.json; knowledge/facts/DF78.md; active/gates/notes/A1_theory.md L90-L98. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: rev 3 adds no arm and no claim beyond one step; it restates the pre-registered outcome of one run, labelled preliminary.

### First item, R-H0c: not tried (PASS)
- Unchanged from rev 2. No closed or held entry asked the question; the run that answers it is this contract's own. Rev 3 asks for no run and no smoke rerun, so nothing is repeated.
- No move to closed/: A1 keeps the reference fraction, the order part, more states, seeds, MSE and the corner-c redo (R-H9 N/A; R-H14 PASS: a new result and a new contract version).

### Row
R-H0p PASS (outcome (B) selects no class and rejects none; CG-64's value is called the iterate's). R-H1, R-H3, R-H4 unchanged from rev 2. R-H5 PASS (no_run points at the saved log of the run; its pass markers, mop.py md5, the four MOP_ keys and the class verdicts at L250-L264 agree with rev 3). R-H11 PASS (1 seed, 4 states, preliminary). The departure from the run plan (MOP SMOKE OK not printed) is stated.
- Follow-up: the result's two open whys are opened as A1.u1 (CG-64's gain: operator or iterate) and A1.u2 (diagonal and Kronecker below identity) in records/facts/mop_ce.json.

### Notes (wording; none blocks)
- N1: CG-4 and CG-16 are also labelled "solve not converged" (log L258, L260; relative residual above 1 at k = 4, 16, 64, DF78), not CG-64 alone; "CG-4 ... below SOAP per step as built" is that iterate's value and rejects no CG operator class.
- N2: "its knowledge fact is still to be written" was true when rev 3 was committed; DF78 has since been made (5f034772).

DECISION: whether DERIV's next design piece is an operator piece (which class) or a memory or scale piece
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | a rerun of a code check for a run that has finished changes no decision
VERDICT: PASS (N1, N2 wording)
R-H0c: not_tried
ROW: PASS
