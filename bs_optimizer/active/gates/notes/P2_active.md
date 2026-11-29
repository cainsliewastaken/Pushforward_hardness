# Gate note: P2 rev 4 (active role, second calibrated instance active_admin2), 2026-11-29
Proposal audited: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md, rev 4, md5 fec1e4c63e4ecaf48ce4381c38ec4896 (rev 1 was read first; this note is on rev 4).
Calibration of this instance: PASS 13/13 (held/active_admin2/calibration.md). This instance did not write P2.

**VERDICT: BLOCK** (one hard item, R-H10; fix is one line). Everything else in the row passes with small fixes.

## R-H00 (decision value): PASS
QUOTE FILE: P2_stage3_decomposition.md
QUOTE: "If I ≥ 3·max(O, 0) at both states, the next design contract targets memory. If O ≥ I at both, it targets the operator. Otherwise both are kept, with effort split in the ratio I:O (averaged over the two states)."
- The decision is named: the priority between the owner's two directions (charter §3.4). The precision is a factor of 2.
- The rule covers every outcome (third branch). The order-averaged main effects remove the bias toward "memory" of a fixed bookkeeping order.
- Effort is small to medium: one ~150-line script and ≤ 2.4e13 flops. Charter §3 stage 3 is a required stage. Neither direction is dropped: it sets priority, not closure.
- The stop condition is stated ("the 2 × 2 table at both states ... Nothing tightened").

## ROW
- **R-H0a–c as proposer, and the "Needed?" block: PASS, with one stale line.**
  - The block is present. R-H0a says the sizes of I and O are not given by Theorems 10 and 10.4, and stage 3 is defined as a measurement in charter §3.
  - R-H0b now matches FACTS: corner d is −G_D⁺g_D, not F19's d_(1) (F19's d_(1) is on the edge at m 0.99953, unconverged, so by DESIGN O1 it is not d_GN), and F18/F19 are side by side only.
  QUOTE: "All four corners are measured under the one scaling rule, since none of them is F18's or F19's object."
  - **Stale:** "So the task is: ... reusing two measured corners" contradicts this. Fix 2.
  - R-H0c addresses A1's pending item "OH4 against stage 3" (A1_reference_and_ladder.md: "This must be decided before the stage-3 contract") with a proposed decision. That decision is still to be confirmed by the closed admin or the owner, so it is a pre-run condition.
- **R-H5 (not a repeat; Lookups): PASS.** The Lookups section is present. F8 is the earlier split: soapP_b / soapP_L / gn_L / pcgB are essentially the same 2 × 2, with linearised R, one draw and the untuned rate 0.02. The difference is stated (root-test region, tuned rate 0.025, m in place of the batch gradient, all four corners on one scaling rule, two states), and charter §2 ("Older work is redone, not reused") applies. The F8 quote is verbatim (checked against knowledge/soap/FACTS.md F8). No duplicate in active/: A1 stage 3 has no contract yet, and the AF4 item is now correctly "no task yet".
- **R-H6 (theory backing): PASS.** It cites BEST_STEP Theorems 5, 10 and 10.4 and the §7 setting, plus DESIGN O1 and O3. CG iterations are labelled a truncation parameter. The factor 3 is a decision threshold, not a design constant.
- **R-H8 (predictions and cost before the run): PASS.** There are numeric corner ranges and midpoints from the proposer and from theory admin 3, branch probabilities, and the interaction. Cost: 500 GN products × 3 forwards × 4.8e9 ≈ 7.2e12 + 4e12 (root tests) + 4e11 (grids) ≈ 1.2e13 per state, 2.4e13 in total, which I recomputed. Wall time is ≤ 15 min per state. It answers a question the next design needs.
- **R-H10 (compute): FAIL.**
  QUOTE: "About 15 min per state on one lane."
  QUOTE: "Through `bench/runq.sh` with its gate, after a smoke of the exact command (N = 64, 10 CG iterations)."
  - "Lanes" are the per-GPU locks of the interactive node (runq.sh line 10, `RUNQ_LOCK`), and that allocation (62254066) was released at 14:11. No paid allocation exists, and P2 does not say where it runs, or that a new allocation would need the owner's yes.
  - There is no hard time limit for the whole run, only for one root test ("the run stops if one exceeds 60 s").
  - The smoke step is present.
- **R-H13 (reproduction): N/A before the run, but missing from the plan.** P2 never mentions `bench/check_repro.sh` (CLAUDE.md step 3: "Before your first GPU run, run bench/check_repro.sh; it must print REPRO OK"). Fix 3.
- **R-H14 (loop): PASS.** A1 stage 3 is new and nothing moves. A1's STATUS history has no cycle.
- **R-S3 (effort): PASS.** One agent, one script, two states, which avoids a one-state claim (§5.6).

## Fixes
1. **(blocking, R-H10)** Name the host and the limit. Either:
   - (i) "on the GPU of the swarm's one login node (currently login05), through `bench/runq.sh` with the default single lock, under a `timeout` of 45 min for both states, no allocation";
   - (ii) "a new allocation, only after the owner's yes with account, QOS, GPUs and time limit".
   The login GPU had about 3 GB free when checked, so the smoke run must also record peak memory.
