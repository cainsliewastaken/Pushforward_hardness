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

---
# Scoring of tb_smoke_ce — theory_admin:tm5 (expert fork theory2), 2026-12-01
RULES_AT: 6c6bc7d HEAD: 26642fe FRAME_DIFF: read (CHARTER appendix 2026-12-01: knowledge records every result, tests in parallel, the point of the secondary roles; SWARM_SETUP §0c L51 the theory admin routes every miss; none changes this scoring)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md md5 8d32940bed856ac2b553a5ff10d6c772 (current revision per active/inbox/INDEX.md L42)
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
Inputs read: $SCRATCH/hn_logs/node/tb_smoke_ce.log (.done exit=0), tb_smoke_ce_repro.log, $SCRATCH/hn_logs/bso_Tb/smoke_ce/{provenance.txt, replay/results.json, s150/results.json}.
Pass rule (contract L27, L45–L46; Tb_active.md RUN line L215, CARRY L236): the replay reproduces MF3 at steps 10 and 20 to 1e-6; a smoke of the exact command at one state printing the group norms of d, the s = 1 shares, the bind flags and the solves' residuals at 64 and 250; TB OK; provenance = installed code; stop on INVESTIGATE / NON-FINITE / replay miss.
Measured (tb_smoke_ce.log line numbers):
- Checks: GATE OK L1; TREE CLEAN L37; REPRO OK 1.3642 on login06 L38 (tb_smoke_ce_repro.log L1); CONTRACT OK L39; PINS OK (MF3 526f3cef, muon.py 94073fa1) L40; provenance scope md5s tb_split.py d7d41ec6, run_tb.sh 27e78cf3, stepgap.py 8d397113, bso.py 6e264a04 = installed files at HEAD (md5sum); PROVENANCE UNCHANGED L70 (2 doc-only commits); TB OK L71.
- Replay (L51–L52): REPRODUCES, |Δ| 0.0 at k = 10 (4.821674346923828) and k = 20 (4.053144454956055), other steps max |Δ| 0.0, saved states 150/300/500 0.0; usable True. TF32: replay/results.json settings.matmul_allow_tf32 True (image default, as the MF3 run), so the saved P6 states are MF3's bitwise; the analysis (s150/results.json settings.matmul_allow_tf32 False) draws D, F, A and evaluates every compared quantity at TF32 off inside one process, so no cross-precision comparison enters a decision (the S5COMMON TF32 judgement's failure mode, held-out at TF32 off against a value logged at TF32 on, does not occur here).
- Groups and split (L47, L55): 12 Muon matrices, 8 aux tensors (emb, pos, c1/c2, head, hb); |d| 5.891, |d_μ| 0.770, |d_a| 5.840; |d_μ + d_a − d|/|d| = 0. Captured state 150 at lr_M 0.03, lr_aux 0.12 (linear decay of 0.04/0.16), schedule ok (L48).
- s = 1 on F (smoke F = 128 sequences, YNF 128, NBOOT 200; s150/results.json s1): dec(d) −0.01320 (q05/q95 −0.0260, +0.0003); dec(d_μ) +0.01204 (0.0089, 0.0151); dec(d_a) −0.00456 (−0.0158, +0.0067); interaction −0.02068 (−0.0211, −0.0202). share_μ −0.912 [−4.38, 3.46], share_a 0.345 [−1.03, 2.25], interaction/dec 1.567 [−4.71, 6.07] (L56); precision_20pct_met False for all three.
- Lines on A (smoke A = 64; L59–L63): d s_line 0.514, d_μ 1.543, d_a 0.526, r_μ 0.0220 (bind True, cap-set True), r_a 0.0306; d, d_μ, d_a not bound, not cap-set, s = 1 inside 0.999·ρ̂₃₂ (ρ̂₃₂ 3.51 / 7.17 / 5.27); r_μ, r_a not (ρ̂₃₂ 0.022 / 0.045).
- Rays (L57–L58): r_μ residual 0.249 → 0.166, order-1 decrease 3.03 → 6.45 (change 0.53), norm 83.7 → 418.6; r_a residual 0.367 → 0.171, decrease 3.68 → 6.72 (change 0.45); both UNCONVERGED by the contract's 20% rule; operator checks: out-of-group output 0, symmetric to 1.7e-16 / 5.6e-16.
- Fractions (L64–L65): μ 1.098 (against an unconverged, cap-set r_μ; E8), a 0.564 (against an unconverged r_a); readable for (a): False for both. NONFINITE 0, FLAGS ['dec(d) <= 0 on F at s = 1'] (L68).
SCORED: tb_smoke_ce | pass rule contract L27/L46 + RUN plan: replay reproduces MF3 at k=10,20 to 1e-6, the L46 readouts printed, TB OK, provenance = installed code, no stop marker; tm rev 2 (fact-based): ≥ 1 ray unconverged at 250 (60%), NONFINITE 0 | replay |Δ| 0.0 (k=10, 20, all steps, states 150/300/500); L46 readouts printed (L55–L66); TB OK; md5s = installed; PROVENANCE UNCHANGED; NONFINITE 0; both rays unconverged (0.53, 0.45); FLAG dec(d) <= 0 at s = 1 (smoke F 128, unresolved q95 +0.0003) | held | mechanics, replay and provenance as specified; the flag and the ray state are judged below and stop nothing

