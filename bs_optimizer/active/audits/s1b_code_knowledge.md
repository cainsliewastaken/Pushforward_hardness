# Knowledge-admin code audit: A1 stage 1b, provenance and traceability (R-H12, R-H13)

Auditor role: knowledge admin. I wrote none of the code. Read-only: I read the files and ran nothing (cat, grep and md5sum only). HEAD 9bca3d6.

Files (md5 checked):
- `bench/run_a1s1b.sh` 846813239b16dfb40b2ca709bc4d58ee;
- `bench/a1s1b.py` ac83bb0e… (header, `load_checked`, `phase_A`, `finish`, `main`, `projection`);
- `bench/validate_srcR.py` c2bf610e… (imports, manifest, `validate.json`).

Against:
- contract v3.1 (`active/inbox/2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md`, 0c0e379d…; §10 is unchanged from v3);
- `bench/run_a1s1a.sh` 68bfb046…;
- `bench/check_repro.sh`.

VERDICT: **NOT READY**. Three blocking items (B1–B3), each a few lines. The rest passes.

## Item by item

| Item | Code | Verdict |
|---|---|---|
| Clean-tree check | `git status --porcelain bs_optimizer` empty, else ABORT (l.49), before any program; also in START/END (l.34) | PASS |
| check_repro 1.3642 | l.50–52 read the newest `check_repro_*_$(hostname).log`, extract the ARM end/floor and abort unless it is 1.3642. They write "REPRO OK (…; log …)" to `provenance.txt` | PASS on the value. `check_repro.sh` prints REPRO OK to stdout only (its l.16), and its log holds only the ARM line, so the wrapper applying the same rule is equivalent. **Freshness: B3** |
| YPREDMD5 | committed (`ls-files --error-unmatch`), unchanged (`diff --quiet HEAD`), md5 equal, else ABORT (l.54–56) | PASS (it fails closed; see B1) |
| YH1MD5 | same three checks on `theory/H1_removable_sources.md` (l.58–60) | PASS |
| YRESMD5 | checked in the wrapper (l.62) and again in `a1s1b.py` (l.570–572). Every 1a tensor (`load_checked`) and every `coeffs/` file named in the 1a records is checked against the 1a manifest (l.575–583) | PASS |
| YAMD5 / Phase B gate | wrapper l.73–77: YAMD5 equal, `"verdict": "EXACT CHECKS PASSED"`, `validate.json` `"pass": true`. `a1s1b.py` l.603–614: the verdict again, the Phase A tensors through Phase A's manifest, and Phase A's results md5 recorded | **B2**: a smoke run (YPHASE=AB) also writes "EXACT CHECKS PASSED" |
| START/END blocks | `prov()` records git HEAD/branch/status, md5s of FILES, the pinned files, the adapted sources, `$YIN/results.json` and (Phase B) Phase A's json files. START and END are compared, giving PROVENANCE CHANGED, exit 5 | PASS in design. **B1**: a missing file drops out silently |
| Import subset check | both programs log `import md5` for every module under `bench/` (`a1s1b.py` l.70–79 at start and end; `validate_srcR.py` l.67–68). The wrapper compares them with FILES by absolute path (l.90–97, as in 1a). FILES covers what is imported: `srcR` (yardstick_seq, series), `stepgap` (bso, diag), `rootR`. `soap.py` is imported only inside an uncalled function | PASS |
| results.json manifest | `finish()` writes the md5 of every file in `tensors/`, `src/`, `coeffs/`. `validate_srcR.py` rechecks it (l.69–72). A Phase A time-cap abort still writes partial results labelled "ABORTED …" | PASS |
| Numbers traceable | settings (all Y*, CFG, TOL, dtype, torch version, data seeds), θ losses and gradient norm, per-point records (U, m_hat, inv_m, attaining τ, residual, counts, G′, Darboux, seconds), the 1a root test "read from the pinned results.json" (labelled an estimate), the rescaled starts with `scale` and source `m_hat`, and the projection with its basis. Every number is computed in the run from pinned inputs, or read from a pinned file | PASS, one label (N1) |

## Blocking

