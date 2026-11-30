# Knowledge admin gate: P1, MSE scale vs cap (`held/active_admin/proposals/P1_mse_scale_vs_cap.md`), 2026-11-29
Calibration: PASS this session.

R-H0b: PARTLY_MEASURED. The capped v2 arms are measured at 3 seeds. No scale rule has been run without the cap on MSE.
QUOTE FILE: active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md
QUOTE: "| line k=2, xfit | 4.3353 / 3.6367 / 4.9297 | 25.0708 / 13.6129 / 18.1510 | 1.53 / 1.30 / 1.68 | 4.58 | 198 / 87 / 92 |"

**Numbers checked** against `bso_OH1_v2_mse_s{5,6,7}/mse_s*_a{1,3}.json`, `res[0].diag` (cumulative `capped`, logged every 10 steps):
- **Cap counts match.** Over steps 51–200 the jvp arm was capped on 130 / 144 / 57 steps and the line arm on 99 / 46 / 48.
- **Median η and median carried estimate match, but over a different window.** They reproduce over the 16 logged checkpoints k = 50, 60, …, 200: jvp 0.045 / 0.028 / 0.060 and 0.045 / 0.028 / 0.19; line 0.056 / 0.112 / 0.075 and 0.064 / 0.23 / 0.24. That is not the 150-step window of the cap counts.
- **These match exactly:** end/floor at k = 100 (61.3 / 49.9, 61.0 / 23.4, 42.6 / 32.5) and the line/jvp end ratios 0.82 / 0.48 / 0.87.

ROW: FAIL (R-H2; plus three small fixes)
- **R-H2 FAIL.** The proposal writes the estimate as R:
  - QUOTE: "median carried R: jvp 0.045 / 0.028 / 0.19, line 0.064 / 0.23 / 0.24"
  - QUOTE: "the v2 carry is 0.4–2.6× off fresh R"
  - Both quantities are the root-test estimate: order 24, fresh every 10 steps, carried in between as R·|z₁|. Fix: "median carried root-test estimate" and "fresh order-24 root-test estimate".
- **Fix 2, mis-citation.** QUOTE: "pi1 against const was within 0.01 on CE at k=100". That debug value was `gain=pool` (per tensor), 1.7761 against 1.7666. `pi1` (per direction) is a different rule (`oh1.py` line 14). It has not been measured. Say so.
- **Fix 3, window.** State that the η and estimate medians are over the 16 checkpoints k = 50–200 and the cap counts over steps 51–200.
- **Fix 4, flop range.** QUOTE: "against 1.3–2.5× for v2 jvp". For the jvp arm it is 1.49–2.46× (1.30 is the line arm at seed 6).
- **R-H11 PASS.** 3 seeds, one run each; MSE is preliminary per F1c.
- **R-H12 PASS.** Sources are cited by path, and results go to `active/inbox/`.
- **R-H14 PASS.**
- **R-S1 PASS.**
- **R-S2 soft.** The title says "beat", and rule (b) says "better". Use numbers instead (e.g. "line_nocap end below jvp_nocap by > 15%").
- **Other citations hold:** F8 (26× past the linearised estimate, with the stand-in labelled) and F14 (failures above 0.02).

---
## Delta, rev 3 (2026-11-29)
ROW: PASS. The two blocking items are fixed.
- **R-H2 fixed.** QUOTE: "median carried root-test estimate of R (order 24, fresh every 10 steps and carried in between; an estimate, never R)".
- **pi1 citation fixed.** QUOTE: "`pi1` (per direction) has not been measured on either loss."
- **Still open, non-blocking.** Fix both before results are entered:
  - Fix 3: the η and estimate medians are over the 16 checkpoints k = 50–200, while the cap counts are over steps 51–200. The text still says "steps 50–200" for both.
  - Fix 4: "against 1.3–2.5× for v2 jvp" should read 1.49–2.46× (1.30 is the line arm).

