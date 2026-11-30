# T-b (rev 1): which parameter group carries Muon's one-step decrease, and how far each group's step is from its own order-1 ray (rev 1, AUTHOR active_admin:am (fork, proposer), 2026-11-30)
RULES_AT: 1919c28 HEAD: 4bcbb31 FRAME_DIFF: read
**Why question:** Muon's end loss moves with the rate of the groups Muon does not handle (embeddings, output head, LayerNorm: the auxiliary Adam group) far more than with lr_M: by 0.19 on CE and about 3.9× on MSE against at most 0.1045 / 3.26 for lr_M (MF1, P6 rev 7.1 L7–L8). Why: which group's step carries the one-step decrease, and how far is each group's step from the full-information order-1 ray restricted to that group?
Status: from routing proposals rev 3 T-b (d28a77f; checked CONFIRMED), answering the knowledge admin's R8 (`active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md`). For the four admins. **Starts only after MF3 exists with a settled rate pair** (P6 rev 7.1, `active/inbox/2026-11-30_P6-muon-rev7.1.md`, signed ALL_FOUR_PASS); if P6 reports "not located" or "not settled", T-b does not run and returns to the coordinator.

## Restatement
Goal: the highest accuracy per flop the theory allows, no bar (charter §1); Muon is a reference point measured to understand why it works (L11, L392: no rankings). Reference: the full-data best step's order-1 decrease, via the order-1 ray −G_D⁺g_D (F20's corner-d object, a stand-in, never d*). Stage: charter §3 stage 3 (why an existing optimizer works), feeding stage 4.

## Decision (R-H00)
- **Next decision:** whether our design treats the non-matrix tensors (embedding, head, LayerNorm) with their own operator/memory rule or with the same per-tensor rule as the matrices (OH1 v4 and later designs apply one rule to all tensors).
- **Precision:** each group's share of the one-step decrease to ±20% (enough to name the dominant group).
- **Effort: small to medium.** One script from F20's pipeline (`a1s3_split.py` dd0ce4ed…) with a group mask; 4 states; ≈ 6 min of one lane.
- **Stop condition:** per loss, at 2 states of tuned Muon (k = 150 and 500, MF3's pair, seed 5): each group's share of the one-step decrease, the interaction term, and each group's fraction of its own restricted order-1 ray's decrease, each ±20%, with the dominant group named. If the shares at the two states differ by less than 20%, stop; otherwise one more state (k = 300) per loss, and nothing more.

## Needed? (R-H0)
- **R-H0a: NOT_ANSWERED.** A per-group split at a state is a computation like F20's; the theory does not decide which group dominates. Nothing about the end loss is claimed (BEST_STEP L191).
- **R-H0b: NOT_MEASURED** per group. MF1 (end losses only; "not a tuned Muon"); MF3 (pending, P6 rev 7.1); F20 (SOAP's information/operator split, not per group). No per-group measurement exists in knowledge/, RUNS.md or held/.
- **R-H0c: NOT_DONE_BEFORE.** P6 measures rates only. Nothing closed or on hold.
- **So the task is:** a computation at fixed states of a reference optimizer's step, split by parameter group.

## Method
- States: published Muon (`muon.py` 94073fa1…, unmodified, `run_muon`) at MF3's pair per loss, seed 5, replayed bit-exact; replay checked against MF3's logged held-out values at steps 10 and 20 to 1e-6.
- Groups: μ = the 2-D matrices Muon updates; a = the auxiliary Adam group (charter §4's split, as P6).
- Directions per state: Muon's full step d; d_μ (aux part zeroed); d_a (Muon part zeroed); the restricted rays r_μ = −(G_D)_{μμ}⁺ g_{D,μ} and r_a likewise [stand-in: order 1; restriction to one group's block of G_D; CGLS 250 iterations, E9 projection, residual logged].
- Each direction at its line optimum on A (1024 sequences, seed 31021) inside {ρ̂₃₂ > 1} with the 0.999·ρ̂₃₂ guard (labelled cap-set), scored on F (2048, seed 31002), as F20. Also Muon's actual step at s = 1.
- Shares: dec(d_μ)/dec(d), dec(d_a)/dec(d), interaction dec(d) − dec(d_μ) − dec(d_a); fractions dec(d_μ)/dec(r_μ), dec(d_a)/dec(r_a). Errors: F's per-sequence bootstrap.

## Predictions (Theory admin: in its note. Proposer, fact-based)
- The auxiliary group carries ≥ 50% of the one-step decrease at k = 150 on MSE (55%) and less on CE (55%).
- d_a reaches a larger fraction of r_a than d_μ of r_μ at k = 500 (50%).
- Non-finite values 0 (90%).

## Cost (series_flops; FLOP_RULING 2026-11-30)
- Per state: 2 restricted solves × ≈ 3.6e12 (P7 rev 3's (ref) solve) + 4 directions × (three root tests ≈ 1.65e12 + 25 line forwards ≈ 1.2e11) ≈ 1.4e13. 4 states ≈ 5.7e13; replays 4 × 3.1e11 (600-step Muon run, P6 rev 7.1 L36) ≈ 1.2e12. **Total ≈ 5.8e13 flops** (+1.4e13 per extra state); ≈ 6 min at 5.6e-12 s/flop. Timeout 30 min.
- **Compute:** one lane of an owner-approved allocation (new allocations need the owner's yes), runq with GATE.

## Pre-run checks
REPRO OK; the replay check; a smoke of the exact command at one state printing the group norms of d, the shares and the restricted solves' residuals; code audit and the theory master's R-H1b trace of the group mask; gate record `active/gates/notes/Tb_*.md`.

## Lookups
- **Theory:** DESIGN O1, O3, O4; ESTIMATORS E8, E9, E10; BEST_STEP Theorem 10.4 (the reference's case), L191. New mathematics: none.
- **Facts:** MF1, MF3 (pending); F20; AF4. Produced: "Muon's one-step decrease split by parameter group at 2 states per loss (1 seed, preliminary)", to `knowledge/inbox/`.
- **Tried before:** none per group; F20 (SOAP, not per group); P6 (rates). **Different:** the split by group explains R8's rate dependence at the step level. **Why it can change the answer:** if one group carries the decrease, a per-group rule is a design decision with a measured basis.
- **Movement:** new item. Stuck loop: no.

## Labels
1 seed, 2 states per loss, preliminary; restricted rays are stand-ins; cap-set labels; one-step readings only.