- **B1 (R-H12; worker's item 8).** The ruling: the flag is **correct for the contracts and the adapted files**. For the predictions it is not a defect, since they fail closed (abort) and `YPREDPATH` already lets the path be overridden after a move to `merged/`.
  - `CONTRACT` and `CONTRACT31` (l.22–23) are inbox paths that are only `md5sum`-ed inside `prov()`. They are not pinned and nothing aborts.
  - If either is moved to `inbox/merged/` (the normal merge step, charter §9), `md5sum` writes its error to stderr. `$(prov)` captures stdout only, so the line silently drops out of START and of END alike. START == END, and the run proceeds with the contract unrecorded. The same holds for `$ADAPTED` (the `best_step/` files are untracked in git).
  - **Minimal fix:** before START, resolve each contract in either `inbox/` or `inbox/merged/`, and abort if it is not found or its md5 is not pinned (`YCONMD5`, for v3.1):

        CONTRACT31=$(ls $BSO/active/inbox/{,merged/}2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md 2>/dev/null | head -1)
        [ -n "$CONTRACT31" ] || { echo "ABORT: contract v3.1 not found"; exit 3; }
        [ "$(md5sum < $CONTRACT31 | cut -c1-32)" = "${YCONMD5:?}" ] || { echo "ABORT: contract md5 is not YCONMD5"; exit 3; }
        for f in $ADAPTED "$YIN/results.json"; do [ -f "$f" ] || { echo "ABORT: missing $f"; exit 3; }; done

    Do the same for v3 (or drop v3 and record only v3.1, which contains it). This uses `echo …; exit 3`, as on l.12, because `abort()` writes to `$P`, which does not exist yet before START. Optionally, `YPREDPATH` can try `merged/` the same way.
- **B2 (R-H12c).** The Phase B gate accepts any `results.json` whose md5 is YAMD5 and whose verdict is "EXACT CHECKS PASSED". A smoke run (YPHASE=AB, YN ≤ 128) sets the same verdict in `phase_A()`.
  - So a mistyped YINA/YAMD5 pair pointing at the smoke directory would pass the gate. Phase B would then start from smoke-size inputs, while still being labelled as Phase B on $D$.
  - **Minimal fix**, in `a1s1b.py` after l.605: abort unless `RA["phase"] == "A"`, `RA["smoke"] is False`, and `RA["settings"]["YN"] == N`. Alternatively, have `phase_A` write "EXACT CHECKS PASSED (smoke)" when SMOKE.
- **B3 (R-H13).** "REPRO OK in the session that ran the work" is not enforced. The newest log on the host is taken whatever its age. Today the newest log is `check_repro_2026-11-28_190902_login39.log`, from the 1a session, and it would pass.
  - **Minimal fix:** abort unless the log is newer than the HEAD commit (or newer than a stated bound, e.g. 12 h):

        [ "$(stat -c %Y "$REPRO_LOG")" -ge "$(git -C $GITDIR log -1 --format=%ct)" ] || abort "check_repro log older than HEAD"

    This can be added to `run_a1s1a.sh` too, for future reuse.

## Not blocking

- **N1 (label).** In `RES["rescaled"]`, `m_hat` for the rescaled starts and check-1 points is `mh*s` (`= 0.95`), set by homogeneity. It is not an evaluation and has no certified count. It should be named "m_hat (by homogeneity from the Phase A value, not evaluated)".
  - A1 l.143 says "one certified $\hat m$ evaluation each". Contract v3 §6 says "rescaled by $0.95/\hat m$ [exact, homogeneity]". The two disagree on whether the rescaled points are certified. That is for the active admin and the theory admin. Phase B certifies at the start of each run in any case (contract §6: the 8 count points per start include the start).
- **N2.** The `a1s1b.py` docstring and the wrapper header cite contract v3 (75be2b1b…). The contract in force is v3.1 (v3 plus the Needed? block). Record v3.1's md5 (B1 does this).
- **N3.** `results.json` does not copy the pinned md5s (YPREDMD5, YH1MD5, YRESMD5, YAMD5). They are in `provenance.txt` (the env Y* line and the md5sum lines), which is enough. Copying them into `RES["settings"]` would make `results.json` self-contained.
