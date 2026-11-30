# Gate note: Tb rev 1 (T-b, which parameter group carries Muon's one-step decrease): theory_admin:tm (fork), not the author, 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md`, md5 6da1cc4c877c053c2d11e3b60f79380d (47 lines). First full round. Sender COORD term 2 verified against the committed ROSTER.
RULES_AT: 1919c28 HEAD: e7bd726 FRAME_DIFF: read
- The frame diff is CHARTER's node lines (62316800, OH1v4_MSE node, "signed work moves at once") and SWARM_SETUP §0c (standing jobs). Neither touches this contract's theory.
DECISION: whether our design treats the non-matrix tensors (embedding, head, LayerNorm) with their own operator/memory rule or with the same per-tensor rule as the matrices.
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | **Next decision:** whether our design treats the non-matrix tensors (embedding, head, LayerNorm) with their own operator/memory rule or with the same per-tensor rule as the matrices (OH1 v4 and later designs apply one rule to all tensors).

RULINGS (BEST_STEP, verbatim; full list in $SCRATCH/hn_logs/held/masters/theory/RULINGS.md):
- L191 "Anything about more than one step or about the final loss.": obeyed. QUOTE below ("Nothing about the end loss is claimed (BEST_STEP L191)"); the readings are one-step ("one-step readings only").
- L9 "The only cap is the edge of $R$.": obeyed. Every direction is scaled inside {ρ̂₃₂ > 1} with the owner's 0.999 guard, labelled cap-set (owner P1 decision: k32).
- L21 "No frozen-kernel statements. … no partial sum is a result.": obeyed. The restricted rays are labelled "[stand-in: order 1; restriction …]", and the reference "never d*".
- L23 "No distributional form": not touched.
- Charter §1 / appendix L392 (no bar, no rankings): obeyed. Muon is "a reference point measured to understand why it works".
- Charter §4 (published Muon, its split): obeyed. QUOTE: "Groups: μ = the 2-D matrices Muon updates; a = the auxiliary Adam group (charter §4's split, as P6)." Nothing is moved between groups and muon.py is unmodified.
OWNER QUESTION: none.

R-H0p: PASS
- In BEST_STEP terms, the option (one rule for all tensors, or a separate rule for the non-matrix group) is a design choice, not a theory object.
- The readings are:
  - per-group shares of a reference optimizer's one-step decrease on F;
  - fractions of each group's order-1 ray restricted to that group's block of G_D, a labelled stand-in for the order-1 batch step, not the best step.
- No estimate is called the theory's quantity, and no end loss is read as theory. Muon is not a bar and not modified.
- The facts in the why question are verbatim from P6 rev 7.1 L9–L10 and MF1's label:
  - CE 1.4028 → 1.2105 gives 0.19;
  - MSE 13.4774 / 3.4709 gives 3.88×, so "about 3.9×";
  - lr_M at most 0.1045 / 3.26.
- The step-level qualifier is kept. QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | the split by group explains R8's rate dependence at the step level
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | Nothing about the end loss is claimed (BEST_STEP L191).

## Findings (to the author, one batch)
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | Each direction at its line optimum on A (1024 sequences, seed 31021) inside {ρ̂₃₂ > 1} with the 0.999·ρ̂₃₂ guard (labelled cap-set), scored on F (2048, seed 31002), as F20. Also Muon's actual step at s = 1.
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md | Shares: dec(d_μ)/dec(d), dec(d_a)/dec(d), interaction dec(d) − dec(d_μ) − dec(d_a); fractions dec(d_μ)/dec(r_μ), dec(d_a)/dec(r_a). Errors: F's per-sequence bootstrap.
1. **(R-H1, method; blocking) The "share of Muon's one-step decrease" is not computed on Muon's step.**
   - d, d_μ and d_a are each rescaled to their own line optimum. So dec(d_μ)/dec(d) compares two different scales, the shares need not sum to about 1, and "interaction dec(d) − dec(d_μ) − dec(d_a)" is not an interaction of one step. It is a difference of three separately optimised rays.
   - The why question is about the aux *rate*, and that is exactly what the line rescale removes.
   - Fix (minimal): define the shares and the interaction at Muon's actual step, s = 1 for d and for its two group parts as taken (d_μ, d_a at s = 1). Report the line-optimum readings separately, labelled "direction quality, scale removed": dec(d_x at s_line)/dec(r_x), plus each part's s_line (how far Muon's/aux's own scale is from its line optimum).
   - The stop condition's "dominant group" is then named from the s = 1 shares.
2. **(R-H1 / E8; part of fix 1) Binding.**
   - Where the cap binds a line-optimised direction, its decrease compares how far each ray goes inside the region, not the operators (ESTIMATORS E8, which the contract cites).
   - Fix: log the bind flag (s_line against 0.999·ρ̂₃₂) per direction and state, and label every capped fraction "cap-set, E8: ray length inside the estimate, not operator quality".
