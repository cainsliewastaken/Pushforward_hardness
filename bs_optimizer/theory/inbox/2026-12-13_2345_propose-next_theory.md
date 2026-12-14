# Theory request: carry the R_V label of Lemma 4.12(3) into D4's next revision

Proposer: theory expert fork (propose_next job 20261213-234519_NONE_propose_next_eae1), 2026-12-13, HEAD 0effdd3.

## Gap
D4 rev 2.7 L12 calls Ĉ, and so P̂_c, unbiased "(exact)" for both arms' targets. Lemma 4.12(3) (theory/THEORY.md §4) says
that holds only for a weight independent of D. A3's denominator M is built with G_D on D's own inputs, so it carries a
term R_V that Ĉ and the jackknife (G_D held fixed) do not remove; §9 lists its size as open.
The D4 note asked for this label (theory/inbox/merged/2026-12-01_1321_theory-admin_D4-coupled-DX-and-Chat.md L38).
It is not in rev 2.7, and the D4 round of job 20261213-232335_D4_audit_34ac (D4_theory.md L436-L481) does not raise it.

## Decision value
Next decision: D4's stage 2 (opens or not). Precision: the contract's 20%. Order estimate of R_V, from the same note:
about 0.03 of A3's target at k = 150 (1 seed, preliminary; an estimate, not a measurement), so it changes a label, not the
method. Effort: one sentence in the revision D4 already owes for S-D4. No GPU, no new round of its own.

## Requested text (active proposer, at L12 of the next D4 revision, after "unbiased for Cov ε (exact …)")
"Exact for weights independent of D (A2's target and A3's Ĉ term in the numerator). For A3's M:
[open: an O(1/|D|) input-correlation term between G_D and x (theory/THEORY.md Lemma 4.12(3), R_V), not corrected by Ĉ or
by the jackknife; order estimate ≈ 0.03 of the target at k = 150]."

The Π_D x̃ factor in n is exact only where null(G_D) holds just the data-independent symmetry directions (ESTIMATORS E9).
The h term that S-D4 adds to D_X was not examined for R_V here.

No measurement is requested: at about 0.03 against 20% precision it would not change D4's reading. It is asked for only
if a later contract leans on A3's gain to better than that.

## Follow-up (job 20261213-234747_D4_followup_95a1, HEAD 436eb78)
Still open: the latest D4 contract in active/inbox has no R_V label, and no later D4 revision is committed. Routed to the active role as a request, to be carried into the revision D4 already owes for S-D4. Label only: no method change, no run, no new audit round asked.

```outbound
[{"kind": "request", "role": "active", "task": "D4", "item": "D4-R_V-label", "target": "bs_optimizer/theory/inbox/2026-12-13_2345_propose-next_theory.md", "text": "D4: in the next revision (the one owed for S-D4), at L12 after the 'unbiased for Cov eps (exact ...)' sentence, add the label: 'Exact for weights independent of D (A2's target and the C-hat term of A3's numerator). For A3's M: [open: an O(1/|D|) input-correlation term between G_D and x (theory/THEORY.md Lemma 4.12(3), R_V), not corrected by C-hat or by the jackknife; order estimate about 0.03 of the target at k = 150].' Label only; no method change, no GPU, no new round of its own. The 0.03 is an estimate, not a measurement."}]
```
