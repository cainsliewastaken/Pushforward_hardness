# S5COMMON — code auditor note (code_auditor:cam)

## 2026-11-30 — code audit of the staged S5COMMON rev 1.2 code (fork of cam; COORD term 2 brief)
RULES_AT: 1919c28 HEAD: 7051154 FRAME_DIFF: read
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision

Frame diff read (CHARTER appendix and SWARM_SETUP §0c additions since 1919c28: "R is not the focus", "Structural vs wording vs code", "Approval before the node", "Where code runs", "Mechanical lines by script", "Do not optimize for one problem"); nothing in it changes an item below.

**Scope.** Contract bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md, md5 5dc5493c44e83fa2b9ba741dd553c219 (= S5COMMON_active.md CONTRACT L74; CONSOLIDATED ALL_FOUR_PASS by am4, closed CARRIED L87). Staged at $SCRATCH/hn_logs/held/S5COMMON/code_r12/: bench_s5c_readout.py c69bf0b423cb17c1004663de0e62d21f (installs as bench/s5c_readout.py), run_s5c.sh 05ee5b15bfb4b892c3221a276e0bc4f0 (mode 755), README.md de51e49f3b8625339f8750bbe2aac0ab; MD5SUMS verified by me (all three match). CPU smoke held/S5COMMON/smoke_cpu_r12/smoke.log (md5 69abf828…): exit 0, "S5C SMOKE OK", no INVESTIGATE/OVERLAP; cut sizes (1 batch, 64 F, 4 Σ̂ readings), mechanics only, no value read. Installed bench tree 564d49f0 (gate v6 rev4).

