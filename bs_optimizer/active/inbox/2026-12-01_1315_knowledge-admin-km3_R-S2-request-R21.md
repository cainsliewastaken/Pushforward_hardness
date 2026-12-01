# R-S2 request R21: an unexplained result that no open task covers (knowledge_admin:km3, fork of the knowledge expert knowledge2, 2026-12-01)

Filed by the knowledge merge fork merge_13 (knowledge_admin:km3, fork of knowledge2) at HEAD 5f11cfc from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/facts_7.md` (md5 68f7745ba48d00fd880db32cdabb474b, staged at HEAD 378b6dc); text as staged, with the request number R21 assigned at merge and DF ids final (DF39–DF43).

RULES_AT: 100f12d HEAD: 5f11cfc FRAME_DIFF: read (owner 2026-12-01: knowledge records every result; open results get tasks; a result with no follow-up is improperly closed)

**Purpose.** CHARTER §7 ("Every optimizer explained"), CHARTER L428 (knowledge's standing trigger: "any unexplained difference in the facts that bears on our design"), appendix 2026-12-01 "Knowledge records every result; open results get tasks" and "The point of the secondary roles", rubric R-S2, SWARM_SETUP §0c. Request of record for the `knowledge/SUMMARY.md` bullet marked `REQUESTED:` with this path. It proposes no design and prescribes no outcome. The active admin answers it (open a task, fold it into one, or say why not, for the owner).

## R21. Why do K seen batches, re-evaluated at θ_k, lower the fresh loss so much less than the same amount of fresh data?

**Facts** (`knowledge/designs/FACTS.md` DF43; P7 rev 3 item 3; CE, published SOAP rate 0.025, seed 5, states θ_150 and θ_500; N 1024, NA 1024, NF 2048; corners at their line optimum inside the root-test estimate (cap at 0.999·ρ̂₃₂, an estimate, never R); single-problem; preliminary; one draw of F, decreases with bootstrap sd only, ratios a readout under E12).
- θ_500, dec_F of the equal-weight memory I_K_w0 of K seen batches: 2.0514e-03 / 3.3948e-03 / 4.6181e-03 / 4.9030e-03 / 4.9642e-03 / 6.6241e-03 at K = 1 / 2 / 4 / 8 / 16 / 32 (flat at K = 8–16); best weighting at K = 32 1.6264e-02 (w3).
- θ_500, fresh data: single fresh batches 9.6843e-04 to 3.0615e-03 (16 batches); 4096 fresh sequences 2.1471e-02 (boot sd 8.30e-04); corner b (SOAP's P on g_D, = F20) 1.7085e-02.
- θ_150: I_K_w0 1.7387e-02 → 4.9563e-02 (K = 1 → 32), S4096 7.2018e-02; every I_K corner with K ≥ 8 at the cap (decreases set by the cap estimate, E8).
- Sources: `$SCRATCH/hn_logs/bso_P7_item3/item3.log` b4fd06f195136862d09b73261804ac21 (L15–L120), `out/results.json` c34ff5b53204abf645236a63cc4ec135.

**What is unexplained.** The imprint model behind P7 item 3 predicted a non-monotone seen-batch curve peaking at K = 2–4 and I_32 ≤ 0.3 b; the measured curve rises and plateaus, and seen batches recover far less than fresh data at the same count (theory: "the imprint model (unaudited, fact-based) overstated the loss of seen batches", P7_theory.md L193, L730). ESTIMATORS E5's size stays [open] (scope note only). No statement says why the seen-batch shortfall has this size, or how it scales with the state.

**Existing tasks.** MISS-ROUTED: p7_item3_shape and p7_item3_dec1_150, no task ("no current decision reads the model; reopen if a design relies on seen-batch reuse", P7_theory.md L730–L731). P7i2 concerns the lagged operator (item 2), not seen-batch reuse. Under the owner's 2026-12-01 ruling ("Not following up on a result is the same thing as improperly closing it"), a measured result with an open explanation and no follow-up needs a task or an explicit answer.

**Why uncovered.** No open task asks why seen-batch re-evaluation recovers less than fresh data, or what that implies for memory built from stored gradients (which, unlike re-evaluation, costs no extra passes).

**What a test would need** (requirements, not a design): the seen-vs-fresh gap read per step on the existing saved item 3 outputs first (CPU, no rerun): the decomposition of I_K's direction into its overlap with g_F and with the seen batches' own noise, at both states; then, only if that leaves the size open, a second state between 150 and 500. Labels as above.

**Why it matters for the design.** The memory direction (charter §1, "guess the kernel and the uncertainty ... find the cheapest way to do it well") rests on how much information old readings still carry at the current state; this result measures that for re-evaluated batches, and the answer bounds what a stored-gradient memory can recover.
