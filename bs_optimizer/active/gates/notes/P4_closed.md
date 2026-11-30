# P4 rev 4 — closed admin c4 (closed_admin:c4), full audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md` (md5 f6e815315bbfa787c8ddf25b2ed1d756). Calibrated: PC1–PC12 passed. Earlier rounds by closed_admin:c3 (revs 1–3) are in git (commit 33517ea); this note covers the whole of rev 4.

RULINGS:
- L13 "The batch best step is the same formula with the expected objective given what the step sees ... (what a method with perfect memory could track)" — OBEYED: the reference is the batch best step (L4). I_K is named a stand-in for M1–M2's exact prior, not the conditional mean (L37).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — OBEYED: equal weights, no per-mode weights. E6's C/(1 + r/K) is a stated truncation fitted as a model ("a model to check, not a theorem", L45); r is "E6's model parameter, not a theory quantity" (L64).
- L9 / L19 (the only cap is the edge of R) — OBEYED: corners are capped at 0.999 ρ̂₃₂ (a1s3_split.py:157). The O4 readout is labelled "[truncation: R dropped ...]" and read as a model quantity where η* ≥ ρ̂₃₂ (L18, E10). The 0.999 margin note is the same as in P1_closed.md. Owner, 2026-11-29 (relayed by the main agent): the 0.999 guard is allowed, so this is settled.
- L21 "no partial sum is a result" — OBEYED: order-1 transport is a conditional reading, valid only inside M2's radius (L11–14).
- L189 (§8) "The per-mode form of the expected residual for cross-entropy" — OBEYED: Theorems 11–12 are "squared-error statements, used here at CE by analogy, as stated" (L44).
- L191 (§8) — not touched: one-step quantities only.
- Owner decisions: no bar (L66) — obeyed; OH1 hold — untouched (L67).

## R-H0p (whole contract) — PASS
1. The option is the memory horizon K, a design choice. The reading rule takes K at the largest Δ(K)/cost_reeval(K) from the measured capped curve, with no threshold.
2. Each part checked against the theory:
   - Δ(K) is a measured one-step decrease inside the root-test region: allowed.
   - The E6 fit is a labelled truncation, and the decision does not rest on r (L18, L22): allowed.
   - The window spreads limit the decision's reach; they are not used as error bounds (L30, L65): allowed.
   - The seen-batch bias E5 is stated, and a miss is read as E5 and E6 mixed (L28): allowed.
   - The r ≈ 5 branch (L23) is a model-conditional statement written before the run, not a theory result.
   - No estimator is taken for a theory quantity. No §8 claim is made.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** Nothing in closed/ concerns a K-batch memory. OH2/OH3 (transport on SOAP's EMA) are a different object, and P4 runs no transport (the transport line is a cost reading). OH5 and OH1 are untouched (no gain estimator). C9 and C10 are untouched.
- **R-H9: N/A.**
- **R-H14: PASS.** Rev 4 changed content (E10 labels, F8's within-path ratios, N1–N5). That is new evidence, not a loop.
- **R-H5: PASS.** Decision, Needed? and Lookups are present and accurate. Spot checks:
  - a1s3_split.py:107 `pool = sg.bso.make_pool(K)`, and :156–158 the corner cap at 0.999 ρ̂₃₂ with the 25-point line;
  - s150.log root-test times 1.73 s and 1.63 s;
  - F8's soapP_b / soapP_L 1.9 / 6.1 (CE 50) and 14.8 / 70 (CE 150);
  - F10's m 0.4087.
  - The cost arithmetic (71 × 6e11 ≈ 4.3e13 per state) checks out.
- **R-H1: PASS.** I_K, corner a (SOAP's direction at s_A, not its step), the readout's stand-ins (g_D, G_D, u = P0 I_K) and the batch convention are named.
- **R-H3: PASS.** E6's truncation goes on the fitted C and r; cost(K, k) has k as a parameter; nothing truncated is the target.
- **R-H4: N/A.** No baseline comparison; SOAP's states and directions are the object.
- **R-H11: PASS.** 1 seed, 2 states, CE: labelled preliminary in the fact name.
  - Non-blocking: K chosen from one seed is an interim design input; it must not be stated as final (charter §5.4) until it is replicated.

Non-blocking:
- (a) The K-choice above stays interim until replicated.
- (b) The 0.999 margin: settled (the owner allows it).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | I_K is the exact target that order-k transport of the same K readings approximates. It is not an upper bound on what a weighted memory can recover (closed admin).
QUOTE: bs_optimizer/closed/README.md | **Scope:** only the certification of the exact edge of R
SIGN gate=P4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0c
SIGN gate=P4 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS
