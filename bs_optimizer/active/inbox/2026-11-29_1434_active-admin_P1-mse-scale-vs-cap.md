# Proposal P1 (rev 6.1): on MSE, does OH1 v2's order-1 jvp scale fall behind the order-2 line scale because of the cap? (active admin as proposer, 2026-11-29)
Status: proposal. Audited by closed, knowledge and theory (instance 3); revised here (CHANGES rev 2–4). It needs re-audit of the changed parts. The proposer does not sign its own active items. It replaces the "late-state check re-pointed to MSE" candidate (see "Dropped").

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: published SOAP at MSE 0.015 (F1c, preliminary on MSE), measured alongside. Stage: charter §3 stage 4 (design). This is an explanation required by R-H7 before any MSE contract for OH1-r3.

**Object.** OH1 v2's order-1 jvp scale (O4) on MSE, with and without the cap. The order-2 line scale is **not rerun**. v2's capped line arm is already O5's object: φ₂ minimised inside the root-test estimate of ρ(u), so inside O5's interval as far as that estimate goes, with the estimate's error stated. It is the measured comparator. An uncapped line arm would minimise φ₂ on [0, 10³], mostly outside O5's interval (theory admin 3). That is not an order-2 scale, so it is dropped.

## Decision (R-H00)
- **Next decision this changes:** how the MSE contract for OH1-r3 sets its scale.
  - **(a) The order-1 jvp scale with no cap is enough.** This is the CE object, at about 9F/step.
  - **(b) Keep the order-2 line scale inside the radius estimate on MSE** (k a parameter; about +3F/step plus the root test against uncapped jvp).
  - **(c) Keep a cap on MSE.** The cap estimate's error is then the next question: the v2 carry is 0.4–2.6× off the fresh root-test estimate of R (both are estimates, not R).
- **Rule.** End/floor at step 600, paired by seed. Like with like: read on arm 1 (gain=const, as v2) against v2's measured const arms.
  - (a) if arm 1 ends within 15% of v2's capped line arm (4.34 / 3.64 / 4.93), or below it, at ≥ 2 of 3 seeds;
  - (b) if v2's capped line arm stays better than arm 1 by > 15% at ≥ 2 seeds, and arm 1 is finite;
  - (c) if arm 1 diverges, or ends worse than v2's capped jvp (5.29 / 7.57 / 5.67), at ≥ 2 seeds.
  - **Precedence:** when (b) and (c) both hold, (c) wins. A no-cap arm that diverges or loses to its capped self says the cap is needed, whatever the order comparison shows. When (a) and (c) both hold, (c) also wins.
  - Arm 2 (pi1) is reported side by side, labelled; the rule does not rest on it.
  - **Constants** (R-H6 as corrected 2026-11-29): SOAP's β₁ = 0.9 (gain=const), gne=2 and the 15% band. β₁ and gne are held equal across every arm the rule compares (arm 1 and v2's arms 1 and 3), so the decision does not depend on their values; results are labelled "conditional on gain=const (β₁ 0.9), gne 2". The 15% band is set from the precision the decision needs: the gaps to separate are 13–52%.
- **Precision that decision needs:** 15% relative end per seed, paired. The gaps to explain are 13–52% (v2 line/jvp 0.82 / 0.48 / 0.87).
- **Expected effort: small.**
  - Code: none new (`edge=none`, `gain=pi1` from the OH1-r3 commit).
  - Runs: 3 arms × 3 seeds × 600 steps, under 1 min each, on up to 3 lanes (Compute below).
- **Stop condition:** the 3-seed table. It is not run until the OH1-r3 code is committed and code-audited.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED** (theory admin 3).
  - **Not decided:** the 600-step end under either scale rule (BEST_STEP §8). Measured.
  - **Answered:** O4's order-1 scale given u. And O5's interval: φ_k approximates the loss only on [0, η₁] with η₁ < ρ(u). Verbatim: "On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly". So an order-2 line scale is defined only inside ρ(u). The uncapped line arms of rev 3 are dropped for that reason.
  - Per-step costs are a computation.
  - **M3 under xfit (arm 2 only):** with xfit=1 the scale of step t is read on batch t+1, so θ_{t+1} depends on B_{t+1}, and DESIGN §2's "$d_t$ is a function of $\mathcal I_t$" fails. Arm 2's gain is therefore labelled **"M3 outside its setting [truncation: the correlation of the scale read with the next batch is dropped; parameter jsub/B = 1]"**, as in OH1 v3 fix 1. Arm 1 has no M3 gain.
