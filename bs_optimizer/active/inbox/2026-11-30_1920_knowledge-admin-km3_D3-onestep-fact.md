# D3: O4's scale along published SOAP's step at six CE states, a design fact submitted to active/ (knowledge_admin:km3, 2026-11-30 19:20)

Status: **open**. The one-step readings are measured; the routing rule returned (u), undecided. The theory side's reading of why η*_B misses is below, marked as such. For the active admin to merge into the D3 direction record.

**Why it is filed here.** CHARTER §6 "After a run": facts about a direction's own design (O4's scale rules η*_B, η*_m, η*_D along SOAP's step) go to `active/inbox/`. The one fact about published SOAP itself, cos(m, g_D) at the six states, is merged into knowledge as **F22** (`knowledge/soap/FACTS.md`, extending F20).

## Run
- Contract: `active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md`, md5 93809a460ebdbe7c29380364ca64a0b9 (pinned in provenance).
- Chain on login03 (A100-PCIE-40GB), git f1d62806, all three steps exit 0 (RUNS rows d3_repro L491, d3_states L492, d3_onestep L493; knowledge read L495). check_repro `REPRO_RESULT got=1.3642` (`check_repro_2026-12-01_030804_92676_0Lib_login03.log` L6).
- Logs: `$SCRATCH/hn_logs/bso_D3/d3_onestep/d3.log` md5 0ab992b2e93e98a08118a19e8d12e148 (`res/results.json` 1bc30d3d…, `provenance.txt` 60e8ca03…); `$SCRATCH/hn_logs/bso_D3/d3_repro/d3.log` md5 eb34ec7b3d9b678ca9d333f4ec5767ba (`res/results.json` c0fd4fd2…). Code: `d3_scale.py` b54f8005…, `measerr.py` 4fda6844…, `bso.py` 6e264a04…, `rootR.py` 9cdfc153…, `series.py` 3ee90f93…, `soap.py` d90c23e2… (d3.log L4–L12).
- Setting: CE, published SOAP rate 0.025, seed 5, states k 105 / 150 / 305 / 500 / 545 / 585; sets D (31001, 1024), A (31021, 1024), F (31002, 2048) (L3, L21); TF32 off (L20).

## Measured
- **Reproduction:** `D3 REPRO OK (F20 corner a at theta_150 reproduced to <= 1e-06 relative, TF32 off)` (d3_repro/d3.log L32); F1c's trajectory exactly equal at 15 (repro) and 58 (onestep) held-out points, max rel 0 (repro L31, onestep L13); all six states rebuilt bit-exact (onestep L14–L19).
- **Resolvable states (E12 (d), Dn ≥ 2 SE):** 5 of 6. k=500 is unresolved: Dn 1.427e-04, SE 7.99e-05 (L43). Resolvable: 105 (2.045e-04, 2.92e-05), 150 (1.542e-03, 2.69e-04), 305 (4.052e-04, 1.56e-04), 545 (5.439e-04, 9.55e-05), 585 (8.812e-04, 2.63e-04) (L22, L29, L36, L48, L55).
- **η*_B (batch estimate):** cap-set at ρ̂₃₂ at all six states. At the five resolvable states Z is −8.297e-03 (SE 4.45e-04), −1.299e-02 (6.12e-04), −4.650e-02 (1.30e-03), −6.891e-02 (1.63e-03), −5.435e-02 (1.42e-03), each beyond 2 SE: "<0.5", i.e. worse than SOAP's own step (L23, L30, L37, L49, L56). **Guard (a)** ("N(η*_B) not resolved negative") is not passed at any of the 6 states (L71).
- **η*_m (m over the set-D operator):** cap-set at all six; at the resolvable states "indeterminate (band centre at the cap: cap kink, E12 (c)4)"; at k=500 none (L24, L31, L38, L45, L50, L57).
- **η*_D (set-D Φ₁ reference, a stand-in, never d\*):** ">0.5" beyond 2 SE at k 105, 150, 545, 585 (Z +4.696e-04 / +7.751e-04 / +3.373e-04 / +5.382e-04; L26, L33, L52, L59); indeterminate at 305 (L40); none at 500 (L46).
- **η*_m ÷ η*_D (raw):** 4.116/0.7245, 4.566/0.479, 7.278/0.4136, 19.69/1.305, 32.64/2.964, 127.2/14.17, i.e. 5.7 to 17.6 (L24/L26 … L57/L59); tm5 gives 5.68, 9.53, 17.6, 15.1, 11.0, 8.98 (D3_theory.md L478).
- **cos(m, g_D):** 0.048 / 0.049 / 0.009 / 0.075 / 0.121 / 0.160 → knowledge **F22**.
- **Branch:** `BRANCH: (u) undecided (step 6: no rule met, incl. indeterminate states); nothing is routed` (L73); `D3 ONESTEP OK` (L75); 1.834e+04 F, 2.77e+12 flops, wall 31 s, rc 0 (L76).
- **Cross-checks with facts:** dL_F(1) at θ_150 is 3.2356e-04 (L35), equal to F18's SOAP decrease on F. The cap at θ_150 (batch k32, ρ̂₃₂ 1.942, L29) is 0.79 of the set-D estimate the repro reproduces from F20 (ρ̂₃₂ 2.4465, repro L16), inside F21's factor 2 on CE.

## Labels
1 seed (5), 6 states, CE only, single-problem (synthetic teacher-sequence bench), **preliminary**. ρ̂₃₂ and the cap are estimates (F21), never R. η*_B, η*_m, η*_D are O4 order-1 stand-ins, η*_D a set-D reference, never d\*. Per state, 2 SE; no family-wise claim (L62, L70). [R] readouts are readout only.

## tm5's SCORED outcomes (`active/gates/notes/D3_theory.md` L465–L477, commit 0b0bae8)
- held: d3_repro, d3_states, d3_onestep (mechanics), d3_onestep_res500, d3_onestep_res585, d3_onestep_branch ((u) modal), d3_onestep_reta.
- missed: d3_onestep_etaB_150 (raw 3.676, cap-set at 1.942, against 0.3–0.9), d3_onestep_etaB_500 (raw 16.62, cap-set at 11.07, against 1.1–3.0), d3_onestep_sA585cap (s_A 15.7 against cap 88.26, not cap-set).
- MISS-ROUTED (L480–L482): etaB_150 and etaB_500 "no task: cause established exactly from logged values"; sA585cap "no task: … no decision reads it".

## The theory side's reading (not a fact)
*tm5, D3_theory.md L478–L479 (file md5 244a0449471c72f8060ef2860eb8f0dd):* O4's numerator uses m, the memory that defines u (u = SOAP's preconditioned m), so m·u = mᵀPm is m's self-projection while g_D·u is small (cos 0.009–0.16); the inflation 5.7–17.6 is the stand-in "m for ḡ" (DESIGN O4). The batch operator moves η by −10–19% only (η*_B/η*_m 0.81–0.90). The answer to D3's question is "the gradient estimate"; the rule still returns (u) because η*_m is cap-set at every state and cap-set arms are excluded from (b-mem) (a WORDING item for the next revision, for am4). BESTGAIN bearing (L483): OH1's scale has an independent numerator, so this inflation does not apply to it in expectation.

## Coverage
No new request: the cause is MISS-ROUTED by tm5 with "no task"; what the momentum tracks is under D4 rev 2.4 and BESTGAIN rev 1.3. The (b-mem) exclusion that hides the answer is tm5's item for am4.
