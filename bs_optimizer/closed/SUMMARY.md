# Closed directions: summary

Kept by the closed role (charter §7); brought up to date on 2026-12-14 for the owner's closures and the closed reviews of 2026-12-13 and for C11. Read this page instead of every file in `closed/`, and take every number from the cited section, not from here [C6, C8].

## What is closed (none is a research closure), and C11 (reopened as task A4)

- **C6, the SOAP re-implementation inside `bso.py` as a baseline:** a consequence of charter §4 (re-implementations are not baselines). Its scope is only that use as the baseline; nothing about any optimizer direction is closed [C6].
- It matches published SOAP only at CE rate 0.02 (1.3652 against 1.3642); elsewhere it differs, e.g. MSE 0.02: 10.60 against 14.53, and MSE 0.03: 16.92 against 10.95, all at seed 5 [C6].
- Its flop count also differs: 4.78e11 against 3.75e11 for 600 steps [C6].
- The cause is not verified; the candidates are an `eigh` refresh instead of QR, stepping at k=1, the basis during the first 10 steps, and eps added after the bias correction (the diagnostic is task A4; nothing has been measured yet) [C6, C11].
- **C8, Plan v2 ("tune SOAP's settings by the derivative, then design"):** rejected by the owner and recorded on the owner's decision alone. Its scope is only that plan as the project's method [C8].
- The derivative of the gap is not closed: it remains a tool (theory/THEORY.md §7, formerly TOOLS T1) and may be used in a direction, which is OH6 [C8, OH6].
- **C9, A1-T-asym (making the finite-order root test stable enough to serve as the edge of R):** rejected by the owner ("Yes, use source zeros") and recorded on the owner's decision alone. Its scope is only the use of the root test on K terms as the edge of R. The root test stays available as a cross-check, and the record that it is unstable here stays too [C9]. Superseded in part by charter §2 / R-H2a (owner, 2026-11-29): the root test is again the default way to compute R where its stated error meets the decision's precision; only the estimator-stability task stays closed [C9].
- Using a cheap root-test estimate of R as a guide, checked against the order-32 reference, is outside C9's closed scope; on CE, order 24 or 32 on the batch stayed within a factor 2 of that reference at all 40 points, while on MSE along the Gauss–Newton direction the batch-only estimate overstated it early (one seed) (F21: 1 seed, preliminary; ratios relative to the order-32 root test, itself an estimate, never R) [C9, F21].
- **C10, certifying the exact edge of R in A1 stage 1b:** rejected by the owner ("stop this pointless test that gives us practially nothing") and recorded on the owner's decision alone. Its scope is only that certification for the reference step. The reference step continues on Theorem 3.2's guaranteed subset of R, and `theory/THEORY.md §1` (formerly H1_removable_sources) stays merged theory [C10].
- **C11, A4 (why the `bso.py` re-implementation differs from published SOAP): reopened, nothing about it is closed.** The owner opened task A4 (prompt 60), which answers the owner question; the task is signed (contract `active/inbox/2026-12-14_0043_propose-next_active.md`). Nothing has been measured and there is no fact: a4_smoke, a4_ends and a4_step were launched and ended exit=3 in `node/done.txt`, and a4_switch, also launched, had no `done.txt` entry and no log on 2026-12-14 04:52. A rerun is requested from active. It tests the handling leads, among them v at a basis refresh and v at step 1, which are not demonstrated causes [C11].
- **OH1, closed on the owner's decision (prompt 64):** superseded by OH1v4 and its successors; the task only, no research avenue. Its old settle condition was not met: no stage-3 placement against the best step, and no accuracy per flop at 3 seeds on both losses [OH1].
- **A3 and A6, closed on the owner's decision (prompt 64):** A3 had no why question tied to a decision; A6 was superseded because each consumer measures its own facts, though the held consumers have not necessarily done so [A3, A6].
- **DSCOUT, G1, G2, closed on the owner's decision (prompt 66):** DSCOUT is superseded by DERIV stage S4; G1 and G2 are swarm machinery [G1].

## Reviews of single open questions (2026-12-13 and 2026-12-14)