2. (R-H0) Change "reusing two measured corners" to "with F18/F19 side by side; all four corners measured".
3. (R-H13) Add "`bench/check_repro.sh` first in the session; it must print REPRO OK".
4. (pre-run condition, R-H0c/R-H5) The OH4 decision ("P2 does not settle OH4") must be confirmed by the closed admin or the owner and recorded before the run, as A1's pending item requires.
5. (flag, not P2's fault) The GPU gate of charter §10 layer 1 is not implemented. `bench/runq.sh` has no GATE check, and `bench/gate_check.py` does not exist. The main agent must check the signed gate record by hand and tell the owner.

# Delta: P2 rev 5 (md5 a0dd19d8de6630f40e90bafd8756aeed), 2026-11-29
R-H00: PASS (unchanged).
- **R-H10: PASS.** The primary is 1 node, 1 GPU, 1 h, from the owner with the account confirmed. The fallback is login05's GPU under the default lock, one state at a time, with a memory check scaled to N = 1024 and a 45-min timeout. The run order is gate, check_repro, smoke (with one timed root test), then the states.
  QUOTE FILE: P2_stage3_decomposition.md
  QUOTE: "**Order:** the gate; `bench/check_repro.sh` printing REPRO OK (CLAUDE.md step 3, R-H13); a smoke of the exact command (N = 64, 10 CG iterations, one timed root test); then θ_150, then θ_500."
  Non-blocking: the Wall line still says "on one lane". Make it "on one GPU".
- **R-H13: N/A before the run.** It is now planned (quote above).
- **R-H0, R-H5: PASS.** The stale line is fixed, and the closed admin's OH4 ruling is cited.
  QUOTE: "**Confirmed by the closed admin** (`held/closed_admin/gate_P2.md`, \"Closed admin ruling: P2 (stage 3) does not settle OH4\")"
  Non-blocking: Lookups line 104 still says "(decided above, to be confirmed)". Make it "confirmed by the closed admin".
- The other items do not change.
ROW: PASS
Other admins (latest notes):
- closed (held/closed_admin/gate_P2.md, delta rev 3): R-H0c NOT_DONE_BEFORE, ROW PASS, OH4 ruling;
- knowledge (held/knowledge_admin/gate_P2.md, delta rev 4): R-H0b PARTLY_MEASURED, ROW PASS (non-blocking: pin the θ_500 state's md5s in the fact);
- theory (held/theory_admin3/gate_P2.md, delta rev 4): R-H0a PARTLY_ANSWERED, prediction recorded, ROW PASS.
Rev 5 changes only the compute plan, the check_repro step and citation text, so none of the three admins' items is reopened.
CONSOLIDATED: ALL_FOUR_PASS (preconditions before GPU time: the new script code-audited, the late-state code committed with its md5s pinned, and the owner's yes plus account for the allocation, or the login05 fallback; the gate record must be checked by hand, since runq.sh has no GATE check)

# Delta: P2 rev 5.1 (md5 5b1463921a42dad6df8e485daacd1b7f), 2026-11-29
I diffed rev 5.1 against rev 5. Only the compute wording changed: the effort line, Wall, the Primary compute line, CHANGES 11 and 15. The Lookups line "(decided above, to be confirmed)" is the proposer's original text. My non-blocking fix to it lived only in my repo copy, which is now replaced by rev 5.1 unchanged. The fix remains non-blocking.
- R-H10: PASS. QUOTE: "**Primary:** one lane (one GPU) of a shared 4-GPU interactive node that also runs P1 and OH1-r3 in its other lanes." The request is made once, with the owner's yes, and the owner confirms the account. The fallback, timeout and run order (check_repro first) are unchanged.
- The other items are not touched.
ROW: PASS
CONSOLIDATED: ALL_FOUR_PASS (same preconditions as above)

# Delta: P2 rev 5.2 (md5 d40099b3a7e38f27ab4fcbf8df7f9fa2), 2026-11-29
I diffed rev 5.2 against rev 5.1. The decision bullet is rewritten, and CHANGES 16 is added.
- R-H00: PASS. QUOTE: "design effort is split between memory and operator in the ratio I : max(O, 0), averaged over the two states."
  - Every outcome maps to a split, so the decision value stands. A factor 2 on I and O is enough for an effort split. No underived constant is decided on; the 3 is now a label.
  - Non-blocking: say what happens if I ≤ 0 and O ≤ 0 at both states (both clauses then apply), and how a state with I ≤ 0 enters the average.
- R-H6: PASS. The underived threshold has been removed from the decision.
- R-H8, R-H10: unchanged, PASS. The predictions are unchanged, now read as splits of about 2.3–4 : 1.
RUN: none recorded yet. The P2 script does not exist; RUN lines are to be added from the committed, code-audited command.
R-H00: PASS
ROW: PASS
CONSOLIDATED: PENDING (waiting for the theory admin's delta on rev 5.2; closed and knowledge ROW PASS, untouched by this change)

# Consolidation: P2 rev 5.2 (md5 d40099b3a7e38f27ab4fcbf8df7f9fa2), 2026-11-29
Checked in the notes themselves:
- P2_theory.md line 98: delta on rev 5.2, then "R-H0a: PARTLY_ANSWERED" and "ROW: PASS" (lines 110–111).
- P2_closed.md line 41: delta on rev 5.2, then "R-H0c: NOT_DONE_BEFORE" and "ROW: PASS" (lines 43–44).
- P2_knowledge.md: R-H0b PARTLY_MEASURED, ROW PASS, on rev 4. Revs 5–5.2 change only compute, check_repro, citation text and the decision rule, none of which is in the knowledge row.
- Active (this note): R-H00 PASS, ROW PASS.
RUN: to be added after the code audit, from the committed command.
R-H00: PASS
ROW: PASS
CONSOLIDATED: ALL_FOUR_PASS (preconditions before GPU time: the new script is code-audited and committed; the late-state code is committed, with the θ_500 md5s pinned; the owner says yes and gives the account for the shared 4-GPU allocation, or the login05 fallback is used; the gate record is checked by hand, since runq.sh has no GATE check)
