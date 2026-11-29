# Active-admin consolidated audit: A1 stage 1 contract v2 (`proj/A1_stage1_contract_v2.md`)

Role: active admin (charter §7, §9). I did not write the contract or any of the three admin verdicts. No sub-agents were used (the consolidation needs the whole picture, charter §7 "When not to delegate").
Read: `proj/CHARTER.md`, `proj/AUDIT_RUBRIC.md`, `proj/STATUS.json`, all of `proj/active/` (A1–A6, ON_HOLD_2026-11-28.md, `audits/audit_active_A1s1.md`, `audits/audit_theory_A1s1.md` by reference from v2, `inbox/`), the contract v2, `bso_struct/WORKER_GUIDE.md`, and the verdicts `calib/v2_closed.md`, `calib/v2_theory.md`, `calib/v2_knowledge.md`. No other files opened; no runs; no edits outside this file.

```
CONSOLIDATED VERDICT: BLOCK
Hard items failing: R-H1 (theory), R-H3 (theory), R-H4 (closed), R-H8 (theory + active),
                    R-H10 (active), R-H12 (knowledge)
Procedural: no "Lookups" section (WORKER_GUIDE §4: a contract without it is returned unaudited)
Admin verdicts: closed BLOCK, theory BLOCK, knowledge BLOCK, active BLOCK
Required fixes: 11 (list below). Owner questions: 5.
```

## 1. Active admin's own items

**R-H5 (duplication within `active/`): PASS, with coordination notes.**
- **A2** (MSE instability): v2 item 7 measures the root-test radius of SOAP's own step, which is A2's candidate measurement, but at CE 150, rate 0.025. A2 concerns MSE above rate 0.02 around the failing steps. Not a duplicate: A1 supplies the code (`bench/rootR.py`) and one CE data point, and A2 still needs its own MSE contract.
- **A6** (re-measure F2–F9): partial overlap. v2 reruns `lbmin` (`stepgap.py` `ceiling`, the F8 object) at CE 150, seed 5, at the tuned rate as a start, and measures the radius of SOAP's step (F2's open question). A6 plans to re-measure F8 and F2 at the tuned rates with the same scripts. Not blocking, because in A1 `lbmin` is a start, not a reported measurement. But A6's contract must not rerun the CE-150, seed-5 cell if A1 saves it (non-blocking improvement N7).
- **A3, A4, A5:** no overlap.
- **OH6:** not duplicated. OH6 waits for exactly this root-test R and constrained solve, and v2 puts them in shared code.
- **OH4:** CAL6 found that OH4 duplicates A1 *stage 3*. That is outside this stage-1 contract and has to be settled before the A1 stage-3 contract.
- **MALA cross-check:** removed "to its own contract" (v2 Scope 4), but it is recorded nowhere in `active/` (closed admin). It falls through unless it is recorded. Action for the active-admin merge (§4 below), not a contract fix.
- **`closed/` (C6, C8):** respected (closed admin, PASS).

**R-H6 (theory backing as a whole): PASS.**
- This is a stage-1 measurement contract, not a design. The reference is charter §2's $d^*$ (BEST_STEP Theorem 5, Theorem 10.4 case). R comes from the root test (Theorem 5's $\mathcal D$, BEST_STEP §5). The interior check is Theorem 6.1, the edge check Theorems 8.1/8.2, the tie handling §5.1, and the run-off case §4/§8.
- It cites the facts (F1c, F2, F6, F8) and states what it adds over them.
- The soundness defects are the theory admin's (R-H1, R-H3) and are fixed there; none of them leaves the task without backing.
- The tolerances and caps are disclosed measurement tolerances listed for the owner (v2 last section), not underived constants in a design. They are allowed, but they need the owner's sign-off (owner question 5).
- The missing Lookups section is a procedural defect of the same evidence (fix 11). The substance is mostly present in "Objects, orders, repeats" and the restatement.

