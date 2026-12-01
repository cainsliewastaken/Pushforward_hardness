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

## Rev 1.2 active row (active_admin:am4 fork, 2026-11-30; not the proposer)
RULES_AT: 7d8eaea HEAD: ea91b92 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md md5 e3c4739cccf41c114516ba4cb2f2c210
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
AUTHOR: theory_admin:tm5 (proposer; theory row by theory_admin:tmB)
Inputs read besides the contract: the rev 1.1 → 1.2 diff; this note's rev-1.1 findings (S-B1, S-B2, W-B1–W-B5, W3, F-C1); checked cites: MSEgap_theory.md L871 (WHY-OPEN → BESTGAIN), OH1v4MSE_theory.md L115–116 ("3.09 s/step"), OH1v4_theory.md L214 ("about 0.7 s/step"), $SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB.log L15 ("F/step 1085.3"), state_k500.pt md5 e67f6e93… (exists, matches L32).

### CHANGES classification (L68–L89)
- Items 1–6 STRUCTURAL, 7–21 WORDING: agreed. Item 12 lists the prediction changes under item 5 (STRUCTURAL), answering F-C1(a).
- F-D1 (classification, non-blocking: no role carries, every row re-audits rev 1.2 in full): the Why question (L4) was rewritten (rev 1.1 "on MSE (paired end/floor +7.36/+6.69, s5/s6)" → rev 1.2 "early on MSE (one-step, k=60/100) … while it wins late on MSE (one-step k=300/500)"). A change to the question is STRUCTURAL (SWARM_SETUP §0c) and is not listed. Its content follows the scored msegap_B readings and items 1–2, so it changes nothing for this row. List it at the next revision.

### R-H0p (whole contract)
- Per-step causes first (CHARTER L426): L24–L28 "1. Target … 2. Estimator … 3. Readout … 4. Code"; no path effect anywhere; L22 "**Hypothesis (facts-based, §8 L191):** the end/floor gaps … are not evidence about a one-state g†". PASS.
- Decision on the c(g) grid: L10 "Decision-bearing object: J̄_t(g) at the design's own step d(g) = c(g)·u(g), c(g) = min(η*(u(g)), 0.999·ρ̂₃₂(u(g)))"; L9 "BG2 at fixed c is **not** an option on its own: it is a check". PASS (S-B1 answered).
- Cap = edge-of-R estimate, labelled: L10 "(cap estimate: root test at order 32 on the 1024 pool, as MSEgap B; cap-set where η* ≥ cap)"; L19 "(edge of R, E10 …)"; L39 "Cap-set evaluations labelled; their decreases are measured, not order-1". The cap is not a design option. PASS.
- No estimator taken for a theory quantity: L22 "g*_{G̃,c} 0.225 [estimate]"; BG2 labelled "[exact under: order 1 (Φ₁), R dropped, kernel at θ_t, c fixed …]" and "Used only as the fixed-c check" (L18); L66 "[truncation: order 1, R dropped, kernel at θ]". PASS.
- BEST_STEP §1 L23: L19 "a per-direction gain is a per-mode trust level → OWNER QUESTION (L23). Moments only (L23)". BG1 (L17) "in conditional expectation per step only, not the realised loss (Th 10; §8 L191)". PASS.
- T0 outcomes each have a consequence (L34): "C3 passes, C1 fails → M1 decides on the c(g)+cap grid … C3 fails at some k → … M1 reads the real-loss c(g) grid only, Stage D adds order k (O5) before any order-1 target is adopted. C1 passes → contradicts the scoring; INVESTIGATE before M1." Every combination falls under one branch (C3 fail dominates; C1 pass → INVESTIGATE). The limit (pair differs in m⁻) is stated (L33). PASS.
- No ranking of published optimizers; 0.1 is a disclosed interim fixed gain (L9 (c)). PASS.
R-H0p: PASS

### Rev-1.1 findings against the diff
- S-B1: FIXED (L9–L10, L19 BG4 main line, L40 estimator (i) on c(g), L41 fixed-c only as check, CHANGES 1).
- S-B2: FIXED (L33–L34 T0 at k = 60/100/300/500 before M1, candidates C1–C3, outcomes stated; L22 msegap_B "SCORED", "pending" gone).
- W-B1: APPLIED (L37–L39 three labels, L54 "each label ≤ 1 h"). W-B2: APPLIED (L63 "**Different:**"). W-B3: APPLIED (L10). W-B4: APPLIED (L36, L54 cite L415/L423). W-B5: APPLIED (L37–L38 "Pass marker `REPLAY OK`"; L36 "md5 of each saved file printed"). W3: APPLIED (L39 "F seed 31021 and batches 41000–41007 are also S5COMMON's; here they are disjoint …"). F-C1(a): APPLIED (item 12).

