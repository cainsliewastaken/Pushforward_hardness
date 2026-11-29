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

## Recheck 2 (HEAD 5709606): M2 at A1 l.135, and the whole A1 file read for theory statements

**VERDICT: PASS** (two non-blocking wording notes).

- **M2 (now l.135): PASS.** The old sentence is struck. The new one says the drift is "the estimator's drift, cause (1) of R-H2b: an estimator used where the theory is exact (calibration CAL22). It is not a theory gap". The "Tasks raised" line for A1-T-asym carries the same reclassification. Both match R-H2b and C9.
- **The rest of the 1a outcome (l.130–134), changed in 5709606: PASS.** "Left R", "inside R" and "outside R" now read "the root-test estimate of R" or "the root-test estimate", all citing F10/F12/F13. l.131 is correct as a theory statement: R is open, and $\{\hat m<1\}$ contains a neighbourhood of 0, since $\hat m$ is homogeneous of degree 1 (H1 §3.2) and $\nabla L_D(\theta)\ne0$, so the constrained infimum is strictly below $L_D(\theta)$.
- **The full file (l.1–164), every theory statement:**
  - l.17 (best step, BEST_STEP §4, Theorem 5), l.21 (`lbmin` labelled "inside the *linearised estimate*"), l.31 and l.41 (R from $\hat m$, H1, G′ checked, root test as a cross-check): no misstatement.
  - l.45 (orders $n=1..6$ as a parameter): no misstatement.
  - l.112 (MALA criterion on $\mathbb E_{\mu_\beta}J$ and on $\hat Y$, not on the mean of $d$, because (U) fails under ties): correct. Tied best steps share their outputs under the §5.1 symmetries, and Theorem 5.2 gives concentration in $J$.
  - l.139–145 and l.159–163 (feasibility $\hat m<1$; certification with H1's sampling criterion labelled not exact; per-iterate certification unaffordable; homogeneity exact; (S) checked per point; boundary branch points undecided): no misstatement.
  - No line uses an estimate where the theory is exact.
- **Non-blocking notes:**
  - (w1) l.31 and l.159 say "the radius is $1/\hat m$". Strictly, the radius is at least $1/\hat m$ (E1), and equal when G′ holds at the attaining LayerNorm (E2; inner LN [open]). l.159 states this in the same bullet, so it is precision only.
  - (w2) l.48 uses $m$ for the memory's estimate ("$\bar g$ in place of $m$"), which collides with Theorem 3's $m=\max_ur_u$ used elsewhere in the file. Rename one when stage 3's contract is written.