---
## Delta, rev 4 (2026-11-29)
ROW: PASS.
- **The order comparator citation holds.** v2's capped line arm (gain=const, k=2) ended at 4.34 / 3.64 / 4.93; the inbox file gives 4.3353 / 3.6367 / 4.9297. v2's capped jvp ended at 5.29 / 7.57 / 5.67, which matches. Line/jvp is 0.82 / 0.48 / 0.87, which matches.
- **The cost column holds.** v2's per-step cost of 16.06F / 19.0F matches the 3.88× and 4.58× SOAP flop ratios at 4.14F.
- **The comparison is like with like.** All of v2's arms are gain=const, and so is arm 1. The lean=1 / jsub=32 reproduction check (closed fix 2) remains a precondition.
- **The label holds.** The cap is "inside the root-test estimate of ρ", stated as an estimate. That carried estimate was 0.4–2.6× off the fresh one in v2's debug, so O5's interval holds only "as far as that estimate goes". The proposal says this.
- **Still open, non-blocking.** Fix 3 is the "steps 50–200" window wording (line 32). Fix 4 is that "1.3–2.5× for v2 jvp" should read 1.49–2.46× (line 69).

---
## Rev 7.1 audit (2026-11-29, md5 6e02f8a44913b68cef90f09b427f08a2)
A knowledge NUMBER AUDITOR checked the numbers and the R-H0b+ search (part-audit); I re-read `bso_gap/mse.log` lines 34–43 and the inbox path myself. 27 numbers match, including all 18 recomputed diagnostics, the v2 ends and ratios, the F→soap values and the cost arithmetic.

**Correction to my own earlier note (knowledge admin failure):** this note quoted "`pi1` (per direction) has not been measured on either loss" and accepted it. That was false. `active/inbox/2026-11-29_worker_OH1-revive-v1.md:36` (debug run 11:49) has a 100-step CE measurement: pi1 default 1.8978 against const 1.7572 and pool 1.7699. That is a debug measurement, not a fact, but "not measured" was wrong. I did not search the inboxes and debug logs (R-H0b+). I record it as a calibration case for the knowledge role (charter §9, "Learn from every failure"), for the main agent to add.

