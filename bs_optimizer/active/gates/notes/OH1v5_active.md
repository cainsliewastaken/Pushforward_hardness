# Active admin audit of OH1 v5 rev 1, md5 936d44f28a5d6c180abad61d2491c88a (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: d4e5702 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md
DECISION: which memory component the next memory task targets: (T) the transport, (B) the basis rotation at refresh, or (H) the rest (drift beyond order 1, the λ stand-in). Also whether the full-GN transport is carried into the interim memory design.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Which truncation of the memory (DESIGN M2 transport: order 1, diagonal; M3 basis held fixed between refreshes; drift beyond order 1) supplies q, and does replacing the diagonal transport with the full Gauss–Newton product lower it?

First full round. md5 confirmed (936d44f2…, committed 4c80307). Frame diff 1919c28..HEAD read: CHARTER +3 lines (node approvals; signed work moves at once), SWARM_SETUP §0c. Neither changes this row's items.

## RULINGS (verbatim, from $SCRATCH/hn_logs/held/masters/active/RULINGS.md)
- BS L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level": contract L13 keeps OH1 v4's cap, 0.999·ρ̂₃₂ on xsep, labelled as the guard on the estimate (CH L391, L395). OBEYED.
- BS L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": L13 uses MEMORY_GAIN §7's ppool, one gain per tensor; Theorem 7 not used. OBEYED.
- BS L21 "no partial sum is a result": L44 transport order ktr = 1 labelled a truncation and a parameter. OBEYED.
- BS L191 "Anything about more than one step or about the final loss.": L61 end/floor is fact-based and "not read at 1 seed". OBEYED.
- CH L390 (divergence classes; "left R or unclassified", never "inside"): L54. OBEYED.
- CH L60 / L377 (finalized statements need derived constants; interim tests may hold a disclosed constant equal): L46, L74. OBEYED.
- CH L393 (lagged kernel allowed, labelled): not used (L13). N/A.

## R-H0p — FAIL
Restated in theory terms: the run measures parts of q, the error that M4's scalar-filter recursion adds per step (DESIGN M4, [exact for the recursion, hypothesis q_t ≥ 0]), for OH1 v4's filter, whose gain is the per-tensor pool g (MEMORY_GAIN Theorem 5, §7). Options (T), (B), (H) are claimed to be the components of that q.
1. **Option (B) is not a component of this filter's q (FAIL).** L4 lists "M3 basis held fixed between refreshes" as a supplier of q; L16 makes "(B) the basis rotation at refresh" a decision option; L42 measures a "refresh share". The gain in use is ppool, and MEMORY_GAIN Theorem 5 states: "It is basis-invariant. So it drops no basis rotation, needs no transport at a refresh". The code agrees: SOAP's published refresh rotates the filtered mean exactly (`soap.py` L274 project_back of exp_avg before the new basis; OH1 keeps the filtered mean in exp_avg, `oh1.py` L458), and `oh1.py` L279–281: "ppool's own readings are per-tensor sums, basis-invariant for orthogonal Q, so ppool's gain carries no such truncation". The only refresh effect on q is that the per-direction λ̂ is *permuted, not rotated* at a refresh (`oh1.py` L280, L285–288), and λ̂ enters only the diagonal transport (`oh1.py` L429–432: Tr = λ̂ · P(d_prev)). So a post-refresh jump in ν² − ς̂² is a transport (T) effect, and the "refresh share" stand-in would attribute part of T to a (B) that the theory says the pool does not have. R-H0a: this part of the question is answered by Theorem 5.
2. **D̂ is labelled as a defect it does not isolate.** L45/L78 call D̂ = |T_full − T_diag|² "the diagonal-truncation defect". T_diag as coded is λ̂ · d_prev in SOAP's basis, with λ̂ the pi1-averaged sampled-output diagonal (lamavg pi1, `oh1.py` L439–447). So D̂ contains the diagonal truncation, λ̂'s estimation error and its permutation at refresh, while L16 assigns "the λ stand-in" to (H). Name D̂ "the defect of the coded diagonal transport (diagonal truncation + λ̂ error + λ̂ permutation at refresh)" and move the λ stand-in out of (H).
3. **The proposer's gain prediction is labelled "[first order, M4]" (L60) but M4 is the scalar filter's recursion with the optimal gain and constant q, ς².** The run's gain is ppool's per-tensor g. The pooled identity Σ posterior = (1 − g)·tr P⁻ holds at g = g* = tr P/tr S, and to second order in g − g*, but the √q scaling of the level is the scalar-filter fixed point. Label it "[first order; M4's scalar fixed point applied to the per-tensor pool: truncation, equal-SNR within the tensor (Theorem 5's residual tr S·Var_S(χ)); constant q, ς² late]".
Everything else in the premise is sound: the cap is the edge of R estimated as OH1 v4 (L13); every q̂, D̂, N̂ is called a plug-in, never M4's q (L13, L74, L79); the full GN transport on xsep sequences is target-free, so the prior stays a function of 𝓘_{t−1} (L44; E2's remedy); end/floor is fact-based (L61); no bar or ranking; F20, P7 items 2/3 and the CE tie are restated with labels (L7–L10), checked against P7_theory and OH1v4_theory L233.

