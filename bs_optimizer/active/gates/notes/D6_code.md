# D6 — code audit (code auditor, fork of the calibrated code master cam), 2026-11-30

RULES_AT: 1919c28 HEAD: 1ce06e3 FRAME_DIFF: read

Frame diff 1919c28..HEAD read (CHARTER appendix L388–L425 and SWARM_SETUP §0c additions). Bearing on this audit: "R is not the focus" (CHARTER L401: a rough R estimate is enough wherever R is not the decision), "The 0.999 guard, scope" (L395: decreases at a step capped at the guard may be read, labelled "cap-set (at 0.999·ρ̂)"), "Smokes on the login node" and "Login-GPU runs as a class" (lanes), "Mechanical lines by script" (not used here).

## Scope
- Contract: bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md, md5 0f3c239537c687e4583c94e75363c623 (verified; = D6_active.md L106 CONTRACT; CARRIED L112 lists knowledge, closed). CE only (MSE held for MSEgap).
- Staged code: $SCRATCH/hn_logs/held/D6/code_r46/bench_d6_onestep.py md5 67440575a9a4bcf105dd70887a87dd00 (destined for bench/d6_onestep.py per RUN.md L3; the RUN lines must name d6_onestep.py, see fix 1), TRACE.md 7d2fe255a3b9afc23a3d425c6cf10ce5, RUN.md 07b81fa1c9b20863a340920d9d8f8639 (all verified).
- Imports at the installed tree a8d7697095071958036aa54d894c582c66a1a51c, md5 prefixes verified: oh1.py 7a18b61a, bso.py 6e264a04, yardstick_seq.py 4e4526aa, series.py 3ee90f93, rootR.py 2b5086e0; published soap.py d90c23e2 (pinned, external).
- Smoke $SCRATCH/hn_logs/held/D6/smoke_r46/ read: unit 2.99e-16, T0 DIAG OK, replay ALLDONE, onestep ONESTEP DONE/ALLDONE, md5neg exit 1; PIDs recorded (pids.txt, login05). SMOKE=1 sizes; numbers not usable.

