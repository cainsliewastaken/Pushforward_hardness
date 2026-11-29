# Code audit: A1 stage 1a (a1s1a.py, rootR.py, validate_rootR.py, run_a1s1a.sh) against contract v5 + checklist C1-C10

Auditor: independent code reviewer; I did not write the code. Review by reading only (no Python on this machine). No edits to the code.
Files read: `proj/A1_stage1a_contract_v5.md`, `calib/v5_consolidated.md` §4, `bench/{a1s1a,rootR,validate_rootR}.py`, `bench/run_a1s1a.sh`,
`bench/{series,stepgap,bso,diag,yardstick_seq}.py` (relevant parts), `bench/soap_published.py` (the SOAP step and refresh logic),
`bench/{runq,sweep0b,check_repro}.sh`, `proj/tf_check.py` (`radius`, import-time code; local md5 = e6ac4df6..., the pinned value).

```
VERDICT: NOT READY. 4 BLOCKING, 19 minor.
B1  rho dict aliasing: order-24 records get a rho32 key, so validation fails at every exit/step-back check (always in the smoke)
B2  decision rule (d): the run-off diagnostic (change in head/hb) is not computed or reported
B3  provenance: the check_repro.sh log path is "not given" with the contract's own commands
B4  bracket outer point has no L_F in the "gradient met, order 32 fails" branch
```

## 1. BLOCKING findings

### B1. A record's `rho` dict is the same object as the check's `rho` dict; later `update`s corrupt the order-24 records (validation fails)
- `a1s1a.py:128-134`: `root_test` builds `r`, stores **the same dict** in the record (`"rho": r`) and returns it.
- `a1s1a.py:431-432`: the check stores that dict (`c["rho"] = r`). Then three places mutate it:
  - `:441` exit branch: `r.update(root_test(..., K32, ...))`;
  - `:447` gradient branch: `r.update(...)`;
  - `:474` step-back: `c["rho"].update(root_test(...))`.
- Effect: the order-24 record (`run_X_chkj_D_K24_norms.npy`, `len` 25) ends up with `rho = {rho24, rho32}`. `validate_rootR.py:101-107` then takes `nk[:33]` of a 25-entry vector (silently 25 entries), computes the order-24 radius, and compares it with the saved `rho32`. That is a guaranteed `step 2` and `step 5` failure, so the result is "VALIDATION FAILED" and the wrapper exits 6.
- In the smoke, every run is forced to exit at check 1 (`:437`), so the smoke always fails. In the pilot, it fails at every exit and every step-back to a check.
- The `rho24` of the order-24 record is also overwritten with the prefix value from the order-32 series. The exit decision used the direct value, so the reported number may not be the one the decision used (see m15).
- **Fix** (`a1s1a.py:134`): `"rho": r,` → `"rho": dict(r),` (the record keeps its own copy, and the returned `r` can be updated freely). The starts are unaffected: `run_lbfgs:413` already copies them with `dict(start["rho_D"])`.

### B2. Decision rule (d): the run-off diagnostic is missing
- The contract ("Decision rule (d)") requires the spread of the lowest feasible $L_D$ across the 4 runs "with the run-off diagnostic (the size of the change in `head`/`hb`)".
- `a1s1a.py:363-364` reports only the spread. There is no `head`/`hb` quantity anywhere in the file.
- **Fix**, after `:364`:
  ```python
  RES["runoff_head_hb"] = {}
  for n_ in starts:
      inn = RES["runs"][n_].get("inner")
      if inn:
          dd = torch.load(os.path.join(OUT, "tensors", inn["file"] + ".pt"))
          RES["runoff_head_hb"][n_] = {"head": float(dd["head"].norm()), "hb": float(dd["hb"].norm()), "all": norm(dd)}
  ```
  Add the same for each run's final check, if the owner wants the run-off along the whole run.

### B3. The `check_repro.sh` log path is not recorded with the contract's commands
- The contract (wrapper step 2) puts "the `check_repro.sh` log path" in the start block.
- `run_a1s1a.sh:172` writes `${REPRO_LOG:-not given}`. The contract commands (§Commands 2-3) never set `REPRO_LOG`, and `check_repro.sh` prints the path only to its own stdout. So `provenance.txt` will say "not given", and the run cannot be tied to its reproduction check.
- **Fix** (`run_a1s1a.sh`, before `START=`):
  ```bash
  REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
  ```
  Optionally, abort if that log has no `end/floor 1.3642` ARM line.

