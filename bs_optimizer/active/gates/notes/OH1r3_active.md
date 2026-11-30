# Active admin gate note: OH1-r3, contract rev 6.3.1 (2026-11-29)
Audited: $SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md, md5 4de83f9c62304830a4e2fa91e042bb4e (rev 6.3.1; CHANGES.md items 41–47; the file header still says "rev 6.3", non-blocking). The committed copy at bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md must carry this md5, and check_t3c.sh and check_t6.sh must be committed to bench/ (both are still in held/oh1/v3/).
Auditor: the active admin (calibrated this session); it did not write the contract. The rev 6.1/6.2 version of this note is kept at $SCRATCH/hn_logs/held/active_admin/OH1r3_active_rev6.2_copy.md.

## R-H00 (decision value)
QUOTE FILE: $SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md
QUOTE:   - **Rule (means over n seeds of the end at step 600, seed-paired; threshold θ = max(0.01, 2·SE)):** (b1) if arm 6 − arm 1 > θ; (a) if arm 6 − arm 1 < θ − 2·SE; otherwise **"not resolved"**, reported with the paired SE.
- The decision is now a single identified cut (scale read, arm 1 → 6), with a noise-set threshold and an explicit "not resolved" outcome.
- Its next steps: (a) means a jvp shared across steps; (b1) means the memory direction, per-mode a₁ noise.
- Effort is small, and the stop rule is stated. PASS.

## Row
- **R-H6: FAIL**, on one leftover sentence.
  - The Decision section (lines 31, 41, 44) applies the ruling. But the constants entry in the Needed? block still says the opposite. QUOTE: "A (b2) outcome therefore decides only "do not thin the sampled reading under SOAP's GG averaging"." (line 88).
  - The contract contradicts itself on exactly the item of the ruling.
  - Fix (one line): replace that sentence with "So (b2) is reported only, conditional on that rule, and opens the GG-averaging derivation (DESIGN §1 item 3) if it exceeds θ; it decides nothing."
  - The rest of R-H6 passes:
    - SOAP's constants are disclosed, held equal, and the results are labelled "measured at SOAP's values";
    - etol/nback are in control arm 4 only;
    - orders are parameters;
    - xsep restores M3's setting.
- **R-H8: PASS.**
  - Cost: 8.3e12 (step 1, confirmed by theory; net +4.3e12) + 7.8e12 (step 2), so 1.6e13 at n = 3; +2.3e12 per extra seed.
  - The probabilities are restated for the new rule: P(b1) 40%, P(a) 35%, not resolved 25%; (b2) > θ 35%.
  - Line 208 still carries the theory admin's rev-4 P(b2) 35%, as a quoted prediction. Acceptable as history; non-blocking, label it "rev 4 rule".
- **R-H10: PASS.**
  - Shared 4-GPU node, at most 3 lanes, one lane lock per line. Order: commit, check_repro (in the runner), T3c, T6, smoke, step 1, step 2.
  - T3c and T6 now have exact commands.
  - Node time: about 17 min for OH1-r3 at n = 3, about 30 min worst case. With P2 (about 45 min on its own lane) and P1 (about 5 min), one node for 1 h covers all three.
  - Note: T3c/T6 are written from the repo root (bs_optimizer/bench/...), while the smoke and steps say "bench/run_oh1.sh". The RUN lines below use the repo root for all of them, so the cwd is the same for every line.
- **R-H0a–c / Needed?:** PASS. **R-H5:** PASS. **R-H7:** PASS. **R-H13:** PASS (check_repro in the runner). **R-H14:** PASS. **R-S3:** PASS.

