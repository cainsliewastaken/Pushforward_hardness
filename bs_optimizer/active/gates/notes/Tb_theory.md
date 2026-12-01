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

---
# Tb rev 2, delta round (SWARM_SETUP §2a): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md`, md5 fbb1131ab1f110f97ac02cb526b528a6, 64 lines (rev 1: 6da1cc4c877c053c2d11e3b60f79380d). Not the author.
RULES_AT: 1919c28 HEAD: fe695f5 FRAME_DIFF: read (CHARTER: node approvals, "signed work moves at once", OH1v4_MSE node; SWARM_SETUP §0c standing jobs; none changes this row)
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule, or R8's step-level part is closed with one rule kept.
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | - **Next decision:** whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is closed with one rule kept.

RULINGS (verbatim, BEST_STEP):
- L191 "Anything about more than one step or about the final loss.": obeyed. QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | it explains the step at one pair; the rate dependence over training stays open (F17: one-step decreases do not predict end-loss effects here).
- L9 "The only cap is the edge of $R$.": obeyed. The line-searched values are capped at 0.999·ρ̂₃₂, labelled cap-set (E8). The s = 1 shares are a real-loss reading of Muon's actual step, not a theory step.
- L21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result.": obeyed. The restricted rays are labelled "[stand-in: order 1; block restriction]" and are never called d*.
OWNER QUESTION: none.

R-H0p: PASS (whole revision)
- The options (a), (b) and (c) are readings of one measured step about a design question. None treats a theory object as a design choice, and none calls an end loss theory or Muon a bar.
- QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | The split is a measurement of one step, not a theory result.
- Estimates carry their labels: ρ̂₃₂ "[truncation: finite K = 32, root-test estimate of R]"; rays are stand-ins; "cap-set, E8: ray length inside the estimate, not operator quality".

