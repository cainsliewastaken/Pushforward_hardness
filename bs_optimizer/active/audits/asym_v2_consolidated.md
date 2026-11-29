# Active-admin consolidated audit: A1-T-asym contract v2 (`proj/A1-T-asym_contract_v2.md`)

Role: active admin (charter §7, §9). I did not write the contract or the other three verdicts. No sub-agents. No runs. I edited only this file and one status line in `bso_struct/active/A1-T-asym.md`.
Read:
- the contract v2: the v2 change table, §0, §2.3, §2.5, C4, the cost, memory and "Where" parts of §5, §6–§9, Lookups;
- `calib/asym_v2_{closed,theory,knowledge}.md`;
- `bso_struct/active/A1-T-asym.md`, `A1-T-rootlin.md`, A1 (the stage 1a result), A2, A6;
- `AUDIT_RUBRIC.md`; charter §7–§9.

```
CONSOLIDATED VERDICT: PASS (all four)
Hard items failing: none
Admin verdicts: closed PASS, theory PASS, knowledge PASS, active PASS
Conflicts: none
Notes for the worker during the derivation: 8 (section 4)
```

## 1. Active admin's own items

**R-H5 (duplication within `active/`): PASS.**
- **A1-T-rootlin:** the two tasks overlap through L2 and L2′: induced zeros can give the root-test/linearised ratio either sign.
  - v2 makes none of rootlin's measurements. The lemmas go to `theory/inbox/`, and the main agent informs rootlin's worker (§2.3).
  - This is consistent with rootlin's task file ("its order choice should follow A1-T-asym").
- **OH6:** scoped to one ingredient of settle condition 1, at one state and one seed (Lookups; closed NB1).
- **A2:** MSE is out of scope; A2 may reuse the result.
- **A6:** no overlap.
- **A1 stage 1b:** this task feeds it and makes no edge solve.
- The saved 1a data are reused, not rerun. Only the orders above 32 are new.

**R-H6 (theory backing as a whole): PASS.**
- It is a theory task that answers the theory admin's miss M2 (`audits/a1s1a_theory_after.md`).
- **Citations:** BEST_STEP Theorems 1.1, 3.1, 3.2 and 5, and §8, with their hypotheses checked. Theorem 3.3 is explicitly not used.
- **New mathematics** goes to `theory/inbox/`. Nothing in 1b rests on it until it is merged.
- The theory admin's fix 1 (the 2a/2b split, with H-A as a hypothesis) closes the v1 soundness gap.
- **Estimator parameters** ($K_{\rm rt}$, $W$, $f$, $M$, $\delta$) are derived (T3), not chosen.
- **Check thresholds** (1% stability, |ln error| ≤ 1%, 21 of 28, 1e-9 rounding, 60 GB) are pre-registered test criteria of a diagnostic, not design constants.
- The 1% target and $\delta$ handed to 1b become 1b tolerances, so they need the owner's approval there (note 5).

**R-H8 (per-flop case, predictions, cost): PASS.**
- **The case:**
  - 1b cannot fix its orders, margin or edge criterion without this task: 1a measured drops of 1.7–9.3% from order 24 to 32.
  - Lemma E0 alone already changes the 1a reading at $d_{\rm SOAP}$ by a factor of 2.5.
  - The task brings the stage-1 reference closer. Every later stage needs that reference, and so does any per-flop comparison with SOAP.
- **Cost:** the check takes seconds (CPU). C4 takes about 2 min of CPU (optional). §5 takes about 4.4 min of GPU (range 3–15 min), plus a 40 s smoke test. The theory admin recomputed 261 s. All of it is negligible next to 1b.
- **Predictions** are numeric (§4). The theory admin gives:
  - C2: at least 6 of 7 points in their assigned class, about 45%;
  - the blind predictions: at least 21 of 28 hits, about 40%;
  - the rounding check: about 95%.