### B4. The bracket's outer point lacks $L_F$ in the "gradient test met, order 32 ≤ 1" branch
- The contract (Scope 3, "The bracket") requires $L_D$, $L_F$ and $\hat\rho_D$ at both orders for each bracket point.
- `a1s1a.py:452` sets `out["outer"] = dict(c)` with no `L_F`. The exit branch (`:442`) includes it.
- **Fix:** `dict(c)` → `dict(c, L_F=loss_on(add(th64, d), xF, yF))`.

## 2. Contract requirements: met / not met

| Requirement | Status | Evidence |
|---|---|---|
| Scope 1: $\hat\rho_D$, $\hat\rho_F$ of $d_{\rm SOAP}$ at 24 and 32 | met | `a1s1a.py:238-242`. Order 24 is the prefix of the order-32 series (`:129-130`). `inv_rho` is reported (Ki5). |
| Scope 2: 4 starts with $L_D$, $L_F$, decrease on $F$, $\hat\rho_D$ 24/32 | met | `:286-303`. Zero start gives exact zeros beyond order 0 (series.py `lin`/Cauchy products), so `inf` (rootR:25-26). |
| `lbmin` settings (rates, 1500 iterations, 256 minibatch, global RNG `manual_seed(31003)` right before, edge check on D[:256] every 10, final rescale on all D, choice by $L_D$ on D) | met | `:252-253`; stepgap.py:144-170 (`ceiling`). Runs in float32, as in stepgap. |
| pcg2: 2-iteration PCG, grid $[10^{-4},1]\,s_{\max}$, $s_{\max}=0.999/r_{\rm lin}$ on D, scored on D | met | `:258-284`; stepgap `line` grid `smax*10**(-4*(1-i/24))`. See m10 (which basis) and m13 (cg corner case). |
| Scope 3: LBFGS settings (strong_wolfe, history 20, max_iter 25, max_eval 625, tolerances 0), float64 | met | `:401-402`; params are float64 leaves (`:399`); the closure is all float64 (MASK fp32 is promoted). See m6 on the 625 bound. |
| ≤12 blocks / 300 iterations | met | `BLK`, `NBLK` (`:53-54`). |
| `n_iter` and evaluation count per block | partly | n_iter difference: yes (`:424-426`). Evaluations: cumulative only (m7). |
| Check after each block: $\hat\rho_D(24)$, gradient ratio vs $\lvert\nabla L_D(\theta)\rvert$; θ saved at every check | met | `:428-431`. Saved as the step $d$ relative to the saved θ150, float64. |
| Exit at first $\hat\rho_D(24)\le1$; order 32 there (outer); (e) on gap | met | `:437-445`. |
| Step-back: order 32 at last ρ24>1 check, walk back to the start; first passing at both orders = inner | met | `:463-479`. |
| Cap at 300 with the same step-back | met | `:460-461` and the step-back loop. |
| Interior check (both orders >1, gradient ≤1e-4) | met | `:446-451`. |
| Scope 4 names; no $d^*$ | met | `:342-365`. Starts and run inners are pooled; the candidate is named only if lowest. |
| States/indexing: θ150 = after 150 calls; $d=\theta_{151}-\theta_{150}$; prints `state["step"]` | met | `:190-205`. The loop is identical to `bso.run_soap` (lr schedule `LR*(1-(k-1)/K)`, betas (0.9, 0.95), pf 10, wd 0, `zero_grad`, backward, step). SOAP (soap_published.py:129-209) skips call 1; call k has internal step k−1 and refreshes after the update when (k−1)%10==0. So call 151 uses call 141's basis, and `Qs` (`:196`, snapshotted before call 151) is that basis. The prints give 149 / 150. |
| Fail-safe YLR/YK | met | `:31-33` (also YOUT). |
| Data D 1024/31001, F 2048/31002, F reporting only, overlap counted | met | `:223-229`. The full T+1 sequence is rebuilt for the overlap. F is used only in `loss_on` (L_F) and the F root test. |
| Root test: rootR port, `arange(len//2,len)`, window 8, floor 1e-300, 1e-280→inf, float64 | met | rootR.py:11-30 match tf_check.radius line by line; `np.polyfit` deg 1 is the same least-squares slope. Indexing: `taylor(...,k)` returns k+1 coefficients, so the norm length is k+1 (25 / 33). |
| a1s1a never imports tf_check | met | No import. |
| Saved: norm vector at the highest order + saved ρ; one full array (d_soap, D, 32) | met | `:131-140`, `:238`; size 33·1024·32·256·8 B = 2.2 GB. Broken by B1 until fixed. |
| Validation steps 1-6 in order, own process, 1e-10, 1e-12 | met in code; fails at run time (B1) | validate_rootR.py:86-140. rootR runs before `import tf_check` (`:93-115` vs `:118-119`). tf_check's import-time code is safe (`__main__` guard at line 362) but needs `scipy` (m19). |
| Sources reported (linearised, labelled estimate) | met | `:133-135`. TAGS order matches `series.LAST["rates"]`. |
| Envelope gradient once, timing only | met | `:318-335`. |
| Wrapper steps 1-6 | met except B3 | run_a1s1a.sh:152-201. Aborts with `tee -a` (`:174-175`), md5 of all 11 files (`:159`), logs captured with `2>&1`, START = END check, both exit codes required. |
| Imports recorded at start and end; subset check | partly | Start: logged (`a1s1a.py:181-183`). End: only in results.json, plus a non-fatal flag (`:386-388`); the wrapper never sees it (m8). Subset check matches by basename only (m9). |
| `$YOUT` contents: manifest, overlap, coeffs, tensors (float64) | partly | Manifest `:389-390`. θ150 and $d_{\rm SOAP}$ are saved in float32 (`:219-220`, m11). |
| Decision flags (a)-(e) | partly | (c) `:246-247`; (e) at `:243-245`, `:297-298`, `:443-444`, `:453-454`, `:475-476`; (d) spread `:363-364` but no run-off (B2); (a)/(b) only implicit through `names` (m14). |
| `lbmin` fact label | met (wording) | `:304-309`. It says "divided by" where the contract has "÷"; the K4 name is meant to be exact (m16). |
| Cost gate on the worst case | met | `:369-382`. See m4 for under-scaled parts. |

