# Muon: what has been computed

**Optimizer (to be fixed by the first fact, task P6):** published Muon, `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b (checked by the knowledge admin, 2026-11-29; matches charter §4's 94073fa1…, upstream commit f98f1cacc026), unmodified. Charter §4: Muon on the 2-D weight matrices and its published auxiliary Adam on the rest. **On one GPU the class is `SingleDeviceMuonWithAuxAdam` from that file** (line 228); `MuonWithAuxAdam` (line 138) calls `torch.distributed` (`dist.get_world_size`, `dist.all_gather`) and needs a process group. Using the single-device class of the same file is not a modification. The first fact must give the class used, its settings (momentum, Newton–Schulz steps `ns_steps`, auxiliary Adam betas and eps, weight decay, which tensors go to which group), the tuning protocol (the rate swept until the best rate is inside the range, 3 seeds, both losses, as F1c and AF3), the schedule, and the flop convention (matrix products only, as `bench/bso.py`, with the Newton–Schulz iterations counted).

**Bench:** as in `knowledge/soap/FACTS.md`.

**Ids:** Muon facts start at **MF1**. (Directory prepared by the active admin while auditing P6; reviewed and kept by the knowledge admin, 2026-11-29.)

## MF1. Published Muon, rate swept at 3 seeds, 600 steps (measured; P6 rev 6.1)

**Superseded by MF3 as the tuned record (2026-11-30, knowledge admin km2).** MF1's cells remain as measured; MF3 reuses them by citation.

**Optimizer**
- Published Muon: `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b, upstream f98f1cacc026, unmodified. The md5 was checked at start and end.
- Class: `SingleDeviceMuonWithAuxAdam` (line 228).
- Muon group:
  - holds the hidden 2-D block matrices;
  - momentum 0.95, Nesterov, ns_steps 5, weight decay 0.
- Auxiliary Adam group:
  - holds the rest (the parameter split and the betas (0.8, 0.95) override, eps 1e-10, are as stated in the P6 contract rev 6.1, `active/inbox/2026-11-30_P6-muon-rev6.1.md`, md5 eb7b0b3a8ac0f24b181b84647cd3afb4);
  - its rate is fixed per loss, not swept: 0.02 on CE, 0.01 on MSE. MF1 is conditional on these.
- Schedule: linear decay over 600 steps.
- Harness: `bench/bso.py` `run_muon`, with the same start, batches, held-out set and end ÷ floor as F1c.


**Label added 2026-11-30 (knowledge admin k5, from P6_aux_ce / P6_aux_mse):** MF1 is **not a tuned Muon**. The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it. At lr_M 0.02, CE gives 1.4028 / 1.2581 / 1.2105 at aux 0.01 / 0.04 / 0.08, and MSE gives 13.4774 / 7.0011 / 3.4709 at aux 0.005 / 0.02 / 0.04. Both best values are at the top of the range (`$SCRATCH/hn_logs/bso_P6_muon/auxcheck_{ce,mse}/summary.txt`, md5 2dc728de… / 90e72280…). The lr_M tables below hold only at aux 0.02 (CE) and 0.01 (MSE). No Muon number here is a reference point until the aux rate is tuned jointly with lr_M.

**Labels**
- 3 seeds (5, 6, 7); one bench, one size.
- CE: the tuned rate is located.
- **MSE: preliminary.** The best rate's upper neighbour is within one paired SE.

**Provenance:** `$SCRATCH/hn_logs/bso_P6_muon/sweep_{ce,mse}/`.
- Host nid003861, via runq, gate=P6.
- `REPRO OK` 1.3642 (`check_repro_2026-11-30_200550_102321_irSu_nid003861.log`, md5 d287288c…).
- `PROVENANCE UNCHANGED`; doc-only commits since start: 3.
- Script md5s:
  - `sweepM.sh` 7f108fa9…;
  - `sweepM_summary.py` 3d29d51b…;
  - `bso.py` 6e264a04… (new: includes `run_muon`);
  - `series.py` 3ee90f93…;
  - `yardstick_seq.py` 4e4526aa…;
  - `rootR.py` 2b5086e0…;
  - `muon_replay.py` 26b90140….
