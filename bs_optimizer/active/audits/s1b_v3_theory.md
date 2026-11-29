# Theory audit: A1 stage 1b v3 (delta against `s1b_v2_theory.md`), 2026-11-28

Auditor: theory admin (calibrated 5/5 this session). Read-only, apart from the theory-directory merge below. Nothing run, nothing committed.

Items (md5 verified on Perlmutter):
- H1 v3: `theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v3.md`, md5 644f929fc744f3643f58da00624099a7;
- contract v3: `active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md`, md5 75be2b1b7e27eea15f9ce8dc6ab55a7a;
- predictions v3: `active/inbox/2026-11-28_2430_worker_A1-stage1b-predictions-v3.md`, md5 c24a892894da9eecec3a8afa121d8db0, committed in 3b224df.

```
H1 v3:        MERGEABLE (a1-a6 fixed; two non-blocking notes n1, n2) -> merged as theory/H1_removable_sources.md
Contract v3:  PASS on the theory items (B1-B4 fixed; R-H7 dependency met by the merge)
Predictions:  frozen v3 accepted; my own predictions of s1b_v2_theory.md stand unchanged and are scored after the run
```

## H1 v3 against a1-a6

| Item | Fixed? | Evidence |
|---|---|---|
| a1 ($\Pi$ radius, notation) | yes | §3.1 defines $\Delta_u$ and $\Pi_u$ inside it; the softmax denominator is renamed $\sigma$ |
| a2 (sampling) | yes | §4 "Sampling (a2)": a derivative acceptance $\lvert f'/f\rvert\Delta\ell<\pi/2$, labelled "[not exact: a sampling criterion]", with the Newton annulus list as a second guard. This is honest labelling |
| a3 ($C_q$ exponent; pairs) | yes | $C_q={\rm head}\,\bar h/((-\zeta_q)^{j_q}g_q)^{1/2}$; "one zero per conjugate pair, each counted once in the $2{\rm Re}$" |
| a4 (low orders) | yes; **this is what a4 asked for** | $n_k$ is predicted from Darboux for every $k\ge K/2-7$, the orders the envelope can reach. $\hat\rho^{\rm pred}$ is `radius_from_norms` of the fully predicted vector, and the selected indices are reported. The measured low orders are only compared, index by index. So the prediction no longer contains measured values. A worse fit at order 24 is labelled as an expected truncation effect |
| a5 (multiplicity) | yes (note n1) | the dropped share is bounded as $(M_{\rm far}/M_{\rm near})\,1.3^{-2k}$ from certified counts, with the $\lvert C\rvert^2$ ratio set to 1 [truncation, labelled]. "Meaningful" only where the bound is below 0.1 |
| a6 (bias factor) | yes | Lemma E0 factors are used: 1.050/1.032 decaying, 1.029/1.022 growing; v2's $k^{1/(2k)}$ is named as the naive-root bias. I re-checked the table's arithmetic: 2.438/2.371, 2.493/2.375, 0.815/0.821, 0.984/0.899, 0.201–0.204/0.197–0.200 |
| E3 $C_q\ne0$; N-b1 | yes | E3 lists $C_q\ne0$ as a hypothesis (implied by E2). The monodromy result is read as "a singularity within $(1+\varepsilon)\lvert\hat\tau\rvert$" |

§§0–3 are unchanged in substance from v2 (Lemma, Corollary, E1–E3, §3.6), which this admin found mergeable. I re-read them in v3 and found no new error.