### R-H00 (decision value, precision, effort)
- Each outcome changes the design's gain choice: L9 options (a) c(g)+cap target with an estimator, (b) a corrected form, (c) fixed gain interim; T0 and M1 select among them (L34, L40). Consumers named: D4, D6, DERIV S2 (L9). PASS.
- Precision proportionate: L11 "g†_step to ±0.05 per state (or "unresolved"); the sign … at 2 SE"; L40 "unresolved if it spans more than 0.1" = ±0.05.
- Cost recomputed and correct: M1a 300 × 1085.3 F = 3.26e5 F × 1.51e8 = 4.9e13 (log L15 confirms 1085.3); M1b 300 × 253.4 + 100 × 248.9 = 1.01e5 F = 1.5e13; M1c 5 × 2 × 10 × 8 × 72 = 5.76e4 F + ρ̂ and diag G ≈ 6.0e4 F = 9.1e12; total 4.87e5 F ≈ 7.3e13 flops. Wall: 300 × 3.09 s ≈ 15.5 min (OH1v4MSE_theory.md L115–116); 400 × 0.7 s ≈ 5 min (OH1v4_theory.md L214); grid ≈ 5 min; each label far under 1 h (CHARTER L415); CPU stage < 20 min (L54). The excess over km3's 6.5e13 is explained (CHANGES 14: the CE k=300 save in M1b and the state's own ĝ_k in the grid).
- Effort medium, with reason (L12). PASS.
R-H00: PASS

### Row
- R-H0a–c / Needed? (L56–L59): present; R-H0a now names "the c(g)+cap target BG4 (the leading open item, MSEgap_theory.md L871)" (checked: L871 is the WHY-OPEN routed to BESTGAIN); R-H0b cites msegap_B as scored and lists what is not measured ("J̄(g) on a grid at a fixed state with shared m⁻"); R-H0c "D4 — not a dependency (its cells only cross-check)". PASS.
- R-H5: Lookups present (L61–L63); "Tried before: OH1 v4 (ppool), MSEgap A/B, OHCE, T6BIAS (bias readout), D4 rev 2.2"; "**Different:** the target is the per-step expected objective of the design's own step, with its scale c(g) and cap inside it; each approximation is isolated; the gain is varied at shared m⁻". The M1a replay repeats msegap_B_s5's trajectory "only for the extra saves" (L37). PASS (closed's delta decides R-H0c/R-H5 in its area).
- R-H6: theory cited (5W §10.3, Th 3, 5, Lemma 0(ii); DESIGN M3, O3–O5; ESTIMATORS E10–E12; BEST_STEP Th 9–10, §8); new mathematics to theory/inbox (L31, L62). Constants: 0.999 (owner-approved guard, CHARTER L391); ±0.05 / 0.1 interval and 2 SE (decision precision and E12 convention, disclosed); grid points, 8 batches, 32 probes, seed 31021 disclosed; fixed gain 0.1 interim, labelled (L9 (c), L66 "interim"). No decision rests on an underived constant presented as final. PASS.
- R-H8: predictions numeric with probabilities (L46–L51), [fact-based] marked; cost in flops and wall (L54). PASS (content: tmB's row).
- R-H10: Stage T login05 CPU thread-capped (L32); M1 via runq and the gate, emptiest login GPU (L36). PASS. WORDING W-C1: the RUN PLAN with the code must put a login-CPU smoke of each label's exact command first (R-H10 "A smoke test of the exact command first"; SWARM_SETUP §0c smokes on the login node), scored before GPU.
- R-H13: L36 "`bench/check_repro.sh` REPRO OK first". PASS.
- R-H14: new item; no loop. PASS.
- R-S3: one derivation fork, one CPU stage, three labels. PASS.
ROW: PASS

### What follows (no RUN lines: no BESTGAIN code exists in bench/)
After CONSOLIDATED: a gated code worker (fork of the active master, GATE: BESTGAIN) for the T0 CPU script, the M1 replay hooks (m⁻, signed ν_k, saves, md5 prints, REPLAY OK) and the grid (c(g) and fixed-c, GRID OK); cam's code audit; tmB's R-H1b trace; then RUN lines with a login-CPU smoke per label (W-C1). Stage D goes to theory/inbox, checked by a separate theory instance.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | the grid argmin of J̄(c(g)) and the set of grid points whose paired contrast with it is within 2 SE (E12 (b) crossed SE, 7 dof)
R-H00: PASS
SIGN gate=BESTGAIN role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=e3c4739cccf41c114516ba4cb2f2c210 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=BESTGAIN role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tmB row on e3c4739c; closed cm delta on e3c4739c; knowledge km3 delta on e3c4739c)

