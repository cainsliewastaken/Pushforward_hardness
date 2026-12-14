# Tb.u4: closed audit (dispatcher fork of the closed expert, job 20261214-033420_Tb.u4_audit_bce0, HEAD fadde5f)
CONTRACT: bs_optimizer/theory/inbox/Tb.u4.md, contract_md5 0a8661965967742404967b49acc88956 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the end-loss dependence is not explained from one step; it stays requested.

DECISION: whether a separate task on the rate dependence over training is opened now, or R8's end-loss part and R11 stay requested with stated revive triggers

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md and closed/SUMMARY.md read whole: no closed, held or retired item asks whether the aux-rate dependence over training needs its own task. A5 (F17) is SOAP's tail and another question; OH6 (derivative of the gap for SOAP's settings) tunes rates, not this.
- Prior answers on the same requests: R8 assigned to T-b/Tb (routing-proposals L19); R11 "covered in part by Tb, the rest not needed now" with a revive trigger (R10-R11 answer L12-L15); closed/FOLLOWUP_2026-12-01.md row 14 kept it closed as tracked (P6_theory.md L627-L628). The note repeats the R11 half and says so. What is new: R8's end-loss part gets revive triggers, and DF70 now exists. T1-T3 are consistent with the R11 trigger.
- No run is asked, so nothing is redone. Not flawed by design: the theory states nothing about more than one step, and the note asks no measurement of what it does give.

## Row
- R-H9 PASS: nothing moves to closed/; R8's end-loss part and R11 stay "requested (not closed, not answered)"; knowledge/SUMMARY.md L76-L77 keep their REQUESTED bullets, so neither is left without a follow-up.
- R-H14 PASS: no directory move, no new attempt.
- R-H5 PASS with N3: Lookups present.
- R-H1 PASS: s -> L(theta + d_mu + s d_a) is kept apart from Tb's s_line(d_a) from theta; the differences of item 3 recompute from DF70 up to the last digit.
- R-H3 PASS: order 1 and the dropped R are stated in item 2.
- R-H4 N/A: no comparison between optimizers, no baseline; Muon is a reference point, no ranking.
- R-H11 PASS with N1: DF70 is labelled 1 seed, preliminary; F17's seed count is wrong and the deferral does not rest on it.

## Not blocking (wording and follow-up detail)
- N1, L35: F17 has two admissible seeds (5, 7; seed 6 is not admissible) and its reading is labelled "Interpretation (open)". "A run at the tuned pair's states therefore cannot decide it" stands on BEST_STEP §8 and on item 3's last sentence without F17.
- N2, L39-L41: T3 covers only the lr_M x aux interaction (R11). Add R8's own difference (the aux rate moving the end loss far more than lr_M) seen on another problem.
- N3, L48: Lookups omit the open WHY-OPEN pair P6_aux_ce / P6_aux_mse (P6_theory.md L619-L628), whose TEST is the reading of Tb's s_line(d_a); on CE it reads 0.3625 at state 150, outside [0.5, 2], so its route goes to Tb's decision, still open until k = 300. Name it, and FOLLOWUP row 14.
- N4, L3: the committed records/facts/tb_ce.json has three differences; "difference 5" is in the quarantined version only. Say so where it is cited.
- N5, L44: s*_{a|mu} has no carrier (Tb.u1's contract does not ask it); Tb.u6's T4 reads it, so an OWED line would keep it from being lost.
- Closed role's upkeep once signed: one closed/INDEX.md line for this deferral (with Tb.u6's, the same question R8) with triggers T1-T3.

QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | R8's end-loss part and R11's rest stay **requested** (not closed, not answered).
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1612_active-admin-am2_R10-R11-answer.md | Verdict: COVERED IN PART by Tb (rev 2.2, signed ALL_FOUR_PASS); rest NOT NEEDED NOW.

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS

# Tb.u4: closed audit of md5 c8b20425 (dispatcher fork of the closed expert, job 20261214-034330_Tb.u4_audit_bd5a, HEAD c4e8592)
CONTRACT: bs_optimizer/theory/inbox/Tb.u4.md, contract_md5 c8b204254e55876a7807a771cd8542af (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the end-loss dependence is not explained from one step; it stays requested.

DECISION: whether a separate task on the rate dependence over training is opened now, or R8's end-loss part and R11 stay requested with stated revive triggers

## What changed since md5 0a866196 (git diff 1d19bb4 40a5582)
- Item 4 and Lookups only: F17 is dropped, and "cannot decide" now rests on BEST_STEP §8 and on item 3's last sentence (another aux rate gives other states from step 1). That closes N1 of the section above. The question, triggers, decision and asked runs (none) are unchanged.

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- The section above stands: no closed, held or retired item asks whether the aux-rate dependence over training needs its own task, and no run is asked, so nothing is redone.

## Row
- R-H0p PASS (whole contract): the one-step line, its order-1 form and the 600-step dependence are kept apart; nothing about R, the best step or training is claimed; Muon is a reference, no ranking.
- R-H9 PASS: nothing moves to closed/; R8's end-loss part and R11's rest stay "requested (not closed, not answered)".
- R-H14 PASS: no directory move, no new attempt.
- R-H5 PASS: Lookups present.
- R-H1 PASS, R-H3 PASS: the parts the earlier section checked are unchanged.
- R-H4 N/A: no comparison between optimizers, no baseline.
- R-H11 PASS: DF70 is labelled 1 seed, preliminary; F17 is no longer relied on.

## T1 checked against tb_mse (ended 2026-12-14 03:43:39, after this revision was committed)
- $SCRATCH/hn_logs/node/tb_mse.log: "OUTCOME mse (c)", exit=0 in done.txt. T1 has not fired: MSE is (c), and CE is (c), provisional, with tb_ce_k300 not in done.txt.

## Not blocking
- W1, Active line: "MSE full-size states have not run" is out of date; tb_mse has run (above). T1's text should say MSE read (c).
- N2-N5 of the section above still apply (L39-L41 lacks R8's own trigger, which Tb.u6 carries as T4; the P6_aux WHY-OPEN pair is not named; "difference 5" is in the quarantined record; s*_{a|mu} has no carrier).
- Closed role's upkeep once signed: one closed/INDEX.md line for this deferral and Tb.u6's (the same R8 end-loss part), triggers T1-T4.

QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | R8's end-loss part and R11's rest stay **requested** (not closed, not answered).
QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | A run at those states therefore cannot decide it, and none is proposed.

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
