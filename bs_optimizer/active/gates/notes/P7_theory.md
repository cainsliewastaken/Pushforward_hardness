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
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=P7 role=theory rule=IDENTITY verdict=FIX by=theory_admin:tm
RULES_AT: 1919c28 HEAD: fe695f5 FRAME_DIFF: read
IDENTITY CHECK (diff-confirm): bs_optimizer/theory/inbox/2026-11-30_1333_theory-admin-tm_scaled-excess-identity.md md5=9cf46e0ab92435033ef04787f6429128 (was 6b15caf6e92adbc1b2278d35705ee8a5)
- Line 8 was "- G = ΨᵀΨ/n is symmetric positive semi-definite, and ḡ is the gradient used in the step." It now states any symmetric PSD G (SE ΨᵀΨ/n; CE ΨᵀH_ℓΨ/n, loss to order 2 [truncation], DESIGN §3). This matches FIX 1.
- Line 16 was "- (H3) Ψu ≠ 0, i.e. uᵀGu > 0, which is O4's hypothesis." It now reads "(H3) uᵀGu > 0, O4's hypothesis", with the CE note. This matches FIX 1.
- Lines 1–7, 9–15 and 17–78 were checked against my earlier read: unchanged (statements 1–4, the L2 variant, the proof, "What it is not", the numerical check, the line count 78). The mark is unchanged.
CONFIRMED
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=P7 role=theory rule=IDENTITY verdict=CONFIRMED by=theory_admin:tm
RULES_AT: 1919c28 HEAD: b7ff7d4 FRAME_DIFF: read
- Merge check by the separate tm checker fork. Diff: ESTIMATORS.md +E11 (lines 121–163); README.md +1 index line (E11); the inbox file was moved to inbox/merged/ (md5 9cf46e0ab92435033ef04787f6429128, unchanged).
- No other theory/ line differs from HEAD. The earlier housekeeping edits are already committed.
- E11 against the confirmed file: setting, (H1)–(H3), items 1–4, L2 variant, proof, mark [exact for Φ₁ on ℝ^P, Ω = 0 (and L2); truncation: order 1, R dropped]. Same meaning, no strengthening.
  - Item 4 states ê − ê_c ≥ 0. Its D − δ₀ > 0 is the hypothesis −Φ₁(u₀) > 0, and 1 − ê ≥ 0 comes from item 2.
  - The lagged-kernel line uses d = −G_k⁺ḡ, the confirmed file's exact solve u₀*.
- "Not the best step's excess" is kept. The quoted phrase "the kernel … at the end of the step" is BEST_STEP L22, under the cited L21–22. Correct.
- The README E11 line matches E11, with its mark and "not the best step's excess".
MERGE CHECK E11: CONFIRMED
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=P7 role=theory rule=MERGE verdict=CONFIRMED by=theory_admin:tm

---
# Gate note: P7 rev 5 (T-c), delta round, method changed: theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md`, md5 b6e52d3fed5673cf167afe6d48c54f4f, 47 lines. Rev 4: ee09516d…. Not the author. Diff rev 4 → rev 5 read in full. R-H0p on the whole revision. Full check of the changed rule (r(L), paired bootstrap); round-1 findings confirmed against the diff.
RULES_AT: 1919c28 HEAD: f4e00a4 FRAME_DIFF: read
DECISION: L for the late-phase design, read from the real-loss shortfall r(L) of the capped lagged step against the current-operator step.
QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md | L = the largest grid lag whose shortfall r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) has its 90% paired-bootstrap upper bound below 0.2.

RULINGS:
- BEST_STEP L9/L19 ("The only cap is the edge of $R$"): obeyed. The scale is the line optimum on [0, 0.999·ρ̂₃₂(u)), every (k, L) is cap-set-flagged, and k = 400 is reported but not used.
- L21–L22 (no frozen kernel; the kernel at the end of the step), with CHARTER L393 (lagged reuse "Allow, labelled"; "its error measured against the current kernel at each lag; that error sets L"): obeyed. u_L carries "[stand-in: kernel lag L]"; G_k is "the CE Gauss–Newton stand-in … never the theory's kernel"; r(L) is the lagged step's error against the current-operator step.
- L191 ("Anything about more than one step or about the final loss"): obeyed. One-step quantities only.
- L23 (no distributional form): obeyed. The bootstrap is nonparametric over F's sequences.
OWNER QUESTION: none.

R-H0p: PASS
- In BEST_STEP terms, the rule's object is a measured property of two stand-in steps. Both are labelled stand-in directions (u_0 = −G_k⁺ḡ, u_L = −G_{k−L}⁺ḡ) at their real-loss line optima inside the order-32 root-test estimate, scored on fresh F.
  - It makes no claim that the theory decides it (R-H0a cites E7).
  - No cap is optional.
  - No estimate is called R or the best step.
  - ê is kept as a labelled order-1 diagnostic "[O3 + O4; Φ₁, R dropped; at η*_L ≈ 0.1–1, outside ρ̂₃₂ ≈ 0.007]" that does not set L.
  - No end loss.
- Item 2's data (results.json, cap 32) put every (o, L) at k = 500/550 inside the estimate: cap_set False, m32 0.21–0.68. So the rays are compared at interior line optima, and ESTIMATORS E8 (rays inside a binding region) does not apply there.

## Round-1 findings against the diff
- R-H1 (ḡ ∈ range(G_k) not stated or checked; gb0 in η*, Φ₁): FIXED as a check. It now matters only for the ê diagnostic and for u_L being the named object.
  - (H1) checkpoints and the "(H1) not shown" flag are added, which marks a (k, L) unresolved.
  - gb0 is used in η* and Φ₁.
  - For the rule itself (a real-loss ratio of whatever directions the solves return), (H1) is moot: r(L) needs no range hypothesis, only the label on u_L.
