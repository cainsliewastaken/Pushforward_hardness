# OH4 audit, knowledge role (job 20261214-054559_OH4_audit_442a)

HEAD: b8c110a1 (job). Contract: bs_optimizer/theory/inbox/OH4.md contract_md5=c97bbae129e0f37c6407b89d406dc45d (md5sum checked). VERDICT: BLOCK (one must).

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: Phi_G and Phi_D are labelled order-1 truncations, D3 a frozen recursion model.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: D3 is called a design guard.

## First item: R-H0b (already measured, made or planned?) - PARTLY_MEASURED
knowledge/INDEX.md and knowledge/ASSETS.md searched for diagonal, Kronecker, precondition. Matches:
- F6, F7 (one state, CE step 105, 1 seed, output not saved): the only predicted-against-measured readings of a diagonal model in SOAP's basis. Cited.
- DF1, DF2 (BG2, diagonal G/S stand-in for the gain, "agree: no"): cited through the gate note, not the facts.
- DF78 (mop_ce, published-SOAP states k = 150, 300, 500, 550, CE, 1 seed): diagonal, Kronecker and CG directions, measured one-step F decrease, saved directions_k*.pt and perseq_k*.pt under $SCRATCH/hn_logs/bso_Mop/ce/out/. NOT cited. It differs from OH4's question: its diagonal is diag of G_O in weight coordinates (bench/mop.py L267-L272, no rotation into SOAP's basis), used as an operator direction with a measured scale, not as a model that predicts a decrease. So it does not settle OH4 or change D1-D3 or the decision.
- F9 (max eta p lambda from 4-reading estimates of diag G): read by the contract, see M1.
No record found of d.Gd / d.Dd along SOAP's steps at other states, losses or seeds: the contract's "not measured" holds.

## ROW
- R-H0b+: N/A (no design estimate, no run).
- R-H2: FAIL (M1). The table's three gaps 6.7e-3, 0.197, 8.08 recomputed from knowledge/facts/F6.md L8-L10 and its sign column checked: correct.
- R-H11: PASS. F6 labelled one state, one seed, preliminary; the decision rests on D2, not on F6 or BG2.
- R-H12: PASS with W2 (run of F6 has no commit, stated by the fact).
- R-H14: PASS (held item, new content).
- R-H15: PASS with W3. No new difference between optimizers.
- R-S1: PASS (basis directions, not "modes"). R-S2: PASS except M1.

## Findings
M1 (must). OH4.md L52 and L58: "F7 and F9's eta p lambda readings ... read them as lower bounds in the sense of D3", and knowledge is told to take that reading of F9. D3's inequality holds for the exact diagonal of G_Q. F9 is a maximum over directions of a 4-reading sampled estimate of diag G, titled noise-inflated (knowledge/facts/F9.md L1, L4); such a maximum can lie above the coupled value, so it bounds it in neither direction. F7 holds no eta p lambda reading (quantiles of a_k lambda_k / chi_k). As written a false bound would enter knowledge. Fix: keep D3 for the exact diagonal; say F9's sampled readings give no bound; drop F7 from that sentence; "Done means" has knowledge take no relabel of F9. Same finding as the active note's M1, checked here against the facts.

Not must:
W1. Lookups and R-H0b: add DF78 and its saved directions (ASSETS row), with the difference stated above. Its damped diagonal row is a record outside its test; it is no evidence for or against OH4. The revive settlement can reuse the four states (DF8).
W2. L38-L40: "bench/xmodel.py gives both models the same gbar" and "32 batches" describe the current file. F7 (same script, same state) records 4 sampled-output readings and the run commit is not recorded. Say "the current file" and name the conflict. F6's three numbers are not reproducible from a saved log.
W3. "Done means": knowledge/SUMMARY.md L117 and knowledge/soap/SUMMARY.md L86 say "Why the diagonal model fails ..." is COVERED / on hold as OH4. This contract does not answer why (D1 names the term; F6's gap also holds sampling error), so OH4's closed/INDEX.md row must stay "on hold" and the bullet keeps that cover; if the task is moved to DONE with no held row, the gap loses its follow-up.
W4. THEORY.md:286 was Theorem 3.7 item 2 at the draft HEAD 069a4600; at HEAD that item is at L298 (theorem header L292).

QUOTE: bs_optimizer/theory/inbox/OH4.md | F7 and F9's ηpλ readings are diagonal-model quantities: read them as lower bounds in the sense of D3, not as stability margins.
QUOTE: bs_optimizer/knowledge/facts/F9.md | (noise-inflated)

# OH4 re-audit, knowledge role (job 20261214-060100_OH4_audit_3b60)

HEAD: fd2693a6 (job 023ae250). Contract: bs_optimizer/theory/inbox/OH4.md contract_md5=b6b14eadd2375ed558d3382d34008310 (md5sum checked). Diff read against the audited c97bbae1 (commit 2d137c4a -> 33ad2527). VERDICT: PASS.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: Phi_G, Phi_D labelled order-1 truncations; D3 a frozen recursion model, a design guard.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: D3 is not a statement about training.

## First item: R-H0b - PARTLY_MEASURED
F6, F7, F9, DF1, DF2 and DF78 as in the first audit. New since then: DF79-DF82 (INDEX lines read); none reads a diagonal model in SOAP's basis, predicted against measured. No planned ASSETS row makes d.Gd / d.Dd at other states. The contract's "not measured" holds.

## ROW
- R-H0p: PASS. Only a design rule is decided; the diagonal account is neither adopted nor refuted.
- R-H0b+: N/A (no estimate, no run).
- R-H2: PASS. M1 of the first audit is met: D3's inequality is kept to the exact diagonal of G_Q, F9's 4-reading sampled maxima are said to bound the coupled value in neither direction (facts/F9.md L1, L4), F7 is dropped from that sentence, and no fact is relabelled. Table lines facts/F6.md L8-L10 unchanged and correct.
- R-H11: PASS. F6 labelled one state, one seed, preliminary; the decision rests on D2.
- R-H12: PASS (the fact states commit not recorded; contract says log not saved).
- R-H14: PASS (held item stays held).
- R-H15: PASS. No new optimizer difference; the knowledge/SUMMARY.md gap stays unanswered and the OH4 held row stays.
- R-S1: PASS. R-S2: PASS ("nothing guarantees it, not that it fails").

## Warnings (not must)
W1 (stands). Lookups omit DF78 (knowledge/facts/DF78.md L12, L32: weight-coordinate diagonal of G_O used as an operator direction, measured one step, not a predicting model in SOAP's basis); it neither settles OH4 nor changes D1-D3. The revive settlement can reuse its states (DF8).
W2 (stands). L38 describes the current bench/xmodel.py ("32 batches"); F7 (same script and state) records 4 sampled-output readings and F6's run commit is not recorded.
W3. knowledge/SUMMARY.md keeps "COVERED: OH4" for why the diagonal model fails; once this derivation task is DONE that cover names the held direction, not an open task (node/FORMAT.md "COVERED: <open task id>"). Knowledge's page to keep; no change to the contract needed.

QUOTE: bs_optimizer/theory/inbox/OH4.md | so those values bound the coupled one in neither direction and are not stability margins
QUOTE: bs_optimizer/theory/inbox/OH4.md | No knowledge fact is relabelled.
