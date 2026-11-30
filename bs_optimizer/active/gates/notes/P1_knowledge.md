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


---
## P1 rev 9 header / rev 9.1 CHANGES: knowledge admin k5 (calibrated on PC1–PC12, 2026-11-29), full row, R-H0p first on the whole contract
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/` file, md5 e28c0d891de6ac5ef9a8653f52743561.
Method: one sub-auditor (KNOWLEDGE AUDITOR, briefed with BEST_STEP in full and no other admins' views) drafted the audit below (`$SCRATCH/hn_logs/held/knowledge_admin5/drafts/P1_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 24 (η < 0 counted as "left R": for analytic outputs the series in τ converges on the disc |τ| < ρ(u), so η < 0 with |η| < ρ is inside R; finding stands); line 49 (0.999·ρ̂₃₂); dbg_oh1_v2a/v2.log:7–10 (carried/fresh ratios 0.52–1.61 in the lines I read; the quoted 0.4–2.6 is not the log's range). Owner answers received after the draft: the 0.999 guard is allowed, so the draft's OWNER QUESTION on it is **answered and withdrawn**; a divergence with every step inside R is a software bug, so the contract's (ii-c) reading "a contradiction with the theory" must become "a software bug, found before anything else runs". Neither answer clears any FAIL below.

# P1 knowledge audit (draft) — knowledge admin k5 sub-auditor, 2026-11-29

**Contract audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 e28c0d891de6ac5ef9a8653f52743561, 156 lines.
**Revision:** the header (line 1) says "rev 9"; the CHANGES section has a "Rev 9.1 (2026-11-29, before audit)" entry (lines 151–156) whose five changes are all in the body (E10 cited at lines 10, 20, 29; classes (i)/(ii-a..c) at 23–28; N1/N2 at 75–77; self-check at 89–97; ρ̂₃₂-relative wording at 62). So the text is rev 9.1 with a stale header. I audited the text as it stands. Fix 1 below: update the header.
**Read in full:** BEST_STEP.md (199 lines), AUDIT_RUBRIC.md, CHARTER §1–§5 and both appendices, WORKER_GUIDE §4, SWARM_SETUP §2b, knowledge_admin5/RULINGS.md, knowledge/SUMMARY.md, soap/adam/muon FACTS.md, ESTIMATORS E7–E10, ACCOUNTS (3) and (7). I also grepped RUNS.md and read the logs cited below. I did not read audit_calibration/, other admins' notes or gates/notes.

## RULINGS (verbatim from knowledge_admin5/RULINGS.md, with BEST_STEP line numbers; whether P1 obeys each one)
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
  - **Partly.** The cap is the edge (lines 10, 50: "no other cap exists"). Two problems:
    - the step is capped at a *fraction* 0.999 of an *estimate* (line 49), which needs an OWNER QUESTION (below);
    - a negative η is not capped at all (see R-H0p, P3).
- **L19:** "The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar"."
  - **Obeys in intent.** The 0.999 is offered as the numerical form of the limit. It is a design choice that uses a fraction, so OWNER QUESTION.
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
  - **Obeys.** φ_k is labelled "[truncation: order k a parameter]" (line 48) and "stand-in" (line 26), and is never called a result.
  - The 0.999 fraction: as under L9.
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees ..."
  - **Partly.** The step is correctly called a stand-in for J̄ (line 26).
  - But "loss lost" (line 60), the quantity the decision rests on, is the *batch* loss at alternative points, not the expected full-data loss J̄. It is not labelled a stand-in (R-H2).
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
  - **Obeys** for the right-hand side: g_B is computed at θ_t, so it is in range(G_B), and the E9 check is logged (line 45).
- **L23:** "Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ... No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data."
  - **Partly.** No distributional model and no per-mode weights are used.
  - The metric for "loss lost" is the batch loss, not "the expected loss on all the data" (see L13).
  - R is target-free and is taken as known, but P1 computes ρ̂ on the 32-sequence batch only (line 49: "on B_t"). That is a batch-only estimate. It is not labelled as one, and it can only overstate the radius on all the data (R-H2).
- **L24:** "Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". ... That is a limit of computation, not of the theory."
  - **Break risk.** Class (ii-c) (line 28) lets a blow-up of a *stand-in* step sequence be read as "contradicts the theory" once "no stand-in or numeric cause [is] found". It also rests on "inside R" decided by estimates. See R-H0p.
- **§8 L186:** "Whether a step with $\max_ur_u=1$ is in $R$ when an output singularity on the unit circle is a branch point or an essential singularity."
  - **Not respected in the classification.** Binding steps sit at 0.999ρ̂₃₂, at the estimated edge. ACCOUNTS (7) requires "undetermined at K = 24/32" there. P1 classifies them as "inside both" (line 25).
- **§8 L191:** "Anything about more than one step or about the final loss."
  - **Partly broken.** A "blow-up of the loss" over a run (line 23) is a multi-step event. P1 routes it to (ii-c), "contradicts the theory" (line 28). E10 item 5 [exact] covers only the finiteness of the loss after a step in R, and the decrease of J̄ only for the step that minimises J̄ on R.
  - The held-out predictions (line 113) are labelled proposer predictions, not theory: obeys.
- Not touched: L11–12 ((U) and ties; P1 uses no d*), L14, L15, L20, §8 L183–185, L187–190.

## Items

### R-H0p (premise check, whole contract) — **FAIL**
What each option and reading rule claims, in BEST_STEP terms, and whether the theory allows it:

**P1. Decision options (lines 15–17): fresh root test at K = 32/24/12 every step, or every n = 5/10 steps with the order-1 carry.**
- Claim: these are ways to compute the estimate of ρ(u), the edge of R along u. The cap is not an option.
- Theory: allowed. E10 "What remains open" lists "the precision of the estimate of ρ(u) that the step needs" and its cost. Owner "the cap is the edge of R" is obeyed. No bar: SOAP is "a side-by-side reference, not a bar" (lines 64, 96, 113). Older work is cited as context only (77, 142). OH1 hold: no OH1 code (132).
- Note: the owner already decided "P1 allowed under the OH1 hold" (CHARTER appendix line 153; STATUS.json owner_decisions/0). The contract says "Whether the owner's OH1 hold covers it is the owner's call" (line 11) and does not cite that decision. This is a Lookups gap, not a FAIL.

**P2. Reference and the measure of each method's value (lines 18, 60–62).**
- Claim: a method's value is "its batch-loss difference from the fresh-ρ̂₃₂ step", "relative to the order-32 estimate, not relative to R".
- Theory: E10 item 2 needs "an estimate of ρ(u) with its error (charter §2, R-H2a)". The contract states that "no error bound against R exists" (line 62). So the reference has no stated error, and the decision ("the method and precision of R the design needs", line 14) cannot be read at ±20% against the theory's cap.
- Measurement points with ρ̃ > ρ̂₃₂ lie past the estimate (line 61). They enter the average "loss lost" (line 60) that drives the choice. A method that overshoots can then score a *negative* loss lost, i.e. be credited for stepping past the cap. No rule excludes this.
- **FAIL:** the reading rule would credit steps past the estimated edge. That contradicts the owner decision "the cap is the edge of R" as applied to the decision. It would also take an estimator's error as a gain.

**P3. Sign rule (lines 22, 24).**
- Line 22 says "η ∈ [0, ρ̂(u)), equivalently |η|·|u| below the radius". Line 24 classifies "η < 0" as "(i) A step left R".
- Theory: BEST_STEP Theorem 1.1. d ∈ R iff the radius of Σ_k τ^k P_k(d) is > 1. For d = ηu that radius is ρ(u)/|η| (Theorem 3.1, homogeneity). So a step with η < 0 and |η| < ρ(u) is **inside** R. "η < 0 = left R" misstates the theory.
- Conversely, the step rule η_t = min(η*_k, 0.999ρ̂₃₂) (line 49) does not bound |η| for η*_k < 0. A large negative η*₂ is taken uncapped and can leave R.
- **FAIL:** this misstates what the theory says, and the cap does not act in the −u direction.

**P4. Classification (lines 23–29) against E10 item 5.**
- (i) and (ii-a)/(ii-b) follow E10.
- E10's (ii-c) is "every step in R, **each chosen by the theory's own objective on R**". P1's (ii-c) is "a blow-up with every step inside R and no stand-in or numeric cause found" (line 28). Every step of this run is a stand-in by its own account (line 26: φ_k on one batch, batch GN by CG(64)). So E10's (ii-c) cannot occur here. P1's (ii-c) would call a stand-in failure that has no identified mechanism a theory contradiction.
- "Inside R" in (ii) is decided by "inside both estimates" (line 25). ACCOUNTS (7) and KG3 say the order-32 region can reach past R at edge points: "+1.1% to +12.5% ... no error bound against R"; KG3 cites "up to about 3–10% in step size". Binding steps sit at 0.999ρ̂₃₂, exactly where this applies. An estimate that overstated ρ(u) cannot be detected from ρ̂₂₄ and ρ̂₃₂ alone. So class (i)-by-R-estimate is undetectable, and those events fall into (ii).
- **FAIL:** an estimate is taken for R in the theory check. A multi-step stand-in blow-up is presented as possible evidence against the theory (§8 L191). Required: the (ii-c) wording follows E10. Any event at a binding step is "(i) or (ii) undetermined at K = 24/32" (ACCOUNTS (7)) unless R at that step is computed more precisely (for example 1/m̂ from `bench/srcR.py`, H1 §3, at the event only).

**P5. Self-consistency spread (lines 62, 63, 95).** "The 24→32 difference is reported as a spread, never as an error bound." Allowed (ACCOUNTS (7)). PASS on this point.

**P6. Reference optimizer.** SOAP is a "side-by-side reference, not a bar" (line 96). Allowed. Its rerun is an R-H0b issue (below).

**P7. Estimates named.** "ρ̂₂₄, ρ̂₃₂ and ρ̃ are named estimates, never R" (line 94). This is violated in substance by line 28 (P4) and line 87 ("a check of the theory's guarantee inside R").

**OWNER QUESTION:**
- **Ruling:** BEST_STEP L9 "There is no ball, damping, radius, fraction or trust level"; L19 "we can just take the limit or the supremum"; L21 "No damping value, radius or fraction as an input".
- **Design choice:** the step is η_t = min(η*_k, **0.999** ρ̂₃₂(u)) (line 49), "the solver's numerical margin, as in `a1s1b_red.py`" (line 50). In `a1s1b_red.py` (md5 974d947d…, lines 48–50, 189–200) the margin is a 1e-3 rescale that is *re-checked* up to 3 times. That code notes "a rescale aimed at m = 0.999 lands at m = 0.98–0.997 (the root test's homogeneity is approximate)", and it counts m ≥ 0.97 as on the edge. P1 neither re-checks nor applies a band.
- **What depends on it:** every binding step (predicted 0.6 of steps, line 101), the bind flag (η*_k ≥ ρ̂₃₂, line 52), the inside flag (line 22), and through P4 the whole (i)/(ii) classification. Is a fixed fraction of the estimated edge acceptable as the design's numerical form of "the limit", and should it be re-checked at the taken step d = ηu, as the solver does?

### R-H0 (Decision, Needed?, Lookups present) — **PASS**
- Decision: line 13, "## Decision (R-H00)". It has the next decision (14), precision (31–34), effort "small to medium" with a reason (35) and a stop condition (36–40).
- Needed?: line 66, "## Needed? (R-H0)". It has R-H0a (67), R-H0b (74), R-H0c (82) and "So the task is" (87).
- Lookups: line 134, "## Lookups". It has theory (135), facts used/produced (136–141), tried before (142), what is different (143) and movement history (144).
- Accuracy problems in these blocks are scored under R-H0b, R-H11, R-H12 and R-H14.

### R-H0b (already measured?) — **FAIL** (finding: PARTLY_MEASURED)

**Search done:**
- knowledge/RUNS.md: grep for bind/cap/carr/fresh/ρ̂/beyond/t4/OH1 v2/edge=.
- `dbg_oh1_v2a/v2.log` and `held/oh1/v3/dbg/t2.log`, `t4.log`.
- `held/P1/` (rev-8 code tests: `test_repro_cpu*/p1chk.log`, `test_klen/*.log`; MSE, 20 steps, no per-step ρ̂ against η).
- `bso_OH1_v2_mse_s{5,6,7}/`, `bso_gap/mse.log`, `held/` for `loss=mse`.

**"Not measured" claims (line 81): true.** No log records a fresh root test along −G_B⁺g_B on MSE, an MSE carry error, or the loss sensitivity to the R estimate. The `held/P1/` tests log held/flops/η/R for the rev-8 jvp arm only (`test_klen/pchk_v2.log:2`, "BITWISE EQUAL"), with no fresh-vs-η comparison.

**Cited numbers checked:**
- Line 76, v2 beyond=real: "Ends 10.1750 / 12.2223 / 3.9863; steps past the estimate on 90 / 577 / 127 of 600". **Correct** (`active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md:30`). The semantics are confirmed in code: `bench/oh1.py:72` "when c eta* > R, take the best REAL batch loss among 5 points from R to c eta*".
- Line 77, t4: "line 33 ... edge=none, end/floor 1.7589, 100 steps". **Correct** (`held/oh1/v3/dbg/t4.log:33`, md5 0ace364d961cc0927d403f792df8fe12, "capped 0/100"). The dbg lines print "R inf", so "no ρ̂ per step" is true.
- Line 78, "jvp 328 / 217 / 100 of 600". **Correct** (merged file :29).
- Line 78, "On CE the carry was 0.4–2.6× off the fresh estimate (v2 debug)". **Wrong against the log.** `dbg_oh1_v2a/v2.log` (md5 88b7248a536328a453e150bbe540cada) has 30 CHK lines, each "R used ... (carried 8 steps) | fresh R24 ...". They give a carried ÷ fresh ratio of **0.35–2.83**, median 1.23, with 73% in [0.5, 2]. The 0.4–2.6 was copied from the merged file's line 5, which does not match its own log.
  - Also not cited: `held/oh1/v3/dbg/t2.log` (md5 c8eb40e30a5507df66e3b3487674be23; RUNS.md:149) gives carried ÷ fresh R24 **1.91–7.01** (CE, 60 steps, CPU; partly a bug per `held/oh1/v3/PLAN.md:3`).
- Line 79, F15: "fine runs m 0.837–171, failing 157–484, rates 0.02–0.05". The numbers are **correct** (soap/FACTS.md:363–366, median m_B steps 20–100). The **label is missing.** F15 says "values in the hundreds are orders of magnitude, not numbers" and "not validated at the radii here" (FACTS.md:357), and "each pair is one seed: preliminary".
- Line 80, F8: "rate 0.01, one draw ... ×18–20 against ×5–7 at k = 150". The numbers are not in F8's fact text. They are in `bso_gap/mse.log` (md5 abab2f6b9894fa7f635f371f9ecd081d) lines 41–50: "free" ×18.40–20.63 against "best in R" ×4.65–7.11, for gn_it64–250 and pcg_it8–64. **Label wrong:** "capped" in F8 is the *linearised* estimate of R (`rate(u)`; FACTS.md:150, 165 "inside the estimated R"), not R and not the root test. "Uncapped" points may lie outside R (E10 item 4: a fact about a stand-in). As written ("uncapped one-step gains several times the capped ones"), the line reads as evidence about the cap.
- Line 63 and Lookups line 140, "24→32 change at solver points was +1.1% to +12.5% (measured)", F18–F20. **Correct** range (ACCOUNTS (7); KG3, FACTS.md:502). **Missing label:** CE, seed 5, θ_150 (and F20 θ_500), preliminary. P1 is on MSE, so this is not P1's error.
- Line 137, F1c "SOAP MSE 0.015, preliminary". **Correct** (FACTS.md:230, 239).

**Re-measurement without a stated reason (FAIL):**
- Line 64: "Published SOAP at MSE 0.015 (F1c) is run alongside as each seed's reference". F1c already holds these three runs, seeds 5/6/7 from the same initial weights, with held-out curves every 10 steps (`bso_A1_sweep0b/mse_s{5,6,7}.json`, field `hl`, 512 held-out sequences; F14 provenance FACTS.md:336–338). OH1 v2 reproduced them to 4 decimals (FACTS.md:256).
- R-H0b: "the task cites the fact and does not re-measure it", unless it states "which label it changes ... and why". P1 states no reason. Its held-out set (256 sequences, line 55) differs from F1c's 512, which is the only apparent cause.
- Fix: evaluate the design on F1c's held-out set and cite F1c, or state the label change.

**Measured relatives not cited** (each bears on a prediction or an option):
- `dbg_oh1_v2a/v2.log` R12/R24 **0.987–1.140** (30 CHK lines) and `t2.log` **0.965–1.136** (12 lines). These are measured order-12 against order-24 spreads (CE, debug, one seed). They bear on the K = 12 option and the "ρ̂₁₂, 8%" prediction (line 106).
- v2 MSE line k=2 arm: cap hits **198 / 87 / 92 of 600** against the carried estimate (merged file :31). This is the order-2 relative of arm k = 2.
- F20 corner d (−G_D⁺g_D, CE, 1024 sequences): line optimum on the region's edge at both states, s_A **0.0732 / 0.0745** (FACTS.md:465–466). This is the closest measured relative of the k = 1 bind question: the full GN step sits about 13× past ρ̂₃₂ there.
- F8 MSE `rate(u)` of the GN/PCG directions: **4.2–389** at k = 50 (mse.log:9–24), **6.8–10.9** at k = 150 (:41–50), **0.22** at k = 500 for gn_it8 (:90). These are linearised estimates. They bear on the phase-split prediction (line 101).
- RUNS.md:376: η < 0 at some steps of every OH1-r3 step-1 arm (min −0.0044, CE). This bears on line 112.

### R-H0b+ (design estimates against measured facts) — **FAIL**
1. **Batch-only ρ̂ against F15's set dependence.** P1 computes ρ̂₃₂ on the 32-sequence batch (line 49), and its only stated spread is 24→32, +1.1–12.5% (line 63). F15 measured m_P/m_B, from a set 4× larger than the batch, with medians **0.918, 0.650, 1.720, 0.458** (FACTS.md:369) on MSE SOAP steps. That is a factor 0.46–1.72, far beyond the stated spread.
   - Theory: R is defined on all outputs at all n points (BEST_STEP §2–§3). The radius over a subset of points is ≥ the radius over all of them, so a batch-only ρ̂ can overstate ρ(u) on the data.
   - The contract does not compare against F15 or label "batch-only" (rubric R-H2 lists batch-only among the estimates to label).
2. **Carry estimate.** The prediction is ρ̃(10)/ρ̂₃₂ in 0.5–2 at 80% of refreshes, median 1.1 (line 104). The nearest measured relative gives 0.35–2.83, 73% in [0.5, 2], median 1.23 (v2.log, carry 8 steps, CE). The contract does not compare them, and t2.log (1.91–7.01) is not cited.
3. **CG(64) direction.** Logged, but not compared with the measured residuals. F8's MSE log gives the CG relative residual at 64 iterations as **1.5 (k=50), 0.27 (k=150), 0.35 (k=300), 0.24 (k=500)** (`bso_gap/mse.log` lines 4, 30, 56, 82; on 1024 sequences, not the batch). So "G_B⁺ applied by CG, 64 iterations" (line 44) may be far from G_B⁺g_B early on MSE. The contract states no expected residual.
4. **Inside check at the unit direction.** ρ̂ is evaluated along u, and the step is then rescaled to η. `a1s1b_red.py:48` and ACCOUNTS (7) ("It shifts under the radial rescale") record that the root test is only approximately homogeneous: a rescale aimed at m = 0.999 lands at m = 0.98–0.997. No re-check at d = ηu is planned.
- Required: the smoke (line 129) prints, at its 20 steps, ρ̂₂₄/ρ̂₃₂ on B_t **and** on a ≥4× pool at the same u, ρ̂ re-evaluated at the taken step ηu, the carry ratio and the CG residual. These are compared, as numbers, with F15 (0.46–1.72), v2.log (0.35–2.83) and F8 (0.24–1.5), and with the contract's predictions. A mismatch stops the task (SWARM_SETUP §2b, R-H7).

### R-H2 (estimate stated as the quantity; includes R-H2a's error-against-need, per the brief) — **FAIL**
1. **Line 28:** "(ii-c) neither: a blow-up with every step inside R". Membership is decided by "inside both estimates" (line 25). The estimate is stated as R at the one place it decides a theory verdict.
2. **Line 87:** "plus a check of the theory's guarantee inside R". The run checks only against ρ̂₂₄/ρ̂₃₂, batch-only, at binding steps within their own spread of the edge.
3. **Line 24:** "η < 0" is called "A step left R". This puts a sign convention in place of membership in R (R-H0p, P3).
4. **Estimators without their error against the needed precision (R-H2a):**
   - **Bind frequency "to about ±0.1"** (line 33). The estimator is the fraction with η*_k ≥ ρ̂₃₂. It has no error against ρ(u): steps within the 1.1–12.5% spread, or within the F15 batch/pool factor, of the edge can flip. That share is not estimated.
   - **Loss lost "to about ±20% of the step's decrease"** (line 32). The reference ρ̂₃₂ has "no error bound against R" (line 62), so no error against the ±20% can be stated. The metric is the batch loss, a stand-in for J̄ (BEST_STEP Theorem 10; §7). It is not labelled as one, and the held-out loss is not evaluated at the alternative points (lines 55, 59).
   - **"Classification exact: every event counted"** (line 34). This is not reachable with estimates alone at binding steps (ACCOUNTS (7): "undetermined at K = 24/32").
   - E10 item 2 itself requires "an estimate of ρ(u) with its error".
5. **Line 49:** ρ̂₃₂ "the fresh root test on B_t" is not labelled "batch-only".
6. **Line 80, F8:** "capped" means the linearised estimate of R (R-H0b).

### R-H11 (seeds and states labels; preliminary claims kept out of explanations) — **FAIL**
- Unlabelled single-seed or single-state citations:
  - F8 (line 80; FACTS.md:9, one seed, one draw per state; "one draw" is given, "preliminary" is not);
  - F15 (line 79; "each pair is one seed: preliminary", FACTS.md:357);
  - F18–F20 (Lookups line 140; "1 seed (5), 1 state", FACTS.md:412, 431, 453) and their CE-only spread, carried into the MSE "Region wording on every number" (line 63);
  - OH1 v2 (line 76/139; "One run per seed, preliminary", merged file :3, given only as "ungated");
  - the v2 debug carry (line 78; a debug run, one seed, 100 steps).
- Explanations: line 72's account of why a step inside R can raise the batch loss is a theory argument, not a fact-based explanation. It checks: φ_k(η) ≤ φ_k(0) = L(0) at the minimiser gives L(η) − L(0) ≤ L(η) − φ_k(η). No preliminary fact is used as an explanation. Facts produced: "3 seeds, MSE preliminary" (line 141) is correct.

### R-H12 (every number entered has a log path and the md5 of every script it depends on) — **FAIL**
- Line 78, "0.4–2.6× (v2 debug)": no log path and no md5. The log is `dbg_oh1_v2a/v2.log`, 88b7248a…, from an older oh1.py whose md5 is not recorded in the contract, and the number does not match it.
- Line 80, F8 "×18–20 against ×5–7": a log path is given; the md5s of `bso_gap/mse.log` and of `stepgap.py` (8d397113…, FACTS.md:144) are not.
- Line 77, t4: a path and line are given; the md5 of the oh1.py that produced it is not.
- Lines 76/78, OH1 v2: given through the merged file, which records `oh1.py` 79edf874… and `run_oh1.sh` e5453687…. Traceable: PASS for these.
- **Facts this task will produce** (line 141; output line 35): no output directory, no provenance plan, and no list of the script md5s to record (the new ~150-line script, `a1s1b_red.py` 974d947d…, `series.py` 3ee90f93…, `stepgap.py` 8d397113…, `rootR.py` 2b5086e0…, `yardstick_seq.py`, `soap.py`, `bso.py`). Gate v5 and RUNS.md need these for the row.

### R-H14 (movement history in STATUS.json) — **PASS**
- STATUS.json has no `directions` entry for P1. The only P1 text is `owner_decisions/0`: "P1 allowed under the OH1 hold (fixed gain, scale only); node still needs owner yes".
- P1 has never moved between directories. Revs 1–8 stayed in `held/active_admin/proposals/`, and rev 8 is kept as `P1_rev8_withdrawn.md`.
- Line 144 ("new decision under A1/design; no move. Stuck loop: no.") is true. Rev 9 is new content after an owner decision, so not a loop.

### R-S1 (vocabulary) — **PASS**
"Gauss–Newton" is used for G (line 43). "Curvature" is absent. "Mode" is not used for weight-basis directions (grep: no hits).

### R-S2 (no overstatement) — **FAIL (soft)**
- Line 87, "a check of the theory's guarantee inside R": overstated (R-H2 item 2).
- Line 112, "P(any class-(i) event ...) = 0 by construction, since the step is capped at the fresh estimate". This contradicts line 24, where η < 0 is class (i), and line 112's own P(η*_k < 0) = 40%. It also ignores steps past ρ̂₂₄ when ρ̂₂₄ < ρ̂₃₂ (line 24 uses min(ρ̂₂₄, ρ̂₃₂)).
- Line 10, "Whether it binds is computed": correct as E10 states it. In this run it is computed against an estimate with no stated error (R-H2).

## Off-row (brief)
- **k = 1 scale is identically 1.** For u a CG iterate on G_B u = −g_B from 0, CG gives g_B·u = −uᵀG_B u. So O4's η*₁ = −g_B·u/(uᵀG_B u) = 1 at every step, up to rounding (line 47).
  - Arm k = 1 is therefore η_t = min(1, 0.999ρ̂₃₂(u)), and its bind flag is just ρ̂₃₂(u) ≤ 1.
  - The predictions "P(η*_k < 0 at ≥ 1 step per run) = 40%" and "k = 2 within ±0.1 of k = 1" should be re-derived on this basis. P(η*₁ < 0) ≈ 0.
- **Root-test cost.** series_flops(K) = (2K+1)·0.917F + (K+1)(K+2)/2·0.083F (`held/oh1/v3/PLAN.md:19`; 49 and 325 at K = 24). At K = 32 that is 65·0.917 + 561·0.083 ≈ 106F, not "about 100F (scaled ...)" (line 119). The difference is small, but the scaling is quadratic, not linear. Order 12 is ≈ 31F, which matters for the per-flop choice.
- **Wall time.** At t4's measured throughput (1.27e11 flops in 4.0 s per 100 steps, `t4.log:33`), 310F/step = 4.7e10 flops is about 1.5 s/step, about 15 min per run. At v2 debug's throughput (2.43e11 in 14.5 s, `v2.log:12`) it is about 2.8 s/step. Both are well above "about 0.5 s per step ... 5 min per run" (line 125). With 6 runs on 4 lanes (2 rounds), the 60-min timeout (line 130) is tight at the v2 rate.
- **Owner decision not cited.** CHARTER appendix line 153 ("Allow P1") already answers the hold question of lines 11 and 132 for a gain-free scale run. Cite it, or say why rev 9 needs a new answer.

OWNER QUESTION (above): the 0.999 fraction of the estimated edge, and whether it is re-checked at the taken step.

VERDICT: BLOCK
Required fixes (minimal):
1. Header: change "rev 9" to "rev 9.1" (line 1).
2. Sign rule (lines 22, 24, 49):
   - membership is |η| < ρ̂(u), not η ≥ 0 (BEST_STEP Theorems 1.1, 3.1);
   - cap |η| (η_t = sign(η*)·min(|η*|, cap));
   - drop "η < 0 = left R".
3. Classification (lines 25, 28, 87): word (ii-c) as E10 item 5 does ("each chosen by the theory's own objective on R"; unreachable for this stand-in run). Any event at a binding step (within the ρ̂ spread of the edge) is "(i) or (ii) undetermined at K = 24/32" (ACCOUNTS (7)), unless R is computed more precisely at that event. Replace "check of the theory's guarantee inside R" with "inside the root-test estimate".
4. Loss-lost rule (lines 32, 60–62):
   - say how points past ρ̂₃₂ enter, so that no method is credited for stepping past the estimated edge;
   - label the batch loss as a stand-in for J̄, or also evaluate the held-out loss at the alternative points;
   - state each estimator's error against the ±20% / ±0.1 needs, or give the method (for example 1/m̂ via `srcR.py` at a subsample of binding steps) that supplies it.
5. Knowledge (lines 64, 76–80, 137–140):
   - correct the carry range to the log (0.35–2.83, `dbg_oh1_v2a/v2.log` md5 88b7248a…) and cite t2.log (1.91–7.01);
   - label F8's "capped" as the linearised estimate and give the log md5;
   - add the F15 "orders of magnitude, not validated" and preliminary labels, and the CE/one-seed/preliminary labels on F18–F20 and OH1 v2;
   - cite the uncited relatives (R12/R24 0.965–1.140; v2 line k=2 cap hits 198/87/92; F20 corner d at the edge; F8 MSE rate(u));
   - cite F1c's held-out curves instead of rerunning SOAP, or state the label the rerun changes.
6. Batch-only R and smoke checks (lines 49, 129):
   - label ρ̂ "batch-only" and compare it with F15's m_P/m_B (0.46–1.72);
   - have the smoke print the batch and ≥4×-pool ρ̂ at the same u, ρ̂ re-checked at ηu, the carry ratio and the CG residual, against F15, v2.log, F8 and the predictions;
   - list the output directory and the md5 of every script to record (R-H12).

R-H0b: PARTLY_MEASURED
ROW: FAIL


---
## P1 rev 10: knowledge admin k5, round 4, R-H0p on the whole contract, then earlier findings, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 b2cd54c2722473fa18b04c320c8166a6.
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r4.md`) drafted the audit below (`drafts/r4/P1_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 63 (class (iii) "with every step inside the estimates" put in E10's inside-R class: confirmed); line 74 ("batch-only: it can only overstate the full-data radius": true of the exact radius, which has fewer sources on a batch, but not shown for the root-test estimate: R-H2 confirmed).

# P1 knowledge audit, round 4 (draft), knowledge admin k5 sub-auditor, 2026-11-29

**Contract:** `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 b2cd54c2722473fa18b04c320c8166a6 (checked, matches), 192 lines. Header line 1 reads "rev 10", and CHANGES (lines 170–192) has one "Rev 10" entry. The header and the text agree.
**Read in full:** BEST_STEP.md (199 lines), AUDIT_RUBRIC.md, CHARTER §1, §2, §4, §5 and both appendices, WORKER_GUIDE §4, SWARM_SETUP §2b, knowledge_admin5/RULINGS.md, knowledge/SUMMARY.md, soap/adam/muon FACTS.md (F1c, F8, F15, F20 and KG3 in full), RUNS.md "Flags" and "Divergences classified" in full plus greps, ESTIMATORS E7–E10, ACCOUNTS (7), DESIGN O4/O5.
**Prior view:** only the last k5 section of `active/gates/notes/P1_knowledge.md`. No other notes were read.
**Logs opened:** `dbg_oh1_v2a/v2.log`, `held/oh1/v3/dbg/t2.log`, `t4.log`, `bso_gap/mse.log` (all md5s re-checked, all match the contract), `bso_OH1_v2_mse_s{5,6,7}/mse_s*_a1.json` (diag), and `bso_A1_sweep0b/` (listing).

## RULINGS (verbatim from BEST_STEP.md with line numbers; whether P1 rev 10 obeys each)
- **L9:** "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
  - **Obeys.** The step is η_t = min(η*_k, 0.999 ρ̂₃₂,batch(u)) (line 72). The 0.999 is the owner-allowed numerical guard (CHARTER appendix "Owner answers": "a labelled numerical guard on the estimate (never part of the theory's step; no result read from it)"). It is labelled as such (lines 9, 12).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees ..."
  - **Obeys.** The step is named a stand-in, "the order-1 batch Gauss–Newton line step" (lines 14, 28), and it is never called d_B.
- **L19:** "The only cap is the edge of the region of convergence: "there should be no ball or anything similar"."
  - **Obeys.** The cap is not offered as an option (line 115).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
  - **Obeys.** φ₂ and η̃₂ are model quantities (line 48, "[truncation: R dropped; model quantity]"), and K = 12/24/32 are estimate orders, not results.
  - The guard is handled as under L9.
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
  - **Obeys** for the solve. g_B is computed at θ_t, so it is in range(G_B), and the E9 check is logged (line 67).
- **L23:** "The step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. ... No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data."
  - **Obeys.** The score uses the held-out loss on F1c's 512 sequences, labelled a stand-in for the loss on all the data (line 13). The step uses the batch only. No distributional model and no per-mode weight are used.
- **L24:** "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"."
  - **Obeys.** Class (ii) is a bug and class (iii) is a design finding, so no run outcome is read as evidence about the theory (lines 62–63).
- **L40 (§3, the definition of R):** "$R=\{d:$ for every $\tau\in[0,1]$, $\sum_kP_k(\tau d)$ converges and equals $\hat Y(\theta+\tau d)\}$ ... $R$ involves the inputs and weights, not the targets."
  - **Partly.** Membership "|η| < ρ(u), whatever the sign of η" (line 15) is right in the project's open-R setting (L67).
  - Line 36 says "It is target-free, as R is". But L40 also says R "involves the inputs", and the reference's 256 held-out inputs are not the training inputs and do not contain B_t (see R-H2).
- **§8 L186:** "Whether a step with $\max_ur_u=1$ is in $R$ when an output singularity on the unit circle is a branch point or an essential singularity."
  - **Obeys.** Edge steps are "unclassified as to R" (lines 17, 60–61).
- **§8 L191:** "Anything about more than one step or about the final loss."
  - **Obeys.** Multi-step rises are findings to explain (line 63). Held-out and end-loss readings are not called theory (line 136).
- Not touched: L11–12 (no d* is used), L14, L15, L20 (no CE theory claim; CE facts are cited as context only), §8 L183–185, L187–190 (no χ_k, gain or CE per-mode form).

## 1. R-H0p on the whole contract
What each option and reading rule claims, in BEST_STEP terms, and whether the theory allows it:
- **R and its edge.**
  - Claim: the cap is the edge of R, and the options are methods of estimating ρ(u) along one u (lines 31–34, 115).
  - Allowed: this is E10's open item 2 ("the precision of the estimate of ρ(u) that the step needs").
  - Membership: "|η| < ρ(u), whatever the sign" (line 15) is allowed.
- **The best step and the batch best step.**
  - Claim: the run's step is a named stand-in (line 28), and Theorem 10 is quoted as an expectation (line 16).
  - Allowed.
- **Φ_k.**
  - φ₂ is minimised on [0, 0.999ρ̂₃₂). The unconstrained η̃₂ is labelled "[truncation: R dropped; model quantity]" (line 48). Allowed.
  - η*₁ = 1 holds for any CG iterate from 0 by the Galerkin property (line 70). It checks: g_B·u = −uᵀG_Bu, so O4's −g_B·u/(uᵀG_Bu) = 1.
  - Line 89, "O5 [exact; squared error] gives the order-k scale on [0, ρ(u))", is loose. O5 is exact for the limit k→∞; the order-2 minimiser is a truncation. This is soft (R-S2).
- **χ_k and the gain.** N/A. Rev 10 has no gain, memory or transport (line 23). No Theorem 12 or CE per-mode claim is made (§8 L189 is not touched).
- **Reference optimizers.** SOAP is cited from F1c side by side and not as a bar (line 81). Allowed.
- **Errors of estimates.**
  - "The 24→32 change ... a self-consistency spread, not an error bound" (line 82). Allowed (owner answer).
  - The pool reference is "itself an estimate with no bound against R" (line 36). Allowed as a label.
  - But its justification is wrong (see R-H0b+ 1 and R-H2 1).
- **Divergence classification** (E10 item 5 needs, per step, the scale plus ρ̂ with its order, or an inside check).
  - Logged per step: η*_k, ρ̂₂₄ and ρ̂₃₂ on the batch, and the bind flag (line 74); η_t follows from line 72. That is enough to class every step "left the estimate" or "unclassified".
  - (ii) is right: "A non-finite loss after a finite real step is a software or arithmetic bug" (line 62), by E10's [exact] part and H1 §3.2.
  - **FAIL (a), class (iii).** Line 63: "The loss rising over many steps ..., with every step inside the estimates, is **a fault of the design's steps**".
    - E10's class (iii) is "the loss rising over many steps **with every step inside R**".
    - E10 (i) and the owner ruling (CHARTER appendix, "Divergence inside R is a software bug"): "A step that may have left R (R known only by estimate, with no error bound) is classified 'left R or unclassified', never 'inside'", and the cause of (i) includes "a cap that overstated ρ(u)".
    - P1 itself says no step can be certified inside R (line 60). So every rise window in this run is "(i) unclassified, or (iii)", and attributing it to "the design's steps" puts the estimate in place of R in the class condition.
  - **FAIL (b), the one-step identity.** Line 64: "any rise of the batch loss **equals** a positive truncation gap L_B(η_t) − φ_k(η_t)". Line 91 also says "equals".
    - E10 item 5 (iii), corrected by t6 after t7's check: "implies a truncation gap $\Delta L_B-\phi_k(\eta)\ge\Delta L_B>0$ ... (the gap is at least the rise, not equal to it)".
    - The contract misstates theory/.
- **Owner design decisions.**
  - The cap is the edge of R: obeyed.
  - No bar: obeyed (line 81).
  - Older work redone, not reused: obeyed. Older logs are relatives and context only, and nothing is skipped because of them.
  - OH1 held until P3: no OH1 code, gain or memory (line 23). "Allow P1" is CHARTER line 385, cited correctly as "appendix line 385". STATUS.json owner_decisions/1 now records the OH1 hold condition as met, which does not affect P1.
- **No OWNER QUESTION is needed.** The only fraction in the contract, the 0.999 guard, was answered by the owner.

## 2. Earlier k5 findings on P1 (rev 9.1), re-checked
1. **η < 0 counted as "left R".** **Fixed.** Line 15 gives "d = ηu is in R iff |η| < ρ(u), whatever the sign of η ... η < 0 is not 'left R'". Line 126 says the same, and line 71 sets the domain η ≥ 0.
2. **"Inside both estimates" treated as inside R; no errors against ±0.1/±20%.** **Partly fixed.**
   - (i) now reads "unclassified as to R" (line 61), and the ±0.1/±20% targets are gone: precision is the 3-seed spread of score_m (line 50).
   - But class (iii) still assigns windows "with every step inside the estimates" to the inside-R class (line 63; R-H0p FAIL (a)).
3. **Carry "0.4–2.6" misquoted.** **Fixed.** Line 94 gives 0.35–2.83, median 1.23, 73% in [0.5, 2]. Recomputed from v2.log's 30 CHK lines: 0.348–2.832, median 1.227, 0.733. t2.log, 1.91–7.01, is now cited (recomputed 1.907–7.015).
4. **(ii-c) must read software bug.** **Fixed** (line 62; line 172 removes the theory-contradiction reading).
5. **F15 and F18–F20 preliminary labels.** **Fixed.** F15 is labelled at line 96 ("each pair one seed, preliminary; ... orders of magnitude, not numbers"), F18–F20 at line 82 ("CE, seed 5, θ_150/θ_500, preliminary"), and F20 at line 97 ("1 seed, preliminary").
6. **md5s for the v2 debug and F8 numbers.** **Partly fixed.**
   - The log md5s are given for v2.log 88b7248a…, t2.log c8eb40e3…, t4.log 0ace364d… and mse.log abab2f6b…, all re-checked. stepgap.py 8d397113… is given.
   - The md5 of the oh1.py version that produced v2.log, t2.log and t4.log is neither given nor stated as unrecorded (R-H12).
7. **Batch-only ρ̂ unlabelled.** **Fixed as a label** (lines 72, 74: "batch-only"). But the attached claim "it can only overstate the full-data radius" is a property of the exact radius stated for the estimate (R-H2 1).
8. **The SOAP reference rerun duplicates F1c.** **Fixed.** Line 81: "SOAP is not rerun. F1c holds ... (`bso_A1_sweep0b/mse_s{5,6,7}.json`, field `hl`)". FACTS.md:342 confirms `hl` every 10 steps on 512 held-out sequences.

## 3. The row

### R-H0 (Decision, Needed? and Lookups present): **PASS**
- "## Decision (R-H00)" at line 30: next decision (31), precision (50), effort "small to medium" with a reason (51), stop condition (52–57).
- "## Needed? (R-H0)" at line 85: R-H0a (86), R-H0b (93), R-H0c (108), "So the task is" (112).
- "## Lookups" at line 158: theory (159), facts used and produced (160–161), tried before (162–166), what is different (167), movement history (168).

### R-H0b (already measured?): **FAIL** (finding: PARTLY_MEASURED)
- **Search.**
  - RUNS.md grep (v2a, t2, t4, v3/dbg, η < 0), plus its Flags and Divergences sections in full.
  - `bso_OH1_v2_mse_s*/` logs and jsons: grep "fresh" returns 0 hits in all 18 MSE logs. The diag fields hold carried or fresh order-24 R along OH1's own direction (samp/gn/gnd), not along −G_B⁺g_B.
  - `held/P1/` (rev-8 code tests).
  - `bso_gap/mse.log`.
- **"Not measured" (line 107): true.**
  - No log has a fresh root test along −G_B⁺g_B on MSE, an MSE carry error, or a held-out dependence on the estimate method.
  - The re-measurement states the labels it changes ("CE debug carries → MSE ...; batch-only → batch and pool; batch metric → held-out") and why they can change the answer. PASS on that point.
- **Cited numbers checked:**
  - Carry 0.35–2.83 / median 1.23 / 73%, and t2.log 1.91–7.01: correct (recomputed).
  - R12/R24 0.987–1.140 (v2.log) and 0.965–1.136 (t2.log): correct (recomputed 0.9873–1.1399 and 0.9653–1.1354).
    - Note: RUNS.md:149 gives t2's ρ̂12/ρ̂24 as "1.018–1.136". The log's line 7 has 0.965, so the ledger row is wrong, not the contract (off-row).
  - F15 medians 0.918 / 0.650 / 1.720 / 0.458: correct numbers (FACTS.md:373). Their use is wrong (R-H0b+ 1).
  - F20 corner d s_A 0.0732 / 0.0745, edge: correct (FACTS.md:469–470). 1/0.0732 = 13.7 and 1/0.0745 = 13.4, so "about 13×" is fine.
  - F8 CG(64) residuals 1.5 / 0.27 / 0.35 / 0.24 at mse.log lines 4 / 30 / 56 / 82: correct.
  - **F8 rate(u) "of the GN/PCG directions is 4.2–389 at k = 50, 6.8–10.9 at k = 150, and 0.22 at k = 500 (gn_it8)" (line 99): wrong against the log.**
    - mse.log k = 50 block: gn_it1–250 give 4.2–389, but pcg_it1 is 2.89, so the GN/PCG range is 2.89–389.
    - k = 150 block: gn_it1 0.196, gn_it2 0.247, gn_it4 0.981, gn_it8 2.19, pcg_it1 1.9, pcg_it2 2.94, so the range is 0.196–10.9. "6.8–10.9" is only the subset gn_it64–250 / pcg_it8–64.
    - k = 500: the CG(64) analogue of this run's direction is gn_it64, rate 0.614 (gn_it128 1.03, gn_it250 1.39). The contract cites gn_it8's 0.22 instead.
  - OH1 v2 MSE (line 102):
    - jvp 328 / 217 / 100 and line k = 2 198 / 87 / 92 of 600: correct (merged file :29, :31).
    - beyond=real ends 10.1750 / 12.2223 / 3.9863 and 90 / 577 / 127: correct (:30).
  - t4.log line 33 "finite, 1.7589": the number is right. The log prints it as "end/floor 1.7589" (also RUNS.md:184 "end/floor@100"), so the label "÷ floor" is missing (soft).
  - RUNS.md:376 for η < 0: the line is RUNS.md:379 now ("negative O4 scales η < 0 ... (min −0.0044 ...)"). The content is right; the line number is stale (soft).
  - F1c "SOAP MSE 0.015, preliminary": correct (FACTS.md:243, "Tuned rate 0.015, preliminary").
- **Repeat:** none. SOAP is not rerun (line 81).

### R-H0b+ (design estimates against measured facts and ledger readings): **FAIL**
1. **Pool/batch ρ̂ against F15: the ratio is inverted.**
   - F15 reports m_P/m_B, with m = 1/ρ̂ (FACTS.md:361 "m_B = 1/ρ̂₂₄"). So m_P/m_B = ρ̂_B/ρ̂_P.
   - In the contract's units (pool/batch ρ̂, lines 55, 140), F15's medians are 1/0.918 = 1.09, 1/0.650 = 1.54, 1/1.720 = 0.58 and 1/0.458 = 2.18. So the pool estimate is larger than the batch estimate in 3 of 4 pairs; F15 itself calls this "one sign that the estimator is unreliable this far out" (FACTS.md:373).
   - The contract uses F15 three ways:
     - as support that the pool "reduces the batch-only over-statement" (line 36);
     - as the smoke's tolerance band "F15 (pool/batch 0.46–1.72)" (line 83), which is in the inverse units;
     - beside the proposer's prediction "Pool/batch ρ̂ ratio median 0.7 (0.4–1.1), i.e. the batch overstates" (line 140).
   - That prediction is outside F15's measured medians in ρ̂ terms (0.58–2.18; median of the medians 1.3) on the side it rules out.
2. **Bind frequency against the cited MSE relative.**
   - Proposer: "Bind at k = 1 (ρ̂₃₂,batch(u) ≤ 1): 0.9 (0.7–1.0)" (line 139), based only on F20 (CE).
   - The contract's own MSE relative, OH1 v2 jvp cap hits 328 / 217 / 100 of 600 (line 102), is 0.17–0.55 overall.
   - By phase (diag of `bso_OH1_v2_mse_s{5,6,7}/mse_s*_a1.json`, cumulative `capped`):
     - k ≤ 100: 94 / 93 / 93;
     - 100–300: 108 / 121 / 7;
     - > 300: 126 / 3 / 0.
   - F8 at MSE k = 500 has gn_it64 rate(u) 0.614 and gn_it1–32 0.057–0.42, all < 1, so the linearised edge lies past the unit step there.
   - These are relatives (another direction; a carried or linearised estimate), but the prediction neither compares them nor says why they do not apply. The range 0.7–1.0 lies above them by more than the stated spread. (t6's 0.8 (0.5–0.98) is the theory admin's and is not scored here.)
3. **Carry and CG residual.** The smoke now compares against v2.log 0.35–2.83 and F8 0.24–1.5 (line 83). PASS on these. The proposer's "carry n = 10 overshoot rate about 0.5" is consistent with v2.log's median 1.23 (16 of 30 ratios > 1).
4. **F5, AF2, pi1 χ̂ and pooled χ̂ rows: N/A** (no gain in rev 10). **F18–F20 m values:** cited only as the CE spread context (line 82), correctly.

### R-H2 (no estimate stated as the theory's quantity): **FAIL**
1. **Line 74:** "ρ̂₂₄ and ρ̂₃₂ on the batch (labelled **batch-only**: it can only overstate the full-data radius, BEST_STEP L40)". **Line 36:** "its 8× larger set reduces the batch-only over-statement".
   - "Can only overstate" holds for the exact radius over a subset of the points. It does not hold for a finite-K root-test estimate, and F15 measured both directions (R-H0b+ 1).
   - The 256 held-out inputs are not the training inputs and do not contain B_t. So even for the exact radius, the subset inequality does not order the pool against the batch.
   - So a property of R is stated for the estimate, and the reference's precision claim rests on it.
2. **Line 63, class (iii):** "with every step inside the estimates" stands in for E10's "with every step inside R" (R-H0p FAIL (a)).
3. **Passes:**
   - line 82, region wording at order 32, spread not bound;
   - line 100, F8 "best in R" = the linearised estimate;
   - line 103, beyond=real is a stand-in outside Theorem 5;
   - line 104, t4 unclassified;
   - line 48, η̃₂ "[R dropped]".

### R-H11 (seed and state labels; preliminary claims kept out of explanations): **PASS**
- Labelled preliminary or debug:
  - F8 "rate 0.01, one seed, one draw, preliminary" (98);
  - F15 "each pair one seed, preliminary" (96);
  - F20 "1 seed, preliminary" (97);
  - F18–F20 "CE, seed 5, ..., preliminary" (82);
  - OH1 v2 "one run per seed, preliminary, ungated" (101);
  - v2.log "CE, debug, one seed" (94);
  - t2 "CE, 60 steps, CPU, partly a bug" (94);
  - t4 "debug" (104);
  - F1c "preliminary" (160).
- No preliminary fact is used as an explanation. Line 139 uses F20 for a prediction, not an explanation.
- The planned fact is labelled "3 seeds, MSE preliminary" (161).

### R-H12 (log path and script md5 for every number; planned provenance complete): **FAIL**
- The v2.log, t2.log and t4.log numbers (lines 94, 95, 104) have log paths and log md5s, but **no md5 of the producing script** (the older oh1.py variants). RUNS.md rows 131, 149 and 184 record none either ("no record found" at :149). The contract must give them or state "producing-script md5 not recorded".
- F8 (98): mse.log abab2f6b… and stepgap.py 8d397113… PASS.
- OH1 v2 (101): oh1.py 79edf874… through the merged file. PASS.
- **Planned provenance** (line 156): the output directory `bso_P1_r10/`, the md5s of the new script, a1s1b_red, series, stepgap, rootR, yardstick_seq and bso.py, the check_repro log, the commit and the clean-tree blocks. Mostly complete.
  - Missing: md5 pins of the F1c input files the side-by-side and the held-out comparison depend on (`bso_A1_sweep0b/mse_s{5,6,7}.json`; A3's `a3_summary.py` pinned all seven, FACTS.md:260).

### R-H14 (movement history in STATUS.json): **PASS**
- STATUS.json has no `directions` entry for P1. owner_decisions/0 is "P1 allowed under the OH1 hold", and owner_decisions/1 is the OH1 hold condition met (no bearing on P1).
- P1 has stayed in `held/active_admin/proposals/`. Line 168, "no move; not a loop (new content after owner rulings)", is true.

### R-S1 (vocabulary): **PASS**
- "Gauss–Newton" is used for G_B (lines 14, 28). "Curvature" and "mode" are absent (grep).

### R-S2 (no overstatement): **FAIL (soft)**
- "equals a positive truncation gap" (lines 64, 91): the gap is ≥ the rise (E10).
- Line 89, "O5 [exact; squared error] gives the order-k scale": O5 is exact for the limit, and the order-2 minimiser is a truncation.
- Line 36, "reduces the batch-only over-statement": not shown (R-H2 1).

## 4. Off-row (brief)
- **Cost arithmetic checks.**
  - series_flops(32/24/12) = 106.2 / 71.9 / 30.5 F.
  - Per step 306F; per comparison point 1052F, i.e. 105F per step; total about 411F per step.
  - 600 × 410 × 1.51e8 = 3.7e13 per run and 2.2e14 for 6 runs.
  - Wall 1.95–3.7 s per step at the t4 and v2 throughputs (6.2e10 flops per step at 3.2e10 and 1.7e10 flop/s), i.e. 20–37 min per run.
  - Not counted: the carry needs |z₁(u)| (a JVP, about 2–3F, DESIGN table line 149) at every carried step, which is small.
- **Overshoot counting** (line 40): "if cap_m > cap_ref" counts an overshoot even when η* < 0.999 cap_ref, where neither cap binds. The rate then overstates. Condition it on η* ≥ 0.999 cap_ref.
- **k = 2 under another cap** (line 39): min(η*, 0.999 cap_m) is the constrained φ₂ minimiser only if φ₂ is unimodal on [0, cap). φ₂ is quartic in η. Re-minimise per cap, or state it.
- **η*₁ prediction 1e-6** (line 130): this needs CG in float64. Line 73 states float64 only for the series and the root test.
- **Ledger:** RUNS.md:149's t2 ρ̂12/ρ̂24 "1.018–1.136" should read 0.965–1.136 (t2.log:7).

VERDICT: BLOCK
Required fixes (minimal):
1. Line 63: class (iii) needs every step inside R. Re-word windows whose steps are only inside the estimates as "(i) unclassified, or (iii)", with the cause not assigned (E10 item 5; owner ruling).
2. Lines 64 and 91: replace "equals" with "the truncation gap is at least the rise" (E10 item 5 (iii)).
3. Line 99: correct F8's rate(u) ranges from mse.log (k = 50 GN/PCG 2.89–389; k = 150 0.196–10.9), and cite the CG(64) analogue gn_it64 (154 / 8.36 / 0.614 at k = 50 / 150 / 500).
4. Lines 36, 83 and 140: convert F15 to ρ̂ units (pool/batch ρ̂ medians 1.09 / 1.54 / 0.58 / 2.18; pool larger in 3 of 4 pairs). Fix the smoke band. Re-derive or justify the pool/batch prediction. Drop "reduces the batch-only over-statement" and "it can only overstate" for the estimate, or make the pool contain B_t and state that the inequality holds for the exact radius only.
5. Line 139: reconcile the bind prediction 0.9 (0.7–1.0) with OH1 v2 MSE (0.17–0.55 overall; about 0.93 at k ≤ 100, 0–0.42 later) and F8 k = 500 (rate < 1), or say why they do not apply.
6. R-H12: give the producing-script md5 for v2.log, t2.log and t4.log, or state "not recorded (RUNS.md:131/149/184)". Add md5 pins for the F1c jsons used side by side.
7. Soft: t4 "end/floor 1.7589"; RUNS.md:376 → :379; O5 wording at line 89.

R-H0b: PARTLY_MEASURED
ROW: FAIL


---
## P1 rev 11: knowledge admin k5, round 5 (2026-11-30), R-H0p on the whole contract, then each round-4 finding, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 70f4e956bce81bf64643e4c894692c19….
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r5.md`) drafted the audit below (`drafts/r5/P1_knowledge.md`); I own the verdict. Flop convention: matrix products only, `series_flops` (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`). I re-read the cited lines for the items I rely on: line 149: "F2/AF1 edge_lin … (… linearised, order 8 …)". edge_lin is a linearised rate with no order; order 8 is edge_rt (soap/FACTS F2), and the range mixes CE (SOAP 0.05, Adam 0.03) with MSE (0.04) unstated. Confirmed as a mis-cited fact label (R-H0b), a one-line fix.

# P1 knowledge audit, round 5 (draft), knowledge admin k5 sub-auditor, 2026-11-30

**Contract:** `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md`, md5 70f4e956bce81bf64643e4c894692c19 (checked; matches 70f4e956), 230 lines. Header line 1 reads "rev 11"; status line 2 and CHANGES (rev 11 entry, lines 210–230) agree.
**Read:** BEST_STEP.md in full (199 lines); AUDIT_RUBRIC.md in full; knowledge_admin5/RULINGS.md; BRIEF_r5.md incl. "Round 5 additions"; FACTS F1c, F2, AF1, F8, F15, F18–F20, KG2/KG3; RUNS.md greps (:379 and Flags). Prior view: only the last k5 section of `active/gates/notes/P1_knowledge.md` ("knowledge admin k5, round 4").
**Logs re-checked:** `bso_gap/mse.log` abab2f6b…, `dbg_oh1_v2a/v2.log` 88b7248a…, `held/oh1/v3/dbg/t2.log` c8eb40e3…, `t4.log` 0ace364d… (all match); `held/oh1/v3/PLAN.md`:19 (series_flops); `bench/oh1.py`:103 (series_flops); `held/P1/` (rev-8 code tests only).

RULINGS:
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeys: cap = estimate of the edge; 0.999 guard owner-allowed (lines 9, 12).
- L13 "The batch best step is the same formula with the expected objective given what the step sees ..." Obeys: step named a stand-in (lines 14, 29).
- L19 "The only cap is the edge of the region of convergence: "there should be no ball or anything similar"." Obeys: the cap is not an option (R-H0p self-check).
- L21 "No damping value, radius or fraction as an input. ... The infinite series is the result; no partial sum is a result." Obeys: φ₂, η̃₂ labelled "[truncation: R dropped; model quantity]"; K = 12/24/32 are estimate orders.
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." Obeys for the solve: g_B at θ_t in range(G_B), E9 check logged (line 75).
- L23 "Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. ... No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." Obeys: held-out scoring as stand-in; the pool reference is target-free (allowed by §7 L145: what the step sees includes "everything target-free (... $R$)").
- L24 "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"." Obeys: no run outcome read as theory.
- L40 "$R=\{d:$ for every $\tau\in[0,1]$, $\sum_kP_k(\tau d)$ converges and equals $\hat Y(\theta+\tau d)\}$ ... $R$ involves the inputs and weights, not the targets." Obeys: |η| < ρ(u) (line 15); pool now contains B_t, and the subset ordering is stated for the exact radius only (lines 38–39).
- §8 L186 "Whether a step with $\max_ur_u=1$ is in $R$ when an output singularity on the unit circle is a branch point or an essential singularity." Obeys: edge steps "unclassified as to R".
- §8 L191 "Anything about more than one step or about the final loss." Obeys: multi-step rises are "(i) unclassified, or (iii)", cause not assigned (line 71); held-out curve side by side only.
- Not touched: L11–12, L14, L15, L20, L183–185, L187–190 (no χ_k, gain, CE per-mode form).

## 1. R-H0p on the whole contract
- **R and its edge.** Options are estimate methods of ρ(u) along one u (E10 open item); the cap is not an option. Membership |η| < ρ(u) whatever the sign (line 15). Allowed. Admissibility = zero overshoots against the reference estimate (lines 45–48): an estimate-relative constraint, labelled so. Allowed.
- **Best step / batch best step.** Stand-in named ("order-1 batch Gauss–Newton line step", line 29); Theorem 10 quoted as an expectation (line 13). Allowed.
- **Φ_k.** η*₁ = 1 by CG's Galerkin property (exact arithmetic; float64; |η*₁−1| logged). k = 2 minimiser found globally on [0, 0.999 cap_m] (t6 (4)). Allowed. Line 97 "O5 [exact; squared error] gives the order-k line minimiser on [0, ρ(u))" is still loose (O5 is exact in the limit; order 2 is a truncation): soft.
- **χ_k and the gain.** N/A (no gain, memory or transport).
- **Reference optimizers.** SOAP from F1c, side by side, not a bar. Allowed.
- **Errors of estimates.** 24→32 a spread, not an error bound (owner). Pool reference "an estimate with no bound against R". F15 now in ρ̂ units with "no such order holds for the estimates" (line 39). Allowed.
- **Divergence classification.** Per step: η*_k, ρ̂₂₄, ρ̂₃₂ (batch), bind flag, truncation gap, CG residual; pool ρ̂ and re-check at ηu every 10 steps. (i) "left the estimate"/"unclassified as to R"; (ii) non-finite after finite real step = software/arithmetic bug (owner; E10 item 5; H1 §3.2); rise windows "(i) unclassified, or (iii)", cause not assigned (line 71); one-step rise "at most the truncation gap" (line 72). Allowed.
- **Owner decisions.** Cap = edge of R: obeyed. No bar: obeyed. Older work redone: older logs are relatives/context only. OH1 hold: no OH1 code; "Allow P1" (CHARTER L385) cited with the main agent's confirmation. No OWNER QUESTION needed (only fraction is the owner-allowed 0.999 guard).
- **R-H0p: PASS.**

## 2. Earlier k5 findings (round 4), re-checked
1. Class (iii) with steps only inside the estimates. **Fixed** (line 71: "(i) unclassified, or (iii)", with the cause not assigned").
2. "equals" the truncation gap. **Fixed** (line 72 "at most the truncation gap ... the gap is at least the rise"; line 99 "at most").
3. F8 rate(u) ranges. **Fixed** (line 107: 2.89–389 / 0.196–10.9; gn_it64 154 / 8.36 / 0.614, confirmed mse.log:15/41/93).
4. F15 units, smoke band, pool/batch prediction, "can only overstate". **Fixed** (lines 38–39: exact-radius ordering only, 1.09/1.54/0.58/2.18 recomputed = 1/0.918, 1/0.650, 1/1.720, 1/0.458; smoke band 0.58–2.18 line 91; prediction 1.2 (0.6–2.2) line 153; line 82 "the batch *estimate* is not shown to"). Pool now contains B_t.
5. Bind prediction vs OH1 v2 / F8. **Fixed** (lines 148–152: by phase, OH1 v2 0.17–0.55, ~0.93 at k ≤ 100, 0–0.42 later; F8 0.614; reason stated).
6. Producing-script md5s; F1c pins. **Fixed** (line 177 "not recorded (RUNS.md:131/149/184)"; F1c jsons md5-pinned at run start).
7. Soft. t4 "end/floor": **fixed** (line 112). RUNS.md:376→379: **fixed at line 113, not at line 178** (Lookups still "RUNS.md:376"). O5 wording line 97: **not fixed**.

## 3. The row
### R-H0: PASS
Decision (R-H00) line 31; Needed? lines 94–121 (R-H0a/b/c, "So the task is"); Lookups line 175 on (theory, provenance, facts used/produced, tried before, what is different, movement history).

### R-H0b: FAIL (finding: PARTLY_MEASURED)
- Search: RUNS.md greps; `bso_OH1_v2_mse_s*` (no fresh root test along −G_B⁺g_B; round 4 grep); `held/P1/` (rev-8 code tests, no measurement); `dbg_*`, `node/*.log` grep for P1/G_B: none. "Not measured" (line 115): **true**. Labels changed stated (CE debug → MSE; batch-only → batch and pool; batch → held-out). PASS on that.
- Numbers checked: carry 0.35–2.83/1.23/73%, t2 1.91–7.01, R12/R24 ranges, F15, F20 s_A, F8 residuals and rates, OH1 v2 cap hits, t4 1.7589, RUNS.md:379, F1c 0.015, F18 gaps 1.1–12.5% (FACTS:416): all correct.
- **FAIL, new citation line 149:** "F2/AF1 edge_lin falls to 0.03–0.05 by step 505 (SOAP and Adam steps, linearised, order 8, one seed, untuned rates)".
  - `edge_lin` is the **linearised** source rate, with no order; "order 8" belongs to `edge_rt`, the order-8 root test (FACTS soap:64). The label attaches a root-test order to a linearised estimate.
  - 0.03–0.05 mixes CE and MSE without saying so: MSE values are 0.04 (SOAP rate 0.01, FACTS soap:73) and 0.04 (Adam, adam/FACTS:17); 0.03 is Adam CE and 0.05 SOAP CE. In an MSE bind basis the MSE value is 0.04 at both.
- Soft: Lookups line 178 still "RUNS.md:376".

### R-H0b+: PASS
- Pool/batch prediction 1.2 (0.6–2.2) vs F15 in ρ̂ units 0.58–2.18 (median of medians 1.31): consistent.
- Smoke compares against F15 (ρ̂ units), v2.log 0.35–2.83, F8 0.24–1.5: correct bands.
- Carry n = 10 overshoot ≈ 0.5 vs v2.log median 1.23 (16/30 > 1): consistent.
- Bind by phase vs OH1 v2 MSE (diag `capped`: k ≤ 100 94/93/93; 100–300 108/121/7 of 200; > 300 126/3/0 of 300): seed means 0.93 / 0.39 / 0.14 lie inside 0.8–1.0 / 0.3–0.9 / 0.05–0.8, and the reason for the shift (full GN vs jvp step) is stated. Note (soft): per-seed values 0.035 (s7, 100–300) and 0.01/0 (s6/s7, > 300) fall below the ranges; the contract should say the ranges are for the 3-seed mean.
- F5, AF2, pi1 χ̂, pooled χ̂: N/A (no gain). F18–F20 m values: context only, correct.

### R-H2: PASS
- Line 38: ordering stated for the exact radius only ("the *exact* radius on a superset ... can only be smaller or equal"); line 39: "no such order holds for the estimates". Pool ∪ B_t ⊇ B_t, and held-out sequences are teacher draws (FACTS soap:34), so the exact ordering is right.
- Line 68: "every step is at best 'inside the root-test estimates (unclassified as to R)'". Line 108 F8 "best in R" = linearised estimate. Line 82 batch-only labelled. Line 41 pool reference "an estimate with no bound against R".
- R-H2a (brief): the reference has no bound against R, stated, and the decision is put on held-out loss, not R precision; pool size is checked at 1024; held-out per-sequence SE logged; CG residual logged. λ's own error is not stated, but it enters through score_m, whose seed-paired SE is the resolution test. PASS.

### R-H11: PASS
F8, F15, F18–F20, F20, OH1 v2, v2/t2/t4, F1c, F2/AF1 ("one seed, untuned rates") all labelled; planned fact "3 seeds, MSE preliminary". No preliminary fact used as an explanation.

### R-H12: PASS
Log paths and md5s for v2/t2/t4 (producing-script md5 "not recorded", stated), mse.log + stepgap.py, OH1 v2 via merged file (oh1.py 79edf874…). Planned: output dir, new script + a1s1b_red, series, stepgap, rootR, yardstick_seq, bso md5s, check_repro log, commit/clean tree, F1c jsons pinned.

### R-H14: PASS
STATUS.json:378 owner decision "P1 allowed under the OH1 hold"; no P1 directions entry; "no move; not a loop" true.

### R-S1: PASS
"Gauss–Newton" for G_B; no "curvature"; no "mode".

### R-S2: FAIL (soft)
Line 97 O5 wording (exact only in the limit); Lookups "RUNS.md:376"; bind ranges not stated as 3-seed means.

## 4. Off-row
- **Cost (series_flops convention, PLAN.md:19 / oh1.py:103; not mixed with a1s1b_red's `flops()`):** 106.2 / 71.9 / 30.5 F correct. Not costed: the 1024-input (+B_t) reference every fifth point, 33 × 106F ≈ 3500F per 50 steps ≈ 70F/step; the pool with B_t is 288 sequences, 9 × 106F = 954F not 850F (+10F/step). Total ≈ 490F/step, ≈ 4.4e13 per run, 2.7e14 for 6 (+20%). Wall scales accordingly; 120 min timeout margin shrinks at the 5.6 s/step end.
- **Overshoot counting** (line 45) still counts cap_m > cap_ref when neither cap binds (η* < 0.999 cap_ref); admissibility "zero overshoots" then rejects methods for non-binding differences. Condition on binding, or say why not.
- RUNS.md:149 t2 ρ̂12/ρ̂24 "1.018–1.136" should read 0.965–1.136 (ledger, carried from round 4).

VERDICT: BLOCK
Required fixes (minimal):
1. Line 149: relabel F2/AF1 `edge_lin` as the linearised source rate (no order; "order 8" is `edge_rt`), and give the MSE values (0.04 SOAP rate 0.01, 0.04 Adam, step 505) or label the CE values as CE.
2. Soft: line 178 RUNS.md:376 → :379; line 97 O5 wording ("exact in the limit; order 2 a truncation"); state the bind ranges are for the 3-seed mean.
3. Off-row: add the 1024-pool and B_t costs (~490F/step); condition overshoots on binding.

R-H0b: PARTLY_MEASURED
ROW: FAIL

---
## P1 rev 12 (md5 fc25194a3f…, 56 lines, rewritten on the owner's decision): knowledge admin k5, round 6, full audit, done by k5 directly (short contract), 2026-11-30
RULINGS (BEST_STEP, verbatim):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level". **Obeyed.** Only the estimator is chosen (line 6); the 0.999 guard is the owner's allowed guard.
- L21: "No damping value, radius or fraction as an input." **Obeyed.** The factor 2 is the decision's tolerance on an estimate, not an input to the step.
- L191: "Anything about more than one step or about the final loss." **Obeyed.** No training run and no end-loss reading (line 8).

**R-H0p: PASS.**
- The single option is which estimate of ρ(u) the cap uses (line 12). The reference is "an estimate with no error bound against R … a self-consistency spread, not an error" (line 14).
- No estimate is read as R (line 29: "every number is relative to the estimate"). The divergence label is "(i) left R or unclassified" (line 28), per E10 and the owner.

**Row:**
- **R-H0 and R-H5: PASS.** Decision, Needed? and Lookups are present.
- **R-H0b: PASS (PARTLY_MEASURED).**
  - F15's pool/batch ρ̂ medians 1.09 / 1.54 / 0.58 / 2.18 (line 29) are F15's m_P/m_B 0.918 / 0.650 / 1.720 / 0.458, inverted: correct.
  - F2/AF1 edge_lin (line 33) is now "the linearised source rate (no order; "order 8" is edge_rt)". CE 1.41 → 0.05; MSE 59.6 → 0.04 at rate 0.01; Adam 0.03–0.04: correct, labelled one seed, preliminary. Round-5 fix done.
  - Line 13's "m along SOAP's step 0.41 → 0.11": F10's 0.4087 at θ_150 and `bso_A1s3_r1/s500.log`:15 "root test 1 (corner a) … m 0.113636". That is corner a's direction at unit scale, which is SOAP's step (`s500/results.json` puts corner a at s_A 1.894 with m 0.2152 = 1.894 × 0.1136). Correct.
  - "None was compared with the order-32 pool reference along the same u": true after a ledger search (no RUNS row compares them).
- **R-H0b+: PASS.** The predictions use F15's ratio range (2.18) and KG3's 1–12.5% spread.
- **R-H2: PASS.** The reference is labelled an estimate; batch-only is labelled; "no such order holds for the estimates" (line 29) is right.
- **R-H11: PASS.** One seed, preliminary, on both the facts used and the fact produced (line 53).
- **R-H12: PASS.** Line 48 pins every script, the contract, the check_repro log and the states, with commit and clean-tree blocks at both ends.
- **R-H14: PASS.**
- **R-S1: PASS.**
- **R-S2 (soft): PASS with a note.** "RUNS.md:379" (lines 52, 55) is a line number in a growing file. Cite the row label or the section instead ("Flags: Not contradictions").

VERDICT: PASS

R-H0b: PARTLY_MEASURED
ROW: PASS

---
## P1 rev 12.1 (md5 6e338d5c7b…): knowledge admin k5, delta check (line 16 and CHANGES line 58 only), 2026-11-30
RULINGS: unchanged.

**R-H0p: PASS on the changed line.**

**R-H0b: PASS.** Line 16 cites F8 ("SOAP's MSE step went 26× past it and still lowered the loss"). That matches soap/FACTS.md F8's note: "MSE 50: SOAP's actual step was 26× past the estimated edge (rate 25.8)". It also matches closed/SUMMARY.md:24 verbatim in substance. "Which F8 does not measure" is true: F8 has no ρ̂_ref comparison.

**Off-row flag for the closed and active admins (not my item):**
- Line 21's rule adopts "the cheapest candidate" with ratio in [1/2, 2] for the design's cap (line 12).
- Candidate 1 is r_lin, the linearised, batch-only estimate. If it passed, the task would choose for the design's cap exactly what closed/SUMMARY:24 forbids ("as a cap or as a constraint"), even though it is "never used as a cap … in this task".
- Either candidate 1 is excluded from adoption (measured, reported, not choosable), or the reopening of that closure is stated.

The rest of the round-6 row stands.
VERDICT: PASS (knowledge row)

R-H0b: PARTLY_MEASURED
ROW: PASS

---
## P1 rev 12.2 (md5 294b7e5388…): knowledge admin k5, 2026-11-30. My PASS stands. Line 21: "Candidate 1 (r_lin) is reported but excluded from the choice: closed/SUMMARY:24 forbids it as a cap", which resolves my off-row flag. The change touches no fact or label.

R-H0b: PARTLY_MEASURED
ROW: PASS

---
## Gate binding lines (knowledge admin k5, 2026-11-30; NOTE_FORMAT.md, G1 INSTALL.md §3). Contract md5 294b7e53884f96d1b11de82705ce623c; this appends to my last audit of this contract and changes no verdict.
DECISION: which estimate of ρ(u) the design's cap uses, on both losses (OH1 v4 and later design steps).
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | So a "lowest found in the region" may lie outside R, and is not a guaranteed lower bound on the attainable decrease inside R.
R-H0b: PARTLY_MEASURED
SIGN gate=P1 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:k5 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0b
ROW: PASS
SIGN gate=P1 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