### Checklist C1-C10

| Item | Status | Evidence / note |
|---|---|---|
| C1 norm-vector length, both vectors saved | met | Separate K24 and K32 files per check (`:131`). Order 24 for 32-records comes from the prefix (`:129-130`). Validation uses `nk[:order+1]`. **Broken by B1** until fixed. |
| C2 step-6 tolerance 1e-12 in code and log | met | validate_rootR.py:58, :132. |
| C3 default dtype recorded | met | `a1s1a.py:176`; checked at validate_rootR.py:83-85. |
| C4 stalled block, n_iter difference | met | `:424-426`, `:456-458`. |
| C5 (e) at stepped-back checks | met | `:475-476` (flags any check with a gap over 5% met in the step-back). |
| C6 infeasible start → "no feasible point"; (e) only on gap | met | `:415-416`, `:491-493`. |
| C7 order 32 before the interior label; failure = exit with step-back | met except B4 | `:446-455`. |
| C8 smoke forces stop and step-back; YITERS/YCEIL meaning logged | partly | Forced exit and reload hook `:437-440`, `:480-487`. The real reload branch `:472-474` (where B1 also bites) is never run in the smoke (m3). The YITERS/YCEIL meaning is in results.json `settings.meaning` but not in run.log (m3). |
| C9 projection: worst with 12 step-backs, expected per revised P3, gate on worst | met | `:375-382`. Some terms are under-scaled (m4). |
| C10 lbmin label, "not F8", A6 condition, "stand-in" | met | `:304-309` (see m16). |

## 3. Minor findings (no wrong number, but fix before or at the pilot)

- **m1. Stale files in `$YOUT`** (`a1s1a.py:59-60`, `:389-390`).
  - `exist_ok=True`, and the manifest lists everything in `coeffs/` and `tensors/`. A rerun into the same `$YOUT` (likely after the smoke fails on B1) mixes the old run's files into the new manifest, which makes them untraceable.
  - Fix: in the wrapper, before START, abort if `$YOUT/coeffs` or `$YOUT/tensors` is non-empty, or `rm -rf "$YOUT"/coeffs "$YOUT"/tensors "$YOUT"/results.json`.
