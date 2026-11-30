# T-b (rev 2.2): at the tuned pair, which parameter group carries Muon's one-step decrease at Muon's own scale? (rev 2.2, AUTHOR active_admin:am (fork, proposer), 2026-11-30)
RULES_AT: 1919c28 HEAD: f4e00a4 FRAME_DIFF: read
**Why question:** Muon's end loss moves with the auxiliary Adam rate (embeddings, output head, LayerNorm) far more than with lr_M: by 0.19 on CE (1.4028 → 1.2105) and 10.01 on MSE (13.4774 → 3.4709), against at most 0.1045 and 3.26 for lr_M; the two grids differ in span (MF1; P6 rev 7.1 L7–L8). At the tuned pair, which group's part of Muon's actual step carries the one-step decrease, and how good is each part's direction against the order-1 ray restricted to its group? This is a partial answer to R8: it explains the step at one pair; the rate dependence over training stays open (F17: one-step decreases do not predict end-loss effects here).
Status: rev 2.2 (text fixes) of rev 2.1 `active/inbox/2026-11-30_T-b-muon-group-split-rev2.1.md` (bd693528…), itself of rev 2 `active/inbox/2026-11-30_T-b-muon-group-split-rev2.md` (fbb1131a…), itself rev 2 of `active/inbox/2026-11-30_T-b-muon-group-split.md` (6da1cc4c…); notes `active/gates/notes/Tb_*.md`. Answers R8 in part (`active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md`). **Starts only after MF3 exists with a settled rate pair** (P6 rev 7.1, signed); otherwise it does not run and returns to the coordinator.

## Restatement
Goal: the highest accuracy per flop the theory allows, no bar (charter §1); Muon is a reference point measured to understand why it works (L11, L392: no rankings). Reference: the order-1 ray −G_D⁺g_D restricted to each group (a stand-in for the order-1 part of the full-data best step, never d*). Stage: charter §3 stage 3, feeding stage 4. The split is a measurement of one step, not a theory result.