## Rev 1.3 — active delta (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: f2146c0 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md md5 ab1f5b52e3b19b4f1a55234d299364d3
Proposer: theory_admin:tm5 (not this fork). Rev 1.2 rows: active PASS (db828f9), closed PASS (fbd5bfb), knowledge BLOCK K4 (751dc21), theory tmB FAIL S1–S4 (fbe79e5). The structural changes touch the active area (cost class, labels, R-H00, R-H8, R-H10), so this is a delta row on the whole contract.

### CHANGES classification (1.2 → 1.3 diff read in full)
- Items 1–6 STRUCTURAL: agreed (design scale and cap per (g,b), M1c split into M1c/M1d; bracket + Pass 2; per-point ρ̂ and curvature gate; T0 SE + indeterminate; predictions; F-D1 Why rewrite now listed).
- Items 7–19 WORDING: agreed.
- Unlisted, WORDING (non-blocking): (a) L18 BG1 adds "A family best step (DESIGN §4 d_F), not the best step." (vocabulary, R-H1; improves); (b) L44 the s6 seed becomes a precondition of adoption ("A second seed (s6) is a new RUN label to propose before g†_step is adopted for D4/D6/DERIV") — this tightens the label per km3 W10 (item 15), so it is within item 15, not a new decision rule.

### R-H0p (whole contract)
- Decision object (L11): "c(g) is **the design's own scale and cap** as OH1 v4 forms them … η̂*(u(g)) = num/den … a noisy ratio estimate of O4's η* … capped at 0.999·ρ̂₃₂(u(g)) on the design's point set — MSE: the 256-sequence line-search pool plus the xsep set … CE: the batch … Both computed per (g, batch b)… The 1024 pool is only the scoring set (F)." The decision is on the design's own objects; oracle η* appears only as "the special case of a noiseless ratio, labelled so" (L20). PASS.
- Cap = an estimate of the edge of R, labelled: L20 "c = 0.999·ρ̂₃₂(u(g)) on the design's point set — the estimate of the edge of R (E10)"; 0.999 guard owner-approved (CHARTER L391). Capped steps: L40 "Cap-set evaluations in (i) are labelled; their decreases are measured, not order-1"; fixed-c points past the cap "labelled "left R or unclassified" (E10 item 5), reported, and excluded from the fit"; T0 cap-set caveat (L34). No step is called "inside R". PASS.
- Per-step causes first (CHARTER L426): L25–29 target → estimator → readout → code; the end/floor gaps are a labelled facts-based hypothesis (L23, §8 L191). No path-effect lead. PASS.
- No estimator taken for a theory quantity: ppool = Th 5's tr P/tr S target (L26); BG2 "Used only as the fixed-c check" (L19); per-direction gain → OWNER QUESTION (L20, BEST_STEP L23); moments only. BG1 "in conditional expectation per step only, not the realised loss" (§8). No ranking of published optimizers. PASS.
- T0 outcomes each carry a consequence (L35), acting only on resolved signs. PASS.
R-H0p: PASS.

