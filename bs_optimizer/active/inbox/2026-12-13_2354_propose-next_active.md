# MCOS rev 2: on published SOAP's trajectory, is the error of the first moment m, as an estimate of the current mean gradient, batch noise or old gradients? (R20; active role, rev 1 from job 20261213-234204_NONE_followup_9fd4, rev 2 from job 20261214-000329_MCOS_revise_b966, HEAD fe73f62)

FOLLOW-UP: R20 -> contract bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md

Status: rev 2, unsigned draft. Nothing has run. It needs the four-role audit, a code audit and a theory prediction. Task id MCOS; run labels `mcos_smoke`, `mcos_ce`. This file is the one of record; `2026-12-13_2345_active_R20-contract.md` holds rev 1's text and is superseded.
Request: `2026-12-01_1304_knowledge-admin-km3_R-S2-requests-R18-R20.md` §R20 (F22: cos(m, g_D) 0.009–0.160 at six CE states).
Rev 2 changes: DF21 cited with a second check at k = 150; the on-hold, measured and planned records on both options named; the split is on |m − ḡ|² (not on the part of m off ḡ); the deciding ratio is in the step's loss metric.

## BGPRIOR test 1 does not print these
BGPRIOR rev 5 reads α at OH1 v4 design states. Its text has no |m|, g_D, cos(m, g_D), F22 or published-SOAP state. This needs its own small contract.

## Decision (R-H00)
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?
- **Precision:** a factor of 2 on one ratio per state (ρ_M below).
- **Effort: small.** One script, a few minutes of login-node GPU.
- **Limit:** the states are published SOAP's (F22's). The reading says what its fixed-β1 memory holds, as an energy share of the gradient-estimate error, not as a measured loss. It does not measure the design's carried prior (C-R5, C-R6 do) and closes neither option.
- **Beside D6 and S5COMMON** (both approved, not yet run): the reading orders the design's next new contract after them. It neither cancels nor replaces either, and D6 still decides whether the D4 line carries the GN-diagonal transport term.
  - "averaging": the next new contract is a theory-derived gain (the direction of OH5). D6 is unchanged.
  - "transport": the next new contract is on transport. If D6 reads (A), it builds on D6's GN-diagonal term; if D6 reads (B) or (C), the old-gradient error stands and the contract is a different form of transport.
  - neither: no new contract follows from MCOS. OH2, OH3 and OH5 stay on hold in all three cases.

## Needed? (R-H0)
- **R-H0a theory:** not decided. Theorems 3.1–3.3 give the transported prior and the gain's form; they do not give the size of the noise or of the transport term at a state. Proposition 5.3 gives the metric the error is read in.
- **R-H0b knowledge:** partly measured.
  - F22 and F20: cos(m, g_D). F22 prints no |m|, |g_D|, |ĝ|.
  - DF21 (`bso_D4/onestep_r22`, θ_150 of published SOAP, rate 0.025, the same D: 1024, seed 31001, TF32 off): |g_D| = 0.1572, |m⁻| = 0.07717, cos(m⁻, g_D) = −0.1229, half-split error of g_D = 0.3338 × |g_D − m⁻|, with |g_D − m⁻| = 0.1835. m⁻ is the memory before call k+1's gradient; this contract's m includes it (m = 0.9·m⁻ + 0.1·ĝ, bias factors within 2e-5 of 1 at these k). F22's reading that a cosine near 0.05 fits |m| ≈ 20|ḡ| is not borne out by DF21's norms (m⁻ is about half of g_D).
  - F4 (rate 0.02, step 105, no saved log): |m − ḡ|²/|ĝ − ḡ|² = 0.20. F5: pooled gain on SOAP's m (stand-in).
  - MCOS adds: m with ĝ, five more states, an unbiased |ḡ|² and one-batch noise energy, the noise share of |m − ḡ|², and that share in the step's metric. No record holds these.
