# Knowledge-admin check: held stage 1b reduced code (root-test version), provenance and labels only

Auditor role: knowledge admin. I wrote none of it. Read-only; no programs run. Written to `$SCRATCH/hn_logs/held/s1b/`, not to the repo.

Files (md5 checked):
- `run_a1s1b_red.sh` 26ec2990ba48413a24a562d39efb74cd;
- `a1s1b_red.py` cb81eb88afce89cdb856e3b6604e3f52;
- contract v3 (held copy) `2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md` f69c1ec1949d7ad6001dff4d1caeb80c.

Each was diffed against the committed `bench/` versions.

VERDICT: **READY** on my items, once the held files are committed (see 1).

1. **rootR pinned instead of srcR: PASS.**
   - `FILES` changes `srcR.py` to `rootR.py` (wrapper l.23). That is the only change to the file list.
   - The Python imports are now `yardstick_seq`, `series`, `stepgap` (which brings in `series`, `bso` and `diag`) and `rootR`. All of them are in FILES, and `srcR` is no longer imported, so the import-subset check covers the closure.
   - The wrapper `cd`s to `bench/` and aborts on a dirty tree. The held `run_a1s1b_red.sh` and `a1s1b_red.py` must therefore replace the `bench/` copies and be committed before the run. The run then executes exactly the committed files.
2. **Contract v3 pin: PASS, fails closed.**
   - `CONTRACT=bs_optimizer/active/inbox/2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md`, with the `ls-files`, `diff --quiet HEAD` and `YCONMD5` checks unchanged.
   - The contract is held in `$SCRATCH` now, so the run aborts until it is committed at that inbox path. `YCONMD5` must be its committed md5. It is f69c1ec1… if the file is committed unchanged; the predictions are to be restated in it before commit, which will change it.
   - The 1a `results.json` pin (b4d03042…) is unchanged.
3. **Repro gate: PASS.** It is unchanged from the audited wrapper: ARM end/floor 1.3642, and the log must be newer than the HEAD commit (l.47–51).
4. **Labels: PASS (R-H2 and R-H11 under the charter as amended 2026-11-29).**
   - NAME is "lowest found in {rho_hat_32 > 1} (root-test estimate of R at order 32, order 24 reported, error 2-9%; stand-in for the best step; 1 seed, 1 state, preliminary)".
   - EDGE_LABEL is "on the edge of {rho_hat_32 > 1} (root-test estimate of R, error 2-9%)".
   - `labels` is on RES, every run, every end record and `soap`. Never "d*", and never the bare "R".
   - This matches charter §2 l.21/l.24 (the root test as the default with its error stated; an estimate is labelled as one) and the contract v3 name.
   - Note: "2–9%" is the charter's figure. The facts show 4.4% / 6.4% (F10) and 9.3% / 0.06% (F12) for the 24→32 change. The fact should cite F10 and F12 for it.
