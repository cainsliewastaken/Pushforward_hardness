# BGPRIOR rev 4 — how the design combines the carried prior m⁻ with the reading ν: is one signed scale on −G̃⁺(m⁻ + gν) what costs the step, state by state? (active admin as proposer, active_admin:am4 (expert fork), 2026-12-01)
Status: rev 4, unsigned draft. It supersedes rev 3 (`2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md`, 99d99ab2387df3cd878f52ee4ced36fe), which met M1–M6 and was blocked on the theory row by one new must, M7 (BGPRIOR_theory.md L88 ff., 378b6dc; ROW FAIL at 99d99ab2). Rev 4 applies M7 as the note's text fix wrote it, plus wording W1, W2 and the readout labels (CHANGES rev 3 → rev 4); nothing else changes, so it gets a delta check. Rev 2 (291720e447a355ccd58ac036f3597720) was blocked on M1–M6 (4f2eb73), applied in rev 3.
- **Redraft rule.** A new file with a new md5; rev 3 is not edited and its INDEX row says "superseded by rev 4" (SWARM_SETUP §0c "Structural vs wording vs code").
- **Source.** The theory admin's test request `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (tm5; WHY-OPENs for bestgain_grid_mse and bestgain_grid_ce in BESTGAIN_theory.md; it also routes the oh1v4mse_{a1,a2,paired}_s{5,6} WHY-OPENs of OH1v4MSE_theory.md). tm5's answers: `$SCRATCH/hn_logs/held/admins/theory5/forks/bgprior_q_1.answer.txt` (items 1–7) and BGPRIOR_theory.md (M1–M6, points 1–3).
- **Relation to the several-step task drafted in parallel (fork R14_1; owner: the two proceed in parallel):** the two run independently, and this task depends on that one's outcome only where M5's condition (iii) asks whether the trajectory readout is ruled out.

**Why question.** At BESTGAIN's shared prior, ppool's ĝ beats the fixed g = 0.1 at every state, and the per-step best gain at the design's own scale and cap is ≥ 0.45 (MSE) or at the grid top g = 1 (CE). These are BESTGAIN_theory.md scoring numbers (seed 5, 8 batches, preliminary). On the arms' own runs the fixed gain wins: msegap_B k=60/100, OHCE CE k=100 (+0.0352, SE 0.0097, 3/3 seeds) and the OH1 v4 MSE end/floor. Which per-step item is responsible?

Theory (tm5, answer item 4) names the item under test: not the gain, but how the step combines prior and reading. The design uses one signed scale on −G̃⁺(m⁻ + gν). MEMORY_GAIN §11.2 [exact for Φ₁, order 1]: with the scale optimised, g only picks the direction in span{a, b} (a = −G̃⁺m⁻, b = −G̃⁺ν). With g ∈ [0, 1] and one scale c, the reachable set is {c_a·c_b ≥ 0, |c_b| ≤ |c_a|}. So the design family misses the opposite-sign half of the span and the same-sign part with g > 1 (BGPRIOR_theory.md R-H0p). The test separates the two.

## Decision (R-H00)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?
- Read **inside each state only**; nothing is compared across arms (tm5 item 1: θ confounds an arm-to-arm comparison).
- Precision:
  - the sign of the prior's alignment α at each state, resolved at 2 SE over F's sequences;
  - the sign of the free-sign coefficient c_a on ≥ 6 of 8 batches (Gram guard, rule below);
  - the paired contrast J̄(free) − J̄(same-sign), its 2-SE interval against 0 and against −δ_s (E12 (b) crossed SE, 7 batch dof);
  - "0.1 beaten" from the prespecified contrasts J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) at 2 SE.

  Sizes are needed only to a factor of 2.
- Expected effort: small. Unconditional GPU ≈ 12–14 min in all (part 2 ≈ 2–3 min, part 1 CE ≈ 2–3 min, part 1 MSE ≈ 7–8 min); part 3 conditional ≈ 16 min (with M7 it also runs when (a) is supported at every resolved MSE state, not only on (b), so it runs in more cases). New code: one script and one wrapper (cost table below).
- Stop condition:
  - the per-state table at 7 states (CE a1 k = 60, 100, 300; CE a2 k = 60, 100; MSE a1 k = 100, 300): α and its SE, the c_a sign count, the contrasts and their SEs;
  - the arm-2 grid table at k = 60, 100 (readouts);
  - decision (a), (b) or indeterminate by the rule below, and the outcome row of the owner table.

