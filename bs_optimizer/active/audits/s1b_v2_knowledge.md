# Knowledge-admin delta audit: A1 stage 1b, contract v2 and predictions

Auditor role: knowledge admin (charter §7). I did not write either file. This is a delta audit against `active/audits/s1b_v1_knowledge.md`. Read-only; no programs run.

Audited (md5 checked, both match):
- `active/inbox/2026-11-28_2400_worker_A1-stage1b-contract-v2.md` a938de923faf3385f075fbdfaeac201b;
- `active/inbox/2026-11-28_2400_worker_A1-stage1b-predictions.md` c3228b8ab0cc4d61bbb97d52e1ebc988, committed at ed26a2b (HEAD; `git show ed26a2b:` gives the same md5).

Checked against:
- `knowledge/soap/FACTS.md` as reworded this session (md5 06f4741c…, 321 lines, F10–F13 at 267–321, provenance 252–265);
- 1a logs `$SCRATCH/hn_logs/bso_A1s1a_pilot/` (`results.json` b4d0304246309797baa13dc571fe59bc, `run.log`, `tensors/`, `coeffs/`).

Pins also checked: H1 v2 81e0fbfe…, BEST_STEP 38405903…, `l2fast.py` ac4a4f0d…, `l2bar.py` 1f8e0722…, AUDIT_RUBRIC b4eb247e….

VERDICT: BLOCK (R-H2: two labels; each fix is one phrase, and no number changes)

## v1 findings

| v1 item | v2 | Status |
|---|---|---|
| R-H12a: predictions not pinned | separate predictions file, committed at ed26a2b; the wrapper aborts unless it is committed at HEAD, unchanged and equal to `YPREDMD5`; the md5s of predictions, contract and H1 v2 go to `provenance.txt` (contract l.12, 206; predictions l.3) | **fixed** |
| R-H12b: 1a `results.json` not pinned | `YRESMD5`=b4d03042… aborts on mismatch; tensors and `coeffs/` checked against the manifest; §4 reference values read from the pinned file, "never retyped" (l.106, 207–210) | **fixed** |
| R-H12c: Phase A → B chain | `YINA`, `YAMD5`, verdict `EXACT CHECKS PASSED`, 5th-start tensor checked by Phase A's manifest (l.137, 211, 233) | **fixed** |
| R-S2 / fix 4: labels in P10 (now P11) and §6 | P11 now says `lbmin` is undetermined and that the values are root-test estimates, but it still says "put outside R". §6 l.131 still reads "left the root-test R (an estimate)" | **not fixed**; see R-H2 |
| Improvements 1–4 | "73–95%" (P12); `l2fast.py` and BEST_STEP md5s recorded (l.216); new id, F10 not superseded (l.226); smoke outputs go to no inbox (l.185, 227) | all applied |

Note: v1's fix 4 proposed the wording "the root-test R (an estimate)". That was my error. Charter §2 and the facts as reworded today never call a root-test value R, so v1's own wording now fails.

## R-H2: no root-test value called R: FAIL

1. Contract §6, l.131: "since in 1a it left the root-test R (an estimate) within its first block (F12)". F12 l.312 now reads "left the root-test estimate within its first 25 iterations".
2. Predictions P11 basis, l.31: "pcg2 2.879, which the root-test estimate put outside R". This has the estimate deciding membership of R. F12 l.308 reads "**outside** the root-test estimate".

No other line fails. Contract l.31, 109, 111 and 119 and predictions l.11 state the rule correctly. Uses of R for $\{\hat m<1\}$ (contract l.48, 58; P5) are the exact object, and they pass.

## Cited numbers against FACTS.md (reworded) and the 1a logs

| Place | Cited | Source | Check |
|---|---|---|---|
| P2, P4–P6 bases | F10/F12 root-test values; check-1 values (run.log 31–42) | rho32 2.44649 (D), 2.45145 (F); pcg2 0.839419; `lbmin` 0.918378/1.0125; check-1 0.200987, 0.204173, 0.201817 | match |
| P4, P5, P6 values | order-32 estimate ÷ $32^{1/64}$=1.0557 | 0.795, 0.870, 0.190–0.193 | consistent with stated basis |
| **P2 value** | 2.40 on D and on F, "F10 order-32 estimate ÷ the bias" | 2.44649/1.0557 = **2.317** (D); 2.45145/1.0557 = **2.322** (F). 2.40 is the **order-24** value on D (2.56017/24^{1/48}=2.396); on F, order 24 gives 2.451 | **mismatch with its stated basis** (finding K1, below) |
| P3b | tanh1 0.396 (an estimate) | F10 l.277; run.log 0.39573 | match |
| P11 | pcg2 $L_D$ 2.879, `lbmin` 2.831, decrease 0.34 | run.log 2.878948, 2.831298; 3.041658 − 2.70 = 0.342 | match |
| P12 | 73–95%; $L_F$ 2.965, decrease 0.08 | 0.162710/0.094011 = 1.731; 0.210360/0.107644 = 1.954; 3.045327 − 2.965 = 0.080 | match |
| P1 | 12 812 288 sources; 2 048 softmax rows with no zero | 2·192·32·1024 + 2·32·1024 + 5·32·1024; row 0 × 2 layers × 1024 | match |
| §9 | 1.4 s / 2.1 s, 0.064 s, 94 s | run.log | match (unchanged from v1) |
| §10 | tensors 9fd7c960, 6c6fbf1a, 1cbad90a, 11784225; check-1 071811b0, 369a8958, 66fe2cde; `d_soap_D_K32_norms` efa90e8b | `md5sum tensors/*`, `coeffs/`; `results.json` manifest | match |
| Lookups | F10–F13 FACTS 252–321; STATUS.json l.10, 11 | FACTS (reworded, no lines added); STATUS.json | match |

## Other knowledge items

- **R-H11 Seeds and states: PASS.** Predictions l.5 and contract §1 say "1 seed, 1 state, preliminary". F10–F13 are preliminary (l.250).
- **R-H12 Traceability: PASS** (a–c fixed, above). The facts to be produced are routed with a new id.
- **R-H14 No stuck loops: PASS.** A1 stays in `active/` with new content (v2, H1 v2, the predictions file). The root test stays within C9's scope (cross-check, no estimator study: l.109, O6).
- **R-S1 Vocabulary: PASS.** "$(s,y)$ pair" (l.130); no "mode" or "gain".
- **R-S2 Scope of claims: FAIL (soft).** It is the same two lines as R-H2.

## Required fixes (for BLOCK), each minimal

1. Contract l.131: "since in 1a it left the root-test estimate within its first block (F12)".
2. Predictions P11 basis: "pcg2 2.879, outside the root-test estimate, and `lbmin` 2.831, undetermined by it (F12)". This edits a label only, before any run, so blindness is kept. The main agent recommits the file, and the contract's pinned md5 (l.12) and `YPREDMD5` are updated to the new value.

## Finding for the theory admin (not a knowledge block; predictions are R-H8)

- **K1.** P2's central value 2.40 does not follow from its stated basis. The basis is the order-32 estimate ÷ $k^{1/(2k)}$, which gives 2.32 on D and on F. 2.40 is the order-24 value on D. P4–P6 use order 32. The theory admin should rule whether P2 is restated (2.32, or the basis changed to say which order) when fix 2 is recommitted. Its range 2.28–2.50 contains both values.
