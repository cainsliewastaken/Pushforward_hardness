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
