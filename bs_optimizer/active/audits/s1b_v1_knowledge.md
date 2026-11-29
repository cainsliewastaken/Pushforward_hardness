# Knowledge-admin audit: A1 stage 1b, contract v1

Auditor role: knowledge admin (charter §7). I did not write the contract. Read-only; no programs run. Audited file: `active/inbox/2026-11-28_2330_worker_A1-stage1b-contract-v1.md`, md5 819f70b0b268c32a4c42e7caa32ddc9e (checked, matches). Read: CHARTER.md (§2 as changed 2026-11-28, §7–§9), AUDIT_RUBRIC.md, `knowledge/soap/FACTS.md` (md5 32a369e2… before this session's knowledge edit; F10–F13 at lines 252–321), `knowledge/soap/SUMMARY.md`, `bench/check_summaries.py`, `closed/README.md#c9`, `STATUS.json` lines 8–12, A1 lines 130–157, contract v5 lines 110–145 and 212–215, WORKER_GUIDE §4. Logs: `$SCRATCH/hn_logs/bso_A1s1a_pilot/` (`results.json` md5 b4d0304246309797baa13dc571fe59bc, checked, matches; `run.log`, `validate.log`, `provenance.txt`, `tensors/`).

VERDICT: BLOCK

## Numbers cited from knowledge/ and the 1a logs

| Contract place | Cited | Source | Check |
|---|---|---|---|
| §4, P2 | $d_{\rm SOAP}$ $\hat\rho$ D 2.560/2.447, F 2.618/2.451 | F10 2.5602/2.4465, 2.6182/2.4514; run.log 17–18 | match |
| §4, P5 | `lbmin` 1.0125/0.9184 | F12; run.log 22 | match |
| §4, P4 | pcg2 0.8389/0.8394; "agree to 0.06%" | F12; run.log 23 (0.838944/0.839419 → 0.057%) | match |
| §4, P6 | check-1 0.207/0.201, 0.208/0.204, 0.210/0.202 (run.log 31–42) | run.log 31/33, 35/37, 39/41 | match |
| §4 | drift "4–9%" (F10, F12) | F10 4.4%, 6.4%; F12 9.3% | match (9.3 rounded) |
| P3 | linearised top source tanh1 0.396 | F10 line 277; run.log 17 | match |
| P10 | pcg2 $L_D$ 2.879, `lbmin` 2.831; decrease 0.34 to 2.70 | run.log 26–27 (2.878948, 2.831298); 3.041658 − 2.70 = 0.342 | numbers match; **label wrong**, see R-S2 |
| P11 | "D overstates F by 73–96%" (F11/F12) | pcg2 0.162710/0.094011 = 1.731 (73%); `lbmin` 0.210360/0.107644 = 1.954 (**95%**) | 96 not in F11/F12; copied from A1 line 136 |
| P11 | $L_F$ 2.965, decrease 0.08 | 3.045327 − 2.965 = 0.080 (F13 θ value) | match |
| §6 | 1a L-BFGS "left R within its first block" (F12) | F12 line 312: left the **root-test** R | label, see R-S2 |
| §9 | 1.4 s / 2.1 s (run.log 31, 33); 0.064 s per evaluation (24–32); 94 s (55) | run.log: [1.4s], [2.1s]; 72.3 s → 75.5 s = 3.2 s, (3.2 − 1.4)/28 = 0.064; "DONE 94s" | match |
| §10 | `theta_150` 9fd7c960, `d_soap` 6c6fbf1a, `start_lbmin` 1cbad90a, `start_pcg2` 11784225; check-1 071811b0, 369a8958, 66fe2cde | `md5sum tensors/*` and the `results.json` manifest | match (run_zero, run_d_soap, run_lbmin chk1) |
| §10 | `l2bar.py` 1f8e0722 | `md5sum best_step/verification/l2bar.py` | match |
| §10 | check_repro end/floor 1.3642 | F1c seed 5 at 0.02; `provenance.txt` ARM line | match |
| Lookups | F10 267–278, F11 280–298, F12 300–314, F13 316–321, provenance 252–265 | FACTS.md | match; still valid after this session's knowledge edit (no lines added) |
| Lookups | STATUS.json line 10 (A1), line 11 (A1-T-asym) | STATUS.json | match |
| §2, Lookups | 82 144 weights | FACTS header; v5 knowledge audit | match |

## Rubric (knowledge-admin items)

- **R-H11 Seeds and states: PASS.** §1 names carry "1 seed, 1 state, preliminary"; §7 heading "1 seed, 1 state"; Lookups: F10–F13 "all preliminary", and the facts to be produced are "all preliminary".
- **R-H12 Traceability: FAIL.**
  - (a) **Predictions not pinned by md5.** §7 says "blind, written before any run", but no predictions file is named, nothing requires it committed at HEAD, and the wrapper neither records nor checks its md5. §10's md5 list does not contain the contract either. This is the same defect as `asym_v3_knowledge.md` fix A ("logging is not pinning").
  - (b) **The 1a `results.json` is not pinned.** The input tensors are "checked against the 1a manifest", and the §4 cross-check compares with the 1a $\hat\rho$ values, but the manifest file itself (`results.json`, b4d0304246309797baa13dc571fe59bc) is not pinned and checked by the wrapper, as A1-T-asym v3 did (`YRESMD5`). The §4 reference values must also be read from that pinned file, not retyped.
  - (c) **Phase A → Phase B chain not pinned.** Phase B "aborts unless Phase A passed" and may take a 5th start from Phase A, but the Phase B command (§10.4) names no Phase A input and pins no md5 of Phase A's `results.json` or of the 5th-start tensor.
- **R-H14 No stuck loops: PASS.** A1 stays in `active/` (new stage, new contract, new owner decision "Yes, use source zeros"). A1-T-asym stays closed (C9); the root test is used only as a cross-check, within C9's scope ("The root test stays available as a cross-check").
- **R-S1 Vocabulary: PASS.** No "mode" or "gain". "Curvature pair" (§6) is L-BFGS's $(s,y)$ pair, not Gauss–Newton called curvature; "$(s,y)$ pair" would avoid any doubt.
- **R-S2 Scope of claims: FAIL (soft).** P10's basis "1a starts outside R: pcg2 …, `lbmin` …" misstates F12: `lbmin` is **undetermined** there (inside at order 24, outside at 32), and both are root-test estimates, not R. §6 "in 1a it left R within its first block (F12)" likewise means the root-test R. Under charter §2 (as changed today) these must be labelled estimates. (This also bears on R-H2, the theory admin's item.)

