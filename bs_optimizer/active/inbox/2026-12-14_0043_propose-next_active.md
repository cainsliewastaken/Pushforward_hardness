# A4 rev 4 (contract of record): which handling choices make `bench/bso.py`'s SOAP differ from published SOAP? (active role, job 20261214-005127_A4_revise_a258, HEAD fd38ef1)

FOLLOW-UP: C-R1 -> contract bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md

Status: rev 4, unsigned; the contract of record (replaces rev 3 at this path). Changes from rev 3: the plan stopped at `a4_smoke` (exit 3), so the three refused runs get new labels `a4_smoke_r2`, `a4_ends_r2`, `a4_step_r2` (`a4_switch` never launched and keeps its label); longer stated minutes; the theory citation is now Lemma 4.5a (former §10.7). Cause: the first launch was killed by the old launcher timeout (450 s, which counted the lock wait and check_repro; `swarm/runs_unstarted.jsonl` L3) and left a non-empty `bso_A4/smoke`; the second launch refused that folder (`node/a4_smoke.log` L2), and `a4_ends` and `a4_step` refused because smoke had not passed. The folder is now `bso_A4/smoke_killed_0232` (not a result). No code change: the installed `run_a4.sh` and `a4_switch.py` are used as reviewed. Nothing is measured. It needs the four-role audit and a theory prediction on the new labels. Task A4 (marked owner-reviewed by the dispatcher); request C-R1 (`closed/FOLLOWUP_2026-12-01.md` L80–L88).

## Decision (R-H00)
DECISION: when a design keeps per-direction states in SOAP's basis, does it carry them across a basis refresh as published SOAP does (permute, no rotation; `oh1.py` inherits this) or as `bso.py` does (M∘M rotation; THEORY Lemma 4.5a)? Second: is one of these handling choices a candidate cause of SOAP's MSE stalls (C-R1 (ii); F14, F15)?
- **Precision:** a factor of 2 on the share of the end gap that each switch accounts for; per step, the sign of each switch's effect on the one-step decrease at 2 SE; for the stalls, a factor of 2 on the share of a stalling run's excess end loss that a switch removes.
- **Effort: small.** One diagnostic script; under 1 h of login-node GPU.
- **Stop condition:** each switch is labelled by the reading rule, or the endpoint checks fail and no share is read.
- **Limit:** C11 (2026-11-29) judged that no decision changed. What is new since: lead D1 bears on designs' memory states (C-R1), and the owner opened A4 on 2026-12-13 (`closed/README.md` C11, prompt 60), which answers the C11 owner question.

## Needed? (R-H0)
- **R-H0a theory:** partly. THEORY Lemma 4.5a gives the M∘M carry as the exact new-basis diagonal of an operator diagonal in the old basis, with off-diagonal parts dropped otherwise (a truncation); no statement says what either handling does to a step's decrease at a state, and nothing is proved about end loss (BEST_STEP §8).
- **R-H0b knowledge:** published SOAP's ends at these cells are in F1c (3 seeds) and are reused. The `bso.py` variant was measured at seed 5 only (C6 table; `bso_controls_{mse,ce}.json`, commit not recorded; DF51, DF52). No fact measures any single switch.
- **R-H0c closed:** C6 (the variant as a baseline: closed by charter §4; stays so). C11 (this diagnostic: reopened 2026-12-01). OH1 is closed; this does not reopen it.
- **So the task is:** a measurement of what is not known.

## The differences, from code (`bench/bso.py` md5 9b09d4b0… against `soap.py` md5 d90c23e2…)
| id | choice | published SOAP (switch off) | `bso.py` variant (switch on) |
|---|---|---|---|
| a | first call | no update; `exp_avg` and step count start at call 2 (`soap.py` L153) | updates at call 1 (identity basis) |
| b | basis schedule | `eigh` of call 1's factors, used from call 2; refresh at the end of calls 11, 21, … (L300–L303) | identity for calls 1–10; refresh at the start of calls 11, 21, … from the factors of earlier calls (`bso.py` L164–L165, L261) |
| c | refresh method | one power iteration and QR (L416–L417) | `eigh` in float64 |
| d | v at a refresh (lead D1) | permuted by sort order, not rotated (L412–L414) | rotated by M∘M (L265–L267) |
| e | v's start (lead D2) | zero | g², still divided by 1−β2^t (L344, L347) |
| f | eps | lr·√(1−β2^t)/(1−β1^t) · m/(√v+eps) (L170, L180–L182) | m̂/(√v̂+eps) (L348) |