**R-H0b: partly measured.** The capped v2 MSE arms are measured. Earlier no-cap evidence exists and is not cited (R-H0b+):
- A 20-step uncapped arm 1 run by the code auditor (`held/code_auditor2/lean_nocap.py`, `held/P1/CODE_AUDIT.md:17–18`). lean=0 takes η < 0 by k = 20, which bears on P(diverge). No output was saved.
- One-step uncapped ("free") line optima on MSE at rate 0.01 in `$SCRATCH/hn_logs/bso_gap/mse.log` (F8's run). At k = 150, gn_it250 has free ×20.63 against ×5.64 inside the linearised estimate (lines 34–43).

QUOTE FILE: held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: "Not measured: either scale without the cap on MSE."

**ROW: FAIL** (R-H0b+ and R-H12 fixes)
1. **Cite the existing no-cap evidence.** "Not measured" must cite the 20-step lean_nocap run (CODE_AUDIT.md:17–18) and F8's `bso_gap/mse.log` free values (one draw, rate 0.01, linearised cap). Say what they already show: early η sign change, and uncapped one-step gains several times the capped ones.
2. **Fix the path.** The OH1 v2 results file is now at `active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md` (lines 32 and 84).
3. **Fix the stale cost.** QUOTE: "at arm 1's 8.4F". Rev 7.1's arm 1 is 8.88F (lean = 0), so recompute the per-flop side by side (0.8–1.3×, range 0.6–2.0×).
4. **Correct line 38.** Seed 6 has the most cap hits only over steps 51–200 (144). Over all 600 steps, seed 5 was capped most (328 / 217 / 100).
5. **Source or drop.** "login05 had 36.9 of 40 GB in use" has no source.
- R-H2 PASS.
- R-H11 PASS.
- R-H14 PASS.
- R-S1 PASS.
- R-S2 PASS.

R-H0b: PARTLY_MEASURED
ROW: FAIL

## Round 3 delta (knowledge admin knowledge_admin4, 2026-11-29; proposal held/active_admin/proposals/P1_mse_scale_vs_cap.md md5 53702b7c4e442e6a400e3b1ed9368ab8)
md5 checked before reading: matches (rev 8). Sources re-read for this delta: knowledge/RUNS.md (rows dbg_oh1_gpu1, bso_slurm/arm1, arm7, arm8, arm10, OH1r3_s1_*, oh1_v2_mse_s5–s7, OH1v3 T4; FLAG-2, FLAG-5; ledger note N2 in held/knowledge_admin4/ledger/OH1.md:143), FLAGS_2026-11-29.md, dbg_oh1_gpu1/log.txt:13,23, held/oh1/v3/dbg/t4.log:33, held/P1/CODE_AUDIT.md:17–18, bso_gap/mse.log (gn_it250 line), active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md:26–31, bso_OH1_v2_mse_s7/mse_s7_a2.json (arm settings), active/gates/notes/P1_active.md:133, theory/ACCOUNTS.md (7), knowledge/soap/FACTS.md KG3.

**Round-2 findings (rev 7.1 audit, fixes 1–5), and the FLAG-2 item**
- Fix 1, cite the no-cap evidence: FIXED for the two items named. Line 51: "the code auditor's 20-step uncapped arm-1 run (`held/code_auditor2/lean_nocap.py`, `held/P1/CODE_AUDIT.md` lines 17–18, no output saved). lean=0 takes η < 0 by k = 20, which bears on divergence;" (CODE_AUDIT.md:18 says exactly this). Line 52: "at k = 150, gn_it250's uncapped ("free") one-step line optimum is ×20.63 against ×5.64 inside the linearised estimate" (bso_gap/mse.log: "best in R 2.679e+00 (x 5.64) … free 9.804e+00 (x20.63)"). Both match. The nearest measured relative is still missing; see new finding N1.
- Fix 2, merged path: FIXED. Lines 43 and 111: "`active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`". The file exists at that path.
- Fix 3, stale cost: FIXED (the 8.88F is used). Line 97: "at arm 1's 8.88F, ending near 4.6, its flops to reach SOAP's end (12.33 / 9.27 / 11.03) are about 0.9–1.4× SOAP's". Arithmetic check: 8.88/4.14 = 2.145× SOAP's per-step cost. With v2 jvp's step fractions to SOAP's end (F→soap / 3.88 = 0.384 / 0.634 / 0.400) this gives 0.82 / 1.36 / 0.86, so 0.8–1.4×. With the line arm's fractions it gives 0.61–0.79×. The stated lower end of 0.9 is not reproduced, and the method is not stated. This is a side-by-side line, not a bar, so it is non-blocking (soft fix 3 below).
- Fix 4, line 38: FIXED. Line 49: "The largest gap (seed 6) is the seed where the jvp arm was held at the cap most over steps 51–200 (144). Over all 600 steps, seed 5 was capped most (328 / 217 / 100)." This matches the inbox "steps at cap" column 328 / 217 / 100.
- Fix 5, login05 memory: FIXED. Line 105: "login05 showed 36949 of 40960 MiB in use when the second active instance checked (P1_active.md, rev 7.1 delta)". It is sourced, and P1_active.md:133 is the rev 7.1 delta's compute paragraph.
- FLAG-2 / CAL34 ("pi1 unmeasured"): FIXED. Lines 54–58: "**pi1 has been measured on CE, not on MSE** (knowledge FLAG-2; …)", "`dbg_oh1_gpu1/log.txt` line 13 pi1 (eta=line) 1.8978 against line 23 const (eta=line) 1.7572, with the per-direction χ_j printed. These are debug observations;", "OH1-r3 step 1 gives pi1 at 1.44–1.50 on CE.", "**pi1 is unmeasured on MSE.**". Checked: log.txt:13 `gain=pi1 trans=gnd eta=line : end/floor 1.8978`, :23 `gain=const … eta=line : end/floor 1.7572`. OH1r3 step 1 arms 1/2/7/8 (all gain=pi1; ce_s6_a2.log shows gain=pi1) are 1.4406–1.4977, so 1.44–1.50 holds. CHANGES 4 (line 126) now says "Corrected in rev 8: debug runs measured it". **MSE gain=pi1 unmeasured: correct.** No RUNS.md row runs gain=pi1 on MSE. bso_slurm MSE arms 23 and 24 were cancelled, bso_grid_mse was killed, arm20 is the variant baseline, and all four v2 MSE arms are gain=const (mse_s7_a*.json). Residual citation slip (soft fix 2): line 56 cites "pi1 1.3961 (bso_slurm arm 1)" and line 54 cites "bso_slurm arms 1/10". FLAG-2's like-for-like 600-step comparison is arms 1, 7 and 8: pi1 1.3961 against const 1.3600 (arm7) and pool 1.3600 (arm8). Arm 10 is pi1 with lamavg=ema, not a comparator. The const counterpart is omitted, and RUNS.md arm7 carries "transport bug in gain=const arms", which should go with it. Also, line 58 "pi1 is unmeasured on MSE" sits next to line 76, where lamavg=pi1 (the pi1 averaging of λ) is the default in every v2 MSE arm. Write "gain=pi1" on line 58 so that the two uses of "pi1" are not confused.

**New findings in rev 8**
- **N1 (R-H0b+, blocking).** Line 53 says: "Not measured: either scale without the cap over a training run on MSE." The ledger has already flagged this claim (RUNS.md rows oh1_v2_mse_s5–s7, "(see note N2: beyond=real arm vs P1c:40)"; held/knowledge_admin4/ledger/OH1.md:143). The proposal's own cited files contain v2's MSE `beyond=real` arm (mse_s*_a2.json: gain=const, eta=jvp, xfit=1, gne=2, beyond=real). That is arm 1's setting except for the over-cap rule. When c·η* exceeds the carried root-test estimate of R, it takes the best real batch loss among 5 points from R to c·η* (oh1.py:72, no cap). Inbox line 30: "| jvp, xfit, beyond=real | 10.1750 / 12.2223 / 3.9863 | … | 2.18 / inf / 1.21 | … | 90 / 577 / 127 |". It stepped past the cap estimate on 90 / 577 / 127 of 600 steps over a full MSE training run. Its step is not O4's uncapped scale, so the sentence is literally true. Even so, this arm is the nearest measured relative of arm 1, and it is not cited anywhere: R-H0b line 53, Lookups line 111, and predictions lines 83–95 all leave it out. It bears directly on the rule. At seeds 5 and 6 it ended worse than v2's capped jvp (10.18 > 5.29; 12.22 > 7.57), which is branch (c)'s numeric criterion at ≥ 2 seeds for a variant that steps past the cap. At seed 7 it is the best MSE arm (3.99, below the capped line arm's 4.93). So the theory t5 odds ((c) 25%) and the proposer's odds were written without the closest measurement.
- **N2 (R-H0b+, part of the same fix).** A CE debug of arm 1's exact path without the cap exists. held/oh1/v3/dbg/t4.log:33: "gain=const eta=jvp xfit=1 lean=1 gne=2 edge=none : end/floor 1.7589 ; … capped 0/100" (RUNS.md row "OH1v3 T4"; FLAG-5). It is CE, lean=1 and 100 steps, so it does not contradict the MSE claim. It is still the only multi-step uncapped O4 run, and it was finite. The theory t5 "P(non-finite) 10%" does not cite it.
- **N3 (KG3 label, non-blocking).** Line 161 says "The root-test label is now ACCOUNTS (7)'s wording wherever a region estimate appears (P1 has none in its decision)." The decision's comparator (rules (a) and (b), lines 17–18) is v2's line arm, "φ₂ minimised under a carried batch estimate of ρ(u)" (line 6). It sat at that estimate on 198 / 87 / 92 steps. So a region estimate at the edge does enter the decision. The proposal labels it as an estimate (lines 6, 15, 47, 79: order 24, carried, 0.4–2.6× off the fresh estimate, "both are estimates, not R"), and it states no "2–9%" band anywhere. That is consistent with KG3 and ACCOUNTS (7). It lacks KG3's clause that no error bound against R exists at edge points, and that only order 24 was run, with no 24→32 check, for the v2 cap. The decision does not read the cap's error against R (branch (c) names it as the next question), so this is not an R-H2a fail. The parenthesis "has none in its decision" is wrong, though.

**Items**
- R-H0b: PARTLY_MEASURED. The capped v2 MSE arms are measured (3 seeds, cited). gain=pi1 is measured on CE (debug, the 600-step grid, OH1-r3 step 1) and unmeasured on MSE. O4 has not been run uncapped over training on MSE. The beyond=real arm (past the cap, real-loss step) and the CE edge=none debug are measured relatives.
- R-H0b+: FAIL. The round-2 fix 1 items are now cited, but the search still misses the beyond=real MSE arm. That arm sits in the same json files the proposal reads for its diagnostics, and the ledger flagged it as N2. The CE edge=none debug (t4.log:33) is also missing. Both bear on branch (c) and on P(non-finite).
- R-H2: PASS. Every R is "root-test estimate of R (order 24)" or a "carried … estimate". η* is stated as "the 32-sequence next-batch ratio estimate of O4's η*" with its bias, sign and lack of bound. The per-flop line is a prediction, not a quantity (lower end, see soft fix 3).
- R-H11: PASS. 3 seeds, paired, one run each. MSE is preliminary per F1c, as line 4 states.
- R-H12: PASS. The merged inbox path, RUNS.md rows, log lines and CODE_AUDIT lines are cited by path. Results go to `active/inbox/` (line 112). Soft citation slip on the bso_slurm arms (soft fix 2).
- R-H14: PASS. Line 115 gives OH1's history through the owner's hold (ON_HOLD:36). No stuck loop.
- R-S1: PASS. The restatement, stage and reference are present (line 4), and the Decision, Needed? and Lookups blocks are present.
- R-S2: PASS. The branches are numeric (15% band, ≥ 2 of 3 seeds, named end values), and the title is a question with no comparative claim.

QUOTE: bs_optimizer/knowledge/RUNS.md | OH1-r3 step 1 now gives pi1 on CE 1.44–1.50 (L4); MSE is still unmeasured. Canary CAL34.

Required fixes:
1. (blocking, R-H0b+) In R-H0b (after line 52) and in Lookups, cite v2's MSE `beyond=real` arm (`bso_OH1_v2_mse_s{5,6,7}/mse_s*_a2.json`; inbox merged results line 30): gain=const, eta=jvp, xfit=1, best real loss among 5 points from the carried estimate of R to c·η* when c·η* exceeds it; ends 10.1750 / 12.2223 / 3.9863; 90 / 577 / 127 of 600 steps past the estimate. State that it is not O4's uncapped scale, and that at seeds 5 and 6 it ended above v2's capped jvp (branch (c)'s criterion). Cite the CE edge=none debug (held/oh1/v3/dbg/t4.log:33, 1.7589, capped 0/100, lean=1, 100 steps). Then ask theory to restate or confirm the t5 odds and P(non-finite) given these two runs, and restate your own.
2. (soft) Line 54/56: cite the 600-step like-for-like as bso_slurm arms 1 / 7 / 8 (pi1 1.3961, const 1.3600, pool 1.3600, with arm7's transport-bug label), not "arms 1/10". Line 58: write "gain=pi1 is unmeasured on MSE" (lamavg=pi1 is in every v2 MSE arm, line 76).
3. (soft) Line 97: state how 0.9–1.4× was obtained. From v2 jvp's step fractions at 8.88F it is 0.82 / 1.36 / 0.86, so 0.8–1.4×.
4. (soft) Line 161: replace "(P1 has none in its decision)". The comparator is bounded by the carried order-24 estimate of ρ. Add KG3's clause: no error bound against R at edge points; order 24 only, with no 24→32 check for the v2 cap.

R-H0b: PARTLY_MEASURED
ROW: FAIL
