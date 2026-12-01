# D3 — code audit (code auditor, fork of code_auditor:cam), 2026-11-30

RULES_AT: 1919c28 HEAD: b4ca758 FRAME_DIFF: read (CHARTER appendix 2026-11-30 additions incl. "R is not the focus", "Approval before the node", "Login-GPU runs as a class", "One login node", "Structural changes after a pass" / CARRIED, "MACHINERY workers", "Mechanical lines by script"; SWARM_SETUP §0c)

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D3-o4-scale-on-soap-rev3.1.md (md5 f6142a701cdac9e3b7c31d0e0e62b9ee, verified)
DECISION (as in D3_active.md): whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract

Scope: staged at $SCRATCH/hn_logs/held/D3/code_r31/ — bench/d3_scale.py ead875e63e6eb3a3d2d8abc0f7181654, bench/run_d3.sh 36a59a295c2553f7627d1f56dece27f8 (mode 755), TRACE.md c8d7900761f77ad913f4935e9776723b; MD5SUMS verified (all OK). Both files are new; the installed bench tree a8d7697095071958036aa54d894c582c66a1a51c is otherwise unchanged by them. CPU smoke $SCRATCH/hn_logs/held/D3/smoke_cpu_r31/run_20261130_171049_308288 ran these exact md5s (provenance.txt), rc 0: STATES OK, REPRO REF WRITTEN then REPRO OK, ONESTEP OK (branch step 1 on the tiny model), BRANCH TESTS OK (8 cases), 8 refusal cases. No SIGN or BENCH_TREE here: SIGN after install and tm4's R-H1b trace.

## (a) The cap: ρ̂₃₂ itself in D3, 0.999 only in the F20 reproduction — PASS
- D3's cap: `RCAP = 1.0` (d3_scale.py:118); `cap = RCAP * rho32` (:581) with rho32 from the batch-k32 root test on u/|u| rescaled by |u| (:569–571), as contract L27 ("one ρ̂₃₂(u) per state on u normalised to unit norm before the root test, then rescaled") and L9 ("cap-set (at ρ̂₃₂)"). Every η is capped two-sided (:616–622); the s_A grid tops at the cap (:624), top point = cap-set (:636).
- 0.999 appears once in the running code: mode_repro `smax = 0.999 * r32` (:440), F20 corner a's own path (unnormalised d_SOAP, root test on D, line on A over (0, 0.999 ρ̂₃₂]), compared with F20's results.json to 1e-6 rel (:470–483). Nothing from repro enters onestep's table or branch (onestep recomputes its own cap at every state). So the 0.999 guard is only in the labelled F20 reproduction and no D3 result is read from it (owner's 0.999 ruling, CHARTER appendix 2026-11-29). Consistent with the contract.
- Note (informational, R not the focus, CHARTER "R is not the focus"): the rho_fix worker found the root-test estimator is not scale-equivariant (normalising u moves ρ̂ by up to 3.8% at K = 32; held/rho_fix/TRACE.md). D3 uses the contract's normalised estimate everywhere in onestep and F20's unnormalised one only in repro; repro prints both side by side at θ_150 (`d3_rho32_batch_normalised`, :460–462). Labelled estimate; no action.

