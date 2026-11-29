# Closed-admin audit: A1 stage 1b contract v1

Contract: `active/inbox/2026-11-28_2330_worker_A1-stage1b-contract-v1.md`, md5 819f70b0b268c32a4c42e7caa32ddc9e (checked on Perlmutter, matches).

Role: closed admin (charter §7). I did not write this contract. I ran no program and edited no file except this one.

Read: CHARTER.md (all; §2 as changed today), AUDIT_RUBRIC.md, closed/README.md (C6, C8, C9), closed/SUMMARY.md, active/ON_HOLD_2026-11-28.md (OH1–OH6 and the CAL6 notes), AUDIT_LOG.md, STATUS.json, active/A1_reference_and_ladder.md, the 1a contract v5 (names, tolerances, lookups) and active/audits/v5_closed.md, and BEST_STEP §8–§9.

My question: has this been done before; does it repeat or contradict anything closed or on hold; does it re-open C9 by the back door; is it flawed by design or incomplete in a way that would make its result unusable for a later closure. The H1 mathematics (removable tanh/softmax poles under the pre-LN residual stream) is not audited here. Only how the contract handles that case is.

```
VERDICT: BLOCK (4 required fixes, all minimal: text in the contract, no new method)
```

## Scores (my items)

- **R-H1 Object identity: FAIL** (fixes 2, 3).
  - The names in §1 (lines 24–30) are otherwise right: "lowest found in {m<1} (stand-in; a subset of R)" when G′ fails, and the d* label requires G′ at the active sources.
  - But the d* label does not require that D stands for the data. Charter §2 (line 21) defines the bench reference as the minimiser "on a large fixed set that stands for the data". A1 line 40 makes that criterion a contract item ("otherwise the set is enlarged"). The 1a contract v5 deferred it to 1b ("Sufficiency 5%/10% ... apply in stage 1b"). Contract 1b only reports the ratio (§6 line 157) and predicts it fails with 95% (P11). Under §1, a point could get the d* label while the criterion fails. A later stage-2/3 contract or closure that reads it as "d*" would be using a stand-in.
  - The G′ verdict must come only from the §5 test. See fix 2.
- **R-H3 Truncations: PASS.**
  - K_g = 16 only chooses seeds and candidates (§3.2, line 56).
  - The smoothing set A is labelled a truncation at e^{-40} (line 129).
  - The barrier parameters are solver devices, and the result is judged only by E1–E3 (line 131).
  - The guard is a checked quadrature (line 76).
  - The root test is a cross-check (§4).
- **R-H4 Baseline: PASS.** Published SOAP, CE rate 0.025, seed 5, θ_150 (F1c, STATUS.json `baseline`), with the 1a tensors md5-checked (§10).
- **R-H5 Not a repeat: FAIL** (fix 1).
  - **Not a repeat.** No earlier work computes exact source zeros on the bench model. C9 says the project "already has this computation for the 2-block transformer" (`l2bar.py`). That is the 196-weight verification model of BEST_STEP §9, not the 82 144-weight bench model. The contract states the difference correctly (Lookups line 299).
  - The 1a edge search (branch (b)) and F8's `lbmin` are distinguished, with reasons (lines 298, A1 lines 26–30).
  - Lookups are present and otherwise accurate.
  - **Back door into C9.** §4 (lines 100–105) makes the root test a gate: a disagreement over 10% "stops the run", and Phase B waits until it is explained by "a missed zero, a branch error, or G′". The list leaves out the one explanation charter §2 says to try first: "Never question R because an estimate of it disagrees with something; check the estimate instead". F10/F12 put the estimator's drift at 4–9% and still trending at d_SOAP, and 9% at the `lbmin` start (1.0125 against 0.9184).
  - With the list as written, a disagreement whose exact-side checks all pass can be resolved in only two ways. It can be blamed on the exact computation, or settled by studying the root test's stability. The second is C9's closed scope, reopened without a new active file (charter §8).
- **R-H9 Closing: PASS.** Nothing is closed. O2, O4 and O6 go to theory/inbox or to the owner (lines 186–190), and every result is labelled preliminary.
- **R-H11 Seeds and states: PASS.** "1 seed, 1 state, preliminary" on the label (line 24), the predictions (line 161) and the facts to be produced (line 295).
- **R-H14 No stuck loop: PASS.**
  - A1 has no `history` in STATUS.json. This is a new contract on a new owner decision ("Yes, use source zeros"), so it is new evidence.
  - A1-T-asym stays in `closed/`. Nothing here moves it back.
- R-H2, R-H2a, R-H2b, R-H6, R-H7, R-H8, R-H10, R-H12, R-H13: N/A (not closed-admin items).

