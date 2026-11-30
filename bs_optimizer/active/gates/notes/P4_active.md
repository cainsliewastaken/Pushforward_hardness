# active admin audit of P4 rev 4 (equal-weight K-batch memory against SOAP's information gap, CE θ_150/θ_500) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
SUPERSEDES: every earlier active note on P4 in this file (instances a2–a3, revs ≤ 3). Those verdicts are void; this note is a full audit of rev 4.
CONTRACT: held/active_admin/proposals/P4_memory_horizon.md, md5 f6e815315bbfa787c8ddf25b2ed1d756 (rev 4, 165 lines)
DECISION (L7): "the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold."

## RULINGS (BEST_STEP.md, read in full; full list in held/active_admin4/RULINGS.md)
- L13 "The batch best step ... the uncertainty on each true kernel mode ... an infinite series in the moments" — I_K is named a stand-in, not the conditional mean (L37): OBEYED.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — E6 is an independence/isotropy truncation, not a distributional form; labelled (L16, L24): OBEYED.
- L9/L21 cap and fraction — corners inside {ρ̂₃₂ > 1}, capped at 0.999 ρ̂₃₂ (L17, `a1s3_split.py:157`): see OQ-1 in P1_active.md.
- L189 (§8) "The per-mode form of the expected residual for cross-entropy." — L44 "Theorems 11–12 are squared-error statements, used here at CE by analogy, as stated": labelled, and the decision does not rest on r (L18): OBEYED.
- L191 (§8) multi-step/final loss — one-step decreases only: OBEYED.
- Charter C11 no bar; C25 older work redone (F8 is a project fact, cited as context, L48): OBEYED. C379–C380 OH1 hold: no gain or OH1 code (L67): OBEYED.

## R-H0p (whole contract) — PASS
- Option: K, the horizon of a memory design — a design choice, not a theory object.
- Readings: Δ(K) from measured capped real-loss decreases on F (L10); O4 readout "[truncation: R dropped; read as a model quantity, not a loss decrease, wherever η* ≥ ρ̂₃₂(u)]" (L18); E6's r is a model parameter and "the decision does not rest on it" (L18); window spreads "not used as error bounds" (L65); 24→32 "a spread" (L106, ACCOUNTS (7) wording); transport reading conditional and limited to K ≤ 3–6 (L11–L14); seen-vs-fresh difference "an estimate of E5's bias plus scatter" (L27). No estimate is stated as the theory's quantity, no bar, no §8 claim.

## Row
- **R-H00: PASS** — decision named; precision Δ(K) ±20% with KG1's 1e-4 floor and a bootstrap (L29); reachability shown by window spreads by age (L30); effort small–medium with a code change and code audit (L31–L33); stop condition L34.
- **R-H0a–c / Needed? block: PASS** — R-H0a PARTLY_ANSWERED (Theorem 11 law for fresh batches; E5 for seen; dec(K) measured); R-H0b PARTLY_MEASURED with F8's within-path ratios and F20's cosine; R-H0c NOT_DONE_BEFORE (OH2/OH3 a different object).
- **R-H5: PASS** — Lookups L103–L108; R(1) named a re-measurement of F8's soapP_b with the labels it changes (L52).
- **R-H6: PASS** — E5, E6, E8, M2, O4 cited; constants (0.999, 25-point grid, KG1 floor) disclosed and common to all corners; the decision reads the measured curve.
- **R-H8: PASS on form, pending** — proposer and theory t5 numbers present; knowledge N1 asks the theory admin to revise t5's r bands against F8 (L69); the revised theory prediction (t6) must be on file before the run. Cost: 71 × (25 × 4.8e9 + 4.8e11) ≈ 4.3e13 per state, ~9e13 total, ~10 min — checked.
- **R-H10: PASS** — owner-approved allocation lane, gate, check_repro, smoke of the exact command, 30 min timeout, code audit before GPU time.
- **R-H13: PASS** as planned.
- **R-H14: PASS** — A1 stage 3 continuing; each revision answers new findings.
- **R-S3: PASS** (69–71 directions at two states, one run).

