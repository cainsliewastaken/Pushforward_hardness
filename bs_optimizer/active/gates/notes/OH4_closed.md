# OH4 audit, closed role (job 20261214-054559_OH4_audit_a472)

HEAD: b8c110a1 (job). Contract: bs_optimizer/theory/inbox/OH4.md contract_md5=c97bbae129e0f37c6407b89d406dc45d (md5sum checked). VERDICT: BLOCK (two must).

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "- No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order-1 truncations and the frozen model are labelled.
L191: "- Anything about more than one step or about the final loss." Obeyed: D3 is called a design guard, not a statement about training.

## First item
R-H0c PASS. OH4 is tried and on hold (closed/INDEX.md OH4 row; active/ON_HOLD_2026-11-28.md #oh4; knowledge F6: one state, one seed, output not saved). What differs: a derivation on two quadratics, no run, no settlement claimed. The revive condition quoted at L20 matches the current INDEX row. Theorem 3.7 item 2 (theory/THEORY.md) covers only G diagonal; the 2026-12-14_0010 ruling says no statement says the diagonal model is accurate. D1-D3 repeat no record found. No closed entry is contradicted.

## Row
R-H0p PASS on the closed row: the diagonal model is named a truncation; no run leaving R and no reference optimizer is read.
R-H9 FAIL (M1).
R-H14 PASS: closed (C4), back to on hold, held, proposed on the A1 trigger, now drafted with new content (D1-D3, BG2 cross-reference); not a stuck loop.
R-H5 PASS: no run or measurement repeated; Lookups present.
R-H1 FAIL (M2).
R-H3 PASS: Phi_G, Phi_D order 1; D3 frozen recursion, no transport, both stated.
R-H4 N/A: no baseline arm.
R-H11 PASS: F6 and F7/F9 readings kept preliminary (L40, L52).

## Findings
M1 (must, R-H9; L58, L14). The contract ends with "OH4 is then decided: the diagonal account is not adopted", and signing a theory contract with no run and no code sends the task to DONE (node/swarm/tasks.py, event "signed"; records.py maps it to status "done"). The settlement that the hold record requires is unmet, the evidence is one state and one seed, and the owner has approved no closure (charter §8). D2 is a worst case over directions: it shows the diagonal form gives no guarantee, not that it fails along SOAP's steps (on F6's SOAP actual step its sign was right). So what is decided is a design rule (no step is chosen from a diagonal model without the measurement); the OH4 account is neither adopted nor refuted. The text "closed keeps the revive condition on the OH4 row" does not say the item stays on hold.
Fix: Done means states that DONE is the derivation task only; OH4 the direction stays "on hold: inconclusive" in closed/INDEX.md and active/ON_HOLD_2026-11-28.md #oh4 with its settle and run conditions unchanged; "OH4 is then decided" is replaced by what is decided (the design rule).
M2 (must, R-H1; L52, L58). D3's inequality max_q p_q D_qq <= lambda_max(H) holds for the exact diagonal of G_Q. F9 is a maximum over directions of 4-reading sampled estimates of that diagonal, marked noise-inflated (knowledge/facts/F9.md; knowledge/soap/SUMMARY.md L51), so it is a stand-in that can exceed the coupled value; it is not a lower bound. F7 gives x_k = a_k lambda_k / chi_k, not eta p lambda. "Done means" would have knowledge record the reading as a lower bound. Same defect as the active note's M1.
Fix: keep D3 for the exact diagonal; say F9's sampled readings bound the coupled value in neither direction; drop F7 there; drop the knowledge relabel.

Not must:
N1. active/ON_HOLD_2026-11-28.md "Notes from the closed admin" OH4 item 6 asks which facts stand or fall (F7, F9 and the OH2 explanation). The OH2 account uses the with-transport bound eta p lambda < 2, and D3 claims nothing under transport: say that bound stays a diagonal-model statement and that OH2's coupled stability prediction is still missing (closed/INDEX.md OH2 row).
N2. The task record's hold trigger (task A1 DONE) is spent; after signing no machine trigger watches OH4. The run condition lives in the closed/INDEX.md row and the ON_HOLD entry only; say so.

QUOTE: bs_optimizer/theory/inbox/OH4.md | OH4 is then decided: the diagonal account is not adopted; its settlement measurement is not done and is owed only under the revive condition.
QUOTE: bs_optimizer/theory/inbox/OH4.md | F7 and F9's ηpλ readings are diagonal-model quantities: read them as lower bounds in the sense of D3, not as stability margins.
QUOTE: bs_optimizer/closed/INDEX.md | | OH4 | on hold |
QUOTE: bs_optimizer/knowledge/facts/F9.md | (noise-inflated)

## Delta audit of the revision (job 20261214-060100_OH4_audit_06aa)

HEAD: 023ae250 (job). Contract: bs_optimizer/theory/inbox/OH4.md contract_md5=b6b14eadd2375ed558d3382d34008310 (md5sum checked; diff 2d137c4a..33ad2527 read). VERDICT: PASS (no must; three notes).

### RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "- No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed on the closed row: order-1 quadratics labelled truncation; D3 labelled a frozen-recursion design guard.
L191: "- Anything about more than one step or about the final loss." Obeyed: D3 is not a statement about training.

### First item
R-H0c PASS. OH4 is tried and on hold (closed/INDEX.md:19; active/ON_HOLD_2026-11-28.md #oh4). The revision is a derivation on two quadratics plus a design rule, with no run and no settlement claimed. No closed entry is contradicted.

### Row
R-H0p PASS: the diagonal model is a named truncation; no run leaving R and no reference optimizer is read.
R-H9 PASS: earlier M1 fixed. L14 and L58 decide only the design rule; OH4 stays "on hold: inconclusive" with settle and run conditions unchanged; no closure proposed; the run condition at L54 matches the INDEX row.
R-H14 PASS: no move to closed/; new content since the hold (D1-D3, the design rule).
R-H5 PASS: no run repeated; Lookups present (see N3).
R-H1 PASS: earlier M2 fixed. D3 is stated for the exact diagonal of G_Q; F9's sampled maxima bound it in neither direction; F7 and the knowledge relabel are dropped.
R-H3 PASS: order 1, frozen, no transport, stated.
R-H4 N/A: no baseline arm.
R-H11 PASS: F6 and F9 readings kept preliminary.

### Findings
No must. Notes:
N1. L14 says no step is chosen on the diagonal model's prediction "alone"; L54 requires the settlement whenever a contract uses that prediction to choose a step. L54 and the INDEX row are the stricter and govern.
N2. After signing, the task record reads done while the direction stays on hold; the hold and its run condition live in closed/INDEX.md:19 and the ON_HOLD entry, which closed keeps.
N3. Lookups omit DF78 (A1 mop_ce, CE, four states, one seed, preliminary): the undamped diagonal operator's one-step F-loss decrease is below the SOAP operator's. It does not compare predicted with measured decrease, so it neither meets nor changes the settle condition; closed cross-references it on the OH4 entry at its next merge.

QUOTE: bs_optimizer/theory/inbox/OH4.md | OH4 is not closed or decided by it
QUOTE: bs_optimizer/theory/inbox/OH4.md | So only a design rule is decided
QUOTE: bs_optimizer/theory/inbox/OH4.md | so those values bound the coupled one in neither direction and are not stability margins.
QUOTE: bs_optimizer/closed/INDEX.md | | OH4 | on hold |
