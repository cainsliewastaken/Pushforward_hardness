# Closed-admin audit: A2 contract v1

Contract: `active/inbox/2026-11-29_worker_A2-contract-v1.md`, md5 aba548ce228c561596229610e15fa079 (checked on Perlmutter, matches).
Role: closed admin. I did not write it. Read-only. Proportionate audit: my items only.

```
VERDICT: BLOCK (one reading-rule flaw, R-H0c "flawed by design"; the fix is one line)
```

## R-H0c first
- **C9: respected.** No root test is computed.
- **C10: respected, with a note.** Only the uncertified $m$ is used, labelled as such, and a step with $m\ge1$ is labelled "outside S (membership in R undecided)", never "outside R". That is correct.
  - Branch B says that whether $\hat m$ would separate the runs has, "given C10, the default ... no". This reads C10 too widely. C10 closes only the certification of the exact edge for **the reference step** in A1 1b. It does not close $\hat m$ for other questions. The right ground for the default "no" is decision value (charter §6), not C10. Non-blocking: reword.
- **On hold: respected.** OH2 is a different object (transport). OH4's diagonal model is excluded explicitly ($\eta p\lambda$ is not computed). OH1 and OH6 are checked. Nothing is settled or contradicted.
- **Not a repeat.** No fact gives $m$ at any MSE state. F2 gives only `edge_lin` at one seed and at non-failing rates. The difference (exact $m$ at failing-against-fine pairs) can change the answer, and the contract states it.
- **Flawed by design: FAIL (the branch rule).**
  - By exact homogeneity (Theorem 3.1), $m$ scales with the step. The failing run in each pair has a rate 1.2-1.25× higher, so at similar states its $m_B$ is larger by about that factor, trivially.
  - Branch A's first test ("the failing run's median $m_B\ge1$, and the fine run's is $<1$") can therefore be met by the rate ratio alone. For example, a fine median of 0.9 becomes 1.1 in the failing run.
  - The same pair then also meets branch B ("medians within 1.5× the rate ratio"). The branches overlap, and A is the one that would open a stage-4 design candidate. A result produced by the rate ratio alone would be read as "S separates".

## Required fix
1. Make the branches exclusive. Apply A only when the failing-to-fine ratio of median $m_B$ (and the gap in the fraction of steps outside S) exceeds what the rate ratio explains, i.e. beyond B's 1.5× rate-ratio band. Equivalently, compare $m_B/\eta_t$, or $m$ of the unit-rate direction. A pair that meets B is never read as A.

## Other items
- **R-H1: PASS.** S is named a subset, and $m\ge1$ is "undecided".
- **R-H3: PASS** (no truncation is used).
- **R-H4: PASS** (published SOAP, F1c settings).
- **R-H5: PASS** (Lookups present).
- **R-H9: N/A.**
- **R-H11: PASS.** Each pair is one seed and "preliminary". The pattern counts as a 3-seed result only if all three seeds agree.
- **R-H14: PASS** (A2: no moves).
- Non-blocking: the §3 trajectory reading is marked as an interpretation and routed to the knowledge admin. That is correct.
