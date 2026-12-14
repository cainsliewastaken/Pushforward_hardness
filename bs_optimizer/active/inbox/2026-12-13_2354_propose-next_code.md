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

## Follow-up (code, job 20261213-235654_TF32POOL_followup_a8a4, HEAD 491832e)

FOLLOW-UP: TF32POOL -> answered: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_code.md

Decision: the finding holds and the check is accepted, with item 1 changed as below. Nothing was changed in node/ or
bench/, installed, committed or run.

### Checked (read-only)
- `install()` copies every mapped file with no comparison against the file being replaced. `run_gate()` does refuse a run
  whose installed files changed since install, so an overwrite would show at the overwritten task's next run, not at the
  install.
- The five installed bench files equal code_r01/base/ (md5). bench/run_d1.sh pins contract 62a588cb, the staged one
  41ee190f, and the contract file is at 44052316.
- TF32POOL.json is at state CODE with no code_dir, so `install()` would refuse it as "not CODE_PASS". "Install TF32POOL
  first" therefore waits on owner item 606.
- D1.json has nothing in blocked_on and no install_map, as the proposal says.
- D6 code_r50 has no base/ folder.

### Item 1, changed
- base/ is not listed in code_r01's MD5SUMS, so the review's md5 does not bind it. The check should not rest on it.
- Code takes the base instead. When a code result is recorded, store the code job's HEAD in the task record
  (`code_head`). `install()` requires each target's md5 to equal that of `git show <code_head>:<to>` or the staged md5
  (a new file: absent at that commit, and now absent or equal to the staged one). Otherwise it names the file and copies
  nothing. No base/ folder and no change to the code job text is needed.
- A record written by hand (TF32POOL, D6) carries `code_head` = the commit its review was made at (TF32POOL: 5cf907c).
  A record without `code_head` is refused.
- If bench/ changed between the job's HEAD and the coder reading it, this refuses a good install; that errs on the safe
  side. The node/ change should also say where a refused task goes (a new code round).
- Item 2 (test) stands, with a second case: a target equal to the staged file installs.

### Order, unchanged
Answer item 606 (TF32POOL installed) before D1's code round. That round starts from the installed bench files, not from
held/D1/code_r27.
