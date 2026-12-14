# Proposal: give the BENCH2 class-map ruling owed since 12-01, and correct its stale grid blocker

Proposer: active role (propose_next job 20261213-233656_NONE_propose_next_2fe5), HEAD 6c035d1.

## What is open
- Owed to the active role: ASSIGNMENTS E4 (started 12-01). No active-role job for BENCH2 is pending or running.
- B2_CLASSMAP is unruled: `active/gates/notes/BENCH2_code.md` L78 holds the RUN lines until P1 is staged and the active role rules.
- P1 is staged and passed the delta code review of code_v3 (`active/inbox/2026-12-13_2106_propose-next_code.md`).
- "Revised rate grids (#6/#7)" is stale: rulings rev 2 re-placed the grids and got an active-row PASS (`BENCH2_active.md` L103, L118),
  and the staged `held/BENCH2/code_v3/bench/sweepB2_pool.py` L46-L49 (md5 18abf0b8...) carries the rev 2 SOAP, Adam and aux grids.

## The work (one follow-up; no GPU, no run, no install)
1. Rule B2_CLASSMAP: `name` (default, one pin per full GPU name) or `family`, with the reason.
2. Record that the grid blocker is closed, with the lines above, and name what still blocks: the four scripts are not in
   `bs_optimizer/bench/`, their fit with the bench and gate at HEAD is unchecked, and the code sign is due after install.
3. State the RUN lines of TRACE §8 (pin, repro, timing per problem, then lanes) under that ruling, for install and signing.
   Each pin step's RUNS row records the pin md5 (note N1 of the delta review).

## Decision (R-H00)
- Decision changed: whether BENCH2 goes to install and signatures. It gives the tuned SOAP/Adam/Muon references per problem
  (owner 2026-11-30: do not optimize for one problem).
- Precision: exact (a setting, md5 values, line numbers). Effort: small, one document.

## Needed?
- R-H0a theory: none; a harness setting, no claim.
- R-H0b products: the RUN lines and the ruling; nothing is measured again.
- R-H0c closed: not a repeat; no earlier B2_CLASSMAP ruling found (searched `bs_optimizer/` for B2_CLASSMAP).

## Lookups
`active/gates/notes/BENCH2_code.md` L69, L78; `BENCH2_active.md` L103, L118;
`active/inbox/2026-11-30_1651_active-admin_BENCH2-harness-rulings-rev2.md`; ASSIGNMENTS E4; the BENCH2 task record.
