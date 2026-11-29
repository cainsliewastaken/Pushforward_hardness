# Active admin audit: A1 stage 1b contract v2 (2026-11-28)

**Item:** `active/inbox/2026-11-28_2400_worker_A1-stage1b-contract-v2.md`, md5 a938de923faf3385f075fbdfaeac201b (verified on Perlmutter).
**Auditor:** active admin (calibrated this session: CAL20, CAL23, CAL14, 3/3). Read-only; nothing run.
**Also read:** the pinned predictions file (md5 c3228b8a…, verified), the md5s of H1 v2 (81e0fbfe…, matches), BEST_STEP (38405903…, matches) and AUDIT_RUBRIC (b4eb247e…, matches); A1 lines 20–40 and 130–160; STATUS.json lines 8–13; ON_HOLD OH6 (lines 94–105, 169–178); A1-T-rootlin.md; closed/README.md C9; the bench file list.
**Scope:** active-admin items only. The theory, closed and knowledge admins are auditing in parallel. Their verdicts are consolidated separately; a BLOCK from any of them stands.

```
VERDICT: BLOCK (two minimal fixes: R-H8, R-H10)
```

## Items

- **R-H0: PASS.**
  - Stage 1b's question is "the lowest loss inside R at θ_150, with the edge searched". BEST_STEP answers it as a computation: the target is defined by §4 and Theorem 5, and R comes from Theorem 3 source zeros with ∇r_u by (S).
  - The contract computes it; it does not measure or estimate it. §0 gives, quantity by quantity, the exact statement and how it is computed: m̂ by Newton with certified argument-principle counts, ∇r̂_u by (S), and the constrained minimisation of L_D on {m̂<1}, judged by E1–E3.
  - The root test is a cross-check only. §4 says it never gates or blocks and never opens an estimator study (C9), and §5 says G′ is never decided by agreement with the root test.
  - Only quantities the theory does not decide are measured, each with a prediction: G′ at inner LayerNorms, (S) at a point, existence, sufficiency, whether D stands for the data, and wall time.
  - Condition: the R it uses (m̂, Ŝ ⊆ R by E1) rests on H1 v2, which is unmerged. The contract states that H1 v2 must be merged first. Its soundness is the theory admin's item.
- **R-H5: PASS, with one stale citation.**
  - A Lookups section in WORKER_GUIDE §4 form is present: theory with line numbers, facts F10–F13 marked preliminary, facts to be produced, tried before (C9, the 1a branch, l2bar, OH6, A1-T-rootlin), and movement history (STATUS.json lines 10–11; checked, they match).
  - Not a repeat: it computes a new quantity, the exact r̂, as a new fact id that does not supersede F10.
  - Stale: "A1 line 156 ('or by the root test agreeing')". A1 line 156 now reads "never by agreement with the root test", so that fix is already in. Drop the citation, or point it at line 137 (see below).
- **R-H6: PASS.**
  - This is a reference computation, not a design. Every object traces to BEST_STEP or to H1 v2.
  - The barrier schedule (μ_j, κ_j), the L-BFGS settings and the 40/κ active-set cut are labelled solver devices. The result is judged only by the exact checks E1–E3, so no underived constant enters the reported object.
  - The new tolerances (D stands for the data [0.9, 1.1] and 10%; E3 at 1e-3 and 1e-5) are sent to the owner for approval (§11), not assumed.
- **R-H8: FAIL.**
  - The predictions are numbers (P1–P17, with ranges and probabilities) and the outcome map O1–O6 is pinned by md5. That part passes.
  - The run answers a stated question that gets closer to beating SOAP: stage 1, the reference.
  - **But the cost is given in wall time only. There is no flop count** for the smoke test, Phase A or Phase B (§9 and P17). Rubric R-H8: "The cost is in flops and wall time."
  - Note for the owner's Phase B decision, not a fail: P13 puts a 95% chance on D failing to stand for the data. So the likely Phase B name is "d* on D (stand-in)". §9(d) already offers the N=2048 rerun first as an alternative, and that choice belongs to the owner.