## Round-1 findings against the diff
1. R-H1 (shares at Muon's own scale): **fixed.**
   - QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | - **Shares at Muon's scale (s = 1):** share_μ = dec(d_μ)/dec(d), share_a = dec(d_a)/dec(d), interaction = dec(d) − dec(d_μ) − dec(d_a), all on F (2048 sequences, seed 31002); errors from F's per-sequence bootstrap.
   - d = θ_{k+1} − θ_k is captured from `run_muon` (`bench/bso.py` L521, md5 6e264a04… at HEAD), with d_μ + d_a = d checked to 1e-6.
2. R-H1/E8 (bind flags): **fixed** for the line-searched directions (s_line against 0.999·ρ̂₃₂, with the E8 label).
3. R-H2a (solve error against ±20%): **partly fixed, one text fix (finding N1).**
   - The bias direction is stated and correct at order 1: CG from 0 on PSD (G_D)_xx minimises Φ₁ over the Krylov space, so the iterate's order-1 decrease is at most the ray's.
   - The 64/250 snapshots are in `stepgap.cg`'s default snaps (`bench/stepgap.py` L94, md5 8d397113…), and the "unconverged ray" label is added.
   - E9 is a no-op, correctly: P_x g_D = P_x Jᵀ E/n lies in range(P_x Jᵀ) = range((G_D)_xx) exactly.
4. Cost: **fixed.**
   - Per state, 2 × 3.6e12 + 5 × (1.65e12 + 1.2e11) + 2.9e10 = 1.6079e13; × 4 = 6.43e13; + 6.2e11 replays = 6.49e13 ≈ 6.5e13. At 5.6e-12 s/flop that is 364 s. The arithmetic checks.
   - The theory note's 6.4e13 omitted the replays; the author is right.
5. R-H1b: **still a precondition before GPU.**
   - `stepgap.cg` calls `Gv(p, x, q)` on the full G_D (L106), and no group mask exists in `bench/a1s3_split.py` (dd0ce4ed…).
   - The rev 2 pre-run check lists exactly what the trace must confirm: P_x G_D P_x on input and output, g_{D,x} = P_x g_D, and d_μ + d_a = d.

## New findings (text only; diff-confirm)
- **N1 (R-H2a; blocking until fixed).** Outcome (a) uses the ray fraction, so the ray's solve error does enter the decision, against the contract's own sentence.
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | (a) aux share ≥ 0.5 at both states **and** d_a's fraction of r_a (scale removed) ≥ 0.5: the non-matrix group carries Muon's decrease with a good direction.
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | the s = 1 shares, which decide (a)–(c), do not use the rays.
  - The two are inconsistent. The fraction against an unconverged ray is biased upward (the contract's own statement), so it can only push wrongly toward (a), and the 64→250 change is "a convergence indicator, not an error bound".
  - Fix: "(a)'s fraction condition is read only where r_a is not labelled 'against an unconverged ray'; otherwise the condition is undecided and the outcome is (c)". Correct the sentence to "the s = 1 shares decide (b); (a) also uses the fraction of r_a".
- **N2 (label; non-blocking).** Muon's actual step at s = 1 may lie outside the root-test estimate.
  - The three root tests per direction already give ρ̂₃₂(d), ρ̂₃₂(d_μ) and ρ̂₃₂(d_a) at no extra cost.
  - Log whether 1 < 0.999·ρ̂₃₂ for each, and label any s = 1 share whose direction has ρ̂₃₂ ≤ 1 as "Muon's step left the estimate (E10 class (i) unclassified)", a reading of the real loss outside the region. It is a fact about Muon's step, not about the theory.

## Row (delta)
- R-H0: PASS. Decision (with the outcome → decision map), Needed? and Lookups are present.
- R-H00: PASS (my row; active's fix): the (a)/(b)/(c) map names the decision, the precision is ±20%, the effort is small to medium.
- R-H1: PASS (fix 1); N2 is a label.
- R-H1b: precondition before GPU (unchanged).
- R-H2: PASS.
- R-H2a: FAIL (N1, text-only).
- R-H3: PASS (iteration count and K = 32 are labelled truncations).
- R-H6: PASS. No new constants; ±20%, 0.5 and 0.3 are disclosed thresholds of an interim reading, with no design adopted from T-b alone ("no per-group rule is adopted from T-b alone (1 seed; F17)").
- R-H7: PASS.
- R-H8: PASS (cost checked); the prediction is below.
- R-H11: PASS (1 seed, preliminary).
- R-H14: PASS.

## Theory admin's prediction (rev 2)
- [exact, order 1 (DESIGN O1/O3; CG minimises Φ₁ on its Krylov space)] Each restricted iterate's order-1 decrease ≤ its ray's. Each direction's order-1 line-optimum fraction against its own ray is ≤ 1 when both are scaled by O4.
- [exact, identity] share_μ + share_a + interaction/dec(d) = 1 by construction. The check is the logged d_μ + d_a = d to 1e-6.
- Fact-based, not theory (MF1 and P6 aux sensitivity; F20's information-dominated split for SOAP), unchanged from round 1:
  - MSE k = 150 aux share ≥ 0.5 (55%);
  - CE 0.2–0.5 (50%);
  - |interaction| < 0.2·dec(d) (55%).
- Fact-based: at least one of the four ray solves is labelled "unconverged" at 250 iterations (60%; P7 item 2's CGLS residuals 0.12–0.21 on full G at L = 0). So N1's rule is likely to bind.
- Fact-based: Muon's s = 1 step lies outside {ρ̂₃₂ > 1} at k = 150 on MSE (50%), from MSE's early edge_lin.
- Cost: 6.5e13 flops (computation), about 6 min.
R-H0a: NOT_ANSWERED
SIGN gate=Tb role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H0a
ROW: FAIL
SIGN gate=Tb role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Tb rev 2.1, text-only confirmation (SWARM_SETUP §2a): theory_admin:tm (fork), 2026-11-30; `2026-11-30_T-b-muon-group-split-rev2.1.md`, md5 bd6935287df87ace04aeed5c4978969c, against rev 2 fbb1131a…
RULES_AT: 1919c28 HEAD: 0a17ea7 FRAME_DIFF: read (CHARTER node and "signed work moves" lines, SWARM_SETUP §0c; none bears on this row)
N1 CONFIRMED: (a) reads r_a's fraction only where r_a is converged and d_a is not cap-set, otherwise (c), and the Method sentence now says "The s = 1 shares decide (b) and (c) without the rays; (a) also uses the fraction of r_a, and only where r_a is converged"; R-H0p PASS on the whole rev 2.1.
- The other changes do not change the theory row's meaning:
  - closed's R-H9 wording;
  - E10 class (i) unless shown inside R (correct per ESTIMATORS E10 item 5);
  - N2's "left the estimate" label, as asked;
  - the 90%-interval straddle rule, which makes the outcome more conservative and stays inside ±20%.
- R-H1b stays a precondition before GPU.
R-H0a: NOT_ANSWERED
SIGN gate=Tb role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=bd6935287df87ace04aeed5c4978969c items=R-H0a
ROW: PASS
SIGN gate=Tb role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=bd6935287df87ace04aeed5c4978969c items=R-H0p,R-H2a

---
# Tb rev 2.2, text-only confirmation (SWARM_SETUP §2a): theory_admin:tm (fork), 2026-11-30; `2026-11-30_T-b-muon-group-split-rev2.2.md`, md5 8d32940bed856ac2b553a5ff10d6c772, against rev 2.1 bd693528…
RULES_AT: 1919c28 HEAD: d139462 FRAME_DIFF: read (unchanged since the rev 2.1 confirmation: CHARTER node lines, SWARM_SETUP §0c; none bears on this row)
CONFIRMED: the diff against rev 2.1 is only these, and nothing else changed in meaning; R-H0p PASS on the whole rev 2.2.
- L12's order: (a)'s reading and action first, the fallback to (c) last. The N1 gate is unchanged in content: the r_a fraction is read only where r_a has converged and d_a is not cap-set, and otherwise the outcome on that loss is (c).
- The cite E10 L101 → L102. At HEAD, ESTIMATORS.md L102 is E10 item 5's [exact] bullet, "so a non-finite loss after a finite real step can come only from the arithmetic", which is the right statement and line.
- The header, the Status chain and the CHANGES list.
R-H0a: NOT_ANSWERED
SIGN gate=Tb role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0a
ROW: PASS
SIGN gate=Tb role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0p,R-H2a

---
# Tb R-H1b theory-to-code trace: theory_admin:tm (fork), 2026-11-30; contract rev 2.2 md5 8d32940bed856ac2b553a5ff10d6c772
- Code, staged at $SCRATCH/hn_logs/held/Tb/code/bs_optimizer/bench/: tb_split.py md5 196477a583a30e22bcecc20940777a7e (726 lines) and run_tb.sh md5 4450e577c5efc795dc0cee10a7b193d5. Both are verified against the brief's prefixes and MD5SUMS.
- Installed and used: bso.py 6e264a04…, stepgap.py 8d397113…, a1s3_split.py dd0ce4ed…. TRACE.md was not relied on; every line below is from the code.
RULES_AT: 1919c28 HEAD: d0cc420 FRAME_DIFF: read (unchanged since the rev 2.2 confirmation)
R-H1b: s=1 shares | "**Shares at Muon's scale (s = 1):** share_μ = dec(d_μ)/dec(d), share_a = dec(d_a)/dec(d), interaction = dec(d) − dec(d_μ) − dec(d_a), all on F (2048 sequences, seed 31002)" | tb_split.py:548 d = θ_{k+1} − θ_k from the replay's captured pre/post step (:212–222, published run_muon via optimizer hooks); :551–563 d_μ = P_μ d, d_a = P_a d, abort if |d_μ+d_a−d|/|d| > 1e-6; :584–590 real per-sequence loss on F (SEED_F 31002, :65) at θ+d, θ+d_μ, θ+d_a, no rescaling ("scale": "Muon's own step, s = 1"); paired bootstrap :455–464; dec(d) ≤ 0 is flagged and goes to (c) (:113–115) | agree
R-H1b: groups | "Groups (charter §4's split, as P6): μ = the 2-D matrices Muon updates; a = the auxiliary Adam group" | :552 bso.muon_split (bso.py:466–472: Muon = b*.{q,k,v,o,w1,w2}; emb, pos, head and every non-2-D tensor go to aux, as P6's signed split), checked by name against the replay optimizer's two param_groups and the call-1 weights (:200–207, :553–554), and checked as a partition (:555–556) | agree (P6's published-practice split; emb/pos/head are 2-D but aux, as the contract and P6 define the groups)
R-H1b: published Muon unmodified | "published Muon (`muon.py` 94073fa1…, unmodified; `run_muon`, `bench/bso.py` L521)" | replay via bso.run_muon (:233), imported muon md5 compared with bso.MUON_MD5 = 94073fa1508c12445c0ffe369281d84b (bso.py:445; :245–246 flag); run_tb.sh:73 aborts if muon.py is not the pin; the schedule is checked per captured call (:262–263) | agree
R-H1b: E8 bind flags | "Bind flag per direction and state (s_line against 0.999·ρ̂₃₂); every capped value labelled "cap-set, E8: ray length inside the estimate, not operator quality"" | line_dir :472–507: smax = 0.999·ρ̂₃₂ (:487), line on A (SEED_A 31021) over (0, smax] (stepgap.line), bind = optimum at the grid end (:497), cap_set = bind or an into_S rescale (:499–501), the CAPSET label (:53, :501); s=1 inside-estimate check 1 < smax per direction (:498, :656–662) with the LEFT label (:55) | agree
R-H1b: restricted rays and residual labels | "r_x = −(G_D)_{xx}⁺ g_{D,x} with (G_D)_{xx}u = P_x G_D P_x u and g_{D,x} = P_x g_D … solver `stepgap.cg` (`bench/stepgap.py` L94), 250 iterations, snapshots at 64 and 250 … where the decrease changes by more than 20% between them, the fraction is labelled "against an unconverged ray (residual r)"" | :410–426 Gxx = mask(G_D mask(v)) by rebinding stepgap.Gv for the solve only, restored on exit; :612–626 operator checks (out-of-group norm, input masking bitwise, symmetry); :627–628 sg.cg(th, xD, P_x g_D, 250, snaps (64,250)); :631–636 order-1 decrease −(g_D·u + ½uᵀG_D u) and the true residual per snapshot; :641–645 converged iff |Δ order-1 dec| ≤ 0.2 between the first and last snapshot (CONV_TOL :68), else the UNCONV label with the residual; early CG stop flagged (:647–649); RAY_LABEL "[stand-in: order 1; block restriction] … never d*" (:57) | agree
R-H1b: (a)/(b)/(c) reading with N1 | "(a) aux share ≥ 0.5 at both states **and** d_a's fraction of r_a (scale removed) ≥ 0.5 … The fraction is read only where r_a is converged … and d_a's line optimum is not cap-set; where it cannot be read, the fraction condition is undecided and the outcome on that loss is (c)" | fractions :664–690: readable_for_a only if the ray converged and d_a.cap_set is False and a ratio exists; combine :103–171: a_ok = share_a placed ">= 0.5" and readable and ratio ≥ 0.5; b_ok = share_a placed "< 0.3"; outcome (a) only if a_ok at every state, (b) if b_ok at every state, else (c) (:142); the extra k=300 state when the shares differ by > 20% (:149–160) | agree
R-H1b: straddle rule | "a share whose 90% bootstrap interval (F's per-sequence bootstrap) contains 0.5 (for (a)) or 0.3 (for (b)) is not placed on either side; the outcome on that loss is (c)" | place() :95–100 on boot q05/q95 (:459–461; NBOOT 2000 full, :373); used for 0.5 and 0.3 at :111–113 | agree
R-H1b: nothing read outside the estimate unflagged | "an s = 1 share whose direction has ρ̂₃₂ ≤ 1 is labelled "Muon's step left the estimate (E10 class (i), unclassified)"" | s=1 shares are always read, and carry LEFT in s1.labels when 1 ≥ 0.999·ρ̂₃₂ (:656–662), carried into combine's per_state s1_labels (:122); line-searched values are kept in {ρ̂₃₂>1} by into_S, with a flag otherwise (:502–503); non-finite → class (i) label, exit 8 (:694–697) | agree
R-H1b: replay check | "the replay matches MF3's logged held-out values at steps 10 and 20 to 1e-6" | :288–309, absolute 1e-6 nats at steps 10 and 20 (REPLAY_TOL :69); usable only if it reproduces (:331); analysis refuses a non-usable replay outside smoke (:532–537); run_tb.sh:88–89 stops on exit 3 | agree (absolute reading, disclosed)
R-H1b: cost | "**Total ≈ 6.5e13 flops**" | cost() :388–393, series_flops convention; smoke at full sizes gives 1.318e13 per state (smoke/an_*_s*/results.json, two root tests per direction with no rescale) plus the measured replay 3.116e11 per loss, so about 5.3e13 in total (up to about 6.4e13 with one rescale per direction) | agree (at or below the contract's estimate; timeout limits in run_tb.sh:12 hold)
- Non-blocking (risk, for the coordinator and the code auditor): replay determinism.
  - The CPU smoke against P6's json as a stand-in MF3 refused correctly ("REPLAY DOES NOT REPRODUCE", |Δ| 0.033 at step 10; smoke/replay_ce_K600_vsP6.log:7). It compared CPU against GPU, so that refusal is expected.
  - On the node, a 1e-6 absolute match to MF3's GPU values needs cross-process bit-reproducibility with TF32 on. If it fails, T-b stops by its own rule.
  - Run the replay alone first (one lane, about 2 min) before the four analyses.
R-H1b: PASS
SIGN gate=Tb role=theory rule=R-H1b verdict=PASS by=theory_admin:tm contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H1b

---
# Format only (COORD term 2), no re-sign; verdicts unchanged. theory_admin:tm3 fork, 2026-11-30 16:19. DECISION copied verbatim from Tb_active.md L199; QUOTE added (ESTIMATORS E8, which Tb's cap-set labels rest on).
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
QUOTE: bs_optimizer/theory/ESTIMATORS.md | When several directions are each scaled to their line optimum inside a region and the region binds, their decreases compare how far each ray can go inside the region.
