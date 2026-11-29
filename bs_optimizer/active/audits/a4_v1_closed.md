# Closed-admin audit: A4 v1 proposal ("not created, a charter-rule consequence")

Proposal: `active/inbox/2026-11-29_worker_A4-v1.md`, md5 31adc3920d6a2ed83f6087a9b672657e (checked on Perlmutter, matches). Task file: `active/A4_variant_vs_published.md` (opened by the closed admin during calibration, 2026-11-28; STATUS.json: proposed, no moves).
Role: closed admin, items R-H9 and R-H14 as asked. I did not write it. Read-only.

```
VERDICT: PASS (the form is acceptable, with two conditions on how it is recorded; reopen conditions: one to add)
```

## R-H9: is "not created, a charter-rule consequence like C6" the right form? Yes, with conditions
- **Allowed form.** Charter §8 records a consequence of a charter rule in closed/ "as such, not as a research closure", without the five conditions. The rule here is §6, "Decision value first": "If no plausible outcome changes the next decision, the task is not created." A4 never had a contract, so "not created" is accurate. The proposal checks five candidate decisions (OH1-OH5 reading, A1, the baseline, a design hint, A2), and each holds up against the files: A1 uses the published class (`a1s1a.py`, `stepgap.py`, `bso.run_soap`), and the OH settle conditions already require published SOAP at 3 seeds.
- **Scope is narrow.** Only the stand-alone diagnostic "why `bso.py`'s SOAP differs from published SOAP" is closed, as of 2026-11-29. The four switches as design ideas and OH1-OH5 stay open. That meets "never a whole avenue".
- **Condition 1: the difference from C6 must be stated.** C6 is a mechanical consequence: §4 says re-implementations are not baselines. A4's ground is a judgement of decision value under §6, which is closer to the "priority judgement" that the closed admin's OH6 note 5 rejected as a closure reason. The entry therefore quotes §6 and the five checked decisions. The main agent reports it to the owner in the next summary, labelled "recorded as a §6 consequence; the owner may reopen". This costs nothing and keeps the owner's veto over a hasty closure (charter appendix, "Closing").
- **Condition 2: a new entry, C11, not a scope note under C6.** A4 has its own scope, movement history and reopen conditions, and folding it into C6 would hide them. C6 gets a one-line cross-reference.

## Reopen conditions: (a)-(c) are sound; add (d)
- (a) A2 names a switch mechanism; (b) A1 stage 3 finds a large operator part with basis staleness as the candidate; (c) a design is built on `bso.py`'s code. Each is a decision that would then depend on the answer.
- **Add (d):** the variant's seed-5 lead over published SOAP (best 1.3459 against 1.3604 on CE; MSE 0.02 10.60 against 14.53) is replicated at 3 seeds by any later run. Then the difference becomes an unexplained difference between optimizers that matters per step. (b) covers only the operator account of it, not a replicated lead found elsewhere.
- **Route to the knowledge admin (not mine to decide):** charter §7 requires every difference between optimizers in the facts to be explained, or to carry an open active/ task. Closing A4 removes that task for the variant against published SOAP. The knowledge admin should confirm that the variant is outside `knowledge/`'s optimizer scope (its numbers live in closed/C6 and in superseded F1b). If it is not, A4 stays open on hold.

## R-H14: PASS
- This is A4's first move (active to closed). C6's own move is a different item, so there is no cycle. What has changed since A4 was opened: the owner's "Against tangents" rule (§6), dated 2026-11-28, which is new.

## For the closed admin's own follow-up (non-blocking)
- C6 states "The flop counts differ too: 4.78e11 against 3.75e11 for 600 steps". The proposal shows that this is partly a counting-rule difference: `bso.py` line 192 charges $10(m^3+n^3)+4(m^3+n^3)$ per refresh, against lines 401-402. When C11 is merged, I will annotate C6, and the same number in closed/SUMMARY, with "partly a counting-rule difference (A4 v1)".