- **m2. Smoke forced exit is logged as "left R"** (`:442`).
  - Fix: `out["end"] = ("forced exit at check %d (smoke hook)" % j) if c.get("forced_exit_smoke") else "left R at check %d (order %d)" % (j, K24)`.
- **m3. C8 coverage and log of meanings.**
  - With YITERS=3 there is one block, so the step-back always reaches check 0, which already has rho32. Lines `:472-474` (reload a check plus `c["rho"].update`) never run in the smoke.
  - Suggest: in smoke, `BLK = 1` and `NBLK = ITERS`, with the forced exit at `j == 2`, so that check 1 goes through the real reload branch. This still reduces only the iteration counts.
  - Also log `RES["settings"]["meaning"]` in the header line `:179`.
- **m4. Projection under-scales the largest item and resets the memory peak.**
  - `tceil` (`:374`) scales the smoke `ceiling` time, but its edge checks run on D[:256] = 64 sequences, against 256 in the pilot, and its final rate and loss on 64 against 1024. That `lbmin` share is under-projected by up to about 4×.
  - Fix: time one `sg.rate(th, dS, xT)` on the 256 chunk and add `CEIL/10*3*t_rate*(1500/CEIL)` plus 3× the 1024 final evaluations.
  - `torch.cuda.reset_peak_memory_stats()` (`:319`) erases the peak of the earlier phases, so `peak_gpu_GB` in the smoke is not the run's peak. Fix: store `torch.cuda.max_memory_allocated()` before the reset as `peak_gpu_GB_before_envelope`.
- **m5. "With the gradient" timing exists only at order 24, N=64** (`:331`).
  - The contract asks for each order with and without the gradient. Fix: repeat the envelope timing at K32 (timing only).
- **m6. `max_eval` bound comment is wrong** (`:55`).
  - torch `_strong_wolfe` uses up to 1+max_ls = 26 evaluations per iteration, so a block can use up to 1+25·26 = 651 > 625.
  - The contract fixes 625, so keep it. But a block cut by the evaluation cap would have fewer than 25 iterations and could be misread as stalled (C4).
  - Fix: log per-block evaluations (`ev - prev_ev`), and in the stalled test add `and ev_blk < MAX_EVAL` (otherwise end as "evaluation cap hit").
- **m7. Per-block evaluation count not logged** (`:425`). The count is cumulative only. Same fix as m6.
- **m8. End-of-run imports not written to run.log** (`:386-388`).
  - The wrapper's subset check sees only the start list, and "IMPORTS CHANGED" is a non-fatal flag.
  - Fix: log the end list with the same `import md5` lines, and `sys.exit(7)` on a change, after writing results.json.
- **m9. Wrapper subset check matches by basename** (`run_a1s1a.sh:191`).
  - A same-named file at another path with the same md5 passes.
  - Fix: build the list with absolute paths: `md5sum $(for f in $FILES; do readlink -f $f; done)`, and compare `$2 == path`.
  - The parsing itself is correct for both log formats (`[   1.0s] import md5 <h>  <p>` and `import md5 <h>  <p>`).
- **m10. pcg2 basis not recorded.**
  - `Qs` is the basis call 151 used, before its refresh (`:196`, `:269`). That is correct and consistent with stepgap's semantics: stepgap's checkpoints are never refresh calls, so there pre and post are the same basis. Here call 151 *is* a refresh call, so post differs.
  - Fix: add `RES["pcg2_line"]["basis"] = "SOAP Q used by call %d (before its refresh)" % (STATE+1)`.
- **m11. θ150 and $d_{\rm SOAP}$ saved as float32** (`:219-220`). The contract says float64. The cast is exact, so no information is lost.
  - Fix: `save_t(..., d64(th))`, `save_t("d_soap", d64(dS))`.
- **m12. F1c cross-check never flags a mismatch** (`:209-218`).
  - Fix: `if abs(held/ref[0]-1) > 0: RES["flags"].append("state differs from F1c at k=%d" % STATE)`. check_repro already demands an exact match.
