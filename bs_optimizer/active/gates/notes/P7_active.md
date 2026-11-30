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