### R-H00
- Decision (L9): (a) g†_step with a named estimator, (b) a corrected form, (c) a fixed gain (interim) — each is the gain choice D4, D6 and DERIV S2 use; T0's branches change M1's reading (order-1 vs real-loss grid), M1's bracket picks (a)/(b)/(c). Every outcome changes a pending choice. PASS.
- Precision (L12) ±0.05 per state, "unresolved" if the bracket spans more than 0.1 (L41): consistent.
- Cost recomputed from the contract's per-unit figures: M1a 300 × 1085.3 = 3.26e5 F; M1b 300 × 253.4 + 100 × 248.9 = 1.01e5 F; M1c J̄ 2 × 14 × 8 × 72 = 1.6e4 F + caps 24 × 8 × 2 × 850.4 = 3.27e5 F + η̂* 2e3 F ≈ 3.45e5 F; M1d caps 24 × 8 × 3 × 106.3 = 6.1e4 F + J̄ (2 × 14 × 8 × 3 × 72 = 4.8e4 F by the same count; the contract writes ≈ 2.4e4 F — W-D1 below, +2.4e4 F = +0.3% of total); diag G 3e2 F. Total ≈ 8.6e5 F (8.8e5 with W-D1) ≈ 1.3e14 flops. Matches. The difference from km3's 9.7e13 is explained in L55 ((ii) caps and Pass 2 not in km3's figure).
- Labels each < 1 h (CHARTER L415): M1a 300 × 3.09 s ≈ 15.5 min (OH1v4MSE_theory.md L115–116); M1b ≈ 5 min; M1c 384 caps × 2.4 s + J̄ ≈ 18 min; M1d ≈ 6 min. Margin to 1 h is ≥ 3× even if the 2.4 s/cap figure were off by 3×. PASS (W-D2: source the 2.4 s/evaluation).
- Effort medium with reason (L13). PASS.
R-H00: PASS

### Row
- R-H0a–c / Needed? (L57–L60): present; R-H0a "Not given: BG4 at the design's noisy scale and cap (the leading open item, MSEgap_theory.md L871)"; R-H0b "Not measured: J̄(g) on a grid at a fixed state with shared m⁻ and the design's own scale and cap"; R-H0c "NOT_DONE_BEFORE" with OH1/OH5 on hold, D4 "not a dependency (cross-check only)". Answers check against the rows on rev 1.2. PASS.
- R-H5: Lookups (L62–L64) with "**Different:** the target is the per-step expected objective of the design's own step, with its own noisy scale and its own cap inside it; each approximation is isolated; the gain is varied at shared m⁻." Re-runs stated as save-only (L38, L39). PASS.
- R-H6: theory cited (5W §10.3, Th 3, 5, 9, 10, 13, Lemma 0(ii); DESIGN M3, O3–O5, §4; ESTIMATORS E10–E12); new mathematics to theory/inbox at Stage D (L32, L63). Constants: 0.999 guard (owner, L391); grid {0,…,1} + ĝ_k and 0.025 refinement, 2 SE (E12), span 0.1 (= the decision's ±0.05), a ≥ 2·SE(a) curvature gate, 32 probes, 8 batches, F seed 31021 — disclosed; the decision rests on the bracket at its stated precision, not on any one grid value (refinement and the 2-SE set make the bracket independent of the coarse grid). Adoption is "preliminary until a second seed" (L44, L66); no final statement on an underived constant. PASS.
- R-H8: predictions numeric with probabilities (L46–L52), [fact-based] marked; cost in flops and wall (L55). PASS.
- R-H10: Stage T login05 CPU thread-capped (L33); M1 via runq and the gate, check_repro first, emptiest login GPU (L37). L37: "**Each RUN label starts with a login-CPU smoke of its exact command** (cut sizes, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`), scored before its GPU run." PASS. REQUIRED OF THE CODE (coordinator rule, 2026-11-30, after the D1 and D6 wrapper failures): each label's smoke must run the WRAPPER end to end on CPU (replay → grid chain through the run script exactly as the RUN lines call it, throwaway OUT path, repro stubbed only where the gate requires a GPU), not the Python entry point alone.
- R-H13: L37 "`bench/check_repro.sh` REPRO OK first". PASS.
- R-H14: new item; no move. PASS.
- R-S3: one derivation fork, one CPU stage, four labels; no more than the questions. PASS.
ROW: PASS

WORDING (non-blocking; for the next structural revision or the RUN-line note):
- W-D1: L55 M1d J̄ ≈ 2.4e4 F; by the count used for M1c (2 rules × 14 g × 8 b × 72 F per state) three states give ≈ 4.8e4 F; restate (total ≈ 8.8e5 F, still ≈ 1.3e14 flops).
- W-D2: L55 "384 cap evaluations × 2.4 s": cite the source of 2.4 s per MSE cap evaluation (a log line or timing), as for 3.09 s/step.
- W-D3: list in CHANGES the two unlisted wording edits above (BG1 family-best-step sentence; s6 as adoption precondition).

CARRIED: ab1f5b52e3b19b4f1a55234d299364d3 roles=closed | closed cm PASS on e3c4739c (fbd5bfb): rev 1.3's changes (design scale and cap per (g,b), grid bracket and refinement, per-point ρ̂ and curvature gate, T0 SE/indeterminate, predictions, wording) touch no repeat, closure, on-hold, history or baseline question; the replays stay save-only (L38–L39) and D4 stays cross-check only (L39, L60) as cm checked on 1.2
QUOTE: bs_optimizer/active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md | Cap-set evaluations in (i) are labelled; their decreases are measured, not order-1 (PERFLOP L30).
R-H00: PASS
SIGN gate=BESTGAIN role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=ab1f5b52e3b19b4f1a55234d299364d3 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=BESTGAIN role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=ab1f5b52e3b19b4f1a55234d299364d3 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tmB delta on ab1f5b52; knowledge km3 delta on ab1f5b52)

### What follows (no RUN lines: no BESTGAIN code exists in bench/)
After CONSOLIDATED: a gated code worker (fork of the active master, GATE: BESTGAIN) for bench/bestgain_save.py (read-only save hook: θ, m⁻, signed ν_k, v̂, Q, λ̂ history, T* windows, η, η̂*, design-point-set ρ̂₃₂, cap flag, xsep ids, md5 prints, REPLAY OK) and bench/bestgain_grid.py (c(g) grid with η̂* and design cap per (g,b), Pass 2, fixed-c check with per-point ρ̂, GRID OK), the T0 CPU script, and a run script whose CPU smoke runs the WRAPPER end to end per label; then cam's code audit; tmB's R-H1b trace; then RUN/PLAN/PASSMARK lines and the active RUN-call.

## Active delta on rev 1.4 (am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: e7f91d5 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md md5 823d8b5f5dfe6a346a58260072e2529d
- CHANGES vs diff (rev1.3→1.4): every hunk is covered. Item 1 STRUCTURAL (S2′: Pass 2 at 0.05 across the Pass-1 bracket, Pass 3 midpoints at 0.025, stop at bracket ≤ 0.05, cap 3 passes, ≤ 22 g; re-priced; L50 prediction restated). Items 2–11 WORDING: (ii) whole-g exclusion, vertex-SE first-order label, "non-unimodal" definition, CE cap = xsep root test, J̄ count, md5s in provenance, cost lines, 2.42 s labelled estimate, rev-1.3 unlisted edits listed, header/effort/Labels. Effort line "≈ 51 min" (L13) and Labels line (L67) are listed under items 6/11. No unlisted or misclassified change.
- Bracket arithmetic checked: widest Pass-1 bracket (0.47, 1) is 0.53 wide; 0.05 spacing gives ≤ 10 points and a Pass-2 bracket ≤ 0.1; two midpoints give ≤ 0.05. ±0.05 reachable for any argmin in [0, 1]; S2′ answered in form (tmB judges substance).
- Cost recomputed: M1c J̄ 32×8×2×72 = 3.69e4 F, caps 32×8×2×850.4 = 4.35e5 F, total ≈ 4.74e5 F; M1d J̄ 5.53e4 F, caps 8.16e4 F, ≈ 1.37e5 F; all ≈ 1.04e6 F × 1.51e8 = 1.57e14 flops. Times: M1c 512 × 2.42 s + 1.8 min ≈ 22.4 min; 2.42 s = 850.4 F × (3.09 s / 1085.3 F) = 2.42 s; M1d 1.37e5 F × 2.77 ms/F ≈ 6.3 min. Matches the contract.
- R-H0p: PASS. The decision stays on the design's own c(g) (η̂* and cap per (g, b)), the cap labelled the estimate of the edge of R, cap-set decreases measured and labelled, fixed-c points past ρ̂₃₂ labelled "left R or unclassified" and excluded as whole g (no selected-subset mean), the refinement is a grid rule with no fit across the kink, the vertex SE is labelled first order with its gate. No estimator is taken for a theory quantity; no partial sum or per-step-to-trajectory claim; §8 respected.
- Decision value (R-H00) PASS. Decision unchanged (gain target and estimator for D4, D6, DERIV S2); the third pass is what makes the stated ±0.05 precision reachable at the predicted MSE k=300 argmin; worst-case +2.7e13 flops (+20%) is in proportion. Effort medium.
- R-H10: PASS. Four labels M1a 16 / M1b 5 / M1c 23 / M1d 7 min, each < 25 min, well inside the ≤ 1 h login-GPU class (CHARTER L415); runq + gate, check_repro first, emptiest login GPU (L423), a login-CPU smoke of each exact command first (wrapper end to end, coordinator rule 2026-11-30). The 2.42 s/cap is an estimate measured in M1c's smoke and first GPU state before the second state runs: a stated check, not a risk to the 1 h class (2× error → M1c ≈ 43 min).
- R-H8: PASS. Predictions restated for the 3-pass rule (L50: resolved at both MSE states 50%, limit now the 2-SE union); fact-based items marked [fact-based: msegap_B]; cost in flops and wall.
- Other row items (R-H0a–c, R-H5, R-H6, R-H13, R-H14, R-S3): unchanged from the rev 1.3 PASS (f505382); no change touches them.
- Carry: closed — no change touches repeat, closure, hold or history (refinement count, labels, cost, wording) → carries (cm PASS on e3c4739c, carried at ab1f5b52). Knowledge — the new numbers are arithmetic on inputs km3 verified at aa9cf52 (850.4 F, 106.3 F, 72 F, 1085.3 F/3.09 s, 0.7 s per 253 F step); recomputed above and they match; the one derived figure (2.42 s) is labelled an estimate to be measured; K-W11–K-W13 are km3's own items applied → carries.
CARRIED: 823d8b5f5dfe6a346a58260072e2529d roles=closed,knowledge | closed cm (PASS e3c4739c, carried at ab1f5b52) and knowledge km3 (PASS ab1f5b52, aa9cf52): rev 1.4 changes the refinement pass count (S2′), cost lines recomputed from km3-verified inputs (checked here), and wording; nothing touches repeat/closure/hold/history or a new sourced fact
QUOTE: bs_optimizer/active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md | Stop as soon as the bracket is ≤ 0.05 wide; hard cap 3 passes, ≤ 12 extra g per state (≤ 22 g in all).
R-H00: PASS
SIGN gate=BESTGAIN role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=823d8b5f5dfe6a346a58260072e2529d runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=BESTGAIN role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=823d8b5f5dfe6a346a58260072e2529d items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tmB delta on 823d8b5f)