- **m13. `stepgap.cg` NameError corner case.** If `qGq <= 0` at iteration 1 (stepgap.py:263-276), `rn` is undefined. This is pre-existing code and unlikely here; if it happens the run crashes cleanly.
- **m14. Branches (a)/(b) not flagged explicitly.**
  - Fix, after `:362`: `RES["flags"].append("(a)" if pts and pts[0][2] else "(b)")`.
  - Also add `(e)` for a passing interior candidate whose 24/32 gap is over 5%: the `:448` branch does not test `stable(r)`.
- **m15. Reported `rho24` at exit and step-back checks is the prefix value, not the one the decision used** (`:441`, `:474`).
  - After the B1 fix, both values are saved in their own records, so they stay traceable. For clarity, do not overwrite: `r.update({k_: v_ for k_, v_ in root_test(...).items() if k_ != "rho%d" % K24})`.
- **m16. K4 name wording** (`:305-306`): "divided by" should be "÷" (or the contract text verbatim), since the contract says "named exactly".
- **m17. Duplicate (e) flags.** A start with a gap over 5% is flagged at `:297-298` and again at `:475-476` when the step-back reaches check 0. This is harmless; it could be deduplicated.
- **m18. `stable()` divides by `rho24`** (`:151`). This only fails if ρ24 = 0, which is impossible in practice. It needs no change; noted for completeness.
- **m19. `tf_check.py` imports `scipy` at import time** (tf_check.py:19). The NGC-based image should have it. If not, the validator crashes and the wrapper correctly exits 6.

## 4. Items checked and found correct (no action)

- **Trajectory**: identical to `bso.run_soap`: same init, pool `make_pool(YK)`, lr schedule, SOAP arguments, call order, and no RNG consumed in between. The θ snapshot is taken before call 151's `zero_grad`/step. `dS` is $\theta_{151}-\theta_{150}$.
- **Orders**: 0..K throughout. Prefix lengths are 25 and 33. The fit window `arange(len//2, len)` is identical in rootR, tf_check and the smoke envelope code (`:326-327`: `arange(12, 25)` on 25 entries).
- **Dtypes**:
  - Float64 is used for the series, losses, gradients, L-BFGS and root tests.
  - Float32 is used for the trajectory, `ceiling`, pcg2 construction and its line search; this matches stepgap and is labelled (`"L_D_at_s (float32)"`).
  - The starts are re-scored in float64.
- **LBFGS state keys**: `opt.state[opt._params[0]]["n_iter"]` and `["func_evals"]` are torch's cumulative keys. The closure returns a CPU float64 tensor; torch calls `float()` on it.
- **Step-back branches**:
  - Exit: the outer point is skipped and the walk goes back.
  - Gradient pass: the candidate becomes the inner point directly.
  - Gradient met with order 32 failing: treated as the outer point.
  - Stalled and cap: the walk starts at the last check.
  - Infeasible start: no blocks, "no feasible point".
  - Smoke forced exit: logged.
  - All branches end with `inner` or `no_feasible_point`.
- **JSON**: `inf` and `nan` are written as `Infinity`/`NaN`, which `json.load` reads back. Lists are used, not tuples. `default=str` covers anything else.
- **Validator, records with both orders**: handled correctly by `key[3:]` and `nk[:order+1]`, once B1 is fixed.
- **File names**: no collisions in `coeffs/` or `tensors/` within one run. The step-back for check 0 would reuse `start_<name>_D_K32`, but it is never reached because every start already has rho32.
- **Wrapper**: `bash -n` clean. Its abort order, START/END comparison, exit codes and log capture follow `sweep0b.sh`.
  - One assumption I could not verify locally: `bench/__pycache__` must be git-ignored, or the new `.pyc` files would show in `git status`. sweep0b passed the same check, so it presumably is.

## Delta check (fixed a1s1a.py and run_a1s1a.sh; rootR.py and validate_rootR.py unchanged)

```
DELTA VERDICT: READY. 0 blocking; 3 new minor notes (n1-n3), none needed before the smoke.
```

Each fix, checked by reading:

