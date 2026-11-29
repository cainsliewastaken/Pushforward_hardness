# Knowledge-admin code audit: A1 stage 1b reduced (provenance, labels, traceability)

Auditor role: knowledge admin. I wrote none of the code. Read-only; I ran nothing (cat, grep and md5sum only). HEAD 721fdcd.

Files (md5 checked):
- `bench/run_a1s1b_red.sh` 8abd1b213a78552f2fe7ba10ae26214a;
- `bench/a1s1b_red.py` d4249f66158df387d5199c4dd94db4bf (header, constants, `load_checked`, `end_checks` record, `dump`, `summary`, `main`).

Against: reduced contract v2 (ec5da57a…), "Reported" and "Provenance"; `run_a1s1a.sh`; `active/audits/s1b_code_knowledge.md` B1–B3.

VERDICT: **READY** on my items. Notes only.

| Item | Code | Verdict |
|---|---|---|
| Contract pin | committed, unchanged at HEAD, md5 = `YCONMD5`, else ABORT (l.52–54). A move to `merged/` fails closed at `ls-files` (the B1 lesson) | PASS |
| 1a pin | `results.json` md5 hard-coded b4d03042… and exported; checked in the wrapper (l.55) and in Python (l.459–461). θ_150, d_SOAP and the four starts are loaded only through the 1a manifest (`load_checked`). All six are in that manifest; I checked `tensors/start_pcg2.pt` 11784225… | PASS |
| check_repro freshness | ARM end/floor 1.3642 (l.47–48), and the log mtime must be later than the HEAD commit time (l.49–50) (the B3 lesson) | PASS |
| One node | the runq lock owner must be this host and this pid (l.42–45) | PASS (not my item; noted) |
| START / END | git HEAD/branch/status, md5 of FILES, the contract and the inputs, compared to give PROVENANCE CHANGED, exit 5. A missing file only drops a line (stderr), but each one fails closed elsewhere: the contract at `ls-files`, the inputs at `load_checked` | PASS |
| Import subset | Python logs `import md5` at start and end, and flags "IMPORTS CHANGED" (exit 7). The wrapper compares the logged imports with FILES by absolute path, as in 1a. FILES covers the import closure: `srcR` → yardstick_seq, series; `stepgap` → series, bso, diag. Anything imported outside FILES is caught by the check | PASS |
| Labels in results.json | `RES["labels"]`, every run, every end record and `RES["soap"]` carry "1 seed, 1 state, preliminary". `result.name` is exactly the contract's name. The tanh/softmax edge label is "on the edge of S only; R is larger there". `verdict` is "STOP CONDITION MET …" or "INCONCLUSIVE: to the owner …". Never "d*" | PASS |
| SOAP's decrease | `soap_dec_D` and `soap_dec_F` are absolute, signed (`LD0 − L_D`, so an increase shows as negative). The fraction is given on F only (`soap_dec_F_over_lowest_dec_F`) | PASS |
| Traceability | settings (Y*, CFG, TOL, seeds, starts, dtype, torch version, flop-count method); θ losses; SOAP's m and losses; per-run history, rescales and reverts; end records (m, m_hat for information, edge, check, attaining kind, count); `flops_total`; a tensors manifest; `results.json` written atomically after every start, and partial on SIGTERM (`complete: False`; the wrapper records exit 124, with no OK) | PASS |

## Notes (not blocking)

1. **The smoke gate trusts any `YSMOKE`.** l.58–60 read `full_run_s` from whatever directory is given, and record only its md5. Also check, in that `results.json`, that `"smoke": true` and that the smoke was run at this HEAD. The simplest way is a `git` line in its `provenance.txt` equal to the current HEAD.
2. **`results.json` holds no input pins.** They are in `provenance.txt` (the env Y* line, and md5sum of the contract and inputs), which is sufficient. Copying `YRESMD5`, `YCONMD5` and HEAD into `RES["settings"]` would make `results.json` self-contained for the knowledge fact.
3. **Edge label for an LN attaining source:** "on the edge of S (a LayerNorm source attains m)". This is correct. The fact should still say that S ⊆ R is only a lower bound there too: G′ is not tested.
4. **`m_hat (LN discs, information)`** in the end record is H1's quantity from uncertified zeros. It is labelled "information". Keep it out of the fact's headline.
