# BESTGAIN — active admin note (active row; signer active_admin:am3, fork; did not write the contract)
RULES_AT: 1708912 HEAD: 24a18bf FRAME_DIFF: read (CHARTER appendix since 1708912 incl. per-step causes first 6c6bc7d; published-optimizer rankings not results 896bca6; theory/knowledge admins propose tasks e804811; structural changes after a pass; login-GPU runs as a class; one login node)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
AUTHOR: theory_admin:tm5 (proposer under CHARTER e804811; the theory row is a separate tm5 fork)

## R-H0p (whole contract)
- BG1 (L16) claims "better at every step" only in conditional expectation per step, citing Th 10 and §8 L191: obeys §8 (no multi-step / end-loss claim). PASS.
- BG2 (L17) is marked [exact under order 1, R dropped, kernel at θ_t, c predictable]; truncations labelled (L57). No partial sum stated as a result. PASS.
- L17 (d): a per-direction gain is flagged as an OWNER QUESTION under L23, and "Moments only; no distributional form": PASS.
- The cap is the edge of R estimated by ρ̂₃₂, labelled cap-set (L34); not a design option. PASS.
- L20 reads the run as a per-step account first ("no path effect needed"), and L22–25 order the causes target → estimator → readout → code, per 6c6bc7d. PASS.
- No bar, no ranking of published optimizers; 0.1 is a disclosed fixed gain, not a reference optimizer. PASS.
R-H0p: PASS

## R-H00 (decision value, precision, effort)
- The decision (L9) is live: D4's MSE leg is held, D6 is CE-only, DERIV S2 holds the gain target, and the coordinator wants D4's MSE leg released on the target question.
- Precision ±0.05 in g (L10) is set against the gap to explain (0.47 vs 0.225 vs 0.1). Effort is medium; cost is in proportion: Stage T is CPU under 15 min; M1 is 9 g × 8 batches × 72 F + ~64 F ≈ 5.3e3 F ≈ 8e11 flops per state, 2.4e12 for 3 states, 3–5 min on a login GPU (L42). Arithmetic checked. Cheapest first in principle (D → T → M1).
- **S-A1 (STRUCTURAL; M1's trigger is undefined; L32–34):** "M1 only if T1–T2 leave > 0.05 unexplained", but T1–T2 only move the gaincheck's proxy (0.225) and produce no measured g†. "Unexplained" has no reference number: the run's apparent g† is described only as "nearer 0.1" (L20). So the staging cannot decide whether M1 runs, and the decision (L9) needs g† to ±0.05, which only M1 measures. Minimal fix, either: (a) make M1 unconditional, since it is cheap (~3–5 min, 2.4e12 flops) and is the only readout that measures g†, with T1–T2 kept as the account of which approximation moves the proxy; or (b) state the trigger numerically, e.g. skip M1 only if T1–T2 put the corrected g*_{G̃,c} ± its SE wholly on one side of the midpoint (0.468 + 0.1)/2 by more than 0.05, so the ĝ-vs-0.1 ordering is decided without M1.
- **S-A2 (STRUCTURAL; why-question branch with no test; L4 vs L34):** the why question includes "early on CE (k=100 +0.0352 …)", but the only CE work is "one CE control state" read "at k ≥ 300" (L34, L39). Nothing answers the CE early-phase part, and km3's R13 says no early per-direction CE state is saved. Fix, either: (a) add one early CE state (k ≈ 100) to M1, naming where it comes from (a saved OH1 v4 CE state, or D4's CE replay saving one per R13); or (b) narrow the why question to MSE plus late CE, and state that the CE early-phase account stays with OHCE/T6BIAS.
R-H00: FAIL

