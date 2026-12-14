# P7i2 rev 1: knowledge admin audit (knowledge_admin:km3, 2026-11-30; brief from active_admin:am3, socket 1205759)

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md md5 0bdad002ffce6e6481fbfd931f923994 (verified with md5sum; committed e8962f3)
RULES_AT: cb34432 HEAD: e8962f3 FRAME_DIFF: read

Frame diff cb34432..HEAD: CHARTER +1 line ("Rankings of published optimizers are not results"). It does not touch this contract, which names no published optimizer's ranking.

## RULINGS (BEST_STEP.md, verbatim from held/masters/RULINGS_current.md) and whether P7i2 obeys them
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — OBEYED. u_L = −G_{k−L}⁺(Pḡ) is the lagged-kernel stand-in that CHARTER L393 allows when labelled (Lookups L47: "u_L as a stand-in, CHARTER L393"). The task is about the null space: it measures the part of Pḡ outside range(G_{k−L}) (Method L28), and it fits nothing in that space. The minimum-norm least-squares solve (LSQR) is the pseudo-inverse.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — OBEYED. The lagged G is a labelled stand-in, not a statement about the theory's kernel. There is no damping and no fraction as an input; the 0.05 threshold is the run's CG tolerance (Decision L8), used as a reading bar, not as a step input. No partial sum is presented as a result.
- L9: "There is no ball, damping, radius, fraction or trust level, and no frozen kernel" — OBEYED, as for L21. ρ̂ enters only as the overflow defect (o), not as a cap that is tested.
- L191 (§8): "Anything about more than one step or about the final loss." — OBEYED. Everything is at fixed states; no end-loss claim.
- Owner rules on R: CHARTER L390 (a non-finite value inside R is a software bug; a step that may have left R is "left R or unclassified") and L401 (R is not the focus). The 5 NaN ρ̂₃₂ are treated as the rho_of overflow, a code defect fixed by RHOFIX (L15–L19), and never read as R. This agrees with the code finding (A.rho_of stores m = 0.0 for NaN) and with tm3's INVESTIGATED line (P7_theory.md). OBEYED.

## Items
- **R-H0p: PASS.**
  - u_L = −G_{k−L}⁺(Pḡ) is a stand-in (kernel lag L), labelled (L47).
  - φ is the (H1) check ratio from cg_r5's Φ₁ under the solve's own G and b (a1late.py L1251–1256 docstring). It is a diagnostic, not a theory object.
  - f_L = ‖res‖/‖Pḡ‖ is labelled "[truncation: finite iterations; the stop rule is stated]" (L28).
  - The E12 pointer is only for a later r(L) comparison (L33).
  - No estimator is taken for a theory quantity; no bar; no §8 claim.
