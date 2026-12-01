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

## RUN lines (active_admin:am4 fork, 2026-11-30, after install of code_r16; BENCH_TREE 1d8de9de)
RULES_AT: 7d8eaea HEAD: 63f4130 FRAME_DIFF: read
Install check: installed bench/p7i2.py dc0437bf, p7i2_cg.py 5fc66628, p7i2_logtable.py 517b10b2, p7i2_unit.py dff71cd0, run_p7i2.sh ea30cedc (755), wrap_common.sh 7cf5f346 (755) = $SCRATCH/hn_logs/held/P7i2/code_r16/MD5SUMS, file for file; cam CODE PASS on this tree (P7i2_code.md L123, runs=8cf8149f).
RUN: p7i2_solve_k500 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSMOKE=$SCRATCH/hn_logs/bso_P7i2/smoke_cpu ./run_p7i2.sh solve $SCRATCH/hn_logs/bso_P7i2/solve_k500
runs md5 (installed gate_check runs_md5 over the RUN line above, no PLAN lines): 8cf8149f85bdc05d3c5e1093e7e92e44 = cam's CODE SIGN.
RUN NOTE (carry items that bear on running; prose, not plan lines):
- Plan: one gated label. Before it, on the login CPU (not a RUN line; its CUDA_VISIBLE_DEVICES= word fails the gated command shape): p7i2_smoke_cpu = `W7SMOKE=1 ./run_p7i2.sh` end to end, which writes the YSMOKE provenance the gated run checks (p7i2.py dc0437bf); then check_repro in the lane. No column-0 PLAN/PASSMARK lines are written: a single label needs no plan, and plan lines would change runs= from the value cam signed.
- Pass: P7I2 DONE complete=True, NONFINITE 0, PROVENANCE UNCHANGED, exit 0. Stop: exit 3 (refusal, retryable, no residue via wrap_common), 5 (provenance changed), 6 (GPU busy, retryable), any INVESTIGATE.
- tm5 W13 (rule implemented; contract Method 3 L35 wording "f_δ rises as τ shrinks" is superseded): q = f_δ(τ_lo)/f_δ(τ_hi); class (b) if q ≥ 0.8; near-null if 3·τ_lo/τ_hi ≤ q < 0.8 (κ = 3 disclosed, CLS_KAPPA); range-dominated below.
- tm5 W-T4: at the gated τ pair (1e-6, 1e-4), κρ_τ = 0.03 is the near-null/range-dominated boundary.
- Code-side (C-T2): f_δ at 20/50 rounds is read only if the printed NULLSHIFT bound ≤ 0.1·f_δ (NS_READ disclosed, not derived); NULL_TOL is logged only.
- Lane: login-GPU class (≤ 1 h; ~50 min expected per the contract L11), coordinator-scheduled. Labels: 1 seed, CE, k = 500, preliminary; every step capped at the root-test estimate is "cap-set", never "inside R".
QUOTE: bs_optimizer/active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md | the work is one read-only script plus one login-GPU lane of about 50 min expected
Carry: closed (cm on 0bdad002 = rev 1, CONTRACT L3, am3 active SIGN L51 on 0bdad002, committed before am3's retirement) carries via CARRIED L78 + the am4 SIGNs below. Knowledge (km3 ROW PASS on 576d895d = rev 1.1) does NOT carry under the installed gate: rev 1.1 is not CONTRACT-named and no active SIGN binds 576d895d; am4 cannot honestly sign the active row of superseded rev 1.1. Fix: km3 re-signs R-H0b and ROW on 76185804 (CARRIED L78 records no change in knowledge's area since 576d895d).
R-H00 RUN-CALL: PASS. Installed code is the audited code; the RUN line is cam's, byte for byte; runs= binds it; R-H0p on the run note: no estimator taken for a theory object, cap-set labelled, W13/W-T4 stated as the rule run.
R-H00: PASS
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=76185804e19107e0f14aac2bcd3a6da7 runs=8cf8149f85bdc05d3c5e1093e7e92e44 items=R-H00
ROW: PASS
SIGN gate=P7i2 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7i2 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H00
DECISION: what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator.