## What the smoke shows and does not show
- Shows: the replay of published Muon reproduces MF3 bitwise on login06 at the image default TF32; the group split is exact; the masked operator stays in its group; the readouts, labels (E8 cap-set, unconverged ray, s = 1 inside the estimate) and the combine's dec(d) ≤ 0 → (c) gate (tb_split.py L123–L126) work on a real state; cost 8.3e11 at smoke size, 1.32e13 per state at full size (L66), inside the contract's 6.5e13.
- Does not show: any share, fraction or s_line at the contract's sizes (F 128 vs 2048, A 64 vs 1024, D 64; bootstrap 200 vs 2000); state 500; MSE. No number here is a fact about Muon's step beyond "smoke, 1 seed, state 150, preliminary".

## Judgements for the full-size stages
(i) FLAG "dec(d) <= 0 on F at s = 1". Not the uphill-prior finding of BESTGAIN/BGPRIOR: that finding is about our design's carried memory m⁻ (η̂*(u(0)) < 0, BESTGAIN_theory.md), while here Muon's own direction is downhill: d's line optimum on A is at s_line 0.514 > 0 with dec_F +0.0191 (q05 0.0123), and d_μ and d_a are each downhill at their optima (+0.0132, +0.0167). It is a scale effect plus single-step noise: Muon's s = 1 is ≈ 1.94× d's line optimum (and d_a's s = 1 ≈ 1.90× its optimum, d_μ's 0.65×), so the aux part overshoots and the full step lands near or past the far side of the line minimum; the negative interaction (−0.0207, resolved, q05/q95 both < 0) says the two groups' parts are not additive at s = 1 (their cross curvature adds to the rise). At state 150 a single step that raises the loss on fresh data is expected, not smoke-only: MF3's own held-out curve rises from k = 150 to 160 (2.8675 → 2.8705, ce_s5_l0.04.json hl). It is unresolved at smoke size (F 128, q95 +0.0003). Prediction for tb_ce at F = 2048, k = 150 (fact-based, 1 seed): dec(d) in [−0.020, +0.005] (60%), ≤ 0 (60%); then the combine gives (c) at that state by its own gate. It voids nothing: the outcome stays defined ((c)), as contract L15–L16 require.
(ii) "rays converged mu False, a False". The stages do not abort and do not read past it: tb_split labels each fraction "against an unconverged ray (residual r)" and sets readable_for_a False (L64–L65), and the combine then cannot reach (a) (contract L12: fraction undecided → (c)). The rays' norms grow with the iterations (r_μ 83.7 → 418.6) while ρ̂₃₂ along them is 0.02–0.04: CG is walking into the near-null tail of the restricted G_D (the same class as P7i2's lagged-tail finding), so 250 iterations at full D size are likely to stay unconverged (70%). The s_line(d_a) reading owed to the P6_aux_ce / P6_aux_mse WHY-OPENs (P6_theory.md L627–L628) does NOT use the rays at all: it is d_a's own line optimum on A with its bind/cap-set flags (tb_split.py LINE d_a; RES dirs.d_a.s_line), so it is usable from these stages whatever the rays do. Smoke value 0.526 (A = 64, not bound, not cap-set), at the edge of the [0.5, 2] reading rule.
(iii) share_μ < 0 and interaction/dec > 1 are ratios over dec(d) = −0.0132, a denominator that is unresolved and crosses 0 inside its bootstrap interval (−0.026, +0.0003); their intervals span ~[−4, +6]. They mean nothing at smoke size, and at full size they mean nothing wherever dec(d) is not resolved positive (E12 (a) 1: a ratio is decided by its contrast only when the denominator is resolved > 0). The numerators are the readable quantities: dec(d_μ) +0.0120 (resolved), dec(d_a) −0.0046 (unresolved), interaction −0.0207 (resolved).

