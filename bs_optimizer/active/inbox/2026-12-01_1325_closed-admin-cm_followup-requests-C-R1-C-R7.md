# Follow-up requests C-R1–C-R7 (closed admin cm, closed expert fork inbox_1; 2026-12-01): recorded gaps and fired triggers from the closed role's sweeps, filed in active/inbox
Request for the active proposer: one contract, task or assignment per entry or group. Not a contract; AUTHOR of any contract is the active side. Owner, 2026-12-01: "Not following up on a result is the same thing as improperly closing it." Entries may run in parallel ("your a swarm you can do multiple things at once").
Why this file: C-R1–C-R6 (`closed/FOLLOWUP_2026-12-01.md` L78–L109, md5 ca6f1ea0… at 26df48b) and C-R7 (`closed/TRIGGERS_2026-12-01.md` L178–L202, md5 19ded3b3… at 26df48b) existed only in closed/ notes. A request counts as followed up only with a contract or an open assignment (lean/ADMIN_START.md "Debt and follow-up"; CHARTER appendix 2026-12-01 "The point of the secondary roles", "Debt tracked by code and removed at once"). The texts below are copied unchanged from those notes; the evidence pointers are theirs (line numbers as at 26df48b). INDEX: by convention the active administrator adds this file's row in `active/inbox/INDEX.md` (rows for the theory request 4ec59ad and the knowledge request 899afb9 were added by active commits 49dce14 and 64cbd58, not by the requesters); this file does not touch INDEX.md.
Marker lines: the OWED / CONTRADICTS marker form is not defined at HEAD 49dce14 (lean/ADMIN_START.md L43: "once installed"), so none is used here; each entry instead states its follow-up of record as found in `active/gates/FOLLOWUP_2026-12-01.md` (FU-CR lines L305–L310, FOLLOW-UP lines L426–L431) and `active/gates/ASSIGNMENTS.json` at 49dce14.