- The arms' refresh schedules are defined by call number (published: end of calls 11, 21, …; variant: start of calls 11, 21, …), not from `state["step"]`, so switch a does not move them.
- Under d = published with an `eigh` refresh, the new eigenvectors are taken in descending order so that the permutation is defined.
- Not switches: the variant averages two half-batch gradients (L252); float types of the first `eigh`. They fall in the endpoint residual below.
- **Flop difference (4.78e11 against 3.75e11):** counting rules (`bso.py` L264 charges 14(m³+n³) per refresh; L474 charges 4, and 10 at k = 1; rotation counts also differ). The code recomputes both totals under one rule. No run is needed for this part.

## Runs
Cells: MSE rate 0.02, MSE rate 0.025, CE rate 0.04. Seeds 5, 6, 7. K = 600. TF32 flags and pool md5 logged in every run.
1. **`a4_smoke_r2`** (CPU, login node): a few steps of the harness, all switches off and all on.
2. **`a4_ends_r2`:**
   - harness with all switches off: seed 5 at the three cells, and the three stalling runs of the reading rule. Check: held-out every 10 steps equals F1c's within 1e-4 relative. A failure stops the task (code fault).
   - `bso.run_bso` unchanged (ARM0), 9 runs, plus 2 at (seed 6, rate 0.03) and (seed 5, rate 0.05), MSE. At seed 5 print the difference from DF51/DF52's const-arm ends (10.6034, 10.6712, 1.3502); `bso.py` has changed since those runs.
   - harness with all switches on, 9 runs.
3. **`a4_step_r2`** (per-step causes first; C-R1 step 1): replay published SOAP at the three cells and three seeds. At the same θ and the same gradients, keep one shadow state per switch. Published SOAP refreshes at the END of calls 11, 21, …, after the weight update (`soap.py` L192, L302–L303), so its refreshed state (switches c, d) first acts at calls 12, 22, …; the variant's schedule (switch b) first acts at calls 11, 21, …. At calls 2, 3, 5 and 11, 12, 21, 22, …, 151, 152 print, per switch: |d_shadow − d_pub|/|d_pub|, the cosine of the two steps, and ΔL_F(d_shadow) − ΔL_F(d_pub) on F (2048 sequences, seed 31002), paired per sequence with its SE (THEORY §8(a)). At each refresh also |v_rot − v_perm|/|v_perm|. Switch a is read at call 1 (step against no step).
4. **`a4_switch`:** for each switch, published + that one (6 arms) and variant − that one (6 arms), 3 cells × 3 seeds: 108 runs. A cell whose gap (below) does not have one sign at all 3 seeds gets no switch runs and is reported as "no consistent difference at this cell". **Stall runs, not gated by that rule:** published + x (6 arms) at (seed 6, 0.03), (seed 7, 0.025), (seed 5, 0.05), MSE; up to 18 runs, 6 of them shared with the cell 0.025 runs.

The per-step readout and the switch runs are both run; neither waits for the other's reading.