## Prediction for tb_smoke_mse and the full stages (fact-based, not theory, BEST_STEP L191; seed 5, preliminary)
- tb_smoke_mse: replay reproduces MF3-MSE (mse_s5_l0.04.json) to 0.0 (90%, same code path and image); TB OK (85%); NONFINITE 0 (90%); ≥ 1 ray unconverged (80%); Muon's s = 1 step outside {ρ̂₃₂ > 1} at k = 150 (40%, round-1/rev 2 prediction kept at 50% → 40% given CE's ρ̂₃₂ 3.5 along d).
- tb_ce / tb_mse at full size: (a) not reached on either loss while the rays stay unconverged (70%); CE outcome (c) (70%), MSE (c) (60%), (b) (25%); s_line(d_a) in [0.5, 2] at both CE states (50%), at both MSE states (45%); k = 500 s_line(d_a) > k = 150's (70%, the step is 6× shorter by the schedule).
- Reading convention for the P6_aux WHY-OPEN (theory's own TEST rule, made precise here, no contract change): s_line has no sampling SE; a value within 10% of an edge (0.45–0.55 or 1.8–2.2) is read "at the edge, undecided at 1 seed" and the WHY-OPEN stays open rather than being answered on it.

## Stop or go
Nothing in tb_smoke_ce stops or voids the next stage. From theory's side tb_smoke_mse may go now; the tb_* main lines may go after tb_smoke_mse is scored and has its RUNS row (QUEUE, Tb_active.md L222).
Gaps not closed here, for routing (owner 2026-12-01):
- G1 (active proposer; theory audits): if dec(d) at s = 1 is ≤ 0 or unresolved at full size, the contract's share map can only give (c), and the decision ("own rule for the non-matrix tensors?") is then not informed by the s = 1 readings it does have (dec(d_μ), dec(d_a), interaction, s_line(d_a)/s_line(d_μ)). A revision that maps those to the decision is STRUCTURAL; decide after tb_ce/tb_mse, not before.
- G2 (active proposer): the 250-iteration rays likely stay unconverged (norm growth into the near-null tail), which makes (a) unreachable by design; whether to raise the iteration count or project out the restricted near-null tail is a structural question, linked to P7i2's tail finding.
- G3 (theory, done here as a reading convention): the [0.5, 2] rule for s_line(d_a) had no uncertainty; the edge band above is recorded; a sampling SE for s_line (A's disjoint quarters) is not computed by tb_split and is owed if the full-size value lands in the edge band.

---
# Tb verdict re-check against the current theory files (follow-up to the owner's yes, prompt 92): theory_admin:tm5 (dispatcher fork of the theory expert), 2026-12-14
Contract unchanged: `active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md`, md5 8d32940bed856ac2b553a5ff10d6c772. ESTIMATORS.md was merged into `theory/THEORY.md` (commit 21a74a1) and is no longer committed, so L208's quote cannot be found by the gate. Job 20261214-012447_Tb_followup_d201; repo HEAD at the start 6b9dfda.
QUOTE: bs_optimizer/theory/THEORY.md | When several directions are each scaled to their line optimum inside a region and the region binds, their decreases compare how far each ray can go inside the region

## The contract's theory citations in the current files
- **E8 → THEORY.md §2.8a** (marked [open, interpretation]): same statement. The contract's "cap-set, E8" label stands as a labelled reading; it is not a theorem.
- **E9 → THEORY.md §2.8**, and now also Lemma 4.11 [exact]: mean loss gradients lie in range(G). For the group block, g_{D,x} = P_x Ψᵀ r/n with r in range(H_ℓ) (H_ℓ = I for squared error), so g_{D,x} is in range(P_x Ψᵀ H_ℓ^{1/2}) = range((G_D)_{xx}). The restricted rays need no projection, as the contract says.
- **E10 → THEORY.md §6.1** (items 5 and 6 and the classification under it). **N3 (R-H0p wording; non-blocking):** §6.1 puts every non-finite loss on the bench in class (ii), a software or arithmetic fault, inside or outside R. The contract's sentence "class (i) … unless the step is shown inside R" is class (i)'s rule for a rise of the loss. Scoring reads a non-finite value as class (ii). tb_split stops the plan on one (exit 8), so no decision changes.
- **§8 (decisions on a one-step comparison).** The contract decides a share by the bootstrap interval of the ratio and sends dec(d) ≤ 0 to (c). §8(a) and (d) would also call a share indeterminate where dec(d) > 0 but below 2 SE. **N4 (non-blocking; no rule change):** theory's SCORED line reports dec(d) against 2 SE beside the contract's reading and says where the two differ.
- **Cap and R** (§6, §10.7): the 0.999 guard, cap-set labels and the K = 32 root-test label agree with the current text.
- **Answerable by the theory (R-H0a):** the gain results added since (§4.9–4.14) are one gain per tensor for our memory; none says which parameter group carries Muon's decrease, and §10.8 says no theory statement gives Muon's polar factor as an approximation of G⁺. NOT_ANSWERED stands.

## Code the R-H1b trace relied on (R-H1b)
- Same md5 as traced or as installed since: tb_split.py d7d41ec6…, run_tb.sh 27e78cf3…, stepgap.py 8d397113….
- bso.py changed, 6e264a04… → 9b09d4b0… (commit 1d382e4). Its diff adds pool-md5 and TF32-flag helpers, two metadata keys and prints; `make_pool`, `muon_split` and `run_muon`'s step loop are unchanged. The trace's line numbers moved: MUON_MD5 L512, muon_split L533, run_muon L588. R-H1b PASS carries.
- a1s3_split.py is not imported by tb_split.py (it was the pattern tb_split was built on), so its md5 is not part of this trace.

## Row
R-H0p, R-H0, R-H00, R-H1, R-H1b, R-H2, R-H2a, R-H3, R-H6, R-H7, R-H8, R-H11 and R-H14 stand as in the rows above (rev 2 row with N1 fixed in rev 2.1/2.2). The fact-based predictions above are unchanged.

## What this section does not clear
The gate takes the latest QUOTE per quoted file. This section quotes THEORY.md, so L208's quote of ESTIMATORS.md still binds for that file, and `gate_check.py --task-start Tb` will go on refusing the theory note on "not committed at HEAD" (run before this section, at HEAD 408a160: that line for the theory note, and the same for the knowledge note's muon/FACTS.md and soap/FACTS.md quotes). Appending cannot fix it. It needs L208 relabelled by the coordinator (note_lint's rule for an earlier line, on the signer's request; theory asks for that here), or a code change in gate_check.py. No earlier line is changed by this section.
R-H0a: NOT_ANSWERED
SIGN gate=Tb role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm5 contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0a
ROW: PASS
SIGN gate=Tb role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0p,R-H1b,R-H2

---
# Scoring of tb_smoke_mse: theory dispatcher fork, job 20261214-023822_Tb_score_judgement_e052, 2026-12-14
Contract unchanged: `active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md`, md5 8d32940bed856ac2b553a5ff10d6c772. Log `$SCRATCH/hn_logs/node/tb_smoke_mse.log` (md5 b5b772d8, exit=0). Seed 5, one state (150), smoke sizes (D 64, A 64, F 128), preliminary. The forecasts are the fact-based ones in the section above (not theory).
Checks: replay |diff| 0.0 at k = 10, 20, all steps and states 150/300/500 (L55); NONFINITE 0, FLAGS [] (L72); PROVENANCE UNCHANGED, 14 doc-only commits (L74); TB OK (L75).
Contract reading and §8 (N4 above): dec(d) = 0.2268 on F, sd 0.0307, above 2 sd (L60; DF65), so the two readings do not differ here.
SCORED: tb_smoke_mse | pass rule contract L27/L46 + fact-based: replay reproduces MF3-MSE to 0.0 (90%), TB OK (85%), NONFINITE 0 (90%), Muon s=1 outside {rho32 > 1} 40% (inside more likely) | replay 0.0 (L55); TB OK (L75); NONFINITE 0 (L72); s=1 inside for d, d_mu, d_a, rho32 2.705 / 3.453 / 5.475 (L63-L65) | held | mechanics and replay as specified; no share or fraction at smoke size is a T-b measurement
SCORED: tb_smoke_mse | fact-based: at least one restricted ray unconverged at 250 iterations (80%) | both converged: r_mu residual 0.0147, r_a 0.00827 (L61, L62) | missed | CG forecast carried from the CE smoke to the squared-error operator
MISS-ROUTED: tb_smoke_mse | no task: a fact-based CG forecast at smoke size; no theory statement or decision rests on it, and the tb_mse stage prints the same convergence readout at full size

---
# Scoring of tb_ce: theory dispatcher fork, job 20261214-031709_Tb_score_judgement_e244, 2026-12-14
Contract unchanged: `active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md`, md5 8d32940bed856ac2b553a5ff10d6c772. Log `$SCRATCH/hn_logs/node/tb_ce.log` (md5 49201779). CE, seed 5, k = 150 and 500, D 1024, A 1024, F 2048, preliminary. The forecasts are the fact-based ones above and in the contract (not theory).
Run state: exit=5 is PROVENANCE CHANGED (L95): one commit entered the bench scope during the run (0d51f1a, d4_gain_split.py and d4_onestep.py). The md5s of the listed scope files are equal at start and end (provenance.txt), so the readings are scored. Replay |diff| 0.0 (L60); NONFINITE 0 (L92, L93).
Outcome: (c), PROVISIONAL (L90). The two states' shares differ by more than 20 %, so the contract's k = 300 state is due (RUN tb_ce_k300).
Contract reading and §8 (N4 above): k = 150 dec(d) = −0.01503, sd 0.00186, resolved negative (both readings give no share). k = 500 dec(d) = +0.00014, sd 0.00044: the contract reads a share, §8(d) reads indeterminate. Both give (c).
Readable numbers at s = 1 (L65, L78): k = 150 dec(d_mu) +0.01314, dec(d_a) −0.00813, interaction −0.02003; k = 500 +0.00067, +0.00074, −0.00127. Line optima (L68-L70, L81-L83): s_line d 0.352 / 0.529, d_mu 1.343 / 1.25, d_a 0.363 / 0.720; none cap-set; s = 1 inside 0.999 rho32 for d, d_mu, d_a.
SCORED: tb_ce | pass rule contract L27/L46; exact identities share_mu + share_a + interaction/dec = 1 and d_mu + d_a = d; NONFINITE 0 (90%); >= 1 ray unconverged (60%); cost within 6.5e13 total | replay 0.0; identities 1.000 at both states, |d_mu+d_a-d| 0; NONFINITE 0; all four rays unconverged (L66-L67, L79-L80); 2.72e13 for CE | held | mechanics as specified
SCORED: tb_ce | smoke fact-based: k=150 dec(d) in [-0.020, +0.005] (60%), <= 0 (60%), (c) at that state; rays unconverged at full size (70%); (a) not reached (70%); CE outcome (c) (70%); s_line(d_a) at k=500 above k=150's (70%) | dec(d) -0.0150; (c); unconverged; (a) not reached; (c) provisional; 0.720 > 0.363 | held | as forecast from the smoke
SCORED: tb_ce | fact-based: CE aux share 0.2-0.5 at k=150 (50%) | 0.541 [0.453, 0.604], a ratio of two negative decreases | missed | readout: the share is over a resolved negative dec(d), so it is not a part of a decrease (§8(a)1)
SCORED: tb_ce | fact-based: |interaction| < 0.2 dec(d) (55-60%) | -0.0200 against dec(d) -0.0150 (k=150); -0.00127 against +0.00014 (k=500) | missed | the two parts are far from additive at s = 1; the cross-curvature is Tb.u1's reading
SCORED: tb_ce | fact-based: s_line(d_a) in [0.5, 2] at both CE states (50%) | 0.363 (k=150), 0.720 (k=500) | missed | at k=150 the aux step is about 2.8 times its line optimum
SCORED: tb_ce | fact-based (round 1): k=500 line-optimum fractions d_mu/r_mu 0.2-0.6, d_a/r_a 0.3-0.8 (50%) | 0.031, 0.028 (L86-L87), against unconverged cap-set rays | missed | readout: ray length inside the estimate, not operator quality (§2.8a)
MISS-ROUTED: tb_ce | no task: the share, interaction and s_line(d_a) misses are about why s = 1 passes the line optimum, which Tb.u1 (tbu1_ce) already measures; the fraction miss carries no decision (rays unconverged and cap-set, outcome fixed by the shares). Nothing here contradicts a theory statement.
P6_aux_ce TEST (P6_theory.md L620), read: s_line(d_a) is not in [0.5, 2] at both states (0.363 at k = 150, outside the 0.45-0.55 edge band). The per-step line scale does not explain the tuned aux rate; the WHY-OPEN goes to Tb's (a)/(b)/(c) reading, (c) provisionally, and stays open until k = 300.

---
# Scoring of tb_mse: theory dispatcher fork, job 20261214-034451_Tb_score_judgement_60b3, 2026-12-14
Contract unchanged: `active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md`, md5 8d32940bed856ac2b553a5ff10d6c772. Log `$SCRATCH/hn_logs/node/tb_mse.log` (md5 3a972d53). MSE, seed 5, k = 150 and 500, D 1024, A 1024, F 2048, preliminary. The forecasts are the fact-based ones above and in the contract (not theory).
Run state: TB OK (L97); replay |diff| 0.0 (L61); NONFINITE 0 (L93, L94); PROVENANCE UNCHANGED (L96).
Outcome: (c) (L91). The two states' shares differ by at most 16.8 % of the larger (combined_mse.json extra_state), so no k = 300 state on MSE.
Contract reading and §8 (N4 above): dec(d) = 0.2130 (sd 0.0096, L66) and 0.01415 (sd 0.00092, L79), both resolved positive; the two readings do not differ.
Readable numbers at s = 1: k = 150 share_mu 1.874, share_a 1.615, interaction/dec -2.489; k = 500 1.861, 1.344, -2.206 (L76, L89): each group's part alone decreases more than the whole step. Line optima (L69-L71, L82-L84): s_line d 0.481 / 0.501, d_mu 1.656 / 1.391, d_a 0.608 / 0.690; none cap-set. Rays converged at both states; at k = 150 r_mu and r_a are cap-set (L72-L73), at k = 500 neither (L85-L86). Fractions of the restricted ray: mu 0.192 / 0.094, a 0.227 / 0.110 (L74-L75, L87-L88).
SCORED: tb_mse | pass rule contract L27/L46; share_mu + share_a + interaction/dec = 1 and d_mu + d_a = d; NONFINITE 0 (90%); cost within 6.5e13 total | replay 0.0; identities 1.000 at both states, |d_mu+d_a-d| 0; NONFINITE 0; 2.69e13 MSE, 5.4e13 with CE | held | mechanics as specified
SCORED: tb_mse | fact-based: MSE k=150 aux share >= 0.5 (55%) | 1.615 [1.553, 1.689] over a resolved positive dec(d) | held | aux part alone exceeds the whole step's decrease
SCORED: tb_mse | fact-based: |interaction| < 0.2 dec(d) (55-60%) | interaction/dec -2.489 (k=150), -2.206 (k=500) | missed | the two parts are far from additive at s = 1; cross-curvature is Tb.u1's reading (tbu1_mse)
SCORED: tb_mse | fact-based (round 1): k=500 fractions d_mu/r_mu 0.2-0.6, d_a/r_a 0.3-0.8 (50%) | 0.094, 0.110, converged rays, not cap-set | missed | estimator or operator not separated: the ray has D-set information, Muon's part has its batches' (Proposition 5.3, I against O)
SCORED: tb_mse | fact-based (round 1): aux s_line > 1 at both MSE states (60%) | 0.608, 0.690 | missed | the aux part at s = 1 is longer than its line optimum
SCORED: tb_mse | fact-based: s_line(d_a) in [0.5, 2] at both MSE states (45%, leans no) | 0.608, 0.690 | missed | near-even forecast
SCORED: tb_mse | fact-based: s_line(d_a) at k=500 above k=150's (70%) | 0.690 > 0.608 | held | -
SCORED: tb_mse | fact-based (round 1): the cap binds some line-optimised direction at k=150 on MSE (65%) | r_mu, r_a bind (L72-L73); Muon's own directions do not | held | the binding directions are the rays
SCORED: tb_mse | fact-based (rev 2, revised): Muon's s=1 outside {rho32 > 1} at k=150 40% (inside more likely) | inside for d, d_mu, d_a | held | -
SCORED: tb_mse | fact-based: MSE (c) (60%), (b) (25%); contract: (a) on MSE (40%, leans not) | (c); (a) fails on the r_a fraction, (b) on aux share >= 0.3 | held | -
MISS-ROUTED: tb_mse | interaction and aux s_line > 1: no task, Tb.u1 (tbu1_mse) measures why s = 1 passes the line optimum, by group. s_line band: no task, a near-even forecast. Fractions: new task, since the MSE rays are converged and uncapped at k = 500 and no task reads why each part keeps ~0.1 of its ray's decrease (Tb.u2 is about CE ray convergence)
P6_aux_mse TEST (P6_theory.md, TEST: P6_aux_mse), read: s_line(d_a) = 0.608 (k=150), 0.690 (k=500), both in [0.5, 2] and outside the edge bands. By the rule written before the run, the per-step line scale accounts for the tuned aux rate on MSE (to the rule's factor 2). This is one step, seed 5; it says nothing about end loss (BEST_STEP §8). CE read differently (0.363 at k=150).

---
# Scoring of tb_ce_k300: theory dispatcher fork, job 20261214-050356_Tb_score_judgement_e1c2, 2026-12-14
The run stopped before computing: `ABORT: log .../check_repro_2026-12-14_123642_1022833_O9Hz_login13.log is older than the last bs_optimizer/bench commit` (node/tb_ce_k300.log, after `TREE CLEAN`; exit 3, done.txt L252-L253). The repro check itself passed (node/tb_ce_k300_repro.log: REPRO OK 1.3642). Nothing was measured: no prediction is tested, Tb's CE outcome stays (c) PROVISIONAL, and the k = 300 state is still due.
SCORED: tb_ce_k300 | none | none: ABORT before computing, the repro log was older than the last bs_optimizer/bench commit (node/tb_ce_k300.log) | missed | check | no prediction tested; rerun under the same RUN line
MISS-ROUTED: tb_ce_k300 | no task: a launch refusal by the repro-age check, not a result; rerun with a fresh check_repro

---
# Scoring of tb_ce_k300, second launch: theory dispatcher fork, job 20261214-053309_Tb_score_judgement_b427, 2026-12-14
The second launch (done.txt L257-L258, exit 3) also stopped before computing: `ABORT: first call .../bso_Tb/ce does not end with TB OK` (node/tb_ce_k300.log L52), after the repro check passed (L48). `bso_Tb/ce/provenance.txt` has no TB OK (the `tb_ce` run ended exit 5, done.txt L238-L239). This is the refusal named in theory/inbox/2026-12-14_0530_active_Tb-k300-ruling.md L15. Nothing was measured and no prediction is tested. It supersedes "rerun under the same RUN line" above: that line cannot pass this check.
SCORED: tb_ce_k300 | none | none: ABORT before computing, the first call bso_Tb/ce does not end with TB OK (node/tb_ce_k300.log L52) | missed | check | no prediction tested; this RUN line cannot run on the current first-call folder
MISS-ROUTED: tb_ce_k300 | no task: a launch refusal, not a result; whether Tb closes without k = 300 is the ruling in theory/inbox/2026-12-14_0530_active_Tb-k300-ruling.md
