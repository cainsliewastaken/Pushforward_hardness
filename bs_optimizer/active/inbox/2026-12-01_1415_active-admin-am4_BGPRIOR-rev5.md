# BGPRIOR rev 5 — how the design combines the carried prior m⁻ with the reading ν: is one signed scale on −G̃⁺(m⁻ + gν) what costs the step, state by state? (active admin as proposer, active_admin:am4 (expert fork), 2026-12-01)
Status: rev 6, unsigned draft, revised in place from rev 5 (md5 1cd01fda2e5217accea5b70197d8bf1a, in git) by dispatcher job 20261214-020138_BGPRIOR_revise_e079 for that text's five must findings (CHANGES rev 5 → rev 6); the file name keeps "rev5". Rev 5 superseded rev 4 (`2026-12-01_1330_active-admin-am4_BGPRIOR-rev4.md`, b32b97a8b25f41468cd0c75a858dbfa1), whose delta theory confirmed (M7, W1, W2 met) and blocked on two new musts, M8 and M9 (BGPRIOR_theory.md L155–L161, 4f9ec59; ROW FAIL at b32b97a8), plus the floor answer of `theory/inbox/2026-12-01_1315_theory-admin_T6clip-and-E12floor.md` (md5 7091795a, L137–L145). Rev 5 applies M8, M9 and the floor change with the notes' text, and adds one labelled line-optimum readout that no rule reads, at the theory administrator's answer `$SCRATCH/hn_logs/held/admins/theory5/forks/lineopt_q_1.answer.txt` (CHANGES rev 4 → rev 5, item 5); nothing else changes, so it gets a delta check. Rev 3 (99d99ab2) was blocked on M7; rev 2 (291720e447a355ccd58ac036f3597720) on M1–M6.
- **Redraft rule.** A new file with a new md5; rev 4 is not edited and its INDEX row says "superseded by rev 5" (SWARM_SETUP §0c "Structural vs wording vs code").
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
- Expected effort: small. Unconditional GPU ≈ 17–20 min in all (part 2 ≈ 2–3 min, part 1 CE ≈ 4.5–6 min, part 1 MSE ≈ 9–11 min; of these, the line-optimum readout ≈ 5–6 min); part 3 conditional ≈ 20 min (≈ 16 min replay and grid plus ≈ 3.5 min bgprior_align_mse_a2, M8; with M7 it also runs when (a) is supported at every resolved MSE state, not only on (b), so it runs in more cases). New code: one script and one wrapper (cost table below).
- Stop condition:
  - the per-state table at 7 states (CE a1 k = 60, 100, 300; CE a2 k = 60, 100; MSE a1 k = 100, 300): α and its SE, the c_a sign count, the contrasts and their SEs;
  - the arm-2 grid table at k = 60, 100 (readouts);
  - decision (a), (b) or indeterminate by the rule below, and the outcome row of the owner table;
  - the line-optimum readout table at the 7 states (s_A, η̂*(u(0.1)), V and its SE, cap-set flags) and the printed key `a3b_opposite_sides`: a readout, read by no rule.

