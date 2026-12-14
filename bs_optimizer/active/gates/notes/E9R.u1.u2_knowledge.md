# E9R.u1.u2: knowledge audit of the draft (dispatcher fork, job 20261214-115709_E9R.u1.u2_audit_6334, HEAD 99422f7b)
Contract: bs_optimizer/theory/inbox/E9R.u1.u2.md, contract_md5 a41c0886493df66492ae4481468f2477 (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: BLOCK (two must findings, three non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | No record has e with TF32 off.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: the contract reads one code's arithmetic only.

## First item, R-H0b: PARTLY_MEASURED, answered wrongly (FAIL)
INDEX.md and ASSETS.md read whole; DF58, DF66, DF101, DF103, KG2 opened; smoke logs searched.
- Without TF32 arithmetic the gap is already measured: the CPU smoke of e9ru1_mem (`$SCRATCH/hn_logs/held/E9R.u1/smoke_r02.log` L28, L62; `smoke_r02/results.json` "device": "cpu") gives |Σc g − live|/|live| = 2.96e-06 and 3.03e-06 for SOAP at k = 50, 60, through published soap.py and the same rotations. E9R.u1 revision 1 cites it (bs_optimizer/theory/inbox/E9R.u1.md:67).
- With TF32 on the same quantity is also in DF101 (q1r1u3_s6_gpu, MSE seed 6, rates 0.025 and 0.03, five calls each): 0.00121 to 0.00293. The contract cites neither.
- What the smoke lacks, so the run is not a plain repeat: it ran on CPU, not the GPU; calls 50 and 60, not 150 and 500; the flag is not the only difference from the 0.0020 runs. The contract has to say this.
- Products: replay_soap.pt reused, md5 e7be0973c85e082c74ea6b91b8b6b2ec checked; soap.py md5 d90c23e2042f506e7f6919e286a5982f checked.

## Numbers checked (login-node CPU, seconds; read only; check script not kept)
From replay_soap.pt: |Σc g − live|/|live| = 0.00203 (k = 150), 0.00209 (k = 500); per tensor 0.0016 to 0.0023 on 12 tensors; norm ratio within 5e-5 of 1. All agree with the contract.

## Items
- R-H0p FAIL (finding 2). R-H2 PASS. R-H0b+ PASS with finding 4. R-H11 PASS (1 seed, preliminary). R-H12 PASS. R-H14 PASS: no move.
- R-H15 PASS: this task is the cover for DF103's open point (2). R-S1, R-S2 PASS.

## Findings
1. MUST (R-H0b). "No record has e with TF32 off" and "None of this separates TF32 from another cause" leave out the CPU smoke (3.0e-6) and DF101. Cite both, say what the smoke lacks and why a GPU run with only the flag changed can still change the answer; give it as the basis of the e_off prediction.
2. MUST (R-H0p, decision). The decision is out of date. E9R.u1 revision 1 has already changed Verification 2 and reads end state (b) on Σc g (E9R.u1.md:67-70), and E9R.u1.u1 is closed as covered by it, with no Verification 2 of its own (E9R.u1.u1.md). "V2 stays failed, and no SOAP row of E9R.u1 is read" contradicts that revision, where s from Σc g agrees with s from the saved m to under 0.001 in the logarithm, whatever causes the gap. Name the decision that still depends on the cause (for example E9R.u1's label "no run isolates it"), or say that none does; whether the run is then worth making is the active audit's item.
3. Non-must. "a1s3_split.py, which wrote m, rebuilds the last call with TF32 off (KG2)": not so. The last gradient rotation runs with the state loop's flag (bench/a1s3_split.py soap_parts, soap_arith; called with the flag read before it is set off); only the back-rotation is float64. KG2's TF32-off is the draw.
4. Non-must (R-H0b+). e_on at these two states is already read (0.00203, 0.00209, and Verification 2 compares with it): label the two e_on PREDICT lines as a reproduction.
5. Non-must. Lookups: name the products (log, per-tensor e, max|QᵀQ − I|; folder bso_E9Ru1/soapmem) for the planned ASSETS row, and list DF101.

## Owed in the knowledge directory (not contract findings)
- knowledge/SUMMARY.md's DF66 bullet ends REQUESTED only; its Σc g against saved m part should read COVERED: E9R.u1.u2.
- A planned ASSETS.md row for e9ru1_soapmem when the contract is approved.