## P7i2 rev 1.5 (proposer: active_admin:am4-proposer fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 5112279 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_2018_active-admin_P7i2-lag-convergence-why-rev1.5.md md5 1b276ac94b72b0848569c2635efb4a59
AUTHOR: active_admin:am4-proposer (fork)
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), read at one new state under a rule fixed before its data.
Proposer checks: R-H0p — the decision object is E11's ê(L) of a labelled stand-in u_L(δ) (CHARTER L393), δ and tol truncation parameters; no theory object treated as a design option; k = 500 not re-read (post hoc); 0.2 disclosed, decision conditional on it. Needed?: R-H0b searched RUNS, P7/P7i2 notes, bso_P7r5_item2, bso_P7i2: no damped ê at k = 400. Not signed (proposer).

## P7i2 rev 1.5 — active row (active_admin:am4 fork, 2026-11-30; not the proposer fork)
RULES_AT: 7d8eaea HEAD: 454bd3e FRAME_DIFF: read (CHARTER/SWARM_SETUP 2026-11-30 additions: one GPU node; one theory admin; self-dependent estimates flagged then judged; restart ~400k; none changes this audit)
Contract checked: bs_optimizer/active/inbox/2026-11-30_2018_active-admin_P7i2-lag-convergence-why-rev1.5.md md5 1b276ac94b72b0848569c2635efb4a59 (rev 1.4 76185804 for the diff).
CHANGES check: items 1–5 STRUCTURAL and 6–7 WORDING are correctly classified against the 1.4→1.5 diff (rule, state, τ pair, cost/plan, Decision outcomes are structural; W13 moved into Method 4 is the rule already implemented in code_r16 and ruled by tm5, so wording). No unlisted structural change found.
- R-H0p: PASS. "Choosing the rule after seeing k = 500's result and then applying it there would be post hoc." (L19) — k = 500 cited as descriptive only; u_L a labelled stand-in (L53, CHARTER L393); δ, tol, caps stated as truncation parameters; cap-set and timeout legs read unresolved (L18, L59); no reference treated as a bar; per-step cause (target: τ = 1e-4 measured the damping) leads (L3).
- Decision value (R-H00): PASS on decision value and precision ("ê(L) to ±0.05 absolute", L12); effort label see W-K2.
- R-H6: FAIL (STRUCTURAL, F-K1). R-H6(c): the decision depends on an underived constant. L12: "0.2 is P7 rev 5.1's interim threshold, disclosed, not derived; the decision is conditional on it." and L9: "DERIV may carry a labelled interim: "lag L admissible where ê(L) < 0.2 at k = 400"". Rev 1.4 used the side of 0.2 only as precision; rev 1.5 (CHANGES 5) makes DERIV's admissibility read off 0.2. Same class as D4 F-E1 and D6 rev 4.7's 25% (both blocked). Fix (either): (a) DERIV reads ê(L) itself with its ±0.05 interval and values the lag by E11 (tm5's P7i2 ruling: "DERIV can value lags by E11 now"), the side of 0.2 kept as a printed label that decides nothing; or (b) derive the 0.2 threshold (e.g. from DERIV's per-flop valuation of a refresh) and cite it. The admission threshold 0.05 PASSES: it is the stated precision (L12), so admission = "baseline error within the decision's precision" (derived from the precision, not a free constant). κ = 3 PASSES (class decides nothing, L31).
- R-H0a–c / Needed?: PASS. "No damped u_L(τ) or ê(L, τ) exists at k = 400." (L23); k = 400 chosen over k = 300 with reason (item 2 defines ḡ and the replay there); R-H0c cites rev 1.4 without repeating it.
- R-H5: PASS (Lookups L52–56; "cited, not repeated, not re-read").
- R-H8: PASS (predictions left to the theory admin's note, L34; cost in wall and flops, L37–40).
- R-H10: PASS. Two labels (L45); per-label wall bounded by the code's 60-min lane deadline (code_r16 p7i2.py L25, L100, L275–281: "timeout, unresolved (60-min lane limit)"), so each label ≤ ~1 h; GPU on the one GPU node, CPU smoke on login05 (L41, L44); wrapper sources wrap_common (L41). W-K1 below.
- R-H13: PASS (check_repro in the pre-run, L44).
- R-H14: PASS (new state, new rule, new τ pair; L56).
- R-S3: PASS.
WORDING (non-blocking): W-K1 L40 says t6 is "cap-bounded … ≈ 94 min"; say the code's 60-min deadline bounds each label and that legs past it read unresolved, so the cap-bound is not the label's wall. W-K2 L13 "Effort: small" with ≈ 80 GPU-min expected: call it medium, or say "small in code, ≈ 80 GPU-min". W-K3 L38–39: state that t3's L order (0, 10, 5) puts L = 5 last, so a timeout drops the L that counts on its tol stop alone (W11).
QUOTE: bs_optimizer/active/inbox/2026-11-30_2018_active-admin_P7i2-lag-convergence-why-rev1.5.md | Choosing the rule after seeing k = 500's result and then applying it there would be post hoc.
R-H00: PASS
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=P7i2 role=active rule=ROW verdict=BLOCK by=active_admin:am4 contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CARRIED: none (structural revision; every role re-checks its area).
CONSOLIDATED: PENDING (active BLOCK F-K1 R-H6(c); theory tm5, knowledge km3, closed cm on 1b276ac9)

## rev 1.6 binding (active_admin:am4-proposer fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: a512df4 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_2026_active-admin_P7i2-lag-convergence-why-rev1.6.md md5 1d406bffaf0277cbcfacda92f5910b1e
AUTHOR: active_admin:am4-proposer (fork)
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L) and its interval, read at one new state under a rule fixed before its data.
Proposer checks: R-H0p on the reading rule (no fixed threshold decides; 0.2 a label; admission at the stated precision can only withhold) — PASS by the proposer; Needed? block unchanged from rev 1.5 except the RUNS citation (K-W19). Re-check: active (separate am4 fork) and theory (tm5) on CHANGE 1; knowledge and closed carry (CHANGE 1 touches only the decision's use; no new number, state, repeat, closure or hold).

## Active row on rev 1.6 (active_admin:am4 fork, 2026-11-30; did not write this revision)
RULES_AT: 7d8eaea HEAD: 6e341c3 FRAME_DIFF: read (CHARTER/SWARM_SETUP 2026-11-30 additions: one GPU node; one theory admin; self-dependent estimates flagged then judged; restart ~400k; none changes this audit)
CHANGES check (1.5→1.6 diff, line by line): CHANGE 1 is the only STRUCTURAL item (Decision outcomes, DECISION line "and its interval", reading rule L17–19, code note L51) and touches only the decision's use of the reading (active, theory). CHANGES 2–5 are WORDING and match the diff: W14 (Method 4 raw q), W15 (L12), tm5 independence flag (L17), W-a (MISS-ROUTED reason and trigger, L10), W-b/K-W19 (L24), W-c (replay target L_D = 2.6399560149 restated from item2.log L318, already cited by km3's K-W18), K-W17/K-W18 (L4, L55), W-K1/W-K2/W-K3 (L14, L38–42). Unlisted but WORDING: d's bias "≈ 0.01" → "≈ 0.01–0.016" (L31, number restated from tm5's W15 note); "Stuck loop: no" reason trimmed (L57). No new state, run, number, repeat, closure or hold: closed's and knowledge's areas are untouched.
- R-H6(c): F-K1 resolved. 0.2 is printed only ("nothing reads it", L11); no admission rule reads it. Remaining constants: 0.05 (admission and resolution) is the stated precision (L13), the precision clause of R-H00, not a decision threshold picking a branch of the design; τ pair, caps, tol, κ = 3 are disclosed and no decision reads q. PASS.
- R-H0p: FAIL. L18 "Its interval is the larger of ±0.05 and the spread to every other admitted, resolved leg at that L." and L9 "DERIV may carry them as a labelled interim input: "ê(L) ± interval at k = 400 …", valued by E11". The quantity passed to DERIV as an interval is the precision floor or the spread between damped legs at two τ values, i.e. a self-consistency spread across damping levels; it is not an error bound on ê(L) (the undamped lag loss). It omits d's known one-sided bias (≈ 0.01–0.016 low, L31) and any common damping bias shared by both τ legs. Rubric R-H0p: "treats a self-consistency spread as an error bound" → FAIL. Fix (text, STRUCTURAL because it changes what DERIV receives): name it "τ-spread (self-consistency, not an error bound)"; state the reading DERIV gets as ê(L) at τ = 1e-6, preliminary, with d's bias and the τ-spread listed separately; keep "resolved" = admitted, unclipped, τ-spread ≤ 0.05 as a resolution rule only.
- Decision value (R-H00) PASS. DERIV's refresh L is the decision; each outcome (both, one, neither resolved) changes what DERIV carries (L9–L10); the MISS-ROUTED end has reason and revive trigger; effort ≈ 80 GPU-min in two labels is in proportion to the main-line input it supplies.
- R-H0a–c / Needed?: PASS (unchanged from 1.5; R-H0b NOT_MEASURED at k = 400 re-cited with log md5s, L24). R-H5 PASS (k = 500 not re-read, L20). R-H8 PASS (predictions left to tm5's note). R-H10 PASS (each label bounded at 60 min by the lane timeout, L41; GPU node; wrap_common). R-H13 N/A (no run yet). R-H14 PASS (new state and rule; not a loop). R-S3 PASS.
CARRIED: 1d406bffaf0277cbcfacda92f5910b1e roles=closed,knowledge | CHANGE 1 changes only how the reading is used by DERIV (active, theory); no new state, number, repeat, closure or hold; W-c's L_D restates item2.log L318 (km3 K-W18)
QUOTE: bs_optimizer/active/inbox/2026-11-30_2026_active-admin_P7i2-lag-convergence-why-rev1.6.md | Its interval is the larger of ±0.05 and the spread to every other admitted, resolved leg at that L.
R-H00: PASS
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=1d406bffaf0277cbcfacda92f5910b1e items=R-H00
ROW: BLOCK
SIGN gate=P7i2 role=active rule=ROW verdict=BLOCK by=active_admin:am4 contract_md5=1d406bffaf0277cbcfacda92f5910b1e items=R-H0p,R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (active BLOCK R-H0p F-L1: τ-spread passed to DERIV as an interval; theory tm5 delta on 1d406bff)

## P7i2 rev 1.7 — proposer binding (am4-proposer fork)
RULES_AT: 7d8eaea HEAD: 2c733c8 FRAME_DIFF: read (CHARTER appendix 2026-11-30 items; none changes this contract's method)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md md5 76289b271db12ec39c431925b316feda
AUTHOR: active_admin:am4-proposer (fork)
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.
Proposer checks: R-H0p on rev 1.7 — the τ-spread is labelled "not an error bound" everywhere DERIV reads it; d's bias listed separately; no self-consistency spread used as a bound; 0.2 a label only; the readout labelled numerical, not a sampling interval. Needed? block unchanged from rev 1.6 (k = 400 not measured). CHANGES: 1 STRUCTURAL (F-L1, active area; theory's W16 is the same fix), 2–4 WORDING.

## Active row on rev 1.7 (am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: fccbf7e FRAME_DIFF: read (CHARTER appendix 2026-11-30: one GPU node; one theory admin; self-dependent estimates flagged then judged; restart ~400k; none changes this contract's method)
Diff 1.6 -> 1.7 (1d406bff -> 76289b27) checked line by line against CHANGES: Why question, DECISION, Decision outcome 1, new "What DERIV receives" block, Precision line, reading rule, Method 3, code-change line, CHANGES. Every hunk is the F-L1/W16 relabelling ("interval" -> "τ-spread (not an error bound)", d's bias stated separately) or W17's citation. CHANGE 1 is the only STRUCTURAL item; 2-4 are WORDING, correctly classified. How DERIV uses ê(L) is unchanged: still valued by E11 (L8), outcomes and resolution rule (admitted, unclipped, τ-spread ≤ 0.05) unchanged in substance, 0.2 a label only (L12).
R-H0p: PASS. F-L1 resolved. Quote L13: "labelled "τ-spread (not an error bound)""; L13: "(iii) d's bias, listed separately: ê is biased low by ≈ 0.01–0.016"; L13: "Nothing here is a confidence interval". No spread is used as an error bound; the 0.05 resolution gate is a readout-quality condition labelled as a stated precision (L14 "a stated precision, not an error bound"), not a claim about ê's error. No estimator taken for a theory quantity; 1 seed, 1 state, preliminary labels present.
R-H00: PASS. DERIV's refresh L ([open], rev 1.10); each outcome names what DERIV carries (L8-L11); tm5: ±0.05 moves the order-1 decrease ≤ 5%, inside DERIV's 15%. Effort medium (≈80 GPU-min, two labels).
R-H6: PASS. 0.05 is the stated precision tied to DERIV's 15% (tm5 round 7); 0.2 printed only (L12); κ=3 class rule not read (raw q, W14); no decision-bearing underived constant.
R-H0a-c / Needed?: PASS (unchanged from rev 1.6 except wording). R-H5: PASS (k=400 new; k=500 not re-read). R-H8: PASS (theory prediction in P7i2_theory.md round 7). R-H10: PASS (labels ≈40 min each, 60-min timeout rule; GPU node; wrap_common). R-H13: N/A until run. R-H14: PASS (each revision changed on a new finding; not a loop). R-S3: PASS.
Carry: the only structural change applies exactly tm5's own W16 (readout label: d's bias ≤ 0.016, tolerance 0.01, τ-leg spread, no seed/state spread) together with my F-L1; it adds nothing beyond W16's content, so theory's PASS on 1d406bff carries. Closed and knowledge: no new number, state, repeat, closure or hold.
CARRIED: 76289b271db12ec39c431925b316feda roles=theory,closed,knowledge | F-L1 = tm5's W16 readout label applied (τ-spread not an error bound; d's bias separate); W17 citation; DERIV's use of ê(L) unchanged; no new number, state, repeat, closure or hold
QUOTE: bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md | Nothing here is a confidence interval; DERIV's use of ê(L) is otherwise unchanged.
R-H00: PASS
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=76289b271db12ec39c431925b316feda items=R-H00,R-H0p
ROW: PASS
SIGN gate=P7i2 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=76289b271db12ec39c431925b316feda items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P7i2 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=76289b271db12ec39c431925b316feda items=R-H00
CARRY-TO-RUN-NOTE: tm5 W14 (raw q, "class not interpretable at this τ pair"), W15 ([0.184, 0.2) label), W16/W17 (applied); km3 K-W17..K-W19; cm W-a..W-c (applied in 1.6); active W-K1..W-K3 (applied in 1.6). Next: code_r17 (gated worker), cam audit, tm5 R-H1b, RUN lines.