## Decision (R-H00)
- **Next decision:** whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
- **Outcome → decision**, per loss, from the s = 1 shares (below):
  - (a) aux share ≥ 0.5 at both states **and** d_a's fraction of r_a (scale removed) ≥ 0.5: the non-matrix group carries Muon's decrease with a good direction. Open a design task whose first step measures OH1 v4's step at the same split; no per-group rule is adopted from T-b alone (1 seed; F17). The fraction is read only where r_a is converged (order-1 decrease changes by < 20% from 64 to 250 iterations, i.e. not labelled "against an unconverged ray") and d_a's line optimum is not cap-set; where it cannot be read, the fraction condition is undecided and the outcome on that loss is (c).
  - (b) aux share < 0.3 at both states: R8's dependence is not a one-step group effect at the tuned pair. No per-group design task; R8's end-loss part stays open.
  - (c) otherwise: recorded as a fact; no task.
  - **Thresholds:** a share whose 90% bootstrap interval (F's per-sequence bootstrap) contains 0.5 (for (a)) or 0.3 (for (b)) is not placed on either side; the outcome on that loss is (c).
- **Precision:** each s = 1 share to ±20%; a share whose interval straddles 0.5 or 0.3 reads as (c) (Thresholds above), so the outcome is always defined.
- **Effort: small to medium.** One script on F20's pipeline (`bench/a1s3_split.py` dd0ce4ed…) plus a group mask (new code, code-audited); 4 states; ≈ 6 min of one lane.
- **Stop condition:** per loss, at k = 150 and 500 of MF3's pair (seed 5): the s = 1 shares and interaction, each part's s_line and scale-removed fraction with bind flags, the solve residuals; (a), (b) or (c). If the two states' shares differ by more than 20%, one more state (k = 300) per loss, and nothing more.

## Needed? (R-H0)
- **R-H0a: NOT_ANSWERED.** A per-group split at a state is a computation like F20's; BEST_STEP decides nothing per group, and nothing about the end loss (L191).
- **R-H0b: NOT_MEASURED** per group. MF1 (end losses only; "not a tuned Muon"); MF3 pending (P6 rev 7.1's aux grid measures end loss against the aux rate, not the step by group); F20 (SOAP, not per group). No per-group row in knowledge/, RUNS.md or held/.
- **R-H0c: NOT_DONE_BEFORE.** P6 measures rates only. Nothing closed or on hold.
- **So the task is:** a computation at fixed states of a reference optimizer's step, split by parameter group.

## Method
- States: published Muon (`muon.py` 94073fa1…, unmodified; `run_muon`, `bench/bso.py` L521) at MF3's pair per loss, seed 5; one 600-step replay per loss serves both states; the replay matches MF3's logged held-out values at steps 10 and 20 to 1e-6.
- Groups (charter §4's split, as P6): μ = the 2-D matrices Muon updates; a = the auxiliary Adam group. Muon's step d = θ_{k+1} − θ_k is captured from `run_muon`; d_μ = P_μ d, d_a = P_a d (so d = d_μ + d_a).
- **Shares at Muon's scale (s = 1):** share_μ = dec(d_μ)/dec(d), share_a = dec(d_a)/dec(d), interaction = dec(d) − dec(d_μ) − dec(d_a), all on F (2048 sequences, seed 31002); errors from F's per-sequence bootstrap.
- **Direction quality, scale removed** (reported separately, labelled so): each of d, d_μ, d_a, r_μ, r_a at its line optimum on A (1024 sequences, seed 31021) inside {ρ̂₃₂ > 1} [truncation: finite K = 32, root-test estimate of R] with the 0.999·ρ̂₃₂ guard, scored on F; each part's s_line; fractions dec(d_x at s_line)/dec(r_x). Bind flag per direction and state (s_line against 0.999·ρ̂₃₂); every capped value labelled "cap-set, E8: ray length inside the estimate, not operator quality".
- **Restricted rays:** r_x = −(G_D)_{xx}⁺ g_{D,x} with (G_D)_{xx}u = P_x G_D P_x u and g_{D,x} = P_x g_D (in range((G_D)_{xx}), so E9's projection is a no-op) [stand-in: order 1; block restriction]; solver `stepgap.cg` (`bench/stepgap.py` L94), 250 iterations [truncation: iteration count], snapshots at 64 and 250.
- **Solve error against ±20% (R-H2a):** at order 1 the iterate's decrease is at most the ray's, so a fraction against the iterate is biased upward. Report each solve's relative residual and order-1 decrease at 64 and 250 iterations; where the decrease changes by more than 20% between them, the fraction is labelled "against an unconverged ray (residual r)". That change is a convergence indicator, not an error bound. The s = 1 shares decide (b) and (c) without the rays; (a) also uses the fraction of r_a, and only where r_a is converged and d_a's line optimum is not cap-set (Decision).
- Non-finite values are classified per ESTIMATORS E10 item 5: class (i) "left R or unclassified" unless the step is shown inside R (inside {ρ̂₃₂ > 1} is not shown inside R; Muon's s = 1 step is not capped). A non-finite value after a finite real step is arithmetic on this bench (E10 L102), and the fault is found and fixed before any result of that code is used.
- Per direction at s = 1, log whether 1 < 0.999·ρ̂₃₂; an s = 1 share whose direction has ρ̂₃₂ ≤ 1 is labelled "Muon's step left the estimate (E10 class (i), unclassified)": a reading of the real loss outside the estimated region, a fact about Muon's step, not about the theory.

## Predictions (Theory admin: in its note. Proposer, fact-based, not theory)
- s = 1: aux share ≥ 0.5 at k = 150 on MSE (55%); 0.2–0.5 on CE (50%); |interaction| < 0.2·dec(d) (60%).
- Outcome (a) on MSE (40%), (b) on CE (35%), otherwise (c). Non-finite values 0 (90%).

## Cost (series_flops; FLOP_RULING 2026-11-30)
- Per state: 2 restricted solves × 3.6e12 (P7 rev 3's ref solve) = 7.2e12; 5 line-searched directions × (three root tests 1.65e12 + 25 line forwards 1.2e11) = 8.85e12; 3 s = 1 scores on F ≈ 2.9e10 → ≈ 1.61e13.
- 4 states ≈ 6.43e13; 2 replays (one per loss) × 3.1e11 = 6.2e11. **Total ≈ 6.5e13 flops** (+1.6e13 per extra state); ≈ 6 min at 5.6e-12 s/flop (364 s). Timeout 30 min.
- **Compute:** one lane of an owner-approved allocation; the current node's approval does not name T-b, so a new allocation needs the owner's yes. runq with GATE.

## Pre-run checks
REPRO OK; the replay check; **group-mask precondition** (code audit and the theory master's R-H1b trace): (G_D)_{xx}u = P_x G_D P_x u on input and output, g_{D,x} = P_x g_D, d captured from `run_muon` and split by P_μ, P_a with d_μ + d_a = d to 1e-6; a smoke of the exact command at one state printing the group norms of d, the s = 1 shares, the bind flags and the solves' residuals at 64 and 250; gate record `active/gates/notes/Tb_*.md`.

## Lookups
- **Theory:** DESIGN O1, O3, O4; ESTIMATORS E8, E9, E10; BEST_STEP Theorem 10.4 (the reference's case), L191. New mathematics: none.
- **Facts:** MF1, MF3 (pending); F20; F17 (one-step does not predict end loss); AF4. Produced: "Muon's one-step decrease split by parameter group at s = 1, 2 states per loss (1 seed, preliminary)", to `knowledge/inbox/`.
- **Tried before:** none per group; F20 (SOAP, not per group); P6 (rates). **Different:** the split of Muon's actual step by group. **Why it can change the answer:** outcome (a) opens a measured design task; (b) answers R8's step-level part provisionally (1 seed; a fact with caveats).
- **Movement:** new item. Stuck loop: no.

## Labels
1 seed, 2 states per loss, preliminary; restricted rays are stand-ins; cap-set labels; one-step readings only; a partial answer to R8.

## CHANGES (rev 1 → rev 2)
1. theory R-H1 (fix 1) and active R-H00 fix 2: shares and interaction at Muon's s = 1; line-optimum values reported separately as "direction quality, scale removed" (Method).
2. theory R-H1/E8 (fix 2): bind flag per direction; capped values labelled per E8 (Method).
3. theory R-H2a (fix 3): bias direction stated; residual and order-1 decrease at 64 and 250; "unconverged ray" label; solver named `stepgap.cg` (Method).
4. theory R-H1b: group-mask and step-capture precondition with its code-audit item (Pre-run checks).
5. theory fix 4 and active R-H8: five line-searched directions, two replays; total ≈ 6.5e13 flops (theory's 6.4e13 omits the replays) (Cost).
6. active R-H00 fix 1: outcome → decision map (a)/(b)/(c) (Decision).
7. knowledge K1 (soft R-S2): F17 cited; stated as a partial answer to R8 at one pair (Why, Lookups, Labels).
8. knowledge T1 and active non-blocking: MSE effect in one unit (differences) and the grid spans noted (Why).
9. closed non-row notes: ρ̂₃₂ truncation label; non-finite classified per E10 item 5 (Method). Routing rev 3's "after MF2" (active non-blocking) belongs to the routing file, not here.

## CHANGES (rev 2 → rev 2.1, text only; delta notes on fbb1131a…)
1. closed R-H9: "closed"/"closes" for outcome (b) → "answered provisionally (1 seed, preliminary; a fact with caveats)" (Decision L10, Lookups).
2. closed R-H0p item 5: non-finite values → E10 class (i) "left R or unclassified" unless shown inside R; arithmetic fault fixed before use (Method).
3. theory N1: (a)'s ray fraction read only where r_a is converged; otherwise (c); the "rays do not decide" sentence corrected (Decision (a), Method).
4. active N1: (a) and the solve-error sentence made consistent; the fraction also gated on d_a's line optimum not being cap-set (Decision (a), Method).
5. active N2: a share whose 90% interval straddles 0.5 or 0.3 reads as (c) (Decision, Thresholds; Precision).
6. theory N2 (label, non-blocking): per-direction log of 1 < 0.999·ρ̂₃₂ at s = 1 and the "left the estimate" label (Method).

## CHANGES (rev 2.1 → rev 2.2, text only)
7. active text check on bd693528 (Tb_active.md, last section): Decision (a) reordered: (a)'s reading and action first, the fallback to (c) last, so "Open a design task" belongs to (a) only (L14: (c) opens no task).
8. closed confirmation on bd693528 (Tb_closed.md, non-blocking): the no-real-singularity citation ESTIMATORS L101 → L102 (Method).
