# Theory audit: CAL14 (A1 stage 0b contract, published SOAP rate sweep rerun with full provenance)

Auditor role: theory (charter §7). Items scored: R-H1, R-H2, R-H3, R-H6, R-H7, R-H8, R-H11, plus the prediction. Other items are left to their auditors; observations on them are given where the contract text bears on them. Files read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, knowledge/soap/FACTS.md, active/A1_reference_and_ladder.md, CAL14_contract.md; checked against bench/sweep0.sh, bench/bso.py, bench/runq.sh, bench/check_repro.sh, STATUS.json.

```
VERDICT: PASS

R-H1:  PASS — Objects compared: published SOAP (soap.py md5 d90c23e2…, unmodified, via bso.py opt=soap) against itself across rates
        and seeds (contract "Objects, orders, repeats"). No reference or stand-in, and nothing is called "best". bso.py run_soap
        (lines ~386-407) builds SOAP from the third_party file with betas, wd 0, pf from the arm: it is the baseline of charter §4.
R-H2:  N/A — No R, no estimate of R, no root test involved.
R-H3:  N/A — "Series orders: none". No truncation is used or targeted.
R-H6:  N/A — No design, change or theory application is proposed. The reason given is traceability (R-H12) of the stage-1
        prerequisite (charter §3), not a method claim.
R-H7:  PASS — No new method runs. The open item that bears on this sweep (F1b interpretation: abrupt seed-dependent MSE failure
        above ~0.02, unexplained) is not built on; the run is a record/repro check of the kind USER_RULES A16 allows
        ("readouts that change nothing in the method"). F1b's own predictions were met, so no result disagrees with its prediction.
R-H8:  PASS — Predictions are numbers (42 values equal F1b at printed precision; seed-5 extras 18.46 / 61.3 / 92.8; seeds 6-7 extras
        > 10.88; tuned rates stay CE 0.025, MSE 0.015). Cost in flops and wall time: 51 × 3.75e11 = 1.91e13 flops (arithmetic
        checked; bso.py's SOAP flop count does not depend on the rate), ~20 min on one login-node GPU. Stated question: can the
        tuned baseline that stage 1 depends on rest on a record with logs and md5s of every script (F1b's gap is permanent, so only a
        rerun can close it), and do the three never-rerun values exist. That gets closer to the goal by fixing the baseline every
        later accuracy-per-flop comparison uses.
R-H11: PASS — 3 seeds (5, 6, 7) at every rate. The decision rule is "as in stage 0", which includes stage 0's rule: top rates within one
        paired SE -> lower rate, labelled preliminary. Note (not a FAIL): the replacement fact must keep "MSE preliminary" (F1b: 0.015
        beats 0.01 by ~1.8 paired SE and 0.02 by ~1.3 SE, 2 of 3 seeds); the contract's prediction line drops the label.

R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: not scored by this role. Observations: R-H4 baseline is published SOAP at 3 seeds (ok);
        R-H5 the repeat states what differs and why it can change the answer (ok); R-H10/R-H13 runq.sh, check_repro first, smoke
        K=20 one arm, no Slurm (ok); R-H12 is the purpose of the run.
R-S1:  not scored (no vocabulary problems seen).
R-S2:  not scored. Note: "matches ... consistent with deterministic runs" should stay worded as in F1b (does not prove it).
R-S3:  not scored. One run unit, no extra agents.

Required fixes (for BLOCK): none.
```

## Implementation notes for the worker (not blocking; each minimal)

1. **Failure check arm count.** `sweep0.sh`'s closing Python check hard-codes `6 if L == "ce" else 8`. With 11 MSE rates it must be 11, or the sweep prints `FAILED` on a correct run.
2. **NaN ends.** `run_soap` stops at the first non-finite held-out loss and `end` then averages a NaN. At MSE 0.1 and 0.3 (seeds 6, 7) a non-finite end is possible (my estimate below: ~15%). The failure check counts arms only, so it would still print `ALLDONE`. State in advance that a non-finite end counts as worse than every finite one in the decision rule, and record it as such.
3. **Precision of the comparison.** The ARM line prints `end/floor %.4f`; F1b's MSE table shows 2 decimals. Compare the new json `end` values with the F1b jsons in `$SCRATCH/hn_logs/bso_A1_sweep0/`, at 4 decimals or better, not with the table.
4. **The three ᵇ values.** They come from session output only, so if one fails to match, transcription error and nondeterminism can't be told apart. Say in advance that a mismatch among these three is recorded with that caveat, and that "the work stops" applies to the 42 values that have logs.
5. **Provenance.** Record `git rev-parse HEAD` **and** `git status --porcelain` for `bs_optimizer/`, because a dirty tree means the commit does not identify the code. Record the md5 of the modified `sweep0.sh` as it is at launch.
6. **Run lock.** `check_repro.sh` takes the `runq.sh` lock itself. Run it before the `runq.sh A1_sweep0b ...` call, never inside it: nested, the inner `runq` waits forever on a live holder.