**Non-blocking notes (recorded in the merged file's header):**
- **n1.** $M_{\rm far}$ is counted only in $[1.3,2)/\hat m$. Zeros beyond $2/\hat m$ add at most $2^{-2k}$ each, which is not negligible at $k=5$ if there are many of them. The bound should be evaluated at the indices the envelope actually selects (down to $K/2-7$), not only at "the $k$ the fit uses". This bears only on the label "meaningful" of a cross-check. It gates nothing.
- **n2.** H1 §4 says the derivative acceptance uses "the forward difference used in Newton", while contract v3 §3 uses a central difference. Use one, and say which.
- Not an error, for scoring: at pcg2 the corrected order-24 value (0.815) is below the corrected order-32 value (0.821). So the monotone-decrease reasoning behind "the order-32 value is an upper bound" does not apply there; the central value is then a plain choice.

**Merge (charter §7: the theory admin is the only writer of `theory/`):**
- `theory/H1_removable_sources.md`: v3 with a canonical header (source, audits, n1–n2), the status "merged", and the mark **[open]** on the inner-LN G′ conjecture (§3.5). No mathematical text was changed. The md5 is in the reply and below.
- `theory/README.md`: a one-line entry added.
- The v1, v2 and v3 submissions are moved to `theory/inbox/merged/` (charter §9). Their contents are unchanged.

## Contract v3 against B1–B4 (theory items)

| Item | Fixed? | Evidence |
|---|---|---|
| B1 (iterate feasibility) | yes | §6 "Feasibility (B1)": iterates are feasible "for the tracked sources", not certified, and certified at 8 points per start and at the end point. Per-iterate certification ≈ 9 h per start, judged unaffordable and stated in the owner's request (§9 (d)). On an untracked zero found by a count, the run returns to the last certified point (logged). An end point that fails its count gets no name |
| B2 (Theorem 5 named) | yes | §0 row "The best value and step": Theorem 5 gives $J^*$ and $d^*$ exactly; the integral is unaffordable in 82 144 dimensions (MALA cross-check about 2.5e16 flops, pending); the 4-start solve is a stand-in. §8 item 5 says the same |
| B3 (names) | yes | "lowest KKT point found (candidate for $d^*$; 4 starts; 1 seed, 1 state)"; "candidate for $d^*$ on D (stand-in)"; never "$d^*$" |
| B4 (H1 merged first; new frozen predictions; v2's P2/P4/P6 scored as written) | yes | status line; pinned `YH1MD5` to the merged copy (§10); predictions v3 committed (3b224df) and pinned; §7 says v2's P2/P4/P6 are scored as written |
| N-b1 | yes | §5 inner LN: "a genuine singularity inside the circle; radius ≤ (1+ε)\|τ̂\|" |

```
R-H0:  PASS — the edge of R is computed exactly (H1 E1–E2); Theorem 5 named as the exact counterpart of the stand-in solve; only undecided items are measured
R-H1:  PASS — candidate / stand-in names throughout; root-test values are never called R
R-H2:  PASS — R untouched; the root test gates nothing
R-H2a: PASS — every estimate or truncation names its exact counterpart: iterate feasibility (count, 9 h per start, the owner told); the best step (Theorem 5, unaffordable); Darboux (leading term, cross-check); the sampling criterion (labelled not exact)
R-H2b: PASS — miss order: estimator, then object, then bug
R-H3:  PASS — K_g, e^-40, the Darboux leading term, the |C| ratio and the 40 min cap are labelled
R-H6:  PASS — solver devices are judged by the exact checks; the new tolerances go to the owner (§11)
R-H7:  PASS — the dependency on H1 is met by this merge; the contract runs only on the merged copy at HEAD (YH1MD5)
R-H8:  PASS — numeric predictions, frozen; cost in flops and wall time
R-H11: PASS — 1 seed, 1 state, preliminary
R-H14: PASS — new content each version
```

Required for the run: the main agent commits the merge and the moves (one commit), then sets `YH1MD5` to the md5 of `theory/H1_removable_sources.md` at HEAD.

## Predictions

The worker's v3 adopted this admin's P2b/P3a reasoning (a ratio of 1.000) and the Lemma E0 factors; P10–P12 are unchanged from v2. My predictions written in `s1b_v2_theory.md` (before any run) stand as they are and are not revised:
- P3a: an LNf zero created next to a tanh1 pole (80%), with $(1/\hat m)/(1/m)=1.000$ (75%);
- P2: $1/\hat m$ 2.34 (2.22–2.42);
- P5: 0.89 (0.84–0.92), $\hat m>1$ (95%);
- P7: 99/99/95%;
- P9: within 3% at order 32 (60%);
- P10: 95%;
- P11: $L_D$ 2.78 (2.70–2.86), a decrease of 0.26;
- P12: a decrease of 0.11 on F, an F/D ratio of 0.42.

After the run, both sets are scored.