### A1 — the replay path (contract L25 "replayed by D4's path"; RUN PLAN L76 markers "REPLAY OK k=10,20", "STATE SAVED k=… md5=…")
- s5c_readout.py L384–386 calls d6_onestep.replay unchanged. Compared line by line with d4_onestep.cmd_replay/run_loop (d4 L280–438): the same training loop (bso.make_pool(600), ys.init(5), published SOAP betas (0.9, 0.95), wd 0, precondition_frequency 10, lr 0.025·(1 − (c−1)/600), loss on rows (c−1)B..cB), the same state semantics (θ_k after k calls, SOAP's state after call k). D6 runs SOAP as ShadowSOAP (d6 L107–118: SOAP's update unchanged; at a refresh only the shadow's lam_sh is re-ordered as exp_avg_sq) and saves what D6-a/b need (d_{k−1}, lam_sh, the shadow gains), which D4's replay does not save (it keeps θ_{k+1}, not θ_{k−1}). The contract's own RUN PLAN markers are D6's. So the OBJECT is the same; the contract's "D4's path" is wording.
- The VERIFICATION is not the same: D4's replay checks F1c's logged held-out at every state k ∈ {150, 300, 500, 550} (exact equality, d4 L381–388), pins θ and d_SOAP at 150/500 bitwise on cuda (d4 L389–405), the held-out at 500 (d4 L406–411) and a hook-identity rerun. D6's replay checks F1c's held-out only at calls 10 and 20 (rel ≤ 1e-6, d6 replay) and θ at 150/500 against F20's files (rel ≤ 1e-6, d6 save_state + check_ref). States 300 and 550 are therefore not checked against anything. → fix 2 (cheap): check ys.held(θ_k) against F1c's logged held-out at every k before the readout uses the states.

### A2 — the D3 candidate, inline from D3 rev 3.6 (93809a46…) and staged D3 code (held/D3/code_r33/bench_d3_scale.py, the latest; code_r31 is older)
- Matches D3: u = d_S, SOAP's own step on the batch (s5c L322–325); m = PB(0.9·exp_avg + 0.1·rot(g_B))/(1 − 0.9^t), t = SOAP's step count + 1 including the reading (s5c L311–313, L328 = D3 code_r33 L11, L573); η*_B = −m·u/(uᵀG_B u) on the step's own batch (s5c L329–331 = D3 L14); ρ̂₃₂ on the step's own batch, unit direction, rescaled (s5c L334 via d4.rho32_on; D3 L24, L579; with one chunk of 32 rows d4.rho32_on's max-scaled chunk combine reduces to rootR's per-order norms on the batch, the same estimator).
- **Diverges on the cap factor:** D3 rev 3.6 L28 ("Every η and the s_A grid capped at it", it = ρ̂₃₂(u)) and D3's code (code_r33 L128 `RCAP = 1.0  # cap = rho32 itself (rev 3.6 L9; tm4 round 3); the repro keeps F20's 0.999`) cap at ρ̂₃₂ itself, labelled "cap-set (at ρ̂₃₂)". s5c caps D3 at 0.999·ρ̂₃₂ (L338 `min(e3s, RCAP * r3)`, RCAP = 0.999 at L78) and labels "cap-set (at 0.999·rho^_32 …)" (L96). S5COMMON L41: "The cap of each capped candidate, as its signed contract states". → fix 1.
- η*_B ≤ 0 → INVESTIGATE (s5c L332) is a code check only: with u = −s·PB(ea′/den) and m = PB(ea′)/bc1, m·u = −(s/bc1)·Σ ea′²/den < 0 (PB orthogonal), so η*_B > 0 exactly whenever uᵀG_B u > 0.
- When D3's code is installed, the inline D3 candidate is swapped for an import or shown equal on one state (my delta audit), including ρ̂₃₂ via d4.rho32_on vs D3's own measure path.

### A3 — G̃ for D6-b (contract L37 "m̂_{k−1} + G̃d_{k−1} (λ state before batch k)")
- lam_sh is the replay shadow's diagonal Gauss–Newton state in SOAP's basis: per call, the two half-batches' sampled-output gradients projected and squared (d6 lam_reading L127–134, oh1.py L478–488, pi1-averaged), updated after that call's transport and saved at state k after call k's reading, i.e. before the scored step's batch (call k+1) — as the contract says. At a basis refresh (all four states are multiples of 10) lam_sh is re-ordered with exp_avg_sq (d6 L107–118, labelled "[truncation: permuted, not rotated]"), so lam_sh, exp_avg and Q are in the same basis when s5c uses them. G̃d = lam ⊙ P(d) (d6.transport L121–124, "[truncation: order 1 in τ; GN; diagonal in SOAP's basis]"): D6's audited, labelled stand-in (D6_code.md; tm5's R-H1b on D6). PASS. This differs from D6's own onestep cells (fresh readings 62000–62003), as contract L37 intends.

### A4 — Σ̂ from 56 unscored readings (contract L31 "D4's Σ̂ on batches 41008–41063 (55 dof)")
- s5c L260–274: readings on the 56 batches 41008–41063 only; the 8 scored batches never enter Σ̂, so no leave-one-out is needed and Σ̂ is independent of the scored readings (D4 used LOO because there Σ̂ and the scored arms shared its 64 batches). trΣ̂ and QS use divisor NS − 1 = 55; the log prints "56 unscored readings (55 dof)" (L293–296). c*'s direction is the batch-mean A2 step over the same 56 with their g*_I (L278), so c* does not depend on the scored batches (contract L31). PASS. Wording: README calls Σ̂ "E1-type"; label it "across-batch estimate, 55 dof" (tm5's D4 wording).

### A5 — the thresholds
- Pair rule: TCRIT = 2.64 (s5c L94), |t| = |mean|/SE > 2.64 → settled, else "unresolved" (L488–490); contract L11 "|mean| > 2.64 SE … |t₇| > 2.64 for FWER 0.10". Checked: P(|t₇| > 2.64) = 0.03342, × 3 = 0.1003, so the family rate is 0.10 to rounding (the exact two-sided Bonferroni quantile is ≈ 2.6407); wording only.
- "2 SE + 1e-4 floor" is d4.e12_resolve (E12 (d) resolvability: mean ≥ 2 SE and ≥ FLOOR = 1e-4 nat, d4_onestep FLOOR from knowledge KG1), printed per state and candidate only (s5c L460–465; contract L51 "E12 (d) resolvability is printed"). No pair or decision reads it, so the disclosed floor does not change the decision (R-H6: PASS).
- The SE is E12 (b)'s two-term crossed SE (d4.e12_crossed, D4-audited; tm5: exact identity, conservative by σ_e²/(BF)), on the per-unit cross-state mean U as L11 says (s5c L486–487). PASS.

### A6 — d4.NB
- s5c L270 sets `d4.NB = NS` (56) before d4.per_tensor_grams, which reads the module global NB for its Gram shapes (d4 L551–579). In the functions s5c calls (per_tensor_grams, minres, solve_gain, uGu_on, rho32_on, e12_crossed, e12_resolve, tf32_off, flat/unflat), only per_tensor_grams reads NB, and with 56 readings it is consistent; nothing else in the process reads d4's NB afterwards. Importing d4_onestep runs its module checks (YDEV, CE, contract constants unless YD4SMOKE); none are overridden in a gated run (run_s5c.sh L74 unsets YD4SMOKE; runq's env -i). PASS, with should S1. Because s5c uses d4_onestep's and d6_onestep's code and globals, both are in USES: any change to either forces an S5COMMON re-sign.

### Other R-H1 items (each estimator against its contract line)
- ΔL_F per sequence = L_s(θ) − L_s(θ + d), mean CE over T, float64 (s5c L157–179): the measured object (L49). Δ₁ = −(x_s·d + ½dᵀG_s d) from one jvp: a_s = mean_t (p − onehot)·dz is x_s·d exactly; b_s = mean_t dzᵀ(diag p − ppᵀ)dz is the CE Gauss–Newton dᵀG_s d (L50; labelled "[truncation: order 1, kernel at θ]").
- U_ij(b, s) = C_j ΔL(d_i) − C_i ΔL(d_j), averaged over the 4 states per unit, positive = i ahead per flop (L486, L490) = L11, L51. Deciding family P1 (D3, D6-a), P2 (D3, D6-b), P3 (D6-a, D6-b) (L93) = L8; others printed "record only"; S pairs labelled yardstick (L499) = L9.
- C_i (L89) = contract L52–57 exactly (S 4.14, D3 113.4, D6-a 82.1, D6-b 84.6, D4-A1 7.14, D4-A3 12.1 tagged provisional): fixed before the run as L52 requires; the code's row counts (CNT) are printed, not converted to F.
- S: SOAP's own step with this batch (exp_avg, exp_avg_sq updated with the reading, bias-corrected step size, current Q; published SOAP refreshes Q only after the parameter update), uncapped (L44).
- D4-A1 at c, D4-A3 at c* with the coupled per-tensor gain (as D4 rev 2.2; tm5: coupled is D4's contract form): d = −s·G̃⁺((1 − g)m⁻ + g x̂_b) per tensor (s5c L341–346); oracle, not ranked (L36, L7). c* = min(η*_D, 0.999·ρ̂₃₂ on 256 rows of D) is D4's own c* (D4 GUARD 0.999), labelled "c* cap-set …".
- D6-a/b: prior m̂ = exp_avg/(1 − β₁^{state["step"]}) (s5c L348; the code-audit item "D6's m̂ exponent uses state["step"]" holds), w = 1 − g, O4 scale η* = −a₁/uᵀG_B u, cap 0.999·ρ̂₂₄ via oh1.root_R on the unit direction, rescaled (s5c L347–379) = D6 rev 4.6's step rule; every D6 row and P1–P3 carry D6LAB (L95, = L38); bias_lw printed at k = 150 (L472–474, L409–417; read from the OH1 v4 CE summary with its md5, a record).
- Caps and R (E10, owner rulings): every cap is a labelled estimate on the unit direction; ρ̂ NaN or ≤ 0 → INVESTIGATE exit 2 (L285–286, L336–337, L374–375); +∞ → "noedge", uncapped, never "inside R" (L338, L376); a non-finite ΔL_F or Δ₁ → INVESTIGATE with the step's meta, classified "left R or unclassified" (L446–448). The 0.999 guard is printed in every cap-set label (CAPLAB L96–99); no result is read from the factor. r_lin is not computed (L45). No 256-pool ρ̂ for cap-set labels (L47); see W2 for c*.
- Disjointness (L29–32): F, D, the scored batches, the Σ̂ batches, the training pool rows used by the replay, the held-out set and the shadow's xsep draws (regenerated from generator 7070 + SEED, one draw per logged reading; the per-state counts sum to the total draws) are compared by input-token hashes; any overlap prints OVERLAP and exits 3 (s5c L198–229).
- Labels (L3, L38–40, L47): LABEL L101–107 prints 1 seed, CE only, single problem, preliminary, one step not training, the D6 condition, the cap-order caveat and the dropped 256-pool check.

### run_s5c.sh (new code; audited in full against run_d6.sh, which passed)
Built on the installed machinery: runq lock-owner check (L55–58), clean scoped tree (bench + pinned contract) at start (L59) and START/END provenance compared with PROVENANCE UNCHANGED/CHANGED (L30–39, L84–86), repro_ok.sh on REPRO_LOG (L60), contract committed, equal to HEAD and md5 5dc5493c (L62–64), soap.py pinned d90c23e2 (L65), every used bench file md5 logged (L27, plus the machinery) and the inputs (soap.py, OH1 summary, the repro log), refuses a non-empty OUT (L19), YLOSS=ce only (L17), smoke switches unset (L74), 30-minute timeout per step (L76, L80; contract 10–15 min), exit codes propagated (RC → exit 6; provenance → exit 5). Step chain: readout refuses a replay directory whose provenance does not end with "S5C REPLAY OK" written by the same s5c_readout.py and d6_onestep.py (L67–72); "S5C REPLAY OK" is printed only after exit 0 and PROVENANCE UNCHANGED (L86–88), so a replay that printed a marker and then failed never passes. No pkill; no PID handling. PASS. The diff against run_d6.sh is only names, the contract, the file list and the two modes.

### RUN lines and USES (gate v6 rev4)
- S5COMMON_active.md holds no RUN lines yet (R-H00 runs=d41d8cd9). Proposed (README L46–53), checked with the installed gate's parse_cmd/cmd_shape against the bench file set plus the two new files: both OK, entry run_s5c.sh. Written here as prose, not as column-0 RUN lines, until the active note holds the same set:
  - s5c_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh replay $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5
  - s5c_readout_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh readout $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 $SCRATCH/hn_logs/bso_S5C/s5c_readout_ce_s5
  - PLAN order: check_repro, then s5c_replay_ce_s5 (pass "S5C REPLAY OK"; stop REPLAY MISMATCH, INVESTIGATE, ABORT, PROVENANCE CHANGED), then s5c_readout_ce_s5 (pass "S5C OK"; stop INVESTIGATE, OVERLAP, STATE MD5 MISMATCH, ABORT, PROVENANCE CHANGED). The CPU smoke (RUN PLAN 1) runs on the login node, not through runq.
- The v6 literal walk from run_s5c.sh (installed gate_check.used_files on the bench plus the two staged files) finds 36 bench files. The run executes or reads 11: run_s5c.sh s5c_readout.py d6_onestep.py d4_onestep.py oh1.py bso.py stepgap.py yardstick_seq.py diag.py series.py rootR.py (import closure computed separately; soap.py is the pinned third-party file). The other 25 are reached only through names in comments, docstrings and provenance lists (e.g. s5c's docstring "a1s1a.py L199-219", "a5_line.py L92-100"; d4/d6/bso comments naming a1late*, a1s*, oh1 files, tb_split, run_tb.sh, muon_replay, sweeps); they are declared because the gate requires every walked file to be, so a change to any of them asks for a re-sign. No machinery in USES.
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py bso.py d4_onestep.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d6.sh run_s5c.sh run_tb.sh s5c_readout.py series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py

QUOTE: bs_optimizer/bench/d4_onestep.py | FLOOR = 1e-4                           # E12 (d) resolvability floor, nat (knowledge/soap/FACTS.md KG1)

### End-to-end wrapper test on CPU (coordinator FL30 requirement)
Run on login05, CPU only, in a scratch clone of the repo (`git clone --shared` of HEAD 1dfa779 into my scratchpad, the two staged files installed and committed there so the scoped tree was clean), outputs under fresh scratchpad directories; $SCRATCH kept real and only read (soap.py pin, F1c/OH1 references). Test-harness patches in the clone only: run_s5c.sh's two hard-coded repo paths (the `cd …/bench` line and GITDIR) pointed at the clone; `repro_ok.sh` replaced by a stub line (it needs this node's GPU check_repro log); s5c_readout.py given a test switch S5C_TEST_TINY=1 that selects its own smoke sizes and d6's smoke tolerance (1 state k = 150, 1 batch, 64 F, 4 Σ̂). The runq lock owner was written by a driver naming the wrapper's PID, so the wrapper's runq check ran unmodified. PYTHONPYCACHEPREFIX set as runq does. PIDs recorded (login05 shell 1386157; wrapper PIDs 1386227, 1635875, 1854165, 1855763, 1858382, 1861682); `timeout 900` on each run; no process left; scratch deleted afterwards.
- `run_s5c.sh replay OUT` (OUT new): RUNQ OK, PINS OK, replay exit 0, "STATE SAVED k=150", "ALLDONE replay 90s", PROVENANCE UNCHANGED, "S5C REPLAY OK", exit 0. OUT holds provenance_replay.txt, replay.log and states/; **states/ holds only replay.json and state_k150.pt**: the wrapper writes its log and provenance into OUT, never into the replay's states directory (D6's failure mode does not occur: OUT is checked empty and created; states/ = OUT/states is created by d6.replay's newdir).
- `run_s5c.sh readout OUT_rep OUT_ro`: "REPLAY DIR OK (same s5c_readout.py and d6_onestep.py)", readout exit 0, PAIR lines, "S5C DONE", PROVENANCE UNCHANGED, "S5C OK", exit 0. Writes only OUT_ro/{provenance_readout.txt, readout.log, out/{perseq_k150.pt, results.json}}; OUT_rep/states unchanged afterwards.
- Second runs: replay into the same OUT → "ABORT: … exists and is not empty", exit 3; readout into the same OUT → the same abort, exit 3; readout from a directory that is not a passed replay → "ABORT: replay … does not end with S5C REPLAY OK", exit 3.
- Write paths: every write's parent is created first (`mkdir -p "$OUTD"` before the provenance file; d6.replay and s5c's newdir create states/ and out/); a nested OUT whose parents did not exist was created (out/a/b/c). An aborted run leaves its provenance file in OUT, so a retry needs a new OUT (intended).
Result: the wrapper's path logic, step chain and aborts work end to end; no wrapper fix needed.

### Cost and lane
Contract ≈ 4.2e4 F ≈ 6.3e12 flops, 10–15 min (L66–70). D4's own one-state work at NB = 64 already runs on a login GPU (D4 is running on login03 now); s5c uses 56 Σ̂ readings and 8 scored batches, less than D4's 64. Peak GPU memory is not measured (should S2 of D4 applies here too). Login-GPU lane as a class (CHARTER "Login-GPU runs as a class").

CODE: FAIL
Required fixes:
1. D3's cap: use ρ̂₃₂ itself for the D3 candidate (D3 rev 3.6 L28; D3 code RCAP = 1.0), label "cap-set (at ρ̂₃₂ …; may have left R)"; keep 0.999 for D6-a/b (D6 rev 4.6) and for D4's c* (D4's GUARD). One constant per candidate, printed.
2. State verification: before the readout uses a state, check ys.held(θ_k) against F1c's logged held-out at every k ∈ {150, 300, 500, 550} (F1c's json, md5 pinned as d4_onestep F1C a9cde7cf…), stop "REPLAY MISMATCH" beyond d6's tolerance (rel 1e-6) and print "STATE MATCHES F1c k=…". With this, A1 is wording: contract L25 should name D6's replay path, as its RUN PLAN markers already do (a wording line for am).
Should (not blocking):
S1. Pass NB to per_tensor_grams (or restore d4.NB after the call) instead of mutating d4's module global.
S2. Run D4's own quality checks for the D4 arms (x and G half-split errors, normal-equation residual, the x-solve residual, D4's TH thresholds) and print them beside the D4 rows; the D4 rows are not ranked, so a hit labels A3 − A1 rather than stopping the run.
S3. Labels: print η*_B as "[estimate: batch of step k; biased ratio, E2]" (D3 L6); Σ̂ "across-batch estimate, 55 dof"; the family rate "0.10 (|t₇| > 2.64 gives 0.1003)".
S4. When D3's code is installed: swap the inline D3 candidate for an import or show it equal on one state (incl. ρ̂₃₂ via d4.rho32_on vs D3's measure), as a delta audit.
Wording for am (contract): L25 "D4's path" → D6's replay path; L47 "No 256-pool ρ̂" vs D4's c*, which is capped at 0.999·ρ̂₃₂ on 256 rows of D (L36 "D4's arms at c and c*"): say that c*'s cap is D4's definition and not a cap-set label.
Sign after install and tm5's R-H1b (no BENCH_TREE or SIGN line before then).

## Delta audit, code_r13 (code auditor fork of cam, 2026-11-30)
RULES_AT: 1919c28 HEAD: e14da73 FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix additions incl. L402–L423, SWARM_SETUP §0a–§0c); nothing in it changes this audit's items.
Scope: $SCRATCH/hn_logs/held/S5COMMON/code_r13/ bench_s5c_readout.py 9865e328a3e03047be372828db18f6da (installs as s5c_readout.py), run_s5c.sh 94ad7cc5a9ffadf419c0fc8cf4b59d1e; MD5SUMS verified (both match); diffs r12→r13 read in full; README items 1–5 and smoke_r13/REPORT.md read.

Fix 1 (D3 cap): PASS. RCAP_D3 = 1.0 and the D3 candidate is e3 = min(η*_B, 1.0·ρ̂₃₂) (diff hunk at the D3 arm); this equals D3 rev 3.6 L28 and D3 code_r35's bench_d3_scale.py L128 "RCAP = 1.0" (cap = ρ̂₃₂ itself). η*_B > 0 here, so the one-sided min equals D3's two-sided |η| ≤ cap. Label "cap-set (at rho^_32, batch, unit-direction estimate; may have left R)"; CAPF printed per candidate and saved in results.json; D6-a/b and D4's c* keep 0.999 as their own contracts say. NaN/≤0 ρ̂₃₂ still → INVESTIGATE; +∞ → noedge.

Fix 2 (states 300/550 unverified): PASS. check_f1c() runs inside load_states, before the readout uses any state, for every state used (150, 300, 500, 550). It checks the F1c json's md5 against d4_onestep.F1C's pin (a9cde7cf…; mismatch → REPLAY MISMATCH, exit 1), takes the arm at lr0 = 0.025, and compares ys.held(θ_k) with F1c's logged held-out at the same k (the json's "hl" key k = held-out after k calls, the same convention as d6_onestep.replay's k = 10, 20 check). Tolerance rel ≤ 1e-6. On DEV == cuda a miss prints REPLAY MISMATCH and exits 1, so the wrapper ends with exit 6 and no "S5C OK", and nothing downstream reads a mismatched state. On CPU the miss is printed as "CPU F1c CHECK", not a stop. A gated run cannot be CPU: the signed RUN lines set YDEV=cuda and s5c_readout.py exits if YDEV differs from the picked device.
Is 1e-6 achievable on GPU? Yes. D4's GPU replay (bso_D4/repro_r22.log, A100-PCIE-40GB, the login-GPU class) gives held-out at k = 150/300/500/550 of 3.050064564 / 2.758313656 / 2.550559759 / 2.520374775. Against F1c's json values 3.0500645637512207 / 2.7583136558532715 / 2.5505597591400146 / 2.5203747749328613 the relative differences are 8e-11, 5e-11, 5e-11, 3e-11, i.e. print rounding only; θ pins at 150/500 were bit-identical (max |diff| 0). So the check does not stop a correct GPU run. The CPU drift (rel 0.0058–0.0063 at k = 150) is why CPU only prints.
should: match the F1c arm on opt == "soap" as well as lr0, as d6.held_ref does (the json holds only SOAP arms today).
Stop marker: add "REPLAY MISMATCH" to s5c_readout_ce_s5's stop markers in the RUN note (am4's request; agreed). The wrapper already greps it into the provenance.

S1 (d4.NB): PASS. NB is saved, set to 56 for the single per_tensor_grams call, and restored in a finally block. The run is single-threaded, nothing else reads d4.NB during the call, and an exception still restores it. Inside the call d4 sees NB = 56, the intended Σ̂ count.
S3 labels: PASS (η*_B "[estimate: batch of step k; biased ratio, E2]"; Σ̂ "across-batch estimate, 55 dof"; family-rate comment). S2 (part): the D4 x half-split error is printed; acceptable, since D4 rows are records, not ranked.
README items 1–5: answered by the fixes above (1 cap, 2 F1c at every state, 3 d4.NB, 4 labels, 5 wrapper).

Wrapper run_s5c.sh: FAIL on refusal order (must). The only refusals before L27 "mkdir -p $OUTD" and the L59 provenance write are the mode/YLOSS checks and the exists check (L26). The runq owner (L61–63), clean tree (L65), repro_ok (L66), contract/soap pins (L68–71), replay-dir (L74–76), YDEV (L79) and S5C_WRAP_SMOKE-under-GATE (L82–83) checks all come after. A refused attempt therefore leaves $OUTD/provenance_<mode>.txt, and a retry on the same signed RUN path aborts at L26. I reproduced it: an attempt without a runq owner exited 3 and left provenance_replay.txt, and the retry through the runq stand-in then stopped on "exists and is not empty" (exit 3). This is the same defect as D3's fix 2 and D6 r46c. Fix: move every refusal check (runq owner, clean tree, repro_ok, pins, replay-dir, YDEV, smoke switch) above the mkdir and the provenance write; keep START=$(prov) for the provenance, but write it only after all refusals pass.
Otherwise PASS. Paths resolve from the script's own location. YDEV is required. S5C_WRAP_SMOKE is refused when GATE is set or YDEV ≠ cpu, in both the wrapper (L82–83) and the Python; tested: GATE set gives "ABORT: S5C_WRAP_SMOKE needs GATE unset and YDEV=cpu", exit 3. Replay writes only replay.json and state files into <DIR>/states (logs go to <DIR>, not states), so d6.replay's empty-states requirement holds. Parents are created before the first write. A second run into an existing <DIR> aborts with exit 3.

FL30 end-to-end CPU wrapper run (mine, login05, pid 1694148; scratch clone of HEAD plus the staged r13 files, repro_ok.sh stubbed since it needs the GPU; runq stand-in writes the lock owner; GATE unset, S5C_WRAP_SMOKE=1, YDEV=cpu; scratch deleted after):
- replay: exit 0, ALLDONE replay 114 s, PROVENANCE UNCHANGED, S5C REPLAY OK; <DIR>/states holds only replay.json and state_k150.pt.
- readout: exit 0, CPU F1c CHECK k=150 (rel 0.0063; printed, not stopped on CPU), PAIR P1–P3 (SE nan with one batch, as labelled), S5C DONE, PROVENANCE UNCHANGED, S5C OK.
- A rerun into the same <DIR> aborts with exit 3.
- Refusal-then-retry fails as described above (the must-fix).

USES (v6 literal walk with the installed gate's used_files over the staged files: 41 files). Since r12 it adds d1_scale.py, d3_scale.py, measerr.py, p1_rough.py and run_d1.sh, all reached only through new comments (e.g. "as run_d1.sh L10-12", "D3 code_r33/r34"); none is imported or run. Executed: run_s5c.sh s5c_readout.py d6_onestep.py d4_onestep.py oh1.py bso.py stepgap.py yardstick_seq.py diag.py series.py rootR.py.
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py bso.py d1_scale.py d3_scale.py d4_onestep.py d6_onestep.py diag.py measerr.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_s5c.sh run_tb.sh s5c_readout.py series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
QUOTE: bs_optimizer/bench/d4_onestep.py | F1C = (os.path.join(SC, "hn_logs/bso_A1_sweep0b/ce_s5.json"), "a9cde7cfa7983fead9a44a5b06d18384")
RUN lines unchanged (s5c_replay_ce_s5, s5c_readout_ce_s5); they stay prose here until the active note holds them.
CODE: FAIL
Required fix (1): run_s5c.sh — all refusal checks before the mkdir of $OUTD and the provenance write, so that a refused attempt leaves nothing and a retry on the same path succeeds. Show it in the smoke: a refused attempt followed by a successful retry.
Sign after install and tm5's R-H1b.

## r14 delta — code auditor (fork of the code master), 2026-11-30
RULES_AT: 1919c28 HEAD: f1d6280 FRAME_DIFF: read
Frame diff read (CHARTER appendix additions through "Master restart line raised to ~400k"; SWARM_SETUP §0c and "Who starts masters"): nothing changes this audit's rules.
Scope: $SCRATCH/hn_logs/held/S5COMMON/code_r14/ — run_s5c.sh da55b876133ea5e71ce3c419ca278ec2 (755), bench_s5c_readout.py 9865e328a3e03047be372828db18f6da (unchanged from r13, md5 checked), wrap_common.sh 7cf5f346565601234f443950799fcaeb (the shared library; audited separately, WRAPCOMMON_code.md: CODE: PASS — this verdict is conditional on that PASS), diff run_s5c.r13_to_r14.diff dc1a9b63; MD5SUMS verified file by file.

r13 must (refusals after mkdir/provenance): FIXED. run_s5c.sh sources wrap_common.sh at top level (L16, `. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"`), so BASH_SOURCE[1] inside wc_init is run_s5c.sh. Every refusal runs before wc_begin (L47), the first mkdir/write:
- L17 wc_init: YDEV set; S5C_WRAP_SMOKE only with GATE unset, YDEV=cpu, CUDA_VISIBLE_DEVICES empty.
- L19–21 usage (exit 2); L22 YLOSS=ce (exit 2); L23 gated run needs YDEV=cuda.
- L24 wc_refuse_on_gate SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5 YD4SMOKE.
- L32 OUT absent or empty; L33 runq owner; L34 clean tree (bench + contract); L35 repro_ok; L36 contract md5 5dc5493c; L37 soap.py pin d90c23e2.
- L40–42 (readout) replay dir's provenance ends "S5C REPLAY OK" and lists the same s5c_readout.py and d6_onestep.py md5s.
14 checks in all; wc_check_* only read (wc_say buffers lines; wc_refuse prints and exits 3). Python writes only under $OUTD (replay.log; states under $OUTD/states; readout under $OUTD/out); nothing is written into the replay's states dir by the wrapper.

Smoke-switch coverage. Smoke-only switches read in s5c's closure: S5C_WRAP_SMOKE (wc_init + s5c_readout.py L57–59, refused with GATE twice), SMOKE (d6_onestep.py L62; refused at L24; unset at L53 on a non-smoke run), D6_SMOKE_FORCE_RHO (d6 L497, SMOKE-gated), D6_SMOKE_THETA_MD5 (d6 L758, refcheck only, not on s5c's path), YD4SMOKE (d4 L107; refused). NOT in the L24 list: YD4DENSE, YD4FORCE, YD4HOOKCHECK, YD4FORCENANRHO and the size overrides YD4STATES/YD4NB/YD4BSZ/YD4ND/YD4NA/YD4LSIT/YD4NRHO; and the model variables YT/YV/YD/YNB/YB/YHO/YSEED. All are fail-closed in Python (d4_onestep.py L141–151 exits on any of them when YD4SMOKE is unset; s5c_readout.py L92 exits on a non-contract model), and a gated run gets only the signed RUN line's VAR= words (runq env -i), so none can reach a gated run unsigned. But the Python exit comes after wc_begin, leaving an output dir. Should S-r14-1: add them to L24's list so the refusal leaves no residue (defence in depth; not blocking). YD4A3/YD4ROWS are not read on s5c's path (s5c uses d4's helpers, not one_state).

