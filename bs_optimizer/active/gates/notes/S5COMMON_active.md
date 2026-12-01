# S5COMMON — active admin note (active_admin:am3, signer fork; not the proposer)
RULES_AT: 1708912 HEAD: 22f4b8c FRAME_DIFF: read (CHARTER appendix since 1708912, incl. "Rankings of published optimizers are not results"; obeyed: S is the reference only, L28 "the reference"; every pair read is ours-vs-ours or ours-vs-S as a yardstick)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md
DECISION: DERIV S4's per-flop ranking of the candidates below, at 15% precision
AUTHOR: active_admin:am3-proposer (fork)

## RULINGS touched
- L9/L19 (cap = edge of R): obeyed — L27 "a cap-set step is \"cap-set (rough ρ̂)\", never \"inside R\"".
- L191 (§8): obeyed — one-step Δ₁ only; no end-loss claim.
- L23 (no distributional form): obeyed — L36 "E12 (e) convention: P(|t₇| > 2) = 0.086 per pair under normal units" labelled a convention.
- L22 (kernel at end of step): L3 "Reference: d_GN = −G⁺x on F (a stand-in; order 1, kernel at θ)" — labelled stand-in. OK.

## R-H0p (premise) — PASS
- Candidates (L28–L33) are our designs at a fixed protocol, S a reference; no theory object offered as a choice; d_GN labelled stand-in (L3); ρ̂ "rough R ... labelled an estimate" (L22); MSE held (L3, R-H7); 1 seed, single problem, preliminary (L3). Readout U_ij is DERIV rev 1.9's exact pair criterion (L2, L35). No bar, no ranking of published optimizers as a result.

## R-H00 (first) — FAIL (two STRUCTURAL findings)
- S-A1 (STRUCTURAL; decision not reachable at its stated reading): L36 "with 15 pairs per state the union-bound sum is 1.3, so ties and false settles are expected and are reported as such". Over 4 states that is 60 pair tests at 0.086 each, ≈ 5 expected false settles under no effect, and the decision (L6) reads a full ranking. No rule says which pairs the decision reads or how states combine, so a "ranking" can be assembled from false settles. Fix: pre-state the pairs the decision needs (e.g. each of D3, D4-A1/A3, D6-a/b against S, plus the within-task pairs D4-A3 vs A1 and D6-b vs a — the ones the predictions L49–L52 name) and a cross-state rule (e.g. a pair counts as settled only if settled the same way at ≥ 3 of 4 states, otherwise tie), and state the resulting false-settle rate for the decision under no effect.
- S-A2 (STRUCTURAL; the per-flop quantity the decision reads omits a cost): L39–L45 C_i "step only" with D3 = 7.14, D6-a = 10.1, D6-b = 12.6 F, while L27 makes every candidate a capped step "η_c = min(η̂, ρ̂(u))" and L56 prices "ρ̂ k32 on 256 (≈ 106 F)" per candidate per batch. A design that caps at ρ̂ pays that estimate in training: OHCE/km3's audited split (DERIV rev 1.9 S1 L43: "CE: 119.5 / 115.0 F step (106.2 F of it the root test)") makes the root test the dominant step cost. Leaving it out of C_i biases U_ij toward capped candidates by up to ~10× in cost. Fix: include the cap's estimate in C_i for every capped candidate (106 F at k32 per step, or an amortised refresh labelled [model; §8 L191] with its refresh stated), and state whether S is capped (L28 does not say; if S is uncapped, say so and its C has no ρ̂ term).
- Liveness: the decision is live (DERIV signed 9dafd872; S5-common named there). The candidates' own runs (D3/D4/D6) are not prerequisites: S5COMMON builds each candidate itself at the common protocol (L34). But it reuses D4's replay/oracle and D6's shadow code paths (L34, L17, L25–26), which are staged, not installed: WORDING W1 — add to the RUN PLAN preconditions "D4 code_r22 and D6 code_r46b installed and code-audited; S5COMMON's script audited by cam with tm5's R-H1b".
- Cost of the readout: L55–L58 check: 215 F × 192 = 4.13e4 F; + 0.7e3 + 2.3e3 + 4.4e3 ≈ 4.9e4 F ≈ 7.4e12 flops; 2.9 ms/F → ≈ 2.4 min compute, 10–20 min wall: small, login-GPU lane. Proportionate.
R-H00: FAIL
SIGN gate=S5COMMON role=active rule=R-H00 verdict=FAIL by=active_admin:am3 contract_md5=3665935ce05a4387127ddda082fd1861 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p