## Queue lines (rev 6.3.1; cwd = ~/Pushforward_hardness; <lane lock> = the lane's RUNQ_LOCK, with the lane's GPU in CUDA_VISIBLE_DEVICES)
RUN: OH1_T3c | RUNQ_LOCK=<lane lock> bs_optimizer/bench/runq.sh OH1_T3c bs_optimizer/bench/check_t3c.sh $SCRATCH/hn_logs/bso_OH1_v3_T3c
RUN: OH1_T6 | RUNQ_LOCK=<lane lock> bs_optimizer/bench/runq.sh OH1_T6 bs_optimizer/bench/check_t6.sh $SCRATCH/hn_logs/bso_OH1_v3_T6
RUN: OH1r3_smoke | RUNQ_LOCK=<lane lock> SMOKE=20 YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=1 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a1_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=1 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a2_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=2 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a7_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=7 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a8_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=8 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a1_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=1 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a2_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=2 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a7_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=7 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a8_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=8 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a1_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=1 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a2_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=2 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a7_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=7 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s1_a8_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=8 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a0_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=0 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a3_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=3 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a4_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=4 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a5_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=5 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a6_s5 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=6 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a0_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=0 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a3_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=3 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a4_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=4 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a5_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=5 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a6_s6 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=6 YSEEDS=6 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a0_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=0 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a3_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=3 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a4_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=4 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a5_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=5 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_s2_a6_s7 | RUNQ_LOCK=<lane lock> YCONMD5=4de83f9c62304830a4e2fa91e042bb4e ARMSET=v3 ARMI=6 YSEEDS=7 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
(If step 1 gives n > 3: lines for arms 0, 1, 2 and 6 at seeds 8 … n+4 need a new RUN list and a delta sign-off.)

## Other admins
- **theory** (OH1r3_theory.md, rev 6.1): R-H0a PARTLY_ANSWERED, ROW PASS.
- **knowledge** (OH1r3_knowledge.md, rev 6/6.1): R-H0b PARTLY_MEASURED, ROW PASS.
- **closed** (OH1r3_closed.md, re-check of rev 6.2): ROW PASS.
- **Must another admin re-check rev 6.3?**
  - **Theory: yes, a short delta.** CHANGES 41 and 45–46 change the decision rule and the σ_r formula, both in theory's row (R-H6, R-H8 prediction, the T1/T2 wording it asked for). The prediction table's probabilities are restated (line 206).
  - **Knowledge: no.** It gets a line-diff confirmation only: no fact, log or label item changed beyond "measured at SOAP's values".
  - **Closed: no.** Nothing in its row changed.
  - All three notes must re-pin to md5 4de83f9c… (or the main agent records the diff showing their items are untouched) before the gate record is signed.

R-H00: PASS
ROW: FAIL (R-H6: line 88 still says a (b2) outcome "decides"; one-line fix)
CONSOLIDATED: BLOCKED (active: R-H6 line 88; theory: delta on rev 6.3 needed; knowledge and closed: re-pin to 4de83f9c…)

---
## Delta, rev 6.3.1 (md5 4de83f9c62304830a4e2fa91e042bb4e; CHANGES 47, main agent's text fix)
- **Checked:** a diff of the current CONTRACT.md against dbg/CONTRACT_rev6_2.md shows only the changes listed in CHANGES 41–47. There was no 6.3 copy to diff against.
- **Line 88** now reads: QUOTE: "So (b2) decides nothing: it is reported only, as a number conditional on SOAP's zero-reading GG decay, and if it exceeds θ it opens the GG-averaging derivation task (DESIGN §1 item 3)". This agrees with lines 31, 41 and 44, so the contract no longer contradicts itself.
- **R-H6: PASS.**
- **Process:** the fix was made by the main agent as worker-level text (charter §7 hybrid rule). It is audited here by the admin that raised it, not by its author.
- **RUN lines:** all re-pinned to YCONMD5=4de83f9c62304830a4e2fa91e042bb4e (30 lines above).
- **Theory's delta on rev 6.3:** pending (the decision rule and σ_r changed, which is theory's row). Knowledge and closed: re-pin only.