## Soft items

- R-S1 Vocabulary: PASS. No "curvature", and "mode" is not misused.
- R-S2 Scope: PASS. §8 lists what BEST_STEP does not decide.
- R-S3 Effort: N/A.

## Does it repeat or contradict anything closed or on hold?

- **C6:** respected. The baseline is published SOAP. `bso.py` is md5-recorded only as a dependency.
- **C8:** not touched. No tuning of SOAP settings.
- **C9:** the root test is used only as a cross-check (§4), in E1 reports (line 147), P15, and the confirming tests at the rescaled check-1 points (line 145). No order or margin is taken from it, and A1 item 2 is void as A1 line 154 says. The one back door is the §4 gate (fix 1). The risk under O2 is covered by fix 2.
- **OH1–OH6:** none is settled or contradicted by this contract.
  - OH6 depends on A1 stage 1's d* (CAL6 note, ON_HOLD line 173). A d* label given without the sufficiency criterion would pass a wrong object into OH6 (fix 3).
  - OH6's own settlement text is stale (N1).

## Handling of the G′ / H1 case, from the closed side

Mostly proper:
- H1 is marked unaudited and goes to theory/inbox, and nothing rests on it before it is merged (lines 116, 292).
- A G′ failure denies the d* label (lines 28, 194).
- G′ is tested directly, by residue for poles and monodromy for LayerNorm (§5), not by agreement with the root test.
- Outcome O2 sends the extension of Theorem 3 to the owner and to an audited theory note, not to an estimator.

Two gaps:
- **(a) The root test as a G′ test.** The text does not rule out deciding G′ by the root test, and A1 line 156 still offers "or by the root test agreeing". If removable poles are dropped from Theorem 3, the output's actual nearest singularity is exactly what the root test estimates. So "R past the removable poles = the root test's radius" is the natural back door into C9. The contract must close it (fix 2).
- **(b) Phase B's owner request.** Phase B aborts only unless "Phase A passed" (line 263). A G′ failure in Phase A does not make Phase A fail. With P7 at 90%, Phase B is likely to spend about 1.7 h computing a stand-in on S. The owner's yes for Phase B should be given knowing that (fix 4).

## Required fixes (for BLOCK)

1. **§4, the stop rule (R-H5, C9, charter §2).** Add: "If the validation (a)–(e), the guard, the branch check and the G′ test all pass at the disagreeing point, the disagreement is recorded as a property of the estimator (F10, F12, C9). It does not block Phase B, and no study of the estimator is opened (C9's scope)."
2. **§5 and O2 (R-H1, C9).** Add:
   - "G′ is decided only by the §5 residue and monodromy tests, never by agreement with the root test."
   - "Under O2, no radius from the root test, nor its agreement with anything, is used as the edge of R or as a stand-in for it. Any extension of Theorem 3 comes only through an audited `theory/` statement."
3. **§1, the d* label, and §11 (R-H1, charter §2, A1 line 40).**
   - Add the sufficiency criterion (the decrease ratio on D against F within the 1a-named tolerance) as a condition of the d* label. Otherwise the point is labelled "d* on D (D not shown to stand for the data; stand-in for the bench reference)".
   - List the sufficiency tolerance in §11 among the new tolerances for the owner to approve.
4. **§9, the Phase B request (R-H1).** The request for the owner's yes on Phase B states:
   - the Phase A G′ verdicts at the attaining sources;
   - P7 and P11, that is, whether the expected result is a stand-in on S and whether D is expected to fail sufficiency;
   - the alternatives: wait for the H1 theory note, or N = 2048 (O6).

## Non-blocking (for the active admin and the main agent; not this contract's fault)

- **N1.** OH6's "What would settle it" (ON_HOLD line 104), CAL6 OH6 items 1 and 3 (lines 171, 173), and STATUS.json OH6 `next` still say "R from the series (root test)". After C9 and charter §2 this contradicts the rules. They should read "R from the exact source zeros (Theorem 3); root test as a cross-check".
- **N2.** A1 line 156, "or by the root test agreeing", should be struck (see fix 2).
- **N3.** The "confirming root test" at the rescaled check-1 points (line 145) came from A1 item 3, where homogeneity was approximate for the estimator. Under exact r_u, Theorem 3.1 makes the rescaling exact, so the test is a cross-check only. It gates nothing today. Keep it that way.
- **N4.** Lookups "Tried before" should also cite:
  - OH6, which depends on this stage's d*;
  - the BEST_STEP §9 transformer, where the radius was set by a LayerNorm variance and source zeros agreed with the root test. That is a prior relevant to P3 and P7, consistent with H1's picture of genuine LN branch points.
