# MSEgap arm B: one-step fixed vs derived gain at four MSE states, a design fact submitted to active/ (knowledge_admin:km3, 2026-11-30 18:16)

Status: **open**. The per-step signs are measured. Why the fixed gain's step is better early and the derived gain's late is not settled (MISS-ROUTED / WHY-OPEN to BESTGAIN, below). For the active admin to merge into the MSEgap / OH1 direction file.

**Why it is filed here, not in knowledge/.** CHARTER §6 "After a run": facts about a direction's own design go to `active/inbox/` with status explained / open. u1 and u_c are OH1 v4's memory step on top of published SOAP, which is our design, not a published optimizer. The arm-A fact (`2026-11-30_1731_knowledge-admin-km2_MSEgap-armA-result.md`) and the OHCE fact (`2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md`) follow the same practice.

## Measured (MSE, seed 5, OH1 v4 setting; one-step tests at four saved states of arm 1's trajectory)

Objects (`mse_s5_gapB_onestep.log`; tm5, `active/gates/notes/MSEgap_theory.md` L855):
- **u1** is arm 1's step, with the derived gain (`ppool`).
- **u_c** is a read-only shadow step with the constant gain 0.10, on the same readings and transport.

The difference is u_c − u1 in held-out one-step loss on the 1024-sequence scoring pool (seed 16065), paired per sequence. **A negative value means the fixed gain's step decreases the loss more.**
- (i) is at O4's η*, with the cap at 0.999·ρ̂₃₂ applied.
- (ii) is at the real-loss line optimum on [0, 0.999·ρ̂₃₂), searched on the disjoint 256-sequence pool (seed 6065, overlap 0).

| k | (i) u_c − u1 (SE) | (ii) u_c − u1 (SE) | ≥ 2 SE and ≥ 1e-4 (E12 (d))? | better step |
|---|---|---|---|---|
| 60 | **−1.0626** (0.027) | −1.0624 (0.027) | yes, both | fixed |
| 100 | **−1.8044** (0.013) | −1.7758 (0.014) | yes, both | fixed |
| 300 | **+0.015621** (0.0017) | +0.015948 (0.0015) | yes, both | derived |
| 500 | **+0.0092863** (0.0011) | +0.0079818 (0.00085) | yes, both | derived |

Source: `$SCRATCH/hn_logs/node/msegap_B_s5.log` L84–L92, re-read for this fact; equal to RUNS.md row `msegap_B_s5_try3` (L468).

- (i) and (ii) agree in sign at every state.
- **SE caveat** (tm5, MSEgap_theory.md L857): the SEs are per-sequence paired SEs at **one batch per state**, so they are conditional on that batch. E12 (b)'s batch component is not in them. The signs are resolved at > 5 SE on this per-sequence SE.
- Cap-set steps (tm5, L856):
  - k=60: both u1 and u_c are cap-set.
  - k=100: u_c is cap-set; u1 is not (its η = η* = 0.00751).
  - ρ̂₃₂ along u_c / u1: 0.00661 / 0.00280 (k60), 0.0476 / 0.0125 (k100), 0.317 / 0.0913 (k300), 0.307 / 0.160 (k500). These are root-test estimates of R at order 32, not R.
- **End/floor 11.8995 is not a new arm.** It is arm 1's trajectory replayed to k=500, the mean of the last three held-out points with the last at k 500 (log L96). It cannot be compared with arm 1's 11.3533 or arm 2's 3.9891, which are at k 600 (log L97–98).
- Replay proof: 50 held-out points k ≤ 500 equal `bso_OH1_v4_mse/mse_s5_a1.json` (md5 a0bf2041cd0c170d2de88d482634c52c), worst relative difference 0, REPLAY OK (log L78–79). At every state, u1 reproduces the logged ρ^24 / ρ^32 / η* / η exactly.

**Statement (measured; 1 seed, MSE only, single-problem, preliminary):** in the OH1 v4 MSE setting at seed 5, the constant gain 0.10's one-step step lowers the held-out loss more than the derived pooled gain's at k = 60 and 100, by 1.06 and 1.80. The derived gain's step lowers it more at k = 300 and 500, by 0.0156 and 0.0093. Each difference is resolved at its per-sequence SE, and both scale choices agree in sign.

**Labels:**
- 1 seed (5), MSE only, one bench and one size (single-problem), preliminary; one batch per state.
- These are our design's steps, not a published optimizer.
- The gains (ppool, 0.10) are weight-basis stand-ins, never BEST_STEP Theorem 12's per-kernel-mode χ_k.
- These are one-step readings at saved states, governed by E12. The end loss is a multi-step reading, on which BEST_STEP §8 L191 gives nothing.