RE-SIGN (gate v6 rev7 carried= form; active_admin:am4, 2026-11-30, prepared at repo HEAD 1dc72c0): same verdicts and items as the last am4 SIGNs on this note's current contract, re-written by rev7 node/sign.py with carried= matching the note's last CARRIED line; no audit content changed.
SIGN gate=P7i2 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=76289b271db12ec39c431925b316feda carried=theory,closed,knowledge items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=P7i2 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=76289b271db12ec39c431925b316feda carried=theory,closed,knowledge items=R-H00

## RUN lines, rev 1.7 (active_admin:am4, fork of the active expert, 2026-12-01; GATE: P7i2; after install 6699a9e of code_r17)
RULES_AT: 66e622a HEAD: 129d33c FRAME_DIFF: read (def7b26 CHARTER: the GPU node need not be empty, but a run is not put where other jobs would slow it; PS11 "b"; administrators commit their own notes; D1 diagnostic yes; none changes this contract's method)
Install check: bench/p7i2.py ac5c5f836b2ae075dc02d095fe2aea3b, bench/run_p7i2.sh 1cdfdcd487b53b4e8209fd9e6cb41c3f (755), p7i2_cg.py 5fc66628, p7i2_logtable.py 517b10b2, p7i2_unit.py dff71cd0, wrap_common.sh 7cf5f346 = code_r17 MD5SUMS (cam, P7i2_code.md re-sign check at tree 1470fd31). Contract rev 1.7 76289b271db12ec39c431925b316feda: all four rows in (active R-H00/ROW/CONSOLIDATED on 76289b27; theory, closed, knowledge carried by CARRIED 76289b27 roles=theory,closed,knowledge and the rev7 carried= re-signs).
Supersedes: the rev 1.4 RUN line p7i2_solve_k500 above (ran 2026-11-30, exit 0, scored in P7i2_theory.md) is not to be run again; the installed r17 wrapper rejects its `solve` mode (exit 2). Gate notes are append-only, so the line stays and enters runs=. The two lines below are the contract's RUN PLAN (rev 1.7 L45-L49) with the commands r17 accepts (run_p7i2.sh L8-L10, L21-L24).
RUN: p7i2_solve_k400_t6 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSMOKE=$SCRATCH/hn_logs/held/P7i2/smoke_r17b/o6 ./run_p7i2.sh t6 $SCRATCH/hn_logs/bso_P7i2/solve_k400_t6
RUN: p7i2_solve_k400_t3 | YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSMOKE=$SCRATCH/hn_logs/held/P7i2/smoke_r17b/o3 ./run_p7i2.sh t3 $SCRATCH/hn_logs/bso_P7i2/solve_k400_t3 $SCRATCH/hn_logs/bso_P7i2/solve_k400_t6
PLAN: p7i2_solve_k400_t6 > p7i2_solve_k400_t3
PASSMARK: p7i2_solve_k400_t6 | P7I2 OK (t6)
PASSMARK: p7i2_solve_k400_t3 | P7I2 OK (t3)
RUN NOTE (prose, not plan lines):
- Order and dependency: t3 runs only after t6 ended exit 0 with its PASSMARK (PLAN; and run_p7i2.sh L52-L56 refuses t3 unless OUT6's provenance ends "P7I2 OK (t6)", names contract 76289b27 and out/results.json exists; p7i2.py loads t6's d only at its recorded md5). Stop markers (contract L48): INVESTIGATE, NONFINITE, REPLAY MISMATCH, exit 6 (GPU busy, retry the same line), exit 8 (non-finite; never rewritten).
- YSMOKE: held/P7i2/smoke_r17b/o6 ends "P7I2 SMOKE OK (t6)", o3 ends "P7I2 SMOKE OK (t3)"; both provenance files list p7i2.py ac5c5f83, run_p7i2.sh 1cdfdcd4, p7i2_cg 5fc66628, p7i2_logtable 517b10b2, p7i2_unit dff71cd0, the installed md5s the wrapper checks (L59-L64). This is the code worker's r17 wrapper smoke (login05 CPU, shared clone at the same md5s; results.log: R1-R5 refusals exit 3 without residue, N1/N2 exit 0, F1 exit 8, READING TESTS OK). Owed before the node request (SWARM_SETUP §0c "Smokes on the login node"): its RUNS row (knowledge) and SCORED line as p7i2_smoke_cpu (theory).
- Node class, wall, memory (CHARTER GPU node rule; def7b26): both labels on the swarm's one GPU login node (never login05), lane via runq with GATE=P7i2, the lane's check_repro first. Expected wall ≈ 40 min each (contract L42; k = 500's τ=1e-6 legs 415-457 s, 2399 s total, P7i2_theory.md L350), hard-bounded by the 3600 s budget and the wrapper's 65-min timeout; ≈ 80 GPU-min in all; each label's expected wall is inside the ~1 h login-GPU class (owner, CHARTER L415), its hard bound (65 min) slightly above it, so the RUN NOTICE states both. GPU memory: not logged (cam's S4 open); the bench model and CG vectors are small (a few hundred MiB expected, well under 4 GiB). A shared busy GPU WOULD slow these runs: the CG solves are serial, compute-bound matvecs, and a slower GPU turns late legs (L = 5 in t3, L = 30 in t6) into "timeout, unresolved", which removes readings the decision needs. So per def7b26 the lane must be a GPU with no other compute job running, or one whose load does not slow a serial CG; the active administrator checks nvidia-smi before each launch.
- Carried wording (CARRY-TO-RUN-NOTE above): tm5 W14 (raw q, "class not interpretable at this τ pair"), W15 ([0.184, 0.2) label); cam shoulds S-R1..S-R4 not done (non-blocking).
- Still owed before the gate opens: cam's CODE re-sign at the installed tree on these RUN lines (no new code review, P7i2_code.md 129d33c); tm5's R-H1b trace of code_r17 (P7i2_theory.md L390).
QUOTE: bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md | PLAN: p7i2_solve_k400_t6 > p7i2_solve_k400_t3
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.
R-H00 RUN-CALL: PASS. The RUN lines are the contract's RUN PLAN (rev 1.7 L45-L49) with the commands the installed r17 wrapper accepts; labels and order as L42 and L47; t3 depends on t6 through the PLAN and the wrapper's own refusal; effort ≈ 80 GPU-min unchanged; runs= binds every RUN, PLAN and PASSMARK line of this note (the superseded k500 line included).
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=76289b271db12ec39c431925b316feda runs=a2e31183bb396afa393b402b3f592392 carried=theory,closed,knowledge items=R-H00
