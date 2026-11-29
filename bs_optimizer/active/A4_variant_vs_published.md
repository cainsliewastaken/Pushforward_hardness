# A4. Find why the SOAP re-implementation in bench/bso.py differs from published SOAP

**Status (active admin, merge of 2026-11-29; supersedes the line below):** not created (charter §6, decision value; proposal v1 PASS by active, closed with conditions, knowledge; theory not asked). Pending: C11 in closed/ by the closed admin, with reopen conditions; STATUS.json update by the main agent.

**Status:** proposed (opened by the closed admin, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained (`closed/README.md` C6)
The re-implementation matches published SOAP at CE rate 0.02 and differs elsewhere, for example MSE at rate 0.02: 10.60 against 14.53 at seed 5. Published SOAP's own spread across seeds is large there (F1b), so part of the gap may be noise.

## Why it matters
The on-hold directions OH1–OH5 were measured on the re-implementation. Their results can be read only once the difference is understood.

## Plan (from the auditor)
A diagnostic, measure-only:
1. Compare the two codes step by step from the same start: same batches, same state.
2. Switch the four candidate causes one at a time:
   - the `eigh` refresh instead of QR;
   - stepping at $k=1$;
   - the basis during the first 10 steps;
   - eps after the bias correction.
3. Use 3 seeds, both losses and one flop-counting method.

To be written as a contract.

## Merged from inbox (active admin, 2026-11-29)
- **Proposal v1**, `inbox/merged/2026-11-29_worker_A4-v1.md`, md5 31adc3920d6a2ed83f6087a9b672657e: do not write the contract (no decision depends on it). Audits: active PASS, closed PASS with conditions (a new entry C11 that quotes §6 and the five checked decisions; C6 gets a cross-reference; a reopen condition (d) is added: the variant's seed-5 lead replicated at 3 seeds), knowledge PASS (`audits/a4_v1_*.md`). No run, no fact.
- Correction from the proposal (point 5): "Their results can be read only once the difference is understood" (line 9) does not hold. OH1–OH5 need published-SOAP reruns whatever A4 finds.
- Pending: C11 in closed/README.md; closed/SUMMARY.md:10 still points here; STATUS.json A4 → closed/not-created.

_Pinned contracts (paths referenced by bench/ wrappers) stay in `active/inbox/`; the others moved to `active/inbox/merged/`. See inbox/README.md. Merge triage: `$SCRATCH/hn_logs/held/active_admin/merge/G1–G4.md` (merge auditors; flags reported to the main agent)._