## Per-step causes, in order (CHARTER L426), and what separates each
1. **The combination of prior and reading (sign handling) — the item under test** (tm5 item 4). Part 1 sets the free-sign step c_a·a + c_b·b_dir against the best same-sign step (c_a·c_b ≥ 0, any g ≥ 0), both fitted on the same order-1 model on b's xsep sequences, with the same cap, scored on F. The design-family step (0 ≤ c_b/c_a ≤ 1) is a labelled readout that shows the g > 1 part separately.
2. **Estimator: the carried prior m⁻.** α = ḡ_F·G̃⁺m⁻ at each state isolates the prior's alignment, with g out of the step. A resolved α < 0 is the prior-uphill condition under which cause 1 can bind.
3. **Target: g at the design's own scale and cap (BESTGAIN BG4).** At every state, "is 0.1 beaten" is read from the prespecified contrasts J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) (M4). Part 2's grid at arm 2's states gives the bracket as a readout.
4. **Readout.** α on F (2048 sequences) is set beside the per-batch xsep readings (η̂*(u(0)) signs). Where F and xsep agree in sign, the readout is not the cause. The 1-batch, 1024-pool trajectory readout of msegap_B and OHCE is not tested here; it is named in M5's condition (iii).
5. **Code: the two-sided sign of the cap.** A code-audit trace item, not a run. The code auditor traces oh1.py (d627076d) cap2 and bestgain_grid.py (109620eb) design_cap (L119): sign(η̂*)·min(|η̂*|, 0.999 ρ̂₃₂). It confirms that:
   - a negative η̂* reverses u, and the cap bounds |η|;
   - bgprior_align.py applies the same two-sided cap to each fitted direction as a whole (free, same-sign, family), not coefficient by coefficient;
   - the g-design steps use exactly design_cap.
- **Path effect (last), read per loss.** For each loss it is considered only if all of these hold:
  - (i) (b) is supported at no state of either arm of that loss;
  - (ii) at both arms' own states of that loss the per-step best g ≥ 0.5 and 0.1 is beaten (M4's contrasts);
  - (iii) the trajectory readout (msegap_B and OHCE: one batch per state, 1024 pool) is ruled out or re-read at ≥ 8 batches;
  - (iv) the code trace (cause 5) passes.

  Then "the one-step best is not ideal over several steps" is a real path question, and it is reported to theory, with no theory claim (BEST_STEP §8 L191). No run here tests it.
- **Dropped per tm5:** J̄ at arm 1's ĝ vector on arm 2's prior (item 1), and the swap of a2's m⁻ to a1's θ (item 2).

## Existing data (cited, not re-measured; seed 5, 8 batches, preliminary throughout)
- **Arm 1 (ppool) at g = 0**, xsep per batch (grid_ce/grid_k60.json 80b971fb, grid_k100.json 0c6d4514, grid_k300.json 2ac9f328; key i.info["0.000000"].es):
  - negative scale η̂*(u(0)) on 7/8 batches at k=60 and 8/8 at k=100; mean/SE −2.57 and −6.34 (BESTGAIN_theory.md readout caution, 540c945); k=300 unresolved (6/8, mean/SE −1.36);
  - J̄(0) = −0.00388 against J̄(0.1) = +0.00025 at k=100; at k=60, J̄(0) = +7.8e-5 and J̄(0.1) = +5.3e-5.
  - CE grid argmin g = 1 at all three states (bracket [0.95, 1]); MSE grid (grid_mse/grid_k100.json 2bae1e85, grid_k300.json 9cf1e80c) argmin 0.62 and 0.525.
- **The level J̄(g) has no saved SE.** bestgain_grid.py saves only the mean J per g; no rule below reads the sign of a level. Every decision quantity is a paired contrast with its E12 crossed SE, computed by bgprior_align itself (tm5 point 3: no SE code round for the grid).
- **The single-reading prior-uphill evidence is CE only.** MSE had 0 of 176 negative-scale cells at the shared prior (BESTGAIN grid_mse; tm5 item 7(d)).
- **Arm 2 (const 0.1) states exist:** states_ce/a2/state_k60.pt c8c9f7ab and state_k100.pt 23636c3f, REPLAY OK; window and sig2q are None, so no ppool ĝ exists there. Nothing at a2 has been read.
- **MSE arm-1 states exist:** `$SCRATCH/hn_logs/bso_BESTGAIN/states_mse/state_k100.pt` (95b5fd92) and `state_k300.pt` (95fad7bd), with `pools.pt` (the capset pool). These are the files tm5's "states_mse/a1" names; the folder has no a1 subfolder.
- **α on F is saved for no state.** No free-sign or same-sign fitted step has been computed anywhere.