3. **(R-H2a; blocking) The restricted solve's error against ±20% is not stated.**
   - r_x is a 250-iteration CG/CGLS iterate. P7 item 2 measured CGLS relative residuals 0.12–0.21 for the full G_D solve (P7_theory.md, SCORED p7_item2), and the block-restricted G_μμ can be worse conditioned.
   - In order-1 terms the iterate's decrease is at most the ray's, so dec(d_x)/dec(r_x) computed against the iterate is biased upward (an upper bound at order 1; not guaranteed on the capped real loss).
   - Fix: state the direction of that bias. Report each restricted solve's relative residual and its order-1 decrease at 64 and 250 iterations (a1s3_split.py already snapshots at 64 and 250, L257). Label a fraction "against an unconverged ray (residual r)" wherever the order-1 decrease still changes by more than the ±20% between them. That change is a convergence indicator, not an error bound.
4. **(Text; R-H8) Cost counts 4 directions; there are 5 line-scaled directions** (d, d_μ, d_a, r_μ, r_a).
   - 5 × (1.65e12 + 1.2e11) + 2 × 3.6e12 ≈ 1.6e13 per state, so ≈ 6.4e13 total, still ≈ 6 min at 5.6e-12 s/flop.
   - The method says "CGLS"; the cited pipeline (a1s3_split.py L9, L257) uses stepgap.cg on G_D. Name the solver the code uses.

## Row
- R-H0: PASS. Decision, Needed? and Lookups are present.
- R-H00: PASS. The decision is a real design fork (one per-tensor rule vs a separate non-matrix rule); precision ±20% on shares; effort small to medium; the stop condition is bounded (≤ 3 states per loss).
- R-H1: FAIL (findings 1–2).
- R-H1b: precondition before GPU. No group mask exists in `bench/a1s3_split.py` (md5 dd0ce4ed…, L29 `split`, L155 `corner`, L257 the cg call on the full G_D).
  - The trace must show the restricted operator masking both the input and the output of the G_D product to the group, (G_D)_{μμ}u = P_μ G_D P_μ u, with g_{D,μ} = P_μ g_D. g_{D,μ} lies in range((G_D)_{μμ}) exactly, so E9's projection is a no-op here.
  - It must also show the capture of Muon's step d = θ_{k+1} − θ_k from `run_muon` (bso.py L521) and the split of d by group.
- R-H2: PASS. ρ̂₃₂ and cap-set are labelled; no estimate questions R.
- R-H2a: FAIL (finding 3).
- R-H2b0: N/A. T-b has no runs yet; it waits on MF3, whose P6 runs are scored in P6_theory.md.
- R-H3: PASS. Order 1, block restriction, the iteration count and finite K are all labelled as truncations.
- R-H6: PASS. 250 iterations, |A| 1024, |F| 2048 and ±20% are disclosed and interim; the decision is held equal across groups.
- R-H7: PASS. The open P7 solver-residual finding is addressed by finding 3.
- R-H8: PASS on the theory part below; the cost text is finding 4.
- R-H11: PASS. 1 seed, 2 states, preliminary, labelled.
- R-H14: PASS (new item).

## Theory admin's prediction
- [exact, Φ₁ with R dropped] Minimising over a subspace can only lower the decrease:
  - each restricted ray's order-1 decrease ≤ the full ray's;
  - each line-optimised d_x's order-1 decrease ≤ r_x's (r_x minimises Φ₁ over group x's subspace), so every line-optimum fraction is ≤ 1 at order 1.
  - On the capped real loss a fraction > 1 is possible only through higher orders or the cap. Each such case is classified, not read as "beats the ray".
- [computation] Cost ≈ 1.6e13 per state, ≈ 6.4e13 for 4 states, ≈ 6 min; timeout 30 min ample. Non-finite 0: inside the estimate a non-finite value is class (ii), a bug (E10 item 5).
- Fact-based, not theory (BEST_STEP L191; from MF1's aux sensitivity and F20's SOAP corners):
  - at s = 1, the aux group's share ≥ 0.5 at k = 150 on MSE (55%), and 0.2–0.5 on CE (55%);
  - |interaction| at s = 1 below 0.2 of dec(d) (60%);
  - line-optimum fractions: d_μ/r_μ 0.2–0.6 and d_a/r_a 0.3–0.8 at k = 500 (50%);
  - aux s_line > 1, i.e. the aux step shorter than its line optimum, at both states on MSE (60%);
  - the cap binds some line-optimised direction at k = 150 on MSE (65%).
R-H0a: NOT_ANSWERED
SIGN gate=Tb role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H0a
ROW: FAIL
SIGN gate=Tb role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
