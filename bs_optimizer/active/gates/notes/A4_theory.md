# A4 rev 2: theory audit (job 20261214-004738_A4_audit_e309, HEAD 4ce72f0)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 1741eae23919e9d0f2b29857b08f5316
DECISION: whether a design carries SOAP-basis states across a refresh by permutation or by M∘M rotation, and whether one handling choice is a candidate cause of SOAP's MSE stalls.
QUOTE: $SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py | if state["step"] > 0 and state["step"] % state["precondition_frequency"] == 0:

VERDICT: BLOCK (findings 1–3 are musts; 4–5 are not).

## R-H1b, theory to code (soap.py md5 d90c23e2…, bso.py md5 9b09d4b0…, both re-checked)
- The switch table a–f agrees with the code: first call (soap L139–153); schedule (soap L300–303, bso L261–262); method (L416–417, bso L184–185); v at refresh (soap L412–415, bso L265–267); v's start (bso L343–347); eps (soap L178–182, bso L347–348).
- ARM0 (basis true, sqrtv, const, b1 .9, b2 = sb = .95, eps 1e-8, pf 10) leaves no further difference beyond the two named non-switches.
- bso's carry is THEORY §10.7's: M_L = Q_new^T Q_old, M_R = Q_old^T Q_new, s ← (M_L∘M_L) s (M_R∘M_R).
- oh1.py permutes lam, s2, n2 (and the shadows) with SOAP's sort order (L322–335), as the contract says. Its ppool readings are per-tensor sums.

## R-H0p / R-H0a
- No statement in BEST_STEP or theory/ gives either handling's one-step effect; v is not a theory object. A measurement is right. No reference is used as a bar, no cap choice.
- One misstatement of the theory: finding 2.

