# BENCH2.u1, active audit (job 20261214-104749_BENCH2.u1_audit_9e00, HEAD 6c0615e9, contract md5 a641a4caa6480a4e8b9a172b403758c5)

VERDICT: PASS

DECISION: whether a GPU profile is run to attribute SOAP's wall-time gap, or not (contract result: not run).
QUOTE: bs_optimizer/theory/inbox/BENCH2.u1.md | Next decision: whether a GPU profile is run to attribute SOAP's wall-time gap, or not.

## Checked
- md5: contract a641a4ca matches; timing log 3f1fb765, soap.py d90c23e2, bench2.py 9a052031 match.
- Log against the note: the nine s/step and F/step values agree. Ratios 2.60, 2.43, 2.48 and 1.72, 1.52, 1.87; gaps 20.7, 83.8, 27.9 ms; extra F 0.075, 0.216, 0.019; rates 9.6, 155, 1.4 and 615, 3080, 336 GFLOP/s; 0.3, 4, 0.1 ms: recomputed, agree.
- soap.py: per step and preconditioned side, one Gram tensordot and four rotations (step L150-200, update_preconditioner L268-300); eigh per side at step 1; QR every 10 steps. Sides from the bench2.py parameter shapes: cls 14, lm 51 (embedding one-sided), dyn 10; calls 70, 255, 50 and 0.30, 0.33, 0.56 ms agree.
- THEORY.md L633-634 and F26.md L21 say what the note cites them for.

## Items
- R-H00 PASS: names the decision (profile or not), precision yes/no, effort small; no run. A profile changes no flop count and no accuracy-per-flop comparison; the one reader of the seconds (BENCH2 sweep-time rule, F26) uses them as measured.
- R-H0p PASS: nothing about R, the best step or a gain; references only, no ranking or bar; wall time kept apart from flops (FL1). The cause is stated as not identified.
- R-H0a-c PASS: block present; theory partly (matmul count only, no seconds), knowledge partly (F26 measures, explains nothing), closed not_tried (a search of closed/ for wall time and profiling finds no direction asking it).
- R-H5 PASS: not a repeat; Lookups present. R-H6 N/A (no design or constant). R-H8 N/A (no run). R-H10 N/A, R-H13 N/A (saved output only). R-H14 PASS: new task. R-S3 PASS.
- Closing as decided: the revive conditions T1, T2 are stated and checkable; the gap stays recorded as open.

## Findings (not must; the decision reads neither)
1. L23: F24 (30 steps, same harness, SOAP only) records SOAP at 0.0531 / 0.1626 / 0.0536 s/step against F26's 0.0336 / 0.1425 / 0.0468 (1.58, 1.14, 1.15 times). Step counts differ, so the step-1 eigh weighs differently, and the loads are not compared. The ratios to Adam and Muon are therefore less settled than one reading per cell suggests; L53 calls F24 "timing fields only, no breakdown" without giving the spread.
2. L28: "does not set the gap" is stronger than the arithmetic, which shows the gap does not scale with flop volume (L37 says this). Whether small products run at 1.4-9.6 GFLOP/s on this GPU is not measured, so their share of the cls and dyn gaps is not bounded.