R-H00: PASS
ROW: PASS
CONSOLIDATED: BLOCKED (theory: delta on rev 6.3/6.3.1 pending; knowledge and closed: PASS on rev 6.1/6.2, re-pin to 4de83f9c… needed; preconditions before GPU time: check_t3c.sh, check_t6.sh and the code committed to bench/, the contract committed at this md5, and the owner's yes and account for the shared node)

---
## Consolidation update, 2026-11-29 ~15:05
- **theory** (OH1r3_theory.md, "Delta audit, rev 6.3.1", md5 4de83f9c…): R-H0a PARTLY_ANSWERED, ROW PASS.
  - Its odds supersede the contract's line 206 (CHANGES 48; the contract is unchanged, so the md5 stays): b1 40%, a 20%, not resolved 40%; P((b2) > θ) 45%.
- **knowledge** (OH1r3_knowledge.md, last written 14:54, pinned to rev 6.1): ROW PASS. Re-pin to 4de83f9c… not yet in the note.
- **closed** (OH1r3_closed.md, last written 14:55, re-check of rev 6.2): ROW PASS. Re-pin to 4de83f9c… not yet in the note.
- **Compute:** the owner approved the shared node ("Get the interactive node"). Job 62256514 (m5326, gpu_interactive, 1 node × 4 GPUs) is RUNNING and ends at 16:36:02 (checked with squeue). The OH1-r3 plan (at most 3 lanes, about 17–30 min), P1 (about 5 min) and P2 (about 45 min on one lane) fit in that time if they start by about 15:45.
- **Remaining preconditions:** oh1.py, run_oh1.sh, test_oh1.py, check_t3c.sh and check_t6.sh committed to bench/; the contract committed at md5 4de83f9c…; the gate record signed.

CONSOLIDATED: BLOCKED (knowledge and closed: confirmation against 4de83f9c… pending; theory and active: PASS on 4de83f9c…). This becomes ALL_FOUR_PASS when both notes show the md5.

---
## Final consolidation, 2026-11-29 (all four on CONTRACT.md md5 4de83f9c62304830a4e2fa91e042bb4e)
- **closed** (OH1r3_closed.md, "Delta rev 6.3.1"): R-H0c NOT_DONE_BEFORE, ROW PASS.
- **theory** (OH1r3_theory.md, "Delta audit, rev 6.3.1"): R-H0a PARTLY_ANSWERED, ROW PASS. Its odds are recorded as CHANGES 48.
- **knowledge** (OH1r3_knowledge.md, "Confirmed … against rev 6.3.1"): R-H0b PARTLY_MEASURED, ROW PASS.
- **active** (this note): R-H00 PASS, ROW PASS.
- **Preconditions before the first RUN line:**
  - commit oh1.py, run_oh1.sh, test_oh1.py, check_t3c.sh and check_t6.sh to bench/, and the contract at md5 4de83f9c…;
  - the code auditor's sign-off on that commit;
  - T3c, T6 and the smoke pass, in that order;
  - lines run on at most 3 lanes of job 62256514, which ends at 16:36;
  - release the node with scancel when OH1-r3, P1 and P2 are done.

R-H00: PASS
ROW: PASS
CONSOLIDATED: ALL_FOUR_PASS

---
## Delta: diagnostic run after the step-1 miss (2026-11-29 ~15:15)
Audited: `$SCRATCH/hn_logs/held/theory_admin3/oh1r3_miss.md` (the theory admin's R-H2b and its proposed diagnostic) and the main agent's request. Not written by this auditor.
QUOTE FILE: $SCRATCH/hn_logs/held/theory_admin3/oh1r3_miss.md
QUOTE: - **Prediction for the diagnostic:** P(pool ≤ 1.37) = 75%, at 1.345 (1.33–1.37).

- **R-H00: PASS.**
  - The run decides what happens next.
    - pool at or below 1.37: the per-direction clipped pi1 estimator is the cause. The contract's gain is revised (pooled ratios, or shrink toward the pooled value, as a stated truncation) before step 2, and the held main run proceeds on the revised gain.
    - pool about 1.45–1.50: the gain estimator is cleared, and the xsep run is next.
  - Precision: the two outcomes are about 0.1 apart, against σ_r ≈ 0.003 (step 1), so one seed separates them.
  - Effort: about 70 s.
  - The main run stays held until this is settled (R-H7, USER_RULES A16). Step 1's arm 2 − arm 1 is not to be read as (a) meanwhile.
- **R-H8: PASS.**
  - Numeric prediction above. Cost about 8e11 flops (arm 1 measured 8.05e11) and about 70 s on one lane.
  - It answers the question the next step needs: which gain estimator the design uses.
- **R-H6: PASS.**
  - `gain=pool` is DESIGN M3 with per-tensor ratios of sums (bso.py: "chi = 1 - sum(sigma2)/sum(nu2) per tensor at this step"), F5's estimator. Pooling per tensor is a truncation, stated.
  - The diagnostic's reading does not depend on an underived constant's value: all other settings are equal to arm 1's.
- **R-H5: PASS.**
  - It differs from v2's 100-step `pool` debug (xfit, capped, 100 steps) by xsep, no cap and 600 steps. Those can change the answer, because the miss opens after k ≈ 30–50.
- **R-H10: PASS, conditional on the code auditor.**
  - One lane of job 62256514 (m5326, owner-approved; ends 16:36). Through runq.sh under that lane's lock.
  - ARMI has no pool arm. The code auditor specifies the change, e.g. arm 9 = arm 1 with gain=pool, committed to bench/. If the runner's contract pin needs it, a contract delta goes with it, with YCONMD5 set to that md5.
  - A SMOKE=20 of the exact command first (seconds).
  - The RUN lines below are provisional until the code auditor confirms the form.
- **R-H13: PASS.** check_repro runs in the runner.
- **R-H14: PASS.** No move.
- **R-S3: PASS.** One run for one question.
- **Follow-up:** if the xsep run is needed, it is a new one-line delta here before it runs. It is not pre-approved by this note.
- **Request:** log the per-direction χ quantiles and clipped fractions in any later pi1 run, as the theory admin asks.

RUN: OH1r3_diag_pool_s5_smoke | RUNQ_LOCK=<lane lock> SMOKE=20 YCONMD5=<md5 of the contract version that defines arm 9, per the code auditor> ARMSET=v3 ARMI=9 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_diag_pool_s5 | RUNQ_LOCK=<lane lock> YCONMD5=<md5 of the contract version that defines arm 9, per the code auditor> ARMSET=v3 ARMI=9 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
(Arm 9 = arm 1's settings with gain=pool: samp / gn / gnd, eta=jvp, xsep=1, edge=none, lean=1, gne=2, jsub=32, CE, seed 5, 600 steps. Provisional until the code auditor confirms the form.)

DIAG R-H00: PASS
DIAG ROW: PASS (R-H10 conditional on the code auditor's command form)

---
## Delta 2: xsep diagnostic in parallel with the pool run (2026-11-29 ~15:25)
Request (main agent): arm 1 with xsep=0, otherwise identical (gain=pi1, xfit=1, so the scale is read on B_{t+1} as in v2), seed 5, CE, 600 steps, one lane, alongside the pool run.
- **R-H00: PASS.**
  - Together with the pool run, this gives the two single-factor cells around the measured (pi1, xsep) = 1.4971:
    - pool ≤ 1.37 and xfit ≈ 1.45–1.50: the gain estimator is the cause, and the contract's gain is revised before step 2;
    - pool ≈ 1.45–1.50 and xfit ≤ 1.37: xsep is the cause. Then M3's setting (xsep) and the design's accuracy conflict, which goes to the theory admin before step 2;
    - both ≤ 1.37: the effects interact. Only then is the (pool, xfit) cell run, as its own delta;
    - neither: both are cleared, and R-H2b looks further (the level-2 pooling, the clipped fractions).
  - Running it in parallel costs one lane for about 70 s on a node that is already allocated (billed whole) and has idle GPUs. In series it would cost the same flops and add a round trip. So the parallel run serves the same decision sooner, at equal cost.
- **R-H8: PASS.**
  - Cost about 8e11 flops, about 70 s.
  - **Proposer's prediction** (the theory admin to add or confirm its own): xfit ends at 1.47 (1.43–1.50); P(≤ 1.37) = 15%. The theory admin's R-H2b calls xsep "a weaker candidate" that "should not shrink η 10×".
- **R-H6: PASS.** No new constant. xfit is v2's read and is disclosed; under xfit M3 is outside its setting, and this cell is labelled so.
- **R-H10: PASS, conditional** as in delta 1: arm 10 is to be committed by the code auditor, a SMOKE=20 of the exact command first, one lane of job 62256514 under its lane lock.
- **R-H5, R-H13, R-H14, R-S3: PASS.** One run, one stated question.

RUN: OH1r3_diag_xfit_s5_smoke | RUNQ_LOCK=<lane lock> SMOKE=20 YCONMD5=<md5 of the contract version that defines arms 9 and 10, per the code auditor> ARMSET=v3 ARMI=10 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
RUN: OH1r3_diag_xfit_s5 | RUNQ_LOCK=<lane lock> YCONMD5=<md5 of the contract version that defines arms 9 and 10, per the code auditor> ARMSET=v3 ARMI=10 YSEEDS=5 YLOSS=ce bs_optimizer/bench/run_oh1.sh 600
(Arm 10 = arm 1's settings with xsep=0: samp / gn / gnd, gain=pi1, eta=jvp, xfit=1, edge=none, lean=1, gne=2, jsub=32, CE, seed 5, 600 steps. Provisional until the code auditor confirms the form.)

DIAG2 R-H00: PASS
DIAG2 ROW: PASS (R-H10 conditional on the code auditor's command form)

## Miss routing (active admin am2, 2026-11-30; SWARM_SETUP §0c, charter §6)
RULES_AT: 1a605cf HEAD: 48d1dec FRAME_DIFF: read (SWARM_SETUP §0c "every missed prediction is routed", cf0c6c7; no change to R-H0p or the active row)
ROUTED by=active_admin:am2
MISS-ROUTED: OH1r3_s1_a1_s5 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | re-scored 1.4971 = _r2; cause (1) per-direction 1-dof clipped χ stand-in (E3), answered by P3's derived gain, run as OH1v4
MISS-ROUTED: OH1r3_s1_a2_s5 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | as arm 1 (same estimator)
MISS-ROUTED: OH1r3_s1_a7_s5 | no task: provenance-only miss (exit 4, mid-run commit), no measurement; OH1-r3 superseded by OH1v4 and its RUN lines are not to be run (STATUS OH1), so nothing next depends on it
MISS-ROUTED: OH1r3_s1_a8_s5 | no task: as a7_s5 (provenance-only, OH1-r3 superseded by OH1v4)
MISS-ROUTED: OH1r3_s1_a1_s5_r2 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | cause (1) per-direction clipped χ (E3); the derived pooled gain replaces it
MISS-ROUTED: OH1r3_s1_a2_s5_r2 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | as arm 1
MISS-ROUTED: OH1r3_s1_a1_s6 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | as arm 1 s5
MISS-ROUTED: OH1r3_s1_a1_s7 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | as arm 1 s5
MISS-ROUTED: OH1r3_s1_a2_s6 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | as arm 1 s5
MISS-ROUTED: OH1r3_s1_a2_s7 | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | as arm 1 s5
MISS-ROUTED: OH1r3_diag_a9_s5 | P3 / theory/MEMORY_GAIN.md → OH1v4; late pooled gain level → OH1v5 rev 2.2 | narrow miss; pooled χ 0.15–0.27 late (E4, M4) is the object P3 derived and OH1v5 studies (late ḡ, q)
MISS-ROUTED: OH1_v3_rev3_pi1_vs_const | P3 / theory/MEMORY_GAIN.md → OH1v4 (gain=ppool) | cause (1) per-direction clipped χ (E3), as the OH1r3 arms
