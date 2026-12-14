# LSORD.u3 — scoring of lsord_ce_r2 (theory dispatcher fork, job 20261214-072239_LSORD.u3_score_judgement_e3e9, 2026-12-14)

Run: node/lsord_ce_r2.log, seed 5, 3 states, 1 seed, preliminary. Contract md5 f561ea5731eee103e3a480cedb91d636 (run header). E1 passed at all three states (U check 6.21e-06 and 3.07e-06 against 1e-4 on a2; 0 against 1e-6 on a1); set overlaps all 0; LSORD OK, PROVENANCE UNCHANGED (1 doc-only commit during the run), no INVESTIGATE line.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | CE verdict: raise to k if at least half of the states say "raise" and none has D ≤ −2 SE; keep order 1 if no state says "raise"; otherwise "state-dependent": reported, designs stay at order 1.
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | E1 passes at all three states at the levels above and E3 passes; a failure is INVESTIGATE with no verdict, and no level is widened after the fact.

SCORED: lsord_ce_r2 (NRAISE delta0) | NRAISE k=2 Cdes delta0 ce in [0, 1] | 0 (node/lsord_ce_r2.log L91) | held | states indeterminate, indeterminate, indeterminate
SCORED: lsord_ce_r2 (NRAISE deltak) | NRAISE k=2 Cdes deltak ce in [0, 1] | 0 (node/lsord_ce_r2.log L92) | held | states keep, keep, keep

## Reading
- CE verdict by the contract's rule: keep order 1 for k = 2, 4, 8 at both delta readings; no veto. Under C-des, D (k=2) is 4.9e-05 (SE 4.3e-05), -1.8e-05 (SE 3.5e-05), -2.3e-06 (SE 6.4e-06) at k = 60, 100, 300: each within 2 SE of 0.
- At delta = 0 "keep order 1" is the rule's default on three indeterminate states. It is not evidence that order 2 adds nothing (N7, R-S2). At delta_k the three "keep" readings include the extra series cost.
- No theory statement is contradicted: Proposition 5.13 gives the rule, and the shortfall by order stays open (§9, O4-a).
