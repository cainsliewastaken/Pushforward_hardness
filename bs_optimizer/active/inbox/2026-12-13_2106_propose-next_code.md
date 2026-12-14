# Proposal: delta code review of BENCH2 code_v3 (the staged fix for the open CODE FAIL)

Proposer: code role (propose_next job 20261213-210606_NONE_propose_next_77c0), HEAD 41b88b0.

## Why (decision value)
BENCH2 is the task that gives tuned SOAP/Adam/Muon references per problem (owner 2026-11-30: do not optimize for one
problem). The decision this changes: whether its harness can be installed once the rate grids and the class-map ruling
are done, or needs another code round. Precision: exact (md5 and the P1 text). Effort: small, one reviewer, no GPU.

## What is open
- active/gates/notes/BENCH2_code.md L81-L85: CODE: FAIL on code_v2, one required fix P1 (tie each repro-pin check to the
  pin step's own run) and should S1.
- $SCRATCH/hn_logs/held/BENCH2/code_v3/ (files dated 2026-11-30 17:52) holds a fix that names P1 (check_repro_b2.sh
  L10-L13, L73-L76). The note has no code_v3 section, so it has not been reviewed.
- The task record's blocker still reads "code fix for two CODE FAILs (BENCH2_code.md L56, L85)". L56 was answered by the
  code_v2 delta audit (fixes 1-2 PASS apart from P1); L85 has a staged, unreviewed fix.

## Scope of the review (a code fork other than the code_v3 author)
- Diffs code_v2 -> code_v3: check_repro_b2.sh (6dbb203f -> 8b4c9345) and sweepB2.sh (c1214aee -> 8084c139).
  bench2.py (9a052031) and sweepB2_pool.py (18abf0b8) are unchanged and are not re-reviewed.
- Check P1 and S1 against the note's text, the TIMING "+" sign, and the smokes in code_v3/smoke2.
- Output: a code_v3 section in BENCH2_code.md with CODE: PASS or FAIL. No install, no run, no GPU.

## Not covered
- The rate grids are constants in sweepB2_pool.py (L46-L50). If the active role's revision changes them, that file needs
  its own delta review; the review of the two shell scripts is unaffected unless they change too.
- The revised grids and the B2_CLASSMAP ruling stay with the active role. This proposal does not unblock BENCH2 alone.
- Not checked here: whether code_v3 still passes against the bench files at HEAD.

## Follow-up: delta review done (code fork, job 20261213-210718_BENCH2_followup_cd14, HEAD e36690b)

This fork did not write code_v3. No GPU, no install, no staged file changed; no SIGN. Folder:
$SCRATCH/hn_logs/held/BENCH2/code_v3/.

Delta verdict on code_v2 -> code_v3: PASS (P1, S1 and the TIMING "+" are fixed; no required fix).

Checked: `md5sum -c MD5SUMS` all OK; check_repro_b2.sh 8b4c934591e17cc3eba6504dd8213d09, sweepB2.sh
8084c13957e8ec94f6329bc32e5a22a1; bench2.py and sweepB2_pool.py identical to code_v2; `bash -n` on both scripts OK;
both diffs read in full; smoke2/run_smokes.sh and run_smokes.out read.

- P1: fixed. Check mode, before any run or directory creation (check_repro_b2.sh L73-L86), requires a one-line pin,
  matching class and classmap, the label, a regular non-link log at log=, its md5 = log_md5=, exactly one END line equal
  to the pin value, and the exact PIN SET line in the pin step's provenance.txt. The pin line and pin md5 are printed
  (L75) and written to provenance (L96); REPRO OK carries the UUID and pin md5 (L125). The pin line has gpu_uuid (L115)
  and the pin step is labelled self-pinned (L118). Smokes 6g, 6h, 6i, 6j refuse as intended (6g: 0 runs made); 6k passes.
- S1: fixed. B2_DEBUG under GATE or RUNQ_LOCK aborts in both scripts before any write (check_repro_b2.sh L46, sweepB2.sh
  debug branch); smokes 6l, 6m rc 2.
- TIMING "+": fixed (smoke2/timing_dyn.out: "+0.0028 F/step").
- Pool: the first smoke attempt ended rc 4 (run_smokes.out 8c, 8d; TRACE §7.8: bench commits during the run); the rerun
  pool_rerun_L1.out and L3.out show REPRO OK and SWEEP DONE, and stopmark_check.py on those, the rerun pin log and the
  timing log finds 0 stop-marker lines.

Non-blocking:
- N1: the check binds value, log md5, class and classmap, not host, date, md5_bench2 or gpu_uuid (smoke 6g2). An edit of
  pin, pin-step log and provenance together passes the script. The pin step's RUNS row should record the pin md5 so a
  later check's printed md5 can be compared with it.
- N2: gpu_uuid is recorded, not compared; with a non-numeric CUDA_VISIBLE_DEVICES it is the first GPU listed (L65).

Not checked: a real GPU UUID or A100 pin, repro_ok.sh and the clean-tree refusal (no GPU); the fit with the bench and
gate at HEAD (the four scripts are not installed in bs_optimizer/bench/; repro_ok.sh is). BENCH2 stays blocked on the
rate grids and B2_CLASSMAP (ASSIGNMENTS E4). The signature is due after install, as the earlier audits say.

FOLLOW-UP: BENCH2 -> answered: bs_optimizer/active/inbox/2026-12-13_2106_propose-next_code.md
