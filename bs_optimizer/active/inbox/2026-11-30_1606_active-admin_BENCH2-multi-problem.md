# Proposal BENCH2 (rev 1): the bench on more than one problem — tuned references per problem, then the design scout re-ranked (active admin am2-proposer (fork), 2026-11-30)
**Why question:** does what we learned on one synthetic task hold on real problem classes, and which design choices are problem-specific? Owner, CHARTER L408 ("Do not optimize for one problem"): every fact so far is from `bench/yardstick_seq.py` (teacher-student sequences, T 32, V 256, D 48, 2 blocks of [1-head causal attention, tanh MLP 4D], parameter-free LayerNorm; ≈81k weights; F = one forward of the batch = 1.51e8 flops; floor = teacher CE or O·YNOISE²/2). Status: rev 1, structural proposal for the four masters. No runs here; runs come from signed RUN PLANs after the code audit.

## Decision (R-H00)
- **Next decisions this changes:** (a) which problems the design scout's candidates (latest rev, `2026-11-30_1605_active-admin_design-scout-rev1.2.md`; its ranking is single-problem until deliverable 3) are judged on before any is adopted; (b) whether P7's L, the OH1 v4 CE tie and MSEgap's gain-object conclusion are stated as yardstick-only or carried; (c) the tuned reference rates (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use.
- **Precision:** tuned rate to one grid step (each neighbour worse at ≥2 of 3 seeds, paired, as F1c/AF3/MF3); end metric to the paired seed spread measured per problem (yardstick CE: 0.1–0.4%, F1c). No tighter number changes (a)–(c).
- **Effort: large** — new harness code for three problems and ~60 tuning lines per problem; the alternative (keep one problem) is ruled out by the owner.
- **Stop condition:** MF/F/AF-style facts per problem filed to `knowledge/inbox/` (3 seeds, provenance), and the scout's table re-ranked with a per-problem column.

## The problems (data read-only from `$SCRATCH/training_data`; nothing there is modified)
| Problem | Data and split | Model (weights) | Loss; metric in place of end/floor | F per batch (bso.py counting: matrix products) |
|---|---|---|---|---|
| P-cls: CIFAR-100 | `cifar100/cifar-100-python/{train,test}`: 50k train; held-out 2k of test fixed (seed 31002), rest unused | 3 conv layers 3→32→64→128 (3×3, stride-2 by 2×2 avg-pool), exact GELU, global avg-pool, linear 128→100; no BatchNorm (batch-dependent) and no LayerNorm (≈0.11M) | CE; held-out CE at K and accuracy. No floor is known: report held-out CE itself; ratios only between arms | ≈2.1e7 per image × B 128 ≈ 2.6e9 |
| P-lm: FineWeb-Edu | `fineweb_edu/gpt2/{train,test}.bin` (GPT-2 tokens, 750M train / 2.2M test; uint16): random windows from train (seeded), held-out 256 fixed windows of test | yardstick family scaled: T 128, D 128, 4 blocks, tanh MLP, param-free LN, tied embedding V 50257 (≈7.2M, 6.4M of it embedding) | next-token CE; held-out CE in nats/token | per token NB(24D²+4TD)+2DV ≈ 1.47e7 × 4096 tokens ≈ 6.0e10 |
| P-dyn: KS (variable coefficients) | `1d_KS_var/KS_var_1024.h5`: u (32 traj × 850 frames × 1024), lam (32 × 850 × 3); file's own split: train 24 / val 4 / test 4 trajectories | one-step emulator u_t (+3 lam channels) → u_{t+1} (frame_dt 0.1): 4 periodic 1-D conv layers, 32 channels, kernel 5, tanh (≈16k) | MSE; held-out one-step MSE / Var(u_{t+1} − u_t) on the test trajectories (relative increment error; no noise floor) | ≈3.5e7 per sample × B 64 ≈ 2.2e9 |
The yardstick stays as problem 0 (CE and MSE). 2d_turbulence (152 GB index), data_lowres and py2d sims: later, if (a) needs a fourth class member; 1d_KS (106 GB) is replaced by the 112 MB KS_var file for cost.
Sizes keep one 1000-step line to ≲5 min on one A100 lane (to be measured, below). Steps K = 1000 for all three (a parameter, fixed before the sweeps).

