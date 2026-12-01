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
