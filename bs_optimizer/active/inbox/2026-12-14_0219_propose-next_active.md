# S5COMMON rev 1.5: common-state readout of S, D3, D4, D6 (active role; draft, job 20261214-022401_S5COMMON_draft_c164)

Base: the signed rev 1.4, `active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md` (md5 da7d046987297deb6463448ba0d22034). This file is the contract. What is named "unchanged" below is read in rev 1.4; everything changed is written here.

## Why
The per-flop update needs one step rule to carry into DERIV stage S4. The theory leaves every candidate's loss decrease at common states open (theory/THEORY.md L712, L727), so no candidate can be chosen from its cost table.

## Decision (R-H00)
- **Next decision it changes:** DERIV S4's one-step per-flop ranking among D3 and D6's two arms: which step rule S4 carries. S is a reference point. D4 is not ranked (oracle).
- **Precision:** 15 % in Δ per flop, settled by the pair test of rev 1.4 (family P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b); |mean U| > 2.64 SE, and both numerator halves must agree).
- **Effort:** small: a pin and cost-rule change to installed code, one CPU smoke, one GPU readout of about 10 minutes on states that already exist.
- **Re-read after BESTGAIN.** Rev 1.4 held P1 and P2 back from S4 until BESTGAIN reported. It has: the derived gain ĝ lowers the one-step loss more than the fixed g = 0.1 at every state read (knowledge/SUMMARY.md L42; OH1 v4 states, one seed, eight batches per state, preliminary). So **P1, P2, P3 and Δ_1 against ΔL_F all feed S4 now.** D6's gain target is the derived (pooled-shadow) gain it is coded with; the theory's targets are Theorems 4.9(5) and 4.13(2) (theory/THEORY.md L713). Every D6 row is labelled "at the derived ppool gain; BESTGAIN read it on OH1 v4 states, not on these; its CE per-step best g is censored at 1, so a better gain is not excluded". This replaces the label "conditional on the ppool gain: open BESTGAIN".
- **The count as yardstick.** At one cap rule the three ranked candidates cost about 31 to 32 times S per step (below), so a candidate needs about that multiple of S's decrease to match S per flop. This is a count from the cost table, not a result about SOAP.

## Needed? (R-H0)
- **R-H0a theory: partly answered.** The pair rule, the per-candidate totals and the D3 / D6 cap costs are fixed (theory/THEORY.md L670, L682); each Δ_c at common states is open (L712, L727).
- **R-H0b knowledge: not measured.** The state replays exist and match F20's states (knowledge/SUMMARY.md L48). No U_ij has been read: s5c_readout13_ce_s5 measured nothing: it was scored missed, stopped before any reading (active/gates/notes/S5COMMON_theory.md L233, routing corrected L284). DF6, DF10 and DF63 are stand-in decreases, not paired with S on one F and batch.
- **R-H0c closed: not tried.** No closed item ran this pair test. DSCOUT ranked candidates from facts, without runs, and was superseded by DERIV S4 (closed/INDEX.md L29).

## Protocol
Unchanged from rev 1.4: the four states reused from `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/` (k = 150, 300, 500, 550; md5-pinned), B = 8 batches (seeds 41000 to 41007), F (1024 sequences, seed 31021), set D (1024, seed 31001, halves D1 / D2), the candidates S, D3, D4-A1, D4-A3, D6-a, D6-b, their directions and independent numerators, the estimator (two-term SE, 7 degrees of freedom), TF32 off for readouts, the pinned pool md5 718b0b1ba5c9ac500396aa6699f3d693, the refusals and the stop markers.

