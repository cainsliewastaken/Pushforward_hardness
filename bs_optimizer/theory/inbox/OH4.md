# OH4: the diagonal (weight-basis) order-1 account of SOAP, the design rule it allows, from derivation and saved records (OH4 stays on hold)

Drafted by the theory expert's dispatcher fork (job 20261214-054030_OH4_draft_4d78, HEAD 069a4600). Theory task: a derivation, no run, no code. Revived because A1 reached DONE.

**RULINGS (BEST_STEP, verbatim, the ones this task touches):**
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (best_step/BEST_STEP.md:21)
- "Anything about more than one step or about the final loss." (best_step/BEST_STEP.md:191, listed there as not claimed)

## Decision (R-H00)

- **Next decision:** may a contract choose a step from a diagonal (weight-basis) model's predicted decrease or stability, in place of the coupled product with G?
- **Precision:** yes or no. It needs either a guarantee for the diagonal model or a measurement that replaces one.
- **Effort:** small. Algebra on two quadratics and records already written; no run, no code.
- **Result:** no. No guarantee exists (D2), the saved readings are against it (below), and the coupled curvature along a given direction costs one forward-mode product (bs_optimizer/theory/THEORY.md:158). So only a design rule is decided: no contract chooses a step on the diagonal model's prediction alone. D2 shows that nothing guarantees it, not that it fails along SOAP's steps; the diagonal account of SOAP's step is neither adopted nor refuted, and OH4 stays on hold: inconclusive.

## Needed? (R-H0a–c)

- **R-H0a theory:** partly. Theorem 2.3 gives the order-1 error measure (bs_optimizer/theory/THEORY.md:152). Theorem 3.7 item 2 treats only G = G̃ diagonal (bs_optimizer/theory/THEORY.md:298), as a design guard. No statement there bounds what a diagonal model loses against the coupled one; D1–D3 below add it.
- **R-H0b knowledge:** partly. F6 is one state, one seed, output not saved (bs_optimizer/knowledge/facts/F6.md:1); why the diagonal model fails and how large the coupling is elsewhere are open (bs_optimizer/knowledge/soap/SUMMARY.md:86). BG2, a diagonal-G/S stand-in for the gain, disagreed at all 5 states it was read at (bs_optimizer/active/gates/notes/BESTGAIN_theory.md:392).
- **R-H0c closed:** tried. OH4 was held with a settle condition that is run when a contract uses a diagonal model to choose a step (bs_optimizer/closed/INDEX.md:19). That condition is not met by this contract and no such run is claimed.

## The premise (R-H0p)

The premise "a diagonal model can stand for SOAP's step" is what is tested. It is a truncation of G by structure class (all coupling between basis directions dropped), not a property of SOAP: that SOAP scales each basis direction separately does not make G diagonal in that basis.

## Derivation

Q is SOAP's basis (orthogonal), G_Q = QᵀGQ, D = diag G_Q, d a step written in that basis. Φ_G(d) = ḡ·d + ½ d·G_Q d, Φ_D(d) = ḡ·d + ½ d·D d. **[truncation: order 1 in the outputs; Φ_D also drops the coupling]**

**D1 (what the diagonal model gets wrong) [exact for the two quadratics].** Φ_D(d) − Φ_G(d) = −½ d·(G_Q − D) d. The linear terms cancel, so the whole difference is curvature between directions.

**D2 (no guarantee in either direction) [exact].** E = G_Q − D is symmetric with zero diagonal, so tr E = 0. If E ≠ 0 it has eigenvalues of both signs: there are steps where the diagonal model overstates the decrease and steps where it understates it. With M = D^{+1/2} G_Q D^{+1/2} on the support S of D (rows of a positive semidefinite G_Q with zero diagonal are zero), M has unit diagonal, and d·G_Q d / d·D d lies in [λ_min(M), λ_max(M)] with 0 ≤ λ_min ≤ 1 ≤ λ_max ≤ |S|. The diagonal form supplies neither end. So its accuracy is a property of the state and the direction, and only the coupled product or a measurement gives it.