- **A2:q1, reopened as task q1.r1 (seed 6 run stopped part way, open):** why published SOAP's MSE failures above rate 0.02 are abrupt and seed-dependent; A2 ended with one seed per pair and no explanation [F14, F1c, DF68].
- **A2:q2, kept closed with revive conditions:** why MSE end loss is non-monotone in the rate; SOAP's 3-seed means are monotone on both sides of the tuned rate and no design chooses a rate [F1c, AF3].
- **A5:q1, kept closed:** the stage-2 result holds on seeds 5 and 7 (preliminary); seed 6 is inadmissible and could not change the decision [F17].
- **MSEgap:q2, kept closed:** the cause at k = 60 (cap or prior) is unproven and BGKSTEP already carries its test; reopen if BGKSTEP is dropped, held, closed, loses that reading or leaves it undecided [DF38].
- **RUN.u3, kept closed with revive conditions:** where SOAP's tuned CE rate sits against the line optimum along its own run; no single multiple of the tuned rate is at the line optimum at all states of the run (preliminary, saved states), and why the end loss picks that rate stays open. It revives if a design contract takes a rate or a schedule from a reference's tuned rate or chooses one of its own over a training run, or if R8 revives, and the question then goes with that task; the question went with R15 when R15's trigger fired (below) and no task opened, since R15's scope does not carry why the tuned rate sits where it does [DF75].
- **Tb, done at (c) on both losses (not a research closure):** published Muon's one-step group split opened no per-group design task; CE's k = 300 state was not run because no third state can change (c). On CE the per-step line scale does not account for the tuned aux rate, and that why stays open under R8 (P6_aux_ce); on MSE the per-step test passed, one step and one seed, nothing about end loss. Preliminary [DF70, DF71].
- The revive conditions of these lines are in `closed/INDEX.md` [F14, F17].

## What must not be repeated

- No re-implementation of SOAP as a baseline. The baseline is published SOAP with its rate swept, at 3 seeds [C6, F1c].
- The tuned rates so far are CE 0.025 and MSE 0.015 (the MSE one preliminary) [F1c].
- No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug. Such a result is a fact with caveats, and the direction stays on hold unless the owner decides otherwise [OH1, OH2, OH3, OH4, OH5, OH6].
- No design run without a theory-backed reason and a per-step prediction. Since the owner changed charter §3, design work and stages 1–3 run in parallel, so "explain first" no longer means "stages 1–3 first"; R-H7 still stops a design while a result that bears on it is unexplained. The 40-arm grid cost about 3.7× the variant per step and had no prediction of a gain that large [OH1].
- No arbitrary constant where the theory or a measured fact gives the value. Transport with SOAP's fixed β1 = 0.9 ended at 90.3 against 11.77 without it (MSE, rate 0.01); that instability was predictable from the measured ηpλ, which was available and not used [OH2, F9]. A constant the theory does not yet give is allowed when it is disclosed, with a task to derive it where that looks feasible (charter, owner's rule change) [OH2].
- No use of the linearised, batch-only estimate of R as R or as a constraint, and no use of it as a cap except in one case (narrowed after task CAPEST; one seed, preliminary): for CE along SOAP's step only, 1/r_lin may be used as a labelled stand-in cap, never called R. P1's saved per-direction rows (`$SCRATCH/hn_logs/bso_P1_rough/summary.log` L73, L68; in F21) put every point along SOAP's step within a factor of two of the order-32 root test, all on the high side, so a step where the cap binds is classed "left R or unclassified"; along the Gauss–Newton direction one point is outside. A design that adopts it prints a root-test check at stated steps, outside its step cost, and returns to the root test on a ratio beyond a factor of two. Every other direction, MSE, and any cost comparison with a direction not so checked keep the root test. SOAP's MSE step 26× past the linearised estimate still lowered the loss [F8, F21, OH1, OH6].
- No explanation built on before it predicts measured decreases. The diagonal order-1 model had the wrong sign for 2 of 3 steps at the one state checked [F6, OH4].
- No measurement left as session output only: OH4 and OH6 have no saved output, so they cannot be re-audited [OH4, OH6].
- No comparison of arms at different rates: OH3's MSE comparison is 9.70 at rate 0.025 against 9.71 at 0.02 [OH3].
- No stand-in called "best": `s_line`, the diagonal model's optimum and `lbmin` are stand-ins [F3, F6, F8].
- No study of the root test's stability to make it serve as the edge of R (using it as R with its stated error is allowed since 2026-11-29, charter §2) [C9].
- No certification of the exact edge of R for the reference step [C10].
- No measurement without the why question it answers: P5 was put on hold by the owner for re-measuring on MSE a split the facts already give on CE [P5].

## What was learned (facts with caveats, all one seed; not verdicts)