## Method
- **Part 1 — bgprior_align (CE) and bgprior_align_mse (MSE).**
  - States: CE a1 k = 60, 100, 300 and a2 k = 60, 100 (`states_ce/a{1,2}/state_k*.pt`); and, unconditionally, the saved MSE arm-1 states k = 100, 300 (`states_mse/state_k{100,300}.pt`, capset pool as BESTGAIN), read within state (M6).
  - Run on the swarm's GPU login node; smokes on login CPU. Draws with TF32 off (BESTGAIN's convention).
  - F: 2048 sequences, seed 31021. Batches: 41000–41007 with their xsep sets, as BESTGAIN, disjoint from every estimation set (hash-checked).
  - Per state:
    - a = −G̃⁺m⁻, formed from the saved Q, λ̂ and m_minus as oh1.py does;
    - α = ḡ_F·G̃⁺m⁻ (= −ḡ_F·a), from per-sequence JVPs along a over F, with a per-sequence SE over F's 2048 sequences;
    - cos_G = α / √((ḡ_F·G̃⁺ḡ_F)(m⁻·G̃⁺m⁻)).
  - Per batch b (8 per state):
    - b_dir = −G̃⁺ν_b, with ν_b = P(ĝ_b) − m⁻, as bestgain_grid.py forms ν_b.
    - **Order-1 model on span{a, b_dir}:** H = [aᵀĜa, aᵀĜb; bᵀĜa, bᵀĜb], r = [x·a; x·b], with x the gradient and Ĝ by JVP on the same xsep sequences as x (oh1.py d627076d L1030–L1042; bestgain_grid.py design()), the design scale's arithmetic. q(c) = cᵀr + ½cᵀHc.
    - **Free-sign step:** c = −H⁻¹r, signs free. Gram guard: if cond(H) > 1e8 the batch counts as indeterminate for the sign of c_a (printed).
    - **Same-sign reference:** the step c_a·a + c_b·b_dir with c_a·c_b ≥ 0 (g = c_b/c_a ∈ [0, ∞), either overall sign) that minimises the same order-1 model on b's xsep sequences as the free-sign step (when the free optimum has opposite signs, the better of the boundary fits c_b = 0 and c_a = 0), with the same two-sided cap on the combined direction, scored on F.
    - **Design-family reference (readout):** the same fit restricted to 0 ≤ c_b/c_a ≤ 1 (when the same-sign optimum has g > 1, the better of the boundary fits g = 0 and g = 1).
    - **Cap:** each fitted direction d gets the design's two-sided cap as a whole: η = 1 unless 1 > 0.999 ρ̂₃₂(d), then η = 0.999 ρ̂₃₂(d) (cap-set). CE: ρ̂ on b's xsep rows; MSE: on pool + xsep (capset pool, as the grid). Cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".
    - **Design steps** c(g)(a + g·b_dir) with design_cap at g ∈ {0, 0.1, 0.5, 1.0} (g = 0 for the SCALE CHECK only; 0.1, 0.5, 1.0 also scored).
    - All scored steps (free, same-sign, family, g = 0.1, 0.5, 1.0) are scored by the real loss on F at θ + step, per sequence, paired over batches.
  - Logged per state: α, SE(α), cos_G; per batch c_a, c_b, cond(H), cap-set flags, every J; the contrasts with E12 crossed SE: J̄(free) − J̄(same-sign); J̄(free) − J̄(family) and J̄(same-sign) − J̄(family) (readouts); J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0). At arm 1, the grid json's argmin contrast J̄(0.1) − J̄(argmin) is printed as a readout labelled "argmin selected on the scored batches and F: biased toward beaten".
  - **U CHECK:** at arm 2, u(0.1) from the saved ν reproduces u_taken to ≤ 1e-6 relative; at arm 1 (CE and MSE), u(ĝ) does.
  - **SCALE CHECK:** at every state and batch, the design scale η̂*(u(g)) and ρ̂₃₂ of bgprior_align at g ∈ {0, 0.1, 1.0} equal the grid json's i.info[g].es and .r32 (arm 1: grid_ce/grid_k*.json; MSE: grid_mse/grid_k*.json; arm 2: part 2's json) to ≤ 1e-6 relative. This checks a (g = 0), b_dir with ν_b (g ≠ 0) and the scale arithmetic separately. A failure is INVESTIGATE.
  - Pass marker `ALIGN OK`. Stop markers: INVESTIGATE (including any non-finite value, a U CHECK or SCALE CHECK failure, or an F/batch/xsep/pool overlap), refusal.
