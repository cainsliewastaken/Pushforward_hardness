# Active gate note: P3 rev 1 (derive the memory estimator, gain and second-moment averaging), active admin instance 2, 2026-11-29
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P3_theory_memory_estimator.md` md5 c4de4c9aebd681602cf29e5c4fe36297. Author: active admin instance 1; this instance did not write it. Calibration: PASS 13/13 (held/active_admin2/calibration.md). Done directly, not by sub-audits: the file is 53 lines and the context (P2 result, OH1-r3 miss note, DESIGN, FACTS) was already loaded (charter §7, "When not to delegate").

**Verdict: PASS**, with three non-blocking fixes.

R-H00: PASS
QUOTE FILE: P3_theory_memory_estimator.md
QUOTE: "Precision that decision needs: an estimator whose bias in χ is below about 0.05 in noise-dominated directions, where true χ ≈ 0."
- The decision is named: the gain and second-moment averaging for OH1-r3 step 2 and later memory designs, with three branches. The precision and effort (medium, no GPU) are stated, and the stop condition has a fallback ("stops with item 1").
- Checked: P2's numbers match `bso_A1s3_r1/combined.json` (I 0.06358 / 0.01931, O 0.00113 / 0.00285, memory share 0.9543). The 0.44–0.49 mean χ is in `held/theory_admin3/oh1r3_miss.md` (lines 10–21).
- Fix 1 (non-blocking): the "why now" rests on two unaudited items, labelled as such. One is the P2 result, not yet through the knowledge admin. The other is the R-H2b attribution, which waits on the pool diagnostic (oh1r3_miss.md line 64).
  - The theory admin's own note says the likely fix "is a truncation choice to state, not new theory".
  - State the order: if the pool diagnostic clears the miss, branch (ii) needs only item 3, so do item 3 first and items 1–2 after. Item 1 alone does not change the decision.

## ROW
- **R-H0a–c as proposer, and the Needed? block: PASS.**
  - R-H0a is PARTLY_ANSWERED: Theorems 11–12 give χ and ς² exactly, but not an estimator from one reading. The theory admin confirms.
  - R-H0b cites F5 (one seed, untuned rate) and the OH1-r3 jsons.
  - R-H0c cites OH5 and OH3 and says neither is settled.
- **R-H5: PASS.** The Lookups section is present. No duplicate: theory/inbox has no gain-estimator derivation (only A1-T-asym and the A2/A3/A5 accounts), and active/ has none. OH5 is on hold for a measured-gain arm, not a derivation.
- **R-H6: PASS.** It cites BEST_STEP Theorems 9–13, DESIGN M1–M3a and the open item §0.3 (quoted). The 0.05 precision is a precision target, not a design constant.
- **R-H8: PASS.** The predictions are numbers (bias 0.3–0.5 at 75%; T ≳ 1/(1−χ)² at 70%; pooled ratio exact under equal SNR at 65%). Cost: no GPU, one session.
- **R-H10: PASS.** A seconds-long CPU simulation on the login node, no allocation, optional.
- **R-H13: N/A** (no GPU run).
- **R-H14: PASS.** No move; OH3 and OH5 stay on hold.
- **R-S3: PASS.** One agent, one derivation.
- Fix 2 (non-blocking): the derivation goes to `theory/inbox/` (named) and is used only after the theory admin's audit. Say that OH1-r3 step 2 waits for that audit, or names its estimator as a stated truncation in the meantime.
- Fix 3 (non-blocking): Lookups should name the pool diagnostic's run (label and log) as the measured input that this derivation's item 3 will be checked against.
ROW: PASS
CONSOLIDATED: PENDING (closed note in; knowledge and theory notes not yet in)

# Round 2: P3 rev 2 (active_admin:a3, calibrated 13/13; not the proposer), 2026-11-29
CONTRACT: held/active_admin/proposals/P3_theory_memory_estimator.md (not yet committed; md5 22c7367cecfa580a7571443aa9f86aa3)
DECISION: which gain and second-moment averaging the memory direction's design uses. That covers OH1-r3's step 2 and any memory design after it. The options:
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P3_theory_memory_estimator.md | OH1-r3 step 2 does not wait for the derivation's audit. It names its estimator as a stated truncation
Hard rules first. This is a derivation with no GPU and no allocation. The optional CPU simulation takes seconds on login05, the node this session already uses, so R-H10 passes and R-H13 does not apply (no GPU run).
R-H00 PASS on the derivation itself. The decision is the memory design's gain and averaging, options (i)–(iii). The precision is stated on the quantity that sets the step, the effective weight w = E[χ̂ν²]/E[ν²], with bias below 0.05 at χ ≈ 0. Effort is medium, one session plus the theory audit. The stop condition covers items 1–3, with a fallback if item 2 cannot be derived. Theory backing (R-H6) is BEST_STEP Theorems 11–12, M3/M3a and DESIGN §0 item 3. R-H8: predictions are numeric (the theory admin's simulation table, the proposer's ranges). R-H5: Lookups present; OH5 and OH3 are cited and not moved (R-H14). The Needed? block is present.
ROW FAIL on one line, the quoted "Order of work" sentence. The charter appendix (2026-11-29, "OH1-r3 held for P3") records the owner's choice: "OH1 waits for P3's derived memory gain estimator." P3 rev 2 says OH1-r3 step 2 "does not wait for the derivation's audit" and may run with gain=pool as a stated truncation. That contradicts an owner decision, and an admin note cannot override it. My predecessor's non-blocking fix 7 introduced the sentence; that fix was itself the error. Required fix: strike it, or replace it with "OH1-r3 step 2 waits for the audited derivation (owner, option 2); running it earlier with gain=pool needs the owner's yes". It goes to the owner through the main agent if the proposer wants it kept. Nothing else changes.
Code audit needed: NO for P3 itself (no GPU). If the CPU simulation's numbers enter the theory/inbox submission, the theory admin checks them as part of the derivation.
R-H00: PASS
SIGN gate=P3 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=22c7367cecfa580a7571443aa9f86aa3 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: FAIL
SIGN gate=P3 role=active rule=ROW verdict=FAIL by=active_admin:a3 contract_md5=22c7367cecfa580a7571443aa9f86aa3 items=R-H00,R-H6,R-H14
CONSOLIDATED: BLOCKED (active: one-line fix, the OH1-r3 step-2 sentence contradicts the owner's option 2; the closed, knowledge and theory notes on rev 2 are not yet in)

# Delta audit: P3 rev 2.1 (active_admin:a3), 2026-11-29
CONTRACT: held/active_admin/proposals/P3_theory_memory_estimator.md (not yet committed; md5 7eb042e1ceb511b695578ca076c244df)
DECISION: which gain and second-moment averaging the memory direction's design uses. That is the memory direction's next design (OH1 v4 and later); OH1 stays on hold until this derivation is audited (owner, 2026-11-29, option 2). The options:
AUTHOR: active_admin (instance 1, proposer); rev 2.1 edited by the main agent
QUOTE: held/active_admin/proposals/P3_theory_memory_estimator.md | OH1 stays on hold until this derivation is audited (owner, 2026-11-29, option 2)
My round-2 finding is fixed. Line 7 now names OH1 v4 and later and keeps OH1 on hold until the derivation is audited (owner, option 2). A grep finds no remaining "does not wait" or step-2 line, and CHANGES rev 2.1 says nothing else changed. That item now PASSes.
A new finding I missed in round 2, which I record against myself. The Needed? block's R-H0a answer (my row: R-H0a–c as proposer and the Needed? block) does not cite theory/ESTIMATORS.md, merged at 4a440d6, before rev 2 was written. ESTIMATORS gives E3, "The clipped single-reading gain [exact under the stated model]", and E4, "Ratios of sums [truncation: pooling over T steps or over the directions of a tensor]". These cover stop item 1 at χ = 0 for the readings and item 3's pool identity with its equal-SNR truncation. So the block says "not given" for parts the merged theory gives. A wrong answer in the block is a FAIL for every admin that finds it (R-H0). This agrees with theory_admin:t5's required fix 1 (P3_theory.md). Required fix: cite E3–E4, remove from the stop condition what they give, and keep item 1 at χ > 0 (variances, pi1's time averaging), item 2 (E4's open estimator) and item 3's residual. Item 2 then goes first.
Consolidation. The coordinator's premise is wrong. On rev 2 the latest theory note is ROW FAIL (t5, R-H0/R-H0a/R-H00/R-H1/R-H8). The latest closed note is ROW FAIL (c3: R-H14, now fixed by rev 2.1; R-H5 Lookups miss the merged theory, and the 0.11 figure is unsourced, its source gives 0.15; R-H3, M3's truncations are not stated; R-H11, the one-seed diagnostics are used as explanation without a preliminary label). Only knowledge is ROW PASS. Rev 2.1 fixes only the step-2 line, so P3 cannot start. One revision should batch theory fix 1, closed R-H5/R-H3/R-H11 and this item, then go to a delta round.
R-H00: PASS
SIGN gate=P3 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=7eb042e1ceb511b695578ca076c244df runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: FAIL
SIGN gate=P3 role=active rule=ROW verdict=FAIL by=active_admin:a3 contract_md5=7eb042e1ceb511b695578ca076c244df items=R-H0a,R-H0,R-H5
CONSOLIDATED: BLOCKED (theory ROW FAIL t5 fix 1; closed ROW FAIL c3 R-H5, R-H3, R-H11, with R-H14 fixed by rev 2.1; active ROW FAIL, the Needed? block omits ESTIMATORS E3-E4; knowledge PASS; batch these into one revision)

# Delta audit: P3 rev 2.2 (active_admin:a3), 2026-11-29
CONTRACT: held/active_admin/proposals/P3_theory_memory_estimator.md (not yet committed; md5 d1e934449fb4b72b3765844ca0150507)
DECISION: which gain and second-moment averaging the memory direction's design uses. That is the memory direction's next design (OH1 v4 and later); OH1 stays on hold until this derivation is audited (owner, 2026-11-29, option 2). The options:
AUTHOR: active_admin (instance 1, proposer); rev 2.1–2.2 edited by the main agent
QUOTE: held/active_admin/proposals/P3_theory_memory_estimator.md | So the task is a derivation of only these.
My rev-2.1 item is fixed. The Needed? block now cites theory/ESTIMATORS.md E1, E3 and E4 and ACCOUNTS (4) (line 40), with E3's χ = 0 values (two halves 0.363 / 0.637; within-batch 0.151 / 0.484), E4's pool identity and its equal-SNR truncation, and E1. "Not given" (line 41) lists only E3's [open] χ > 0 part, E4's [open] estimator and item 3's residual. The stop condition (lines 25–30) keeps only those, plus the exact unclipped reference w = χ that item 1 must reproduce. The Tried-before line (85) cites the same analyses. R-H0a/R-H0 PASS. The rest of my row is unchanged from round 2 (R-H00, R-H6, R-H8, R-H10, R-H14 PASS; no GPU; no code audit).
Not in my items, flagged for the owners of these items. (1) Theory: its fix 1 asked for "Order of work then: item 2 first". Line 19 still says item 3 first, then items 1–2, while item 3 is now only the residual beyond E4. (2) Closed R-H11: CHANGES rev 2.2 does not list it. Line 17 still draws an explanation from the one-seed diagnostics ("the per-direction estimator carries about 0.12 of the 0.16 miss, and xsep is cleared") without a preliminary label on that sentence.
R-H00: PASS
SIGN gate=P3 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=d1e934449fb4b72b3765844ca0150507 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P3 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=d1e934449fb4b72b3765844ca0150507 items=R-H0a,R-H0,R-H5,R-H6,R-H8,R-H10,R-H14
CONSOLIDATED: PENDING (active PASS and knowledge PASS on rev 2.2; the theory and closed delta notes on rev 2.2 have not landed, the latest are FAIL on rev 2 and 2.1; watch line 19's order of work (theory) and line 17's R-H11 label (closed))

# Consolidation: P3 rev 2.2 (active_admin:a3), 2026-11-29
All four notes are signed on contract md5 d1e934449fb4b72b3765844ca0150507 (checked against the file; committed in 094d198). Closed (c3): R-H0c NOT_DONE_BEFORE, ROW PASS; R-H11 was passed at rev 2.1, per its note, line 65. Theory (t5): R-H0a PARTLY_ANSWERED, ROW PASS; fix 1 checked against ESTIMATORS.md. Knowledge: R-H0b PARTLY_MEASURED, ROW PASS; rev 2.1–2.2 change no knowledge item (Needed? citations, stop-condition scope, M3 truncation labels, a sourced 0.15). Active (a3): R-H00 PASS, ROW PASS. No conflict between admins remains. The two items I flagged as leftovers were ruled on by their owners: line 19's order of work is non-blocking (theory), and R-H11 is PASS (closed). I accept both: neither is in my row, and a derivation with no runs is not changed by the order of its items. Recommendation, not a condition: the derivation agent takes item 2 first. P3 has no GPU and no code audit, and the theory admin audits the derivation in theory/inbox before anything rests on it. OH1 stays on hold until then.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P3 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a3 contract_md5=d1e934449fb4b72b3765844ca0150507 items=R-H00
CONSOLIDATED: ALL_FOUR_PASS
