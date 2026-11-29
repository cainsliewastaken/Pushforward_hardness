# Theory recheck of the active admin's backlog fixes (`git diff d308640 HEAD -- bs_optimizer/active`), 2026-11-28

Auditor: theory admin. Read-only, nothing run. Only the theory items of `backlog_2026-11-28_theory.md` are rechecked. HEAD is 987526f.

```
VERDICT: FIX (one item, new: a stale line that my backlog audit missed because it was outside the diff); every item asked for is PASS
```

| Item | Verdict | Evidence |
|---|---|---|
| A1 l.27 (R wording) | PASS | "$1/\hat m$ from the pole-cleared LayerNorm source zeros of `theory/H1_removable_sources.md` (Theorem 3 refined past the removable tanh/softmax sources, where G′ fails on this model; $\{\hat m<1\}\subseteq R$), with G′ checked at the attaining source; root test as a cross-check" |
| A1 l.37 | PASS | "$\{\hat m<1\}$ from the exact LayerNorm source zeros ... G′ checked" |
| A1 "What it means for 1b" items 1–3 | PASS | the H1 pointer is now the merged file; per-iterate certification is stated as unaffordable (9 h per start), with certification at 8 points per start and the end (B1); item 2 is struck, and its replacement says the drift is the estimator's (R-H2, CAL22); homogeneity of $\hat r_u$ by H1 §3.2 |
| A1 "Stage 1b" section | PASS | Theorem 3's $1/\max_ur_u$ is "only a lower bound here (Theorem 3.2)"; $\{\hat m<1\}\subseteq R$ (E1), with equality up to the boundary under G′ (E2 for LNf; inner LN [open], monodromy); (S) "checked per point"; $\hat m$ in place of $r_u$ |
| A1 "Tasks raised" and Status | PASS | A1-T-asym marked closed (C9), blocks nothing; A1-T-rootlin restated on $\{\hat m<1\}$ |
| A1-T-asym status and audit note | PASS | closed on the owner's decision; the v2 PASS is marked an audit error (CAL20–23); nothing starts |
| OH6 l.104 | PASS | "as refined by H1 ($\{\hat m<1\}$; G′ checked; $\nabla\hat r_u$ under (S))" |
| OH6 items 1, 3 (l.171, 173) | PASS | the same refinement; root test as a cross-check; the Mangasarian–Fromovitz remark is unchanged and correct (homogeneity, Theorem 8 proof; H1 §3.6) |
| OH1 note 6 | PASS | the cap from $\hat m$ (exact source zeros); the root test only as a non-blocking cross-check whose order is a parameter; the line-step and transport orders stay parameters with $k>1$ at least once (R-H3) |
| A1-T-rootlin, per-source comparison | PASS | Report (i) linearised against exact $r_u$ per source and type; (ii) $m$ against $\hat m$, both exact; (iii) in/out against $\{\hat m<1\}$. The "Needed?" block's R-H0a is correct: it is a computation. The subset rule $\hat m_{\rm batch}\le\hat m_D$ is stated with its condition. The θ_150 points are moved to 1b Phase A and cited there, not recomputed. The H1 pointer is the merged file |

**FIX (new, minimal):** `A1_reference_and_ladder.md` l.131 still reads "**M2 (ρ̂ unstable from 24 to 32, depending on the direction) is a theory gap.**" That is the CAL22 error (R-H2b: the cause is (1), an estimator used where the theory is exact). It was outside the backlog diff, so my backlog audit did not flag it.
- Strike the sentence, and add: "M2: the estimator's drift, cause (1) of R-H2b (calibration CAL22); not a theory gap".
- Optionally, A1-T-asym's title "(theory gap M2)" gets "(reclassified: estimator, C9)".

**Prediction addendum (R-H8; scope change: F2 now includes MSE at rate 0.01, and the θ_150 points move to 1b Phase A).**
- R depends only on the network, the state and the step, not on the loss or the targets (BEST_STEP §3). So the mechanism of my backlog prediction applies to the MSE states unchanged: induced LNf zeros lie inward of the tanh poles, so the exact edge is inside the linearised edge.
- **F2 at MSE (rate 0.01):** ratio (top linearised rate) × $1/\hat m$ = 0.90–1.00 (70%). Per source, linearised against exact tanh1 $r_u$ within 0.95–1.05 (65%). F2's order-8 root-test reading above the linearised edge is again the estimator's upward bias (70%).
- **F8's MSE capped points:** outside $\{\hat m<1\}$ on $D$ at most points (80%).
- **θ_150:** my backlog values (0.93 / 0.81 / 0.89; both capped starts outside, 95%) are scored against 1b Phase A's fact once it is merged.
