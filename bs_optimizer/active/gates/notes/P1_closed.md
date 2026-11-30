# P1 rev 9.1 — closed admin c4 (closed_admin:c4), full audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` (md5 e28c0d891de6ac5ef9a8653f52743561). Calibrated: PC1–PC12 passed (main agent, 2026-11-29). Earlier rounds by closed_admin:c3 on revs 1–8 are in git (commit 33517ea); this note replaces them for rev 9.1, a new decision.

RULINGS:
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — OBEYED for the cap (L10, L49–50: the step is capped at the fresh root-test estimate of the edge; the cap is not an option). Note: the 0.999 solver margin (L49–50) is a fraction of the estimate. It is 0.1%, below the estimate's own 1.1–12.5% spread (ACCOUNTS (7)), and no decision depends on it, so I do not count it as a fraction input. If the owner reads L21 strictly, it is one OWNER QUESTION covering P1, P4 and P5 together (all inherit it from a1s1b_red.py / a1s3_split.py:157). Owner, 2026-11-29 (relayed by the main agent): the 0.999 guard is allowed, so this is settled.
- L19 "The only cap is the edge of the region of convergence: 'there should be no ball or anything similar'" — OBEYED.
- L21 "No damping value, radius or fraction as an input... no partial sum is a result" — OBEYED: φ_k and the CG count are stated truncations (k and iterations are parameters); no partial sum is called the result.
- L23 "The metric is the expected loss on all the data" — OBEYED: held-out increases are reported as information effects (L30).
- L191 (§8) "Anything about more than one step or about the final loss" — OBEYED: the held-out loss next to SOAP is a fact-based side reading (L113), not called theory.
- Owner design decisions: cap = edge of R (E10) — obeyed; no bar (L96, L113) — obeyed; the OH1 hold — the owner is asked (L132).

## R-H0p (on the whole contract) — FAIL
1. What the options and readings claim. The options (fresh root test at order 12/24/32; carry every 5 or 10 steps) are methods of estimating the edge. That is E10's open item, not a theory object turned into a choice: allowed. The comparison is stated against ρ̂₃₂, not R (L62): allowed. Held-out increases are read as information effects: allowed.
2. The classification rule makes a claim the logs cannot support. L25: "(ii) Every step up to it lay inside both estimates." L28: "(ii-c) neither: a blow-up with every step inside R and no stand-in or numeric cause found. That contradicts the theory as the project uses it". Class (ii) is tested against ρ̂₂₄ and ρ̂₃₂, and L62–63 say "No error bound against R exists at these points". So "inside both estimates" is taken for "inside R" (an estimator taken for the theory's quantity). ESTIMATORS E10 item 5, verbatim: "A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of $\rho(u)$ with its error (or a check that the step was inside)." P1 logs neither. If ρ̂ overstates ρ(u), a step that left R lands in (ii), and an estimator fault can be reported as a candidate contradiction of the theory.
3. Minimal fix. At every event classified (ii), check that the step was inside R with a certified inner bound: η·|u| below 1/m̂(u) from `bench/srcR.py` ({m̂ < 1} ⊆ R, charter §2). It runs only at events; the proposer states its cost. Steps that pass go to (ii). Steps that fail are "unclassified: inside the root-test estimate, not shown inside R". Rewrite L25 and L28 to match.
4. Internal inconsistency, for the theory and active admins (R-H8): L112 gives "P(any class-(i) event ...) = 0 by construction", but class (i) is defined against min(ρ̂₂₄, ρ̂₃₂) (L24) while the step is capped at 0.999 ρ̂₃₂ (L49). A step with ρ̂₂₄ < η ≤ 0.999 ρ̂₃₂ is class (i), so the probability is not 0. L109 gives P(class (i) | divergence) = 80%, which also contradicts L112.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** C9: the closed scope is the study that stabilises the root test (asymptotics, the order needed for stability). P1 measures how much the step's loss depends on the R estimate it uses. That is allowed by charter §2 / R-H2a and by C9's "Superseded in part". C10: no certification. OH1: no memory, gain or transport, and the owner is asked about the hold. P1 rev 8's uncapped framing is withdrawn by the owner (L86).
- **R-H9: N/A** (no closure).
- **R-H14: PASS.** P1 comes back with a new decision (rev 9) on the owner's two new statements. The content changed, so this is not a loop.
- **R-H5: PASS.** Decision, Needed? and Lookups are present. Spot checks: the v2 results line 30 has 10.1750 / 12.2223 / 3.9863 and 90 / 577 / 127; t4.log line 33 has `edge=none ... end/floor 1.7589`; series_flops(24) = 72.0F at held/oh1/v3/PLAN.md:19; `a1s1b_red.py`, `stepgap.py` and `srcR.py` exist. The cost arithmetic (2.8e13 per run, 1.7e14 for six runs, 5 min per run) checks out.
- **R-H1: FAIL.** The object "inside R" in class (ii-c) is not what is computed ("inside both estimates"). Same finding and fix as R-H0p item 2.
- **R-H3: PASS.** Order k, CG iterations and K are parameters; nothing truncated is called the target.
- **R-H4: PASS.** Published SOAP at F1c's tuned MSE rate 0.015 (preliminary) runs side by side only; no per-flop verdict is drawn.
- **R-H11: PASS.** 3 seeds, MSE, one bench; the fact name carries "MSE preliminary".

Required fixes: (1) the inside-R check at (ii) events against 1/m̂ (R-H0p item 3); (2) L25/L28 wording to match. Forwarded to other admins: R-H0p item 4 (theory, active); the 0.999 margin (settled: owner allows it).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | (ii-c)** neither: a blow-up with every step inside R and no stand-in or numeric cause found.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
