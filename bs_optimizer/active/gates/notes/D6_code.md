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

SIGN after install and the theory admin's R-H1b.
