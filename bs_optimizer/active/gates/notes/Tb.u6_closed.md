# Tb.u6: closed audit (dispatcher fork of the closed expert, job 20261214-033641_Tb.u6_audit_ddda)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 1f7fc922292bb2e08dc0ddbe89295029 (md5sum checked, 48 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: no end-loss value or cause is read from theory or from one step (L25-L27, L34, L40).

DECISION: whether a new test of the difference between the tuned aux rate and the one-step line optimum is opened now, or it stays with R8's end-loss part and the open P6_aux WHY held by Tb

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md: no closed, held or retired item asks why a rate that is best over training differs from the one-step line optimum on Muon. The nearest, A5 (F17: one-step line optima in SOAP's tail did worse over training; A5:q1 kept closed), is another optimizer and another question; the note cites it and does not transfer it. A3 and A2:q2 ask other things.
- The record's difference 3 (records/facts/tb_ce.json: cover partial, "No task tests why ...", opened Tb.u6) is answered by a deferral: no run, nothing repeated. The question stays held by the requested R8 bullet (knowledge/SUMMARY.md L76) and MF3's COVER-CHECKED line (why the best aux rate sits where it does: requested), so it is not left without a follow-up.
- tbu1 has no run in node/done.txt, so T4 cannot be read yet and no existing number is skipped.

## Row
- R-H0p PASS: two different objects are separated (L25-L27); s_line is read as a line quantity, not as a statement about training; no bar, no ranking.
- R-H9 PASS: nothing moves to closed/; the difference is "recorded, not explained" (L40). Closed role's upkeep once signed: a closed/INDEX.md line for the deferral with triggers T1-T4 and this record.
- R-H14 PASS: no directory move; no new attempt at R8 (L48).
- R-H5 PASS: Lookups present (L47-L48); Tb, Tb.u1, Tb.u4 and F17 named.
- R-H1 PASS: s -> L(theta + d_mu + s d_a) against Tb's s_line(d_a) from theta is the right distinction (Tb.u4.md L30); dec(d) - dec(d_mu) recomputes from DF70 (-2.817e-2 at 150, -5.366e-4 at 500 up to rounding); 0.36 and 0.72 are DF70's 0.3625 and 0.7202.
- R-H3 PASS: the unimodality assumption of item 1 and order 1 of T4 are stated.
- R-H4 N/A: no comparison between optimizers is made.
- R-H11 PASS with finding 1: DF70 readings labelled 1 seed, MF3 3 seeds; F17's seed count is wrong and does not enter the decision.

## Findings (none blocks; wording)
1. L37: "F17 ... 3 seeds, oracle, preliminary". F17 has 2 admissible seeds (5, 7); seed 6 is not admissible (knowledge/facts/F17.md L4; closed/INDEX.md A5:q1). Should read "2 seeds".
2. L42: T4 needs s*_{a|mu}, which Tb.u1 does not print; only the draft Tb.u4 asks its scorer to compute it. Name who computes it (the Tb.u1 scorer, from a_a, c_mu_a, c_aa) or say that the arithmetic is done when tbu1_ce is scored.
3. Title and L11: "one-step best" names what was measured as s_line, a stand-in; say "one-step line optimum".

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | The difference stays **recorded, not explained**, inside R8's end-loss part (requested). It is taken up again when any of these holds:
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**
QUOTE: bs_optimizer/knowledge/SUMMARY.md | Why Muon's end loss depends far more on its auxiliary Adam rate than on lr_M: no task explains it; P6 only measured it [MF3]. REQUESTED:

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS

# Tb.u6: closed audit of the revision that adds run tbu6_ce (dispatcher fork of the closed expert, job 20261214-034511_Tb.u6_audit_dec3, HEAD 36bdefd)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 06e2f92b56e8cc94e4c580fbdb41369a (md5sum checked, 75 lines). Not the author. Full re-read: the revision changes the question (a run is added). No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the run reads one step at two states; no end-loss value or cause is read from it (L17, L56, L59).

DECISION: whether a new test of the gap between the tuned aux rate and the one-step best is opened now, or it stays with R8's end-loss part and the open P6_aux WHY held by Tb
Decision of this revision (L14): whether the one-batch sign of the aux part at s = 1 (DF70) is the step rule's sign at that state or only that batch's.

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md read whole by the expert this fork holds: no closed, held or retired item reads Muon's step, or a group of it, over a population of batches. A5 (F17, SOAP's tail) is another optimizer and question; cited, not transferred (L59).
- Elsewhere: D4/D6 64-batch readings (DF63, DF9) are at published-SOAP states; D1 rev 2.7 (not run) reads Muon's step from the one batch k+1; DF28, DF65, DF70 and Tb.u1 are one batch per state. No tbu6 line in node/done.txt, no bench file yet. So the run repeats nothing.