- **OH1:** per step, the best arm reached 1.3451 × floor (with a fixed-weight λ average) against the variant's 1.3652 at rate 0.02; the derived default reached 1.3961 [OH1].
- **OH1:** per flop, 1.56–2.34 × floor at the variant's 600-step budget; cost about 3.7× the variant per step and 4.8× published SOAP [OH1].
- **OH1 against published SOAP:** seed 5 of published SOAP at its tuned CE rate 0.025 is 1.3604, so the 1.3451 per-step result is not a negative one [OH1, F1c].
- **OH2:** with transport (and the bug), end ÷ floor was 1.3663 against 1.3652 at CE 0.02, 2.83 against 1.3502 at CE 0.04, and 62.6 against 10.60 at MSE 0.02 [OH2].
- **OH3:** at CE rate 0.03, transport + measured gain reached 1.3535 against 1.3453 for the gain alone [OH3].
- **OH4:** the full Gauss–Newton quadratic is within about 7% at SOAP-sized steps and off by a factor of 2 for the large step, while the diagonal model fails [F6, OH4].
- **OH5:** the measured per-tensor gain gave 9.71 against the variant's 10.60 on MSE at rate 0.02 with the same flops, and 1.3453 against 1.3459 on CE at rate 0.03 [OH5].
- **OH5:** the measured gain along SOAP is 0.046–0.224 (CE) and 0.077–0.681 (MSE), against SOAP's fixed 0.1 [F5, OH5].
- **OH6:** the reproduction of SOAP's step passed (relative error 2.6e-4); the solve went past the estimated R, and rescaling onto the estimated edge collapsed the rates [OH6].
- Across candidate directions at SOAP states, the quality of the gradient estimate appears to dominate the per-step decrease (interpretation, one draw per state, not universal) [F8].

## On hold, and what would settle each

- C1–C5 and C7 were closed too quickly and moved back to `../active/ON_HOLD_2026-11-28.md` as **on hold: inconclusive**; none met the closure standard of charter §8; OH1 has since been closed on the owner's decision (above), and the others stay on hold [OH1, OH2, OH3, OH4, OH5, OH6].
- **OH1 v4 results (read with the OH1 closure above):** CE at seeds 5, 6, 7, the derived and fixed gain tie at the end, paired mean +0.0043 (SE 0.0163), sign changing across seeds; MSE at seeds 5, 6, paired derived minus fixed +7.029, preliminary [DF42, DF39].
- **OH1 v4 per flop:** a reading at SOAP's flop total exists (stand-in, diagnostics charged); it makes no claim about accuracy per flop [DF56].
- **OH2 (was C2), transport on SOAP's averaged gradient:** the bug fix and published SOAP are already met; missing is the coupled stability prediction tested at 3 seeds. Task D6 (one step, one seed) does not supply it, and its completion only brings the item back for review [OH2].
- **OH3 (was C3), transport + measured gain:** the transport half as OH2; the measured-gain half is sent to BGPRIOR [OH3, OH2].
- **OH4 (was C4), the diagonal order-1 account of SOAP:** the same validation at several states, both losses, 3 seeds, with the logs saved, standing on its own; run when a contract uses a diagonal model's prediction to choose a step [OH4].
- **OH5 (was C5), a measured gain in place of SOAP's fixed β1:** held until BGPRIOR is done (same question), then published SOAP at 3 seeds [OH5].
- **OH6 (was C7), the derivative-of-the-gap solve of SOAP's settings:** R from the exact source zeros of BEST_STEP Theorem 3, as refined by `theory/THEORY.md §1` (formerly H1_removable_sources), with the root test as a cross-check only, a proper constrained solve, and the owner's view of where it fits in the method (the derivative of the gap: theory/THEORY.md §7) [OH6].
- **P5, P2's information/operator split on MSE:** revived as q1.r1 (the owner's hold was not a closure); the split is not established on seed 6, and no separate P5 task is opened while q1.r1 and its follow-ups are open. P4 was merged into P7, neither held nor closed [P5, DF68].
- **R15 (FU-K15b), why SOAP's tail steps at their one-step line optimum raised the end loss (the open part):** on hold, not answered and not closed, nothing run for that part; its trigger (task BGKSTEP state INSTALLED) fired and active declined the contract, since no outcome of the tail measurement changes a decision (R-H00); it revives if a design contract proposes a late-step line rescale or takes a step's scale from a line optimum read on the set it is scored on, or if BGKSTEP's scored readout finds a path effect on a loss and theory takes up a multi-step target (`../active/inbox/2026-12-14_0530_closed_R15-trigger-fired.md`) [F16, F17].
- **LSORD.u1, why the order-2 line-scale arm ends lower per step than the order-1 jvp arm over several steps on MSE:** on hold as inconclusive; settled by the per-step pair at OH1 v2's own states, then a paired several-step chain if that does not account for the end difference; revives on a design contract that needs this cause or whose order choice depends on the several-step MSE effect; RUN.u5 asked it again with no new fact [DF49, DF69].
- OH1v5, A1-T-rootlin and P7 are also on hold; their conditions are in `closed/INDEX.md` [OH1, P5].
- **CR56, requests C-R5 and C-R6 (the carried prior's alignment on seen against fresh batches, and the transported prior against the carried one):** never run and not a closure; held until task BGPRIOR is DONE, because it reuses `bgprior_align` at BGPRIOR's states [CR56].
- The closed auditor's further findings on each (calibration case CAL6) are merged into `../active/ON_HOLD_2026-11-28.md` ("Notes from the closed admin", from `../active/inbox/merged/2026-11-28_1800_closed-lead_onhold-notes.md`) [OH1, OH2, OH3, OH4, OH5, OH6].
