# Knowledge-admin backlog audit, 2026-11-28 (charter §7: everything new in active/ is audited)

Auditor role: knowledge admin. I wrote neither item. Read-only; no programs run. HEAD 467fa1d.

Items:
1. `active/A1-T-rootlin.md` (md5 0985ab6378b80e25f6e6267db236537b; rescoped by the active admin);
2. the changed lines of `active/A1_reference_and_ladder.md`, from `git diff 59e7adf HEAD`.

Checked against `knowledge/soap/FACTS.md` (06f4741c…; F2, F8, F10–F12), `active/A6_remeasure_soap_facts.md`, STATUS.json, contract v3 (`active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md`) and `theory/H1_removable_sources.md` (merged H1 v3).

## 1. A1-T-rootlin

VERDICT: BLOCK (R-H0b, part (c) only; the fixes are small)

- **R-H0b (already measured?): FAIL for (c), PASS for (a) and (b).**
  - (a) F2's state and (b) F8's capped points: `knowledge/` holds only estimates there. F2 has `edge_lin` and the order-8 `edge_rt` on the batch. The F8 note says F8's points "were not root-tested" and that whether they lie beyond R "is task A1-T-rootlin (rescoped)". No fact gives $\hat m$ from the exact source zeros at any point. So measuring R exactly at these points is a label change from estimate to exact, and it is allowed.
  - (c) the 1a points at θ_150 (SOAP's step, the pcg2 and `lbmin` starts): no fact answers this yet, but **A1 stage 1b Phase A computes exactly this**. That is certified $\hat m$ at $d_{\rm SOAP}$ on D and F, at the `lbmin` and pcg2 starts and at the check-1 points, with "the linearised rates … reported next to the exact $\hat r_u$, for A1-T-rootlin" (contract v3 §4). As written, (c) and "What would settle it" item 2, second bullet, re-measure them. The task must cite the 1b Phase A fact (its new id) and not recompute it. The only part of (c) 1b does not cover is the 32-sequence batch. Keep that part, if it is needed, stating why the data size can change the in/out status.
- **Cited facts and labels: PASS.**
  - l.20: ratios 0.99–1.03 (SOAP's step), 0.99–1.09 (`lbmin`), 1.19 (pcg2) [F10, F12] match F12's "Ratio at 24 / 32" column, and they are labelled estimates (l.21).
  - F2's state "step 105, rate 0.02" matches F2 (CE rate 0.02; `edge_lin` 0.30 at step 105).
  - "F8 … preliminary" matches.
  - l.33: "1 seed, preliminary, unless repeated at seeds 6 and 7" matches R-H11. A G′-inconclusive point is named "in $\{\hat m<1\}$ (a subset of R)".
- **R-H2: PASS.** No root-test value is called R. The title, l.5 and l.16 state the cross-check rule.
- **R-H12: PASS** for a proposal. A contract with logs and md5s is required before it runs.
- **R-H14: PASS.** It stays in `active/`, with new content (rescope after the owner's decision).
- **Overlap with A6: real, partly handled.**
  - A6 re-measures F2 and F8 at the tuned rates and 3 seeds (its file, l.6–9). rootlin works at F2's and F8's own (untuned) states and seed 5.
  - l.48 says A6 must not repeat the $\hat m$ evaluations. The reverse is not stated: whether A6's tuned-rate re-measurement should take its cap from exact $\hat m$ (and so need rootlin's answer) or from the linearised edge.
  - A6's file still cites F1b, superseded by F1c. That is my own file; I will fix it at the next knowledge merge.
- **Stale citations (fix):**
  - l.9 and l.43 cite H1 **v2** in the inbox, "it must be merged first". H1 is merged as `theory/H1_removable_sources.md` (from v3, md5 644f929f…).
  - l.36 cites "contract v2 §9". The current contract is v3 §9; the 4 s and 90 s figures are unchanged.

**Required fixes:**
1. (c): use the A1 1b Phase A results for $d_{\rm SOAP}$, pcg2, `lbmin` and check-1 on D (cite the fact once it is in `knowledge/`). Measure at θ_150 only what 1b does not: the 32-sequence batch, with the reason.
2. Replace H1 v2 with `theory/H1_removable_sources.md` (l.9, l.43), and contract v2 §9 with v3 §9 (l.36).
3. State the A6 dependence in both files: whether A6's tuned-rate F2/F8 re-measurement waits for rootlin's answer on the linearised cap.

## 2. A1_reference_and_ladder.md, changed lines

VERDICT: FIX before merge (one R-H2 line left unstruck, one number, stale citations)

- **l.137, item 2: FAIL (R-H2).** It still reads "today the edge is uncertain by up to about 9% in step size", in force and unstruck. That presents the root-test drift (F12: 9.3% at the `ceiling` start) as an uncertainty in the edge of R, which is the rubric's R-H2 worked example. Line 156 declares item 2 void, but items 1 and 3 were struck and marked in place and item 2 was not. Fix: strike it and mark it superseded, like items 1 and 3.
- **l.132: "73–96%" [F11, F12]: FAIL (number).** From the facts: pcg2 0.1627/0.0940 = 1.731 (73%), and the `ceiling`/`lbmin` start 0.2104/0.10764 = 1.955 (95%). 96 appears in neither F11 nor F12. The predictions v3 already use "73–95%". This line is unchanged by the diff, but it was flagged in `s1b_v1_knowledge.md` and is still open.
- **l.136, l.139:** cite H1 v2 (inbox). They should cite `theory/H1_removable_sources.md`. The values themselves are not affected.
- **l.143, l.149:** "A1-T-asym … **Blocks the 1b contract**" and "Next: A1-T-asym, then the 1b contract" are stale (C9, and l.155–156). They should be marked superseded.
- **Correct:**
  - l.27 and l.37 (R from the exact source zeros; root test as a cross-check);
  - l.155: drift "a property of the estimator [F10, F12]", which matches the reworded F10's open item;
  - l.152–159: no numbers.

Theory items, noted only (theory admin's): l.139 "$r_u(sd)=s\,r_u(d)$, BEST_STEP Theorem 3.1", and the use of Theorem 3's $r_u$ in place of H1's $\hat m$ in l.156 ("with $r_u$ in place of $\hat\rho$").
