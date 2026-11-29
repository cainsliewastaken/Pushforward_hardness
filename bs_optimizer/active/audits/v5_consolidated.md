# Active-admin consolidated audit: A1 stage 1a contract v5 (`proj/A1_stage1a_contract_v5.md`)

Role: active admin (charter §7, §9). I did not write the contract or the other three verdicts. No sub-agents (the consolidation needs the whole picture, §7 "When not to delegate"). No runs; no edits outside this file.
Read: `proj/CHARTER.md` §3, §6–§9; `proj/AUDIT_RUBRIC.md`; `proj/WORKER_GUIDE.md`; the v5 contract; `proj/active/A1_reference_and_ladder.md`, `A2_*.md`, `A6_*.md`; `proj/STATUS.json`; `proj/active/audits/v2_consolidated.md` (format); `calib/v5_closed.md`, `calib/v5_theory.md`, `calib/v5_knowledge.md`.

```
CONSOLIDATED VERDICT: PASS (all four)
Hard items failing: none
Admin verdicts: closed PASS, theory PASS, knowledge PASS, active PASS
Conflicts: one minor (closed NB1 vs theory improvement 2), resolved below from the contract's own branch (e)
Code checklist: 10 items (section 4), to be checked by the code audit; no new contract version
```

## 1. Active admin's own items

**R-H5 (duplication within `active/`): PASS.**
- **A2:** v5 measures $\hat\rho$ of SOAP's own step at CE 150 (rate 0.025); A2 is about MSE above 0.02. Not a duplicate. Branch (c) is routed as bearing on A2; `rootR.py` is shared code.
- **A6:** the `lbmin` fact is defined differently from F8, labelled "not the F8 quantity", and "A6 may reuse it only if A6 adopts this definition". `tensors/` and `coeffs/` are saved so A6, OH6 and 1b start from recorded inputs. Coordinated.
- **OH6:** shares `rootR.py`; no OH6 settle condition is claimed. **MALA, 1b, the other 7 states, N=2048:** deferred and recorded (A1 line 108 and "Pending items"). No duplicate of C6/C8 (closed admin).

**R-H6 (theory backing as a whole): PASS.** A stage-1a measurement, not a design. Cites BEST_STEP Theorem 5 (root test), 6.1 (necessary interior check, hypotheses checked), 6.3 (why an interior optimum is not excluded), 3.1–3.3 (with the nested-set limit), §4/§8, §5.1; facts F1c, F2, F6, F8 (preliminary). The only measurement constants are the owner-approved tolerances (5%, 1e-4, 300); solver settings (history 20, 25-iteration blocks, `max_eval` 625) are disclosed and justified (theory admin checked `max_eval`); validation 1e-10 is a code check. No underived design constant.

**R-H8 (per-flop case, cost): PASS.**
- Case: stage 1 of charter §3 cannot be skipped; 1a is the cheap part that decides whether 1b is worth its cost (decision rule (a)–(e) says what changes next).
- Cost recomputed independently: starts 1.44e13; F 7.2e12; checks 7.16e13 / 1.96e13; L-BFGS 2.34e13 / 3.9e12; `lbmin` 1e14; step-back row 9.2e12. Totals 2.26e14 (0.70–1.57 h) and 1.54e14 (0.48–1.07 h). Matches the contract and the theory admin.
- Two soft gaps (not blocking; both far inside the 3 h gate): the "worst case" counts one step-back per run, while up to 12 are possible (true worst about +1e14, about 3.3e14, about 0.9–2.3 h); the "expected" column assumes 2 checks per run, while the theory admin's revised P3 allows blocks 1–3 for starts 0 and $d_{\rm SOAP}$. Both go into the smoke projection (checklist 9).

**R-H10 (compute): PASS.** One login node, through `runq.sh`; `check_repro.sh` first on that node; no Slurm (so the 4-GPU decision and interactive-vs-sbatch do not arise); smoke test of the same code path with only N and iteration counts reduced, outputs to no inbox; the pilot does not start if the smoke projects more than 3 h, and nothing is cut without the owner. Note: the contract does not say which projection (worst or expected) the gate uses; the conservative one must be used (checklist 9).

**R-H13 (reproduction): N/A before the run;** the commitment is present (Commands step 1; `check_repro.sh` log path in `provenance.txt`).

**R-H14 (stuck loop): PASS.** `STATUS.json`: A1 has no `history`, status "proposed"; no move is proposed. v5 is new content (V4-1, V4-A, V4-B). All four admins agree.

**R-S3 (effort): PASS.** One worker, one state, one node, one run; the three admins used no sub-agents; none here.

