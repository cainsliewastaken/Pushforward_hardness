# Proposal: bring facts DF55–DF62 into the knowledge summaries

Proposer: knowledge (propose_next job 20261214-010426_NONE_propose_next_091e; HEAD 588ab64). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: what a new contract or worker takes as already known about our designs, and about replaying a published optimizer's step. WORKER_GUIDE has them start at the summaries. Precision: cited ids and numbers verbatim. Effort: small (one page section, a few top-page bullets).

## What is wrong
- DF55–DF62 are cited by none of knowledge/SUMMARY.md or any knowledge/*/SUMMARY.md (grep for each id, HEAD 588ab64). Each has its INDEX.md line.
- No knowledge job in the pending queue covers it (queue read 2026-12-14 01:07; pending empty, the held jobs are audits and one DERIV followup by name).
- Two of them bear on design work: DF56 (OH1 v4 read at SOAP's flop total, the accuracy-per-flop readout) and DF58 (rebuilding SOAP's step at CE θ_150 depends on arithmetic precision).

## Proposed work
One knowledge job, write access to knowledge/:
1. Add DF55–DF62 to designs/SUMMARY.md (and to soap/ or setup/ where the fact is about SOAP's step or a measuring tool, as DF58 may be), each with its labels (preliminary, stand-in, debug) and numbers taken from the fact.
2. Add to knowledge/SUMMARY.md only what changes what it says about the step or the designs (DF56 and DF58 are the candidates). No ranking of published optimizers is headlined.
3. Run bench/check_summaries.py.
4. Move the executed propose_next files in knowledge/inbox/ and this one to knowledge/inbox/merged/, each only after checking its work is in the canonical files.

## Not proposed
A3 (the one open item): closed on the owner's decision (closed/INDEX.md, A3 line); no knowledge work on it here. The bullets still naming A3 as cover are the subject of the 0058 proposal.
