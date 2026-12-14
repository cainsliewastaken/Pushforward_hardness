# MCOS rev 1: on published SOAP's trajectory, is the part of the first moment m that is not along the current mean gradient batch noise or old gradients? (R20; active role, job 20261213-234204_NONE_followup_9fd4, HEAD b172918)

FOLLOW-UP: R20 -> contract bs_optimizer/active/inbox/2026-12-13_2345_active_R20-contract.md

Status: rev 1, unsigned draft. Nothing has run. It needs the four-role audit, a code audit and a theory prediction. Task id MCOS; run labels `mcos_smoke`, `mcos_ce`.
Request: `2026-12-01_1304_knowledge-admin-km3_R-S2-requests-R18-R20.md` §R20 (F22: cos(m, g_D) 0.009–0.160 at six CE states).

## BGPRIOR test 1 does not print these
BGPRIOR rev 5 reads α at OH1 v4 design states. Its text has no |m|, g_D, cos(m, g_D), F22 or published-SOAP state. This needs its own small contract.

## Decision (R-H00)
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?
- **Precision:** a factor of 2 on one ratio per state (ρ below).
- **Effort: small.** One script, about 1 min of login-node GPU.
- **Limit:** the states are published SOAP's (F22's). The reading says what its fixed-β1 memory holds. It does not measure the design's carried prior (C-R5, C-R6 do) and closes neither option.

## Needed? (R-H0)
- **R-H0a theory:** not decided. Theorems 3.1–3.3 give the transported prior and the gain's form; they do not give the size of the noise or of the transport term at a state.
- **R-H0b knowledge:** F22 and F20 have the cosine only. F22 states that |m|, |g_D|, |ĝ| are not measured. F4 is one state at rate 0.02 with no saved log.
- **R-H0b products:** states at k = 150, 500: reused, `bso_D4/repro_r22/states/state_k150.pt` (md5 fcae3116e772a67c7e8d130ba9830d76), `state_k500.pt` (366d11c86e94ecb6b1be96ed4a571e8b). States at k = 105, 305, 545, 585: made again by replay, because `bso_D3/d3_states` saves θ and d_SOAP only, not exp_avg.
- **R-H0c closed:** no entry found on this question (grep for R20 and E25 in closed/: TRIGGERS_2026-12-01.md and the 2332 proposal list it as open). The closed auditor checks closed/INDEX.md whole.
- **So the task is:** a measurement of what is not known.

## Step indexing (checked against code; the run re-checks it)
- A repro_r22 file at k holds θ_k (after k calls), SOAP's state after call k (`exp_avg` = memory before call k+1, step count k−1) and `gB`, call k+1's batch gradient at θ_k.
- F22's m includes `gB`: m = Q(0.9·exp_avg + 0.1·Qᵀ gB Q)Qᵀ / (1 − 0.9^t), with t = saved step count + 1 (= k). This is `soap_parts` in `bench/d3_scale.py`.
- soap.py (md5 d90c23e2…) rotates exp_avg back before a basis change and into the new basis after it, so m = Σ_i w_i ĝ_i in weight space, with w_i = 0.1·0.9^(k+1−i)/(1 − 0.9^k) over calls i = 2..k+1.
- **Check:** cos(m, g_D) must equal F22's 0.048 / 0.049 / 0.009 / 0.075 / 0.121 / 0.160 within 0.0006. Any other value: stop (indexing or code fault).

## Computation
Per state k ∈ {105, 150, 305, 500, 545, 585}, CE, seed 5, rate 0.025, TF32 off at draws and measurements:
1. Replay published SOAP to call 586 (`d3_scale.replay`, with its F1c held-out check). At 150 and 500, m from the replay equals m from the saved files (relative difference ≤ 1e-6).
2. Group gradients at θ_k: D (1024 sequences, seed 31001) as 32 groups and F (2048, seed 31002) as 64 groups of 32 iid sequences. g_D is the mean over D's groups. These sequences are not in SOAP's training stream.
3. From the n = 96 groups g_j:
   - S = (|Σg_j|² − Σ|g_j|²) / (n(n−1)): unbiased for |ḡ|².
   - σ² = Σ|g_j − mean|² / (n−1): one batch's noise energy.
   - c = m · mean(g_j): unbiased for m·ḡ.
   - SEs of S, σ², c by jackknife over groups.
