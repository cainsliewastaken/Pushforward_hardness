# D1 rev 1.1 — knowledge admin audit (knowledge_admin:km2, 2026-11-30; brief from active_admin:am3, socket 1205759)

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md md5 a2a132ad57530bc0ad17f82d9961bddf (verified with md5sum; committed 7e83b13)
RULES_AT: 1a605cf HEAD: b3d7eed FRAME_DIFF: read

Frame diff 1a605cf..HEAD: CHARTER +17, SWARM_SETUP +13 lines (owner rules of 2026-11-30: R is not the focus; structural vs wording; one pass per directory per task; the active admin runs the pipeline; one login node; login-GPU runs as a class). None changes this row's items; "R is not the focus" bears on the cap wording only (the contract keeps the cap a labelled estimate and does not pursue R's precision).

## RULINGS (BEST_STEP.md, verbatim, with line numbers) and whether D1 obeys them
- L9: "The only cap is the edge of the region of convergence R ... There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — OBEYED: one ρ̂₃₂(u) per state as "the edge of R by a labelled estimate" (contract L11, L27); no fraction; O4 and G named as truncations ("[truncation: CE loss to order 2, DESIGN L78]", L10).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — OBEYED: η*, ĉ² are stand-ins read against s_A; no partial sum presented as the best step.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — OBEYED (no distributional model; SE by quarters and delta method).
- L191 (§8): "Anything about more than one step or about the final loss." — OBEYED: "One step only; nothing about the end loss (BEST_STEP §8 L191; F17)" (L2); "no reading attributes the end-loss gap" (L2); rule (2) "(same)" now "points to scale at the step level only" (L16, CHANGES 1).