**D3 (stability) [model: frozen linear recursion, order 1, no transport, P̃ = diag p in the basis; a design guard, not a statement about training].** With coupled G the recursion of Theorem 3.7 item 1 separates in the eigenvectors of H = P̃^{1/2} G_Q P̃^{1/2}, not in the basis directions, and is stable on range H iff η λ_max(H) < 2(1+w)/(1−w). Since λ_max(H) ≥ max_q p_q D_qq, the diagonal condition η p_q D_qq < 2(1+w)/(1−w) is necessary and not sufficient. So ηpλ read from the exact diagonal of G_Q is a lower bound on the coupled ηλ_max(H) and cannot certify a step as stable. A sampled estimate of the diagonal carries no such bound. With transport by a diagonal G̃ and coupled G the recursion does not separate this way; nothing is claimed for that case.

## Saved readings, read through D1

`bench/xmodel.py` gives both models the same ḡ, so (diagonal column − full column) = ½ d·(G − D̂) d, with G the Gauss–Newton product on 512 fresh sequences and D̂ a sampled-output diagonal from 32 batches. D̂ is not the exact diagonal of that G, so each gap holds sampling error as well as coupling. From F6 (bs_optimizer/knowledge/facts/F6.md:8, :9, :10; CE, rate 0.02, step 105, one seed, preliminary, log not saved):

| Step | diagonal − full predicted decrease | measured decrease | diagonal model's sign |
|---|---|---|---|
| SOAP actual | +6.7e-3 | +5.95e-3 | right |
| raw | +0.197 | −8.34e-2 | wrong |
| diagonal model's optimum | +8.08 | −3.73 | wrong |

On all three steps the full curvature along d exceeds the diagonal one (arithmetic on the fact's table).

**The open question of record, "does BG2's 5-state disagreement already settle the diagonal account?":** not as a measurement. BG2 reads a gain, not predicted against measured decrease, with one seed. It points the same way. The decision above does not rest on it: D2 is enough to refuse the diagonal model's prediction as the sole ground for choosing a step.

## What stays unmeasured, and the revive condition

How large d·G d / d·D d is along SOAP's own steps at other states, losses and seeds is not measured, and this contract does not measure it. F6's three numbers stay one-state, preliminary. F9's ηpλ values are maxima over directions of 4-reading sampled estimates of diag G, labelled noise-inflated (bs_optimizer/knowledge/facts/F9.md:1, :4). D3's inequality is for the exact diagonal of G_Q, so those values bound the coupled one in neither direction and are not stability margins.

**Revive condition:** a contract proposes to use a diagonal model's predicted decrease or stability to choose a step. It then runs the recorded settlement first: predicted against measured decrease at several states, both losses, 3 seeds, logs saved, diagonal and full-coupled models at orders n = 1, 2, … (bs_optimizer/closed/INDEX.md:19).

## Done means

The audit roles pass D1–D3 and the design rule. DONE then covers this derivation task only. OH4 is not closed or decided by it: it stays "on hold: inconclusive" on the OH4 row of bs_optimizer/closed/INDEX.md and at active/ON_HOLD_2026-11-28.md #oh4, with its settle and run conditions unchanged; its settlement (several states, both losses, 3 seeds, logs saved) is not done. No closure is proposed (charter section 8). No knowledge fact is relabelled. No run, no code.

## Predictions

None: no run.

## Lookups

closed/INDEX.md row OH4; active/ON_HOLD_2026-11-28.md #oh4; theory/inbox/2026-12-14_0010_theory-admin_A1-stage3-ruling.md; knowledge/facts/F6.md; knowledge/soap/SUMMARY.md; active/gates/notes/BESTGAIN_theory.md; bench/xmodel.py (read, not run).
