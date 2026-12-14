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
