# Tb — code audit notes (code auditor role; append only)

## 2026-11-30 — staged code for Tb rev 2.2 (fork of the code master, signer code_auditor:cam; brief COORD term 2)
RULES_AT: 1919c28 HEAD: a2a5d7e FRAME_DIFF: read

Frame diff 1919c28..a2a5d7e read: CHARTER appendix (node 62316800 approval; "signed work moves at once"; OH1v4_MSE node) and SWARM_SETUP §0c (standing jobs by forks, debt_check.py). Nothing in it changes this audit.

**Scope.** Covers the staged files `$SCRATCH/hn_logs/held/Tb/code/bs_optimizer/bench/tb_split.py` (md5 196477a583a30e22bcecc20940777a7e, new) and `.../bench/run_tb.sh` (md5 4450e577c5efc795dc0cee10a7b193d5, new), against the contract `bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md` (md5 8d32940bed856ac2b553a5ff10d6c772, verified). MD5SUMS verified line by line: both staged files, both diffs (4fa1adc6…, 5c85eebe…), TRACE.md f6efd442…, and all 14 installed bench files it lists (a1s3_split dd0ce4ed, a1s1b_red 974d947d, stepgap 8d397113, bso 6e264a04, yardstick_seq 4e4526aa, series 3ee90f93, rootR 2b5086e0, diag e8510814, muon_replay 26b90140, run_a1late b3af7bea, repro_ok df722110, runq 94194ea1, gate_check f892bad1, check_repro 15af8299) equal the bench at HEAD; published muon.py 94073fa1 pinned. No installed file is modified: installing adds two files, so every other task's code path is unchanged, but the bench tree changes (tree-bound code signs need the usual re-sign pass after install). No BENCH_TREE or SIGN line here: they are written after install, when the active note has the RUN lines (filled with MF3's values).

