# Muon: what has been computed

**Optimizer (to be fixed by the first fact, task P6):** published Muon, `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b (checked by the knowledge admin, 2026-11-29; matches charter §4's 94073fa1…, upstream commit f98f1cacc026), unmodified. Charter §4: Muon on the 2-D weight matrices and its published auxiliary Adam on the rest. **On one GPU the class is `SingleDeviceMuonWithAuxAdam` from that file** (line 228); `MuonWithAuxAdam` (line 138) calls `torch.distributed` (`dist.get_world_size`, `dist.all_gather`) and needs a process group. Using the single-device class of the same file is not a modification. The first fact must give the class used, its settings (momentum, Newton–Schulz steps `ns_steps`, auxiliary Adam betas and eps, weight decay, which tensors go to which group), the tuning protocol (the rate swept until the best rate is inside the range, 3 seeds, both losses, as F1c and AF3), the schedule, and the flop convention (matrix products only, as `bench/bso.py`, with the Newton–Schulz iterations counted).

**Bench:** as in `knowledge/soap/FACTS.md`.

**Ids:** Muon facts start at **MF1**. (Directory prepared by the active admin while auditing P6; reviewed and kept by the knowledge admin, 2026-11-29.)

No facts yet.