- R-H2a (ê's error against ±20%): FIXED. ê's 1000→final spread and the δ₀ estimate are reported, and ê no longer sets L. For r(L): the paired half-width ≤ 0.10, r stable to 0.04 between iterate 1000 and final, and the solve converged; otherwise "not resolved", and L = 10 stands.

## Full check of the new rule
- **r(L) is a ratio of real-loss one-step decreases on fresh F** (2048 sequences, seed 31002).
  - Each step is scaled on a separate set A (1024, seed 31021), so no step is graded on the data that set its scale, and F is disjoint from A and the training batches (item 2's sets).
  - The solver iterate u_L is labelled ("[stand-in: kernel lag L]"; "residual < 0.05 (Euclidean; it does not bound the G⁺-norm error)").
  - A real-loss ratio is not biased in the way E11 item 4 biases ê, but r still depends on the iterate. The 1000→final stability test of 0.04 is the right guard, and it is present.
- **Paired bootstrap:** valid as specified.
  - Resampling unit: F's sequences.
  - The same resample indices are used for every L at a k.
  - 1000 resamples.
  - The statistic is a ratio of means.
  - Code: `bench/a1late.py` `boot_ratio` (L173–178) does exactly this and returns q05/q95.
- Finding T1 (text, R-H2a wording): "90% paired-bootstrap upper bound" with "half-width" reads as the q95 of a two-sided 90% interval, which is a one-sided 95% bound. State it so: "q95 of the paired bootstrap (upper end of the two-sided 90% interval)". The decision is one-sided (r < 0.2), and the bound used is the conservative one.
- Finding T2 (text, R-H2a scope): the half-width covers F's sampling only.
  - It excludes the sampling of A, which sets the scale. That enters at second order, since the decrease is flat in s at the line optimum.
  - It excludes the single state and seed.
  - Add "conditional on A (seed 31021), one state per k, one seed (preliminary)".
- Finding T3 (text, R-H1 label): "the step the design takes" applies only if the late design's scale rule is a real-loss line search on separate sequences.
  - State which design rule it stands for (OH1's line scale on xsep sequences), or label the A-line-search "[stand-in for the design's scale rule]".
- Finding T4 (text, reading rule): r(L) < 0 means the lagged step decreases the real loss more than the current-operator step. Item 2 shows this at L = 5–30: CG-250 point estimates r(10) = −0.24 at k = 500 and r(30) = −0.24 at k = 550.
  - Add: "r < 0 within its half-width is not resolved. r < 0 beyond it is a result to explain (R-H7: which of why (i)–(iii)), not a reason by itself to prefer stale operators."
  - The rule (an upper bound < 0.2) is unaffected.
- Finding T5 (text, theory statement): QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md | ê ≤ e by O4 ("also minimises the error of O3 over η")
  - This holds when u_0 is the exact minimiser of Φ₁, which is what O3 needs.
  - With an inexact u_0, Φ₁(x) − Φ₁(u_0) = ½‖x − u_0‖²_G + ∇Φ₁(u_0)·(x − u_0), and the linear term can break the inequality.
  - Add "(exact for an exact u_0; with the converged u_0, up to the δ₀ estimate)".
- Finding T6 (text, E11 citation): QUOTE: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.md | (ESTIMATORS E11, in the working copy, pending its commit: not relied on)
  - E11 is merged and committed (31d8cd8; checked CONFIRMED by a separate tm fork, MERGE CHECK E11 in this note).
  - Cite "theory/ESTIMATORS.md E11 (merged 31d8cd8)" where the contract uses it: ê = 1 − cos²_G for an exact u_0, and item 4's bias direction ("an inexact u_0 biases it low (E11 item 4)").
  - L does not rest on it, so "for the ê diagnostic only; L does not rest on it" replaces "not relied on".
  - Also update the same in Lookups.

## Row
- R-H0: PASS. Decision, Needed? and Lookups are present.
- R-H00: PASS. L for the late design; precision: half-width 0.10 against the 0.2 threshold; effort small–medium (21–45 min).
- R-H1: PASS, with the text labels T2–T3.
- R-H1b: PRECONDITION. `bench/a1late.py` (md5 138bbc03fa8ab6357ea661d35fecbcfc at HEAD) still has item 2's solver: `sg.cg(..., iters=CGIT, snaps=…)` at L1087, with fixed iterations and snaps at 64/CGIT. Not yet in the code:
  - the residual target 0.05 and cap 2000;
  - the 1000/final checkpoints with Φ₁ and |u|;
  - r(L) by `boot_ratio` against L = 0;
  - η*_L under G_k with gb0 at the scaled point.
  `boot_ratio` (L173–178) exists and fits. The trace of the changed lines goes before GPU, as the contract lists.
- R-H2: PASS. Every ρ̂ is an estimate; cap-set is labelled "conditional on the cap estimate".
- R-H2a: PASS, with text fixes T1–T2. Each estimator has its error: r has the paired half-width plus the iterate stability; ê has its spread plus δ₀.
- R-H2b0: PASS. Every finished P7 run has a SCORED line: p7_item1, p7_item1_smoke, p7_item2, p7_item2_smoke, p7_item3 (+ parts), p7_item3_smoke.
  - The two exit-77 lines in node/done.txt at 12:31 (p7_item2_smoke, p7_item1) are gate refusals that never ran. If the gate counts them, they need "SCORED … | no measurement (gate refusal)"; this is for the coordinator.
- R-H3: PASS. Order 1, R dropped for ê; K = 32 / 24 caps; lag grid as parameters.
- R-H6: PASS. 0.2, 0.10, 0.04, 2000 and 1000 resamples are disclosed interim constants (§5.4); L = 10 is the fallback.
- R-H7: PASS. Item 2's miss is explained in the why question ((i) the scale gap η* ≈ 1 against s ≈ 0.003–0.005; (ii) solver; (iii) noise), and rev 5 is designed to separate them.
- R-H8: PASS. Flops are checked:
  - 15 × 800 × 1.44e10 + 15 × 2 × 1.77e12 = 1.73e14 + 5.3e13 = 2.26e14 (contract 2.3e14);
  - at the cap, 4.32e14 + 5.3e13 = 4.85e14 (contract 4.9e14);
  - wall 21 / 45 min against a 60 min timeout.
- R-H11: PASS. 1 seed, preliminary.
- R-H14: PASS. P7 is reopened with a new rule and solver after the scored miss.

## Theory admin's prediction (rev 5)
- **Theory (exact, E11 + O3/O4):** for exact u_0, 0 ≤ ê_true(L) = 1 − cos²_{G_k}(u_L, u_0) ≤ 1. The computed ê ≤ ê_true for an inexact u_0 (E11 item 4). The theory does not decide r(L) (E7: the real-loss line optimum is outside what Φ₁ models).
- **Fact-based, not theory** (item 2, CG-250 point estimates, results.json cap 32):
  - k = 500: dec_F L0/5/10/30/100 = 1.446/1.621/1.796/1.646/0.754 e-3, so r = 0 / −0.12 / −0.24 / −0.14 / +0.48.
  - k = 550: 0.708/0.722/0.744/0.877/0.445 e-3, so r = 0 / −0.02 / −0.05 / −0.24 / +0.37.
  - Unpaired relative sd per decrease is 16–22%. A paired half-width ≤ 0.10 needs a per-sequence correlation ≥ about 0.94–0.96 between the L and L = 0 decreases (computation from those sds).
  - Expected outcomes, with converged solves:
    - r(5), r(10) resolved, with upper bound < 0.2 at both k (75%);
    - r(30) resolved with upper bound < 0.2 at 550 (55%), at 500 (50%);
    - r(100) > 0.2 point estimate at both k (80%), but half-width > 0.10, "not resolved" (55%);
    - so L = 30 at 550 (50%) and at 500 (45%), else L = 10;
    - ≥ 1 solve flagged "(H1) not shown" (30%);
    - ≥ 8/15 solves converge before 2000 iterations (40%).
- **Computation:** 2.26e14 flops expected, 4.85e14 at the iteration cap.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H0a
ROW: PASS
SIGN gate=P7 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=b6e52d3fed5673cf167afe6d48c54f4f items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14,R-H1b-precondition

---
# theory_admin:tm (fork), delta check: P7 rev 5.1 (md5 eb711c5321869b3ab7f76327a2af0af6, 61 lines, 2026-11-30), text-only revision of rev 5 (b6e52d3f…)
RULES_AT: 1919c28 HEAD: 1a41f3c FRAME_DIFF: read
- I diffed rev 5 against rev 5.1 in full and ran R-H0p on the whole of rev 5.1: PASS, unchanged from my rev-5 reading. No option or reading rule treats a theory object as a design choice. Labels as before. No end loss.
- T1: FIXED. "paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound)"; precision restated as the half-width of the two-sided 90% interval.
- T2: FIXED. "It is F-sampling only, given the steps fixed on A: conditional on A (seed 31021), ḡ, one state per k and one seed (preliminary)."
- T3: FIXED. The A line search is labelled "[stand-in for the design's scale rule]". That is the label option I offered, and it is acceptable.
- T4: FIXED. "r < 0 within its half-width is not resolved; r < 0 beyond it is a result to explain (R-H7: which of why (i)–(iii)), not by itself a reason to prefer stale operators."
- T5: FIXED. "ê ≤ e by O4 …, exact for an exact u_0; with the converged u_0, up to the δ₀ estimate."
- T6: FIXED. "ESTIMATORS E11, committed 31d8cd8; for the ê diagnostic only, L does not rest on it" (R-H0a), and the same in Lookups.
- The 12 CHANGES do not alter the method or the decision.
  - 1–6 are my T1–T6.
  - 8 states (H1) for each solve's G, consistent with E11 and E9. It is the hypothesis my round-1 R-H1 asked for.
  - 9 is status text.
  - 10–12 are numbers I checked against `bso_P7_item2/out/results.json` (cap 32, k = 500/550, L ≤ 30): m32 0.449–0.675; s_A 0.00263–0.00518; CG-250 residual 0.117–0.253, and 0.399 at k = 400, L = 30. All match.
  - 7 completes the stability test's definition: it compares the last checkpoint before the final iterate (1000, else 250, else 64) with the final iterate. Rev 5 left the test undefined when a solve ends before iteration 1000. Thresholds, rule, decision and cost are unchanged.
- Nit (not blocking): the ê line still says "1000→final spread" and "δ₀ = Φ₁(u_0^(1000)) − Φ₁(u_0^final)". Under change 7 these should read "last checkpoint before final → final". The author can fix this at the next touch.
- The row is as for rev 5: PASS. R-H1b stays a precondition: the trace of the changed `bench/a1late.py` lines comes before GPU. The prediction for rev 5 stands.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0a
ROW: PASS
SIGN gate=P7 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14,R-H1b-precondition

---
# theory_admin:tm (fork): R-H1b trace for P7 rev 5.1 (md5 eb711c5321869b3ab7f76327a2af0af6; signed ALL_FOUR_PASS), 2026-11-30
RULES_AT: 1919c28 HEAD: 1a605cf FRAME_DIFF: read
- Traced files (at HEAD 1a605cf):
  - bs_optimizer/bench/a1late.py, md5 138bbc03fa8ab6357ea661d35fecbcfc;
  - bs_optimizer/bench/stepgap.py, md5 8d3971133a4abc8e48aa605d5b76af11.
- The code is item 2's (rev 3) path. Rev 5.1's rule is not implemented yet.
R-H1b: solver for u_L, u_0 | CGLS on G_{k−L}u = −ḡ to relative residual ‖G_{k−L}u + ḡ‖₂/‖ḡ‖₂ < 0.05 …, hard cap 2000 iterations | a1late.py:1087 → stepgap.py:94–125 (cg) | stand-in + missing
- Stand-in (acceptable): CG on G d = −g, with G = ΨᵀΨ/n symmetric PSD on set D. In exact arithmetic this equals CGLS on Ψ. Its residual sqrt(rn/r0), with r0 = ‖g‖² (stepgap.py:104, 116), is exactly the contract's ‖G u + ḡ‖₂/‖ḡ‖₂.
- Missing: no tolerance stop (it runs a fixed iters=CGIT=250, a1late.py:53); no 2000 cap; snaps only {64, CGIT} (a1late.py:1087), so no 1000 checkpoint. "CGLS" in the contract should read "CG on the normal-equations operator G (≡ CGLS)", or a CGLS routine must be added.
R-H1b: right-hand side | ḡ projected onto range(G_{k−L}) (E9) | a1late.py:1084–1085 (prj = proj_k / make_project(thL); gp = prj(gbar)) | agree
- It removes the known exact null directions, which is E9's stand-in. u_0's gb0 = gp at L = 0 (a1late.py:1090–1091).
R-H1b: (H1) check | Φ₁(u^(j)) and |u^(j)| logged at iterates 64, 250, 1000 and final; … flagged "(H1) not shown" | — | missing
- No Φ₁ is computed under each solve's own operator, G_{k−L} with gp, at the checkpoints. No |u^(j)| is logged and no flag is set.
R-H1b: checkpoint fallback (change 7) | the last checkpoint before the final iterate (1000, else 250, else 64) and … the final iterate | stepgap.py:118–121 (stores the final iterate on exit) | missing
- The final iterate is stored. Missing: the snaps tuple (64, 250, 1000), the early stop, choosing the last checkpoint before the final iterate, and scoring Δ_F at both.
R-H1b: Δ_F, scale on A, scored on fresh F | u rescaled to its real-loss line optimum on A (1024, seed 31021) within [0, 0.999·ρ̂₃₂(u)), item 2's machinery [stand-in for the design's scale rule]; Δ_F … on F (2048 sequences, seed 31002) | a1late.py:507–556 (corner); line: stepgap.py:137–141; sets: a1late.py:1005 (draw_sets D, F 31002, A 31021) | agree (sets, guard, scoring) + stand-in (line grid)
- smax = 0.999·ρ̂_cap (L526). The scale comes from A, and per-sequence decreases are scored on F (L551–552, dseq = F0 − Fs).
- The line is a 25-point log grid on [1e-4·smax, smax] with no refinement (stepgap.py:138). Neighbouring points differ by a factor of 10^(1/6) ≈ 1.47, so the chosen s can be off the optimum by up to a factor of about 1.21. Under a quadratic line that costs up to about 4–5% of each decrease.
- That quantization is deterministic given A. It is NOT in the F bootstrap, and it can move r by about ±0.05 against the 0.10 half-width.
- Required: refine (golden section on A after the grid, as in A5 stage 1), or state this error beside r and count it against the 0.10.
R-H1b: r(L) and the paired bootstrap | r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) …; paired-bootstrap q95 …; 1000 resamples of F's sequences, the same sequences for every L at a k | a1late.py:161–178 (boot_idx, boot_ratio); L1134–1142 (ratios to "ref" only) | agree (machinery) + missing (the r(L) call)
- Pairing unit: sequences of F.
- The resample indices are cached per n (BOOTIDX, seed SEED_BOOT + n), so they are identical for every L at a k: paired.
- NBOOT = 1000 (L52). boot_ratio returns q05/q95.
- Missing:
  - the call boot_ratio(seqs["o L=…"][32], seqs["o L=0"][32]) (the code compares only to "ref");
  - r = 1 − ratio, so **r's q95 = 1 − the ratio's q05**, which the code author must map correctly;
  - the half-width (q95 − q05)/2 of r ≤ 0.10;
  - the 0.04 stability test between the two scored iterates;
  - the per-(k, L) "not resolved" logic;
  - the rule "largest grid lag with q95(r) < 0.2 among resolved; else L = 10; k = 400 reported, not used". The current rule is e(L) < 0.2, at L70 and L1112–1113, and must be replaced, not kept as the rule.
