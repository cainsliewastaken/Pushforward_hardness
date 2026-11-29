# Gate note: P1 rev 5 (active role, second calibrated instance active_admin2), 2026-11-29
Proposal audited: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md, rev 5, md5 7c426027cc552acd6cef4b3066b504e6 (rev 1 and rev 4 (md5 99230773…) were read first; this note is on rev 5).
Calibration of this instance: PASS 13/13 active-role cases (held/active_admin2/calibration.md).
The proposer is the first active admin; this instance did not write P1.

**VERDICT: BLOCK** (one hard item, R-H10; one-line fix). Everything else in the row passes.

## R-H00 (decision value): PASS, with a non-blocking fix
QUOTE FILE: P1_mse_scale_vs_cap.md
QUOTE: "(a) if arm 1 ends within 15% of v2's capped line arm (4.34 / 3.64 / 4.93), or below it, at ≥ 2 of 3 seeds;"
QUOTE: "(c) if arm 1 diverges, or ends worse than v2's capped jvp (5.29 / 7.57 / 5.67), at ≥ 2 seeds."
- The decision is named (how the OH1-r3 MSE contract sets its scale). The precision is 15% per seed, paired, against gaps of 13–52% (I checked 4.3353/5.2880 = 0.82, 3.6367/7.5699 = 0.48, 4.9297/5.6717 = 0.87 against the OH1-v2 results file). The effort is small: 9 runs, about 5.8e12 flops. Each branch ends in a different MSE contract, so every outcome changes the decision.
- I checked that the rule covers every outcome. At each seed arm 1 is either within 15% of the capped line arm (or below it) or more than 15% worse, so (a) or (b) always holds. (a) and (c) cannot both hold: 1.15× the line arm is 4.99 / 4.18 / 5.67, at or below capped jvp at every seed. Where (b) and (c) both hold, rev 5 now settles it. QUOTE: "**Precedence:** when (b) and (c) both hold, (c) wins." Rev 5's windows ("cap counts over steps 51–200, medians over the 16 checkpoints k = 50–200") match my re-derivation (capped(200) − capped(50)), and "1.49–2.46×" matches the OH1-v2 results file.

## ROW
- **R-H0a–c as proposer, and the "Needed?" block: PASS.** The block is present. R-H0a is PARTLY_ANSWERED and quotes O5's interval. The uncapped line arms are dropped because they fall outside O5's interval.
  QUOTE: "So an order-2 line scale is defined only inside ρ(u). The uncapped line arms of rev 3 are dropped for that reason."
  R-H0b's diagnostics were re-derived independently from `bso_OH1_v2_mse_s{5,6,7}/mse_s*_a{1,3}.json` (`res[0].diag`; `capped` is a cumulative counter, so I took capped(200) − capped(50)):
  - capped steps: jvp 130 / 144 / 57, line 99 / 46 / 48;
  - median η: jvp 0.045 / 0.028 / 0.060, line 0.056 / 0.112 / 0.075;
  - median carried R: jvp 0.045 / 0.028 / 0.186, line 0.064 / 0.229 / 0.238;
  - end/floor at k = 100: 61.3 vs 49.9 / 61.0 vs 23.4 / 42.6 vs 32.5.
  All of these match P1. R-H0c cites OH2, OH3 and OH5 and C-SUMMARY, and does not move OH1.
- **R-H5 (not a repeat; Lookups): PASS.** The Lookups section is present. What differs from v2 is only `edge=none`. `lean=1` and `jsub=32` = B are no-ops per DESIGN of the v3 code (held/oh1/v3/oh1.py lines 74–96: "the step is unchanged up to rounding"; "no effect when jsub = B"), and P1 makes a 20-step reproduction a stop condition.
  QUOTE: "must reproduce v2's logged held values to ≤ 1e-6 relative. If not, the task stops for a fix."
  No duplicate in active/: OH1-r3 (held/oh1/v3/CONTRACT.md) is CE only and defers MSE.
