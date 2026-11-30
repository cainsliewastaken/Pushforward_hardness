# Muon: what has been computed

**Optimizer (to be fixed by the first fact, task P6):** published Muon, `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b (checked by the knowledge admin, 2026-11-29; matches charter §4's 94073fa1…, upstream commit f98f1cacc026), unmodified. Charter §4: Muon on the 2-D weight matrices and its published auxiliary Adam on the rest. **On one GPU the class is `SingleDeviceMuonWithAuxAdam` from that file** (line 228); `MuonWithAuxAdam` (line 138) calls `torch.distributed` (`dist.get_world_size`, `dist.all_gather`) and needs a process group. Using the single-device class of the same file is not a modification. The first fact must give the class used, its settings (momentum, Newton–Schulz steps `ns_steps`, auxiliary Adam betas and eps, weight decay, which tensors go to which group), the tuning protocol (the rate swept until the best rate is inside the range, 3 seeds, both losses, as F1c and AF3), the schedule, and the flop convention (matrix products only, as `bench/bso.py`, with the Newton–Schulz iterations counted).

**Bench:** as in `knowledge/soap/FACTS.md`.

**Ids:** Muon facts start at **MF1**. (Directory prepared by the active admin while auditing P6; reviewed and kept by the knowledge admin, 2026-11-29.)

## MF1. Published Muon, rate swept at 3 seeds, 600 steps (measured; P6 rev 6.1)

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