## Shared work with BGKSTEP (run of record, and what is made twice)
BGKSTEP (rev 5, md5 55ef2ec739538258f8c085840047cfff, file `active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md`; unsigned; no run made) is the several-step task on the same two OH1 v4 arms (its arm A1 = OH1 v4 arm 2, g = 0.1; its A2 = arm 1, ppool), with F seed 31021 and the same batch seeds.
- **Shared readings** (its L189): α on F, the free-sign, same-sign and family fits, and J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0), at CE k = 60, 100 of both arms (8 batches) and at MSE k = 100 (arm 1: 4 of this contract's 8 batches, 41000–41003; arm 2: the same 4, against part 3's).
- **Run of record:** this contract, for every reading at its own states (the DECISION, the owner-question table, `a3b_opposite_sides`). BGKSTEP's copies enter BGKSTEP's counts only.
- **Why they are made twice:** BGKSTEP counts its 10 readouts per arm from one code path (its L189); this contract decides without waiting for BGKSTEP, which is unsigned and needs the owner's yes for its ≈ 2.9 h; at MSE this contract reads 8 batches, BGKSTEP 4. The fit is one code, `bench/signfit.py` (BGKSTEP L305: the first code round writes it).
- **Only here:** CE k = 300 and MSE k = 300 (BGKSTEP stops at t = 100), the bestgain_grid.py grid at arm 2's states, and the line-optimum readout.
- **The arm-2 MSE state at k = 100** (part 3) is the t = 100 state of BGKSTEP's A1, planned by its `bgkstep_mse_a12` (its L258, L298; ASSETS planned row `bso_BGKSTEP/mse_a12/`). It is made once where possible: whichever replay runs first.
  - If `bgkstep_mse_a12` has ended `BGKSTEP OK (bgkstep_mse_a12)` when bgprior_replay_mse_a2 starts, and its A1 t = 100 state holds every key bestgain_grid.py and the U CHECK read, with the capset `pools.pt`, part 3 uses that state and does not replay.
  - BGKSTEP rev 5 specifies its save as θ, m⁻, SOAP basis, λ̂, the ppool window and ĝ (its L298). That list lacks u_taken, ν, the xsep set, step_log and pools.pt, which bestgain_grid.py reads. Unless BGKSTEP's code round saves them (through bestgain_save.py's hooks), part 3 replays (≈ 5 min).
  - If this contract replays first, BGKSTEP still runs its own 100 steps (it needs all its save steps on both arms); nothing is asked of its contract.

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
  - (iv) the code trace (cause 5) passes;
  - (v) the prior's per-step causes C-R5 (seen vs fresh alignment) and C-R6 (transport against the uphill prior) are measured by their own follow-up tests, or recorded as open.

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
  - **Line-optimum readout (READOUT; no rule, branch or check reads it; theory's answer lineopt_q_1, L1–L11).** For closed's revive trigger (b) of A3 / R16 (closed/TRIGGERS_2026-12-01.md L102–L130: O4's scale against the real-loss line optimum along one direction, the same scale rule on both losses). Definition (Tb's s_line except the seed):
    - Direction: the design direction u(0.1) = −G̃⁺(m⁻ + 0.1ν_b) per batch b, the same rule on both losses (at every state, arm 1 included).
    - Fit: real-loss line optimum s_A on a new set A (1024 sequences, seed 31031; Tb's seed 31021 is this contract's F), hash-checked disjoint from F, the batches, xsep and the pools. The search runs inside the design's two-sided cap 0.999·ρ̂₃₂ (MSE: pool + xsep), with a cap-set flag.
    - Scored: ΔL_F at s_A, printed only.
    - Compared with O4's design scale η̂*(u(0.1)) from the xsep numerator, which this contract already logs (SCALE CHECK, g = 0.1).
    - Side test: V_b = sign(s_A,b)·(η̂*_b − s_A,b), so V < 0 means short and V > 0 means past for either sign of the line optimum (a design scale of the sign opposite to s_A counts as short); per state the number of batches with sign(η̂*_b) ≠ sign(s_A,b) is printed. Its SE combines the batch SE (7 dof) with a 4-quarter refit SE of s_A on A (covariance ignored; labelled so). "Short" (V < 0) or "past" (V > 0) is called only outside 2 SE, and "past" is undecidable where s_A is cap-set (E10 item 5). MSE k=100 is likely to be cap-set: BESTGAIN had 81 of 176 cells cap-set.
    - States and batches: the 7 states of part 1 (CE 5, MSE 2) and the same 8 batches 41000–41007, so V is paired with the contract's other per-batch readouts at the same batches (4 batches would cut the batch dof to 3). MSE has only two states (a1 k = 100, 300), so trigger (b)'s "≥ 2 states of each loss" needs both MSE states resolved.
    - Printed key, exactly: `a3b_opposite_sides = <0|1>`, by bgprior_align_mse (the second of the two part-1 labels): bgprior_align writes each CE state's V, its SE and cap-set flags to its out dir, and bgprior_align_mse takes that dir as its third argument and reads them for this key only. Value 1 iff O4's scale is resolved short of s_A (V < 0 at 2 SE) at ≥ 2 states of one loss and resolved past it (V > 0 at 2 SE, s_A not cap-set) at ≥ 2 states of the other loss (trigger (b) met); 0 otherwise. Its PREDICT line is theory's, in BGPRIOR_theory.md (not copied here, W1).
    - **No leak:** A is used for fitting s_A only. No rule, branch, decision, SCALE CHECK or U CHECK reads s_A, ΔL_F at s_A, V or the key; they are printed after the decision quantities and enter nothing else (code-audit trace item 13).
  - Logged per state: α, SE(α), cos_G; per batch c_a, c_b, cond(H), cap-set flags, every J; the contrasts with E12 crossed SE: J̄(free) − J̄(same-sign); J̄(free) − J̄(family) and J̄(same-sign) − J̄(family) (readouts); J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1.0). At arm 1, the grid json's argmin contrast J̄(0.1) − J̄(argmin) is printed as a readout labelled "argmin selected on the scored batches and F: biased toward beaten".
  - **U CHECK:** at arm 2, u(0.1) from the saved ν reproduces u_taken to ≤ 1e-6 relative; at arm 1 (CE and MSE), u(ĝ) does.
  - **SCALE CHECK:** at every state and batch, the design scale η̂*(u(g)) and ρ̂₃₂ of bgprior_align at g ∈ {0, 0.1, 1.0} equal the grid json's i.info[g].es and .r32 (arm 1: grid_ce/grid_k*.json; MSE: grid_mse/grid_k*.json; arm 2: part 2's json) to ≤ 1e-6 relative. This checks a (g = 0), b_dir with ν_b (g ≠ 0) and the scale arithmetic separately. A failure is INVESTIGATE.
  - Pass marker `ALIGN OK`. Stop markers: INVESTIGATE (including any non-finite value, a U CHECK or SCALE CHECK failure, or an F/batch/xsep/pool/A overlap), refusal.
- **Part 2 — bgprior_grid_ce_a2**, on the swarm's GPU login node.
  - bestgain_grid.py (109620eb, installed, UNCHANGED) on states_ce/a2 at k = 60, 100 (argv ks "60,100"); same F, batches, xsep sets and 3-pass refinement.
  - Readouts per state: the bracket and its 2-SE union (per-step best g ≥ 0.5?), and the printed J̄(0.1) − J̄(argmin), labelled "argmin selected on the scored batches and F: biased toward beaten". At a const-arm state the grid's "ghat" point is 0.1, so its J̄(ĝ) − J̄(0.1) is identically 0.
  - Its json is part 1's arm-2 SCALE CHECK reference, so part 2 runs first.
  - Pass marker `GRID OK`. Stop markers: INVESTIGATE, non-finite, refusal.