**Shared with q1.r1? No.** q1.r1 (`active/inbox/2026-12-13_q1.r1.md`) saves state and optimizer state from its rate-0.02 MSE replays of seeds 5 and 7 at calls 1, 2, 6, 11, 12, 22, 52, 102, on the statement that A4 reads those calls. `a4_step_r2` does not use them and makes its own replay: its shadow states are built online at every call from call 1, it reads calls 2, 3, 5 and 11, 12, …, 151, 152 (past q1.r1's step 102), and it also needs seed 6 at rate 0.02, rate 0.025 at the three seeds with shadows, and CE. The repeated cost is a few published runs of about 13 s each. q1.r1's O_v also measures a v-handling effect on the rate-0.02 MSE runs, against v recomputed from the stored gradients in the current basis; switch d compares permuted with M∘M-rotated v. Neither task waits for the other.

## Reading rule (fixed here; counts are conventions, not tests)
G = end(`run_bso`) − end(F1c published), per cell and seed.
- **Residual check:** |end(all on) − end(`run_bso`)| ≤ 0.1·|G| at every seed. Otherwise the switch list is incomplete in that cell: report the residual, read no share.
- Shares per switch x: s_add = [end(pub + x) − end(pub)]/G; s_drop = [end(var) − end(var − x)]/G.
- **accounts:** seed means of s_add and s_drop both ≥ 0.5, each with one sign at all seeds.
- **no part:** |s_add| and |s_drop| ≤ 0.25 at all seeds.
- otherwise **partial or interaction**. If no switch accounts, the table is reported as it is; no further runs under this contract.
- **Lead D1 decision:** d's per-step ΔL_F contrast beyond 2 SE at calls 12, 22, …, 152 (the first step after each refresh) gives which handling lowers the loss more at those states. Resolved with opposite signs across calls or cells: mixed, unresolved. Inside 2 SE at all of them: unresolved. Unresolved: a design on this basis uses Lemma 4.5a's rotation (the theory's stated truncation; `bso.py` does, `oh1.py` permutes). The contrast is on SOAP's v; carrying the reading to a design's states (λ, s2, n2) is an assumption.
- **Stalls (read per run, not per cell):** F14's three stalling runs, each with its excess S over the pair's fine run (F1c ends): (seed 6, 0.03), S = 25.5671 − 8.7015 = 16.8656; (seed 7, 0.025), S = 27.1079 − 12.0001 = 15.1078; (seed 5, 0.05), S = 65.3068 − 11.1451 = 54.1617. r_x = [end(F1c published) − end(pub + x)]/S. r_x ≥ 0.5 (a convention, factor 2): x is a candidate cause of the stall in that run; otherwise not in that run. Also print end(pub + x) − end(pub) and its share of that run's G, with G. One run per (seed, rate): preliminary. A candidate is not an explanation of the stall.
- A non-finite loss is THEORY §6.1 class (ii), arithmetic or code (on this network a finite real step cannot give one): it is found and fixed before that arm's result is used. A finite rise of the loss is labelled "left R or unclassified" (no ρ is logged).

## Prediction (R-H8)
Owed by theory at audit: PREDICT lines for the all-off check, the residual and each switch's share, saying which rest on facts only. The proposer adds none.

## New code, cost, run
- `bench/a4_switch.py`: a labelled diagnostic copy of the SOAP class with switches a–f, the shadow readout and the table. It is a stand-in, never a baseline. `bench/run_a4.sh`: provenance block, refusal to write into an existing OUT, stop on a failed check, the per-cell gap rule. `soap.py`, `bso.py`, `yardstick_seq.py` and `series.py` are not edited.
- Cost: at most about 146 runs of 600 steps at 3.75e11–4.8e11 flops each (about 6e13), plus the replay readout. Published runs took about 13 s each in F1c's log; estimate under 1 h in all.
- Where: login-node GPU through `bench/runq.sh` on the swarm's GPU node, after check_repro REPRO OK and a RUN NOTICE. No Slurm job and no allocation; nothing is billed.
- Outputs: `$SCRATCH/hn_logs/bso_A4/`.

Run order and RUN lines (run in `bs_optimizer/bench/`; stated minutes 15, 20, 20, 60, the kill limit being 1.5 times them; memory is an estimate; a later run starts only after the earlier one's pass marker):

RUN: a4_smoke_r2 | YDEV=cpu CUDA_VISIBLE_DEVICES= bash run_a4.sh smoke
RUN: a4_ends_r2 | YDEV=cuda bash run_a4.sh ends
RUN: a4_step_r2 | YDEV=cuda bash run_a4.sh step
RUN: a4_switch | YDEV=cuda bash run_a4.sh switch

## Lookups
- **Theory relied on:** THEORY §8(a) (paired contrasts), Lemma 4.5a (state carry across a refresh). No new mathematics.
- **Facts used:** F1c (published ends; MSE labelled preliminary), F14, F15 (1 seed, preliminary); DF51, DF52 (the C6 table: variant ends, seed 5, preliminary).
- **Assets:** F1c's run files reused. Produced: one fact (variant ends at 3 seeds, per-switch shares, per-step contrasts, stall readings), labelled single problem, the switch harness a stand-in, MSE preliminary; `results.json` and the per-step table.
- **Tried before:** C6, C11; proposal A4 v1 (`active/inbox/merged/2026-11-29_worker_A4-v1.md`), never run. Different here: 3 seeds, leads D1 and D2 added to the four candidate causes, a per-step readout.
- **Movement history:** closed (C11, not created) → active (proposed, C-R1, 2026-12-01) → opened by the owner (2026-12-13). The reason for the move is new (owner rule of 2026-12-01; lead D1). Stuck loop: no.
