# OH1v5 — knowledge admin, round 1 (full), contract rev 1
knowledge_admin:km (fork of the calibrated knowledge master), 2026-11-30; not the author (AUTHOR active_admin:am).
Contract: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md, md5 936d44f28a5d6c180abad61d2491c88a (re-verified at HEAD 4c80307).
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
(Frame changes read: CHARTER appendix — node 62316800 approval, "signed work moves at once", node for OH1v4_MSE; SWARM_SETUP §0c — standing jobs by forks, R-S2 REQUESTED/COVERED. None changes this row.)

## RULINGS (from $SCRATCH/hn_logs/held/masters/knowledge/RULINGS.md, verbatim; touched by the contract)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: cap as OH1 v4, "0.999·ρ̂₃₂ … a labelled guard on the estimate" (contract L13); "'inside the estimates' is never 'inside R'" (L54).
- L21: "The infinite series is the result; no partial sum is a result." — obeyed: "transport order ktr = 1 is a parameter and a labelled truncation" (L13); T_full "[truncation: order 1, GN part, residual curvature dropped; ktr a parameter; batch estimate of G]" (L44).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: gain is MEMORY_GAIN §7's ppool, "distribution-free, one per tensor" (L13); M4's fixed point needs only constant q and ς² (L26).
- L189: "The per-mode form of the expected residual for cross-entropy." (not proved) — obeyed: no χ_k is claimed on CE; q̂, D̂, N̂ are "a plug-in estimate, never M4's q" (L13).
- L191: "Anything about more than one step or about the final loss." (not proved) — obeyed: "End/floor CE s5, fact-based … not read at 1 seed" (L61); the CE tie is "a fact-based end-loss reading only" (L10).

## R-H0p (whole contract): PASS
Options and readings in BEST_STEP terms: (T)/(B)/(H) are three named truncations of the memory (DESIGN M2 order-1 diagonal transport, M3 basis held between refreshes, the rest); the decision picks which truncation the next memory task targets. None is a theory object treated as a design option; the cap stays the edge of R (guard labelled); no estimator is called the theory's quantity (L13, L74, L77–80); no reference optimizer appears as a bar; end losses are fact-based (§8). The owner's OH1 hold (CHARTER: "OH1 waits for P3's derived memory gain estimator") is met: P3 → MEMORY_GAIN, used by v4 and v5 (STATUS.json OH1v4 history, 2026-11-30). No OWNER QUESTION.