## Row
- R-H0p PASS: the step rule's mean over fresh batches at a fixed state and optimizer state is kept apart from the one batch and from the 600-step rate (L26-L32); no claim on R, the best step or training; predictions labelled fact-based; Muon is a reference, no ranking.
- R-H9 PASS: nothing moves to closed/; the end-loss difference is recorded with triggers written out (L61-L66), not closed. Upkeep once signed: a closed/INDEX.md line for the deferral with T1-T4.
- R-H14 PASS: no directory move. The third reading of R8 adds a test none of the others runs (L75).
- R-H5 PASS with finding 2: Lookups present (L74-L75), the replay tensors reused.
- R-H1 PASS with finding 1: z_bs = loss(theta + d^b) - loss(theta + d_mu^b) equals dec(d_mu) - dec(d); DF70's point values give 2.816835e-2 (150) and 5.364862e-4 (500).
- R-H3 PASS: the unimodality assumption of item 1 is stated (L30).
- R-H4 N/A: no comparison between optimizers.
- R-H11 PASS: 1 seed, 2 states, preliminary (L56); MF3 3 seeds; F17 now "2 admissible seeds" (L59), my earlier finding fixed, as is the need for Tb.u1 to print s*_{a|mu} (T4 rewritten).

## Findings (none blocks: none changes the run or what state 150 decides)
1. L53: Up says "Tb.u1's one-batch reading is of a typical sign". The run reads the aux part at s = 1 with the Muon part taken; Tb.u1 reads line scales from theta. Say that it is the sign of item 1 that is typical, not Tb.u1's scales.
2. L75: MF3's saved states at k = 150 and 500 already hold weights and Muon/Adam optimizer state (knowledge/ASSETS.md, lrgrid_ce states row). Name them in Lookups and say why the run replays instead (the bit-for-bit check against Tb's tensors, under the replay's flags).
3. L54: the Down branch leaves a follow-up (the line s -> E_b L read on fresh batches) with no carrier. An OWED line naming the scorer of tbu6_ce would keep it.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | No outcome opens a test of the end loss: no statement of the theory reaches it
QUOTE: bs_optimizer/knowledge/facts/DF70.md | states 150 and 500, 1 seed, preliminary; one step per state

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS

# Tb.u6: closed audit of the revision for the optimizer-state restore (dispatcher fork of the closed expert, job 20261214-035545_Tb.u6_audit_2fb1, HEAD c3f91c2)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 369c2e2e74316696e7f53b7ee01cf914 (md5sum checked, 76 lines). Not the author. Read whole, with the diff against 06e2f92b (7a4312c..001b726). No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the run reads one step at two states; no end-loss value or cause is read from it (L17, L56, L59).

DECISION: whether tbu6_ce is run as written, or its optimizer-state restore and code checks are fixed first
Decision of this contract (L14): whether the one-batch sign of the aux part at s = 1 (DF70) is the step rule's sign at that state or only that batch's.

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md: no closed, held or retired item reads Muon's step, or a group of it, over a population of batches. A5 (F17, SOAP's tail) is another optimizer and question; cited, not transferred (L59).
- The revision changes how the state is restored (a fresh deep copy before every call, a repeated pool-batch check), adds trigger T5 and narrows the Up reading. The question, the states, the arms and the predictions are unchanged, so the earlier finding of no repeat stands.
- Since that revision: theory/inbox/Tb.u7.md (MSE, SOAP's short steps against Muon's whole step, no run) asks another question. active/inbox/2026-12-14_E6S.md draws fresh batches at published-SOAP states for r and the s' term, not Muon's aux part. No tbu6 line in $SCRATCH/hn_logs/node/done.txt and no bench/tb_u6.py yet. So tbu6_ce repeats nothing.

## Row
- R-H0p PASS: the step rule's mean over fresh batches at a fixed state and optimizer state is kept apart from the one batch and from the 600-step rate (L26-L32); no claim on R, the best step or training; predictions labelled fact-based; Muon is a reference, no ranking.
- R-H9 PASS: nothing moves to closed/; the end-loss difference is recorded with triggers T1-T5 written out (L61-L67), not closed. Upkeep once signed: a closed/INDEX.md line for the deferral with T1-T5.
- R-H14 PASS: no directory move. The third reading of R8 adds a test the others do not run (L76).
- R-H5 PASS with finding 1: Lookups present (L75-L76), the replay tensors reused.
- R-H1 PASS: z_bs = loss(theta + d^b) - loss(theta + d_mu^b) equals dec(d_mu) - dec(d), DF70's 2.816835e-2 (150) and 5.364861e-4 (500). The restore of L41 loads a fresh copy before every call and the pool-batch call is repeated after the 64th, so the batches are read at one state.
- R-H3 PASS: the unimodality assumption of item 1 is stated (L30).
- R-H4 N/A: no comparison between optimizers.
- R-H11 PASS: 1 seed, 2 states, preliminary (L56); MF3 3 seeds; F17 "2 admissible seeds" (L59).

## Findings (none blocks: none changes the run or what state 150 decides)
Of the 06e2f92b findings, the first is answered (L53: a typical batch's sign only if the share of positive batches is above 0.5). Two stand:
1. L76: MF3's saved states at k = 150 and 500 hold weights and Muon/Adam optimizer state (knowledge/ASSETS.md, lrgrid_ce states row). Name them in Lookups and say why the run replays instead (the bit check against Tb's tensors under the replay's flags).
2. L54: the Down branch leaves a follow-up (the line s -> E_b L on fresh batches, read before Tb.u1's outcome is used in a design) with no carrier; T5 covers Indeterminate only. An OWED line naming the scorer of tbu6_ce would keep it.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | state 150 reads Indeterminate here and a design contract, or Tb.u1's outcome as used by one, relies on item 1's sign
QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | No outcome opens a test of the end loss: no statement of the theory reaches it
QUOTE: bs_optimizer/knowledge/facts/DF70.md | states 150 and 500, 1 seed, preliminary; one step per state

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