- **R-H10: FAIL.**
  - One login node, `runq.sh`, no Slurm, `REPRO OK` first, and a smoke test of the exact command (same wrapper, small N, YPHASE=AB): all pass.
  - Phase B is gated on the owner's yes (expected about 2.2 h, 5 h hard abort), with the request contents specified in §9(a)–(d). Pass.
  - **But Phase A is called a "short login-node run" while its stated worst case is 2.5 h (§9 table), and it has no hard abort or time cap.** The smoke projection gates only Phase B ("If it projects over 3 h, Phase B does not start"). A 2.5 h login-node run is not short under the owner's compute rules.
- **R-H13: PASS.** `check_repro.sh` runs first (command 1). The wrapper aborts unless the node's log shows end/floor 1.3642, and it records `REPRO OK` in `provenance.txt` (§10).
- **R-H14: PASS.**
  - A1 stays in active/ and gets new content: v2 after the v1 audits, and R by exact source zeros after the owner's "Yes, use source zeros".
  - A1-T-asym was closed on the owner's decision (STATUS history, C9) and is not reopened. §4 forbids an estimator study.
  - No stuck loop.
- **R-S3: PASS.** One worker, one run at a time, four starts in sequence.

## Required fixes (for BLOCK), each minimal

1. **R-H8:** add a flop estimate for the smoke test, Phase A and Phase B to §9 and P17, using one counting method:
   - a forward or backward pass on D in flops;
   - × 4 for the complex passes;
   - × the counts already in the table (Newton candidates, 2 × 512 passes per certified count, 280 iterations × 1.3 × 4 starts).
2. **R-H10:** give Phase A a hard abort at the top of P17's range (40 min), and gate it on the smoke projection as Phase B is gated. Alternatively, state that a Phase A projected above the short login-node range goes to the owner for a yes first.
3. Optional, R-H5: fix the stale "A1 line 156" citation in the Lookups' "Not done by this contract".

## Active-directory fixes that are mine to make (listed now; not edited yet)

1. **A1 line 156:** no longer stale. It now says "never by agreement with the root test". No edit needed.
   - **Still stale, A1 lines 135 and 137** ("What it means for stage 1b", items 1 and 3, kept by line 154 "with r_u in place of ρ̂"):
     - line 135 still names the barrier as "$\hat\rho\ge1+\delta$" and costs it per root test;
     - line 137 says "one confirming root test each; homogeneity is approximate for the estimator, so the confirmation is required".
   - With exact r_u, homogeneity is exact (Theorem 3.1), and the confirmation is a certified count, not a root test.
   - Proposed edit: rewrite items 1 and 3 in terms of r̂_u and m̂, and mark the root-test wording void, as line 154 already does for item 2.
2. **OH6 ("R by root test"), three places in `active/ON_HOLD_2026-11-28.md`:**
   - line 104, "What would settle it: R from the series (root test)";
   - line 171, finding 1, "Settlement: R from the series by the root test along d(h), with the order as a parameter";
   - line 173, finding 3, "d* with R by the root test (A1 stage 1)".
   - Proposed edit: "R exactly from the source zeros of BEST_STEP Theorem 3 along d(h), ∇r_u by condition (S), G′ checked by residue/monodromy; the root test only as a cross-check (charter §2)". Keep the Mangasarian–Fromovitz and T1.3 text.
3. **A1-T-rootlin: title and rescope** (`active/A1-T-rootlin.md` and the matching STATUS title, which the main agent writes).
   - **Title:** from "Root-test R against the linearised R (weak fact M3; F8 depends on it)" to "The linearised edge against the exact source-zero edge (Theorem 3), here and at F2's state; did F8 stay inside R".
   - **Rescope:**
     - compare the linearised source rates with the exact r̂_u / m̂ (computed by the stage 1b `srcR.py`), not with the root test;
     - the root test only as a cross-check;
     - drop "Its order choice should follow A1-T-asym" (A1-T-asym is closed, C9);
     - change "Uses: BEST_STEP Theorem 5" to Theorem 3 and (S);
     - "What would settle it", item 2: exact source zeros along F2's steps and the θ_150 points, in place of root tests at orders 8/24/32;
     - item 3: F8's capped points checked against the exact m̂;
     - keep the blocks on F8 reuse and the `ceiling` cap, and the coordination with A6;
     - depends on stage 1b's code passing its exact-side checks (O3).
   - **"Why the theory missed":** M3 is restated against the exact edge, under R-H2b cause (1). The root-test-to-linearised ratio was an estimator comparison.