## R-H0b (first): PARTLY_MEASURED — answer correct; citations to add (text-only)
Checked against the logs and facts at HEAD:
- "Late g_ew 0.096 / 0.120 / 0.095 (s5/6/7); N̂_eff late median 203 (s5)" (L33): match OH1v4_theory.md L219 (median 0.0955), SCORED oh1v4_ce_a1_s6 (0.120), oh1v4_ce_a1_s7 (0.0949), oh1v4_ce_a1_s5_Neff ("late median 203").
- Fields Snu_bar, Ssig_bar, nu2, sig2, g, chi_q05/50/95, Neff exist per tensor and step in `bso_OH1_v4_ce/ce_s{5,6,7}_a1.json` (schema `gain`, checked); arm 1 446.1 / 447.3 / 438.7 s, 253.4 F/step (json `info`), matching L65 ("arm 1: 446 s", 253F).
- Tie: −0.0229 / +0.0333 / +0.0026, mean +0.0043, paired SE 0.016 (L10): recomputed, match (SCORED oh1v4_ce_paired_s7).
- P7 item 3 (L8): θ_500 dec_F 2.05e-3 (K = 1) and 6.62e-3 (K = 32), seen ≈ 0.4–0.5 of fresh: match P7_theory.md L193 (SCORED p7_item3_shape). P7 item 2 (L9): L = 0/0/10/10, CG residuals 0.12–0.21 at L = 0: match RUNS.md L382.
- F20 "memory share 0.92–0.97 … preliminary … O at θ_150 is edge-bound, and corner c is a CG(250) iterate" (L7): matches F20's labels.
- "Not measured: D̂ …, N̂_T, the refresh share" (L34): true — no fact, RUNS row, observation or log measures them (searched RUNS.md, knowledge/*/FACTS.md, bso_OH1_v4_*, bso_P7_*).
Findings for the author (text, add to R-H0b / Lookups; no re-audit needed):
1. **p7_item1 is not cited** (RUNS.md L380; same CE states, rate 0.025): G (CE GN stand-in) drift at Δ = 1 is 0.135 / 0.0818 / 0.0535 / 0.0184 at k = 50/150/300/500, and a plug-in gain fixed point g_next 0.0878, T_avg 14.46 at k = 500. These bear directly on (H) "drift beyond order 1" and on M4's late gain; cite them, labelled (1 seed, stand-in G, estimates).
2. **F6 is not cited** (knowledge/soap/FACTS.md: the per-direction (diagonal, weight-basis) order-1 model "has the wrong sign for 2 of 3 steps"; "the coupling between SOAP's basis directions through G dominates"; one state, preliminary, OH4). It is the only fact on diagonal-vs-full G in SOAP's basis and bears on the D̂/q̂ prediction (L60), which says "no fact measures D̂" — true for D̂, but F6 should be stated.
3. MSE input: oh1v4mse_T6_a1–a3 (RUNS.md L383–385, timing runs, not results) show the cap set on about 0.9 of the first 100 steps and batch ÷ pool ρ̂ > 2 on 26 of 99; cite them where L50–53 describe the MSE leg.

## R-H0b+ (the design's estimates against measured values): FAIL
Dry computation by this fork on the existing logs (CPU, seconds; `bso_OH1_v4_ce/ce_s5_a1.json`, k 301–600, per tensor; item 0's formulas exactly as L40–41):
- **Item 0's q̂ is fixed by the logged gain, not an independent reading of q.** The log's g is 1 − Ssig_bar/Snu_bar (checked: emb at k = 401, 1 − 0.0011136/0.0012780 = 0.1286 = logged g). With P̂⁻ = Snu_bar − Ssig_bar, q̂_t = (P̂⁻_{t+1} − P̂⁻_t) + g_t·P̂⁻_t, and over the late window the first term telescopes. Measured: late mean q̂/Ssig_bar equals mean(g·P̂⁻)/Ssig_bar to 2–3 digits on all 20 tensors (e.g. emb 0.0089 / 0.0089; b0.c2 0.0980 / 0.0974; head 0.0089 / 0.0090), and ≈ ḡ²/(1 − ḡ) (emb 0.0087, b0.c2 0.0922). So the prediction "q̂/ς² late ≈ g²/(1 − g) = 0.010–0.016" (L59) holds by construction and cannot miss; per tensor the values span 0.0026 (b1.q) to 0.098 (b0.c2), not only the pooled 0.010–0.016. The contract must say that item 0's q̂ is M4's fixed point read through the logged g, and that only arm 5's D̂, N̂_T and the refresh share are new readings. (For the theory admin: R-H8, a prediction that cannot miss.)
- **The stated precision rests on 300 independent steps; the logs show far fewer.** L20: "Per-step means over 300 late steps give that." Item 0's q̂_t is built from window means (window fields "from steps t−T..t−1", schema label; late T median 56, SCORED oh1v4_ce_a1_s5_T; 6 window re-sets in k 301–600 on every tensor). Measured autocorrelation of per-step q̂ (s5, late): lag 1 0.39–0.83, lag 10 0.24–0.76, lag 50 0.02–0.38 (emb, b0.w1, b1.v, head). SE of the late mean: naive (300 independent) 0.013–0.031 of the mean; from 50-step block means 0.058–0.188 of the mean, i.e. 4–9× larger — comparable to the ±0.1 the decision needs and to the 2-SE thresholds of the rule (L18–19). Required: define every SE in the rule from block means with blocks at least as long as the logged window T (or an autocorrelation-corrected effective N), and restate whether ±0.1 is reachable at 1 CE seed.
- No mismatch with measured gains: the contract's late g (0.095–0.120) agrees with F5's pooled CE range 0.046–0.224 (rate 0.02; stand-in E4) and with p7_item1's "F5-type current-reading pool" 0.076 / 0.084 at k = 300/500 (a different, clipped object; RUNS.md L380). F20's I/O split is cited with its labels.

## Rest of the row
- **R-H2: PASS.** "Every q̂, D̂ and N̂ is a plug-in estimate, never M4's q" (L13); "'inside the estimates' is never 'inside R'" (L54); ρ̂ only as the guard.
- **R-H11: PASS.** "1 CE seed (preliminary), 3 MSE seeds, one bench" (L74); the CE decision is interim ("carried as interim only if …", L19); end loss "not read at 1 seed" (L61). (The SE issue above is under R-H0b+.)
- **R-H12: PASS** for planning: every number cited traces to a log, note line or RUNS row (checked above); the analysis script and trans=gnf code get md5s at commit; arm-1 reproduction smoke must match `ce_s5_a1.json` exactly (L47).
- **R-H14: PASS.** OH1 history (STATUS.json): closed C1 → reopened on hold (owner closure rule) → revived (charter rule changed) → on hold for P3 (step-1 diagnosis) → OH1v4 (P3's derived gain, new contract); v5 adds a new question and a new transport arm (gnf) with new readings (D̂, N̂_T): something new each move, no stuck loop. STATUS.json has no OH1v5 entry yet (coordinator's record, SWARM_SETUP §0c).
- **R-S1: PASS.** Weight-basis directions are "SOAP's basis"; no "mode" for weight-basis directions; G is "GN", not "curvature".
- **R-S2 (soft): reported.** L86 "M4 says the late error scales with q" against L26 "for q ≪ ς² the posterior error is about √(qς²)": say √q. L60's "posterior error falls by the same factor, 5–30%" is a first-order model reading; keep it labelled as such.
- **SUMMARY coverage:** this task asks about our design's memory, not a difference between optimizers; once open it covers none of the 9 "Unexplained differences" bullets of knowledge/SUMMARY.md.
- Ledger note for the coordinator (not edited here): RUNS.md L369 (p7_item3) still says "not yet (theory admin)" while P7_theory.md L192–199 carries its SCORED lines.

VERDICT: BLOCK (R-H0b+). Required fixes: (1) state that item 0's q̂ equals the logged g·P̂⁻ up to a telescoping term, so its prediction is not a test; (2) define the rule's SEs from block means of length ≥ the logged window T (or effective N), and check ±0.1 against them; (3) text: cite p7_item1, F6 and the MSE T6 rows (R-H0b findings 1–3). The method's object is unchanged.

QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Per-step means over 300 late steps give that.
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Not measured: D̂ (the diagonal-transport defect), N̂_T, the refresh share.
QUOTE: bs_optimizer/active/gates/notes/OH1v4_theory.md | late T median 56, T ≥ 150 on 12% of tensor-steps
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v5 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0b
ROW: FAIL
SIGN gate=OH1v5 role=knowledge rule=ROW verdict=FAIL by=knowledge_admin:km contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 2 (delta), rev 2 — knowledge_admin:km (fork of the knowledge master), 2026-11-30
Contract: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md, md5 65b2c0ea4ad952744b2b15e8a41f7607 (verified); diffed against rev 1 (936d44f28a5d6c180abad61d2491c88a). SWARM_SETUP §2a: R-H0p on the whole revision, then each round-1 finding against the diff.
RULES_AT: 1919c28 HEAD: 0a17ea7 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER +3 (node approval / release when idle) and SWARM_SETUP +17 (§0a–§0c), both already read; nothing else.)

RULINGS (touched; verbatim from held/masters/knowledge/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — cap "0.999·ρ̂₃₂, the labelled guard on the estimate (CH L391, L395)"; "inside the estimates" is never "inside R". Obeyed.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — the gain is the OH1 v4 ppool (one per tensor); SEs from block means, no distribution assumed. Obeyed.
- L21: "The infinite series is the result; no partial sum is a result." — transport "[truncation: transport order 1, ktr a parameter; GN part only …]", Ŝ_T "[first order]". Obeyed.
- L191: "Anything about more than one step or about the final loss." — "No end-loss number (fact-based only, BEST_STEP §8 L191)". Obeyed.

R-H0p (whole revision): PASS. Options (T)/(H)/"not resolved" are named truncations of the memory to target next, read through plug-ins that are labelled as such ("q̂, D̂, N̂_T and Ŝ_T are plug-ins, never M4's q"); option (B) (basis refresh) is dropped on MEMORY_GAIN Theorem 5's basis invariance (theory admin's item); no theory object is offered as a design choice; the 2-SE thresholds are "disclosed interim rules"; no reference optimizer appears as a bar; estimator (b) left to the owner's plan, not decided here.

Round-1 findings against the diff:
- (a) item 0's prediction cannot miss — FIXED. Rev 2: "Item 0 decides what is worth running; it is not a test of q's size. Its q̂ equals g·P̂⁻ up to a telescoping term (OH1v5_knowledge: equal to 2–3 digits on all 20 tensors), so g²/(1 − g) holds by construction. Item 0 checks only (a) q > 0 … and (b) the pooled block SE of q̂." The old "q̂/ς² late ≈ g²/(1 − g) = 0.010–0.016" prediction is gone; the new item-0 prediction ("late |Δln P̂⁻| < 0.01 ≪ ḡ (80%)"; "pooled block SE ≤ 0.1 of the mean at 3 seeds (55%)") can miss.
- (b) SEs from 300 independent steps — FIXED. Rev 2: "SEs come from non-overlapping blocks of 60 steps (≥ the logged window T, median 56)"; decision tree step 2: "If item 0's pooled block SE of q̂ (3 seeds) exceeds 0.1 of its mean: no run, recorded as 'not resolvable at this cost'"; CE moved to 3 seeds. The R-H0b line quotes round 1 correctly: "lag 10 0.24–0.76; 50-step block SE of the late mean 0.058–0.188 of the mean per tensor-seed (OH1v5_knowledge)" (round 1 L37). Block 60 ≥ median T 56 but T ≥ 150 on 12% of tensor-steps (OH1v4_theory, round-1 QUOTE): text-only — say the block SE may be somewhat low on those tensors, or use blocks ≥ each tensor's own T. Not blocking (it is checked by item 0 before any GPU time).
- (c) text: cite p7_item1, F6, the MSE T6 rows — FIXED. Checked against the sources: p7_item1 "G drift at Δ = 1 is 0.135 / 0.0818 / 0.0535 / 0.0184 at k = 50/150/300/500; plug-in g_next 0.0878 at k = 500" = RUNS.md L380 (G drift; "(e) g_next (trS-weighted) … 0.0878"); MSE T6 "cap-set on 90–91 of 100 steps; batch ÷ pool ρ̂ > 2 on 26 of 99" = RUNS.md L383 (arm 1: 91 / 90 at orders 32 / 24; 26 of 99); F6 cited "(one state, preliminary)" as in knowledge/soap/FACTS.md F6.
- Soft R-S2 (√q): FIXED ("since M4 makes the late error scale with √q").

New numbers in rev 2, checked: late gain "0.0955 / 0.120 / 0.0949 (CE s5/6/7, OH1v4_theory L219ff)" = OH1v4_theory.md L219 (median 0.0955), L228–233 (0.120, 0.0949); "OH1 v1 arm 5 and the 40-arm grid used trans=exact … (grid end/floor 1.3872; v1 debug 1.9047, ON_HOLD L42)" = RUNS bso_slurm/arm6 "end 1.3872 … (trans=exact)" and ON_HOLD L42 "exact 1.9047" (100-step debug, `dbg_oh1_gpu1`). All match.

New findings: none that change the decision, method or a hard item. Text-only (to the author, no re-audit): the block-length caveat above; the 1.9047 is a 100-step debug end and the 1.3872 a 600-step grid end on the re-implementation (C6) — say so where both are quoted, so they are not read as comparable.

Rest of the row (delta): R-H0b+ PASS (item 0 now measures the SE before any run; no design estimate is stated as a measured value); R-H2 PASS; R-H11 PASS (CE 3 seeds, MSE 3 seeds, "interim"); R-H12 PASS (every new number traces, above); R-H14 PASS ("OH1 v5 is a new entry on OH1v4's results"; new transport arm and new readings); R-S1 PASS; R-S2 PASS. SUMMARY coverage unchanged: none of the 9 bullets (our design's memory, not an optimizer difference).

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md | Item 0 decides what is worth running; it is not a test of q's size.
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md | SEs come from non-overlapping blocks of 60 steps
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v5 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H0b
ROW: PASS
SIGN gate=OH1v5 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 3 (delta), rev 2.2 — knowledge_admin:km (fork of the knowledge master), 2026-11-30

RULES_AT: 1919c28 HEAD: 3187247 FRAME_DIFF: read
(Frame diff since 1919c28: CHARTER +3, SWARM_SETUP +17 — the node-approval ruling and §0a–§0c, already read; nothing else.)

Contract: `active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md`, md5 f5a52fd2b91af7107f45d1cd1ce969fa (checked). Diffed against rev 2 (65b2c0ea…, signed above); rev 2.1 (f784767a…) is the intermediate. The CHANGES blocks call both steps "text only; decision, method and cost unchanged"; three changes do touch decision rules, so each is judged on substance.

R-H0p (whole revision): PASS. q̂, D̂, N̂_T, Ŝ_T stay "plug-ins, never M4's q"; the 2-SE thresholds stay "disclosed interim rules"; no option treats a theory object as a design choice; no end loss is called theory.

Changes, each with verdict:
1. Per-seed SE branch — PASS (R-H0b+). "If item 0's per-seed block SE of q̂ exceeds 0.1 of its mean at 2 or more of the 3 seeds … no run"; blocks of "B_j = max(60, tensor j's late maximum T) steps … 60 is above the late median T (56) but below T on the 12% of late tensor-steps with T ≥ 150 (OH1v4_theory L221)". The figures match the SCORED line `oh1v4_ce_a1_s5_T` ("late T median 56, T ≥ 150 on 12% of tensor-steps"; seed 5, arm 1). Item 0 is still CPU and still gates arm 5, so precision is checked before any GPU run; L14 now says it checks a necessary condition only (the denominator's part), and a share whose SE exceeds 0.1 after arm 5 falls to "not resolved". This fixes my round-2 text point 1. Text point for the author (not blocking): where a tensor's late maximum T is ≥ 150 the 300 late steps give ≤ 2 blocks (≤ 1 dof), and if it exceeds 300 none; say how such tensors enter the pooled SE (excluded, or weight shown).
2. Seed-5-first rule — PASS (R-H11). "Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run and the reading is 'not resolved'." Seed 5 alone can only stop the run with "not resolved"; adopting (T) or (H) still needs "≥ 2 of 3 seeds". No decision becomes final on one seed.
3. "88%" — PASS. "4 dof, so '2 SE' is about an 88% two-sided t level (t₄; 94% one-sided)". Computed by numeric integration of the t₄ density: P(|t| < 2) = 0.8839, one-sided 0.9419. Correct. It is a statistical constant, not a number from the OH1 v4 logs.
4. Other diffs, text only: N_d dropped and labelled "[first order; gnd's own noise N_d dropped …]" (L34); Ŝ_T band 0.1–0.5 (L14); proposer's SE prediction restated per seed, 45% (L40).

Earlier text points (round 2): (1) block SEs where windows exceed 60 steps — fixed (change 1); (2) 1.3872 against 1.9047 — fixed, L26: "grid end/floor 1.3872, a 600-step end on the re-implementation, C6; v1 debug 1.9047, a 100-step end …; the two are not comparable".

QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md | per-seed block SE of q̂ exceeds 0.1 of its mean at 2 or more of the 3 seeds
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md | Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run and the reading is "not resolved".
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md | so "2 SE" is about an 88% two-sided t level
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v5 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H0b
ROW: PASS
SIGN gate=OH1v5 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## rev 2.4 (2afcd1df) — knowledge_admin:km2 (fork of the calibrated knowledge master km2), 2026-11-30
Contract: `active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md`, md5 2afcd1dfb617b2f2068a1b1d54edc1fe (verified). Diffed against rev 2.3 (88d8162d9f341866471725a1c3847a97; superseded, not signed by this role) and rev 2.2 (f5a52fd2…, signed above). Rev 2.3 was briefed and then superseded before this fork appended anything; no 2.3 section is written.
RULES_AT: 1a605cf HEAD: c167b31 FRAME_DIFF: read
(Frame diff 1a605cf..HEAD: SWARM_SETUP +5 — misses routed by the theory fork; node requests include the gate's pauses; run summaries read in full, INVESTIGATE resolved first; failure series joins calibration. None changes this row's items; the "summaries read in full" rule bears on the debug values below.)

RULINGS (BEST_STEP, verbatim, touched):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: "Cap: 0.999·ρ̂₃₂, the labelled guard on the estimate"; "'inside the estimates' is never 'inside R'".
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: T_f is "M2's order-1 GN transport" [truncation], ḡ prediction "[first order; …: truncation …]".
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: block SEs and a Cauchy–Schwarz bound, no distribution assumed; one pool per tensor.
- L189: "The per-mode form of the expected residual for cross-entropy." — obeyed: "q̂, D̂, N̂_T and Ŝ_T are plug-ins, never M4's q"; no χ_k on CE.
- L191: "Anything about more than one step or about the final loss." — obeyed: "No end-loss number (fact-based only, BEST_STEP §8 L191)".

**R-H0p (whole rev 2.4): PASS.** (T)/(H)/"not resolved" are named truncations of the memory to target next, read through labelled plug-ins; no theory object is offered as a design option; the cap is the labelled guard on the estimate; the 2-SE thresholds and item 0's block rule are "disclosed interim rules". **Post-hoc rule:** item 0's included set and SE rule are fixed after the CE item-0 debug values were seen, and say so (L30: "Disclosed: this rule is fixed after the CE item-0 debug values under all three pooling rules were seen …"). Applied to those values (below), rev 2.4 reads the conservative branch on CE (the sum bound decides at every seed; branch 2 at 2 of 3 seeds), i.e. the same outcome as rev 2.2's default, not the "may run" of indep/common. The change therefore does not move the decision toward running, so disclosure plus the existing "interim" label is enough under charter §5.4; no validation on unseen data is required for CE. MSE seed 7 is not logged, so the MSE reading is still partly unseen (s5/s6 debug values were seen, TRACE L94).

**Diff rev 2.3 → 2.4, checked:** rev 2.3's median-T rule with every tensor in and its 0.25 share threshold are withdrawn (CHANGES 1). For the record (this fork, CPU, from the logs): under rev 2.3's rule the S̄-weighted share of late tensor-steps with T > B was 0.400 / 0.433 / 0.422 on CE s5/6/7 (0.262 / 0.104 on MSE s5/s6), so rev 2.3 would also have read CE "not resolvable" at 3/3 seeds; its pooled SE/q was 0.023 / 0.080 / 0.058. Rev 2.4's rule = the staged oh1v5_q.py `common` over I with blocks of max_{j∈I} B_j, plus "below 3 blocks the sum bound decides".

**R-H0b: PARTLY_MEASURED — answer right; one omission (text).** The R-H0b block cites the arm-1 logs, F6, p7_item1, the MSE T6 rows correctly (checked in rounds 1–3; unchanged). Omitted: item 0 itself has already been computed on CE s5–7 and MSE s5–6 by the code worker (`$SCRATCH/hn_logs/held/OH1v5/code/smoke/item0_ce_debug.out`, md5 c2bf5c17d2845540af103f3f40a1c5e5, "DEBUG, worker CPU check; unaudited"; `item0_mse_debug_s5s6.out` a2a097075960512bf49bdeb31e022e62; summarised in TRACE.md L85–L94, md5 47635e41d0ba1ab45529ee273bbb930c). L30 cites "TRACE L85–L91" only for the disclosure. The contract must cite these values in R-H0b (labelled debug, unaudited, CPU) and state what its own rule gives on them (next item); the proposer's prediction "per-seed block SE ≤ 0.1 of the mean at ≥ 2 of 3 seeds (45%)" (L40) is written with those values already on disk.

**R-H0b+ (common block SE and the excluded-share label against the logs): FAIL (text-only fix).** Recomputed by this fork on CE `bso_OH1_v4_ce/ce_s{5,6,7}_a1.json` and MSE `bso_OH1_v4_mse/mse_s{5,6}_a1.json` with the staged oh1v5_q.py (69586e73…) `item0(…, "common")`, k 301–600, bmin 60:

| run | \|I\| | excluded ΣS̄ share | max_{j∈I} B_j | blocks (dof) | SE/q̂ common / bound / indep | SE that decides | branch 1 (q̂ > 2 SE) | branch 2 (SE/q̂ > 0.1) |
|---|---|---|---|---|---|---|---|---|
| CE s5 | 6 | 0.490 | 134 | 2 (1) | 0.070 / 0.107 / 0.059 | bound | yes | yes (0.107) |
| CE s6 | 10 | 0.224 | 147 | 2 (1) | 0.125 / 0.130 / 0.061 | bound | yes | yes (0.130) |
| CE s7 | 7 | 0.366 | 144 | 2 (1) | 0.041 / 0.079 / 0.038 | bound | yes | no (0.079) |
| MSE s5 | 9 | 0.493 | 134 | 2 (1) | 0.019 / 0.089 / 0.048 | bound | yes | no (0.089) |
| MSE s6 | 14 | 0.133 | 138 | 2 (1) | 0.398 / 0.236 / 0.100 | bound | yes | yes (0.236) |

(Bound and indep match TRACE L85–L94 to 3 digits; common matches TRACE's CE line 0.070 / 0.126 / 0.041 within rounding.)
- **The common SE never decides on the data seen:** the included set always contains a tensor with B_j = 134–147, so the pooled series has 2 blocks (1 dof) at every logged seed of both losses, and "below 3 blocks the sum bound decides". L13's convention ("5 blocks of 60 steps … give 4 dof, '2 SE' ≈ 88% two-sided") describes a case that occurs at no logged seed; the bound (a Cauchy–Schwarz upper bound) carries no t level. The contract must say so where it states the convention, and state item 0's CE reading under its own rule: **branch 2 at 2 of 3 seeds (bound SE/q̂ 0.107 / 0.130 / 0.079) → "not resolvable at this cost", no CE arm-5 run**, unless the audited item 0 says otherwise. This also bears on L15 (3 CE lines) and L46 (CE cost 7.1e13); those belong to the active admin's row.
- "covariances, which are generally positive since all tensors share every batch and xsep (MEMORY_GAIN Prop. 6)": at 1 dof the logged common SE is below the quadrature (indep) at MSE s5 (0.019 vs 0.048) and above it elsewhere; the logs neither confirm nor refute the sign. Keep it as the theory note's statement, not as an observation (soft, R-S2).
- **Excluded-share label: PASS.** "CE debug: 0.49 / 0.22 / 0.37 at s5/6/7, TRACE L93" = logged 0.490 / 0.224 / 0.366. MSE (not stated in the contract; for the result lines): 0.493 (s5), 0.133 (s6); s7 not logged. At CE s5 and MSE s5 the reading rests on about half the network, as L30 says it will be labelled.

**R-H2: PASS** (plug-ins never M4's q; guard labelled). **R-H11: PASS** for the contract (CE/MSE 3 seeds, interim; seed-5-first rule cannot decide alone); the debug values, once cited, are labelled "debug, unaudited, CPU". **R-H12: FAIL (text-only).** TRACE L85–L91 is cited without md5s; cite TRACE.md 47635e41…, item0_ce_debug.out c2bf5c17…, item0_mse_debug_s5s6.out a2a09707…, and the oh1v5_q.py md5 that implements rev 2.4's decision SE (the staged file's default `--pool` is `bound`; CHANGES 2 says it is to be set to this rule "default or pinned in the RUN line": the md5 at commit is for the code auditor). **R-H14: PASS** (new content each revision; rev 2.3 superseded within minutes, no return to an earlier state). **R-S1: PASS. R-S2:** the covariance-sign sentence above (soft).
**Ledger (knowledge debt, flagged to the coordinator, not edited here):** knowledge/RUNS.md has no OH1v5 row; the code worker's CPU runs (smoke/run_smoke.sh 30-step arms 1 and 5 CE/MSE on the tiny model, run_same.sh, item-0 debug on CE s5–7 and MSE s5–6) need rows (SWARM_SETUP §2b: every run of any kind); a knowledge ledger fork adds them.

Required fixes (all text-only; a delta confirmation is enough, no full round):
1. R-H0b+: at L13/L30 state that on the logged data max_{j∈I} B_j = 134–147, so the common SE has 2 blocks (1 dof) at every logged seed of both losses and the sum bound decides; the 4-dof / 88% level applies to no logged seed.
2. R-H0b: cite the item-0 debug values (labelled debug, unaudited) and state the reading rev 2.4 gives on CE: bound SE/q̂ 0.107 / 0.130 / 0.079 → branch 2 at 2 of 3 seeds, "not resolvable at this cost", no CE arm-5 run unless the audited item 0 differs.
3. R-H12: md5s for TRACE.md and the two debug outputs; the oh1v5_q.py md5 that implements the decision SE.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md | Where it has fewer than 3 blocks (≤ 1 dof), the sum of per-tensor SEs ("bound", the Cauchy–Schwarz upper bound, conservative) decides.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md | 5 blocks of 60 steps (k 301–600) give 4 dof, "2 SE" ≈ 88% two-sided
QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md | per-seed block SE ≤ 0.1 of the mean at ≥ 2 of 3 seeds (45%)
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v5 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0b
ROW: BLOCK
SIGN gate=OH1v5 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km2 contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## RUNS rows: item-0 debug runs (CPU) — knowledge_admin:km2 (fork of the calibrated knowledge master km2), 2026-11-30
RULES_AT: 1a605cf HEAD: f7ce376 FRAME_DIFF: read
(The frame diff is SWARM_SETUP §0c additions: misses routed, node requests list the gate's pauses, run summaries read in full, failure cases join calibration. None changes this logging job.)
- Four rows written to knowledge/RUNS.md (lines 391–394). All are DEBUG, CPU on login05, not results, 1 seed per cell, preliminary; gains are weight-basis stand-ins.
- oh1v5_item0_ce_debug (first run, pooling `bound`): SE/q̂ bound 0.107/0.130/0.079 (indep 0.059/0.061/0.038; common 0.070/0.126/0.041); branch 1 yes 3/3; branch 2 > 0.1 at 2/3 under bound (no run), 0/3 under indep and 1/3 under common (may run). The coordinator's reading is confirmed: q̂ > 0 at 3 seeds, q̂ ≈ g·P̂⁻ per tensor to 2–3 digits (worst seen 3%), and branch 2 depended on the pooling rule.
- oh1v5_item0_mse_debug (first run, s5–s6): SE/q̂ bound 0.089/0.236.
- oh1v5_item0_ce_debug_r24 (rev 2.4 pooling): common has 2 blocks at every seed, so the bound decides: 0.107/0.130/0.079. "No CE arm-5 run (branch 2: not resolvable at this cost)". Excluded ΣS̄ share 0.490/0.224/0.366.
- oh1v5_item0_mse_debug_r24 (s5–s6): SE/q̂ 0.089/0.236; prints "arm 5 may run" from 2 seeds.
FLAG (R-H12, to the coordinator and active): the first runs' outputs were overwritten or removed in place. item0_ce_debug.out c2bf5c17… and item0_mse_debug_s5s6.out a2a09707… are named in MD5SUMS but are no longer on disk, and the oh1v5_q.py they ran (69586e73…) has been replaced by 3466737b…. MD5SUMS (14:37) is stale against the staged scripts. The first runs' numbers survive only in TRACE.md (md5 47635e41…). From now on each debug run writes to a new file name, and MD5SUMS is regenerated after each run. The worker folder was still changing while this was logged (check_item0.out rewritten at 14:46; item0_tiny_common.out appeared and was removed), so these rows cite md5s as of about 14:46.
FLAG (R-H11): the MSE "arm 5 may run" is from 2 of 3 seeds (mse_s7_a1.json does not exist); TRACE line 99 requires 3. It is not an item-0 decision.
No contradiction with facts: MSE ḡ 0.41/0.32 is inside F5's MSE range 0.077–0.681 and AF2's 0.016–0.741, and matches the late medians of the oh1v4mse a1 rows.
RUNS: oh1v5_item0_ce_debug oh1v5_item0_mse_debug oh1v5_item0_ce_debug_r24 oh1v5_item0_mse_debug_r24 ROWS WRITTEN SIGN by=knowledge_admin:km2
(rev 2.4 binding lines repeated verbatim so they stay last:)
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v5 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0b
ROW: BLOCK
SIGN gate=OH1v5 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km2 contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## rev 2.5 (56b454932f1b1301ea320f9b5e8334f4), delta round — knowledge_admin:km2 (fork of the calibrated knowledge master km2), 2026-11-30
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json). Contract md5 verified: md5sum = 56b454932f1b1301ea320f9b5e8334f4. Diffed against rev 2.4 (2afcd1df…): changes at L1–3 (header), L13 (SE convention), L25–26 (item-0 debug values), CHANGES block; decision, method and rules unchanged.
RULES_AT: 1a605cf HEAD: 84f8592 FRAME_DIFF: read (SWARM_SETUP: 5 added lines, §0c misses routed, node requests list pauses, run summaries read in full, failure-series calibration; none bears on this audit)
Decision (the active note's DECISION line): whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).

RULINGS (BEST_STEP §0–§1, §8, touched by this contract):
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the 0.999·ρ̂₃₂ factor is the labelled guard on an estimate (charter appendix L391, L395), not an input of the theory's step; order-1 transport is stated as a truncation with ktr a parameter.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: the sum bound is stated as "a Cauchy–Schwarz upper bound, no t level" (L13); no Gaussian level is used to decide on any logged seed.
- L189 "The per-mode form of the expected residual for cross-entropy." and L191 "Anything about more than one step or about the final loss." Obeyed: q̂, D̂, N̂_T, Ŝ_T are "plug-ins, never M4's q" (L56); no end-loss claim is called theory.

R-H0p (whole rev 2.5): PASS. The options (T) transport / (H) the rest are readings of measured plug-ins, not theory objects treated as design choices; the gain is a weight-basis stand-in; "inside the estimates is never inside R" (Method); divergence classes per E10 item 5.

Rev 2.4 findings against the diff:
1. Fix 1 (R-H0b+, SE convention): FIXED. L13 now: "On every logged seed of both losses max_{j∈I} B_j = 134–147, so the pooled series has 2 blocks (1 dof) and the sum bound (a Cauchy–Schwarz upper bound, no t level) decides; the 4-dof / ≈ 88% two-sided level of 5 blocks of 60 steps applies to no logged seed." Checked against debug_run2/item0_{ce,mse}_debug.out: common blocks of 134, 147, 144 (CE s5/6/7) and 134, 138 (MSE s5/6), 2 blocks each, "DECIDES: bound (common has < 3 blocks)" at every seed.
2. Fix 2 (R-H0b, item-0 debug values): FIXED. L25 gives CE excluded share 0.490 / 0.224 / 0.366, branch 1 yes 3/3, bound SE/q̂ 0.107 / 0.130 / 0.079, branch 2 at 2 of 3; MSE s5/s6 share 0.493 / 0.133, SE/q̂ 0.089 / 0.236, "s7 not logged"; L26 states the expected CE reading as "from debug data already seen, not a result". Every number equals debug_run2/item0_ce_debug.out L25–29, L54–58, L83–87 and item0_mse_debug.out L25–29, L54–58, and the CE LOSS line ("branch 2: SE/q^ > 0.1 at 2 of 3 seeds ... no arm-5 run on this loss"). Labelled DEBUG, unaudited; MSE stated as 2 seeds with s7 not logged (R-H11 PASS; the MSE "arm 5 may run" is not taken as a decision, and L37 waits for the MSE arm-1 logs).
3. Fix 3 (R-H12, md5s): md5s CORRECT, PATHS WRONG at HEAD. The worker reorganised $SCRATCH/hn_logs/held/OH1v5/code/ at 14:49–14:52, after rev 2.5 (14:45). md5sum now gives:
   - code/smoke/item0_ce_debug.out = c2bf5c17d2845540af103f3f40a1c5e5 (the round-1 output), not the cited b1708b8b…; b1708b8b7a25ccd5cbcd03325434bbed is code/debug_run2/item0_ce_debug.out.
   - item0_mse_debug.out (ad4ebe97f4bc8c03c3ab81eee74b6391) is code/debug_run2/item0_mse_debug.out; there is no code/smoke/item0_mse_debug.out.
   - TRACE.md: the cited 47635e41d0ba1ab45529ee273bbb930c is now code/debug_run1/staged_round1/TRACE.round1.md (its L85–L94 hold the cited table); code/TRACE.md is now 52d13e6c07d84983735bee94f47ac182.
   - oh1v5_q.py 3466737b6c5bffffbdb4cbe299303367 = code/debug_run2/oh1v5_q.py = bench/oh1v5_q.py: matches.
   - Round 1 rebuilt with its original md5s: code/debug_run1/item0_ce_debug.out c2bf5c17d2845540af103f3f40a1c5e5 and item0_mse_debug_s5s6.out a2a097075960512bf49bdeb31e022e62: match; run by debug_run1/oh1v5_q.py 69586e73ad0df69fe81913f2c588be0c. code/MD5SUMS (d2239b57…, 14:52) now lists debug_run2/ and smoke/ correctly, so the earlier "MD5SUMS stale" flag is closed.
   A reader following L25's path with its md5 gets the round-1 file under the cited rev-2.4 md5: a traceability FAIL (R-H12), text-only.
4. RUNS.md rows 391–394 pointed at the old paths; a correction section is appended at the end of knowledge/RUNS.md (rows unchanged; new paths and md5s; numbers re-read and unchanged).

R-H0b: PARTLY_MEASURED (item 0 computed as debug; D̂, N̂_T and q̂ under gnf not measured). R-H0b+: PASS (the stated SEs and shares equal the logged values). R-H2: PASS (q̂ etc. plug-ins; R only by estimate, guard labelled). R-H11: PASS (debug, unaudited, MSE 2 seeds). R-H12: FAIL (paths, item 3). R-H14: PASS (OH1 v5 is a new entry on OH1v4's results; no loop). R-S1: PASS ("weight-basis", "kernel mode" not conflated). R-S2: PASS.

Required fix (text-only; a delta confirmation is enough, no full round): in L25 replace the paths by code/debug_run2/item0_ce_debug.out (b1708b8b…), code/debug_run2/item0_mse_debug.out (ad4ebe97…), and give TRACE as code/debug_run1/staged_round1/TRACE.round1.md (47635e41…, L85–L94) or cite the current code/TRACE.md with its md5 52d13e6c… and line numbers; name the round-1 files as code/debug_run1/item0_ce_debug.out (c2bf5c17…) and item0_mse_debug_s5s6.out (a2a09707…).

QUOTE: bs_optimizer/knowledge/RUNS.md | Pooling rule rev 2.4 (ruling F2): decision SE = the pooled series' block SE (common)
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v5 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0b
ROW: BLOCK
SIGN gate=OH1v5 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km2 contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