- **R-H0b: PARTLY_MEASURED.** Every cited number checked against $SCRATCH/hn_logs/bso_P7r5_item2/item2.log (md5 c018254fe0709906f45f21cf3e953e95) and RUNS.md L447:
  - 12 lagged solves, 11 at the cap (L3): solve lines L64, L98, L132, L164, L241, L275, L309, L365, L399, L433, L465 are "stop cap, converged False"; L207 (k=550 L=5) "converged True". MATCH. RUNS L447: "4 of 15 converged". MATCH.
  - 5 NaN ρ̂₃₂ at k=500 L=30/100, k=550 L=100, k=400 L=30/100, shown as "no r at cap 32" at item2.log L139, L171, L316, L440, L472 (L16): all five lines read "'no r at cap 32', 'u_L solve not converged (cap, …)'", and grep counts exactly 5. They are on capped solves. MATCH (also tm3's INVESTIGATED NONFINITE 5 in P7_theory.md).
  - cg_r5 at a1late.py L1251–1296 (md5 b4d53f1f…) does not call rho_of; rho_of is called at L569 and L583 (L15). File md5 b4d53f1f9131366477d7b2d454050f2f MATCH; def cg_r5 at L1251; no "rho" in L1251–1300; A.rho_of at L569 and L583. MATCH.
  - L = 0 control (L17):
    - iterations 628–663: L331 628, L186 649, L30 663. MATCH.
    - true residual ≈ 0.05: 0.04969, 0.04564, 0.04998. MATCH.
    - φ 0.086–0.091: 0.08618, 0.09029, 0.09128. MATCH (the brief's "0.09").
  - Lagged solves (L18):
    - φ 1.997–7.87 on the 11 capped solves: min 1.99721 (L64), max 7.86974 (L465). MATCH.
    - |u| 5.6–9.7: 5.631 (L64) to 9.674 (L465). MATCH.
    - "0.39–0.58 when converged": 0.3936 (L331) to 0.5806 (L207). MATCH.
    - k=550 L=5 φ 0.085: L207 0.085266. MATCH.
  - CG tolerance 0.05, cap 2000 (L8): item2.log L4 "CG tol 0.05 cap 2000". MATCH.
  - tm3's CG-floor bounds 0.09 / 0.13–0.19 / 0.24–0.57 (L20): P7_theory.md L699 gives "0.087 (L = 5), 0.13–0.19 (L = 10), 0.24–0.29 (L = 30) and 0.57 (L = 100)" at k = 500, "bounds that part from above". MATCH in value and as upper bounds (see W2 on the missing k).
  - 0.10–0.11 s/iteration (L44): P7_theory.md L706/L719. MATCH.
  - am2's GO call, P7_active.md L414: "R-H00 RUN-CALL p7r5_item2: GO". MATCH.
  - RUNS L447 is the p7r5_item2 row. MATCH.
  - RHOFIX 283b188 ("RHOFIX CODE PASS (cam): variant B"). MATCH.
  - Already recorded? Searched knowledge/{soap,adam,muon}/FACTS.md (no P7, (H1), φ or lagged-solve fact), RUNS.md (L377 p7_item2_smoke, L382 p7_item2 rev 3 at CG 250, which gives e(L) and ratios but no convergence to tolerance and no (H1) ratio; L438 p7r5_item2_smoke, with both CGLS solves at the cap; L447), active/inbox (the 1606 miss request and the 1610 am2 answer, both cited in Sources L4), and P7_theory.md (tm3's floor bounds, cited).
    - The split (a)/(b) and the size of the non-range part f_L are not measured anywhere.
    - tm3's floors are upper bounds only, as the contract says.
    - The step-1 log table is a re-print of existing numbers, not a re-measurement. That is allowed, with no compute.
- **R-H0b+: PASS.** The design's estimates against measured values: the predicted f_5 0.03–0.09 and f_10 > 0.05 (L39) lie inside tm3's measured upper bounds at k = 500 (≤ 0.087 at L = 5; ≤ 0.13–0.19 at L = 10). The LSQR f_L is checked against a known null space to 1e-8 (L54).
- **R-H2: PASS.** The NaN ρ̂₃₂ are the overflow defect, classified as a code bug and fixed by RHOFIX, never read as R or as a step leaving R (L15–L19). No ρ̂ enters the new computation except after normalisation (L56).
- **R-H11: PASS.** "1 seed, 1 state per k, CE, preliminary" (L34); k = 550 L = 5 is a cross-check only.
- **R-H12: PASS (with W1).** a1late.py md5 b4d53f1f…; new code bench/p7i2_lsq.py, md5 at the code audit; log lines cited by number. The log and json md5s are missing (W1).
- **R-H14: PASS.** STATUS.json P7: status on_hold_inconclusive, next "revive if a design reuses a lagged operator (D5) or needs L; code fix for rho_of (cam)". This is a why-task routed from the scored miss (tm3, P7_theory.md L719 routing), with a new method (LSQR, projection depth) and a new quantity (f_L). It is not a return of P7 with nothing changed.
- **R-S1: PASS.** "null directions", "range(G)", "symmetry-null"; no "mode", no "curvature".
- **R-S2: PASS.** "(o) is not the cause: certain from the code path" is checked: cg_r5 never calls rho_of (above).

## STRUCTURAL finding (blocks)
- **K1 (R-H0b; prediction of an already-logged quantity, contradicted by the log).** Predictions L40: "φ in the log table grows with L at each k: 90%." The log table is step 1, a re-print of item2.log. Its φ values are already measured, and the contract itself cites them (L17–L18). At k = 550 they do not grow with L: φ is 0.09029 at L = 0 (item2.log L186) and 0.08527 at L = 5 (L207), then 2.372, 5.674, 6.945 (L241, L275, L309). At k = 500 (L30, L64, L98, L132, L164) and k = 400 (L331, L365, L399, L433, L465) φ does rise with L. A prediction cannot be made of a number the cited logs already hold. This one, as written, is already false at k = 550.
  - Minimal fix: delete the prediction, or replace it by the measured statement with its lines: "φ rises with L at k = 500 and 400; at k = 550 it falls from 0.090 (L = 0) to 0.085 (L = 5), the only converged lagged solve, then rises." The predictions that remain are then only those of step 2 (f_L, (a)/(b)).

## WORDING findings (no round needed; for the author)
- W1: give the md5s of the cited logs, as RUNS L447 does: item2.log c018254f…, out/results.json 31fc66ff….
- W2: say that tm3's floor bounds (L20) are at k = 500 (P7_theory.md L699), and that "0.24–0.57" joins L = 30 (0.24–0.29) and L = 100 (0.57).
- W3: the "|u| 5.6–9.7 … 0.39–0.58" values (L18) are the (H1) ratio for |u| printed by h1_check ("(H1) ratios phi … |u| …"), not the norm of u. The raw norms of the final iterates are 3.1e4 to 1.5e6 (e.g. item2.log L63, L163). Write "|u| ratio".

QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | φ in the log table grows with L at each k: 90%.
DECISION: how DERIV S1/S3 (rev 1.6, L40, L107) values a lagged operator estimator Ĝ⁺ with refresh L. Either (i) its cost is CG-k on the lagged G and its error is the O3/E11 operator term only, or (ii) it also needs a minimum-norm least-squares solve and loses the non-range fraction of x, an additional information-type error that grows with L. The same answer sets whether D5 (DSCOUT rev 2 L26, "precondition: the P7 item-2 why-task") can be revived.
R-H0b: PARTLY_MEASURED
SIGN gate=P7i2 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0b
ROW: BLOCK
SIGN gate=P7i2 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0b(K1)

## Rev 1.1 delta (knowledge_admin:km3 fork, 2026-11-30): contract 2026-11-30_1815_active-admin_P7i2-lag-convergence-why-rev1.1.md, md5 576d895d6114c80ccf391c4a8eb87290 (committed a69c600; verified by md5sum)
RULES_AT: cb34432 HEAD: 2e3ad02 FRAME_DIFF: read
Frame diff cb34432..HEAD: CHARTER +1 line ("Rankings of published optimizers are not results"). P7i2 ranks no published optimizer, so the line does not touch it.

### R-H0p on the whole of rev 1.1: PASS
- u_L = −G_{k−L}⁺ḡ is the lagged stand-in (CHARTER L393), labelled at L47. ê(L) is E11's valuation in the G_k-norm, "order 1, R dropped" (L14). The decision is DERIV's cost and size inputs, not a theory result.
- τ is a spectral cut in the solver, labelled "[truncation: τ, a parameter]" (L30), for computing the stand-in u_L(τ). It is not a damping of the theory's step (L21/L9 bind the theory's object). Three values are given, with τ-sensitivity printed.
- Thresholds and constants are disclosed as such: 0.2 is "P7 rev 5.1's interim threshold, disclosed, not derived" (L10), and 2×, 1.25× and 6/20/50 are "disclosed design constants" (L33).
- tm5's toy (0.10–0.47) is labelled "not a bench fact" (L30). The predictions are labelled "fact-based beside E11".
- No §8 claim: everything is at fixed states, with no end loss. The NaN ρ̂₃₂ are kept as defect (o) on solves that had already stopped. They are not read as R (CHARTER L390).

### K1 (STRUCTURAL, rev 1): FIXED
- Rev 1's "φ in the log table grows with L at each k: 90%" is deleted (diff of the old L40).
- Rev 1.1 L21 states the measured values instead, with log lines. Re-read in item2.log (md5 c018254fe0709906f45f21cf3e953e95):
  - k=550: φ 0.0902857 at L=0 (L186); 0.0852658 at L=5 (L207, 898 iterations, converged); then 2.372 (L=10), 5.674 (L=30), 6.945 (L=100).
  - k=500: 0.0913, 1.997, 4.766, 6.921, 7.738.
  - k=400: 0.0862, 5.104, 5.692, 7.096, 7.870.
  - These match "falls ... then rises; it rises with L at k = 500 and 400". The tm5 prediction "f(τ) grows with L: 90%" is about f(τ), which is not yet measured, so it is not K1 again.

### Rev-1 WORDING items: all APPLIED
1. md5s: item2.log c018254f… (md5sum c018254fe0709906f45f21cf3e953e95) and results.json 31fc66ff… (md5sum 31fc66ff91b8599772bb9f80f53b77d4). Both match.
2. tm3's floor bounds at k=500, cited to P7_theory.md L699. That line reads "At k = 500 the floor is about 0.087 (L = 5), 0.13–0.19 (L = 10), 0.24–0.29 (L = 30) and 0.57 (L = 100)", and the contract matches it exactly. Rev 1's "0.09" and "0.24–0.57" are corrected.
3. The "(H1) |u| ratio" (5.6–9.7 lagged, 0.39–0.58 converged) is now separate from the true |u|. Log values:
   - ratios 5.63–9.67 lagged; 0.394, 0.406, 0.414, 0.581 converged.

### New or changed numbers in the diff, checked against their lines (R-H0b, R-H12)
- True |u| converged 2.0e3–3.0e3: 2.252e3 (L29), 2.048e3 (L185), 2.981e3 (L206), 2.115e3 (L330). MATCH.
- True |u| lagged 3.1e4–1.87e6: 3.133e4 (L63, the minimum, k=500 L=5) to 1.873e6 (k=400 L=100 final iterate). MATCH. The cited e.g. L63 and L163 (1.504e6) match.
- 898 iterations at k=550 L=5 (L207). MATCH.
- Toy plateau_bias.py, md5 ae5c2268… (held/masters/theory5/P7i2_check/plateau_bias.py, md5sum ae5c2268ae9375bb62e9cdca24c89580). MATCH. It is labelled "not a bench fact".
- 0.10–0.11 s/iteration at P7_theory.md L719. MATCH (the MISS-ROUTED line).
- Cost ≈ 60 min ≈ 3e14 flops is arithmetic on that rate (≈ 2 G-products × 0.11 s × ≤ 2000 iterations per (L, τ)). It is a plan, not a measured number.
- Other changes are STRUCTURAL, from tm5 S1–S3: the decision recast on E11, the CE GN operator, and τ. They are theory/active-row content. On the knowledge row they add the decision quantity ê(L), checked under R-H0b below. The remaining changes (cm's and active's wording) are WORDING.

### Row on what changed
- **R-H0b: PARTLY_MEASURED.** No fact in knowledge/ records ê(L), f(τ) or the solver class (searched soap, adam and muon FACTS, RUNS rows p7r5_item2 and p7r5_item2_smoke, and P7 notes).
  - WORDING W1: item2.log already logs E11's ê for the CG iterates. These are related observations of a different object (iterates, not u_L(τ)):
    - k=550 L=5 (converged): ê 0.0446 (L216);
    - k=500 L=5: 0.9696 (L73); k=500 L=10: 0.9958 (L107), at unconverged iterates;
    - L=0: ≈ 0 (P7_theory SCORED p7r5_item2_theory: ê ∈ [−2.5e-11, 0.9983]).
    Cite them in R-H0b, labelled "CG iterates, not u_L(τ); k=550 L=5 is the only converged lagged value, a cross-check (the decision is at k=500)". They do not answer the decision quantity at k=500, so the verdict stays PARTLY_MEASURED.
- **R-H0b+: N/A.** No design estimator is compared with a fact; ê(L) is computed by E11 at fixed states.
- **R-H2: PASS.** NaN ρ̂₃₂ are defect (o) on finished iterates (L19), not R. No R estimate is used to question R.
- **R-H11: PASS.** "1 seed, CE, preliminary; not a closure of D5" (L4). The decision is conditional on ḡ (set D) and k=500 (L33).
- **R-H12: PASS.** md5s for item2.log, results.json, a1late.py (b4d53f1f…) and the toy. Every cited number has its log line.
  - WORDING W2: the header still carries the author's rev-1 "RULES_AT: 1708912 HEAD: 3d75689" (L2). It should be updated, or marked as the author's.
- **R-H14: PASS.** P7 is on_hold_inconclusive; its revive trigger is met by DERIV rev 1.8. This is a new why-task with a new method and quantity, not a loop.
- **R-S1: PASS.** **R-S2: PASS.**

STRUCTURAL findings on the knowledge row: none. WORDING: 2 (W1, W2).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1815_active-admin_P7i2-lag-convergence-why-rev1.1.md | At k = 550, φ falls from 0.0903 (L = 0, L186) to 0.0853 (L = 5, L207), then rises; it rises with L at k = 500 and 400.
DECISION: what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator.
R-H0b: PARTLY_MEASURED
SIGN gate=P7i2 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=576d895d6114c80ccf391c4a8eb87290 items=R-H0b
ROW: PASS
SIGN gate=P7i2 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=576d895d6114c80ccf391c4a8eb87290 items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

(format only, knowledge_admin:km3, 2026-11-30; no verdict change: the counted quote of a knowledge file the audit relied on, the p7r5_item2 RUNS row, knowledge/RUNS.md L447)
QUOTE: bs_optimizer/knowledge/RUNS.md | P7 rev 5.1 item 2, CE, published SOAP 0.025, seed 5, states k 500/550 (rule) and 400 (reported)
(format only, knowledge_admin:km3, 2026-11-30, coordinator yes: decision text changed by wording in rev 1.4; no verdict change, no re-audit)
DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.

## Knowledge row on P7i2 rev 1.4 (knowledge_admin:km3, fork of the calibrated master, 2026-11-30)
RULES_AT: e804811 HEAD: 5ba7fb2 FRAME_DIFF: read (CHARTER appendix: "The closed admin moves work back into active itself", "Master restart line raised to ~400k tokens"; neither touches this row)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md md5 76185804e19107e0f14aac2bcd3a6da7 (verified with md5sum)
Why a new block: our last SIGN is on rev 1.1 (576d895d), which is not CONTRACT-named and has no active SIGN, so gate v6 cannot carry it (am4). Checked rather than taken from CARRIED (P7i2_active.md L78).
- **Diff 1.1 → 1.4 on the knowledge row:** the structural changes (CG on G_{k−L} + δI, the τ legs {1e-4, 1e-6} with the 1e-8 leg dropped, tol 1e-4, caps, the cut and reading rule) are solver, theory and active matters. The only new cited numbers in our area are our own rev-1.1 W1 values, re-checked against item2.log (c018254f…): ê 0.0446 at L216 (e-hat 0.04462408), 0.97 at L73 (0.96962189), 0.996 at L107 (0.99584303), labelled "iterates, not u_L(δ)" (rev 1.4 L11). The k=550 φ statement (0.0903 L186, 0.0853 L207, then rising) is unchanged (L20). The toy iteration counts are labelled "Toy, not bench"; the 0.11 s/iteration is from P7_theory.md L719. The RUNS citation is L447 (p7r5_item2), unchanged. No new fact is relied on, and no design estimate is set against a measured fact. CARRIED L78 holds.
- **R-H0p (whole rev 1.4): PASS** on this row. NaN ρ̂₃₂ stays defect (o) on finished iterates (L16), not R. u_L(δ) is a labelled stand-in [truncation: δ and tol], not the theory's −G⁺ḡ; ê ≤ true value (E11 item 4); E12 for comparisons with L = 0 as the paired control. The prediction "f_δ grows with L at k = 500" concerns a new quantity (the cut fraction of the δ-solve), not values item2.log holds, so our rev-1 K1 does not return. The question is per-step (solver/operator); no ranking.
- **Rev-1.1 WORDING:** W1 applied (rev 1.4 L11); W2 applied (header now "RULES_AT: 1708912 HEAD: 2b17bf3", the author's own, L2).
- **Row:** R-H0b PARTLY_MEASURED (the decision quantity at k = 500 is not measured; the iterate values are cross-checks); R-H0b+ N/A; R-H2 PASS; R-H11 PASS (1 seed, CE, preliminary); R-H12 PASS (item2.log, results.json, a1late.py b4d53f1f…, toy md5s; every number has its line); R-H14 PASS; R-S1 PASS; R-S2 PASS. STRUCTURAL: none. WORDING: none new.

QUOTE: bs_optimizer/knowledge/RUNS.md | P7 rev 5.1 item 2, CE, published SOAP 0.025, seed 5, states k 500/550 (rule) and 400 (reported)
DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.
R-H0b: PARTLY_MEASURED
SIGN gate=P7i2 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H0b
ROW: PASS
SIGN gate=P7i2 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Knowledge row on P7i2 rev 1.5 (knowledge_admin:km3, fork of the calibrated master, 2026-11-30)
RULES_AT: e804811 HEAD: ec80287 FRAME_DIFF: read (CHARTER appendix since e804811: closed admin moves work into active; restart line ~400k; one node runs code / GPU node rule in the owner's wording; admin quality; one theory admin; self-dependent estimates flag-then-judge. None changes this row's items; the GPU node rule bears on the cost, checked below.)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_2018_active-admin_P7i2-lag-convergence-why-rev1.5.md md5 1b276ac94b72b0848569c2635efb4a59 (verified with md5sum)
- **R-H0p (whole rev 1.5): PASS** on this row. Per-step cause first (tm5: τ = 1e-4 measured the damping, the target, at k = 500). k = 500 is cited as a preliminary descriptive reading only, not re-read under the new rule (post hoc excluded). Non-finite → INVESTIGATE exit 8, never rewritten. 0.2 is a disclosed interim threshold, and the decision is conditional on it. u_L(δ) is a labelled stand-in.
- **k = 500 numbers (CHANGES 2), all match** solve.log ($SCRATCH/hn_logs/bso_P7i2/solve_k500/solve.log md5 a5b1f3109b87148d01e23513980e745b; out/results.json a601192afaeb29f036641d2b69313080):
  - τ = 1e-6: ê(5) 0.12545 (L129), ê(10) 0.55523 (L96), ê(30) 0.93024 (L202), baseline ê(0) 0.000843 (L63, L214).
  - τ = 1e-4 baseline 0.30504 (L137, W12-excluded per L211–213).
  - Iterations 2324–2693 and legs 415–457 s (L63, L96, L129, L202); replay 23.3 s (L17); 1.95e14 G-product flops in 2399 s (L215); q 0.0596 / 0.0768 / 0.1331 (L211–213).
  - Labelled preliminary and descriptive only.
- **k = 400 state (CHANGES 2): NOT_MEASURED holds.** θ_400 is replayed from the published-SOAP CE run (rate 0.025, seed 5, K 600), as item 2 did. Item 2 holds ḡ (m-K) and the replay check at k = 400: results.json item2/400 (md5 31fc66ff…, keys gbar, replay_check), item2.log L318 (L_D 2.6399560149, rel 0) and L321 (m-K). Item 2 at k = 400 has only undamped CG (L = 0 converged at 628 it, L331; lagged capped). No damped u_L(τ) or ê(L, τ) at k = 400 exists anywhere (RUNS p7r5_item2 L447, p7i2_solve_k500 L512; P7/P7i2 notes). Not a repeat.
- **Cost (CHANGES 4): PASS.** From k = 500's measured legs (≈ 0.17–0.18 s/iteration including root tests):
  - t6 = replay + d + λ_max ≈ 3 min, + 4 legs ≈ 29 min, + 2 re-reads ≈ 4 min (k = 500: 114 + 130 s) → ≈ 36–40 min.
  - t3 = 3 legs at ≈ 1.8× iterations ≈ 13 min each, + replay ≈ 1 min → ≈ 40 min.
  - Each expected label is under the ~1 h login-GPU class. The cap-bounded worst cases (94 and 77 min) exceed it, but the 60-min timeout rule makes a cut leg unresolved, never read. The total ≈ 4e14 flops matches 2 × 1.95e14.
- **Row:** R-H0b NOT_MEASURED (k = 400 decision quantity); R-H0b+ N/A (no design estimator against a fact); R-H2 PASS (ρ̂ is not read as R); R-H11 PASS (1 seed, 1 state, CE, preliminary); R-H12 PASS with wording; R-H14 PASS (new state, new rule); R-S1 PASS; R-S2 PASS. STRUCTURAL: none.
- **WORDING:**
  - K-W17: cite the k = 500 sources by md5 and line (solve.log a5b1f310…, results.json a601192a…; L63/96/129/202/214), not by path only.
  - K-W18: name item 2's k = 400 inputs: results.json item2/400 gbar and replay_check (31fc66ff…), item2.log L318/L321.
  - K-W19: the RUNS row for p7i2_solve_k500 (L512) is an auto row with no numbers; cite the log, not "RUNS row" (the knowledge read is pending, held while a run chain starts).
- **Knowledge debt (not written here):** the knowledge read for RUNS L512 waits. At this audit, s5c_readout13_ce_s5's gate check was running, so no RUNS write was made.

QUOTE: bs_optimizer/knowledge/RUNS.md | P7 rev 5.1 item 2, CE, published SOAP 0.025, seed 5, states k 500/550 (rule) and 400 (reported)
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), read at one new state under a rule fixed before its data.
R-H0b: NOT_MEASURED
SIGN gate=P7i2 role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km3 contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0b
ROW: PASS
SIGN gate=P7i2 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
(format only, knowledge_admin:km3, 2026-11-30, am4 request for gate rev7: rev 1.7 decision text; no verdict change)
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.

---

# P7i2 (contract of 2026-12-14, revises rev 1.7): knowledge audit (dispatcher fork of the knowledge expert, job 20261214-022702_P7i2_audit_39bf, HEAD f0458da)
Contract: bs_optimizer/active/inbox/2026-12-14_P7i2.md, contract_md5 c05bfb437d1fe98536ce62d2a5d1f0bf (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding)

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | Nothing measured at k = 400 with a damped solve or a converged projection.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: u_L with δ = τ·λ_max is a labelled stand-in [truncation: δ, tol] (L17), not the theory's step; ê is labelled an order-1 readout (L18); 0.2 is a printed label that decides nothing (L36).
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one state, no end-loss claim.

## First item, R-H0b: PARTLY_MEASURED, the contract's answer holds (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds. Opened: DF5, DF40, DF27 (grep lines), KG2 line, P7i2 solve_k500 results.json (md5 a601192a), P7r5 item2.log, the E9R contract and notes.
- k = 400, damped solve or converged projection: not measured. bso_P7i2/ holds only smoke_cpu and solve_k500; no k = 400 label in node/done.txt or RUNS.md. item2.log L374 and L408 give ê at k = 400 for unconverged CG iterates (0.9976 at L = 5 and 10; true residual 0.607, 0.949): a different object.
- DF5 as cited: ê = 0.1254536 / 0.5552342 / 0.9302367 at L = 5 / 10 / 30, τ = 1e-6, matches results.json.
- Depth numbers (L19): 6 → 50 = 1.34e-3 (L = 5) to 6.20e-3 (L = 30); f_δ 0.006328 → 0.006015 (5%), 0.008305 → 0.007382 (11%), 0.014908 → 0.012055 (19%). All match.
- E9R (not run; bso_E9R does not exist) reads P_mu at θ_150 and θ_500, not P_full at k = 400: no shared product. Its request to P7i2 (ê at a deeper projection beside 6 rounds) is met by the ladder.
- Products: reused item2 results.json (31fc66ff… checked), item 2's k = 400 record (r5_k400_dseq_F.pt 09ddf860…, the wrapper's pin) and state500; no saved ḡ or damped solve at k = 400 exists, so u_6, ḡ_6, ḡ_200 are new.
- R-H0c entry (closed/INDEX.md): P7 is on hold and revives when P7i2 is DONE; cited correctly.

## Other rows
- R-H0p PASS: outcomes change what §5.14(e) carries; no theory object is treated as a choice; the τ-spread is labelled "not an error bound".
- R-H0b+ PASS with W1.
- R-H2 PASS: no ρ̂ or R reading enters the rule.
- R-H11 PASS: "1 seed, 1 state, preliminary" (L33).
- R-H12 PASS with W2: state, md5s and commit 6699a9e (code_r17) named.
- R-H14 PASS: a new state and rule; the k = 500 run is cited, not re-read.
- R-H15 N/A: no comparison between optimizers. R-S1 PASS. R-S2 PASS.

## Wording (non-blocking)
- W1, L48–L49: the prediction bands come from k = 500. DF40's lag error e(L) (unconverged CG, another quantity) is 6.3 and 7.0 times larger at θ_400 than at θ_500 (0.2343 / 0.0369 at L = 5, 1.2583 / 0.1798 at L = 10), and DF41 has drift falling with k. Say so beside the predictions; a miss high would not be new information against DF40.
- W2, L19: the depth numbers are cited through E9R; name the run itself (bso_P7i2/solve_k500/out/results.json, md5 a601192a, commit 6bcdcdf).
- W3, L12: add DF27 (k = 400 lagged CG iterates, none converged) to the R-H0b answer.
- W4, L10–L14 and L74: the Needed? block has no "R-H0b products" line (WORKER_GUIDE §4), and Lookups names the two output folders without their contents. State them: per leg u_6, ḡ_6, ḡ_200; the ê ladder, f_δ, q, CG residuals; t6's L = 0 solve d, which t3 reads.

## Owed in the knowledge directory (not a contract finding)
- ASSETS.md planned rows for bso_P7i2/solve_k400_t6 and _t3 still name rev 1.7 and "running" and do not list the saved vectors.

---

# P7i2 (contract of 2026-12-14, closed from saved output): knowledge audit (dispatcher fork of the knowledge expert, job 20261214-050422_P7i2_audit_8fdf, HEAD 2100031)
Contract: bs_optimizer/active/inbox/2026-12-14_P7i2.md, contract_md5 3dfcbaa937eabfc0fa1ad187d702808d (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding)

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | A revised P7i2 run would make the same product a second time (R-H0b: one run).

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: u_L with δ is a labelled stand-in [truncation: δ, tol], ê an order-1 readout, the rounds a named truncation; no value is read as ê(L).
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one state, no end-loss claim.

## First item, R-H0b: PARTLY_MEASURED, the contract's answer holds (PASS)
- INDEX.md and ASSETS.md read by the expert this fork holds, DF62-DF76 re-read at HEAD by grep. DF72 and DF5 opened: no knowledge fact holds ê(L) at k = 400 with a converged or direct projection.
- DF72 is this run. Its ladder (L = 5: 0.688 / 0.556 / 0.422 / 0.327; L = 10: 0.887 / 0.843 / 0.793 / 0.734; gaps 0.095 / 0.059) matches the Result section. results.json md5 37a5580d7759d792eb486e3fa98f4108 checked on disk; u6, gbar6, gbar200 per lag and d_k400.pt are in out/tensors.
- No further run here, so no product is remade. The open reading is P7i2.m1's, which reuses these vectors.
- Cause of exit 5: node log L53 PROVENANCE CHANGED, done.txt exit=5; git diff 85244040..3d5dd19 over bench/ touches only d4_gain_split.py, d4_onestep.py, e9ru1_mem.py, as DF72 says.

## Other rows
- R-H0p PASS: an unresolved reading is stated as unresolved; 200-round values are "neither limits nor bounds"; the MISS-ROUTED line of Decision is withdrawn for its own stated reason.
- R-H0b+ PASS. R-H2 PASS (no R or rho reading enters). R-H11 PASS with W3. R-H12 PASS (run folder, md5, both commits through DF72). R-H14 PASS (no directory move). R-H15 N/A (no comparison between optimizers). R-S1 PASS. R-S2 PASS.

## Wording (non-blocking)
- W1, L19: "The leftover's effect on ê is not measured" is stale at k = 400: DF72 has |ê_200 − ê_6| = 0.361 at L = 5 and 0.153 at L = 10. Say "at k = 500".
- W2, L74: Lookups still says the task produces bso_P7i2/…_t3, which L60 withdraws.
- W3, L62-L66: the Result section reports values without "1 seed, 1 state, preliminary" (carried at L33 and in DF72).

## Owed in the knowledge directory (not a contract finding)
OWED: drop the planned ASSETS.md row of bso_P7i2/solve_k400_t3 (withdrawn) and re-point the two P7i2 covers of knowledge/SUMMARY.md "Unexplained differences" to P7i2.m1 | knowledge | none
