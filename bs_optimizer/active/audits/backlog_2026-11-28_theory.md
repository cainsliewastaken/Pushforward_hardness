# Theory audit: active/ backlog since stage 1a (59e7adf..HEAD), 2026-11-28

Auditor: theory admin (calibrated this session). Read-only. Nothing run, nothing committed.

Scope: `git diff 59e7adf HEAD -- bs_optimizer/active/{A1-T-asym.md,A1-T-rootlin.md,A1_reference_and_ladder.md,ON_HOLD_2026-11-28.md}` at HEAD 467fa1d. The writers were the main agent and the active admin, not this admin.

Theory reference for "R exact" on the bench transformer, now canonical: `theory/H1_removable_sources.md` (merged, md5 f2788f61dc4899e21a583f968982b9e4).
- tanh and softmax sources are removable under (N_LN) (Corollary), so for this model Theorem 3's $1/\max_ur_u$ is a **lower bound** on the radius (Theorem 3.2), not the radius: G′ fails at pole-type sources.
- The exact computation is $\hat m$ from the pole-cleared LayerNorm zeros, with $\{\hat m<1\}\subseteq R$ [exact, E1] and equality up to the boundary when G′ holds at the attaining LN (E2 for LNf; inner LN [open], decided per point by monodromy).

```
A1-T-asym.md                  FIX  (R-H0a: new text says the task "may start"; it is closed, C9)
A1_reference_and_ladder.md    FIX  (R-H2/R-H1 wording: "Theorem 3 gives the radius exactly" is wrong for this model; stale H1 v2 pointer; item 2 not struck)
ON_HOLD_2026-11-28.md         FIX  (same wording, 3 lines)
A1-T-rootlin.md (full audit)  FIX  (R-H1: compares the top linearised rate, which is mostly a removable tanh pole, with m̂; stale H1 pointer). R-H0a PASS: it is a computation
Nothing is still an estimate where the theory is exact: every root-test and linearised quantity in the changed lines is now a cross-check or the object of comparison.
```

## (1) Delta audit, line by line

