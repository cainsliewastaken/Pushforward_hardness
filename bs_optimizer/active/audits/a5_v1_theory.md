# Theory audit: A5 contract v1 (2026-11-29)

Item: `active/inbox/2026-11-29_worker_A5-contract-v1.md`, md5 34bf42416837288d9f2d16ef4fa53073 (verified). Auditor: theory admin (done myself). Read-only, nothing run. Audited proportionately (charter §6).

```
VERDICT: FIX (one required item, F1: no linearised estimate in the grid top). Reading right; citations right with one label (F2); deferral of m(d) accepted under conditions. P1–P8 below.
```

## R-H0a (first): PASS. Is the reading $s_{\rm line}=\eta^{\rm line}_k/\eta_k$ right? Yes
- With weight decay 0, published SOAP's step is $\eta_k u_k$, and $u_k$ does not depend on this step's rate (`step_size = lr`·bias corrections; moments and basis are updated before the parameter update). So $s_{\rm line}(k)=\eta^{\rm line}_k/\eta_k$ **[exact]**, the same identity I confirmed for A3.
- F3's rise from about 1 to 8 over steps 485–585 is explained mechanically: $\eta_k=\eta_0(1-(k-1)/600)$ falls to 0.027, while $\eta^{\rm line}_k$ stays at about 0.2–0.4 of $\eta_0$.
- The re-framed question, whether the tail costs **end** loss, is correctly left to measurement (BEST_STEP §8).
- Correct: the stage-2 identity "$p\leftarrow p_{\rm old}+s_Cd$ equals this step's rate $s_C\eta_k$" holds **for this step**. Later states then depend on $s_C$, which is the point of stage 2.
- Note (n1): F3's $\eta^{\rm line}/\eta_0$ row is noisy (0.433 at 405, 0.160 at 485). Same-set argmins on a 45-point grid scatter, so "falls slowly" is a trend reading, not a fit. Stage 1's A/B pair measures this.

## Citations
- **BEST_STEP §3** (Theorems 3.1, 3.2): correct. $\{m<1\}\subseteq R$ and $m(sd)=s\,m(d)$; one $m(d)$ per checkpoint covers the whole grid, because only $s\,m(d)$ matters [exact].
- **§8**: quoted correctly ("Anything about more than one step or about the final loss").
- **§6**: listed as read but used nowhere. That is harmless; drop it or say what it is for.
- **TOOLS T1:**
  - item 1 (gradient through $S=\partial d/\partial h$) and item 3 (the Mangasarian–Fromovitz condition holds for an overall rate factor) are cited correctly;
  - item 4 (the family's best step is a stand-in) is cited correctly;
  - **item 2 needs $d(h^*)$ in the interior of R.** An unconstrained line minimiser of the real loss is T1's family-best step only if it lies inside R.
- **F2 (required label):** until $m(d)$ is checked, name $\eta^{\rm line}_k$ "the real-loss line optimum along SOAP's step (membership in R not checked)", not "T1's family-best". Once the addendum gives $s_A\,m(d)<1$, it may be called T1 item 4's family-best (inside $S\subseteq R$).

## R-H2a: deferring the exact $m(d)$ check while `srcR` is fixed — ACCEPTED, with conditions
- The decision does not need R:
  - stage 2 measures the end loss of the real trajectory;
  - stage 1's $G_{\rm tail}$ uses the real loss along the line, which is defined everywhere;
  - R changes only the label of $\eta^{\rm line}$ (F2).
- The exact computation exists (Theorem 3.2 with $m$) but cannot be run at a known cost now (`EvalTimeout`). So the charter §2 exception applies: state the cost or the blocker, which is done, and tell the owner. The addendum (3 evaluations, the farthest point per seed) closes it later.
- **F1 (required): drop `edge_lin` from the grid top.** `top = min(64, 0.999/edge_lin)` uses the linearised, batch-only estimate of R as a cap, which `closed/SUMMARY.md` l.23 forbids. It also bites: late `edge_lin` is about 0.05 or less, so 0.999/`edge_lin` is about 20 and can cap $s_A$ below 64. Use top = 64, and report `edge_lin` only as a cross-check.
- My prediction for the addendum: late steps are short, so $s_A\,m(d)=\eta^{\rm line}_k\,m(u_k)$ is predicted below 1 (inside $S$) at every late point (80%). Basis: [F] F2, $s\cdot$`edge_lin` ≤ 0.4 late (an estimate); [T] the invariance of $s\,m$.

## Other items
- R-H1: PASS (stand-in; stage 2 is labelled an oracle diagnostic, "not a design", mixing size and 32× information).
- R-H3: PASS. $G_{\rm tail}$ is labelled [truncation: one-step, additive, interpolated], and stage 2 tests exactly that truncation (P7).
- R-H6: the 0.0063 threshold is a decision choice tied to F1c's resolution, not a design constant. PASS.
- R-H8/R-H11: PASS with the predictions below.

## Theory admin's predictions (written before any run; [T] theory, [F] facts, [W] weak, no theory)

| # | Prediction | Basis |
|---|---|---|
| P1 | $\eta^{\rm line}_k/\eta_0$ at k = 105 / 305 / 505 / 585: 0.6 (0.4–0.9) / 0.3 (0.2–0.45) / 0.25 (0.15–0.4) / 0.2 (0.12–0.35) | [T] exact scaling to rate 0.025; [F] F3 at 0.02 (0.726 / 0.336 / 0.302 / ≥0.213) × 0.02/0.025, assuming the line-optimal rate is roughly a property of the state |
| P2 | $k_x$ = 445–525 per seed (median about 490) | [T] $1-(k-1)/600$ crosses $\eta^{\rm line}/\eta_0\approx0.25$–0.3 near $k\approx430$–460; [F] noise delays the "every later checkpoint" criterion (F3: 0.826 at 485) |
| P3 | $s_A$ at 585 = 7.5 (4.5–13), not pinned once F1 is applied | [T] $s=(\eta^{\rm line}/\eta_0)/0.0267$ with P1 |
| P4 | Same-set bias: 5–30% of the A-scored tail sum | [T] the optimism of a 45-point argmin on 1024 sequences; late line differences are smooth in $s$ |
| P5 | $G_{\rm tail}$ ÷ floor (B-scored, 3-seed mean): 0.02 (0.008–0.04), so it triggers stage 2 (75%) | [F] F3's biased 0.037 (floor ≈ 1.82 nats), corrected for bias (P4) and rate; [T] quadratic line model, gain ≈ $(1-\text{frac})\,D_{\rm line}$ with $\text{frac}=(2x-1)/x^2$ |
| P6 | Exact reproduction of F1c's held-out losses at all 3 seeds (85%); the main risk is the measure-only script touching the global RNG | [F] F1c's 42/42 exact matches |
| P7 | $\Delta$ = 0.1–0.6 × $G_{\rm tail}$; positive on at least 2 of 3 seeds (60%) | [W] BEST_STEP §8 decides nothing. Larger late steps add batch noise to later states, which the one-step sum ignores; the oracle's 32× data inflates the per-step gain |
| P8 | The decision rule (Δ ≥ 0.0063 on all three seeds) **fails** (55%) | [W] P5 × P7 straddles the threshold; low confidence |

A miss is first answered with "does this change what we do next?" (charter §6), then diagnosed under R-H2b.
