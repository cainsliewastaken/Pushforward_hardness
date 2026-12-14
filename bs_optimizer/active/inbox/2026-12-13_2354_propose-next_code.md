# Proposal: make the scripted install refuse a target that changed since the review

Proposer: code role (propose_next job 20261213-235429_NONE_propose_next_9caf, HEAD b9b73a9).

## Why (decision value)
Next decision: whether the staged TF32 fix (TF32POOL code_r01, owner item 606) can be installed at any time without
undoing later bench code, and in what order it and D1's code round go. Precision: exact (md5). Effort: small (one
check and a test in node/swarm/, CPU only). Swarm machinery; what it protects is that bench/ holds the reviewed code.

## What is wrong
- `install()` (node/swarm/pipeline.py L492 on) checks the staged files against their reviewed MD5SUMS, then copies them
  over the bench files with `shutil.copy2`. It never compares the file being replaced with the one the review diffed
  against. `check_install()` (L473-L485) checks only names and paths.
- TF32POOL code_r01 was reviewed against d1_scale.py 5227b20f and run_d1.sh b7b86967. It pins D1's contract at md5
  41ee190f (run_d1.sh CONMD5, d1_scale.py CONTRACT).
- D1's contract has since been revised (a1e6cab) to md5 44052316. Its "Code needed before these commands run" (L120)
  asks for that TF32 change installed, then for new pins and for run_d1.sh to stop requiring a runq.sh lock owner.
  Both are edits of files in code_r01.
- D1 gets a code job when it is signed, whether or not item 606 has been answered. If D1's new files were installed
  first, a later TF32POOL install would put the 2026-12-01 files back with no error. If D1's code job ran first, it
  would start from a bench/ that has no bso.make_pool_at.

## Proposed (code review; the change is staged by the chat that maintains node/)
1. In `install()`, before any copy: for each target that exists, its md5 must equal md5(code_dir/base/<file>) or the
   staged md5. Otherwise return an error naming the file and copy nothing. A code_dir with no base/ copy of an
   existing target is also refused; the code job text then asks for base/.
2. Test in node/swarm/tests: a target changed after staging gives an error and leaves every target unchanged.
3. Order, meanwhile: install TF32POOL first, then run D1's code round on the installed files.

## Checked
- code_r01 holds base/ for all five files. The 2102 follow-up found the installed files equal to it, so item 606 is
  safe to answer today.
- D1 record: state AUDITING at md5 44052316 (closed and theory passed). No code_dir.

## Not checked
- Whether the staged D6 code_r50 (owner item 890) has a base/ folder. Without one, item 1 refuses it until a base is
  added.
- Whether D1's new files have been staged anywhere already (held/D1/code_r27 predates code_r01 and was never installed).