## (b) d3_states' own replay instead of a1late_state.py — PASS (WORDING for the contract)
- Same harness as a1late_state.py and a1s3_split.state(): `sg.bso.make_pool(K)`, `ys.init(ys.SEED)`, published SOAP with betas (0.9, 0.95), wd 0, precondition_frequency 10, lr = LR(1 − (k−1)/K) (d3_scale.py:249–276; a1late_state.py:85–96; a1s3_split.py:107–117 identical lines).
- Check is stronger: held-out loss compared for EXACT equality (`h == ref[k]`) with F1c's json (md5 pinned a9cde7cf…, :230–233) at every k % EVAL == 0 up to the last call; any mismatch or no checked point → `REPLAY MISMATCH`, exit 5, and no `STATE k OK` is printed (:300–308, :537–545); θ_150 and θ_500 compared bit-exact (torch.equal) with their pinned tensors (:354–358, :519–522). States 105/305/545/585 lie 5 steps past an exact check of a deterministic loop. a1late_state.py's F1c cross-check (a1late_state.py:107–117) reads only the state's own k, which F1c does not hold for k ≢ 0 mod 10, so it would check nothing at these four states (TRACE §3 item 3; confirmed by reading).
- onestep replays again and requires every state bit-exact against its saved tensors (:757–764).
- Contract L25 names `bench/a1late_state.py` for these replays. The code implements the same states on the same trajectory with a stronger check; no number, state or decision changes. WORDING for the active admin (record it in the RUN-line note or the next revision), not structural.

## (c) P(m) mismatch reported, not aborting — PASS
- The contract never uses P (no P(m) quantity in L6–L16, L39). D3 uses m (bias-corrected first moment, :564–565) and u = the replayed d_SOAP. The abort that matters is kept: the rebuilt SOAP step must equal d_SOAP to ≤ 1e-4 rel (a1s3_split.py:224 threshold), else ABORT (:557–559). P(m)'s gap is the float64 back-and-forth rotation through float32 bases (F20: 3.0e-4 at θ_150), which bounds m's relative error at the same order; η is needed to ±10% (L17). Reported in results.json per state (`"P(m)_rel"`, :565).
- SHOULD (S2 below): also print P(m)_rel on the per-state log line, so the coordinator's full read of the log sees it.

## (d) Z_i count rule and SE(Z) — PASS (theory tm4 traces the derivation, R-H1b)
- Z_i = N_i − 0.5·Dn_i on F's 2048 sequences, paired (`paired()` :546–550; :670–672): N_i = L_i(θ+u) − L_i(θ+ηu), Dn_i = L_i(θ+u) − L_i(θ+s_A u), same F sequences, s_A chosen on A (no selection on F) — contract L8.
- SE(Z)² = var(Z_i)/n + (slope_F(η)·SE_η)² (:673–680), slope = −mean dL_i/ds at s = η from one JVP on F (= d ΔL_F/dη, sign checked), labelled "[truncation: first order in SE_η]" (tm4 W6) on every printed line (:782–787); η*_B carries no SE (L6, "the design's own value"); the propagated term is dropped only when the cap binds by more than 2 SE_η (conservative).
- SE of η*_m = |m·u| s_b /(√n b̄²) and η*_D by the delta method (se_ratio :536–544) on set D's per-sequence a_i, b_i — L6.
- Resolvable = Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1), read before any side (:663, :696–698). Side: above iff mean(Z) ≥ 2 SE(Z), below iff ≤ −2 SE(Z), else indeterminate (:699).
- R, SE_R computed and printed as readout only, labelled "[truncation: first order in SE_Dn/Dn]" (:684–693); branch() reads only `side`, `both_cap_set`, `N`, `resolvable`, `late` (:705–739) — R never enters the count.
- Per-arm cap-set: `both` = η cap-set AND s_A cap-set AND the same point (:669; a negative capped η is −cap, so never "both"); counts for (a), labelled; excluded from (b-mem) (arms D, m), (b-op) (m, B), (c) (D) with the exclusion counts printed (:707–720) — L9.
- Precedence 1 (u) → 2 (a) [incl. N_B ≥ 0 at ≥ 5 of all 6 states, sign without 2 SE, N and SE_N printed per state :811–812] → 3 (b-mem) → 4 (b-op) → 5 (c) → 6 (u), with the step printed in `BRANCH TAKEN` (:721–739) — L10–L16. The "≥ 2" counts are over resolvable late states (500, 545, 585) for every branch, as L10 states. test_branch.py's 8 synthetic cases cover each branch, precedence, and the cap-set exclusion counts (smoke: BRANCH TESTS OK).
- Printed for the theory admin per arm and state: η raw, SE_η, capped η and flags, ΔL_F, N, SE_N, Z, SE(Z) (paired and propagated parts), side, readout R and SE_R; per state Dn, SE_Dn, resolvable, ρ̂₃₂, ρ̂₂₄, cap, r_lin (reported only), s_A and its flag, cross-check residuals; TABLE; COUNTS; BRANCH; BRANCH TAKEN.

