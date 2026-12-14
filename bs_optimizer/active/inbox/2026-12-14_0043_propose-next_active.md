# A4 rev 2 (contract of record): which handling choices make `bench/bso.py`'s SOAP differ from published SOAP? (active role, job 20261214-004533_A4_draft_7d4a, HEAD b14d77c)

FOLLOW-UP: C-R1 -> contract bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md

Status: rev 2, unsigned; the contract of record (replaces rev 1, `active/inbox/2026-12-13_A4.md`, and the proposal that stood at this path, commit b14d77c). Changes from rev 1: `bso.py` lines re-cited after the D1 install; the owner-question line brought up to date; the q1.r1 sharing statement; RUN lines. Nothing has run. It needs the four-role audit, a theory prediction and a code audit. Task A4 (marked owner-reviewed by the dispatcher); request C-R1 (`closed/FOLLOWUP_2026-12-01.md` L80–L88). Run labels `a4_smoke`, `a4_ends`, `a4_step`, `a4_switch`.

## Decision (R-H00)
DECISION: when a design keeps per-direction states in SOAP's basis, does it carry them across a basis refresh as published SOAP does (permute, no rotation; `oh1.py` inherits this) or as `bso.py` and THEORY §10.7 do (M∘M rotation)? Second: is one of these handling choices a candidate cause of SOAP's MSE stalls (C-R1 (ii); F14, F15)?
- **Precision:** a factor of 2 on the share of the end gap that each switch accounts for; per step, the sign of each switch's effect on the one-step decrease at 2 SE.
- **Effort: small.** One diagnostic script; under 1 h of login-node GPU.
- **Stop condition:** each switch is labelled by the reading rule, or the endpoint checks fail and no share is read.
- **Limit:** C11 (2026-11-29) judged that no decision changed. What is new since: D1 bears on designs' memory states (C-R1), and the owner opened A4 on 2026-12-13 (`closed/README.md` C11, prompt 60), which answers the C11 owner question.

## Needed? (R-H0)
- **R-H0a theory:** not decided. THEORY §10.7 states the M∘M carry as a truncation; no statement says what either handling does to a step's decrease at a state, and nothing is proved about end loss (BEST_STEP §8).
- **R-H0b knowledge:** published SOAP's ends at these cells are in F1c (3 seeds) and are reused. The `bso.py` variant was measured at seed 5 only (C6 table; `bso_controls_{mse,ce}.json`, commit not recorded). No fact measures any single switch.
- **R-H0c closed:** C6 (the variant as a baseline: closed by charter §4; stays so). C11 (this diagnostic: reopened 2026-12-01). OH1 is closed; this does not reopen it.
- **So the task is:** a measurement of what is not known.

## The differences, from code (`bench/bso.py` md5 9b09d4b0… against `soap.py` md5 d90c23e2…)
| id | choice | published SOAP (switch off) | `bso.py` variant (switch on) |
|---|---|---|---|
| a | first call | no update; `exp_avg` and step count start at call 2 (`soap.py` L153) | updates at call 1 (identity basis) |
| b | basis schedule | `eigh` of call 1's factors, used from call 2; refresh at the end of calls 11, 21, … (L300–L303) | identity for calls 1–10; refresh at the start of calls 11, 21, … from the factors of earlier calls (`bso.py` L164–L165, L261) |
| c | refresh method | one power iteration and QR (L416–L417) | `eigh` in float64 |
| d | v at a refresh (D1) | permuted by sort order, not rotated (L412–L414) | rotated by M∘M (L265–L267) |
| e | v's start (D2) | zero | g², still divided by 1−β2^t (L344, L347) |
| f | eps | lr·√(1−β2^t)/(1−β1^t) · m/(√v+eps) (L170, L180–L182) | m̂/(√v̂+eps) (L348) |

- Under d = published with an `eigh` refresh, the new eigenvectors are taken in descending order so that the permutation is defined.
- Not switches: the variant averages two half-batch gradients (L252); float types of the first `eigh`. They fall in the endpoint residual below.
- **Flop difference (4.78e11 against 3.75e11):** counting rules (`bso.py` L264 charges 14(m³+n³) per refresh; L474 charges 4, and 10 at k = 1; rotation counts also differ). The code recomputes both totals under one rule. No run is needed for this part.

## Runs
Cells: MSE rate 0.02, MSE rate 0.025, CE rate 0.04. Seeds 5, 6, 7. K = 600. TF32 flags and pool md5 logged in every run.
1. **`a4_smoke`** (CPU, login node): a few steps of the harness, all switches off and all on.
2. **`a4_ends`:**
   - harness with all switches off, seed 5, three cells. Check: held-out every 10 steps equals F1c's within 1e-4 relative. A failure stops the task (code fault).
   - `bso.run_bso` unchanged (ARM0), 9 runs.
   - harness with all switches on, 9 runs.