### A1-T-asym.md (+3 lines, "## Audit (2026-11-28)")
- **R-H0a FAIL (wording).** The added text says "Contract v2: PASS from all four admins ... The derivation may start". A1-T-asym is the rubric's R-H0 worked example: its question (the $K_{\rm rt}$ and $\delta$ that let the root test locate the edge) is answered exactly by the source zeros. It is closed (`closed/README.md#c9`; A1 file, "Stage 1b" section). A file in `active/` that says the task may start contradicts that.
- **Fix:** add "Superseded: closed as C9 (R-H0a; owner 2026-11-28, 'Yes, use source zeros'). The v2 PASS was an audit error (calibration CAL20–CAL23)". Then move the file out of `active/` as the closure says (the closed and active admins' step).
- Unchanged context, noted only: "BEST_STEP Theorem 5 (root test)" conflates Theorem 5's limsup $\mathcal D$ with the finite-$K$ root test, which is an estimate.

### A1_reference_and_ladder.md
- **l.27 and l.37 (new):** "R is computed exactly along $d^*$ from the source zeros of BEST_STEP Theorem 3". **R-H2 FAIL (wording):** for this model Theorem 3 gives only the lower bound $1/m$ (Theorem 3.2), because G′ fails at pole-type sources (H1 Corollary). Replace with "from the exact LayerNorm source zeros $\hat m$ of `theory/H1_removable_sources.md` (Theorem 3 refined past removable poles; $\{\hat m<1\}\subseteq R$), with G′ checked at the attaining source; root test as a cross-check".
- **Item 1 (rewritten):** correct ($\hat m<1$, E1). Two updates:
  - cite `theory/H1_removable_sources.md` in place of the H1 v2 inbox path (moved to `theory/inbox/merged/`);
  - add that per-iterate certification is unaffordable (about 9 h per start). Iterates are feasible for the tracked zeros, and certification happens at 8 points per start and at the end point (contract v3 §6, theory B1).

  "Certified by argument-principle counts": now with H1 v3's sampling criterion, labelled not exact.
- **Item 2 (unchanged, not struck):** "today the edge is uncertain by up to about 9% in step size". This is the CAL22 error (an estimator's drift read as uncertainty in R). The "Stage 1b" section voids it, but the sentence still reads as a fact. Strike it as items 1 and 3 were.
- **Item 3 (rewritten):** correct. Rescaling is exact by homogeneity (Theorem 3.1, and H1 §3.2 for $\hat r_u$). Same pointer update.
- **New section "Stage 1b":**
  - "BEST_STEP Theorem 3 gives the radius exactly as $1/\max_ur_u(d)$" is **wrong** in general: that holds only under G′ (Theorem 3.3), and on this model G′ fails at tanh and softmax sources. Fix as for l.27.
  - "with $r_u$ in place of $\hat\rho$": use $\hat m$ ($\hat r_u$ over the LN sources), as items 1 and 3 already do.
  - "Condition (S) gives $\nabla r_u$": add "under (S), checked per point" (BEST_STEP §8).
  - Correct as written: "Its 24→32 drift is a property of the estimator"; item 2 void; the G′ test by residue and monodromy only; boundary branch points undecided.

### ON_HOLD_2026-11-28.md
- **l.104 (T-application entry), OH6 items 1 and 3:** "R from the exact source zeros of BEST_STEP Theorem 3". Same **R-H2 wording FIX:** add "as refined by `theory/H1_removable_sources.md` ($\hat m$), G′ checked at the attaining source; $\nabla\hat r_u$ under (S)".
- OH6 item 1's "the root test ... as a cross-check only" is correct. The Mangasarian–Fromovitz remark is unchanged and correct: homogeneity makes $-\bar d$ strictly feasible (Theorem 8 proof), and with $\hat r_u$ by H1 §3.6.

## (2) A1-T-rootlin: full audit of the rescope

```
VERDICT: FIX (no run is pending; it runs after A1 1b Phase A)
R-H0a: PASS — the question (where the linearised cap of F2/F8/`ceiling` lies relative to R) is not decided by BEST_STEP as a sign. It is answered by a computation: exact m̂ at the points, compared with the linearised rates. The contract computes it; it does not estimate R. Its value is to settle the status of F2/F8 (old facts that used the linearised cap), not a study of an estimator for later use: charter §2 already forbids the linearised cap as R
R-H1:  FAIL — "the ratio of the top linearised rate to m̂". The top linearised rate is in practice a tanh pole (tanh1 0.396 at θ_150 [F10]), i.e. an estimate of Theorem 3's r_u for a removable source, while m̂ excludes pole-type sources by construction (H1 §3.1). The ratio mixes two objects. Fix: report (i) linearised r_u against exact r_u, per source and per type; (ii) m against m̂ (Theorem 3 against H1), both exact; (iii) the in/out status of each capped step against {m̂<1}. The last is the question F8 needs
R-H2:  PASS — R exact (m̂, G′ checked); the root test only as a cross-check; G′-inconclusive points labelled "in {m̂<1} (a subset of R)"
R-H2a: PASS — linearised rates and the root test are the objects compared or cross-checks, never the edge
R-H2b: PASS — "Why the theory missed" now names cause (1) (both sides of M3's ratio are estimates)
R-H3:  PASS — the data (32-sequence batch against D) and the root-test orders are parameters
R-H6:  N/A — no design
R-H7:  PASS — runs after A1 1b Phase A validates srcR.py, and after H1 is merged (done). Update the pointer from the H1 v2 inbox path to theory/H1_removable_sources.md
R-H8:  PASS (with this prediction) — the cost per point is from contract v2 §9 (4 s per evaluation, 90 s per count); 10–40 points ≈ 0.3–1.2 h; to be re-projected in flops at the contract
R-H11: PASS — 1 seed, preliminary
R-H14: PASS — the rescope carries new content (owner decision, H1)
```
- **Note (for the knowledge and closed admins):** state which optimizer produced F2's state (step 105, rate 0.02). If F2 came from the bench re-implementation, a "published SOAP run of 150 steps" does not rebuild it.
- **Note:** if the batch is a subset of $D$, then $\hat m_{\rm batch}\le\hat m_D$ [exact: sequences do not share sources within the forward pass (A5), so $\hat m$ of a set is the maximum over its sequences]. For independent draws it holds only in distribution.

### Theory admin's prediction (written now, before any run; 1 seed, preliminary)

Basis: [T] theory, [F] facts, [E] Lemma E0, and this admin's frozen 1b predictions (`s1b_v2_theory.md`).

- **Mechanism [T].** At the leading tanh1 pole, the induced LNf pair is near-antipodal about the pole, so its inward zero lies a few percent inside the pole's modulus (H1 §4; P2b). The linearisation of the tanh input also has its own curvature error, of order $|z''/z'|\,|\tau|$, whose sign the theory does not fix. Net expectation: the exact edge $1/\hat m$ is inside the linearised edge.
- **At θ_150 on D:**
  - (top linearised rate) × $1/\hat m$ = **0.93 (0.88–0.97)** at $d_{\rm SOAP}$ (0.396 × 2.34);
  - **0.81 (0.77–0.85)** at the pcg2 start and **0.89 (0.84–0.93)** at the `lbmin` start. Both were capped at 0.999 of the linearised edge, so the linearised rate there is about 1.
  - **Both capped starts lie outside $\{\hat m<1\}$ (95%).**
  - Per source (fix R-H1 (i)): linearised against exact $r_u$ for tanh1 within 0.95–1.05 at $d_{\rm SOAP}$ (70%), with larger deviations at the capped starts.
  - $m$ against $\hat m$: equal (75%; P2b).
- **At F2's state** (step 105, rate 0.02, 32-sequence batch): the linearised edge is at or outside the exact edge, ratio 0.90–1.00 (70%). F2's reading "root R 1.15–1.3× linearised R" is predicted to be the order-8 root test's own upward bias (Lemma E0: the envelope bias grows as the order falls), not a property of R (70%). On $D$ in place of the batch, $\hat m$ is larger (more sequences), so the ratio falls further.
- **F8's capped points:** outside $\{\hat m<1\}$ on $D$ at most points (80%); on their own 32-sequence batch about half (50%). So F8's "capped" decreases very likely include steps beyond R, and F8 should not be reused as "capped inside R" (the consequence for A6 and A5).
- A miss is diagnosed under R-H2b: (1) estimator or stand-in, (2) object, (3) bug, before any theory gap is named.