## Needed? and row
- R-H0a: PARTLY_ANSWERED (L11) — correct: pair criterion and E12 given; Δ₁ per candidate not measured. PASS.
- R-H0b: NOT_MEASURED at common states (L12) — correct as far as stated (D3/D4/D6 not run; F20 stand-in corners, preliminary). PASS.
- R-H0c: NOT_DONE_BEFORE (L13). PASS.
- R-H5: not a repeat — D3's η*_B, D4's A1/A3 and D6's a/b are rebuilt on common states/batches/F so cross-candidate pairs exist (L34); F18–F20 used stand-in corners and no per-flop pairs (L13). Lookups present (L66–69). PASS.
- R-H6: theory cited (DERIV rev 1.9 S2/S4/S5, E9–E12, O4, M2, MEMORY_GAIN, BEST_STEP §7) and facts (F1c, F20 preliminary, F21, FL1); constants disclosed (B = 8 per tm5's DERIV check; seeds; rate 0.025 from F1c). PASS on backing; the cost constants are S-A2.
- R-H8: predictions numeric (L49–L52); readout cost in flops and wall (L55–L58). PASS for the readout; the per-flop C_i of the decision is S-A2 (under R-H00).
- R-H10: login-GPU lane, coordinator-scheduled, CPU smoke first (L59, L62). PASS.
- R-H13: check_repro in RUN PLAN step 2 (L63). PASS.
- R-H14: new item (L69). PASS.
- R-S3: one script reusing existing paths (L7). PASS.
ROW: BLOCK
SIGN gate=S5COMMON role=active rule=ROW verdict=BLOCK by=active_admin:am3 contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H00

## Findings
- STRUCTURAL S-A1: pre-stated pair family and cross-state rule; state the decision's false-settle rate under no effect.
- STRUCTURAL S-A2: include the ρ̂ cap estimate (or its amortised refresh, labelled [model]) in C_i of every capped candidate; say whether S is capped.
- WORDING W1: RUN PLAN preconditions — D4 code_r22 and D6 code_r46b installed and audited; S5COMMON's own code audited (cam + tm5 R-H1b).
- WORDING W2: L43 D4-A3's "≈ 2 (count at code audit)" — label C_{A3} as provisional until counted; a pair involving A3 that flips under ±2 F is reported as cost-sensitive.

CONSOLIDATED: PENDING (theory, closed, knowledge)

## Delta round on rev 1.1 (signer fork, active_admin:am3)
RULES_AT: 1708912 HEAD: 29a65b6 FRAME_DIFF: read (no frame change since the rev 1 entry)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision

R-H0p on the whole of rev 1.1: PASS. L2 "This ranks one step at these states, not training per flop (§8 L191)"; L3 "Measured quantity: the real-loss decrease ΔL_F. Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ]"; S is "a reference point. Pairs against S are yardsticks, not a result about SOAP" (frame line on published-optimizer rankings obeyed); D6-a/b "a stand-in for D6's design"; cap-set steps "may have left R, and are classified (E10, L390)"; the false-settle figure "an E12 (e) convention, not a probability claim (L23)".

S-A1 (pair family, cross-state rule): RESOLVED. Pre-registered P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b); a pair is settled when U on ΔL_F has the same sign at ≥ 3 of 4 states, each at |U| > 2 SE; others are a printed record only. Checked: 2 · C(4,3) · 0.043³ ≈ 6.4e-4 per pair, ≈ 2e-3 for 3, as stated, labelled a convention since states share F and batches.
S-A2 (cap cost in C_i): RESOLVED. "Its design cost of 106.3 F is in C_i (F21's row)"; S is uncapped; D3 113.4, D6-a 116.4, D6-b 118.9 F; [model] tags may not enter a settled pair. The 256-pool ρ̂ (850.4 F) is readout-side, not in C_i — correct, since it isn't a design cost.
W1 (preconditions) and W2 (A3 provisional) applied: RUN PLAN item 0; "A3 ≈ 12.1 at oracle, provisional; not ranked".

R-H00 on rev 1.1: PASS.
- Does the decision still serve DERIV S4 at 15% with D4 out? Yes, for the part it now claims: S4's choice between the D3 and D6 lines. D3–D4 and D4–D6 are [open] for S4 with a stated reason, since D4's arms are oracle and their costs don't price the oracle readings. The D4 line's per-flop placement stays with S4/S1 after D4's own run; it isn't decided here. The three deciding C_i differ by ≤ 5% and share the 106.3 F cap, so the pairs are decided almost wholly by ΔL_F, which the 2-SE / 3-of-4 rule reads. That is consistent with DERIV's 15% tie rule (a tie is a stated outcome).
- Cost in proportion: ≈ 2.2e5 F ≈ 3.3e13 flops, 20–30 min, login-GPU lane: small, one run. Note: 77% of it (850.4 F × 192 ≈ 1.6e5 F) is the readout-side 256-pool ρ̂ classification check. That is in proportion at this size, but see W3.
SIGN gate=S5COMMON role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p

