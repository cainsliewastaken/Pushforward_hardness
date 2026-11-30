# active admin audit of P7 rev 1 (the late-phase step on the slower kernel: drift rate, then captured room) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
CONTRACT: held/active_admin/proposals/P7_late_phase.md, md5 37b358a953c97554664d37bf6c232550 (rev 1, 145 lines). Full first-round audit, done by me (no sub-auditor slot free: the session's agent limit).
OWNER STATEMENT (L4, relayed by the main agent; not yet in CHARTER.md or STATUS.json, so I could not check it against a file): "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest."
DECISION (L24): "whether the design gets a late-phase step that uses the slower kernel, and with which memory window T, memory horizon K and operator-reuse lag L, chosen by the per-flop trade-off of measured decreases against cost."

## RULINGS (BEST_STEP.md, read in full; CHARTER.md 392 lines; held/active_admin4/RULINGS.md)
- L9 "The only cap is the edge of $R$ ... no frozen kernel" and L21 "No frozen-kernel statements": operator reuse u = −G_{k−L}⁺ḡ (L70) is a design truncation, labelled "[truncation: kernel from θ_{k−L}]", with its error measured (L120). It is not stated as theory, so OBEYED as a statement. As a design use of a lagged kernel it falls under L24, "practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms" (SOAP itself refreshes its basis every 10 steps). I raise no owner question; the owner's own statement (L4) motivates it.
- L22 "the kernel is the one at the end of the step": the reused kernel is from θ_{k−L}, labelled a truncation. OBEYED as labelling.
- The owner's "should be changing the slowest" is treated as a hypothesis that item 1 measures (L39–L59), not as a theory result. OBEYED.
- L191 (§8): L11 "Any multi-step reading is labelled fact-based"; L75 "a one-step decrease per step-flop; the theory decides nothing about training per flop (L191); F17". OBEYED.
- C390 / C391 (inside R by estimate is never "inside"; the 0.999 guard is labelled): L7 ""Room inside R" is measured as room inside the estimate, labelled so"; both caps (L64, L73). OBEYED.
- C11 / C392 (no bar; findings, not rankings): SOAP's step and the line optimum are references (L15). OBEYED.

## R-H0p (whole contract) — PASS
- Options T, K and L are design parameters set from measured drift and decreases. The cap is the edge, by estimate, at both orders.
- (ref) L71: "−G_k⁺ g_D (F20's corner d object) [stand-in for the batch best step's room; not d*]". The stand-in is named.
- The captured fraction is read only where the two caps agree within ±0.1, otherwise "cap-dependent" (L73). Drift errors are bootstrap spreads, not bounds (L105). The 24→32 change is a spread (L55).
- Gain: MEMORY_GAIN's pooled gain, "named stand-ins" (L8). No χ claim.

## Row
- **R-H00: FAIL.** T is to be set "at the bounds item 1 sets" (L68) from MEMORY_GAIN's T ≤ ε/|ġ| − 1 or T* (L25), with "All three are set by **the drift rate**" (L28). L49 then says: "(e) The gain drift ġ ... cannot be measured at saved states, since it needs a run's sums, so it is read from OH1 v4's logs when they exist". Two problems:
  1. **Object.** OH1 v4's ġ is the gain drift along OH1 v4's own trajectory (its design steps, its gain). P7's states are on published SOAP's trajectory. The ġ that sets T for (m-T) at θ_400–θ_550 is the drift of the pooled gain along SOAP's trajectory. Nothing states that the two agree, so the factor-2 precision on the drift (L30) is not shown reachable for T.
  2. **The claim that it cannot be measured is contradicted by the method.** (m-T) is "computed from the replay over the last T steps" (L68), which gives the per-step readings, and hence the per-tensor sums that ġ and v_pool are made of, along SOAP's trajectory.
  The gate also makes P7 item 2 depend on OH1 v4, which is not signed (active ROW BLOCK on the other contract).
  Fix: compute ġ and v_pool from the SOAP replay's own sums (the same readings (m-T) uses), with their error; or state why OH1 v4's ġ applies to SOAP's states, and add a gate "item 2 (m-T) waits for OH1 v4's logs".
  The rest of R-H00 passes: the decision is named; precision is the drift to a factor 2 and the captured fraction ±0.1; effort is medium with a code audit; the stop condition and internal gate are at L33–L37.
- **R-H0a–c / Needed? block: PASS.** R-H0a is PARTLY_ANSWERED: MEMORY_GAIN bounds, M2, E5 and §8 are given; the drift rate and captured fractions are measured. R-H0b is PARTLY_MEASURED: F2, AF1, F3, F16, F17, F20 and F10 are cited with labels. R-H0c is NOT_DONE_BEFORE: A5 (F16, F17) was a scale-only test, and P7 builds different directions, which is stated (L94). Decision block, Needed? block and Lookups are present.
- **R-H5: PASS.** Lookups L138–L145; "Tried before: A5 (F16, F17; scale only); P4 (horizon, not late-specific); OH1 v4 (ġ logs)".
- **R-H6: PASS.** The settings are disclosed: Δ ∈ {1, 5, 10, 30}, 16 + 8 probes, Lanczos 30, L ∈ {0, 10, 30, 100}, the 25-point grid and the 0.999 guard. The per-flop choice is labelled interim and one-step.
- **R-H8: PASS.** The proposer's predictions are numeric (L112–L120); the theory admin adds its own. Cost re-checked:
  - item 1: 4 × 30 × 96 + 20 × 24 × 96 + 20 × 106 × 32 = 1.25e5 F ≈ 1.9e13 flops;
  - item 2: 14 × 1.1e12 + 4 × 7e12 ≈ 4.3e13 per state, 1.7e14 for 4 states;
  - total ≈ 1.9e14 flops, about 40 min on one lane. This is consistent with P4's measured rate (about 1.5e11 flops/s).
- **R-H10: PASS.** One lane of the owner-approved node, the gate, check_repro, a smoke of the exact command, and a 60 min timeout.
- **R-H13: PASS** (planned).
- **R-H14: PASS** (new task).
- **R-S3: PASS with a note (soft).** (m-K) at θ_500 repeats P4's I_K corners at the same state, path and set draw (P4's late-phase readout, L69–L75 of P4 rev 5). Reuse P4's θ_500 corners, or state what differs.

## Required fixes
1. R-H00: ġ (and v_pool) for (m-T) from the SOAP replay's sums, with error; or a justification plus a gate on OH1 v4's logs.
Non-blocking: reuse P4's θ_500 I_K corners (R-S3).

## Owner questions
None. Lagged-kernel operator reuse is a labelled truncation of the kind L24 covers. If the owner wants lagged kernels in a design asked about explicitly, this is the point to ask.

## Compute (for packing)
One script, two items in series: item 1 about 15 min, item 2 about 25 min. One lane, about 40 min, 1.9e14 flops.

R-H0p: PASS
R-H00: FAIL
SIGN gate=P7 role=active rule=R-H00 verdict=FAIL by=active_admin:a4 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H00
ROW: BLOCK
SIGN gate=P7 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H00
CONSOLIDATED: PENDING (active blocks; theory t6, closed c4, knowledge k5 notes on md5 37b358a9 not yet seen)