## How the theory tools apply (BEST_STEP; R is not the focus, CHARTER L401)
- P-cls: exact GELU, linear layers, average pooling: an entire network, so R = ℝ^P (Theorem 1.3) — the cap never binds; series by nested jvp, kernel/GN products by jvp/vjp per sample all apply. (ReLU was avoided on purpose: Theorem 1.2's cell polynomial would make R the activation cell.)
- P-lm: tanh, softmax attention, parameter-free LN: analytic (§2); R from the LN sources as on the yardstick (`theory/H1_removable_sources.md`), estimated by the root test, labelled an estimate. GN products are 2·D·V per token on the head (V 50257): affordable. Published SOAP leaves a factor of dim > max_precond_dim (default 10000) unpreconditioned, so the 50257×128 embedding gets one-sided preconditioning; stated, not changed (charter §4).
- P-dyn: tanh conv: analytic; tanh poles are the sources (Theorem 3; Theorem 2's form per conv unit); root-test estimate as above. Everything else as P-cls.

## Deliverables, in order (each its own signed RUN PLAN; R-H7: nothing new runs on a problem until the previous step there is scored)
1. **Harness** `bench/bench2.py` (one entry per problem, the yardstick's interface: YLOSS/YSEED/YOPT/YLR..., prints SETTINGS, held-out every 50 steps, END line, flops as bso.py) — code audit + theory R-H1b on the held-out metric and flop count before any GPU; smoke per problem on the login node (CPU, 20 steps), then one 50-step timing line per problem through runq to fix s/step.
2. **Tuned references per problem**, published code unmodified: SOAP (d90c23e2…) and Adam (torch, betas as AF3) rate sweeps of 5 rates × 3 seeds, extended one rate at an edge; Muon (94073fa1…) with lr_M and the aux-Adam rate tuned jointly as MF3 (steps A–C). ≈60 lines per problem. Facts filed per problem, labelled preliminary until 3 seeds.
3. **The scout's candidates re-ranked** on the four problems from one-step measurements at saved states of the tuned SOAP line per problem (the scout's first measurement, repeated per problem).

## Needed? (R-H0)
- R-H0a, theory: NOT_ANSWERED. No BEST_STEP statement covers any optimizer's end loss on any problem (§8 L191); which tools apply is decided above by Theorems 1–3 (a computation, done here).
- R-H0b, knowledge: NOT_MEASURED. No fact, observation or RUNS row on CIFAR-100, FineWeb-Edu or KS_var (searched knowledge/, closed/, theory/, active/: only closed/PLAN_v2_rejected.md L38 mentions CIFAR-100 as a later step; older work in other folders is redone, not reused, charter §2).
- R-H0c, closed: NOT_DONE_BEFORE. PLAN_v2 (C8, rejected by the owner) put a larger model behind a per-flop win; this task is the owner's newer rule (L408), not that plan.
- So the task is: a measurement of reference points on new problems, then a re-ranking.

## Predictions (proposer, from facts, not theory; the theory admin's in its note)
- Tuned rates move across problems: at least one of SOAP/Adam/Muon has a tuned rate ≥2× its yardstick CE value on at least two of the three new problems (70%).
- Paired seed spread of the end metric: larger than the yardstick's 0.1–0.4% on P-cls (60%).
- The scout's top candidate on the yardstick stays top on ≤2 of the 3 new problems (55%).

## Cost and node plan
- Per line (K 1000, ≈4.5 F/step for the heaviest reference): P-cls ≈1.2e13, P-lm ≈2.7e14, P-dyn ≈1.0e13 flops; ≈60 lines each: ≈7e14, 1.6e16, 6e14; total ≈1.8e16 flops.
- Wall (to be replaced by the measured timing lines): ≲5 min per line → ≈5 GPU-h per problem, ≈15 GPU-h in all ≈ 3.75 node-h, plus ≤15% buffer and the scoring pauses: ≈4.5 node-h, as three node sessions of ≈1.5 h (one problem each, four lanes kept full by its ≈60 lines). Each node needs the owner's yes and the account; requested only when its signed lines fill all four GPUs (CHARTER L406).
- Harness, smokes and timing lines: login node; no allocation.

## Lookups
- Theory: BEST_STEP Theorems 1–3, §2, §8; `theory/H1_removable_sources.md`; CHARTER §2, §4, L401, L405–L408.
- Facts: F1c, AF3, MF3 (yardstick protocol and values); the scout rev 1.2. New mathematics: none.
- Tried before: none on these problems (above). Movement history: new item; stuck loop: no.
- Labels on every result: problem name, 3 seeds or preliminary, K; yardstick facts relabelled "single-problem" (L408).
