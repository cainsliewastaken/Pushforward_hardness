# LSORD — theory audit, rev 1 (theory dispatcher fork, job 20261214-003545_LSORD_audit_b8f1, 2026-12-14)

HEAD: f0220de
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 9983828d5ef33f01e2fbda98682e9263 (verified)
VERDICT: BLOCK (two items, both minimal: M1 decision rule at cap-set states, M2 one missing CE arm)
Read: the contract whole; theory/THEORY.md §0, §2.4, §2.6, §5 (5.11–5.13a), §8; bench/oh1.py (cap, jvp scale, line_min; v2 lines at 8b899a1 by grep); bench/mse_gap_onestep.py onestep; bench/bestgain_grid.py grid_state (head); knowledge DF24, DF49; `bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json` (read on CPU). No run, no GPU, no commit.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | "keep": Z ≤ −2 SE, or all batches give identical scales (cap-set) with δ > 0.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | Two code differences other than order, both counted
QUOTE: bs_optimizer/theory/THEORY.md | Raise the scale's order

## Findings

**M1 (must). The decision rule returns a verdict from line-search rounding at cap-set states.**
`line_min` (bench/oh1.py L648–L673) does not return `top` when the loss falls all the way to the cap. Its bracket is [0.794·top, top] and after 25 golden steps it returns the midpoint, top·(1 − about 6e-7). The jvp arm is clipped to exactly `top`. So at a cap-set state η_k ≠ η1 by 6e-7 relative, on every batch with the same sign. D is then a tiny negative number whose SE is tiny in the same proportion: its ratio to SE is that of the directional derivative over F, which is large (at MSE k = 60 the saved step change is −2.14 with SE 0.026). The state reads D ≤ −2 SE, and the per-loss rule (contract L57) lets that veto "raise". With exact equality instead (Z = D = 0, SE = 0, δ = 0), "raise" (0 ≥ 2·0 twice) and "keep" (0 ≤ −2·0) both hold. MSE k = 60 is cap-set for both directions in the saved data (u_c: η* = 0.0194 against a cap of 0.0066) and so is u_c at k = 100 (0.077 against 0.048), so this is the expected case, not a corner.
Fix: when the line search's argmin is the end point and the returned η ≥ top·(1 − 1e-5), set η_k = top; a batch with |η_k − η1| ≤ 1e-5·top is "same step", with Δ_k − Δ_1 = 0 exactly. A state whose batches are all "same step" reads "keep" for δ > 0 and "same" for δ = 0 (not a "raise", not a veto).

**M2 (must). On cross-entropy the contrast does not isolate the order.**
η1 (jvp) minimises the Gauss–Newton quadratic of cross-entropy (Theorem 2.4; bench/oh1.py L1039–L1063: den = Σ p·z1² − (Σ p·z1)²). The line arm at order k minimises the exact softmax cross-entropy of z0 + Σ_{j≤k} η^j z_j (`batch_loss_grid`). The two differ in the loss model as well as in the order, a third difference the contract does not count (L29). Proposition 5.13 compares order k with order k + 1 of one scale rule. A CE "raise to 2" could come entirely from reading the exact softmax on the order-1 outputs, which needs no further series term, so the design decision (pay for order 2 or not) would not follow.
Fix: add the arm "line at k = 1" on CE (`line_min` on zs[:2]; loss evaluations only, no new series). Decide the order on CE by Δ_k against the k = 1 line arm, with δ_k counted from it; report jvp against k = 1 line as its own line. On MSE the two coincide (check E2), so nothing changes there.

