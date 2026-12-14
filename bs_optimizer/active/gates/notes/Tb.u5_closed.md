# Tb.u5: closed audit (dispatcher fork of the closed expert, job 20261214-033641_Tb.u5_audit_3803, HEAD 7e474bf; repo at 7fa17c2 when written)
CONTRACT: bs_optimizer/theory/inbox/Tb.u5.md
contract_md5 3351ba2ca8e104c58712f6e5b2da5812 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; only line optima read at one state are used.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; why the tuned rate sits where it does is left unexplained.

DECISION: whether the SOAP/Muon sign difference calls for a measurement or a design change on a design's scale, or none

## First item, R-H0c: the comparison has not been done before; its SOAP half has (PASS with N1, N2)
closed/INDEX.md read for the rows bearing on it (A3, A2:q1, A2:q2, A5:q1, OH6, C8), closed/SUMMARY.md by the expert this fork holds.
- A5 (task done; F16, F17). Its contract v2 already states the identity of item 1 for SOAP (`active/inbox/2026-11-29_1800_worker_A5-contract-v2.md` L30-L32, marked exact) and reads that the line-optimal rate falls slowly while the linear decay crosses below it near step 500 (L47; rate 0.02, seed 5, preliminary). Item 2 and "mainly the schedule" repeat that answer on the tuned rate and 3 seeds (F16's rows).
- What is new: the tuned-rate 3-seed table, and the comparison with Muon (DF70), which no closed or held item makes. No run is asked, so nothing is redone.
- A3 is closed on the owner's decision (Adam); R16 stays separate, and the contract does not claim to answer it. A5:q1 closes no direction about tail steps or the schedule.
- Tb.u3 (`theory/inbox/Tb.u3.md`) asks the same question from the same files. It is not closed; its active and knowledge audits block it as the duplicate. `records/facts/tb_ce.json` opens the question as Tb.u5, so Tb.u5 is the one that stays.
- Not flawed by design: the theory fixes no schedule (`theory/THEORY.md` §9), and the split is an identity on saved readings.

## Row
- R-H9 PASS: "Closed as decided" ends a why-task with the answer "none"; no direction moves to closed/ and no optimizer or schedule line is closed. The two unexplained remainders are written in the contract with the reason no task follows (N3).
- R-H14 PASS: no directory move, no new attempt at an item already there.
- R-H5 PASS with N1, N2: Lookups present; A3 and A5 named.
- R-H1 PASS: eta-dagger is the line optimum's rate along the published step, used as a stand-in and never called best; `bench/bso.py` L436 and THEORY's design scale (eta=jvp, decay factor 1 in the runs read) agree with "a design takes its scale per step", so trigger T1 has not already fired on a design contract I checked (OH1 v4 rev 3.1).
- R-H3 PASS: line optima are one step at one state; R membership unchecked (SOAP) and the 0.999 x rho-hat limit (Muon) are stated.
- R-H4 PASS: published SOAP and published Muon at their tuned rates; reference points, no ranking.
- R-H11 PASS with N4: SOAP 3 seeds preliminary, Muon 1 seed preliminary, CE only.

## Not blocking (wording and follow-up detail)
- N1, L20 and L55: A5, not A3, is the nearest prior work. Say that A5's contract v2 (L30-L47) holds the identity and the SOAP reading at rate 0.02, and that what is new is the tuned-rate 3-seed table and the Muon comparison. "not_tried" is right for the comparison only.
- N2, L55: "first contract for this difference" is not so: Tb.u3 (commit 8a08834) precedes it. Name it as the duplicate to close, and carry over what only it holds (median s_A by window; matched-step SOAP/Muon ratios).
- N3, L40-L47: T1 and T2 do not reopen the level difference (Muon's eta-dagger/eta0 lower than SOAP's). Name it as recorded and unexplained where it is carried: Tb.u6 and R8's end-loss part for Muon's aux rate, R15 for SOAP's tail.
- N4, L41: F17 rests on 2 admissible seeds (5, 7), rate 0.025, preliminary, interpretation open. No decision rests on it.
- Closed role's upkeep once signed: a closed/INDEX.md line for this answer (scope: this difference only; triggers T1, T2; level difference unexplained), and one for Tb.u3 as a duplicate.

QUOTE: bs_optimizer/theory/inbox/Tb.u5.md | R-H0c closed: not_tried. A3, the nearest closed row (Adam, CE against MSE, `closed/INDEX.md` L24), was closed without its line-optimum test.
QUOTE: bs_optimizer/active/inbox/2026-11-29_1800_worker_A5-contract-v2.md | the linear decay crosses below it near step 500
QUOTE: bs_optimizer/records/facts/tb_ce.json | "opened": "Tb.u5"

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
