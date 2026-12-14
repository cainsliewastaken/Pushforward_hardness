# LSORD.u3: active audit (dispatcher fork of the active expert, job 20261214-061659_LSORD.u3_audit_12bb, 2026-12-14)

HEAD: 31e3f60a
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.md contract_md5=7fcf1242ad18d708ae1746918a4cdc42 (verified)
VERDICT: BLOCK (one item, a missing section; no rule, level, scale or run changes)
Read: the contract whole; the parent contract active/inbox/2026-12-13_2359_propose-next_active.md (md5 5ae69579); bench/lsord_onestep.py; bench/run_lsord.sh; wrap_common.sh (gate functions); knowledge/facts/DF79.md, DF82.md, DF69.md (cited lines); records/scores/lsord_ce.json; records/pipeline/LSORD.u3/draft_7fcf1242.json; node/lsord_ce.log, bgprior_grid_ce_a2.log L33, bgprior_align.log (U CHECK lines); node/done.txt (lsord lines). No run, no code executed.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | ## Decision (R-H00)
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | 1e-4 is a disclosed convention
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | No smoke run: the wrapper's CPU smoke is MSE only

## Findings

**M1 (must). No Lookups section.** The contract goes from Needed? to Premise to the run without the WORKER_GUIDE §4 `## Lookups` section. R-H5 reads "present and accurate, else FAIL"; "unchanged from LSORD rev 3" covers the comparison and rule, not the lookups.
Fix: add `## Lookups`: theory relied on (Theorem 2.4, 2.6 with its cross-entropy caveat, Propositions 5.11, 5.13, 5.13a, §8(a), (b), (d), §6); facts (DF24, DF49, DF50, DF69, DF79, DF82, F21, preliminary); assets reused (the three states_ce files, the lsord_onestep harness) and produced ($SCRATCH/hn_logs/bso_LSORD/ce_r2/ with lsord_ce.json and lsord_ce.pt); tried before (OH1, LSORD.u1 on hold, LSORD.u2); movement history (LSORD to LSORD.u3, no loop).

## Notes (not blocking)
- N1. Two line cites are off, in the text and in the record's cites: THEORY.md:719 is the open-cause bullet under "Scope of 5.13 over several steps", Proposition 5.13 is at L708; THEORY.md:933 is a blank line, row O4-a/b is at L922. The answers they support are right.
- N2. R-H8 asks cost in flops and wall time; only wall time and memory are given. One line pointing at the parent's counts (64 series of order 32 per state, loss forwards on F) closes it.
- N3. DF79.md:16 prints δ_u rounded (6.2e-06 / 3.1e-06); the two-digit-more values are node/bgprior_grid_ce_a2.log:33.
- N4. No CE smoke: E1 runs at all three states before any arm, so a fault in the changed line stops in seconds (lsord_ce exited after 17 s). The CE code after E1 has never executed; a fault there costs at most this run and its label. LSORD's audit accepted the same (LSORD_code.md N1, N2).
- N5. E1's eta_star at k = 100 and 300 on CE is not yet read on the GPU; a miss gives INVESTIGATE, no wrong reading, as Done means 1 says.

## Rubric, active row
- R-H00 PASS: decision, precision (sign at 2 SE per state), effort (small, reason), stop named.
- R-H0a-c PASS: block present; theory partly, knowledge partly (CE not measured), closed not tried (N1 on cites).
- R-H5 FAIL (M1). The task itself is not a repeat: lsord_ce computed no scale or decrease.
- R-H6 PASS: 1e-4 disclosed as a convention; no arm uses the rebuild (lsord_onestep.py, dirs = u_taken), so no decision depends on it. δ_k disclosed, read at 0 as well.
- R-H8 PASS: two PREDICT lines before the run (N2).
- R-H10 PASS: one run through runq, no Slurm (N4). R-H13 N/A before the run (the wrapper refuses without REPRO OK).
- R-H14 PASS: new content (the level by gain_rule, a new label) from fact difference 1 of lsord_ce.
- R-S3 PASS: one run.
- Code plan checked: the level change sits in check_e1's CE branch; CONTRACT/CONMD5 and new ce_r2 paths in run_lsord.sh are enough (ce_wrap exists and is not reused; wc_refuse_on_gate LSORD_SMOKE is an environment check, not a smoke-passed gate). The verdict rule in the text matches state_verdict and loss_verdicts.

VERDICT: BLOCK

# LSORD.u3: active audit, revised contract (dispatcher fork of the active expert, job 20261214-063156_LSORD.u3_audit_dab4, 2026-12-14)

HEAD: df36769d
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.md contract_md5=f561ea5731eee103e3a480cedb91d636 (verified)
VERDICT: PASS
Read: the contract; its diff from 7fcf1242 (git 9e540237..42f60ca5: two line cites, one R-H0b products line, the Lookups section; no rule, level, scale, code plan or run changed); the three 7fcf1242 audit records and the revise record; records/facts/lsord_ce.json; bench/run_lsord.sh; bench/wrap_common.sh; lsord_onestep.py check_e1; knowledge facts DF3, DF24, DF49, DF50, DF69, DF79, DF82, F21 (opening lines); closed/INDEX.md L16, L37; knowledge/ASSETS.md state rows; theory/THEORY.md L177, L709, L923; node/done.txt lsord lines. No run, no GPU, no commit.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | **Movement history.** LSORD (CE leg not computed
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | - R-H0b products: the three states are reused
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | 1e-4 is a disclosed convention

## Earlier findings
- M1 (no Lookups section): closed. The section gives the theory relied on with its limits, the facts with labels, assets reused and produced, tried before (with active/) and the movement history. What it says of each was checked against the files above and holds.
- N1 (line cites): closed. L709 is Proposition 5.13, L923 is row O4-a/b, L177 is Theorem 2.6.
- N2 (cost in flops): still open, not a must; the parent's counts apply unchanged.
- N3, N4, N5: unchanged.

## Notes for the launch and the code audit (not findings against the contract)
- `lsord_ce` is in node/done.txt with exit=8. The closed audit asks for its `INVESTIGATED:` line before lsord_ce_r2 launches; the outcome to write is in the contract's Premise section and records/facts/lsord_ce.json.
- run_lsord.sh pins CONTRACT under theory/inbox/; that file must stay there, committed and unedited, until the run has started and ended.

## Rubric, active row
- R-H00 PASS. R-H0a-c PASS (theory partly, knowledge partly, closed not tried; products line present). R-H5 PASS (was M1). R-H6 PASS. R-H8 PASS (N2). R-H10 PASS. R-H13 N/A before the run. R-H14 PASS. R-S3 PASS.

VERDICT: PASS
