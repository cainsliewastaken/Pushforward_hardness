# Theory proposal: discharge the §10 "not yet theory" debt (all of §10 except §10.2)

Proposer: theory dispatcher fork (propose_next job 20261214-000330_NONE_propose_next_23a1), 2026-12-14.
Unaudited. No run, no GPU.

## Gap
- `theory/THEORY.md` §10 holds ten records, each with `OWED: turn §10.x ... into a theory statement or drop it | theory | none`.
  `node/debt_check.py` lists them for theory with no follow-up (`$SCRATCH/hn_logs/node/debt/DEBT_theory.txt`).
- §10.2 is in hand: the S4 statement (§5.14) and its check are in
  `theory/inbox/2026-12-14_0106_propose-next_theory.md`; its merge removes §10.2. No theory job covers §10.1 or §10.3–§10.10.
- §10 is about 26 kB of the 167 kB of THEORY.md, which every theory expert reads again on each update.

## Value
- CHARTER §10: debt is removed once detected. The next design choice does not depend on this, so it ranks behind the
  S4 merge and any audit or scoring job.
- Effort: small. One sorting note, one separate check, one merge.

## Needed? (R-H0)
- R-H0a: nothing to derive for the records; theory/ already holds the statements they cite.
- R-H0b: §10.9 and §10.10 are accounts of facts already in knowledge/.
- R-H0c: no earlier attempt to discharge these lines was found.

## What the follow-up does
One row per section: **statement** (name it, with proof), **drop** (text stays in git; cite the commit), or **move**
(say where). Starting view, for the fork to check against each section's text:

| section | content | starting view |
|---|---|---|
| 10.1 | SOAP settings and their replacing statements | drop after checking every row's statement exists; warmup stays [open] in §9 |
| 10.3 | pooled predictable gain as a design | the exact claims are Theorems 4.1–4.9; drop the design prose, keep any claim not stated there |
| 10.4 | applications of the best step, not derived | drop the list; a proposal derives one when a decision needs it |
| 10.5 | prior work | drop |
| 10.6 | owner question Q4 (order-1 direction) | do not drop silently: route as an owner question or record it closed with the ruling that closed it |
| 10.7 | implementation choices in `bench/bso.py` | move to knowledge/setup/; keep in §2 or §6 what theory statements cite |
| 10.8 | design-scout predictions and costs | drop; costs are superseded by §5.11b |
| 10.9 | MSEgap arm A record | drop; a fact record |
| 10.10 | accounts of measured results | drop the accounts; keep item 3's scope sentence that §6.1(4) cites |

Before the merge:
1. Repoint every citation of a removed section: THEORY.md L7, L336, L349, L472, L506, L585, L636, L712, L725, L736,
   L792, L853, L873 (lines at HEAD fff9e03), and knowledge/INDEX.md DF37 (by the knowledge role).
2. Coordinate with the §10.2 merge, which edits the same file: run after it.
3. A theory fork that did not write the table checks it, then sends the merge as outbound to `theory/THEORY.md`, with one
   `DONE:` line per discharged OWED line, using that line's exact "what".

PROPOSE: followup | NONE | discharge THEORY.md §10 OWED records (10.1, 10.3-10.10): statement, drop or move per section, citations repointed, after the S4 merge; separate theory check | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md