## (e) The version the signatures cover — PASS
- Code and wrapper pin rev 3.1 (run_d3.sh:23; YCONMD5 = f6142a70… checked against the committed file, :64–65). Signatures on f6142a70: theory tm4 (R-H0a PARTLY_ANSWERED, ROW PASS, D3_theory.md L199–202), active am3 (R-H00, ROW, CONSOLIDATED ALL_FOUR_PASS, D3_active.md L122–128); closed cm and knowledge km2 carried by `CARRIED: f6142a70… roles=closed,knowledge` (D3_active.md L119), as CHARTER "Structural changes after a pass" requires. The code implements rev 3.1's structural changes (Z rule, per-arm cap-set exclusion), not rev 3's SE_R ± 2 rule (CODE-WORKER NOTE honoured). CARRY-TO-RUN-NOTE (rev 3.1) items 1–5 are implemented (TRACE §2 table; checked: W6 label :681–682, W7 label :134–135, N/SE_N :811–812, the code-audit items above, RUN order below).

## R-H1 on every estimator (RULINGS Part D) — PASS
| Quantity | Definition | Code | Verdict |
|---|---|---|---|
| u | SOAP's own step of call k+1, c = 1 (L2) | replay :265–276, rebuilt-step abort :557–559 | same object |
| m | fixed-β first moment, bias-corrected, incl. step k's batch | soap_parts (a1s3_split verbatim) :311–335, :564 | same object (P not used) |
| g_D·u, uᵀG_D u, uᵀG_B u | O4 terms, G = Ψᵀ H_ℓ Ψ/N, H_ℓ = diag p − ppᵀ (DESIGN L78) | jvp_terms :374–388; cross-checked vs big_grad·u and u·Gv to 1e-6 else INVESTIGATE (:590–602); smoke ≤ 2.4e-16 | same object; [truncation: CE loss to order 2] labelled |
| η*_B, η*_m, η*_D | O4 (DESIGN L102–103), labels per L6 | :608, labels :620 | named estimate / mixed / stand-in "never d*" |
| ρ̂₃₂, ρ̂₂₄ | root test on batch k32 along u/|u|, rescaled (L27) | root_test :390–401 (rootR.radius_from_norms), :569–571 | labelled estimate, "never R" (:573–576) |
| r_lin | reported only, never a cap | :572–577 | as contract |
| s_A | real-loss line optimum on A, capped, 46 points | :624–641 | labelled "membership in R by estimate only" |
| ΔL_F, N, Dn, Z, SE(Z), R, SE_R | L6–L9 | as (d) | same objects |
No stand-in is called "best"; nothing is called "inside R" (grep: the phrase appears only in "never 'inside R'" labels). Non-finite scored-step loss → class (i) "left R or unclassified", exit 9, and INVESTIGATE if |s| ≤ ρ̂₃₂/2 (:626–632, :644–651); non-finite or non-positive diagnostic at θ (ρ̂₃₂, uᵀGu, m·u, g_D·u, SEs), failed cross-check, non-finite Z → INVESTIGATE, exit 8 (:578–580, :587–589, :610–612, :694–695); branch withheld in both cases (:790–795). Matches L38 and E10 item 5. A NaN radius is never "inside": `fin(rho32)` fails → INVESTIGATE before any cap is used (:578).

