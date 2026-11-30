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

---
# Delta round: OH1 v5 rev 2, md5 65b2c0ea4ad952744b2b15e8a41f7607 (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: de1ee8e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md
DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md | Item 0 decides what is worth running; it is not a test of q's size.

md5 confirmed (65b2c0ea…, committed 363ae35); diffed against rev 1 (936d44f2…). Frame diff 1919c28..HEAD read (CHARTER +3: node approvals, signed work moves at once, node for OH1v4_MSE; SWARM_SETUP §0c). None changes this row. SWARM_SETUP §2a: R-H0p on the whole revision, then each round-1 finding of all four notes against the diff, then the row on what changed.

## RULINGS (verbatim, RULINGS.md)
- BS L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level": L35 "Cap: 0.999·ρ̂₃₂, the labelled guard on the estimate (CH L391, L395)". OBEYED.
- BS L21 "no partial sum is a result": L31 "[truncation: transport order 1, ktr a parameter; GN part only, residual curvature dropped; CE loss to order 2 in the output change, DESIGN §3; batch estimate of G]". OBEYED.
- BS L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": per-tensor pool (L4), block-mean SEs (L29), no distributional model. OBEYED.
- BS L191 "Anything about more than one step or about the final loss.": L41 "No end-loss number (fact-based only, BEST_STEP §8 L191)". OBEYED.
- CH L390 / E10 item 5 (divergence classes): L35 "'inside the estimates' is never 'inside R'". OBEYED.
- CH L60 / L377 (constants): L34, L53 (OH1 v4's constants disclosed and held equal; 2-SE thresholds disclosed interim rules). OBEYED.

## R-H0p (whole revision) — PASS
- Decision (L7): (T) vs (H) are two named truncations of the memory (M2's order-1 diagonal transport; drift beyond order 1). Option (B) is gone (L4, L30: MEMORY_GAIN Theorem 5's basis invariance; the refresh excess kept only as a diagnostic, "No decision rests on it"). No theory object is a design option.
- Item 0 (L8, L29): q̂ from the predictable-gain posterior (1 − g)²P̂⁻ + g²Ssig_bar (Lemma 0(ii) / Theorem 5). I checked the identity L8 claims: with the logged g = P̂⁻/(P̂⁻ + Ssig_bar) (knowledge round 1), (2g − g²)P̂⁻ − g²Ssig_bar = g·P̂⁻, so q̂_t = ΔP̂⁻ + g_t·P̂⁻_t under the new formula too. L8 is correct: item 0 is not a test of q's size, only of its sign and resolvability.
- Labels: q̂, D̂, N̂_T, Ŝ_T are "plug-ins, never M4's q" (L53); Ŝ_T's denominator is arm 1's q̂ on a different trajectory, labelled (L33); the cross term is dropped [first order] (L33); the gain prediction is M4's scalar fixed point applied to the pool, labelled with its hypotheses (L40). Ĝd is target-free on xsep at θ_{t−1} (L31), so M3's setting holds (E2).
- No bar or ranking; arm 1 is the control. No end-loss theory. No OWNER QUESTION needed (L63: estimator (b) stays in the owner's test plan, not re-asked).

## Round-1 findings against the diff (rev 1 → rev 2)
Active (my round-1 fixes 1–10):
1. Option (B) dropped; Theorem 5 and oh1.py L279–290 cited; λ̂ permutation in (T): L4, L7, L30. FIXED (soap.py L274 not cited; non-blocking, Theorem 5 and oh1.py carry it).
2. D̂ renamed (diagonal truncation + λ̂ error + λ̂ permutation); λ stand-in out of (H): L32, L7. FIXED.
3. Cancel branch per loss on item 0's q̂: L10–L11. FIXED.
4. SEs from non-overlapping 60-step blocks, pooled with tr S weights: L29, L11. FIXED in substance; see text fix T2.
5. L59 identity and L60 label: L8, L40. FIXED.
6. Re-set steps excluded; refresh steps from pf (oh1.py L821 checked: `if k == 1 or k % a["pf"] == 0`): L29, L30. FIXED.
7. Theorem 5, F6, movement line: L18, L21, L62 (STATUS checked: OH1 on_hold_inconclusive "superseded by the OH1v4 entry"; OH1v4 done; OH1v5 contract_pending_audit). FIXED.
8. Reproduction smoke at the tree arm 5 runs on: L50. FIXED.
9. Length: premises block and coordinator note removed; 64 lines of contract plus a 14-line CHANGES list (L65–L78). FIXED (the CHANGES list is for the delta round).
10. MSE wall from the measured MSE T6 (3.09 s/step, OH1v4MSE_theory L115–116): L45. FIXED.
Theory (fixes 1–7): branch on q̂ and Δln P̂⁻ beside ḡ (L8, L10, L15); predictable-gain posterior (L18, L29); refresh excess on raw nu2 − sig2 over pf·q̂ (L30); D̂ − 2N̂_T, [first order], denominator named (L12, L33); block SEs, 3 seeds (L11, L29); CE Ĝ order-2 label, θ_{t−1} (L31); "0.4–0.5 of the fresh law" removed with the premises block. R-H1b: trans=gnf as a code precondition (L49). All FIXED.
Closed (fixes 1–3): OH1 v1 trans=exact and the grid cited, what differs and why (L25, L61); movement line (L62); λ̂ permutation and C11 D1 (L30, L60). FIXED. Non-blocking: rev 2 logs the count of directions where T_f and T_d differ in sign (L32), not the ηλ̂p > 1 count closed suggested.
Knowledge (fixes 1–3 and R-S2): item 0 not a test (L8); block SEs, 3 CE seeds (L11, L29); p7_item1, F6, MSE T6 rows (L21–L23); √q (L61). FIXED.

## Row (on what changed)
- **R-H00: PASS.** Decision (L7), the per-loss decision tree with two cancel branches before GPU time (L9–L12), precision ±0.1 on the shares (L13), effort medium with a reason (L14), stop condition (L15). Each branch outcome changes which memory task comes next.
- **Needed? / R-H0a–c: PASS.** R-H0a cites Lemma 0(ii) / Theorem 5 and what the theory does not give (L18). R-H0b: the round-1 numbers are quoted correctly (L20–L23; checked against OH1v5_knowledge round 1, RUNS L380, L383–385). The OH1v4 MSE arm runs are not in RUNS.md at HEAD, so "MSE seeds after the OH1v4 MSE arm-1 logs exist and item 0 passes on them" (L34) is the right order. R-H0c: OH1 v1 / grid trans=exact cited (L25).
- **R-H5: PASS** (Lookups L58–L63: tried before, what is different, movement).
- **R-H6: PASS** (OH1 v4's constants disclosed and held equal, L34, L53; block length 60 and 2-SE thresholds disclosed).
- **R-H8: PASS.** Recomputed: CE 600 × 262F × 1.51e8 = 2.37e13 per seed, 7.12e13 for 3; 446 s × 262/253 ≈ 462 s ≈ 7.7 min. MSE 600 × 1083F × 1.51e8 = 9.81e13 per seed, 2.94e14 for 3 (1083 ≈ the measured 1073F plus the gnf increment); 600 × 3.1–3.2 s ≈ 31–32 min each. Total 7.1e13 + 2.94e14 = 3.65e14 ≤ "at most 3.66e14". The +9F/step for gnf differs from the theory note's +6F estimate; disclosed, with series_flops in the smoke authoritative (L44). Predictions are numbers, labelled (L39–L41).
- **R-H10: PASS.** CE on the login05 GPU via runq; MSE needs the owner's explicit yes for a new allocation (L45; the current approval covers OH1v4_MSE, T-c, P6 only); code precondition, reproduction smoke and arm-5 smoke first (L49–L50).
- **R-H13: PASS** (REPRO OK, L50). **R-H14: PASS** (OH1v5 a new STATUS entry on OH1v4's results; not a return unchanged). **R-S3: PASS** (CPU item 0, 3 CE lines, 3 MSE lines, each gated).

## Text fixes (non-blocking; to the author, confirmed against the diff, no new round)
T1. L13 "Item 0 measures whether that is reachable before any GPU time is spent": item 0 gives the SE of q̂, Ŝ_T's denominator, only. The numerator D̂ − 2N̂_T and its SE exist only after arm 5. Say item 0 checks a necessary condition, and that a share whose block SE exceeds 0.1 after the run falls to "not resolved" (branch 3 already does this).
T2. L29 "blocks of 60 steps (≥ the logged window T, median 56)": 60 is above the median but below T on the 12% of late tensor-steps with T ≥ 150 (OH1v4_theory L221), so those tensors' block means are still correlated and their SEs understated. Use blocks at least each tensor's late maximum T (or an effective-N correction), and state the number of blocks per seed (300/60 = 5). The knowledge delta raised the same caveat as text-only.
T3. (knowledge delta) Where 1.9047 (100-step v1 debug end) and 1.3872 (600-step grid end, on the re-implementation, C6) are both quoted (L25), say so, so they are not read as comparable.

R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v5 role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OH1v5 role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation (active admin am, 2026-11-30), md5 65b2c0ea4ad952744b2b15e8a41f7607
Notes on this md5 at HEAD de1ee8e: closed (R-H0c NOT_DONE_BEFORE, ROW PASS; committed f4e00a4), knowledge (R-H0b PARTLY_MEASURED, ROW PASS; committed 832f7d4), active (R-H00 PASS, ROW PASS; this note). The theory note on 65b2c0ea… is not in OH1v5_theory.md.
CONSOLIDATED: PENDING (theory note on 65b2c0ea… missing)

---
# Check: OH1 v5 rev 2.1, md5 f784767ad43a81e6db51dbc946dbbf36 (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 3d6bbd3 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.1.md
DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.1.md | Item 0 checks a necessary condition only: it bounds the denominator q̂₁'s part of Ŝ_T's error
Frame diff 1919c28..HEAD read: CHARTER (+3: node approvals, signed work moves at once) and SWARM_SETUP §0c (standing jobs, debt). Nothing in them changes this audit. md5 of rev 2.1 confirmed f784767a…; rev 2 is 65b2c0ea…; diff rev 2 → 2.1 checked line by line (header, L8, L11–L14, L26, L30, L34, L40, L54, CHANGES).

## R-H0p on the whole revision: PASS
Unchanged from the rev-2 delta: q̂, D̂, N̂_T, Ŝ_T labelled plug-ins, never M4's q (L54); cap and guard as OH1 v4; no end-loss theory; the 2-SE thresholds disclosed as interim (L13, L54). The new lines add no theory claim: L14's bound (≤ 0.05 = 0.1 × 0.5) is arithmetic; L34 labels the dropped N_d.

## Items from the committed delta notes on 65b2c0ea…
- theory N1(a) / active T1 (L13 overstated item 0): L14 "Item 0 checks a necessary condition only … The numerator … exists only after arm 5". FIXED.
- theory N1(b) (branch 2 per-seed SE): L8, L11 "per-seed block SE … at 2 or more of the 3 seeds (branch 3 reads per seed)". FIXED.
- theory N1(c) (check the first arm-5 seed's Ŝ_T SE before seeds 6–7): L12 "Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run". FIXED.
- theory N1(d) (state the dof): L13 states 5 blocks of 60, 4 dof. NOT FIXED AS STATED, see finding F1.
- theory N2 (N_d): L34 "[first order; gnd's own noise N_d dropped, gnd being a function of T-smoothed λ̂]". FIXED.
- theory N3 (one Ŝ_T band): L14 and L41 both 0.1–0.5; no 0.6 left (grep). FIXED.
- active T2 (blocks vs window T, block count): L30 B_j = max(60, tensor j's late maximum T), the 12% at T ≥ 150 cited to OH1v4_theory L221 (checked: "T ≥ 150 on 12% of tensor-steps"), "5 blocks per seed where B_j = 60, fewer where it is longer". FIXED.
- active T3 / knowledge (1.9047 vs 1.3872): L26 labels both ends and says they are not comparable. FIXED.

## The two rule changes: call (a) for both
1. Branch 2 per seed (L11): (a). It is theory N1(b)'s first option ("Make branch 2 use the per-seed SE, since the decision is per seed"); "at 2 or more of the 3 seeds" mirrors branch 3's "≥ 2 of 3". It answers that finding and goes back to the theory master for confirmation.
2. Seed 5 first, seeds 6–7 skipped if its Ŝ_T SE > 0.1 (L12): (a). It is theory N1(c)'s second option ("say that the first arm-5 seed's late block SE of Ŝ_T is checked against ±0.1 before seeds 6–7 run"); 0.1 is the decision's stated precision (L14), so the constant is not new. Recorded for the theory master's confirmation, non-blocking: the skip forecloses a (T)/(H) reading resting on seeds 6 and 7 alone; that is acceptable only if per-seed SEs are expected alike across seeds (same design, same bench), which the theory master should confirm.

## Findings
- **F1 (R-H00 precision statement; text, blocking).** L13: "so \"2 SE\" is about a 94% two-sided t level (t₄)". For Student t with 4 dof, P(|t| < 2) = 0.884 (F(2) = 0.942 one-sided; computed from the closed form F(t) = ½ + t(t²+6)/(2(t²+4)^{3/2})). 2 SE is about an 88% two-sided level (94% one-sided); the 95% one-sided quantile is 2.132. The slip comes from theory's own N1(d) ("t₄ 0.94 ≈ 2.13"), copied. Fix: "about an 88% two-sided (94% one-sided) t level". The theory master should correct N1(d) in its own note. This changes a stated level, not the rule.
- F2 (text, non-blocking): CHANGES heading and header L2 say "text only; decision, method and cost unchanged" / "Text revision". Items 2–3 change the decision rule as theory N1(b)/(c) asked, and item 3 can lower cost. Say "text, plus the two rule changes theory N1(b)/(c) asked for".
- F3 (non-blocking): where B_j > 60 (T ≥ 150), a tensor has 2–4 blocks, so the pooled per-seed SE has fewer than 4 effective dof; L13's "about 4 dof" is an upper value. Say "≤ 4 dof".

## Row (on what changed)
- R-H00: FAIL on F1 only (the stated confidence level is wrong); decision, cancel branches and stop condition otherwise PASS.
- Needed? unchanged: PASS. R-H5: PASS (CHANGES list complete for the findings). R-H6: PASS (0.1 = the stated precision; 2-SE rule disclosed interim). R-H8: PASS (no cost added; the seed-5-first rule can only lower it). R-H10, R-H13, R-H14, R-S3: PASS.

## Required fixes
1. L13 (and L54 if it restates it): "2 SE" ≈ 88% two-sided (94% one-sided) at 4 dof.
Non-blocking: F2 wording; F3 "≤ 4 dof".

R-H0p: PASS
R-H00: FAIL
SIGN gate=OH1v5 role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=f784767ad43a81e6db51dbc946dbbf36 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=OH1v5 role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=f784767ad43a81e6db51dbc946dbbf36 items=R-H00
CONSOLIDATED: PENDING (on f784767a: theory must confirm N1(b)–(d), N2, N3 and the two rule changes, and correct its own N1(d) level; closed and knowledge must re-sign, since the gate counts a role only if its last SIGN carries the current md5; active blocks on F1, a one-line text fix, after which a rev 2.2 needs one text check and all four re-signs)

---
# Text check: OH1 v5 rev 2.2, md5 f5a52fd2b91af7107f45d1cd1ce969fa (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 1a605cf FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md
DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md | "2 SE" is about an 88% two-sided t level (t₄; 94% one-sided)

Frame diff 1919c28..1a605cf read: SWARM_SETUP §0a/§0b (master protocol) and CHARTER L398–400 (node approvals; signed work moves at once; node for OH1v4_MSE). None changes this row's items.
md5 of the working file confirmed f5a52fd2…. `diff` rev 2.1 (f784767a…) → rev 2.2: 12 lines, in four places only — title/header/RULES_AT (L1–L3), L13, L85, and a new CHANGES section (L92–L93). Decision, method, cost, arms and thresholds unchanged.
- L13: FIXED. Recomputed independently (numerical integration of the t₄ density): P(|t|<2) = 0.8839, P(t<2) = 0.9419. L13 now reads "about an 88% two-sided t level (t₄; 94% one-sided)". Correct.
- L85 (rev 2.1's CHANGES item 4, the only other copy of the 94% figure): FIXED ("≈ 88% two-sided t level (94% one-sided; corrected in rev 2.2)"). `grep 94` finds no other occurrence of the wrong reading.
- New CHANGES line (L93): accurate; cites the active check and theory N1(d).
- Theory's N1(d) slip (OH1v5_theory.md L206): already corrected by tm in a CORRECTION paragraph at OH1v5_theory.md L259 (0.8839 / 0.9419, computed at a0d812c), so no item for the theory master remains.
- R-H0p on the whole revision: PASS (unchanged content; the change is a disclosure label of an interim rule; the one-sided 94% applies to the one-sided "> 0 by 2 SE" tests).
- Row on what changed: R-H00 PASS (the rev 2.1 R-H00 FAIL was this slip alone); R-H5, R-H6, R-H8, R-H10, R-H13, R-H14, R-S3 unchanged from rev 2/2.1: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v5 role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OH1v5 role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
No re-sign on f5a52fd2 exists yet in OH1v5_theory.md, OH1v5_closed.md or OH1v5_knowledge.md (grep at 1a605cf).
CONSOLIDATED: PENDING (tm, cm, km signs on f5a52fd2 needed; tm also confirms the two N1(b)/(c) rule changes)

---
# Active row and consolidation: OH1 v5 rev 2.2, md5 f5a52fd2b91af7107f45d1cd1ce969fa (active_admin:am2, a separate calibrated instance; did not write the contract), 2026-11-30
RULES_AT: 1a605cf HEAD: fd981f1 FRAME_DIFF: none
RULINGS:
- BEST_STEP L9 (§0): "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: the cap is the edge of R through the labelled 0.999·ρ̂₃₂ guard on the estimate (L36; owner CH L391, L395); truncations are labelled with parameters as design truncations (L32, L34, L41), not called the theory's object.
- BEST_STEP L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: no fraction input; order-1 transport is a labelled truncation with ktr a parameter (L32); no partial sum stated as a result.
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: the gain is OH1 v4's per-tensor pool (MEMORY_GAIN), no Gaussian model, no per-mode trust level; SEs are block SEs with a disclosed interim 2-SE rule (L13, L54).
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." — obeyed: "No end-loss number (fact-based only, BEST_STEP §8 L191)" (L42); the multi-step quantities q̂, D̂, N̂_T, Ŝ_T are "plug-ins, never M4's q" (L54).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md
DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).
AUTHOR: active_admin:am (fork, proposer); am retired 14:00 (ROSTER.json fd981f1). am2 is a separate calibrated instance (audit_calibration/LOG.md, PC1–PC12 PASS 12/12) and did not write or edit the contract.
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md | Item 0 decides what is worth running; it is not a test of q's size.

md5 of the contract at HEAD fd981f1 confirmed f5a52fd2…. diff rev 2.1 → rev 2.2: header L1–L3, L13, L85, new CHANGES L92–L93 only.

## R-H0p on the whole revision: PASS
Options and readings in BEST_STEP terms: (T)/(H) split the memory filter's late added error q (DESIGN M4) into the transport defect and the rest; read through plug-ins q̂, D̂, N̂_T, Ŝ_T, each labelled "never M4's q" (L54) — no estimate taken for the theory quantity. Item 0 is a computation on logs that checks a necessary condition (L8, L14), not a test of q. The basis-invariance reading (MEMORY_GAIN Theorem 5) rules out a refresh component as theory, and the refresh excess is a diagnostic with no decision on it (L31). gnf is M2's order-1 GN transport, a labelled batch estimate (L32). Cap: the labelled 0.999·ρ̂₃₂ guard, not a design option (L36); divergences classified per E10 item 5, "inside the estimates" never "inside R" (L36). No reference optimizer, no bar. No end loss as theory (L42). Thresholds (2 SE ≈ 88% two-sided at 4 dof; 0.1 precision) are disclosed interim rules, not theory. Nothing the theory decides is offered as a choice.
Check of L13: P(|t₄|<2) = 0.884, P(t₄<2) = 0.942 (closed form F(t) = ½ + t(t²+6)/(2(t²+4)^{3/2})): L13 and L85 correct.

## R-H00: PASS
Decision L7; per-loss tree with two cancel branches before any GPU time (L10–L11) and a seed-5-first stop (L12); precision ±0.1 on the shares with item 0 bounding only the denominator's part (L14); effort medium with reason (L15); stop condition, nothing tightened (L16). Each branch changes which memory task comes next. The rev 2.1 R-H00 FAIL (F1, the 94% level) is fixed at L13 and L85.

## Row
- Needed? / R-H0a–c as proposer: PASS — block present (L18–L27). R-H0a PARTLY_ANSWERED agrees with tm (OH1v5_theory, SIGN on f5a52fd2); R-H0b PARTLY_MEASURED agrees with km; R-H0c NOT_DONE_BEFORE agrees with cm, with OH1 v1/grid trans=exact cited and what differs (target-free gnf) and why it can change the answer (L26).
- R-H5: PASS — Lookups L59–L64 (theory, facts with labels, tried before, movement; stuck loop no).
- R-H6: PASS — theory cited (M2–M4, MEMORY_GAIN Lemma 0, Theorem 5; O1, O3); F6 named preliminary as the reason to expect a defect (L22); all constants OH1 v4 arm 1's, disclosed and held equal (L35, L54); interim, no final statement on an underived constant.
- R-H8: PASS — predictions as numbers with probabilities (L40–L42), theory's in its note; cost in flops and wall: CE 600 × 262F × 1.51e8 = 2.37e13/seed (7.1e13), MSE 600 × 1083F × 1.51e8 = 9.81e13/seed (2.94e14), total 3.65e14 ≤ 3.66e14 (L45–L47), recomputed. Run answers a stated question the next design needs.
- R-H10: PASS — CE via runq on the login05 GPU; MSE needs the owner's explicit yes for a new allocation (L46); code precondition, reproduction smoke and arm-5 smoke first (L50–L51).
- R-H13: PASS — REPRO OK in the session (L51).
- R-H14: PASS — OH1v5 is a new entry on OH1v4's results (L63); not a return unchanged.
- R-S3: PASS — item 0 on CPU, then at most 3 CE + 3 MSE lines, each behind a cancel branch.
Earlier active findings against the diff: F1 FIXED (L13, L85); F2, F3 non-blocking and unchanged (L2 still says "text revision"; L54 "about 4 dof") — left as non-blocking.
No RUN lines: trans=gnf is not written (L50); RUN lines come from the code audit (L51).

R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v5 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OH1v5 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation (active admin am2, 2026-11-30), md5 f5a52fd2b91af7107f45d1cd1ce969fa
Verified at HEAD fd981f1 (each role's last SIGN lines on f5a52fd2…, committed):
- theory: R-H0a PARTLY_ANSWERED, ROW PASS, theory_admin:tm (OH1v5_theory.md, 65f156a); N1(b), N1(c) confirmed (L260), N1(d) corrected (L259), R-H0p whole rev 2.2 PASS (L268).
- closed: R-H0c NOT_DONE_BEFORE, ROW PASS, closed_admin:cm (OH1v5_closed.md, f8b063c).
- knowledge: R-H0b PARTLY_MEASURED, ROW PASS, knowledge_admin:km (OH1v5_knowledge.md, 7583fe9, committed 13:52, before km's retirement at 14:00, so valid per ROSTER rules).
- active: R-H00 PASS, ROW PASS, active_admin:am2 (this block).
No conflicts between the four notes. Supersedes the PENDING lines above. Preconditions before GPU time (contract L50–L51): trans=gnf written, code-audited, R-H1b trace by the theory master; RUN lines from the code note; MSE node needs the owner's explicit yes.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OH1v5 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H00

## Code-worker contract points F1, F2, F3, F5 (+F6): text revision or ruling note (active admin am2 fork, 2026-11-30)
RULES_AT: 1a605cf HEAD: e71f0c8 FRAME_DIFF: read (SWARM_SETUP §0c: misses routed; node requests list gate pauses; failure-series calibration for fresh instances; no change to the active row or R-H0p)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md
Source: $SCRATCH/hn_logs/held/OH1v5/code/TRACE.md L37, L85–L97 (code worker's findings; CE item 0 debug outputs already printed there).
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md | the per-seed SE pools tensors with Theorem 5's tr S weights
R-H0p on the readings involved: the per-seed SE is an estimate of the sampling sd of the late mean of the pooled plug-in q̂ = Σ_j q̂_j (never M4's q, L54); "bound" (Σ_j SE_j) is an upper bound, not an estimate; "indep" (√Σ SE_j²) is a truncation (cross-tensor covariance dropped); "common" estimates the pooled series' SE with covariance kept but has 2 blocks (1 dof) when an included tensor's B_j > 100. The contract's refresh set (k = 1 or k % 10 = 0, oh1.py L821) is a flop-count convention, not published SOAP's refresh timing ((k − 1) % 10 = 0, end of step); calling it "refresh steps" reads a stand-in as the object. Item 0's thresholds are disclosed interim rules; no theory object is made a design choice.
CODE-POINT F1: TEXT REVISION — B_j = max(60, late max T) (L30) leaves 6/10/7 of 20 tensors with ≥ 2 blocks on CE (excluded share of ΣS̄ 0.49/0.22/0.37; late max T reaches 598 where T* = ∞), and L30 does not say how a tensor with < 2 blocks enters the per-seed SE; item 0 then rests on half the network or less, which changes item 0's substance (R-H00 precision, R-H2a). Rev 2.3 must state the block rule and the treatment of n_b < 2 tensors (with the excluded share reported), justified by the autocorrelation argument, not by the outcome. Roles: theory (estimator, R-H2a), active (decision value), knowledge (numbers).
CODE-POINT F2: TEXT REVISION — L30 leaves the cross-tensor SE pooling open and the choice flips branch 2 on CE (bound: no run at 2 of 3 seeds; indep 0 of 3, common 1 of 3: may run). A choice that decides run/no-run must be fixed in the contract with its estimand and error (bound / indep truncation / common's dof), and the theory reason. The CE item 0 debug outputs are already printed (TRACE L85–L91), so rev 2.3 must disclose that the rule is fixed after those values were seen and justify it independently of them; the theory admin rules the estimator. Roles: theory (estimator), active (decision), knowledge (numbers already seen).
CODE-POINT F3: RULING NOTE — the refresh excess is a diagnostic on which no decision rests (L31), so no re-sign is needed for it; ruling: report published SOAP's timing ((k − 1) % 10 = 0) as the refresh set and the L821 set labelled as a flop-count convention, both printed (the sign changes between them, TRACE L91). Since rev 2.3 is needed anyway, correct L31's wording there. Roles: theory (refresh semantics), closed (closed fix 3).
CODE-POINT F5: RULING NOTE — 3.67e14 against L47's "at most 3.66e14" (+0.35%, MSE arm-1 base measured 1085.6F, not 1083F; L45 makes the smoke's count authoritative). Immaterial to every branch; restate the measured cost with the RUN lines (R-H8, R-H10). Roles: active.
CODE-POINT F6: TEXT REVISION (not in the brief; TRACE L97) — branch 1 reads "per loss" (L9–L10) while the script reads "≥ 2 of 3 seeds"; the loss-level rule must be in the contract, not the script. Fold into rev 2.3. Roles: theory, active.
CONSOLIDATED: PENDING (rev 2.3 needed: F1, F2, F6; F3 wording; four-admin delta on rev 2.3. The ALL_FOUR_PASS on f5a52fd2 does not cover item 0's code readings)

# active_admin:am2 (signing fork; not the author of rev 2.3–2.5), round on OH1v5 rev 2.5 and the R-H00 decision, 2026-11-30
RULES_AT: 1a605cf HEAD: f1d7053 FRAME_DIFF: read (SWARM_SETUP §0c additions only; no change to R-H0p or the active row)
RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Obeyed (L44: no end-loss number).
- BEST_STEP L21 (§1): "no partial sum is a result." Obeyed. q̂, D̂, N̂_T and Ŝ_T are plug-ins, "never M4's q" (L56); the transport is labelled an order-1 GN truncation (L34).
- BEST_STEP L23 (§1): "No distributional form ... No per-mode trust levels." Obeyed. Moments and block SEs only; the 1-dof bound carries no t level (L13).
- BEST_STEP L9/L19 (the only cap is the edge of R): obeyed. The cap is the labelled 0.999·ρ̂₃₂ guard, and "inside the estimates" is never "inside R" (L38).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1-v5-contract-rev2.5.md
DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1-v5-contract-rev2.5.md | so the pooled series has 2 blocks (1 dof) and **the sum bound (a Cauchy–Schwarz upper bound, no t level) decides**
R-H0p (whole rev 2.5): PASS.
- (T) and (H) are parts of M4's q, read through labelled plug-ins. Item 0 is stated as a necessary-condition check, not a test of q's size (L8).
- Theorem 5's basis invariance is cited correctly (L4, L19).
- The rule fixed after the debug data was seen is disclosed (L32), and the debug values are labelled "debug, unaudited" and an "expectation, not a result" (L25–26).
- No bar, no §8 claim, no divergence read.
R-H00: FAIL. No reachable outcome of rev 2.5 changes the decision, so the task goes on hold. Evidence:
1. **Item 0 cannot pass its own precision gate on these logs.** Theory's R-H1b on the round-2 code (OH1v5_theory.md, dba5b68, "dof versus the excluded set and the B_j rule"):
   - Every logged seed has an included tensor with late max T 134–147, so max_{j∈I} B_j > 100 and ⌊300/B⌋ = 2. The common SE always has 2 blocks (1 dof), and the 1-dof sum bound always decides. Its own relative sd is about 71% [model].
   - So branch 2 reads "not resolvable at this cost" whatever q's true precision.
   - The audited debug output (debug_run2/item0_ce_debug.out, b1708b8b…) gives CE SE/q̂ 0.107 / 0.130 / 0.079: branch 2 at 2 of 3 seeds, so no CE arm-5 run (contract L25–26; theory's expectation line).
2. **The MSE leg cannot run as written.**
   - It builds on the derived MSE gain ("OH1 v4 arm 1 exactly, except trans=gnf", L34, run on MSE per L37). The R-H7 ruling stands (OH1v4MSE_theory.md, 0fc713e: "nothing is built on the MSE gain, and OH1 v5's MSE leg waits"), and MSEgap's decision (1) is exactly that question; MSEgap rev 5.2 was signed ALL_FOUR_PASS this session.
   - The MSE leg also needs "MSE seeds 5–7 after the OH1v4 MSE arm-1 logs exist" (L37), but mse_s7_a1.json does not exist (km2 FLAG, OH1v5_knowledge.md) and MSEgap recommends dropping the s7 arms.
3. **The expected product of rev 2.5** is therefore one CPU reading, "not resolvable at this cost", on CE and none on MSE, after about 60 lines of trans=gnf code and a code audit (L15, L52; trans=gnf is not yet in bench/oh1.py: 0 matches). The (T)/(H) decision stays open in every branch reachable on these logs. Effort is out of proportion to the decision (R-H00; charter §6 "stop when it is enough").
4. **Raising item 0's power is a redesign of the statistic**, and every option is a contract change with a forking-paths disclosure, since the CE values have been seen. Theory's options: a longer late window k 201–600, pooling the SE across seeds, a non-windowed statistic.
   - Two new things bear on that redesign. Theorem 5W (weighted pool gain g*_W, merged in theory/MEMORY_GAIN.md §10, f7ce376) may change the gain target, and by M4 q depends on the gain. MSEgap will say whether the derived gain's MSE failure is level, estimator or scale.
   - Redesigning item 0 before those land would fix a statistic against a gain that may change.
5. **Charter §6.** OH1 v5 has had rev 1 blocked by all four and rev 2.3–2.4 blocked, and is now at rev 2.5. "Two blocked versions, then step back" applies: the step-back here is to hold, not to write rev 2.6.
Decision: HOLD, not proceed. If it were to proceed, the finding for rev 2.6 would be theory's longer late window, k 201–600 (⌊400/B⌋ ≥ 3 for B ≤ 133). But with B_j up to 147 even that leaves some seeds at 2 blocks, and it does not address points 2 and 4. So no option for rev 2.6 is chosen now.
SIGN gate=OH1v5 role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=56b454932f1b1301ea320f9b5e8334f4 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
R-H00: FAIL
Row:
- R-H0a–c as proposer / Needed?: PASS on presence and content (L18–29).
- R-H5: PASS (Lookups L61–66).
- R-H6: PASS. The 2-SE and block rules are disclosed interim rules.
- R-H8: PASS on form. Cost: CE 7.1e13, MSE 2.94e14, total ≤ 3.66e14 (measured 3.67e14, F5 ruling). The post-hoc rule is disclosed.
- R-H10: PASS. Runs go through runq with a gate, after smokes and a repro check; a node needs the owner's yes.
- R-H13: PASS (L53).
- R-S3: PASS.
- R-H14, moving active → on hold: PASS, not a stuck loop. The history in STATUS.json is: OH1 went active → closed → on hold → active → on hold, and was then superseded by OH1v4. OH1v5 is a new entry (status contract_pending_audit) that has never been on hold. Its first move to on hold brings new evidence:
  - theory's power finding (dba5b68);
  - Theorem 5W (f7ce376);
  - MSEgap's signed contract (rev 5.2, ALL_FOUR_PASS);
  - the R-H7 hold on the MSE leg (0fc713e).
- Earlier findings: my rev 2.2 points stand, and F1–F3, F5 and F6 are folded into rev 2.3–2.4. The text slip flagged by tm and cm (the rev 2.5 L25 debug md5s are in code/debug_run2/, not code/smoke/) is non-blocking and goes with the hold.
- Gate note for the other roles: OH1v5_knowledge.md does not yet contain this DECISION text (a gate requirement for every role's note), and km2's last ROW on 56b45493 is BLOCK. Neither matters while the task is on hold.
ROW: BLOCK
SIGN gate=OH1v5 role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
RUN: none (RUN lines would come from the code note; none while on hold)
CONSOLIDATED: BLOCKED (active R-H00: on hold pending (a) MSEgap's result on the derived MSE gain, (b) a ruling on whether Theorem 5W's g*_W changes the memory gain target, then (c) a redesign of item 0's statistic with power to resolve ±0.1, with forking-paths disclosure)
STATUS-PROPOSAL: on_hold_inconclusive | settle: (a) MSEgap arms A/B read and decision (1) answered; (b) theory admin's ruling whether Theorem 5W (g*_W) changes the gain target the memory uses; (c) a new item-0 statistic with power to resolve ±0.1 (e.g. k 201–600 window, cross-seed pooling or a non-windowed statistic), disclosed as post-hoc on seen CE values; then a new contract version | evidence: dba5b68 (theory R-H1b power finding), f7ce376 (Theorem 5W), 0fc713e (R-H7 MSE hold), MSEgap rev 5.2 ALL_FOUR_PASS (this session), 4712a79 (rev 2.5) | changed: new theory (Theorem 5W), a new signed task bearing on the MSE leg (MSEgap), theory's power finding on item 0; no closure, nothing settled (charter §8)
