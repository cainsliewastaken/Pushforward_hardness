# Tb.u2.u3: active audit (dispatcher fork of the active expert, job 20261214-120833_Tb.u2.u3_audit_086c, HEAD b131b43b)
Contract: bs_optimizer/theory/inbox/Tb.u2.u3.md, contract_md5 3ba21d6ec3f97f648317eba24448ff0e (md5sum checked). Not the author. The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u3.md
DECISION: whether the dependence of the restricted order-1 decrease on N gets a test of its own; answer "no test"

## Checked
- All 16 ratios of the table recomputed from node/tb_u2_ce64.log and tb_u2_ce1024.log: agree. theta_max, the theta50 ratios (2.53, 1.04), the rho50 ratios (2.55, 1.10), the residuals, the lower bounds and B (116.038, 258.291; bench/tb_u2_ritz.py L126-132) agree.
- Item 1: Delta*(g, G) is a supremum of affine functions, so convex; g and G over equal-sized disjoint parts average to those of D. Holds. For a block the range condition is Lemma 4.11's proof with Psi_x in place of Psi.
- Item 2: the leave-one-out mean identity, Jensen and exchangeability give E Delta*(N+1) <= E Delta*(N); E sup >= sup E gives the population floor. Holds; the statement for a CG-k iterate is correctly not claimed.
- Cites: THEORY.md L225 and L451, DF104.md L20, DF86.md L10, ASSETS.md L325 and L327, closed/INDEX.md rows Tb and Tb.u2.m1: all say what is cited, apart from N1 below.
- ys.draw (bench/yardstick_seq.py L78-86) draws CE tokens position by position across the batch, so the 64 sequences are not shown to be among the 1024: the contract's caveat stands.

## Row
- R-H00 PASS: decision, precision (yes or no; sign), effort small, result stated; arithmetic on two saved logs and two short proofs.
- R-H0a-c PASS (partly, partly, not_tried). R-H0p PASS (two problems, not one at two precisions; Delta_k is not a loss decrease).
- R-H5 PASS. R-H6 PASS (no threshold). R-H8 PASS (no run, no prediction owed). R-H10, R-H13 N/A. R-H11 PASS (1 seed, one state, preliminary, post hoc). R-H14 PASS (a new question on saved output; the cause is recorded open). R-S3 PASS (revive condition stated).
ROW: PASS

## Not blocking (for the merge into THEORY and knowledge)
- N1: Derivation item 4 says the DF28 and DF70 ray readings are "at capped scales". DF28's r_a is not cap-set (s_line 0.03061, decrease 2.9648e-02); r_mu there and DF70's four rays are. The reason for not reading them (different D size and F sets, unpaired) stands without that phrase.
- N2: item 3, second note: a small residual and a plateau do not bound the converged value (only B does from above). "The fall with N does not come from the count" should be recorded as a reading on the saved iterates: the count does not account for it up to the counts saved.
- N3: the THEORY bullet should say "does not increase" (item 2 does not prove a strict fall) and state that items 1-2 hold for a block or any subspace chosen without D.
- N4: B is used in item 3 without a definition: B = 1/2 mean over positions of (1/p_y - 1), the bound of THEORY §2.8b (Tb.u2.u1 item ii).

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u3.md | Result: **no test.** No decision reads the dependence

DECISION: Tb.u2.u3 closes from saved output with no run; audit row PASS