## rho_of dependency and install order
- D3 does NOT import a1s1b_red, a1late, tb_split, a1s3_split or a1s2_ladder (the rho_fix files). Its import closure is d3_scale.py → yardstick_seq, series, stepgap (→ bso, diag), rootR, diag, published soap.py (pinned in EXTERNAL.json). It copies a1s1b_red.rho_of's arithmetic into its own root_test (:390–401), and in onestep runs it on u/|u| (|u| = 1), so the float64 squaring of per-order norms cannot overflow at P7's |u| ≈ 1e6 scale; repro uses F20's unnormalised d_SOAP (|d_SOAP| ≈ 1.26), as F20 did. So D3's results do not depend on the rho_fix install.
- Install order: any install changes the bench tree, and under the installed gate v5.1 the code SIGN binds the whole tree. Install the rho_fix files and D3's two files in one install (or rho_fix first), then sign D3 once at that tree; installing D3 before rho_fix would need a second re-sign.

## Provenance (SWARM_SETUP §2c, charter §9) — PASS with one required fix
- run_d3.sh: contract committed and md5 = YCONMD5 (:64–65); clean tree of bench + pinned contract (:67); every path's REPRO through repro_ok.sh, refusing "REPRO NOT OK" and an empty REPRO_LOG inside the lock (:59–63, :76–77); md5s of every used file, the pinned contract and the pinned inputs at start and end, PROVENANCE UNCHANGED / CHANGED (exit 4) (:33–50, :90–92); output md5s (:91); per-step timeout 20/20/45 min (:31); new-or-empty output folder (:66). d3_scale.py: YDEV required and must equal the device picked, checked before any tensor (:91–93); YOUT new or empty (:826–827); import md5s at start and end, exit 7 if changed (:831–842). No pkill; no PIDs killed. The CPU smoke used `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, 4 threads.
- **Required fix F1:** run_d3.sh's plan guard `need()` (:69–73) accepts the previous step if its d3.log contains the pass marker, but d3_scale.py prints `D3 REPRO OK` / `STATE k OK` before its final checks can still fail the step (imports changed → rc 7 in `finally`, :838–842; the wrapper's PROVENANCE CHANGED → exit 4, :92). A failed d3_repro or d3_states could therefore let the next step start. Fix: `need()` also requires `$ROOT/d3_<prev>/provenance.txt` to hold the line `d3_scale.py <prev> exit 0 ` and to end with a line starting `PROVENANCE UNCHANGED` (e.g. `grep -q "^d3_scale.py repro exit 0 " $ROOT/d3_repro/provenance.txt && tail -1 $ROOT/d3_repro/provenance.txt | grep -q '^PROVENANCE UNCHANGED'`), for repro before states and onestep, and for states before onestep. Two lines; add a smoke refusal case for it.

## GPU memory and lane
- F20's peak 3.04 GB (TRACE §4); D3 uses the same set sizes (D 1024, A 1024, F 2048) in chunks of 128/256 plus Gv on D, so ≈ 3 GB; the lane needs ≥ 4 GB free on login05's 40 GB A100 (38.8 GB used by other work at 17:00). The wrapper logs memory.used but does not check it. SHOULD (S1): abort before the runq call if free memory < 4 GB (`nvidia-smi --query-gpu=memory.free`), so an OOM never starts mid-plan. An OOM would exit non-zero and stop the plan safely, so this is not a FAIL.
- Timeouts 20/20/45 min; total ≈ 3.1e4 F ≈ 4.7e12 flops (TRACE §4) against the contract's cost line ≈ 2.5e12 (L34): ≈ 1.9×, still "small" and minutes per step on the login A100. For the active admin's R-H8/R-H10 (not a code finding): the extra is the two F20-path root tests in repro and the s_A grids at θ_150/θ_500.