- **Part 3 — conditional, ≈ 16 min.** The prior-uphill cause is labelled **CE-only so far**.
  - bgprior_replay_mse_a2: bestgain_save.py (109dd186, unchanged) replays OH1 v4 MSE arm 2 (mse_s5_a2.json d9fc47f0), seed 5, K 600, stop and save at 100. Pass markers `REPLAY OK`, `SAVE OK`. If `bgkstep_mse_a12` has already made that state with the keys read here (§"Shared work with BGKSTEP"), the mode checks them, copies the state and pools.pt into its out dir with their md5s, prints `REUSE bgkstep_mse_a12`, `REPLAY OK` (from that run's replay check) and `SAVE OK`, and replays nothing.
  - bgprior_grid_mse_a2: bestgain_grid.py unchanged at k = 100. Pass marker `GRID OK`.
  - bgprior_align_mse_a2 (M8): bgprior_align in MSE mode at the replayed arm-2 MSE state k = 100 (from bgprior_replay_mse_a2), same F, batches 41000–41007 with their xsep sets, capset pool as bgprior_align_mse; logs α, the design steps at g ∈ {0.1, 0.5, 1.0} and J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) with E12 crossed SE (free/same-sign fits optional); U CHECK u(0.1) against the replay's u_taken; SCALE CHECK against bgprior_grid_mse_a2's json. Pass `ALIGN OK`; stop markers as part 1. Runs after bgprior_grid_mse_a2, under the same condition. It prints the PREDICT keys alpha_a2_k100, d01_05_a2_k100 and d01_10_a2_k100 exactly (BGPRIOR_theory.md, lines proposed for M8's label).
  - It runs if part 1 gives (b) at ≥ 1 CE or MSE state, or if (a) is supported at every resolved MSE state (then condition (ii) on MSE needs arm 2's own MSE state). Otherwise the labels are recorded "not run: (a) or indeterminate at every state, MSE not (a) throughout".
- **Rule for the decision, per state s** (7 states; nothing is read across arms):
  - **(b) supported at s:** α_s < 0 resolved; the free-sign optimum has c_a < 0 (opposite in sign to c_b) on ≥ 6 of 8 batches, a batch whose 2×2 Gram on span{a, b_dir} has condition number > 1e8 counting as indeterminate for the sign (printed); and J̄(free) − J̄(same-sign) < 0 resolved at 2 SE.
  - **(a) supported at s:** the 2-SE interval of J̄(free) − J̄(same-sign) lies wholly above −δ_s, δ_s = 0.1·|J̄(same-sign)| [convention, disclosed; no nat floor: E12 (d)'s 1e-4 has no measured basis (theory/inbox 2026-12-01_1315_theory-admin_T6clip-and-E12floor.md)]. The script also prints, per state, the verdict with max(1e-4, 0.1·|J̄(same-sign)|), flagged 'floor-sensitive' where it differs; a floor-sensitive state is read as indeterminate. Otherwise, when (b) does not hold either, s is indeterminate.
  - **0.1 beaten at s:** J̄(0.1) − J̄(0.5) > 0 or J̄(0.1) − J̄(1.0) > 0, at 2 SE (bgprior_align's prespecified contrasts, design step with design_cap, scored on F, E12 crossed SE). The grid's J̄(0.1) − J̄(argmin) is a readout only.
  - **Task decision:** (b) if (b) is supported at ≥ 1 state and (a) is not supported at any state with α resolved < 0. (a) if (a) is supported at every state where α is resolved. Anything else is indeterminate: report to theory.
  - **What each outcome means for the owner's question ('is the one-step best not ideal over several steps?'), read per loss:**

    | outcome (per loss) | meaning |
    |---|---|
    | (b) at any state of that loss | the design's single-sign step cannot reach the per-step best in span{m⁻, ν}; the question is not established for that loss and the leading cause is per-step (the combination); no path reading |
    | (a) at every resolved state of that loss, with (i)–(v) for that loss | per-step causes exhausted for that loss only if (v) is met; otherwise 'per-step causes not exhausted: C-R5/C-R6 open', no path reading. If (v) is met, the path question is open and reported to theory, with no theory claim (BEST_STEP §8 L191) |
    | anything else | indeterminate for that loss: per-step causes not exhausted, no path reading |

    A CE (b) says nothing about MSE, and vice versa.
- Seeds and batches: seed-5 trajectories (saved); F seed 31021 (2048 sequences); batches 41000–41007 with their xsep sets.

## Predictions (written before any run; the theory admin's only, from BGPRIOR_theory.md L45–L51 and tm5's answer item 6; no proposer predictions)
- Theory admin (BGPRIOR_theory.md L46–L50, verbatim in substance): α (one-step, at fixed θ): arm 1 k=100 α < 0 resolved 90%; k=60 70%; k=300 resolved either sign 40%. Arm 2 k=60, 100 α > 0 resolved 45%, unresolved 35%, α < 0 resolved 20%. MSE arm 1 k=100, 300: α > 0 or unresolved 80%. Free-sign optimum at arm 1 k=100: c_a < 0 and c_b > 0 on ≥ 6/8 batches 65%; J̄(free) − J̄(same-sign) resolved < 0 50%; J̄(same-sign) − J̄(family) resolved < 0 45%. Task decision: (b) 50%, (a) 15%, indeterminate 35%; (b) at any MSE state 15%. Arm 2: best g ≥ 0.5 (readout) 50%; 0.1 beaten by M4's contrasts 40%. Path question opened: 10%.

Machine-readable lines (W1): the counting PREDICT lines are in BGPRIOR_theory.md ("PREDICT lines", after L88, 378b6dc), the only file node/predict_score.py reads, with the ranges of rev 3 transcribed unchanged and the lines rev 3 listed as owed added there. This contract keeps no copy of them.
- Two of those lines are readouts, not predictions (labelled so in the note): bgprior_align_mse d01_10_a1_k100 is a **KNOWN READOUT** (grid_mse/grid_k100.json gives J(0.1) − J(1.0) = 0.47740 on the same state, batches 41000–41007, F 31021 and design_cap; the run reproduces it, SCALE CHECK), and bgprior_align_mse d01_05_a1_k100 is a **NEAR-READOUT** (≈ 0.657 from the same json). Both score the reproduction and are not counted as held predictions in any tally.

## RUN PLAN (run specs; labels, commands, minutes, GPU memory, gpu/cpu and lane as in the record)
Order: part 2 runs first (its json is the arm-2 SCALE CHECK reference), then part 1 CE, then part 1 MSE (unconditional), then the conditional part 3. The three smokes run before the GPU labels. Every command is run in `bs_optimizer/bench/` by `node/swarm/run_task.py`, which does the field gate, the lane lock and `check_repro.sh`; no command calls `runq.sh`.

| label | node class | command | wall | GPU memory | shared GPU (CHARTER L432 with L441) |
|---|---|---|---|---|---|
| bgprior_grid_ce_a2_smoke | login CPU (any node, incl. login05) | `env -u GATE CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh grid_ce_a2 $SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2 $SCRATCH/hn_logs/bso_BGPRIOR_smoke/grid_ce_a2` | < 2 min | — | n/a |
| bgprior_align_smoke | login CPU | `env -u GATE CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh align $SCRATCH/hn_logs/bso_BESTGAIN/states_ce $SCRATCH/hn_logs/bso_BGPRIOR_smoke/align` | ≈ 3–6 min (7 CE root tests per batch at ≈ 106 F; CPU rate assumed 0.08–0.23 s/F, not measured) | — | n/a |
| bgprior_align_mse_smoke | login CPU | `env -u GATE CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=mse YSEED=5 BG_WRAP_SMOKE=1 ./run_bgprior.sh align_mse $SCRATCH/hn_logs/bso_BESTGAIN/states_mse $SCRATCH/hn_logs/bso_BGPRIOR_smoke/align_mse $SCRATCH/hn_logs/bso_BGPRIOR_smoke/align` | ≈ 3–9 min (≈ 2.2e3 F at the assumed CPU rate; flagged for the code auditor: if longer, it is not a quick CPU job and moves to the GPU node as the label's first step) | — | n/a |
| bgprior_grid_ce_a2 | swarm's GPU login node (never login05), field gate BGPRIOR | `env YDEV=cuda YLOSS=ce YSEED=5 ./run_bgprior.sh grid_ce_a2 $SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a2 $SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2` | ≈ 2–3 min (grid_ce: 178 s for 3 states, 78024 F; 2 states ≈ 5.2e4 F ≈ 7.9e12 flops) | ≥ 4096 MiB free (wrapper check; grid_ce used 3587 MiB) | yes: small and short, may run beside other jobs |
| bgprior_align | same GPU node, field gate BGPRIOR | `env YDEV=cuda YLOSS=ce YSEED=5 ./run_bgprior.sh align $SCRATCH/hn_logs/bso_BESTGAIN/states_ce $SCRATCH/hn_logs/bso_BGPRIOR/align $SCRATCH/hn_logs/bso_BGPRIOR/grid_ce_a2` | ≈ 4.5–6 min (≈ 1.15e5 F ≈ 1.7e13 flops at 2.28 ms/F ≈ 262 s, plus loading: 4.7e4 F as rev 4 plus the line-optimum readout ≈ 6.8e4 F) | ≥ 4096 MiB (same model and F as grid_ce, 3587 MiB) | yes: small and short |
| bgprior_align_mse | same GPU node, field gate BGPRIOR; unconditional | `env YDEV=cuda YLOSS=mse YSEED=5 ./run_bgprior.sh align_mse $SCRATCH/hn_logs/bso_BESTGAIN/states_mse $SCRATCH/hn_logs/bso_BGPRIOR/align_mse $SCRATCH/hn_logs/bso_BGPRIOR/align` | ≈ 9–11 min (≈ 1.41e5 F ≈ 2.1e13 flops at grid_mse's 3.73 ms/F ≈ 526 s, plus loading: 1.14e5 F as rev 4 plus the line-optimum readout ≈ 2.7e4 F) | ≥ 4096 MiB (grid_mse used 4009 MiB) | prefer a GPU that is not busy: GPU-bound for ≈ 9 min, so other jobs would slow it (L441) |
| bgprior_replay_mse_a2 (cond.) | same GPU node | `env YDEV=cuda YLOSS=mse YSEED=5 ./run_bgprior.sh replay_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/align $SCRATCH/hn_logs/bso_BGPRIOR/align_mse` | ≈ 5 min (100 steps × 3.09 s/step logged) | ≥ 4096 MiB | prefer a GPU that is not busy (≈ 5 min GPU-bound) |
| bgprior_grid_mse_a2 (cond.) | same GPU node | `env YDEV=cuda YLOSS=mse YSEED=5 ./run_bgprior.sh grid_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/grid_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/align $SCRATCH/hn_logs/bso_BGPRIOR/align_mse` | ≈ 11 min (grid_mse: 1291 s for 2 states) | ≥ 4096 MiB | as above |
| bgprior_align_mse_a2 (cond., M8) | same GPU node | `env YDEV=cuda YLOSS=mse YSEED=5 ./run_bgprior.sh align_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/states_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/align_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/grid_mse_a2 $SCRATCH/hn_logs/bso_BGPRIOR/align $SCRATCH/hn_logs/bso_BGPRIOR/align_mse` | ≈ 3.5 min (192 + 8 × (6699 + 399) ≈ 5.7e4 F ≈ 8.6e12 flops at grid_mse's 3.73 ms/F) | ≥ 4096 MiB | as above (GPU-bound ≈ 3.5 min) |

Run specs, in run order (lane 0 for all, one at a time): bgprior_grid_ce_a2_smoke: 2 min, 0 MiB, cpu; bgprior_align_smoke: 6 min, 0 MiB, cpu; bgprior_align_mse_smoke: 9 min, 0 MiB, cpu; bgprior_grid_ce_a2: 3 min, 4096 MiB, gpu; bgprior_align: 6 min, 4096 MiB, gpu; bgprior_align_mse: 11 min, 4096 MiB, gpu; bgprior_replay_mse_a2: 5 min, 4096 MiB, gpu; bgprior_grid_mse_a2: 11 min, 4096 MiB, gpu; bgprior_align_mse_a2: 4 min, 4096 MiB, gpu.

**Cost of part 1** (F = one forward on 32 sequences ≈ 1.51e8 flops, as bso.py counts; per-cell costs measured from the BESTGAIN grids: a CE root test on xsep ≈ 106 F, an MSE root test on pool + xsep ≈ 957 F, a scoring on F 64 F):
- Per state: α by per-sequence JVP over F ≈ 128 F, plus L0 on F 64 F.
- Per (state, batch): 7 root tests (g = 0, 0.1, 0.5, 1.0; free; same-sign; family; duplicates skipped when two fits coincide); 6 scorings (free, same-sign, family, g = 0.1, 0.5, 1.0) ≈ 384 F; batch and xsep gradients and JVPs ≈ 15 F.
- Per (state, batch), line-optimum readout (theory's estimate, lineopt_q_1 L10): ≈ 1.7e3 F (the real-loss line search on A, its 4-quarter refits, ΔL_F at s_A, the cap on u(0.1) already computed for the SCALE CHECK).
- CE: 5 × (192 + 8 × (742 + 399)) ≈ 4.7e4 F, plus the readout 5 × 8 × 1.7e3 ≈ 6.8e4 F: ≈ 1.15e5 F ≈ 1.7e13 flops ≈ 4.5–6 min. MSE: 2 × (192 + 8 × (6699 + 399)) ≈ 1.14e5 F, plus the readout 2 × 8 × 1.7e3 ≈ 2.7e4 F: ≈ 1.41e5 F ≈ 2.1e13 flops ≈ 9–11 min. The readout in all: ≈ 9.5e4 F ≈ 1.4e13 flops, ≈ 5–6 min (theory's figure; ≈ 3 min with 4 batches, not chosen, see the readout's states line). tm5's 4–5 min for the MSE label assumed 2–3 capped steps; the SCALE CHECK (M2) and M4's contrasts add the g-design root tests.
- Total GPU: ≈ 17–20 min unconditional (≈ 12–14 min as rev 4 plus ≈ 5–6 min for the line-optimum readout), plus ≈ 20 min conditional (replay ≈ 5, grid ≈ 11, bgprior_align_mse_a2 ≈ 3.5, M8); with M7 the conditional part also runs when (a) is supported at every resolved MSE state, so it runs in more cases. Each label is well under 1 h, so the login-GPU class rule applies (CHARTER L415): a RUN NOTICE to the lean coordinator before each launch, no per-run yes; never login05 (L432).

- PLAN: bgprior_grid_ce_a2_smoke > bgprior_align_smoke > bgprior_align_mse_smoke > bgprior_grid_ce_a2 > bgprior_align > bgprior_align_mse > [scoring] > bgprior_replay_mse_a2 > bgprior_grid_mse_a2 > bgprior_align_mse_a2
- PASSMARKs:
  - bgprior_grid_ce_a2: `GRID OK`
  - bgprior_align: `ALIGN OK`
  - bgprior_align_mse: `ALIGN OK`
  - bgprior_replay_mse_a2: `REPLAY OK`
  - bgprior_grid_mse_a2: `GRID OK`
  - bgprior_align_mse_a2: `ALIGN OK`
- Stop markers: INVESTIGATE, non-finite, refusal.
- Each GPU label runs `bench/check_repro.sh` (REPRO OK) on the GPU node first, after a login-CPU smoke of its exact command that is scored before the GPU run.

## New code (for the code auditor; review size medium)
- `bench/bgprior_align.py` (new, read-only, ≈ 300 lines), modes CE and MSE (capset pool from the state folder's pools.pt, as the grid).
  - u_of is a closure inside grid_state (bestgain_grid.py L170), so the script re-implements a = −G̃⁺m⁻ and b_dir = −G̃⁺ν_b as oh1.py and the grid form them; U CHECK and SCALE CHECK prove equality.
  - It imports e12_crossed, design_cap and per_seq_loss from bestgain_grid.py (module level, L103, L119, L140); the grid stays unchanged.
  - It prints its own md5 and those of oh1.py and bestgain_grid.py.
  - The free-sign, same-sign and family fits are written as `bench/signfit.py`, shared with BGKSTEP (its L305); if BGKSTEP's code round came first, this script imports the installed file.
  - A state-key check (the keys bestgain_grid.py and the U CHECK read, and pools.pt) serves the reuse of BGKSTEP's state.
- `bench/run_bgprior.sh` (new, on wrap_common; no copy of an old wrapper, SWARM_SETUP §2c). Modes: align (CE), align_mse, grid_ce_a2 (ks 60,100), replay_mse_a2 (pin d9fc47f0; first looks under `$SCRATCH/hn_logs/bso_BGKSTEP/` for a finished `bgkstep_mse_a12` state to reuse), grid_mse_a2 (ks 100), align_mse_a2 (M8: the replayed arm-2 MSE state, SCALE CHECK against grid_mse_a2's json), each with a smoke mode. It pins THIS contract's md5.
  - Under `run_task.py` it does not call `wc_check_runq` (no runq lock owner exists); it keeps the other wrap_common refusals, with `wc_check_repro` reading the `REPRO_LOG` run_task passes. Each GPU mode refuses if an earlier GPU label's wrapper provenance does not end `BGPRIOR OK` (or the not-run line), so a stop marker halts the plan.
  - The three conditional modes take `<ALIGN dir> <ALIGN_MSE dir>` as their last two arguments and apply part 3's condition from those outputs; when it is false they print `not run: (a) or indeterminate at every state, MSE not (a) throughout`, run nothing and exit 0.
- Unchanged: bestgain_grid.py 109620eb, bestgain_save.py 109dd186. The audit confirms bestgain_grid.py runs on a const-arm state (window None, BG2 "n/a"; the CPU smoke checks it).
- Code-audit trace items:
  1. **The cap's two-sided sign** (cause 5): oh1.py cap2, design_cap, and bgprior_align's cap on each fitted direction as a whole.
  2. **The order-1 model's arithmetic:** numerator x·a, x·b and the Gram entries aᵀĜa, aᵀĜb, bᵀĜb from JVPs on the same xsep sequences (oh1.py d627076d L1030–L1042; design()), for CE the softmax-weighted form and for MSE the plain form, as the grid's den and a1h.
  3. **SCALE CHECK:** η̂*(u(g)) and ρ̂₃₂ at g ∈ {0, 0.1, 1.0} against the grid json's i.info[g].es and .r32 at ≤ 1e-6 relative, per state and batch; failure prints INVESTIGATE and stops.
  4. **The same-sign constrained fit:** the free optimum kept when c_a·c_b ≥ 0; otherwise the better (lower q) of the boundary fits c_b = 0 (c_a = −r_a/H_aa) and c_a = 0 (c_b = −r_b/H_bb), either sign; the family fit restricted to 0 ≤ c_b/c_a ≤ 1 with boundary fits along a and a + b_dir; all fits on the xsep model only, never on F.
  5. **The Gram condition test:** cond(H) of the 2×2 Gram computed and printed per batch; > 1e8 marks the batch indeterminate for c_a's sign; the step is still capped and scored.
  6. The F/batch/xsep/pool overlap hashes, for CE and for MSE's pool, and for the line-optimum set A (seed 31031) against all of them.
  7. **TF32POOL** (TF32POOL_code.md M2–M3, 129d33c): whether bgprior_replay_mse_a2's pool and align_mse's pools.pt need M2's md5 assertion, or whether the REPLAY and SCALE CHECKs already guard them; whether the overlap checks hash the pool at the flag the run was trained with (M3).
  8. The MSE smoke's wall on login CPU (L432 quick-job class).
  9. **PREDICT keys printed exactly (W2):** bgprior_align.py prints every metric key of BGPRIOR_theory.md's PREDICT lines as `<key> = <value>` (ca_* the median c_a over the 8 batches; dJ_*, d01_* the paired-mean contrast; alpha_* the F mean). bestgain_grid.py (unchanged) prints no gbest_lo_k60/k100: run_bgprior.sh's grid_ce_a2 mode prints them from the grid json (the 2-SE union's lower end), or theory scores those two lines by hand; the code auditor checks which. The same holds for grid_mse_a2's gbest_lo_k100 (M8's PREDICT line), and align_mse_a2 prints alpha_a2_k100, d01_05_a2_k100, d01_10_a2_k100.
  10. **cap2 on the combined direction:** the two-sided cap is applied to each fitted combined direction c_a·a + c_b·b_dir as a whole (item 1), traced in oh1.py cap2 and in bgprior_align.py, including at MSE arm 2.
  11. **M8's U CHECK and SCALE CHECK at MSE arm 2:** u(0.1) from the replayed state reproduces the replay's u_taken to ≤ 1e-6 relative; η̂*(u(g)) and ρ̂₃₂ at g ∈ {0, 0.1, 1.0} equal bgprior_grid_mse_a2's json; failure is INVESTIGATE.
  13. **Line-optimum readout, no leak:** A (seed 31031, 1024 sequences) is read only by the line search for s_A and its 4-quarter refits; no rule, branch, decision, SCALE CHECK or U CHECK reads s_A, ΔL_F at s_A, V or `a3b_opposite_sides`; the direction is u(0.1) = −G̃⁺(m⁻ + 0.1ν_b) on both losses; the search stays inside the two-sided cap 0.999·ρ̂₃₂ (MSE: pool + xsep) with a cap-set flag; "past" is never called where s_A is cap-set; V_b carries sign(s_A,b); the key is printed exactly as `a3b_opposite_sides = <0|1>`, by bgprior_align_mse from its own MSE values and the CE values in the align out dir, which it reads for nothing else.
  14. **Reuse of BGKSTEP's state:** used only after `BGKSTEP OK (bgkstep_mse_a12)` with its replay check passed, the arm's ref md5 d9fc47f0, every key bestgain_grid.py and the U CHECK read, and pools.pt; md5s printed; otherwise the mode replays. U CHECK and SCALE CHECK run on the reused state as on a replayed one.
  12. **Floor-sensitive flag:** per state the script prints the (a)/(b)/indeterminate verdict with δ_s = 0.1·|J̄(same-sign)| and with max(1e-4, 0.1·|J̄(same-sign)|), flags 'floor-sensitive' where they differ, and the decision reads that state as indeterminate; contrasts never pass through measerr.resolve or d4_onestep.e12_resolve.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED.
  - Given: MEMORY_GAIN §11.2 (with the scale optimised, g only picks the direction in span{a, b}; the design family's reachable set; the forms break at E[α] → 0 and at η*(u) < 0) [exact for Φ₁, order 1]; BESTGAIN BG1 (per step, conditional expectation only); O4 (η*'s sign follows −x·u).
  - So the theory gives the order-1 best step in span{a, b} and the same-sign and family restrictions as a computation; part 1 computes them at the saved states.
  - Not given: the sign of α at these states; whether the free-sign optimum beats the same-sign one on the real loss with the cap; whether 0.1 is beaten at each state (measurements).
- R-H0b: PARTLY_MEASURED.
  - Arm 1's batch fractions, J̄(0), J̄(0.1) and the grid argmins are in the existing jsons (cited above, not re-measured).
  - α on F, any fitted span step and M4's prespecified contrasts are not measured, and nothing at arm 2's states. Real-loss line optima along design directions are logged for MSE only: DF24 (msegap_B_s5) at k = 100 and 300, along arm 1's ppool direction u1 and the fixed-gain shadow u_c, one batch per state on a 1024 pool. The readout here differs: u(0.1) at the shared prior, 8 batches, the same rule on both losses (closed/TRIGGERS_2026-12-01.md L102–L130; D3 is CE only and another direction; BGKSTEP logs none).
  - Planned, not measured: BGKSTEP rev 5 (unsigned) plans the shared readings and the arm-2 MSE state (§"Shared work with BGKSTEP"; ASSETS planned rows `bso_BGKSTEP/`).
  - Search: bso_BESTGAIN/ (grid_ce, grid_mse, states), RUNS L516–519, the BESTGAIN, OHCE and MSEgap theory notes, BESTGAIN_theory.md's readout caution (540c945).
- R-H0c: NOT_DONE_BEFORE.
  - **OH1**: closed by the owner on 2026-12-13 (closed/INDEX.md L16); its closure does not settle stage-3 placement or accuracy per flop at 3 seeds. This task settles neither. It reads the per-step why of the derived gain's MSE miss that the closure routes here.
  - **OH5** (on hold; revives when BGPRIOR is DONE, L20: why the derived gain beats fixed 0.1 in one step and loses over the arms' runs). Settled here: the one-step part at the read states (gain, or the sign handling of prior and reading). Left: the over-steps part (BGKSTEP) and published SOAP at 3 seeds. Its own runs are end losses of the variant with a measured per-tensor gain in place of β₁, one seed (CE 1.3453 against 1.3459; MSE 9.71 against 10.60); this task reads one-step quantities at states of published-SOAP OH1 v4 arms.
  - **OH3** (on hold; its measured-gain half is sent to BGPRIOR, L18; transport half to D6). Settled here: whether that gain's one-step use is limited by the combination of carried prior and reading, at OH1 v4's states. Left: the transport half; the states read carry OH1 v4's transport (trans=gnd), which is not varied. Its runs are variant end losses, one seed, with and without transport (CE 1.3535 against 1.3453).
  - **OH1v5** (on hold; revives when BGPRIOR is DONE, L22: reducing the memory filter's propagation error q by full Gauss–Newton transport). Settled here: its premise, whether the memory's next item is the gain or the combination. Left: q and the full-transport arm, not measured here (the prior's per-step causes C-R5/C-R6 are separate tests). Its one-seed item-0 debug run (CE not resolvable) is not repeated.
  - BESTGAIN is the parent; its scored runs are reused, not repeated. BGKSTEP (active, unsigned, not closed) is the overlap above.
  - MSEgap B compared arms on their own trajectories; no task has fitted a two-coefficient step.
- So the task is: a computation at saved states (part 1) and a short measurement the theory does not decide (part 2; part 3 conditional).

## Lookups
- Theory relied on: BEST_STEP Th 9, Th 10, §8 L191 (end losses fact-based), L23 (moments only; no per-direction gain proposed); MEMORY_GAIN §11.2, §11.3, §10.3; DESIGN M3, O4; ESTIMATORS E10–E12. New mathematics: none (the two-coefficient order-1 step and its sign-constrained restrictions are §11.2's G-projection onto the span, computed). Line-optimum readout: Tb's s_line definition (contract 8d32940b) with a new seed, as theory's answer lineopt_q_1 gives it; ESTIMATORS E10 item 5 (cap-set points).
- Facts and logs: BESTGAIN SCORED lines and readout caution (BESTGAIN_theory.md, 540c945); grid_ce/grid_k{60,100,300}.json; grid_mse/grid_k{100,300}.json; msegap_B_s5 (MSEgap_theory.md); OHCE k=100 (OHCE_theory.md); OH1 v4 MSE paired (OH1v4MSE_theory.md). All 1 seed: preliminary.
- Tried before: BESTGAIN M1 (shared prior, arm 1 only; single-sign design steps only) and MSEgap B (own trajectories). New here: fitted free-sign and same-sign span steps, prespecified g contrasts, arm 2's own states, MSE within state. BGKSTEP (rev 5, unsigned, not run) plans the same readings at some of these states (§"Shared work with BGKSTEP"); MSE line optima: DF24.
- Movement history: new item (from BESTGAIN's WHY-OPEN); stuck loop: no.

## Labels
- Seed 5, 1 bench, CE at 5 states (arm 1 ×3, arm 2 ×2) and MSE at 2 arm-1 states, 8 batches: preliminary.
- The prior-uphill cause is CE-only so far; MSE arm 2 is conditional, at 1 state.
- Nothing is read across arms.
- Cap-set evaluations are labelled as in BESTGAIN.
- The line-optimum readout (s_A, V, `a3b_opposite_sides`) is a readout for closed's A3 / R16 trigger, read by no rule; its SE ignores the covariance between the batch and refit parts (labelled so); seed 5, 8 batches, preliminary.
- Order-1 objects are labelled [truncation: order 1, R dropped, kernel at θ]; the decision reads the real loss on F.
- δ_s = 0.1·|J̄(same-sign)| [convention, disclosed; no nat floor: E12 (d)'s 1e-4 has no measured basis (theory/inbox 2026-12-01_1315_theory-admin_T6clip-and-E12floor.md)] and the Gram threshold 1e8 are disclosed conventions, held equal across states; floor-sensitive states (verdict differs with max(1e-4, ·)) are indeterminate.

## CHANGES (rev 2 → rev 3)
1. STRUCTURAL (M1): the single-sign reference (the grid argmin, selected on F) is replaced by the best same-sign step c_a·c_b ≥ 0, any g ≥ 0, fitted on the same xsep model with the same cap and scored on F; the g ∈ [0, 1] design-family fit and the grid argmin become labelled readouts; J̄(free) − J̄(family) and J̄(same-sign) − J̄(family) added to the log.
2. STRUCTURAL (M2): Ĝ is taken by JVP on the same xsep sequences as x (oh1.py L1030–L1042; design()); SCALE CHECK of η̂*(u(g)) and ρ̂₃₂ at g ∈ {0, 0.1, 1.0} against the grid jsons added beside U CHECK, with a new code trace item.
3. STRUCTURAL (M3): (b) needs c_a's sign on ≥ 6 of 8 batches with the Gram condition guard (> 1e8 indeterminate); (a) needs the 2-SE interval of J̄(free) − J̄(same-sign) wholly above −δ_s, δ_s = 0.1·|J̄(same-sign)| [convention, disclosed; no nat floor: E12 (d)'s 1e-4 has no measured basis (theory/inbox 2026-12-01_1315_theory-admin_T6clip-and-E12floor.md); text as amended in rev 5]; otherwise indeterminate.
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

## CHANGES (rev 4 → rev 5)
1. STRUCTURAL (M8, BGPRIOR_theory.md L155–L157, 4f9ec59): part 3 adds bgprior_align_mse_a2 (bgprior_align in MSE mode at the replayed arm-2 MSE state k = 100; M4's contrasts J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) with E12 crossed SE; U CHECK against the replay's u_taken; SCALE CHECK against bgprior_grid_mse_a2's json; pass `ALIGN OK`), after bgprior_grid_mse_a2 under the same condition, so condition (ii) on MSE can be read. Added to the RUN PLAN table, the PLAN line, the PASSMARKs and the wrapper modes; its PREDICT keys are the note's (alpha_a2_k100, d01_05_a2_k100, d01_10_a2_k100; gbest_lo_k100 for bgprior_grid_mse_a2). Conditional cost ≈ 16 → ≈ 20 min (effort line and Total GPU).
2. STRUCTURAL (M9, BGPRIOR_theory.md L159–L161; text only, no new measurement): condition (v) added to the path conditions (C-R5 / C-R6 measured by their own follow-up tests, or recorded as open); owner-table row 2 reads "per-step causes exhausted for that loss only if (v) is met; otherwise 'per-step causes not exhausted: C-R5/C-R6 open', no path reading", and its condition list reads (i)–(v). C-R5 and C-R6 stay out of this contract, on the follow-up list.
3. STRUCTURAL (floor; theory/inbox/2026-12-01_1315_theory-admin_T6clip-and-E12floor.md L137–L145, md5 7091795a): δ_s = 0.1·|J̄(same-sign)| with no nat floor, at the rule, the labels and the rev 2 → 3 CHANGES item 3. E12 (d)'s 1e-4 nat floor has no measured basis; on CE it would set the margin at every state (0.1·|J̄| is 5e-6 to 2.5e-5 there) while the contrast it guards is −1.3e-4 at k = 300. The script also prints the max(1e-4, ·) verdict per state; a state where the two differ is flagged "floor-sensitive" and read as indeterminate.
4. WORDING: code-audit trace items 10–12 added as the note lists them (cap2 on the combined direction; M8's U / SCALE CHECK; the floor-sensitive flag); item 9 extended to the M8 keys. Status line and redraft rule restated for rev 5.
5. READOUT, no rule reads it (the theory administrator's answer `$SCRATCH/hn_logs/held/admins/theory5/forks/lineopt_q_1.answer.txt` L1: "a labelled readout that no rule reads, within a delta check (the definition and code trace only)"): the line-optimum readout in part 1 at all 7 states (u(0.1), s_A on a new set A seed 31031, ΔL_F at s_A printed, V_b = η̂*_b − s_A,b with the combined SE, the printed key `a3b_opposite_sides`), for closed's revive trigger (b) of A3 / R16 (closed/TRIGGERS_2026-12-01.md L102–L130); the no-leak line; code-audit trace item 13 and item 6 extended to A; stop condition, smokes, cost lines (L21, RUN PLAN walls, cost of part 1, Total GPU: unconditional ≈ 12–14 → ≈ 17–20 min), R-H0b, Lookups and Labels restated.
6. RUN SPECS (no run specs were in the record): exact commands for all nine labels (three smokes, six GPU labels) under `run_task.py` in place of the drafted `runq.sh` lines; stated minutes (the upper end of each wall), GPU memory, gpu/cpu, lane; the three smokes added to the PLAN line; the wrapper's handling of the runq check, the plan chaining and part 3's condition stated under New code. No arm, rule, threshold or prediction changed.

## CHANGES (rev 5 → rev 6; against md5 1cd01fda2e5217accea5b70197d8bf1a)
1. STRUCTURAL (closed audit, BGKSTEP overlap; knowledge audit, arm-2 state): new section "Shared work with BGKSTEP" (shared readings, run of record, why twice, one fit code, reuse of the arm-2 MSE state from whichever replay runs first); part 3, New code, code-audit trace item 14, R-H0b and Tried before follow it.
2. STRUCTURAL (closed audit, R-H0c): OH1 stated closed; OH3, OH5 and OH1v5 named, each with what this task settles, what it leaves and how its runs differ.
3. STRUCTURAL (theory, R-H1): V_b = sign(s_A,b)·(η̂*_b − s_A,b), with the count of sign disagreements printed.
4. STRUCTURAL (theory, the key's producer): bgprior_align_mse takes the CE align out dir and prints `a3b_opposite_sides`; its smoke and GPU commands gain that argument.
5. Correction: MSE line optima are logged (DF24).
No decision rule, threshold, state, batch, seed, prediction or wall figure changed.