### R-H1 / R-H1b: every estimator and rule against its contract definition
1. **Group mask** (contract L28: "charter §4's split, as P6"). tb_split.py:553 uses `bso.muon_split` (bso.py:466–472): Muon = the 12 hidden 2-D matrices b{0,1}.{q,k,v,o,w1,w2} (asserted), aux = emb, pos, head and every non-2-D tensor (c1, c2, hb). This is exactly what `bso.muon_build` (bso.py:482–489) hands to published `SingleDeviceMuonWithAuxAdam`, the split P6/MF1 ran (P6 json `split`), and the published usage (muon.py docstring L158–160: head and embeddings in the Adam groups). The model's LayerNorm has no parameters, so "LayerNorm" in the contract has no tensor here (disclosed in TRACE §2). The mask is checked against the optimizer, not only the rule: call-1 pre-hook pins name↔tensor by value against ys.init (tb_split.py:221–225, 258–259), run_muon's logged split must equal muon_split (:260–261), the analysis aborts unless the groups equal the replay's and partition the weights (:554–557). d_μ + d_a = d checked to 1e-6 (:560, :568–569). **PASS.**
2. **d captured from run_muon** (L28, L46). Global optimizer step pre/post hooks copy the weights before and after call k+1 (:218–234, removed in `finally` :243–245); read-only (`detach().clone()`); bso.run_muon itself unchanged (bso.py:521–576: own init by seed, passed pool, held-out on the fixed XH set). d = θ_{k+1} − θ_k in float64 (:551). The per-call rates are checked against muon_set_lr's linear decay with the same float expression (:269–272, bso.py:492–496). **PASS.**
3. **s = 1 shares and interaction** (L29). :584–590: per-sequence F losses at θ, θ+d, θ+d_μ, θ+d_a (`seq_losses` :429–442, mean checked against loss_on :579–580); share_x = mean(dec_x)/mean(dec_d) with a paired per-sequence bootstrap on F (`boot_ratio` :455–463, same resampled rows); interaction = dec(d) − dec(d_μ) − dec(d_a); identity checked (:589). Muon's own step, never line-searched. **PASS.**
4. **Thresholds and the straddle rule** (L11–L16). `place()` :95–100: a share whose [q05, q95] contains the threshold is "straddles", not placed. `combine()` :117–141: (a) at a state needs share_a placed ≥ 0.5 and r_a's fraction readable and ≥ 0.5; (b) needs share_a placed < 0.3; outcome (a)/(b) only if it holds at every state, else (c). A straddle at either state therefore yields (c), as L15 requires. Readings, all on the conservative side (towards (c), which opens no task): (i) the fraction's 0.5 is read on its point value (L12 gives no interval rule for the fraction; its interval is stored); (ii) the fraction condition is required at every state (L12's "at both states" read as covering both clauses: the stricter reading); (iii) dec(d) ≤ 0 on F → (c) (:124–126; covered by L14 "otherwise"). **PASS** (readings disclosed here for the active/theory masters).
5. **Restricted rays** (L31). `restricted` :410–426 binds stepgap's module-level `Gv` (called by `cg` at stepgap.py:105) to Gxx(v) = P_x G_D(P_x v) for the `with` block only; `__enter__` asserts the original is in place, `__exit__` restores it on every exit, exceptions included. Only the operator check (:610–613) and `sg.cg` (:620–621) run inside; Gfull calls the saved original GV0 (:404–407, :722), so there is no recursion; `rho_of`, `sg.line`, `grad_on` run outside the block. stepgap is the same module object A.sg (a1s1b_red.py:36). Runtime operator check: output outside the group, input masking bitwise, symmetry (:614–618). g_{D,x} = P_x g_D (:609); CG from 0 stays in the group (`outside_group_norm`). Solver, 250 iterations, snapshots 64/250 as L31. Labelled "[stand-in: order 1; block restriction] ... never d*" (:57). **PASS.**
6. **Solve error and the "unconverged" label** (L12, L32). :625–640: order-1 decrease −(g_D·u + ½uᵀG_Du) at each snapshot (equal to the restricted one since u = P_x u), true and recursive residuals; converged iff |dec₁(250) − dec₁(64)|/|dec₁(250)| ≤ 0.2 (CONV_TOL :68); else the label "against an unconverged ray (residual r)". "20%" read as relative: consistent with L12 ("changes by < 20%") and L16 (±20% relative precision). **PASS.**
7. **Direction quality, scale removed; bind flags** (L30). `line_dir` :472–507 is a1s3_split.py corner() logic: ρ̂₃₂ by `A.rho_of` on D (in multiples of u), line on A over 25 log-spaced points up to 0.999·ρ̂₃₂ (stepgap.py:137–141), ρ̂ re-checked at s_A·u and `into_S`, scored on F. bind = optimum at the grid's top point, i.e. at the 0.999·ρ̂₃₂ guard (:495); cap_set = bind or an into_S rescale, labelled with the E8 text (:497–499). The 0.999 factor appears only as the labelled guard; ρ̂₃₂ carries "[truncation: finite K = 32, root-test estimate of R]" and ACCOUNTS (7)'s wording replaces the old "2–9%" error string (:367). Fractions dec_F(d_x at s_line)/dec_F(r_x at its s_line) with paired bootstrap, labelled "direction quality, scale removed" (:668–689); readable for (a) only if r_a converged and d_a not cap-set (:679–686), exactly L12. **PASS.**
8. **Left-the-estimate label and non-finite values** (L33–L34). `s1_inside_estimate = 1 < 0.999·ρ̂₃₂` per s = 1 direction, label text as L34 (:496, :662–667). Non-finite values classified E10 item 5 class (i) "left R or unclassified", fault fixed before use, exit 8 (:58–61, :693–696, :719). **PASS.**
9. **Stop condition / extra state** (L18). :149–160: relative difference > 0.2 for share_a or share_μ → extra state k = 300 due, outcome marked PROVISIONAL; run_tb.sh's YTB_FIRST mode analyses k = 300 from the same replay and combines all three (run_tb.sh:92–96, :109). "Nothing more": no further state is possible in code. **PASS.**

### The worker's readings (TRACE §6, §9)
- **Replay tolerance 1e-6 absolute (nats)** (:69, :307). L27 says "to 1e-6" without a unit; absolute is the stricter reading (relative 1e-6 would be ≈ 4.7e-6 on CE, ≈ 1.3e-5 on MSE). It fails safe: exit 3 (:353–354), the wrapper stops (run_tb.sh:89, :99), and the analysis refuses an unusable replay (:533–536). Acceptable. The contract does not ask for bit-exact replay, but 1e-6 absolute at a held-out of ≈ 4.7 is 1–2 float32 ulps, so in practice it is. The risk is real: run_muon is self-contained per arm (fresh init by seed, pool reseeded in make_pool, fixed held-out set), but bso sets no deterministic-algorithm flags and the embedding backward on CUDA uses atomics. The GPU smoke runs the real check against MF3 before any full run (the wrapper unsets YTB_SMOKE). If it refuses, whether L27 means absolute or relative is a contract-text question for the active master, not a code change.
- **stepgap.Gv rebound only inside the restricted solve**: correct and side-effect free (item 5).
- **"20%" relative**: consistent with the contract (item 6, and L16).
- **Seeds 31091 (bootstrap) and 31061 (probe)**: not in the contract text (only "F's per-sequence bootstrap"); disclosed in code (:66–67), TRACE and every results.json (`settings.seeds`, `YNBOOT` 2000). The probe seed enters only the operator check, not a result. The bootstrap seed sets only the Monte Carlo noise of the interval endpoints at NBOOT 2000. R-H6: a disclosed constant, PASS; the knowledge fact made from the result must carry both seeds and NBOOT.

### Provenance and gate compatibility (SWARM_SETUP §2c, charter §9)
- run_tb.sh is built on the installed run_a1late.sh: runq lock-owner check against its own pid (:62–65), clean scoped tree at start (:66) and the END/START comparison (:37–46, :125–127), `repro_ok.sh` as the one verifier (:67), pins of contract, MF3 json and muon.py (:69–74), YCONMD5 = the signed contract md5 (:21), never-overwrite outputs (:22), an import subset check (:113–120), hard `timeout` limits (replay 5 min, each state 12 min; one call ≤ 29 min against the contract's 30 min, L42), no pkill and no other kill. YDEV is exported as cuda on full runs (:82). tb_split.py requires YDEV and exits if it differs from the device picked (:179–181, :191–192, :365–366), and run_muon checks again (bso.py:521 ff.). It refuses YSTATE (:177–178).
- The full run requires the loss's smoke with TB OK and the same rate pair (run_tb.sh:75–80).
- With gate_check.py's own functions: the sys.path lines resolve to the bench (tb_split.py:175 → bench; :176 → bench with env YBENCH, which the RUN lines must not set and do not). Filled RUN lines of TRACE §10's form (smoke, full, k300) pass `parse_cmd` and `cmd_shape` with entry run_tb.sh. The placeholders `<LRM_CE>` etc. are refused as metacharacters, so the RUN lines must be written with MF3's values before signing.
- Cost (TRACE §7): 1.32e13 series_flops per state at contract sizes plus 3.1e11 per replay, inside the contract's 6.5e13.

### R-H0p, on the contract as implemented
Muon is a reference point ("not a bar; no rankings", docstring L5). The restricted rays are labelled stand-ins, never d*. The cap enters only as the edge estimate with the labelled 0.999 guard, and capped values carry E8's label. One-step readings only, no end-loss or theory claim in any label (L52 "a partial answer to R8 (F17)"). The labels say 1 seed, 2 states, preliminary. No item of BEST_STEP §0–§1 or §8 is presented as a result.

QUOTE: bs_optimizer/bench/stepgap.py | conjugate gradients for G d = -g from d = 0, G and g on the SAME set x (audit 1).

For the coordinator:
1. Install the two new files between node sessions, then re-sign the tree-bound code notes at the new tree.
2. The RUN lines need MF3's rate pair, run json and md5 per loss (Tb waits for MF3).
3. The Tb SIGN line is written after install with bench_tree and runs=.
4. A new allocation needs the owner's yes (contract L43).

CODE: PASS

## 2026-11-30 (after install, 9c61951) — install check; SIGN waits for MF3 (fork of the code master, signer code_auditor:cam; brief COORD term 2)
RULES_AT: 1919c28 HEAD: 5ed134c FRAME_DIFF: read

Frame diff read: CHARTER appendix (node 62316800 and future nodes need the owner's explicit yes; signed work moves at once; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs by forks, debt_check.py). Nothing in it changes this audit.

**Install check.** Commits e22c34b and 9c61951 installed the pair passed in the section above. Byte comparison (cmp) of the installed files against the staged files in `$SCRATCH/hn_logs/held/Tb/code/bs_optimizer/bench/`: `bench/tb_split.py` md5 196477a583a30e22bcecc20940777a7e, identical; `bench/run_tb.sh` md5 4450e577c5efc795dc0cee10a7b193d5, identical. Mode: run_tb.sh is 755 in the working tree and 100755 in HEAD's tree (git ls-tree); tb_split.py 100644 (it is imported, not executed). The bench tree at HEAD is 257b823929b26e54ed81652b124f3aa139475a1e; the bench has no uncommitted changes.

**MF3.** `knowledge/muon/FACTS.md` (last commit 192718b) has no MF3 section, and no file under `knowledge/` mentions MF3. So the rate pair, run json and md5 that the RUN lines need do not exist; no RUN lines and no sign are written now (the gate refuses the `<…>` placeholders as metacharacters, earlier section).

**RUN-line template** (TRACE §10, indented here so the gate does not count it; fields from MF3 in angle brackets, per loss: the tuned Muon rate LRM, the auxiliary-Adam rate AUX, the MF3 run json path and its md5):

    tb_smoke_ce   | YLOSS=ce  YTB_LRM=<LRM_CE>  YTB_LRAUX=<AUX_CE>  YTB_MF3=<MF3_CE>  YTB_MF3MD5=<MF3MD5_CE>  YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_ce  YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
    tb_smoke_mse  | YLOSS=mse YTB_LRM=<LRM_MSE> YTB_LRAUX=<AUX_MSE> YTB_MF3=<MF3_MSE> YTB_MF3MD5=<MF3MD5_MSE> YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
    tb_ce         | YLOSS=ce  (MF3 CE fields) YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce  YOUT=$SCRATCH/hn_logs/bso_Tb/ce  YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
    tb_mse        | YLOSS=mse (MF3 MSE fields) YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_mse YOUT=$SCRATCH/hn_logs/bso_Tb/mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
    tb_ce_k300    | as tb_ce plus YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/ce  YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/ce_k300
    tb_mse_k300   | as tb_mse plus YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/mse YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/mse_k300

The sign is written when MF3 is committed: the fields are filled from the MF3 fact lines (cited), each line is checked with `gate_check.py Tb <label> --cmdstr`, the column-0 RUN lines go in, then the bench-tree line, the code verdict and the sign with runs= over those lines, at the bench tree current then.

QUOTE: bs_optimizer/bench/gate_check.py | if re.search(r"[;&|`<>\\\n\r*?]|\$\(", s):

## 2026-11-30 (after MF3, 890dc90) — RUN lines and CODE sign at bench tree f15cb84c (fork of the code master, signer code_auditor:cam; brief COORD term 2)
RULES_AT: 1919c28 HEAD: a9a2b53 FRAME_DIFF: read

**Frame diff read** (1919c28..HEAD: CHARTER appendix and SWARM_SETUP §0c–§2 additions: signed work moves at once, approval before the node, smokes on the login node, GPU time only for work that fills it, structural vs wording vs code). Nothing in them changes the code verdict; one point for the coordinator is below (the smokes here are GPU runs by design).

**Precondition met.** Contract L4: "Starts only after MF3 exists with a settled rate pair". MF3 is committed (890dc90, `knowledge/muon/FACTS.md` L112 ff.): CE pair lr_M 0.04, aux 0.16 ("PAIR SETTLED (lr_M 0.04, aux 0.16; round 1)"); MSE pair lr_M 0.04, aux 0.08 ("PAIR SETTLED (lr_M 0.04, aux 0.08; round 1)"). MF3 cites the step summaries (lrgrid_ce 776b643d…, lrgrid_mse 3aae2725…), not per-run jsons; the seed-5 cell at the tuned pair is a step-B "new" cell in both tables (CE 1.2038, MSE 2.6551), so its run json is the step-B output.

**MF3 run jsons (YTB_MF3), md5 computed here:**
- CE: `$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json`, md5 526f3cef493c1c773bc860d5bfb0eab3.
- MSE: `$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json`, md5 5b33a7a6fe86bfc625749c03f6570ca6.
- Each holds exactly one arm matching tb_split.py's filter (:293–296: opt muon, lr0 = YTB_LRM, lr_aux = YTB_LRAUX, loss, seed 5, K 600): CE (muon, 0.04, 0.16, ce, 5, 600), MSE (muon, 0.04, 0.08, mse, 5, 600); held-out `hl` from step 10 (10, 20, … as the replay check reads, :301) and 61 saved states (bso.muon_save; :314 reads them). The settle summaries are not what the code reads (it needs the run json; the earlier "summary md5 stand-in" was wrong and is not used).

**Value trace** (every field from the contract, MF3 or the installed wrapper):
- YLOSS, YTB_LRM, YTB_LRAUX: MF3 tuned pairs (above); YTB_MF3, YTB_MF3MD5: the jsons above, checked again by run_tb.sh:72 and tb_split.py:291–292 at run time.
- YCONMD5=8d32940bed856ac2b553a5ff10d6c772: the signed contract (Tb_active CONTRACT, last SIGNs), checked by run_tb.sh:21 and :71.
- Smoke: YN=64 (run_tb.sh:30 smoke at ≤ 64; one state, 150, :33). Full: YSMOKE = that loss's smoke dir (run_tb.sh:76–78 require TB OK and the same loss and pair); states 150 and 500 (:33; contract L18). Extra state: YTB_FIRST = the first call's dir, YTB_ANALYSE=300 (:32, :93–95; contract L18 stop condition).
- YOUT under `$SCRATCH/hn_logs/bso_Tb/` (does not exist yet; run_tb.sh:22 refuses an existing YOUT). No YDEV, YSTATE, YTB_SMOKE or YBENCH in the lines (YDEV=cuda is set by the wrapper on full runs, :82; YSTATE/YTB_SMOKE unset, :84; YBENCH is a sys.path variable the lines must not set).
- Disclosed constants unchanged from the earlier audit (R-H6): bootstrap seed 31091, probe seed 31061, NBOOT 2000; sets D 31001, F 31002, A 31021.

**Order rule (for the coordinator's plan; the gate does not check `after=`).**
1. `tb_smoke_ce` runs alone first: every call starts with the one 600-step replay checked against MF3's held-out at steps 10 and 20 to 1e-6 absolute (tb_split.py :288–309; theory master tm3's risk note: near bit-exact GPU replay, CUDA atomics in the embedding backward). If it exits 3 ("REPLAY DOES NOT REPRODUCE"), the plan stops: no other Tb line is queued, and absolute vs relative tolerance at contract L27 goes to the active master as a contract-text question.
2. Then `tb_smoke_mse` (after=tb_smoke_ce), then `tb_ce` (after=tb_smoke_ce), `tb_mse` (after=tb_smoke_mse).
3. `tb_ce_k300` / `tb_mse_k300` only when that loss's combine prints the extra state due (combine.log / combined_<loss>.json `outcome_status` "PROVISIONAL: the contract's extra state k = 300 is due", tb_split.py :148–160); otherwise never queued (contract L18: "and nothing more").
- **The smokes are GPU runs, not login-node CPU smokes** (frame diff: "Smokes on the login node"): the replay check compares against MF3's GPU run, and a CPU replay cannot meet 1e-6 (the theory note's CPU smoke refused correctly, |Δ| 0.033 at step 10). The CPU smoke was done at staging (TRACE §7–§8); these smoke labels are the first GPU step of the plan and belong on the node, after REPRO OK there (R-H10, R-H13). Flagged for the coordinator's node plan.

**Wall and GPU time** (contract L42: ≈ 6.5e13 flops ≈ 6 min at 5.6e-12 s/flop for the 4 states and 2 replays; TRACE §7: 1.32e13 per state, replay 3.1e11; tm3: replay alone about 2 min): smoke ≈ 3 min each (replay plus one state at YN 64), full call ≈ 5–6 min each (replay plus 2 states), k300 ≈ 2 min each if due. Plan ≈ 17 GPU-min (≈ 21 with both extra states), serial in that order on one lane except the two smokes/fulls can share two lanes after `tb_smoke_ce` passes. Hard limits in the wrapper: replay 5 min, each state 12 min, one call ≤ 29 min (contract timeout 30 min); a timeout exits 124 and needs its SCORED line and RUNS row like any run.

**Gate check** (`gate_check.py Tb <label> --cmdstr`, each line): refused only for "active note has no column-0 RUN line" and the code note's missing BENCH_TREE (this section adds it). With gate_check's own functions on each line: `bench_state(f15cb84c…)` clean, `external_state()` clean, `cmd_shape` [] and `import_state` [] for every line, no line sets an env var a bench sys.path line reads. The active master must put the same six RUN lines in Tb_active.md and re-sign R-H00 with the runs= below; the gate also needs the notes committed.

QUOTE: bs_optimizer/bench/run_tb.sh | [ "$(md5sum < $YTB_MF3 | cut -c1-32)" = "$YTB_MF3MD5" ] || abort "MF3 json $YTB_MF3 md5 is not $YTB_MF3MD5"

DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).

RUN: tb_smoke_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_smoke_mse | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce YOUT=$SCRATCH/hn_logs/bso_Tb/ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_mse | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_mse YOUT=$SCRATCH/hn_logs/bso_Tb/mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_ce_k300 | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/ce YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/ce_k300 YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh
RUN: tb_mse_k300 | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_mse YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/mse YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/mse_k300 YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh

BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=Tb role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8d32940bed856ac2b553a5ff10d6c772 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=84c7aa7d94f48ca4d8fa45262253671e items=R-H1,R-H1b,R-H6,R-H10,R-H13,R-H0p

## Re-sign at bench tree a8d76970 after the MSEgap install (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix 2026-11-30 node, staging, R-not-the-focus, structural/wording/code, approval-before-node, smokes-on-login, GPU-fill, masters, do-not-optimize-for-one-problem entries; SWARM_SETUP 0c housekeeping and the run-plan rules); none changes what a code signature binds under the installed gate v5.1. Commit 7195553 installed MSEgap's code; the tree diff f15cb84c..a8d76970 touches only oh1.py, run_oh1.sh, mse_gap_onestep.py, mse_gap_sched.py, mse_gap_sched_s5.json and mse_gap_sched_s6.json. The file closure of this task's RUN commands (entry run_tb.sh, computed with gate_check's import/name-reference rule over the installed bench) contains none of these files; the textual mentions of oh1.py in a1late.py, tb_split.py and p1_rough.py are comments (flop-convention citations), not imports. Contract md5 and RUN lines are unchanged since the last CODE SIGN, so this sign carries that audit to the new tree with only bench_tree changed. Gate state: Tb_active.md still holds no RUN lines (runs=d41d8cd9), so the gate refuses Tb until the active master adds the same 6 lines and re-signs R-H00 with runs=84c7aa7d. Open item: tb_split.py imports a1s1b_red (rho_of overflow/NaN finding, inbox 2026-11-30_1614); its fix will need a delta audit.
QUOTE: bs_optimizer/bench/run_tb.sh | #   ./check_repro.sh            (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
BENCH_TREE: a8d7697095071958036aa54d894c582c66a1a51c
CODE: PASS
SIGN gate=Tb role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8d32940bed856ac2b553a5ff10d6c772 bench_tree=a8d7697095071958036aa54d894c582c66a1a51c runs=84c7aa7d94f48ca4d8fa45262253671e items=R-H1,R-H1b,R-H6,R-H10,R-H13,R-H0p

## 2026-11-30 — delta review at bench tree e30e3bf9 (RHOFIX + wrap_common since a8d76970); review only, no sign (fork of the code expert for code_auditor:cam; brief COORD term 2)
RULES_AT: 1919c28 HEAD: 12faefa FRAME_DIFF: read

Frame diff 1919c28..12faefa read: CHARTER appendix and SWARM_SETUP §0c additions (the last one, 01df7ea, "the theory admin routes every miss"). Nothing in it changes a code verdict. The bench is unchanged between the brief's HEAD b5bc753 and 12faefa (both e30e3bf95b9d64cdf956ad7d61c3f6e2f7fbad14).

Scope (md5 at HEAD): bench/tb_split.py d7d41ec6f3e7bfc9e35246b9f04fc2a8; bench/run_tb.sh 4450e577c5efc795dc0cee10a7b193d5 (unchanged since the earlier sections); bench/wrap_common.sh 7cf5f346565601234f443950799fcaeb (new; Tb does not use it); contract 8d32940bed856ac2b553a5ff10d6c772; RUN lines unchanged, runs= 84c7aa7d94f48ca4d8fa45262253671e (recomputed with gate_check.runs_md5 at HEAD).

Result of this delta review: FAIL (prose; Tb's installed code stays signed at a8d76970). One wrapper defect (refusal order, item 4). tb_split.py's change is exactly RHOFIX's and leaves Tb's readings equal where finite. Sign at the install HEAD after BESTGAIN's chain, once run_tb.sh is fixed and re-audited.

### (1) What changed since a8d76970, and the tb_split.py delta
- `git diff a8d76970 e30e3bf9 -- tb_split.py run_tb.sh`: run_tb.sh none; tb_split.py +12 lines, 0 removed, in three hunks:
  - tb_split.py:482–483: `if r["nonfinite"]` → `rec["class"] = A.UNCLASSIFIED`. The existing skip at :484–487 (ρ̂₃₂ NaN, ≤ 0 or +inf → "line not run", flag) is kept, so NaN, ≤ 0 and +inf all leave the line unscored, as before.
  - tb_split.py:494–501: NaN ρ̂₃₂ at s_A·u after into_S → in_S, edge and bind None, class UNCLASSIFIED, not scored, flag, return.
  - tb_split.py:677–678: the s = 1 label "unclassified (E10 class (i))" when s1_inside_estimate is None and the class is UNCLASSIFIED.
  - This is RHOFIX's staged tb_split.py byte for byte: HEAD md5 d7d41ec6 = RHOFIX_code.md L14/L90 (variant B callers, base 196477a5 = the file signed here). Nothing else in tb_split.py changed.
- Runtime closure of the Tb path (the import-md5 lines of my CPU run below): tb_split, a1s1b_red, rootR, bso, yardstick_seq, series, stepgap, diag. Changed among them: a1s1b_red.py 974d947d → 19f707c2 (RHOFIX variant B: overflow-safe ssq_safe per-order norms, m_of, nonfinite/UNCLASSIFIED, into_S and solve skip non-finite records) and rootR.py 2b5086e0 → 9cdfc153 (RHOFIX-B2: overflow-safe norms). Both match RHOFIX_code.md (L90–L91) and its CODE PASS; bso, yardstick_seq, series, stepgap, diag are unchanged.
- Bench changes in Tb's v6 literal walk that are not imported on the Tb path: a1late.py, a1late_state.py, a1s2_ladder.py, a1s3_split.py, mse_gap_onestep.py, oh1.py (named in comments, flop-convention citations, or other wrappers' text; RHOFIX/B2 and other installs). They do not change Tb's behaviour. Because the walk declares them, any later change to them forces a Tb re-sign.
- The rest of the 32-file diff (bestgain_*, d1/d3/d4/d6, p7i2*, s5c_readout, measerr, run_* wrappers, wrap_common.sh, gate_check.py) is outside Tb's walk, or machinery.
- Equal where finite, by construction: for a finite ρ̂, m_of gives 1/ρ̂ as before, and ssq_safe equals sqrt(Σz²) to rounding. Old code for NaN, ≤ 0 or +inf gave m = 0.0 ("inside"). Tb's line_dir never read that value because its skip came first, so Tb's scored readings were not affected by the old NaN route.
- Equal where finite, measured: on one CPU replay (YN 64, state 150, CE), the analysis was run with the a8d76970 files (tb_split 196477a5, a1s1b_red 974d947d, rootR 2b5086e0) and with HEAD's. Comparing the two results.json files: 233 floats, all bit-identical except dirs/d_a/rho_u/rho24 (relative 1.4e-16, one ulp) and its gap_32_24 (1.5e-15). Every share, interaction, ray, line, s_A, dec_F, fraction and bootstrap interval is identical. Two keys are added per root test (nonfinite, norm_d). The equality check is in the scratch folder below (old150 vs smoke_ce).

### (2) Against the RUN lines and the earlier audit
- Tb_active.md L215–L220, verbatim and unchanged (the first two quoted; the others differ only in loss/pair/YSMOKE/YTB_FIRST/YTB_ANALYSE/YOUT):
  "RUN: tb_smoke_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh"
  "RUN: tb_smoke_mse | YLOSS=mse YTB_LRM=0.04 YTB_LRAUX=0.08 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/mse_s5_l0.04.json YTB_MF3MD5=5b33a7a6fe86bfc625749c03f6570ca6 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_mse YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh"
  tb_ce / tb_mse (YSMOKE = that loss's smoke dir) and tb_ce_k300 / tb_mse_k300 (YTB_FIRST, YTB_ANALYSE=300) as before. gate_check parse_cmd/entry_of: entry run_tb.sh for all six.
- Replay-first rule:
  - unchanged. The replay check (tb_split.py :288–309, 1e-6 absolute at steps 10 and 20) gates every later step: run_tb.sh:99 runs states only if RC = 0.
  - Seen in my run: on a CPU replay the check refuses (|Δ| 0.183 at k = 10, 0.0995 at k = 20). The wrapper skips the states and ends with exit 6, without TB OK.
  - For the plan: the wrapper's own exit is 6, not 3. "exit 3" exists only in the provenance line "tb_split.py replay exit 3 (REPLAY DOES NOT REPRODUCE …)" and in replay.log.
  - So "tb_smoke_ce alone first; stop on exit 3" must be read from that line (or from the missing PASSMARK "TB OK"), not from done.txt's exit code. Gate v6 halts the plan anyway, since TB OK is never printed.
- tb_smoke_ce alone first: unchanged (QUEUE line in Tb_active.md).
- Seeds: bootstrap 31091 and probe 31061 unchanged (tb_split.py :66–67), NBOOT 2000; D 31001, F 31002, A 31021.
- MF3 run jsons: CE ce_s5_l0.04.json 526f3cef…, MSE mse_s5_l0.04.json 5b33a7a6…, pinned by md5 in the RUN lines and checked at run_tb.sh:72 and tb_split.py:291–292. In my run the CE json matched its md5 (PINS OK).

### (3) FL30: run_tb.sh end to end on CPU (login05, CPU only, no GPU)
- Setup:
  - Scratch clone of the repo at b5bc753, bench tree e30e3bf9; the bench is identical at 12faefa.
  - Location: `/pscratch/sd/c/cainslie/hn_logs/held/masters/code/forks/tb_e2e_211447/home/Pushforward_hardness`, with HOME pointed there because run_tb.sh:15 and :25 use ~.
  - Fake SCRATCH `/pscratch/sd/c/cainslie/hn_logs/held/masters/code/forks/tb_e2e_211447/scratch` (swin_long24 linked read-only to the real one for muon.py, which is pinned; outputs under `/pscratch/sd/c/cainslie/hn_logs/held/masters/code/forks/tb_e2e_211447/scratch/hn_logs/bso_Tb/`, empty at start).
  - The real MF3 CE json, read only.
  - Launcher `/pscratch/sd/c/cainslie/hn_logs/held/masters/code/forks/tb_e2e_211447/launch.sh`: env -i with runq's fixed variables, the RUN-line words, CUDA_VISIBLE_DEVICES=, YDEV=cpu, OMP/MKL 4, and a lock owner line naming the wrapper's pid, as runq writes it.
  - Stubs, each committed in the clone only so the clean-tree check passes:
    - repro_ok.sh prints REPRO OK, because the real one needs this host's GPU check_repro log;
    - for the post-replay steps only, run_tb.sh:84 keeps YTB_SMOKE, because a CPU replay cannot meet the 1e-6 GPU replay check;
    - a1s1b_red.rho_of has a forced-NaN hook (YE2E_NAN_AT=n), for the non-finite tests only.
  - Not stubbed: runq ownership, clean tree, contract/MF3/muon pins, smoke chain, YDEV.
- A — gated, no runq owner: ABORT at L64, exit 3. Residue: YOUT/ and YOUT/provenance.txt (L23, L60 ran first). A retry of the same RUN line: "ABORT: … smoke_ce exists; use a new YOUT", exit 3.
- B — real path, repro stub only: replay ran in 95 s and exit 3 (REPLAY DOES NOT REPRODUCE on CPU). States skipped, the L122 summary printed a FileNotFoundError traceback for the missing s150/results.json (cosmetic), PROVENANCE UNCHANGED, exit 6, no TB OK. Correct stop.
- C — smoke with the replay check stubbed: replay exit 0, state 150 exit 0 (48 s), import subset check 0 (8 imports, md5s equal the bench's), NONFINITE 0, PROVENANCE UNCHANGED, TB OK, exit 0, about 2.5 min in all. Every write path's parent is created first: YOUT by L23; replay.log, s150.log and provenance.txt in YOUT; replay/ and s150/ created by tb_split.py itself, which refuses them if they exist (:195–196; a1s1b_red YOUT check). No step writes into a dir a later step needs empty: replay.log and s<k>.log sit beside replay/ and s<k>/, not inside them (bash expands the redirect with the outer YOUT).
- D — rerun on C's YOUT: exit 3 "exists", earlier output untouched.
- E — forced NaN ρ̂, via the extra-state path (YTB_FIRST = C's dir, ANALYSE 150):
  - (n = 1: ρ̂₃₂(d) NaN) LINE d not run, flag "rho_hat_32 not finite or not positive (nan)", s=1 inside estimate d: None, class unclassified, NONFINITE 2 → tb_split exit 8 (wrapper: "NON-FINITE: arithmetic fault…"), wrapper exit 6, no TB OK.
  - (n = 2: NaN at s_A·d) "LINE d … rho_hat_32 non-finite at s_A u after 0 rescales: unclassified (root test non-finite); not scored", NONFINITE 3 → exit 8 → wrapper exit 6, no TB OK.
  - In both, every other reading equals C's.
- F — full line tb_ce on CPU: SMOKE OK (chain check passes), then YDEV is forced to cuda (L82) and tb_split.py refuses "YDEV=cuda but yardstick_seq chose cpu". Replay exit 1, wrapper exit 6. This is a GPU-only step, expected on CPU.
- G — full line whose YSMOKE has no TB OK: ABORT at L77, exit 3. Residue: the new YOUT and its provenance.txt, so the same RUN line can no longer be retried.
- Exit codes seen: 3 refusal; 6 script failure, replay refusal, non-finite stop or wrong device; 0 TB OK. 5 (provenance changed) was not exercised.

### (4) Wrapper rules; wrap_common
- Refusal order fails, so adopting wrap_common is a must.
  - run_tb.sh creates YOUT (L23) and writes provenance (L53–L60) before every refusal except "exists" (L22): runq owner (L64), clean tree (L66), repro_ok (L67), contract/MF3/muon pins (L69–L73), smoke chain (L76–L78), first call (L94).
  - A refused attempt leaves YOUT/provenance.txt behind (tests A, G), and the same signed RUN line then aborts at L22 for good.
  - On the node, a stale check_repro log, a dirty tree or a plan-order slip (tb_ce queued before tb_smoke_ce has TB OK) would burn the signed YOUT. The RUN line could then be retried only by deleting a directory or by re-signing new RUN lines.
  - This is the checklist's "every refusal before any mkdir/provenance write" (Part G; D3 fix 2, D6 r46c, S5COMMON r13, P7i2 r14): a code defect, blocking.
- mkdir before write: passes (L23 creates YOUT, with parents, before every write).
- GATE-inert smoke switches: pass.
  - The only smoke switch is YN ≤ 64, a signed RUN-line word.
  - YTB_SMOKE and YSTATE are unset on every run (L84). No variable outside the RUN line reaches the run under runq's env -i, except YDEV, which L82 sets itself.
- Simplest fix: adopt wrap_common.sh, which ends this defect class by construction.
  - Order: wc_init Tb; wc_check_absent "$YOUT"; wc_check_runq; wc_check_clean; wc_check_repro; wc_check_contract; wc_check_pin for the MF3 json and muon.py; wc_check_grep for the smoke/first-call TB OK and the rate-pair line; then wc_begin "$YOUT/provenance.txt" "$YOUT"; and wc_end || exit 5.
  - That also gives a GATE-refused CPU smoke switch (Tb_WRAP_SMOKE=1: runq and repro stubbed by the library, so FL30 runs need no clone stubs for them).
- Two points to settle in that revision:
  - (a) wc_init requires YDEV, which the six signed RUN lines do not carry. Export YDEV=cuda before wc_init unless Tb_WRAP_SMOKE=1, as L82 does now, so the RUN lines and runs= 84c7aa7d stay unchanged.
  - (b) The exit-6 collision (WRAPCOMMON_code.md item 13, S-W1): wrap_common's 6 means "GPU busy, retry"; run_tb's 6 means "script failed". Move run_tb's to another code (e.g. 9), or record per task that Tb never calls wc_check_gpu_mem.
- Moving L23 and L53–L60 below L80 would also fix the order with a smaller diff. But it keeps a hand-rolled copy of the library, and the next wrapper rule would have to be ported again.
- Minor, should: L16–L18 `${VAR:?}` exit 1, not 3 (use wc_refuse); L109 combine has no timeout; L122 prints a traceback when a state's results.json is missing (guard it with -f).

### (5) Checklist (held/masters/code/RULINGS.md Parts F–H; owner rulings)
- FL29 (parent before write): pass.
- FL30 (wrapper end to end on CPU): done above.
- Refusal order: FAIL (item 4).
- Output rewriting: none. Nothing renames nan/inf/FAIL on stdout; non-finite values stop at exit 8 (test E).
- Data-source trace (CHARTER L435, flag then judge):
  - shares and interaction are scored on F (31002), disjoint from D (31001, root test, solves) and A (31021, line).
  - d comes from MF3's replayed run, which never sees F or A.
  - the restricted rays are solved on D and scored on F.
  - the line is fitted on A and scored on F.
  - No estimate is scored with a reading that also defines it: nothing to flag.
- R-H1/R-H1b on the changed lines:
  - ρ̂₃₂ stays "[truncation: finite K = 32, root-test estimate of R]";
  - a NaN root test is now "unclassified (E10 class (i))", never "inside" (BEST_STEP §8 L186; CHARTER L390);
  - a non-finite value still stops the run (exit 8), never rewritten.
- GPU: none used; all runs CPU on login05 (allowed for quick CPU jobs; CHARTER L432). Scratch outputs are in the folder above; the clone holds only stub commits; nothing in the repo or the real $SCRATCH/hn_logs/bso_Tb was written.

USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
QUOTE: bs_optimizer/bench/tb_split.py | rho_fix: NaN root test = unclassified (E10 (i)), never inside

## 2026-12-01 — delta review round 2 of the staged run_tb.sh code_r01 (wrap_common rewrite); review only, no sign (fork of the code expert for code_auditor:cam; brief from the code lean administrator, term 3)
RULES_AT: 66e622a HEAD: a38ec81 FRAME_DIFF: read
Frame diff 66e622a..a38ec81: CHARTER appendix only (PS11 key, administrators' commits, D1 unsigned diagnostic, GPU node need not be empty). Nothing in the code row; the last entry is consistent with the wrapper's 4096 MiB free-memory check (a shared GPU passes it). The bench at a38ec81 is the bench of the brief's HEAD 2661235 (tree 1470fd31e394cebb6c7b6635f7683443d9335a4d).

Scope (md5): staged $SCRATCH/hn_logs/held/Tb/code_r01/bench/run_tb.sh 27e78cf3d7531094bab21ee96d7a2d1f (MD5SUMS there verified); sources the installed bench/wrap_common.sh 7cf5f346565601234f443950799fcaeb (WRAPCOMMON v1, PASS, unchanged); installed now: run_tb.sh 4450e577c5efc795dc0cee10a7b193d5, tb_split.py d7d41ec6f3e7bfc9e35246b9f04fc2a8 (unchanged, not in this delta). Contract rev 2.2 8d32940bed856ac2b553a5ff10d6c772 (at HEAD). RUN lines unchanged: runs= 84c7aa7d94f48ca4d8fa45262253671e recomputed with the installed gate's run_lines/plan_lines/runs_md5; the code note's RUN lines equal the active note's (Tb_active.md L215–L220).

Result: PASS on the staged run_tb.sh 27e78cf3. Both round-1 musts are met (wrap_common adopted; every refusal before any write), the exit-code change is the one round 1 asked for, and the FL30 run below exercised every path. Sign at the install HEAD, after the active administrator installs it (only run_tb.sh's md5 and the bench tree change; contract and runs= unchanged).

### (1) Diff against the installed run_tb.sh 4450e577; every change traced
- Header L3–L19: describes the rewrite, the wrapper smoke and the exit codes (comments only).
- L22–L24: `export YDEV=cuda` unless Tb_WRAP_SMOKE=1, then source wrap_common.sh and `wc_init Tb` — round-1 must (adopt wrap_common) and round-1 point (a) (the six RUN lines carry no YDEV; the old L82 forced cuda). runq's env -i means no RUN line can carry Tb_WRAP_SMOKE.
- L25–L26, L36: `${VAR:?}` (exit 1) replaced by usage exits 2 — round-1 should.
- L27 `wc_refuse_on_gate Tb_WRAP_REPLAYCHECK` — am4 TRACE item (the replay-miss test switch is refused on a gated run).
- L29 YCONMD5 refusal via wc_refuse; L33–L40 REPRO_LOG, WC_FILES (wrap_common.sh added to the list), WC_INPUTS, WC_SCOPE — the library's provenance inputs, same files as before plus wrap_common.sh.
- L42–L62: old L22–L23, L53–L80 (YOUT mkdir and provenance written first, then runq, clean tree, repro, contract, pins, smoke chain) replaced by wc_check_absent, wc_check_runq, wc_check_clean, wc_check_repro, wc_check_contract, wc_check_pin ×2, the smoke chain and first-call chain by wc_check_grep (now anchored '^TB OK$'; the old greps were unanchored 'TB OK'), the first-call results.json check, and wc_check_gpu_mem 4096 — round-1 must (refusal order), am4 TRACE items (^TB OK$ greps, 4096 MiB check, first-call check moved before writes; it was at old L94 after the replay branch).
- L65–L77: wc_begin "$YOUT/provenance.txt" "$YOUT" is the first write; then the old provenance lines via wc_log; YTB_SMOKE=1 only in a wrapper smoke without Tb_WRAP_REPLAYCHECK — am4 TRACE (wrapper smoke).
- L83: replay exit 3 → WHY="INVESTIGATE: … stop the plan", RC=8 — round-1 point (b) and Tb_active.md L236 CARRY-TO-RUN-NOTE.
- L96, L98: state exit 8 labelled INVESTIGATE and carried as RC 8 — same carry.
- L102: combine under `timeout 5m` — round-1 should. L115–L117: results.json read guarded with -f — round-1 should.
- L120–L123: wc_end || exit 5; RC 8 → print WHY, exit 8; other failures exit 9 (was 6, which collided with wrap_common's GPU-busy 6 — round-1 point (b)); "TB WRAP SMOKE OK" in a wrapper smoke, "TB OK" otherwise — am4 TRACE.
- Nothing else changed: the replay, state and combine commands, STATES_CAP, ANALYSE, the import subset check and the summary lines are the installed ones.

### (2) Round-1 musts
- Refusals before any write: met. Every refusal (usage 2; YDEV and smoke-switch misuse in wc_init 3; Tb_WRAP_REPLAYCHECK under GATE 3; YCONMD5 3; exists 3; runq 3; clean tree 3; repro 3; contract 3; MF3 and muon.py pins 3; YSMOKE missing or without ^TB OK$ or wrong rate pair 3; first call without ^TB OK$ or replay/results.json 3; GPU free memory 6) runs before wc_begin (L65); wc_begin creates YOUT and the provenance file only after them. Tested below (T01–T11): no residue in any case.
- A refused attempt leaves the signed RUN line runnable: met. Eleven refusals on one YOUT, then the run on that same YOUT ended TB WRAP SMOKE OK (S1).
- Exit codes: replay miss 8 with an INVESTIGATE line (S2); non-finite ρ̂ at a state 8 with an INVESTIGATE line (S3); script failure 9 (S4); exists 3 (T12); GPU busy 6 (T10); 5 is wc_end's (audited in WRAPCOMMON, not re-exercised). tb_split.py's replay never returns 8 (its exits are 0, 3 and sys.exit-string 1), so RC 8 always carries a WHY line.

### (3) RUN lines and CARRY-TO-RUN-NOTE items
- Tb_active.md L215: "RUN: tb_smoke_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YN=64 YOUT=$SCRATCH/hn_logs/bso_Tb/smoke_ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh"; L217: "RUN: tb_ce | YLOSS=ce YTB_LRM=0.04 YTB_LRAUX=0.16 YTB_MF3=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/ce_s5_l0.04.json YTB_MF3MD5=526f3cef493c1c773bc860d5bfb0eab3 YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce YOUT=$SCRATCH/hn_logs/bso_Tb/ce YCONMD5=8d32940bed856ac2b553a5ff10d6c772 ./run_tb.sh"; L219: "RUN: tb_ce_k300 | … YSMOKE=$SCRATCH/hn_logs/bso_Tb/smoke_ce YTB_FIRST=$SCRATCH/hn_logs/bso_Tb/ce YTB_ANALYSE=300 YOUT=$SCRATCH/hn_logs/bso_Tb/ce_k300 …"; the MSE lines differ only in loss, pair and paths. Entry run_tb.sh for all six (gate parse_cmd/entry_of). Each line sets every variable L25 requires; smokes have YN=64 (SMOKE=1, state 150 only, no combine); full lines have YSMOKE (L52–L54); k300 lines have YSMOKE, YTB_FIRST and YTB_ANALYSE (L36, L57–L59). No line carries YDEV; L22 sets cuda. No line carries a smoke switch, and runq's env -i passes nothing else.
- Tb_WRAP_SMOKE / YTB_SMOKE: Tb_WRAP_SMOKE=1 is honoured only with GATE unset (wc_init L39; under GATE it is refused, T03: exit 3 at "YDEV must be set", since L22 then leaves YDEV unset — still a refusal before any write). YTB_SMOKE is unset on every run (L72) and set only in a wrapper smoke (L76). Wrapper smoke ends "TB WRAP SMOKE OK", which the '^TB OK$' greps never match (checked: S1's provenance has 0 lines matching '^TB OK$').
- Tb_WRAP_REPLAYCHECK refusal: wc_refuse_on_gate (L27), T04 exit 3; in a wrapper smoke it keeps the real 1e-6 replay check (S2).
- 4096 MiB GPU check: wc_check_gpu_mem 4096 (L62), before writes, exit 6, skipped on CPU; T10 (unreadable GPU index) exit 6, no residue.
- ^TB OK$ greps: L53 (smoke), L58 (first call) via wc_check_grep (grep -Eq); T08, T09, T09b exit 3. The rate-pair grep (L54) is the installed one, matched against the line L68 writes.
- Replay-miss stop marker (Tb_active.md L236): wrapper exit 8 and the line "INVESTIGATE: tb_split.py replay exit 3 (REPLAY DOES NOT REPRODUCE MF3 at steps 10/20 to 1e-6, or a gating flag): stop the plan; wrapper exit 8" — seen verbatim in S2, no TB OK.
- P6 WHY-OPEN carry (L233): s_line(d_a) is logged by the unchanged tb_split.py; the wrapper's LINE grep (L97) still copies it to the provenance.
- wrap_common in Tb's USES: yes (walk below).

### (4) FL30: the staged wrapper end to end on CPU (login05, CPU only, no GPU used, no Slurm)
- Setup: `git clone --shared` of the repo at a46c90c (bench tree = HEAD's 1470fd31) into $SCRATCH/hn_logs/held/admins/code/forks/tb_r2_124143/repo; the staged run_tb.sh 27e78cf3 committed over bench/run_tb.sh; launcher launch.sh there runs `env -i` with runq's fixed variables plus the RUN-line words (gated modes: GATE=Tb, CUDA_VISIBLE_DEVICES=9 so no GPU can be touched, a fake lock dir whose owner line names the wrapper's pid as runq writes it; smoke mode: Tb_WRAP_SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES= OMP/MKL 4). Real MF3 CE json and muon.py read only; outputs only under that folder.
- Stubs (clone-only commits): repro_ok.sh prints REPRO OK (GPU-only: it needs a check_repro log of this host's GPU newer than the clone's commit); a1s1b_red.py forced-NaN ρ̂ hook YE2E_NAN_AT (S3 only). Not stubbed: usage, wc_init, runq ownership, clean tree, contract and pins, smoke and first-call chains, GPU-memory check, tb_split.py itself.
- Refusals, all on the same YOUT out/smoke_ce, each exit as listed and YOUT absent afterwards: T01 missing YCONMD5 → 2; T02 YLOSS=xx → 2; T03 Tb_WRAP_SMOKE=1 under GATE → 3; T04 Tb_WRAP_REPLAYCHECK=1 under GATE → 3; T05 wrong YCONMD5 → 3; T06 and T06b (retry) no runq owner → 3; T07 wrong MF3 md5 → 3; T08 full line, YSMOKE without TB OK → 3; T09b k300 line, first call without TB OK → 3; T11 dirty bench file → 3; T10 GPU free memory unreadable → 6.
- S1, wrapper smoke on that same YOUT: replay exit 0, state 150 exit 0, import subset check 0, NONFINITE 0, PROVENANCE UNCHANGED, "TB WRAP SMOKE OK", exit 0 (~3 min). Provenance: START block, the "== CHECKS (run before any write)" block with the buffered check lines, wrap_common md5 7cf5f346.
- T12, rerun on S1's YOUT: "exists (never overwritten)", exit 3; S1's files byte-identical before and after.
- S2, wrapper smoke with Tb_WRAP_REPLAYCHECK=1 (real replay check on CPU): replay exit 3 → INVESTIGATE line, states skipped, PROVENANCE UNCHANGED, exit 8, no TB OK.
- S3, wrapper smoke with YE2E_NAN_AT=1 (ρ̂₃₂ of d forced NaN): state 150 exit 8 "(INVESTIGATE: NON-FINITE value …)", NONFINITE 2, flag "rho_hat_32 not finite or not positive (nan): line not run", class (i) "left R or unclassified", wrapper exit 8 with "INVESTIGATE: non-finite value at state 150", no TB OK.
- S4, script failure (lr_M 0.05, no MF3 arm matches; tb_split.py replay ABORT exit 1): states skipped, exit 9, no TB OK.
- Write paths: YOUT and provenance by wc_begin (mkdir -p of YOUT and the provenance parent) before the first write; replay.log, s<k>.log and combine.log in YOUT; replay/ and s<k>/ created by tb_split.py, which refuses them if they exist; no step writes into a directory a later step needs empty (logs sit beside replay/ and s<k>/).
- Processes: all ended; no kill was needed. Outputs left in the fork folder for inspection; nothing in the repo or in $SCRATCH/hn_logs/bso_Tb was written.

### (5) Checklist (RULINGS Parts F–G; owner rulings)
- FL29 parent before write: pass. FL30 end to end: done above. Refusal order: pass (was the round-1 FAIL). Exists abort on rerun: pass (T12).
- Output rewriting: none. No nan/inf/FAIL is renamed; non-finite values stop with exit 8 and an INVESTIGATE line.
- Data-source trace (CHARTER L435): unchanged from round 1 (shares and interaction on F 31002; root test and solves on D 31001; line fit on A 31021; d from MF3's replay): nothing self-dependent; tb_split.py is not in this delta.
- R-H1/R-H1b: no estimator code changed; ρ̂₃₂ stays a labelled root-test estimate; a NaN root test stays "unclassified", never "inside".
- Should (non-blocking, WORDING-level): (s1) L90 `md5sum < $RD/results.json` prints a bash "No such file" line when the replay wrote no results.json (S4); guard it with -f as L115 does. (s2) T03's refusal message is wc_init's "YDEV must be set" rather than the smoke-switch message; still exit 3 before any write. (s3) The L116 summary prints tb_split's FLAGS lists; a legitimate "(inf)" ρ̂ flag in a full run would trip gate v6's stop scan and halt the plan (a conservative halt, never a hidden value), as with the installed wrapper.

- Walk after install (gate rev7 used_files from run_tb.sh with the staged text over HEAD's bench, plus RUN-line words; 30 files): a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py wrap_common.sh yardstick_seq.py. Against the round-1 set: wrap_common.sh added, run_a1late.sh dropped (it was named only in the old header comment). The column-0 USES line goes with the sign at the install HEAD.
QUOTE: bs_optimizer/bench/wrap_common.sh | # before wc_begin: stdout only, nothing written
Verdict on the staged run_tb.sh code_r01 (27e78cf3, with wrap_common.sh 7cf5f346): PASS. Sign at the install HEAD after the active administrator installs it.
CODE: PASS

## 2026-12-01 — CODE sign at the install HEAD (run_tb.sh code_r01 installed at 6bba9fc); bench tree 0983efa2 (fork of the code expert for code_auditor:cam; brief from the code lean administrator, term 3)
RULES_AT: 66e622a HEAD: f190006 FRAME_DIFF: read
Frame diff 66e622a..f190006 (CHARTER, SWARM_SETUP): CHARTER appendix 2026-12-01 only (GPU node need not be empty, PS11 key, administrators commit their own notes, D1 unsigned diagnostic). Nothing in the code row. Dispatch rule (code lean administrator): no open review of a file in Tb's USES runs alongside this sign; the staged bso.py change named in the brief is not installed (bso.py at HEAD 6e264a04, unchanged by 6bba9fc).

(1) Install check.
- Installed bench/run_tb.sh md5 27e78cf3d7531094bab21ee96d7a2d1f, git mode 100755 (blob c70fd99a): byte-identical to the staged code_r01 file passed in round 2 above.
- Commit 6bba9fc changes one file, bs_optimizer/bench/run_tb.sh (git show --stat). git log a38ec81..f190006 -- bs_optimizer/bench lists only 6bba9fc, and git diff --stat a38ec81..f190006 -- bs_optimizer/bench shows only run_tb.sh. So the bench is the round-2 review's tree 1470fd31 with run_tb.sh replaced; HEAD:bs_optimizer/bench = 0983efa239feca045e5700d91b8cdfc4d882f5aa. The working bench equals HEAD (git diff --quiet HEAD -- bs_optimizer/bench).
- wrap_common.sh 7cf5f346565601234f443950799fcaeb and tb_split.py d7d41ec6f3e7bfc9e35246b9f04fc2a8 are unchanged.

(2) USES walk at HEAD. I ran the installed rev7 gate's own functions (bench_names, run_lines, parse_cmd, strip_env, entry_of, used_files, plus the RUN-line word scan, machinery excluded) over Tb_active.md's six RUN lines. Result: 30 files, identical to the 30-file post-install walk in round 2 above. Contract rev 2.2 8d32940bed856ac2b553a5ff10d6c772 is unchanged. runs_md5 over the active note's RUN and PLAN lines = 84c7aa7d94f48ca4d8fa45262253671e, unchanged. The code note's RUN lines (L101–L106) still equal the active note's (L215–L220); they are not repeated here.

(3) TF32 / pool (TF32POOL_code.md, 129d33c). Tb's two RUN paths are unaffected.
- Replay path (tb_smoke_*, tb_*): run_tb.sh L81 runs `tb_split.py replay` in its own process. tb_split.py L358–L359 dispatches replay() and exits before the analysis imports (L362). In replay(), nothing sets the flag. L236 reads `torch.backends.cuda.matmul.allow_tf32` and logs it as "TF32 %s (torch default, as bso.py)" (L237); the json records it (L251 matmul_allow_tf32). Then L241 `pool = bso.make_pool(K)` (bso.py L64–L67) and L242 bso.run_muon at the image default, TF32 on. This is the same setting as the saved P6/MF3 runs (sweepM.sh through bso.run_muon; TF32POOL §2; pool md5 718b0b1b at TF32 on, from the D1 diagnostic). The replay check against MF3 (L287ff, held-out at steps 10 and 20 to 1e-6, REPLAY_TOL L69) compares runs made at the same flag. A mismatch is wrapper exit 8 with an INVESTIGATE line (run_tb.sh L83).
- Analysis path (state and k300 lines): run_tb.sh L95 runs tb_split.py in a separate process. main() sets TF32 off at L524 after the replay has finished. The analysis builds no pool: it reads the replay's own captured states (L537–L561), and it draws only the sets D 31001, F 31002 and A 31021 at TF32 off (L580–L583), as the contract and KG2 state (run_tb.sh L68 logs "replay TF32 at the image default ... sets ... drawn TF32 off"). The imported a1s1b_red.py sets the flag only inside its main() (L462–L464, run only under `__main__`, L522), so the import does not change it.
- So no make_pool runs under a flag different from its reference, and no overlap check hashes a pool. TF32POOL M2's later helper may still be adopted here for an explicit assert (tb_split.py replay is on its list); it is not needed for this sign.
- bso.py is in Tb's USES (the walk above; WC_FILES in run_tb.sh L38 also pins it in the provenance). An installed bso.py change for TF32POOL M1/M2 moves the md5 of a USES file. The gate then refuses this sign ("USES files changed since the code audit") and a re-sign is expected after that install, as with the other tasks that use bso.py.

(4) Checklist (RULINGS Parts F–G): FL29/FL30, refusal order, exists-abort and output rewriting were all exercised in round 2 on these exact bytes (T01–T12, S1–S4), and the install changes nothing else. The data-source trace is unchanged (nothing self-dependent). R-H1/R-H1b are unchanged: ρ̂₃₂ is a labelled root-test estimate, and a NaN root test is "unclassified", never "inside". GPU: none used.

Verdict: PASS on the installed code at bench tree 0983efa2, contract 8d32940b, runs= 84c7aa7d. Sign below.
BENCH_TREE: 0983efa239feca045e5700d91b8cdfc4d882f5aa
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py wrap_common.sh yardstick_seq.py
CODE: PASS
SIGN gate=Tb role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8d32940bed856ac2b553a5ff10d6c772 bench_tree=0983efa239feca045e5700d91b8cdfc4d882f5aa runs=84c7aa7d94f48ca4d8fa45262253671e uses=f7eea338e86444f66837d3c0acee94c9 items=R-H1,R-H1b,R-H6,R-H10,R-H13,R-H0p
QUOTE: bs_optimizer/bench/run_tb.sh | wc_check_pin "$MUONPY" 94073fa1508c12445c0ffe369281d84b "muon.py (the pinned published file)"
QUOTE: bs_optimizer/bench/tb_split.py | torch.backends.cuda.matmul.allow_tf32 = False                # a1s3_split.py:234 (analysis and draws TF32 off)

## Re-sign at bench tree a5021b3c: bso.py changed by D1's install 1d382e4 (fork of the code expert, job 20261214-012446_Tb_followup_b7ad)

Checked `git diff 0983efa2 HEAD:bs_optimizer/bench`. Of the USES files only bso.py changed (the others changed are not in USES: check_summaries.py d1_scale.py d4_onestep.py gate_check.py run_d1.sh run_d4.sh smoke_d4.sh).
The bso.py change is TF32POOL round 1: new helpers pool_md5, tf32_flags, tf32_set, PoolMD5Mismatch, make_pool_at (none called by tb_split.py or the other Tb files); run_muon adds pool_md5 and tf32_flags to its saved-state meta; main() prints and stores them.
tb_split.py calls bso.make_pool and bso.run_muon: make_pool is unchanged, and the two added meta fields only read the pool tensor and the backend flags (no random draw, no flag set, no weight touched). The replayed Muon steps are the audited ones. CPU import of bso, rootR, oh1 on the login node passed; no training or GPU run.
CODE verdict: PASS. This signs the code only; the theory and knowledge notes of this task quote files no longer at HEAD (theory/ESTIMATORS.md, knowledge/muon/FACTS.md, knowledge/soap/FACTS.md), which still refuses the runs.

BENCH_TREE: a5021b3cf84dd4b74aa27a361efdecc190319507
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py wrap_common.sh yardstick_seq.py
SIGN gate=Tb role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8d32940bed856ac2b553a5ff10d6c772 bench_tree=a5021b3cf84dd4b74aa27a361efdecc190319507 runs=84c7aa7d94f48ca4d8fa45262253671e uses=f7eea338e86444f66837d3c0acee94c9 items=R-H1,R-H1b,R-H6,R-H10,R-H13,R-H0p
QUOTE: bs_optimizer/bench/bso.py | """M1: md5 of pool[0] (the input tokens), exactly as gpu_replay_test.py L33.

## gate_check rev7 review (fork of the code expert, job 20261214-014051_Tb_followup_07a0)

Reviewed: commit c2df04f (branch swarm-cost-fix), bench/gate_check.py only; diff $SCRATCH/hn_logs/held/review/gate_check_rev7.diff, md5 60940e9a. Its parent's gate_check.py equals the working branch's, so it installs cleanly.

Method: old and new gate run in a clone of the repo at 36ad9d9 on Tb's notes and on variants of their QUOTE lines (login node, CPU). Harness, logs: $SCRATCH/hn_logs/held/review/rev7_e2e_1659957/ (h/e2e.py, e2e.log; h/fix.py, fix.log).

On Tb's committed notes, task mode: old refuses with the three removed-file quotes (theory/ESTIMATORS.md, knowledge/muon/FACTS.md, knowledge/soap/FACTS.md); new passes. Run mode on the six RUN labels (tb_smoke_ce, tb_smoke_mse, tb_ce, tb_mse, tb_ce_k300, tb_mse_k300): old refuses all, new passes all.

As the stated rule asks:
- Removed quote, then a counted quote: warns. Only counted quote before the removed one: refuses. Counted, removed, counted: warns. Two removed with one counted between them: the second refuses.
- A later quote that is not found, or is outside the role's set, does not excuse; a removed quote alone refuses twice (file, and no counted quote).
- rev6 (c): only the latest quote of each file is placed, so a removed file quoted again after the last counted quote refuses; a good file re-quoted after the removed one counts as later.
- Active role: a removed bench quote before the contract quote warns, after it refuses. A quote of another contract revision's path is outside the set and ignored, as before. An uncommitted current contract is refused earlier in check().
- Unnormalised paths still refuse. gate_check.py is machinery, not in Tb's USES, so the install does not stale the CODE signature.

Defect: the new branch keys on head_read's "is not committed at HEAD", which also covers a file that was NEVER committed (a mistyped path, or a draft still only in the working tree). Test K11 (never-committed path, then a counted quote): old refuses, new passes with the warning "no longer committed". The rule under review excuses only a file that is no longer committed and says it otherwise still refuses; this loosens the gate beyond it and the warning states something false.

Fix (one line, tested as h/gc_fix.py): replace
    if "not committed at HEAD" in e:
with
    if "not committed at HEAD" in e and git("--literal-pathspecs", "rev-list", "-1", "HEAD", "--", qf)[1].strip():
With it K11 refuses, a failing git call refuses, Tb passes in task mode and on all six RUN labels, and the other knowledge, theory and order cases are unchanged (the synthetic active case with an invented bench path now refuses, correctly).

Noted, not blocking (the stated rule allows it): the later counted quote need not be a re-check of the same claim, nor written after the file was removed. The older comment above the loop ("or the file is not committed ... refused") should say that a removed file is the exception.

GATE-REV7: FAIL a quote of a never-committed file is also excused by a later counted quote (test K11); apply the one-line history check above and send the new commit for a delta review

The two relabel requests: theory's L208 and knowledge's L44 and L45 are not relabelled (they are those roles' notes, and the coordinator chose the gate change instead). They clear when the fixed gate change is installed; until then the gate still refuses the tb_* runs.

FOLLOW-UP: 20261214-013742_Tb_followup_e644 -> answered: bs_optimizer/active/gates/notes/Tb_code.md
FOLLOW-UP: 20261214-013841_Tb_followup_3cd3 -> answered: bs_optimizer/active/gates/notes/Tb_code.md

## gate_check rev7 delta review (fork of the code expert, job 20261214-015617_Tb_followup_7730)

Reviewed: commit 792d797 (branch swarm-cost-fix), bench/gate_check.py only; diff $SCRATCH/hn_logs/held/review/gate_check_rev7b.diff, md5 78fb52a5. Its changed lines are the same as `git diff HEAD 792d797` on that file (HEAD 6c28d53), and `git apply --check` passes there. Against the tested h/gc_fix.py only two comments differ. The comment above the loop now states the rev7 exception.

Method: installed and 792d797 gates run in new clones under $SCRATCH/hn_logs/held/review/rev7b_e2e_1774986/ (login node, CPU): h/e2e.py at 36ad9d9 (Tb's notes, K1-K13, A1-A3, T1), and task mode plus the RUN labels of Tb_active.md at 36ad9d9 and at 68a2d80.

- K11 (never-committed path, then a counted quote) now refuses. This was the defect.
- Removed-file cases are as before: K1, K3, K4, K10 and T1 pass with the warning; K2, K5, K6, K9 refuse. K7, K8, K12, K13 refuse. A1 and A2 (invented bench path) refuse; A3 (outside the role's set) passes as under the installed gate's rule.
- A failing `git rev-list` prints nothing, so the branch is not taken and the quote refuses (by reading the code; not run).
- Tb, task mode and all six RUN labels (tb_smoke_ce, tb_smoke_mse, tb_ce, tb_mse, tb_ce_k300, tb_mse_k300), at both commits: installed gate refuses, 792d797 passes.
- gate_check.py is not in Tb's USES, so the install does not stale the CODE signature.

GATE-REV7: PASS