## Provenance
- Gate: log L1, "GATE OK MSEgap label=msegap_B_s5 tree=a8d769709507 contract=…/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md". Contract md5 090e6bf1b5dbd359a3621ebb8bed9a23. Signed files per tm5 L854: oh1.py 7a18b61a…, run_oh1.sh 395275e6…, mse_gap_onestep.py 192f12ab….
- Host login03, through runq (runq.log L1033/L1035, pid 1082284); 17:22:46–18:10:00 PST; done.txt "exit=0". REPRO OK 1.3642 (check_repro_2026-12-01_012208_1007255_cEga_login03.log; log L75).
- Files (md5):
  - `node/msegap_B_s5.log` d2bcd78e10f8e71f184a47c606cdc3a4;
  - `bso_MSEgap_B/mse_s5_gapB.log` 01cbeb07e279fc35470fbf2eeaca839b;
  - `mse_s5_gapB.json` 513f6f0276b99bb4f0a054f9e31e1f34;
  - `mse_s5_gapB_onestep/onestep.json` 24bb13f09d86b68d4d1141191e80d7d9;
  - `mse_s5_gapB_onestep.log` abcb00e8df71092b73e02873edeb3885;
  - `mse_s5_gapB_replay.txt` fee05ea6bfeaaede1021c106a8b290c1;
  - `summary_gap_s5.txt` a5576223a438c4772ca7f2053871b477;
  - `provenance_a2_s5.txt` e0624a4c4890cd6d4293ac3da216aa5f;
  - `completion_a2_s5.txt` 4dc7fdc2eca43d9498e0829200574957.
- States (md5sum equal to the SAVE lines, `mse_s5_gapB.log` L10–13):
  - state_k60.pt 8ae2825567f750ae401b8d3492f888cf;
  - state_k100.pt 6526b2ff0f785b2b022440d697135d8b;
  - state_k300.pt e6b5a96980dbfe507fcc93c31325683b;
  - state_k500.pt e67f6e939d5ab54951d0649c3c65d9ff;
  - pools.pt bc874b96d9c141e80e01ecc69f82f5af.
- One-step tests: 1.98e12 flops (13120 F; log L93).

## Scored (theory admin tm5, `active/gates/notes/MSEgap_theory.md` L858–861, commit 8fa7556; quoted)
- msegap_B_s5_etastar_k60: "u_c − u1 = −1.0626 (SE 0.027), u_c decreases more; both steps cap-set | **held**".
- msegap_B_s5_etastar_late: "+0.0156 (SE 0.0017) at k=300, +0.0093 (SE 0.0011) at k=500: u1 (derived gain) decreases more at both | **missed**".
- msegap_B_s5_lineopt: "(ii): u_c larger at k=60 (−1.0624) and k=100 (−1.7758); u1 larger at k=300 (+0.0159) and k=500 (+0.0080) | **missed**".
- msegap_B_s5_theory_i: "not measured: the run computes no d_GN, G-norm or cos²_G | missed | not measurable by design".

## The theory side's reading (tm5's diagnosis; not a fact)
tm5, MSEgap_theory.md L862–867 (R-H2b, per-step causes first):
- The leading cause is the **target**: "a target that leaves out the gain's effect on the step's scale and on the edge of R along the step" (L867). That is, the gain changes the step's O4 scale and its radius ρ̂ along u(g). With the scale c held fixed, BG2 "gets the sign WRONG at both early and late states" (L863).
- The estimator is ruled out as the main cause (L864).
- The readout and code show no fault (L865–866).
- tm5 classes this as "a gap in the DERIVED gain theory (MEMORY_GAIN 5W §10.3 …), i.e. exactly BESTGAIN's question" (L867).

This is the theory admin's diagnosis, recorded here as its reading. It is not a measured fact. Its per-step mechanism (the radius of u(g) 2.4–3.8× smaller under the derived gain, cap-bound) is marked unproven (L872).

## Coverage
- MISS-ROUTED (L868–869) and WHY-OPEN (L871–872) to **BESTGAIN** (`active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md`; rev 1.1 at `2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md`). Its M1 tests the per-step best gain at these saved states, so the early-fixed vs late-derived sign change is covered. No new request is filed.
- R-H7 (tm5 L873): no reading of the derived gain as the per-step loss-optimal gain on MSE until BESTGAIN's c(g)+cap target is derived and checked against these four states. D4's MSE leg and any OH1 v5 MSE leg adopting a 5W gain are labelled conditional on BESTGAIN.

*Interpretation (open, separate from the measurement):* the early fixed-gain advantage is large (about 2.4× arm 1's own decrease at k=100, tm5 L863) and coincides with cap-set steps. The late derived-gain advantage is small and not cap-bound. Whether the cap's dependence on g explains both is BESTGAIN's question.