- The wrapper was copied from `sweepA3.sh` f3d358da….
- F1c's 7 reference files and AF4's 7 files are pinned (all match).
- Summaries: `summary.txt` b8b07ff2… (CE), a3efecfa… (MSE).

**CE** (end ÷ floor; aux 0.02):

| lr_M | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.005 | 1.3783 | 1.3301 | 1.3642 | 1.3575 |
| 0.01 | 1.3556 | 1.3130 | 1.3431 | 1.3372 |
| **0.02** | 1.3483 | 1.3099 | 1.3361 | **1.3314** |
| 0.04 | 1.3662 | 1.3247 | 1.3520 | 1.3476 |
| 0.08 | 1.4568 | 1.4056 | 1.4452 | 1.4359 |

Tuned CE rate 0.02, inside the range. Paired by seed, minus 0.02:

| lr_M | Difference (se) | Seeds favouring 0.02 |
|---|---|---|
| 0.005 | +0.0261 (0.0030) | 3/3 |
| 0.01 | +0.0058 (0.0013) | 3/3 |
| 0.04 | +0.0162 (0.0009) | 3/3 |
| 0.08 | +0.1044 (0.0044) | 3/3 |

**MSE** (end ÷ floor; aux 0.01):

| lr_M | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.005 | 13.9227 | 11.9046 | 13.3183 | 13.0485 |
| 0.01 | 12.6114 | 10.5519 | 11.9995 | 11.7209 |
| **0.02** | 11.8415 | 10.2528 | 11.0598 | **11.0513** |
| 0.04 | 11.9527 | 10.3735 | 10.9820 | 11.1027 |
| 0.08 | 12.3679 | 18.9523 | 11.6126 | 14.3109 |

Tuned MSE rate 0.02, **preliminary**. Paired by seed, minus 0.02:

| lr_M | Difference (se) | Seeds favouring 0.02 |
|---|---|---|
| 0.005 | +1.9972 (0.1801) | 3/3 |
| 0.01 | +0.6696 (0.1916) | 3/3 |
| 0.04 | +0.0514 (0.0647) | 2/3 |
| 0.08 | +3.2596 (2.7200) | 3/3 |

**Divergences:** 0 runs diverged; 0 replays.

**Flops** (matrix products only, as F1c and AF4):
- Training: 3.116e11 per 600-step run.
- Muon step: 5.193e8 per step, of which Newton–Schulz 6.636e7.
- The ratio to SOAP (F1c, 3.753e11) is 0.8303.

**Side by side** (numbers per flop, not a ranking; Muon at 600 steps is not an equal-flop comparison, which is MF2):

| Loss | Muon 0.02, 600 steps, 3.116e11 | SOAP F1c, 600 steps, 3.753e11 | Adam AF4, 828 steps, 3.714e11 |
|---|---|---|---|
| CE | 1.3314 | 1.3419 | 1.3225 |
| MSE (preliminary) | 11.0513 | 10.8754 | 11.9150 |

- **Per step, Muon minus SOAP:**
  - CE −0.0105 (se 0.0018, 3/3 seeds with Muon lower). This is beyond 2 paired SE, so it is an unexplained difference that needs an open active/ task.
  - MSE +0.1760 (se 0.4310, 1/3), within 2 paired SE.

**Predictions:** scored held by the theory admin, both sweeps (SCORED: P6_sweep_ce, P6_sweep_mse; commit eba3df6).

*Interpretation:* none yet.

*Source:* `inbox/merged/2026-11-30_1215_knowledge-admin_MF1-draft.md` (merged by knowledge admin k5, 2026-11-30).


## MF3. Published Muon with lr_M and its auxiliary Adam rate tuned jointly, 3 seeds, 600 steps (measured; P6 rev 7.1, steps A–C; supersedes MF1 as the tuned record)