- **R-H0b, knowledge.** Partly measured.
  - The capped arms are measured: OH1 v2 MSE jvp and line, 3 seeds, at `bso_OH1_v2_mse_s{5,6,7}`, filed at `active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md` (ungated, no prior prediction). They are cited, not rerun.
  - Their saved diagnostics already narrow the question (read by the proposer from the jsons, `res[0].diag`, steps 50–200):
    - cap counts, over steps 51–200 (cumulative counter at k=200 minus k=50): the jvp arm was capped on 130 / 144 / 57 of those 150 steps (seeds 5/6/7), the line arm on 99 / 46 / 48;
    - medians over the 16 logged checkpoints k = 50, 60, …, 200. Median η: jvp 0.045 / 0.028 / 0.060, line 0.056 / 0.112 / 0.075;
    - median carried root-test estimate of R (order 24, fresh every 10 steps and carried in between; an estimate, never R): jvp 0.045 / 0.028 / 0.19, line 0.064 / 0.23 / 0.24.
  - The per-step curves show where the gap opens: end/floor at k = 100, jvp against line, 61.3 vs 49.9 / 61.0 vs 23.4 / 42.6 vs 32.5. The gap forms at k ≈ 50–200; the ratio is then roughly stable to 600.
  - The largest gap (seed 6) is the seed where the jvp arm was held at the cap most.
  - Not measured: either scale without the cap on MSE.
- **R-H0c, closed / on hold.**
  - OH1 is on hold; this does not settle it (R-H9).
  - closed/SUMMARY: "No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint". Here the cap is the root-test estimate of R carried between refreshes, not the linearised estimate, and the task removes it.
  - [OH2]: transport with SOAP's fixed β₁ is in arm 1, the control that pairs with v2's measured arms. The decision is read on it because that is the only like-with-like comparison with v2. Arm 2 (pi1) carries the result over to OH1-r3.
  - **[OH3] and [OH5]:** arm 2 (pi1 gain plus gnd transport) is OH3's object, and arm 2 vs arm 1 (pi1 vs const, same scale and no cap) gives OH5's comparison (measured gain against fixed β₁).
    - This settles neither. Both settlements ask for the component on published SOAP singly at 3 seeds with a theory account first (ON_HOLD OH3, OH5), while here the gain sits inside OH1-r3, on MSE only, and the decision read is cap against order, not the gain. Arm 2 vs arm 1 is reported as a side-by-side number with that label, not as an OH5 result.
- **So the task is:** a measurement of what the theory does not decide (the effect of the cap on the order-1 scale over training), explaining a measured difference (R-H7) before an MSE design contract is written.

## Arms (MSE; settings as OH1 v2 at commit 8b899a1 plus OH1-r3's options: samp / gn / gnd, gne=2, xfit=1, lean=1, jsub=32)
| arm | role | settings | F/step (count) |
|---|---|---|---|
| 0 | reference | published SOAP 0.015 | 4.14 |
| 1 | **decision** (control pairing with v2 arm 1; [OH2] pairing kept so it is like with like) | gain=const, eta=jvp, edge=none | 8.43 |
| 2 | side by side (carry-over to OH1-r3) | gain=pi1 (M3 outside its setting, above), eta=jvp, edge=none | 8.91 |
| (cited) | v2 arm 1, capped jvp; v2 arm 3, capped line k=2 (O5 inside the root-test estimate of ρ) | measured, `bso_OH1_v2_mse_s{5,6,7}` | 16.06 / 19.0 |

