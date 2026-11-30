# Gate note: P7 rev 1 (the late-phase step on the slower kernel) — theory admin t6, 2026-11-29
- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 37b358a953c97554664d37bf6c232550.
- **Calibration:** PASS 12/12 this session. **Authorship:** not the author. **Split:** one sub-auditor (`$SCRATCH/hn_logs/held/theory_admin6/subaudit/P7_draft.md`, 17 quotes checked); I re-checked the blocking quotes.
- **Owner, verbatim:** "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest." That is the owner's expectation about training, more than one step (BEST_STEP §8 line 191). It is measurable, not a theory statement; P7 treats it as a measurement, which is allowed.

RULINGS:
- BEST_STEP line 9, "The only cap is the edge of $R$.": obeyed (0.999·ρ̂ guard; the estimate is not called R).
- BEST_STEP line 9, "… and no frozen kernel …", line 21, "No frozen-kernel statements.", and line 22, "the kernel is the one at the end of the step.": item 2 (o) reuses the kernel at θ_{k−L}. That is a design choice, not called theory, so it is OQ1, not a FAIL. The contract's "Obeyed", and its calling it a "truncation", are wrong. It is a stand-in (kernel lag L), not a partial sum.
- BEST_STEP line 191: obeyed (one-step decreases at late states; F17 cited).
- BEST_STEP line 23, "The metric is the expected loss on all the data.": obeyed (held-out F).
OWNER QUESTION OQ1: ruling: BEST_STEP lines 9, 21 and 22 ("no frozen kernel"; "the kernel is the one at the end of the step"). Design choice: P7 item 2 (o) steps at θ_k with the Gauss–Newton operator computed at θ_{k−L}, L ∈ {0, 10, 30, 100}, and the per-flop rule amortises one operator over L steps. What depends on it: direction (o), the choice of L, and the per-flop choice. Context: the owner's memory direction names "Soap precomputes every 10 steps" (charter appendix), so a lagged kernel estimate is close to what the owner described; the question is whether a frozen GN operator for up to 100 steps is admissible. Until answered, (o) at L > 0 waits; L = 0 (the current-kernel order-1 stand-in, DESIGN O1) does not.