**Supersedes MF1 as the tuned record; MF1's cells remain as measured** (they are reused here by citation). Label: "published Muon (composite: Muon group + auxiliary Adam group), unmodified; lr_M and aux rate tuned on this bench" (contract L15).

**Tuned pairs (settled, round 1):**
- **CE: lr_M 0.04, aux 0.16, end/floor mean 1.1957** (seeds 5 / 6 / 7: 1.2038 / 1.1899 / 1.1934).
- **MSE: lr_M 0.04, aux 0.08, end/floor mean 2.5458** (seeds 5 / 6 / 7: 2.6551 / 2.4973 / 2.4851).

**Optimizer** (as MF1)
- `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b (pinned and checked in every provenance block), upstream f98f1cacc026, unmodified; class `SingleDeviceMuonWithAuxAdam`.
- Muon group: the hidden 2-D block matrices; momentum 0.95, Nesterov, ns_steps 5, weight decay 0.
- Auxiliary Adam group: the rest; betas (0.8, 0.95) and eps 1e-10 passed explicitly (the published example's values, overriding the class default; contract rev 7.1 L12, `bench/bso.py` L447, L488); weight decay 0.
- Schedule: linear decay over 600 steps. Harness `bench/bso.py` `run_muon` (same start, batches, held-out set and end ÷ floor as F1c).

**Protocol** (contract `active/inbox/2026-11-30_P6-muon-rev7.1.md`, md5 d4ff631f83d03ab74f47189bc7ed56d9)
- Reproduction check first (L17): the AUXGRID path reran CE (lr_M 0.02, aux 0.08, seed 5) and MSE (lr_M 0.02, aux 0.04, seed 5); both equal to the cited cells (1.2187110137761483 and 3.57410597304503, difference 0; RUNS.md P6_agrepro_ce, P6_agrepro_mse).
- Step A (L18): aux grid at lr_M 0.02, 3 seeds; edge rule: while the best is at the top, add ×2 (at most 3 extensions).
- Step B (L19): lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08} at step A's aux, 3 seeds, same edge rule.
- Step C (L20): at step B's lr_M, aux ×0.5 and ×2, 3 seeds; **settled if neither is lower by more than 2 paired SE**; otherwise A–C repeat once.
- Best (L21): lowest seed-mean held-out end/floor; **a neighbour within 1 paired SE makes the result "preliminary"** (AF3 precedent).
- Reuse (L16): cells already measured under P6 are cited, not rerun (md5s checked by `sweepM_summary.py reuse`, `REUSE DIR … ok` in every provenance block).

**CE** (end/floor; seeds 5 / 6 / 7; mean)

Step A, lr_M 0.02 (`bso_P6_muon/auxgrid_ce/summary.txt`, md5 9022ff19f91a35e9468c624cf9cf10ba):

| aux | seed 5 | seed 6 | seed 7 | mean | source |
|---|---|---|---|---|---|
| 0.01 | 1.4247 | 1.3728 | 1.4108 | 1.4028 | cited (auxcheck_ce) |
| 0.02 | 1.3483 | 1.3099 | 1.3361 | 1.3314 | cited (sweep_ce, MF1) |
| 0.04 | 1.2688 | 1.2490 | 1.2565 | 1.2581 | cited (auxcheck_ce) |
| 0.08 | 1.2187 | 1.2029 | 1.2099 | 1.2105 | cited (auxcheck_ce) |
| **0.16** | 1.2085 | 1.1881 | 1.1992 | **1.1986** | new |
| 0.32 | 1.2435 | 1.2166 | 1.2242 | 1.2281 | new (one edge extension) |

Best aux 0.16, inside the range. Paired, minus 0.16: 0.08 +0.0119 (se 0.0015, 3/3); 0.32 +0.0295 (se 0.0029, 3/3); 0.04 +0.0595; 0.02 +0.1328; 0.01 +0.2042 (all 3/3).

Step B, aux 0.16 (`bso_P6_muon/lrgrid_ce/summary.txt`, md5 776b643ddcbbe90d99138156248dfab1):

| lr_M | seed 5 | seed 6 | seed 7 | mean | source |
|---|---|---|---|---|---|
| 0.005 | 1.2817 | 1.2504 | 1.2691 | 1.2671 | new |
| 0.01 | 1.2464 | 1.2168 | 1.2310 | 1.2314 | new |
| 0.02 | 1.2085 | 1.1881 | 1.1992 | 1.1986 | cited (step A) |
| **0.04** | 1.2038 | 1.1899 | 1.1934 | **1.1957** | new |
| 0.08 | 1.2995 | 1.2783 | 1.2886 | 1.2888 | new |

Best lr_M 0.04, inside the first grid (no extension). Paired, minus 0.04: 0.02 +0.0029 (se 0.0024, 2/3); 0.08 +0.0931 (se 0.0023, 3/3); 0.01 +0.0357 (se 0.0046, 3/3); 0.005 +0.0714 (se 0.0054, 3/3).

Step C, lr_M 0.04 (`bso_P6_muon/settle_ce/summary.txt`, md5 5ce0f6fa6b4e1085ae48a6e9484b3560):

| aux | seed 5 | seed 6 | seed 7 | mean | source |
|---|---|---|---|---|---|
| 0.08 (×0.5) | 1.2330 | 1.2125 | 1.2177 | 1.2211 | new |
| **0.16** | 1.2038 | 1.1899 | 1.1934 | **1.1957** | cited (step B) |
| 0.32 (×2) | 1.2147 | 1.1970 | 1.2030 | 1.2049 | new |

Paired, minus the pair: aux ×0.5 +0.0254 (se 0.0019, 0/3 lower); aux ×2 +0.0092 (se 0.0011, 0/3 lower). **PAIR SETTLED (lr_M 0.04, aux 0.16; round 1).**

**MSE** (end/floor; seeds 5 / 6 / 7; mean)

Step A, lr_M 0.02 (`bso_P6_muon/auxgrid_mse/summary.txt`, md5 1b011cad81d6451e9e3053288c1403dd):

| aux | seed 5 | seed 6 | seed 7 | mean | source |
|---|---|---|---|---|---|
| 0.005 | 14.4098 | 12.7978 | 13.2247 | 13.4774 | cited (auxcheck_mse) |
| 0.01 | 11.8415 | 10.2528 | 11.0598 | 11.0513 | cited (sweep_mse, MF1) |
| 0.02 | 7.5977 | 6.2350 | 7.1706 | 7.0011 | cited (auxcheck_mse) |
| 0.04 | 3.5741 | 3.4829 | 3.3557 | 3.4709 | cited (auxcheck_mse) |
| **0.08** | 2.6252 | 2.8039 | 2.5631 | **2.6641** | new |
| 0.16 | 3.1023 | 2.9485 | 2.8441 | 2.9650 | new (one edge extension) |

Best aux 0.08, inside the range. Paired, minus 0.08: 0.04 +0.8068 (se 0.0782, 3/3); 0.16 +0.3009 (se 0.0965, 3/3); 0.02 +4.3371; 0.01 +8.3873; 0.005 +10.8134 (all 3/3).

Step B, aux 0.08 (`bso_P6_muon/lrgrid_mse/summary.txt`, md5 3aae2725a133285ab22d6e5e99ac9aa0):

| lr_M | seed 5 | seed 6 | seed 7 | mean | source |
|---|---|---|---|---|---|
| 0.005 | 4.3091 | 4.3507 | 4.0722 | 4.2440 | new |
| 0.01 | 2.9726 | 3.1321 | 2.8936 | 2.9995 | new |
| 0.02 | 2.6252 | 2.8039 | 2.5631 | 2.6641 | cited (step A) |
| **0.04** | 2.6551 | 2.4973 | 2.4851 | **2.5458** | new |
| 0.08 | 9.0630 | 7.8053 | 3.2193 | 6.6959 | new (finite) |

Best lr_M 0.04, inside the first grid (no extension). Paired, minus 0.04: 0.02 +0.1182 (se 0.0992, 2/3); 0.08 +4.1501 (se 1.7372, 3/3); 0.01 +0.4536 (se 0.0943, 3/3); 0.005 +1.6982 (se 0.0800, 3/3).

Step C, lr_M 0.04 (`bso_P6_muon/settle_mse/summary.txt`, md5 26d08e90213c7f7373a5f48e071c8fec):

| aux | seed 5 | seed 6 | seed 7 | mean | source |
|---|---|---|---|---|---|
| 0.04 (×0.5) | 4.0995 | 3.8140 | 3.9099 | 3.9411 | new |
| **0.08** | 2.6551 | 2.4973 | 2.4851 | **2.5458** | cited (step B) |
| 0.16 (×2) | 9.0777 | 7.9914 | 8.4122 | 8.4938 | new |

Paired, minus the pair: aux ×0.5 +1.3953 (se 0.0397, 0/3 lower); aux ×2 +5.9480 (se 0.2682, 0/3 lower). **PAIR SETTLED (lr_M 0.04, aux 0.08; round 1).**

**Labels**
- 3 seeds (5, 6, 7); one bench, one size; 600 steps.
- Neither pair is preliminary under the contract's rule (L21: a neighbour within 1 paired SE → preliminary), **but the lr_M margin is narrow on both losses**: lr_M 0.04 against 0.02 is +0.0029 (se 0.0024) on CE and +0.1182 (se 0.0992) on MSE, about 1.2 paired SE each, with 2 of 3 seeds favouring 0.04. The settle rule (L20, 2 paired SE) concerns the aux rate at the chosen lr_M; it is met by wide margins on both losses (aux neighbours 0/3 seeds lower). Read the lr_M choice between 0.02 and 0.04 as barely resolved.
- 0 diverged runs, 0 replays, all end losses finite (`0 diverged runs replayed` in all six node logs); MSE at lr_M 0.08 is high but finite.
- The tuned aux rates (CE 0.16, MSE 0.08) are 6.4× / 5.3× SOAP's tuned rates (F1c: CE 0.025, MSE 0.015) and 8× Adam's (AF3: CE 0.02, MSE 0.01); why the auxiliary rate matters this much is not answered (R8).

**Flops** (matrix products only, as MF1 and AF4): 3.116e11 per 600-step run at either pair (Muon step 5.193e8, of which Newton–Schulz 6.636e7); ratio to SOAP (F1c, 3.753e11) 0.8303.

**Side by side, per step (600 steps each), not equal-flop; MF2 gives equal flops** (numbers per flop, not a ranking)

| Loss | Muon (MF3 pair) | SOAP (F1c, tuned) | Adam (AF3, tuned, 600 steps) |
|---|---|---|---|
| CE | 1.1957 | 1.3419 | 1.3748 |
| MSE | 2.5458 | 10.8754 | 16.2942 |

- Muon minus SOAP per step: CE −0.1462 (se 0.0097, 3/3 seeds with Muon lower); MSE −8.3296 (se 0.8448, 3/3). Resolved differences (beyond 2 paired SE), not equal-flop; why is requested (R9).
- Flops per 600-step run: Muon 3.116e11, SOAP 3.753e11, Adam 2.718e11 (AF3).

**Provenance** (`$SCRATCH/hn_logs/bso_P6_muon/{auxgrid,lrgrid,settle}_{ce,mse}/`; node logs `$SCRATCH/hn_logs/node/P6_{auxgrid,lrgrid,settle}_{ce,mse}.log`, md5 77acdde1… / bf6fe004… / 9431b17e… / a09ab965… / 9599d3a8… / b9a98441… for auxgrid_ce, auxgrid_mse, lrgrid_ce, lrgrid_mse, settle_ce, settle_mse)
- Host nid001989 (job 62324902), via runq, gate=P6 (`GATE OK P6`, contract rev 7.1); image ef965abd… (nersc/pytorch:26.01.01). All six exit 0 (`node/done.txt`, 15:17:48–15:37:43 PST).
- Commits (clean `bs_optimizer/bench` + pinned files): auxgrid_ce 4380677, auxgrid_mse d6bd4f7, lrgrid_{ce,mse} d5afca4, settle_{ce,mse} 5de925d; `PROVENANCE UNCHANGED` in all six (lrgrid: 1 doc-only commit since start).
- `REPRO OK` 1.3642 in each, logs `check_repro_2026-11-30_{231720_1632944_W5O0, 232213_1639607_4YL9, 232844_1648554_LX4t, 232844_1648556_zzFx, 233519_1658006_R5UW, 233528_1658249_8usW}_nid001989.log`.
- Script md5s (identical in all six): `sweepM.sh` a941ccfc665bb1030b1c6bf70f58e7ff, `sweepM_summary.py` 5040c920ef043ea93157b78830303abb, `bso.py` 6e264a0425cda9a5668c4898c0541e1c, `series.py` 3ee90f934c9930588ebe20ea4256e06f, `yardstick_seq.py` 4e4526aa08ce7a38d29b0a0c81c7caf7, `muon_replay.py` 26b90140bfd77a4a4095b48c215f4e7f, `rootR.py` 2b5086e0a504c7bd8a74cac2f2752c78, `repro_ok.sh` df72211034110577bab24f8f2e9cac76, `muon.py` 94073fa1508c12445c0ffe369281d84b. The wrapper was copied from `sweepA3.sh` f3d358da….
- Summaries: auxgrid_ce 9022ff19…, auxgrid_mse 1b011cad…, lrgrid_ce 776b643d…, lrgrid_mse 3aae2725…, settle_ce 5ce0f6fa…, settle_mse 26d08e90…; provenance files b305a131… / 0f3430fe… / f6c35b15… / a6cf7a46… / a7374074… / 4f93b736…; decisions files cbdea72b… / 60e2a789… / 559604a7… / 38b7d413… / 34e44262… / c5952c51…. Per-run json md5s: in each provenance block and in `knowledge/RUNS.md` rows P6_auxgrid_ce, P6_auxgrid_mse, P6_lrgrid_ce, P6_lrgrid_mse.
- F1c's reference files pinned in every summary (`reference pinned: all files match`).

**Predictions** (BEST_STEP §8 L191: end losses are fact-based; the theory decides none)
- Theory admin's SCORED lines (`active/gates/notes/P6_theory.md`): P6_agrepro_ce held, P6_agrepro_mse held, P6_auxgrid_ce held, P6_auxgrid_mse missed, P6_lrgrid_ce missed, P6_lrgrid_mse missed, P6_settle_ce held, P6_settle_mse held (L572–573: the lr_M 0.04-vs-0.02 margin, 1.2 paired SE, is below the contract's 2-SE precision (L23); MF2's lr_M neighbours cover it, L22).
- Proposer (contract L31–33): CE best aux 0.16 (45%): held. MSE edge extension beyond 0.08 (55%): missed (0.08 inside). lr_M stays 0.02 (50%): missed on both losses (0.04). Pair settles within one repeat (55%): held (round 1). 0 diverged at aux ≤ 0.08 (85%): held. Settled end/floor CE 1.18–1.21: held (1.1957); MSE 2–4: held (2.5458), but not preliminary, against the predicted "preliminary".

*Interpretation:* none yet. Why the auxiliary rate dominates (R8) and why Muon's per-step end loss is below SOAP's on both losses (R9) are requested in `active/inbox/`.

*Source:* P6 rev 7.1 runs, written directly from the run outputs by knowledge admin km2, 2026-11-30.