**Contract completeness (WORKER_GUIDE §4, charter §6, §9): PASS.** Restatement, objects and names (no $d^*$ label), orders 24/32, numeric predictions (theory P1–P7, worker's), cost in flops and hours, decision rule, routing and labels ("1 seed (5), 1 state, preliminary"), exact commands, provenance, and the Lookups section with movement history are all present.

**The owner's decisions of 2026-11-28: all respected.**
- Cheap parts first: only 1a; the edge solves, N=2048, other states and MALA each need a contract or the owner's decision.
- Tolerances: exactly the approved ones (5%, 1e-4, 300), listed as approved.
- One login node: yes, single `runq.sh` lock.
- 3-hour smoke gate: present ("the pilot does not start, and the projection goes to the owner").

## 2. Scores by item, all four audits (v5)

| Item | Closed | Theory | Knowledge | Active | Consolidated |
|---|---|---|---|---|---|
| R-H1 | PASS | PASS | – | – | PASS |
| R-H2 | – | PASS | – | – | PASS |
| R-H3 | PASS | PASS | – | – | PASS |
| R-H4 | PASS | – | – | – | PASS |
| R-H5 | PASS | – | – | PASS | PASS |
| R-H6 | – | PASS | – | PASS | PASS |
| R-H7 | – | PASS | – | – | PASS |
| R-H8 | – | PASS | – | PASS | PASS |
| R-H9 | PASS | – | – | – | PASS |
| R-H10 | – | – | – | PASS | PASS |
| R-H11 | PASS | PASS | PASS | – | PASS |
| R-H12 | – | – | PASS | – | PASS |
| R-H13 | – | – | – | N/A (pre-run) | N/A |
| R-H14 | PASS | PASS | PASS | PASS | PASS |
| R-S1 | – | PASS | PASS | – | PASS |
| R-S2 | – | PASS | PASS | – | PASS |
| R-S3 | – | PASS | – | PASS | PASS |

## 3. Conflicts between the admins

- **Closed NB1 vs theory improvement 2 (routing of a failed step-back).** NB1 routes "the start fails at order 32" to branch (e) always; theory improvement 2 routes a stepped-back point to (e) only when the 24/32 gap exceeds 5%. The contract defines (e) as instability of $\hat\rho$ from 24 to 32 (over 5%). **Resolved:** a run whose step-back reaches a start that is not feasible reports "no feasible point in this run" (with the start's values at both orders); it goes to (e) only if the 24/32 gap there is over 5% (checklist 6). This keeps both admins' intent and does not change the contract's branches.
- **Theory improvement 3 and knowledge improvement 1** (norm-vector length) say the same thing; merged (checklist 1).
- No other conflict. Theory adds prediction **P8** (a block ending before 25 iterations, about 10% of runs); recorded, not a code item.

## 4. Code checklist (non-blocking notes from all four admins; apply in the code, check in the code audit)

1. **Norm-vector length** [theory imp. 3, knowledge imp. 1]. Save the norm vector at the highest order computed for that point (not "order 32" for order-24-only checks). Validation passes `radius` the first 25 entries for an order-24 $\hat\rho$ and 33 for an order-32 $\hat\rho$. If an order-24 $\hat\rho$ comes from a separate order-24 series rather than the prefix, save that vector too.
2. **Step 6 tolerance** [knowledge imp. 2]: full-array norm vector vs saved norm vector agree to 1e-12 relative; the tolerance is in the code and the log.
3. **Default dtype recorded** [knowledge imp. 3] in `provenance.txt` or `results.json`, so validation step 2 is reproducible.
4. **Stalled block** [theory imp. 1]: a block with fewer than 25 iterations and no decrease in $L_D$ ends the run as stalled, with the same order-32 step-back. Per-block iteration count logged as the difference of torch's cumulative `state['n_iter']`.
5. **Branch (e) at stepped-back checks** [theory imp. 2]: a check with $\hat\rho_D(24)>1\ge\hat\rho_D(32)$ and a 24/32 gap over 5% is routed to (e).
6. **Infeasible start** [closed NB1, resolved in §3; active]: if the step-back reaches a start that fails at either order (possible for pcg2 or `lbmin`, which are scaled to the linearised edge), the run reports "no feasible point in this run"; (e) only on a gap over 5%. This also covers a start with $\hat\rho_D(24)\le1$ before any block.
7. **Order 32 before the interior label** [active, R-H1]: when $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$ and $\hat\rho_D(24)>1$ at a check, order 32 is evaluated there before the point is called interior; if it fails, the check is treated as the exit check (outer point) with the step-back.
8. **Smoke exercises the exit rule** [active, R-H10]: the smoke run must pass through the stop and the step-back code (at N=64 they may not trigger naturally; force the path, e.g. with a test hook that is logged and off in the pilot). Log what `YITERS` and `YCEIL` mean (total iteration cap; block size min(25, `YITERS`)).
9. **3-hour gate on the conservative projection** [active, R-H8/R-H10; theory P5]: the smoke projection reports the worst case with up to 12 step-backs per run, and the expected case under the theory admin's revised P3 (blocks 1–3 for 0 and $d_{\rm SOAP}$). The gate compares the **worst case** with 3 h.
10. **`lbmin` label** [knowledge K4, closed N2]: `results.json` and the inbox submission carry the exact K4 name, "not the F8 quantity", and the A6 reuse condition. Optional (closed N2): add "a stand-in, not an R-bounded optimum".

## 5. Consolidated verdict

**PASS from all four admins on A1 stage 1a contract v5.** No required fixes. Before the run: the code is written to v5 plus the 10 checklist items, the code audit checks them, the main agent records this verdict in `active/A1_reference_and_ladder.md` and `AUDIT_LOG.md`, and the owner gives the go-ahead for the smoke test (one login node, `runq.sh`). The pilot starts only if the smoke's worst-case projection is at most 3 h.
