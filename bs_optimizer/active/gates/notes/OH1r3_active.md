# Active admin gate note: OH1-r3, contract rev 6.2 (2026-11-29)
Audited: $SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md, md5 18ae31699dbc43e967e49609a2081e87 (rev 6.2; CHANGES.md items 27–40). Rev 6.2 changes only CHANGES 38–40 (closed quotes and the fact text), and none of my fixes; this note's verdicts from rev 6.1 are re-checked against it and unchanged. The committed copy at bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md must carry this md5; it is not committed yet. Auditor: the active admin (calibrated this session; $SCRATCH/hn_logs/held/active_admin/calibration.md). It did not write the contract. Earlier deltas: $SCRATCH/hn_logs/held/active_admin/gate_oh1_v3.md.

## R-H00 (decision value)
QUOTE FILE: $SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md
QUOTE:   - **Rule (means over n seeds of the end at step 600, seed-paired; threshold θ = max(0.01, 2·SE)):** (b1) if arm 6 − arm 1 > θ; (b2) if arm 2 − arm 6 > θ; (a) if both are below θ − 2·SE. Otherwise **"not resolved"**, reported with the paired SE. Both (b1) and (b2) can hold.
- Each cut is identified separately: arm 1→6 is the scale read, arm 6→2 the sampled-reading cadence.
- Step 1 measures the run noise first. The threshold follows the noise (θ = max(0.01, 2·SE)), and "not resolved" is an explicit outcome.
- The precision matches the predicted effects (0.007–0.010) against SE ≈ 0.004. Effort is small. The stop rule is stated.
- PASS.

## Row
- **R-H0a–c / Needed?** Present and consistent with the theory admin's findings (M3 holds only with xsep; no cap on CE). PASS.
- **R-H5.** Lookups present: OH2, OH3 and OH5 are cited (closed delta 2), and the logs are the corrected `_r3` runs. PASS.
- **R-H6: FAIL, on branch (b2) only.**
  - QUOTE: "A (b2) outcome therefore decides only "do not thin the sampled reading under SOAP's GG averaging"."
  - Under the corrected rule (18ab70d; R-H6(c)), a decision that depends on an underived constant's value needs that constant derived first.
  - The contract itself says the size of arm 2 − arm 6 depends on the zero-reading GG decay (underived; DESIGN §1 item 3 open). So (b2) cannot decide the cadence, not even in the narrowed form quoted.
  - **Judgment: keep the arms, but take (b2) out of the decision.** Report arm 2 − arm 6 as a measured number labelled "conditional on SOAP's zero-reading GG decay; not a decision".
  - If it exceeds θ, it opens the derivation of the GG averaging (DESIGN §1 item 3) as the prerequisite for any cadence decision. It does not set the cadence. Dropping arm 2 is not needed: arm 2 also serves the noise step (step 1) and the controls 3–5, which are built on it.
  - The decision then rests on (a) against (b1), which the contract shows do not depend on the constants, since they are held equal across arms 1 and 6 at gne=2.
  - (a) must then be restated as "arm 6 − arm 1 below θ − 2·SE" (the scale read is not limiting), with the cadence question deferred as above.
  - Text-only fix. Everything else in R-H6 passes: SOAP's constants disclosed with source and labels, etol/nback in control arm 4 only, orders as parameters, xsep restoring M3's setting.
- **R-H8.**
  - QUOTE: "  - **Step 1:** 600 × (8.87 + 6.00 + 9.32 + 6.45) F × 1.51e8 = 2.8e12 per seed, so 8.3e12 for 3 seeds."
  - Cost reconciled:
    - the worker's 8.3e12 is right for step 1 as defined: arms 1, 2, 7 and 8, with arms 1 and 2 counted once there and not again in step 2;
    - the extra cost of the noise step itself is only the twins 7 and 8: 600 × (9.32 + 6.45) F × 1.51e8 = 1.43e12 per seed, 4.3e12 for 3 seeds. The theory admin's "about 2e12" is near that twin-only figure per seed; neither number is wrong once the bookkeeping is named;
    - step 2 is 7.8e12 (checked: 28.55F × 600 × 1.51e8 × 3), so the total at n = 3 is 1.6e13;
    - each extra seed adds 2.3e12 (checked).
  - Numeric predictions are present (the theory admin's, labelled as written before xsep; the worker's arm-6 numbers; the theory admin's tied-gne +0.010 ± 0.010).
  - The question it answers for the next design is stated. PASS.
  - Text fixes:
    - line 31's "no disclosed constant" is now false (SOAP's constants are disclosed in every arm): write "no constant that differs between the decision arms";
    - the (b2) probabilities become "conditional, not a decision".
