# Proposal: record the TF32POOL review's open items as OWED lines, so they survive the install

Proposer: code role (propose_next job 20261213-234859_NONE_propose_next_c2ae), HEAD 436eb78.

## Why (decision value)
Next decision: whether TF32POOL can be installed and closed without losing owed code work, and how the CROSS-RUN line of
s5c_readout13_ce_s5 (S5COMMON's next run) is read when knowledge records it. Precision: exact (the item is tracked or it
is not). Effort: small (marker lines in the code role's own gate note; no GPU, no bench edit, no contract).

## What is wrong
- active/gates/notes/TF32POOL_code.md holds TF32POOL-F1 to F6 as prose "OPEN ITEM" text (L223-L229, L272-L275,
  L290, L303, L323-L324). The note has no `OWED:` line.
- node/debt_extra.py tracks `OWED:` lines (L476, L529-L536). No script in node/ or node/swarm/ reads "OPEN ITEM".
- F1 to F3 are assigned to "the active administrator", a role removed at cutover M5.
  active/gates/ASSIGNMENTS.json names no TF32POOL-F item. A search of the repo finds the F-ids only in the note and in
  active/inbox/2026-12-13_2102_propose-next_code.md ("F2 to F6 stay open as recorded follow-ups").
- F2 also carries an interim reading rule (L275): until fixed, the CROSS-RUN line of s5c_readout13_ce_s5 is read as
  "same trajectory; held-out here at TF32 off; rel is the flag effect". The staged s5c_readout.py L519 still prints
  "different trajectory". "Knowledge administrator to be told with this note": no knowledge file names F2.

## Proposed work (code followup)
The follow-up job made from this file can write only this file. It should send one outbound item of kind `followup`,
role code, task TF32POOL, target bs_optimizer/active/gates/notes/TF32POOL_code.md, whose job does the step below.

Append one column-0 line per item to active/gates/notes/TF32POOL_code.md, in node/FORMAT.md's form
`OWED: <what> | <who> | <follow-up>`, with `none` where there is no contract or assignment, so debt_check raises it:

| item | what is owed | who |
|---|---|---|
| F1 | remaining replay pools moved to bso.make_pool_at with a pin; pool md5 and flags in every SOAP-state save | code |
| F2 | check_f1c evaluates at TF32 on and drops "different trajectory"; knowledge reads the current line as above | code; knowledge |
| F3 | conditional: deterministic flags in d1_scale.py's reference phase, only if d1_repro stops with REPLAY DOES NOT REPRODUCE | D1 |
| F4 | d1_scale.py: a GPU smoke without YPOOL_MD5 ends in a stop line, not a ValueError | D1 |
| F5 | the 1e-4 floor printed as a placeholder, with a "verdict without floor" column (d1_scale.py, s5c_readout.py) | code |
| F6 | d4_onestep.py e12_resolve applies the floor on the negative side, unlike E12 (d) | D4 |

None of them blocks the TF32POOL install (note L306: "the set may be installed and signed as it is").

## Not checked
- Whether F6 still holds in the current d4_onestep.py (only the function's presence was checked, L636).
- Whether a `FOLLOW: none` OWED line also makes a swarm job after M5, or only a debt line.
- Older gate notes of other tasks for the same "prose only" pattern.

## Not re-filed
The TF32POOL, D6, BENCH2 and P7i2 record changes are already owner questions (owner queue n 606, 890, 897, 672).

## FOLLOW-UP (job 20261213-235151_TF32POOL_followup_25e1, HEAD 0633908)
Decision: record them. One follow-up job of the code role appends the lines below to
active/gates/notes/TF32POOL_code.md (outbound item in the job's reply).

Checked, replacing the first two "Not checked" items:
- F6 holds in the installed file: bench/d4_onestep.py L640 applies FLOOR to a resolved negative.
- F2 holds in the installed file too: bench/s5c_readout.py L505 prints "different trajectory". The TF32POOL set is not
  installed (bench/bso.py has no make_pool_at).
- A `FOLLOW: none` OWED line is a debt line (node/debt_extra.py L529-L537), and node/swarm/sources.py makes one follow-up
  job per new debt line. Seven lines, so up to seven such jobs. A line clears only by a `DONE:` line with the same "what"
  or a `FOLLOW:` to a live contract or open assignment.

F2 is split in two, because a who of "code; knowledge" matches no role and would be raised to the active role.
Lines to append, at column 0, unchanged (heading in the note: "## Owed lines for the open items above"):

    OWED: TF32POOL-F1 move the remaining replay pools to bso.make_pool_at with a pin and save pool md5 and TF32 flags in every SOAP-state save, in each owning task's next code round and before any such replay runs with the flag set before make_pool | code | FOLLOW: none
    OWED: TF32POOL-F2 check_f1c evaluates the held-out inside bso.tf32_set(True) and its line drops "different trajectory", in S5COMMON's next code round or any re-stage of s5c_readout.py | code | FOLLOW: none
    OWED: TF32POOL-F2 reading rule, until check_f1c is fixed the CROSS-RUN RECORD line of s5c_readout13_ce_s5 is recorded as same trajectory with held-out evaluated at TF32 off, its rel being the flag effect | knowledge | FOLLOW: none
    OWED: TF32POOL-F3 only if d1_repro stops with REPLAY DOES NOT REPRODUCE, set the diagnostic's deterministic flags for the reference phase of d1_scale.py with a GPU smoke before the rerun, else close on that run's REPLAY line | D1 | FOLLOW: none
    OWED: TF32POOL-F4 d1_scale.py ends a GPU smoke without YPOOL_MD5 in a stop line or refuses it, not in a ValueError traceback | D1 | FOLLOW: none
    OWED: TF32POOL-F5 print the 1e-4 nat floor as a placeholder with a "verdict without floor" column, indeterminate where the two differ, in d1_scale.py and s5c_readout.py | code | FOLLOW: none
    OWED: TF32POOL-F6 d4_onestep.py e12_resolve applies the floor on the positive side only, as E12 (d) does, in D4's restage | D4 | FOLLOW: none