Row on rev 1.1: R-H0a–c and Needed? PASS (L17–L21; the seed reuse is now stated). R-H5 PASS. R-H6 PASS. R-H8 PASS (predictions L56–L61 numeric, tm5's inserted; cost restated). R-H10 PASS (login-GPU lane, CPU smoke first, item 0 preconditions). R-H13 PASS (check_repro, item 2). R-H14 PASS. R-S3 PASS.
ROW: PASS
SIGN gate=S5COMMON role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

Findings (WORDING, non-blocking):
- W3 (R-S3, efficiency): the 256-pool classification ρ̂ is needed only where a step is cap-set (or within a stated margin of ρ̂₃₂). Computing it only there would cut most of the 1.6e5 F. Optional; the cost is already small.
- Flag for the theory row (R-H7, not judged here): D6-a/b use the ppool shadow gains, "the estimator of the open miss oh1v4_T6_bias". The contract says the late bias is 0.002–0.008 and changes no gain used; at k = 150 the early-phase bias may still be larger. tm5 to confirm the k = 150 state is outside the miss's range, or label that state's D6 readings conditional on T6BIAS.

CONSOLIDATED: PENDING (theory, closed, knowledge)

## Rev 1.2 active row and consolidation (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 258390b FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md md5 5dc5493c44e83fa2b9ba741dd553c219
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
RULINGS (touched, verbatim, BEST_STEP): L21 "The infinite series is the result; no partial sum is a result." — obeyed: Δ₁ is a labelled order-1 prediction, the decision reads ΔL_F (L3, L49–50). L23 "No distributional form (no Gaussian) is assumed." — obeyed: the |t₇| > 2.64 rule is "E12 (e)'s normal-units convention, not a probability claim (L23)" (L12). L191 (§8) "Anything about more than one step or about the final loss" — obeyed: "This ranks one step at these states, not training per flop" (L2). L9/L19 (cap = edge of R) — obeyed: caps are each design's labelled root-test estimates; cap-set steps "may have left R and are classified (E10, L390)" (L47); S and D4 arms uncapped as their own definitions, not a cap/no-cap option.

Diff rev 1.1 (10825c24) → rev 1.2 (5dc5493c), classified: (1) single cross-state per-pair test, Bonferroni |t₇| > 2.64 — STRUCTURAL (decision rule); (2) D6-a/b cap k24 72.0 F, D3 k32 106.3 F — STRUCTURAL (method, cost); (3) 256-pool ρ̂ dropped, cost 2.2e5 → 4.2e4 F — STRUCTURAL (cost class); (4) D6 readings and P1–P3 conditional on ppool (T6BIAS, BESTGAIN), bias_lw at k = 150 — STRUCTURAL (reading rule); (5) predictions restated — STRUCTURAL (prediction); (6) frame stamp, citations, D4-cells note, "unresolved" — WORDING. The CHANGES list's own classification matches.

R-H0p (whole rev 1.2): PASS. Readings restated: ΔL_F per (batch, sequence) at fixed states is a measured one-step decrease (fact, not theory); U_ij its per-flop contrast; Δ₁ a labelled order-1 prediction checked against it; S "a reference point. Pairs against S are yardsticks, not a result about SOAP" (L9; CHARTER L425 obeyed); D6-a/b "a stand-in for D6's design" (L37), gains labelled conditional (L38) — an estimator not taken for the theory's gain; no reference used as a bar; no spread as an error bound; no path-effect reading (CHARTER L426); R kept rough (L47, CHARTER L401).
R-H00: PASS. QUOTE L11 "The pair is settled in that mean's direction when |mean| > 2.64 SE, using E12 (b)'s two-term SE at 7 dof." Outcomes (settled either way / unresolved) change S4's D3-vs-D6 ranking; P3 (D6-a vs D6-b, same gain) and the per-candidate Δ₁-vs-ΔL_F check change S4 now; P1/P2 change it conditionally on BESTGAIN (L40). Cost recounted: 304 + 768 = 1072 F per state×batch, ×32 = 3.43e4, +7.4e3 = 4.17e4 F ≈ 6.3e12 flops, ≈ 2 min compute, 10–15 min wall, login-GPU lane: in proportion.
Row: R-H0a–c and Needed? PASS (L17–22: PARTLY_ANSWERED / NOT_MEASURED / NOT_DONE_BEFORE, consistent with the theory, knowledge and closed rows). R-H5 PASS (Lookups L79–84; overlap with D3/D4/D6 protocols stated L19–21, L36). R-H6 PASS (DERIV S4, E12 (b), O4, MEMORY_GAIN Thm 3/5/5W cited; C_i counts disclosed and fixed at code audit, L52). R-H8 PASS (tm5's numeric predictions L59–64; cost in F, flops and wall). R-H10 PASS (CPU smoke, check_repro, login-GPU lane, stop markers L73–77). R-H13 PASS (check_repro, item 2). R-H14 PASS (new item). R-S3 PASS (one script, one replay, one readout; no duplicate of D3/D4/D6, which keep their own protocols).
WORDING (non-blocking, to the next structural revision or the RUN-line note):
- W-A1 (L6/L40): say in the Decision that P1/P2 enter S4 only once BESTGAIN reports (re-read under its gain target), while P3 and the Δ₁-vs-ΔL_F check feed S4 now.
- Carry tm5 W8–W10 and km3 W1 (cap-order effect at cap-set states with cap-set counts per candidate; frame stamp; (iv) out of the prediction list; dropped pool check rests on F21's CE row).

CARRIED: 5dc5493c44e83fa2b9ba741dd553c219 roles=closed | closed cm (ROW PASS on 10825c24): rev 1.2 changes the test rule, each candidate's cap order and cost, drops a readout-side check, adds the ppool conditional label and restates predictions; none touches a repeat, closure, on-hold item, movement history or the baseline/counting rule (R-H4: F21 counts unchanged); the conditional label cites open active tasks (T6BIAS, BESTGAIN), not on-hold items; items 3 and 5 apply cm's own W3/W6.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md | The pair is settled in that mean's direction when |mean| > 2.64 SE, using E12 (b)'s two-term SE at 7 dof.
R-H00: PASS
SIGN gate=S5COMMON role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=S5COMMON role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation on 5dc5493c: theory tm5 ROW PASS (S5COMMON_theory.md L147–148), knowledge km3 ROW PASS (S5COMMON_knowledge.md L186–187), closed cm ROW PASS on 10825c24 carried (CARRIED above), active am4 PASS (above).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=S5COMMON role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H00
Next (not a gate line): RUN PLAN item 0 — S5COMMON's script to be written (gated worker) and code-audited (cam) with tm5's R-H1b trace; D4 code_r22 and D6 code_r46b installed (a97b558). RUN lines with the code.

## RUN lines (active_admin:am4 fork, 2026-11-30, after install of code_r14 at bench tree 1d8de9de)
RULES_AT: 7d8eaea HEAD: 87fd85b FRAME_DIFF: read (CHARTER +1 line, SWARM_SETUP 2 lines: master restart line; no change to this contract's items)
Install check: bench/s5c_readout.py 9865e328a3e03047be372828db18f6da, bench/run_s5c.sh da55b876133ea5e71ce3c419ca278ec2 (mode 755), bench/wrap_common.sh 7cf5f346565601234f443950799fcaeb = held/S5COMMON/code_r14 MD5SUMS; these are the files of cam's CODE PASS (S5COMMON_code.md L156-157).
RUN: s5c_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh replay $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5
RUN: s5c_readout_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh readout $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 $SCRATCH/hn_logs/bso_S5C/s5c_readout_ce_s5
runs md5 (installed gate_check runs_md5 over the two RUN lines, no PLAN/PASSMARK lines, as in cam's CODE SIGN): cf5a7a9f4c9e65bb748881331be51cb6 = code note's runs=.
RUN NOTE:
- Lane: login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled; order replay then readout (readout refuses without the replay dir; no PLAN line, so the coordinator queues readout after replay's exit 0 and "S5C REPLAY OK").
- Pass markers: replay "S5C REPLAY OK"; readout "S5C OK". Stop markers: REPLAY MISMATCH (F1c check, exit 1), INVESTIGATE, any wrap_common refusal (exit 3), PROVENANCE CHANGED (exit 5).
- F1c check at rel <= 1e-6 on every state used (150, 300, 500, 550) against F1c's json (a9cde7cf); cam: achievable on GPU (D4's replay matched to ~5e-11).
- Cap factors printed per candidate: D3 at rho^_32 itself (1.0, "cap-set (at rho^_32)"), D6-a/D6-b/D4-A3 at 0.999; every capped step "cap-set", never "inside R".
- Carried wording: tm5 W8-W10, km3 W1 (pool check scope), am4 W-A1 (P1/P2 feed DERIV S4 once BESTGAIN reports; P3 and the order-1 check feed it now). One seed, CE, one bench: preliminary.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md | at common CE states, batches and scoring set, which candidate step gives the most one-step loss decrease per flop?
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H00 RUN-CALL: PASS. The installed code is the audited code; the RUN lines equal the code note's; runs= binds them. Last active signs (L90-95) are am4's only on 5dc5493c; closed carries via CARRIED L87 with am4 SIGNs after it.
SIGN gate=S5COMMON role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 runs=cf5a7a9f4c9e65bb748881331be51cb6 items=R-H00

## Rev 1.3 (proposer: active_admin:am4-proposer (fork), 2026-11-30)
RULES_AT: 7d8eaea HEAD: 094c272 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md md5 d247152572e4988bb68a4a529859bc6a
AUTHOR: active_admin:am4-proposer (fork)
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
Proposer checks (not a signature): R-H0p — no candidate is self-scaled; ḡ_D is a labelled stand-in numerator (512-sequence halves); cap-set steps labelled, never "inside R"; no estimator taken for a theory quantity; no ranking of published optimizers as a result (S record-only). Needed?: not answered by D3 (own protocol, 1 batch) or the D6 TEST (4 CPU batches, no SE); the replay is reused by md5, not rerun. Re-check: theory (items 1, 2, 4, 5), knowledge (3, 5), active (1–3), closed (3: replay reuse).

## Rev 1.3 active row (active_admin:am4, separate fork from the proposer, 2026-11-30)
RULES_AT: 7d8eaea HEAD: a519f0d FRAME_DIFF: read
Frame diff 7d8eaea..HEAD: CHARTER (restart line; GPU-node rule) and SWARM_SETUP wording; none touches this row's items.
Checked text: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md (md5 d247152572e4988bb68a4a529859bc6a) against rev 1.2 (5dc5493c) by diff.
CHANGES check: items 1-5 STRUCTURAL and 6 WORDING are correctly classed. Unlisted, wording only: the "Code-audit items" section and the rev 1.1/1.2 CHANGES history are deleted (W-I1); D4-A1/A3 now read "as rev 1.2" by reference (their c*/Σ̂ detail lives only in rev 1.2).
R-H0p: PASS. "scaled by O4 with numerator ḡ_{Dh}·u in place of the self-projection ⟨mix, u⟩" (L29) and "η_D3 = −ḡ_{Dh}·u/(uᵀG_B u)" (L27): no candidate's numerator comes from its own direction's memory; S is SOAP's own scale, D4 arms oracle and unranked. "Any step still at its cap is labelled \"cap-set (estimate; may have left R)\", never \"inside R\"" (L31): capped candidates labelled (E10, L390). c_num is labelled a stand-in (L34). No estimator is taken for a theory quantity; ΔL_F decides, Δ₁ is a labelled order-1 truncation (L3). No ranking of published optimizers (L9: pairs against S are yardsticks). Per-step causes first: the change answers the measured scale cause (tm5 D3/D6 scoring).
R-H00: PASS. "DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision" (L7). "P3 and the Δ₁-vs-ΔL_F check feed S4 now. P1 and P2 enter S4 only once BESTGAIN reports" (L10): each settled pair changes S4's ranking; an unresolved pair keeps S4's tie rule. Effort small (code delta, one readout, no replay); cost recomputed: 9 readings × 128 F = 1152 F + ≈304 F builds ≈ 1460 F × 32 = 4.67e4 F, + ≈0.8e3 F (ḡ halves, Σ̂) ≈ 4.8e4 F ≈ 7.2e12 flops, matches L43.
R-H0a-c / Needed?: PASS. Block present (L15-19); R-H0b "NOT_MEASURED at common states" holds (D3 used its own protocol, 1 batch; D6 TEST 4 CPU batches, no SE, L17); R-H0c rev 1.2's readout never ran (L18).
R-H5: PASS. Lookups present (L51-54); reuse of the replay is stated and cited by md5 (L22), not a repeat.
R-H6: PASS, incl. (c). "A pair settles only where both readings settle in the same direction ... This adds no constant" (L12); |t₇| > 2.64 and FWER 0.10 are E12 (e)'s stated convention carried from signed rev 1.2 (L11), a property of the rule, not a decision-bearing underived constant; c_num is a counted cost fixed at code audit, equal across the three ranked candidates. Theory cited: DERIV rev 1.9, E9-E12, O4, MEMORY_GAIN §11 (L52).
R-H8: PASS. Proposer predictions are numbers with facts cited (L37-40); theory admin's in its note; cost in F, flops and wall (L43-44).
R-H10: PASS. "S5COMMON code delta (code_r15 ...) code-audited by cam, R-H1b by tm5, installed; wrapper sources bench/wrap_common.sh" (L47); CPU smoke on login05 as a quick CPU job, GPU readout on the swarm's GPU node (L44, L48-49); readout only, no replay. RUN lines for s5c_readout13_ce_s5 come with the code (W-I2: the existing RUN line s5c_readout_ce_s5 above belongs to rev 1.2; rev 1.3's RUN line must use the new label and its own runs=).
R-H13: PASS. check_repro before the readout (L49).
R-H14: PASS. Same task, new revision with a new scale cause and a reused replay; not a loop.
R-S3: PASS. One readout, no replay.
WORDING (non-blocking): W-I1 list the deleted Code-audit items section and history in CHANGES, or restore the audit items (they guide the code_r15 audit); W-I2 above; W-I3 state that the D₁/D₂ halves give a 7-dof SE each, as the single-read test did.
CARRIED: d247152572e4988bb68a4a529859bc6a roles=none | item 3 (replay reused, cost) touches closed and knowledge; items 1, 2, 4, 5 touch theory; no earlier signature carries
QUOTE: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md | A pair settles only where both readings settle in the same direction; otherwise it is "unresolved".
R-H00: PASS
SIGN gate=S5COMMON role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H00,R-H0p
ROW: PASS
SIGN gate=S5COMMON role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, knowledge km3, closed cm on d2471525)

## Consolidation, rev 1.3 (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 343ddce FRAME_DIFF: read
Rows on d247152572e4988bb68a4a529859bc6a (last SIGN per role, all on this md5, no carry needed): active am4 R-H00 PASS + ROW PASS (L141, L143; 23ba070); theory tm5 R-H0a PARTLY_ANSWERED + ROW PASS (S5COMMON_theory.md L213, L215; 19a4423); knowledge km3 R-H0b NOT_MEASURED + ROW PASS (S5COMMON_knowledge.md L214, L216; e995adf); closed cm R-H0c NOT_DONE_BEFORE + ROW PASS (S5COMMON_closed.md L174, L176).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=S5COMMON role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H00
CARRY-TO-RUN-NOTE (rev 1.3 open wording, applied in the code_r15 README / RUN note or the next structural revision): active W-I1 (list the deleted "Code-audit items" section and change history), W-I2 (readout RUN line uses the new label s5c_readout13_ce_s5 with its own runs md5), W-I3 (state the dof of each half's SE); tm5 W-E1 (name the D3 candidate "D3-gD": D numerator, batch denominator, a new stand-in, not D3's eta*_B or eta*_D), W-E2 (print c_num and each P1/P2 mean at c = c_num and c = 0, as a record), W-E3 (D6 TEST used D seed 63000; this run 31001); km3 W2 (done.txt L194 is the killed exit-143 attempt; the state-writing replay is L199/L200), W3 (name the generator for D1/D2: GPU, TF32 off), W4 (C_i prices a design's per-step fresh numerator, not this run's compute); cm W9 (cite done.txt L199/L200 and replay.log L17, L23 for the F20 matches), W10 ("T6BIAS has ended" carries "provisionally the comparator"). FLAG (cm): knowledge/RUNS.md has a row only for the killed attempt (L501); the exit-0 replay needs its RUNS row before s5c_readout13_ce_s5 can pass the gate (SWARM_SETUP 2b).

## RUN line, rev 1.3 readout (active_admin:am4 fork, after install 6974561 of code_r15)
RULES_AT: 7d8eaea HEAD: a870142 FRAME_DIFF: read
Install check: bench/s5c_readout.py 019320c5a0e5be878741d967ab1257f4, bench/run_s5c.sh 8cb1152037dfcfc68e21c1c9fe5e9df9 (mode 755), bench/wrap_common.sh 7cf5f346565601234f443950799fcaeb = code_r15 MD5SUMS.
RUN: s5c_readout13_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh readout $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 $SCRATCH/hn_logs/bso_S5C/s5c_readout13_ce_s5
RUN NOTE (s5c_readout13_ce_s5):
- Lane: the swarm's one GPU node (login01 now), through runq with GATE=S5COMMON; reads the exit-0 replay dir $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 (done.txt L199/L200; RUNS L503), states pinned by md5: k150 5cdec3c8e22cdb2cd93a933d38d86dd5, k300 ce8098602bb46a914919a7dd4d81d90f, k500 e5fc3049803e01c81a104c6176cd5674, k550 2458422d398713503f5bdca2caeb74a1. No new replay.
- Pass markers: S5C DONE, S5C OK (wrapper last line). Stop markers: STATE MD5 MISMATCH, REPLAY MISMATCH, INVESTIGATE (exit 8), NONFINITE, OVERLAP, PROVENANCE CHANGED.
- The superseded RUN line s5c_readout_ce_s5 (rev 1.2, held, never ran) is not to be run.
- Carried wording (CARRY-TO-RUN-NOTE above): candidate named D3-gD; C_NUM printed and each P1/P2 mean recorded at c = c_num and c = 0; D1/D2 halves from seed 31001; per-half dof stated; eta < 0 with the independent numerator is a signed step along -u, capped two-sided (tm5 ruling), counted per candidate; labels "1 seed, CE, one bench, preliminary"; capped steps "cap-set", never "inside R"; P1/P2 conditional on BESTGAIN (open).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md | A pair settles only where both readings settle in the same direction; otherwise it is "unresolved".
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H00 RUN-CALL: PASS. The installed code is code_r15 (CODE PASS cam; R-H1b tm5 1dadafe); the RUN line is the rev 1.3 RUN PLAN's readout on the reused states; runs= binds the note's RUN lines.
SIGN gate=S5COMMON role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=d247152572e4988bb68a4a529859bc6a runs=e049176c3f14fdb72c28b169170359b5 items=R-H00

## Rev 1.4 (pool md5 pin at the replay's TF32 setting): proposer's record (active_admin:am4-proposer, fork of the active expert, 2026-12-01; GATE: S5COMMON; no commit, no run, no GPU)
RULES_AT: 66e622a HEAD: c881c0f FRAME_DIFF: read (rev7 gate install 6699a9e; administrators commit their own notes; GPU node rule as amended 2026-12-01)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md md5 da7d046987297deb6463448ba0d22034
AUTHOR: active_admin:am4-proposer (fork)
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
Source of the change: theory decision branch (b), S5COMMON_theory.md L244–L285 (be34508): pin 718b0b1b… at TF32 on, no fresh replay, no GPU pin run for F1c/F20; code musts S5COMMON_code.md L247–L262 (a38ec81); TF32POOL_code.md (129d33c).
Pin check (done before writing, per the brief): the pool depends only on seed, K, B, loss and the flag (bso.py L64–L67, `ys.gs.manual_seed(555 + 1000 * (ys.SEED - 5))`, K·B sequences). D1 diagnostic: K = 600, B = ys.B (gpu_replay_test.py L12, md5 1dae460c…), YSEED/YLOSS/YB unset, so defaults seed 5, CE, B 32 (yardstick_seq.py L34–L36; COMMAND.md L13); pool md5 718b0b1ba5c9ac500396aa6699f3d693 at "TF32 True" (gpu_replay_2026-12-01.log L6; 18eb45c8… at False, L3). S5COMMON: RUN line YSEED=5 YLOSS=ce YK=600, no YB (run_s5c.sh L54 exports YDEV YLOSS YSEED YLR YK only), so B 32; replay SETTINGS "loss ce seed 5 lr 0.025 K 600" (s5c_ce_s5/replay.log L11). All four agree: pin written.
Note: rev 1.3 had no TF32 sentence to replace (theory L275 "rev 1.3's flag sentence"); rev 1.4 adds it as a Protocol bullet after Readout with theory's wording, plus the stop marker in RUN PLAN step 2 and code_r17 in step 0.
CHANGES classification (charter appendix "Structural vs wording vs code", L410, and "Structural changes after a pass", L419; SWARM_SETUP §0c): no STRUCTURAL item. The md5 pin is "md5s ... numbers restated from their source" (L410, wording); the flag bullet names the stream the existing OVERLAP stop already guards (rev 1.3 L24, L33), as theory classifies it for its row (S5COMMON_theory.md L276: WORDING, "my signatures carry (CARRIED: theory)"); the new marker is in the existing INVESTIGATE stop class and is implemented by code_r17, which is code-row work ("Code implementing a signed method needs only the code auditor", L410). Closed (no repeat, closure or hold touched) and knowledge (no fact, number from a fact or cost changed; the pin's source is the D1 diagnostic log) are not touched. The active row re-signs the current md5 (gate: the active admin always signs the current version), by a non-author active fork; code: cam's code_r17 audit and CODE sign at the new tree.
CARRIED: da7d046987297deb6463448ba0d22034 roles=theory,closed,knowledge | rev 1.4 is wording for these rows (L410: md5 pin restated from the D1 log; flag bullet restores the overlap stop's named object, theory's own classification S5COMMON_theory.md L276); code row = cam's code_r17 audit
RUN lines: kept, unchanged (s5c_readout13_ce_s5, command as above; the readout command and label do not change). No PLAN, PASSMARK or PLANLOG lines; runs digest unchanged: runs_md5(run_lines, plan_lines) = e049176c3f14fdb72c28b169170359b5 (computed with the installed gate_check.py functions at HEAD c881c0f).
RUN NOTE amendment (s5c_readout13_ce_s5, rev 1.4): stop markers add `POOL MD5 MISMATCH: got <md5> want 718b0b1ba5c9ac500396aa6699f3d693 INVESTIGATE` (column 0, exit 8, printed before the overlap check and any reading; the gate's INVESTIGATE stop class); the CPU smoke prints `POOL MD5 NOT CHECKED (cpu)` and does not stop. The run waits for code_r17 (cam CODE PASS and sign at the install tree; tm5 R-H1b of the changed stop) and for an empty-GPU node. Whether the TF32-on pool overlaps the read sets is first checked on the GPU at this run; no recorded S5COMMON result used the wrong pool (S5COMMON_theory.md L265–L269).
Owed after commit: a non-author active fork's R-H00 (runs=e049176c), ROW and CONSOLIDATED on da7d0469 with carried=theory,closed,knowledge (node/sign.py, which needs the contract committed); this proposer does not sign.

## Rev 1.4 active row (active_admin:am4, active expert fork, GATE: S5COMMON, 2026-12-01; not the author, who is active_admin:am4-proposer)
RULES_AT: 66e622a HEAD: 38ae9e5 FRAME_DIFF: read (gate v6 rev7 installed 6699a9e; administrators commit their own notes; GPU node rule as amended 2026-12-01; SWARM_SETUP §0 lean entries). None changes the active row.
Contract: bs_optimizer/active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md, md5 da7d046987297deb6463448ba0d22034 (verified, committed be37d77); previous rev 1.3 d247152572e4988bb68a4a529859bc6a.
RULINGS touched: BEST_STEP §8 L191 (one step only; unchanged); L9/L19 (cap = edge of R; cap-set labels unchanged from rev 1.3).
- Diff rev 1.3 -> rev 1.4 (diff, read line by line): L1 title (rev and date); L5 rev 1.4 note; L35 new Protocol bullet "TF32 flags (rev 1.4)"; L50 RUN PLAN step 0 names code_r17; L52 RUN PLAN step 2 adds the stop marker `POOL MD5 MISMATCH ... INVESTIGATE` (exit 8); L66-L70 CHANGES (rev 1.4). Nothing else: question, candidates, sets, seeds, test, predictions, cost and the RUN line are unchanged. Confined to the Protocol bullet, the RUN PLAN (step 0 and the stop marker) and CHANGES, plus title/note lines. No undeclared change.
- R-H0p on the whole revision: readout sets and measurements stay at TF32 off (KG2); only the training pool and D6's shadow draws, which the overlap check hashes, are drawn at the replay's setting (TF32 on), as theory decided (S5COMMON_theory.md L244-L285, branch (b)). The pin restates a logged value; no tolerance; no estimate called R; no theory object made an option; no ranking. Premise sound.
- Pin check: bso.py L64-L67 make_pool seeds ys.gs with 555 + 1000 (SEED - 5) and draws K·B sequences, as the contract cites. Diagnostic: gpu_replay_test.py (md5 1dae460c) L12 K = 600, B = ys.B; L31-L33 flag, make_pool(K), md5 of pool[0]; YSEED/YLOSS/YB unset, so seed 5, CE, B 32 (yardstick_seq.py L34-L36). Log gpu_replay_2026-12-01.log L6: "TF32 True ... pool md5 718b0b1ba5c9ac500396aa6699f3d693" (L3: 18eb45c8... at False). S5COMMON: RUN line YLOSS=ce YSEED=5 YK=600, no YB (run_s5c.sh L54 exports YDEV YLOSS YSEED YLR YK), so B 32. Seed 5, CE, K 600, B 32 on both sides: the pin holds. The diagnostic GPU was an A100 on login06; a different GPU type at the run could give another md5, which the stop marker catches (exit 8, INVESTIGATE) before any reading: safe, not a defect. Knowledge row for the diagnostic: RUNS.md d1_gpu_replay_diag (knowledge's working tree, its own commit).
- Classification (CHARTER L410, L419; SWARM_SETUP §0c): WORDING for theory, closed and knowledge, code work for the code row. Why it differs from D1 rev 2.7 (STRUCTURAL for theory and code, D1_active.md L172-L179): in D1 the TF32 setting decides how the reference object itself is computed (pool, replay 150 -> 160 and muon_step make d_k, the step that is scored), so object identity and theory's prediction changed. In S5COMMON the pool enters only the OVERLAP guard (rev 1.3 L24 "Disjoint from ... the training pool", L33 OVERLAP stop); the states are reused by md5, no replay is run, and every scored reading stays at TF32 off. The bullet names the stream that guard already meant (theory's own call, S5COMMON_theory.md L276) and the md5 is a number restated from its source (L410 lists md5s as wording). The new marker is a stop in the existing INVESTIGATE class that guards an existing check; it is not "the stop condition" of L410 (the contract's stop condition, "the result good enough for the decision", is unchanged). Even read as structural, its area is code only, which code_r17's audit covers; closed (no repeat, closure, hold) and knowledge (no fact or measured value) are untouched. So CARRIED roles=theory,closed,knowledge (proposer's record above) is allowed by the written rule and binds through these SIGNs (gate_check L817-L833).
- RUN line unchanged; sign.py computes runs=e049176c3f14fdb72c28b169170359b5, the same digest as the rev 1.3 R-H00 RUN-CALL sign. PASS.
- "Whether the TF32-on pool overlaps the read sets is first checked on the GPU at the first run after the code fix" (L35): correct; the CPU smoke cannot check it (different stream; POOL MD5 NOT CHECKED (cpu), no stop), and no recorded result used an overlap check (S5COMMON_theory.md L265-L269). An OVERLAP at that run stops it (rev 1.3 L33). PASS.
- Row: R-H00 PASS (decision unchanged: DERIV S4's one-step per-flop ranking at 15%). R-H0a-c PASS (Needed? unchanged; theory decision cited). R-H5 PASS. R-H6 PASS (the md5 is a measured identity, not a tuned constant). R-H8 PASS (predictions unchanged). R-H10 PASS (readout only, on the swarm's GPU node, never login05; login-GPU class with notice). R-H13 PASS (check_repro first). R-H14 PASS (same item, new content). R-S3 PASS.
- WORDING findings: none.
- CONSOLIDATED on da7d0469: theory tm5, closed cm and knowledge km3 signed rev 1.3 (L213/L215, L174/L176, L214/L216 of their notes) and carry by the CARRIED line; this active row signs now. The run still waits on: code_r17 CODE PASS by cam and its install, cam's CODE sign at the install tree, tm5's R-H1b of the changed stop (S5COMMON_theory.md L272-L274), and a GPU node under the GPU node rule, with the RUN NOTICE to the lean coordinator.
R-H00: PASS
ROW: PASS
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=S5COMMON role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=da7d046987297deb6463448ba0d22034 runs=e049176c3f14fdb72c28b169170359b5 carried=theory,closed,knowledge items=R-H00,R-H0p
SIGN gate=S5COMMON role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=da7d046987297deb6463448ba0d22034 carried=theory,closed,knowledge items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=S5COMMON role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=da7d046987297deb6463448ba0d22034 carried=theory,closed,knowledge items=R-H00
QUOTE: bs_optimizer/active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md | Whether the TF32-on pool overlaps the read sets is first checked on the GPU at the first run after the code fix.