| Fix | Status | Evidence |
|---|---|---|
| **B1** | correct | `root_test` stores `"rho": dict(r)`. So `add32` and the step-back's `c["rho"]` updates never reach `RES["records"]`. K24 records hold `{rho24}`, K32 records hold `{rho32, rho24}`. The validator reads only records, so `rho24_prefix_of_32` never reaches it. |
| **m15 / add32** | correct | `add32` adds only the keys that are missing, so `rho24` stays the value the decision used and `rho32` is added. The prefix value goes under its own key. `stable()` and `feasible()` read only `rho24`/`rho32`. Step-back: the reload branch runs only when `rho32` is missing. The outer check is skipped, the candidate is taken directly, and check 0 always has `rho32`, so the `start_*` file name is never reused. |
| **B2** | correct | Run-off norms of `head`/`hb`/all at each run's inner and final check. It loads `.pt` files that exist, including `start_*` for check 0; the dict keys stay distinct when inner and final are the same check. |
| **B3** | correct | Wrapper :13, :32, :36-37: newest log for this node, its ARM line written to provenance, and an abort with `tee -a` unless the log shows 1.3642. A busy or failed check_repro log has no ARM line, so it aborts (conservative). |
| **B4** | correct | `outer` now carries `L_F` in the gradient branch. |
| **Smoke path** (BLK=1, NBLK=3, MAX_EVAL=25, FORCE_EXIT=2) | correct | The forced exit at check 2 (only if ρ24>1) evaluates order 32 at the outer point. The step-back then skips check 2 and reloads check 1 through the real branch. `MAX_EVAL` is checked only after a whole iteration, so one 1-iteration block cannot be cut: `n_blk` is 1, which equals `BLK`. If check 1 exits naturally (ρ24≤1), the reload branch is not exercised. That is acceptable and visible in the log. The pilot is unchanged: `FORCE_EXIT=None`, `BLK=25`, `MAX_EVAL=625`. |
| m1 | correct | |
| m2 | correct | |
| m3 | correct | `MEANING` is logged. |
| m4 | correct | The edge checks and the final rate/loss at pilot size are added on top of the measured ceiling time, so the projection is conservative. The peak is saved before the reset. |
| m5 | correct | Envelope gradient timed at both orders. |
| m6 / m7 | correct | Per-block `evals`; "evaluation cap hit" is now distinct from "stalled". |
| m8 | correct | End imports logged; `exit 7` comes after `results.json` is written, so the wrapper skips the validation and exits 6. |
| m9 | correct | `readlink -f` on both sides; exact path match. |
| m10 | correct | |
| m11 | correct | |
| m12 | correct | The JSON float round-trip is exact. |
| m14 | correct | Flags (a)/(b); (e) check in the gradient branch. |
| m16 | correct | Uses "÷". `json.dump` escapes it, and Python ≥3.7 forces UTF-8 under a C locale. |

`bash -n run_a1s1a.sh`: OK.

New minor notes:
- **n1.** The m1 abort (wrapper :8-9) is not written to `provenance.txt`. That is correct here, because it must not touch an earlier run's provenance. But `ls -A dir1 dir2` prints `dir:` headers, so a `$YOUT` left with *empty* `coeffs/`/`tensors/` (a run that crashed early) also aborts. This is conservative; use a new `YOUT`.
- **n2.** B3 accepts the newest passing check_repro log on this node however old it is. Charter §9 asks for one per session. Optional: also require that the log is from today (`find "$REPRO_LOG" -mmin -720`).
- **n3.** m13 and m17-m19 are unchanged, as stated.

### Delta check 2: imported_md5s fix after the smoke crash (commit 9ea58fe, login39)

**READY. 0 blocking.**

- **What changed:** `imported_md5s` in a1s1a.py:80-90 and validate_rootR.py:44-54 now skips any `__file__` that is missing, relative or not a file. This is what caused the `_ops.py` crash. It then uses `realpath` and matches `DIR + os.sep`. `HERE`, `SOAP_DIR` and `TF_DIR` are now real paths too.
- **Paths match the wrapper:**
  - The modules are imported through the real-path `sys.path` entries, so the logged paths are real paths.
  - The wrapper's `readlink -f` gives the same paths on both sides (FILES and the logged path), so `$2 == path` matches.
- **Nothing else breaks:** `imports_start` and `imports_end` are built by the same function, so comparing them still works.
- **Residual note:** if `__main__.__file__` were relative, a1s1a.py would only drop out of the import list. It is still md5-pinned in provenance. Python ≥3.9 makes that path absolute anyway.
