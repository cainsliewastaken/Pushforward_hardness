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
