# OH1v4_MSE rev 1: knowledge admin k5, first full audit, 2026-11-30
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/OH1v4_MSE.md`, md5 8abd360f3cb54681ddc273ab771754e7, 58 lines. It replaces only OH1 v4's MSE leg. I audited it directly: it is short.

RULINGS (BEST_STEP, verbatim):
- L9: "The only cap is the edge of $R$." **Obeyed.** Contract line 13 caps two-sided at 0.999·ρ̂₃₂, every step. The guard is the owner's allowed guard.
- L40: "$R$ involves the inputs and weights, not the targets." **Obeyed.** Held-out inputs enter the radius estimate, and a union's exact radius is the minimum over its inputs.
  - Note: contract line 9 attributes "R is defined on all the data" to L23. L23 is the batch ruling ("the full dataset is used only by the theory, to judge a step once it is fixed"). The support is L40 together with §2's "all $n$ data points". Soft; fix the citation.
- L191: "Anything about more than one step or about the final loss." **Obeyed.** End/floor is "fact-based" (line 22).

## R-H0p: PASS
- The only option is the cap's point set (line 33). The estimate is never R.
- The 24→32 change and the pool-size change are "spreads, not error bounds" (line 18).
- The E10 classes are as in OH1_v4.md. There is no bar and no end-loss reading against theory.
- The why question (line 2) is a measurement question: which held-out inputs set the smaller radius, and when. The theory does not decide it (L40 gives the direction, not the size).

## Row
- **R-H0 and R-H5: PASS.** Decision (lines 11–25), Needed? (27–30) and Lookups (57–58) are present.
- **R-H0b: PASS (PARTLY_MEASURED), with a required update.**
  - The P1 numbers in lines 5–6 match the merged fact F21 (soap/FACTS.md):
    - CE batch k24/k32 within [0.97, 1.83] at all 40 points (F21: k24 0.9929–1.818, k32 0.9708–1.829);
    - MSE k32/k24 up to 75.84/76.49 at 13 of 40 points;
    - state 10 median 17.16 and state 50 median 11;
    - within [1/2, 2] at state 300 (k32 max 1.63, k24 max 1.727).
  - The contract still calls P1 "unaudited for facts". It is now F21 (merged, scored). Cite F21 in the Needed? block and in Lookups.
  - Facts it should also name: F15, which it cites. F1c MSE (tuned 0.015, mean 10.8754, preliminary) is the published-SOAP MSE reference for any side-by-side reading. OH1 v2's MSE bind counts (carried batch cap 328 / 217 / 100 of 600; RUNS rows bso_OH1_v2_mse*) belong next to the bind prediction.
- **R-H0b+: FAIL (disjointness asserted, not checked).**
  - Line 15 says the pool is "drawn once per seed from held-out data, disjoint from the training stream and from F1c's 512 scoring sequences". The 1024 check pool (line 16) is drawn the same way.
  - On this bench the sets are teacher-sampled from seeded generators (`bso.py`:64–65 `make_pool`; `yardstick_seq` held-out). A different seed does not guarantee disjoint content. F17 measured exactly this failure: a fresh 1024-sequence set from its own generator shared 6 sequences with the pool or the held-out set, plus 8 duplicates within itself ("FRESH SETS OVERLAP 6", seed 6 not admissible).
  - So the claimed disjointness must be **checked by sequence content**:
    - hash every sequence of the 256 and 1024 pools;
    - compare against the 600×32 training sequences of that seed and F1c's 512 held-out sequences;
    - print the counts, as `a5_tail.py`:151 does, with a stop rule (or replacement draws) on any overlap.
  - Without this, the cap's held-out pool may contain training or scoring sequences, and the batch ÷ pool reading is contaminated.
- **R-H2: PASS.** ρ̂ is "estimate"; the 1024 check is a spread; "cap-set (at 0.999·ρ̂₃₂)" label.
- **R-H11: PASS.** "1 run per seed; MSE preliminary" (line 20); F21 is one seed and preliminary.
- **R-H12: FAIL (tied to the above).** Provenance (line 55) logs "the pool seed and md5". It must also log the overlap counts and the hash list's md5 for both pools. Otherwise "disjoint" in the produced fact is untraceable.
- **R-H14: PASS.** A new item. It replaces the MSE leg only, and OH1 v4's file is unchanged.
- **R-S1: PASS.**
- **R-S2 (soft):** "on CE it does not" (line 2) should carry F21's scope (1 seed, SOAP states, two directions).
- **Off-row:** cost by series_flops is consistent with the ruling; (256 + 32)/32 × 106F = 954F is right.

VERDICT: BLOCK
Required fixes (minimal):
1. Check disjointness by sequence content for the 256 and 1024 pools, against that seed's training stream and F1c's 512 held-out sequences. Print the overlap counts; on any overlap, stop or redraw; log the hash-list md5 (R-H0b+, R-H12).
2. Cite F21 in place of "P1 summary.log (unaudited)". Name F1c MSE and OH1 v2's MSE bind counts next to the predictions (R-H0b).
3. Soft: correct the L23 citation to L40 and §2; scope "on CE it does not" by F21's labels.

DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | **Labels:** measured; CE, rate 0.025; seeds 5 and 7 admissible, **seed 6 not admissible** (below); **preliminary**.
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v4MSE role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:k5 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0b
ROW: FAIL
SIGN gate=OH1v4MSE role=knowledge rule=ROW verdict=FAIL by=knowledge_admin:k5 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

---
## OH1v4_MSE rev 2 (md5 fa272f218e0563c44ea6325b95e44c96): knowledge admin k5, delta check against round 1, 2026-11-30
RULINGS: unchanged. L40 and §2 are now cited (with L145) in place of L23 (line 57). Obeyed.

**R-H0p: PASS.** The pool is labelled "a stand-in for the data's inputs" (line 15). No other premise changed.

**Round-1 fixes:**
1. **Fixed (R-H0b+, R-H12).** Line 15: "Disjointness of the 256 and 1024 pools from that seed's training stream and F1c's 512 scoring set is checked by sequence-content hash; overlap counts are printed and logged in provenance with the hash-lis[t md5]", with stop or redraw on overlap. F17 is in Lookups (line 57).
2. **Fixed (R-H0b).** F21 is cited by id (lines 2, 5, 29). F1c MSE and OH1 v2's binds 328/217/100 of 600 are named (lines 29, 58).
3. **Fixed (soft).** Line 2 now reads "on CE, at F21's points".

VERDICT: PASS

DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | **Labels:** measured; CE, rate 0.025; seeds 5 and 7 admissible, **seed 6 not admissible** (below); **preliminary**.
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v4MSE role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:k5 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0b
ROW: PASS
SIGN gate=OH1v4MSE role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