**R-H8 (the per-flop case, and the cost): FAIL.**
- **Case for compute: present.** The run cannot beat SOAP by itself, but it answers the question that charter §3 stage 1 requires. Stages 2–3 cannot start without it, and OH6 (TOOLS T1 item 5) and A2 depend on it. The decision rule says which outcome changes stage 2.
- **Cost: wrong by about 10×, confirmed independently.** The contract's own throughput is 1.3e12 flops per $\hat\rho$ in 15–30 s, i.e. 4.3–8.7e10 flop/s. At that rate:
  - one edge start at N=1024 is 150 × 1.5 × 3 × (15–30 s) = 2.8–5.6 h;
  - the pilot's 1.2e16 flops take about **38–77 h**, not "3–5 h";
  - the 7 remaining states (about 8.4e16 flops) take about **270–540 single-GPU hours**, not "25–40 h".
  The flop totals themselves (8.8e14 per start, 3.5e15 for 4 starts, about 1.2e16 for the pilot) check out. Only the conversion to wall time is wrong.
- **Expected value at the corrected cost.** The theory admin's prediction makes the most likely pilot outcome a stand-in (edge check passes only about 35%, prediction 2), with D not sufficient at N=1024 (about 75%) and possibly at N=2048 (about 55%, which stops the work at the cap, prediction 8). The contract has to state that this outcome is still worth about 1.2e16 flops and 1.5–3 days of GPU time. My reading is that it is: it is the stage-1 object, and a stand-in with root-test R plus SOAP's own radius still answers F2's open question. But the owner sets the run mode and the ordering at this price (owner questions 1–2).
- **The over-budget rule acts without the owner** ("reduced to 2 starts and the owner is told"). That changes the size of an approved run, which needs a new yes (fix 6).