- **R-H10.** The plan is a shared 4-GPU interactive node, up to 3 lanes for OH1-r3, each line under its own lane lock. Order: commit, T3c, T6, smoke, step 1, step 2. That is correct.
  - Total time on the shared node:
    - OH1-r3 at n = 3 is 27 lines at about 75 s each on 3 lanes, about 12 min, plus about 5 min for check_repro, T3c, T6 and the smoke, so about 17 min;
    - worst case σ_r = 0.011 gives n = 10, adding 28 lines (about +12 min), so about 30 min.
    - P1 takes about 5 min and P2 about 45 min on its own lane, in parallel.
    - So one node for 1 h covers all three tasks with margin; release with scancel when the last line ends.
  - PASS, with text fixes:
    - line 231 says "21 lines"; it is 27 (12 + 15) at n = 3;
    - the exact commands for T3c and T6 are not written (only "10 steps, one lane"). They are queue lines and need exact commands in the contract before the gate is signed. The RUN lines below cover the smoke and steps 1–2 only.
- **R-H13.** check_repro runs in the runner. PASS.
- **R-H14.** No move; new content. PASS.
- **R-S3.** 9 arms. Each is a decision arm, a control or a noise twin with a stated purpose. PASS.

## Queue lines (rev 6.2; YCONMD5 = the md5 of the committed contract, expected 18ae31699dbc43e967e49609a2081e87)
RUN: OH1r3_T3c | <exact command missing from the contract; required before signing>
RUN: OH1r3_T6 | <exact command missing from the contract; required before signing>
RUN: OH1r3_smoke | SMOKE=20 YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=1 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a1_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=1 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a2_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=2 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a7_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=7 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a8_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=8 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a1_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=1 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a2_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=2 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a7_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=7 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a8_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=8 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a1_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=1 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a2_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=2 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a7_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=7 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s1_a8_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=8 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a0_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=0 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a3_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=3 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a4_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=4 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a5_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=5 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a6_s5 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=6 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a0_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=0 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a3_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=3 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a4_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=4 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a5_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=5 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a6_s6 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=6 YSEEDS=6 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a0_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=0 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a3_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=3 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a4_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=4 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a5_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=5 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
RUN: OH1r3_s2_a6_s7 | YCONMD5=18ae31699dbc43e967e49609a2081e87 ARMSET=v3 ARMI=6 YSEEDS=7 YLOSS=ce bench/run_oh1.sh 600
(If step 1 gives n > 3: add lines for arms 0, 1, 2 and 6 at seeds 8 … n+4. They need a new RUN list and a delta sign-off.)

## Other admins (notes in this folder)
- **theory** (OH1r3_theory.md, on rev 6.1, md5 135e73b2…): R-H0a PARTLY_ANSWERED, ROW PASS. It confirms step 1 at 8.3e12 (net +4.3e12) and leaves (b2) to the active admin. Its non-blocking TODOs T1 (σ_r divided by √2) and T2 ("measured at SOAP's values") are pending in CHANGES.
- **knowledge** (OH1r3_knowledge.md, on rev 6/6.1): R-H0b PARTLY_MEASURED, ROW PASS.
- **closed** (OH1r3_closed.md): ROW FAIL on rev 6.1. It is re-checking the two lines rev 6.2 changed (CHANGES 38–39).
- These three notes pin md5 135e73b2…. Rev 6.2's changes are in closed's and knowledge's text only, so each must confirm, or re-pin to 18ae3169…, before the gate is signed.

**The (b2) call (mine, as theory left it to me):** (b2) stays in the run and comes out of the decision. Arm 2 − arm 6 is reported labelled "conditional on SOAP's zero-reading GG decay; not a decision". If it exceeds θ, it opens the GG-averaging derivation (DESIGN §1 item 3) instead of setting the cadence. The decision is (a) against (b1) only. Reason: R-H6(c), as corrected in 18ab70d. The contract (line 84) says the size of (b2) depends on that underived decay, and that is exactly the case the rule excludes from deciding.

Required fixes (all text; none applied in rev 6.2):
1. R-H6: (b2) as above, in lines 39–40, 84, 202 and 204. (a) is restated as "arm 6 − arm 1 below θ − 2·SE".
2. Line 31: "no constant that differs between the decision arms" in place of "no disclosed constant".
3. Line 234: "27 lines" in place of "21 lines".
4. Lines 238–239: exact commands for T3c and T6 (they are queue lines).
5. Optional: fold in theory's T1/T2 at the same time.

R-H00: PASS
ROW: FAIL (R-H6: branch (b2) decides on a quantity that depends on an underived constant; text fixes to R-H8/R-H10 lines 31, 234, 238–239)
CONSOLIDATED: BLOCKED (active: R-H6 and text fixes; closed: ROW FAIL pending its re-check of rev 6.2; theory and knowledge: PASS on rev 6.1, re-pin to rev 6.2 needed)