**N1 (note). Which verdict is the per-loss one.** δ is read twice (L55) but the per-loss rule (L57) names one verdict. State that there is one per δ reading (δ = 0 for designs computing K = 32 every step; δ_k for carried caps), and when several k pass, take the largest Δ_k/(1 + δ_k) (Proposition 5.11's ratio).

**N2 (note). CE radius wording.** L23 says the CE order-k line model has no radius guarantee. Theorem 2.6's caveat is about expanding the loss itself in η. The code's model keeps the softmax exact and truncates only the outputs, so it converges inside ρ(u) by continuity of the loss. It is still a truncation at order k.

**N3 (note). Keys.** The code prints the four quantities below with exactly these keys, the value last on the line.

## Rubric, theory row
- R-H0p PASS: every order is labelled a truncation and a design choice (L8); caps are estimates and no step is called inside R (L45); no reference is a bar; no end-loss reading; one step only.
- R-H0a PASS: Proposition 5.13 gives the rule, the shortfall it needs is open (§9, O4-a), so the contrast is measured. The expected step cost is in the rule as 5.11 states it: Δ_k > (1 + δ_k)·Δ_1.
- R-H00 PASS with M1: the decision (order 1 or order k for the line scale) is named with its precision.
- R-H1 / R-H1b: num = −a1, den = uᵀGu and the MSE line objective agree with Theorems 2.4 and 2.6 (batch estimates, raw residual); FAIL on CE (M2). E2 checks the MSE identity.
- R-H2 PASS: ρ̂32 (pool ∪ batch on MSE, batch on CE per F21) and ρ̂24 labelled estimates; the 0.999 guard is on the estimate. R-H2a PASS: K = 32 root test on coefficients already needed. R-H2b N/A (no run).
- R-H3 PASS: k is a parameter (2 decides, 4 and 8 by the same rule). R-H6 PASS: δ constants disclosed; a k = 2 verdict that depends on 0.18 against 0.13 is "indeterminate".
- R-H7 PASS. R-H8: predictions below. R-H11 PASS: seed 5 only, labelled preliminary. R-H14 PASS: no earlier state.

## Predictions (before any run; valid for a revision that makes the two fixes)
Basis. The theory does not decide the sign or size of the order-1 to order-2 difference at these states (§9, O4-a). What it gives: for η ≪ ρ(u) the order-2 model adds the leading dropped term a_2η², so its minimiser is nearer the line optimum when the batch a_2 is informative (not a theorem: a_2 is read from the raw batch residual); and at a cap-set state both orders take the same step. Facts: DF24 and its onestep.json (MSE k = 60, u_c: η* = 2.9 × cap; k = 300, 500: caps do not bind, η*/ρ̂ ≤ 0.13), DF49 and DF50 (end losses only; they do not fix a per-step sign).
- MSE k = 60, u_c: the order-2 step is at the C-des cap on most batches.
- MSE k = 300, 500 under C-arm: caps do not bind, so C-arm equals C-des there up to η1 < 0 batches, and D ≥ 0 (weak; the batch a_2 is noisy).
- Raising is not supported per loss: at most one state of each loss says "raise" for k = 2, under either δ reading (MSE: two of four states are cap-set for u_c, and the other two have η ≪ ρ, where order 2 moves the scale little; CE: no theory basis either way, low confidence).

PREDICT: lsord_mse | CAPFRAC k=2 Cdes uc k=60: | 0.8 1.0 | LSORD_theory
PREDICT: lsord_mse | D k=2 Carm uc k=300: | 0 inf | LSORD_theory
PREDICT: lsord_mse | D k=2 Carm uc k=500: | 0 inf | LSORD_theory
PREDICT: lsord_mse | NRAISE k=2 Cdes delta0 mse: | 0 1 | LSORD_theory
PREDICT: lsord_mse | NRAISE k=2 Cdes deltak mse: | 0 1 | LSORD_theory
PREDICT: lsord_ce | NRAISE k=2 Cdes delta0 ce: | 0 1 | LSORD_theory
PREDICT: lsord_ce | NRAISE k=2 Cdes deltak ce: | 0 1 | LSORD_theory

# LSORD — theory audit, rev 2 (theory dispatcher fork, job 20261214-004328_LSORD_audit_2999, 2026-12-14)

HEAD: c7041d8
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d6e6765a2536e2b23fd6616009552dd7 (verified)
VERDICT: PASS (both must items of rev 1 are fixed; three notes, none blocking)
Read: the rev 2 contract whole; bench/oh1.py line_min (L648-L673) and the jvp scale (L1030-L1085); theory/THEORY.md §2.4, §2.6, §5.11b-5.13a, §8, §9. No run, no GPU, no commit.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | A batch with |η_k − η_L1| ≤ 1e-5·top is "same step"
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So the order is decided between line arms only: order k against the line arm at k = 1
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | keep order 1 if no state says "raise" ("same" states included)

## Rev 1 items
- M1 fixed (L43, L58): a line scale within 1e-5 of top is set to top, and equal steps give differences that are exactly 0. line_min returns the last bracket midpoint when the minimiser is the end point, about top·(1 − 6e-7), inside the threshold; its interior precision, about 3e-6 relative, is inside it too.
- M2 fixed (L29-L30, L42): the decision compares line arms only, so the loss model, the sign of η and the cap are shared, and only the order differs.
- E2 is consistent with the code: for η1 < 0 the loss rises along the whole grid and line_min returns exactly 0.
- δ_4 = 0.45, δ_8 = 1.07 and the 0.13 series-only value reproduce from 5.13a with a = 1/12 and a step of 3.88 × 4.14 F.

## Notes (not blocking)
- N4 (for the code audit, R-H1b). Veto at all-same states. L59 reads "none has D ≤ −2 SE". At a state whose batches are all "same step", D = 0 and SE = 0, so a literal D ≤ −2·SE is true, at δ > 0 ("keep") as at δ = 0 ("same"). D = 0 is not a negative difference (L58 says so for "same"): the code vetoes only when D < 0 and D ≤ −2 SE.
- N5. The per-loss rule is applied once per δ reading, and the two verdicts are reported side by side. If several k give "raise", report the k with the largest Δ_k/(1 + δ_k) (Proposition 5.11's ratio). A loss whose states are all "indeterminate" reads "keep order 1" as a default for the designs; it is not evidence that order 2 adds nothing (R-S2).
- N6. The harness prints the metric keys of the rev 1 PREDICT lines, value last on the line.

## Rubric, theory row
- R-H0p PASS: orders are labelled truncations of the scale rule (L8); caps are estimates, no step is called inside R (L48); no reference is a bar; one step only, no end-loss reading.
- R-H0a PASS: Proposition 5.13 gives the rule; the shortfall it needs is open (§9, O4-a), so it is measured.
- R-H00 PASS: decision, precision and effort named (L11-L13).
- R-H1 / R-H1b PASS: num, den and line objective agree with Theorems 2.4 and 2.6 as batch estimates; the CE jvp against line difference is named and kept out of the decision.
- R-H2 PASS (ρ̂ labelled estimates, 0.999 guard on the estimate). R-H2a PASS. R-H2b N/A (no run). R-H3 PASS: k is a parameter. R-H6 PASS: δ constants disclosed, with the 0.13 alternative. R-H7 PASS. R-H11 PASS: seed 5, preliminary. R-H14 PASS: no earlier state.
- R-H8 PASS: the eight rev 1 PREDICT lines above stand unchanged for rev 2 (the CE count is now against the line arm at k = 1; the basis there is unchanged: the theory does not decide it, low confidence). They are not repeated here.

# LSORD — scoring (theory dispatcher fork, job 20261214-023352_LSORD_score_judgement_e366, 2026-12-14)

SCORED: lsord_smoke | contract L75 smoke and its checks E1–E3 (L51–L53); no PREDICT line names this label | exit 0, LSORD RUN OK, PROVENANCE UNCHANGED, no INVESTIGATE line, set overlaps all 0; E1 k=60 u1 rel: ρ̂24 1.7e-15, ρ̂32 3.6e-15, η* 8.5e-4 (bound 1e-3); E2 passed on u_c and u1, 0 batches by the same-step threshold only (node/lsord_smoke.log L12–L14, L37, L61–L64) | held | check | CPU smoke, 1 state, 2 batches, F 64, no verdict (L61); the eight predictions belong to lsord_mse and lsord_ce and none is scored from it

# LSORD — scoring of lsord_mse (theory dispatcher fork, job 20261214-030719_LSORD_score_judgement_4152, 2026-12-14)

Run: node/lsord_mse.log (md5 fa13aac3), 1 seed, preliminary. Wrapper exit 5 (PROVENANCE CHANGED): 8 install commits for other tasks touched bench/ during the run; the files the run lists (run_lsord.sh, wrap_common.sh, lsord_onestep.py, oh1.py, bso.py, yardstick_seq.py, series.py, rootR.py, repro_ok.sh, gate_check.py, check_repro.sh, runq.sh) and the contract have no diff between start 13edff0 and end 16ac3d0. LSORD OK (L218), E1 and E2 passed, no INVESTIGATE line. Scored on that basis.

SCORED: lsord_mse (CAPFRAC) | CAPFRAC k=2 Cdes uc k=60 in [0.8, 1.0] | 1 (log L212) | held | u_c is cap-set on every batch at k=60; all line arms take the same step
SCORED: lsord_mse (D k=300) | D k=2 Carm uc k=300 in [0, inf] | -6.89937e-05, SE 6.5e-05 (L213, L133) | missed | 1.1 SE below 0, indeterminate by the contract's 2 SE rule; cause as for k=500
SCORED: lsord_mse (D k=500) | D k=2 Carm uc k=500 in [0, inf] | -5.99524e-05, SE 1.9e-05 (L214, L179) | missed | 3.2 SE below 0; cause: target (below)
SCORED: lsord_mse (NRAISE delta0) | NRAISE k=2 Cdes delta0 mse in [0, 1] | 0 (L215) | held | states same, same, indeterminate, indeterminate (L206)
SCORED: lsord_mse (NRAISE deltak) | NRAISE k=2 Cdes deltak mse in [0, 1] | 0 (L216) | held | states keep, keep, keep, indeterminate (L207)

## The two misses (cause: target)
- The sign was argued from "order 2 is nearer the line optimum" (rev 1, Basis). That is not what D reads: D is the mean decrease on F over noisy batch scales, whose target is s* (THEORY, Proposition 5.10 and its corollary), not the minimiser of one batch's line model.
- CPU read of the run's own bso_LSORD/mse/lsord_mse.pt (post hoc, no new run). At one state u and F are fixed, so the F-mean decrease is one function of the step size; a quadratic L*eta - Q*eta^2/2 [truncation: order 2 in eta] fitted to all (eta, F-mean decrease) pairs of u_c has max residual 6.4e-05 (k=300) and 3.2e-05 (k=500). The multiplier on the order-1 batch scales that maximises the mean decrease is c* = (L/Q)*mean(eta_L1)/mean(eta_L1^2): 0.94 at k=300 and 0.49 at k=500. The order-1 steps are already longer than that.
- Order 2 lengthens them: eta_L2 > eta_L1 on 62 of 64 batches at k=300 (shorter on 2) and 51 at k=500 (shorter on 2, the rest equal); means x1.038 and x1.022. Lengthening a step already above c* lowers the mean decrease, so D < 0 (corollary of Proposition 5.10, item 3).
- Scope: this states why D has its sign at these two states. It says nothing about which order's model is closer to the batch's line loss, and it gives no predictable estimate of s* (still open, Proposition 5.12).

MISS-ROUTED: lsord_mse | no task: sign explained from the run's own saved scales and F decreases (batch scales above c*, order 2 lengthens them; corollary of Proposition 5.10); k=300 is also inside 2 SE

# LSORD — theory audit, rev 3 (theory dispatcher fork, job 20261214-050144_LSORD_audit_d55c, 2026-12-14)

HEAD: 763ab69
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 5ae6957913da717b90930fc18e4a5ed2 (verified)
VERDICT: PASS (three notes, none blocking)
Read: the rev 3 contract whole; bench/run_lsord.sh and wrap_common.sh (provenance scope); lsord_onestep.py imports, state_verdict and resolved_neg; knowledge/facts/DF69.md; bso_LSORD/mse_wrap/provenance.txt (end). No run, no GPU, no commit.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | This revision changes no scale, state, threshold or rule.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | in place of all of `bs_optimizer/bench`
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | So `lsord_mse` is not rerun.

## Checked
- The run's files have no diff 13edff0..16ac3d0; the other changed files are outside the run's import closure (lsord_onestep -> oh1 -> yardstick_seq, series, rootR, bso; soap.py pinned). The new WC_SCOPE covers that closure. MSE output md5 9a972385 / be6b7aff as stated; DF69 carries the verdicts stated.
- Rev 2 note N4 is handled in the code: the veto uses resolved_neg, which requires D < 0, so an all-"same" state (D = 0, SE = 0) does not veto.

## Notes (not blocking)
- N7 (reading of "keep order 1" on MSE, repeats N5). On u_c the states k = 60, 100 are cap-set on every batch, so D = 0 there by construction; k = 300, 500 are indeterminate under the primary cap. "Keep order 1" is the rule's default for the designs; it is not evidence that order 2 adds nothing, and on MSE it says nothing for a state where the cap does not bind and eta is near rho.
- N8. The MSE miss (D under C-arm at k = 300, 500) was routed to the batch scales lying above the F-decrease maximiser (Proposition 5.10's corollary, post hoc, 1 seed). On CE the same mechanism can set the sign of D; the CE verdict is then a statement about these batch scales at batch 32, not about which order's line model is closer to the batch's line loss.
- N9. The wrapper change (WC_SCOPE, CONMD5) is code, for the code audit.

## Rubric, theory row
- R-H0p, R-H0a, R-H00, R-H1, R-H1b, R-H2, R-H2a, R-H3, R-H6, R-H7, R-H11, R-H14: PASS, unchanged from rev 2 (no scale, state, threshold or rule changed); R-H00 now rests on CE alone, which the designs' order choice still needs. R-H2b: N/A (the finished MSE run has its SCORED lines above).
- R-H8 PASS: the two lsord_ce PREDICT lines of the rev 1 section (NRAISE, delta0 and deltak) stand unchanged; they were written before lsord_mse and are not revised after it. Not repeated here.

# LSORD — scoring of lsord_ce (theory dispatcher fork, job 20261214-055153_LSORD_score_judgement_db8c, 2026-12-14)

SCORED: lsord_ce | contract L84 (CE: E1 and E3 pass) and the two PREDICT lines NRAISE k=2 Cdes delta0/deltak ce | none: exit 8 at check E1 k=60, before any arm; U check rel 6.21e-06 > 1e-06, eta_star rel 0 (node/lsord_ce.log; bso_LSORD/ce_wrap/run.log) | not scorable | the run measured nothing; both CE predictions stay unscored and unchanged. The check that fired is the contract's (L57), in float32 range; whether the 6e-6 is arithmetic or a different direction is not verified

# LSORD — theory audit, rev 4 (theory dispatcher fork, job 20261214-062126_LSORD_audit_69ca, 2026-12-14)

HEAD 6d99844c at writing (the job named 04358232). CONTRACT `active/inbox/2026-12-13_2359_propose-next_active.md`, md5 d43fa9a79492990560590bb6ef2489f7 (verified). Read: the whole contract; the compact rubric; this file; DF69; DF79 L16; `records/facts/lsord_ce.json`, `lsord_mse.json`; `theory/inbox/LSORD.u3.md`; `node/lsord_mse.log` (verdict and per-state lines), `node/lsord_ce.log` E1 lines; md5 of the two saved `lsord_mse` files. No run, no GPU, no commit.

## VERDICT: PASS

The whole contract is scored. It carries no run and no code: it records the MSE verdict that rev 3's rule gives on saved output, and sends the CE leg to LSORD.u3.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | Under C-des on u_c, **keep order 1** for k = 2, 4, 8 at δ = 0 and δ = δ_k. States k = 60, 100 are cap-set with every batch the same step; k = 500 has Δ_1 not resolved positive. 4 states, 1 seed, preliminary; states of OH1 v4's trajectory, a stand-in for current designs' states.

## Checked against sources
- Verdict text: log VERDICT lines give keep order 1 for k = 2, 4, 8 at both δ; DF69 and the scoring above (L89–L93) agree. The saved files' md5 are 9a972385 (json) and be6b7aff (pt), as named.
- "Under neither cap is order 2 ahead on u_c": D (k=2) is 0, −1.8e-3 (SE 1.2e-3), −6.9e-5 (SE 6.5e-5), −6.0e-5 (SE 1.9e-5) at k = 60, 100, 300, 500 under C-arm, and 0, 0, −6.9e-5, −6.0e-5 under C-des. True as written.
- CE: E1 read 6.21e-06 against 1e-6 and stopped before any arm; DF79's 6.23e-06 / 3.06e-06 are the same quantity on the a2 states. LSORD.u3 carries the CE arms, the δ rule unchanged, the check level and two PREDICT lines under `lsord_ce_r2`. The R23 (a) CE leg has a carrier and is not closed here.
- Theory cites: THEORY.md L708 and L177 are correct at this HEAD. L922 was the O4-a row at 04358232; commit 5b93e70d moved it to L923. The cite resolves at the job's HEAD.

## Rubric, theory row
| check | score | evidence |
|---|---|---|
| R-H0p | PASS | the split's premise (E1 level, not the arms, stopped `lsord_ce`) is read from `node/lsord_ce.log` and the fact record |
| R-H0a | PASS | 5.13 gives the rule; the shortfall by order is open (§9 O4-a) |
| R-H00 | PASS | the decision (order of the line scale on squared error) is read from output already paid for; no cost |
| R-H1, R-H1b | PASS / N/A | orders labelled truncations and design choices (L5–L8), one step only; no code |
| R-H2, R-H2a | PASS / N/A | no statement is added to theory; nothing about several steps or end loss is claimed beyond "one step does not explain" by the rule |
| R-H2b | PASS | the two `lsord_mse` misses are MISS-ROUTED above (L95–L101); `lsord_ce` made no reading |
| R-H3 | PASS | 4 states, 1 seed, preliminary, stand-in states, stated |
| R-H6 | PASS | caps are those of rev 3 (root-test estimates); note N10 |
| R-H7 | PASS | 2 SE with δ_k, as rev 3 |
| R-H8 | N/A | no run; the two `lsord_ce` lines stay unscored; LSORD.u3 carries new-label lines |
| R-H11, R-H14 | N/A | no literature claim or new derivation |

## Notes (not blocking)
- N10: the MSE verdict section names C-des and C-arm without saying they are root-test estimates, never R. Rev 3 and DF69 say it.
- N11 (N7 carried): "keep order 1" is the rule's default. At k = 60, 100 D = 0 under C-des by construction (the cap sets every batch), so "keep" at δ_k is the extra cost alone; k = 300 is indeterminate at δ = 0; k = 500 has Δ_1 not resolved. It is no evidence that order 2 adds nothing at states where the cap does not bind.
- N12: "one step does not explain OH1 v2's end losses" rests on OH1 v4 states as a stand-in, and the C-arm Δ at k = 60, 100 are not inside-R gains (DF69). Read it as the rev 3 rule's outcome, not as a proof.
- N13 (knowledge's): `knowledge/SUMMARY.md` L100 still names `lsord_ce` as the CE per-step leg; it is now LSORD.u3's `lsord_ce_r2`.

# LSORD — theory audit, rev 5 (theory dispatcher fork, job 20261214-062932_LSORD_audit_651f, 2026-12-14)

HEAD: 647587f1
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 c7c983ae36f933b828d5663ffb94d30a (verified)
VERDICT: PASS
Read: the rev 5 contract whole; its word diff against rev 4 (commit 7206f21d, md5 d43fa9a7); this file; DF69; DF79 L16; `closed/INDEX.md` L16, L37; the saved `lsord_mse` files' md5. No run, no GPU, no commit.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | `## Lookups` added and two theory line numbers updated; no rule, number or verdict changed
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | Theory relied on (no new mathematics submitted)
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | keep order 1

## Checked
- The diff against rev 4 is the title, the proposer line, the two cites (Proposition 5.13 now THEORY.md L709, the O4-a row L923) and the new Lookups section. No rule, number or verdict differs.
- At this HEAD the cites resolve: Theorem 2.6 L177, Proposition 5.13 L709, §8(d) L881, O4-a L923.
- Lookups: the hypotheses named for Theorem 2.6 (analytic network, squared error, Omega = 0) are those of the MSE leg. DF69, DF79 and the asset path are as described; the saved files' md5 are 9a972385 and be6b7aff.

## Note (not blocking)
- N14: "hypotheses met" covers Theorem 2.6's order-k line model and the radius along u. Its convergence of minimisers needs in addition a unique strict interior minimum, which was not checked and which the verdict does not use.
- N10 to N13 of rev 4 stand.

## Rubric, theory row
- R-H0p, R-H0a, R-H00, R-H1, R-H2, R-H2b, R-H3, R-H6, R-H7: PASS, unchanged from the rev 4 section (nothing scored there changed). R-H1b, R-H2a, R-H8, R-H11, R-H14: N/A, as there.