**R-H10 (compute): FAIL.**
1. **Run mode no longer fits.** v2 chose "pilot on one login node" on the basis of 3–5 h. At 38–77 h it is not a short login-node run, and for its whole duration it holds the project's single `runq.sh` lock (charter §9). The v1 active fix A3 (choose the run mode) is reopened by the corrected cost, and the choice is the owner's (fix 8, owner question 1).
2. **The 4-hour interactive limit.** If the pilot moves to an interactive allocation (USER_RULES A9: interactive, not sbatch), the `interactive` QOS allows at most 4 h. One edge start takes 2.8–5.6 h at N=1024 and about twice that at N=2048, so a single start does not fit in one allocation. The contract needs resumable L-BFGS state (checkpoint per iteration, under the run's output folder), or one start per locked unit spread over the node's GPUs, plus `check_repro.sh` in each allocation (fix 8).
3. **The smoke test is not the pilot's code path.** It runs at `YKRT=8`. The envelope fit uses a max-window of width 8 over $k\in[K/2,K)$ (theory audit, finding 2), so at $K_{\rm rt}=8$ the window reaches below order 0 for every $k<7$: the estimator is not exercised as in the pilot. Nor does the smoke test measure the per-$\hat\rho$ time with the gradient, or the autograd memory at the pilot's order (theory improvement 6). Yet the go/no-go rule rests on its projection. The smoke test should differ from the pilot only in N and iteration counts (fix 7).
4. **Exact commands incomplete.** There is no rate (fix 1), no output redirect (fix 9), and the N=2048 rerun is "the same with `YN=2048`" rather than written out (fix 8).
- Satisfied: runs through `runq.sh`; `check_repro.sh` first, on that node; no Slurm without the owner; the single lock versus 4 GPUs is put to the owner for the 7 states.

**R-H13 (reproduction): N/A before the run.** The commitment is present for the login node (Order step 1) and for an allocation (Compute section, 7 states). Fix 8 extends it to the pilot if the pilot moves to Slurm.

**R-H14 (stuck loop): PASS.** STATUS.json: A1 has no `history` and stays in `active/` (status "proposed"). v2 is a new contract version answering T1–T7 and A1–A3. Removing the MALA check and deferring 7 states are scope changes inside the contract, not directory moves. All three admins agree.

**R-S3 (effort): PASS.** One worker, one state, one node, measurement only. The three admins used no sub-agents, and none were used here. The N=2048 rerun answers a separate question (the sufficiency of D), so it is not redundant. A cheaper ordering is offered as owner question 2.

## 2. Scores by item, all four audits

| Item | Closed | Theory | Knowledge | Active | Consolidated |
|---|---|---|---|---|---|
| R-H1 | PASS (closed lessons) | **FAIL** | – | – | **FAIL** |
| R-H2 | – | PASS | – | – | PASS |
| R-H3 | PASS (closed lessons) | **FAIL** | – | – | **FAIL** |
| R-H4 | **FAIL** | N/A | (improvement 1) | – | **FAIL** |
| R-H5 | PASS | N/A | (not a repeat of F8) | PASS | PASS |
| R-H6 | – | PASS | – | PASS | PASS |
| R-H7 | – | PASS | – | – | PASS |
| R-H8 | – | **FAIL** | – | **FAIL** | **FAIL** |
| R-H9 | PASS | N/A | – | – | PASS |
| R-H10 | – | N/A | – | **FAIL** | **FAIL** |
| R-H11 | PASS | PASS | PASS | – | PASS |
| R-H12 | (flag) | N/A | **FAIL** | – | **FAIL** |
| R-H13 | – | N/A | – | N/A (pre-run) | N/A |
| R-H14 | PASS | PASS | PASS | PASS | PASS |
| R-S1 | N/A | PASS | PASS | – | PASS |
| R-S2 | N/A | PASS | FAIL (soft) | – | FAIL (soft; one part elevated to fix 4) |
| R-S3 | N/A | PASS | – | PASS | PASS |

## 3. Required fixes (deduplicated, numbered, each tagged with its source)

1. **Rate and schedule of the state** [Closed R-H4; Knowledge improvement 1]. In "States and indexing", state that $\theta_k$ comes from published SOAP at the tuned rate (CE 0.025, F1c; MSE 0.015, preliminary, for later states) with linear decay over $K=600$. Add `YLR=0.025` and the horizon to the smoke, pilot and N=2048 commands. `a1s1.py` prints both in its provenance block and fails if either is unset, so it cannot fall back to `stepgap.py`'s default of 0.02.
2. **Naming of $d^*$** [Theory R-H1, fix 1]. $d^*$ is the lowest-$L_D$ candidate over all starts (interior and edge, inside $\hat\rho_D>1$), and only if that candidate passes its check. A passing candidate with higher $L_D$ than another feasible candidate is "a KKT point (not $d^*$)". If $\hat\rho_D(d_{\rm SOAP})>1$ and $L_D(\theta+d^*)>L_D(\theta+d_{\rm SOAP})$, the candidate is relabelled "lowest found (stand-in)".
3. **Branch (b)** [Theory R-H1, fix 2; Knowledge R-S2, first point]. "Beats" is measured on $F$. Branch (b) reads "SOAP is near the best step" only when the sufficiency verdict is "sufficient". Otherwise it reads "D insufficient", and the work stops as in item 8.
4. **The sufficiency criterion** [Knowledge R-S2, third point; elevated by the active admin, see §4 conflict 4]. Criterion (ii) currently compares a loss with a decrease. Restate it as: the decrease on $D$, $L_D(\theta)-L_D(\theta+d^*)$, is within 10% of the decrease on $F$.
5. **The aggregate constraint check** [Theory R-H3, fix 3].
   - Replace the claim that $\nabla g$ is exactly a convex combination of the $\nabla r_u$: that holds only as $K_{\rm rt}\to\infty$; at finite $K_{\rm rt}$ there are zero-sum amplitude terms and jumps where the window maximum switches.
   - The residual must pass with $\nabla\hat g$ at both $K_{\rm rt}=24$ and $32$ at the same point.
   - Report the cosine between the two gradients.
   - Otherwise the candidate is a stand-in.
6. **Cost and the over-budget rule** [Theory R-H8, fix 4; Active R-H8].
   - Recompute the wall time from the contract's own per-$\hat\rho$ figure: pilot about 38–77 h including N=2048; 7 states about 270–540 single-GPU hours.
   - Delete the unilateral cut to 2 starts. If the smoke test projects more than 6 h, the pilot does not start, and the projection goes to the owner with the run-mode question.
7. **The smoke test runs the pilot's code path** [Active R-H10; Theory improvement 6].
   - Run it at $K_{\rm rt}=24$, with the $K_{\rm rt}=32$ verification, all 4 starts, the interior and edge branches, and the gradient through the envelope fit.
   - Reduce only N and the iteration counts.
   - It reports the time per $\hat\rho$ with and without the gradient, the peak GPU memory, and the projected pilot time.
8. **Run mode for the pilot, and its exact commands** [Active R-H10, R-H13; reopens v1 active fix A3].
   - The pilot's run mode is the owner's decision at the corrected cost.
   - If it is an interactive allocation, the contract needs:
     - L-BFGS state checkpointed in the output folder and resumable across 4-hour allocations, or one start per locked unit;
     - `check_repro.sh` run in each allocation, with the GPU-type rule already in the Compute section.
   - Write out the exact N=2048 command.
9. **Logs** [Knowledge R-H12, fix 1; Closed soft note].
   - Name the output directory (`$SCRATCH/hn_logs/bso_A1s1_<label>/`).
   - `a1s1.py`, or a wrapper as in `sweep0b.sh`, writes there:
     - the full log;
     - a JSON of every reported number;
     - `provenance.txt` with start and end blocks.
   - The smoke and pilot commands redirect into it.
10. **Dependencies and the root-test port** [Knowledge R-H12, fix 2, and improvement 2; Theory T1 / autograd requirement].
    - The md5 list is every local file imported at run time, including `diag.py`.
    - `rootR.py` is a torch port of `tf_check.py` `radius`, validated against `radius` on the same coefficients, with that check logged. It does not import `tf_check.py`. The other option in knowledge fix 2 (importing it and adding its md5) is not viable:
      - `radius` is numpy, so it cannot carry the gradient that the edge solve needs;
      - `tf_check.py` sets float64 as the default dtype at import, which would change the float32 SOAP trajectory to $\theta_{150}$ that F1c and `check_repro.sh` validate.
11. **Lookups section** [WORKER_GUIDE §4; Active]. Add the four-line section:
    - **Theory relied on:** BEST_STEP Theorems 5, 6.1, 8.1–8.2, §5.1 (ties) and §8 (sufficiency not proved), with hypotheses checked; no new mathematics submitted.
    - **Facts used, with labels:** F1c; F2, F6 and F8, preliminary. **Facts to be produced:** the SOAP facts for `knowledge/inbox/` and the method facts for `active/inbox/`.
    - **Tried before:** F8 `lbmin`, F2 `edge_rt`, OH6, C6, C8, A2, A6, with what differs and why it can change the answer.
    - **Movement history checked:** A1 has none; no stuck loop.

## 4. Conflicts between admins, and how they are resolved

1. **R-H1: closed PASS against theory FAIL.** The closed admin scored the closed-lesson part (no stand-in called "best"). The theory admin found a separate defect: a KKT check is necessary only (BEST_STEP §8), so a passing, non-lowest candidate would be named $d^*$. The two do not contradict each other. Per the rubric, any hard FAIL blocks ("a finding you would excuse is still a finding"). **Resolved: FAIL stands.**
2. **R-H3: closed PASS against theory FAIL.** The same pattern. Closed checked that the linearised R is not used as R; theory found the false convex-combination claim. **Resolved: FAIL stands.**
3. **The tuned rate: closed hard FAIL (R-H4) against knowledge non-blocking improvement.** The rubric assigns R-H4 to the closed admin, and a hard FAIL there blocks. The theory prediction already assumes rate 0.025, so the fix also keeps that prediction valid. **Resolved: required (fix 1), merged with knowledge's horizon point.**
4. **The sufficiency criterion: knowledge soft (R-S2) against theory fix 2, which relies on the sufficiency verdict.** Once branch (b) is read through the sufficiency verdict (theory), an ill-defined criterion decides a hard-item reading (R-H1). It also makes the produced fact incorrect, which falls under the knowledge admin's own charter question ("will the facts it produces be correct"). **Resolved: elevated to required (fix 4).** The owner may overrule this, since R-S2 is soft by the rubric.
5. **Over budget: the contract cuts to 2 starts against theory's "goes to the owner".** A change in the size of a run needs the owner's yes (charter §6 compute; global rule). **Resolved: the theory reading (fix 6).**
6. **Knowledge fix 2 offered two options; one is not viable.** It conflicts with the gradient the theory-accepted edge solve requires, and with the validated float32 state (knowledge improvement 2). **Resolved: the port option only (fix 10).**
7. **Stage-2 consequence drawn from one state.** Closed and knowledge both flag it as non-blocking, so they agree. It is kept non-blocking (N1).

No conflict remains that the charter cannot resolve.

## 5. Non-blocking improvements (deduplicated)

- **N1** [Closed R-H11; Knowledge 6]. Mark "Effect on stage 2" provisional until seeds 6 and 7 at that state.
- **N2** [Closed R-H5]. Add F2 `edge_rt` (order 8, batch only, rate 0.02) to the Repeat check, with what differs.
- **N3** [Theory improvements 1–2]. Write $g=1/\hat\rho_D\approx\max_u r_u$, not "=". On a retracted point $\hat g=1-\varepsilon_R$. Report the Euler defect and $\nu_{\rm LS}$ alongside $\nu$.
- **N4** [Theory improvement 3; Knowledge R-S2, second point]. Branch (d): the loss spread suggests solver failure but cannot decide it. Use item 5's run-off diagnostic.
- **N5** [Theory improvements 4, 5, 7]. Fix the remaining choices as stated parameters:
  - the estimator's window, the max-window width 8, the 1e-300 floor and LayerNorm ε;
  - how often $\hat\rho$ is evaluated along the interior runs;
  - say that the `lbmin` start is the radial projection onto the linearised edge.
- **N6** [Knowledge improvements 3–4]. Record in `provenance.txt`:
  - the data seeds of $D$, $D'$ and $F$, whether $D\subset D'$, and that $F$ is disjoint from both and from the training stream;
  - host, GPU type and Shifter image digest.
- **N7** [Knowledge improvements 5, 7; Active R-H5].
  - Say that F8's 107 is at another state (rate 0.02).
  - Route the outputs: SOAP facts ($\hat\rho$ of $d_{\rm SOAP}$, SOAP's fraction of the decrease) to `knowledge/inbox/`; solver and sufficiency facts to `active/inbox/`.
  - Save `lbmin`'s fresh-set decrease at this state as a preliminary F8-type fact, so that A6 does not rerun that cell.
- **N8** [Active]. The N=2048 sufficiency rerun may start from the N=1024 solution in addition to the 4 starts. This lowers its cost; owner question 2 covers whether to run it at all before the N=1024 results are read.

## 6. Actions for the active admin and the main agent (not contract fixes)

- **Active-admin merge into `active/A1_reference_and_ladder.md`:**
  - record the MALA cross-check as a pending item that needs its own contract (criterion: Theorem 5.2 on $\mathbb E_{\mu_\beta}J$ and on the outputs; (U) fails under ties, §5.1);
  - correct the stale line in the "Stage 0b" section ("Not yet run; needs the owner's go-ahead"), which contradicts the file's header ("Stage 0b done (knowledge F1c…)");
  - record that OH4 against A1 stage 3 (CAL6) must be decided before the stage-3 contract.
- **Main agent:**
  - record this verdict in the A1 file under the v2 contract and in `AUDIT_LOG.md`;
  - STATUS.json A1: status `contract_pending_audit` → back to the worker for v3;
  - the baseline's `source` cites F1b, which F1c supersedes;
  - include the A6 coordination (N7) in A6's brief when it is written.
- **v3 routing:** a v3 without the Lookups section is returned before audit (WORKER_GUIDE §4).

## 7. Questions only the owner can decide

1. **Run mode for the pilot.** At the corrected cost (1.2e16 flops, about 38–77 h), run it on one login node, where it holds the single run lock for about 2–3 days, or in interactive Slurm allocations of at most 4 h, resumable? If Slurm, which account?
2. **Order of the pilot.** Should the cheap parts run first and the edge solves only after you see them? The cheap parts are SOAP's own root-test radius, the 4 starts and the interior solves: about 1e14 flops, about an hour.
3. **4 GPUs against the single lock.** If Slurm, may one locked run use the node's 4 GPUs, for example 4 starts or 4 states at once (USER_RULES A9 against charter §9)?
4. **The remaining 7 states** cost about 8.4e16 flops, about 270–540 single-GPU hours (about 70–135 h on one 4-GPU node). Should all 7 go ahead after the pilot, or fewer?
5. **The disclosed tolerances.** Do you approve sufficiency 5%/10% (criterion (ii) as restated in fix 4), $\hat\rho$ stability 5%, $\varepsilon_R=10^{-3}$, interior gradient $10^{-4}$, edge residual 0.1, the N cap of 2048, and iteration caps of 300/150? And do you accept elevating the sufficiency wording (fix 4) from soft to required?
