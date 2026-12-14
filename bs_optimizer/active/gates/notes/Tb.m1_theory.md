# Tb.m1: theory audit (dispatcher fork of the theory expert, job 20261214-035854_Tb.m1_audit_b719, HEAD cbd53ff)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 c0f6ce8641418cf29fa869a04c3ed3ee (md5sum checked). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; nothing run.

DECISION: the contract's own, L8: "what the first component of a per-group rule (matrix group, vector group) in our design must change for that group: its operator, its information (memory and gain), both, or either."

QUOTE: bs_optimizer/theory/THEORY.md | The order-1 object is $-G^+P_{\rm range}m$: project onto ${\rm range}(G)$, or remove the known exact null directions, before any solve or $G^+$ form.
QUOTE: bs_optimizer/knowledge/facts/F20.md | CG relative residual after 250 iterations 3.41 (θ_150), 0.77 (θ_500) for c, vs 0.053, 0.072 for d; m has 8.1% / 2.5% of its norm in $G_D$'s exact null directions
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | v_x = −(CG, 250 iterations, on G_xx v = −ĝ_x): the block's exact operator, the step's information [stand-in: CG iterate].
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | K10 above, K01 below: **information** (memory and gain for that group; a better operator alone does not recover half).

## Checked and in order
- Muon as a linear operator: muon.py (md5 94073fa1, checked) L47–L48 give M = 0.05 g_B + 0.95 m′; five quintic steps on M/‖M‖ are Q X with Q a polynomial in XX^⊤, and p(y)/y > 0 (discriminant of 2.0315 t² − 4.775 t + 3.4445 is negative), so P̃ is symmetric PSD. The weight w matches the buffer recursion. The 1e-7 in the norm is not in the text (negligible unless ‖M‖ is near it).
- Proposition 5.3 record with the solve-error term closes algebraically; X is measured and E X = 0 is not used. P̃ is rightly called not predictable.
- Answerability (R-H0a): Proposition 5.3 and Theorem 2.5 give the split, not its sizes: a computation. R-H00: decision, precision, effort stated. R-H11: preliminary label. §2.8 is not needed for r_x (g_D is a mean gradient on D, converged rays in DF71).