R-H1b: bind flags | Every (k, L) whose line optimum reaches 0.999·ρ̂₃₂ is labelled cap-set …; cap_set at caps 24 and 32; "conditional on the cap estimate" | a1late.py:539–550 (cap_set = flag "hi"; edge_bound = hi or m ≥ EDGE_M 0.97, L71; E8 label) | agree
- Missing only: the per-L label "conditional on the cap estimate" when L rests on a cap-set reading. This is text in the result.
R-H1b: ê diagnostic (E11) | ê(L) = [Φ₁(η*_L u_L) − Φ₁(u_0)]/(−Φ₁(u_0)), η*_L = −gb0·u_L/(u_Lᵀ G_k u_L), gb0 … in both η* and Φ₁; … 1000→final spread and the δ₀ estimate | a1late.py:1102–1106 (e(L) and dec0 = −Φ₁(u_0) with gb0, G_k) | missing (ê, η*, spread, δ₀); e(L) beside it agrees
- Φ₁(u) = gb0·u + ½uᵀG_k u is the form at L1105 (Gk at L1075). So ê needs η*_L, then Φ₁(η*_L u_L), with gb0 and G_k as there (E11 (H1)–(H3)).
- Also needed: Φ₁(u_0) at the checkpoint and the final iterate, for the spread and δ₀.
R-H1b: flop count | rev 5.1 cost: 15 × iterations × 1.44e10 + 15 × 2 × 1.77e12 | a1late.py:1088 (CNTX gprod_rows += CGIT × rows) | missing
- The count must use the actual iteration count per solve, and add the second scored iterate's line and scoring.
R-H1b: PRECONDITION (code missing)
SIGN gate=P7 role=theory rule=R-H1b verdict=PRECONDITION by=theory_admin:tm contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H1b
- **Code rev 5.1 still needs, for the code master:**
  1. CG with a residual target of 0.05, a cap of 2000, and checkpoints at 64/250/1000 plus final. Record the actual iteration count. Relabel "CGLS" as CG on G (≡ CGLS), or add CGLS.
  2. The (H1) check: Φ₁ under the solve's own G_{k−L} and gp, and |u|, at each checkpoint, with the "(H1) not shown" flag.
  3. Score Δ_F (corner) at the last checkpoint before the final iterate and at the final iterate, then apply the 0.04 stability test.
  4. r(L) = 1 − boot_ratio(o L, o L=0) at cap 32, with cap 24 beside. q95(r) = 1 − q05(ratio). Half-width ≤ 0.10. "Not resolved" logic. The L rule replaces e(L) < 0.2, with the L = 10 fallback and k = 400 excluded.
  5. Line-scale quantization: golden-section refinement on A, or the stated grid error (about ±0.05 in r) counted against the half-width.
  6. ê: η*_L and Φ₁(η*_L u_L) with gb0 and G_k; the ê spread and δ₀ = Φ₁(u_0^(ckpt)) − Φ₁(u_0^final); e(L) beside it.
  7. The grid L ∈ {0, 5, 10, 30, 100} at k ∈ {400, 500, 550}, with θ_150 dropped. Check the Y2STATES / Y2LAGS defaults (settings S2 [150, 400, 500, 550], LAGS [0, 5, 10, 30, 100]).
  8. The flop count from the actual iterations.
  9. The labels: [stand-in for the design's scale rule]; the conditional label (A, ḡ, one state per k, one seed); "conditional on the cap estimate".

---
# theory_admin:tm (fork): R-H1b trace for P7 rev 5.1 on the staged code (contract md5 eb711c5321869b3ab7f76327a2af0af6), 2026-11-30
RULES_AT: 1919c28 HEAD: 9c61951 FRAME_DIFF: read
- Traced files (staged, $SCRATCH/hn_logs/held/P7/code_rev5):
  - bs_optimizer/bench/a1late.py, md5 b4d53f1f9131366477d7b2d454050f2f (verified);
  - bs_optimizer/bench/run_a1late.sh, md5 5e833f980ebae6e46a59b44aa76a2ee0;
  - checks/unit_r5.py, md5 bbc8f4c2589fb43c31f87e9b457ec549 (log: UNIT R5 OK);
  - TRACE.md, md5 8aec682a8dece0042b8be4ab4791b335 (used only to find the lines; every claim was checked in the code);
  - helpers as installed: bench/stepgap.py 8d3971133a4abc8e48aa605d5b76af11 (sg.line, dot, axpy, Gv).
R-H1b: 1 solver | CG … to relative residual ‖G_{k−L}u + ḡ‖₂/‖ḡ‖₂ < 0.05 …, hard cap 2000 | a1late.py:1251–1300 cg_r5; constants :115–118; LAB_SOLVE :131 | agree
- It is CG on G from u = 0. The update q ← (rn/rz)q + r is stepgap.cg unpreconditioned. r = −b − Gd, so √(r·r/b·b) is the contract's residual (:1279).
- The stop is at < 0.05 or 2000. It keeps 64/250/1000 plus the final iterate, with the true residual ‖Gu + b‖/‖b‖ at each kept iterate.
- "converged" = tol-stop and true residual < 0.05 (:1295). Iterations are recorded.
- The relabel reads "CG on the normal-equations operator G_{k−L} (= CGLS in exact arithmetic)".
R-H1b: 2 (H1) check | Φ₁(u^(j)) and |u^(j)| logged at iterates 64, 250, 1000 and final; a solve whose Φ₁ still falls at a steady rate with |u| growing at the cap is flagged "(H1) not shown" | a1late.py:1290–1292 (Phi1_own = b·u + ½uᵀGu with the solve's own G and b; ‖u‖); h1_check :1303–1325 | agree with the contract's check; stand-in as a test of (H1) (ruling N3)
R-H1b: 3 Δ_F at two iterates and 0.04 stability | Δ_F(u_L), Δ_F(u_0) at the last checkpoint before the final iterate (1000, else 250, else 64) and at the final iterate | a1late.py:1294; :1477–1490 (corner at "final" and "kept"); :1529–1535 (STAB_TOL 0.04 on r_final − r_kept, cap 32) | agree
- Each solve uses its own iterates (ruling N4).
R-H1b: 4 r(L), q95 bound, rule | r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) … paired-bootstrap q95 … below 0.2; half-width … ≤ 0.10 (1000 resamples of F's sequences, the same sequences for every L at a k) | a1late.py:1328–1334 r_of; :161–178 boot_idx/boot_ratio (unchanged); :1494–1497; :1522–1545; l_rule :1366–1390; NBOOT guard :140–148 | agree
- r_q95 = 1 − ratio_q05, and half-width = (q95 − q05)/2. Unit-checked to 1e-15.
- Pairing: one cached index set per n, so every L, both iterates and both caps at a k use the same 1000 F resamples (paired).
- The rule is the largest resolved lag with q95(r) < 0.2 (L = 0 qualifies). Fallback is L = 10. k = 400 has used_for_L false. e(L) < 0.2 is no longer a rule in this path.
R-H1b: 5 scale quantization | u rescaled to its real-loss line optimum on A … within [0, 0.999·ρ̂₃₂(u)) [stand-in for the design's scale rule] | a1late.py:1212–1248 line_refined; :580–581 corner(refine=True); LAB_SCALE :121 | agree
- Golden section in log s on the grid neighbours, with the upper end ≤ smax. The update steps are correct. The best of all evaluations is kept.
- With 10 evaluations the final log-width is 0.7675·0.618⁸ = 0.0163, so s is within a factor of 1.016. Under a quadratic line that costs about 3e-4 of a decrease, against about 4–5% for the grid alone.
- Unimodality is assumed and stated in error_note.
R-H1b: 6 ê via E11, spread, δ₀ | ê(L) = [Φ₁(η*_L u_L) − Φ₁(u_0)]/(−Φ₁(u_0)), η*_L = −gb0·u_L/(u_Lᵀ G_k u_L), gb0 … in both η* and Φ₁; … spread and the δ₀ estimate; e(L) beside | a1late.py:1337–1351 ehat_of; :1500–1519 | agree
- η* and Φ₁(η*u) use gb0 = proj_k(ḡ) and G_k. (H3) uᵀG_k u > 0 is checked.
- Φ₁(u_0) comes from the L = 0 solve (operator G_k, right-hand side gb0). δ₀ = Φ₁(u_0^kept) − Φ₁(u_0^final).
- LAB_EHAT (:134) cites E11 item 4, "diagnostic only, does not set L". ê does not enter l_rule.
R-H1b: 7 grid | k ∈ {400, 500, 550} × L ∈ {0, 5, 10, 30, 100}; θ_150 dropped | a1late.py:68–72; :138–148 (θ_150 refused; a non-smoke run exits unless the grid, CG constants, NBOOT 1000 and NGS 10 equal the contract's) | agree
R-H1b: 8 flop count | 15 × iterations × 1.44e10 + line, scoring, root tests | a1late.py:259 (Av adds the rows of every G product); :1299–1300 (per-solve G_products from the actual count); golden-section rows counted; :184 series_flops_total | agree
- It counts every actual product: the CG iterations, the true-residual and Φ₁ products at kept iterates, and the ê products.
R-H1b: 9 labels | [stand-in for the design's scale rule]; conditional on A (seed 31021), ḡ, one state per k and one seed (preliminary); "conditional on the cap estimate" | a1late.py:121–135 (LAB_SCALE, LAB_COND, LAB_CAPEST, LAB_SOLVE, LAB_EHAT), stored at RES["labels_rev5"]; cap-estimate label in l_rule (:1384–1386); precision label on each k's rule and on L_design | agree
RULING N1 (converged = tol-stop and true residual < 0.05): agree. The contract's residual is the true one, and requiring both is stricter.
RULING N2 (a (k, L) is unresolved if u_0's solve is unconverged or flagged): agree. r(L) depends on both directions.
RULING N3 ((H1) "steady rate", 0.5 at the cap): a labelled DIAGNOSTIC, a stand-in, not a test that shows (H1).
- What shows (H1) is convergence, exactly: the CG residual is r_j = −b − G d_j, and P_null G = 0, so P_null r_j = −P_null b for every j. Hence ‖P_null b‖/‖b‖ ≤ the true residual. Every resolved solve (true residual < 0.05) has (H1) shown to 5% [exact; null space of the G used].
- The flag acts only at the cap, i.e. on unconverged solves, which N2 already leaves unresolved. So the flag and its 0.5 constant cannot change L.
- Text fix, non-blocking: add to LAB_SOLVE or the h1 rule string "(H1) is shown to the true residual by convergence (‖P_null ḡ‖/‖ḡ‖ ≤ residual); the steady-rate flag is a diagnostic for unconverged solves".
RULING N4 (stability not applicable when a solve kept no iterate before its final one): agree. Such a solve converged in under 64 iterations.
RULING N5 (readable iff u_0 is resolved and ≥ 1 L > 0 is resolved; L = 0 if none qualifies; non-monotone readings labelled): agree with the contract's rule. The theory says nothing about monotonicity in L, and labelling is right.
RULING N6 (ḡ by rev 3's rule, unrefined, checked against item 2): agree. Rev 3's ḡ rule stays signed.
RULING N7 (ê pairs and δ₀ from each solve's own iterates): agree.
RULING N8 (golden section: 10 evaluations, interior optima only, best of): agree. "hi" stays cap-set at the guard, and "lo" is labelled.
RULING N9 (state order 500, 550, 400): no theory quantity; N/A.
RULING N10 (r0, r1, ref, δ_G, per-flop and ratios to ref not run): agree. They are not in rev 5.1's method, and per-flop is regenerable from the stored dec_F and iteration counts.
R-H1b: PASS
SIGN gate=P7 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H1b

# theory_admin:tm3 (fork of the calibrated theory master tm3): re-sign of P7 rev 5.1 (md5 eb711c5321869b3ab7f76327a2af0af6, 61 lines), 2026-11-30
RULES_AT: 18340db HEAD: 5abf84e FRAME_DIFF: read
- Why this section: the retired tm's ROW SIGN (lines 512 and 489) lists "R-H1b-precondition", which is not a rubric id, so the gate refuses it. tm3 audits rev 5.1 again on the whole theory row and signs with valid ids. tm's earlier sections stand as record. Frame diff 18340db..HEAD: CHARTER appendix "R is not the focus" and the calibration-results rule (one SWARM_SETUP line). Neither changes this row: rev 5.1 uses R only as the cap estimate ρ̂₃₂, with the 0.999 guard labelled, and asks no R precision.
- Authorship: not the author (active_admin:am, proposer fork). Contract md5 verified: eb711c5321869b3ab7f76327a2af0af6.

RULINGS:
- BEST_STEP L9, "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.": obeyed for the cap. The step's scale is its line optimum on [0, 0.999·ρ̂₃₂(u)) (contract L7, L11). The guard is labelled (CHARTER L391, L395), and cap-set readings are "conditional on the cap estimate" (L14, L25). The lagged kernel G_{k−L} is a design stand-in, labelled "[stand-in: kernel lag L]" (L24), as the owner allows (CHARTER L393), and is never called theory.
- BEST_STEP L21, "No frozen-kernel statements. The infinite series is the result; no partial sum is a result." and L22, "the kernel is the one at the end of the step.": ê is labelled "[O3 + O4; Φ₁, R dropped …]" (L26) and does not set L. G_k is "the CE GN stand-in … never the theory's kernel" (L7). Obeyed.
- BEST_STEP L191, "Anything about more than one step or about the final loss.": the quantities are one-step decreases at fixed states (L11). The per-flop figure in L43 is a fact from item 2, not theory. Obeyed.
- BEST_STEP L23, "The metric is the expected loss on all the data.": Δ_F is scored on a held-out set F (2048 sequences), a stand-in for all the data, and is labelled conditional on A and on one state (L12). Obeyed.
OWNER QUESTION: none (the lagged kernel was settled by the owner, CHARTER L393).
QUOTE: best_step/BEST_STEP.md | There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | An inexact reference solve makes the computed ratio too small, i.e. it errs toward accepting the direction.

R-H0p (premise check, on the whole contract):
- Option and reading, restated: L = the largest grid lag whose real-loss shortfall r(L) = 1 − Δ_F(u_L)/Δ_F(u_0) has paired-bootstrap q95 < 0.2 (L11). Δ_F is the held-out decrease of the step scaled to its real-loss line optimum inside the cap estimate (L11). In BEST_STEP terms this measures one-step decreases of two stand-in directions (−G_{k−L}⁺ḡ and −G_k⁺ḡ, with order-1 operators and the CE GN kernel at θ) inside the root-test estimate of R. It does not claim to be the best step or the batch best step, and it decides a design constant, not a theory object. Allowed.
- The cap is not offered as an option (L7). The estimate is called an estimate ("inside the order-32 root-test estimate", L3). There are no divergence readings, and no reference optimizer is used as a bar. ê is a labelled truncation with R dropped (L26), and its bias direction is stated (E11 item 4). The precision of r is stated as F-sampling only (L12), so no self-consistency spread is offered as an error bound. The reading "r < 0 … not by itself a reason to prefer stale operators" (L12) does not overread a one-step sign. PASS.
- R-H0: PASS. Decision (L9–14), Needed? (L16–20) and Lookups (L40–44) are present.
- R-H0a: PARTLY_ANSWERED. ê(L) is closed-form (DESIGN O3 + O4; ESTIMATORS E11 items 1–4, committed). The real-loss shortfall of the capped step, and so L, is not decided by the theory (E7: Φ₁ beyond ρ(u) is not the loss; the step at s ≈ 0.003–0.005 is ~130× short of η* ≈ 1, L10). The contract states the same (L17).
- Prediction: the theory admin's rev-5 prediction (tm, "Theory admin's prediction (rev 5)" above) is re-confirmed for rev 5.1, which changes text only (L49). The theory part: 0 ≤ ê_true ≤ 1, and computed ê ≤ ê_true for an inexact u_0 (E11.4); r(L) is not decided by the theory. The fact-based part: tm3 re-checked the r point estimates from item 2's dec_F (k = 500: 1 − 1.796/1.446 = −0.24 at L = 10, 1 − 0.754/1.446 = +0.48 at L = 100; k = 550: 1 − 0.877/0.708 = −0.24 at L = 30), and they agree. Expected outcomes stand as written: L = 30 at 550 (50%), at 500 (45%), else 10; ≥ 1 "(H1) not shown" (30%); ≥ 8/15 converge (40%); 2.26e14 flops, 4.85e14 at the cap.
- R-H00: PASS. The decision is L for the late-phase design (L10). The precision is a half-width ≤ 0.10 around the 0.2 bound (L12), sized to tell which side of 0.2 r lies on. Effort is small to medium, ≈ 21 min of one lane (L13). The stop condition is concrete, with fallback L = 10 (L14).
- R-H1: PASS. Every object is named for what it is: u_L "[stand-in: kernel lag L]", G_k "the CE GN stand-in", the A line search "[stand-in for the design's scale rule]" (L11), ê labelled [O3 + O4; Φ₁, R dropped] (L26). Nothing is called "best". (H1) is stated for each solve's G (L24; E9, E11).
- R-H1b: PASS, re-confirmed on the installed code. bs_optimizer/bench/a1late.py md5 b4d53f1f9131366477d7b2d454050f2f equals tm's traced md5 (section "R-H1b trace … on the staged code", HEAD 9c61951). The only commit touching it since is the install 4a2bc98, and bench/ is clean. Spot-checked lines:
  - :114–119: CON51 = eb711c53…, CG_TOL 0.05, CG_MAX 2000, CG_CK 64/250/1000, R_TOL 0.2, HW_TOL 0.10, STAB_TOL 0.04, L_FALLBACK 10. These equal L11–14 and L24.
  - :1251–1300 cg_r5: stops on relative residual < CG_TOL or at the cap. At the kept iterates it logs the true residual, Φ₁ under the solve's own G and b, and |u| (the (H1) check, L24).
  - :1328–1334 r_of: r = 1 − ratio, with q95(r) = 1 − q05(ratio) and half-width = (q95 − q05)/2 from a paired boot_ratio (L11–12).
  - :1337–1351 ehat_of: η*_L = −gb0·u_L/(u_Lᵀ G_k u_L), ê = (Φ₁(η*u_L) − Φ₁(u_0))/(−Φ₁(u_0)), with (H3) checked. This agrees with L26 and E11.
  - :121–135: labels LAB_SCALE, LAB_COND, LAB_CAPEST, LAB_SOLVE, LAB_EHAT.
  - One code constant not in the contract: H1_RATE = 0.5 (:122), the "steady rate" threshold for the (H1) flag. It is disclosed in the code and only labels a solve "not resolved", which falls back to L = 10. Interim and disclosed (R-H6, §5.4). It is not a FAIL; it is reported for the record.
- R-H2: PASS. ρ̂₃₂/ρ̂₂₄ are root-test estimates and are labelled so ("cap-set … conditional on the cap estimate", L14, L25). R is never questioned.
- R-H2a: PASS. Each estimator has its error against the decision's precision: r has the paired half-width ≤ 0.10 plus the 0.04 iterate stability (L12, L14); the solve has its true residual < 0.05 (Euclidean, L24, which says explicitly that it does not bound the G⁺-norm error); ê has its spread and δ₀ (L26). The cap uses the root test, the simplest method, consistent with "R is not the focus".
- R-H2b0: PASS. Every finished P7 run is scored in this note (p7_item1, p7_item2, p7_item3 and their smokes). Rev 5.1's own runs (p7r5_item2_smoke, p7r5_item2) are still to run.
- R-H2b: N/A (no new result). Item 2's miss is diagnosed as the why question (L3) and is routed by this task itself.
- R-H3: PASS. The truncations are stated with their parameters: order 1 for the directions and ê, R dropped in ê, caps K = 24/32, the lag grid, CG_MAX, and 1000 resamples.
- R-H6: PASS. 0.2, 0.10, 0.04, 2000 and 1000 are disclosed interim constants (L11–14). 0.2 is the decision's precision, carried from signed rev 3, and the result is labelled preliminary with fallback L = 10. Theory cited: DESIGN O1, O3, O4; E7–E11; CHARTER L393, L394 (L41).
- R-H7: PASS. Item 2's scored miss is the subject of this task (why (i)–(iii), L3). No unexplained result bears on it.
- R-H8: PASS. The prediction is on record (above). Cost is 2.3e14 flops / 21 min, and 4.9e14 / 45 min at the cap (L34), with arithmetic re-checked by tm: 15 × 800 × 1.44e10 = 1.73e14, plus 5.3e13. The run answers the next design's question (L for the late phase).
- R-H11: PASS. 1 seed, one state per k, preliminary (L12, L42).
- R-H14: PASS. P7 stays in active/ with a new rule and a new solver after item 2's scored miss (L43–44). Not a loop.
VERDICT: PASS
R-H1b: PASS
SIGN gate=P7 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm3 contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H1b
R-H0a: PARTLY_ANSWERED
SIGN gate=P7 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0a
ROW: PASS
SIGN gate=P7 role=theory rule=ROW verdict=PASS by=theory_admin:tm3 contract_md5=eb711c5321869b3ab7f76327a2af0af6 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# theory_admin:tm3 (fork), after-run scoring: p7r5_item2_smoke (P7 rev 5.1, md5 eb711c5321869b3ab7f76327a2af0af6), 2026-11-30 15:14
RULES_AT: 18340db HEAD: b7b6835 FRAME_DIFF: read (CHARTER: R not the focus, structural vs wording vs code, node for P6+P7; SWARM_SETUP: calibration results, structural vs wording; none bears on this scoring)
- **Read:** `$SCRATCH/hn_logs/node/p7r5_item2_smoke.log` (68 lines), `$SCRATCH/hn_logs/bso_P7r5_item2_smoke/item2.log` (104 lines), `provenance.txt`, `out/results.json` (settings, sets, L_design, solves_summary, flops, nonfinite_paths), `out/tensors/r5_k500_dseq_F.pt` (present). Code: `bench/a1late.py` b4d53f1f (unchanged; import md5 in item2.log L5). No INVESTIGATE line in either log (grep count 0).
- **Smoke size:** N=64 (D), NA=64, NF=128, NBOOT 200, CG tol 0.05 cap 2000 kept [64, 250, 1000], k=500, L ∈ {0, 10} (results.json settings; item2.log L4). The main run is at item 2's sizes: N=1024, NA=1024, NF=2048 (`bso_P7_item2/item2.log` L3).
- **Prediction for this smoke** (contract L38, the note's smoke practice L190–200): it runs to completion; outputs are finite; the wrapper is OK; and it prints the residual every 100 iterations, Φ₁ and |u| at the checkpoints, r and its half-width, and ê and e. The theory part, from rev 5 (L472–475), re-confirmed for rev 5.1: 0 ≤ ê_true ≤ 1; ê ≤ e (O4).
- **Measured, every printed number checked:**
  - exit 0; NONFINITE 0; nonfinite_paths []; PROVENANCE UNCHANGED; A1LATE OK; PINS OK; REPRO OK 1.3642; complete=True; 95 s; series_flops 4.82e12.
  - The residual printed every 100 iterations for L=0 and L=10. Checkpoints: L=0 true residual 2.713 / 1.177 / 0.8448 / 1.262, Φ₁ −113 / −415 / −1045 / −1760, |u| 1.78e3 / 1.18e4 / 5.87e4 / 1.71e5. L=10: 1.701 / 1.395 / 1.78 / 1.163, Φ₁ −114 / −419 / −1065 / −1841, |u| 1.77e3 / 1.18e4 / 5.93e4 / 1.80e5.
  - Both solves hit the cap at 2000 without converging; (H1) ratios: L=0 phi 0.850, |u| 1.80; L=10 0.902, 1.90; flag True for both.
  - E9 ‖P_null ḡ‖/‖ḡ‖ 5.5e-10 (L=0) and 0.028 (L=10).
  - r: L=0 r = 0 (trivial). L=10 r −0.073, q05 −0.514, q95 0.780, hw 0.647, r(kept) 0.250, move −0.323. Unresolved on every criterion; the rule is not readable, so L = 10 stands (L_design).
  - ê: L=0 −1.2e-12 (= 0 to rounding, u_L = u_0, as it must be). L=10 0.951 (kept 0.857), e 21.25; so ê ≤ e holds and ê ∈ [0, 1]. δ₀ = 714.5 against −Φ₁(u_0) ≈ 1760.
  - Cap-set False at caps 32 and 24 for both lags. Line optima: s_A 1.70e-5 / 2.17e-5 (final), inside smax 8.69e-5 / 8.37e-5.
  - Memory gradient m-K chosen (dec_A 1.94e-3 against m-T 4.12e-4).
  - Replay check "not applied (sizes differ from item 2's)" (item2.log L14). In a full run it is enforced: a1late.py:1360–1361 exits without YI2JSON, and :1421–1424 aborts if L_D differs from item 2's by more than 1e-6.
- **(H1) flags, ruling.**
  - (H1) is E11's ḡ ∈ range(G) for each solve's G. Convergence is what shows it: the CG residual's null-space part is −P_null b at every iterate, so a converged solve (true residual < 0.05) shows (H1) to 5% (RULING N3, this note, rev 5.1 R-H1b section, L86–88).
  - The flag (a1late.py:1303–1321, H1_RATE 0.5 at :122) acts only at the cap, i.e. on unconverged solves. The contract (L14) already counts those as "not resolved", which falls back to L = 10.
  - The known exact null directions are removed (E9 5.5e-10 / 0.028). A sample-rank deficiency is excluded by counting: P = 82144 weights (check_repro SETTINGS), against rank(G_D) ≤ N·T·(V−1) = 64·32·255 = 522,240.
  - So the smoke's failure to converge is G_D's conditioning at N=64 against a memory ḡ built from other batches, not a demonstrated (H1) failure. The size effect is measured: at the same k = 500 and CG 250, item 2 at N=1024 reached a relative residual of 0.117–0.253 (contract L18), while the smoke at N=64 is at 1.18 / 1.40 at iterate 250.
  - **Expected at smoke size; not a stop.** In the main run the flag can recur; the contract predicts it (≥ 1 flagged, 30%, L30), and the code makes such a (k, L) unresolved (L = 10 fallback). It does not invalidate E11's ratio at converged points.
  - **Reading rule:** at a flagged or unconverged (k, L), ê is not read. Its u_0 is far from the minimiser: here δ₀ = 714 is 0.41 of −Φ₁(u_0), so E11 item 4's low bias is uncontrolled. Its r is "not resolved" by the contract. Only converged, unflagged points carry ê or r. The smoke's ê 0.951 and r −0.073 carry no information about L.
- **R-H7:** nothing disagrees with a prediction. The smoke checks code paths, finiteness and what it prints. Every item the contract lists for the smoke is printed. The replay check is enforced in the main run by code. The main run (p7r5_item2) may be queued. Cost stands: an upper bound of 4.9e14 flops / 45 min at the cap (contract L34). The smoke's 1000 iterations per solve at about 1.47 s per 100 iterations at N=64 does not scale the main run's time, since that cost scales with N.

SCORED: p7r5_item2_smoke | completes, all outputs finite, wrapper OK; prints residual/100 it, Φ₁ and |u| at checkpoints, r and half-width, ê and e (contract L38); ê ∈ [0,1], ê ≤ e (rev-5 theory part) | exit 0; NONFINITE 0; PROVENANCE UNCHANGED; A1LATE OK; all listed prints present; 0/2 solves converged at N=64 (true residual 1.26/1.16 at 2000), (H1) flagged at k=500 L=0 and L=10; L=10 ê 0.951 ≤ e 21.25; r(10) −0.073 hw 0.647 unresolved → L = 10 fallback; replay check deferred to the full run by code | held | smoke criteria met; flags are the smoke-size conditioning of G_D (N=64 vs 1024), handled by the contract's "not resolved" rule; no number read for L
R-H7: PASS (p7r5_item2 may be queued; flags expected at smoke size; flagged/unconverged points' ê and r are not read)

# theory_admin:tm3 (fork), after-run scoring: p7r5_item2 (P7 rev 5.1, md5 eb711c5321869b3ab7f76327a2af0af6), 2026-11-30 16:06
RULES_AT: 18340db HEAD: de7d5a1 FRAME_DIFF: read (CHARTER appendix: R is not the focus, structural vs wording, approval before the node, smokes on the login node, GPU fill, coordinator starts masters, do not optimize for one problem; SWARM_SETUP mirrors. None changes what is scored here; "R is not the focus" applies to the ρ̂₃₂ finding below: it is a code defect to fix, not an R-precision question)
RULINGS: BEST_STEP L22 "the kernel is the one at the end of the step" (u_L = −G_{k−L}⁺ḡ is labelled [stand-in: kernel lag L], contract L24; CHARTER L393 allows it labelled); L21 "no partial sum is a result" (Φ₁, R dropped, is a truncation; ê is a diagnostic, contract L11); L191 "Anything about more than one step or about the final loss" (not touched: one-step decreases at fixed states).
- Read: $SCRATCH/hn_logs/node/p7r5_item2.log (70 lines), $SCRATCH/hn_logs/bso_P7r5_item2/item2.log (all non-CG-progress lines), out/results.json (every lag record, rule, nonfinite paths, flops_total 2.642e14, wall_s 2832), provenance.txt not needed past "PROVENANCE UNCHANGED"; bench/a1late.py (md5 b4d53f1f…, unchanged) L323–393 (E9 projection), L561–576 (corner, ρ̂ skip), L1300–1323 (h1_check), L1360–1380 (l_rule), L1456–1478 (solve loop); bench/a1s1b_red.py rho_of; bench/rootR.py radius_from_norms L20–30.
- Facts of the run: 15 solves; converged 4/15: the three L = 0 (663, 649, 628 iterations, true residual ≈ 0.05) and k = 550 L = 5 (898 iterations, 0.0479, (H1) flag False). The other 11 (all L ≥ 5 at k = 500 and 400; L ≥ 10 at k = 550) hit the 2000 cap with the true residual RISING after a minimum near 0.09–0.2 (e.g. k = 500 L = 5: 0.087 at it 400 → 0.331 at 2000; L = 100: 6.80), Φ₁(own G) falling without bound (k = 500 L = 100: −7.6e3) and |u| growing to 3e4–1.9e6 (vs ≈ 2.1e3 at L = 0); all 11 flagged "(H1) not shown". E9 projection removed |ḡ − Pḡ|/|ḡ| = 5e-10 at L = 0 and 0.008–0.19 at L > 0, growing with L. Resolved lags: [0] at every k → rule not readable at 500, 550 (and 400, reported only); L = 10 printed as the fallback.

INVESTIGATED: $SCRATCH/hn_logs/node/p7r5_item2.log NONFINITE 5 | the 5 non-finite values are all `rho_u/rho32` = NaN (results.json paths /item2/{500/30, 500/100, 550/100, 400/30, 400/100}/scored/final/rho_u/rho32): the order-32 root-test estimate ρ̂₃₂ along the FINAL CG iterates of unconverged lagged solves, |u| = 4.9e5, 1.5e6, 8.3e5, 1.0e6, 1.9e6. Code path: a1late.py corner() L570 `r = A.rho_of(th, u, xD, tag)` → a1s1b_red.rho_of `sq += z.pow(2).sum()` over Taylor coefficients 0..32 → rootR.radius_from_norms. The coefficient norms grow like ρ̂⁻ᵏ; with ρ̂₂₄ = 1.8e-6–1.1e-5 at these directions, ‖P₃₂‖ ≈ (1e5–5e5)³² ≈ 1e160–1e182 and its square overflows float64 (> 1.8e308) to inf, so the log-slope fit returns NaN. ρ̂₂₄ (squares ≈ 1e240–1e275) stays finite, which matches exactly: every direction with ρ̂ ≳ 1.5e-5 is finite, every one below is NaN. CLASS: not a loss and not a step. No step was taken at cap 32 for these five (corner L573–575 records "skipped: rho_hat_32 not finite"); the cap-24 corner was used. So it is neither E10 (i) (no step left R on account of it) nor (ii) (no non-finite loss). It is an arithmetic overflow in a diagnostic of R's estimate: a software defect in rho_of for large-norm directions (fix: rescale u to unit norm before the root test and divide ρ̂ by |u|, exact by BEST_STEP Theorem 3.1 homogeneity, r_u(sd) = s·r_u(d)). The code's printed label "(i) left R or unclassified" is wrong for these five. VOIDS: no reported number. The five (k, L) are unresolved for independent reasons (solve at cap, (H1) flag), their r at cap 32 is absent ("no r at cap 32") and the rule did not use them. Every other value in results.json is finite (the nonfinite_paths list has exactly these 5). Until rho_of is fixed, no ρ̂₃₂ for a direction with |u|/ρ-scale this large may be used anywhere (CHARTER L390 spirit: code fault found and fixed before its output is used).

(H1) at N = 1024 (task item 3). Diagnosis by R-H2b:
- The pattern is the one ESTIMATORS E9 describes for a right-hand side outside range(G): the true residual's null-space part is −P_null b at every iterate (this note, RULING N3), so the residual floor bounds that part from above. At k = 500 the floor is about 0.087 (L = 5), 0.13–0.19 (L = 10), 0.24–0.29 (L = 30) and 0.57 (L = 100). With CG tolerance 0.05, none of these can converge. The iterates then grow along near-null directions: Φ₁(own G) is unbounded below exactly when ḡ ∉ range(G) (E11 (H1)).
- At L = 0 the same projection leaves the RHS in range(G_k) to 5% (converged), and at k = 550 L = 5 too (floor < 0.048). So the residual fraction outside range(G_{k−L}) grows with L, from below 5% to tens of percent.
- What is left outside the range after the E9 projection is either (a) a symmetry-null component that the 6 alternating rounds of lin_proj/nl_null (a1late.py L387–392) did not remove, or (b) genuine non-symmetry null directions of G_{k−L} on D that ḡ(θ_k) reaches. E11's text foresaw (b): "Removing the known symmetry null directions (E9) secures it only if G has no other null directions that ḡ reaches." The logs do not separate (a) from (b): the projection's own convergence over rounds and the rank of G_{k−L} are not logged.
- R-H2b: (1) solver/stand-in. Yes. CG on a singular system with an inconsistent RHS does not compute the contract's object u_L = −G_{k−L}⁺(Pḡ). That object exists for any RHS (the pseudo-inverse = the minimum-norm least-squares solution), but CG reaches it only under (H1). So the scored u_L at L > 0 (except k = 550 L = 5) are unconverged CG iterates, not the stand-in. (2) wrong object: yes, as a consequence of (1). The final iterates' r ≈ 0.95–0.98 and ê ≈ 0.97–0.998 are properties of iterates dominated by near-null growth (η* 1e-5–2e-2), not of u_L. (3) bug: not excluded for part (a) (projection rounds); no evidence of a code fault in CG itself (L = 0 converges in 628–663 iterations at every k). Not a gap in the theory: the theory says the object needs (H1) (E11, E9), and the run shows (H1) fails for the lagged RHS.

SCORED: p7r5_item2 | rev 5.1 (L29–30) and theory note rev 5 (L472–486): r(5), r(10) resolved with q95 < 0.2 at k = 500 and 550 (75%); r(30) resolved < 0.2 at 550 (55%), 500 (50%); r(100) point > 0.2 at both k, not resolved (55% / 80%); L = 30 at 550 (50%) / 500 (45%), else L = 10; ≥ 1 solve flagged "(H1) not shown" (30%); ≥ 8/15 solves converge (40%) | resolved lags [0] only at every k. 4/15 solves converge (the 3 L = 0 and k = 550 L = 5); 11/12 lagged solves are flagged "(H1) not shown". The one converged lagged solve, k = 550 L = 5, has r = 0.374 (q05 0.212, q95 0.498, half-width 0.143 > 0.10, so not resolved; ê 0.045, e 0.080). Final-iterate r of the unconverged solves is 0.62–0.98 (not readable). The rule is not readable at 500 and 550, so the fallback L = 10 is printed | missed | every modal outcome missed: no lagged r resolved, (H1) failed in 11/12 lagged solves (the "≥ 1 flagged" side, given 30%, occurred), convergence 4/15 < 8. Cause per R-H2b: the lagged RHS lies 9–60% outside range(G_{k−L}) after the E9 symmetry projection, so CG cannot compute −G_{k−L}⁺ḡ (cause 1, solver/stand-in; residual source (a) incomplete projection vs (b) other null directions not yet separated). Not a theory gap
SCORED: p7r5_item2_theory | E11 + O3/O4 (exact): 0 ≤ ê ≤ 1, and ê ≤ e at every scored iterate | ê ∈ [−2.5e-11, 0.9983] (the L = 0 values are 0 to rounding); ê ≤ e at all 30 (k, L, iterate) records (e.g. k = 550 L = 5: 0.045 ≤ 0.080; k = 500 L = 10 final: 0.996 ≤ 3648) | held | the identities hold for whatever u is computed. At the unconverged iterates they hold for those iterates, not for u_L
SCORED: p7r5_item2_cost | 2.26e14 flops expected, 4.85e14 at the iteration cap; ≈ 21 min, ≤ 45 min at the cap (L34) | flops_total 2.642e14; wall 2832 s = 47.2 min (11 of 15 solves at the 2000 cap) | missed | flops held (inside [2.26e14, 4.85e14]); wall 2.2 min over the cap-case bound (the per-iteration time was 0.10–0.11 s against 0.08 s assumed); inside the 60-min timeout

Lag-rule consequence (contract L10, L14). The fallback "L = 10 stands" follows formally from L14 ("Where the rule cannot be read at a k, L = 10 stands there (rev 3's result, preliminary, conservative)"). It is not supported by this run:
- (a) it is rev 3's reading of e(L), which rev 5 replaced because e(L) is read at a scale the step never reaches (L10);
- (b) the only converged lagged point, k = 550 L = 5, has r = 0.374 (q05 0.212), above 0.2 at L = 5 itself. It is unresolved (half-width 0.143) and one point, one seed (preliminary), but it points against "conservative" at L = 10;
- (c) the solver cannot compute u_L at L ≥ 5–10, so rev 5.1's rule is not answerable as built.
So the decision is open: L = 10 may be used only labelled "fallback, not supported by rev 5.1; rule unreadable ((H1) fails for the lagged RHS); r(5) at k = 550 = 0.37 ± 0.14 (preliminary)". Using it in an adopted design is a final statement on an underived value (CHARTER §5.4) and is not allowed until settled.

R-H7: STOP for further runs of P7's item-2 solver path (no rerun of p7r5_item2 as built). Two things have to be explained and fixed first:
- the (H1) failure: separate (a) incomplete projection from (b) genuine null directions, then use a solver that computes −G_{k−L}⁺(Pḡ), the minimum-norm least-squares solution, or report the non-range fraction as the lag's error;
- the rho_of overflow (normalise before the root test).
The scored values at L = 0 (u_0, dec_F) are converged and may be cited, labelled 1 seed, preliminary. Other P7 items and other tasks are not stopped by this.
Routing: why-task request filed, active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md (covers p7r5_item2 and p7r5_item2_cost; p7r5_item2_theory held).
MISS-ROUTED: p7r5_item2_cost | no task: wall-time overrun of 2.2 min (5%) inside the timeout, from a 0.10 s/iteration measured against 0.08 s assumed; it changes no next step beyond using the measured 0.10–0.11 s/iteration in the next cost line
- Correction to the routing line above (same fork, 16:08): the why-task request covers p7r5_item2 only; p7r5_item2_cost is routed by its MISS-ROUTED line; p7r5_item2_theory held.

## Miss triage (owner PS12 rule) — theory_admin:tm5 (fork), 2026-11-30
Per-step causes first. Four missed labels here had no routing line.
- p7_item2 (L245, rev 3): the theory parts held; the missed fact-based parts trace to the solver (CG iterate a stand-in for −G_k⁺ḡ, R-H2b cause 1) and to the lagged solves, the same question p7r5_item2 then asked. Superseded by p7r5_item2 and the P7i2 why-task.
- p7r5_item2 (L704): cause per R-H2b at L704 and the why-task request active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md (L718, L720) — the request became P7i2. P7i2 answered the convergence why at class level (lagged operators have a near-null spectral tail, q 0.06–0.13; P7i2_theory.md, p7i2_solve_k500 scoring); the lag decision itself (ê(L) side) stays open and is tested by P7i2 rev 1.7's k=400 run.
- Group C (item-3 imprint model): p7_item3_shape (L193), p7_item3_dec1_150 (L196). The imprint model was unaudited and fact-based; the measured seen-vs-fresh curve is recorded as a scope note in theory/ESTIMATORS.md E5 (size stays [open] as a statement). No current task reads the imprint model's numbers.
MISS-ROUTED: p7_item2 | no task: superseded by p7r5_item2 and the P7i2 why-task (same lagged-solve question; see p7r5_item2's routing)
WHY-OPEN: p7r5_item2 | P7i2 rev 1.7 (active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md; from request active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md) | convergence why answered at class level (near-null lagged tail); the lag valuation ê(L) at a second state is still open and feeds DERIV's refresh L
TEST: p7r5_item2 | P7i2 rev 1.7 at k=400, τ ∈ {1e-6, 3e-7}, legs admitted only if ê(0,τ) ≤ 0.05; ê(L) reported with its readout interval
MISS-ROUTED: p7_item3_shape | no task: the imprint model (unaudited, fact-based) overstated the loss of seen batches; the measurement is recorded in theory/ESTIMATORS.md E5's scope note; no current decision reads the model; reopen if a design relies on seen-batch reuse — Group C above
MISS-ROUTED: p7_item3_dec1_150 | no task: slightly above a fact-based band (9.2 vs 2–8; SOAP's m carries less at θ_150 than assumed), recorded at L196; no decision reads it — Group C above

## Routing fix (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-11-30
L728–L729 used the two-line form. R-H2b stands as at L704 (solver stand-in and lagged solves; convergence why answered at class level by P7i2). One-line form, TEST = the P7i2 rev 1.7 contract that reads ê(L) at a second state:
WHY-OPEN: p7r5_item2 | estimator: lagged operator solves have a near-null spectral tail (q 0.06–0.13), so ê(L) at a second state is still open | TEST: bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md

## P7 closing contract (decided from saved output, no run) — theory dispatcher fork, job 20261214-055229_P7_audit_10ac, HEAD dbbe9abb, 2026-12-14
Contract: active/inbox/2026-12-14_P7.md, md5 8da77736c8b4d5f7f617f996b20be970 (checked). Login node, reads only; no run.
DECISION: whether P7 gets a run of its own, and whether "L = 10" stays a design input.
QUOTE: bs_optimizer/active/inbox/2026-12-14_P7.md | P7 closes DONE from saved output. L = 10 is withdrawn as a design input

Read: the contract; THEORY §2.8b, §5.11, §5.11b, §5.14(e), §9, Proposition 4.7a; DF5, DF27, DF40, DF41, DF43, DF72, F20; knowledge/SUMMARY.md corner-c line; CHARTER L376; this note's p7r5_item2 scoring, STOP and WHY-OPEN lines; bench/a1s1b_red.py rho_of.
Checked: the md5s of the three results.json files match L53. The point 3 counts recomputed from §5.11b: 4E/(10F) = 0.171, 6E/(10F) + R/F = 0.497, and the momentum-skip case 4.03 - 3.48 = 0.55. The share rule follows from Proposition 5.11: with dc = -s, the older operator pays iff its loss < decrease x s / step total. The THEORY line numbers cited resolve in the text before §2.8b was merged (b8c110a1); they are 12 lines lower now.

- R-H0p PASS. No statement about R, the best step, training or end loss. Every lagged or reused operator is called a stand-in; no optimizer is a bar; withdrawing L = 10 sets no new value.
- R-H0a PASS (partly answered). The theory gives the marginal test (Prop. 5.11) and the counts (§5.11b); the decrease a reused operator loses is open (§9 O3-a). Nothing is measured here.
- R-H00 PASS. Decision, precision (yes/no; flop share to two digits) and effort are named. L = 10 has no use for the full Gauss-Newton solve: a G product at theta_{k-L} costs what one at theta_k costs.
- R-H1 PASS. Points 2 and 3 are [count] and [exact for the per-step ratio] on bench shapes, labelled. R-H1b N/A (no code). R-H2, R-H2a N/A (no new estimator).
- R-H2b PASS. The two items the p7r5_item2 STOP asked to have fixed are answered: the (H1) failure went to P7i2 (class-level cause; e-hat(L) carried by P7i2.m1 and P7i2.u2), and the rho_of overflow is fixed in bench/a1s1b_red.py (ssq_safe).
- R-H3, R-H6 PASS. No new truncation or constant. R-H7 PASS. R-H8 N/A (no run, no prediction owed). R-H11 PASS (1 seed, preliminary, stated). R-H14 PASS (HELD -> PROPOSED on P7i2 DONE; new facts DF72).

Findings, none blocking:
1. L7 "L = 10 ... was never measured": not accurate as worded. It was rev 3's reading of e(L) < 0.2 from unconverged CG at theta_500 and theta_550, with L = 0 chosen at theta_150 and theta_400 (DF40). Say that, and that it was never read on a converged solve.
2. L23: the operator part 0.0028 rests on corner c, which is not a G+ solve (residual 0.77 at theta_500), and F20 says the operator part is not established; at the actual first moment c - a is negative. Add "operator part not established (F20)". The CE redo is carried by knowledge/SUMMARY.md (COVERED: P5 / q1.r1); P7's decision does not read it.
3. L21: per flop K = 1 against K = 2 is not resolved at theta_500 (THEORY §5.14(e)).
4. Point 2 "saves no matrix product": exact per G product. An operator held over several steps would give a warm start's starting residual from the stored one (one G product per step) and allows Krylov reuse (point 4's case). One product against about 2300 iterations does not change the decision.
5. L46 trigger: the published basis refresh interval 10 is SOAP's, not a derived value; a design that keeps it still reuses an operator built at earlier steps, so the trigger's second clause applies to it.

VERDICT: PASS (no must).