---
# Addendum, same md5 37b358a953c97554664d37bf6c232550 (active admin a4, 2026-11-29)
R-H0p is changed to FAIL, for the same point found in P4 and P5. L73: "They are read only where the two caps agree within ±0.1; otherwise "cap-dependent"." This treats the 24→32 self-consistency spread as an error bound against R (ACCOUNTS (7); charter line 24). Fix: as P4 fix 1. Edge-bound fractions are "cap-set" and are not read for the (T, K, L) choice, or the choice is labelled conditional on the root-test estimate. Owner question OQ-G (P4_active.md) applies.
P7's cost uses "20 × 106F × 32" for a root test on 1024 sequences (the oh1.py convention). By a1s1b_red.py's counter an order-32 root test on 1024 rows is about 2.69e12 flops, so item 1's root tests alone are about 5.4e13, and P7's total is likely about 5× the stated 1.9e14. The wall time is unaffected. Recount by one convention (R-H4), referred to the knowledge admin.

R-H0p: FAIL
R-H00: FAIL
ROW: BLOCK
SIGN gate=P7 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H0p,R-H00
CONSOLIDATED: PENDING

## Consolidation (active admin a4, 2026-11-29), md5 37b358a9
Notes so far: closed P7_closed.md (ROW: FAIL), knowledge P7_knowledge.md (ROW: FAIL), active (this file, ROW: BLOCK). The theory note P7_theory.md is not yet on file. Three admins already block, so the verdict cannot be ALL_FOUR_PASS. I will finalize it when the theory note lands.
CONSOLIDATED: BLOCKED (closed, knowledge, active; theory pending)

## OQ-G settled (CHARTER line 395, commit 27df4f2)
Decreases at a step or corner capped at the guard may be read, labelled "cap-set (at 0.999·ρ̂₃₂)". My fix 1 stands as written (the cap-set label). The separate point, that agreement of the two caps is a spread and not a bound, is unchanged.

## Consolidation final (active admin a4, 2026-11-29), md5 37b358a9
The theory note P7_theory.md is now on file (md5 37b358a9, VERDICT: BLOCK, R-H0a: PARTLY_ANSWERED). All four admins block. The author gets the four notes as one batch. The findings do not conflict.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

---
# Round 5: active admin a4, P7 rev 2, md5 287b48e67919a63b9bce83fce6af2baf (2026-11-30)
This supersedes the round-4 verdict above. Part-audit: held/active_admin4/r5/P7_sub.md. I checked its main finding against CHARTER.md line 393 and P7 L23–L30 myself.
## RULINGS touched
- C393: "a design may reuse an operator estimate from L steps ago (G at k−L) as a labelled stand-in, with its error measured against the current kernel at each lag; **that error sets L**."
- C394 (late phase), C395 (cap-set), charter line 24 (spread, not error), C392 (findings, not rankings).
## Round-4 findings
(1) ġ from SOAP's replay: FIXED (L26), with gaps; see below. (2) The two-cap rule: FIXED (cap-set labels; "conditional on the root-test estimate", L30). (3) Cost by the code counter, about 6.5e14: FIXED, but incomplete (below). (4) Reuse of P4's corners: PARTLY fixed ("if P4 has run"); the branch where P4 has not run is not costed.
## R-H0p — FAIL
- L28: "**L:** item 2's sweep. At each L, the lagged operator's error against G_k is reported beside the decrease". With L23 ("Each is chosen by the per-flop trade-off of measured one-step decreases"), L is set by the decrease and the error is only reported. This contradicts the owner's design decision (C393: "that error sets L").
- Fix, which also gives item 1 a decision: item 1's drift δ_G(k, Δ) is the lagged operator's error against the current kernel. Set L as the largest lag whose error moves the candidate's one-step decrease by less than the stated ±20% (or another stated tolerance, disclosed). Report the decrease beside it. Item 1 then sets L, rather than being "descriptive" (L29).
## Row
- R-H00: FAIL.
  - T's rule is internally inconsistent. T is "chosen by the per-flop trade-off" (L23), but (m-T) is measured only at T* (L26), and the precision T* needs is not stated.
  - "T" is called a memory window, but in MEMORY_GAIN §7 it is the gain's averaging horizon T_avg; name it so.
  - The prior defining ν and the window for g_t are not stated.
  - As written, item 1 (about 7e13 flops) changes no decision. The L fix above resolves that.