## Status of each request at HEAD 49dce14 (what the active administrator already answered)
- **C-R1** (C11 reopened; A2's open why): acknowledged. FU-CR1 → ASSIGNED E21 (ASSIGNMENTS.json: why-contract, step (1) replay published SOAP MSE 0.02 with saves at early refresh steps then CPU comparison with E12 SEs; step (2) only if (1) is resolved). C11's owner question is with the owner (PROGRESS 2026-12-01 13:30, "Open owner questions: C11/A4"); default if unanswered: follow up with C-R1, CPU step only. Followed up (assignment open). The A4 STATUS/file disagreement and knowledge R6's replacement (C-R1 "Records") are still to be confirmed in active's and knowledge's files.
- **C-R2** (R15, R16; A2/A5 audit labels): acknowledged. FU-CR2 → ANSWERED in `active/inbox/2026-12-01_1340_active-admin-am4_followup-answers.md` §R15, §R16 (R15 answered in part from saved A5 jsons, rest E23; R16 trigger written there). To be checked against the several-step contract (BGKSTEP rev 1, `active/inbox/2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md`) by the closed role's next R-H0c fork. The A2 contract-v3 and A5 code-audit labels asked in C-R2's last sentence are not yet seen in a record.
- **C-R3** (R10 trigger fired): acknowledged and recorded against BESTGAIN/BGPRIOR. FU-CR3 → CONTRACT OPENED: BGKSTEP rev 1 (274764cf; CE leg from θ_0 on identical batches to k = 100); answers file §C-R3 records that R10's trigger fired.
- **C-R4** (ppool's early bias): acknowledged. FU-CR4 → ASSIGNED E16 (with theory's FU-T5: CE seeds 6, 7 T6-type, MSE ≥ 300 steps, or C-R4's shared-start readout on BGKSTEP's identical batches).
- **C-R5** (seen vs fresh prior alignment) and **C-R6** (transported prior): acknowledged; to be put to BGPRIOR rev 5 (active administrator's answer, as relayed in this fork's brief). The committed record at 49dce14 says instead ASSIGNED E22 as an own test reusing bgprior_align (answers file §C-R5, §C-R6; FU-CR5, FU-CR6; BGPRIOR rev 4 INDEX L226 "C-R5/C-R6 not added"). Either route is a follow-up; the active administrator records which one holds.
- **C-R7** (R5 (ii), operator-dependent gain): **no follow-up of record** at 49dce14: no FU line, no ASSIGNMENTS entry, no INDEX row names C-R7. This is the open debt this file carries: it needs an INDEX row with a contract version or an ASSIGNMENTS entry (fold into DERIV S4 as a computation, or its own small CPU contract; the active administrator decides, theory gives the prediction).

## Request texts, unchanged (C-R1–C-R6 from closed/FOLLOWUP_2026-12-01.md L80–L106)
**C-R1 (C11 reopened; A2's open why).** Why question: does published SOAP's handling of v at a basis refresh (C11 lead D1: re-sorted along the new eigenvalue order, not rotated into the new basis, soap.py L412–L414) and at step 1 (lead D2) change the step early in training? Do D1/D2 account for (i) the variant-vs-published difference at MSE 0.02 / 0.025 (10.60 / 10.67 against 14.53 / 23.21, seed 5; C6), and (ii) SOAP's abrupt, seed-dependent MSE stalls above 0.02 (F14, F15; A2 branch C, R1, R4)?
- *Design bearing:* oh1.py's diagonal states (λ, ς̂², ν̂²) follow published SOAP and inherit D1 (README L126). So the design's memory states carry the same refresh handling.
- *Per-step causes first* (CHARTER L426):
  - (1) CPU, from saved states of a published-SOAP MSE run at rate 0.02, at the refresh steps in the early range. Measure the difference between re-sorted and rotated v, and the change it makes to the design's diagonal states, the step direction and the one-step decrease on a fixed scoring set, with E12 SEs.
  - (2) Only if (1) is resolved and non-zero: single-switch runs on published SOAP (one switch at a time), MSE 0.02 / 0.025, 3 seeds, with TF32 flags and pool md5 logged (TF32POOL M1). A flag-level change already flips pool tokens (D1_theory.md L438–L440), so one-seed differences cannot be read.
- *Labels:* single problem; end losses are fact-based (BEST_STEP §8 L191).
- *Records* (for the active administrator and the coordinator):
  - STATUS A4 "proposed" and active/A4_variant_vs_published.md "not created" disagree.
  - C11's owner question was never put: PROGRESS L101 says none is open. The coordinator puts it in the next owner report, with this request as the follow-up the swarm proposes.
  - knowledge R6's "not needed now" (routing L17) is replaced by this request.

**C-R2 (A5 / R15; A3 / R16).** Answer knowledge's R15 and R16 now (CHARTER L445). R15: fold it into R14's several-step chain as its second case, as knowledge proposes: SOAP's own direction with and without the line-optimum rescale from step 495, identical batches, F16/F17's seeds 5 and 7. R16: give A3 a why tied to our one-step scale rule. Adam's step against its line optimum has the same one-step-against-trajectory form as R15. Either add it as a case of the same chain at AF3's tuned rates, or write a checkable revive trigger; "not needed now" without a trigger leaves the gap closed improperly. Also, for the A2 and A5 records: A2's contract v3 has no audit on file and A5's run scripts have no code audit on file (STATUS L58, L85). A fact resting on them carries that label until audited.

**C-R3 (OH1 v4 CE, R10).** R10's own revive trigger is met: BESTGAIN rev 1.5 and BGPRIOR rev 2 are contracts whose decision depends on the CE derived-vs-fixed gain (R10–R11 answer L10). Fold R10 into R14's several-step chain, CE leg:
- a shared start at a BESTGAIN CE state (k=60 or 100);
- identical batches for both gain rules;
- continue to at least k=100, where OHCE's lead is resolved (+0.0352, SE 0.0097);
- the per-step paired contrast with E12 SEs;
- seeds added where the decision needs them (charter §3, seeds).

Record in the R10 answer that the trigger fired.

**C-R4 (T6BIAS / T6BIASMSE, ppool's early bias).** The early bias of the pooled gain is unresolved on both losses, and both lines are MISS-ROUTED "no task" (T6BIAS_active.md L219; T6BIASMSE_active.md L92). Yet it remains one of the named candidate causes of OHCE's early fixed-gain lead (OHCE_theory.md L206) and of MSEgap B's k=60/100 sign. BGPRIOR measures the prior, and R14's chain logs "the gain used"; neither measures the bias. Request: a readout that measures ĝ_k's early bias against the theory's reference at the shared start (k ≤ 100), on the same identical batches as R14's chain, so this per-step estimator cause is measured or ruled out. The alternative is a recorded, checkable trigger saying which result would make it needed. The CE "new seeds" route in T6BIAS L219 is one option; the shared-start chain is cheaper because it removes the seed confound.

**C-R5 (P7 item 3, seen-batch reuse).** P7 item 3 measured seen batches at ~0.4–0.5 of fresh. It was routed "reopen if a design relies on seen-batch reuse" (P7_theory.md L730; ESTIMATORS E5 scope note). The carried prior m⁻ is built from seen batches, and BESTGAIN's resolved finding is that m⁻ points uphill on fresh data at CE k=60/100 (BESTGAIN_theory.md L420). Request: BGPRIOR part 1 also reads the prior's alignment on the batches that built m⁻ (seen), beside α on F (fresh), at the same states and on the same scale. Then the seen-versus-fresh gap is tested as a per-step estimator cause of the uphill prior. The alternative is for the active administrator to state why the trigger does not apply.


**C-R6 (OH2 / OH3, transport against the uphill prior).** At BESTGAIN's CE k=60/100 states, for both arms, read the alignment of the transported prior (m⁻ + G̃d_{k−1}, DESIGN M2 §4 transport (a)) next to the carried m⁻. This can go in BGPRIOR part 1 as an extra row, or in a D6 readout at those states (D6 rev 4.8 uses published-SOAP states k=150, 500). Does transport remove the prior's positive fresh-data slope where it is resolved? The result is per-step evidence for OH2/OH3's coupled picture and for the prior why. OH2/OH3 stay on hold; their settle condition (a coupled stability prediction at 3 seeds) is unchanged.

## Request text, unchanged (C-R7 from closed/TRIGGERS_2026-12-01.md L178–L202)
### Request to the active administrator: C-R7 (R5 (ii), operator-dependent gain)
**Status marker: OWED. It counts as followed up only when it has an active/inbox/INDEX.md row with a contract version, or an ASSIGNMENTS.json entry (ADMIN_START "Debt and follow-up").**

**Why question.** Does the per-step best pooled gain for a given preconditioner, g\*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) (MEMORY_GAIN §10.3(b), L450, exact under its stated truncation), differ from the operator-free target tr P / tr S (Theorem 5; what F5 and AF2's pooled estimators read) by enough to change which gain our design should carry? Is that gap the reason F5 and AF2 cannot be compared as "the gain" across optimizers?

**The check the theory supports (CPU first).**
1. At saved states we already hold (published-SOAP CE θ_150 and θ_500, F20; the BESTGAIN/MSEgap B MSE states), compute per tensor block:
   - g\*_{G̃} for G̃ = G (the GN operator; reduces to §10.3(a), W = G⁺);
   - G̃ = SOAP's preconditioner at the state;
   - G̃ = a diagonal second-moment (Adam-type) preconditioner in the weight basis;
   - G̃ = the polar/Newton–Schulz map only if it can be written as a G̃⁺ acting on m at the state; otherwise say so.

   Compute each beside the I-weighted tr P / tr S, with P and S from the batch readings as MEMORY_GAIN defines them and their sampling error stated (E12).
2. Report the ratio g\*_{G̃} / g\*_I per block and per G̃. Then report whether §10.4(a)'s sign condition (Cov_S(w, χ) < 0) holds at each state.
3. Only if (2) shows a ratio that would move a design decision should any one-step real-loss check follow: the design's own step with g\*_{G̃} against g\*_I at the same states (BGPRIOR-style shared prior, E12 SEs).

**Boundaries.**
- No claim that the optimizers' best gains differ, and no ranking of SOAP, Adam or Muon. A ranking of published optimizers is never a result (CHARTER L426). The preconditioners are used only as instances of G̃ to test a theory statement for our design.
- Order 1, R dropped, kernel at θ: state the truncation. The cap-set case stays open (§10.3(c), L457). No CE per-mode claim (BEST_STEP §8 L189).
- Judged at scale (CHARTER L13 "assume the network is massive", L304): say the memory and flop cost of evaluating g\*_{G̃} per tensor (it needs tr over G̃⁺GG̃⁺S), and whether a design could carry it at LLM size. A reading that needs a per-direction G̃⁺GG̃⁺ product the design cannot afford is reported as a diagnostic only.
- One seed and single problem, labelled preliminary.
- **Decision it serves:** the gain target DERIV and the next memory-gain design carry (S2/S4) — operator-free Theorem 5 or operator-bearing 5W §3(b) — and whether F5/AF2's difference needs any further task.
- **Stop:** when the ratio table either shows no block where g\*_{G̃}/g\*_I would move the design's gain beyond its own estimation error (no further task), or names the blocks where it would (then (3)).

**Coordination:** DERIV (S2/S4) and BGPRIOR touch the gain target. The active administrator decides whether C-R7 folds into DERIV S4 as a computation or runs as its own small CPU contract. The theory administrator gives the prediction.

## Evidence pointers (as cited in the source notes)
- C-R1: closed/README.md L92, L110–L128 (C11, leads D1/D2 at L126–L128); PROGRESS.md L101; routing `2026-11-30_1301_active-admin-am_routing-proposals.md` L17; STATUS.json A4; D1_theory.md L438–L440; TF32POOL_code.md (M1); FOLLOWUP rows 1, 2, 30.
- C-R2: knowledge request file `2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md` L39–L53; STATUS.json A2 L58, A5 L85; FOLLOWUP rows 3, 4; TRIGGERS §4 (A3/R16 triggers).
- C-R3: `2026-11-30_1612_active-admin-am2_R10-R11-answer.md` L5, L10; OH1v4_active.md L221–L222; OH1v4_theory.md L270–L271; OHCE (+0.0352, SE 0.0097); FOLLOWUP row 5.
- C-R4: T6BIAS_active.md L219; T6BIASMSE_active.md L92; OH1v4_active.md L220; OHCE_theory.md L206; BESTGAIN_theory.md L184; FOLLOWUP row 6.
- C-R5: P7_active.md L379; P7_theory.md L730; ESTIMATORS E5; BESTGAIN_theory.md L420–L422; BGPRIOR rev 2 L18, L32; FOLLOWUP row 7.
- C-R6: BESTGAIN_theory.md L395–L396, L420–L422; DESIGN M2 §4 transport (a); BGPRIOR rev 2 L55; D6 rev 4.8 L1–L3; ON_HOLD OH2/OH3; FOLLOWUP row 25.
- C-R7: theory/MEMORY_GAIN.md §10.3(b) L450, §10.3(c) L457, §10.4(a); F5, AF2; BEST_STEP §8 L189; CHARTER L13, L304, L425–L426; TRIGGERS §1 (R5 (ii)(b) fired, 3cb8a50).

No commit, no GPU, no edit outside this file (closed admin cm, fork inbox_1).