## Consolidation on rev 1.4 (active_admin:am4 fork, 2026-11-30)
Carry chain checked against gate_check.py v6 rev4 L738–760: closed's ROW PASS on e3c4739c (BESTGAIN_closed.md L190) — rev 1.2 CONTRACT-named (L112), am4 active SIGN on e3c4739c (L159, L161); knowledge's ROW PASS on ab1f5b52 (BESTGAIN_knowledge.md L195) — rev 1.3 CONTRACT-named (L166), am4 active SIGN on ab1f5b52 (L209, L211); CARRIED 823d8b5f roles=closed,knowledge (L229) followed by am4 SIGNs on 823d8b5f (L232, L234); theory theory_admin:tmb ROW PASS on 823d8b5f (BESTGAIN_theory.md L308), signer ≠ AUTHOR (theory_admin:tm5).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=BESTGAIN role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=823d8b5f5dfe6a346a58260072e2529d items=R-H00
CARRY-TO-RUN-NOTE: tmB W9 (state "not resolved to ±0.05" in words when the 3-pass cap binds); km3 K-W12 (CE cap = root test over each batch's own xsep rows, oh1.py L136, L995 — code audit point) and K-W13 (bestgain_save.py, bestgain_grid.py print their md5s in provenance); tmB W8 (trace which radius the CE runs used; CE log has no cap-pool flag); 2.42 s per cap is an estimate, measure in M1c's smoke and the first GPU state; active W-C1 (each RUN label preceded by a login-CPU smoke that runs the wrapper end to end, coordinator rule); then gated code worker → cam → tmB R-H1b → RUN lines.

## RUN lines (active_admin:am4 fork, 2026-11-30, after install 6974561, code_r16)
RULES_AT: 7d8eaea HEAD: a870142 FRAME_DIFF: read (CHARTER/SWARM_SETUP owner rules of 2026-11-30: restart line ~400k, GPU node rule, one theory admin, self-dependent estimates flag-then-judge; none changes BESTGAIN's RUN lines)
Install check: bench/bestgain_t0.py 96d9e565, bench/bestgain_save.py 109dd186, bench/bestgain_grid.py 109620eb, bench/run_bestgain.sh 13103a6e (mode 755), bench/wrap_common.sh 7cf5f346 = $SCRATCH/hn_logs/held/BESTGAIN/code_r16/MD5SUMS (cam CODE PASS on r16; post-install CODE SIGN pending).
PRE-RUN: bestgain_t0 | login CPU, outside the gate (no runq): YDEV=cpu YLOSS=mse ./run_bestgain.sh t0 $SCRATCH/hn_logs/bso_BESTGAIN/t0 | pass "BESTGAIN OK" (T0 DONE, T1 DONE); runs before the gated plan; its SCORED line and RUNS row are written before bestgain_replay_mse starts.
RUN: bestgain_replay_mse | YDEV=cuda YLOSS=mse YSEED=5 ./run_bestgain.sh replay_mse $SCRATCH/hn_logs/bso_BESTGAIN/states_mse
RUN: bestgain_replay_ce | YDEV=cuda YLOSS=ce YSEED=5 ./run_bestgain.sh replay_ce $SCRATCH/hn_logs/bso_BESTGAIN/states_ce
RUN: bestgain_grid_mse | YDEV=cuda YLOSS=mse YSEED=5 ./run_bestgain.sh grid_mse $SCRATCH/hn_logs/bso_BESTGAIN/states_mse $SCRATCH/hn_logs/bso_BESTGAIN/grid_mse
RUN: bestgain_grid_ce | YDEV=cuda YLOSS=ce YSEED=5 ./run_bestgain.sh grid_ce $SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a1 $SCRATCH/hn_logs/bso_BESTGAIN/grid_ce
PLAN: bestgain_replay_mse > bestgain_replay_ce > bestgain_grid_mse > bestgain_grid_ce
PASSMARK: bestgain_replay_mse | BESTGAIN OK
PASSMARK: bestgain_replay_ce | BESTGAIN OK
PASSMARK: bestgain_grid_mse | BESTGAIN OK
PASSMARK: bestgain_grid_ce | BESTGAIN OK
RUN NOTE (carry items that bear on running):
- Lane: the swarm's one GPU node (login01 now; owner GPU-node rule), after S5COMMON's readout. Per-label times from contract rev 1.4 L55: replay_mse ≈ 16 min, replay_ce ≈ 5 min, grid_mse ≈ 23 min worst case, grid_ce ≈ 7 min; each < 1 h (CHARTER L415). check_repro runs in the lane first.
- Stop markers: any INVESTIGATE line (wrapper exit 8), "NONFINITE <n>" with n ≥ 1 (exit 8), exit 6 (python step failed or GPU busy; GPU busy leaves nothing written and is retryable on the same path), exit 3 (refused, nothing written), exit 5 (provenance changed), and the gate's own stop tokens.
- Cap wording (cap2 ruling, tm5 confirmed by tmB): contract rev 1.4 L20/L34 "min(η̂*, cap)" is a misdescription; the design's cap is two-sided, c = sign(η̂*)·min(|η̂*|, 0.999·ρ̂₃₂(u(g))), η̂* = num/den if den > 0 else 0 (oh1.py L119, L1069, L1075–1078), as the code computes; per state the code prints the counts of η̂* < 0 cells and "cap-set (lower)" cells.
- T0 shared pool (tm5, WORDING): T0's predicted order-1 decreases are computed on the same 1024-sequence pool as the measured signs; every measured contrast is ≥ 8 SE, so the shared pool cannot flip a resolved sign.
- tmB W8: the CE log carries no cap-pool flag; the code traces which radius the CE runs used (CE cap = root test over each batch's own xsep rows, km3 K-W12; oh1.py L136, L995). tmB W9: when the 3-pass cap binds first, the outcome is "not resolved to ±0.05".
- km3 K-W13: the three new scripts print their md5s in each run's provenance.
- 2.42 s per MSE cap evaluation is an estimate (850.4 F at M1a's logged 3.09 s per 1085.3 F step), measured in grid_mse's first GPU state.
- W-C1: each label's CPU smoke ran through the wrapper end to end (held/BESTGAIN/smoke_r16/REPORT.md).
- Labels: seed 5, 1 bench, preliminary; capped steps are "cap-set (at 0.999·ρ̂₃₂, estimate; may have left R)", never "inside R"; results conditional on the ppool gain path where noted.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md | Expected effort: medium — one derivation fork, a CPU sign test (< 20 min), and four gated login-GPU labels each < 1 h
R-H00 RUN-CALL: PASS. The installed code is cam's CODE PASS r16; the RUN lines are the contract's M1a–M1d labels in order; runs= binds them with the PLAN and PASSMARK lines. ROW and CONSOLIDATED (am4 on 823d8b5f, after CARRIED closed,knowledge) stand; am4 is the only active signer.
SIGN gate=BESTGAIN role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=823d8b5f5dfe6a346a58260072e2529d runs=d6cb3b0f21e3a6d6f004c834a57ce69e items=R-H00

## Rev 1.5 binding (am4-proposer fork, 2026-11-30): authorship adoption, owner option 1 (CHARTER appendix 832f5a5)
RULES_AT: 7d8eaea HEAD: 832f5a5 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md md5 5e347ae80e10ab001c77727d0bf14811
AUTHOR: active_admin:am4-proposer (fork)
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
Proposer note: rev 1.5 = rev 1.4 (823d8b5f) verbatim except the header author line, the Status line's theory-row/author note, and a CHANGES entry "authorship only, content unchanged". Not signed here; tm5 audits the theory row; closed and knowledge expected to carry via a CARRIED line (authorship touches no area), then a separate am4 fork signs the current version.

## Active row on rev 1.5 (am4 fork; authorship adoption, owner option 1, CHARTER appendix 832f5a5)
RULES_AT: 7d8eaea HEAD: 6ee4148 FRAME_DIFF: read (CHARTER/SWARM_SETUP owner rules of 2026-11-30; none touches BESTGAIN's content)
Diff check: rev 1.4 (823d8b5f) vs rev 1.5 (5e347ae8) differ only in L1 (header author line), L2 (Status line's theory-row/author note) and the new CHANGES entry (L82-84, "authorship only, content unchanged"). Every other line is verbatim. Classification: AUTHORSHIP/WORDING; no STRUCTURAL change.
R-H0p on the whole contract: PASS. Content identical to rev 1.4, which passed R-H0p (am4, 7188caa): design's own scale and two-sided cap2 (oh1.py), cap-set labelled, no theory object as a design choice, no ranking as result, per-step causes first.
Gate carry: installed gate_check.py (258390b) carried_ok() accepts any role except active (L997-1000), and the code note's CODE SIGN is checked against the contract md5 via carried_ok (L1031). So code can be carried. RUN lines embed no contract md5 (runs d6cb3b0f unchanged); the installed run_bestgain.sh pins rev 1.4, which stays committed and is byte-identical in body to rev 1.5. Theory is NOT carried: per the owner, tm5 audits the theory row on 5e347ae8.
CARRIED: 5e347ae80e10ab001c77727d0bf14811 roles=closed,knowledge,code | authorship only, content unchanged (owner option 1); RUN lines embed no contract md5; code pins byte-identical rev 1.4 (823d8b5f, committed)
QUOTE: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md | Expected effort: medium — one derivation fork, a CPU sign test (< 20 min), and four gated login-GPU labels each < 1 h
R-H00 RUN-CALL: PASS. Rev 1.5's content equals rev 1.4's. The RUN lines above (runs d6cb3b0f) are the rev 1.4 RUN PLAN, unchanged.
RUN NOTE (added): the installed code pins contract rev 1.4 (823d8b5f; run_bestgain.sh CONMD5/CONTRACT, wc_check_contract), which is byte-identical in body to rev 1.5 (5e347ae8). The pin stays valid because rev 1.4 remains committed; no code change.
R-H00: PASS
SIGN gate=BESTGAIN role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=5e347ae80e10ab001c77727d0bf14811 runs=d6cb3b0f21e3a6d6f004c834a57ce69e items=R-H00,R-H0p
ROW: PASS
SIGN gate=BESTGAIN role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=5e347ae80e10ab001c77727d0bf14811 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5 on 5e347ae8; closed, knowledge and code carried)

## Consolidation of rev 1.5 (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: d2eaca1 FRAME_DIFF: read (CHARTER/SWARM_SETUP owner rulings since 7d8eaea: restart line, node rule, one theory admin, self-dependent estimates flag-then-judge; none changes this contract's rows)
Binding check under the installed gate (258390b): theory = theory_admin:tm5 ROW PASS on 5e347ae8 (BESTGAIN_theory.md L371, committed d2eaca1); active = am4 R-H00 PASS (runs d6cb3b0f) and ROW PASS on 5e347ae8 (L287, L289), after CARRIED L282; closed = cm ROW PASS on e3c4739c (BESTGAIN_closed.md L190), carried by CARRIED L206 (ab1f5b52), L229 (823d8b5f), L282 (5e347ae8), each CONTRACT-named with a later active SIGN on its md5; knowledge = km3 ROW PASS on ab1f5b52 (BESTGAIN_knowledge.md L195), carried by L229 and L282; code = cam CODE PASS on 823d8b5f (BESTGAIN_code.md L131, runs d6cb3b0f), carried by L282 (rev 1.5 = rev 1.4 content; RUN lines embed no contract md5).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=BESTGAIN role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=5e347ae80e10ab001c77727d0bf14811 items=R-H00
CARRY-TO-RUN-NOTE (tm5 theory row on 5e347ae8, wording; applied in the RUN note / next revision, never a round):
- W-T1: the scale's denominator is read on the xsep sequences, not the batch subset the text names.
- W-T2: L20/L34 read c = sign(η̂*)·min(|η̂*|, 0.999·ρ̂₃₂(u(g))), the two-sided cap2 (oh1.py L119, L1075–1078), not min(η̂*, cap).
- W-T3: T0's predicted decreases are computed on the same 1024 pool the measured signs came from; every measured contrast is ≥ 8 SE, so a resolved sign cannot flip.
- W-T4: state the replay tolerance for M1b (CE) and M1a (MSE): bestgain_save.py compares the replay JSON to the reference JSON via mse_gap_onestep.replay at 1e-6 relative on every held-out point and every step's η, η*, ρ̂²⁴, ρ̂³², g up to KSTOP (300 MSE/CE a1; 100 CE a2). Before a REPLAY DIFFERS stops M1a/M1b, apply the D1 path-vs-object rule (D1_theory.md ruling): classify the difference as cross-path last-bit amplification or an object/restore fault before treating it as a bug.
- W-T5: cite theory/MEMORY_GAIN.md §11 for Stage D.
- W-T6: the T6BIAS cause is answered (CE bias −0.0017, not the cause of the early fixed-gain lead; T6BIAS ended 1068d83).
RISK (W-T4, for the coordinator before launch): the references (bso_OH1_v4_mse/mse_s5_a1.json a0bf2041; bso_OH1_v4_ce/ce_s5_a1.json 9827064c, ce_s5_a2.json 2f8618a8) were produced on compute node 62320085; the replay runs on login01's GPU. Evidence: msegap_B_s5 (login03) replayed mse_s5_a1 to 1e-6 but only over k ≤ 50 (node/msegap_B_s5.log L84); no cross-path replay of these trajectories to k = 300, and none of the CE references, is on record. A REPLAY DIFFERS at large k is therefore possible (D1-class), and would stop M1a/M1b by design; the run note's W-T4 line governs the diagnosis.

RE-SIGN (gate v6 rev7 carried= form; active_admin:am4, 2026-11-30, prepared at repo HEAD 1dc72c0): same verdicts and items as the last am4 SIGNs on this note's current contract, re-written by rev7 node/sign.py with carried= matching the note's last CARRIED line; no audit content changed.
SIGN gate=BESTGAIN role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=5e347ae80e10ab001c77727d0bf14811 runs=d6cb3b0f21e3a6d6f004c834a57ce69e carried=closed,knowledge,code items=R-H00,R-H0p
SIGN gate=BESTGAIN role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=5e347ae80e10ab001c77727d0bf14811 carried=closed,knowledge,code items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=BESTGAIN role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=5e347ae80e10ab001c77727d0bf14811 carried=closed,knowledge,code items=R-H00