NaN PAIR lines. In a gated run the readout's table entries are checked finite before use (s5c_readout.py L495–497: non-finite dL_F or D1 → INVESTIGATE, exit 2), CFG is the contract's (nb = 8 scored batches, batch dof 7; nsig = 56; no env override outside smoke), so e12 (d4.e12_crossed) gives a finite SE. t = mean/SE is NaN only if SE = 0 exactly (all 8×1024 contrasts identical), and then `abs(nan) > 2.64` is False → "unresolved": it can never print a settled direction, so no wrong decision is read. But a NaN t prints silently. Should S-r14-2: on SE = 0 print "INVESTIGATE: degenerate SE" (or "degenerate") instead of t nan, because v6's STOPMARK_I (gate_check.py L581) reads "nan" as a stop word and would halt a plan on it. The "nan" in the smoke's PAIR lines (one batch: e12 returns SE nan by construction, docstring L146–149) is harmless: the smoke runs only with GATE unset (wc_init), outside the gate and PLAN logic.

FL30 end-to-end CPU run (login05, pid 1285033; scratch clone of HEAD with the r14 files committed; real $SCRATCH inputs read only; outputs under my scratchpad; YDEV=cpu, CUDA_VISIBLE_DEVICES empty; runq/repro stubbed by wrap_common's smoke path only):
- Refusals, each exit 3 with no file or dir created: smoke with GATE; gated without runq owner; SMOKE=1 on a gated run; YD4SMOKE=1 on a gated run; YD4FORCE=1 on a gated run (stops at the runq check: not in the L24 list, see S-r14-1); OUT not empty (left untouched); readout before replay; dirty tree (untracked bench file); no YDEV.
- Retry on the refused path: replay exit 0 (ALLDONE replay 148 s, PROVENANCE UNCHANGED, S5C REPLAY OK); states dir holds only replay.json and state_k150.pt; readout on the refused OUT path exit 0 (REPLAY DIR OK, CPU F1c CHECK printed, S5C DONE, PROVENANCE UNCHANGED, S5C OK).
- Rerun replay on the same DIR: exit 3 (exists, not empty).
Scratch deleted.

USES: run_s5c.sh wrap_common.sh s5c_readout.py d6_onestep.py d4_onestep.py oh1.py bso.py stepgap.py yardstick_seq.py diag.py series.py rootR.py a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py d1_scale.py d3_scale.py measerr.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py p1_rough.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_tb.sh sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py
(42 files from the installed v6 used_files on a bench with the r14 files; 12 executed (the first 12; confirmed by the smoke's __pycache__), the other 30 reached only through names in comments, docstrings and provenance lists; no machinery.)
QUOTE: bs_optimizer/bench/d4_onestep.py | a full run needs the contract's constants and model; changed:
Verdict on staged r14: the r13 must is fixed; r13 fixes 1, 2 and S1 carry (s5c_readout.py unchanged); shoulds S-r14-1 (complete L24's list) and S-r14-2 (no silent NaN t on SE = 0). Conditional on WRAPCOMMON v1 PASS.
CODE: PASS
Sign after install and tm5's R-H1b.

## SIGN at the installed tree 1d8de9de (code auditor, fork of cam), 2026-11-30
RULES_AT: 1919c28 HEAD: 043c321 FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER and SWARM_SETUP additions of 2026-11-30); nothing in them changes this sign.
Install check (commit c12b9e2): installed bench/s5c_readout.py is byte-identical to the staged code_r14/bench_s5c_readout.py (9865e328, = r13), bench/run_s5c.sh byte-identical to code_r14/run_s5c.sh (da55b876), mode 755; bench/wrap_common.sh 7cf5f346 (wrap_common v1, CODE PASS in WRAPCOMMON_code.md); HEAD:bs_optimizer/bench = 1d8de9de38ce2068d77b412b22fa2fb8adb23902; bench clean (no diff, no extra file). Contract file bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md has md5 5dc5493c44e83fa2b9ba741dd553c219, the CONTRACT the active note names. Audits this sign rests on: r13 fixes 1, 2 and S1 PASS, r14 CODE PASS (R-H1 and R-H1b object identity of the readout's estimators, R-H6 disclosed constants, wrapper refusal order and the FL30 end-to-end CPU run), and tm5's R-H1b delta on the installed r13/r14 (S5COMMON_theory.md, ROW PASS on 5dc5493c), whose W-C1..W-C4 are wording for the RUN-line note, not code.
Walk: the installed v6 used_files walk from both RUN lines' entry (run_s5c.sh) at this tree gives the same 42 files as the r14 audit: 12 executed (run_s5c.sh wrap_common.sh s5c_readout.py d6_onestep.py d4_onestep.py oh1.py bso.py stepgap.py yardstick_seq.py diag.py series.py rootR.py); the other 30 are reached only through names in comments, docstrings and provenance file lists (as recorded in the r14 section) and are declared because v6 refuses any walked file USES does not list. No machinery file is listed (repro_ok.sh, check_repro.sh, runq.sh, gate_check.py are bound to HEAD by the gate).
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py bso.py d1_scale.py d3_scale.py d4_onestep.py d6_onestep.py diag.py measerr.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_s5c.sh run_tb.sh s5c_readout.py series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py wrap_common.sh yardstick_seq.py
RUN lines: S5COMMON_active.md holds no RUN lines yet (its R-H00 SIGN carries runs=d41d8cd9, the empty set), so this sign binds the two RUN lines of my r13/r14 notes and the r12 README, unchanged; the active master must hold exactly this set (and any PLAN/PASSMARK/PLANLOG lines it adds, which change runs=) and re-sign R-H00 with the runs= below.
RUN: s5c_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh replay $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5
RUN: s5c_readout_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh readout $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 $SCRATCH/hn_logs/bso_S5C/s5c_readout_ce_s5
QUOTE: bs_optimizer/bench/s5c_readout.py | cam fix 2: before the readout uses a state, ys.held(theta_k) against F1c's logged held-out at EVERY state used
BENCH_TREE: 1d8de9de38ce2068d77b412b22fa2fb8adb23902
CODE: PASS
SIGN gate=S5COMMON role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=5dc5493c44e83fa2b9ba741dd553c219 bench_tree=1d8de9de38ce2068d77b412b22fa2fb8adb23902 runs=cf5a7a9f4c9e65bb748881331be51cb6 uses=f1f59d59efa64cda9217dd88119fbea2 items=R-H1,R-H1b,R-H6

## Code audit, S5COMMON contract rev 1.3 (code_r15) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: c996a0a FRAME_DIFF: read
Scope: $SCRATCH/hn_logs/held/S5COMMON/code_r15/ bench_s5c_readout.py 019320c5 (installs as s5c_readout.py), run_s5c.sh 8cb11520 (mode 755), wrap_common.sh 7cf5f346 (unchanged, audited PASS in WRAPCOMMON_code.md); MD5SUMS verified (all six OK). Contract bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md md5 d247152572e4988bb68a4a529859bc6a (CONSOLIDATED ALL_FOUR_PASS, c996a0a). Frame diff since 1919c28 read (CHARTER appendix rules incl. "Self-dependent estimates: flag, then judge", GPU node rule; SWARM_SETUP §0c).
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision

Rulings on am4's points:
(1) c_num = 48 F: CONFIRMED. bench_s5c_readout.py L114 C_NUM = 48.0 = 512 sequences / ys.B 32 (the full-run guard at L104–105 requires ys.B = 32) = 16 batch-equivalent gradients × 3.0 F (FL1 forward + backward, the same 3.0 F D3's C_i carries for its gradient). Contract L34 prices c_num as "the cost of the 512-sequence numerator gradient per step ... a stand-in for a design's fresh-sequence numerator", not this run's compute (gbar_half L530–541 draws ḡ_Dh once per state in float64, 4 chunks of 128); the code's count matches that definition. Added only to D3-gD, D6-a, D6-b (NUMC L116; cost() L129–132); printed (C_NUM line, L570) and every pair also recorded at c = 0 (tm5 W-E2).
(2) Negative η (independent numerator): NOT the D6-rev-4.8 must-2 class; the contract's object. The contract's formulas (L27 η_D3 = −ḡ_Dh·u/(uᵀG_B u), capped at k32; L29 O4 scale with numerator ḡ_Dh·u, capped at k24) put no sign restriction, and tm5 has ruled (D6_theory.md, theory5 d6_r49 ruling, relayed by the coordinator) that the contract's own object for a negative step is c = sign(η)·min(|η|, guard·ρ̂): a signed step along −u, capped on both sides, nothing excluded (excluding η ≤ 0 cells would be selection on the outcome and bias dec_a upward). The code computes exactly that form: D3-gD L400 `e3 = es if isinf(r3) else copysign(min(abs(es), RCAP_D3*r3), es)` with RCAP_D3 = 1.0 (ρ̂₃₂ itself, D3 rev 3.6 L28, contract L27); D6-a/b L445 `eta = es if isinf(rho) else copysign(min(abs(es), RCAP*rho), es)` with RCAP = 0.999 (the owner's labelled guard, L90). capped = |η| < |η*| (correct for both signs). Labelled: per-candidate rows print "[cap-set (at rho^_32 ... | at 0.999·rho^_24 ...; may have left R) n/8]" (CAPLAB L140–143) and "[eta < 0 on n/8 batches]" (L617); cap-set counts per state on every PAIR OUTCOME line. Judgement under the owner's ruling: stated by formula and tm5's ruling, labelled and counted → note only. WORDING for the RUN-line note: say in words that a negative η runs along −u, two-sided capped, counted per candidate (the contract states it only through the formula).
(3) Per-candidate SE prints not finite-checked: SHOULD, not must. No decision reads a per-candidate SE: the family outcomes come only from pair_test (L629–638), which stops with INVESTIGATE exit 8 on a non-finite or zero pair SE in a full readout (exercised: zero-SE and NaN tables → exit 8). The per-candidate tables dL_F and Δ₁ are finite-checked per (batch, sequence) before use (L597–600, INVESTIGATE exit 8), so a per-candidate SE from e12 of finite tables can be non-finite only by overflow (values ~1e154); the rows are a record (resolvability d4.e12_resolve, D1/dL_F ratio) and go only to readout.log, never to stdout or a decision. Should: finite-check the per-candidate means/SEs too, and print the per-candidate "noedge" (ρ̂ = +inf → uncapped, "unclassified") count beside the cap-set count (it is recorded in results.json meta "noedge" but not printed).
(4) States reused by md5, not by re-running the replay: ACCEPTED. load_states (L460–482) refuses unless (a) replay.json's provenance "self" equals the installed d6_onestep.py md5, (b) each state file's md5 equals STATE SAVED in replay.json, and (c) in a full readout each equals the contract pin (L22). The pins are the states my audited code produced: $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 written by s5c_readout.py 9865e328 (r13/r14 CODE PASS) and d6_onestep.py 3798cd92 (provenance_replay.txt L10–11), replay.log L17/L23 STATE MATCHES F20 k=150 and 500 max rel 0.00e+00, L27 ALLDONE, provenance ends S5C REPLAY OK; md5sum of the four files equals the four pins. Then check_f1c (L485–515) checks held-out against F1c's json (md5 pinned) at all four states (REPLAY MISMATCH exit 1 on GPU). Exercised: a copy of the real states with state_k300 swapped and replay.json re-stamped (so only the pin catches it), full mode on CPU → "STATE MD5 MISMATCH k=300 ... contract pin" exit 1.
INSTALL ORDER (a condition, not a code fault): check (a) and the wrapper's grep (run_s5c.sh, readout block) require the INSTALLED d6_onestep.py to equal the replay's writer 3798cd92. D6 rev 4.8's staged d6_onestep.py (df3004ff) would change it, after which s5c_readout13_ce_s5 refuses (STATE MD5 MISMATCH / REPLAY DIR refusal). So: run s5c_readout13_ce_s5 before D6 r4.8's d6_onestep.py is installed, or change both checks to accept the pinned writer 3798cd92 explicitly (as D6 r4.8 does for its own replay states) — a one-line code delta for my review.

Data-source trace (checklist Part G; owner: flag, then judge): ḡ_Dh = mean training-loss gradient at θ_k on half h of set D (seed 31001; D1 = first 512 rows, D2 = last 512, L256–257); draw_sets (L247–286) prints and refuses (OVERLAP, exit 3) any overlap of D with F (scored, seed 31021), the scored batches 41000–41007, Σ̂ batches 41008–41063, the training pool, the held-out set and the shadow's xsep draws, and D1 ∩ D2. The scale numerator no longer uses the step's own memory: D3-gD's direction is SOAP's d_S (batch reading), D6-a/b's direction is −P̃·mix (memory + batch), and both take the numerator from D; the old self-projection is kept only as eta_self_record (L449), never used. The self-projection escape (d6_onestep.py L489–492) is gone. Remaining self-dependence, flagged and judged: the denominator uᵀG_B u is on the same scored batch that builds the direction (contract L27 "the step's batch denominator", labelled "a new stand-in, tm5 W-E1" in eta_star_D_label) — stated and labelled, the scoring is on F (disjoint), so by design → note only. Shoulds carried from r14: wc_refuse_on_gate's list (SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5 YD4SMOKE S5C_SMOKE_FORCE_NONFINITE) still lacks the other D4/D6 smoke/size variables; each is fail-closed in the Python and would need a signed RUN line.

Wrapper (Part F): every refusal before wc_begin (usage, YLOSS, YDEV, smoke-under-GATE, force switch under GATE, OUT new or empty, runq owner, clean tree, repro_ok, contract/pins, replay dir ends S5C REPLAY OK and same d6_onestep.py); exit 8 passed through (wrapper L68); stop markers in the readout grep (STATE MD5, REPLAY MISMATCH, INVESTIGATE, OVERLAP) tee'd to provenance and stdout; non-finite values never rewritten (contract L33).

FL30 end-to-end CPU run (login05, scratch `git clone --shared` with the staged r15 committed, real HOME; read-only copy of the smoke_r14 replay dir; YDEV=cpu, CUDA_VISIBLE_DEVICES=, S5C_WRAP_SMOKE=1; runq/repro stubbed by wrap_common in smoke; pid 1762205 and later pids recorded, all exited; scratch deleted):
- readout: exit 0, REPLAY DIR OK, CPU F1c CHECK k=150 (rel 4.3e-3, CPU arithmetic; the GPU run stops here on a miss), C_NUM 48.0, PAIR lines per half and OUTCOME (all unresolved: 1 scored batch, SEs NaN by construction), S5C DONE, PROVENANCE UNCHANGED, S5C OK.
- refusals, each before any write (no output dir created): smoke switch under GATE rc 3; gated without a runq owner rc 3; S5C_SMOKE_FORCE_NONFINITE under GATE rc 3; D6_SMOKE_FORCE_RHO under GATE rc 3; YLOSS=mse rc 2; replay dir without S5C REPLAY OK rc 3; OUT not empty rc 3 (its file untouched). Retry on the path of the refused replay-dir attempt with a good replay dir: exit 0, S5C OK.
- rerun into the existing OUT: rc 3 (exists abort). Forced NaN (S5C_SMOKE_FORCE_NONFINITE=1): "INVESTIGATE: k=150 D3-gD half 1: gbar_D1.u = nan", wrapper exit 8.
- full-mode unit checks (CPU, imported module): contract-pin mismatch → exit 1; pair_test with zero-SE and NaN tables → INVESTIGATE exit 8.

USES (installed gate rev4 used_files over the bench with r15 in place: 42 files; the run executes or reads run_s5c.sh, wrap_common.sh, s5c_readout.py, d6_onestep.py, d4_onestep.py, oh1.py, bso.py, stepgap.py, diag.py, yardstick_seq.py, series.py, rootR.py; the others are reached through comments, docstrings and provenance lists only):
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py bso.py d1_scale.py d3_scale.py d4_onestep.py d6_onestep.py diag.py measerr.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_s5c.sh run_tb.sh s5c_readout.py series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py wrap_common.sh yardstick_seq.py
RUN/PLAN notes: the README's RUN-line draft (s5c_readout13_ce_s5) still has the `<lane lock>` and `<OUT>` placeholders; the active master writes the final line (no placeholders) and the RUN-line note carries the W items above (negative η along −u; install order).
QUOTE: bs_optimizer/bench/d4_onestep.py | """E12-INLINE (b): z (B, F) per-unit values, unit = (batch b, scoring sequence s).  Mean; the two-term
Verdict on the staged rev-1.3 code (code_r15): every contract item is implemented as stated; (1)–(4) as ruled above; no must.
CODE: PASS
Sign at the new tree after install and tm5's R-H1b (no SIGN here; S5COMMON's installed sign at 1d8de9de stays the last SIGN until then).

## SIGN at bench tree e30e3bf9 (installed S5COMMON contract rev 1.3 code, code_r15) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: 5112279 FRAME_DIFF: read
Install check (commit 6974561): installed s5c_readout.py 019320c5 and run_s5c.sh 8cb11520 (mode 755) are byte-identical to the staged code_r15 files (bench_s5c_readout.py 019320c5, run_s5c.sh 8cb11520) that my code_r15 audit passed (section above, committed 0226334); wrap_common.sh 7cf5f346 (WRAPCOMMON v1 PASS); d6_onestep.py 3798cd92 unchanged, so the readout's writer pin on the reused states holds. The staged name bench_s5c_readout.py appears nowhere in the installed run_s5c.sh, s5c_readout.py or the RUN lines; every reference uses the installed name. HEAD:bs_optimizer/bench = e30e3bf95b9d64cdf956ad7d61c3f6e2f7fbad14; the bench is clean.
Theory basis: tm5's R-H1b trace on the rev 1.3 code r15 (S5COMMON_theory.md, "R-H1b TRACE (rev 1.3 code r15)", committed).
Contract: rev 1.3, bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md, md5 d247152572e4988bb68a4a529859bc6a (the active note's last CONTRACT line; file md5 verified).
RUN lines: exactly the active note's three column-0 RUN lines (s5c_replay_ce_s5 and s5c_readout_ce_s5 from rev 1.2, plus s5c_readout13_ce_s5 added by am4); the gate's runs_md5 over the active note's RUN lines (no PLAN) = e049176c3f14fdb72c28b169170359b5 = am4's R-H00 runs=. The first two are already in this note (above); the new one is repeated here. Note for am4: s5c_readout_ce_s5 is superseded by s5c_readout13_ce_s5 (same entry, now the r15 readout); if it is ever turned into prose in the active note, the same must be done here and both notes re-signed.
USES: the installed gate's used_files walk from run_s5c.sh for both readout labels (42 files, the same set and uses= as my sign at 1d8de9de). Executed or imported: run_s5c.sh, wrap_common.sh, s5c_readout.py, d6_onestep.py, d4_onestep.py, oh1.py, bso.py, stepgap.py, yardstick_seq.py, diag.py, series.py, rootR.py; the other 30 are reached only through file names in comments, docstrings and provenance lists and are declared because the gate requires it (a change to any of them asks for a re-sign).
RUN: s5c_readout13_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh readout $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5 $SCRATCH/hn_logs/bso_S5C/s5c_readout13_ce_s5
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py bso.py d1_scale.py d3_scale.py d4_onestep.py d6_onestep.py diag.py measerr.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_s5c.sh run_tb.sh s5c_readout.py series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py wrap_common.sh yardstick_seq.py
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
QUOTE: bs_optimizer/bench/s5c_readout.py | cam fix 2: before the readout uses a state, ys.held(theta_k) against F1c's logged held-out at EVERY state used
Items signed: R-H1 and R-H1b (every estimator traced in my r12 to r15 sections and tm5's traces; the ḡ_D halves from set D only, data-source trace clean), R-H6 (c_num = 48 F and the 0.999/1.0 guards disclosed), R-H10 (refusals before any write, FL30 end-to-end CPU run in the code_r15 section).
BENCH_TREE: e30e3bf95b9d64cdf956ad7d61c3f6e2f7fbad14
CODE: PASS
SIGN gate=S5COMMON role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d247152572e4988bb68a4a529859bc6a bench_tree=e30e3bf95b9d64cdf956ad7d61c3f6e2f7fbad14 runs=e049176c3f14fdb72c28b169170359b5 uses=f1f59d59efa64cda9217dd88119fbea2 items=R-H1,R-H1b,R-H6,R-H10

## Delta audit, code_r16 (F1c comparison demoted to a record) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: b3b8ab7 FRAME_DIFF: read
Scope: staged $SCRATCH/hn_logs/held/S5COMMON/code_r16/: bench_s5c_readout.py 7b10b604 (installs as s5c_readout.py), run_s5c.sh b52b02c9 (755), wrap_common.sh 7cf5f346 (unchanged, audited v1), README 4c3e95e9; MD5SUMS verified OK. Installed now: code_r15 (s5c_readout.py 019320c5, run_s5c.sh 8cb11520), signed at e30e3bf9.
Diff (against code_r15, = installed): only check_f1c() changed in s5c_readout.py, plus run_s5c.sh L65's provenance grep pattern (STATE MATCHES F1c / CPU F1c CHECK replaced by CROSS-RUN RECORD). check_f1c no longer stops on any F1c difference, on a missing F1c arm or k, or on an F1c json md5 mismatch; it prints one "CROSS-RUN RECORD k=.. (different trajectory; no tolerance)" line per state k >= 150 with the held-out, the F1c value and rel, and the json path/md5/pin. A non-finite held-out of the reused state itself still stops (INVESTIGATE, exit 8). Nothing else changed; the RUN line and runs= (e049176c3f14fdb72c28b169170359b5) are unchanged. This applies tm5's ruling (S5COMMON_theory.md L236-L241: F1c is another run's trajectory, so its held-out is not these states' reference; the contract's identity rule is "states read by md5", L22).
State-verification chain (what now verifies each of the 4 states; my r12 finding was that 300/550 were unverified):
- Every state is bound by md5 twice in load_states(): to the replay's own STATE SAVED md5 in replay.json, and (full mode) to the contract's pins STATE_PINS (rev 1.3 L22): 150 5cdec3c8, 300 ce809860, 500 e5fc3049, 550 2458422d. A mismatch prints STATE MD5 MISMATCH and the wrapper exits 6 (exercised below). load_states also refuses a replay.json written by a d6_onestep.py other than the installed one (installed d6_onestep.py 3798cd92, unchanged).
- The pinned files are the outputs of ONE replay run ($SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/; on-disk md5s equal the four pins and replay.json): REPLAY k=10 and k=20 match F1c's own early held-out at rel 0.00e+00 (same trajectory at the start), STATE MATCHES F20 k=150 max rel 0.00e+00, STATE MATCHES F20 k=500 max rel 0.00e+00, ALLDONE replay, PROVENANCE UNCHANGED, S5C REPLAY OK. That replay ran the d6_onestep.py replay code (3798cd92) my D6 audits passed.
- So 150 and 500 are verified bit-exactly against F20; 300 lies on the same deterministic run between two bit-exact checkpoints (verified by bracketing); 550 is the 50-step deterministic continuation past the last checkpoint (500) under unchanged provenance. 550 has no independent checkpoint of its own: a note (should S-R16: if F20 or another verified run logs a state or held-out at k = 550, add it as a same-trajectory check), not a must, since the run is deterministic and bit-exact at 500 and nothing in the code changes behaviour after k = 500.
CROSS-RUN line: labelled as a record ("different trajectory; no tolerance"); prints no stop token (no FAIL, nan, inf or INVESTIGATE: h is checked finite before printing; F1c's logged values are finite); check_f1c returns nothing and no decision, branch or later computation reads it (grep: its only call is L481, result unused). Should: if the F1c json ever held a non-finite value, the record would print "nan" and the plan's stop scan would stop the run: fail-safe, not hiding.
Checklist (RULINGS Parts F, G): refusals before any write (dirty-tree refusal left no residue; the retry on the same path passed); no writes into a directory a later step needs empty; exists abort on rerun; smoke-only switches refused under GATE (S5C_SMOKE_FORCE_NONFINITE, exercised); no output rewriting; data sources unchanged from r15 (independent gbar_D halves).
End-to-end CPU run (FL30, login05 only, pid 1508168, scratch clone of HEAD with the r16 files committed under their installed names, smoke replay dir held/S5COMMON/smoke_r14/rep read-only):
- A refusal (dirty bench): ABORT, exit 3, no output dir created.
- B retry on the same output path: normal readout exit 0: CROSS-RUN RECORD k=150 (held-out 3.036924601; F1c 3.050064564, rel 0.00431; record only), S5C DONE, PROVENANCE UNCHANGED, S5C OK.
- C rerun into the existing output: ABORT (exists, not empty), exit 3.
- D state md5 mismatch (corrupted copy of state_k150.pt): STATE MD5 MISMATCH k=150, wrapper exit 6.
- E forced non-finite (smoke hook): INVESTIGATE (non-finite numerator), exit 8.
- F the force switch under GATE: ABORT (smoke/size variable on a gated run), exit 3, no output dir.
Scratch clone and outputs deleted after the run; no processes left.
QUOTE: bs_optimizer/bench/s5c_readout.py | rev 1.3 L22: the saved replay states, read by md5 (no replay); a full readout refuses any other file
Verdict on the staged code_r16: PASS. Only the F1c comparison changed; each of the four states is verified by md5 identity to one replay run whose trajectory matched F20 bit-exactly at 150 and 500 (300 bracketed, 550 the deterministic continuation, note S-R16); the CROSS-RUN line is a labelled record with no stop token and is read by nothing.
CODE: PASS
Sign at the new tree after install (RUN line and runs= unchanged; only s5c_readout.py's and run_s5c.sh's md5s and the bench tree change).


## Re-sign check at bench tree 1470fd31 (installed S5COMMON code_r16, install window 6699a9e): NOT SIGNED — code_auditor:cam (expert fork, reconciliation), 2026-12-01
RULES_AT: 66e622a HEAD: 129d33c FRAME_DIFF: read
Status of this section: a parallel fork (resign_1) first wrote a CODE: PASS and a SIGN at tree 1470fd31e394 here. That text was never committed, so the append-only rule did not yet bind it; this reconciliation fork replaced it before any commit (the uncommitted text is kept at $SCRATCH/hn_logs/held/admins/experts/code/S5COMMON_code.resign1_uncommitted.bak). The other parallel fork's finding, TF32POOL_code.md (committed 129d33c), applies to this code, and the sign cannot stand. No CODE line and no SIGN line are written in this section. The last committed code sign (tree e30e3bf9, L203) binds files that have since changed (s5c_readout.py, run_s5c.sh), so the gate refuses s5c_readout13_ce_s5 at the current tree. That refusal is the intended state until code_r17.

What resign_1 checked and what still holds:
- The install is byte-identical to the staged code_r16 I passed (s5c_readout.py 7b10b604, run_s5c.sh b52b02c9; wrap_common 7cf5f346 and d6_onestep 3798cd92 unchanged).
- The tree walk e30e3bf9 → 1470fd31 changed only machinery rev7, P7i2 and these two files; the USES set (42 files, uses md5 f1f59d59…) is unchanged.
- None of that answers the finding below.

Why the finding is a must against the installed code_r16 (R-H1, R-H1b, R-H6; checklist "R-H1 checks the object, not the description"):
- The object of the OVERLAP stop is the contract's independence premise (rev 1.3 L29–32; E12's setting, "F is drawn independently of everything selected"): no F, D, scored or Σ̂ sequence was in the stream that trained the states, and none was in D6's shadow xsep stream.
- The states are made by `s5c_readout.py replay` → d6_onestep.replay (L455–456). That replay never sets the TF32 flag, so it draws its training pool and its xsep readings at the image default (TF32 on; TF32POOL_code.md §1).
- cmd_readout sets `torch.backends.cuda.matmul.allow_tf32 = False` (s5c_readout.py L547) before draw_sets (L549). draw_sets then rebuilds the pool with `bso.make_pool(K)` (L261) and the shadow draws with generator 7070+SEED (L266–269), both under TF32 off.
- For CE the draws pass through the teacher softmax and multinomial (yardstick_seq.py L86–87), so the low-bit change flips tokens and everything after them. The D1 diagnostic shows that the two pools differ: the pool md5 is 718b0b1b… with TF32 on and 18eb45c8… with it off, and the loss gaps are 0.36–0.83.
- So hP (L262) and hX (L269) hash streams that did not train the states. The overlap counts F_train, D_train, scored_train, sigma_train, F_shadow, D_shadow, scored_shadow and sigma_shadow (L270–273) do not measure what they are labelled.
- A sequence that is in the real stream and also in a scored or scoring set passes the stop (L278–280) when it should stop the run. Its chance is small (independent generators; length-32 sequences from a temperature-4 teacher), but nothing in the record bounds it. I cannot say the defect cannot pass a run that should stop, so the sign is withdrawn.
- The readings themselves do not read hP or hX. The defect is in the stop that guards their premise, not in a number they report.

Musts for code_r17 (s5c_readout.py; run_s5c.sh where noted; TF32POOL M2–M4 in their smallest form for this task):
1. s5c_readout.py L261 and L266–269: build the training pool and the shadow xsep draws under the flags the replay used, not under L547's TF32 off.
   - Do it before L547, or inside a context that sets the image-default flags and restores them afterwards.
   - The F, D, B and S draws (L249–253) stay TF32 off, as the contract says.
   - Print the flags in effect at each of the two draws (d4_onestep.tf32_flags, L204).
2. Tie the rebuilt pool to the replayed one, by either of these routes:
   - The replay records md5(pool[0][:need]) and its flags in replay.json; this needs a d6_onestep.replay change, which moves the replay-writer pin (run_s5c.sh L46), so a fresh s5c_replay is then needed.
   - Or the readout checks the rebuilt pool md5 against a GPU pin for CE seed 5 at TF32 on, established once and written into the contract.
   On a mismatch, print a column-0 line containing INVESTIGATE (e.g. `INVESTIGATE POOL MD5 MISMATCH: got … want …`) and exit non-zero before any reading. On CPU (smoke) print it and flag it without stopping, as for the other GPU-only pins.
3. run_s5c.sh L65's provenance grep: add the POOL MD5 / flags line, so the provenance shows which stream the overlap check hashed.
4. Run the wrapper end to end on CPU (S5C_WRAP_SMOKE=1, YDEV=cpu, fresh directories) through `readout`, and print the overlap line with the flags (checklist FL30).
Then a delta code audit of code_r17, tm5's R-H1b trace of the changed stop, and a re-sign at the new tree.

## Delta audit, code_r17 (TF32POOL; contract rev 1.4 da7d0469) — code_auditor:cam (expert fork), 2026-12-01
Dispatched by the code lean administrator, term 3. Review only: no install, no sign, no GPU, nothing committed. One round with TF32POOL_code.md (bso.py helpers) and D1_code.md.
RULES_AT: 66e622a HEAD: 3cb8a50 FRAME_DIFF: read (CHARTER/SWARM_SETUP 2026-12-01 appendix only; no change to the code row)
Scope:
- Staged in `$SCRATCH/hn_logs/held/machinery/tf32pool/code_r01/`: s5c_readout.py 91facff1, run_s5c.sh 27ec5d0f (755), bso.py 9b09d4b0.
- Installed: 7b10b604, b52b02c9, 6e264a04.
- Contract rev 1.4 is da7d046987297deb6463448ba0d22034 (L35; on disk it matches the pin). The active signs on da7d0469 are in S5COMMON_active.md L197–L199.
- Theory's judgement: S5COMMON_theory.md "TF32 / pool md5 judgement". It pins 718b0b1b at TF32 on, with no fresh replay, and the readouts stay at TF32 off.

### Diff against the installed files, every line traced
s5c_readout.py:
- L2–L3 docstring: rev 1.4.
- L111–L117:
  - POOL_PIN = 718b0b1b (rev 1.4 L35).
  - POOL_WANT is the pin on GPU; on CPU it is None unless S5C_SMOKE_POOL_MD5 is set.
  - That switch is refused unless SMOKE, GATE unset and DEV cpu. The refusal is at import, before newdir.
  - Traces to must 2 and the smoke handle of must 4.
- L269–L272: `bso.make_pool_at(K, True, POOL_WANT)`. On PoolMD5Mismatch it exits 8, before hP, the shadow draws, the overlap dict and any reading. Traces to musts 1–2, rev 1.4 L35, M3 and M4.
- L279–L283: the shadow xsep draws (generator 7070+SEED) inside `bso.tf32_set(True)`, with `TF32 FLAGS` lines inside and after. Traces to must 1 and M3.

run_s5c.sh:
- L2–L4 header.
- L30: S5C_SMOKE_POOL_MD5 added to wc_refuse_on_gate.
- L31–L32: contract pin moved from rev 1.3 (d2475215) to rev 1.4 (da7d0469); L54 log label changed to match. Pinning the contract whose L35 this code implements is right.
- L57: the switch is exported in wrapper smoke only.
- L67: the provenance grep gains POOL MD5 and TF32 FLAGS (must 3).
- L70: the exit-8 message names both causes.
- No line traces to none.

### Flags at every draw and readout, in execution order (staged lines)
1. Import:
   - yardstick_seq draws XH at the image default (TF32 on), as theory requires: XH is the held-out set the replay used.
   - L116–L117 refuse the smoke switch.
2. cmd_readout:
   - L560 newdir(out).
   - L561: matmul off ('highest'; cudnn stays at its default, as installed).
   - L562 load_states: md5 pins only, no draw.
3. draw_sets:
   - L257 F, D, its halves, B and S, inside d4.tf32_off (off).
   - L270 pool: on (matmul, cudnn, 'high') inside make_pool_at, restored to off after it.
   - L279 shadow: on inside tf32_set(True), restored to off after it.
   - L283 prints the restored state.
4. Every later readout (gbar halves inside d4.tf32_off at L584, candidates, scores, CG, ρ̂) runs at off.

The CPU log confirms the sequence: the draw flags are on/on/'high', the shadow flags are the same, and after the overlap draws they read False/True/'highest'. This is what rev 1.4 L35 states: training-pool and shadow hashes at the replay's setting, readouts at off.

### Stop before any reading
- On a mismatch, `POOL MD5 MISMATCH: got <md5> want <pin> INVESTIGATE` is printed at column 0, and s5c_readout exits 8.
- The wrapper passes exit 8 through (L70); exit 8 is a gate stop (INVESTIGATE).
- What is left on disk: the empty out/, readout.log and provenance_readout.txt. No state is read past load_states and no overlap is computed. A retry uses a new OUT, as with the installed exits.

### RUN lines and runs=
- They are unchanged. The RUN line `s5c_readout13_ce_s5 | ... ./run_s5c.sh readout <replay dir> <OUT>` has the same arguments, and runs=e049176c is carried on da7d0469 (S5COMMON_active.md L197).
- The OUT path $SCRATCH/hn_logs/bso_S5C/s5c_readout13_ce_s5 is absent: the first attempt was moved to .stopped1. So the wrapper's exists abort will not fire.
- No fresh replay is needed: run_s5c.sh L46 still requires the replay dir written by d6_onestep.py, which is unchanged.

### My end-to-end CPU run
FL30. Login05 CPU only, `CUDA_VISIBLE_DEVICES= YDEV=cpu`, 4 threads, in a scratch clone at HEAD 378b6dc with the staged files committed under their installed names. The replay dir held/S5COMMON/smoke_r14/rep was read-only.
- R1, the switch under GATE: `ABORT: S5C_SMOKE_POOL_MD5 is a smoke/size variable and may not be set on a gated run`, exit 3, no output directory.
- R2, the switch on a direct, non-smoke python call: refused at import (`smoke-only`), exit 1, no output directory.
- Forced mismatch (S5C_WRAP_SMOKE=1, S5C_SMOKE_POOL_MD5=0…0):
  - It prints `POOL MD5 1944443e… | TF32 FLAGS at the draw {on, on, 'high'}`, then `POOL MD5 MISMATCH: got 1944443eb06534e5d6f4bccbdc3d63fd want 00000000000000000000000000000000 INVESTIGATE`.
  - Then PROVENANCE UNCHANGED, and the wrapper's INVESTIGATE line, exit 8.
  - readout.log has 14 lines, with no SETS, overlap or C_NUM line.
- Normal wrapper readout:
  - `POOL MD5 NOT CHECKED (cpu)`, the shadow at on, after the draws off.
  - SETS line with every overlap 0 (pool rows 4832, shadow 148 × 32).
  - PAIR lines, S5C DONE, PROVENANCE UNCHANGED, S5C OK, exit 0.
  - The provenance grep holds the POOL MD5 and TF32 FLAGS lines.

### What only the GPU can show
- `POOL MD5 OK 718b0b1b…` on the real pool.
- The overlap counts on that pool (the SETS line). These are the first ever computed against the training stream (rev 1.4 L35).
Both come from the first gated run of s5c_readout13_ce_s5, after a fresh check_repro on the node. check_repro's own `POOL MD5` line, bso.main at CE seed 5, K 600, default flags, must also read 718b0b1b.

### Shoulds (WORDING, non-blocking)
- The provenance grep (L67) is anchored at `^`, so the `[   t s] SETS: ... overlaps {...}` line does not reach provenance_readout.txt. It is in readout.log. Adding `SETS:` unanchored would put the overlap counts in the provenance.

### Verdict on staged code_r17
Musts 1–4 of a38ec81 are met:
1. Pool and shadow are drawn at the replay's flags, and F/D/B/S stay at off.
2. The pool md5 is checked against the rev 1.4 pin, with an INVESTIGATE stop and exit 8 before any reading. Neither route of must 2 needs a fresh replay: theory chose the contract pin.
3. The provenance grep holds the POOL MD5 and TF32 FLAGS lines.
4. The wrapper ran end to end on CPU.
The bso.py helpers it calls passed in TF32POOL_code.md, and no line traces to none.
Code_r17: PASS. Sign at the install HEAD: the RUN line and runs= are unchanged; the USES md5s and the bench tree change; first run a fresh check_repro on the GPU node.
CODE: PASS

## Code review, rev 1.5, held/S5COMMON/code_r01/ (diff md5 1af4b3103cf3ca932f857812f1611357) — code expert fork, job 20261214-031726_S5COMMON_code_review_f36d, 2026-12-14
RULINGS: cap = edge of R with the 0.999 guard as a labelled numerical guard (CHARTER §2); obeyed: D3, D6-a, D6-b capped at 0.999 rho^_24, labelled an estimate, "may have left R". No bar: S rows labelled "yardstick". One step only (§8): every outcome line says one step.
Reviewed: s5c_readout.py 19258792, run_s5c.sh d9952865 (MD5SUMS 1af4b310) against contract rev 1.5 (active/inbox/2026-12-14_0219_propose-next_active.md, md5 ac4fb739, committed) and the diff to the installed bench files (91facff1, 27ec5d0f).

Contract "Code" items, each traced:
- Item 1: run_s5c.sh L33-L34 CONMD5 / CONTRACT pin rev 1.5; L56 log text "rev 1.5". DONE.
- Item 2, D3 cap: s5c_readout.py L415-L421 calls oh1.root_R(p64, u3/|u3|, xb, d6.KR) with d6.KR = 24 (d6_onestep.py L65), the same call as D6's cap at L461-L467; r24 = r24/|u3|; L427 caps at RCAP = 0.999. NaN or <= 0 exits 8. AGREES with "the batch root test at K = 24 on the scored batch, with the unit-direction estimate D6 already uses".
- Item 2, record: L411-L414 rho^_32 (d4.rho32_on, order 32, same batch); L432 signed_cap32_would_bind_record = |eta*| > 1.0 rho^_32; L642-L647 prints it. Neither enters out[], C_i or capcnt. AGREES.
- Item 2, cost: L128 C_BASE D3gD = 4.14 + 3.0 + 72.0 = 79.14, D6a 82.1, D6b 84.6, C_NUM 48: 127.14 / 130.1 / 132.6 as the contract's table. AGREES.
- Item 2, labels: CAPF / CAPLAB D3 (L98, L155), D6LAB (L152) verbatim from the Decision block, ROWTAG (L154), run_label s5c_readout15_ce_s5 (L583). No other reader of the renamed meta key rho32 for D3.
- run_s5c.sh L69 grep keeps "D3 RECORD"; L76 prints "S5C SMOKE OK" only for a wrapper-smoke readout that exited 0 (RUN PLAN 1's pass marker); it cannot print on a gated run (WC_SMOKE is refused when GATE is set).
- Unchanged and checked: state pins, seeds, TF32 handling, pool md5 pin, estimator, pair test. d6_onestep.py is 3798cd92, the md5 in bso_S5C/s5c_ce_s5/provenance_replay.txt, which ends S5C REPLAY OK: the gated replay-directory check passes without a new replay.
No diff line is outside the contract's two items and its run plan.

Run (FL30): login05 CPU, 4 threads, scratch clone at HEAD 9d6a116 with the two staged files committed; contract's s5c_smoke15_cpu command with directories under held/S5COMMON/code_review_r01/ (replay then readout). Exit 0, 3 min 36 s: CONTRACT OK (ac4fb739), S5C REPLAY OK, REPLAY DIR OK, D3 RECORD lines in provenance, S5C DONE, PROVENANCE UNCHANGED, S5C OK, S5C SMOKE OK. smoke.log md5 b8301e4f. Cut sizes: no value is read.

WORDING (non-blocking):
- s5c_readout.py L694: the per-half PAIR lines carry neither ROWTAG nor D6LAB, and the D3 RECORD and D4 A3 - A1 lines no ROWTAG; the contract says "Every row carries". Each pair's OUTCOME line and results.json "labels" carry them.
- s5c_readout.py L413-L414: a non-finite or non-positive rho^_32, now a record that enters no score, still exits 8 (the earlier stop kept). It stops loudly; nothing wrong is read.
Not shown by CPU: POOL MD5 OK on the real pool and the GPU memory use (8192 MiB is the contract's estimate).
Verdict: PASS.
CODE: PASS
