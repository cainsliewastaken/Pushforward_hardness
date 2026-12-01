# R-S2 request R22: an unexplained difference that no open task tests (knowledge_admin:km3, fork of the knowledge expert knowledge2, 2026-12-01)

Filed by the knowledge merge fork merge_13 (knowledge_admin:km3, fork of knowledge2) at HEAD 5f11cfc from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/facts_8.md` (md5 fb18af7d7879b4dafb498f4a29b86762, staged at HEAD 378b6dc); text as staged, with the request number R22 assigned at merge and DF ids final (DF44–DF48).

RULES_AT: 100f12d HEAD: 5f11cfc FRAME_DIFF: read (owner 2026-12-01: knowledge records every result; open results get tasks; a result with no follow-up is improperly closed)

**Purpose.** CHARTER §7 ("Every optimizer explained"), CHARTER L428 (knowledge's standing trigger), appendix 2026-12-01 "Knowledge records every result; open results get tasks" and "The point of the secondary roles", rubric R-S2, SWARM_SETUP §0c. Request of record for the `knowledge/SUMMARY.md` bullet marked `REQUESTED:` with this path. It proposes no design and prescribes no outcome. The active admin answers it (open a task, fold it into one, or say why not, for the owner).

## R22. Why does OH1-r3's per-step pooled gain (arm 9) end above OH1 v2's fixed gain at CE, and is the cause the per-step pool's estimator floor?

**Facts** (single-problem, CE; preliminary).
- `knowledge/designs/FACTS.md` DF46 (OH1-r3 diag arm 9, gain = pool, seed 5, 1 seed): end/floor 1.3741; logged pooled gain run mean 0.1723, 0.267 at k = 100, below 0.15 at 24 of 50 checkpoints after k = 100, min 0.033 (`bso_OH1_v3_ce/ce_s5_a9.json` ee4f972e…).
- OH1 v2's fixed-gain (0.1) jvp + xfit arm, seed 5: 1.3321 (`knowledge/RUNS.md` L137; a different contract and settings, so not like for like).
- OH1 v4 arm 3 (gain = pool, per-step, two-halves reading) vs arm 1 (ppool, 31-dof xsep reading), CE seed 5: 1.3681 vs 1.3359, late gain medians 0.119 vs 0.096 (theory/ACCOUNTS.md (4) item 3, citing OH1v4_theory.md L225–L226; confounded by the noise reading).
- MEMORY_GAIN Prop. 6: the per-step pool's clip bias is bounded by ½√v_pool, a floor that time-averaging removes; N_eff is not logged (MEMORY_GAIN.md L265).

**What is unexplained.** theory/ACCOUNTS.md (4), re-assessment of 2026-12-01, retired the M4-decay reading and attributes arm 9's late gap, as "a facts-based reading, 1 seed and not validated", to the per-step pool's estimator floor; the remaining prior-m⁻ question is BGPRIOR's. The floor attribution itself has no test.

**Existing tasks.** BGPRIOR (contract_pending_audit) and BGKSTEP (contract_pending_audit) test the prior m⁻ and several-step behaviour at OH1 v4's ppool / const arms; neither runs the per-step pool or measures its floor. OH1-r3 RUN lines are not to be run (STATUS OH1). **Partial cover, not counted as cover.**

**What a test must contain** (requirements, not a design): (1) the per-step pool's clip floor measured where it acts: N_eff (or v_pool) per step along a saved pool-gain trajectory, or from the saved json where the readings allow it (CPU first); (2) a like-for-like contrast that changes only the gain's time averaging (per-step pool vs windowed pool with the same noise reading), so the two-halves / xsep confound of OH1 v4 arm 3 is removed; (3) labels stated before: seeds (one is preliminary), states, single problem; end losses fact-based (BEST_STEP §8 L191); per-step causes first (CHARTER L426).

**Why it matters for the design.** The memory design's gain estimator (ppool) is chosen over the per-step pool on the strength of this attribution; if the floor is not the cause, the late gap of a pooled gain is unexplained and the same gap could sit in ppool's own late phase (late gain medians 0.095–0.120, ACCOUNTS (4) item 1).

**Also for the theory admin (not part of the request):** the "0.15–0.27 after k = 100" wording in ON_HOLD L50, OH1r3_theory.md L136, ACCOUNTS L44/L48 and MEMORY_GAIN L265 does not match the json (24 of 50 checkpoints below 0.15, min 0.033).
