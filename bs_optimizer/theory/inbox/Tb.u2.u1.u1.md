# Tb.u2.u1.u1: is Tb.u2.u1's reading "the larger part of the group difference is θ_max" limited to N = 64, and why do the θ50 ratios differ between the groups?

Drafted by the theory expert's dispatcher fork (job 20261214-115839_Tb.u2.u1.u1_draft_68e1). Opened by `bs_optimizer/records/facts/tb_u2_ce1024.json`, difference 1. Decided by derivation and saved output: no run, no code. Unaudited. Muon is a reference point; no ranking. HEAD f832cbbd.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state: a stand-in. A Ritz value at degree k is a truncation.

## Restatement
Goal: the highest accuracy per flop, no bar. h = ρ50(Hc)/ρ50(H) (Hc the block operator with CE's output weighting H replaced by centring, a diagnostic) splits into T50/Tmax, with T50 = θ50^Hc/θ50^H and Tmax = θ_max^Hc/θ_max^H. So for the aux group (a) against the Muon group (μ), h_a/h_μ = (Tmax_μ/Tmax_a) × (T50_a/T50_μ). Tb.u2.u1 read at N = 64 that the first factor is the larger one. At N = 1024, k = 250 the two are about equal (4.33 and 4.58). This task asks whether that reading is one of N = 64 only, and what makes T50 differ between the groups.

## Decision (R-H00)
Next decision: whether Tb.u2.u1's item-4 reading is carried forward as a property of the two blocks, or only as a reading at its own (N, k); and whether the T50 difference gets a test.
Precision: yes or no, from which factor is the larger at each saved count at both sizes.
Effort: small (arithmetic on two saved logs; no run).
Result: **item 4 is a reading at (N = 64, k), and no test.** Only the Tmax factor is the same at every count. No decision reads the cause: Tb is done at (c) on both losses (`bs_optimizer/closed/INDEX.md`, row Tb).

## Needed? (R-H0a–c)
R-H0a theory: partly. H ⪯ ½C and the split of h are proved; the split between the blocks and the dependence on k are left to knowledge, and why H moves the two blocks' top eigenvalues differently is open (`bs_optimizer/theory/THEORY.md:229`). Nothing there bounds T50.
R-H0b knowledge: partly. DF104 has the split at N = 1024, k = 250 and notes that the factors are about equal (`bs_optimizer/knowledge/facts/DF104.md:19`). The split at the other counts of N = 1024 is in no fact.
R-H0c closed: not_tried. closed/INDEX.md has no entry for this cause. Tb.u2.u1 split h at N = 64 only.

## The premise (R-H0p)
"At N = 1024 the two factors carry about equal parts" is true at k = 250. It is not true at the other saved counts (item 1). So N is not what separates the two readings by itself.

## Derivation
**1. The split at every saved count.** From `$SCRATCH/hn_logs/node/tb_u2_ce64.log` and `tb_u2_ce1024.log` (the RITZ lines; θ50 = ρ50 × θ_max; CE, state 150, seed 5; 1 seed, preliminary; post hoc). Tmax_μ/Tmax_a is 4.60 at N = 64 and 4.33 at N = 1024, the same at every k.

| N | k | T50_a / T50_μ | h_a/h_μ | larger factor |
|---|---|---|---|---|
| 64 | 32 | 0.45 | 2.06 | Tmax |
| 64 | 64 | 0.74 | 3.38 | Tmax |
| 64 | 128 | 2.68 | 12.3 | Tmax |
| 64 | 250 | 1.80 | 8.26 | Tmax |
| 64 | 500 | 1.23 | 5.66 | Tmax |
| 64 | 1000 | 2.65 | 12.2 | Tmax |
| 1024 | 32 | 0.78 | 3.36 | Tmax |
| 1024 | 64 | 1.70 | 7.37 | Tmax |
| 1024 | 128 | 1.27 | 5.50 | Tmax |
| 1024 | 250 | 4.58 | 19.8 | about equal |

The Tmax factor exceeds the T50 factor in nine of the ten readings. h_a > h_μ in all ten. The T50 factor has no value independent of k in either run.

**2. Where the k = 250 reading comes from (N = 1024).** θ50 from k = 128 to 250: H μ 7.59e-4 → 4.74e-4 and Hc μ 0.264 → 0.159 (both fall by about 1.6, so T50_μ stays: 347 → 335); Hc a 0.0842 → 0.0768; H a 1.91e-4 → 5.00e-5 (falls 3.8 times). So the jump of T50_a from 441 to 1536 is the aux H solve's θ50 moving while its Hc partner does not. The H a solve is unconverged at 250 (Δ changes 35% from k = 64, residual 0.039; DF104). Hence T50_a at k = 250 is a number against its own solve and count, (G_H, g, 250), and no converged ratio is in the output.

**3. Why T50 differs between the groups: not derived [open].** θ50 is read from the Krylov space of one operator and g at one degree. H ⪯ ½C orders the eigenvalues of the two operators (so the ratio of their largest eigenvalues is at least 2), but it orders neither the eigenvectors nor g's energy over them, and the two θ50 belong to different Krylov spaces. No statement used here bounds T50 for either block. Item 2 locates the k = 250 number in one solve; it is not a cause. A converged θ50 would need the H a solve run to convergence, which no decision asks for.

## Reading rule
- Recorded as exact: nothing new.
- Recorded as preliminary, post hoc (1 seed, one state): the table and item 2.
- Tb.u2.u1 item 4, "the larger part of the difference is the normaliser", is read per (N, k): it holds at every saved count at N = 64 and at k = 32, 64, 128 at N = 1024, and not at (1024, 250), where the factors are about equal. It is not carried forward as a property of the blocks. What is the same at every count, within one size, is the Tmax factor (4.60, 4.33).
- DF86's and DF104's numbers are unchanged.
- Revive: Tb.u2.u1's triggers, unchanged: (T1) a design contract uses an iterative (CG or Krylov) or preconditioned solve on a block operator on CE and needs what limits its convergence; (T2) a design contract chooses the output metric of its operator on CE. The reading is then made on that design's operator, state, size and count.

## Done means
This note is signed; Tb.u2.u1.u1 closes from the saved output; the knowledge record takes the table and items 1–2 beside DF104, with "why T50 differs is open". No THEORY.md change: line 229 already leaves the split to knowledge and the cause open. No run, no code.

## Predictions
None: no run; every number above is post hoc.

## Lookups
Theory relied on: §2.8b item 1 and the Tb.u2.u1 bullet. Facts: DF86, DF104 (1 seed, preliminary). Saved output: the two logs in item 1 (`ce64/results.json` md5 d4ba40c4c0122e867d03bc5526c9bd8b, `ce1024/results.json` md5 31b413cf3197e6b924e207f6f7918e12, the same runs). Tried before: Tb.u2 (measured h), Tb.u2.u1 (split h at N = 64; left the cause open). Tb.u2.u2 split q, not h. Movement history: third task on this cause; new here is the N = 1024 output; no repeat of a failed attempt.