- **R-H0b products:** states at k = 150, 500: reused, `bso_D4/repro_r22/states/state_k150.pt` (md5 fcae3116e772a67c7e8d130ba9830d76), `state_k500.pt` (366d11c86e94ecb6b1be96ed4a571e8b). States at k = 105, 305, 545, 585: made again by replay, because `bso_D3/d3_states` saves θ and d_SOAP only, not exp_avg. D4 rev 2.6/2.7 plans 8 group means of D at k = 150 and 500: MCOS's D groups are consecutive blocks, so it saves those 8 means of 128 at both states for D4 to reuse.
- **R-H0c closed:** not done before. No record makes this split. Each option has records, none of which gives it:
  - on hold: OH2 and OH3 (transport added to SOAP's averaged gradient), OH5 (a measured gain in place of fixed β1).
  - measured: DF6 (transport's one-step value on SOAP's carried memory at θ_150, θ_500 at an independent scale: b − a positive, about 3% and 15% of dec_a at θ_150, about 1% at θ_500; 4 batches, no SE), DF9 (the gains g_a, g_b at the same states).
  - planned: D6 rev 4.8 (the same transport contrast on 64 batches with crossed SE) and S5COMMON readout rev 1.4 (D6-a, D6-b).
- **So the task is:** a measurement of what is not known.

## Step indexing (checked against code; the run re-checks it)
- A repro_r22 file at k holds θ_k (after k calls), SOAP's state after call k (`exp_avg` = memory before call k+1, step count k−1) and `gB`, call k+1's batch gradient at θ_k.
- F22's m includes `gB`: m = Q(0.9·exp_avg + 0.1·Qᵀ gB Q)Qᵀ / (1 − 0.9^t), with t = saved step count + 1 (= k). This is `soap_parts` in `bench/d3_scale.py` followed by its bias factor (L578); `soap_parts` alone returns m without it.
- soap.py (md5 d90c23e2…) rotates exp_avg back before a basis change and into the new basis after it, so m = Σ_i w_i ĝ_i in weight space, with w_i = 0.1·0.9^(k+1−i)/(1 − 0.9^k) over calls i = 2..k+1.
- **Checks (any miss: stop, indexing or code fault):** cos(m, g_D) equals F22's 0.048 / 0.049 / 0.009 / 0.075 / 0.121 / 0.160 within 0.0006; at k = 150, |g_D| = 0.1572 within 0.0005 and |m⁻| = 0.07717 within 0.00005 (DF21).

## Computation
Per state k ∈ {105, 150, 305, 500, 545, 585}, CE, seed 5, rate 0.025, TF32 off at draws and measurements:
1. Replay published SOAP to call 586 (`d3_scale.replay`, with its F1c held-out check). At 150 and 500, m from the replay equals m from the saved files (relative difference ≤ 1e-6).
2. Group gradients at θ_k: D (1024 sequences, seed 31001) as 32 consecutive groups and F (2048, seed 31002) as 64 groups of 32 iid sequences. g_D is the mean over D's groups. These sequences are not in SOAP's training stream.
3. Step metric (Proposition 5.3): |a|²_M = (Pa)ᵀG(Pa), P = SOAP's operator at the state from `soap_parts` (a scalar step size cancels in the ratios), G = Ψᵀ H Ψ on H (256 sequences, seed 31061, in no group), by one forward-mode product per vector (m and the 96 g_j; the sum by linearity). Stand-ins: G is the order-2 cross-entropy truncation on 256 sequences, and P's denominator includes ĝ.
4. From the n = 96 groups g_j, in the Euclidean norm and again in |·|_M:
   - S = (|Σg_j|² − Σ|g_j|²) / (n(n−1)): unbiased for |ḡ|².
   - σ² = Σ|g_j − mean|² / (n−1): one batch's noise energy.
   - c = m · mean(g_j): unbiased for m·ḡ.
   - E = |m|² − 2c + S: unbiased for |m − ḡ|² given m.
   - SEs of S, σ², c, E and ρ by jackknife over groups. H's draw is not carried in the SE.
5. S₂ = Σ w_i² (1/19 at these k). V = S₂·σ²(θ_k): the noise energy the EMA would hold. **ρ_M = V_M/E_M decides.** Printed beside it: ρ_E = V/E (Euclidean), and ρ_Q = V/Q with Q = |m|² − c²/S (printed only: it drops the lag along ḡ).
6. Also printed: |m|, |m⁻|, |g_D|, |ĝ| (ĝ = gB), cos(m, g_D), a = m·g_D/|g_D|², |a·g_D|, |m − a·g_D|, S, c, σ², V, E, E/σ² (compare F4's 0.20), and √(S/(S + σ²/32)) (how much noise in g_D alone lowers the cosine).

**What ρ means [reading].** m − ḡ(θ_k) = Σw_i ξ_i + (Σw_i ḡ(θ_i) − ḡ(θ_k)). The first term is batch noise, with expected energy Σw_i²σ²(θ_i) if the ξ_i are uncorrelated; the second is the lag from old gradients, along ḡ(θ_k) and off it, which is what transport acts on. ρ is V over the whole error, so 1 − ρ reads as the lag share. Truncations: σ² is taken at θ_k for all past states; the dependence of later θ_i on earlier noise is ignored, so the two parts need not be orthogonal and ρ can exceed 1.

## Reading rule (per state, on ρ_M; fixed here)
- E_M − 2·SE(E_M) ≤ 0: the error is not resolved. The state does not count.
- **noise:** ρ_M ≥ 0.5.
- **old gradients:** ρ_M ≤ 0.25.
- otherwise: **mixed**.
- Over the states: at least 5 of 6 "noise" → the next item is averaging. At least 5 of 6 "old gradients" → the next item is transport. Anything else → the reading does not order the two, and both stay as they are.
- The thresholds and counts are a convention, not a test. One seed, one loss, one optimizer's trajectory: **preliminary**.

## Prediction (R-H8)
Owed by theory at audit, per state: PREDICT lines for the cosine check, ρ_M (keys `rhoM_k`), ρ_E (`rhoE_k`) and ρ_Q (`rho_k`). The theory note on rev 1 (`active/gates/notes/MCOS_theory.md`) has lines for the cosine, ρ_Q and ρ_E and none for ρ_M. The proposer adds none.

## New code, cost, run
- `bench/mcos.py` and `bench/run_mcos.sh`: replay and `soap_parts` imported or copied verbatim from `d3_scale.py`; `Gv`'s forward-mode product and Gauss–Newton weighting from `stepgap.py`; group gradients; the table; refusal to write into an existing OUT; stop on a non-finite value. `d3_scale.py` and `stepgap.py` are not edited.
- Cost (F = 1.51e8 flops): replay of 586 steps (about 2,400 F), 6 × 96 group gradients of 32 sequences (about 1,700 F), 6 × 97 forward-mode products on 256 sequences (about 1.4e4 F): about 1.8e4 F ≈ 2.7e12 flops. Wall a few minutes, request 10 min.
- Where: smoke on the login CPU; the run on the login node GPU through `bench/runq.sh` on the swarm's GPU node, with check_repro REPRO OK and a RUN NOTICE. No Slurm job and no allocation, so nothing is billed. The run waits for the audits and the code audit.
- Outputs: `$SCRATCH/hn_logs/bso_MCOS/` (results.json, per-state table, D's 8 group means at k = 150 and 500, provenance.txt). No states saved.

## Lookups
- Theory: `theory/THEORY.md` Theorems 3.1–3.3, Lemma 3.4(1), Proposition 5.3, §10.10 item 1. No new mathematics submitted.
- Facts: DF21, F22, F20 (1 seed, preliminary), F4, F5, DF6, DF9, KG1 (D is a stand-in), KG2 (TF32). Assets reused: repro_r22 states, F1c json. Produces one fact (F22's extension).
- Tried before: D3 (bso_D3) kept the cosine only; D4 (DF21) has the norms of m⁻ and g_D at one state; BGPRIOR and BGKSTEP read design states. OH2, OH3, OH5 (on hold), D6 and S5COMMON test the options on steps, not this split.
- Movement history: R20 requested 2026-12-01, listed as assigned E25, E25 never opened (`knowledge/inbox/2026-12-13_2331_propose-next_knowledge.md`). Stuck loop: no.