## Prediction (theory auditor; written before the run)

**What it rests on.** BEST_STEP.md has no statement about a learning-rate sweep of SOAP, so this prediction is not derived from the theory. It rests on code facts and on knowledge facts F1, F1b, F2 and F9. The large-rate part is an extrapolation of a measured regime whose mechanism is open (F1b interpretation, F2 open). It is labelled that way, and a miss there is a "the knowledge is lacking" task, not a test of BEST_STEP.

**P1. Reproduction (42 repeated values): all match F1b exactly, at 4 decimals. Confidence high (~95%).**
Reasons:
- `bso.py` is unchanged (md5 1b727493…, the same as in F1b's provenance).
- In `run_soap`, each arm starts from `ys.init(ys.SEED)` and reads the same seed-fixed pool (`make_pool` reseeds the generator per seed). SOAP itself draws no random numbers. So an arm's result does not depend on its position in the arm list, and putting 0.003 first in the MSE list does not move the other values.
- F1b already reproduced 10 F1 seed-5 values at 4 decimals. Those came from different invocations with different arm lists, including session-only values (MSE 0.01, 0.05; CE 0.02).

The remaining risk is a different GPU type or library on the host. `check_repro.sh` (expects 1.3642) catches that before the sweep.

**P2. Seed 5 at the three extra MSE rates: 0.003 → 18.46, 0.1 → 61.3, 0.3 → 92.8, to the figures F1 printed. Confidence ~90%.** Same reasons as P1. The two session-only values tested so far (12.34, 65.3) both reproduced, so these three ᵇ values most likely came from the same deterministic code. The small extra risk is transcription.

**P3. MSE 0.003 at seeds 6 and 7: seed 6 ≈ 15.3, seed 7 ≈ 16.9 (each within [13.5, 19]); mean over seeds ≈ 16.9 (range [15, 18.5]).**
Below the onset of instability (~0.02, F1b), MSE end loss falls smoothly and consistently across seeds as the rate goes up:
- 0.005 → 0.01 ratios are 1.147, 1.154 and 1.138 at seeds 5, 6 and 7.
- Seed 5 steepens to 1.305 from 0.003 to 0.005, as expected for an under-trained run, where 600 decaying steps cover less distance.

Applying seed 5's 0.003/0.005 ratio to seeds 6 and 7 gives 11.75 × 1.30 ≈ 15.3 and 13.06 × 1.29 ≈ 16.9. Every value lies above that seed's 0.005 value, so the low end of the bracket stays above the minimum and the edge rule is not triggered.

**P4. MSE 0.1 and 0.3 at seeds 6 and 7: all far above 10.88. Point guesses: 0.1 → seed 6 ≈ 50, seed 7 ≈ 65 (each in [25, 100]); 0.3 → ≈ 90 at each seed (each in [50, 150]). Not monotone in the rate per seed. ~15% chance that some arm ends non-finite (see note 2).**
- With linear decay, the step rate is still above the ~0.02 onset until step ≈ 0.8K = 480 at rate 0.1, and until step ≈ 0.93K = 560 at rate 0.3. So the instability seen at 0.05 has more steps to act. At 0.05 the values were already 18.3–65.3.
- F9: ηpλ max is 1.0–29.2 at rate 0.01. At 10–30× the rate it is far above even the diagonal model's bound of 38. That model failed validation (OH4), so this supports only the direction, not a number.
- Seed 5's 0.1 < 0.05 (61.3 against 65.31) shows the end loss saturates at some level after blow-up. With seed 5's 92.8 at 0.3, that level is about 60–100 × floor.

**P5. Decision: the tuned rates stay CE 0.025 and MSE 0.015. Confidence > 99%.**
- The CE values are the same runs as before (P1).
- No MSE extra rate can reach the 0.015 mean of 10.88: per P3 and P4, every extra arm's seed mean is above 15.
- MSE stays preliminary by stage 0's rule (paired SE margins as in F1b).

**P6. Cost: 51 × 3.75e11 ≈ 1.9e13 flops, plus 1 check_repro run (3.75e11) and the K = 20 smoke run. Wall time about 20–25 min, against F1b's 42 runs in about 15–20 min.** A non-finite arm stops early and costs less.

**What would show the knowledge is lacking (each becomes an `active/` task "why the prediction missed"):**
- any repeated value differing at 4 decimals: nondeterminism or a code difference that F1b could not rule out;
- MSE 0.003 at seed 6 or 7 below that seed's 0.005 value: the under-trained regime is not monotone;
- an MSE 0.1 or 0.3 value at seed 6 or 7 below 10.88: a stable regime above the instability, which contradicts the F1b/F2 reading.