- **For the code audit (needed for arm 1 to isolate the cap):** `lean=1` is claimed exact (E1/E2), and `jsub=32` equals B. So arm 1 differs from v2 arm 1 only in `edge=none` (no root test, no cap). Verify before the run: v2 arm 1's settings plus `lean=1`, `jsub=32`, `edge=R`, run for 20 MSE steps at seed 5, must reproduce v2's logged held values to ≤ 1e-6 relative. If not, the task stops for a fix.

## Predictions (end/floor at step 600; written before the run)
**Theory admin 3** (`held/theory_admin3/gate_P1.md`, on rev 3; carried over for the arms kept):
- Arm 1 (const jvp, no cap): 4.9 / 4.6 / 5.3, 90% range 3.5–9 each.
- Arm 2 (pi1 jvp, no cap): 5.0 / 4.7 / 5.4, 90% range 3.5–9.
- No-cap jvp ends better than capped v2 jvp at ≥ 2 seeds: 70%. P(a no-cap arm diverges at ≥ 1 seed): 25% (stated for 4 arms including the line arms; lower for the jvp arms alone).
- **Restated for rev 4's rule** (theory admin 3, with (c) taking precedence over (b)): (a) 50%, (b) 22%, (c) 28%. P(the uncapped jvp arm diverges at ≥ 1 seed) = 12%.

**Proposer:**
- (a) 50%, (b) 25%, (c) 25%.
- Arm 1: 4.6 / 4.2 / 5.0, 90% range 3.5–7.
- Arm 2: arm 1 ± 0.5.

**Per flop, side by side (not a bar):** at arm 1's 8.4F, ending near 4.6, its flops to reach SOAP's end (12.33 / 9.27 / 11.03) are about 0.8–1.3× SOAP's, against 1.49–2.46× for v2 jvp; 90% range 0.6–2.0×.

## Cost
- Per seed: 600 × (4.14 + 8.43 + 8.91) F × 1.51e8 ≈ 1.95e12 flops; 3 seeds ≈ 5.8e12.
- Wall: 9 lines at 40–60 s each. On up to 3 lanes that is about 5 min, plus check_repro, the smoke and the 20-step reproduction check. On the fallback, one line at a time, about 10 min.
- **Compute (R-H10).** No allocation exists (job 62254066 was released at 14:11).
  - **Primary:** up to 3 lanes (one GPU each) of a shared 4-GPU interactive node that also runs P2 and OH1-r3 in its other lanes. The allocation is requested once from the owner for all three tasks (interactive QOS; account m5326 used so far, the owner confirms it). P1's 9 lines run on up to 3 lanes, about 5 min.
  - **Fallback:** the login05 GPU through `bench/runq.sh`'s default lock, one line at a time.
    - The smoke includes a memory check: free GPU memory before the run must exceed the smoke's measured peak plus 2 GB. login05 had 36.9 of 40 GB in use; if the check fails, the run waits, it is not squeezed in.
    - There is an overall timeout of 15 min (about 10 min expected).
  - Either way: the gate, check_repro, the smoke of the exact command (SMOKE=20), the 20-step reproduction check, then the 9 lines.