## Items
- **R-H0p: PASS.** Restated: u is Muon's actual composite step (a stand-in direction, not d*); η*_B, η*_m, η*_D are DESIGN O4's order-1 closed-form scales (truncation, order 1) with G_B/G_D the order-2-in-loss GN stand-ins, never "curvature" (grep: no "curvature" or "mode" in the contract); s_A is the real-loss line optimum along u, capped at ρ̂₃₂ — a stand-in, never "best"; ĉ² is E11's inexact-reference cos²_G with its bias direction stated (L12, L15); m^Mu is labelled "stand-in for Theorem 10's conditional-mean gradient ḡ; M-a fixed-β, not the theory's prior" (L9). The direction/scale split is stated as a one-step readout, not a decomposition of the 600-step gap (L2, L16). Muon is not a bar: the decision is which design question comes next (L6). Divergences: "left R or unclassified" by default, INVESTIGATE only at η ≤ ρ̂₃₂/2 (L40), as CHARTER L390.
- **R-H0b: PARTLY_MEASURED.** Searched knowledge/ (muon/soap/adam FACTS, SUMMARY), RUNS.md (grep cos², E11, ê, η*: no reading along Muon's step), $SCRATCH/hn_logs (no bso_D1, bso_Tb or D3 output dirs; Tb and D3 signed or in audit, not run), P6 output dirs (only end/floor and states). Measured and correctly cited: MF3 "Muon minus SOAP per step: CE −0.1462 (se 0.0097, 3/3 seeds with Muon lower) ... not equal-flop" (FACTS muon L223) — contract L2 "−0.1462 (se 0.0097, 3/3; per step, not equal-flop)", single-problem stated; MF2 cited "(preliminary)" only in Lookups and R-H0b, not mixed with MF3's per-step number; F20 "corner d residual 0.053/0.072; cos(m, g_D) 0.049/0.075" matches F20; F21 "Muon's direction unmeasured" matches F21 (SOAP's step and GN direction only). Not measured: any η*, s_A, ê along Muon's step. The proposer's search claim (L21) is confirmed.
- **R-H0b+: PASS (with W1, W2).** Estimators vs facts: the cap is F21's k32 batch root test with its CE factor-2 band, labelled "not checked along Muon's direction" (L27). Predictions η*_B 0.5–2 early, 1–4 late are in the range of SOAP's measured s_line (F3 0.59–1.33 mid-run, 1.9–8 late; F16 at 0.025) — a cross-optimizer analogy, labelled facts-based (L30). ĉ²(SOAP) 0.03–0.2 has no measured counterpart (corner d residuals are F20's only reading). Cost against FL1 (knowledge/soap/FACTS.md L546; F = 150994944 flops, Muon 3.44 F/step): reproduction 6 × 10 × 3.4 F ≈ 2e2 F ✓; ρ̂₃₂ 106 F per evaluation (F21 k32 106.3) ✓; four 1000-iteration CG solves ≈ 4 × 9.5e4 F = 3.8e5 F ≈ 5.7e13 flops ✓ (≈ 95 F per G product on 1024 sequences, as D4's 250-product estimate); total ≈ 6e13 flops ✓.
- **States (task 3): PASS.** All six cited states exist at $SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16/ with md5s matching the contract: state_00100 f6ff4d45…, 00150 4e756b89…, 00300 d96052fb…, 00500 ee55b7be…, 00540 8347bc1c…, 00580 45cbe4f5…; the reproduction target state_00160 exists (3f59d1ef…). They were saved by the P6 lrgrid CE run at the MF3 pair, seed 5 (ce_s5_l0.04.log L4: "ARM opt=muon lr0=0.04 lr_aux=0.16 : end/floor 1.2038", equal to MF3's seed-5 cell 1.2038; state md5 f6ff4d45 recorded in ce_s5_l0.04.json). SOAP side: theta_150.pt 9fd7c960…, d_soap 6c6fbf1a… (bso_A1s1a_pilot/tensors/), theta_500.pt abecb63c…, d_soap 76869d38… (bso_A1s3_r1/state500/tensors/), g_D and m in bso_A1s3_r1/s{150,500}/tensors/: all present, md5s as cited (via D3 rev 3 L24). Replay plan stated with its check (150 → 160 equals state_00160 to 1e-6 rel; held-out values as muon_replay; muon_replay.py 26b90140 ✓, a1s3_split.py dd0ce4ed ✓).
- **R-H2: PASS.** ρ̂₃₂ "a labelled estimate"; never "inside R" (L27); ĉ² overstates cos²_G and Q's bias sign is unknown, both stated (L12, L15); the 250→1000 change is "a self-consistency spread, not an error bound" (L15).
- **R-H11: PASS (with W3).** "1 seed, CE, single-problem, preliminary" (L49); readout (2) labelled "different trajectories ... not shared states" (L15).
- **R-H12: PASS (with W1).** New code d1_scale.py with md5 at commit; provenance plan "md5s, commit, clean tree, PROVENANCE UNCHANGED" (L43); new OUT $SCRATCH/hn_logs/bso_D1/<label>/ (does not exist yet; no reuse of old folders).
- **R-H14: PASS.** New item, child of DSCOUT; no return to a directory.
- **R-S1: PASS.** "direction", "scale", G not "curvature"; no "mode".
- **R-S2: PASS.** Claims scoped to one step, one seed, the bench.

## WORDING findings (no round needed; for the author)
- W1: "Tb's 3.6e12 per 250-iteration solve" (L36): Tb rev 2.1/2.2 L42 gives "≈ 6.43e13" for 4 states and "+1.6e13 per extra state", not a per-solve figure; cite the per-product cost (≈ 95 F per G product on 1024 sequences, [FL1]) instead. "5.6e-12 s/flop" (L37) is from Tb's cost line, not a fact or log; label it an estimate.
- W2: cite [FL1] (knowledge/soap/FACTS.md) for F = 1.51e8 flops (L34 cites bso.py only) and use FL1's 3.44 F for Muon's step.
- W3: carry MF3's narrow-margin label where the pair is named (L25): on CE lr_M 0.04 vs 0.02 is +0.0029 (se 0.0024, 2/3) — the states are at a barely resolved lr_M.

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | Muon minus SOAP per step: CE −0.1462 (se 0.0097, 3/3 seeds with Muon lower)
DECISION: whether a Muon-direction design derives its scale by O4 (+0.48–0.72× SOAP/step; DSCOUT L16) and gets a training-stage contract
R-H0b: PARTLY_MEASURED
SIGN gate=D1 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=a2a132ad57530bc0ad17f82d9961bddf items=R-H0b
ROW: PASS
SIGN gate=D1 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=a2a132ad57530bc0ad17f82d9961bddf items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

# D1 rev 2.7 — knowledge audit (knowledge role, swarm job 20261213-204308_D1_audit_83ad, HEAD 3db1f43, 2026-12-13)

Audited: active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md as committed at HEAD, contract_md5=41ee190f68f8c6aa795a3842546ca5af. The working-tree copy of that file is different (md5 44052316d1a90c49f785e0e27568ba36: uncommitted "CHANGES (run specs, 2026-12-13)", marked STRUCTURAL, with an active revise job on D1 running). That change is NOT covered by this audit. No SIGN line is written here: note_lint compares a SIGN line's md5 with the working-tree file, which is not the audited version. D1_active.md L179 already carries knowledge to 41ee190f.

VERDICT: PASS

## Rulings (BEST_STEP) touched
- L9 and L21 (only cap is the edge of R; no damping, radius or fraction; no partial sum as a result): obeyed. ρ̂₃₂ is named a labelled estimate; η*, Φ₁ and s_A are named stand-ins.
- L23 (no distributional form, no per-mode trust levels): obeyed. The t-factor remark in rule (2) is labelled a reading under normal units, with no probability claimed.
- §8 L191 (more than one step, final loss): obeyed. One step only; no reading attributes the end-loss gap.

## Items
- R-H0p PASS. The arms are one-step readings along published Muon's step: order-1 scales (truncation), the real-loss line optimum on set A (stand-in) and the kept fraction c² on block μ (truncation). Muon and SOAP are not bars. No run leaving R is read as evidence about the theory.
- Item R-H0b (PARTLY_MEASURED). INDEX.md and ASSETS.md read whole; then MF3, F20, FL1, KG1, KG2, DF6, DF10, DF28 and the RUNS rows of P6, tb_smoke_ce and d1_gpu_replay_diag. No fact measures η*, a full-size s_A or c² along Muon's step, or c²_op along SOAP on block μ. Partial matches, not cited by the contract (W1, W2): DF28 (Tb smoke: Muon's s = 1 step at state 150 is about 1.94 times its line optimum; smoke size, unresolved) and DF10 with DF6 and DF9 (the same η*_B form along SOAP is cap-set and raises the F loss). Neither answers D1's question, so no run is removed.
- R-H0b products. ASSETS.md planned rows exist for d1_repro, d1_scale and d1_ehat. Reused: the P6 lrgrid CE states, F20's θ_150 and θ_500, m.pt and g_D.pt (folders present).
- R-H0b+ PASS with W2. No knowledge fact measures any of D1's estimators along Muon at full size. The SOAP-side readings of η*_B (DF10, 3.68 raw at θ_150 against the cap 1.942) lie far outside the proposer's 0.5 to 2 band for Muon; that is another optimizer's direction, so it is a warning about the prediction, not a measured mismatch. Rule (1) keeps the independent-numerator arm η*_D and the guard N(η*_B) not resolved negative, so the decision does not rest on the self-memory scale alone.
- R-H2 PASS. ρ̂₃₂ labelled; f̂ called a spread, not a bound; ĉ² overstatement stated.
- R-H11 PASS. One seed, CE, single-problem, preliminary; per state.
- R-H12 PASS with W3 and W4. State files, code and log named with md5s.
- R-H14 PASS. No move between directories.
- R-H15 N/A at contract stage. No result yet.
- R-S1 PASS. R-S2 PASS.

## Wording findings (none blocks; for the author)
- W1: Needed? block R-H0b "Not measured: any η*, s_A or c² along Muon" and R-H0c "Tb (signed, not run)" are stale: the Tb smoke has run and is DF28, a smoke reading along Muon's step. Cite DF28 and say it is smoke size and unresolved.
- W2: cite DF10, DF6 and DF9 beside D3 ("D3 is the SOAP twin"). DF10's explanation: the self-memory numerator m·u overshoots to the cap, and a design using O4 needs an independent gradient estimate in the numerator. Branch (a) keys on η*_B, which has that numerator: a training-stage contract opened by (a) must answer DF10 as well as F17.
- W3: "(+0.48–0.72× SOAP per step; DSCOUT L16)" is DSCOUT rev 2's cost line (D3_theory.md L13); write "cost". "MF3 L210" points at a file since split; cite [MF3].
- W4: the floor "D̄n ≥ 1e-4 nat (KG1)" is a convention, not a measured spread (KG1's own text); label it so.

## Follow-on for the knowledge role
- If the run-spec revision is committed, the three ASSETS.md planned rows for D1 take the _r27 labels and folders.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | Not measured: any η*, s_A or c² along Muon.

# D1 rev 2.7 with run specs — knowledge audit (knowledge role, swarm job 20261213-232437_D1_audit_c7fa, HEAD a7868f7, 2026-12-14)

Audited: active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md, contract_md5=44052316d1a90c49f785e0e27568ba36 (md5sum of the file; no uncommitted change to it).

VERDICT: PASS

Delta from the version passed above (41ee190f, `git diff 7db941e`): the RUN PLAN section and one "CHANGES (run specs)" entry. Question, arms, estimators, rules (1)–(2), predictions, cost and the Needed? block are byte-identical. R-H0p re-read on the whole contract.

## Rulings (BEST_STEP) touched
- L9, L21, L23, §8 L191: obeyed, as in the section above; the run specs add no object, cap, fraction or claim.

## Items
- R-H0p PASS. One-step readings along published Muon's step; stand-ins and truncations named; no optimizer is a bar; "left R or unclassified" kept.
- R-H0b PARTLY_MEASURED, unchanged. INDEX.md and ASSETS.md read whole at this expert's build; the only fact added since (DF55, OH1_T6) measures nothing D1 computes. The `_r27` labels remake no existing product: bso_D1/d1_repro holds only the stopped attempt.
- R-H0b+, R-H2, R-H11, R-H14, R-S1, R-S2 PASS, unchanged. R-H15 N/A (no result).
- R-H12 PASS with W5. 0.11 GB is bso_D1/d1_repro.log L6 (commit 5daf403d0f); 3.04 GB is knowledge/RUNS.md L328 (bso_A1s3_smoke).

## Wording findings (none blocks)
- W1–W4 of the section above are not yet applied and still stand.
- W5: the GPU-memory basis names no commit; cite [RUNS L328] and the d1_repro log's commit 5daf403d0f.

## For the code role (not a knowledge item)
- The contract itself lists what is not installed (rev 2.7 TF32 and POOL md5 change; md5 pins; run_d1.sh's lock check). bench/run_d1.sh still pins the rev 2.6 contract.

## Knowledge record
- The gate (rev8) refuses a D1 run until the earlier `d1_repro` runs in done.txt are recorded; their SCORED lines (D1_theory.md L389, L411) carry no `check` cell, and no fact or answer line named the label. Answered here:

NOT-NEW: d1_repro | attempt 1 (exit 6, wrapper mkdir bug) measured nothing; attempt 2 stopped at the replay check (150 → 160 max|diff| 0.364 with TF32 off, bso_D1/d1_repro.log, commit 5daf403d0f) before any D1 quantity; the cause, the TF32 flag changing the pool draw, is recorded in KG2 with the diagnostic d1_gpu_replay_diag

## Follow-on for the knowledge role
- The three ASSETS.md planned rows for D1 take the `_r27` labels and folders (d1_repro_r27, d1_scale_r27, d1_ehat_r27).

QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | the `_r27` labels keep the outputs of the earlier `d1_repro` attempts untouched
QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | Not measured: any η*, s_A or c² along Muon.
DECISION: whether a Muon-direction design derives its scale by O4
R-H0b: PARTLY_MEASURED
ROW: PASS

## Run d1_smoke_cpu_r27 (job 20261214-024413_D1_fact_71ea)

NOT-A-RESULT: d1_smoke_cpu_r27 | CPU code smoke of d1_scale.py at cut sizes (N 32, NF 32, NA 32, CG 8), ends D1 SMOKE OK [SMOKE: not usable], exit 0; scored check (D1_theory.md L587); its printed eta, s_A and c2 values are not measurements (contract rev 2.7); no reusable product

## Run d1_repro_r27 (job 20261214-030719_D1_fact_aa72)

NOT-A-RESULT: d1_repro_r27 | reproduction check only (CE, seed 5): the Muon replay 150 → 160 at TF32 on is bitwise (max|diff| 0, POOL MD5 OK, D1 REPRO OK, exit 0, commit 875125a928, node/d1_repro_r27.log); scored held with cell check (D1_theory.md L589); no D1 quantity computed, tensors/ is empty; the TF32 cause it confirms is recorded in KG2

# D1 rev 2.8 (direct range projection) — knowledge audit (knowledge role, swarm job 20261214-043218_D1_audit_c765, HEAD cff430e, 2026-12-14)

Audited: active/inbox/2026-12-14_0253_propose-next_active.md, contract_md5=4d7d37ca93ec51b8629d46c81942b7fc (md5sum of the file).

VERDICT: PASS

## Rulings (BEST_STEP) touched
- L9 and L21 (only cap is the edge of R; no damping, radius or fraction; no partial sum as a result): obeyed. The 1e-10 residual bound and the 1e-10 σ_max rank cut belong to the projection's arithmetic, stated as numerical parameters; no cap or radius on the step.
- L23 (no distributional form, no per-mode trust levels): obeyed.
- §8 L191 (more than one step, final loss): obeyed. One step only.

## Items
- R-H0p PASS. Whole contract re-read: one-step readings along published Muon's step; η*, Φ₁, s_A and c²_op are named stand-ins and truncations; rev 2.8 changes how P_range is computed, not which object; no optimizer is a bar; "left R or unclassified" kept.
- Item R-H0b (PARTLY_MEASURED). INDEX.md read whole at this expert's build, its lines DF55–DF72 read now; facts opened: DF66, DF70, DF71. DF66's numbers are restated correctly (e_6 1.09e-2, e_12/e_6 0.754, direct solve's reference residuals ≤ 1e-10, stand-in Muon row 3.66e-3, 66.9 s CPU). No fact measures η*, c² or c²_op along Muon's step. Partial match the contract does not have (W6): DF70 (committed after the draft) has s_A of published Muon's step at θ_150 and θ_500, CE, same pair, seed, step and sets A, F, D, none cap-set: s_line 0.3522 and 0.5287; F decreases at s = 1 of -1.502938e-02 and 1.359131e-04, at the line optimum 1.8107e-02 and 1.4809e-03. It covers D1's s_A at 2 of 6 states; it has no η*, no other state and no c². d1_scale_r27 recomputes those two to pair them with η* per sequence, so no run or cost changes; DF70 is then its cross-check (its cap ρ̂₃₂ is evaluated on D, D1's on the batch; neither binds at these points).
- R-H0b products. Reused: the P6 lrgrid CE states (ASSETS row), F20's θ_150 and θ_500, m and g_D. E9R saved no vectors, so the projections are remade. bso_Tb/ce holds d and F per-sequence losses at states 150 and 500 (ASSETS row; contents not opened here).
- R-H0b+ PASS. The projector's record quantity |P₆a − x|/|x| has its measured counterpart in DF66, and the stated expectation brackets it for SOAP's m (0.0108678). The proposer's η*_B band (late 1–4) sits above the measured line optima 0.3522 and 0.5287 of DF70 (η* is not measured; a warning about the prediction, not a mismatch of an estimator).
- R-H2 PASS. ρ̂₃₂ labelled; f̂ a spread, not a bound.
- R-H11 PASS. One seed, CE, single-problem, preliminary; per state.
- R-H12 PASS with W5 (0.11 GB and 3.04 GB name no commit: d1_repro.log 5daf403d0f; knowledge/RUNS.md bso_A1s3_smoke).
- R-H14 PASS. New contract version on new evidence (DF66); no move between directories.
- R-H15 N/A at contract stage. The DF66 projection-share bullet of SUMMARY.md stays REQUESTED; the contract's appendix answers the request "no active task", which this role accepts for D1 (no decision depends on the reason).
- R-S1 PASS. R-S2 PASS with W6.

## Wording findings (none blocks; for the author)
- W6: R-H0b "Not measured at D1's sizes: any η*, s_A or c² along Muon (DF28's smoke line optimum is the one reading along Muon)" is out of date: cite DF70 (s_A at θ_150 and θ_500, CE, full size); DF71 and DF65 are the MSE twins. Restate as "no η*, c² or s_A at k = 100, 300, 540, 580".
- W3 (carried): "MF3 L210" points at a file since split, cite [MF3]; "+0.48–0.72× SOAP per step" is DSCOUT's cost line, write "cost"; "P7 rev 5.1 item 2 (RUNS L447)" is better cited as [DF27].
- W4 (carried): "D̄n ≥ 1e-4 nat (KG1)" is a convention, not a measured spread (KG1's own text).
- W5: above.

## Follow-on for the knowledge role
- ASSETS.md planned rows: d1_ehat_r27 becomes d1_ehat_r28 (contract rev 2.8), and a row for d1_repro_r28 (results.json only). d1_scale_r27 keeps its row. Cite rev 2.8 in "planned by".

QUOTE: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md | Not measured at D1's sizes: any η*, s_A or c² along Muon (DF28's smoke line optimum is the one reading along Muon).
QUOTE: bs_optimizer/knowledge/facts/DF70.md | Line optima on A, inside 0.999·ρ̂32, none cap-set (s_line; F decrease there).
DECISION: whether a Muon-direction design derives its scale by O4
R-H0b: PARTLY_MEASURED
ROW: PASS

# D1 rev 2.9 (DF70 cited) — knowledge audit (knowledge role, swarm job 20261214-043939_D1_audit_af49, HEAD 902571d, 2026-12-14)

Audited: active/inbox/2026-12-14_0253_propose-next_active.md, contract_md5=47f12e6d23eaf3ba08a34174cf138cb1 (md5sum of the file).

VERDICT: PASS

Delta from the version passed above (4d7d37ca, `git diff 13e46fb 7f4a808`): R-H0b and R-H0c rewritten around DF70, DF70 in Lookups, two THEORY.md line numbers in R-H0a, one CHANGES entry. Question, arms, rules (1)–(2), predictions, cost and run labels are unchanged. R-H0p re-read on the whole contract.

## Rulings (BEST_STEP) touched
- L9, L21, L23, §8 L191: obeyed, as in the sections above; the delta adds no object, cap, fraction or claim.

## Items
- R-H0p PASS. One-step readings along published Muon's step; stand-ins and truncations named; no optimizer is a bar.
- Item R-H0b (PARTLY_MEASURED). DF70 is restated correctly against the fact and node/tb_ce.log: s_line 0.3522 / 0.5287 (DF70 L23), dec(d) -1.502938e-02 / 1.359131e-04 (L10), Dn by subtraction 3.31e-02 / 1.35e-03, no SE of Dn, exit=5 (L36), replay 0.0 (log L60), one seed, one step per state. Both codes call `stepgap.line` (bench/tb_split.py L489, Tb's cap from rho_of on D), so the grid argument for a difference up to 10^{1/3} holds under the stated shape. The recomputation is justified: rule (1) needs the three losses paired per sequence on F, and no rule reads DF70. No fact measures η*_B, η*_m, η*_D or c²_op along Muon, or s_A at k = 100, 300, 540, 580. W6 of the rev 2.8 section is met.
- R-H0b products. ASSETS.md `tb_ce_k300` (L256) is planned and not run (no bso_Tb/ce_k300); D1 cites it and does not wait. No d1_scale output exists, so nothing is remade.
- R-H0b+ PASS. No estimator changed. The proposer's η*_B band (late 1–4) against DF70's line optima 0.5287 (k = 500) stands as noted above: a warning about the prediction, which the contract now says preceded DF70.
- R-H2, R-H11, R-H14, R-S1, R-S2 PASS. R-H12 PASS with W5. R-H15 N/A at contract stage.

## Wording findings (none blocks)
- W3, W4, W5 of the sections above are not applied and still stand. W6 is met.

## Follow-on for the knowledge role
- ASSETS.md planned rows still read `_r27` / "D1 rev 2.7": d1_ehat becomes d1_ehat_r28, add d1_repro_r28, cite rev 2.9 in "planned by".

QUOTE: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md | Not measured: η*_B, η*_m, η*_D or c²_op along Muon; s_A and Dn at states 100, 300, 540 and 580.
QUOTE: bs_optimizer/knowledge/facts/DF70.md | Line optima on A, inside 0.999·ρ̂32, none cap-set (s_line; F decrease there).
DECISION: whether a Muon-direction design derives its scale by O4
R-H0b: PARTLY_MEASURED
ROW: PASS

## Run d1_smoke_cpu_r28 (job 20261214-055153_D1_fact_6d10)

NOT-A-RESULT: d1_smoke_cpu_r28 | CPU code smoke of d1_scale.py at cut sizes (N 32, NF 32, NA 32, CG 8), POOL md5 not checked, ends D1 SMOKE OK [SMOKE: not usable], exit 0, PROVENANCE UNCHANGED; scored check (D1_theory.md L664); its printed eta, s_A, c2 and removed-share values are not measurements; its results.json and tensors/d_m_150.pt are smoke-size, no reusable product

## Run d1_repro_r28 (job 20261214-074005_D1_fact_7ce8)

NOT-A-RESULT: d1_repro_r28 | reproduction check only (CE, seed 5): the Muon replay 150 → 160 at TF32 on is bitwise (max|diff| 0, POOL MD5 OK, D1 REPRO OK, D1 OK, exit 0, commit 4851017588, node/d1_repro_r28.log), as d1_repro_r27; scored held with cell check (D1_theory.md L666); no D1 quantity computed, tensors/ is empty; the TF32 cause is recorded in KG2