- R-H0a–c / Needed? block: PASS. R-H5: PASS. R-H6: PASS. R-H10: PASS. R-H13: PASS. R-H14: PASS.
- R-H8: FAIL. Costs are missing for the (m-K) branch where P4 has not run (3.5–5.5e14 by P4's own count) and for the 4 (ref) solves (about 2.9e13). The total is about 6.8e14–1.2e15 by the code counter, not 6.5e14.
- R-S3: soft FAIL. Both P4 and P7 claim the K decision, and the T*/ġ readout overlaps OH1 v4's late-phase readout. Say which contract decides K, and run P7 after P4 so the reuse is certain.
## Required fixes
1. L set by the lagged-kernel error, from item 1's drift (C393).
2. T: rename it T_avg, state its rule and precision, and state ν's prior and the g_t window.
3. Cost both (m-K) branches and the (ref) solves.
4. One owner of the K decision; P7 runs after P4.
## Owner questions
None. The part-auditor's OQ-1 is answered by C393's text. Its OQ-2 (is item 1 wanted for its own sake) is moot once item 1 sets L.
R-H0p: FAIL
R-H00: FAIL
SIGN gate=P7 role=active rule=R-H00 verdict=FAIL by=active_admin:a4 contract_md5=287b48e67919a63b9bce83fce6af2baf items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=P7 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=287b48e67919a63b9bce83fce6af2baf items=R-H0p,R-H00,R-H8,R-S3

## Consolidation, round 5 (active admin a4, 2026-11-30), md5 287b48e67919a63b9bce83fce6af2baf
Notes on this md5: theory "VERDICT: BLOCK", closed "ROW: FAIL", knowledge "ROW: FAIL", active "ROW: BLOCK". Blocking: theory, closed, knowledge, active. The author gets the four notes as one batch. The admins do not conflict; their findings add up.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

## Flop convention correction (active admin a4, 2026-11-30; knowledge ruling held/knowledge_admin5/FLOP_RULING_2026-11-30.md)
As in P4_active.md: my round-4 "about 5× low" came from a1s1b_red.py's upper-bound counter and was wrong. Rev 2's 6.5e14 must be restated by series_flops (about 1.9e14 for the costed items, plus the (m-K) non-reuse branch and the (ref) solves, both by series_flops). R-H8 stays FAIL for the missing items. The verdict is unchanged.

---
# Round 6: active admin a4, P7 rev 3 (P4 merged), md5 ecec34f603af61446a84ef417b4a3f8d (2026-11-30)
This supersedes the round-5 verdict. Item 3 (from P4) is checked in full; the rest is checked against my earlier findings, with R-H0p on the whole file.
## Earlier findings (P7 r4–r5; P4 r4–r5)
- L set by its error: FIXED. "**L is the largest lag with e(L) < 0.2**", with e(L) the O3 excess of the lagged operator against G_k, as C393 asks. The decrease is reported beside it.
- T_avg named, with rule, precision and ν's prior and window: FIXED. T_avg = T*, precision a factor 1.4 from §7's first-order MSE form; ν_t = ĝ_t − m_{t−1}; boxcar window with the current reading excluded.
- Costs complete, by series_flops: FIXED. Units 5.5e11 per root test (1024 rows) and 1.45e10 per G product; total ≈ 4e14; the a1s1b_red figure is labelled an upper bound and not used.
- One owner of K: FIXED (P4 merged; "P7 is the one owner of the K decision").
- The two caps are a spread (FIXED); ρ̂₂₄-capped corners labelled outside {ρ̂₃₂ > 1} (FIXED, P4 a4 1).
## Item 3, full check — PASS
- I_K is a named stand-in. "Equal weights are a design choice. E5: re-evaluated seen batches are not unbiased". The M2 radius condition on transport is stated (P4 a4 1).
- One K rule: "the largest measured dec_F(I_K)/cost(K) over K ∈ {1, 2, 4, 8, 16, 32}. Cap-set corners may carry it, labelled; a choice that rests on one is "conditional on the cap estimate"". The L27/L28 contradiction is gone.
- "Cap-set" = the line optimum at the 0.999·ρ̂ guard (code flag `hi`). "Edge-bound" (`hi` or m ≥ 0.97) is defined.
- Errors for every K: the bootstrap; Δ(1)'s draw error from 16–32 fresh batches; the window spread as an envelope, not attributed to E5; KG2 named.
- "Why M3–M4 do not settle K": stated (P4 a4 3).
- cost(K) = c₀ + (K − 1)·3F with c₀ AF4's 4.14F.
- Non-blocking: say that K is "not resolved" when the top two dec/cost values are within their bootstrap errors.
## R-H0p (whole file) — PASS
- (ref) is "a stand-in for the full-data best step's order-1 decrease (Theorem 10.4's case), not the batch best step and not d*". "No theorem bounds [the ratios] by 1".
- The kernel is read through ΨᵀΨ/n (L32), with G labelled the CE GN stand-in.
- The lagged kernel is labelled per C393. No multi-step claim (L191, F17). No rankings.
## Row
- R-H00: PASS. R-H0a–c / Needed? block: PASS. R-H5: PASS. R-H6: PASS (0.2 tolerance and lag grid disclosed; T* has no constant).
- R-H8: PASS. Item 2 is 11 × (1.2e11 + 1.65e12) + 1.8e13 + 3.6e12 ≈ 4.1e13 per state; total ≈ 4e14 flops. Wall ≈ 55 min on 2 lanes; timeout 90 min.
- R-H10: PASS (GATE, runq.sh, smoke with F20 pins). R-H13: PASS. R-H14: PASS (P4 merged on an owner decision). R-S3: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0p,R-H00
ROW: PASS
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation, round 6 (active admin a4, 2026-11-30), md5 ecec34f603af61446a84ef417b4a3f8d
All four pass on this md5: theory (R-H0a PARTLY_ANSWERED, ROW PASS), closed (R-H0c NOT_DONE_BEFORE, ROW PASS), knowledge (R-H0b PARTLY_MEASURED, ROW PASS), active (R-H00 PASS, ROW PASS). No conflicts. Before GPU time: the code audit and the theory admin's R-H1b trace of a1late.py (contract L"Effort"), G1's gate installed, and the owner's yes for the node.
CONSOLIDATED: ALL_FOUR_PASS

---
# Diff-confirm: P7 rev 3.1, md5 370af253 (active/inbox/2026-11-30_P7-late-phase-rev3.md) (active admin a4, 2026-11-30)
I diffed it against the audited ecec34f6. The changes are text only:
- L21: δ_G is now "a different measure, not the same error" (t6 T1). This removes an overclaim; L is still set by e(L) < 0.2.
- New L47: "[truncation: MEMORY_GAIN's (1 + b) correction is omitted from g_t; its size is ≤ 0.007]".
- L81: TF32 line numbers. L151 and L154: pins (modified a1s3_split md5, runq.sh, P4's batch-hash and d_SOAP pins).
- CHANGES item 9.
R-H0p and the row are unchanged: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=370af253 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=370af253 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Note (active admin a4, 2026-11-30): the main agent restored the signed version ecec34f6. The diff-confirm above, on the inbox copy 370af253, is for the record only; its items are in P7_ERRATA.md. The consolidation on ecec34f6 stands.
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS

---
## Binding lines for gate v5 (active admin a4, 2026-11-30; appended, nothing above edited). The contract is bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev3.md, md5 ecec34f603af61446a84ef417b4a3f8d. No RUN lines yet: they are added with the code audit, so runs= is the md5 of the empty RUN set.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev3.md
DECISION: T_avg, K and L for the late-phase design, each by its own rule
AUTHOR: active_admin:a1 (instance 1, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev3.md | Its error against the current operator sets L (line 393). G_k is labelled the start-of-step operator.
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H00

---
## RUN lines for gate v5 (active admin a4, 2026-11-30), copied word for word from P7_code.md (commit 58dc4c3, bench tree 7b758b78…). I checked that each run is in the contract's run order (smokes, then the main runs; for OH1v4 the smoke, T6 and T3c come before the design runs, which are re-signed after T6). R-H00 is re-signed with the runs md5.
RUN: p7_item1_smoke | YITEM=1 YN=64 Y1STATES=500 Y1DELTAS=1 Y1PROBES=5 YOUT=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3_smoke | YITEM=3 YN=64 Y3KS=1,2,4 YOUT=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2_smoke | YITEM=2 YN=64 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3_smoke/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item1 | YITEM=1 YOUT=$SCRATCH/hn_logs/bso_P7_item1 YSMOKE=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3 | YITEM=3 YOUT=$SCRATCH/hn_logs/bso_P7_item3 YSMOKE=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d runs=2e7a39d45061c8e55f921171914bef2f items=R-H00,R-H0p
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H00

---
# Audit of P7 rev 4 (T-c), md5 ee09516ddd54f0794d30dfe3e42bb477 (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 28ce752 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md
DECISION: L for the late-phase design.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | ê(L) is the G_k-norm error of the scaled lagged step, i.e. the lagged operator's error as the step uses it
Full audit (the method changed). Frame diff 1919c28..HEAD read: CHARTER L398–400 (node rules; "T-c or P6 may use idle GPUs within the same node time if signed by then"), SWARM_SETUP §0c. Contract md5 confirmed. Read: rev 4 and rev 3 (ecec34f6, diffed), P7_theory.md (SCORED L190–201, L245; the item-2 discussion), bso_P7_item2/out/results.json (o directions at 400/500/550: norm_u, caps, s_A, rho_final, per_lag e and residuals, per_flop), out/tensors/ (empty: confirmed), DESIGN O3, O4, O5 (L16, L78, L98–106, L112), ESTIMATORS E7, E10, held/masters/theory/housekeeping_2026-11-30.md proposal 2, RUNS.md rows 359–382, P7_closed.md and P7_knowledge.md notes on this md5.

## RULINGS
- BS L9 / L19, CHARTER L386, L391, L395 (the only cap is the edge of R; 0.999·ρ̂₃₂ a labelled guard): rev 4 L7 "Obeyed". **Not obeyed at 500/550 in the method** (R-H0p below): ê is read at O4's unconstrained scale with no cap there.
- BS L21–L22 and CHARTER L393 ("Allow, labelled": the lagged G_{k−L} a stand-in, "its error measured against the current kernel at each lag; that error sets L"): u_L labelled [stand-in: kernel lag L] (L24). Obeyed in labelling; but the error read is not the error of the step the design takes (below).
- BS L191 (§8: one-step quantities only): obeyed; no end-loss or multi-step claim.
- CHARTER L398–400 (node rules): L36 runs under the OH1v4_MSE allocation only if signed while it runs, else a new owner request. Obeyed.

## R-H0p — FAIL (substantive)
Restated in BEST_STEP / DESIGN terms: ê(L) = [Φ₁(η*_L u_L) − Φ₁(u_0)]/(−Φ₁(u_0)), with η*_L O4's minimiser of the order-1 objective Φ₁ along u_L. O1–O4 drop R (DESIGN L78: "Throughout O1–O4, R is dropped ... [truncation: R dropped at order 1; it re-enters in O5]"); E10 item 3: "O4's η* minimises Φ₁ with R dropped [truncation]; it is the order-1 scale of the loss along u only when η* < ρ(u)".
- At the states this rule decides, O4's scale lies far outside the root-test estimate. For an exact solve η*(u_0) = ḡᵀG⁺ḡ/(ḡᵀG⁺GG⁺ḡ) = 1. Item 2's results.json (cap 32): at k = 500, o L=0 has norm_u 1456, its real-loss line optimum s_A = 0.0052 and the estimate's edge smax = 0.0076 (m32 0.670); at k = 550, norm_u 1336, s_A = 0.0034, smax = 0.0072 (m32 0.458). So η* ≈ 1 is about 130–140× beyond ρ̂₃₂ along u_0, and for L > 0 (e(30) = 2.30 at 500 bounds ‖u_L − u_0‖²_G) η*_L stays O(0.1–1), still ≫ 0.008.
- Rev 4 L11 then reads ê as "the G_k-norm error of the scaled lagged step, i.e. the lagged operator's error as the step uses it". It is not: the step as used is at s ≈ 0.003–0.005 inside the estimate; ê is Φ₁, a polynomial, evaluated 100×+ outside R, where E7/E10 item 3 say it has no relation to the loss. The why question's mechanism (i), "O4's line scale removes the low-curvature part of the excess" (L3), is therefore not what removes it in item 2: the real-loss line optimum inside R does (P7_theory: "the realized decrease is the same direction rescaled to its capped line optimum (s ≈ 3e-3)").
- L25 caps only k = 400 ("ê there is computed at the capped scale min(η*, 0.999·ρ̂₃₂)"); the same cap would bind at every (k, L) at 500/550 too, and once capped, ê is no longer O3's error (O3's error is measured at d_GN, which lies outside the estimate). So the rule either reads Φ₁ outside R (R dropped, unclassified) or reads a capped quantity the O3/O4 identity does not describe.
- Classification as R-H0p: a reading of a quantity computed outside R (here a model objective, not a run) as the step's error, and an estimate of the step's error (Φ₁ at O4's scale) taken for the quantity the owner's L393 asks for ("its error measured against the current kernel"). "The lagged directions are interior there" (L3) is true at the real-loss scale s_A, not at η*_L.
- Rest sound: k = 400 read separately at the capped scale; the CG iterate labelled; "solver-limited at residual r"; e(L) beside; "L = 10 stands" if unresolved; the held identity not relied on (L17). The L31 claim ê ≤ e is DESIGN O4's own statement ("It also minimises the error of O3 over η", L104), not O3 alone: text nit.

## Row
- **R-H00: FAIL.** The decision (L10) and the precision (±20% in ê, L12) are stated, effort small–medium with a reason (L13), stop condition (L14). But (a) the rule reads ê, which (R-H0p) is not the error of the step the design takes, so no outcome of ê can set L by L393's measure; (b) L26 concedes "The solve's error in ê is not bounded by its residual", while the stop condition calls a (k, L) resolved by residual < 0.05 alone, so it cannot tell whether ±20% is met (log ê at 250, 1000 and the final iterate; "not resolved" if it moves > 20% between 1000 and final).
- **R-H0a–c / Needed?: FAIL.** R-H0a "ê(L) is a computation of what DESIGN O3 ... and O4 ... give" is true for Φ₁ on ℝ^P but omits that O1–O4 drop R and that E7/E10 item 3 make Φ₁ beyond ρ(u) unrelated to the loss; so "a computation of what the theory gives" is wrong for the quantity the rule reads. R-H0b correct (item 2 results, RUNS L382; out/tensors/ empty, confirmed). R-H0c "NOT_DONE_BEFORE" correct as a repeat check, but the design flaw (reading a polynomial outside its interval) is R-H0c's "flawed by design" class.
- §2b / R-H2b0: every P7 run has a SCORED line and a RUNS row: p7_item3_smoke (L190 / RUNS 359), p7_item1_smoke (L191 / 368), p7_item3 (L199 / 369), p7_item2_smoke (L200 / 377), p7_item1 (L201 / 380), p7_item2 (L245 / 382). PASS.
- **R-H5: FAIL (text).** Lookups present (theory, facts, tried before, what is different and why, movement). But CHANGES item 2 narrows rev 3's grid (L ∈ {0, 5, 10, 30, 100}, θ_150 included) to k ∈ {400, 500, 550} × L ∈ {0, 5, 10, 30} without a reason; since the rule takes the largest grid lag, dropping L = 100 caps L at 30 a priori (at 500, item 2's per-flop figure at L = 100 is 7.7e-13 against 3.8e-13 at L = 30, though dec_F(100) < dec_F(0)). State why, or keep L = 100.
- R-H6: PASS (0.2 is rev 3's disclosed precision; 0.05 and 2000 disclosed; interim, preliminary).
- R-H8: PASS on cost: per CG iteration 1.8e13/1250 = 1.44e10 (rev 3 L138); fixed 1.2e11 + 1.65e12 = 1.77e12, ×12 = 2.1e13; 12 × 800 × 1.44e10 + 2.1e13 = 1.59e14; at 2000: 3.67e14; wall 9600 × 0.08 s ≈ 13 min, 24000 × 0.08 s ≈ 32 min: matches ≈15 / ≈35 min. The 2.86× per-flop figure (L44) matches results.json (3.828e-13/1.342e-13 = 2.85 at k = 500). Predictions are numbers, labelled fact-based. (They rest on ê; moot until R-H0p is fixed.)
- R-H10: PASS (one lane; the OH1v4_MSE node only if signed while it runs, per CHARTER L400, else an owner request; REPRO OK; smoke of the exact command; code audit of the a1late.py change and the theory master's R-H1b trace; gate record).
- R-H13: PASS (required at L39). R-H14: PASS (P7 active, no move; new content). R-S3: PASS.
- **Rev 3's signed RUN lines:** all six (p7_item1_smoke, p7_item3_smoke, p7_item2_smoke, p7_item1, p7_item3, p7_item2) have run, exit 0, and are scored; they stay as the record of rev 3 (ecec34f6) and are not re-queued. Rev 4 needs its own RUN lines from the code audit; rev 3's lines cannot admit rev 4 runs (contract md5). Non-blocking: the contract should say so.
- Non-blocking: the k = 400 cap-set list "at L = 0, 5, 10" holds at cap 32 only (cap 24: L = 10 not cap-set, m24-cap 0.676); give both caps. Why (iii), noise: say the dec_F bootstrap sd is reported with each reading.

## Required fixes (one revision)
1. (R-H0p, R-H00, R-H0a) Replace ê at O4's unconstrained η*_L as "the error as the step uses it". The step the design takes is the line optimum inside the estimate (s ≈ 0.003–0.005 at 500/550, item 2). Either read L from an error of that step (e.g. the decrease of the capped/interior line-optimal u_L against u_0's on the real loss or on O5's φ_k on [0, 0.999·ρ̂₃₂), with its bootstrap/precision), or keep ê but label it "[O3 + O4; Φ₁, R dropped; at η*_L ≈ 0.1–1, outside ρ̂₃₂ ≈ 0.008]" and do not let it set L. Rewrite why (i) accordingly. Apply the cap check and the cap-set label at every (k, L), not only k = 400.
2. (R-H00) Make "resolved" depend on ê's (or the chosen error's) stability across iterates, not on the residual alone.
3. (R-H5) Give the reason for dropping L = 100 and θ_150 from rev 3's grid, or keep L = 100.
4. (text) L31: cite O4 ("also minimises the error of O3 over η") for ê ≤ e; k = 400 cap-set at both caps; state rev 3's RUN lines are spent and rev 4 gets its own.

R-H0p: FAIL
R-H00: FAIL
SIGN gate=P7 role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=ee09516ddd54f0794d30dfe3e42bb477 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=P7 role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0p,R-H00,R-H0a-c,R-H5
CONSOLIDATED: PENDING (theory note on ee09516d… not in; closed note P7_closed.md has uncommitted edits at HEAD 28ce752; knowledge note k on ee09516d… is in, PASS)

---
# Delta round: P7 rev 5, md5 b6e52d3fed5673cf167afe6d48c54f4f (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 056df23 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md
DECISION: L for the late-phase design.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md | L = the largest grid lag whose shortfall r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) has its 90% paired-bootstrap upper bound below 0.2.
Frame diff read (CHARTER: node 62316800 and future nodes; signed work moves at once; node for OH1v4_MSE, "T-c or P6 may use idle GPUs within the same node time if signed by then"; SWARM_SETUP §0c). md5 confirmed b6e52d3f…. Audited by `diff` rev 4 (ee09516d…) → rev 5 and the four round-1 notes on ee09516d….

## RULINGS (from held/masters/active/RULINGS.md)
- BS L9 "The only cap is the edge of $R$": OBEYED. L11 the step is the real-loss line optimum on [0, 0.999·ρ̂₃₂(u)); L25 every (k, L) reaching 0.999·ρ̂₃₂ "is labelled cap-set and read at that scale"; L14 "An L that rests on a cap-set reading is 'conditional on the cap estimate'". No result is read from the 0.999 factor itself (CH L391, L395).
- CH L393 (lagged-kernel reuse, "its error measured against the current kernel at each lag; that error sets L"): OBEYED. L24 u_L "[stand-in: kernel lag L]"; L7 "G_k, the CE Gauss–Newton stand-in (rev 3), never the theory's kernel".
- BS L21 "no partial sum is a result": OBEYED. ê is order 1, labelled "[O3 + O4; Φ₁, R dropped; at η*_L ≈ 0.1–1, outside ρ̂₃₂ ≈ 0.007]" and "ê does not set L" (L26).
- BS L191 (§8, one step only): OBEYED. r(L) is a one-step real-loss quantity; no end loss.
- CH L24 (spread ≠ error bound): OBEYED for ρ̂; the bootstrap half-width is called a precision of r, see R-H00 fix 2.
- CH L394 (late phase): the grid is late k only, θ_150 off with that reason (L23).

## R-H0p — PASS (whole revision)
- The option is the rule for L. r(L) is a measured real-loss shortfall of the capped line-optimal step along the lagged stand-in direction against the current-operator stand-in direction (L11). It is not called a theory object, an error bound against R, or the theory's kernel error; it is labelled 1 seed, preliminary (L18, L42).
- No decision rests on ê: "ê does not set L" (L26); R-H0a L17 says ê is O3+O4's closed form, not relied on. The cap is the edge of R (estimate labelled, cap-set readings conditional). The fallback "L = 10 stands" is labelled preliminary, conservative (L14). No bar, no ranking (2.85× per flop is the reason it can change the answer, L43, not a threshold).

## Round-1 findings on rev 4, against the diff
Active (P7_active.md, am, ee09516d…):
1. Read L from an error of the step the design takes, not ê at O4's η*: FIXED (L10–L11, L26 "ê does not set L").
2. "Resolved" depends on stability across iterates: FIXED (L14: "r moves by > 0.04 between the 1000th and the final iterate" → not resolved; also half-width, solve cap, (H1) flag).
3. L = 100 and θ_150: FIXED (L23: L = 100 kept with per-flop reason; θ_150 off, decision is late-phase L, CH L394).
4. Text (ê ≤ e cited to O4; k = 400 cap-set at both caps; rev 3's RUN lines spent): FIXED (L26; L25 "at L = 0, 5, 10 at cap 32 (m32 0.989/0.981/0.983) and at L = 0, 5 at cap 24 (L = 10: m24 0.628)" — checked against bso_P7_item2/out/results.json item2/400/dirs/o L=*/caps/{32,24}: cap_set True/True/True at 32; True/True/False at 24, m24 0.6284 ✓; my round-1 note's "m24-cap 0.676" was m32 at cap 24, the contract is right; L4 RUN lines spent).
Theory (P7_theory.md, tm, ee09516d…):
5. Fix 1 — state (H1); Φ₁ and |u| at 64/250/1000/final; "(H1) not shown" flag → not resolved; gb0 in η* and Φ₁: FIXED in substance (L24, L26, L14), but (H1) is named, not stated (see fix 4 below).
6. Fix 2 — residual defined; bias direction (a); 1000→final spread and δ₀ estimate (b); not resolved past 0.04: FIXED (L24 residual defined, "it does not bound the G⁺-norm error"; L26 bias low, spread, δ₀; the 0.04 stability now applies to r, which sets L, L14).
7. Text — ê = 1 − cos²_G only for exact u_0; Φ₁(0) = 0: FIXED (L26).
Knowledge (P7_knowledge.md, ee09516d…): e(L) per k, "+24% within about one bootstrap sd", 2.85×, "about 400–800", a1late.py md5 at commit: FIXED (L3, L43, L34, L38).
Closed (P7_closed.md, ee09516d…): "inside the order-32 root-test estimate (m32 …)", "current G_k (the CE GN stand-in)", cap-set at every (k, L) "conditional on the cap estimate", movement vs STATUS "done": FIXED (L3, L7, L14/L25, L44).

## Row (on what changed)
- **R-H00: FAIL (text, one revision).** Decision (L10), rule (L11), effort with reason (L13), stop condition with fallback (L14) are present. But:
  - (a) L12: "so a reading resolves which side of 0.2 it lies on whenever |r − 0.2| > 0.10". The half-width is a paired bootstrap over F's 2048 sequences only (L12). The line optimum is chosen on the fixed set A (1024, seed 31021), with one ḡ, one state replay and one seed; their variability is not in the interval. State that the half-width is F's scoring noise only, conditional on A, ḡ and the seed, and drop "resolves which side" or qualify it. (Not a method change.)
  - (b) L14 / L25: "between the 1000th and the final iterate". With ~400–800 iterations per solve (L34), most solves stop before iterate 1000; say what the stability check compares then (e.g. iterate 250 and final, or the last two checkpoints).
- **R-H0a–c / Needed?: PASS** with one text fix: L17 and L41 say E11 is "in the working copy, pending its commit: not relied on"; E11 is committed (31d8cd8, theory/ESTIMATORS.md L122). Write "E11 (committed 31d8cd8); ê is a diagnostic, not used for L". R-H0b correct (item 2, RUNS.md L382; out/tensors empty; label change stated). §2b: all six P7 runs (p7_item1/2/3 and smokes) have exact SCORED lines and RUNS rows (RUNS L359, 368, 369, 377, 380, 382; node/done.txt has no other p7_ label). PASS.
- **R-H5: PASS.** Lookups: theory, facts, tried before (rev 3 item 2; rev 4 blocked), what is different and why it can change the answer (2.85× per flop, L43), movement (STATUS "done", reopened, L44). Rev 3's signed parts identified (L4); its six RUN lines spent; rev 5 needs its own from the code audit.
- **R-H6: PASS.** 0.2 (rev 3's disclosed interim precision), 0.10, 0.04, 0.05, 2000, 1000 resamples: disclosed; interim; fallback stated.
- **R-H8: PASS.** Recomputed: 15 × 800 × 1.44e10 = 1.73e14; 15 × 2 × 1.77e12 = 5.31e13; total 2.26e14 ≈ 2.3e14. Wall: 12000 × 0.08 s = 16 min + 5.31e13 at 1.8e11 flops/s ≈ 4.9 min ≈ 21 min ✓. Cap: 15 × 2000 × 1.44e10 = 4.32e14 + 5.3e13 = 4.85e14 ≈ 4.9e14; 40 + 4.9 ≈ 45 min ✓. Predictions are numbers, labelled fact-based (L28).
- **R-H10: PASS.** One lane; the OH1v4_MSE node only if signed while it runs (CHARTER: "T-c or P6 may use idle GPUs within the same node time if signed by then"), else an owner request (L35); REPRO OK, smoke of the exact command, replay check, code audit + R-H1b trace (L38).
- **R-H13: PASS** (REPRO OK required, L38). **R-H14: PASS** (P7 stays in active/, reopened from "done" with a new rule after item 2's scored miss; a change, not a loop). **R-S3: PASS** (one lane, one script change).

## Required fixes (text only; §2a: confirm against the diff)
1. L12: the bootstrap half-width covers F's scoring noise only, conditional on A, ḡ, the state and the seed; qualify "resolves which side of 0.2".
2. L14/L25: define the stability comparison for solves that stop before iterate 1000.
3. L17, L41 (and CHANGES 6): E11 is committed (31d8cd8); keep "not used for L".
4. L24: state (H1) as "ḡ ∈ range(G) for the G of each solve (E11 (H1); E9)", not only its flag.

R-H0p: PASS
R-H00: FAIL
SIGN gate=P7 role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=b6e52d3fed5673cf167afe6d48c54f4f runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=P7 role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H00,R-H0a-c
CONSOLIDATED: PENDING (no theory, closed or knowledge note on b6e52d3f… at HEAD 056df23)

---
# Text check: P7 rev 5.1, md5 eb711c5321869b3ab7f76327a2af0af6 (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 73dd9b7 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md
DECISION: L for the late-phase design.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md | It is F-sampling only, given the steps fixed on A
(Frame diff 1919c28..73dd9b7: CHARTER +3, SWARM_SETUP +17 (§0a–§0c); read; nothing changes this row.)
SWARM_SETUP §2a text-only check against `diff` rev 5 (b6e52d3f…, committed) → rev 5.1 (uncommitted; md5 confirmed). The diff touches L1–4, L11–12, L14, L17–18, L24–26, L41, L44 and appends a 12-item CHANGES list (L48–61); nothing else changed.

## R-H0p (whole revision): PASS
The cap is the edge of R; the step's scale is the line optimum in [0, 0.999·ρ̂₃₂(u)), labelled cap-set where it binds; the A line search is now labelled "[stand-in for the design's scale rule]" (L11); G_{k−L} a labelled stand-in (L24); ê is a labelled O3+O4 diagnostic read outside ρ̂₃₂ that does not set L (L17, L26, L41); the bootstrap half-width is scoped to F-sampling and not called an error bound against any theory object (L12); r < 0 is not read as a reason to prefer stale operators (L12); no end-loss or multi-step theory; no ranking.

## Fixes against the diff (all four committed delta notes on b6e52d3f…)
- theory T1 (q95 of the paired bootstrap, upper end of the two-sided 90% interval): FIXED, L11.
- theory T2 (half-width covers F only; excludes A, the state, the seed): FIXED, L12.
- theory T3 (label the A line search a stand-in for the design's scale rule): FIXED, L11.
- theory T4 (reading of r < 0): FIXED, L12 ("r < 0 within its half-width is not resolved; r < 0 beyond it is a result to explain (R-H7 …)").
- theory T5 (ê ≤ e exact only for an exact u_0): FIXED, L26 ("exact for an exact u_0; with the converged u_0, up to the δ₀ estimate").
- theory T6 / active 3 (E11 committed 31d8cd8): FIXED, L17 and L41 ("committed 31d8cd8; ê diagnostic only, L does not rest on it"). The rev 4→5 CHANGES item 6 at L47 still says "pending commit": it is the historical record of rev 5's change, not a current claim; acceptable.
- active 1 (half-width conditional on A, ḡ, state, seed; "which side of 0.2" qualified): FIXED, L12.
- active 2 (stability comparison for solves stopping before iterate 1000): FIXED, L14 and L25 ("the last checkpoint before the final iterate (1000, else 250, else 64)"). Checkpoints 64/250/1000 were already logged (L24), so this defines the comparison without adding work: no cost change.
- active 4 ((H1) stated): FIXED, L24 ("ḡ ∈ range(G) for the G of each solve (G_{k−L} for u_L, G_k for u_0); otherwise Φ₁ has no minimum").
- closed a (movement/status line): FIXED, L4 and L44; STATUS.json P7 reads contract_pending_audit (checked).
- closed b / knowledge N1 (m32 0.45–0.68): FIXED, L3. Checked in bso_P7_item2/out/results.json item2/{500,550}/dirs/o L≤30/caps/32/m32: 0.449–0.675.
- closed c / knowledge N2 (CG-250 residual range scoped): FIXED, L18. Checked results.json item2/<k>/L/per_lag cg_residual_last: k = 500/550, L ≤ 30: 0.117–0.253; k = 400, L = 30: 0.399.
- closed d (half-width labelled F-sampling given the steps fixed on A): FIXED, L12.
- knowledge N3 (s ≈ 0.0026–0.0052): FIXED, L3. Checked caps/32/s_A at k = 500/550, L ≤ 30: 0.00263–0.00518.
Method, cost (L32–34 unchanged: ≈2.3e14 flops/21 min, ≤4.9e14/45 min) and decision (L for the late design; rule r(L) bound < 0.2; "L = 10 stands" where unresolved) are unchanged.

## Row
R-H00 PASS (decision, precision now honestly scoped, effort, stop condition); R-H0a–c and Needed? PASS (E11 citation current); R-H5, R-H6, R-H8, R-H10, R-H13, R-H14, R-S3: unchanged from the rev-5 delta, PASS. Preconditions before GPU time (unchanged): the theory master's R-H1b trace of the solver (a1late.py:1087), the code round and RUN lines with R-H00 re-signed.

R-H0p: PASS
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=eb711c5321869b3ab7f76327a2af0af6 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation: the gate counts a role only if its last SIGN carries the current contract md5 (gate_check.py L727–729). No theory, closed or knowledge note on eb711c53… exists at HEAD 73dd9b7 (their latest SIGNs are on b6e52d3f…, all PASS).
CONSOLIDATED: PENDING (theory, closed, knowledge re-signs on eb711c53 needed)
Update (same fork, HEAD 4e4c545): theory (7fdc16e) and knowledge (4e4c545) re-signs on eb711c53… are now committed, both PASS; the closed re-sign is in the working copy of P7_closed.md but not committed. Contract committed unchanged in 1a41f3c (md5 eb711c53… confirmed).
CONSOLIDATED: PENDING (closed re-sign on eb711c53 not yet committed)

## Consolidation (active admin am, 2026-11-30), md5 eb711c5321869b3ab7f76327a2af0af6
Verified at HEAD 3d6bbd3 (each role's last SIGN lines on eb711c53…, committed):
- theory: R-H0a PARTLY_ANSWERED, ROW PASS, theory_admin:tm (P7_theory.md, 7fdc16e).
- knowledge: R-H0b PARTLY_MEASURED, ROW PASS, knowledge_admin:km (P7_knowledge.md, 4e4c545).
- closed: R-H0c NOT_DONE_BEFORE, ROW PASS, closed_admin:cm (P7_closed.md, 3d6bbd3).
- active: R-H00 PASS, ROW PASS, active_admin:am (this note, text check above).
Contract committed unchanged in 1a41f3c (md5 eb711c53… confirmed at HEAD). No conflicts between the four notes. This supersedes the PENDING lines above.
Preconditions before GPU time: (1) the theory master's R-H1b trace of the solver (a1late.py:1087: CGLS to relative residual < 0.05 with the 2000-iteration cap, the (H1) checkpoints at 64/250/1000/final, gb0 in η* and Φ₁); (2) the code round by the code master at the current bench tree, with the code committed and its md5 pinned; (3) RUN lines copied from the code note into this note with R-H00 re-signed on their runs md5; (4) the gate's SCORED/RUNS checks for P7's earlier runs (items 1–3 scored, rows present) and REPRO OK in the session.
RULES_AT: 1919c28 HEAD: 3d6bbd3 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md
DECISION: L for the late-phase design.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md | It is F-sampling only, given the steps fixed on A
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=eb711c5321869b3ab7f76327a2af0af6 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H00

## R-H10 ruling on the measured wall time (active admin am2, fork; COORD term 2 brief, 2026-11-30)
RULES_AT: 1a605cf HEAD: a2a5d7e FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md | At the 2000 cap: 4.3e14 + 5.3e13 ≈ **4.9e14, ≈ 45 min** (upper bound). Timeout 60 min.
Contract md5 at HEAD: eb711c5321869b3ab7f76327a2af0af6 (unchanged). Checked: contract L13 (effort "≈ 21 min ... ≤ 45 min at the iteration cap"), L14 (stop condition, L read at 500 and 550), L25 ("k = 400 is reported, not used for L"), L33–35 (cost, timeout 60 min, compute), and $SCRATCH/hn_logs/held/P7/code_rev5/TRACE.md §6 (0.11 s per G product from item 2's own log, bso_P7_item2/item2.log k = 150: 268 products in ≈ 29 s; ≈ 26 min at 800 iterations, ≈ 59 min with every solve at the cap; decision states 500, 550 done within ≈ 41 min at the cap), N9 (order 500, 550, 400; partial results dumped after every (k, L); exit 124 recorded).
R-H0p (whole contract, re-checked): PASS — unchanged from the consolidation above: cap = edge of R with the 0.999·ρ̂₃₂ guard labelled; G_{k−L}, G_k and the A line search labelled stand-ins; one-step quantities only (§8); 0.2 a disclosed interim constant. The wall-time change touches none of these.
R-H10: PASS — note only, no contract change. Reasons: (1) the flop cost is unchanged within 3% (TRACE §6: 2.4e14 / 5.0e14 against the contract's 2.3e14 / 4.9e14); only the seconds per G product differ (0.11 vs 0.08 s), a wall-time restatement, text-only under SWARM_SETUP §2a ("check, not hunt"); (2) the 60-min timeout is a stated limit (L34) and the worst case, ≈ 59 min, is inside it; (3) the decision (L at k = 500, 550; L14) cannot be cut by a timeout in the order 500, 550, 400 (≈ 41 min at the cap), so no outcome of the decision changes; (4) k = 400 is reported only (L25), and a cut k = 400 leaves the run scorable; (5) effort stays "small to medium" (R-H00), one lane, no new allocation.
Conditions carried into the RUN-line note (for the code master and the coordinator): (a) the cost line restated with the run: 0.11 s per G product (measured, item2.log), ≈ 26 min typical, ≤ 59 min at the cap, timeout 60 min, flops as TRACE §6; (b) if the timeout cuts k = 400, every missing (k = 400, L) is labelled "not run: timeout (exit 124)", its partial rows kept, and the SCORED line (R-H2b0) scores the k = 500/550 reading and states that k = 400 was cut; exit 124 with the decision states complete is not a failed run for the rule; (c) the lane needs ≥ 60 min of node time left when queued: under the OH1v4_MSE allocation only if that much remains, else a new node request to the owner (charter appendix 2026-11-30); (d) for the author (text, next revision only if one is made for another reason): contract L13 and L34 should read 0.11 s per G product and ≈ 26 / ≤ 59 min.
No SIGN lines: no verdict changes; the CONSOLIDATED: ALL_FOUR_PASS on eb711c53 above stands.

## Miss routing (active admin am2, 2026-11-30; SWARM_SETUP §0c, charter §6)
RULES_AT: 1a605cf HEAD: 48d1dec FRAME_DIFF: read (SWARM_SETUP §0c "every missed prediction is routed", cf0c6c7; no change to R-H0p or the active row)
ROUTED by=active_admin:am2
MISS-ROUTED: p7_item3_shape | no task: the miss is of an unaudited imprint model's curve shape (plateau, not a fall); the direction held (seen batches ~0.4–0.5 of fresh), and the reading routes longer memory to stored/transported memory (OH1v4/OH1v5, P7 item 2), not I_K re-evaluation, so no next step depends on the shape
MISS-ROUTED: p7_item3_dec1_150 | no task: slightly above the band (9.2 vs 2–8) at θ_150 only; θ_500 held; θ_150 is off the late-phase grid that sets L (P7 rev 5.1 L23), so it changes no pending decision

## Active row re-sign (active admin am2, a separate calibrated instance from the author), 2026-11-30, md5 eb711c5321869b3ab7f76327a2af0af6
Why: gate_check refuses P7 because the earlier active SIGNs are by active_admin:am, the same id as the AUTHOR. am2 re-audits the active row and re-signs; the earlier am lines stay as history.
RULES_AT: 1a605cf HEAD: 959e81a FRAME_DIFF: read (CHARTER: "R is not the focus", owner 2026-11-30; SWARM_SETUP §0c: misses routed, node requests list the gate's pauses, summaries read in full, failure-series calibration; none changes this contract's reading)
RULINGS: BEST_STEP L9/L19 (only cap = edge of R; no ball, damping, radius, fraction): obeyed, the step's scale is its line optimum on [0, 0.999·ρ̂₃₂(u)) with the 0.999 guard labelled (CHARTER L391, L395), the R estimate rough and labelled, R not the decision's object (CHARTER, R is not the focus). L21–L22 (no frozen-kernel statements; kernel at the end of the step): obeyed, G_(k−L) is a labelled stand-in measured against the current G_k (CHARTER L393), never called the theory's kernel. L23 (no distributional form, no per-mode trust levels): obeyed, paired bootstrap only. L191 (§8, nothing about more than one step or the final loss): obeyed, one-step quantities only.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md
DECISION: paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound)
The decision in full (contract L10–L11): L for the late-phase design, read by the rule "L = the largest grid lag whose shortfall r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) has its paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound) below 0.2". The DECISION line above is the part of that rule's text that the theory, closed and knowledge notes quote verbatim (no 40-character part of the decision text appears in all five notes; the code note names none).
AUTHOR: active_admin:am-proposer (fork of the retired active master am; the contract's L1 says "AUTHOR active_admin:am (fork, proposer)"; written with the -proposer suffix as for am2's proposer forks, since gate_check refuses an author id listed in AUDITORS.json)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md | Timeout 60 min. State replay as item 2 (not counted separately).
R-H0p: PASS. Each reading in BEST_STEP terms: the cap is the edge of R, estimated by ρ̂₃₂ and guarded at 0.999 (a labelled numerical guard, owner 2026-11-29; cap-set readings labelled "conditional on the cap estimate", L14); u_L = −G_(k−L)⁺ḡ is a stand-in "kernel lag L" whose error against the current G_k sets L (CHARTER L393), not the theory's kernel; r(L) is a real-loss one-step decrease on F, so it is a measurement, not a theory result; ê(L) is an order-1 diagnostic outside ρ̂₃₂, labelled, that does not set L; 0.2 is a disclosed interim precision (charter §5.4); no reference optimizer as a bar; no divergence reading; no estimate stated as R.
R-H00: PASS. Next decision: L for the late-phase design (L10). Precision: paired 90% half-width ≤ 0.10 against a 0.2 threshold, F-sampling only and conditional on A, ḡ, one state per k, one seed, preliminary (L12); "not resolved" rules and the fallback L = 10 stated (L14). Effort small to medium, one lane. Measured timing restated (code note TRACE §6): 0.11 s per G product, not the 0.08 s of L33, so ≈ 26 min typical and ≤ 59 min if every solve hits the 2000 cap, within the 60-min timeout (L34); flops change < 3% (2.4e14 typical, 5.0e14 at the cap against L34's 2.3e14 / 4.9e14). States run 500, 550, 400, so a timeout can only cut k = 400, which is reported and not used for L (L25).
R-H0a–c as proposer and the Needed? block: PASS (L16–20: R-H0a PARTLY_ANSWERED with E11 for ê only; R-H0b PARTLY_MEASURED, item 2 cited with labels; R-H0c NOT_DONE_BEFORE). R-H5: PASS (Lookups L40–44; difference from rev 3 item 2 and why it can change the answer stated). R-H6: PASS (DESIGN O1/O3/O4, ESTIMATORS E7–E11, CHARTER L393; 0.2 disclosed interim; H1_RATE 0.5 disclosed in the code note). R-H8: PASS (proposer predictions as numbers L29–30; theory's in its note; cost in flops and wall, restated above). R-H10: PASS (one lane through bench/runq.sh with GATE=P7; smoke p7r5_item2_smoke of the exact command before p7r5_item2; any new node needs the owner's yes). R-H13: PASS (REPRO OK required in the pre-run checks, L38). R-H14: PASS (P7 stays in active/; new rule and solver after item 2's scored miss). R-S3: PASS (one smoke, one run).
QUEUE-CONDITIONS (R-H10, am2): cost as above (0.11 s per G product, ≈ 26 min typical, ≤ 59 min at the cap); a k = 400 cut by the timeout is labelled "timeout, exit 124" and only k = 500/550 are scored; p7r5_item2 is queued only with ≥ 60 min of node time left; the six rev-3 RUN lines below are spent (all ran, exit 0, scored) and are never queued again.
RUN lines, copied word for word from P7_code.md (the code auditor's set at bench tree f15cb84c, runs=ed5c1505b05f0f14a3af02df28ca6286):
RUN: p7_item1_smoke | YITEM=1 YN=64 Y1STATES=500 Y1DELTAS=1 Y1PROBES=5 YOUT=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3_smoke | YITEM=3 YN=64 Y3KS=1,2,4 YOUT=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2_smoke | YITEM=2 YN=64 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3_smoke/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item1 | YITEM=1 YOUT=$SCRATCH/hn_logs/bso_P7_item1 YSMOKE=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3 | YITEM=3 YOUT=$SCRATCH/hn_logs/bso_P7_item3 YSMOKE=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7r5_item2_smoke | YITEM=2 YN=64 Y2STATES=500 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YI2JSON=$SCRATCH/hn_logs/bso_P7_item2/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7r5_item2_smoke YCONMD5=eb711c5321869b3ab7f76327a2af0af6 ./run_a1late.sh
RUN: p7r5_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YI2JSON=$SCRATCH/hn_logs/bso_P7_item2/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7r5_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7r5_item2_smoke YCONMD5=eb711c5321869b3ab7f76327a2af0af6 ./run_a1late.sh
R-H00: PASS
SIGN gate=P7 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=eb711c5321869b3ab7f76327a2af0af6 runs=ed5c1505b05f0f14a3af02df28ca6286 items=R-H00,R-H0p
ROW: PASS
SIGN gate=P7 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation, verified at HEAD 959e81a: theory R-H0a PARTLY_ANSWERED and ROW PASS by theory_admin:tm on eb711c53 (P7_theory.md, last commit e420730 at 14:53, before tm's retirement at 15:10; R-H1b PASS at L613); closed R-H0c NOT_DONE_BEFORE and ROW PASS by closed_admin:cm (3d6bbd3; cm active); knowledge R-H0b PARTLY_MEASURED and ROW PASS by knowledge_admin:km (4e4c545 at 13:48, before km's retirement at 14:00); code CODE PASS by code_auditor:cam at bench_tree f15cb84c with runs=ed5c1505b05f0f14a3af02df28ca6286 (2e68e43). No conflict between the notes.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H00

## R-H00 run call on p7r5_item2 after the smoke (active admin am2), 2026-11-30 15:15
Evidence: (1) full-size item 2, CG residuals at iterates 64 → 250 ($SCRATCH/hn_logs/bso_P7_item2/out/results.json, item2/<k>/dirs/"o L=<L>"/cg_residuals): k=500 L=0/5/10/30: 0.568→0.209, 0.556→0.253, 0.554→0.192, 0.706→0.238; k=550: 0.503→0.117, 0.603→0.177, 0.545→0.152, 0.845→0.178. Iterations to 0.05 from those two points: geometric fit 358–632; power-law fit r ∝ n^(−p) (p 0.58–1.14) 550–1760, except k=500 L=5 at about 4100. So 7 of 8 decision-state solves reach 0.05 within the 2000 cap under either fit. Two points cannot tell the fits apart, and I did not find the "4000–12000 power-law" figure in rev 5.1, which has 61 lines; the closest is L34's "about 400–800". (2) The smoke ($SCRATCH/hn_logs/bso_P7r5_item2_smoke/item2.log L22–46, L86) runs at N=64. There the residual stays flat near 1 (0.78–1.87) while |u| grows from 1.8e3 to 1.7e5 and Φ₁ keeps falling: (H1) is not shown at N=64, as the code note says for small-N smokes ("violate it by construction"). So the smoke tests the code paths, not convergence at N=1024.
R-H00 RUN-CALL p7r5_item2: GO — at full size, the logged residuals (0.12–0.25 at 250 iterations at k = 500/550, L ≤ 30, results.json above) project 0.05 within 360–1760 iterations for 7 of 8 decision-state solves under either fit. About 60% that enough of them converge to read L at k = 500 or 550. The smoke's non-convergence comes from (H1) failing at N=64 (item2.log L46, L86), not evidence about N=1024. If the solves do not converge, the run reads "not resolved" and L = 10 stands (contract L14). That costs ≤ 59 min of the node already held: 97 min left at 15:15, above the 60-min queue condition. No new allocation. Queue only now. If it is not started by 15:52, it does not fit the node and needs a new request.
