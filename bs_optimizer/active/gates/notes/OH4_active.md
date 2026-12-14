# OH4 audit, active role (job 20261214-054559_OH4_audit_1b2b)

HEAD: b8c110a1 (job). Contract: bs_optimizer/theory/inbox/OH4.md contract_md5=c97bbae129e0f37c6407b89d406dc45d (md5sum checked). VERDICT: BLOCK (one must).

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: Phi_G and Phi_D are labelled order-1 truncations, D3 a frozen-recursion model.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: D3 is called a design guard, not a statement about training.

## Checks (read only, no run)
- D1 and D2 re-derived: correct (zero-diagonal E has eigenvalues of both signs; M has unit diagonal on S).
- D3 re-derived with e = P^(1/2) f, m = P^(-1/2) mu: the recursion without transport separates in the eigenvectors of H; correct for the exact D = diag G_Q.
- The table and the three gaps (6.7e-3, 0.197, 8.08) match knowledge/facts/F6.md and its arithmetic; bench/xmodel.py gives both model columns the same gbar.
- knowledge/facts/F7.md, F9.md; knowledge/soap/SUMMARY.md L51; active/ON_HOLD_2026-11-28.md #oh4; closed/INDEX.md OH4 row; theory/inbox/2026-12-14_0010 ruling; node/swarm/tasks.py L153-158; the OH4 task record.

## Items
- R-H00 PASS (narrowly): decision, precision, effort small; the algebra is done. No current contract proposes a diagonal chooser (ruling L23), so the value is D3's reading of the diagonal stability bound, which OH2's settlement (a coupled stability prediction) needs.
- R-H0a-c and Needed?: PASS. R-H0p PASS: the diagonal model is named a truncation, not a property of SOAP.
- R-H5 PASS: new content (D1-D3), no run repeated. R-H6 N/A (no design). R-H8, R-H10, R-H13 N/A (no run).
- R-H14 PASS: on hold to drafted with new content; nothing returns to a directory. R-S3 PASS.
- Record accuracy FAIL (finding M1).

## Findings
M1 (must). L52 and "Done means" (L58). "F7 and F9's eta p lambda readings ... read them as lower bounds in the sense of D3" is not supported. D3's inequality, max_q p_q D_qq <= lambda_max(H), holds for the exact diagonal D of G_Q. F9 is a maximum over directions of eta p times a 4-reading sampled estimate of diag G, labelled noise-inflated in its title and at knowledge/soap/SUMMARY.md L51; a maximum of noisy estimates can lie above the coupled value, so it is not a lower bound. F7 is not an eta p lambda reading: it gives quantiles of x_k = a_k lambda_k / chi_k. As written, knowledge would record a bound that does not hold.
Fix: keep D3 for the exact diagonal; say F9's sampled readings bound the coupled value in neither direction; drop F7 from the sentence; "Done means" has knowledge take no relabel of F9 as a lower bound.

Not must:
N1. L38 "D-hat ... from 32 batches" is the current bench/xmodel.py. F7, from the same state and script, records 4 sampled-output readings, and the run's commit is not recorded. State the conflict.
N2. "Done means": signing sends the task to DONE (tasks.py L153-158), while the settlement stays unmet and the owner has not approved a closure (charter §8). Say the closed/INDEX.md row stays "on hold". The trigger that revived OH4 (A1 DONE) comes from the hold record "settlement is A1 stage 3's extension", which the 2026-12-14_0010 ruling (L52) replaced; say so.
N3. The decision's "no" is about choosing a step from a diagonal model's predicted decrease or stability. One clause should say it does not bar a diagonal or Kronecker preconditioner for the direction, judged with the coupled G (THEORY Proposition 5.10, §5.11a).

QUOTE: bs_optimizer/theory/inbox/OH4.md | F7 and F9's ηpλ readings are diagonal-model quantities: read them as lower bounds in the sense of D3, not as stability margins.
QUOTE: bs_optimizer/knowledge/facts/F9.md | (noise-inflated)

## Re-audit of the revision (job 20261214-060100_OH4_audit_9bdc)

HEAD: 023ae250 (job). Contract: bs_optimizer/theory/inbox/OH4.md contract_md5=b6b14eadd2375ed558d3382d34008310 (md5sum checked; revision 33ad2527 of 2d137c4a). VERDICT: PASS (no must).

### RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order-1 truncations and the frozen recursion model are labelled.
L191: "Anything about more than one step or about the final loss." Obeyed: D3 is a design guard, not a statement about training.

### Earlier musts (read against the revision's diff; no run)
- F9 as a lower bound (this note's M1, closed M2, knowledge M1): fixed. D3 keeps the bound for the exact diagonal of G_Q only, says a sampled estimate carries none; F9's values bound the coupled one in neither direction; F7 is dropped from the sentence; no knowledge fact is relabelled.
- "OH4 is then decided" (closed M1): fixed. Decided is the design rule; DONE covers the derivation task only; OH4 stays "on hold: inconclusive" in closed/INDEX.md and ON_HOLD #oh4 with settle and run conditions unchanged.

### Items
- D1, D2, D3 re-checked: correct. Table gaps match knowledge/facts/F6.md. THEORY.md:152, :158, :298 point at Theorem 2.3, the one-forward-product statement and Theorem 3.7 item 2.
- R-H00 PASS (narrowly, as before). R-H0a-c, R-H0p PASS. R-H5 PASS. R-H6, R-H8, R-H10, R-H13 N/A (no design, no run). R-H14 PASS. R-S3 PASS. Record accuracy PASS.

### Not must (carried, unchanged by the revision)
- L38 "D-hat ... from 32 batches" is the current bench/xmodel.py; F7, same state and script, records 4 sampled-output readings and the run's commit is not recorded. Neither D1-D3 nor the rule depends on the count: the contract already says each gap holds sampling error.
- DF78 and its saved directions are not in Lookups (knowledge W1); its diagonal is in weight coordinates and used as a direction, so it does not bear on the rule.

QUOTE: bs_optimizer/theory/inbox/OH4.md | So only a design rule is decided: no contract chooses a step on the diagonal model's prediction alone.
QUOTE: bs_optimizer/theory/inbox/OH4.md | those values bound the coupled one in neither direction and are not stability margins.
QUOTE: bs_optimizer/knowledge/facts/F9.md | (noise-inflated)
