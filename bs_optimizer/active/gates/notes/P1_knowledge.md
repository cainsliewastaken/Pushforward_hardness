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