3. **`a4_step`** (per-step causes first; C-R1 step 1): replay published SOAP at the three cells and three seeds. At the same θ and the same gradients, keep one shadow state per switch. At calls 2, 3, 5 and 11, 21, …, 151 print, per switch: |d_shadow − d_pub|/|d_pub|, the cosine of the two steps, and ΔL_F(d_shadow) − ΔL_F(d_pub) on F (2048 sequences, seed 31002), paired per sequence with its SE (THEORY §8(a)). At refresh calls, also |v_rot − v_perm|/|v_perm|. Switch a is read at call 1 (step against no step).
4. **`a4_switch`:** for each switch, published + that one (6 arms) and variant − that one (6 arms), 3 cells × 3 seeds: 108 runs. A cell whose gap (below) does not have one sign at all 3 seeds gets no switch runs.

The per-step readout and the switch runs are both run; neither waits for the other's reading.

**Shared with q1.r1? No.** q1.r1 (`active/inbox/2026-12-13_q1.r1.md`) saves state and optimizer state from its rate-0.02 MSE replays of seeds 5 and 7 at calls 1, 2, 6, 11, 12, 22, 52, 102, on the statement that A4 reads those calls. `a4_step` does not use them and makes its own replay: its shadow states are built online at every call from call 1, it reads calls 2, 3, 5 and 11, 21, …, 151 (past q1.r1's step 102), and it also needs seed 6 at rate 0.02, rate 0.025 at the three seeds with shadows, and CE. The repeated cost is a few published runs of about 13 s each. Neither task waits for the other.

## Reading rule (fixed here; counts are conventions, not tests)
G = end(`run_bso`) − end(F1c published), per cell and seed.
- **Residual check:** |end(all on) − end(`run_bso`)| ≤ 0.1·|G| at every seed. Otherwise the switch list is incomplete in that cell: report the residual, read no share.
- Shares per switch x: s_add = [end(pub + x) − end(pub)]/G; s_drop = [end(var) − end(var − x)]/G.
- **accounts:** seed means of s_add and s_drop both ≥ 0.5, each with one sign at all seeds.
- **no part:** |s_add| and |s_drop| ≤ 0.25 at all seeds.
- otherwise **partial or interaction**. If no switch accounts, the table is reported as it is; no further runs under this contract.
- **D1 decision:** d's per-step ΔL_F contrast beyond 2 SE at refresh calls gives which handling lowers the loss more at those states. Inside 2 SE at all of them: unresolved, and the design keeps §10.7's rotation (the theory's stated truncation).
- **Stalls:** a switch is a candidate cause only if it "accounts" in an MSE cell where published SOAP stalls (F14's pairs). That is not an explanation of the stall.
- A non-finite run is labelled "left R or unclassified" (no ρ is logged) and its share is not read.

## Prediction (R-H8)
Owed by theory at audit: PREDICT lines for the all-off check, the residual and each switch's share, saying which rest on facts only. The proposer adds none.

## New code, cost, run
- `bench/a4_switch.py`: a labelled diagnostic copy of the SOAP class with switches a–f, the shadow readout and the table. It is a stand-in, never a baseline. `bench/run_a4.sh`: provenance block, refusal to write into an existing OUT, stop on a failed check, the per-cell gap rule. `soap.py`, `bso.py`, `yardstick_seq.py` and `series.py` are not edited.
- Cost: about 130 runs of 600 steps at 3.75e11–4.8e11 flops each (about 6e13), plus the replay readout. Published runs took about 13 s each in F1c's log; estimate under 1 h in all.
- Where: login-node GPU through `bench/runq.sh` on the swarm's GPU node, after check_repro REPRO OK and a RUN NOTICE. No Slurm job and no allocation; nothing is billed.
- Outputs: `$SCRATCH/hn_logs/bso_A4/`.

Run order and RUN lines (run in `bs_optimizer/bench/`; minutes and memory are estimates, the smoke measures memory; a later run starts only after the earlier one's pass marker):

RUN: a4_smoke | YDEV=cpu CUDA_VISIBLE_DEVICES= bash run_a4.sh smoke
RUN: a4_ends | YDEV=cuda bash run_a4.sh ends
RUN: a4_step | YDEV=cuda bash run_a4.sh step
RUN: a4_switch | YDEV=cuda bash run_a4.sh switch

## Lookups
- **Theory relied on:** THEORY §8(a) (paired contrasts), §10.7 (state carry, a truncation). No new mathematics.
- **Facts used:** F1c (published ends; MSE labelled preliminary), F14, F15 (1 seed, preliminary); the C6 table (seed 5, preliminary).
- **Assets:** F1c's run files reused. Produced: one fact (variant ends at 3 seeds, per-switch shares, per-step contrasts); `results.json` and the per-step table.
- **Tried before:** C6, C11; proposal A4 v1 (`active/inbox/merged/2026-11-29_worker_A4-v1.md`), never run. Different here: 3 seeds, D1 and D2 added to the four candidate causes, a per-step readout.
- **Movement history:** closed (C11, not created) → active (proposed, C-R1, 2026-12-01) → opened by the owner (2026-12-13). The reason for the move is new (owner rule of 2026-12-01; D1). Stuck loop: no.