## Lookups
- **Theory relied on:** DESIGN O4 (Φ₁, R dropped); O5 (squared error, and only on η < ρ(u); used for the cited v2 line arm inside the root-test estimate of ρ); M3 (arm 2, outside its setting under xfit, labelled); DESIGN §2; BEST_STEP §8. New mathematics: none.
- **Facts used:** F1c (SOAP MSE 0.015, preliminary); F14 (MSE failures above 0.02); OH1 v2 MSE 3-seed results and diagnostics (ungated, no prior prediction, `active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`); F8 (SOAP's MSE step 26× past the linearised estimate still lowered the loss; preliminary, stand-in R).
- **Facts this task will produce:** "OH1 MSE, scale rule × cap, 3 seeds", submitted to `active/inbox/` (own design).
- **Tried before:** OH1 v2 MSE (the capped arms; cited); OH1-r3 contract rev 3 (CE; MSE deferred to a separate contract, which this task informs); ON_HOLD OH1 (settlement needs both losses); OH2; OH3 and OH5 (their objects and comparison appear here, and are not settled, see R-H0c).
- **What is different, and why it can change the answer:** the cap is removed. The diagnostics show the jvp arm held at the cap on most of the steps where the gap opens.
- **Movement history checked:** OH1 (on hold → revived; new content each time). Stuck loop: no.

## Dropped (proposer's R-H0 check)
- **The late-state check re-pointed to MSE (k = 500).** The saved per-step curves (above) show the MSE jvp-vs-line gap opens at k ≈ 50–200, and its ratio is stable after that. A k = 500 state is the wrong phase for the decision, so R-H0b answers it from the logs. If P1 ends in (b), a one-state Φ₁/Φ₂ check at an MSE state near k = 100 is the follow-up, not k = 500.

## CHANGES (rev 2, 2026-11-29, after the closed admin's audit, held/closed_admin/gate_P1.md)
1. **R-H5:** [OH3] and [OH5] are cited in R-H0c and Lookups, with why P1 settles neither.
2. **Code-audit condition:** a check that lean=1 and jsub=32 leave v2's step unchanged (20-step MSE reproduction with edge=R), so arms 1–2 isolate the cap.

## CHANGES (rev 3, 2026-11-29, after the knowledge admin's audit, held/knowledge_admin/gate_P1.md)
3. **R-H2:** every carried or fresh R is labelled "root-test estimate of R (order 24), an estimate, not R".
4. **Citation:** the gain debug value is labelled `gain=pool` (per tensor), and `pi1` is stated as unmeasured.

## CHANGES (rev 4, 2026-11-29, after the theory admin's audit, held/theory_admin3/gate_P1.md)
5. **R-H0a/R-H1/R-H6:** the uncapped line arms are dropped. They minimised φ₂ on [0, 10³], outside O5's interval, so they said nothing about the order. The order comparison is v2's capped line arm (O5 inside the root-test estimate of ρ), cited and not rerun. Branch (b) now rests only on that object.
6. **R-H3/M3 under xfit:** arm 2's gain is labelled "M3 outside its setting [truncation: correlation dropped; parameter jsub/B]", as in OH1 v3 fix 1.
7. **Rule like with like:** the rule is read on arm 1 (gain=const) against v2's const arms only. Arm 2 (pi1) is side by side.
8. **Predictions:** the theory admin's kept-arm predictions are recorded, and it is asked to restate its branch probabilities for this rule. Cost recomputed: 5.8e12 flops, 2–3 min.

## CHANGES (rev 5, 2026-11-29, non-blocking fixes from the knowledge and theory admins)
9. **Branch precedence:** (c) wins when it holds together with (b) or (a), as the theory admin assumed.
10. **Theory's restated odds:** (a) 50%, (b) 22%, (c) 28%; 12% that the uncapped jvp arm diverges at ≥ 1 seed.
11. **Knowledge fix 3:** the windows are stated: cap counts over steps 51–200, medians over the 16 checkpoints k = 50–200.
12. **Knowledge fix 4:** v2 jvp's flops to reach SOAP's end are 1.49–2.46× (1.30 was the line arm).

## CHANGES (rev 6, 2026-11-29, after the second active instance's audit, held/active_admin2/gate_P1.md)
13. **R-H10:** the compute plan is rewritten. No allocation exists. Primary: one interactive allocation from the owner (see rev 6.1). Fallback: the login05 GPU through runq.sh's default lock, one line at a time, with a memory check in the smoke and a 15-min overall timeout.
14. **Rev 6.1** (owner correction: a node always comes with 4 GPUs and costs the same whether 1 or 4 are used): the primary is up to 3 lanes of a shared 4-GPU interactive node that also runs P2 and OH1-r3, requested once from the owner for all three. Text only; R-H10 wording.
15. **Rev 6.2** (constants rule as corrected 2026-11-29): the constants are listed, with why the decision does not depend on β₁ or gne (held equal across the arms compared); results are labelled conditional on them.
