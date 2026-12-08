# Closed directions

Nothing here is rerun. Closing is rare and deliberate: an entry meets all five conditions of the charter's closure standard (§8), including the owner's explicit approval, and it states the narrow scope that is closed.

On 2026-11-28 entries C1–C5 and C7 were closed too quickly. They were moved back to `../active/ON_HOLD_2026-11-28.md` as **on hold: inconclusive** (OH1–OH6).

<a id="c6"></a>
## C6. The SOAP re-implementation inside `bso.py` as a baseline (a consequence of charter §4, not a research closure)

**Scope:** only the use of that re-implementation as the baseline. Nothing about any optimizer direction is closed.

**Fact:** it matches published SOAP only at CE rate 0.02 (1.3652 against 1.3642). The whole table is seed 5 only; the published values are logged in `$SCRATCH/hn_logs/bso_A1_sweep0/` (knowledge F1b).

| Rate | Re-implementation | Published |
|---|---|---|
| CE 0.03 | 1.3459 | 1.3680 |
| CE 0.04 | 1.3502 | 1.4699 |
| CE 0.05 | 1.4640 | 1.4719 |
| CE 0.06 | 1.4807 | 1.8007 |
| MSE 0.01 | 11.77 | 12.34 |
| MSE 0.015 | 11.68 | 12.33 |
| MSE 0.02 | 10.60 | 14.53 |
| MSE 0.025 | 10.67 | 23.21 |
| MSE 0.03 | 16.92 | 10.95 |

The flop counts differ too: 4.78e11 against 3.75e11 for 600 steps.

Code: `../bench/bso.py`. Logs: `$SCRATCH/hn_logs/bso_slurm/arm0` and `arm20`, `bso_controls_*.json`, `bso_soapT_*.json`.

Candidate causes, not verified:
- an `eigh` refresh instead of QR;
- stepping at $k=1$;
- the basis during the first 10 steps;
- eps added after the bias correction.

**Why recorded here:** the charter (§4), approved by the owner, makes published SOAP the only baseline (charter §8: a consequence of a charter rule).