- **R-H6 (theory backing): PASS.** The order comparator is v2's capped line arm, O5's object inside the root-test estimate of ρ. Arm 2's M3 gain is labelled as used outside its setting. SOAP's fixed β₁ appears only in arm 1, which is stated as the like-with-like control for v2's const arms.
  QUOTE: "[OH2]: transport with SOAP's fixed β₁ is in arm 1, the control that pairs with v2's measured arms."
  Note: the MSE contract that follows must not carry `gain=const` into a design arm (charter §5.4).
- **R-H8 (predictions and cost before the run): PASS.** The predictions are numbers: arm 1 4.6 / 4.2 / 5.0 and branch probabilities 50 / 25 / 25, plus theory admin 3's carried numbers. Cost: 600 × 21.48 F × 1.51e8 = 1.95e12 per seed and 5.8e12 in total, which I recomputed. Per-flop figures are given side by side, not as a bar.
- **R-H10 (compute): FAIL.**
  QUOTE (still present in rev 5, line 74): "Wall: 9 lines at 40–60 s each, on the lanes of job 62254066: about 2–3 min, plus check_repro."
  Job 62254066 was released at 14:11 (CHARTER appendix: "the idle allocation 62254066 was released (14:11)"; `squeue -u cainslie` now shows only 62251723, another project's job). No paid allocation exists. A new one needs the owner's yes and the account. Without one, the plan's "own lane lock, ≤ 4 per node" has no hardware. The swarm's one login node (login05) has a single A100-PCIE-40GB, which held 36.9 GB in use when checked.
- **R-H13 (reproduction): N/A before the run.** The plan includes check_repro and the 20-step reproduction.
- **R-H14 (loop): PASS.** P1 is a new task under OH1 with no directory move. OH1's history (closed → on hold → revived) is new content each time.
- **R-S3 (effort): PASS.** One run set. The SOAP arm is rerun 3× as each seed's in-run reference, at about 4F per step: cheap, and it is the reproduction check.

## Fixes
1. **(blocking, R-H10)** Replace the compute line with one of these:
   - (i) "9 lines run serially on the GPU of the swarm's one login node (currently login05), through `bench/runq.sh` with the default single lock, about 9–12 min plus check_repro; no allocation";
   - (ii) "a new allocation, only after the owner's yes with account, QOS, GPUs and time limit".
   Drop "≤ 4 per node". If (i) is chosen, first check that the login GPU's free memory (about 3 GB when checked) is enough. If not, wait, or move to an emptier login node per the owner's rule (one node at a time, managed by the active admin).
2. (R-H00) Precedence: done in rev 5 (CHANGES 9).
3. (flag, not P1's fault) Charter §10 layer 1 says `bench/runq.sh` refuses runs without `GATE=<id>`, verified by `bench/gate_check.py`. Neither exists: runq.sh has no GATE check, and there is no gate_check.py anywhere in the repo. So "through `bench/runq.sh` with its gate" is not enforced by code. Until the gate exists, the main agent must check the signed `active/gates/<id>.md` by hand and report the gap to the owner.

# Delta: P1 rev 6 (md5 401e839f8379357d03127192b928e92c), 2026-11-29
R-H00: PASS (unchanged since rev 5; the precedence rule holds).
- **R-H10: PASS.** No allocation is used without the owner's yes: the owner confirms the account, and the size is 1 node, 1 GPU, 30 min. The fallback is login05's GPU under the default runq lock, one line at a time, with a memory check and a 15-min overall timeout. Smoke and check_repro come first.
  QUOTE FILE: P1_mse_scale_vs_cap.md
  QUOTE: "**Primary:** one interactive allocation, requested from the owner when the code is ready: 1 node, 1 GPU, 30 min, interactive QOS"
  QUOTE: "There is an overall timeout of 15 min (about 10 min expected)."
  Non-blocking: R-H00's effort line still says "on lanes" (line 22). Make it "one after another".
- R-H8: PASS. Cost and wall time are consistent (5.8e12 flops, about 10 min).
- R-H13: N/A before the run. It is planned.
- The other items do not change.
ROW: PASS
Other admins (latest notes):
- closed (held/closed_admin/gate_P1.md, delta rev 3): R-H0c NOT_DONE_BEFORE, ROW PASS;
- knowledge (held/knowledge_admin/gate_P1.md, delta rev 4): R-H0b PARTLY_MEASURED, ROW PASS;
- theory (held/theory_admin3/gate_P1.md, delta rev 4): R-H0a PARTLY_ANSWERED, prediction recorded, ROW PASS.
Revs 5–6 change only text and the compute plan. Rev 5 applies non-blocking fixes from theory and knowledge, and the R-H10 rewrite is in this role's row, so none of the three admins' items is reopened.
CONSOLIDATED: ALL_FOUR_PASS (preconditions before GPU time: the OH1-r3 code committed and code-audited, the 20-step lean/jsub reproduction passing, and the owner's yes plus account for the allocation, or the login05 fallback; the gate record must be checked by hand, since runq.sh has no GATE check)

# Delta: P1 rev 6.1 (md5 9d19e6964b26a7c96b746925ba871b9f), 2026-11-29
I diffed rev 6.1 against rev 6. Only the compute wording changed: Decision/effort line 22, Wall, the Primary compute line, CHANGES 13–14. No prediction, rule, arm, Needed? or Lookups text changed.
- R-H10: PASS. QUOTE: "**Primary:** up to 3 lanes (one GPU each) of a shared 4-GPU interactive node that also runs P2 and OH1-r3 in its other lanes. The allocation is requested once from the owner for all three tasks". This matches the owner's correction (a node bills the same with 1 or 4 GPUs) and the per-GPU lane locks (runq.sh `RUNQ_LOCK`). The fallback is unchanged. Note: the one request to the owner must state a time limit that covers P1 + P2 + OH1-r3 (P1 ~5 min, P2 ~45 min).
- R-H00, R-H8: PASS. Same decision; the wall time is consistent.
- The other admins' items are not touched.
ROW: PASS
CONSOLIDATED: ALL_FOUR_PASS (same preconditions as above)

# Delta: P1 rev 6.2 (md5 80e0284b0df8aad376085a1556e1f965), 2026-11-29
I diffed rev 6.2 against rev 6.1. Two lines are added: a "Constants" bullet under the Rule, and CHANGES 15. Nothing else changed.
- R-H6: PASS. QUOTE: "β₁ and gne are held equal across every arm the rule compares (arm 1 and v2's arms 1 and 3), so the decision does not depend on their values; results are labelled \"conditional on gain=const (β₁ 0.9), gne 2\"."
  - The constants sit in the stated like-with-like control and are labelled.
  - The 15% band is tied to the needed precision (gaps of 13–52%).
  - The design follow-up must not adopt gain=const (note kept).
- R-H5, R-H8, R-H10: unchanged, PASS.
RUN: none recorded yet. There is no exact command in the contract, and the OH1-r3 code (`run_oh1.sh` ARMSET for P1) is not committed or code-audited. RUN lines are to be added after the code audit from the committed command; I do not invent them.
R-H00: PASS
ROW: PASS
CONSOLIDATED: ALL_FOUR_PASS (closed, knowledge and theory ROW PASS in their latest notes; rev 6.2 adds labels only, which touch no item of theirs. Preconditions as above)

# RUN lines for P1 (checked against bench/run_oh1.sh at commit 5cef8c9), 2026-11-29
**Result: `run_oh1.sh` at 5cef8c9 cannot run P1 as contracted. A code change and a code audit are needed, so no RUN line is recorded.** Reasons, all read from the committed script:
1. **The pinned contract is hard-coded.** With `ARMSET=v3`, `CONTRACT=bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md`, and `YCONMD5` is compared with that file, not with P1's. Setting `YCONMD5=80e0284b0df8aad376085a1556e1f965` would abort with "contract md5 is not YCONMD5". No env variable selects another contract.
2. **No arm set matches P1's arms.** The `ARMS` list is not overridable from the environment.
   - P1 arm 1 is `samp/gn/gnd, gne 2, xfit 1, lean 1, jsub 32, gain const, eta jvp, edge none`, and per P1 nothing else differs from v2 arm 1.
   - v3's common settings add `"xsep":1,"ktr":1,"gdeg":1,"kedge":1`. v3 arm 3 is gain=const but uses gne 4, jsub 8 and xsep 1.
   - v3 arm 1 (pi1, gne 2, edge none) also carries xsep 1, so it is not P1 arm 2 either.
   - `ARMSET=v2` has P1's base settings but no lean, jsub or edge=none.
   - xsep=1 reads the scale on separate sequences. That changes the step, so with v3 arms the "cap only" pairing against v2 that P1's rule relies on would not hold.
3. **The required first check has no mode.** No set has v2 arm 1 + `lean=1, jsub=32, edge=R` (20 MSE steps, seed 5). The script also has no comparison of the logged held values against `bso_OH1_v2_mse_s5/mse_s5_a1.json` to ≤ 1e-6 relative.

**Minimal change, for the code auditor to check:** an `ARMSET=p1` in run_oh1.sh with:
- `CONTRACT=bs_optimizer/active/inbox/2026-11-29_1434_active-admin_P1-mse-scale-vs-cap.md` (committed, md5 80e0284b0df8aad376085a1556e1f965), requiring `YLOSS=mse`;
- the arms (B = 32):
  - a0 `{"opt":"soap","lr0":0.015}`;
  - a1 `{basis samp, prec gn, trans gnd, gne 2, rint 10, xfit 1, lean 1, jsub 32, gain const, eta jvp, edge none}`;
  - a2 = a1 with `gain pi1`;
  - a3 (check only) = v2 arm 1 + `lean 1, jsub 32, edge R`;
- a 20-step check that compares a3's held values with v2's json and stops on mismatch.
Every key not named must keep oh1.py's v2 default (xsep 0, ktr/gdeg/kedge as in v2). The code auditor should confirm the defaults in oh1.py at 5cef8c9 reproduce v2's arm 1.

**After that change (expected form, to be confirmed against the committed code):** run from `bench/` on one lane each. `ARMSET=p1 YLOSS=mse YCONMD5=80e0284b0df8aad376085a1556e1f965 OUT_V3=$SCRATCH/hn_logs/bso_P1_mse`, with:
1. the 20-step check, `ARMI=3 YSEEDS=5 ... ./run_oh1.sh 20` (it must pass before anything else);
2. smoke, `SMOKE=20 ARMI=1 ...`;
3. then `ARMI=0|1|2 YSEEDS=5|6|7 ... ./run_oh1.sh 600`, 9 lines.
RUN: none recorded. The committed run_oh1.sh cannot run P1's contract; the code change and code audit come first.

# Re-check: P1 rev 6.2 under 218653c (R-H1b, R-H0b+) and the OH1-r3 hold, 2026-11-29
**Does P1's decision depend on the pi1 arm? No.**
- QUOTE (contract line 18): "Arm 2 (pi1) is reported side by side, labelled; the rule does not rest on it."
- QUOTE (line 105): "the rule is read on arm 1 (gain=const) against v2's const arms only."
- Arm 1 and v2's arms 1 and 3 all use gain=const, so pi1 enters no number the rule reads. P1 is **not** blocked behind P3 on the decision.

**Arm 2 must leave P1 (required fix 6). It no longer serves a decision, and its label is wrong.**
- **Purpose gone.** Its stated purpose was "Arm 2 (pi1) carries the result over to OH1-r3" (line 44). OH1-r3 is held by the owner until P3 derives the gain estimator, so the carry-over has no decision to serve (R-H8: a run must answer a question the next design needs; R-S3).
- **Wrong label (R-H1 / R-H1b, CAL33).** Its label covers only the xfit correlation ("M3 outside its setting [truncation: the correlation of the scale read with the next batch is dropped]", line 31). The estimator is the per-direction 1-dof clipped stand-in, about 0.36 at true χ = 0 per CAL33's key, and the cause of the OH1-r3 miss. It is not M3's object.
- **Prediction contradicted (R-H0b+).** "Arm 2: arm 1 ± 0.5" (line 69) rested on pi1 ≈ const on CE. The OH1-r3 miss contradicts that.
- **Fix:** drop arm 2, its predictions, and its OH3/OH5 side-by-side lines (lines 45–46). The cost falls to 600 × 12.57 F × 1.51e8 ≈ 1.14e12 per seed (3.4e12 total), 6 lines. Alternatively, keep it only after P3, with P3's estimator, in a new revision.
- **The other open precondition stands.** The committed run_oh1.sh cannot run P1 (see the RUN section above). An ARMSET=p1 is needed, now with arms 0, 1 and the 20-step check only, plus a code audit.
- **No runs today** (node released). P1 is not blocked on P3 once arm 2 is removed.
R-H00: PASS
ROW: FAIL (fix 6: drop arm 2, the mislabelled pi1 stand-in with no decision left to serve; R-H8, R-H1)
CONSOLIDATED: BLOCKED (active: fix 6; also the run_oh1.sh ARMSET=p1 code change and its audit before any GPU time)

# Delta audit: P1 rev 7.1 (active_admin:a3, calibrated 13/13; separate instance from the proposer), 2026-11-29
CONTRACT: held/active_admin/proposals/P1_mse_scale_vs_cap.md (not yet committed to active/; md5 6e02f8a44913b68cef90f09b427f08a2, to be re-signed against the committed copy)
DECISION: how the MSE contract for OH1-r3 sets its scale.
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P1_mse_scale_vs_cap.md | arm 1 and the reproduction-check arm use **`lean=0`** (v2's full path)
Hard rules first. No GPU time is asked for now. No allocation exists. The primary plan is one lane of the next owner-approved shared 4-GPU node, with account, QOS and time limit stated at request. The fallback is login05's GPU through runq.sh's default lock. This session runs on login05 (hostname checked), so the fallback keeps all code on one login node. runq.sh line 10 gives per-lane locks via RUNQ_LOCK, so packing P1 onto a shared node is supported. The fallback has a memory check: login05 shows 36949 of 40960 MiB in use now, and the check makes the run wait rather than squeeze in.
R-H00 is unchanged from my predecessor's PASS. The decision is (a)/(b)/(c) on the MSE scale, with a 15% band tied to gaps of 13–52%, and the effort is small (about 3.5e12 flops, about 10 min). Arithmetic checked: 600 × 13.02 F × 1.51e8 = 1.18e12 per seed. One note: every result is conditional on gain=const. OH1-r3 now waits for P3's gain (owner, option 2), so the MSE contract that uses P1 must say whether the cap result carries over to the derived gain. Outcome (c), a no-cap divergence, carries regardless, so R-H00 stays PASS.
Fix 6 is applied. Arm 2 (pi1) is gone with its predictions and side-by-side lines, and the rule never rested on it, so R-H8 and R-H1 now PASS. Rev 7.1 sets lean=0, after the code auditor found 2.4e-4 at step 3. With that, arm 1 differs from v2 arm 1 only in edge=none, and a 20-step ≤1e-6 reproduction check stops the task if not. The R-H1 labels for xfit and lamavg=pi1 are disclosed and held equal across the compared arms, which passes R-H6 as corrected. R-H5: Lookups present. R-H14: OH1 is on hold, nothing is moved, not a loop. R-H13: check_repro is in the run order. R-S3: 2 arms × 3 seeds, no more than the question needs. R-H2b0: there are no prior runs of this task to score.
Code audit needed: YES. run_oh1.sh has ARMSET v1/v2/v3 only (lines 28 and 34), with no p1. P1_code.md's last verdict is CODE: FAIL (15:36). Theory must delta-check the rev 7.1 labels (xfit, lamavg) against its rev-3 predictions, since those predictions were for arms run at lean=1.
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=6e02f8a44913b68cef90f09b427f08a2 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P1 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14
CONSOLIDATED: PENDING (rev 7.1: closed and knowledge ROW PASS stand, since rev 7/7.1 touch none of their items; the theory delta on the rev 7.1 labels is not yet in; the ARMSET=p1 code and a CODE PASS are needed before any GPU time; no RUN lines until the code is committed)

# Delta audit: P1 rev 8 (active_admin:a3), 2026-11-29
CONTRACT: held/active_admin/proposals/P1_mse_scale_vs_cap.md (not yet committed; md5 53702b7c4e442e6a400e3b1ed9368ab8)
DECISION: how the next MSE design in the OH1 line sets its scale: OH1 v4's MSE contract, which waits for P3's audited derivation. OH1 is held by the owner. Verbatim (ON_HOLD:36): "derive the memory gain estimator before any further OH1 run".
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P1_mse_scale_vs_cap.md | So **the decision is conditional on the 32-sequence next-batch ratio estimate of O4's η\***.
OH1 hold: satisfied by the owner's decision. CHARTER appendix line 385: "P1 allowed under the OH1 hold (2026-11-29): the owner chose "Allow P1": P1 uses the fixed gain (gain=const) and tests only the MSE scale, so the hold on OH1 ... does not stop it. It still needs all four admins, the code audit, and the owner's yes for the node." Rev 8's status line and stop condition ("needs the owner's explicit yes under the hold") are now out of date. In its next delta the proposer should replace them with a citation of that decision. This is not a blocking item.
R-H00 PASS. The decision is repointed to OH1 v4's MSE contract after P3, with a stated carry-over. (c) carries over to any gain. (a) and (b) carry over under a stated assumption, to be checked in OH1 v4. Theory t5's R-H2a reading of (c) is applied. η* is the 32-sequence next-batch ratio, and its relative noise and η < 0 count are logged at six checkpoints. A (c) outcome reads as "the estimator needs a bound" unless the noise is below the 15% precision. So every branch still changes what the OH1 v4 contract does, and the effort is small (3.5e12 flops, about 10 min).
Row, delta only: R-H6 PASS. lamavg=pi1 is added to the disclosed constants and is equal across the compared arms. R-H8 PASS. t5's predictions replace instance 3's, the proposer adds η*-noise (60%) and sign (70%) predictions, and the per-flop side by side is recomputed at 8.88F (0.9–1.4×). R-H10 PASS: the next owner-approved allocation, with login05 fallback, memory check and 15-min timeout. Small citation slip, non-blocking: the 36949 MiB login05 figure came from this instance (a3), not "the second active instance". R-H13 (check_repro), R-H5 (ON_HOLD:36 now in Tried before) and R-H14 (OH1 not moved; the owner's decision is new) PASS. R-H2b0: P1 has no earlier runs.
Code audit: still needed before GPU time. The contract cites CODE PASS on held/P1/run_oh1.sh md5 82d40aae…, to be re-pinned at commit; P1_code.md must carry that verdict on the committed file.
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=53702b7c4e442e6a400e3b1ed9368ab8 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P1 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=53702b7c4e442e6a400e3b1ed9368ab8 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14
CONSOLIDATED: PENDING (no closed, theory or knowledge note on md5 53702b7c yet; their latest are ROW FAIL on earlier revisions; CODE PASS on the committed ARMSET=p1 needed)