4. S₂ = Σ w_i² (1/19 at these k). V = S₂·σ²(θ_k): the noise energy the EMA would hold. Q = |m|² − c²/S: the energy of m off ḡ. ρ = V/Q.
5. Printed: |m|, |g_D|, |ĝ| (ĝ = gB), cos(m, g_D), a = m·g_D/|g_D|², |a·g_D|, |m − a·g_D|, S, c, σ², V, Q, ρ, and √(S/(S + σ²/32)) (how much noise in g_D alone lowers the cosine).

**What ρ means [reading].** m = Σw_i ḡ(θ_i) + Σw_i ξ_i. The second term is batch noise, with expected energy Σw_i²σ²(θ_i) if the ξ_i are uncorrelated. The rest of Q is the part of the old mean gradients that is off ḡ(θ_k), which is what transport acts on. Truncations: σ² is taken at θ_k for all past states; the dependence of later θ_i on earlier noise is ignored.

## Reading rule (per state; fixed here)
- S − 2·SE(S) ≤ 0: ḡ is not resolved on 3072 sequences. Report Q = |m|² and V/|m|²; the state does not count.
- **noise:** ρ ≥ 0.5.
- **old gradients:** ρ ≤ 0.25.
- otherwise: **mixed**.
- Over the states: at least 5 of 6 "noise" → the next item is averaging. At least 5 of 6 "old gradients" → the next item is transport. Anything else → the reading does not order the two, and both stay as they are.
- The counts are a convention, not a test. One seed, one loss, one optimizer's trajectory: **preliminary**.

## Prediction (R-H8)
Owed by theory at audit, per state: PREDICT lines for ρ and for the cosine check. The proposer adds none. F22 notes that a cosine near 0.05 fits |m| ≈ 20|ḡ| if batch noise dominates; that is an interpretation, not a prediction.

## New code, cost, run
- `bench/mcos.py` and `bench/run_mcos.sh`: replay and `soap_parts` imported or copied verbatim from `d3_scale.py`; group gradients; the table; refusal to write into an existing OUT; stop on a non-finite value. `d3_scale.py` is not edited.
- Cost: replay of 586 steps (about 2,400 F, F = 1.51e8 flops) plus 6 × 96 group gradients of 32 sequences (about 1,700 F): about 6e11 flops. Wall about 1 min, request 5 min.
- Where: login node GPU through `bench/runq.sh` on the swarm's GPU node, with check_repro REPRO OK and a RUN NOTICE. No Slurm job and no allocation, so nothing is billed. The run waits for the audits and the code audit.
- Outputs: `$SCRATCH/hn_logs/bso_MCOS/` (results.json, per-state table, provenance.txt). No states saved.

## Lookups
- Theory: `theory/THEORY.md` Theorems 3.1–3.3, Lemma 3.4(1), §10.10 item 1. No new mathematics submitted.
- Facts: F22, F20 (1 seed, preliminary), KG1 (D is a stand-in), KG2 (TF32). Assets reused: repro_r22 states, F1c json. Produces one fact (F22's extension).
- Tried before: D3 (bso_D3) kept the cosine only; BGPRIOR and BGKSTEP read design states. Different here: norms, the split, and an unbiased |ḡ|² and noise energy.
- Movement history: R20 requested 2026-12-01, listed as assigned E25, E25 never opened (`knowledge/inbox/2026-12-13_2331_propose-next_knowledge.md`). Stuck loop: no.