**See also C11** (A4, the diagnostic of why the two codes differ: not created under §6, the owner's confirmation pending). The flop difference above is partly a counting-rule difference (A4 v1; C11).

<a id="c8"></a>
## C8. Plan v2 ("tune SOAP's settings by the derivative, then design")

**Done:** `PLAN_v2_rejected.md` in this folder.

**Scope:** only that plan as the project's method. The derivative of the gap remains a tool (`../theory/THEORY.md` Theorem 7.1 (formerly TOOLS T1) and may be used in a direction (OH6).

**Why closed:** rejected by the owner (charter §8: an owner-rejected plan is closed on the owner's decision alone), 2026-11-28: "Figure out WHY something works, and what can be improved... Then design improvements."

<a id="c9"></a>
## C9. A1-T-asym: making the finite-order root test stable enough to serve as the edge of R

**Done:**
- contracts v1–v3, with the v3 audits filed (closed PASS, theory BLOCK, knowledge BLOCK);
- the blind check (`../active/audits/asym_after_theory.md`: 11 held, 14 missed, branch D3);
- the derivation (`../theory/inbox/merged/2026-11-28_2200_worker_A1-T-asym-derivation.md`; path updated by the closed admin (c4), 2026-11-29, after the theory admin moved it to merged/);
- the order-128 scripts (`../bench/a1tasym_hi.py`, `run_a1tasym_hi.sh`; code audit READY, never run).

**Scope:** only the use of the root test on K terms as the edge of R, in A1 and the tasks that follow it. The root test stays available as a cross-check. The record that it is unstable here (F10, F12, the check) also stays.

**Superseded in part (closed admin, 2026-11-29):** charter §2 and rubric R-H2a (owner, 2026-11-29) make the root test the default way to compute R wherever its stated error is within what the decision needs. (Relabel, closed admin c4, 2026-11-29: the 2–9% is the root test's 24→32 self-consistency spread at the seven stage-1a points only (F10, F12), not an error bound against R; at solver and edge points the spread is 1.1–12.5% (`../theory/THEORY.md §10.10` (formerly ACCOUNTS) (7)). An error against R needs a reference radius such as 1/m̂.) So the root test as the edge of R is no longer closed. What stays closed: the A1-T-asym task itself, i.e. studying or stabilising the estimator so that it can serve as the edge.

**Why closed:** the owner's decision, 2026-11-28 (charter §8: an owner-rejected plan is closed on the owner's decision alone): "Yes, use source zeros".
- The owner had asked: "doesn't the theory exactly tell us what the steps are? I'm not sure there can physically be confusion here".
- BEST_STEP Theorem 3 gives the radius exactly as $1/\max_u r_u(d)$, with $\tau_u$ the nearest complex zero of each source (tanh pole, softmax denominator, LayerNorm variance), and condition (S) gives $\nabla r_u$.
- The Cauchy–Hadamard limsup read off K terms is a truncation (`../theory/THEORY.md` (formerly DESIGN.md)), so its 2–9% drift was a property of the estimator, not an uncertainty in R.
- The project already has this computation for the 2-block transformer (`best_step/verification/l2bar.py`, `sources()`).

**Left open (theory, not estimator):**
- G′: an attaining source must give a genuine singularity of the output.
- Whether a step on the boundary is in R when the singularity on the circle is a branch point (BEST_STEP §8).

The mergeable parts of the derivation are not merged into `theory/`, since they describe the estimator only.

<a id="c10"></a>
## C10. A1 stage 1b: certifying the exact edge of R for the reference step

**Done:**
- contracts v1, v2, v3 and v3.1 (`../active/inbox/merged/2026-11-28_2330_worker_A1-stage1b-contract-v1.md`, `../active/inbox/merged/2026-11-28_2400_worker_A1-stage1b-contract-v2.md`, `../active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md`, `../active/inbox/2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md`; v1, v2 paths updated by the closed admin (c4), 2026-11-29), with their predictions files and audits (`../active/audits/s1b_*`);
- the stage 1b code at commit 9bca3d6 (unexecuted, under code audit). It was never run.

**Scope:** only the certification of the exact edge of R (argument-principle counts, G′ tests, the edge solve on $\{\hat m<1\}$) for the reference step in A1 stage 1b. `../theory/THEORY.md §1` (formerly H1_removable_sources) stays merged theory. The reference step itself is not closed: it continues in a reduced form (minimum on Theorem 3.2's guaranteed subset $\{\max_ur_u<1\}$ of R).

**Why closed:** rejected by the owner (charter §8: an owner-rejected plan is closed on the owner's decision alone), 2026-11-28: "stop this pointless test that gives us practially nothing."
- The steps of interest sit far inside R (SOAP at about 0.4 of the estimated edge).
- Theorem 3.2's $\{\max_ur_u<1\}$ is a guaranteed subset of R, and it is enough for the reference.

Merged by the closed admin from `inbox/merged/2026-11-28_main_C10_exactR_stage1b.md`.

<a id="c11"></a>
## C11. A4 (why the `bso.py` SOAP re-implementation differs from published SOAP): not created under charter §6; **the owner's confirmation is pending** (not a research closure)

**Reopened 2026-12-01 (closed admin cm fork, followup_1), see active/ (request C-R1 in `FOLLOWUP_2026-12-01.md`, sent by the closed administrator to the active administrator).** Ground: a recorded gap with no follow-up counts as improperly closed (CHARTER L134, L445). The owner question below was never put (PROGRESS L101: "Open owner questions: none"), and knowledge R6 was answered "not needed now" on that pending question (routing L17). Lead D1 bears on our own design (oh1.py inherits it, L126 below), and A2's test of D1/D2 (L128) was never requested.

**Status: owner's open question.** Recorded here at the request of the A4 v1 audits (closed admin, Condition 2). It is **not** a closure under the §8 standard, which A4 does not meet (it was never run). The owner may reopen it at any time. Until the owner answers, nothing about A4 is settled beyond "no contract is written now".

**The question for the owner:** should A4 stay not created on decision value (charter §6: "If no plausible outcome changes the next decision, the task is not created"), with the reopen conditions below? Or should it be run now as a diagnostic? Drafted by the closed admin (instance c3), 2026-11-29. The main agent puts it to the owner, labelled "recorded as a §6 consequence; the owner may reopen" (`../active/audits/a4_v1_closed.md`, Condition 1).

**Done:**
- proposal `../active/inbox/merged/2026-11-29_worker_A4-v1.md` (md5 31adc3920d6a2ed83f6087a9b672657e): do not write the contract;
- audits `../active/audits/a4_v1_*.md`: active PASS, closed PASS with conditions, knowledge PASS. **No theory audit was asked for.**
- No run, no fact.

**Ground (charter §6, a judgement of decision value; quoted for that reason, since it is closer to a priority judgement than C6's mechanical rule).** The proposal checked five decisions, and none would change:
1. Reading OH1–OH5: every settle condition already asks for published SOAP at 3 seeds.
2. A1: it already uses the published class.
3. The baseline: fixed by charter §4 and C6.
4. A design hint from the four switches: it would have no theory statement behind it (§5.8, R-H6) and would skip stages 1–3.
5. A2: a switch ablation helps only once A2 names a mechanism.

**Scope (if confirmed):** only the stand-alone diagnostic "why `bso.py`'s SOAP differs from published SOAP", as of 2026-11-29. Not closed: the four switches as design ideas, and OH1–OH5.

**Reopen when any one holds:**
- (a) A2's theory-backed account names a mechanism that one of the four switches tests. The switch then runs inside A2, on published SOAP plus that one change.
- (b) A1 stage 3 finds the operator part of SOAP's gap large, with basis staleness as the candidate. F20 (P2) does not decide this at θ_150: O there is undetermined in sign, because corner c is a CG(250) stand-in. Re-check after the corner-c redo.
- (c) a design is to be built on `bso.py`'s SOAP code (the OH settle conditions already rule this out).
- (d) the variant's seed-5 lead over published SOAP is replicated at 3 seeds by any later run (CE best 1.3459 against 1.3604; MSE 0.02: 10.60 against 14.53).

**Open, not mine to decide:**
- the knowledge admin's confirmation that the variant is outside `knowledge/`'s optimizer scope (charter §7: every difference between optimizers is explained or has an open task). If it is inside that scope, A4 stays in `active/` on hold instead.
  - **Update (closed admin cm fork, 2026-11-30):** `knowledge/SUMMARY.md` (regenerated at 803b04e, L53) now lists "why the re-implementation differs from published SOAP" in its R-S2 "Unexplained differences" section; no explicit scope confirmation by the knowledge admin is on record. If that listing is the confirmation, the sentence above puts A4 in `active/` on hold, not "not created" (for the knowledge admin to confirm and the active admin to record); STATUS.json still shows A4 as `proposed`, next `contract`. Proposed to the active admin and the main agent; the owner's question above is unchanged and still open. No reopen condition (a)–(d) is met by the facts merged since 2026-11-29 (F20, F21, MF1 and the OH1 v4 CE runs do not bear on them).
- The unlinked lead (merge triage G3 F-7): the variant does not fail at MSE 0.02 and 0.025 at seed 5 (10.60 and 10.67 against 14.53 and 23.21). That may bear on A2, whose run ended without a mechanism.

**Kept for whoever reopens it:**
- the C6 table and its logs;
- the four candidate causes;
- the flop-count difference, which is partly a counting rule: `bso.py` line 192 charges 10(m³+n³)+4(m³+n³) per refresh, against `run_soap` lines 401–402.
- **two more implementation differences, leads under reopen condition (a), not demonstrated causes** (code auditor 3, `$SCRATCH/hn_logs/held/code_auditor3/C11_v_at_refresh.md`; lines re-read by the closed admin c4, 2026-11-29, against `soap.py` md5 d90c23e2042f506e7f6919e286a5982f and `bso.py` md5 567a977ac9d93cb6a6525179399a6761):
  - **D1, v at a basis refresh.** Published SOAP re-sorts v along the new eigenvalue order but does not rotate it into the new basis (`soap.py` lines 412–414: `est_eig = diag(oᵀ m o)`, `exp_avg_sq.index_select(ind, sort_idx)`). `bso.py` carries v's diagonal into the new basis by `Ms[0] @ v @ Ms[1]` (lines 191–196). `oh1.py` follows published SOAP for its own diagonal states (λ, ς̂², ν̂²; `oh1.py` 114–124, md5 14479047…), so it inherits D1.
  - **D2, v at step 1.** `bso.py` starts v at g² and still divides by 1 − β₂^t (lines 273–276), so v̂ is about 20× too large at step 1 (β₂ = 0.95), with the excess decaying like β₂^t. Published SOAP starts v at zero and skips step 1.
  - Both act early in training, where F14/F15 place SOAP's MSE stalls. Nothing shows that either causes the C6 differences. Testing one would need a single-switch run on published SOAP inside A2 (reopen condition (a)).

Code: `../bench/bso.py`. Task file: `../active/A4_variant_vs_published.md`.

`C1_bench_snapshot/` and `logs/` hold code and logs that the OH entries cite.