## Findings
1. MUST, L41 and L55: the per-step readout is timed one call early for d (and c). Published SOAP refreshes at the END of call 11, after p.add_ (soap L192, L302–303; step = k − 1). v permuted or rotated is first used at call 12. At call 11 the d and c shadows equal published by construction; at calls 21, 31, … they read the previous refresh after 10 further updates of v (weight of the pre-refresh v about 0.95^10 = 0.6), never the refresh step itself. Fix: read calls 12, 22, …, 152 (keep 2, 3, 5); under b's variant schedule the first affected calls are 11, 21, …, so read both.
2. MUST, L57: "A non-finite run is labelled left R or unclassified" contradicts THEORY §6.1 item 5 and class (ii): on this network a finite real step cannot give a non-finite loss; it is arithmetic or code (L603). Fix: non-finite = class (ii), found and fixed before that arm's result is used; only a finite rise is "left R or unclassified".
3. MUST, L42 with L56: the stall question hangs on a gate that needs G of one sign at all three seeds. Published SOAP does not stall at every seed of the MSE cells (F1c, F14: at 0.025 seeds 5 and 7 end 23.2 and 27.1, seed 6 8.70; at 0.02 seed 6 8.98). The variant at seeds 6, 7 is unmeasured; a mixed sign at seed 6 is likely and would remove both MSE cells' switch runs, so decision 2 (C-R1 ii) would get no reading. Fix: in MSE, run and read the switches per (cell, seed) at the stalled pairs whatever the other seed does, as end(pub + x) − end(pub) and its share of that seed's G where |G| is resolved.
4. Not a must, L55: (a) no outcome is stated for calls or cells that resolve with opposite signs; say "mixed, unresolved". (b) The contrast tests v (a second moment in SOAP's step). The design states in oh1.py are λ and, in shadows, s2, n2: carrying the reading over to them is an assumption; label it. (c) "the design keeps §10.7's rotation": oh1.py permutes; say which code.
5. Not a must, L41–42: define the refresh schedule of the arms in calls, not from state["step"]. With switch a on published, step = k, which would otherwise move published's refresh to the end of call 10 and confound a with b.

## Prediction (R-H8)
Theory gives no sign or size for any switch's effect on a step or on the end loss (BEST_STEP §8). Derived from code or facts:
- all-off check: the harness with switches off is the published class, and F1c's runs reproduce at 4 decimals (F1c). Holds (90%).
- d shadow at calls ≤ 11: identical to published by the code order above. Exact.
- CE residual: all-on and run_bso are the same algorithm up to float-level differences. Facts and code reading, not theory (70%). No MSE residual prediction: MSE ends are seed- and rate-sensitive (F1c, F14) and the sensitivity to float-level differences is not measured.
- switch f (eps 1e-8): it changes a step only where sqrt(v̂) is near 1e-8, such as exact null directions, which do not move the loss at order 1. CE end share small (70%). Facts none.
- switches a, b, c, d, e: no prediction. No fact measures a single switch.
Keys the script must print:

PREDICT: a4_ends | all-off max rel diff | 0 1e-4 | A4_theory P1 (code + F1c)
PREDICT: a4_ends | ce0.04 max residual over G | 0 0.1 | A4_theory P2 (facts + code)
PREDICT: a4_step | d max reldiff calls 2-11 | 0 1e-6 | A4_theory P3 (code order, exact)
PREDICT: a4_switch | ce0.04 f max abs share | 0 0.25 | A4_theory P4 (reasoning, no fact)

## Scope
One seed set, one synthetic problem; end shares are fact-based, never theory results. Per-step ΔL_F (THEORY §8(a)) is a paired one-step reading at published SOAP's states.

# A4 rev 3, theory delta audit (job 20261214-005406_A4_audit_cc7f, HEAD 9dcdfb5)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 99d6c46e1b8527c0c71816295ccb5bc9
DECISION: whether a design carries SOAP-basis states across a refresh by permutation or by M∘M rotation, and whether one handling choice is a candidate cause of SOAP's MSE stalls.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | A non-finite loss is THEORY §6.1 class (ii), arithmetic or code

VERDICT: PASS. No must finding. This section replaces the rev 2 verdict above.

## The rev 2 findings in rev 3
1. Readout timing. Fixed. Calls 12, 22, …, 152 carry the first step after each published refresh (soap.py L302 refreshes where step % 10 == 0 and step > 0, which is the end of call 11, after the weight update), and 11, 21, … carry the variant's schedule. The lead D1 rule reads 12 to 152.
2. Non-finite loss. Fixed: class (ii), found and fixed before the arm's result is used; a finite rise is "left R or unclassified" (THEORY §6.1).
3. Stall question. Fixed: read per (seed, rate), outside the gap-sign gate. The three excesses check against F1c and F14: 25.5671 − 8.7015 = 16.8656, 27.1079 − 12.0001 = 15.1078, 65.3068 − 11.1451 = 54.1617.
4. Mixed signs, the carry-over assumption to a design's states, and which code permutes and which rotates are stated. Fixed.
5. Refresh schedules are defined by call number. Fixed.

## Non-must finding
N1 (stall reading, contract L57). A candidate is called from one end loss against one end loss. F14 reads the stall as a seed- and rate-dependent plateau escape, and F1c shows single MSE runs moving by factors of 1.6 to 5.9 with the rate, so any change to the trajectory may remove a stall. With six switches and three stalling runs, r_x ≥ 0.5 can arise by chance and no arm measures how often. A null arm costs three runs of about 13 s (published plus a float-level perturbation at the three stalling runs); without it the candidate label should say that sensitivity to perturbation was not measured. No theory statement and no design rests on the label (the contract states it is not an explanation), so this does not block. It is also a multi-step reading (BEST_STEP §8), facts only.

## Scope note
THEORY §10.7 is under "Not yet theory"; "the theory's stated truncation" in the lead D1 fallback is a stated implementation truncation, not a theorem. The M∘M carry is exact for the diagonal of a matrix diagonal in the old basis; a permutation is exact only when M is a permutation, so the fallback's choice follows the better-justified handling.

## Prediction (R-H8)
The four PREDICT lines of the rev 2 section (P1 to P4) stand unchanged for rev 3: nothing they rest on changed (all-off check, CE residual, switch d identical to published through call 11, switch f on CE). No prediction for the stall ratios r_x or for switches a, b, c, d, e on end loss: BEST_STEP §8 and no fact on a single switch.

## Scoring (job 20261214-024141_A4_score_judgement_fe4c, HEAD 99a474b)
SCORED: a4_smoke | contract L71 RUN line; no PREDICT line names this label (P1–P4 are on a4_ends, a4_step, a4_switch) | exit=3, "ABORT: $SCRATCH/hn_logs/bso_A4/smoke exists and is not an empty directory" (node/a4_smoke.log L2) | not scorable | the harness never ran, so nothing is measured; the directory holds the output of the launch the old launcher timeout killed (runs_unstarted.jsonl L3, "not a result"), and it is not read here

## Scoring (job 20261214-030719_A4_score_judgement_692a, HEAD 8524404)
SCORED: a4_ends | P1 (all-off max rel diff), P2 (ce0.04 max residual over G) | exit=3, "ABORT: smoke has not passed ($SCRATCH/hn_logs/bso_A4/smoke/provenance.txt)" (node/a4_ends.log L5) | not scorable | refused before any arm ran, so nothing is measured; P1 and P2 stand unchanged for a rerun after a4_smoke has passed

## Scoring (job 20261214-043750_A4_score_judgement_4c7d, HEAD 3f86f56)
SCORED: a4_step | P3 (d max reldiff calls 2-11) | exit=3, "ABORT: ends has not passed ($SCRATCH/hn_logs/bso_A4/ends/provenance.txt)" (node/a4_step.log L5) | not scorable | refused before the step readout ran, so nothing is measured; P3 stands unchanged for a rerun after a4_ends has passed

# A4 rev 4, theory delta audit (job 20261214-050144_A4_audit_e694, HEAD 763ab69)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 ba68fee689b12dc6b542ad934c1fe3ba
DECISION: whether a design carries SOAP-basis states across a refresh by permutation or by M∘M rotation, and whether one handling choice is a candidate cause of SOAP's MSE stalls.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | THEORY Lemma 4.5a gives the M∘M carry as the exact new-basis diagonal of an operator diagonal in the old basis

VERDICT: PASS. No must finding. This section replaces the rev 3 verdict above.

## What changed from rev 3 (diff of commit 9efda07), checked
- Labels a4_smoke_r2, a4_ends_r2, a4_step_r2; a4_switch keeps its label. Commands, cells, seeds, switches, readouts and reading rule are unchanged. run_a4.sh (md5 6dbeddab) and a4_switch.py (md5 6e566dc3) are the reviewed files; they write by mode, not by label, and $SCRATCH/hn_logs/bso_A4 holds only smoke_killed_0232, so no earlier folder blocks a rerun and no result exists to read.
- Citation: former §10.7 is now Lemma 4.5a. The contract states it correctly: exact for the diagonal of an operator diagonal in the old basis, off-diagonal parts dropped otherwise [truncation]. It is not a statement about a step's decrease or about end loss, and the contract says so. THEORY §8(a) and §6.1 are unchanged in what the contract takes from them.
- R-H00, R-H0, R-H0p, R-H7: as in the rev 3 section. N1 (stall reading has no null arm) stands, not a must.

## Non-must
N2. Under R-H0a the word "partly" rests on Lemma 4.5a alone; the decision it informs (which handling lowers the loss more per step) is still unanswered by theory, so the measurement is needed.

## Prediction (R-H8), on the new labels
The same numbers and grounds as P1 to P3 of the rev 2 section, restated because scoring is by label. Nothing has been measured since they were written. P4 is on a4_switch, whose label is unchanged: its line in the rev 2 section stands and is not repeated. No prediction for r_x or for switches a, b, c, d, e on end loss (BEST_STEP §8; no fact on a single switch).

PREDICT: a4_ends_r2 | all-off max rel diff | 0 1e-4 | A4_theory P1 (code + F1c)
PREDICT: a4_ends_r2 | ce0.04 max residual over G | 0 0.1 | A4_theory P2 (facts + code)
PREDICT: a4_step_r2 | d max reldiff calls 2-11 | 0 1e-6 | A4_theory P3 (code order, exact)

## Scoring (job 20261214-071645_A4_score_judgement_691d, HEAD ea6cf5f5)
SCORED: a4_smoke_r2 | contract L71 RUN line; no PREDICT line names this label (P1–P3 are on a4_ends_r2 and a4_step_r2, P4 on a4_switch) | exit=0, "A4 SMOKE OK" (node/a4_smoke_r2.log L120; md5 30bb5135) | not scorable | a CPU smoke of the harness (24 calls, F of 64 sequences) measures none of the predicted keys' runs; its pass markers (L9, L11, L58, L66, L68, L115) are code checks, and no number from it scores or revises P1–P4, which stand unchanged

## Scoring (job 20261214-105826_A4_score_judgement_ccb0, HEAD ab28364f)
SCORED: a4_ends_r2 | P1 (all-off max rel diff, 0 to 1e-4) | 0 over 6 runs against F1c (node/a4_ends_r2.log L104; per run L11, L13, L15, L23, L31, L39; md5 177aacd1) | hit | harness with switches off reproduces published SOAP's recorded held-out values
SCORED: a4_ends_r2 | P2 (ce0.04 max residual over G, 0 to 0.1) | 0.035918, max over CE seeds 5, 6, 7 (node/a4_ends_r2.log L105) | hit | a code-and-facts reading, not theory (P2's ground); it covers CE only and no MSE residual was predicted. P3 (a4_step_r2) and P4 (a4_switch) stand unchanged. No THEORY statement is tested or contradicted by these two numbers

## Scoring (job 20261214-123436_A4_score_judgement_fe8f, HEAD 0a173b70)
SCORED: a4_step_r2 | P3 (d max reldiff calls 2-11, 0 to 1e-6) | 0 over 36 reads, calls 2, 3, 5, 11 on 3 cells x 3 seeds (node/a4_step_r2.log L1986; md5 bc01a4b9) | hit | a code-order reading, not theory (P3's ground): the permuted and rotated v shadows cannot differ from published before the first refresh acts at call 12. It says nothing about switch d's effect from call 12 on, for which nothing was predicted. P4 (a4_switch) stands unchanged. No THEORY statement is tested or contradicted by this number
