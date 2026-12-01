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