## Row
- **R-H00: FAIL.**
  - The why question (L4), the decision (L16–L19), precision (L20), effort (L21, medium, with a reason) and stop condition (L22) are present.
  - **No cancel branch.** L51 calls the OH1v4 MSE leg "an input, not a precondition", yet L53 says that if the MSE gain is not level "item 0 on MSE reads q̂ ≈ 0 and the MSE question becomes the gain's decay, not q". Then the 3 MSE arm-5 runs (2.9e14 of 3.2e14 flops, and a new node needing the owner's yes) would answer nothing on the decision. Likewise, M4's q_t ≥ 0 is a hypothesis (DESIGN M4): if CE item 0 gives a late q̂ ≤ 0 or shares outside [0, 1], arm 5 has no q to lower. The decision tree must say: arm 5 on a loss runs only after item 0 on that loss's v4 logs shows late q̂ > 0 resolvably; otherwise the run is not made and the reading is recorded.
  - **Precision claim (L20) not supported.** "Per-step means over 300 late steps give that" ignores autocorrelation. Snu_bar and Ssig_bar are means over a T-step window (late T median 56, OH1v4_theory L221; window re-set every tre = 50 steps, `oh1.py` L311–318), so consecutive q̂_t share most of their data. With windows that long the effective number of independent late readings is about 300/56 ≈ 5. State the SE method (batch means over non-overlapping windows, or an effective-N correction) and whether ±0.1 is reachable; same for the "2 SE" rule on D̂ − N̂_T (L19).
  - **Length.** 88 lines against SWARM_SETUP §2a's "about 60" (a guidance, not a hard item). The "Premises checked" block (L6–L10) answers the coordinator, and L88 is a note to the coordinator: move both out of the contract (they can go in the relay or INDEX). Code-audit items (L76–L80) can be folded into Method. Required for rev 2.
- **R-H0a–c / Needed? block: FAIL.** Present, but R-H0a (L25–L30) omits MEMORY_GAIN Theorem 5's basis invariance, which answers option (B) (R-H0p 1). R-H0b (L31–L34): the logs do hold what item 0 needs: per tensor and step, Snu_bar, Ssig_bar, nu2, sig2, g, nreset, T (`bso_OH1_v4_ce/ce_s5_a1.json`, steps_log[k].gain for 599 steps; schema GF_PP). But refresh steps are not flagged (derivable: k == 1 or k % pf == 0, `oh1.py` L821), and window re-set steps (nreset) must be excluded from q̂ differences; say both. Cite F6 (knowledge/soap/FACTS.md L118: the diagonal weight-basis order-1 model fails where the full GN quadratic passes; one state, preliminary) as the measured reason to expect a non-zero diagonal defect. R-H0c (L35): OH1 v1–v4 all ran trans = gnd (arm dict, `ce_s5_a1.json`); OH2/OH3 are a different object (transport on SOAP's fixed-β₁ average), and this task does not settle them. Correct.
- **R-H5: FAIL (accuracy).** Lookups present (L82–L88) with tried-before and what is different. But L87 "OH1 in active since the 11-29 revival" is wrong at HEAD. STATUS.json has OH1 on_hold_inconclusive ("superseded by the OH1v4 entry") and OH1v4 done. OH1 v5 is a new entry built on OH1v4's results, and it needs its own STATUS entry (the coordinator's). F6 missing (above).
- **R-H6: PASS.** Every OH1 v4 constant is disclosed and held equal (L46, L74). jsub 32 is reused for Ĝ. ktr = 1 is a parameter. The 2-SE thresholds are interim decision rules.
- **R-H8: FAIL.**
  - Costs recomputed, all correct:
    - CE: 600 × 262F × 1.51e8 = 2.37e13 flops; 446 s × 262/253 = 462 s ≈ 7.7 min.
    - MSE: 600 × 1083F × 1.51e8 = 9.81e13 per seed, 2.94e14 for 3 seeds.
    - Total 3.18e14.
  - The MSE wall's "T6-based 3 s/step" is the CE-T6 figure scaled by root-test rows (OH1v4MSE_active), not an MSE T6 measurement. Label it.
  - **Predictions.** L59's "q̂/ς² ≈ g²/(1 − g)" is not a test. With P̂⁻ a T-step window mean, q̂_t = P̂⁻_{t+1} − (1 − g_t)P̂⁻_t ≈ g_t·P̂⁻ plus the window drift, so at steady state it equals g²/(1 − g)·ς² by construction. Label it an identity of the plug-in, not a prediction. L60 needs the pool label (R-H0p 3).
  - The task answers a question the next memory design needs (L16), with no bar.