- With the blind pass at only about 40%, D2′ (the owner's options) is a likely outcome. That outcome is still worth 5 minutes, because it tells 1b that the root test alone cannot give 1% (decision rule D2′).

**R-H10 (compute): PASS.**
- Every run goes through `bench/runq.sh` on one login node. No Slurm.
- §5 runs only if the derived $K_{\rm rt}$ is above 32, or as a D3 diagnostic that the owner approves. Before it:
  - `check_repro.sh` prints REPRO OK on that node;
  - a smoke test of the exact command (`YSMOKE=1`) comes first;
  - peak memory is logged, with a rule to halve the chunk;
  - the output directory is new and empty.
- The main agent asks the owner before each run, as the compute rules require. The worker never runs anything.
- The numpy check is CPU-only, so `check_repro` is not required before it (charter §9 requires it before the session's first GPU run).

**R-H13 (reproduction): N/A before the run.** The §5 wrapper aborts unless the check_repro end/floor is 1.3642.

**R-S3 (effort): PASS.** One worker. The derivation stays with one agent and gets an independent audit (charter §9, effort rules). C4 is optional and needs the main agent's agreement (note 4).

**R-H14 (stuck loop): PASS.**
- A1-T-asym is proposed, with no `history`.
- v2 is new content that answers the v1 BLOCKs (theory, knowledge).
- D3 leads to a v3 only after the miss is explained.
- All four admins agree.

**Contract completeness: PASS.** The contract has:
- the restatement and the pre-run checklist (§7);
- numeric predictions and the cost;
- the decision rule (D1–D4);
- what "done" means and how it is verified (§9);
- Lookups, with the movement history.

The worker states that it does not grade its own work.

## 2. Scores by item, all four audits (v2)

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
| R-H11 | PASS | PASS | – | – | PASS |
| R-H12 | – | – | PASS | – | PASS |
| R-H13 | – | – | – | N/A (pre-run) | N/A |
| R-H14 | PASS | PASS | – | PASS | PASS |
| R-S1 | – | PASS | – | – | PASS |
| R-S2 | – | PASS | PASS (fix C) | – | PASS |
| R-S3 | – | PASS | – | PASS | PASS |

## 3. Conflicts

None. All three verdicts are PASS, and their notes neither overlap nor contradict each other. The knowledge admin's float64 confirmation answers the contract's "before §5" question.

## 4. Notes for the worker (apply during the derivation and in the predictions file; no new contract version)

1. **Blind predictions at the 2b point** [theory]. Choose one, and make the pass threshold follow the choice:
   - score the `lbmin`-run check-1 point under E1 only, labelled an expectation; the derived-estimator count is then out of 24, with the pass threshold scaled to **18 of 24** (75%);
   - or define in the predictions file what "the derived estimator" means at a 2b point.
2. **2b "oscillating" in C2** [theory]: label it an expectation, not a derived class, since 2b has no derived form.
3. **Predictions file name** [knowledge]: the placeholder is acceptable. The committed file's name and md5 go into the commands and the check log.
4. **C4** [active]: settle it with the main agent **before** the predictions file is committed. If C4 runs, its prediction goes in that file. C4 is the measurement that separates the task file's two candidate explanations (a conjugate pair against competing sources), so it is worth its 2 minutes.
5. **Tolerances for 1b** [active, R-H6]: the 1% stability target and the derived $\delta$ go into the 1b contract for the owner's approval, as 5%, 1e-4 and 300 did in 1a. This audit does not approve them.
6. **§5 run gate** [active, R-H10]: the main agent asks the owner for the smoke test and for the run, describing each. Stop and report before the run if either holds:
   - the smoke test projects more than the stated upper range of 15 min;
   - the peak memory is above 60 GB after the chunk is halved.
7. **Provenance carried over from the 1a after-run checks** [knowledge, theory]: in both wrappers, write into `provenance.txt` or `results.json`:
   - `REPRO OK/FAIL`;
   - the series dtype (float64);
   - the actual `rootR`/`radius` discrepancy, not only pass or fail.
8. **Coordination** [active, R-H5]: when L2 and L2′ reach `theory/inbox/`, the main agent tells the A1-T-rootlin worker. Where this task settles $K_{\rm rt}$ first, rootlin's orders follow it.

## 5. Consolidated verdict

**PASS from all four admins on A1-T-asym contract v2.** No required fixes. The derivation may start. The check runs only after the derivation, the scripts and the predictions file pass their own audit (§2.5 item 3). §5 runs only if triggered. Each run needs the owner's yes for compute.
