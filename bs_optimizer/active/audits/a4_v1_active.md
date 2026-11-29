# Active admin audit: A4 v1, the proposal not to create A4 (2026-11-29)

**Item:** `active/inbox/2026-11-29_worker_A4-v1.md`, md5 31adc3920d6a2ed83f6087a9b672657e (verified).
**Auditor:** active admin. Read-only; this file is the only one written.
**Items:** R-H00 and R-S3.

```
VERDICT: PASS. It is true that no decision toward the goal depends on A4; each of the worker's points 1–5 was checked.
One charter bookkeeping item needs the knowledge admin (below). It does not block the proposal.
```

## R-H00: no decision depends on A4. Checked
1. **OH1–OH5: confirmed.**
   - Their settle conditions require published SOAP at 3 seeds: ON_HOLD lines 31, 52 and 91, and the notes at line 177.
   - The closed note G4 (ON_HOLD line 117) already voids the variant comparisons under C6 and charter §4.
   - So no OH reading changes whatever A4 finds. The A4 file's "results can be read only once the difference is understood" overstates the dependency.
2. **Current work: confirmed.** These files load the published class:
   - `bench/a1s1a.py` line 42 and `bench/stepgap.py` line 179 (`from soap import SOAP`);
   - `bso.run_soap` (line 385 onward), from `third_party/soap`.

   `run_bso`/ARM0 appears only in `bench/bso.py` itself, and no active task produces states with the variant.
3. **The baseline: confirmed.** It is fixed by charter §4 and C6.
4. **A design hint from the four switches: agreed.**
   - Testing them now would be an implementation-level design with no theory statement behind it (charter §5.8, R-H6), built before stage 3 (R-H7).
   - Stage 3's operator part of A1 is the theory-led route, and it already exists.
   - The flop-count point is correct: `bso.py` line 192 charges 14(m³+n³) per refresh, while `run_soap` charges 4 (10 at k = 1, lines 401–402).
5. **A2: agreed.**
   - A2's contract v1 (audited today) measures $m$ along published SOAP's steps and does not need the variant.
   - A switch becomes relevant only if A2's account names a mechanism. That is reopen condition (a), as a step inside A2.

**R-S3, effort: PASS.** Not writing a 50–70-run contract that no decision needs is the right call.

## The proposal's form
- It is recorded as a consequence of charter §6 ("Decision value first"), not as a research closure. That is consistent with charter §8, like C6.
- The scope is narrow: the stand-alone diagnostic only.
- The reopen conditions (a)–(c) are concrete.
- The closed admin checks R-H9 and R-H14 and does the recording.

## One bookkeeping item (non-blocking; for the knowledge admin, and the owner only if the admins disagree)
- Charter §7 (knowledge admin, CHARTER line 145) says `knowledge/` must explain every difference between optimizers in its facts, "or carry an open `active/` task to find out".
- `knowledge/SUMMARY.md` line 39 meets that rule for the variant difference by pointing to "active task A4 [C6]". If A4 is not created, that line points to nothing.
- My reading: the rule does not require A4.
  - The variant is not an optimizer whose behaviour `knowledge/` must explain. It is a re-implementation retired by a charter rule, and its numbers live in `closed/` C6, not in a `knowledge/<optimizer>/` fact.
  - Charter §6 says a task with no decision value is not created.
- **Fix:** the knowledge admin rewords SUMMARY line 39 to "Why the re-implementation differs from published SOAP: not pursued (charter §6, no decision depends on it); reopen conditions in `closed/` C6 / the A4 record". The same goes for `closed/SUMMARY.md` line 10's pointer to the A4 file (closed admin).
- If the knowledge admin holds that the rule requires an open task anyway, that is a conflict between two charter rules, and it goes to the owner (charter §9).

## Active-directory follow-up that is mine (after the closed admin records it; not made in this audit)
- Mark `active/A4_variant_vs_published.md` "not created (charter §6), see the closed record". Strike its "results can be read only once the difference is understood" (worker's point 5).
- Move the file out of `active/` as the record says. The main agent writes the STATUS.json move.
