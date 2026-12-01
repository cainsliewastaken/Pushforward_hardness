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
