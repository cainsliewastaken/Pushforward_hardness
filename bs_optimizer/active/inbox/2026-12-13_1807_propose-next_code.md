# Machinery request: re-point gate-note QUOTE lines whose files were merged away on 2026-12-07

Proposer: code role (propose_next job 20261213-180714_NONE_propose_next_e469), HEAD 47a6044 (counts rechecked at 6fb4b75, unchanged).

## Why (decision value)
Next decision: whether any signed task (D1, D6, P7, S5COMMON and every other task whose notes quote a merged file) can pass
bench/gate_check.py again. Today none can, for a reason that has nothing to do with its content. Precision needed: exact
(the gate takes a pass or a refusal). Effort: small. It is one script, run once, and its output is checked by a script.

## What is wrong (measured at HEAD 47a6044)
- The owner-ordered merge (21a74a1, 2026-12-07: "combine each file into one") folded theory/ESTIMATORS.md, DESIGN.md,
  MEMORY_GAIN.md etc. into theory/THEORY.md. The knowledge commits 47b6df2 and ac1521e replaced knowledge/<opt>/FACTS.md
  with knowledge/facts/<ID>.md.
- gate_check.py reads every in-set QUOTE file at HEAD (head_read, L1258) and refuses when it is missing:
  "quote file 'bs_optimizer/theory/ESTIMATORS.md': ... is not committed at HEAD".
- The dangling QUOTE lines in active/gates/notes/*.md number 127 across 47 notes:
  - theory/ESTIMATORS.md: 49
  - knowledge/soap/FACTS.md: 32
  - theory/MEMORY_GAIN.md: 21
  - theory/DESIGN.md: 15
  - knowledge/muon/FACTS.md: 10
  Command: `grep -ho '^QUOTE: bs_optimizer/[^ |]*' active/gates/notes/*.md | sort | uniq -c`, keeping paths that do not exist.
- Dry gate runs with --cmdstr at HEAD show these refusals on S5COMMON, D1, D6 and P7, next to their real ones.

## Proposed fix (wording class: citation paths only; signatures carry, CHARTER §10 "format and gate-syntax errors are fixed by a script check, never a round")
1. Write a MACHINERY script, run once. For each column-0 QUOTE line whose file is gone at HEAD, rewrite only the path to the
   committed pre-merge copy that holds the quoted text verbatim:
   - theory/<X>.md -> theory/history/<X>_before_merge_2026-12-07.md
   - knowledge/<opt>/FACTS.md -> knowledge/history/<opt>_FACTS_before_provenance_trim.md
   Both targets are inside ALLOWED_Q (gate_check.py L98-L99).
2. The script edits a line only if the normalised quoted text is found in the target, using the gate's own norm() and
   MIN_QUOTE. Otherwise it leaves the line and lists it. Each listed line goes back to its role as a re-quote item.
   The script does not guess.
3. Check afterwards: rerun gate_check --cmdstr on every task with RUN lines. No "not committed at HEAD" quote refusal may
   remain, and the other refusals must be unchanged from before (diff of the two outputs).

## Not in this request (separate, owed through the normal paths)
These are code-role re-reviews, queued by tasks.py when each task next moves to run. They are listed so nothing is lost:
- S5COMMON: USES changed since the signed tree e30e3bf9 (run_s5c.sh, run_tb.sh, s5c_readout.py). The contract md5 also
  changed (d2471525 -> da7d0469) with no CARRIED line.
- D1: wrap_common.sh is used but not declared in USES. run_tb.sh changed since 1d8de9de.
- D6: eight files used but not declared in USES.
- P7: the old whole-bench_tree binding (a8d76970) no longer matches.
- Outcome facts are missing for done runs (d1_repro, s5c_readout13_ce_s5, p7_item1/2/3_smoke, p7r5_item2_smoke). These
  are knowledge debt, not code.

## Who
Staged by an active-expert worker as a MACHINERY job: tooling only, no GPU, installs nothing. The code role audits the script
and its diff before it is installed, and the code role does not install it.
