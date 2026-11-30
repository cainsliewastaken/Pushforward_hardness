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