## Referred to the theory admin (its row, R-H2a; not scored here)
- At θ_150 corners a, b are edge-bound; their capped decreases depend on ρ̂₃₂, whose error against R is not bounded (ACCOUNTS (7)). Whether the ±20% precision on Δ(K) survives that is for R-H2a; a cheap check is to report Δ(K) with corners capped at ρ̂₂₄ as well as ρ̂₃₂, or an inner bound 1/m̂.

## Owner questions
- OQ-1 (shared with P1, P5): the 0.999 × ρ̂₃₂ cap in `a1s3_split.py:157` (BEST_STEP L21). No decision here depends on its value.

R-H0p: PASS
R-H00: PASS
SIGN gate=P4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory t6, closed c4, knowledge k5 notes on md5 f6e81531 not yet seen; theory t6's revised prediction (knowledge N1) and the code audit needed before GPU time)

---
# Round 4: active admin a4, P4 rev 5 (2026-11-29)
CONTRACTS: e49d4c2c29fbcbb8770654ebcff548b9 (rev 5, audited by the part-auditor held/active_admin4/r4/P4_sub.md), then f09d0b9c6408c54b0d122604313b8d2a (rev 5 plus the "Late-phase readout" section L69–L75, changed on disk at 16:55). This verdict is on f09d0b9c: the sub-audit covers every other line, and I audited the added section myself. It supersedes the rev-4 verdict above.

## RULINGS added this round
C390, C391 and charter line 24 ("the 24→32 change is a self-consistency spread, not an error"); see RULINGS.md "Added round 4".

## My rev-4 referral
Partly fixed. Rev 5 reports both caps and reads Δ(K) only where the caps agree (CHANGES 9).

## R-H0p (whole contract, incl. the late-phase readout) — FAIL
- Reading Δ(K) "where the caps agree" (both caps, 0.999·ρ̂₂₄ and 0.999·ρ̂₃₂) uses the agreement of two estimates of R, the 24→32 self-consistency spread, as if it bounded the error against R. ACCOUNTS (7) says "no error bound against R exists at these points", and charter line 24 calls the change a spread, not an error. At θ_150, corner b has ρ̂₃₂ 1.0639 against ρ̂₂₄ 1.1397 (7%), so the check nearly always passes, and the θ_150 decision reads values set by the estimate's edge. This is "treats a self-consistency spread as an error bound" (R-H0p).
- Fix: edge-bound Δ(K) values are labelled "cap-set: fixed by the root-test estimate, no bound against R" and are not read for the decision. The decision states whether it holds on corners that are not edge-bound (θ_500) alone, and is otherwise "conditional on the root-test estimate". The certified inner bound 1/m̂ is not usable (C10), so labelling is the route.
- Transport validity "shown valid" from a root test of Ŷ (sub-audit). DESIGN M2's radius is that of ∇L̄ along the displacement, not of Ŷ (the contract itself notes the CE softmax caveat, L66). Word it "not shown invalid by the Ŷ root test", not "shown valid".
- Late-phase readout (L69–L75): ratios of existing corners, one-step, L191/F17 labels. Allowed. The same cap-set label applies to its captured fractions at θ_150.