## (a) The guard at the w = 0.9 branch
- Contract L6: "(A) carry transport if mean Z^A − 2 SE > 0 at both states AND the guard holds: read per scored batch i at that batch's η*_i (arm (b), w_b) …"; and "If the branch at (w_a, w_b) differs from the branch at the common w = 0.9, report 'depends on the gain'". The guard is stated once, at arm (b), w_b; the contract does not define a separate guard for the 0.9 branch.
- Code: `branch("09", t_)` (staged L599–609) reads `s__["guard_t"][t_]`, computed from `rec["bwb"]["etas"]` (L546–549), i.e. the (b, w_b) guard. That is the contract's text read literally. By T0 item 2 (DESIGN.md L225: "For a_q > 0 the block radius is < 1 iff a_q < 2 (transport, every w ∈ [0, 1))") w drops out of the guard, but η*_i does not: arm b09's η*_i differs from arm bwb's (the mix differs), so a guard read at b09's η*_i could differ.
- Verdict: not a code FAIL (the code does what the contract states). It is a contract point for the theory admin (tm5) / active admin (am3): a reading depends on it, since with the (b, w_b) guard reused, "depends on the gain" can only come from the Z-tests, never from the guard. Should-fix S1 below (print the guard at b09's η*_i as a readout and flag when it would change the 0.9 branch) lets that ruling be made from the output without a code round.
- Labels: the 0.999 factor is only on the step cap (staged L65 `RCAP = 0.999`, L476 `eta = min(eta_s, RCAP*rho)`), not on the guard. The guard reads no radius estimate.

## (b) Radius code; rho dependency
- D6 does not call a1s1b_red.rho_of or a1late_state.py's rho32. It calls oh1.root_R(p64, u, x, 24) (oh1.py L605–607) → series.taylor → rootR.radius → rootR.norms, which squares per-order coefficients (rootR.py: `c.reshape(...).to(F64).pow(2).sum(1).sqrt()`), the same overflow-prone form RHOFIX variant B replaced in a1s1b_red. RHOFIX did not touch rootR.py.
- The code runs the root test on u/|u| and rescales ρ̂(u) = ρ̂(u/|u|)/|u| (staged L472–475), as contract W16 asks. With |u| = 1 the |u|^k growth is gone; an overflow would need ρ̂(unit) below about 1e-6 at order 24, unlikely. RHOFIX's finding stands as a label: rootR's trailing-window envelope is not scale-equivariant, so the unit-direction estimate can differ from the unnormalised one by up to ~8% at K = 24. That is within the contract's precision (factor 2) and "R is not the focus" (L401). The output should label the cap "ρ̂₂₄ on the unit direction (estimate)".
- **Hole (must-fix 2):** staged L476 `eta = min(eta_s, RCAP * rho) if math.isfinite(rho) else eta_s`. A NaN ρ̂ silently drops the cap (the arm steps uncapped, unflagged; the same hole as my D4 finding). A ρ̂ ≤ 0 gives η ≤ 0 with no flag (only eta_s is checked, L477). ρ̂ = +inf (rootR returns inf when the envelope is all < 1e-280) is a legitimate "no finite edge in the estimate" and may stay uncapped, labelled.
- **Hole (must-fix 3), labels:** in the smoke the cap binds on every batch of every arm (onestep.log L6, L15: binds 2/2 per arm), so decreases set by the guard are read. CHARTER L395 allows reading them only labelled "cap-set (at 0.999·ρ̂)". The ONESTEP line prints `binds {…}` but no ZTEST, RATIO, PRED or BRANCH line and nothing in onestep.json says the decreases are cap-set.

## (c) The crossed SE (S8)
- Contract L6: "SE² = Var_i(z̄_{i·})/64 + Var_s(z̄_{·s})/2048 … The same SE is used for the dec_a-resolved test". Code `crossed(Z)` (staged L363–380): row means over sequences, column means over batches, `se2 = vi / I + vs / S_` (unbiased variances). This is the contract's formula exactly. The corrected SE (minus MS_e/(IS)) is printed as a readout only and never read (L568–574).
- Tables (L499–503): `tab[lab]` = I × S per-sequence decreases L0 − L (L480, `lossF_seq` per sequence, L309–317). Z^A = (Db − Da) − 0.05·Da, Z^B = (Db − Da) − 0.01·Da, D = Da, at (awa, bwb) and (a09, b09). This matches L6's z_{i,s}.
- Branch (L599–613): (C) unless dec_a resolved (mean − 2 SE > 0) at both states. (A) if Z^A − 2 SE > 0 at both states AND guard_t at both. (B) if Z^B + 2 SE < 0 at both. Read at 90/95/99%, (C) if the result changes. All as L6. "depends on the gain" (L629) and the rescale check (L616–625, factor 2) are as L6/L21.
- The `pair()` SE (L492–494) is over batches only and feeds only the RATIO readout, labelled "[truncation: first order; not read]" (W17). PASS.

## Other items
- R-H1 per estimator, against the contract (and tm5's R-H1b, asked separately):
  - The replay is bso.run_soap's loop exactly: same pool slicing, lr0·(1 − (c−1)/K), zero_grad/backward/step (bso.py L398–404 vs staged L189–193, L238).
  - The shadow's extra gradients use detached copies and their own generators (4242+seed, 7070+seed), so the trajectory is unchanged. The F20 states are enforced to 1e-6 (L268–276).
  - Prior (a) = exp_avg/(1 − β₁^s), with s = state["step"] before the call (L214–215), in Q.
  - Transport λ·P(d) is taken from lam_sh before the λ reading (L217), and λ is updated after (L234), as oh1.py L467–488.
  - ν and ς̂² go through OH1.ppool_record / ppool_gain unchanged (L229–233). A finite check runs before record (L223–228, W14).
  - g at T*/2 and 2T* uses ppool's formula (L137–146); T2CLIP is logged.
  - Arms (L462–467), SOAP's P̃ with this reading (L454–455), O4's η* = −a₁/uᵀGu with uᵀGu on the batch inputs (labelled stand-in, L469–471).
  - G̃ comes from 4 sampled-output readings on seeds 62000–62003 (L425–435). The guard at a_q = η*_i·p̃·λ̃ uses the block radius of T0 item 2 (L350–360, L536–549). ρ_T is a readout only (L518–533, labelled "never read").
  - No arm reads batch t except through ĝ. Agree, subject to tm5's trace.
- Replay reference files: THETA paths `bso_A1s1a_pilot/tensors/theta_150.pt` and `bso_A1s3_r1/state500/tensors/theta_500.pt` exist, with md5 9fd7c960… and abecb63c0f48c130eec4fb0405605ad8 as the contract pins (contract L20 names them without "tensors/"; the code is right, wording only). But `THETA_MD5` (L73) is declared and never checked: must-fix 4.
- Step chain / pass markers:
  - The replay prints `REPLAY OK k=10,20` early. A later `REPLAY MISMATCH state` exits 1, and replay.json is written only after every state is saved (L260–262).
  - onestep refuses without replay.json and checks each state file's md5 against it (L395–410).
  - So onestep cannot run on a failed replay's output, provided the runner requires replay's exit 0 + ALLDONE before onestep (after= until gate v6). Good.
- Provenance (must-fix 1):
  - There is no wrapper. `provenance()` records commit and a clean_bench flag (L92–103) but enforces neither.
  - There is no repro_ok.sh check (SWARM_SETUP §2c; R-H13), no start/end clean-tree check, and no PROVENANCE UNCHANGED marker.
  - YDEV is enforced through oh1's import (oh1.py L46–48). The newdir refusal of a non-empty output folder is good.
- RUN lines (must-fix 1): RUN.md L11/L13 fail the installed gate (tested with gate_check.parse_cmd / cmd_shape):
  - PYTHONPATH is a forbidden variable.
  - The entry `python -u bench/d6_onestep.py` is neither `./<bench script>` nor `shifter --image=nersc/pytorch:26.01.01 python -u <bench .py>`, and it runs outside the image.
  - onestep's `YSTATES_MD5=150:<md5 …>` is a placeholder; the gate refuses `<`. RUN.md says the md5s are "filled by the runner from item 4's printed STATE SAVED lines (a code rule)", but no runner does that.
  - Form that passes parse_cmd/cmd_shape (cwd bench, as runq requires): `YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 shifter --image=nersc/pytorch:26.01.01 python -u d6_onestep.py replay $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states 150,500`, and the same with `onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5`, without YSTATES_MD5. The state binding is then the code rule already present (each state file against replay.json).
- Items 1–2 (unit, t0check) are login-CPU smokes, not RUN lines. They should be listed as SMOKE-CPU lines, with `-I`/thread caps as given, and without PYTHONPATH (run from bench/).
- Disjointness: batches are checked against F, the G̃ sets and earlier batches (L445–450, L487–489). The G̃ sets are not checked against F, though contract L22 says they are separate from F (should-fix S2).
- GPU memory: modest. The model is the yardstick bench, F is scored in chunks of 256 (L313), per-sequence vmap runs over 32 sequences in the replay, and the per-sequence files are about 5 MB. Not measured on a GPU; the smoke was CPU. A shared login GPU with a few GB free should do; the coordinator checks free memory at launch.
- Cost: 8.5e4 F ≈ 1.3e13 flops by the code's count (RUN.md L19), within the contract's 1.4e13; 5–10 min (estimate).
- Placeholders: one, in the onestep RUN line (fix 1).

USES: d6_onestep.py oh1.py bso.py yardstick_seq.py series.py rootR.py

Proposed RUN lines (prose until the fixes land; not counted by the gate):
```
d6_replay_ce_s5  | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 shifter --image=nersc/pytorch:26.01.01 python -u d6_onestep.py replay $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states 150,500
d6_onestep_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 shifter --image=nersc/pytorch:26.01.01 python -u d6_onestep.py onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5
```
(If a wrapper is added under fix 1, the entries become `./run_d6.sh <replay|onestep> …` with the wrapper in USES.)

QUOTE: bs_optimizer/bench/rootR.py | radius(c): c has shape (K, ...), the Taylor coefficients of orders 0..K-1 of the outputs along a step.

CODE: FAIL

Required fixes (minimal):
1. **Provenance and RUN lines.** Either add a wrapper (run_d6.sh, built on the installed machinery) or put the equivalent checks in the script, so the run aborts unless:
   - REPRO_LOG passes `repro_ok.sh`;
   - the bench tree is clean at start and end;
   - md5s are unchanged at the end ("PROVENANCE UNCHANGED"), as the other tasks' wrappers do.

   Rewrite both RUN lines in the gate's form (no PYTHONPATH, no env prefix with python outside shifter, entry `d6_onestep.py` from bench/ or `./run_d6.sh`), and drop YSTATES_MD5 from the onestep line. Then re-test both with `gate_check.py D6 <label> --cmdstr`.
2. **ρ̂ handling (L476).**
   - A non-finite-and-not-+inf ρ̂ (NaN), or ρ̂ ≤ 0, prints `INVESTIGATE … ρ̂₂₄ = <v> (unclassified, never "inside R")` and exits non-zero.
   - ρ̂ = +inf leaves the step uncapped, labelled "no finite edge in the ρ̂₂₄ estimate".
   - Never `min()` with NaN, never a silent uncap.
3. **Cap-set labels.**
   - Per state and arm, print the bind count as "cap-set (at 0.999·ρ̂₂₄, unit-direction estimate) n/64" on the ONESTEP and ZTEST lines, and store it in onestep.json.
   - When any arm entering a test was cap-set on a batch, the ZTEST/BRANCH lines say the decreases include cap-set steps (CHARTER L395).
4. **Reference md5s.** Check the reference θ files' md5s against THETA_MD5 before comparing (L268–276); a mismatch stops (REPLAY MISMATCH: reference file md5).

Should-fix (not blocking):
- S1. Also compute the guard per batch at arm b09's own η*_i and print it (readout). If using it would change the 0.9 branch at any threshold, print "depends on the gain: guard-dependent (contract states the guard at (b, w_b) only)" so tm5/am3 can rule. Raise this contract point with tm5/am3.
- S2. Check the G̃ sets against F (hG ∩ hF).
- S3. onestep checks that replay.json's provenance `self` md5 equals its own md5 (same code wrote the states).
- S4. List unit/t0check as SMOKE-CPU lines (from bench/, no PYTHONPATH).

Sign after install and the theory admin's R-H1b.

## Delta audit, code_r46b (code auditor cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 160d19e FRAME_DIFF: read
(Frame diff read: CHARTER appendix additions through "Rankings of published optimizers are not results" and SWARM_SETUP §0c; relevant here: "R is not the focus", "Where code runs", "Approval before the node", "Smokes on the login node".)
Scope: $SCRATCH/hn_logs/held/D6/code_r46b/ bench_d6_onestep.py 3798cd92db19f40ff355d1a233ea1d10 (installs as bench/d6_onestep.py), run_d6.sh 3ff2f3347f51a3a70dbdcfe3477b026f (installs as bench/run_d6.sh, mode 755), TRACE.md 72b64f7b433cfeb1b339f7dc07f6e2d6, RUN.md f23db3f013aa1a4a45bfcf0a2c812618 (md5s verified). Contract active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md md5 0f3c239537c687e4583c94e75363c623 (verified). Smoke $SCRATCH/hn_logs/held/D6/smoke_r46b/ (exits.txt: unit 0, t0check 0, refcheck 0, refcheck_neg 1, replay 0, onestep 0, onestep_nan 1; PID 214603 login05). Diff read in full against code_r46/bench_d6_onestep.py 67440575.

Must-fixes:
- Fix 1 (wrapper, RUN lines): CONFIRMED. run_d6.sh is new and audited in full below. Both RUN lines now have the gate's shape: tested with the installed gate_check.parse_cmd / strip_env / cmd_shape, with run_d6.sh and d6_onestep.py added to the bench file set: "shape OK", entry run_d6.sh. No PYTHONPATH, no python outside shifter (the wrapper calls shifter itself), no placeholder in either command.
- Fix 2 (NaN or non-positive radius): CONFIRMED. bench_d6_onestep.py L499–502: `if math.isnan(rho) or rho <= 0:` prints `INVESTIGATE k=… arm …: rho^_24 = … (unclassified, never "inside R")` and exits 1. The smoke's forced-NaN test (L497 hook, active only with SMOKE=1; run_d6.sh L73 unsets SMOKE and D6_SMOKE_* on gated runs) gives `INVESTIGATE k=12 batch 0 arm a09: rho^_24 = nan` and exit 1 (onestep_nan.log). A +inf ρ̂ (no finite edge in the estimate) leaves the step uncapped and is counted and printed (L503–504, "noedge", ONESTEP line); see should-fix SF1.
- Fix 3 (cap-set label): CONFIRMED. L542–545 build `cap-set (at 0.999*rho^_24, unit-direction estimate; may have left R) n/NB1` per arm. It is printed on every ONESTEP line, on each ZTEST line whose arms are cap-set ("decreases include cap-set steps (CHARTER L395)"), and in the BRANCH line. The smoke shows it at both states (onestep.log).
- Fix 4 (THETA_MD5 checked): CONFIRMED. check_ref() L265–275 compares each reference file's md5 with THETA_MD5 and exits 1 on a mismatch before any comparison. It is used by the replay (L281–282) and by a refcheck mode (L755–764) that run_d6.sh runs first (L75–77; exit 6 on failure). Smoke: refcheck prints `REFERENCE MD5 OK k=150 (… 9fd7c9601cce8b81fea396943c7a8da1)` and `k=500 (… abecb63c0f48c130eec4fb0405605ad8)`; the negative test (pin deadbeef) prints `REPLAY MISMATCH: reference file md5 k=150` and exits 1.

Should-fixes:
- S1: CONFIRMED. L583–584 compute the guard at b09's own η*_i as a readout (never read by the branch); BRANCH prints it and adds "depends on the gain: guard-dependent (contract states the guard at (b, w_b) only)" when it would differ (L668–672).
- S2: CONFIRMED. L454–456: `OVERLAP` and exit 1 if a G̃-set sequence is in F (contract L22).
- S3: CONFIRMED. L409–414: onestep refuses (STATE MD5 MISMATCH, exit 1) unless replay.json's provenance `self` equals this script's md5. run_d6.sh L66–70 checks the same at wrapper level ("replay $SD was not written by d6_onestep.py $SELF").
- S4: CONFIRMED. RUN.md L8–9 list d6_unit_cpu and d6_t0_check_cpu as SMOKE-CPU lines from bench/ (env CUDA_VISIBLE_DEVICES= YDEV=cpu, thread caps, no PYTHONPATH).

tm5's items (D6_theory.md, last section):
- C-T1: CONFIRMED. L657–658: `pred = gain_09 * wbar_b / 0.9`, `resc_ok` iff 0.5 ≤ gain_w / pred ≤ 2 for every state. That is contract L21: "if the predicted and measured gains differ by more than a factor 2 (the decision's stated precision, Decision "Precision"), "depends on T" is reported "not resolved"". The T*/2 and 2T* readouts stay on ratios and are labelled "[truncation: order-1 rescale; dec_a at 0.9 as denominator]" (L664–665), as tm5 allowed.
- W-T1 (guard print): done (GUARD line, L617–618). W-T2 (RHO_T label "G = batch GN on G~ set 62000 (32 sequences) [stand-in for the full GN at theta_k]"): done (L623–624); the optional last-half log-growth spread readout is not added (tm5's wording item; non-blocking). W-T3 (cap-set label): done (fix 3). W-T4 (a_q == 0 outside, explicitly): done (L575, `& (a_q > 0)`). The smoke still prints `radius<1 vs 0<a_q<2 disagreements 2` at k = 12 (0 at k = 20): a readout, never read by a branch; whether it is the 1-ulp case near a_q = 2 is tm5's call in its delta.

run_d6.sh (new, audited in full):
- It is built on the installed machinery, as run_tb.sh is.
  - repro_ok.sh: run with REPRO_LOG (the lane's log, or the newest check_repro log on this host); abort on REPRO NOT OK (L59).
  - The runq owner check reads RUNQ_LOCK (or the global lock) owner with child pid == $$ on this host, up to 10 s; otherwise abort (L54–56). The child is runq's `env -i … ./run_d6.sh`, so the pid matches.
  - GATE is logged.
  - Clean scoped tree at start (L58: bench plus the pinned contract).
  - The pinned contract must be committed, equal to HEAD and have the stated md5 (L61–63); soap.py is checked against d90c23e2 (L64).
- Provenance:
  - START and END blocks hold git HEAD, branch, `git status --porcelain` of the scope, and md5s of run_d6.sh, d6_onestep.py, repro_ok.sh, gate_check.py, check_repro.sh, oh1.py, bso.py, yardstick_seq.py, series.py, rootR.py, runq.sh and the inputs (L26–27, L39–44).
  - The reference θ md5s reach the provenance through the refcheck lines (L76).
  - provcmp prints PROVENANCE UNCHANGED or CHANGED (exit 5).
  - D6 OK is printed only after RC = 0 and PROVENANCE UNCHANGED (L88–90).
- Chaining (my D3/D4 finding): onestep starts only if the replay's provenance file ends with `D6 OK` (written only on exit 0 plus PROVENANCE UNCHANGED) and was written by the same d6_onestep.py md5 (L66–70). PASS.
- Exit codes: refcheck failure exits 6 before the replay; replay and onestep RC are kept and exit 6 at the end (L89), after the END block. There is no `|| true`. The tee pipe status is checked by PIPESTATUS (L88). `set -u` (no pipefail, but every pipe whose status matters is checked).
- Output directory: refuses a non-empty OUTD (L18).
- Device: YDEV defaults to cuda and is exported; oh1.py L46–48 exits if YDEV differs from the device yardstick_seq picked. Smoke switches are unset on gated runs (L73). YLOSS must be ce (L16).
- Processes: no pkill or killall. Each python step runs under `timeout --signal=TERM --kill-after=30 30m` (the cost is 5–10 min). Only its own child is killed.
- Verdict: PASS.

Radius: D6 runs the root test on u/|u| and rescales (contract L39: "u is normalised before the root test and ρ̂ rescaled (p7r5_item2 overflow; exact by BEST_STEP Thm 3.1)"). It reaches rootR.norms through oh1.root_R. RHOFIX-B2 (rootR plus oh1 "union sums") is to install with gate v6 before D6 runs.
- B2 is not yet audited by me. It must come to me before install and must reproduce the installed radii where finite, as variant B did.
- D6's CODE SIGN is written at the bench tree that includes B2 (and d6_onestep.py, run_d6.sh).

USES: run_d6.sh d6_onestep.py oh1.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh check_repro.sh
(Literal closure from run_d6.sh, computed with gate_check's walk on a scratch file set: the files above plus the machinery gate_check.py and runq.sh, which v6 excludes from USES and binds to HEAD. External: soap.py d90c23e2, pinned in EXTERNAL.json. Data read: the two reference θ files, md5-checked by check_ref; the replay outputs, md5-checked.)

RUN: d6_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh replay $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states 150,500
RUN: d6_onestep_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5
(Order: d6_onestep_ce_s5 only after d6_replay_ce_s5 ends with D6 OK. The wrapper enforces this; queue with after= until gate v6's PLAN is installed. The active note must hold these same two RUN lines.)

QUOTE: bs_optimizer/bench/oh1.py | device pinning (code audit OH1v4, Device): YDEV (cpu|cuda) is required and must be the device

Should-fixes, non-blocking:
- SF1. Label the +inf ("no finite edge in the ρ̂₂₄ estimate") uncapped steps "unclassified (no finite edge in the estimate; not inside R by an error bound)" in the ONESTEP and ZTEST lines, as the cap-set steps are. ESTIMATORS E10.5: a step known only by an estimate is never "inside". After B2 changes rootR's norms, an underflowing envelope could also give +inf, so the count must stay visible.
- SF2. tm5 W-T2's optional log-growth spread readout.

CODE: PASS
Sign after install (with RHOFIX-B2 and gate v6, at the tree that includes them) and tm5's delta.

## SIGN at the installed tree 53124774 (code auditor fork of cam, 2026-11-30)
RULES_AT: 1919c28 HEAD: 79324d2 FRAME_DIFF: read
Frame diff 1919c28..HEAD read (CHARTER appendix and SWARM_SETUP §0c additions: node rules, login-GPU class, one-pass-per-directory, CARRIED, MACHINERY, mechanical lines, workers as forks); none changes what a code signature requires under the installed gate v5.1.
Install check. Commit a97b558 installed d6_onestep.py (md5 3798cd92…) and run_d6.sh (3ff2f334…, mode 755); both are byte-identical (cmp) to the files my delta audit passed, $SCRATCH/hn_logs/held/D6/code_r46b/bench_d6_onestep.py and run_d6.sh. `git rev-parse HEAD:bs_optimizer/bench` = 531247743e81420f19b256587e5993bd40eff5e7; gate_check.bench_state(that tree) returns no problem (no file differs from HEAD, no extra file).
RHOFIX-B2 on D6's path. D6 reaches the radius only through oh1.root_R (oh1.py L613–615) → rootR.radius → rootR.norms, which now computes the per-order norms by ssq_safe (rootR.py L26–30, variant B). My B2 audit (RHOFIX_code.md, B2 section) lists D6 among the callers that reach rootR only through oh1.root_R → rootR.radius and shows the norms equal the installed ones to rounding wherever those were finite; D6 calls it on the unit direction u/|u| (d6_onestep.py L495). So the behaviour my delta audit passed holds: values equal where finite; finite at P7 scale; NaN or ≤ 0 ρ̂ still stops with INVESTIGATE (fix 2), +inf is labelled noedge, never "inside". Cap-binding steps differ from any pre-install log by about 1e-15 relative; D6 has no pre-install run, so nothing compares against one.
RUN lines. The active note (D6_active.md L132–133, R-H00 SIGN runs=979dfb19bb40415c57a34285c07e3072 on contract 0f3c2395…, CONSOLIDATED ALL_FOUR_PASS) holds the same two lines as this note (L146–147 above); gate_check.runs_md5(run_lines()) gives 979dfb19bb40415c57a34285c07e3072 for both, and the contract file's md5 is 0f3c239537c687e4583c94e75363c623. The lines are repeated below for the record; repeating them does not change the set.
USES: run_d6.sh d6_onestep.py oh1.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh check_repro.sh
(Import closure checked: d6_onestep imports oh1, bso, yardstick_seq; oh1 imports yardstick_seq, series, rootR, bso and the pinned soap; series imports yardstick_seq; run_d6.sh calls repro_ok.sh and check_repro.sh, and names runq.sh only in comments and in its lock-owner check (machinery, bound by the gate itself).)
RUN: d6_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh replay $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states 150,500
RUN: d6_onestep_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term
QUOTE: bs_optimizer/bench/rootR.py | entry is never formed, so a coefficient norm up to 1.8e308 stays finite
Items covered by this signature (from the audits above and in RHOFIX_code.md): R-H1 and R-H1b (every estimator against the contract and theory, tm5's trace PASS), R-H2 and R-H2a (ρ̂₂₄ labelled an estimate, 0.999 only as the labelled guard, cap-set labels), R-H3 (orders as parameters), R-H10 (runs only through runq with a lane lock; login GPU), R-H13 (repro_ok.sh before any run).
BENCH_TREE: 531247743e81420f19b256587e5993bd40eff5e7
CODE: PASS
SIGN gate=D6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=0f3c239537c687e4583c94e75363c623 bench_tree=531247743e81420f19b256587e5993bd40eff5e7 runs=979dfb19bb40415c57a34285c07e3072 items=R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H10,R-H13

## v6 re-sign at bench tree 564d49f0 (code auditor fork of cam, 2026-11-30)
RULES_AT: 1919c28 HEAD: 085d8d7 FRAME_DIFF: read
Frame diff 1919c28..HEAD: CHARTER and SWARM_SETUP owner rules of 2026-11-30 (nodes, signed work moves at once, R is not the focus, structural vs wording vs code, approval before the node, one pass per directory, structural changes after a pass with CARRIED lines, MACHINERY workers, mechanical lines by script); none changes what this sign checks.
Tree diff 531247743e81 → 564d49f0fada: only bench/gate_check.py changed (gate v6 rev4, ae51ac1b, installed by the coordinator). d6_onestep.py is still 3798cd92 and run_d6.sh still 3ff2f334 (mode 755), as audited (code_r46b delta) and signed at 53124774 above. D6's code behaviour is unchanged.
Walk analysis (installed v6 used_files from ./run_d6.sh, both RUN lines give the same set). Files D6 really executes or imports: run_d6.sh (entry); d6_onestep.py (run_d6.sh L75–82, shifter python -u d6_onestep.py); oh1.py (d6_onestep.py L53 import oh1: root_R, ppool, YDEV check); bso.py (d6_onestep.py L54; oh1.py L51); yardstick_seq.py (d6_onestep.py L55; oh1.py L45); series.py (oh1.py L49); rootR.py (oh1.py L50). soap/soaph/muon are pinned external code, not bench files. Every other file the walk reports is reached only through a mention in a comment, docstring or a provenance file list, never an import or call: run_tb.sh (run_d6.sh L3 comment "built on run_tb.sh"), and through it a1s1b_red.py, diag.py, stepgap.py, tb_split.py (run_tb.sh's FILES list L34), run_a1late.sh, run_a1s3.sh (run_tb.sh comments), a1late.py, a1late_state.py, a1s3_split.py (run_a1late.sh), run_a1s1a.sh, run_a1s2_ladder.sh (run_a1s3.sh), a1s2_ladder.py, run_a1s1b_red.sh (run_a1s2_ladder.sh), muon_replay.py (bso.py L483 docstring), sweepM.sh (muon_replay.py L48 docstring), sweepA3.sh, sweepM_summary.py (sweepM.sh comments), a3_summary.py, sweep0b.sh (sweepA3.sh), sweep_summary.py (sweep0b.sh), a1s1a.py (d6_onestep.py L38 docstring), validate_rootR.py (a1s1a.py log string), mse_gap_onestep.py, mse_gap_sched.py (oh1.py L151/L161 comments). v6 requires every walk-found file to be declared, so all are declared below: over-declaration only binds more files (a change to any of them requires a D6 re-sign); none of them runs in D6. repro_ok.sh and check_repro.sh are machinery (v6 binds them to HEAD and the signed tree itself) and are no longer listed.
The active note (D6_active.md, committed) holds the two RUN lines below and a RUN PLAN (L134, L158–L160); v6 runs= = runs_md5(RUN lines, PLAN/PASSMARK/PLANLOG lines) = 6d2c3f80c548c35f1d567672f406be56, equal to the active R-H00 SIGN by am4 (L164). The lines are repeated here for the record.
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d6.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
RUN: d6_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh replay $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states 150,500
RUN: d6_onestep_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5
PLAN: d6_replay_ce_s5 > d6_onestep_ce_s5
PASSMARK: d6_replay_ce_s5 | D6 OK
PASSMARK: d6_onestep_ce_s5 | D6 OK
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term
Items: R-H1 and R-H1b (estimators and theory trace unchanged since the code_r46b delta and tm5's R-H1b PASS), R-H2 and R-H2a (radius from rootR on the unit direction; B2 norms equal where finite; NaN or ≤0 → INVESTIGATE), R-H3, R-H10 (login GPU, runq), R-H13 (check_repro before the first run, newer than the last bench commit).
QUOTE: bs_optimizer/bench/d6_onestep.py | import oh1                                   # YDEV check, OH1 (ppool), root_R, seq_hashes; imports bso, series, rootR, soap
BENCH_TREE: 564d49f0fada5d63d93d4ed66712156013543f1f
CODE: PASS
SIGN gate=D6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=0f3c239537c687e4583c94e75363c623 bench_tree=564d49f0fada5d63d93d4ed66712156013543f1f runs=6d2c3f80c548c35f1d567672f406be56 uses=7663420f1736943559bc98ea98351939 items=R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H10,R-H13

## Delta audit: run_d6.sh r46c (wrapper fix after the first GPU run's exit 6), code auditor cam fork, 2026-11-30
RULES_AT: 1919c28 HEAD: a5bf679 FRAME_DIFF: read
Frame diff 1919c28..HEAD: CHARTER.md and SWARM_SETUP.md additions only (read); nothing changes this audit's items.
Scope: staged $SCRATCH/hn_logs/held/D6/code_r46c/run_d6.sh ac14919d4574d914a3d82f4940f42124 (mode 755), against installed run_d6.sh 3ff2f334; d6_onestep.py unchanged (staged bench_d6_onestep.py = installed d6_onestep.py 3798cd92db19f40ff355d1a233ea1d10). Diff run_d6.r46b_to_r46c.diff 15c29aee: 4 hunks (comment; replay OUTD = "<STATES>_wrap"; a second exists-abort on the STATES dir in replay mode, L22; onestep reads the replay provenance from <STATES>_wrap, L71–74; the D6_WRAP_SMOKE branch, L78–83). Cause confirmed in the first GPU run's log ($SCRATCH/hn_logs/node/d6_replay_ce_s5.log): refcheck OK, then "d6_onestep.py replay exit 1" because the wrapper's own provenance/refcheck/replay logs sat in STATES, which newdir() (d6_onestep.py L86–89) refuses when non-empty; the failed dir is states.failed_1826.

Write paths (fresh run, nothing under the output roots):
- replay: (1) mkdir -p "<STATES>_wrap" (L23; also creates the parent d6_replay_ce_s5/); (2) <STATES>_wrap/provenance_replay.txt (L56 >, then tee -a); (3) <STATES>_wrap/refcheck.log (L85); (4) <STATES>_wrap/replay.log (L88); (5) STATES itself, created by d6_onestep.py newdir() (L89) after its own empty-check; (6) STATES/replay.json and (7) STATES/state_k*.pt (d6_onestep.py L260, L309). The wrapper writes nothing into STATES: PASS (the FL30 bug is fixed).
- onestep: (8) mkdir -p OUT (L23); (9) OUT/provenance_onestep.txt; (10) OUT/onestep.log (L92); (11) OUT/out, created by newdir(), with onestep.json and the per-state torch.save (d6_onestep.py L533, L680). onestep only reads STATES (verified: STATES' listing is unchanged after onestep) and reads the replay provenance from <STATES>_wrap.
- Every parent exists or is created before its first write: PASS. No step writes into a directory a later step requires empty: PASS. The exists-aborts fire on a second run: replay rerun exit 3 on "<STATES>_wrap exists and is not empty"; onestep rerun exit 3 on OUT; STATES non-empty with no _wrap dir → exit 3 at L22 before any mkdir (no _wrap created).

Refusal order: FAIL (same defect as my D3 rev 3.6 fix 2). Only YLOSS (L19) and the two exists-aborts (L21–22) run before mkdir -p (L23) and the provenance START write (L56). The other refusals — runq lock owner (L58–60), clean tree (L62), repro_ok.sh (L63), contract/soap pins (L65–68), onestep's replay check (L70–75), and the D6_WRAP_SMOKE/GATE rule (L81) — run after the output dir exists and holds provenance_<mode>.txt. Test (scratch clone): a replay refused for "not launched by runq.sh" (exit 3) left <STATES>_wrap/provenance_replay.txt; the retry with the same signed path then aborted with exit 3 "<STATES>_wrap exists and is not empty". Since RUN lines fix the paths, any refusal (a stale REPRO_LOG, a doc commit racing the clean-tree check, a lock problem) forces a dir rename by hand or a re-sign before the run can be retried. Fix: run every refusal check (L58–75 and the L78–83 rule) before mkdir -p, printing ABORT to stdout only (runq.log and node/<label>.log keep it), and write the provenance START block after they pass.

D6_WRAP_SMOKE: PASS. Read only at L78/L81. With GATE set (runq.sh always passes GATE to a gated child) it aborts exit 3 "D6_WRAP_SMOKE=1 needs GATE unset and YDEV=cpu" (tested); the smoke branch also needs YDEV=cpu. A gated run without the switch unsets SMOKE, D6_SMOKE_FORCE_RHO and D6_SMOKE_THETA_MD5 (L82), so a RUN line setting SMOKE=1 directly is neutralised too. D6_WRAP_SMOKE is not in gate_check's BAD_VAR, but D6's signed RUN lines do not set it, and any RUN line that did would change runs= and would still be refused under GATE. Inert on every gated run.

FL30 end-to-end CPU run (this fork; login05; scratch clone of HEAD with the staged run_d6.sh committed, repro_ok.sh stubbed (needs the lane GPU), lock owner written by a launcher that execs run_d6.sh; real SCRATCH read-only for the pinned reference tensors and soap.py; OUT under the scratchpad; CUDA_VISIBLE_DEVICES= YDEV=cpu D6_WRAP_SMOKE=1, 8 threads; scratch deleted after, no process left):
- replay STATES 150,500: exit 0, REFERENCE MD5 OK, STATE SAVED k=150 md5 3db9893d…, k=500 md5 70428ca0…, ALLDONE replay 158 s, PROVENANCE UNCHANGED, D6 OK; STATES holds only replay.json, state_k150.pt, state_k500.pt; <STATES>_wrap holds provenance_replay.txt, refcheck.log, replay.log.
- onestep: exit 0, REPLAY OK (same d6_onestep.py 3798cd92), WRAPPER SMOKE (cut sizes), BRANCH CE line printed, ALLDONE, PROVENANCE UNCHANGED, D6 OK.
- negatives: replay rerun exit 3; onestep rerun exit 3; STATES non-empty without _wrap exit 3 (before mkdir); GATE=D6 with D6_WRAP_SMOKE=1 exit 3; refused-then-retried replay exit 3 (the refusal-order defect above).
- Agrees with the worker's smoke_r46c/out2 (replay and onestep exit 0, D6 OK; its 3 negatives exit 3); the worker's smoke used states k12/k20, this run the RUN line's 150,500.
Note (not a finding): run_d6.sh has no GPU free-memory check; D6's contract does not ask for one.

QUOTE: bs_optimizer/bench/d6_onestep.py | sys.exit("bench_d6_onestep.py: %s exists and is not empty; never overwritten" % d)
Verdict on the staged r46c wrapper: CODE FAIL. (Written as prose, not a column-0 CODE line: the gate reads the last column-0 CODE line for the task, and this verdict is on staged code; the installed tree keeps its signed lines until the fixed wrapper is installed and signed.)
Required fix (1): move every refusal check (runq owner, clean tree, repro_ok.sh, pins, onestep's replay check, the D6_WRAP_SMOKE/GATE rule) before mkdir -p "$OUTD" and the provenance START write, so a refused attempt leaves no output dir and the signed RUN line can simply be retried. Everything else in r46c passes; after the fix, a one-hunk delta check and the end-to-end CPU run again.
Sign at the new tree after the fix is installed (no sign now).

## Delta audit, staged wrapper r46d (run_d6.sh 64913aa2), 2026-11-30 (code_auditor:cam fork)
RULES_AT: 1919c28 HEAD: 28edaae FRAME_DIFF: read
Frame diff read (CHARTER appendix rules on nodes, login GPUs, MACHINERY workers, mechanical lines, restart line; SWARM_SETUP §0c): none changes what a wrapper must do.
Scope: $SCRATCH/hn_logs/held/D6/code_r46d/ — run_d6.sh 64913aa2b01566d527f4415326ced487 (755); bench_d6_onestep.py 3798cd92 unchanged (= installed d6_onestep.py); diff run_d6.r46c_to_r46d.diff f5472ce8. MD5SUMS verified.
It answers my r46c FAIL (refusal order). Refusal checks in r46d, in order, all before the first write: mode/args L19–22 (exit 2); YLOSS=ce L23 (exit 2); OUTD non-empty L25 (exit 3); replay SD non-empty L26 (exit 3); runq lock owner = this host and pid L53–55; clean tree of bench + pinned contract L57; repro_ok.sh L58; contract committed, equal to HEAD and md5 0f3c2395 L60–62; published soap.py d90c23e2 L63; onestep: replay provenance ends with D6 OK and was written by this d6_onestep.py L65–71; D6_WRAP_SMOKE=1 only with GATE unset and YDEV=cpu L73–74. First write: mkdir -p "$OUTD" L76, then the provenance START block L80–86. Before L76 the script only reads (git, md5sum, ls, repro_ok.sh, the lock owner file); pre-mkdir aborts print to stdout only (abort() L51). 13 refusal checks, all before mkdir: PASS.
Buffered check lines: note() L52 collects RUNQ/REPRO/PINS/REPLAY lines in CHK; L86 writes them into provenance in the same block as START; abort() is redefined at L78 to tee into provenance, and no abort is called after it. Between mkdir and the START write only read-only prov() runs; if that write failed, OUTD would be empty and the L25 check (exists AND not empty) still lets a retry through. PASS.
Paths: replay writes the wrapper's own files (provenance_replay.txt, refcheck.log, replay.log) to the sibling <STATES>_wrap (OUTD L20), never into <STATES>, which d6_onestep.py creates and requires empty (d6_onestep.py L88); onestep writes onestep.log and provenance_onestep.txt to OUTD and d6_onestep.py writes OUTD/out. mkdir -p of <STATES>_wrap also creates <STATES>'s parent. PASS.
BENCH/GITDIR from the script's location (L16–18): runq.sh requires cwd = bench and runs ./run_d6.sh (runq.sh L48–49, L123–124); login_run.sh does cd $R/bench and runs ./runq.sh (login_run.sh L10, L15); the gate refuses symlinks in bench (bench_state). PASS.
D6_WRAP_SMOKE under GATE: refused, exit 3 (L73–74); it is not in D6's RUN lines; on a gated run SMOKE and the smoke-only D6_SMOKE_* variables are unset (L91). PASS.
Exit codes: refcheck failure exit 6 (L96), provenance changed exit 5 (L107), d6_onestep.py failure exit 6 (L108), D6 OK only after all of them. PASS.
Should 1: L58's abort prints an empty reason when repro_ok.sh is missing (RO empty; the stderr line above names the file); use "${RO:-repro_ok.sh missing or silent}". Should 2 (observation): a refcheck or replay failure after mkdir (exit 6) leaves <STATES>_wrap non-empty, so that failed run's path must be renamed before a retry, as was done for states.failed_1826; that is a failed run, not a refusal, and is acceptable.
FL30 end-to-end CPU run (login05, scratch clone of the repo with the staged run_d6.sh and a repro_ok.sh stub committed, fake runq lock owner, YDEV=cpu, CUDA_VISIBLE_DEVICES=, D6_WRAP_SMOKE=1, GATE unset, real $SCRATCH read only for the reference θ files, outputs under the session scratchpad):
- T1 dirty tree → ABORT, exit 3, no output dir created. T2 D6_WRAP_SMOKE=1 with GATE=D6 → ABORT, exit 3, nothing created. T3 onestep before replay → ABORT (replay does not end with D6 OK), exit 3, nothing created. T4 repro_ok.sh failing (committed) → ABORT "audit forced", exit 3, nothing created (run twice).
- T5 replay 150,500 on the SAME states path after the four refusals: refcheck exit 0 (REFERENCE MD5 OK k=150, k=500), replay exit 0, STATE SAVED k=150 and k=500, ALLDONE replay 137s, PROVENANCE UNCHANGED, D6 OK, exit 0. <STATES> holds only replay.json, state_k150.pt, state_k500.pt; <STATES>_wrap holds provenance_replay.txt, refcheck.log, replay.log.
- T6 replay rerun on the same path → ABORT (<STATES>_wrap exists and is not empty), exit 3.
- T7 onestep: REPLAY OK (same d6_onestep.py 3798cd92), onestep exit 0, ALLDONE, PROVENANCE UNCHANGED, D6 OK, exit 0; rerun → ABORT (OUT exists and is not empty), exit 3.
- CPU smoke state md5s differ from the worker's CPU smoke (2f933f5a/c0b25e44 vs 721bc38f/ddfad8ef): CPU smoke sizes are not reproducible across thread settings; the gated GPU run compares its own STATE SAVED md5 in onestep, so this does not affect the run. The scratch clone and outputs are deleted.
QUOTE: bs_optimizer/bench/d6_onestep.py | sys.exit("bench_d6_onestep.py: %s exists and is not empty; never overwritten" % d)
Verdict on the staged r46d wrapper (run_d6.sh 64913aa2): every refusal before any write; my r46c fix is applied; the end-to-end run, retry after refusal and rerun aborts all behave as required.
CODE: PASS
Sign at the new tree after install (D6's RUN lines and runs= are unchanged; only run_d6.sh's md5 and the bench tree change).

## Code sign at bench tree 1d8de9de (gate v6 rev4) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: 72daf96 FRAME_DIFF: read
Install check: commit c12b9e2 installed run_d6.sh 64913aa2 (mode 755), byte-identical to $SCRATCH/hn_logs/held/D6/code_r46d/run_d6.sh, the wrapper my r46d delta passed (this note, a6e0417: all 13 refusal checks before the first write at L76, end-to-end CPU replay → onestep with retries). d6_onestep.py is unchanged (3798cd92). HEAD:bs_optimizer/bench = 1d8de9de38ce2068d77b412b22fa2fb8adb23902; the bench working tree is clean. The same commit also installed wrap_common.sh, P7i2 r16 and S5COMMON r14 files; run_d6.sh r46d does not source wrap_common.sh, and the installed gate's literal walk from run_d6.sh (entry plus RUN-line words) reaches the same 32 files as at 564d49f0, none undeclared, so USES is unchanged and uses= is the same digest. runs= over the committed D6_active.md (RUN and PLAN/PASSMARK lines) is 6d2c3f80, unchanged and equal to am4's R-H00 SIGN. The active note's CARRIED lines need no carried= field under the installed rev4.
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d6.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py
RUN: d6_replay_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh replay $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states 150,500
RUN: d6_onestep_ce_s5 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_d6.sh onestep $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5
PLAN: d6_replay_ce_s5 > d6_onestep_ce_s5
PASSMARK: d6_replay_ce_s5 | D6 OK
PASSMARK: d6_onestep_ce_s5 | D6 OK
QUOTE: bs_optimizer/bench/run_d6.sh | abort() { echo "ABORT: $*"; exit 3; }                                  # before mkdir: nothing is written
BENCH_TREE: 1d8de9de38ce2068d77b412b22fa2fb8adb23902
CODE: PASS
SIGN gate=D6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=0f3c239537c687e4583c94e75363c623 bench_tree=1d8de9de38ce2068d77b412b22fa2fb8adb23902 runs=6d2c3f80c548c35f1d567672f406be56 uses=7663420f1736943559bc98ea98351939 items=R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H10,R-H13

## D6 rev 4.8 code audit (staged code_r48) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: 7818462 FRAME_DIFF: read
Scope: $SCRATCH/hn_logs/held/D6/code_r48/ — bench_d6_onestep.py df3004ffdc35795262278c04d6669373 (installs as d6_onestep.py), run_d6.sh 2f244bd37aebf008d7dd028a01ee35a0 (755), wrap_common.sh 7cf5f346 (installed, audited PASS), README 120367b7; contract rev 4.8 bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md, md5 c82b7b9872ea5f962ab28a6b129ee5f4 (verified; CONSOLIDATED ALL_FOUR_PASS in D6_active.md). Frame changes since 1919c28 read (CHARTER/SWARM_SETUP appendix through the owner's ruling on self-dependent estimates: flagged, then judged; by design and labelled = note; unstated or able to change a decision = finding).

Result on the staged r4.8 code: does not pass yet, 2 must-fixes (below). D6 is signed and installed at older code (run_d6.sh 64913aa2, d6_onestep.py 3798cd92, sign at 1d8de9de), so this result is written as prose, with no column-0 verdict line.

(1) Data-source trace (checklist Part G; owner's ruling applied). Every estimator's inputs, by draw:
- T1 numerator ḡ_{D1}, ḡ_{D2}: mean CE gradients on D = seed 31003 (ND 1024, halves 0..511 / 512..1023), bench_d6_onestep.py L683–688 (mean_grad L417). D is checked disjoint from F (31002), the 64 batches (61000–61063) and the G̃ sets (62000–62003) (L677–678, L693–697, L724–727). The arm direction u is built from the batch reading gp of batch x and SOAP's state (batch_dirs L465–487); the numerator never touches gp or mix. So the rev 4.6 escape (O4 numerator ⟨mix,u⟩ with u = −P̃·mix, installed d6_onestep.py L489–492) is gone: contract L2/L6 "numerator independent of the direction-defining memory" holds in the code. Independent.
- O4 denominator uᵀG u on batch x (arm_scale L497): G is the target-free GN curvature on x's inputs; x also defined u through gp. Self-dependent on inputs only (no labels): by design (contract L25 "all else unchanged", rev 4.6's O4), bias not decision-changing → note.
- T2 scale |d_SOAP|/|u| (soap_scale L516–535): d_SOAP and u both come from batch x's reading; a length ratio held equal across arms, not a score against that reading (contract L22, labelled) → note.
- ρ̂₂₄ (oh1.root_R on x, unit direction, rescaled; L503–504, L526–527): x's inputs only, target-free → note.
- Scored decrease on F (scored_dec L537–544): F seed 31002, disjoint from x, D, G̃ (checked). Independent.
- Guard (T0 item 2) shares: Snu from the same 64 batches whose η is tested (L714–716, L760–772): rev 4.6's design, unchanged and labelled → note.
- Agreement rule subsets: "nocap" selects batches by the cap-set flag of the same estimate (L740); the four readings share F and the batches (not independent replicates). Both by design (contract L9: disagreement can only withhold) → note.
- self-projection η* (rec_self, L730–731): rev 4.6's numerator kept as a readout only, printed "readout only", never read by the branch → note.
- TEST (etad_test L578–656): η*_D and its SE_η from the same D (seed 63000, CPU stream; L611–623); admission r_η ≤ r_max on the same sample (selection on the estimate's own noise). Contract L21 states it only selects the numerator, and the branch is decided by the agreement rule → note. TEST's dec at the T2 scale is scored on the TEST's own F (CPU stream), independent of its batches.
No self-dependent quantity fails under the owner's ruling.

(2) The CPU TEST and its binding to the gated readout.
- The TEST runs outside the GPU gate by the contract (RUN PLAN step 1, L39: login CPU, pass/stop markers), allowed by the owner's CPU-only rule (quick job). It is not via runq, so it leaves no done.txt line and no after_run auto rows: its RUNS row and SCORED line (label d6_test_etaD_cpu) must be written by km/tm by hand, as SWARM_SETUP requires for login-node smokes. RUNS.md L505's d6_test_etaD row is the earlier test_etaD.py run (787cc838), not this one.
- Binding (run_d6.sh L52–61): the gated onestep refuses a TEST whose provenance lacks "D6 TEST OK", whose d6_onestep.py md5 differs from the current one, or whose outcome is T3; it takes T1/T2 from the provenance line. Exercised: a TEST provenance with another d6_onestep.py md5 → ABORT, exit 3, no residue; a T3 TEST → ABORT with the MISS-ROUTED text, exit 3, no residue.
- Not bound: the TEST's run_d6.sh md5, its states md5s, and its etad_test.json. Exercised: a copy of the TEST provenance with outcome edited T2 → T1 and the run_d6.sh md5 line replaced was ACCEPTED (TEST OK, numerator T1, D6 OK). The states pins are constants checked in both modes, so the states cannot differ while run_d6.sh is unchanged; but a TEST made under an older run_d6.sh (other pins) would pass, and a hand edit is undetected. Deliberate edits are outside the gate's scope; still a should (S1).
- Determinism: two TEST runs on login05 gave the same outcome (T2) and the same admission flags on every row, but values differ in the low bits (η*_D, r_η ≤ 3.3e-7 relative; dec ≤ 2.9e-5; CPU thread reductions). An r_η within ~1e-6 of r_max could flip T1/T2 between reruns (S2).

(3) Replay states made by d6_onestep.py 3798cd92. load_states (L546–575) checks replay.json's writer ∈ {3798cd92, self} AND each state file's md5 against replay.json's saved md5 AND against YSTATES_MD5 (the wrapper pins S150 5cdec3c8…, S500 67f6af5b…, run_d6.sh L27, L45–46, L67). The wrapper also requires the replay provenance to end D6 OK and list d6_onestep.py 3798cd92 (L47–49). Verified on disk: $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states/state_k150.pt 5cdec3c8…, state_k500.pt 67f6af5b…, replay.json writer 3798cd92; provenance_replay.txt lists run_d6.sh 64913aa2 (r46d, my PASS a6e0417) and d6_onestep.py 3798cd92 (my PASS), PROVENANCE UNCHANGED, D6 OK; replay.log REPLAY OK k=10,20 at rel 0, STATE MATCHES F20 k=150/500 at rel 0; done.txt: d6_replay_ce_s5 exit=0 on login01 (the earlier exit=6 attempt is the states.failed_1826 dir, not read). Bound.

(4) am4's points.
- Must-fix 1 (R-H1, decision rule): the T3 rule differs from contract L23. Contract: "(T3) dec_a < 0 at every scale tried below the cap → no GPU readout". Code (L638–641, L651): T3 when T1 fails and NO arm-a batch has a positive decrease at the T2 scale (t2_pos); the decrease at η*_D (dec_D, computed at L632) is ignored, and "≤ 0" stands for "< 0". So a TEST with dec_a > 0 at η*_D on some arm-a batch but ≤ 0 at SOAP's step scale reads T3 and skips the readout, where the contract says T2 (readout runs). Fix: t2_pos (or a "some scale positive" flag) also set when an arm-a batch has 0 < η*_D below the cap with dec_D > 0; or a contract line if the code's rule is intended (theory/active).
- Must-fix 2 (R-H6 / owner's ruling: unstated, can change a decision): η*_D ≤ 0 → a counted zero step that enters dec and Z (arm_scale L509–510; rec "nonneg"). The count is printed, but the convention is not in the contract (only the README). It can change the branch: a zero dec_a on a batch where dec_b > 0 raises Z^A = gain − 0.05·dec_a for that batch, and zeros also move dec_a's resolution test. In the smoke's T1 path, D2 at k=500 gave η*_D ≤ 0 on all arms (dec 0.0), so the case is reachable. Fix: either a contract line (theory admin's ruling) that a zero step is the intended reading and how it enters Z, or the code withholds a reading (None → (C)) where any arm in that numerator half has a zero step.
- T2 collapses the D1/D2 axis (L700–706): with one common scale there is no numerator half, so the four readings become two duplicated pairs; no degenerate SE arises (the crossed SE over batches × F is computed as usual). Consistent with contract L22, but L9 still says "four readings"; a wording line for the RUN note (S3).
- The smoke-only radius override D6_SMOKE_FORCE_RHO (L505, L528) needs SMOKE=1 in Python, and the wrapper refuses SMOKE, D6_SMOKE_FORCE_RHO, D6_SMOKE_THETA_MD5, YD6NUM, YSTATES_MD5 on a gated run (run_d6.sh L21) and unsets SMOKE and the smoke hooks (L71). Exercised: each refused under GATE, exit 3. Inert.
- INVESTIGATE exits 8 everywhere (investigate() L411–414; replay paths 1 → 8); the wrapper passes 8 through after wc_end (L84–86). Exercised: forced NaN ρ̂ (smoke) → "INVESTIGATE k=150 batch 0 arm a09 T2: rho^_24 = nan", exit 8. STATE MD5 MISMATCH / OVERLAP exit 1 → wrapper exit 6, and their lines are tee'd into provenance (grep prefixes STATE, OVERLAP), matching the RUN PLAN stop markers (contract L40).

(5) Wrapper (checklist Part G: FL29, FL30, refusal order, no output rewriting). Every refusal runs before wc_begin (run_d6.sh L32–62); wc_begin creates OUTD and the provenance; the Python creates OUTD/out (newdir L90–94, refuses non-empty); nothing is written into the states dir or its _wrap dir (read only); non-finite values are never rewritten (stdout tee'd unchanged). End-to-end CPU runs on login05 (scratch clone of HEAD with the staged files committed; real replay states read only; D6_WRAP_SMOKE=1, YDEV=cpu, CUDA_VISIBLE_DEVICES empty; deleted afterwards):
- refusals: GATE set with the smoke switch; YDEV=cuda for the TEST; onestep without a valid TEST; missing states; replay mode (usage, exit 2); rerun into a non-empty OUT; stale TEST; T3 TEST; smoke variables under GATE — each exit 3 (2 for usage), no residue;
- TEST → D6 TEST OK, ETAD TEST DONE outcome=T2, exit 0; rerun → same outcome;
- onestep T2 via the wrapper → BRANCH CE (C) at both weights, MISS-ROUTED printed, PROVENANCE UNCHANGED, D6 OK, exit 0;
- onestep T1 via the wrapper (TEST provenance copy edited to T1) → numerator T1, D1/D2 decreases per arm, D6 OK, exit 0 — the T1 path through the wrapper works;
- forced NaN ρ̂ → exit 8.

Should-fixes: S1 bind the TEST fully: the gated onestep checks the TEST provenance's run_d6.sh md5 and states md5s equal the current ones, and reads the outcome from etad_test.json, printing that file's md5 into its own provenance. S2 make the TEST deterministic (torch.use_deterministic_algorithms(True) and a fixed thread count for the TEST), or print the r_η margin to r_max. S3 RUN note wording: under T2 the agreement rule's D1/D2 axis collapses. S4 the TEST's RUNS row and SCORED line are by hand (no done.txt line).

RUN/PLAN notes: d6_test_etaD_cpu stays a login-CPU PLAN item outside the gate (no RUN line); the gated RUN line d6_onestep48_ce_s5 (run_d6.sh onestep <STATES> <OUT> <TEST dir>) is written after the fixes and install, with the TEST dir path in it.
USES: run_d6.sh wrap_common.sh d6_onestep.py oh1.py bso.py yardstick_seq.py series.py rootR.py stepgap.py diag.py a1s1a.py a1s1b_red.py a3_summary.py muon_replay.py mse_gap_onestep.py mse_gap_sched.py validate_rootR.py sweepM.sh sweepM_summary.py sweep_summary.py sweepA3.sh sweep0b.sh run_a1s1a.sh run_a1s1b_red.sh
(the installed gate's literal walk from the staged run_d6.sh, 24 files; executed or imported: run_d6.sh, wrap_common.sh, d6_onestep.py, oh1.py, bso.py, yardstick_seq.py, series.py, rootR.py and their imports; the rest are reached through comments, docstrings or provenance lists.)
QUOTE: bs_optimizer/bench/d6_onestep.py | sys.exit("bench_d6_onestep.py: %s exists and is not empty; never overwritten" % d)
Sign at the new tree after the two fixes, install, and tm5's R-H1b.
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.

## Delta audit, D6 code_r50 (supersedes r49) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: 21c0e4d FRAME_DIFF: read
Scope: staged $SCRATCH/hn_logs/held/D6/code_r50/ — bench_d6_onestep.py 96a505e7 (installs as d6_onestep.py), run_d6.sh 142656cc (755), wrap_common.sh 7cf5f346 (installed, audited PASS), README f7d5198b; MD5SUMS verified (6/6 OK). Contract rev 4.8 (c82b7b9872ea5f962ab28a6b129ee5f4; the wrapper pins it). Basis: my rev 4.8 section (49482db) and tm5's ruling (D6_theory.md; theory5/d6_r49_ruling.md). r49 was not finished (superseded).

Must 1 (contract L23, "(T3) dec_a < 0 at every scale tried below the cap"): PASS. etad_test sets a_nonneg if arm a's decrease is >= 0 at the T2 (SOAP step length) scale, or at eta*_D where eta*_D > 0 (bench_d6_onestep.py L667–668); outcome T3 only if no such case (L672). Under r50 the TEST also scores a negative eta*_D at its signed, capped step (dec_D at eta_Dc, L649–650), but that step runs along −u, not a scale along u, so it is rightly not one of the "scales tried" for T3 (T3 asks whether u descends for arm a at any scale below the cap). Exercised: forced dec_a < 0 at every scale → outcome T3 (worker smoke test_T3, MISS-ROUTED printed); the wrapper refuses a GPU readout on a T3 TEST.
Must 2 → tm5's form: PASS. arm_scale (L511–516): eta = eta_s if no finite edge, else math.copysign(min(|eta_s|, RCAP·rho), eta_s), RCAP = 0.999 (L69, the owner's labelled guard), rho = ρ̂₂₄ on the unit direction rescaled by |u|. Line-by-line against oh1.py cap2 (L1066–1078: top = rcap·Rv; if |eta| > top: eta = copysign(top, eta)): the same function of (eta, top). bind = |eta| < |eta_s| (cap-set, counted, printed in the ONESTEP line "cap-set (at 0.999*rho^_24, unit-direction estimate; may have left R)"). Nothing is excluded: keep = all batches (L769), means over all cells (L811), the guard over all cells (L802). ETAD_NONPOS lines print the count per state, arm and half (L760–763). NaN or ≤0 ρ̂ → INVESTIGATE exit 8 before the step (L509–510); +inf → uncapped, counted "noedge". Exercised in my CPU run: all cells forced η*_D ≤ 0 → ETAD_NONPOS n=2 of 2 for every arm/half, "signed step along -u, capped two-sided; kept in Z, the dec_a test and the guard", exit 0; forced NaN ρ̂ → INVESTIGATE, exit 8.
Guard change (negative step scored as share 0, can only withhold (A)): PASS — it is the contract's object, not a code-level choice. The contract's guard is T0 item 2 (theory/DESIGN.md Statement T0): "For a_q > 0 the block radius is < 1 iff a_q < 2"; Jury's p(1) = a(1 − w) > 0 iff a > 0, so a_q ≤ 0 (a step along −u) is outside the stable range by T0 itself. gshare counts only directions with block_radius < 1 and a_q > 0 (L797, unchanged since r48); r50 only stops dropping the negative cells. A negative step therefore makes the guard fail, which can only withhold (A); it cannot produce (A) or (B). Exercised: all-negative forced case prints "GUARD … share min 0.0000 … holds False/False/False".
S1 (TEST binding): PASS for every single-file edit, should S1b for a consistent two-file edit. Exercised on login05: a TEST provenance with another state_k500.pt md5 → refused ("did not read state_k500.pt 67f6af5b…", exit 3, no residue); another run_d6.sh md5 → refused (exit 3, no residue); etad_test.json outcome edited alone → refused (worker R5, json ≠ provenance line). But editing BOTH the json's outcome and the provenance line (T2 → T1) was accepted and ran the T1 readout (my tam_both, exit 0). This needs deliberate edits to two files (the class the gate's docstring puts out of scope, like forging runq.log and a repro trailer), so it is a should, not a must. Should S1b: record the json's md5 in the TEST provenance at write time (wc_end's output list) and have onestep compare it.
S3: README notes the T2 collapse (present). S2 (low-bit TEST differences on rerun): unchanged, should.
Smoke hooks under GATE: PASS. wc_refuse_on_gate lists SMOKE, D6_SMOKE_FORCE_RHO, D6_SMOKE_THETA_MD5, D6_SMOKE_FORCE_ETAD_NEG, D6_SMOKE_FORCE_DEC_NEG, D6_SMOKE_FORCE_T1, YD6NUM, YSTATES_MD5 (run_d6.sh L17); each Python hook also requires SMOKE (L66), which the wrapper unsets on a non-smoke run and refuses under GATE. Exercised: GATE=D6 with D6_SMOKE_FORCE_ETAD_NEG → exit 3, no residue; GATE=D6 with D6_SMOKE_FORCE_T1 → exit 3, no residue.
Part G checklist. Data-source trace: unchanged from my rev 4.8 section (numerator ḡ_{D1}/ḡ_{D2} only from D, seed 31003, overlap-checked); r50 adds no input. Self-dependence: none new. FL29/FL30 and refusal order: every refusal before wc_begin (wrap_common v1); end-to-end below. Output rewriting: none (INVESTIGATE never rewritten).
Wording (should): the arm_scale docstring (L493) still says "eta <= 0 …: zero step, counted"; update it to the signed step.
T1 path: exercised through the wrapper end to end (forced T1 TEST, then onestep with all cells η*_D ≤ 0 → exit 0, branch readings printed); with nothing excluded, the T1-continue path no longer stops on INVESTIGATE at smoke size.

FL30 end-to-end CPU run (login05; scratch clone with r50 committed; real replay states read-only; driver pid 838753; scratch deleted after): test → outcome T2, exit 0 (32 s); rerun into the TEST dir → exit 3 (exists); onestep T2 → exit 0, BRANCH READINGS printed (24 s); rerun → exit 3; edited states md5 / run_d6.sh md5 in the TEST provenance → exit 3, no residue; json+provenance both edited → accepted (S1b); forced T1 TEST → exit 0; onestep with every cell η*_D ≤ 0 → exit 0, ETAD_NONPOS counted, guard share 0; forced NaN ρ̂ → INVESTIGATE exit 8 (14 s); GATE + smoke hooks → exit 3, no residue.

Install order (condition, not a code fault): S5COMMON's readout requires the installed d6_onestep.py to be the replay's writer (3798cd92). So this r50 install must FOLLOW s5c_readout13_ce_s5, or that check must pin the writer's md5 explicitly. run_d6.sh r50 itself checks the replay states' writer by md5 (REPLAY_CODE 3798cd92) and the states by md5, so D6 r50 reads the old states correctly after install.
USES: a1s1a.py a1s1b_red.py a3_summary.py bso.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1s1a.sh run_a1s1b_red.sh run_d6.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py validate_rootR.py wrap_common.sh yardstick_seq.py
(the installed gate's literal walk from run_d6.sh r50 in the scratch clone: 24 files; D6 executes run_d6.sh, wrap_common.sh, d6_onestep.py, oh1.py, bso.py, yardstick_seq.py, series.py, rootR.py; the rest are comment/docstring hits, declared.)
QUOTE: bs_optimizer/bench/d6_onestep.py | print("STATE MD5 MISMATCH: replay.json was written by code md5 %s, this is %s" % (
CODE: PASS
Sign at the new tree after install (after s5c_readout13_ce_s5) and tm5's R-H1b.
