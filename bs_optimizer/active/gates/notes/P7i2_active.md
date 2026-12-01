# P7i2 — active admin note (am3, signer fork; not the proposer)
RULES_AT: 1708912 HEAD: e8962f3 FRAME_DIFF: read (CHARTER appendix: one login node; Login-GPU runs as a class; D6 rev 4 / no drop; step-back only for loops; structural changes after a pass; derive, don't recombine; workers as forks)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md
DECISION: how DERIV S1/S3 (rev 1.6, L40, L107) values a lagged operator estimator
AUTHOR: active_admin:am3-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | So the non-convergence is (H1) failing for the lagged right-hand side, not (o)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | This task reads no residual trend; it measures the floor directly by LSQR.

R-H0p: PASS. Readings in BEST_STEP terms:
- u_L = −G_{k−L}⁺Pḡ is a stand-in (lagged operator, CHARTER L393). It is labelled one, never the theory's kernel (L22: the kernel at the end of the step binds the theory, not this design object).
- The (H1) diagnosis reads E9/E11 (x ∈ range(G)) and makes no claim about R or the best step. The run reads no step against R.
- No §8 claim: one-step, fixed states. No bar, no distributional form, no partial sum as a result.
- The overflow (o) is excluded by the code path, not by prediction (L37). That is the right reading of a code fact.
R-H00: PASS.
- Next decision (L7): whether DERIV values a lagged Ĝ⁺ (refresh L) with the O3/E11 operator term only, or with an additional non-range (information-type) loss growing with L. It also sets whether D5 can be revived.
- Live now: DERIV rev 1.7's S1 carries refresh L ("[model: cost amortised over L steps]", rev 1.7 L42), and its missing M-op row values operator estimators by cos²_G at a common ḡ (rev 1.7 L100). Whether the lag costs range is an input to both.
- Precision: a factor of 2 on f_L, and its side of 0.05 (the run's CG tolerance, a sourced constant). This is in proportion.
- Effort: small. Step 1 is a free log table; step 2 ≈ 35 min.
- Stop condition: stated (L10).
- am2's miss is not repeated: L49 "This task reads no residual trend; it measures the floor directly by LSQR."
R-H0a–c (proposer check) and Needed?: PASS.
- The block is present (L12–22).
- Spot-checked against `$SCRATCH/hn_logs/bso_P7r5_item2/item2.log`:
  - L30: "k=500 L=0 solve: 663 iterations … true residual 0.04998, (H1) ratios phi 0.0913". The contract says 628–663 iterations, ≈ 0.05, φ 0.086–0.091; it matches.
  - L139: "k=500 L=30 … 'no r at cap 32', 'u_L solve not converged (cap, true residual 1.84)'". It matches L16.
  - L186: "k=550 L=0 … phi 0.0903". It matches.
- R-H0c: P7 rev 5.1 item 2 measured r(L), not (H1). Correct.
R-H5: PASS.
- Not a repeat: P7 item 2 measured r(L); P4 is merged into P7; A1-T-rootlin is the root-test estimator (unrelated).
- DERIV's M-op is not contracted, and this task feeds it.
- Lookups present (L46–51).
R-H6: PASS, as an interim why-task. Theory: E9/E11 (H1); LSQR's minimum-norm residual as the non-range fraction.
- Disclosed, underived constants: the (a)/(b) reading thresholds "≥ 2×" (matches the factor-2 precision), "within a factor of 1.25", and the projection depths 6/20/50. They are not labelled as underived, and the result is not labelled conditional on them → WORDING W1.
R-H8: PASS.
- Predictions are numeric (L37–40).
- Cost: 4 L × (≤ 2000 it × 2 products × 0.11 s ≈ 7.3 min) + replays ≲ 35 min, ≈ 2e14 flops. Checked against P7_theory.md L719's 0.10–0.11 s/it as cited.
- Question the next design needs: DERIV S1/S3, D5.
R-H10: PASS.
- Step 1 is CPU, seconds.
- Step 2 is on the login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, after RHOFIX's install and the code audit (L44). One login node.
R-H13: PASS, via the lane wrapper ("the lane's check_repro, then runq", CHARTER Login-node GPUs). WORDING W2: say REPRO OK in the pre-run line.
R-H14: PASS. P7 is on_hold_inconclusive with revive trigger "if a design reuses a lagged operator (D5) or needs L" (STATUS). DERIV S1's refresh L is a design needing L, so the trigger is met. Also new: method (LSQR) and quantity (f_L). Not a stuck loop.
R-S3: PASS. One log script, then one lane.
Findings:
- W1 (WORDING): label the 1.25 factor and the 6/20/50 depths as disclosed design constants, and the (a)/(b)/mixed result "conditional on them".
- W2 (WORDING): REPRO OK in the pre-run line.
- W3 (WORDING): DERIV is now rev 1.7 (fab36b41). Re-cite its line numbers (refresh L at L42, M-op at L100).
- W4 (WORDING): name the data set ḡ(θ_k) is computed on, and label f_L as conditional on that fixed vector.
- FLAG for the theory row, not judged here: the LSQR stop rule ("‖Δres‖ < 1e-3 relative over 100 iterations", L28) stops on a slow plateau. LSQR's residual is non-increasing, so a stopped f_L is an upper bound. Near-null (small but non-zero) eigendirections converge slowly, and that is exactly the (a)/(b)/near-null ambiguity. Is the stop rule's error stated against the factor-2 precision and the 0.05 side (R-H2a)?
ROW: PASS
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=0bdad002ffce6e6481fbfd931f923994 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=P7i2 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory, closed, knowledge)

## Consolidation — active_admin:am3 (fork, consolidator; not the proposer), P7i2 rev 1.4, 2026-11-30
RULES_AT: 1708912 HEAD: 2596fd0 FRAME_DIFF: read (CHARTER appendix since 1708912 incl. "Rankings of published optimizers are not results", "Per-step causes first; path effects last", "Every open why gets a test at once", theory/knowledge admins propose tasks, closed admin moves work back; SWARM_SETUP WHY-OPEN lines. P7i2 is a per-step solver/operator why-task: obeys "per-step causes first"; no ranking read.)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md md5 76185804e19107e0f14aac2bcd3a6da7
DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.
(DECISION is tm5's round-5 line, verbatim; its substance is the contract's L7 "what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator".)

### Active row re-judged on rev 1.4 (decision, cost, cut rule changed since rev 1)
- R-H0p: PASS. Text checked: L8 "The valuation itself is answered by E11 … DERIV can value lags by E11 now"; L10 "0.2 is P7 rev 5.1's interim threshold, disclosed, not derived"; L35 "The side of 0.2 for ê(L) is decided on τ ∈ {1e-4, 1e-6} only". u_L(δ) is a labelled stand-in [truncation: δ, tol]; no theory object offered as a choice; no estimate questions a definition; no bar; 1 seed, preliminary, not a closure of D5 (L4).
- R-H00: PASS. Next decision live: DERIV rev 1.9 (signed 9dafd872) holds refresh L and lagged inputs [open] for P7i2 (L7 "If ê(L) is unresolved, DERIV keeps refresh L [open]"). Precision ±0.05 and side of 0.2 at L = 5, 10 (L10). Stop condition (L11). Effort small with reason (L11). Outcomes: resolved side → DERIV values the lag; unresolved → L stays [open]; both stated.
- R-H8: PASS. Predictions numeric (L38–40). Cost L44: expected ≈ 40 min, ≈ 2.2e14 flops; tm5 recount ≈ 31 min expected, decision-bearing legs ≤ ≈ 43 min with both lagged 1e-6 legs capped (P7i2_theory.md round 5). In proportion to a decision that sets DERIV's refresh-L valuation.
- R-H10: PASS. Login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, after RHOFIX's install and cam's code audit with tm5's R-H1b (L45). The 60-min cut (L44) keeps the lane within the class limit; decision legs run first; "Running past 1 h … needs the owner's yes, through the coordinator" (L44). One login node.
- R-H13: PASS ("Pre-run: REPRO OK (the lane's check_repro), then runq", L45).
- R-H14: PASS. P7 on_hold_inconclusive; revive trigger met by DERIV (L51); new method and quantity; not a stuck loop.
- R-S3: PASS. One log script, one lane.
- R-H5: PASS (Lookups L47–51; not a repeat of P7 item 2's r(L)).
- R-H6: PASS as an interim why-task; constants 2×, 1.25×, 6/20/50, 0.2 disclosed and the class conditional on them (L35, L10).
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=76185804e19107e0f14aac2bcd3a6da7 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P7i2 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

### Area judgment (CHARTER "Structural changes after a pass")
- Knowledge (km3 PASS on 576d895d, rev 1.1): the 1.1→1.4 structural changes are the solver (CG on G + δI), τ legs, tolerance/caps and the cut rule — theory and active areas. New numbers since 1.1 are km3's own W1 values applied verbatim (L24: 0.0446 at item2.log L216; 0.97 L73; 0.996 L107), tm5's toy counts labelled "Toy, not bench" (L32), and the 0.11 s/iteration from P7_theory.md L719 (already checked on the active row, rev 1). No new fact relied on; no estimate against a measured fact. Carries.
- Closed (cm PASS on 0bdad002, rev 1): P7 stays on_hold_inconclusive; P7i2 remains the why-task; Tried before, movement and revive trigger unchanged in substance (L50–51); cm's W1–W5 are wording. No repeat, closure or history change. Carries.
CARRIED: 76185804e19107e0f14aac2bcd3a6da7 roles=knowledge,closed | knowledge km3 PASS on 576d895d: rev 1.2–1.4 changes are solver/τ/caps/cut (theory, active); new numbers are km3's own W1 values verbatim and labelled toy counts; no new fact relied on | closed cm PASS on 0bdad002: no move, hold, closure or history change; P7 on hold, revive trigger unchanged; cm items wording only

### tm5 W12 classification
"if ê(0, τ) > 0.05 the side of 0.2 is unresolved at that τ" adds one indeterminacy condition to L35's reading. It can only turn a resolved τ-leg into unresolved; it can never flip a side or create a settled outcome, so it cannot produce a wrong decision (same form as E12 (d)'s indeterminate-first rule). It is a conservative guard on the reference's own error (d stopped at residual 0.05; toy ê(0) 0.015–0.018, inside ±0.05), not a change of the decision's question, quantity or threshold. Judged acceptable as a carry item applied at the RUN-line note, not STRUCTURAL. If the guard fires, both τ-legs at that L must be unresolved-checked as L35 already requires.

CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7i2 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H00
CARRY-TO-RUN-NOTE:
- tm5 W10: "5000, above the toy counts (1872–3406); the worst-case CG bound in the residual norm is ≈ 8.4e3 (energy norm ≈ 5.0e3), so a cap-set leg is possible and is read as unresolved" (L32, L59).
- tm5 W11: say L = 5 counts as resolved on its tol stop alone, or add L = 5 to the convergence-detector re-read (≈ 5 min).
- tm5 W12: d stopped at residual 0.05 biases ê low (toy −0.008 to −0.016; ê(0) 0.015–0.018), inside ±0.05; add "if ê(0, τ) > 0.05 the side of 0.2 is unresolved at that τ" (judged above).
- km3 W1: applied (L24); km3 W2: header RULES_AT/HEAD updated (L2) — confirm at RUN note.
- cm W3 / active W3: L7 cites "DERIV rev 1.8 … L43 … L64"; DERIV's signed revision is rev 1.9 (9dafd872) — re-cite revision and line numbers.
- cm W1, W2, W4, W5; active W1, W2, W4: applied in text (L9/L51, L4, L3, L19; L35, L45, L4) — no further action.
PRECONDITIONS (before any GPU leg): RHOFIX installed (with gate v6, coordinator); the new solver (CG on G_{k−L} + δI via Av(…,"G"), known-spectrum test, per-(L, τ) logging, cap-set flag) code-audited by cam with tm5's R-H1b trace; Step 1 (log table, CPU) may run first.
CODE-WORKER NOTE: stage the code in $SCRATCH/hn_logs/held/P7i2/code/ (log-table script; solver script importing a1late.py's operator, replay and lin_proj/nl_null; TRACE.md; RUN.md with RUN/PLAN lines in contract order L44 and the 60-min cut; login05 CPU smoke with cut sizes and a known-spectrum unit test), for cam's audit.