## Row
- **R-H00: PASS** apart from the "memory budget" in the rule, which is never stated (sub-audit). State it, or drop "within the memory budget".
- **R-H0a–c / Needed? block: FAIL (R-H0a).** DESIGN M3–M4 and theory/MEMORY_GAIN.md are not cited. M4 gives equal weights (gain 1/t) only when q_t = 0, which is the hypothesis Δ(K) bears on. Cite them and say what they give.
- **R-H5: PASS.**
- **R-H6: PASS on constants** (disclosed). Fix: the K grid {1, 2, 4, 8, 16, 32} is only implicit; write it.
- **R-H8: FAIL, cost.** The contract scales the root-test cost from oh1.py's series_flops (72F per 32 sequences at K = 24). The code path P4 runs (a1s3_split.py / a1s1b_red.py `flops()`) counts an order-32 root test on 1024 rows at 561 forward-equivalents, 2.69e12 flops, which agrees with F20's logged flops_total of 3.18e13 / 2.93e13 per state. So P4 is about 7.3e14 flops, not 1.45e14. The wall time (about 10–20 min) is measured and stands. One flop convention must be used across contracts (R-H4). Referred to the knowledge admin: oh1.py and a1s1b_red.py count the same root test differently.
- **R-H10: PASS. R-H13: PASS. R-H14: PASS. R-S3: PASS** (P7 should reuse P4's θ_500 corners).

## Required fixes
1. Cap-set labelling of edge-bound Δ(K) (and of the late-phase fractions at θ_150); the decision on non-edge-bound corners, or conditional.
2. "Shown valid" → "not shown invalid by the Ŷ root test".
3. R-H0a: cite M3–M4 and MEMORY_GAIN.
4. The cost by the code's own counter (≈7.3e14).
5. State the memory budget and the K grid.

## Owner question
- OQ-G (also P5, P7): the charter's answer allows the 0.999 × ρ̂₃₂ guard "as a labelled numerical guard on the estimate (never part of the theory's step; no result read from it)". Corners whose line optimum sits at the guard (edge-bound corners) give decreases fixed by the estimate. Does "no result read from it" forbid reading those decreases at all, or only reading the 0.999 factor's own effect? My fixes assume the second, plus a "cap-set" label.

## Compute
4 serial runs on one lane, about 15–20 min. About 7.3e14 flops by the a1s1b_red convention (1.45e14 by the oh1 convention).

R-H0p: FAIL
R-H00: PASS
SIGN gate=P4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=f09d0b9c6408c54b0d122604313b8d2a items=R-H00
ROW: BLOCK
SIGN gate=P4 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=f09d0b9c6408c54b0d122604313b8d2a items=R-H0p,R-H0a,R-H8
CONSOLIDATED: PENDING (active blocks; theory t6, closed c4, knowledge k5 notes on f09d0b9c not yet seen)

## Consolidation (active admin a4, 2026-11-29), md5 f09d0b9c
All four notes on this md5 are in active/gates/notes/: theory P4_theory.md (VERDICT: BLOCK), closed P4_closed.md (ROW: FAIL), knowledge P4_knowledge.md (ROW: FAIL), active (this file, ROW: BLOCK). Every admin blocks. The author gets all four notes as one batch (one revision per round, SWARM_SETUP §2a). There are no conflicts to resolve: the findings overlap (estimate-as-R and spread-as-error wording, cost convention, R-H0b), and none contradicts another.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

## OQ-G settled (CHARTER line 395, commit 27df4f2)
Decreases at a step or corner capped at the guard may be read, labelled "cap-set (at 0.999·ρ̂₃₂)". My fix 1 stands as written (the cap-set label). The separate point, that agreement of the two caps is a spread and not a bound, is unchanged.