## What knowledge/ says on this point, and the chance to improve

- `knowledge/` has SOAP's step only against the root-test estimate (F10, F12) and the linearised edge (F2, F10); no fact gives R from source zeros, and no $d^*$ exists (FACTS "Not yet computed"). Stage 1b computes the reference (charter §3 stage 1), so it does not itself claim to beat SOAP; it is the prerequisite for stage 3's decomposition. This is a valid reason to run.
- The facts it plans are correctly routed (exact $r_u$ at SOAP's step to `knowledge/inbox/`; G′ and edge-solve outcome to `active/inbox/`).

## Required fixes (for BLOCK), each minimal

1. Put the §7 predictions (P1–P16 and O1–O6) in their own file, committed before the run; the wrapper aborts unless it is committed at HEAD and its md5 equals a pinned value (e.g. `YPREDMD5`, set by the main agent at commit), and records that md5 and the contract's md5 in `provenance.txt`.
2. Pin the 1a `results.json` md5 b4d0304246309797baa13dc571fe59bc in the wrapper (abort on mismatch), check every input tensor against its manifest, and read the §4 cross-check reference values from it.
3. Phase B takes `YINA=$SCRATCH/hn_logs/bso_A1s1b_A` and the pinned md5 of Phase A's `results.json` (and of any 5th-start tensor via its manifest); abort on mismatch or on a Phase A verdict other than pass.
4. P10 basis: "1a starts outside the root-test R (pcg2) or undetermined (`lbmin`); root-test estimates [F12]". §6: "left the root-test R (an estimate) within its first block (F12)".

## Improvements (not blocking)

1. P11 basis: "73–95%" (95.4% from F11's numbers); 96 does not appear in F11 or F12. A1 line 136 carries the same rounding (active admin).
2. Record the md5s of `l2fast.py` (its $m_0$ convention and radial map are adapted) and of `BEST_STEP.md` (3840590…, since line numbers are cited) next to `l2bar.py`'s.
3. State that the exact-$r_u$ fact gets a new id and does not supersede F10 (a root-test measurement, a different quantity); stable ids (charter §9).
4. State, as v5 did (Ki6), that smoke outputs go to no inbox.

## Note on the knowledge files (this session)

The forward-looking "R checked by the root test" wording in FACTS.md (line 181) and the A1-T-asym pointer in F10 (line 278) were updated to "R from the exact source zeros (BEST_STEP Theorem 3; root test as a cross-check; charter §2, 2026-11-28)", and a note that F10/F12's $\hat\rho$ are root-test estimates was appended to F10's definition line (269). No measured value changed and no line was added, so the contract's FACTS line references stay valid.
