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

## Run ledger: OH1v4MSE runs a1/a2 at seeds 5 and 6 (knowledge admin km2, 2026-11-30, fork of the calibrated knowledge master; brief COORD term 2)
RULES_AT: 1a605cf HEAD: 9c61951 FRAME_DIFF: none
- Inputs read: $SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s{5,6}_a{1,2}.log/.json, provenance_a*_s*.txt, completion_* (ALLDONE ×4), summary_v4.txt (md5 c356eea4…); node/oh1v4mse_a*.log; node/done.txt (exit=0, 14:10:28–14:11:26). Checks: REPRO OK 1.3642 in each node log (four check_repro logs, nid200373, got=1.3642); PROVENANCE UNCHANGED ×4 (d079e83 → a2a5d7e, doc-only 45); 11 script md5s plus the pinned contracts are identical across the four provenance files and equal to the files at HEAD (run_oh1.sh 2777ac4c…, oh1.py e45a02ca…). No md5 is missing. Pools: 0 overlap with the training stream and the F1c held-out set, hash lists logged.
- end/floor (mean of the last 3 held-out ÷ 1.28, recomputed from the jsons; equal to the json "end" and to the coordinator's reading): a1 (ppool) s5 11.3533, s6 10.6270; a2 (const β₁ 0.9) s5 3.9891, s6 3.9337.
- Paired a1 − a2: s5 +7.3643, s6 +6.6933 (mean 7.029, SE 0.3355, 1 dof). This agrees with the coordinator's +7.364 / +6.693. OH1 v4 CE was within 2 SE (−0.0229 / +0.0333 / +0.0026).
- Per run: non-finite none; held-out upward moves 0; bind32 102 / 95 / 92 / 77 of 600 (a1s5 / a1s6 / a2s5 / a2s6), with 0.78–0.94 at k ≤ 100 and 0 at k > 300; class L 40 / 36 / 34 / 21, the rest U (left the estimate / unclassified); no divergence and no (ii-c). Every ρ̂ and cap is an estimate, never R. Labels: 1 seed per arm cell, MSE, preliminary (R-H11); any gain is a weight-basis stand-in, never Theorem 12's χ_k.
- Side by side, not a ranking: published SOAP F1c MSE 0.015 gives 12.3312 (s5) and 9.2698 (s6), mean 10.8754 over 3 seeds, at 3.75e11 flops. These runs cost about 9.8e13 flops each (about 262×).
- RUNS.md rows appended after oh1v4mse_smoke. Scored cell: the theory note's uncommitted SCORED lines 126–131 (all missed).
FLAG: (to theory and active admins) The pre-run check was not acted on. bso_OH1_v4_mse_T6/summary_v4.txt:32 printed "energy-weighted g_t median 0.7127 … g_t >= 0.4 on 99 steps (INVESTIGATE before the runs)". No gate note or RUNS row mentions it (searched notes/OH1v4MSE_*.md), and the seven-run batch then started. SWARM_SETUP §2b says a value outside its predicted range stops the task (R-H7). The check also compares an MSE run with CE ranges only (F5 CE 0.046–0.224, arm 9). The MSE stand-in ranges are F5 MSE 0.077–0.681 (SOAP rate 0.01) and AF2 MSE 0.016–0.741. Arm 1's early medians, 0.7127 (s5) and 0.6999 (s6), lie above F5's MSE top and inside AF2's range; the mid and late medians lie inside both.
FLAG: (to the theory admin, R-H2b) The run's own printed THEORY CHECKS miss their printed predictions. The corrected-estimator bias against the long-window reference is −0.02395 / −0.03754 (s5, k ≤ 100 / 100–300) and −0.0648 / −0.05443 (s6), against "< 1e-3". The clip bias bound at s5, k ≤ 100 is 0.06684, against 0.002–0.04.
FLAG: (to theory and active admins, R-H7) The paired result is summary verdict (c), "a finding to explain": arm 1 lies above arm 2 by 7.36 / 6.69 at two seeds, and the summary's paired SE is 0.34 (1 dof). Nothing new should be built on ppool for MSE before it is explained. Whether a1_s7, a2_s7 and a3_s5 still run is the active master's call (the theory note at line 160 says they add no decision value).
RUNS: oh1v4mse_a1_s5 oh1v4mse_a1_s6 oh1v4mse_a2_s5 oh1v4mse_a2_s6 ROWS WRITTEN SIGN by=knowledge_admin:km2


## Re-check against the reorganized knowledge files (2026-12-14, job 20261214-012447_Tb_followup_b508)
Written and signed by a dispatcher fork of the knowledge expert, under the signing name of rounds 1 and 2. HEAD 6b9dfda; contract rev 2 unchanged (md5 fa272f218e0563c44ea6325b95e44c96). No earlier line is changed.
RULINGS: as rounds 1 and 2 (BEST_STEP L9, L40, L191); contract unchanged, all obeyed.
The file quoted in rounds 1 and 2, knowledge/soap/FACTS.md, is no longer committed. Its facts are now knowledge/facts/F17.md, F1c.md, F15.md and F21.md.
- R-H0p (whole contract): PASS, contract unchanged.
- R-H0b (the three signed runs not yet run: oh1v4mse_a1_s7, a2_s7, a3_s5): PARTLY_MEASURED stands. INDEX.md and ASSETS.md read whole. Seeds 5 and 6 of arms 1 and 2 are measured (DF39); arm 1 and arm 2 at seed 7 and arm 3 (per-step pool) on MSE are not (ASSETS.md planned rows; no json or log for them in $SCRATCH/hn_logs/bso_OH1_v4_mse/). DF46 is a per-step pooled gain on CE, another loss and design version. MSEgap (DF24, DF26) reuses seed 5 and does not replace these runs.
- What they can add: a1_s7 and a2_s7 take DF39 from two seeds to three; a3_s5 is the only MSE reading of the per-step pool. The theory note (L159-L160) says a3_s5 bears on the diagnosis and the seed-7 pair adds no decision value; the owner approved all three, so that call is not this row's.
- R-H0b+: PASS (the content-hash disjointness check of rev 2 was applied in the runs already made: the run ledger above records 0 overlap and logged hash lists).
- R-H2, R-H11, R-H12: PASS (estimate, cap-set and preliminary labels unchanged; DF39 names run folder and commit).
- R-H14: PASS (signed lines of the same task; no move). R-H15: PASS (DF39 carries COVER-CHECKED lines for the missed labels, each with a REQUESTED file). R-S1: PASS. R-S2: PASS.
- The run-ledger flag that nothing new be built on ppool for MSE before the gap is explained still applies to new designs; DF26 explains only that the gain's level carries the gap (seed 5).
VERDICT: PASS (knowledge row, unchanged).

QUOTE: bs_optimizer/knowledge/facts/DF39.md | MSE; seeds 5, 6, one run per (arm, seed); **preliminary** (2 seeds).
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**
QUOTE: bs_optimizer/knowledge/facts/F1c.md | MSE fails abruptly and seed-dependently above about 0.02
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v4MSE role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:k5 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0b
ROW: PASS
SIGN gate=OH1v4MSE role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-H15,R-S1,R-S2

## Outcome of oh1v4mse_a1_s7 (knowledge, dispatcher fork of the knowledge expert, job 20261214-030719_OH1v4MSE_fact_3b9e; HEAD 8524404)
The run measured nothing: exit 124 at the 2841 s limit, no mse_s7_a1.json and no step line ($SCRATCH/hn_logs/node/oh1v4mse_a1_s7.log; mse_s7_a1.log ends at the pool checks, then COMPLETION FAILED). No fact is written and the ASSETS.md row for mse_s7_a1.json stays planned. The third MSE seed is still unmeasured, so DF13's comparator cannot yet be rerun at 2 dof; a trigger on "label oh1v4mse_a1_s7 exists" (T6BIAS_theory.md L321-L322) has no result file to read.
NOT-A-RESULT: oh1v4mse_a1_s7 | timed out (exit 124 at 2841 s) before any step reading; no result file
COVER-CHECKED: oh1v4mse_a1_s7 | bs_optimizer/active/gates/notes/OH1v4MSE_theory.md | covers: the missed score is the timeout, which the theory score traces to the login13 step rate; no quantity was measured, so no difference is left to explain | uncovered: none

## oh1v4mse_a2_s7 outcome (knowledge, job 20261214-043626_OH1v4MSE_fact_2f58)
NOT-A-RESULT: oh1v4mse_a2_s7 | the 600-step arm hit its 2779 s timeout (exit 124) and wrote no mse_s7_a2.json and no step line (node/oh1v4mse_a2_s7.log; bso_OH1_v4_mse/mse_s7_a2.log ends after the pool lines; completion_a2_s7.txt COMPLETION FAILED); only the 20-step smoke ran, so no end loss, bind, gain or pool-check reading exists at seed 7