## Must fix
1. v_x repeats F20's corner c. ĝ_x (m̂, M/w) is a sum of gradients at earlier weights, so it carries components in null(G_xx(θ_k)) along the θ-dependent symmetries (attention q/k, v/o, in both matrix factors; §2.8 L205). The contract solves CG on ĝ_x without projection and relies on qualifier (i), residual > 0.1. That does not protect: in F20 (SOAP's m, CE; also badly conditioned) the null share at θ_500 is 2.5%, at θ_150 8.1%, under 0.1, yet the CG residuals there were 0.77 and 3.41. A spoiled v_x lowers K01, which reads as "information" or "both": the failure is in the direction of a verdict, not only of "unreadable". Fix: before the solve, project ĝ_x onto the complement of the known exact null directions (squared error: without lin_proj's hb and head terms, §2.8 L207; DF66: six alternating rounds can be 1e-2 off, so a direct per-block projection or a printed convergence of the rounds), print the removed fraction per group, then G⁺ is read on P ĝ_x. Qualifier (i) stays.
2. The reading rule concludes about any operator from G⁺ only. K01 uses the block's full-information pseudo-inverse on noisy information. Under noise that is not the best operator: G⁺ amplifies error on small modes (Proposition 5.2), and the best linear rule is G⁺K with shrinkage (Theorem 5.9 L499–L502); Muon's own operator may beat G⁺ there. So K01 < 0.5 does not show "a better operator alone does not recover half", nor "both: neither change alone recovers half", and "information: ... the operator stays" (L73) and "both" (L74) would steer a design on that inference. Fix (wording): say "the block's G⁺ at the step's information does not recover half; a shrunk or other operator on that information is not tested", in L51–L54 and L72–L75.

## Non-blocking notes
1. v_x is an early-stopped solve; on a noisy right-hand side the stop is itself a shrinkage. The same solve can print K01 at iterates 64 and 125 beside 250 (line searches only); if the side of 0.5 changes, say so.
2. Qualifier (iii) has no aux counterpart: Adam's diagonal is built from a gradient history that includes the batch, so K10_a is that diagonal at the noisy history. Label it.
3. L59's basis "the exact-operator corner on m did not" cites F20's corner c, which F20 itself says is not converged and not to be cited as an operator effect before a projection. P3 may stand as a guess; correct the basis.

## Re-audit of the revised contract (dispatcher fork of the theory expert, job 20261214-040734_Tb.m1_audit_d2f8, HEAD 56bc440)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 f5efcc2fcdc291a213f52ce98cf5a8a6 (md5sum checked). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; nothing run.

DECISION: the contract's own, L8: "which single change the first component of a per-group rule (matrix group, vector group) in our design makes for that group: its information (memory and gain) under its own operator, or its operator, tested as the block Gauss–Newton solve on the step's own information; both; or either."

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | the block solve on the step's information does not. Other operators are not tested
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | Printed per group: the removed share ‖ĝ_x − Π_xĝ_x‖/‖ĝ_x‖ and the CG and true residuals at 64 and 250.
QUOTE: bs_optimizer/theory/THEORY.md | is minimised by $\tilde P^*=G^+K$
QUOTE: bs_optimizer/knowledge/facts/DF66.md | the installed 6-round E9 projection is up to 1.09e-2 from its limit

Must-fix items of the section above, checked against this md5:
1. Projection: done. L30 projects ĝ_x by the §2.8 range projection within the group, drops the two cross-entropy-only mean removals (right for squared error), prints the removed share, and gates 6 and 7 (L46–L47) check the projector on x_x and the sign of the solve. `d1_scale.make_project(th, scale_term=False, keep=x)` has that signature (read).
2. Wording: done. L8, L53–L56 and L75 confine every row to the two tested changes; "other operators are not tested" is printed with "information" and "both".

Also checked: L24–L26 (P̃ symmetric PSD, not predictable, X measured) is unchanged in substance from the version checked above; the Proposition 5.3 identity at L35 with its solve-error term closes by expanding Φ₁ about r_x; v_x's sign follows stepgap.cg (G d = −g), and gate 7 catches a flip; PREDICT lines precede the run; labels state 1 seed, MSE, preliminary, stand-ins. No R-H failure found.

Non-blocking notes (none changes which side of 0.5 a clean run reads):
1. The label `G+` at true residual ≤ 0.1 (L57) does not bound ‖v_x − G⁺ĝ‖ on an ill-conditioned block: small modes can be unsolved at that residual. Cite a row as a statement about the 250-iteration iterate, with its residual.
2. Π_x stays at 6 rounds. DF66 found 6 rounds short of the limit by up to 1.09e-2 (CE, SOAP's m; 3.7e-3 on Muon's blend), which the removed share does not show. The leftover is far below the 0.1 label threshold; printing ‖Π(Πĝ) − Πĝ‖/‖ĝ‖ beside the share would record it at no real cost.
3. "operator must change" (L57, qualifier (i)) rests on K10 alone: it says the exact gradient under the step's operator does not recover half, not that no other input to that operator could.
4. L61 still cites F20's corner c ("the exact-operator corner on m did not") as part of P1–P4's basis, although F20 says c is not a G⁺ solve and is not to be cited as an operator effect. The values are stated as guesses; the basis clause is best dropped.

SCORED: tbm1_smoke_cpu | contract RUN PLAN pass `SMOKE OK`; the four PREDICT lines all name tbm1_gpu, none this label | SMOKE OK, TBM1 WRAP SMOKE OK, rc=0, PROVENANCE UNCHANGED; gates 1, 3, 6, 7 OK and two ROW lines marked SMOKE at both states ($SCRATCH/hn_logs/node/tbm1_smoke_cpu.log L14-L60, L63-L64, L83-L84) | held | check | CPU code smoke at small sets, CG 20: its K, I, O, X values and ROW verdicts are not readings and P1-P5 are not scored from them. h(s)X 3.6e-15 (L13) and the identity at most 9e-17 (L30, L35, L55, L60) meet the contract's 1e-10 and 1e-8. Gates 2, 4, 5 printed outside their tolerances, not gated in a smoke (L16-L18, L22, L41-L43, L47); the cause was not checked, and all three are gated in tbm1_gpu.
SCORED: tbm1_gpu | the four PREDICT lines: K10_mu_500 in [0.1, 0.6], K10_a_500 in [0.1, 0.7], K01_mu_500 in [0.0, 0.5], K01_a_500 in [0.0, 0.5] | not measured: refused before any computation, exit=3, `ABORT: not launched by runq.sh on this node (lock owner: )` ($SCRATCH/hn_logs/node/tbm1_gpu.log L2, tbm1_gpu.done L1); no bso_Tbm1 output directory | not scorable | launch | No metric exists, so no prediction is held or missed. P1-P5 stay open for a launch through runq.sh with the RUN PLAN command unchanged.

## Audit of the launch revision (dispatcher fork of the theory expert, job 20261214-070413_Tb.m1_audit_1f26, HEAD 145c95ff)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 f4ba905c08e56598f72c38cc76924e19 (md5sum checked). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; nothing run.

DECISION: the contract's own, L8, unchanged: "which single change the first component of a per-group rule (matrix group, vector group) in our design makes for that group: its information (memory and gain) under its own operator, or its operator, tested as the block Gauss–Newton solve on the step's own information; both; or either."

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | launch check only (Method, Launch); the question, object, reading rule and prediction ranges are unchanged.
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | `run_tbm1.sh` does not call `wc_check_runq`; in its place it refuses a gated run unless `GATE` = `Tb.m1`

Checked: the diff against md5 f5efcc2f (commit dee4688d to 92a14daa) is the header sentence, the THEORY line numbers of Proposition 5.3 (L485-L491, correct at this HEAD), the Launch paragraph, and the run label tbm1_gpu to tbm1_gpu2 in the four PREDICT lines and the RUN PLAN. The four ranges are identical. $SCRATCH/hn_logs/bso_Tbm1 does not exist, so no metric was seen before the relabel. The theory items of the two sections above are untouched. The launch claim holds: wrap_common.sh wc_check_runq wants a fifth field equal to the shell's pid, run_task.py runq_lock writes four, and run_task.py itself holds the lane lock, runs check_repro and sets GATE and REPRO_LOG. No R-H failure.

Non-blocking notes (for the code role; none touches a reading):
1. The log's empty "lock owner:" has a second cause the Launch paragraph does not name: the wrapper reads $SCRATCH/hn_logs/bso_runlock (RUNQ_LOCK unset), run_task.py locks bso_runlock_lane0. The fix (dropping the check) covers both.
2. smoke_tbm1.sh's gated refusal tests run with GATE unset and expect other refusal messages; a GATE refusal placed before them would make the stored smoke script fail if rerun.
3. tb_m1.py's docstring (L2) still names md5 f5efcc2f; it is a comment, not a check.

## Score of tbm1_gpu2 (dispatcher fork of the theory expert, job 20261214-105048_Tb.m1_score_judgement_324f, HEAD 6c0615e9)
Log `$SCRATCH/hn_logs/node/tbm1_gpu2.log` (md5 beda7bff05a19d68ffbd72ebab44d5ff). State 500 only decides; MSE, seed 5, 1 run, preliminary. At 500 no line of d, r, u, v or w_mu is cap-set.

SCORED: tbm1_gpu2 | P1, P3 and the four PREDICT ranges: K10_mu_500 in [0.1, 0.6] (P1 below 0.5), K10_a_500 in [0.1, 0.7], K01_mu_500 and K01_a_500 in [0.0, 0.5] | K10_mu 0.1846 [0.1815, 0.1877] (L72, L78), K10_a 0.5639 (L85), K01_mu 0.2822 (L79), K01_a 0.0459 (L86) | held | exit 0, gates passed at both states, PROVENANCE UNCHANGED, TBM1 OK. P1 and P3 held. Rows at 500: mu not-separable G+ (L77), a information G+ (L84).
SCORED: tbm1_gpu2 | P2: K10_a_500 below 0.5 (60%); P4: both groups read "both" (50%); P5: at least one v_x at 500 has true residual above 0.1 (70%) | K10_a 0.5639 [0.5588, 0.5692] (L81); ROW mu not-separable, ROW a information (L77, L84); residuals 0.0746 and 0.0102 (L63, L64) | missed | P2, P5: guesses with no derivation, no statement or decision rests on them, the measured values are the readings the contract asked for; no task. P4: aux is the P2 miss; matrix reads qualifier (iii), Muon's rule on the D gradient keeps K10r 0.5252 [0.5198, 0.5306] (L74) against 0.1846 for the step's linear operator on the same gradient, so the contract's operator corner is not one quantity for an input-dependent rule (per-step cause: target); task. No theory statement is contradicted (Proposition 5.3 closes to 1.5e-17 and 7.2e-17 relative, L75, L83).
MISS-ROUTED: tbm1_gpu2 | Tb.m1.m1