- **Part 2 — bgprior_grid_ce_a2**, on the swarm's GPU login node.
  - bestgain_grid.py (109620eb, installed, UNCHANGED) on states_ce/a2 at k = 60, 100 (argv ks "60,100"); same F, batches, xsep sets and 3-pass refinement.
  - Readouts per state: the bracket and its 2-SE union (per-step best g ≥ 0.5?), and the printed J̄(0.1) − J̄(argmin), labelled "argmin selected on the scored batches and F: biased toward beaten". At a const-arm state the grid's "ghat" point is 0.1, so its J̄(ĝ) − J̄(0.1) is identically 0.
  - Its json is part 1's arm-2 SCALE CHECK reference, so part 2 runs first.
  - Pass marker `GRID OK`. Stop markers: INVESTIGATE, non-finite, refusal.
- **Part 3 — conditional, ≈ 16 min.** The prior-uphill cause is labelled **CE-only so far**.
  - bgprior_replay_mse_a2: bestgain_save.py (109dd186, unchanged) replays OH1 v4 MSE arm 2 (mse_s5_a2.json d9fc47f0), seed 5, K 600, stop and save at 100. Pass markers `REPLAY OK`, `SAVE OK`.
  - bgprior_grid_mse_a2: bestgain_grid.py unchanged at k = 100. Pass marker `GRID OK`.
  - It runs if part 1 gives (b) at ≥ 1 CE or MSE state, or if (a) is supported at every resolved MSE state (then condition (ii) on MSE needs arm 2's own MSE state). Otherwise the labels are recorded "not run: (a) or indeterminate at every state, MSE not (a) throughout".
- **Rule for the decision, per state s** (7 states; nothing is read across arms):
  - **(b) supported at s:** α_s < 0 resolved; the free-sign optimum has c_a < 0 (opposite in sign to c_b) on ≥ 6 of 8 batches, a batch whose 2×2 Gram on span{a, b_dir} has condition number > 1e8 counting as indeterminate for the sign (printed); and J̄(free) − J̄(same-sign) < 0 resolved at 2 SE.
  - **(a) supported at s:** the 2-SE interval of J̄(free) − J̄(same-sign) lies wholly above −δ_s, δ_s = max(1e-4 nats, 0.1·|J̄(same-sign)|) [convention, disclosed; KG1 floor]. Otherwise, when (b) does not hold either, s is indeterminate.
  - **0.1 beaten at s:** J̄(0.1) − J̄(0.5) > 0 or J̄(0.1) − J̄(1.0) > 0, at 2 SE (bgprior_align's prespecified contrasts, design step with design_cap, scored on F, E12 crossed SE). The grid's J̄(0.1) − J̄(argmin) is a readout only.
  - **Task decision:** (b) if (b) is supported at ≥ 1 state and (a) is not supported at any state with α resolved < 0. (a) if (a) is supported at every state where α is resolved. Anything else is indeterminate: report to theory.
  - **What each outcome means for the owner's question ('is the one-step best not ideal over several steps?'), read per loss:**

    | outcome (per loss) | meaning |
    |---|---|
    | (b) at any state of that loss | the design's single-sign step cannot reach the per-step best in span{m⁻, ν}; the question is not established for that loss and the leading cause is per-step (the combination); no path reading |
    | (a) at every resolved state of that loss, with (i)–(iv) for that loss | per-step causes exhausted for that loss; the path question is open and reported to theory, with no theory claim (BEST_STEP §8 L191) |
    | anything else | indeterminate for that loss: per-step causes not exhausted, no path reading |

    A CE (b) says nothing about MSE, and vice versa.
- Seeds and batches: seed-5 trajectories (saved); F seed 31021 (2048 sequences); batches 41000–41007 with their xsep sets.

## Predictions (written before any run; the theory admin's only, from BGPRIOR_theory.md L45–L51 and tm5's answer item 6; no proposer predictions)
- Theory admin (BGPRIOR_theory.md L46–L50, verbatim in substance): α (one-step, at fixed θ): arm 1 k=100 α < 0 resolved 90%; k=60 70%; k=300 resolved either sign 40%. Arm 2 k=60, 100 α > 0 resolved 45%, unresolved 35%, α < 0 resolved 20%. MSE arm 1 k=100, 300: α > 0 or unresolved 80%. Free-sign optimum at arm 1 k=100: c_a < 0 and c_b > 0 on ≥ 6/8 batches 65%; J̄(free) − J̄(same-sign) resolved < 0 50%; J̄(same-sign) − J̄(family) resolved < 0 45%. Task decision: (b) 50%, (a) 15%, indeterminate 35%; (b) at any MSE state 15%. Arm 2: best g ≥ 0.5 (readout) 50%; 0.1 beaten by M4's contrasts 40%. Path question opened: 10%.

Machine-readable lines (W1): the counting PREDICT lines are in BGPRIOR_theory.md ("PREDICT lines", after L88, 378b6dc), the only file node/predict_score.py reads, with the ranges of rev 3 transcribed unchanged and the lines rev 3 listed as owed added there. This contract keeps no copy of them.
- Two of those lines are readouts, not predictions (labelled so in the note): bgprior_align_mse d01_10_a1_k100 is a **KNOWN READOUT** (grid_mse/grid_k100.json gives J(0.1) − J(1.0) = 0.47740 on the same state, batches 41000–41007, F 31021 and design_cap; the run reproduces it, SCALE CHECK), and bgprior_align_mse d01_05_a1_k100 is a **NEAR-READOUT** (≈ 0.657 from the same json). Both score the reproduction and are not counted as held predictions in any tally.

## RUN PLAN (drafted with the contract; commands filled at the code audit)
Order: part 2 runs first (its json is the arm-2 SCALE CHECK reference), then part 1 CE, then part 1 MSE (unconditional), then the conditional part 3.

| label | node class | command (draft) | wall | GPU memory | shared GPU (CHARTER L432 with L441) |
|---|---|---|---|---|---|
| bgprior_grid_ce_a2_smoke | login CPU (any node, incl. login05) | `env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh grid_ce_a2 …` | < 2 min | — | n/a |
| bgprior_align_smoke | login CPU | `env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh align <STATES_CE> <OUT>` (1 state a1 k=100, 2 batches, F cut to 256) | ≈ 2–5 min (7 CE root tests per batch at ≈ 106 F; CPU rate assumed 0.08–0.23 s/F, not measured) | — | n/a |
| bgprior_align_mse_smoke | login CPU | `env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=mse YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh align_mse <STATES_MSE> <OUT>` (1 state k=100, 1 batch, F cut to 256, the g = 0 SCALE CHECK and the free-sign fit only: 2 pool root tests) | ≈ 3–8 min (≈ 2.0e3 F at the assumed CPU rate; flagged for the code auditor: if longer, it is not a quick CPU job and moves to the GPU node as the label's first step) | — | n/a |
| bgprior_grid_ce_a2 | swarm's GPU login node (never login05), runq + gate BGPRIOR | `GATE=BGPRIOR RUNQ_LOCK=<lane> YDEV=cuda YLOSS=ce YSEED=5 ./runq.sh bgprior_grid_ce_a2 ./run_bgprior.sh grid_ce_a2 $SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2 $SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2` | ≈ 2–3 min (grid_ce: 178 s for 3 states, 78024 F; 2 states ≈ 5.2e4 F ≈ 7.9e12 flops) | ≥ 4096 MiB free (wrapper check; grid_ce used 3587 MiB) | yes: small and short, may run beside other jobs |
| bgprior_align | same GPU node, runq + gate BGPRIOR | `GATE=BGPRIOR RUNQ_LOCK=<lane> YDEV=cuda YLOSS=ce YSEED=5 ./runq.sh bgprior_align ./run_bgprior.sh align $SCRATCH/hn_logs/bso_BESTGAIN/states_ce $SCRATCH/hn_logs/bso_BGPRIOR/align $SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2` | ≈ 2–3 min (≈ 4.7e4 F ≈ 7.0e12 flops at 2.28 ms/F ≈ 106 s, plus loading) | ≥ 4096 MiB (same model and F as grid_ce, 3587 MiB) | yes: small and short |
| bgprior_align_mse | same GPU node, runq + gate BGPRIOR; unconditional | `GATE=BGPRIOR RUNQ_LOCK=<lane> YDEV=cuda YLOSS=mse YSEED=5 ./runq.sh bgprior_align_mse ./run_bgprior.sh align_mse $SCRATCH/hn_logs/bso_BESTGAIN/states_mse $SCRATCH/hn_logs/bso_BGPRIOR/align_mse` | ≈ 7–8 min (≈ 1.14e5 F ≈ 1.7e13 flops at grid_mse's 3.73 ms/F ≈ 425 s, plus loading) | ≥ 4096 MiB (grid_mse used 4009 MiB) | prefer a GPU that is not busy: GPU-bound for ≈ 7 min, so other jobs would slow it (L441) |
| bgprior_replay_mse_a2 (cond.) | same GPU node | `… ./run_bgprior.sh replay_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2` | ≈ 5 min (100 steps × 3.09 s/step logged) | ≥ 4096 MiB | prefer a GPU that is not busy (≈ 5 min GPU-bound) |
| bgprior_grid_mse_a2 (cond.) | same GPU node | `… ./run_bgprior.sh grid_mse_a2 …/states_mse_a2 …/grid_mse_a2` | ≈ 11 min (grid_mse: 1291 s for 2 states) | ≥ 4096 MiB | as above |

**Cost of part 1** (F = one forward on 32 sequences ≈ 1.51e8 flops, as bso.py counts; per-cell costs measured from the BESTGAIN grids: a CE root test on xsep ≈ 106 F, an MSE root test on pool + xsep ≈ 957 F, a scoring on F 64 F):
- Per state: α by per-sequence JVP over F ≈ 128 F, plus L0 on F 64 F.
- Per (state, batch): 7 root tests (g = 0, 0.1, 0.5, 1.0; free; same-sign; family; duplicates skipped when two fits coincide); 6 scorings (free, same-sign, family, g = 0.1, 0.5, 1.0) ≈ 384 F; batch and xsep gradients and JVPs ≈ 15 F.
- CE: 5 × (192 + 8 × (742 + 399)) ≈ 4.7e4 F ≈ 7.0e12 flops ≈ 2–3 min. MSE: 2 × (192 + 8 × (6699 + 399)) ≈ 1.14e5 F ≈ 1.7e13 flops ≈ 7–8 min. tm5's 4–5 min for the MSE label assumed 2–3 capped steps; the SCALE CHECK (M2) and M4's contrasts add the g-design root tests.
- Total GPU: ≈ 12–14 min unconditional, plus ≈ 16 min conditional; with M7 the conditional part also runs when (a) is supported at every resolved MSE state, so it runs in more cases. Each label is well under 1 h, so the login-GPU class rule applies (CHARTER L415): a RUN NOTICE to the lean coordinator before each launch, no per-run yes; never login05 (L432).

- PLAN: bgprior_grid_ce_a2 > bgprior_align > bgprior_align_mse > [scoring] > bgprior_replay_mse_a2 > bgprior_grid_mse_a2
- PASSMARKs:
  - bgprior_grid_ce_a2: `GRID OK`
  - bgprior_align: `ALIGN OK`
  - bgprior_align_mse: `ALIGN OK`
  - bgprior_replay_mse_a2: `REPLAY OK`
  - bgprior_grid_mse_a2: `GRID OK`
- Stop markers: INVESTIGATE, non-finite, refusal.
- Each GPU label runs `bench/check_repro.sh` (REPRO OK) on the GPU node first, after a login-CPU smoke of its exact command that is scored before the GPU run.

## New code (for the code auditor; review size medium)
- `bench/bgprior_align.py` (new, read-only, ≈ 300 lines), modes CE and MSE (capset pool from the state folder's pools.pt, as the grid).
  - u_of is a closure inside grid_state (bestgain_grid.py L170), so the script re-implements a = −G̃⁺m⁻ and b_dir = −G̃⁺ν_b as oh1.py and the grid form them; U CHECK and SCALE CHECK prove equality.
  - It imports e12_crossed, design_cap and per_seq_loss from bestgain_grid.py (module level, L103, L119, L140); the grid stays unchanged.
  - It prints its own md5 and those of oh1.py and bestgain_grid.py.
- `bench/run_bgprior.sh` (new, on wrap_common; no copy of an old wrapper, SWARM_SETUP §2c). Modes: align (CE), align_mse, grid_ce_a2 (ks 60,100), replay_mse_a2 (pin d9fc47f0), grid_mse_a2 (ks 100), each with a smoke mode. It pins THIS contract's md5.
- Unchanged: bestgain_grid.py 109620eb, bestgain_save.py 109dd186. The audit confirms bestgain_grid.py runs on a const-arm state (window None, BG2 "n/a"; the CPU smoke checks it).
- Code-audit trace items:
  1. **The cap's two-sided sign** (cause 5): oh1.py cap2, design_cap, and bgprior_align's cap on each fitted direction as a whole.
  2. **The order-1 model's arithmetic:** numerator x·a, x·b and the Gram entries aᵀĜa, aᵀĜb, bᵀĜb from JVPs on the same xsep sequences (oh1.py d627076d L1030–L1042; design()), for CE the softmax-weighted form and for MSE the plain form, as the grid's den and a1h.
  3. **SCALE CHECK:** η̂*(u(g)) and ρ̂₃₂ at g ∈ {0, 0.1, 1.0} against the grid json's i.info[g].es and .r32 at ≤ 1e-6 relative, per state and batch; failure prints INVESTIGATE and stops.
  4. **The same-sign constrained fit:** the free optimum kept when c_a·c_b ≥ 0; otherwise the better (lower q) of the boundary fits c_b = 0 (c_a = −r_a/H_aa) and c_a = 0 (c_b = −r_b/H_bb), either sign; the family fit restricted to 0 ≤ c_b/c_a ≤ 1 with boundary fits along a and a + b_dir; all fits on the xsep model only, never on F.
  5. **The Gram condition test:** cond(H) of the 2×2 Gram computed and printed per batch; > 1e8 marks the batch indeterminate for c_a's sign; the step is still capped and scored.
  6. The F/batch/xsep/pool overlap hashes, for CE and for MSE's pool.
  7. **TF32POOL** (TF32POOL_code.md M2–M3, 129d33c): whether bgprior_replay_mse_a2's pool and align_mse's pools.pt need M2's md5 assertion, or whether the REPLAY and SCALE CHECKs already guard them; whether the overlap checks hash the pool at the flag the run was trained with (M3).
  8. The MSE smoke's wall on login CPU (L432 quick-job class).
  9. **PREDICT keys printed exactly (W2):** bgprior_align.py prints every metric key of BGPRIOR_theory.md's PREDICT lines as `<key> = <value>` (ca_* the median c_a over the 8 batches; dJ_*, d01_* the paired-mean contrast; alpha_* the F mean). bestgain_grid.py (unchanged) prints no gbest_lo_k60/k100: run_bgprior.sh's grid_ce_a2 mode prints them from the grid json (the 2-SE union's lower end), or theory scores those two lines by hand; the code auditor checks which.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED.
  - Given: MEMORY_GAIN §11.2 (with the scale optimised, g only picks the direction in span{a, b}; the design family's reachable set; the forms break at E[α] → 0 and at η*(u) < 0) [exact for Φ₁, order 1]; BESTGAIN BG1 (per step, conditional expectation only); O4 (η*'s sign follows −x·u).
  - So the theory gives the order-1 best step in span{a, b} and the same-sign and family restrictions as a computation; part 1 computes them at the saved states.
  - Not given: the sign of α at these states; whether the free-sign optimum beats the same-sign one on the real loss with the cap; whether 0.1 is beaten at each state (measurements).
- R-H0b: PARTLY_MEASURED.
  - Arm 1's batch fractions, J̄(0), J̄(0.1) and the grid argmins are in the existing jsons (cited above, not re-measured).
  - α on F, any fitted span step, M4's prespecified contrasts and anything at arm 2 are not measured.
  - Search: bso_BESTGAIN/ (grid_ce, grid_mse, states), RUNS L516–519, the BESTGAIN, OHCE and MSEgap theory notes, BESTGAIN_theory.md's readout caution (540c945).
- R-H0c: NOT_DONE_BEFORE.
  - OH1 and OH5 are on hold and not touched. BESTGAIN is the parent; its scored runs are reused, not repeated.
  - MSEgap B compared arms on their own trajectories; no task has fitted a two-coefficient step.
- So the task is: a computation at saved states (part 1) and a short measurement the theory does not decide (part 2; part 3 conditional).

## Lookups
- Theory relied on: BEST_STEP Th 9, Th 10, §8 L191 (end losses fact-based), L23 (moments only; no per-direction gain proposed); MEMORY_GAIN §11.2, §11.3, §10.3; DESIGN M3, O4; ESTIMATORS E10–E12. New mathematics: none (the two-coefficient order-1 step and its sign-constrained restrictions are §11.2's G-projection onto the span, computed).
- Facts and logs: BESTGAIN SCORED lines and readout caution (BESTGAIN_theory.md, 540c945); grid_ce/grid_k{60,100,300}.json; grid_mse/grid_k{100,300}.json; msegap_B_s5 (MSEgap_theory.md); OHCE k=100 (OHCE_theory.md); OH1 v4 MSE paired (OH1v4MSE_theory.md). All 1 seed: preliminary.
- Tried before: BESTGAIN M1 (shared prior, arm 1 only; single-sign design steps only) and MSEgap B (own trajectories). New here: fitted free-sign and same-sign span steps, prespecified g contrasts, arm 2's own states, MSE within state.
- Movement history: new item (from BESTGAIN's WHY-OPEN); stuck loop: no.

## Labels
- Seed 5, 1 bench, CE at 5 states (arm 1 ×3, arm 2 ×2) and MSE at 2 arm-1 states, 8 batches: preliminary.
- The prior-uphill cause is CE-only so far; MSE arm 2 is conditional, at 1 state.
- Nothing is read across arms.
- Cap-set evaluations are labelled as in BESTGAIN.
- Order-1 objects are labelled [truncation: order 1, R dropped, kernel at θ]; the decision reads the real loss on F.
- δ_s = max(1e-4 nats, 0.1·|J̄(same-sign)|) and the Gram threshold 1e8 are disclosed conventions (KG1 floor), held equal across states.

## CHANGES (rev 2 → rev 3)
1. STRUCTURAL (M1): the single-sign reference (the grid argmin, selected on F) is replaced by the best same-sign step c_a·c_b ≥ 0, any g ≥ 0, fitted on the same xsep model with the same cap and scored on F; the g ∈ [0, 1] design-family fit and the grid argmin become labelled readouts; J̄(free) − J̄(family) and J̄(same-sign) − J̄(family) added to the log.
2. STRUCTURAL (M2): Ĝ is taken by JVP on the same xsep sequences as x (oh1.py L1030–L1042; design()); SCALE CHECK of η̂*(u(g)) and ρ̂₃₂ at g ∈ {0, 0.1, 1.0} against the grid jsons added beside U CHECK, with a new code trace item.
3. STRUCTURAL (M3): (b) needs c_a's sign on ≥ 6 of 8 batches with the Gram condition guard (> 1e8 indeterminate); (a) needs the 2-SE interval of J̄(free) − J̄(same-sign) wholly above −δ_s, δ_s = max(1e-4, 0.1·|J̄(same-sign)|) [convention, disclosed]; otherwise indeterminate.
4. STRUCTURAL (M4): "0.1 beaten" is read from bgprior_align's prespecified contrasts J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0) with the E12 crossed SE; the grid's J̄(0.1) − J̄(argmin) is a readout labelled biased toward beaten. Same change in the precision list, part 2 and the rule.
5. STRUCTURAL (M5): the path question needs (i)–(iv) (no (b) anywhere, both arms agree on M4's contrasts, trajectory readout ruled out or re-read, code trace passes); the owner-question outcome table is added.
6. STRUCTURAL (M6): bgprior_align_mse added as an unconditional label at the saved MSE arm-1 states k = 100, 300 (capset pool), with tm5's two PREDICT lines; part 3 stays conditional on (b) at ≥ 1 CE or MSE state.
7. STRUCTURAL (cost, node class, memory): part 1's cost restated per label from the BESTGAIN grids' measured per-cell costs (CE ≈ 4.7e4 F, ≈ 2–3 min; MSE ≈ 1.14e5 F, ≈ 7–8 min, GPU-bound, prefer a GPU that is not busy); unconditional GPU ≈ 12–14 min; an MSE smoke added, with its CPU wall flagged; new code list and trace items 2–5 and 8 added.
8. STRUCTURAL (predictions): rev 2's dJ_free_single line is dropped (changed quantity); tm5's new predictions quoted; tm5's two bgprior_align_mse PREDICT lines added; lines owed by theory listed.
9. WORDING: effort and cost lines restated (tm5 wording note on L24/L129); "open for theory" items closed by BGPRIOR_theory.md points 1–2 (section removed); the MSE state paths named as on disk (states_mse/state_k*.pt); the DECISION written on one line, with the same text as rev 2; the relation to the parallel several-step task (R14_1) added in one sentence.

## CHANGES (rev 3 → rev 4)
1. STRUCTURAL (M7, BGPRIOR_theory.md L88 ff., 378b6dc): the path conditions (i)–(ii) and the owner-question table are read per loss ("of that loss"), with "A CE (b) says nothing about MSE, and vice versa."; part 3 also runs when (a) is supported at every resolved MSE state (condition (ii) on MSE needs arm 2's own MSE state), and its not-run record reads "not run: (a) or indeterminate at every state, MSE not (a) throughout". The cost lines (effort, Total GPU) say the ≈ 16 min conditional part runs in more cases; the unconditional ≈ 12–14 min is unchanged.
2. WORDING (W1): the PREDICT lines live in BGPRIOR_theory.md only; the contract's unparseable copies and the "owed" list are replaced by a pointer. bgprior_align_mse d01_10_a1_k100 labelled KNOWN READOUT and d01_05_a1_k100 NEAR-READOUT, as the note labels them.
3. WORDING (W2): code-audit trace item 9: the code prints each PREDICT key exactly; gbest_lo_k60/k100 are not printed by bestgain_grid.py, so the wrapper prints them from the json or theory scores them by hand.
4. Not added (closed administrator's requests, closed/FOLLOWUP_2026-12-01.md L78–L109, b4772b7): C-R5 (prior's alignment on the batches that built m⁻, seen vs fresh) and C-R6 (transported prior m⁻ + G̃d_{k−1} at CE k = 60/100) are each a new measured quantity, a structural addition that would reopen theory's full audit of a row that has otherwise passed M1–M6; each goes to the follow-up list as its own test (the active administrator answers C-R5/C-R6 there).