**Changed: one cap rule for the ranked candidates.** D3, D6-a and D6-b are all capped at |η| ≤ 0.999·ρ̂_24(u), the batch root test at K = 24 on the scored batch, with the unit-direction estimate D6 already uses. F21 has K = 24 and K = 32 within a factor 2 of the order-32 pool-and-batch estimate on CE (theory/THEORY.md L708; 1 seed, preliminary; validity is not S1's, L570). This changes D3 from its signed cap (ρ̂_32, factor 1.0). D3 also logs ρ̂_32 and whether the signed cap would have bound, as a record that enters no score and no C_i. D4's arms are unchanged (not ranked).

**C_i (F per step):**

| candidate | without c_num | with c_num = 48 (decides) |
|---|---|---|
| S | 4.14 | 4.14 |
| D3 | 4.14 + 3.0 + 72.0 = 79.14 | 127.14 |
| D6-a | 10.1 + 72.0 = 82.1 | 130.1 |
| D6-b | 12.6 + 72.0 = 84.6 | 132.6 |

The pair test at c_num decides; the c = 0 reading is recorded, as before. Rev 1.4 had D3 at 161.44 against D6-a's 130.1, a 24 % gap from the cap order alone, above the 15 % precision.

## Code (needs_code)
The TF32POOL fix is installed (commit a6e4444: `bench/s5c_readout.py`, `bench/run_s5c.sh`), so the old block on the task is met. The delta on top of it, and nothing else:
1. `run_s5c.sh`: CONTRACT and CONMD5 pin this file; the "rev 1.4" log text becomes rev 1.5.
2. `s5c_readout.py`: D3's cap by ρ̂_24 with factor 0.999 (ρ̂_32 kept as the record above); C_BASE["D3gD"] = 4.14 + 3.0 + 72.0; D3's cap label; the D6 label and LABEL text above; run_label `s5c_readout15_ce_s5`.

`d6_onestep.py` is not touched, so the replay directory stays valid (the readout checks its md5).

**Before the gated run:** `run_s5c.sh` requires the runq lock owner, and runq.sh sends swarm tasks to the legacy gate until `gate_check.py`'s pipeline-task branch is installed (E6S record, e6s_ce exit 77). The readout is launched only after that branch is installed. This task does not edit `gate_check.py` or `runq.sh`.

## Predictions (before the run)
As signed: (i) P3 unresolved, 70 %. (ii) At least one of P1 / P2 unresolved, 65 %. (iii) D4-A3 against A1 unresolved at 3 or more of 4 states, 60 %. (iv) At most 1 of the 3 independent-scale candidates is cap-set on 2 or more of 8 batches at any state, 70 %. (iv) keeps its number although D3's cap is now ρ̂_24; a miss that comes from D3 is read against the logged ρ̂_32.

## Cost
About 4.8e4 F for the readout (rev 1.4) plus D3's second root test (about 2.3e3 F over 32 batch-states), about 7.6e12 flops; 8 to 12 minutes on one login GPU. No Slurm, no allocation. GPU memory: 8192 MiB is an estimate; no peak has been measured.

## Run plan
1. `s5c_smoke15_cpu`: CPU wrapper smoke, replay then readout into new directories under `$SCRATCH/hn_logs/bso_S5C_smoke/`, GATE unset, cut sizes. Pass: `S5C SMOKE OK`. No value is read.
2. `s5c_readout15_ce_s5`: the gated readout from `s5c_ce_s5` into a new directory. Pass: `S5C DONE` and `S5C OK`. Stops: STATE MD5 MISMATCH, POOL MD5 MISMATCH, INVESTIGATE (exit 8), NONFINITE, OVERLAP, PROVENANCE CHANGED. The exit code is the record.

## Reading
As rev 1.4, with the changes above. A settled pair gives S4 the order of those two rules at these four states. An unsettled pair is recorded as unsettled with its mean and SE, and S4 then takes the cost-table rule (equal cost within 15 %: decide by memory per parameter, theory/THEORY.md L632). Every row carries: 1 seed, CE only, single synthetic problem, 4 states, one step (not training per flop), preliminary.

## Lookups
- **Theory relied on** (theory/THEORY.md): Theorem 2.4 (scale); §5.11b (cost table and per-candidate totals, L545–L645); §5.14 (pair rule, what is open; L660–L727); Theorems 4.9(5), 4.13(2) (gain target); §6.1–6.2 (cap, rough ρ̂); §8(a)–(b), (e) (paired contrast, two-term SE). No new mathematics is submitted.
- **Facts used** (all preliminary unless said): FL1 (flop convention); F20 (state pins); F21 (cap estimates); DF1, DF2 (BESTGAIN; both runs scored missed); DF6, DF10 (stand-in decreases); DF7, DF8 (replays; reproduction facts with shadow readings); DF63, DF64, DF67 (order-1 and real-loss readings on these four states: oracle, 1 seed, CE, one step; D4's gains and scales, not this contract's candidates).
- **Assets reused:** `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/` (knowledge/ASSETS.md:60; the four state files, ASSETS.md:205–208). Sets D and F are redrawn from their seeds.
- **Produced by s5c_readout15_ce_s5:** `$SCRATCH/hn_logs/bso_S5C/s5c_readout15_ce_s5/` with `out/` (per-state table: ΔL_F and Δ₁ per candidate and numerator half, SE, cap-set counts, P1–P3), `readout.log`, `provenance_readout.txt`; node log `$SCRATCH/hn_logs/node/s5c_readout15_ce_s5.log`. One knowledge fact (DF, next free id) is owed from it.
- **Smoke products** (not results): `$SCRATCH/hn_logs/bso_S5C_smoke/rev15_replay/`, `rev15_readout/`.
- **Tried before** (closed/INDEX.md lines consulted): DSCOUT (L29, ranking from facts, no runs); OH1 (L16, full derived design, run over training, not this one-step pair test); OH4 (L19, a diagonal model's predicted decrease: not used here, decreases are on the real loss); OH5, OH1v5 (L20, L22, gain over training and transport: other questions). None ran this pair test. What differs: independent numerator and one cap rule for the ranked three.
- **Movement history:** active since 11-30 (rev 1.0–1.4, then 1.5); one run attempted (s5c_readout13_ce_s5, nothing measured). Stuck loop: no.

## CHANGES (rev 1.5)
Record format with run specs; TF32POOL code recorded as installed; new run labels; one cap rule (ρ̂_24, 0.999) for D3, D6-a, D6-b and the C_i that follow; R-H00 re-read after BESTGAIN (P1 and P2 feed S4 now, D6 label replaced); Lookups section written (DF63, DF64, DF67 added); the readout13 score stated.