R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | All three are set by **the drift rate**, so the first item measures it.
- (P0a) Misstates theory/. MEMORY_GAIN §7 bounds T by the gain's own drift ġ and by v_pool, and the contract drops the lower bound T ≥ v_pool/ε². No statement in theory/ maps the kernel's drift to K or L, and L is swept directly in item 2 anyway. So the factor-2 precision and the gate holding item 2 behind item 1 are not derived.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | It cannot be measured at saved states, since it needs a run's sums, so it is read from OH1 v4's logs when they exist (late-phase readout, below).
- (P0c) This takes an estimator of another quantity for the theory's quantity. OH1 v4's ġ is a different estimator on a different trajectory, from an unaudited, unrun contract. The replay P7 already runs gives SOAP's per-tensor sums (F5 measured exactly this pool along SOAP). Compute ġ and v_pool there with MEMORY_GAIN §7's predictable estimator, the current reading excluded. The existing per-step pool code (oh1.py line 183, bso.py line 252) includes the current reading.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | [stand-in for the batch best step's room; not d*]
- (P0b) (ref) is the full-information order-1 ray at its line optimum inside the estimate (the Theorem 10.4 case), not "the room". F20's corner b/d is 1.036 at θ_150 and F18's pcg2 end is 1.60× corner d, so ratios above 1 occur. Call it "ratio to (ref)".
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | operator reuse applies a kernel computed at an earlier state.
- (OQ1 above.)

## Row
- R-H0 FAIL: the blocks are present, but the answers are wrong when checked. F5 is missed, and F20 already measured (r0), (r1) and (ref) at θ_500 (r1 0.0425 there, against the contract's 0.05–0.3).
- R-H0a: PARTLY_ANSWERED. R-H00 FAIL (P0a; the gate is not derived).
- R-H1 FAIL (P0b, P0c; the (m-T) object is undefined; item 1(c)'s λ is SOAP's v, not the GN diagonal).
- R-H1b: the contract stage is traced; new code is to be traced at the code audit. Required: project ḡ onto range(G_{k−L}) for every (o) solve (E9), and do not reuse the unprojected stepgap.cg.
- R-H2 FAIL: K's "transport validity" is read from the outputs-only root test along the displacement, but DESIGN M2 guarantees convergence only below 1/max_u r_u. For CE the loss's own softmax is also a source; see the open item below. The object measured for K (P4's I_K) uses no transport at all.
- R-H2a FAIL: no errors are stated against the precisions: the TF32 floor of δ_G, the eigengap for the subspace angles, the single D redraw, the (m-T) plug-in.
- R-H3 FAIL: MEMORY_GAIN §7 item 5's truncations are not listed for (m-T), and "truncation" is used for the lagged-kernel stand-in.
- R-H6 FAIL (ε undisclosed; use T* as primary). R-H7 PASS. R-H8 PASS with the notes in the fixes (the neighbour Lanczos runs are missing from the cost). R-H11 FAIL (item-1 fact label lacks "preliminary"). R-H14 PASS.

## Theory admin's prediction
- [theory] Any non-finite value at a real finite scale is a software or arithmetic bug (E10 (ii), H1 §3.2).
- [theory] No theorem bounds the ratio to (ref) by 1.
- [theory, O3; Φ₁, R dropped] Reuse's order-1 excess ½(u_L − u_0)ᵀG_k(u_L − u_0) ≥ 0, zero at L = 0.
- [theory, E9] A solve with G_{k−L} has relative residual ≥ |P_null(G_{k−L}) ḡ|/|ḡ|. I_K (gradients at θ_k) has no exact-symmetry obstruction at L = 0.
- [theory, first order] δ_G(k, 1) is of degree 1 in the step.
- Fact-based (one seed, CE):
  - δ_G per step at Δ = 1 falls 4–12× from k = 50 to k = 500 (65%; linear decay 5.5×; root-test m 0.4087 → 0.1136; edge_lin 0.30 → 0.05 at rate 0.02);
  - m along the 10-step displacement at k = 500 is 0.35–0.8 (55%);
  - SOAP's basis rotation is exactly 0 between refreshes (code-determined);
  - the upper T bound from F5's drift is 50–300 (50%);
  - (r0) 0.038 and (r1) 0.0425 at θ_500 reproduce F20 (90%);
  - the best (m) through SOAP's P at θ_500 reaches 0.10–0.45 of (ref) (55%; model E6 with r ≈ 8–9);
  - (o) at L = 0 does no better than (m) at θ_500 (55%);
  - (o) and (ref) are edge-bound at θ_500 and θ_550 (70%), so E8 applies;
  - reuse at L = 30 loses 0–30% at θ_500 (50%), more at θ_150 (65%).
- No end-loss or per-flop-over-training prediction (line 191).

## Required fixes
1. Replace the "drift rate sets all three" line with what sets each (T: ġ and v_pool by MEMORY_GAIN §7; K: transport only for a transported memory; L: item 2's sweep with O3's excess beside it). Tie 1(a)–(c) to a named decision with a derived precision, or label them descriptive and drop the factor-2 gate.
2. ġ and v_pool from SOAP's replay with the predictable estimator.
3. Relabel (ref) and the "captured fraction".
4. Name the objects: 1(c)'s λ (SOAP's v, or diag(QᵀG_kQ)) and the 10-step refresh; report 1(a)'s random-probe and top-8 parts separately; define (m-T).
5. Label the transport readings and the CE loss-softmax point.
6. The range projection and residual logs for every (o) solve.
7. E8 labels and the per-flop lag averaging.
8. The error statements.
9. The truncation list; rename the lag a stand-in.
10. Disclose ε, or use T*.
11. The facts: F20's values, the corrected (r1) prediction, the edge_lin label, and the cost.
12. "Preliminary" on the item-1 label.
13. OQ1 in place of "Obeyed".

**Open theory item (for the theory admin; not a blocker for this note):** DESIGN M2's radius for cross-entropy may omit the singularities of the loss's own softmax (zeros of Σ_c e^{z_c} along τ). P4's and P7's sub-auditors both flagged it. Checked: the omission is real. DESIGN M2 now carries a scope correction (t6): the bound is for squared error; for cross-entropy the loss softmax's zeros are one more source per point. The outputs-only root test is not an estimate of the CE transport radius. The correction awaits a separate theory instance's check.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H0a
ROW: FAIL
SIGN gate=P7 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=37b358a953c97554664d37bf6c232550 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H3,R-H6,R-H11
VERDICT: BLOCK

---
# theory_admin:t6, addendum (2026-11-29): OQ1 answered by the owner
- The owner chose "Allow, labelled" (CHARTER appendix, commit 6e8c730). A design may reuse G from θ_{k−L} as a labelled stand-in [stand-in: kernel lag L], with its error against the current kernel measured at each lag L.
- For P7: direction (o) at L > 0 no longer waits. The contract must label it "[stand-in: kernel lag L]", not "truncation" and not "Obeyed". It must measure, at each L, the error of the lagged operator against G_k beside the decrease, for example O3's order-1 excess ½(u_L − u_0)ᵀG_k(u_L − u_0) and the range residual of E9.
- The rest of the verdict stands.
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK

---
# theory_admin:t6, round 5: P7 rev 2 (2026-11-30; R-H0p on the whole contract, then my round-4 fixes, then new text; the round-4 sub-auditor re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P7_r5_draft.md`; the blocking line re-read by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 287b48e67919a63b9bce83fce6af2baf.
RULINGS:
- BEST_STEP line 191, "Anything about more than one step or about the final loss.": obeyed.
- BEST_STEP lines 9, 21 and 22 (frozen kernel), with the owner's answer "Allow, labelled" (charter line 393): obeyed. The lagged operator is a labelled stand-in, and its error against G_k is reported at each L.
- BEST_STEP line 23: obeyed.
OWNER QUESTION: none.
R-H0p: PASS
- Round-4 R-H0p findings P0a, P0b and P0c are fixed. T* is primary with no constant; ġ and v_pool come from SOAP's replay; (ref) is relabelled. Fixes 1–13 are made, except 7b (below) and 11b (a knowledge label, non-blocking).
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P7_late_phase.md | - **The per-flop choice:** decrease per added F per step, with operator cost amortised over L.
- R-H00 FAIL (carried fix 7b). The cost is amortised over L, but lag L is scored by its decrease at lag exactly L (line 68), the worst step of the cycle, not the mean over lags 0..L−1. That leans the choice toward small L by about the reuse loss (0–30% at L = 30), comparable to the ±20% the decision needs. CHANGES item 7 changed only the cost side.
- Row: R-H0, R-H1, R-H1b (contract stage), R-H2, R-H2a, R-H3, R-H6, R-H7, R-H8, R-H11 and R-H14 PASS; R-H00 FAIL.
- Non-blocking:
  - Line 55 calls edge_lin "order 8"; it is linearised.
  - "checked by t7" (line 25) is unverified.
  - (ref) is still called a "room" in one place.
  - (e)'s ς̂² reading is not named.
  - Optionally add the loss-softmax source to 1(d) (DESIGN M2 scope note).
- Prediction: unchanged from round 4. F20's θ_500 values (r0 0.0377, r1 0.0425) are now carried in the contract.
- Required fix: average the decrease over lags 0..L−1 (interpolated from the measured lags), or label the rule "worst lag of the cycle; biased toward small L".
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=287b48e67919a63b9bce83fce6af2baf items=R-H0a
ROW: FAIL
SIGN gate=P7 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=287b48e67919a63b9bce83fce6af2baf items=R-H00
VERDICT: BLOCK

---
# theory_admin:t6, round 6: P7 rev 3, with P4 folded in as item 3 (2026-11-30; R-H0p on the whole contract, round-5 finding confirmed, item 3 fully checked; the sub-auditor re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P7_r6_draft.md`; the lag rule re-read by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P7_late_phase.md`, md5 ecec34f603af61446a84ef417b4a3f8d.
RULINGS:
- BEST_STEP line 191: obeyed.
- BEST_STEP lines 9, 21 and 22, with the owner's "Allow, labelled" (charter line 393): obeyed. The lagged kernel is a labelled stand-in, and L is chosen by its measured error against G_k.
- BEST_STEP line 9 (the cap): obeyed. "cap-set" is one term and matches a1s3_split.py line 167.
OWNER QUESTION: none.
R-H0p: PASS
- Round 5's 7b is fixed: L is chosen by the lag error e(L) < 0.2, the decision's ±20%, and the per-flop figure is averaged over lags. 11b and notes N1–N7 are fixed too.
- Item 3 (the old P4):
  - my round-5 P4 findings are fixed: the window spread is only an envelope, and one rule term is used;
  - the cost is by series_flops, about 4e14 (re-checked; my withdrawn upper-bound figure is not used).
- Row: all items PASS. R-H1b is conditional: trace the new code before the gate.
- Text-only, to the author for a diff-confirm:
  - T1 (L21): δ_G(k, Δ = L) is not "the same error" as e(L).
  - T2 (L80): the TF32-off lines are 234 and 246–248.
  - T3 (L45): (e)'s gain omits MEMORY_GAIN's (1 + b) correction (≤ 0.007); list it as a truncation.
- Prediction: as round 4 for items 1–2. Item 3 is as my last P4 prediction: K ≤ 2 at 70% under dec/cost, with the chosen K on an interior corner (70%).
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0a
ROW: PASS
SIGN gate=P7 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0p,R-H00,R-H1,R-H2,R-H2a,R-H3,R-H8

---
# theory_admin:t6, gate v5 binding lines (2026-11-30; append only, per NOTE_FORMAT.md and G1 INSTALL.md §3)
DECISION: T_avg, K and L for the late-phase design, each by its own rule
QUOTE: best_step/BEST_STEP.md | No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0a
ROW: PASS
SIGN gate=P7 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0p,R-H00,R-H1,R-H2,R-H3,R-H8

---
# theory_admin:t6, R-H1b theory-to-code trace: P7 code (2026-11-30; done directly; code read at the lines below, the worker's TRACE.md and CPU smoke used)
Traced: `$SCRATCH/hn_logs/held/P7/code/bs_optimizer/bench/a1late.py` (md5 61d646c422d2345a29411984be3eb1c2) and `run_a1late.sh` (md5 c4d2afab36ae153eca3a3cf33870e74b), against contract md5 ecec34f603af61446a84ef417b4a3f8d, its ERRATA (T1–T3) and theory/ (DESIGN O1–O4, M2's scope note; ESTIMATORS E5, E6, E8, E9, E10; MEMORY_GAIN §7).
QUOTE: bs_optimizer/theory/DESIGN.md | Errors in a direction cost in proportion to that direction's eigenvalue; errors in the null space of $G$ cost nothing at order 1

**Item 1, the drift.**
- The kernel is read through ΨᵀΨ/n by JVP then VJP (lines 205–220), the same non-zero spectrum as K. G = ΨᵀH_ℓΨ/n is stepgap.Gv verbatim, labelled the CE GN stand-in [truncation: loss to order 2].
- δ on random probes and on top-8 Lanczos vectors are reported separately. Principal angles come with the eigengap. SOAP's v and Q drift are reported in SOAP's basis. The displacement root test carries the M2 scope label (LAB_D, line 85).
- These are descriptive readings, as the contract now says. No decision rests on a drift-to-T/K/L map. Agrees.

**(e), the gain's drift.**
- ν = ĝ − SOAP's bias-corrected m [truncation: no transport].
- ς̂² = the per-sequence variance on the step's own batch ÷ B, with 31 dof. That is MEMORY_GAIN reading (b), within batch, so c ≠ 0 and the χ = 0 values are law-free.
- g from a boxcar of t−T..t−1, the current reading excluded (gain_at, lines 567–576). (1 + b) is omitted and labelled (errata T3); b is logged.
- v̂_pool and ġ come from the trailing 2T steps, with a block bootstrap. Agrees with §7, as labelled.

**Item 3, the old P4.**
- I_K = the equal-weight mean of K batch gradients at θ_k, with "seen" flagged per batch (lines 852–864). It is labelled a stand-in, not M1–M2's conditional mean (E5).
- The K rule ranks dec_F(I_K)/cost(K) with cost = c₀ + (K − 1)·3F (lines 890–919), as my round-4/5 fixes asked. "Cap-set" gives "conditional on the cap estimate". "Not resolved" when the top two are within one paired-bootstrap sd, a disclosed setting.
- The E6 fit is descriptive, read in R-H2b order with E5 first, with E6's truncations and isotropy labelled (lines 921–933).
- The O4 readout uses disjoint halves of F, so it is not in-sample. Agrees.

**Item 2, the lags.**
- u_L = −G_{k−L}⁺P ḡ, labelled "[stand-in: kernel lag L] … never the theory's kernel (CHARTER line 393)" (LAB_O, line 86). That is the owner's "Allow, labelled".
- E9: the known exact null directions of θ_{k−L} are removed before the solve. The removed share |P_null ḡ|/|ḡ| and the CG residuals at 64 and 250 are logged.
- e(L) = ½(u_L − u_0)ᵀG_k(u_L − u_0) / (u_0's order-1 decrease) (lines 1095–1099). This is O3's excess [Φ₁, R dropped], against the CG(250) iterate u_0, labelled as such.
- δ_G(k, L) is reported beside e(L) as a different measure (errata T1).
- L = the largest lag with e(L) < 0.2. The per-flop figure averages the decrease over lags 0..L−1 and amortises the operator over L (lines 1104–1119), as round 5's fix 7b asked.
- (ref) is labelled a stand-in (Theorem 10.4's case), not d*. Agrees.

**E10 and labels.**
- A non-finite value is checked as a bug and labelled "(i) left R or unclassified".
- The ACCOUNTS (7) label replaces a1s1b_red's "2–9%" at run time (lines 80–83).
- Flops use series_flops only (the ruling), with a1s1b_red's counter written as "upper bound, not used". Agrees.

**Rulings on the named readings:**
- **N1b, CG on Gu = −Pḡ with products Aᵀ(Av): accepted.** G is PSD, and the right-hand side is projected into the range as far as the known null directions go. CG from 0 then converges to the least-norm solution, E9's object, in exact arithmetic. Call it "CG on the projected normal equations", not "CGLS". Data-dependent null directions are [open] and not projected; the logged residual shows them.
- **N3, T_avg as the smallest T with T\*(T) ≤ T: accepted.** It is the self-consistent window, since T\* is read with the same window it sets. If none exists in the history, "not resolved; T_max" is labelled. Label the result "[plug-in fixed point]".
- **N6, the (m-T) filter: accepted.** Its gain must come from its own innovations: MEMORY_GAIN §1's ν is the reading minus the prior the filter actually uses. Its window T_avg comes from SOAP's sums at that state; label it "[stand-in: T from SOAP's sums]". m₀ = 0 and g = 1 while the window is empty are disclosed initial conditions.
- **N9, cost(L) = c_base + CGIT·3F/max(L, 1): accepted as an interim, disclosed cost model.** It amortises the operator over L, and at L = 0 the operator is recomputed every step. The design-scale operator cost is not fixed by the contract, so the per-flop figure is labelled "conditional on the cost model".
- **N5, for the knowledge admin:** diag.py:79 (F5's code) bias-corrects with step − 1 where soap.py uses step. If confirmed, F5's prior is one correction step off. That matters only for comparisons with F5, not for this trace.
- **N8, non-blocking:** item 1's cost is about 6e13, not 3.7e13; the total is about 4.3e14 against 4e14. Restate the cost (R-H8 text, author).
- The other choices (N2, N4, N7, N10–N13, N15, N16) are disclosed and accepted. N17, the GPU incident, is for the main agent's record.
R-H1b: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0a
ROW: PASS
SIGN gate=P7 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=ecec34f603af61446a84ef417b4a3f8d items=R-H0p,R-H1,R-H1b,R-H2,R-H3,R-H8
SCORED: p7_item3_smoke | runs to completion, all outputs finite, wrapper OK | A1LATE OK; item 3 exit 0; PINS OK; NONFINITE 0; FLAGS [] (node/p7_item3_smoke.log) | held | smoke checks code paths and finiteness only, no numbers read
SCORED: p7_item1_smoke | runs to completion, all outputs finite, wrapper OK | a1late.py item 1 exit 0; import subset check exit 0; NONFINITE 0; FLAGS []; A1LATE OK (node/p7_item1_smoke.log) | held | smoke checks code paths and finiteness only
SCORED: p7_item3_K | t6 and the proposer: K by dec/cost ≤ 2 at both states (70%), on an interior corner (70%) | K = 1 at θ_150 and θ_500 (cap 32; at θ_500 "not resolved" between K = 1 and 2); the K = 1 corners are interior at both (bso_P7_item3/out/results.json) | held | this holds only under the re-evaluation cost (K − 1)·3F; dec_F itself rises with K at both states
SCORED: p7_item3_shape | t6 (imprint model, unaudited): the seen I_K readout is non-monotone, peaking at K = 2–4 (65%); seen I_32 capped ≤ 0.3 b (75%) | θ_500 dec_F 2.05/3.40/4.62/4.90/4.96/6.62e-3 for K = 1..32 (rising, flat at 8–16); θ_150 17.4/26.0/33.6/39.5/38.9/49.6e-3; I_32/b = 0.39 (θ_500) and 0.72 (θ_150) | missed | the direction held: seen batches give far less than fresh ones (θ_500 at K = 8–32, about 0.4–0.5 of the fresh law), but the curve plateaus instead of falling. The imprint model overstates the loss of seen batches
SCORED: p7_item3_r | t6: r ≈ 8–9 at θ_500 (fresh law, F8/F20); E6 on K ≤ 4 gives r 5–15 (60%); 4096 vs 1024 fresh readout 1.10–1.30 at θ_500 and capped 1.00–1.15 at θ_150 | E6 fit on the seen I_K: r ≈ 1.9 (both states); fresh 4096/1024 = 1.256 (θ_500), which inverts under E6 to r ≈ 12; 1.044 at θ_150 | held | the fresh-law r ≈ 12 is consistent with 8–9 within E6's truncation; the seen-I_K fit r ≈ 1.9 is not the fresh-law r (E5's seen-batch bias; R-H2b order, E5 first), so that sub-prediction is read as an E5 effect, not an E6 miss
SCORED: p7_item3_dec1_500 | t6: dec(1)/a 1.5–5 at θ_500 | 2.1 (a = 0.98e-3) | held | inside the band
SCORED: p7_item3_dec1_150 | t6: dec(1)/a 2–8 at θ_150 | 9.2 (a = 1.88e-3) | missed | slightly above the band; SOAP's m carries less at θ_150 than the model assumed
SCORED: p7_item3_transport | t6 and the proposer: K-step displacements inside the estimate for K ≤ 2–4 at θ_150 and K ≤ 8–16 at θ_500 (65%) | m32 < 1 for K ≤ 2 at θ_150 (0.33, 0.69; K = 4 gives 1.61) and K ≤ 8 at θ_500 (0.55; K = 16 gives 1.01) | held | an outputs-only estimate; on CE it is not the transport radius (DESIGN M2 scope)
- Reading for the late-phase design (t6): K = 1 wins only per flop under re-evaluation. The held-out decrease rises with K (θ_500: I_32 3.2× I_1; fresh 4096 10× I_1), so more information helps. Re-evaluating seen batches at θ_k is costly and loses about half of what fresh readings would give (E5). The case for a longer memory therefore rests on a stored or transported memory, with no re-evaluation cost and M2's transport (valid by the outputs-only estimate for K ≤ 8 at θ_500), not on re-evaluating gradients. That is OH1 v4's and P7 item 2's object, not I_K's.
SCORED: p7_item3 | t6: K by dec/cost ≤ 2 (70%); seen I_K non-monotone, peak at K 2–4 (65%); fresh r ≈ 8–9 at θ_500; dec(1)/a 1.5–5 (θ_500); displacements inside the estimate for K ≤ 2–4 / 8–16 | K = 1 at both states; the seen curve rises, then plateaus; fresh r ≈ 12; dec(1)/a 2.1 (θ_500), 9.2 (θ_150); inside for K ≤ 2 / ≤ 8 | held | K, r, θ_500 dec(1)/a and transport held; the curve shape and θ_150 dec(1)/a missed (detail lines p7_item3_*)
SCORED: p7_item2_smoke | completes, all outputs finite, wrapper OK; e(0) = 0; lag-L error and labels logged per contract | a1late.py item 2 exit 0; NONFINITE 0; FLAGS []; PROVENANCE UNCHANGED; A1LATE OK (node/p7_item2_smoke.log); results.json complete=True, smoke=True; at θ_150/400/500/550 per_lag/0 O3_excess 0.0, e 0.0; per_lag/10 logs O3_excess, order1_decrease_L0, e, E9_P_null_gbar_rel, cg_residual_last; L/rule "largest lag with e(L) < 0.2"; label "[stand-in: kernel lag L] … never the theory's kernel (CHARTER line 393)" on every (o) direction and L block (bso_P7_item2_smoke/out/results.json) | held | smoke checks code paths, finiteness, e(0) = 0 and the lag-L logging/labels only; CG at 5 iterations (smoke setting), no numbers read
SCORED: p7_item1 | t6 (fact-based, 1 seed, CE; contract rev 3 ecec34f6… Predictions): δ_G at Δ = 1 falls 4–12× from k = 50 to 500 (65%); m along the 10-step displacement at k = 500 0.35–0.8 (55%); SOAP's basis rotation exactly 0 between refreshes (code-determined); T upper bound from F5's drift 50–300 (50%); [theory] no non-finite value; [theory, first order] δ_G(k, 1) of degree 1 in the step. Proposer: T* late 30–200 (50%); δ_K falls faster than δ_G (55%) | δ_G rand 0.135 → 0.01843 (7.3×), Lanczos 0.1053 → 0.01272 (8.3×); m32 at k = 500, Δ = 10: 0.6526; rotation_zero_between_refreshes_check True at every (k, Δ); T upper bound not logged (the run logs T* only); NONFINITE 0, flags []; δ_G Δ = 5/Δ = 1 at k = 500: 4.3, against a displacement m32 ratio of 3.6; T_avg (trS-weighted T*) 14.6 / 14.5 at k = 300 / 500; δ_K rand 0.09681 → 0.01488 (6.5×), Lanczos 6.6×, against G's 7.3× / 8.3× (bso_P7_item1/item1.log md5 72a9f24a…; out/results.json md5 af7cf6bc…; node/p7_item1.log: A1LATE OK, PROVENANCE UNCHANGED) | held | t6's δ_G fall, m and rotation held; T upper bound not measurable (not logged); theory parts held (finite; degree-1 consistent at first order, not a sharp test). The proposer's T* (14.5 against 30–200) and δ_K-faster (K 6.5× against G 7.3×) missed. Not a theory miss: fact-based, 1 seed (R-H2b: stand-in estimator plug-ins; no bug seen). (e)'s k = 50 "F5-type current-reading pool" 0.338 lies outside F5's step range (F5 is from step 105, rate 0.02; here rate 0.025), so it does not contradict F5. The contract's expectation "(e)'s predictable gain sits below F5's" held at k = 50 / 150 (0.253 < 0.338; 0.172 < 0.227) and missed at k = 300 / 500 (0.171 > 0.076; 0.0878 > 0.0840), but that compares one current reading with a 7–15-step boxcar, not a bias test of MEMORY_GAIN Theorem 1

---
# theory_admin:tm (fork of the calibrated theory master), scoring p7_item2 (2026-11-30; COORD term 2; not the author; R-H2b0 with R-H2b applied before every miss)
RULES_AT: 1919c28 HEAD: 0cfb562 FRAME_DIFF: read
- Frame diff read: CHARTER appendix (node 62316800, future nodes need the owner's yes) and SWARM_SETUP §0c (standing jobs by housekeeping forks). Neither touches the theory row's items or this scoring.
- Inputs: `$SCRATCH/hn_logs/bso_P7_item2/item2.log` (md5 0fef0d09515ae592fe84a51e46bc6aeb), `out/results.json` (md5 3c2cd0b7536d76dcc74e6ca4fa82f8d4), `node/p7_item2.log` (NONFINITE 0, FLAGS [], PROVENANCE UNCHANGED, A1LATE OK). Contract P7 rev 3 md5 ecec34f603af61446a84ef417b4a3f8d, predictions at its lines 110–133 (t6's are those of this note, lines 33–49).
- Every number below is read from results.json `item2.<k>` at cap 32. The coordinator's k = 550 prints match. The knowledge master's RUNS row (knowledge/RUNS.md:382) matches on: chosen L 0/0/10/10, ḡ = m-K at all four states, (o) interior at 500/550, CG residuals 0.12–0.21 at L = 0 and up to 2.03 at L = 100.
- Labels checked:
  - every L block carries "[stand-in: kernel lag L] u_L = -G_{k-L}^+ P_range gbar; never the theory's kernel (CHARTER line 393); e(L) [theory: O3; Phi_1, R dropped]";
  - the ratios carry "no theorem bounds them by 1";
  - no line in item2.log calls a lagged kernel the theory's or reads L as a theory result. Obeys BEST_STEP L21–22 under the owner's "Allow, labelled".
- **Per part (prediction → measured → verdict):**
  - [theory] non-finite → bug: NONFINITE 0. **held**.
  - [theory, O3] e(L) ≥ 0, e(0) = 0: e(0) = 0 at all four states; e > 0 at every L > 0. **held**.
  - [theory, E9] residual ≥ |P_null ḡ|/|ḡ|: every lag at every state, e.g. k = 150, L = 100: 2.03 ≥ 0.265; k = 550, L = 100: 0.407 ≥ 0.103. **held**.
  - (r0), (r1) reproduce F20 (90%): θ_500 r0 0.0377, r1 0.0425 (F20 0.0377, 0.0425); F20_check_a rel 0.0 at θ_150 and θ_500. **held**.
  - (o) at L = 0 no better than the memory at θ_500 (55%): o L=0 0.0625±0.0125 against m-K 0.0886±0.0112. **held**.
  - (o) and (ref) edge-bound late (70%):
    - (ref) is cap-set/edge-bound at 400, 500 and 550 (m32 0.983–0.987);
    - (o) L=0 is edge-bound at 400 (m32 0.989) but interior at 500 (0.670) and 550 (0.458), and at 500/550 every L is interior.
    - **missed for (o)**. R-H2b: (3) no bug seen. (2) the edge flag is the root-test estimate [truncation: finite K]; m 0.46–0.67 is far from 1 with a 24→32 gap of 2–3%, so "interior" does not hinge on the estimate. (1) **not ruled out**: u_L is a 250-iteration CG iterate with relative residual 0.12–0.21 at L = 0, a stand-in for −G_k⁺ḡ. A converged solve weights the low-curvature directions more and may reach the edge. So the miss stays unattributed between the solver stand-in and the prediction.
  - Reuse at L = 30 loses 0–30% at θ_500 (50%): dec_F L=30 1.646e-3±2.4e-4 against L=0 1.446e-3±2.9e-4, i.e. +14%, a gain. That is outside the band, but the difference is under one bootstrap sd of either. **not resolved at this precision**; the sign is opposite the band. (t6's addendum "more at θ_150": L=30 0.170 against L=0 0.095 at θ_150, but L=0 is cap-set there (m32 0.997) and L=30 interior, so per E8 this compares rays inside the region, not operators.)
  - t6 round 4: the best (m) at θ_500 reaches 0.10–0.45 of (ref) (55%): m-K 0.0886±0.0112. **narrow miss, within one sd of the band's edge**.
  - Proposer, L at θ_500 ≥ 30 and at θ_150 ≤ 10 (50%): L = 10 at θ_500 (e(10) 0.180, e(30) 2.30); L = 0 at θ_150. **missed** on θ_500. R-H2b: e grows 0.037 → 0.18 → 2.30 → 88.6 over L = 5/10/30/100. A factor of 11 above the threshold at L = 30 is not a solver-residual effect, so this is a prediction miss.
  - Proposer, (m-T) 1.5–4× (r1) at θ_500 (50%): m-T 0.0283 against r1 0.0425, i.e. 0.67×. **missed**. The (m-T) filter is a labelled stand-in (no transport; m = 1; one gain per tensor; plug-ins) and its gain is from SOAP's sums, so this is a fact-based miss and not attributed to the theory.
- **L = 100 below L = 0 at k = 550** (0.0224±0.0068 against 0.0357±0.0080):
  - It is the stale kernel doing *worse*, about 1.2 sd unpaired, consistent with e(100) = 20.8.
  - Neither direction is capped (cap_set false; m32 0.458 at L=0 against 0.209 at L=100). So the drop is not the cap binding differently. m32 falls because the line optimum along u_100 is shorter (s 7.2e-4 against 3.35e-3), not because the cap loosens.
  - The opposite reading, "staler is better", would rest on L = 30 (0.0442±0.0087 against 0.0357±0.0080), which is within spread. It is not read as a finding.
- **Lagged decreases are non-monotone in L while e(L) grows by orders of magnitude** (k = 550: dec_F 7.08/7.22/7.44/8.77/4.45e-4 against e 0/0.010/0.037/0.44/20.8):
  - e(L) is O3's order-1 excess of the *unconstrained* solve [Φ₁, R dropped] (norms 1300–14400).
  - The realized decrease is the same direction rescaled to its capped line optimum (s ≈ 3e-3).
  - The excess is dominated by low-curvature components that the line scale removes. So e(L) bounds the error of the operator's object, not the realized one-step decrease. This is consistent with O3 and O4, not a contradiction.
  - The rule as signed uses e(L); that is what is scored. That e(L) is far more conservative than the realized decreases is a design point for the active master.
- **Is L decided?**
  - Under the contract's rule (largest lag on the grid {0, 5, 10, 30, 100} with e(L) < 0.2): L = 0 / 0 / 10 / 10 at k = 150 / 400 / 500 / 550, not_resolved false at all four.
  - Grid resolution: the crossing lies in [0, 5) at 400 and in [10, 30) at 500 and 550.
  - **It is limited by the solver residual at two margins.**
    - At k = 400, e(5) = 0.234 against 0.2. With CG residuals of 0.13–0.25 at L = 0 and 5, "0 versus 5" is inside the solver's error.
    - At k = 500, e(10) = 0.180 against 0.2, with a residual of 0.19, so "10 versus 5" is the same.
    - k = 550 is clear (e(10) 0.037, e(30) 0.44).
  - So the late-phase value L = 10 (k ≥ 500) is decided on the grid at k = 550 and solver-marginal at k = 500. L at k ≤ 400 is 0 or 5 within solver error.
  - All of this is one seed and preliminary: a property of a labelled stand-in, not a theory result.
SCORED: p7_item2 | t6 (contract rev 3 ecec34f6… lines 110–133; this note lines 33–49): [theory] nonfinite → bug, e(L) ≥ 0 with e(0) = 0, CG residual ≥ |P_null ḡ|/|ḡ|; fact-based: (r0)/(r1) reproduce F20 at θ_500 (90%); (o) L=0 ≤ memory at θ_500 (55%); (o) and (ref) edge-bound late (70%); reuse at L=30 loses 0–30% at θ_500 (50%); best (m) at θ_500 0.10–0.45 of (ref) (55%); proposer: L ≥ 30 at θ_500 and ≤ 10 at θ_150 (50%), (m-T) 1.5–4× (r1) at θ_500 (50%) | NONFINITE 0; e(0) = 0 and e > 0 at all 4 states; residual ≥ null share at every lag; r0 0.0377 / r1 0.0425 at θ_500 (= F20); o L=0 0.0625 < m-K 0.0886; (ref) edge-bound at 400/500/550, (o) interior at 500/550 (m32 0.67/0.46); L=30 +14% at θ_500 (±1 sd); m-K/ref 0.0886±0.011; L = 0/0/10/10 at k = 150/400/500/550; m-T/r1 0.67 (bso_P7_item2/out/results.json item2.*, cap 32) | missed | the theory parts and three fact-based parts held; (o) edge-bound late missed with R-H2b cause (1) not ruled out (CG iterate with residual 0.12–0.21 is a stand-in for −G_k⁺ḡ); the L=30 reuse and best-(m) parts are within one sd of their bands (not resolved); both proposer parts missed (e(30) = 2.3 at θ_500 is 11× the threshold, not solver error). L is decided on the grid (10 late) but solver-marginal at k = 400 (0 vs 5) and k = 500 (10 vs 5); one seed, preliminary

---
# Gate note: P7 rev 4 (= T-c; L read by ê(L), with a converged solve): theory_admin:tm (fork of the calibrated master), first full round, 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md`, md5 ee09516ddd54f0794d30dfe3e42bb477 (48 lines). Not the author.
- **Calibration:** PC1–PC12 blind PASS (audit_calibration/LOG.md line 51).
- **Brief:** COORD term 2. The sender was checked against the committed ROSTER (socket 1946880).
RULES_AT: 1919c28 HEAD: d4e5702 FRAME_DIFF: read
DECISION: L for the late-phase design.
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | By O3 applied to the approximation η*_L u_L, ê(L) is the G_k-norm error of the scaled lagged step
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | The solve's error in ê is not bounded by its residual (G is ill-conditioned); readings are labelled "solver-limited at residual r".

RULINGS:
- BEST_STEP L21 "No frozen-kernel statements.", and L22 "the kernel is the one at the end of the step": obeyed. u_L is labelled "[stand-in: kernel lag L]" under the owner's labelled-reuse decision (CHARTER line 393). ê is read as that stand-in's error against G_k, never as the theory's kernel.
- L9 "The only cap is the edge of $R$.": obeyed.
  - ê is an R-dropped order-1 quantity, labelled "[O3; Φ₁, R dropped]".
  - k = 400 is cap-set and kept out of the cap-free reading.
  - "Nothing is tightened past the cap."
- L21 "no partial sum is a result": obeyed. Φ₁ is order 1, labelled, and L is an interim design setting.
- L191 "Anything about more than one step or about the final loss.": obeyed. One-step quantities only.
- L23 (no distributional form; no per-mode trust levels): not touched.
OWNER QUESTION: none.

R-H0p: PASS (premise sound)
- The option is the rule that sets L. It reads ê(L), the order-1, R-dropped excess of the O4-scaled lagged direction, measured against the current-kernel solve. That is an error of a labelled stand-in, not of the theory's object.
- No estimate stands for a theory quantity. The 2000-iteration fallback "L = 10 stands" is conservative and preliminary. No end loss is involved, and no reference is a bar.
- Text 1 (to the author, with the row fixes):
  - "ê(L) is the G_k-norm error of the scaled lagged step" holds by O3 only when u₀ is the exact minimiser of Φ₁ under G_k. The contract says so only in its prediction ("up to the solve's residual here"); say it in the rule's line too.
  - State the convention Φ₁(0) = 0, which is needed for −Φ₁(u₀) to be the order-1 decrease.

QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | CGLS to relative residual < 0.05, hard cap 2000 iterations; residuals logged at 64, 250, 1000, final.

## Row
- R-H0: PASS. Decision, Needed? and Lookups are present.
- R-H0a: PARTLY_ANSWERED.
  - Part (i) of the "why" question is a computation by O3 + O4: with an exact u₀, the scaled excess is the G_k-angle term. The identity is submitted as `theory/inbox/2026-11-30_1333_theory-admin-tm_scaled-excess-identity.md`, pending its separate check.
  - The contract does not rely on it: QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev4.md | The theory master's held identity for the scaled excess. Correct, so nothing here waits on the check.
  - Not decided by the theory: (ii) the solver's share, (iii) noise, and the value of L. Those are measured.
- R-H00: PASS. The next decision is L late; precision ±20% in ê; effort small to medium; the stop condition and fallback are stated.
- R-H1: FAIL (minimal fix 1).
  - ê, O3 and O4 are defined only when ḡ ∈ range(G_k) on the product set D (DESIGN O1: "ḡ ∈ range(Ψᵀ) = range(G)"). Otherwise Φ₁ has no minimum and ê does not exist (ESTIMATORS E9).
  - The contract removes only the known symmetry null directions (E9). ḡ = I_K is a mean of batch gradients that are not taken on D. So whether G_D has further null directions that ḡ reaches is unchecked.
  - Item 2 shows what to look for: at L = 0 the symmetry share is 5.4e-10 to 1.6e-9, while the 250-iteration residual stays at 0.117–0.209 (bso_P7_item2/out/results.json, per_lag/0). A floor of that size is either ill-conditioning or a range defect, and the contract does not tell them apart.
  - Fix 1:
    - state (H1);
    - log Φ₁(u₀⁽ʲ⁾) and |u₀⁽ʲ⁾| at the 64/250/1000/final checkpoints;
    - a (k, L) whose Φ₁ is still falling at a steady rate with |u| growing at the cap is flagged "(H1) not shown" and is "not resolved";
    - in Φ₁ at θ_k use ḡ projected for G_k (gb0, as in bench/a1late.py lines 1084–1090 and 1105–1107), for both η*_L and Φ₁. The lagged solve's projection (prj for G_{k−L}) is used only in the solve for u_L.
- R-H1b: precondition before GPU.
  - The current path is `bench/a1late.py` 1073–1112: fixed CGIT, e(L) at 1105–1108 (correct: gb0, u0, Gk). The rev-4 change is not written.
  - Trace before GPU:
    - the CG stop on the stated residual and its cap;
    - η*_L = −gb0·u_L/(u_Lᵀ G_k u_L) under G_k (not G_{k−L});
    - Φ₁(η*_L u_L) − Φ₁(u₀);
    - the checkpoint logging of fix 1 and fix 2;
    - the k = 400 capped branch.
- R-H2: PASS. The root-test cap is labelled; k = 400 is "cap-set", kept apart.
- R-H2a: FAIL (minimal fix 2).
  - No error of ê is stated against the ±20% precision, although:
    - (a) its bias direction is exact. By the submitted identity's item 4, and also directly from O3 since Φ₁(η*u) ≤ Φ₁(0): with δ₀ = Φ₁(u₀) − Φ₁(d_GN) ≥ 0, the computed ê is ≤ the true ê. An inexact u₀ makes the rule accept larger L, the non-conservative side.
    - (b) An affordable lower estimate of δ₀ exists from the run's own logs. CG minimises Φ₁ over nested Krylov spaces, so Φ₁(u₀⁽ʲ⁾) is non-increasing, and Φ₁(u₀⁽¹⁰⁰⁰⁾) − Φ₁(u₀^final) ≤ δ₀ at the 1000th iterate. It is a labelled estimate, not a bound.
  - "Relative residual" is also undefined: a Euclidean normal-equation residual does not control the G⁺-norm error that enters ê.
  - Fix 2:
    - define the residual;
    - state (a);
    - report beside each ê the change of ê between the 1000 and final checkpoints, as a spread, and the δ₀ estimate of (b);
    - a (k, L) where that spread exceeds 0.04 (a fifth of the 0.2 rule, the contract's ±20%) is "not resolved", and "L = 10 stands" applies.
- R-H2b0: PASS. All six P7 runs in node/ have exact SCORED lines: p7_item1_smoke, p7_item3_smoke, p7_item2_smoke, p7_item1, p7_item3, p7_item2.
- R-H3: PASS. Order 1 and R dropped, the lag stand-in, and the CG cap as a parameter are labelled.
- R-H6: PASS. 0.2, 0.05 and 2000 are disclosed; this is an interim setting with a stated fallback.
- R-H7: PASS. Rev 4 is the explanation of item 2's open miss ("(o) edge-bound late" with cause (1) not excluded) before anything is built on L.
- R-H8: PASS on cost, checked: 1.8e13/1250 = 1.44e10 per iteration; 12 × 800 × 1.44e10 + 2.1e13 = 1.59e14, about 15 min at 0.08 s per iteration; at the cap 3.67e14, about 35 min. My prediction is below.
- R-H11: PASS. 1 seed, preliminary, labelled.
- R-H14: PASS. P7 stays in active/ with a new version.

## Theory admin's prediction (written before the run)
- [exact, O3/O4; holds for the true quantities] 0 ≤ ê(L) ≤ min(1, e(L)) at every cap-free (k, L), and ê(0) = 0.
  - Computed values may sit below the true ones by the bias of fix 2(a), and ê(0) may be slightly negative.
  - Measured: ê(0) ∈ [−0.02, 0] (90%). Any ê(L) > e(L) beyond the 1000→final spread is a code check (R-H7) (95% none).
- Fact-based, not theory (item 2's e(L), which bounds ê from above if it carries over to converged solves; item 2's flat realised decreases up to L = 30 at k = 500/550):
  - ê(10) < 0.2 at both k = 500 and 550 (80%);
  - ê(30) < 0.2 at 550 (60%) and at 500 (45%);
  - so rev 4's L ≥ 30 at 550 (55%).
  - The gap e(L) − ê(L) is mostly length error, so it is large where e is large (k = 500, L = 30: e = 2.30, ê ≤ 1) (75%).
- Fact-based: at least 8 of 12 solves reach residual 0.05 before 2000 iterations: 35%.
  - Basis: at L = 0 the residual sits at 0.117–0.209 after 250 iterations with no symmetry share, which fits either a slow tail or a range defect (fix 1).
  - At least one (k, L) is flagged "(H1) not shown" (30%).
- Computation: cost 1.6e14 flops, about 15 min, at 800 iterations per solve; 3.7e14, about 35 min, at the cap.

R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0a
ROW: FAIL
SIGN gate=P7 role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=ee09516ddd54f0794d30dfe3e42bb477 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# theory_admin:tm, separate checker fork (not the writer): identity check before P7 rev 4's verdict relies on it, 2026-11-30
RULES_AT: 1919c28 HEAD: 9d75f89 FRAME_DIFF: read
IDENTITY CHECK: bs_optimizer/theory/inbox/2026-11-30_1333_theory-admin-tm_scaled-excess-identity.md md5=6b15caf6e92adbc1b2278d35705ee8a5
- Item 1 (scaled excess = ½dᵀGd(1 − cos²_G)): CONFIRMED by my own derivation.
  - Under (H1), Gd = −ḡ, since GG⁺ḡ = ḡ for ḡ ∈ range(G).
  - O3 then gives Φ₁(x) − Φ₁(d) = ½‖x − d‖²_G, with Φ₁(d) = −½dᵀGd.
  - Minimising ½(η²a − 2ηb + c) gives η* = b/a = −ḡ·u/uᵀGu and the minimum ½(c − b²/a).
  - The sign of b is free: η* < 0 occurred in 1223 of my trials and the identity held.
- (H2): CONFIRMED. d = −G⁺ḡ ∈ range(G) and dᵀGd = ḡᵀG⁺ḡ > 0 for ḡ ≠ 0 in range(G).
- Item 2 (ê = 1 − cos²_G ∈ [0, 1]) and item 3 (ê ≤ e, with equality iff η* = 1): CONFIRMED.
- Item 4 (inexact u₀ gives ê_c ≤ ê): CONFIRMED, with a proof and not only the simulation.
  - −Φ₁(u₀) = D − δ₀ and Φ₁(η*u) − Φ₁(u₀) = A − δ₀, so ê_c − ê = δ₀(A − D)/(D(D − δ₀)).
  - A − D = Φ₁(η*u) ≤ Φ₁(0) = 0. δ₀ ≥ 0 needs (H1) through O3.
  - ê − ê_c = δ₀(1 − ê)/(D − δ₀) checks.
  - This ê_c is exactly the contract's ê(L) (P7 rev 4 line 11: "[Φ₁(η*_L u_L) − Φ₁(u_0)] / (−Φ₁(u_0))"). So the bias statement applies to the object the rule reads.
- L2 variant: CONFIRMED. ḡ·x + ½xᵀGx + ½λ|θ + x|² − ½λ|θ|² = ḡ_λ·x + ½xᵀG_λx, with G_λ ≻ 0, so (H1) is not needed. η*'s L2 form matches DESIGN O4.
- Mark [exact for Φ₁ on ℝ^P, Ω = 0; and for the L2 variant] with [truncation: order 1; R dropped]: CONFIRMED.
  - The "What it is not" section keeps it apart from the best step (BEST_STEP L21–22, §4) and from the capped step.
- Scope for cross-entropy (P7 reads CE states): text fix 1.
  - The setting writes G = ΨᵀΨ/n and (H3) "Ψu ≠ 0, i.e. uᵀGu > 0".
  - For CE, DESIGN §3's G is ΨᵀH_ℓΨ/n [truncation: loss to order 2 in the output change]. H_ℓ is singular (the constant direction per point), so Ψu ≠ 0 does not imply uᵀGu > 0.
  - The proof uses only "G symmetric PSD" and uᵀGu > 0, so the identity holds there (CE-like subset of my check: 6.9e-13).
- Numerical check, independent (my own script, scratchpad idcheck/check2.py; CPU, Shifter nersc/pytorch:26.01.01, seconds):
  - 3000 trials, P = 30, rank 1–29, one third with CE-like G = ΨᵀHΨ (softmax-Hessian blocks), ḡ ∈ range(G), u with null-space components and both signs of uᵀGd.
  - Max relative error of the identity 1.9e-8 (largest at the most ill-conditioned G; CE-like subset 6.9e-13); L2 variant 2.5e-13.
  - 0 violations of ê ≤ e. 0 violations of ê_c ≤ ê with u₀ a truncated CG solve (1–5 iterations).
FIX:
1. Text only, for CE use: state the setting for any symmetric PSD G (squared error: G = ΨᵀΨ/n; cross-entropy: G = ΨᵀH_ℓΨ/n, the loss to order 2 [truncation], DESIGN §3), and write (H3) as uᵀGu > 0, not "Ψu ≠ 0, i.e. uᵀGu > 0". Statements, proof and mark are unchanged.
SIGN gate=P7 role=theory rule=IDENTITY verdict=FIX by=theory_admin:tm
RULES_AT: 1919c28 HEAD: fe695f5 FRAME_DIFF: read
IDENTITY CHECK (diff-confirm): bs_optimizer/theory/inbox/2026-11-30_1333_theory-admin-tm_scaled-excess-identity.md md5=9cf46e0ab92435033ef04787f6429128 (was 6b15caf6e92adbc1b2278d35705ee8a5)
- Line 8 was "- G = ΨᵀΨ/n is symmetric positive semi-definite, and ḡ is the gradient used in the step." It now states any symmetric PSD G (SE ΨᵀΨ/n; CE ΨᵀH_ℓΨ/n, loss to order 2 [truncation], DESIGN §3). This matches FIX 1.
- Line 16 was "- (H3) Ψu ≠ 0, i.e. uᵀGu > 0, which is O4's hypothesis." It now reads "(H3) uᵀGu > 0, O4's hypothesis", with the CE note. This matches FIX 1.
- Lines 1–7, 9–15 and 17–78 were checked against my earlier read: unchanged (statements 1–4, the L2 variant, the proof, "What it is not", the numerical check, the line count 78). The mark is unchanged.
CONFIRMED
SIGN gate=P7 role=theory rule=IDENTITY verdict=CONFIRMED by=theory_admin:tm
RULES_AT: 1919c28 HEAD: b7ff7d4 FRAME_DIFF: read
- Merge check by the separate tm checker fork. Diff: ESTIMATORS.md +E11 (lines 121–163); README.md +1 index line (E11); the inbox file was moved to inbox/merged/ (md5 9cf46e0ab92435033ef04787f6429128, unchanged).
- No other theory/ line differs from HEAD. The earlier housekeeping edits are already committed.
- E11 against the confirmed file: setting, (H1)–(H3), items 1–4, L2 variant, proof, mark [exact for Φ₁ on ℝ^P, Ω = 0 (and L2); truncation: order 1, R dropped]. Same meaning, no strengthening.
  - Item 4 states ê − ê_c ≥ 0. Its D − δ₀ > 0 is the hypothesis −Φ₁(u₀) > 0, and 1 − ê ≥ 0 comes from item 2.
  - The lagged-kernel line uses d = −G_k⁺ḡ, the confirmed file's exact solve u₀*.
- "Not the best step's excess" is kept. The quoted phrase "the kernel … at the end of the step" is BEST_STEP L22, under the cited L21–22. Correct.
- The README E11 line matches E11, with its mark and "not the best step's excess".
MERGE CHECK E11: CONFIRMED
SIGN gate=P7 role=theory rule=MERGE verdict=CONFIRMED by=theory_admin:tm