## Gate compatibility (installed gate v5.1)
- Checked with gate_check.py's own functions in a scratch clone with the two files added (clone deleted): `parse_cmd` + `cmd_shape` accept all three RUN commands (`YCONMD5=… ./run_d3.sh <step>`; entry run_d3.sh; YCONMD5 is not a forbidden variable); `import_state('run_d3.sh')` returns no refusal (sys.path lines: HERE → bench, SOAP_DIR → `$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap`, pinned in EXTERNAL.json); `external_state()` clean.
- PLAN and PASSMARK lines: v5.1 does not read them (its RUN regex matches only column-0 `RUN:`; PLAN/PASSMARK/SMOKE-CPU are not among the keys it checks), so they are ignored harmlessly. Automatic plan advance needs gate v6, which has not passed audit (G2_code.md rev2: CODE FAIL); until then the coordinator queues d3_states and d3_onestep with `after=` the previous label, and run_d3.sh's own `need()` guard (after F1) holds the order. Under v5.1 the SCORED/RUNS-row rule applies between the three runs (a SCORED line and a RUNS row for d3_repro before d3_states is queued, etc.); the coordinator should plan for those pauses.
- RUN lines below are final in every value; they repeat TRACE §4 exactly. The active admin must hold the same set in D3_active.md.

USES: run_d3.sh d3_scale.py yardstick_seq.py series.py stepgap.py bso.py rootR.py diag.py check_repro.sh repro_ok.sh
(machinery also used, bound separately: runq.sh, gate_check.py; external, pinned: soap.py; data read: the pinned tensors/results.json of bso_A1s1a_pilot and bso_A1s3_r1/state500, F1c's json bso_A1_sweep0b/ce_s5.json, F20's bso_A1s3_r1/s150/results.json — md5-checked in code, :125–130)

RUN: d3_repro | YCONMD5=f6142a701cdac9e3b7c31d0e0e62b9ee ./run_d3.sh repro
RUN: d3_states | YCONMD5=f6142a701cdac9e3b7c31d0e0e62b9ee ./run_d3.sh states
RUN: d3_onestep | YCONMD5=f6142a701cdac9e3b7c31d0e0e62b9ee ./run_d3.sh onestep

PLAN and markers (prose; v6 not installed): d3_smoke_cpu (login CPU, SMOKE-CPU, not gated; pass `D3 SMOKE OK`) → d3_repro (pass `D3 REPRO OK`) → d3_states (pass `D3 STATES OK`, with `STATE 105/305/545/585 OK`) → d3_onestep (pass `D3 ONESTEP OK`). Stop markers: `D3 REPRO FAILED`, `REPLAY MISMATCH`, `ABORT:`, `INVESTIGATE`, `CLASS (i)`, `BRANCH: withheld`, `PROVENANCE CHANGED`, `STOP:`, any exit ≠ 0 (5 replay/repro, 7 imports, 8 INVESTIGATE, 9 class (i), 124 timeout). The CPU smoke ran the tiny model, not θ_150 as contract L37 says (GPU float32 pins cannot be rebuilt on CPU; θ_150 is d3_repro's first step): WORDING for the active admin.

QUOTE: bs_optimizer/bench/stepgap.py | """Gauss-Newton product (1/N) Psi^T H Psi v over the large batch (N = points)."""

R-H0p on the contract as implemented: PASS — the cap is the edge estimate ρ̂₃₂ (labelled, never R); no bar; no end-loss prediction (docstring, L2); stand-ins named; divergence classified per E10 item 5; the 0.999 guard only in the labelled F20 reproduction.

Should-fixes (non-blocking): S1 free-GPU-memory check (≥ 4 GB) in run_d3.sh before the runq call; S2 print P(m)_rel on each per-state log line; S3 (wording, to am3) contract L25 "a1late_state.py" → d3_scale.py's states replay, and L37's smoke on the tiny model; S4 (to am3, R-H8/R-H10) cost ≈ 4.7e12 flops vs the contract's ≈ 2.5e12.

CODE: FAIL
Required fix: F1 above (run_d3.sh `need()` must also require the previous step's `exit 0` and `PROVENANCE UNCHANGED` in its provenance.txt). Everything else passes; after F1, a delta check of run_d3.sh only, then SIGN after install and tm4's R-H1b trace.