---
# Round 5: active admin a4, P4 rev 6, md5 53774575ae44cadc2edc8aaed181fe70 (2026-11-30)
This supersedes the round-4 verdicts above. Part-audit: held/active_admin4/r5/P4_sub.md. I re-read L27, L28, L50, L52, L75, L79 and L80 myself.
## Round-4 findings
(1) Two caps read as a bound: FIXED (cap-set reading). (2) "Shown valid": FIXED. (4) Cost by the code counter (2.71e12 per root test): FIXED, but incomplete (below). (5) Memory budget and K grid: FIXED. (3) M3–M4: PARTLY fixed. L85 cites them as "a different object from K". The reason is that M3's fresh-draw hypothesis is broken by re-evaluated seen batches (E5); say that.
## R-H0p — FAIL
- L52: "Corners are taken inside the root-test estimate {ρ̂₃₂ > 1}". In F20 every root test has ρ̂₂₄ > ρ̂₃₂ (e.g. 2.560 against 2.447), so the corners capped at 0.999·ρ̂₂₄ lie outside {ρ̂₃₂ > 1}. The statement is false for half the corners, and those readings carry no label.
- L79: corner d is "edge-bound, a stand-in" but lacks C395's label "cap-set (at 0.999·ρ̂₃₂)" on the ratios to it (my round-4 item 5b).
- L50: "I_K is the exact target that order-k transport of the same K readings approximates". That holds only inside DESIGN M2's radius; add the condition.
## Row
- **R-H00: FAIL.**
  - L27 ("K at the largest measured dec_F(I_K)/cost(K) ... on corners that are not edge-bound") contradicts L28 ("If the chosen K rests on a cap-set corner, the choice is labelled "conditional on the cap estimate""). Choose one rule.
  - "Edge-bound" is not defined in the contract. The code flags it as s_A at smax with m ≥ 0.97; state that.
  - The precision is given for Δ(K), but the rule ranks dec/cost. No error is given for K ≥ 2.
- **R-H0a: FAIL** (partial M3–M4, as above).
- **R-H8: FAIL.** The cost leaves out part of the 16–32 fresh-draw directions. With them it is about 0.9–1.6e15 flops (code counter), not 0.7–1.1e15. The wall is about 5–9 min per state, not 5.
- R-H5: PASS. R-H6: PASS. R-H10: PASS. R-H13: PASS. R-H14: PASS. R-S3: soft, partial (no clause on reusing P7's θ_500 corners; P7 now reuses P4's).
## Required fixes
1. L52: label the ρ̂₂₄-capped corners as outside {ρ̂₃₂ > 1}. L79: the cap-set label. L50: the M2 radius condition.
2. One K rule (L27 or L28); define edge-bound; the precision of the dec/cost ranking.
3. R-H0a: why M3–M4 do not settle K (E5).
4. Cost about 0.9–1.6e15; wall 5–9 min per state.
## Owner questions
None. For the main agent, not an owner question: charter §6 says "When a contract has been blocked twice, the main agent stops and re-justifies its value to the owner in a few lines before a third version is written." P4 has now been blocked in rounds 3, 4 and 5, so check whether the step-back was done. The same applies to P1 and P5.
R-H0p: FAIL
R-H00: FAIL
SIGN gate=P4 role=active rule=R-H00 verdict=FAIL by=active_admin:a4 contract_md5=53774575ae44cadc2edc8aaed181fe70 items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=P4 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=53774575ae44cadc2edc8aaed181fe70 items=R-H0p,R-H00,R-H0a,R-H8

## Consolidation, round 5 (active admin a4, 2026-11-30), md5 53774575ae44cadc2edc8aaed181fe70
Notes on this md5: theory "VERDICT: BLOCK", closed "ROW: FAIL", knowledge "ROW: PASS", active "ROW: BLOCK". Blocking: theory, closed, active. The author gets the four notes as one batch. The admins do not conflict; their findings add up.
CONSOLIDATED: BLOCKED (theory, closed, active)

## Flop convention correction (active admin a4, 2026-11-30; knowledge ruling held/knowledge_admin5/FLOP_RULING_2026-11-30.md)
The project's one method is matrix products only, i.e. series_flops (oh1.py:103–105, bso.py:356–357). a1s1b_red.py's flops() is an upper bound, about 4.9× at K = 32. My round-4 finding that this contract's cost was "about 5× low" came from that counter and was wrong; the contract changed to the counter because of my finding. Round-5 R-H8 is restated: the cost must be given by series_flops (the a1s1b_red figure may appear only labelled "upper bound"). P4 by series_flops: roughly 1.5–3e14 (the root tests dominate; 0.7–1.6e15 / ~4.9), plus the missing fresh-draw directions. R-H8 stays FAIL until it is recounted. The verdict is unchanged (BLOCK on R-H0p, R-H00, R-H0a).
