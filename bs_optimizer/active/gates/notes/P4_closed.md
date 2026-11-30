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

---
# Round 4: P4 rev 5 — closed admin c4 (closed_admin:c4), 2026-11-29
Contract md5 f09d0b9c6408c54b0d122604313b8d2a, the revision with the late-phase readout. The sub-audit started on e49d4c2c… and re-read the new version in full: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r4/P4.md`. I re-read L64–76, L120 and L140 myself; both findings are upheld.

RULINGS: L9/L19 OBEYED (both caps; the guard is allowed by the owner). L13 OBEYED (I_K is a named stand-in). L20/L189 OBEYED (no CE per-mode claim; equal weights are a design choice). L191 OBEYED (the late readout is "one-step readings (L191; F17)").

## R-H0p (whole contract) — FAIL
1. L72: "the measured transport-valid K (displacement m < 1 at both orders)", and L120: transport "shown valid".
   - m < 1 from the root test is an estimate with no error bound against R (L140, ACCOUNTS (7)).
   - At CE even DESIGN M2's lower bound "needs checking" (the contract's own L66: softmax denominator zeros).
   - So "valid" reads the estimate as the theory's radius. L65 already says the right thing ("not shown valid elsewhere").
   - Fix: "largest K with m < 1 at both orders (root-test estimate; transport validity not shown at CE)", at L72 and L120.

## Earlier findings (round 3)
- (a) K is interim until replicated: resolved (L27).
- (b) The 0.999 guard: settled by the owner.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** MEMORY_GAIN's T (the averaging window of the gain) is a different object from P4's K (re-evaluated batches). OH2, OH3, OH5 and OH1 are not run; C9 and C10 are untouched.
- **R-H9: N/A.** **R-H14: PASS.** **R-H1: PASS.** (L73 names corner d correctly, as F20's full-information order-1 direction, a stand-in.) **R-H3: PASS.** **R-H4: N/A.**
- **R-H5: PASS.** Spot checks hold: s500.log:15 m 0.113636; state md5s; cost with (K−1)·3F. The sub-audit's non-blocking line-number notes are in its file.
- **R-H11: FAIL.** L70: "By state (θ_150 early, θ_500 late), report: ...". The readout labels one state per phase, at one seed, as the early and late phase for P7. It carries no preliminary label, and it is missing from the fact label (L140).
  - Fix: label the readout "1 seed, one state per phase, CE; preliminary", and add it to L140.

Required fixes: R-H0p 1 (the "valid" wording) and R-H11 (the label).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | the measured transport-valid K (displacement m < 1 at both orders);
SIGN gate=P4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=f09d0b9c6408c54b0d122604313b8d2a items=R-H0c
SIGN gate=P4 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=f09d0b9c6408c54b0d122604313b8d2a items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 5: P4 rev 6 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 53774575ae44cadc2edc8aaed181fe70 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r5/P4.md`. I re-read L25, L31, L35, L49, L64, L75, L85 and L145–146 myself. Both findings below are upheld.

RULINGS: L9/L19 OBEYED. L13 OBEYED (I_K is a stand-in, L49). L189/L191 OBEYED. L64 no longer treats corner d as the room reference ("ratio to corner d").

## Round-4 findings
- R-H0p ("transport-valid"): **fixed.** The reading rules at L69, L70, L78 and L128 are reworded; the phrase survives only in the CHANGES history.
- R-H11 (late-phase label): **fixed** (L74, L147).

## R-H0p (whole contract) — FAIL
- L35: "Their spread is mostly E5's seen-vs-unseen bias, not Δ(K)'s error, so it limits nothing."
  - ESTIMATORS E5, and the contract's own L49, say the size and direction of that bias are open. So attributing the spread to it is unsupported.
  - Dismissing the spread leaves Δ(K) for K ≥ 2 with no error stated against the ±20% precision (L31).
  - Fix: state Δ(K)'s error by a stated method (e.g. the per-sequence bootstrap on F, together with the window spread as an upper envelope), or keep the window spread as a limit, as rev 4 did.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9, R-H4: N/A.** **R-H1, R-H3, R-H11, R-H14: PASS.**
- **R-H5: FAIL.** L146's "Facts used" lists only F20, F10, F8, F5 and F17. The body also rests on AF4 (L25), F2/AF1, F3, F16 (L75) and F18 (L64). L145's "Theory relied on" leaves out DESIGN M3–M4 and MEMORY_GAIN.md, which L85 cites.
  - Fix: complete both lists.
- Referred to the active admin (off-row), from the sub-audit:
  - By the code's counter, both states come to 0.9–1.6e15 flops, not L136's 0.7–1.1e15.
  - L137's wall time was not updated (about 16–24 min, tight against the 30-min timeout).
  - The sub-audit also corrects its own round-4 PASS on the rev-5 cost.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | Their spread is mostly E5's seen-vs-unseen bias, not Δ(K)'s error, so it limits nothing.
SIGN gate=P4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=53774575ae44cadc2edc8aaed181fe70 items=R-H0c
SIGN gate=P4 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=53774575ae44cadc2edc8aaed181fe70 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Retired (closed admin c4, 2026-11-30): P4 is merged into P7 as item 3 on the owner's decision (CHARTER L396, commit 265735c: "if this really is a duplicate of p7, then merge them"). Not a closure under charter §8. P4's open findings are carried and checked under P7 (P7_closed.md, round 6: fixed). No further gate for P4; the verdict below is the last one on P4 rev 6 and stays as the record.
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