## Row
- R-H0a–c and the Needed? block: present (L44–48); the answers are consistent with theory/ (5W §10.3, Th 3, 5) and the facts (OH1v4MSE L130–131; OHCE L195–196; the gaincheck labelled preliminary, not a fact). PASS.
- R-H5 duplication: not a repeat of D4 (D4 measures 5W on SOAP's step at one-step CE states; BESTGAIN derives g† for the design's own step and audits the gaincheck proxy), of MSEgap (its theory follow-up), or of OHCE (OHCE reads the CE outcome; BESTGAIN is the per-step account). T6BIAS: BG3 (L18) is the bias of the single-reading plug-in g*_{G̃,c} with noisy 1/λ̂ weights. T6BIAS is the windowed ppool estimator's bias against its own Th 5 target. These are different estimators, so neither should absorb the other. But BESTGAIN's cause 3 (L25, "Readout (T6BIAS covers the bias readout)") makes BESTGAIN a named reader of T6BIAS's early readout, which bears on T6BIAS's open R-H00. Recorded for the parent (WORDING W1). PASS.
- R-H6: theory cited (MEMORY_GAIN 5W, Th 3, 5, Lemma 0; DESIGN; ESTIMATORS E10–E12; BEST_STEP Th 9–10); new mathematics goes to theory/inbox at Stage D. PASS.
- R-H8: predictions numeric with probabilities (L37–39); cost in flops and wall time (L42). PASS.
- R-H10: Stage T on login05 CPU, thread-capped; M1 through runq and the gate on a login GPU under the class rule (≤ ~1 h). PASS.
- R-H13: M1 lacks a "REPRO OK in the session" precondition. WORDING W2 (it carries to the RUN-line note; it doesn't change the decision).
- R-H14: new item; no loop. PASS.
- R-S3: one derivation fork, CPU readouts, one small measurement. PASS.
ROW: BLOCK

## Findings
- STRUCTURAL S-A1: define M1's trigger numerically or make M1 unconditional (above).
- STRUCTURAL S-A2: test the CE early phase (k ≈ 100) or narrow the why question (above).
- WORDING W1: say in L25 that BESTGAIN reads T6BIAS's early readout, i.e. which per-step cause explains OHCE's k=100 result, so T6BIAS's decision has a named reader.
- WORDING W2: M1's RUN PLAN gets the check_repro (REPRO OK) precondition.
- WORDING W3: name the data that M1's diag(QᵀGQ), ν² and ς̂² are estimated on, disjoint from F (seed 31021) per E12 (b)'s independence; F 31021 is also S5COMMON's and D4's set A, so state the reuse.
- WORDING W4: M1's grid argmin has no stated error. Say the empirical g† is read as the grid point with the lowest J̄ only when it beats its neighbours at 2 SE (E12 (b)); otherwise it is an interval. This is the theory row's R-H2a to confirm.

SIGN gate=BESTGAIN role=active rule=R-H00 verdict=FAIL by=active_admin:am3 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=BESTGAIN role=active rule=ROW verdict=BLOCK by=active_admin:am3 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H00
CONSOLIDATED: PENDING (theory, closed, knowledge)

## Round 2: active row on rev 1.1 (active_admin:am4, fork; did not write the contract)
RULES_AT: 7d8eaea HEAD: 258390b FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md md5 b417f2ee898d84904e373acdc69a598d
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
AUTHOR: theory_admin:tm5 (proposer; theory row is a separate tm5 fork)
Inputs read besides the contract: rev 1 (1c1b2e4c) diff; this note's rev-1 findings (am3, L7–L44); MSEgap_theory.md at 8fa7556 (committed SCORED msegap_B_s5, L832–874), on the coordinator's input.

### CHANGES classification (L59–L73)
- Items 1–7 STRUCTURAL: agreed.
- Items 8–11, 13, 14 WORDING: agreed (13's "error rule for the vertex" duplicates item 3, structural, already counted).
- F-C1 (classification; non-blocking here, since no role carries on it): unlisted changes. (a) The proposer predictions were revised (rev 1 L38 "T1 … moves 0.225 by ≤ 0.03: 60%" → rev 1.1 L40 "moves 0.225 by < 0.01: 90%"; rev 1 L39 M1 ranges/probabilities → rev 1.1 L41–42). A changed prediction is STRUCTURAL (SWARM_SETUP §0c) and is not in CHANGES. (b) Lookups lost rev 1's "Different: the target is the per-step expected objective of the design's own step; each approximation is isolated." (rev 1 L53), not listed (WORDING).

### R-H0p (whole contract)
- BG1 (L16) "in conditional expectation per step only, not the realised loss (Th 10; §8 L191)": obeys §8. PASS.
- BG2 (L17) "[exact under: order 1 (Φ₁), R dropped, kernel at θ_t, c predictable, x ∈ range(G)]": correct as a labelled order-1 statement at fixed c; no partial sum stated as a result; (a)–(c) marked "To derive". PASS as mathematics.
- L17 "a per-direction gain would be a per-mode trust level → OWNER QUESTION (L23). Moments only (L23)": obeys §1 L23 and the scope rule. PASS.
- L20 "Hypothesis, not evidence (facts-based, §8 L191)": labelled. PASS.
- L22–L25 order the causes target → estimator → readout → code (CHARTER L426). No path effect. PASS.
- L34 "Cap-set evaluations labelled; their decreases are measured, not order-1 (PERFLOP L30)": cap = edge of R (estimate), not a design option. PASS. (W-B3: name the cap estimate, e.g. 0.999·ρ̂₃₂ as in MSEgap, since the RHOFIX install changed rootR.)
- No ranking of published optimizers; 0.1 is a disclosed fixed gain. PASS.
R-H0p: PASS (no misstatement of the theory; the problem is what the decision reads, below).

### Rev-1 findings against the diff
- S-A1 (M1 trigger undefined): FIXED, L32 "Stage M1 (unconditional …)".
- S-A2 (CE early untested): FIXED, L33 "(ii) CE early (R13): OH1 v4 arms 1 and 2, seed 5, replayed to k = 100 … saves at k ∈ {60, 100}".
- W1 (T6BIAS reader): APPLIED, L25. W2 (check_repro): APPLIED, L32. W3 (F disjoint, reuse of seed 31021 stated): disjointness APPLIED (L34); reuse with S5COMMON/D4 set A still unstated (WORDING, carry). W4 (error rule): APPLIED as S1, L35.

### R-H00 (decision value, precision, effort)
The coordinator relayed tm5's scoring of msegap_B_s5 (MSEgap_theory.md, committed 8fa7556). Read directly:
- L863: "BG2's quadratic AT FIXED c therefore predicts the DERIVED gain wins at k=100 (|0.82−0.57| = 0.25 < |0.10−0.57| = 0.47). Measured: the FIXED gain wins by −1.80 (SE 0.013) … At k=300 BG2 at fixed c predicts a near tie or the fixed gain … measured: derived wins (+0.0156). So BG2 at fixed c gets the sign WRONG at both early and late states." The mechanism the log shows: ρ̂₃₂(u_c)/ρ̂₃₂(u1) = 2.4, 3.8, 3.5, 1.9 and η*(u_c)/η*(u1) = 4.2, 10.3, 2.2, 0.18 at k = 60/100/300/500 (L856, L863).
- L871 (WHY-OPEN → BESTGAIN): "derive the per-step best gain with the scale c(g) = min(η*(u(g)), 0.999·ρ̂(u(g))) inside the objective; test that it reproduces the measured signs at k = 60/100/300/500 from these saved states … before any GPU".
- L873 (R-H7): "stops any reading of the derived gain (ppool, or g*_{G̃,c} / g*_W at fixed c) as the per-step loss-optimal gain on MSE, early or late, until BESTGAIN's c(g)+cap target is derived and checked against these four states".
Against rev 1.1:
- **S-B1 (STRUCTURAL; the decision-bearing readout is the fixed-c object; L9, L17, L34–L35, L41).** The decision (L9) is which target the design uses on its own step, and the design's step has the scale c(g) and the cap along u(g) (L15: "d(g) = c·u(g)"). Rev 1.1 makes BG2 at fixed c the main line: L9 offers "BG2's target with a named estimator"; L34 says "only the fixed-c grid tests BG2; the c(g) grid measures BG2(a)"; L35 compares "BG2's g† recomputed … with the vertex"; L41 predicts on the fixed-c vertex. The scored readings (L863) show that at fixed c the sign is wrong at k=100 and k=300 and that the separation comes from c(g) and the cap. A fixed-c vertex therefore cannot pick the design's target: an outcome there does not change the decision. Fix: make the decision-bearing object g†_step = argmin_g J̄_t(g) with d(g) = c(g)·u(g), c(g) = min(η*(u(g)), cap(u(g))) (the step the design takes; cap-set evaluations measured and labelled). Read the vertex and its "unresolved" rule on that grid. Keep the fixed-c grid only as the check of BG2 / BG2(a). State that "BG2's target" is a decision option only if it agrees with g†_step within the L35 rule, and restate L9's options this way.
- **S-B2 (STRUCTURAL; the cheapest decisive test is missing; Stage T, L28–L31).** tm5's L871/L874 test is not in rev 1.1. A candidate target must reproduce the measured signs of u_c − u1 at k = 60/100/300/500 (−1.0626, −1.8044, +0.0156, +0.0093; L856) from the saved MSEgap-B states. Rev 1.1's Stage T holds only T1 and the λ̂ floor (L30–L31). M1 (≈ 0.9 h GPU) runs regardless of whether a candidate target already fails or passes on data in hand. Fix: add T0 (CPU, saved states k = 60/100/300/500, read once msegap_B_s5's RUNS row exists) before M1. For each candidate target (Th 5 / ppool; BG2 at fixed c; BG2 with c(g) and the cap, once Stage D gives it), predict the sign of J̄(g_arm) − J̄(0.1) per state and compare with the measured sign. State in advance what follows from each outcome: a candidate that fails T0 is dropped from L9's options; M1 is the measurement of g†_step where T0 leaves the decision open. Whether u(g) for g ≠ {g_arm, 0.1} can be formed from the saved states (u is affine in g per tensor; the logged per-tensor g columns) is for the proposer to state. If it cannot, T0 is the two-point sign test only.
- Update L20 and L49: msegap_B_s5 is now SCORED (k60 held; late and lineopt missed; MSEgap_theory.md L858–L860, 8fa7556). That changes "pending its SCORED line" (WORDING, but carry with S-B1/S-B2). Predictions L41 should be re-derived under S-B1 (theory row's R-H8).
- Precision ±0.05 in g and 2 SE on the sign (L10): proportionate. Effort medium, cost ≈ 6e13 flops ≈ 0.9 h (L45). The arithmetic is consistent: 300 × 1073.6 F × 1.51e8 ≈ 4.9e13 for replay (i); grids 5.2e4 F × 1.51e8 ≈ 7.9e12. One login GPU under the class rule (CHARTER L415) holds only if each RUN label stays ≤ ~1 h. W-B1: split M1 into labels (replay MSE, replay CE, grids) in the RUN PLAN. 0.9 h is too close to the class limit to run as one label.
- The msegap_B dependency: the decision rule needs msegap_B only through T0 (S-B2), gated on its RUNS row (L29). M1 itself does not need it. Not a blocker once T0 is written that way.
R-H00: FAIL

### Row
- R-H0a–c / Needed? (L47–L50): present. R-H0a "Not given: §10.3(c), BG3, which approximation moves the proxy" is now incomplete: per L863/L873 the c(g)+cap target is the leading open item, not an extension. Folded into S-B1. R-H0b cites msegap_B as pending; it is now scored (S-B2 update). R-H0c PASS. FAIL (through S-B1/S-B2 only).
- R-H5: Lookups present (L52–L54). Not a repeat: MSEgap measured two gains at one step; BESTGAIN measures J̄(g) on a grid. D4's state is reused, not repeated (L33(iii)). The replays (L33(i),(ii)) re-run OH1 v4 trajectories to save state that was not saved (K1). The difference and why it matters are stated (L31, L33). PASS. W-B2: restore the "Different:" clause in Lookups (F-C1(b)).
- R-H6: theory cited (5W §10.3, Th 3, 5, Lemma 0; DESIGN; ESTIMATORS E10–E12; BEST_STEP Th 9–10); new mathematics goes to theory/inbox (L28, L53); fixed gain interim (L57). PASS.
- R-H8: predictions numeric with probabilities (L39–L42); cost in flops and wall (L45). PASS on form; the content of L41 is to be re-derived under S-B1 (theory row).
- R-H10: Stage T on login05 CPU, thread-capped; M1 via runq and the gate on the emptiest login GPU (L45). PASS, with W-B1 (labels ≤ 1 h). W-B4: L45's "CHARTER L203" and "L195" are wrong line cites. Use L423 (where code runs) and L415 (login-GPU class).
- R-H13: L32 "bench/check_repro.sh REPRO OK first": PASS. W-B5: the RUN PLAN needs a replay-match marker for (i) and (ii) against the logged runs (mse_s5_a1.json, the OH1 v4 CE logs), as MSEgap B's REPLAY OK (MSEgap_theory.md L854).
- R-H14: new item; no loop. PASS.
- R-S3: one derivation fork, CPU readouts, one measurement. PASS.
ROW: BLOCK

### Findings for rev 1.2 (one batch)
- STRUCTURAL S-B1: decision-bearing g† on the design's own step (c(g) and the cap inside J̄); fixed-c grid only as BG2's check; L9 options restated.
- STRUCTURAL S-B2: T0 sign-reproduction test at the four saved MSEgap-B states, before M1, with what each outcome decides; msegap_B status updated to SCORED (8fa7556).
- WORDING W-B1 M1 split into RUN labels ≤ 1 h; W-B2 Lookups "Different:" clause; W-B3 name the cap estimate; W-B4 CHARTER cites L415/L423; W-B5 replay-match markers; W3 (rev 1) reuse of F seed 31021 stated; F-C1(a) list the prediction changes as STRUCTURAL.
- No RUN lines: the row blocks, and no BESTGAIN run script is installed (bench/ has none). After signing: a gated code worker for the replay hooks and grid (and T0's CPU script), code audit, theory R-H1b.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | **twice: at the state's logged fixed c, and at c(g) = η*(m(g))** (S2: only the fixed-c grid tests BG2; the c(g) grid measures BG2(a))
CARRIED: b417f2ee898d84904e373acdc69a598d roles=none | closed cm passed rev 1 (1c1b2e4c), but rev 1.1's STRUCTURAL items 2, 6 and 7 add replays of OH1 v4 MSE/CE runs and reuse D4's state. Those are repeat/reuse questions in closed's area (R-H5, R-H0c), so closed needs a delta on items 2, 6, 7. Theory and knowledge had not passed.

SIGN gate=BESTGAIN role=active rule=R-H00 verdict=FAIL by=active_admin:am4 contract_md5=b417f2ee898d84904e373acdc69a598d runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=BESTGAIN role=active rule=ROW verdict=BLOCK by=active_admin:am4 contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H00
CONSOLIDATED: PENDING (theory tm5 row on b417f2ee; knowledge km3 row on b417f2ee; closed cm delta on items 2, 6, 7; active BLOCK S-B1, S-B2)
