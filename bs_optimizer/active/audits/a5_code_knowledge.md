# Knowledge-admin code check: A5 stage 1 (provenance only)

Auditor role: knowledge admin. I wrote none of the code. Read-only. I ran no programs, only `grep`, `ls` and `md5sum` on code and logs. HEAD 4cba4de.

Files (md5 checked):
- `bench/a5_line.py` b8847d2ce66aa857708d210857065c6b;
- `bench/run_a5_line.sh` 0096dc8674cc3ad5d494efe406654a63;
- `bench/a5_f3log.py` 275f7c1359fed4e8454bdae221fcca9b;
- contract v2 `active/inbox/2026-11-29_1800_worker_A5-contract-v2.md` d0b5dc59….

VERDICT: **NOT READY on one line (K-C1, R-H13)**, the same lesson as `s1b_code_knowledge.md` B3. Everything else passes.

| Item | Check | Verdict |
|---|---|---|
| Clean tree | ABORT if `bs_optimizer/` is dirty (l.31). The three new files are untracked now, so they must be committed first | PASS |
| check_repro | the newest `check_repro_*_$(hostname).log` must show ARM end/floor 1.3642, else ABORT (l.32–33). **No freshness test** | **K-C1** |
| F1c reference | `YREF` = `bso_A1_sweep0b/ce_s{5,6,7}.json`. Their md5s are in START/END (FILES) and in each run's SETTINGS line | PASS (note N1) |
| F1c reproduction | the held-out loss every `EVAL` steps is compared with YREF to ≤ 1e-6 relative, giving REPRO MISMATCH and exit 5. The smoke `$SCRATCH/hn_logs/dbg_a5_smoke1/run.log` shows "REPRO OK: 2 held-out values match YREF to <= 1e-6". `make_pool` is copied rather than imported, and the reproduction check is what proves the copy equivalent | PASS |
| Disjoint A/B | generators 41000+seed and 42000+seed. Overlap with each other, with the training pool and with the held-out set is computed and causes an exit if non-zero. The smoke shows `{'AB': 0, 'AP': 0, 'BP': 0, 'AH': 0, 'BH': 0}`, 1024 distinct sequences each | PASS |
| Import check | `import md5` is logged for each module, including `soap.py`. FILES covers `a5_line.py`, `series.py`, `yardstick_seq.py` and `soap.py`; `bso.py` is not imported | PASS |
| START/END | commit, status, md5 of FILES (scripts, `soap.py`, F1c jsons). A mismatch prints PROVENANCE CHANGED and exits 6 | PASS |
| F3-log computation | `a5_f3log.py` prints its input's md5 (c65f843c…, which is F3's log) and reproduces G(k≥505) = 0.067444 nats = 0.036625 × floor (`$SCRATCH/hn_logs/dbg_a5_f3log/out.txt`). This matches my own recomputation in `a5_v1_knowledge.md` | PASS (note N2) |

## Blocking

- **K-C1 (R-H13).** After l.33 add:

      [ "$(stat -c %Y "$REPRO_LOG")" -gt "$(git -C $GITDIR log -1 --format=%ct)" ] || { echo "ABORT: check_repro log older than HEAD" | tee -a "$P"; exit 3; }

  Without it, any earlier log on the node passes. Today's newest log on login39 is from the 1a session.

## Notes (not blocking)

- **N1.** Pin the F1c jsons by value (a9cde7cf… / e07255da… / f386912d…, as `a3_summary.py` does), and add the contract's md5 to FILES. Its predictions live in it.
- **N2.** The F3-log number enters `knowledge/` only as a note on F3. It must cite `a5_f3log.py` md5 275f7c13… (after commit) and the output. That output is now under a `dbg_` directory, so it should be regenerated, or copied into the stage 1 log directory with its md5.
