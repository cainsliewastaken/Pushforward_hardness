MACHINERY: quotefix

# Machinery request: re-point gate-note QUOTE lines whose files were merged away on 2026-12-07

Proposer: code role, propose_next job 20261213-184020_NONE_propose_next_70d0, HEAD 9639b97. The same request was
drafted by job 20261213-180714_NONE_propose_next_e469 (file 2026-12-13_1807_propose-next_code.md, uncommitted); that job is
held on a malformed PROPOSE line, so the request was never routed. This file replaces it.

## Decision (R-H00)
- Next decision: whether any signed task whose gate notes quote a merged file (D1, D6, P7, S5COMMON among them) can pass
  bench/gate_check.py on its content again. Today every one is refused for a reason unrelated to its content.
- Precision: exact (the gate passes or refuses).
- Effort: small. One script, run once, with its output checked by a script.
- Stop condition: no "not committed at HEAD" quote refusal remains, and every other refusal is unchanged.

## What is wrong (recounted at HEAD 9639b97)
- The owner-ordered merge of 2026-12-07 (21a74a1) folded theory/ESTIMATORS.md, DESIGN.md and MEMORY_GAIN.md into
  theory/THEORY.md. Commits 47b6df2 and ac1521e replaced knowledge/<opt>/FACTS.md with knowledge/facts/<ID>.md.
- gate_check.py reads each in-set QUOTE file at HEAD and refuses when the file is missing (QUOTE check near L1255).
- Dangling column-0 QUOTE lines in active/gates/notes/*.md at 9639b97 (127 lines, 47 notes):
  - theory/ESTIMATORS.md: 49
  - knowledge/soap/FACTS.md: 32
  - theory/MEMORY_GAIN.md: 21
  - theory/DESIGN.md: 15
  - knowledge/muon/FACTS.md: 10
- How the count was made: `git grep -ho '^QUOTE: bs_optimizer/[^ |]*' HEAD -- 'bs_optimizer/active/gates/notes/*.md'`,
  keeping only paths with no `git cat-file -e HEAD:<path>`.
- Committed pre-merge copies exist at HEAD: theory/history/<X>_before_merge_2026-12-07.md and
  knowledge/history/<opt>_FACTS_before_provenance_trim.md. Both lie inside ALLOWED_Q (gate_check.py L98).

## Proposed fix
This is the wording class: citation paths only. Signatures carry over, under CHARTER §10: "format and gate-syntax errors are
fixed by a script check, never a round".
1. A MACHINERY script, run once, changes only the path of each column-0 QUOTE line whose file is gone at HEAD. The new path
   is the history copy above.
2. It edits a line only if the gate's own norm() of the quoted text is found in the target, with at least MIN_QUOTE
   characters. Any other line is left as it is and listed, and each listed line goes to its note's role as a re-quote item.
   The script never guesses.
3. Check: run gate_check --cmdstr on every task with RUN lines before and after the edit. Diff the two outputs: only the
   "not committed at HEAD" quote refusals may disappear.

## Boundaries
- The script edits only the QUOTE-line paths in active/gates/notes/*.md.
- It touches no contract text, no other line, and no STATUS.json or ROSTER.
- No GPU and no Slurm.
- An active-expert worker stages the script. The code role audits the script and its diff before it is installed, and the
  code role does not install it.

## Not in this request (owed elsewhere; listed so nothing is lost)
- Code re-reviews for USES drift in S5COMMON, D1, D6 and P7. tasks.py queues each when its task next moves to run.
- The write-set attribution cascade among concurrent forks, seen in the 18:35–18:40 alarms. It is already requested as
  MACHINERY-swarmd-writeset-attribution.
