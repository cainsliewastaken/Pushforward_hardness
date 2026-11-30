# Active admin audit of A1Trootlin rev 2 (T-a), md5 3ef698c1e29e90edf3df205b571d850c (active_admin:am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: 28ce752 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md
DECISION: which estimate of ρ(u) the MSE design's cap uses at early MSE states (OH1v4_MSE's pool cap, signed; later MSE designs): keep the pool root test, or use 1/m̂ there.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | which estimate of ρ(u) the MSE design's cap uses at early MSE states
First full audit (committed ce54a22; md5 confirmed). Frame diff 1919c28..HEAD read (CHARTER L398–L400 node rulings, SWARM_SETUP §0c); nothing in it changes this row except L398 (new allocations need the owner's yes), which the contract obeys (L37).

## RULINGS (verbatim from held/masters/active/RULINGS.md; obeyed or not)
- BS L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — OBEYED (L7: "the cap is the edge of R").
- BS L21 "No damping value, radius or fraction as an input. ... no partial sum is a result." — OBEYED (finite-K root tests labelled estimates, L25–L26, L49).
- BS L191 "Anything about more than one step or about the final loss." — OBEYED (L17: "No end-loss or multi-step claim").
- CH L24 (root test is an estimate; its 24→32 change "is a self-consistency spread, not an error bound against R") — OBEYED (L25 "spreads, not errors").
- CH L25 "Older work is redone, not reused ... Facts already in `knowledge/` keep their labels ... where one of them was made with a stand-in for a theory quantity, it is redone under the current rules." — OBEYED: F2/F8 are knowledge facts made against estimated R; rebuilding their states by replay to test them against 1/m̂ is the redo L25 asks for, not reuse as evidence.
- CH L397 "Factor 2 is fine": "the cheap R estimate may differ from the order-32 reference by up to 2× either way" — NOT AS STATED: L11 calls a factor 2 against 1/m̂ (a lower bound on ρ, an exact radius only under G′) "the owner's factor 2". The owner set it against the order-32 reference for design guidance; applying it to the estimate's error against R is the proposer's extension and must be labelled so (same finding a4 made on OH1v4MSE rev 1).
- CH L386 / E10 (the cap is the edge of R; divergence classes) — OBEYED (no cap option; no divergence reading).

## R-H00 — FAIL
- Why question (L3), decision (L10), precision (L11), effort (L13), stop condition (L14): present.
- The decision is real: if the pool ρ̂ is more than 2× below R at early MSE states, OH1v4_MSE's cap is far short of its target, and the cap estimator changes. PASS on that part.
- **FAIL: effort out of proportion to the named decision.** Points (iii) (F8's pcg2_L and lbmin at CE and MSE 50/150/300/500, 16 of 26 points) and the two `stepgap.py` reruns that rebuild them cost ≈ 1.7e14 of the 2.1e14 flops (L35) and ≈ 16 of 20–25 min (L36). They serve only "F8 marked stands/falls/not decided" (L14). F8's CE points cannot touch an MSE cap, and no current decision rests on F8 (A6 is "not needed now", settled by the coordinator; F8's reuse is not planned anywhere). If they answer the knowledge admin's R-S2 requests (routing rev 3 maps T-a to R2 and R7), the contract must name that second decision with its precision and stop condition; otherwise drop (iii), or cut the rerun to the two needed directions.

## R-H0p — FAIL (on the whole contract)
1. **Uncertified m̂ read as the exact lower bound.** L12: "1/m̂ ≤ ρ always, since {m̂ < 1} ⊆ R, H1 E1". E1 holds for the true m̂ (the minimum over all source zeros). L13 and L26 use `srcR.py` "without certification" (no argument-principle counts). `srcR.py` finds zeros by seeded Newton (`newton`, L187; seeds from order-16 Taylor roots), and H1 §4 says "the count certifies the result". A missed nearer zero makes the computed m̂ too small and 1/m̂ too large, so the uncertified 1/m̂ can overstate ρ. Then "ρ̂ < ½·(1/m̂) means the estimate is more than 2× below R ... whatever G′ says" (L12) and "no point called inside R unless inside {m̂ < 1}" (L49) do not follow. An estimate is read as the theory's quantity. Fix: certify m̂ (H1 §4 count) at every point where one of these verdicts is written, or label those verdicts "uncertified m̂: not decided"; state the uncertified search's error mode either way.
2. **Outside {m̂ < 1} read as beyond R without G′.** L14 marks F2 and F8 "stands / falls ... as statements about R"; L30 predicts "F2's steps at k ≤ 85 lie outside {m̂ < 1} (55%): F2 'stands' as a statement about R there". Outside {m̂ < 1} is beyond R only where G′ is shown at the attaining source (H1 E2: LNf, head·h̄ ≠ 0); elsewhere 1/m̂ is only a lower bound (the contract's own L12 and L49). The F2/F8 verdict rule must carry the G′ condition (and certification, item 1): "beyond R" only with G′ shown and m̂ certified; otherwise "outside {m̂ < 1}, not decided". F2 is a statement about the estimated R (FACTS L62); the new fact should say what it adds about R, not convert F2.
3. **Owner attribution (L11)**: see RULINGS, CH L397.
4. L3 "SOAP's early MSE steps lie 40–480× beyond the root-test estimate of the edge (F15)": F15's medians run 0.837 (seed 6, fine run, inside the estimate) to 484, at the failing-pair rates 0.02–0.05, and F15 says "values in the hundreds are orders of magnitude, not numbers" (FACTS L363). Quote F15 with its range and label. (Text; folded into the R-H0p fix list because it states an estimate's value without its label.)

## Row
- **R-H0a–c and the Needed? block: present.** R-H0a PARTLY_ANSWERED is right (the radius is theory; the estimator's error at these points is a computation) once item 1 above is fixed. R-H0b: "No 1/m̂ value exists at any MSE state or at F2's or F8's points" — confirmed (FACTS has no m̂ value; RUNS.md has only `dbg_s1bred_work`, no output). F15's range misquoted at L18 ("median 40.9–484"; it is 0.837–484). R-H0c: C9, C10, OH1v4_MSE, old A1-T-rootlin rev 1 — correct. PASS with the L18 text fix.
- **R-H5: PASS.** Lookups have tried-before, what is different, why it can change the answer, movement (L45–L46). Not a repeat of P1/F21 (estimate-relative, "never R", FACTS L496–L500) or OH1v4_MSE (uses the estimate, logs no 1/m̂).
- **R-H6: PASS.** Constants disclosed: factor 2 (with the attribution fix), K = 24/32, 256 pool, CG 64, replay 1e-6, timeout 60 min.
- **R-H8: FAIL.**
  - L35: "2 `stepgap.py` reruns ≈ 8.4e13 each (469 s logged ...)". The logs say CE 514 s (`bso_gap/ce.log`, "DONE 514s") and MSE 469 s (`mse.log` L108). With 5.6e-12 s/flop that is 9.2e13 + 8.4e13 ≈ 1.76e14, and 983 s ≈ 16.4 min.
  - The same 1.7e14 is a wall-time estimate at another script's throughput (P7 item 2's results.json on the node GPU), not series_flops, yet L34 heads the section "(series_flops; FLOP_RULING 2026-11-30)". Label it a wall-derived estimate.
  - The decision's option "use 1/m̂ there" (L10) has no per-step cost: one m̂ evaluation ≈ 9e11 flops (L35) ≈ 6000F, about 24× OH1 v4's 253F step. The per-flop case of the option the run may select must be stated.
  - Rest recomputed: 26 × (9e11 + 1.44e11) ≈ 2.7e13; (288/32) × 106 × 1.51e8 = 1.44e11; total ≈ 2.2e14 with the 514 s fix. Predictions are numbers, labelled fact-based (L28). PASS on those.
- **R-H10: PASS.** One lane of an owner-approved allocation, new allocations need the owner's yes (L37, CHARTER L398); runq with GATE; smoke of the exact command (L40).
- **R-H13: PASS.** REPRO OK required (L40).
- **R-H14: PASS.** A1-T-rootlin: STATUS "proposed" since 2026-11-28, no moves; rescoped in place (L46). What changed since: the owner's 11-29 R-H2a ruling (root test is the default, CH L24), the 11-30 factor 2 (CH L397), F21. Not a loop. (STATUS "next" still says "compare the linearised edge with exact source zeros (not the root test)": a stale record for the coordinator.)
- **R-S3 (soft): FAIL.** The two full `stepgap.py` reruns compute every F8 direction to rebuild 2 (pcg2_L, lbmin); see R-H00.
- Non-blocking: L25 calls the estimator "the 256 held-out pool plus the batch (OH1v4_MSE's estimator)"; OH1v4_MSE's point set is the pool plus the step's xsep sequences (its rev 2 L14). Say which, or why the batch stands in at a replayed state. No Code-audit items section (R-H1/R-H1b list) as other contracts have; srcR.py/p1_rough.py md5s not pinned.

## Required fixes (one revision)
1. R-H0p 1: certify m̂ at every point where "more than 2× below R", "inside R" or "beyond R" is written, or label those verdicts "uncertified m̂: not decided"; state the uncertified search's error mode (L12, L13, L26, L49), and cost the certification.
2. R-H0p 2: the F2/F8 verdict rule (L14, L30) says "beyond R" only with G′ shown at the attaining LNf (H1 E2) and m̂ certified; otherwise "outside {m̂ < 1}, not decided".
3. R-H0p 3: L11 "the owner's factor 2" → the proposer's application of the owner's factor 2 (CH L397, set against the order-32 reference) to the error against 1/m̂.
4. R-H00: name the decision that the F8 part (iii) serves, with its precision, or drop (iii) / cut the reruns to the two needed directions.
5. R-H8: CE stepgap 514 s (total ≈ 1.76e14, ≈ 16.4 min); label the stepgap flops as a wall-derived estimate, not series_flops; state the per-step cost of the option "use 1/m̂" against OH1 v4's 253F.
6. Text: L3 and L18 quote F15's medians as 0.837–484 with its "orders of magnitude, not numbers" label.

R-H0p: FAIL
R-H00: FAIL
SIGN gate=A1Trootlin role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=3ef698c1e29e90edf3df205b571d850c runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=A1Trootlin role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0p,R-H00,R-H8,R-S3
CONSOLIDATED: PENDING (theory and knowledge notes on 3ef698c1 not yet in; closed is in, committed b60f3cd: R-H0c NOT_DONE_BEFORE, ROW FAIL)
