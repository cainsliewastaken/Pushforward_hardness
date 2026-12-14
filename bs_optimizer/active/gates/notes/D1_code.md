# D1 — code auditor notes (code_auditor:cam)

## 2026-11-30 — D1 rev 2.6 staged code (code_auditor:cam fork; COORD term 2 brief, sender verified against ROSTER.json at ac1b636)
RULES_AT: 1919c28 HEAD: 6c6bc7d FRAME_DIFF: read
Frame diff read (CHARTER appendix and SWARM_SETUP additions since 1919c28): "R is not the focus" (a rough R wherever R is not the decision's object), "Where code runs" (GPU runs on the emptiest login GPU, one per GPU), "Login-GPU runs as a class" (signed runs ≤ ~1 h), "Approval before the node" (signed RUN PLAN; v6 pending), "Structural vs wording vs code", "Mechanical lines by script", "Reading the theory". None changes the items below.

Scope: staged $SCRATCH/hn_logs/held/D1/code_r26/bench_d1_scale.py md5 431b34c0eab320fed4bd92e794f2e87d (→ bench/d1_scale.py), TRACE.md 7e06a1a5…, RUN.md 7089be11…; smoke held/D1/smoke_r26/ (smoke PID 1027641 exit 0, 77 s; negative test PID 1230580 exit 9). Contract bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md md5 62a588cb2c9641e18a9623e25661e0c6 (= D1_active.md's last CONTRACT, L107; CARRIED 62a588cb roles=closed,knowledge, L102). Installed bench tree a8d7697095071958036aa54d894c582c66a1a51c. My evidence: $SCRATCH/hn_logs/held/D1/code_audit_r26/ (e12_rule1_unit.py 0663ba6e, runline_shape.py f82ab90d, README.md).
DECISION: whether a Muon-direction design derives its scale by O4

### R-H1 / R-H1b: every estimator against the contract (file:line in the staged file)
- d_k, Muon's composite step (contract L14): muon_step L303–341 loads the md5-pinned state (load_pinned L131), rebuilds published Muon by bso.muon_build (bso.py L482; muon.py md5-checked by bso.import_muon L453–461), sets the step-(k+1) rate (bso.muon_set_lr), batch k+1 = pool[kB:(k+1)B]; d = θ_{k+1} − θ_k after opt.step. Same object. The replay (L344–370) uses the same index convention (step k on batch k−1). PASS.
- m^Mu (L15): Muon group buf.lerp(g, 1 − 0.95) then g.lerp(buf_new, 0.95) (L322–324) = muon.py L35–36 (momentum.lerp_(grad, 1−beta); grad.lerp_(momentum, beta)); g cloned before opt.step, which writes p.grad in place (muon.py L36). Aux group exp_avg.lerp(g, 1 − 0.8)/(1 − 0.8^{adam_step+1}) (L325–328) = muon.py L131–133 with step incremented before the update; bso.AUX_BETAS = (0.8, 0.95) (bso.py L447), and adam_step == k is checked and printed (`adam_step_equals_k`). Labelled "[stand-in for Theorem 10's conditional-mean ḡ; M-a fixed-β]" (MEM_LABEL). PASS.
- m^SOAP, u_SOAP (L16, L23): F20's m.pt and d_soap, md5-pinned (SOAP_FILES L54–60, contract L78). PASS.
- G_B, G_D, g·u (L17): forms() L236–257 builds per-sequence Σ_t dz_uᵀ H_ℓ dz_v / T with H_ℓ t = p⊙t − p(pᵀt) and g_i·u = Σ_t (softmax − onehot)·dz_u / T from JVPs; mean over sequences = uᵀGu / g·u, the same G as stepgap.Gv; label G_LABEL "[truncation: CE loss to order 2 …, DESIGN L78]". PASS.
- η*_B, η*_m, η*_D (L18; DESIGN O4): readout1 L453 −m·u/uᵀG_Bu, −m·u/uᵀG_Du, −g_D·u/uᵀG_Du. SE_η: η*_B 0 (batch-only), η*_m delta on uᵀG_Du only, η*_D the ratio delta method with the per-sequence covariance (L456–461), labelled first order and used only where r_η ≤ r_max (E12 (c)1(i)). PASS.
- ρ̂₃₂ (L12, L80): rho32 L284–300: series.taylor to order 32 along u/|u| on batch k+1, stacked orders 0..32 (the same convention as oh1.py L606–607), rootR.radius imported (rootR.py L33), divided by |d_k| = units of d_k as L12 states; RHO_LABEL names it "[truncation: finite K = 32, batch-only] … never 'inside R'". On the unit direction the installed rootR (squared norms) is safe for about 2e-7 ≲ r ≲ 1e6 (my D6 check, same function); the smoke's unit-direction radius is 3.615 × |d| 5.861 ≈ 21, well inside. NaN, ≤ 0 or ±inf ρ̂ → STOP INVESTIGATE, state not scored (L467–470); negative test fired (neg_nanrho.log line 5, exit 9; YFORCE_NAN_RHO refused outside smoke, L87). +inf is stopped as INVESTIGATE rather than labelled "no edge": conservative, never "inside". After RHOFIX-B2 installs, rootR.norms changes only where the old value was not finite: re-sign then is "paths changed, values equal where finite". PASS.
- Cap and labels (L18, L30; owner ruling on the 0.999 guard): cap = 0.999·ρ̂₃₂ (L471), every η and s_A at or above it flagged "cap-set (at 0.999 rho_hat_32): left R or unclassified" (L474–481); no result is read from the 0.999 factor. PASS.
- s_A (L18): stepgap.line (stepgap.py L137–141) = argmin of the real loss on A over a 25-point log grid on [1e-4·cap, cap]; grid top → cap-set. It is a grid stand-in for the line optimum with spacing ×1.47; for a quadratic line this understates Dn by at most ~4% of the decrease, far inside the decision's factor-2 precision (L55), but the code does not name it as a stand-in (should S2).
- Dn, N, Z (L26–27; E12 (a)1, (d)): dec() L486–498 per-sequence ΔL_F on F (independent of u, the η's, s_A and batch k+1: own generators, main L823–826), N = dec(s) − dec(1), Dn = dec(s_A) − dec(1), Z_i = N_i − 0.5·Dn_i, all per sequence. e12_resolve L383–392: D̄n > 0, ≥ 2 SE, ≥ 1e-4 → resolvable; resolved negative reported separately; else unresolved. e12_point L395–399 for η*_B. PASS.
- Band rule (L28; E12 (c)): e12_band L402–443: r_η > r_max = √0.1 → indeterminate; a, b, c = η̂ ∓ 2SE_η clipped to [0, cap] and flagged; b ≥ cap → indeterminate (c)4; h → 0 → indeterminate (C3); above iff Z(a), Z(b), Z(c) ≥ 2 SE each; below iff Z(a), Z(b), Z(c), T_R, T_L ≤ −2 SE each, T_R = Z(b) + (Z(b) − Z(a))h_R/h_L, T_L = Z(b) + (Z(b) − Z(c))h_L/h_R, each a per-sequence contrast with its own SE (C2); t₂ = ½N''SE_η² from the 3-point second difference = ⅛[ΔL_F(c) + ΔL_F(a) − 2ΔL_F(b)] for the unclipped symmetric band (E12 (c)5; printed as a signed mean, the contract writes |·|: wording), "n/a (clipped)" when clipped; shape on A printed for a counted "below". Matches E12 (c)1–5 and the contract's D1 instance. My unit test (e12_rule1_unit.py) exercised the untested "below" path: concave and convex below → "<0.5"; a concave tent with Z(b) > 0 → indeterminate; clipped at the cap → "<0.5", t₂ "n/a (clipped)", h_R = 0.03; band centre at the cap → indeterminate; r_η 0.4 → indeterminate; T_R equals the hand value to the noise term. PASS.
- Rule (1) order (L32–38): rule1 L557–586: (u) step 1, (a), (b-mem), (b-op), (c), (u) step 6, the (u) step printed; (a) counts η*_B "above" including a both-cap-set η*_B (L30: "It counts for (a)") and needs N(η*_B) not resolved negative at ≥ 5 of the 6 states (investigated states count as not met: conservative). **FAIL (fix 1):** the cap-set exclusion for (b-mem), (b-op) and (c) (`nob`, L561) drops a state when ANY of the three arms is both-cap-set; contract L30 excludes a state from a branch "only if [an] R in their condition is cap-set". With η*_B both-cap-set at two late states (s_A at the grid top and η*_B ≥ cap, a realistic combination) and R(η*_D) "below" at all three, the code returns "(u) step 6" where the contract gives "(c)" (e12_rule1_unit.py; the same records with no cap-set give "(c)"). Fix: per branch, exclude a state only if an arm in that branch's condition is both-cap-set ((b-mem): η*_D, η*_m; (b-op): η*_m, η*_B; (c): η*_D).
- Readout (2) (L39–47): per quarter q of D (4 × 256, disjoint, L700–707): G_μ,q via stepgap.cg under `restricted` (sg.Gv rebound to P_μ G P_μ on the quarter's data and restored in __exit__, L590–600; the Tb pattern I passed), rhs = P_μ m^X projected (make_project, scale_term=False, keep = μ), d_m,q at 1000 iterations with Φ₁ at 64/250/1000, true residual and f̂ = [Φ₁(d_250) − Φ₁(d_1000)]/(−Φ₁(d_1000)) (solve L602–638); c²_op,q = (uᵀGd)²/(uᵀGu·dᵀGd) on the quarter with u and d masked to μ (cos2_on L641–645) = cos²_{G_μ,q}(P_μu, d_m,q). Point estimate = quarter mean, SE = sd/√4 (L709–711). Gate: a k counts iff all 8 quarter solves have true residual ≤ 0.1 and f̂ ≤ 0.1 (rule2_k L748, contract L44; the true residual is the strict reading of "CG relative residual"); record solves d_m^full and d_ref on full D print their gates and gate nothing. V₂,q, V_½,q paired per quarter, c²_SOAP resolved first, additive CG band, Q_op readout only; rule (2) order (u2), (op-Mu), (op-SOAP), (same), (u2) (rule2 L770–788) = contract L48–53. PASS (Q_op's delta SE ignores the quarter covariance, E12 (a)3: label it, wording W2).
- Operator flop printout (L54): op_cost L648–663, FL1's method, labelled "different trajectories", no rule reads it. PASS.
- Stop markers (RUN PLAN): non-finite scored loss → "left R or unclassified", + INVESTIGATE when s ≤ ρ̂₃₂/2 (L493–497); non-finite diagnostic → INVESTIGATE (L540–542, L723–725); replay mismatch → REPLAY DOES NOT REPRODUCE (L818–819); exit 9 and no pass marker on any stop (L863–868). PASS for scale/ehat; see fix 2 for repro.

### The coordinator's open points
- (i) Inline E12: acceptable now. The inline functions equal E12 (a)1, (a)3–4, (c)1–5, (d), (e) as cited by the contract (checked above and by unit test). There is no shared module yet (held/D3/code_r33/bench_measerr.py does not exist), and D4 rev 2.2's inline set (e12_crossed/e12_resolve/e12_side) has no band rule to compare; one consistency difference with D4: D4's e12_resolve applies the 1e-4 floor to "resolved negative" too, D1's does not (record label only; neither counts). **FAIL (fix 4):** RUN.md L12 and TRACE L3 make "the shared bench_measerr replaces the inline E12 functions at install" a precondition: an unaudited code change at install. The audited inline file is what installs; the later swap to `import measerr` is a code change that needs my delta audit and the theory master's R-H1b on the installed module. Remove the precondition.
- (ii) The "below" branch: it decides (b-mem) and (c), and the smoke did not exercise it. I tested the decision logic myself on CPU (above): no forced GPU or CPU smoke is required for the decision code. What stays untested end to end is shapef (three seq_losses on A) and its log line, a crash-only risk, not a silent one. Should S3: add e12_rule1_unit.py's cases to the smoke.
- (iii) For tm5 (flag, not decided here): the block projector removes only the within-μ symmetry nulls (lin_proj on μ tensors, q/k and v/o Sylvester nulls; θ_S dropped because it lies outside μ); a quarter's own data nulls of G_μ,q are not removed. What depends on it: only whether the true-residual gate (≤ 0.1) passes. c²_op,q itself is unaffected by any null component of d_m,q, because uᵀG d and dᵀG d both annihilate null(G_μ,q); a rhs with a data-null fraction φ leaves a residual ≥ φ, so φ > 0.1 fails the gate, the k does not count and rule (2) goes to (u2): conservative, not a silent wrong value. The removed fractions are printed (H1 block, record full-E9).

### Wrapper, provenance, RUN lines, compute
- **FAIL (fix 2):** repro mode returns 0 from inside the try (L821) after printing "D1 REPRO OK" (L817), before the finally's provenance check; a changed provenance would still exit 0 with the pass marker (my D3/D4 finding). Print the pass marker and set rc by the same rule as the other modes (after PROVENANCE UNCHANGED).
- **FAIL (fix 3):** no wrapper and no in-script check that the session's check_repro passed (R-H13; my D6 fix 1): bench_tree_clean is recorded (provenance L791–801) but never enforced, and REPRO_LOG is never verified. Either a run_d1.sh wrapper on the installed machinery (repro_ok.sh "$REPRO_LOG", clean scoped tree at start and end, md5s, PROVENANCE UNCHANGED, exit codes propagated, as run_d6.sh 3ff2f334) or, in d1_scale.py's real modes, abort unless bench_tree_clean at start and `repro_ok.sh "$REPRO_LOG"` exits 0.
- **FAIL (fix 5):** RUN.md's lines do not pass the installed gate: the format is "RUN D1 <label> | …" (not column-0 `RUN: <label> | <command>`), pass/stop text sits inside the command, `YBENCH=<bench>` is a placeholder and `<…>` is refused as shell metacharacters (parse_cmd), the entry is `python -u bench/d1_scale.py` (not the shifter form with a bench basename), and YBENCH is read by a bench sys.path line (L73), so any command setting it is refused (runline_shape.py). The corrected form passes parse_cmd/cmd_shape: `YLOSS=ce YSEED=5 YDEV=cuda YMODE=<repro|scale|ehat> YOUT=$SCRATCH/hn_logs/bso_D1/<label> shifter --image=nersc/pytorch:26.01.01 python -u d1_scale.py` (or `./run_d1.sh …` if fix 3 adds a wrapper). Should S1: drop L73 (`sys.path.insert(1, os.environ.get("YBENCH", HERE))`): unneeded, and an env-controlled import path. d1_smoke_cpu is a login-CPU smoke (CUDA_VISIBLE_DEVICES may not be set in a gated command): it stays outside the RUN lines; it is done (exit 0).
- Proposed RUN lines after fixes 1–5 (not yet column-0, since a wrapper may change the entry): d1_repro, d1_scale, d1_ehat in that order, each started only after the previous exits 0 with its pass marker (queue with after= until gate v6).
- Should S4: the replay criterion is max |diff| ≤ 1e-6 absolute (L815–819), the contract's RUN PLAN says "to 1e-6 rel": the absolute test is the stricter one here (fails safe); state it in the contract or the code label. Should S5: check the contract md5 at runtime (YCONMD5 or a hash of the CONTRACT path, as OH1). Should S6: print torch.cuda.max_memory_allocated per mode: GPU memory on a shared login GPU is unmeasured (the CPU smoke ran at cut sizes); d1_repro is the first GPU run and should print it.
- Cost: contract ≈ 1.7e14 flops, ≈ 35 min wall on one GPU (L94–101), inside the login-GPU class (≤ ~1 h); the smoke counted 5.6e10 flops at cut sizes. OK.
- Wording: W1 the module docstring (L2–3) still names rev 2's contract (71156bec); W2 label Q_op's SE "ignores the quarter covariance (E12 (a)3)"; W3 t₂ printed signed where E12 (c)5 / contract L28 write |·|; W4 contract L81 says the code reuses a1s3_split.py and tb_split.py, the code reuses bso.muon_split and its own forms (same objects).
- Should S2: label s_A "[stand-in: 25-point log grid on A, spacing ×1.47; Dn understated by ≤ ~4% for a quadratic line]".

USES: d1_scale.py yardstick_seq.py stepgap.py series.py rootR.py bso.py diag.py repro_ok.sh check_repro.sh
QUOTE: bs_optimizer/bench/rootR.py | per-order 2-norms of a (K, ...) coefficient array, float64
CODE: FAIL
Required fixes: (1) rule (1)'s cap-set exclusion per branch condition (L30); (2) repro mode's pass marker and exit code after the provenance check; (3) a wrapper or in-script enforcement of a clean tree and repro_ok.sh on REPRO_LOG; (4) no measerr swap at install (the swap is a later code change with its own audits); (5) RUN lines in the gate's form (shifter entry, bench basename, no YBENCH, no placeholders, column-0 `RUN: <label> | <command>`). Shoulds S1–S6 and wording W1–W4 above. SIGN after install, tm5's R-H1b, and a delta check of fixes 1–5.

## 2026-11-30 — D1 delta audit, code_r26b (code_auditor:cam fork; COORD term 2 brief, sender verified against ROSTER.json at 4b705bd)
RULES_AT: 1919c28 HEAD: 97bf180 FRAME_DIFF: read
Frame changes since my last D1 read (CHARTER/SWARM_SETUP appendix: derive-don't-recombine, where GPU code runs, cheaper calibration, rankings not results, per-step causes first, WHY-OPEN tests, admins propose tasks, closed admin moves work back) touch no code-audit item of D1.

Scope: staged $SCRATCH/hn_logs/held/D1/code_r26b/: bench_d1_scale.py md5 5227b20f2ef8e00ba321a21f090f6f4a (→ bench/d1_scale.py; was 431b34c0), run_d1.sh 72efc54e434c1c72af90b689452c19c8 (→ bench/run_d1.sh, new, mode 755 in staging), TRACE.md a132272d6fb248428976401aca74f76d, RUN.md 98d14a3b8f9a13cf635e3552ddb9bf9c; smoke held/D1/smoke_r26b/. Contract bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md md5 62a588cb2c9641e18a9623e25661e0c6 (verified). Installed bench tree a8d7697095071958036aa54d894c582c66a1a51c. My evidence: $SCRATCH/hn_logs/held/D1/code_audit_r26/unit_new.out (e12_rule1_unit.py rerun on 5227b20f, CPU, PID 1070328, exit 0) and rl.py (RUN lines through gate_check's RUNLINE/parse_cmd/cmd_shape/entry_of).

Fix 1 (cap-set exclusion per branch) — FIXED. Contract L30: "(b-mem), (b-op) and (c) count a state only if no R in their condition is cap-set." bench_d1_scale.py L565–566: nob(pool, arms) excludes a state only if an R among that branch's arms is both_cap_set; L578/580/582 pass ("eta_D","eta_m"), ("eta_m","eta_B"), ("eta_D",) — exactly each branch's condition; L570–572 print the excluded states per branch. My earlier test (η*_B both-cap-set at the late states, R(η*_D) below) now gives "(c) keep Muon's scale" where 431b34c0 gave (u) (unit_new.out). The smoke's self-test rule1_selftest (L811–833; 3 cases incl. this one, all OK in smoke_r26b/smoke.log) runs only under SMOKE.
Fix 2 (REPRO OK before provenance) — FIXED. main() L883–916: the replay result is logged as "replay 150 -> 160 reproduces" (L890); the pass marker "D1 REPRO OK" is printed only after the finally-block's provenance compare (L897–902) and only when no STOP and no "PROVENANCE CHANGED" flag (L910–914), else rc = 9. A replay over 1e-6 abs goes to stop() (L892) → rc 9, no pass marker; any exception propagates after the finally block (python exit 1, no pass marker).
Fix 3 (clean tree, REPRO_LOG enforced) — FIXED by run_d1.sh (audited in full below). Tested by the worker on a clone: dirty bench → "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes" exit 3 (dirty_out_provenance.txt L27); clean clone → TREE CLEAN then ABORT at repro_ok (log older than the last bench commit) exit 3 (clean_out_provenance.txt L25–26).
Fix 4 (no "swap to measerr at install" precondition) — FIXED: RUN.md L3 and TRACE.md L3 install the inline E12 functions as they are; a later swap to the shared module is a separate code change with its own audits.
Fix 5 (RUN lines failed the gate) — FIXED: three RUN lines, entry ./run_d1.sh, no placeholder, no YBENCH, no PYTHONPATH; rl.py: d1_repro, d1_scale, d1_ehat → "shape OK | entry run_d1.sh" under the installed gate_check's parse_cmd/cmd_shape (bench_files incl. run_d1.sh, d1_scale.py). YBENCH and its sys.path line are gone (diff L74 removed); the only sys.path target is HERE (the script's directory, bench). Live gate_check D1 d1_repro --cmdstr refuses only on: code note last CODE FAIL (this section supersedes it), active note without RUN lines, no BENCH_TREE (written at the SIGN after install) — expected.
tm5 wording: W-T3 applied (t2 printed signed with |t2|, L439–440); W-T1 projector note (L171–172, L702) and W-T2 3-point shape print labelled "record only; the shape hypothesis is the contract's" (L510–516) applied. My S2 (A-grid stand-in label, L479–480), S4 (repro criterion 1e-6 ABSOLUTE, L888), S6 (GPU max memory printed, L905–907), W2 (Q_op readout ignores quarter covariance, L765–766) applied.

run_d1.sh 72efc54e (new; compared with run_d6.sh 3ff2f334, passed): set -u; usage checks (YMODE ∈ repro/scale/ehat, YLOSS=ce, YSEED=5, YOUT new, provenance file new: exit 2/3); provenance START (HEAD, branch, `git status --porcelain` of SCOPE = bs_optimizer/bench + the pinned contract, md5s of FILES, contract and muon.py, REPRO_LOG); clean scoped tree else ABORT exit 3 (L54); `RO=$(./repro_ok.sh "$REPRO_LOG") || abort` (L56; REPRO_LOG from the runner, else the newest check_repro log of this host, which repro_ok.sh then validates in full); contract committed, equal to HEAD and md5 62a588cb (L58–60); muon.py pinned 94073fa1 (L61); runq lock owner = this host and this PID as runq's child (L63–65), else ABORT; scale/ehat: the repro provenance must end with "D1 OK" and list the same d1_scale.py md5 (L67–72); smoke switches and size overrides unset (L74: YFORCE_NAN_RHO, YN, YNF, YNA, YCGIT, YSNAPS, PYTHONPATH); `timeout 50m shifter --image=nersc/pytorch:26.01.01 python -u d1_scale.py` (L75; contract ~35 min); RC recorded; END provenance; provcmp (HEAD, branch, scoped diff, no bench/pinned commits since start) via PIPESTATUS (L80) → exit 5 on change; RC ≠ 0 → exit 6; "D1 OK" only after both (L81–82). No pkill, no background children, no PID kills. YDEV: exported default cuda; d1_scale.py exits if YDEV differs from the device it picked (L84–85). PASS.
Shoulds (non-blocking): S7 add diag.py (imported by stepgap.py L31) to run_d1.sh FILES and to provenance()'s md5 list (L806–807) — the scoped git diff already covers it; S8 YD1REPRO (L25) lets the environment point scale/ehat at another repro directory (it must still end "D1 OK" with the same d1_scale.py md5): no RUN line sets it; drop it or name it in the RUN lines.

Radius: d1_scale.py uses the installed rootR on the unit direction (smoke ρ̂₃₂ 3.615); same safe range as D6's analysis (≈2e-7 ≲ ρ̂ ≲ 1e6); NaN or ≤0 → STOP INVESTIGATE exit 9 (smoke_r26b/neg_nanrho.log L5). When RHOFIX (variant B + B2) installs, the re-sign needs only "values equal where finite" (RHOFIX_code.md B2 section).

USES: run_d1.sh d1_scale.py yardstick_seq.py stepgap.py series.py rootR.py bso.py diag.py repro_ok.sh check_repro.sh
RUN lines (final; for the active note and the code SIGN after install; queue d1_scale and d1_ehat with after= on the previous label until gate v6):
RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
QUOTE: bs_optimizer/bench/repro_ok.sh | the one verifier of a check_repro.sh log (v5.1, G1 2026-11-30; code auditor 3
CODE: PASS
Sign after install (d1_scale.py 5227b20f, run_d1.sh 72efc54e at mode 755): BENCH_TREE and the SIGN with runs= over these three lines are written then; tm5's R-H1b on 431b34c0 stands for the unchanged quantities, and the fix-1 change is the contract's own L30 rule.

## SIGN at the installed tree (code auditor fork of cam, 2026-11-30)
RULES_AT: 1919c28 HEAD: 79324d2 FRAME_DIFF: read
Frame diff 1919c28..HEAD read (CHARTER appendix and SWARM_SETUP additions of 2026-11-30: structural vs wording vs code, approval before the node, login-GPU runs as a class, one pass per directory, structural changes after a pass with CARRIED lines, MACHINERY workers, mechanical lines by script, the theory is the novel part, where code runs, cheaper calibration, rankings are not results, per-step causes first, every open why gets a test, admins propose tasks); none changes what this code audit checks.
Install check (commit a97b558): bench/d1_scale.py and bench/run_d1.sh are byte-identical to the audited staged files $SCRATCH/hn_logs/held/D1/code_r26b/bench_d1_scale.py (md5 5227b20f2ef8e00ba321a21f090f6f4a) and run_d1.sh (72efc54e434c1c72af90b689452c19c8); run_d1.sh mode 755; HEAD:bs_optimizer/bench = 531247743e81420f19b256587e5993bd40eff5e7; the bench working tree is clean. The installed name is d1_scale.py and every reference uses it: run_d1.sh L26 (FILES list), L69-70 (md5 of d1_scale.py checked in the repro provenance), L75 (shifter python -u d1_scale.py); the RUN lines enter through ./run_d1.sh. No reference to bench_d1_scale.py remains in the installed files.
B2 (rootR 9cdfc153, installed in the same commit): d1_scale.py rho32 (L285-301) calls rootR.radius on the order-32 coefficients along u/|u| and rescales by |u|; rootR.radius = rootR.norms + rootR.radius_from_norms, and rootR.norms now uses variant B's ssq_safe. The RHOFIX B2 audit (RHOFIX_code.md, B2 section) lists D1 code_r26 among the staged consumers that import rootR.radius and showed rootR.norms equal to the installed version to rounding wherever finite, so D1's radius values are unchanged where finite and its NaN/≤0 handling (INVESTIGATE, exit 9) is untouched. Nothing else D1 uses changed in a97b558 (bso, yardstick_seq, series, stepgap, diag, repro_ok.sh, check_repro.sh unchanged).
Contract: CONTRACT bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md, md5 62a588cb2c9641e18a9623e25661e0c6 (verified; equals D1_active.md's last CONTRACT and its CONSOLIDATED ALL_FOUR_PASS SIGN). tm5's R-H1b PASS (D1_theory.md) covers the theory quantities; my delta on code_r26b (above) is CODE PASS with all 5 fixes.
Active note: D1_active.md has no column-0 RUN lines yet; its last R-H00 SIGN (on 62a588cb) has no runs= field. The gate needs the active note to hold exactly the same RUN-line set as this note and the active R-H00 SIGN to carry runs= of that set (for am3).
Gate format (for the coordinator): this note's committed line 71 ("SIGN after install (d1_scale.py ...") starts with "SIGN" at column 0 without the SIGN format, so gate_check refuses the whole note as "malformed or indented SIGN line" until that prose line is reworded (e.g. prefixed "Note:"); it is my role's own prose, a format fix, not a verdict change.
Rubric items: R-H1 and R-H1b (same estimator objects as audited; rootR.radius inherited from the audited B2), R-H3 (order 32 a parameter, as before), R-H10 (runs through run_d1.sh and runq with the gate; login GPU class), R-H13 (repro step d1_repro first; repro_ok.sh enforced by run_d1.sh).
USES: run_d1.sh d1_scale.py yardstick_seq.py stepgap.py series.py rootR.py bso.py diag.py repro_ok.sh check_repro.sh
RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
QUOTE: bs_optimizer/bench/rootR.py | per-order 2-norms of a (K, ...) coefficient array, float64
BENCH_TREE: 531247743e81420f19b256587e5993bd40eff5e7
CODE: PASS
SIGN gate=D1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=62a588cb2c9641e18a9623e25661e0c6 bench_tree=531247743e81420f19b256587e5993bd40eff5e7 runs=958f423bcd604b08fa57512c5b25d40c items=R-H1,R-H1b,R-H3,R-H10,R-H13

## Code auditor (cam fork), 2026-11-30: v6 SIGN at bench tree 564d49f0 (gate v6 rev4 installed: gate_check.py ae51ac1b)
RULES_AT: 1919c28 HEAD: 085d8d7 FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER and SWARM_SETUP appendix rules of 2026-11-30 (structural vs wording vs code, CARRIED, mechanical lines, login-node GPUs, one login node, approval before the node, machinery workers); none changes D1's code verdict.
Tree diff 531247743e81 → 564d49f0: only gate_check.py (machinery; v6 rev4 install). d1_scale.py 5227b20f and run_d1.sh 72efc54e are unchanged and byte-identical to the code_r26b files my delta audit passed (R-H1, R-H1b with tm5's trace, R-H3, R-H10, R-H13 verdicts above stand).
runs= under v6: computed with the installed gate's own run_lines / plan_lines / runs_md5 over the committed D1_active.md (3 RUN lines d1_repro, d1_scale, d1_ehat; PLAN, PASSMARK lines included) = bcec6e9bfb4da818ac03b484faabbdcb, equal to am4's R-H00 SIGN (D1_active L163). The code note's RUN lines (below, as in the active note) are the same set.
Walk analysis (v6 used_files, literal): from run_d1.sh it finds 35 non-machinery bench files. D1 really executes or reads 8: run_d1.sh runs `shifter … python -u d1_scale.py` (run_d1.sh L75); d1_scale.py imports yardstick_seq, stepgap, series, rootR, bso (L77–81); stepgap imports diag; no subprocess/exec/importlib/runpy of a bench file in any of them (grep; d1_scale's subprocess calls are git only, L801–802). The other 27 are reached only through names in comments or docstrings: run_d1.sh L3 "built on run_d6.sh" → run_d6.sh → d6_onestep.py, oh1.py, run_tb.sh …; d1_scale.py L170 "a1late.py L323-395 … copied", L288 "p1_rough.py k32", L595 "tb_split.py `restricted`"; bso.py L483 "muon_replay.py" → sweepM.sh → sweepA3.sh, sweep0b.sh …; oh1.py L151/L161 → mse_gap_*; a1late.py → a1late_state, a1s1a, a1s3_split, a1s1b_red (import, but a1late.py itself is not run by D1). None of the 27 is executed or read by D1. They are declared below only because v6 refuses any walked file not in USES; over-declaration is harmless (it binds those files to this tree, so a later change to any of them asks for a D1 re-sign). Machinery (repro_ok.sh, check_repro.sh, gate_check.py, runq.sh) is not in USES, as v6 requires.
Should (provenance, non-blocking): run_d1.sh's provenance list (L26 FILES=…) omits diag.py, which D1 imports through stepgap; add it at the next code change so the run log carries its md5.
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py d1_scale.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
DECISION: whether a Muon-direction design derives its scale by O4
QUOTE: bs_optimizer/bench/run_d1.sh | FILES="run_d1.sh d1_scale.py repro_ok.sh gate_check.py check_repro.sh bso.py yardstick_seq.py stepgap.py series.py rootR.py runq.sh"
BENCH_TREE: 564d49f0fada5d63d93d4ed66712156013543f1f
CODE: PASS
SIGN gate=D1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=62a588cb2c9641e18a9623e25661e0c6 bench_tree=564d49f0fada5d63d93d4ed66712156013543f1f runs=bcec6e9bfb4da818ac03b484faabbdcb uses=fbb23070171d31eb51fcb8488b528266 items=R-H1,R-H1b,R-H3,R-H10,R-H13

## Delta audit, run_d1.sh r26c mkdir fix (code auditor fork of cam, 2026-11-30)
RULES_AT: 1919c28 HEAD: 7051154 FRAME_DIFF: read
Scope: $SCRATCH/hn_logs/held/D1/code_r26c/run_d1.sh b7b86967 (mode 755), diff run_d1.r26b_to_r26c.diff 75573bae; d1_scale.py unchanged (staged bench_d1_scale.py = installed d1_scale.py = 5227b20f). Trigger: D1's first GPU run (log $SCRATCH/hn_logs/node/d1_repro.log) failed with exit 6 because run_d1.sh wrote ${OUTD}_provenance.txt into $SCRATCH/hn_logs/bso_D1/, which nothing created; my earlier delta passed the wrapper without checking this (FL29, an audit miss of mine).
Diff: the only change is one added line after the two "exists" aborts, `mkdir -p "$(dirname "$OUTD")"` with an abort (exit 3) if it fails. Nothing else changed; the RUN lines (`./run_d1.sh` with YLOSS, YSEED, YDEV, YMODE, YOUT) are unchanged in name and arguments, so their gate shape is unchanged.
Every write path, fresh run (nothing under $SCRATCH/hn_logs/bso_D1/), in order of first write:
1. ${OUTD}_provenance.txt, first written at L53 (`> "$P"`), then appended by tee at L54-83: parent = dirname(OUTD), created at L20 before L53. PASS.
2. ${OUTD}.log, written by the L76 redirect: same parent, exists by then. PASS. It is not itself guarded by an exists check, but every run writes $P at L53 before L76, so a leftover .log implies a leftover $P, and L19 aborts first.
3. $OUTD/ and $OUTD/tensors/, created by d1_scale.py L102 `os.makedirs(os.path.join(OUT, "tensors"))` (creates OUTD; d1_scale.py itself exits if OUT exists, L72): PASS.
4. $OUTD/results.json.tmp and results.json (d1_scale.py L122-124, after L102) and $OUTD/tensors/d_m_<k>.pt (L541): inside the dirs made at L102. PASS.
5. Reads only: ${REPRO_DIR}_provenance.txt for scale and ehat (L69-71); the pinned states, contract and muon.py. No other file is written (grep of d1_scale.py for open/makedirs/torch.save/json.dump/os.replace).
The exists aborts still protect earlier output: L20 creates only the parent (bso_D1), never OUTD, so L17/L19 and d1_scale.py L72 still refuse an existing YOUT or provenance file.
Test (scratch git repo and fake SCRATCH, CPU, pid 1033130, seconds; run_d1.sh lines 9-30 verbatim; only the external checks stubbed: repro_ok, the contract/muon md5 pins, the runq owner, and shifter replaced by a stub d1_scale.py that mimics its makedirs and writes):
- run 1, repro, with bso_D1 absent: rc 0, D1 OK; it created bso_D1/, d1_repro_provenance.txt, d1_repro.log, d1_repro/results.json and d1_repro/tensors/.
- run 2, same YOUT: "ABORT: ... d1_repro exists (never overwritten)", rc 3.
- run 3, scale, on the repro's D1 OK: rc 0.
- scale rerun with its dir moved away but the provenance file left: "ABORT: ... d1_scale_provenance.txt exists", rc 3.
- An unwritable bso_D1/: rc 6, no D1 OK printed (the run fails, not silently).
The scratch was deleted afterwards.
Should (non-blocking): (S1) L53's write to $P is not checked; a failure there is caught only later, at L76 (rc 6). Add `|| exit 3` after L53. (S2) A YOUT with a trailing "/" would put $P inside OUTD; the gate-bound RUN lines have none, so stripping a trailing "/" from YOUT is defensive only.
QUOTE: bs_optimizer/bench/run_d1.sh | [ -e "$OUTD" ] && { echo "ABORT: $OUTD exists (never overwritten)"; exit 3; }
CODE: PASS
Sign at the new tree after install, with the USES line (run_d1.sh's md5 changes, so the bench tree and uses= change).
End-to-end CPU run (standing requirement FL30), same delta. The wrapper ran on CPU with the real d1_scale.py (5227b20f) at smoke size, in a scratch clone of the repo at HEAD bc7c819, with fresh empty output folders under the scratchpad.
- Patches to the staged r26c run_d1.sh in the harness only, each needed because the real check needs the GPU node or the gate: repro_ok stubbed; runq owner stubbed; YMODE=smoke admitted (the wrapper refuses it on purpose); size variables not unset; the smoke skips the repro-provenance check (that check needs a GPU repro run, and the stubbed test above covered it); timeout 9 min. The path lines (L16-L20) are verbatim.
- Run: login05, pid 1228493, 18:29:09-18:30:18, `env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=8 YMODE=smoke YOUT=<fresh>/bso_D1/d1_smoke ./run_d1.sh`; rc 0, "D1 SMOKE OK [SMOKE: not usable]", PROVENANCE UNCHANGED, D1 OK, no STOP or INVESTIGATE line.
- Written, starting from an empty folder: bso_D1/, d1_smoke_provenance.txt, d1_smoke.log, d1_smoke/results.json, d1_smoke/tensors/d_m_150.pt.
- A rerun with the same YOUT aborts with "exists (never overwritten)", rc 3. No PIDs are left over, and the scratch was deleted.
- An earlier attempt (pid 1189212) aborted, as designed, at the repro-provenance check for a non-repro mode; that is why the harness skips it for the smoke.
No step writes into a folder a later step requires empty:
- each step (repro, scale, ehat) has its own YOUT, created by d1_scale.py itself (L102) and required absent only by that step;
- the shared parent bso_D1/ holds only per-step files named after each step's own YOUT (<YOUT>.log, <YOUT>_provenance.txt), and no step requires it empty;
- scale and ehat only read the repro step's provenance file, and d1_scale.py reads only the pinned states under $SCRATCH (bso_A1s1a_pilot, bso_A1s3_r1), never another step's output.
D6's failure (logs written into the replay's states folder) has no analogue here.

## Code SIGN at bench tree 8ecc4b23 (run_d1.sh mkdir fix installed), 2026-11-30 (code_auditor:cam fork)
RULES_AT: 1919c28 HEAD: 0e48da5 FRAME_DIFF: read
Evidence: commit 5e1c8aa installed run_d1.sh b7b86967 (mode 755), byte-identical to $SCRATCH/hn_logs/held/D1/code_r26c/run_d1.sh, the mkdir fix passed in the delta section above (committed e095486, with an end-to-end CPU wrapper run). The bench tree diff 564d49f0 -> 8ecc4b23 is run_d1.sh only (+1 line, L20: mkdir -p of the parent of YOUT after both "exists" aborts); d1_scale.py is unchanged (5227b20f). Recomputed with the installed gate v6 rev4's own functions: the literal walk over D1's three RUN lines finds no bench file outside the USES set below (the added line names no bench file), so USES is unchanged (35 files; v6's uses= digest hashes the sorted file names, so it is unchanged too); run_lines(active) equals run_lines(code), and runs= over the committed D1_active.md with its PLAN/PASSMARK lines is unchanged; the contract is still rev 2.6 (62a588cb2c9641e18a9623e25661e0c6). Frame diff since 1919c28 read (process rules on housekeeping, run plans, login-node GPUs; nothing touching this sign).
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py d1_scale.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
QUOTE: bs_optimizer/bench/run_d1.sh | mkdir -p "$(dirname "$OUTD")" || { echo "ABORT: cannot create $(dirname "$OUTD")"; exit 3; }
BENCH_TREE: 8ecc4b23f3a2172ecdeff12a21c5121474390a83
CODE: PASS
SIGN gate=D1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=62a588cb2c9641e18a9623e25661e0c6 bench_tree=8ecc4b23f3a2172ecdeff12a21c5121474390a83 runs=bcec6e9bfb4da818ac03b484faabbdcb uses=fbb23070171d31eb51fcb8488b528266 items=R-H1,R-H1b,R-H3,R-H10,R-H13

## Tree re-sign at 1d8de9de, code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: fb8f966 FRAME_DIFF: read
Evidence: commit c12b9e2 moved the bench tree to 1d8de9de (installed wrap_common.sh, P7i2 r16, run_d6.sh r46d, S5COMMON r14). run_d6.sh changed (r46d, 64913aa2; in D1's USES only as a comment hit, via run_d1.sh's 'built on run_d6.sh'). New walk hits, all mentions only, none imported or run by D1: measerr.py (d1_scale.py L371 comment 'INLINE COPY: replace by `import measerr`'; D1 keeps its inline E12 copy), d3_scale.py (named in measerr.py's docstring), a5_line.py (named in d3_scale.py's text). Declared; they are now bound. The code this task runs is unchanged and was audited at its last sign; this section only rebinds the tree and the new walk hits.
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py a5_line.py bso.py d1_scale.py d3_scale.py d6_onestep.py diag.py measerr.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p1_rough.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d1.sh run_d6.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
PLAN: d1_repro > d1_scale > d1_ehat
PASSMARK: d1_repro | D1 OK
PASSMARK: d1_scale | D1 OK
PASSMARK: d1_ehat | D1 OK
PLAN: d1_smoke_cpu (login CPU, env CUDA_VISIBLE_DEVICES= YDEV=cpu, θ_150; pass: D1 SMOKE OK; SCORED line + RUNS row before the GPU labels) -> d1_repro (pass: REPRO OK, D1 REPRO OK, then wrapper D1 OK | stop: REPLAY DOES NOT REPRODUCE, INVESTIGATE, ABORT, PROVENANCE CHANGED, exit ≠ 0) -> d1_scale (pass: D1 SCALE OK, D1 OK | stop: INVESTIGATE, ABORT, PROVENANCE CHANGED, exit ≠ 0) -> d1_ehat (pass: D1 EHAT OK, D1 OK | stop: INVESTIGATE, ABORT, PROVENANCE CHANGED, exit ≠ 0). Wrapper prints D1 OK only after exit 0 and an unchanged provenance (run_d1.sh L79–82); scale/ehat refuse to start unless the repro provenance ends D1 OK with the same d1_scale.py md5 (L67–71).
PLAN: d1_repro > d1_scale > d1_ehat
PASSMARK: d1_repro | D1 OK
PASSMARK: d1_scale | D1 OK
PASSMARK: d1_ehat | D1 OK
DECISION: whether a Muon-direction design derives its scale by O4
QUOTE: bs_optimizer/bench/d1_scale.py | INLINE COPY: replace by `import measerr` (bench/measerr.py, the shared module staged as held/D3/code_r33/bench_measerr.py)
BENCH_TREE: 1d8de9de38ce2068d77b412b22fa2fb8adb23902
CODE: PASS
SIGN gate=D1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=62a588cb2c9641e18a9623e25661e0c6 bench_tree=1d8de9de38ce2068d77b412b22fa2fb8adb23902 runs=bcec6e9bfb4da818ac03b484faabbdcb uses=1ecd81b5b0f0d772b62ed7ad1b09a155 items=R-H1,R-H1b,R-H3,R-H10,R-H13

## Delta audit, rev 2.7 (TF32 regions and pool md5; staged with TF32POOL code_r01) — code_auditor:cam (expert fork), 2026-12-01
Dispatched by the code lean administrator, term 3. Review only: no install, no sign, no GPU, nothing committed. One round with TF32POOL_code.md (the bso.py helpers) and S5COMMON_code.md.
RULES_AT: 66e622a HEAD: 3cb8a50 FRAME_DIFF: read (CHARTER/SWARM_SETUP 2026-12-01 appendix only; no change to the code row)
Scope:
- Staged in `$SCRATCH/hn_logs/held/machinery/tf32pool/code_r01/`: d1_scale.py 6143fa07, run_d1.sh 4835f7d4 (755), bso.py 9b09d4b0.
- Installed: d1_scale.py 5227b20f, run_d1.sh b7b86967. The D1 code_r27 staging (b938f9d8 / b78d7903) was never installed, so I diffed against the installed files. That diff covers r27's items and this set's together.
- Contract rev 2.7 is 41ee190f68f8c6aa795a3842546ca5af (on disk it matches the pin). Its "Sets and flags (rev 2.7)" (L79–L83) is read against the code below.
- Theory's decision: fb06096, D1_theory.md "Replay diagnostic 2026-12-01 and rev 2.7 decision".

### Every changed line, traced
d1_scale.py:
- L1–L3 and L19–L25 docstring: rev 2.7, the marker and the TF32 regions.
- L39–L40: CONTRACT changed to rev 2.7 41ee190f; POOL_MD5 = 718b0b1b (L81).
- L96–L97: YPOOL_MD5 is refused unless YMODE=smoke.
- L140–L152 `class tf32(on, phase)`:
  - It saves matmul allow_tf32, sets it, logs `TF32 <bool> | phase <name>` and appends it to RES["tf32_phases"]. On exit it restores the saved value, exceptions included.
  - It sets only cuda.matmul, as L80 names. cudnn stays at the image default, as installed.
- L343–L359: muon_step's batch, forward, backward, moments and opt.step are inside `tf32(True, "reference: muon_step ...")` (L80). After the block only the flop count and an elementwise d are computed.
- L861–L863: run_measure asserts that matmul is off on entry and logs the readouts phase (L82).
- L904: main sets matmul off (L82, the default for D/A/F and every readout).
- L911–L919: POOL = bso.make_pool_at(K_RUN, True, want) inside `tf32(True, "reference: POOL = bso.make_pool_at")`.
  - want is the pin, or YPOOL_MD5 / None in smoke.
  - On PoolMD5Mismatch it records got and flags and calls stop("POOL MD5 MISMATCH", ...).
  - L920 then skips the replay and the readout (L81: "checked before the replay").
- L922–L924: replay(150, 160, 160) inside `tf32(True, "reference: replay 150 -> 160")` (L80).
- L934: RES["complete"] = True moved inside the else branch. The behaviour is the same for scale/ehat, and repro sets it in its own branch.

run_d1.sh:
- L2 header; L21–L22 contract pin changed to rev 2.7.
- L78: the provenance grep gains POOL MD5 and TF32 FLAGS (M4).

No line traces to none.

### The three TF32-on regions against L80–L82
- L80: "POOL construction (bso.make_pool), the replay 150 → 160, and muon_step (batch k+1 = POOL[kB:(k+1)B], Muon's d_k and m^Mu)".
  - These are exactly L914–L915, L923–L924 and L344–L359.
  - replay() is called only at L924. muon_step is called from the scale and ehat paths (L472, L700), and its body is inside the region.
- L82, everything else at off:
  - main sets off at L904, before anything is drawn.
  - make_pool_at restores its flags on exit, and each tf32 block restores the saved False.
  - run_measure asserts False on entry (L861) and draws D, F and A after it.
  - POOL is read at only two places: L343 (muon_step's batch k+1) and L381, inside replay() (def L369). Both are inside on-regions, so no off-phase code touches the pool.
- L81: the md5 is pinned and checked before the replay, and a mismatch stops with `POOL MD5 MISMATCH`.
  - bso prints the column-0 line `POOL MD5 MISMATCH: got … want … INVESTIGATE`, and d1_scale adds `STOP POOL MD5 MISMATCH: …`.
  - Exit 9 (L947: RES["stop"] set). The wrapper's L82 maps a non-zero RC to exit 6, after provenance.
  - The INVESTIGATE word reaches the run log and, through L78, the provenance.
- L83, "Both settings are logged per phase":
  - On: logged at each entry (pool, replay, every muon_step).
  - Off: logged once, at run_measure's entry. The return to off after each muon_step is not logged; it is guaranteed by the class.
  - WORDING S-D1: log `TF32 False | phase readouts (resumed)` in tf32.__exit__ when the restored value is False, so every phase boundary is in the log.

### My CPU runs
Login05 CPU, `CUDA_VISIBLE_DEVICES= YDEV=cpu`, in a scratch clone at HEAD 378b6dc with the staged files committed.
- W1: YPOOL_MD5 in a non-smoke mode (repro). Refused at import, exit 1, no output.
- W2: the wrapper with an existing YOUT. `ABORT: … exists (never overwritten)`, exit 3.
- Forced mismatch, smoke, YPOOL_MD5 = 0…0:
  - Phase `TF32 True | phase reference: POOL = bso.make_pool_at`, then `POOL MD5 1944443e… | TF32 FLAGS at the draw {on, on, 'high'}`.
  - Then `POOL MD5 MISMATCH: got 1944443eb06534e5d6f4bccbdc3d63fd want 0…0 INVESTIGATE` and `STOP POOL MD5 MISMATCH: … no replay, no readout`, exit 9.
  - results.json: complete False, the stop recorded, pool_md5 {got, pinned 718b0b1b, checked_against, flags}. No replay, no readout.
- repro mode on CPU, real pin: `POOL MD5 MISMATCH: got 1944443e… want 718b0b1ba5c9ac500396aa6699f3d693 INVESTIGATE`, STOP, exit 9.
  - A real mode cannot run on CPU: the pin fails closed.
- smoke, no YPOOL_MD5, exit 0:
  - Pool on, `POOL MD5 NOT CHECKED (cpu)`.
  - `TF32 False | phase readouts …`, then `TF32 True | phase reference: muon_step k=150 …` at each call.
  - RULE1 selftests OK, then D1 SMOKE OK.

### What only the GPU can show
- `POOL MD5 OK 718b0b1b…`. Also check_repro's `POOL MD5` line, the same pool (CE seed 5, K 600, default flags).
- The bitwise 150 → 160 replay with the TF32 regions on. This is d1_repro's REPLAY line (the D1 diagnostic reproduced it at 0 / 0).

### Shoulds (WORDING, non-blocking)
- S-D1, above.
- S-D2: run_d1.sh L75's unset list does not include YPOOL_MD5. d1_scale refuses it outside smoke anyway (W1), and runq's env -i drops it, so this fails closed. Add it for symmetry.
- S-D3: the L78 grep matches `TF32 FLAGS` (the pool line) but not the `TF32 <bool> | phase` lines. Add `TF32 (True|False) \| phase` so the per-phase record also reaches provenance; it is already in the log and in results.json's tf32_phases.

### Before the first gated run (not code; for the active administrator)
The RUN line d1_repro writes YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro, and that path, d1_repro.log and d1_repro_provenance.txt exist from the 2026-11-30 run (RUNS L475, exit 6). As written, the wrapper aborts there (L17, "exists", exit 3).
- Move the three aside (for example `.run1`, recorded in RUNS as before), or give the RUN line a new YOUT (which changes runs=).
- The RUN lines and runs= bcec6e9b are otherwise unchanged by this code.

### Verdict on the staged rev 2.7 delta
- The code implements contract 41ee190f L79–L83: three TF32-on regions exactly, off elsewhere, the per-phase log, the md5 assert before the replay, and the stop reaching the wrapper as exit 6 with the INVESTIGATE line in the log and the provenance.
- The pool goes through bso.make_pool_at, which passed in TF32POOL_code.md. No line traces to none.

Rev 2.7 delta: PASS. Sign at the install HEAD:
- The RUN lines are unchanged.
- The USES md5s (bso, d1_scale, run_d1) and the bench tree change.
- First run a fresh check_repro on the GPU node, and clear the d1_repro output path.
CODE: PASS

## Code review of held/D1/code_r01/ (rev 2.7, run specs), code expert fork, job 20261214-002908_D1_code_review_d2d4
Scope: $SCRATCH/hn_logs/held/D1/code_r01/ (MD5SUMS 00834664b2313720906607c4b3dbedbc, all entries verify): bso.py 9b09d4b0, d1_scale.py ac3bb8cf, run_d1.sh 069b0dd7. Contract 44052316d1a90c49f785e0e27568ba36 (on disk matches). Base installed bso.py 6e264a04, d1_scale.py 5227b20f, run_d1.sh b7b86967. HEAD a503fc7/121072b (record commits only; bench clean). No GPU run by me; checks: diffs, source, the worker's smoke_code_r01 logs, ast parse of both .py, bash -n.

### Against the contract, end to end
- L80 (TF32 on): POOL = bso.make_pool_at(K_RUN, True, want) inside tf32(True) in main(); replay(150, 160, 160) inside tf32(True); muon_step's set_lr, forward, backward, m^Mu and opt.step inside tf32(True). The state load and muon_build before the block do no matrix products. PASS.
- L81 (POOL md5): pin 718b0b1b in d1_scale.py, checked before replay or readout; mismatch prints the column-0 "POOL MD5 MISMATCH ... INVESTIGATE" line, stops (python 9, wrapper 6). YPOOL_MD5 refused outside smoke and unset by the wrapper. bso.make_pool_at refuses an unchecked draw off CPU. PASS.
- L82 (TF32 off): main() sets matmul off; every tf32 block restores; run_measure asserts off before drawing D, F, A. POOL is read only in muon_step and replay(), both inside on-regions. PASS.
- L83 (logged per phase): on at each entry, off on each exit (S-D1 applied); wrapper grep carries the lines into provenance. PASS.
- bso.py: identical (md5) to the TF32POOL copy reviewed 2026-12-01; diff against installed is additions only (helpers, pool md5/flags in meta and JSON, one print). No RNG draw added, the ARM line is unchanged, so check_repro's parse is unaffected. PASS.
- R-H1/R-H1b: no estimator, rule, size, seed, readout or stop marker of rev 2.6's audited code changes apart from the TF32 regions and the pool check (diff vs installed read in full). The objects of L129-L134 stand as audited.
- RUN PLAN "Code needed": (i) done; (ii) CONTRACT and CONMD5 = 44052316; (iii) the runq lock-owner block is removed. run_task.py re-checks the gate, holds the lane flock and runs check_repro.sh, then passes REPRO_LOG; run_d1.sh still requires a clean scoped tree, repro_ok.sh on that log (host, GPU, md5s, age), the pinned contract and muon.py, provenance unchanged. A bare launch is no longer refused by the wrapper itself (README states it); R-H13 is still enforced. PASS.
- The four commands: labels, YOUT (new, none exist) and YD1REPRO agree with the wrapper's repro-provenance check (d1_repro_r27_provenance.txt ending "D1 OK", same d1_scale.py md5). Pass markers D1 SMOKE OK / REPRO OK / SCALE OK / EHAT OK are printed only with no stop and unchanged provenance.
- Worker checks read: smoke exit 0, D1 SMOKE OK; wrapper repro on CPU with repro_ok stubbed in a clone only: PINS OK, POOL MD5 MISMATCH, exit 9 / 6. Not exercised (GPU only): POOL MD5 OK, the bitwise replay, repro_ok on a run_task log. d1_repro_r27 (2 min) exercises all three first and fails closed.

### Not blocking
- W1: d1_scale.py still cites rev 2.6 line numbers (docstring "contract L94-97"; PRED line "tm5 rev 2.6 (contract L85-L92)").
- For the coordinator (task records, not this code): D1's run_requires wants TF32POOL INSTALLED, which is in CODE with no code_dir, so run_gate will refuse D1's runs after install until that entry is cleared or TF32POOL closed as superseded by this install. TF32POOL's STATE.txt asked to install bso.py after Tb and P7i2; neither task lists a run in the store, so the field gate voids nothing pending.

VERDICT: PASS (code_r01 implements contract rev 2.7 L79-L83 and the RUN PLAN "Code needed" items; no must finding)
CODE: PASS

## Code review of held/D1/code_r02/ (rev 2.9, range projection), code expert fork, job 20261214-044821_D1_code_review_f771
Scope: $SCRATCH/hn_logs/held/D1/code_r02/ (MD5SUMS 7287570757f6874be512a48a2e68d174, all entries verify): d1_scale.py 850e0f11, run_d1.sh 9f6a444b. Contract 47f12e6d23eaf3ba08a34174cf138cb1 (on disk matches, committed, unmodified). Base = installed d1_scale.py ac3bb8cf, run_d1.sh 069b0dd7 (both diffs read in full). No GPU run by me; checks: diffs, source, comparison with bench/e9r_rounds.py, bash -n, the worker's smoke_code_r02 log and results.json.
RULINGS: none of BEST_STEP §0–§1 or §8 is touched by this delta (how the reference's right-hand side is computed); no new theory quantity is claimed.

### Against the contract, end to end
- "Range projection", block: pair_columns is textually identical to e9r_rounds.py (36cef7cb); DirectProj.block = lin_proj (mean removal on w1, w2) with q,k / v,o replaced by the dense pair solve (float64 SVD on CPU, cut 1e-10 sigma_max), input and output masked to mu. Same operator as class Limit. The smoke's record |P6 a - x|/|x| for SOAP's m at theta_150 is 0.0108678, DF66's e_6 to all printed digits. PASS.
- Full projector: the same local basis, then theta_S by one Gram-Schmidt step against t = local(theta_S), S taken from make_project's own nl_null. The removed part lies in the column span of the kept singular vectors and t, so it cannot remove more than the null span. PASS.
- "Applied to": the four right-hand sides of readout2_state (P_mu m, full-on-mu record, P_full m, P_full g_D) all go through P.checked; no rounds argument reaches a solved right-hand side (the only rounds=6 use is the record). grep finds no other projector call on a solved path. PASS.
- "Unchanged": lin_proj, _sylv, make_project textually identical to installed; readout (1), rules (1)-(2), CG, sets, seeds, TF32 regions, pool check unchanged (diff). PASS.
- "Check" and "Printed": both residuals relative to |a| with N = installed nl_null (mu-masked for block, theta_S term for full), limit 1e-10, NaN fails; failure prints column-0 "PROJECTOR RESIDUAL ... INVESTIGATE", records the stop and raises before any solve of that (optimizer, k); complete stays False, exit 9, wrapper 6. Removed share, per-pair columns / rank / smallest kept / largest cut and the P6 record are printed and stored in results.json. PASS.
- Code needed (ii): run_d1.sh pins the rev 2.9 path and md5 and greps PROJECTOR RESIDUAL into provenance. PASS. (iii): the e9r_rounds.py pin is not edited. PASS.
- R-H1/R-H1b: the object (projection onto the complement of the known null directions) is the contract's; CUT is a stated parameter; residuals on the smoke are <= 4.9e-15.
- Smoke: results.json names d1_scale md5 850e0f11 (the staged file), no stop, no flags, complete; D1 SMOKE OK.

### Not exercised
GPU, k = 500, and the halting path (no failing input). All fail closed. d1_repro_r28 does not call DirectProj; d1_ehat_r28 is its first GPU use.

### Not blocking
- Install order: bench/e9ru1_mem.py:33 pins d1_scale.py ac3bb8cf, and E9R.u1's run e9ru1_mem (task RUNNING; run_task.py pid 252251 on login13 waiting for lane 0, no log, no bso_E9Ru1 output at this review) has not run. Installing this file first makes it halt on the pin (fails closed, E9R.u1 then needs a new round). The install job only waits while a lane lock is held or a command is going, and at most 2 h (node/swarm/pipeline.py, install()), so it does not guarantee the order.
- GPU memory: DirectProj P stays alive through the CG solves of readout2_state (about 0.37 GB of float64 bases for four 4800 x 2399 blocks); `del P` after the four right-hand sides would free it. ehat's peak is not measured (spec 4000 MiB).
- WORDING: d1_scale.py docstring and PRED line still cite rev 2.7 / 2.6 line numbers.
OWED: install of D1 code_r02 (d1_scale.py 850e0f11) only after run e9ru1_mem has ended | coordinator | none

VERDICT: PASS (code_r02 implements contract 47f12e6d "Range projection" and "Code needed" (i)-(iii); no must finding)
CODE: PASS