- **R-H10: FAIL (one line).** L47 runs the arm-1 reproduction smoke "at the new bench tree (c5dd2e7a)". The trans = gnf code change (L21, about 60 lines of oh1.py) produces a new tree, so the reproduction must run at the tree arm 5 runs on, after the install. The rest is correct: CE via runq on the login05 GPU; MSE needs the owner's explicit yes for a new allocation (L68; CH appendix 2026-11-30, the current approval covers only OH1v4_MSE, T-c and P6); smokes first.
- R-H13: PASS (REPRO OK, L71). R-H14: PASS (a new entry on new evidence, OH1v4's results; not a return of OH1 unchanged). R-S3: PASS (1 CE run + 3 MSE runs + CPU item 0).
- Non-blocking: L88 calls "whether the owner still wants (b)" an owner question. The owner decided (DESIGN §7, 2026-11-28) to test both transport estimators; (b) breaks M3 (DESIGN §4). State that (b) stays in the owner's test plan, untested here, rather than re-asking.

## Required fixes (one revision)
1. Drop option (B) and the "refresh share" as a q component. Cite MEMORY_GAIN Theorem 5 (basis invariance) and oh1.py L279–281 / soap.py L274. Move the λ̂-permutation-at-refresh effect into (T).
2. Rename D̂ as the defect of the coded diagonal transport (diagonal truncation + λ̂ error + λ̂ permutation), and take "the λ stand-in" out of (H).
3. Decision tree: arm 5 on each loss runs only if item 0 on that loss's OH1 v4 logs shows late q̂ > 0 resolvably (MSE: after the v4 MSE logs exist); otherwise no run, and the reading is recorded.
4. SE method with autocorrelation (window T ≈ 56, re-sets every 50 steps) for the shares and for D̂ − N̂_T. Say whether ±0.1 is reachable.
5. Label L59 as a steady-state identity of the plug-in, and L60 as M4's scalar fixed point applied to the pool (truncation, hypotheses).
6. Item 0: exclude window re-set steps from q̂; derive refresh steps from pf = 10.
7. R-H0a/R-H0b/Lookups: add Theorem 5 and F6; fix the movement line (OH1 on hold, superseded; OH1v4 done; OH1 v5 a new entry).
8. The reproduction smoke at the tree arm 5 runs on.
9. Cut to about 60 lines (move L6–L10 and L88 out; fold the code-audit items into Method).
10. Label the MSE wall as a CE-T6 scaled estimate.

## Owner questions
None.

R-H0p: FAIL
R-H00: FAIL
SIGN gate=OH1v5 role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=936d44f28a5d6c180abad61d2491c88a runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=OH1v5 role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0p,R-H00,R-H0a-c,R-H5,R-H8,R-H10
CONSOLIDATED: PENDING (theory note missing; knowledge note uncommitted; closed note committed d4e5702)
