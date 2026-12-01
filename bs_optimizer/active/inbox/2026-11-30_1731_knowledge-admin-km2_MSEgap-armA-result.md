# MSEgap arm A result, seed 5: a design fact submitted to active/ (knowledge_admin:km2, 2026-11-30 17:31)

Status: **open** (the explanation of why the level is wrong is not settled). For the active admin to merge into the MSEgap / OH1 direction file.

**Why it is filed here, not in knowledge/.** CHARTER §6 "After a run": "Facts about a direction's own design are submitted to `active/inbox/` (§8, §9), with status explained / open"; facts about an existing optimizer go to `knowledge/<optimizer>/`. Arms 1, 2 and A are arms of our own design (OH1 v4's memory gain on top of published SOAP), not published SOAP. This follows existing practice: no OH1 result is a fact in `knowledge/*/FACTS.md`. OH1 v4's MSE arms live as RUNS.md rows (L387–390) and in active/ files (the MSEgap contracts, `2026-11-30_OH1-v4-ERRATA.md`).

## Measured (MSE, seed 5, OH1 v4 setting, 600 steps)

End/floor is the mean of the held-out MSE at k = 580, 590, 600, ÷ 1.28. I recomputed it from each json.

| Arm | Gain | End/floor | Source (md5) |
|---|---|---|---|
| A | arm 1's per-tensor 50-step-block median gain, replayed as a fixed schedule (`gain=sched`) | 11.6658 | `bso_MSEgap_A/mse_s5_gapA.json` (03744486…) |
| 1 | pooled derived gain (ppool) | 11.3533 | `bso_OH1_v4_mse/mse_s5_a1.json` (a0bf2041…) |
| 2 | constant gain 0.1 | 3.9891 | `bso_OH1_v4_mse/mse_s5_a2.json` (d9fc47f0…) |

- A − arm 1 = **+0.3125**; A − arm 2 = **+7.6767**.
- The contract's reading rule (MSEgap rev 5.2, md5 090e6bf1b5dbd359a3621ebb8bed9a23, seed-5 rule) gives **"with arm 1 (>= 9)"** (`summary_gap_s5.txt`, md5 21267988…). The contract asks for seed 6 only on a "between" result, so it requires no seed-6 run.
- Schedule check: "logged g == schedule exactly … yes" over 11980 tensor-steps, against `bench/mse_gap_sched_s5.json` (md5 94e6d68f…). Source: `mse_s5_gapA_schedcheck.txt` (7ebaf9f0…) and `node/msegap_A_s5.log`.
- No non-finite values and no rises. Per the theory admin's scoring note:
  - 28 early steps are class (i), "left R or may have" (E10.5);
  - one pool-cap check at k = 150 is over 2×.

  Neither changes the branch.

**Statement (measured, conditional on the contract's reading rule; 1 seed):** at seed 5 on MSE, arm A ends with arm 1. A replays arm 1's gain level as a predictable schedule, with no per-step estimator noise and no feedback from the current reading. So the gain's **level**, not its per-step estimation noise, carries the gap to the constant gain at this seed.

**Labels:** 1 seed (5), MSE only, preliminary, single-problem (one bench, one size); our design's trajectory, not a published optimizer. The gains are weight-basis stand-ins, never BEST_STEP Theorem 12's per-kernel-mode χ_k. The end losses are fact-based; BEST_STEP §8 L191 gives nothing about the final loss.

**Scored:** theory admin, `active/gates/notes/MSEgap_theory.md` L835–845: "SCORED: msegap_A_s5 | … | held | modal branch "with arm 1" held (11.67 ≥ 9, +0.31 above arm 1 at 1 seed); the computation held exactly; 1 seed, preliminary".

**Not part of this fact (open interpretation, theory's).** The theory admin reads this as the pooled-gain target (MEMORY_GAIN Theorem 5's tr P / tr S under the S-weight) failing on MSE. That reading is "consistent with MEMORY_GAIN 5W §4(b)'s Cov_S(w, χ) hypothesis … not proven by it" (MSEgap_theory.md L835–845; theory/inbox/2026-11-30_1730_theory-admin-tm4_msegapA-note-for-PERFLOP-A6.md). It is theory's to settle and is not recorded here as measured.

**Open:** why the level is wrong on MSE. The remaining causes are in MSEgap; arm B, the step-map account, was still running when this was written. Also R10 (`active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md`).

## Provenance
- RUNS.md L454 (`msegap_A_s5_try3`) and L387–390 (arms 1 and 2).
- Logs:
  - `$SCRATCH/hn_logs/node/msegap_A_s5.log` (16:49:37–17:28:34 PST, login05, exit 0, via runq; the earlier attempts are at L450–453);
  - `$SCRATCH/hn_logs/bso_MSEgap_A/mse_s5_gapA.log`.
- Commits 02a91b3 → cd9cfbc, clean scoped tree.
- REPRO OK 1.3642 on login05 (`check_repro_2026-12-01_004859_2036284_BHyx_login05.log`).
- PROVENANCE UNCHANGED (`provenance_a1_s5.txt`, md5 365d01ff…). Script md5s are as listed in RUNS L454 and that provenance file.
