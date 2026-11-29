# A1 stage 1b, contract v3: consolidated four-admin verdict (active admin, 2026-11-28)

**Contract:** `active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md`, md5 75be2b1b7e27eea15f9ce8dc6ab55a7a.
**Predictions:** `active/inbox/2026-11-28_2430_worker_A1-stage1b-predictions-v3.md`, md5 c24a892894da9eecec3a8afa121d8db0, committed in 3b224df.
**H1:** merged as `theory/H1_removable_sources.md`, md5 **f2788f61dc4899e21a583f968982b9e4**, read on Perlmutter at HEAD 783445d. The md5s of the contract and the predictions file were also verified.

**Inputs consolidated:**
- `s1b_v3_theory.md`, md5 8a709cb4…;
- `s1b_v3_knowledge.md`, md5 1d0efc83…;
- `s1b_v2_closed.md`: a PASS. v3 changed only the items in the contract's summary; closed's N-a is applied there, in §4: "§3.3–3.6 and the §5 G′ test";
- the active delta audit below (against `s1b_v2_active.md`).

**Auditor:** active admin, calibrated this session (CAL20, CAL23, CAL14). Read-only.

```
OVERALL VERDICT: PASS. All four admins pass, with no conflict between them.
Phase B still needs the owner's yes, and the owner's decisions below come first.
```

## Verdicts

| Admin | Verdict | Basis |
|---|---|---|
| Theory | **PASS** (H1 v3 mergeable and merged; contract B1–B4 fixed) | `s1b_v3_theory.md`: R-H0, R-H1, R-H2, R-H2a, R-H2b, R-H3, R-H6, R-H7, R-H8, R-H11 and R-H14 pass. Non-blocking notes n1 and n2, and the pcg2 note |
| Knowledge | **PASS** | `s1b_v3_knowledge.md`: fixes 1 and 2 and K1 fixed; R-H2, R-H11, R-H12, R-H14 and R-S1 pass; the pins checked. Notes 1 and 2 |
| Closed | **PASS** (v2 delta; v3 touches no closed item except N-a, which is now applied) | `s1b_v2_closed.md`: R-H0, R-H1, R-H3, R-H4, R-H5, R-H11 and R-H14 pass; C9 not reopened |
| Active | **PASS** (delta against `s1b_v2_active.md`) | below |

**Conflicts:** none. Two items need reconciling:
- **The YH1MD5 timing.** Knowledge, writing before the merge, could not fill YH1MD5. Theory merged H1 afterwards, and the merged copy is now at HEAD. The value to use is f2788f61dc4899e21a583f968982b9e4, not the inbox md5 644f929f….
- **Knowledge note 2** (stale active wording). It is already done:
  - A1 lines 135 and 137, OH6 lines 104, 171 and 173, and the A1-T-rootlin title and scope were edited by the active admin on 2026-11-28;
  - `bs_optimizer/` is clean at 783445d, so the edits are committed;
  - the A1-T-rootlin title in `STATUS.json` is the main agent's and still has the old wording.

## Active delta audit (my items)

- **R-H8: FIXED, PASS.**
  - §9 now has a counting method and flops per phase: smoke about 3e12, Phase A about 2.0e14, Phase B about 1.6e15. P17 carries them.
  - The arithmetic was re-checked:
    - one forward pass is 73 728 multiply-adds per position × 32 × 1024 × 2 ≈ 4.8e9 flops;
    - one count is 2 × 512 × 1.9e10 ≈ 1.95e13;
    - Phase B is 4 × 280 × 1.3 × 9e11 ≈ 1.3e15, plus 32 one-circle counts ≈ 3e14, total ≈ 1.6e15. At 2e11 flop/s that is ≈ 2.2 h;
    - Phase A is 9 × (9e11 + 1.95e13) + 18 × 9e11 ≈ 2.0e14, about 17 min.
  - The implied throughput (2e11 flop/s, below 1a's 9e11) is stated as an assumption that the smoke test measures.
- **R-H10: FIXED, PASS.**
  - Phase A has a hard abort at 40 min (`YTMAX=2400`, with partial results labelled).
  - A smoke projection above 40 min stops Phase A and goes to the owner.
  - Phase B: owner's yes, a 3 h projection gate and a 5 h hard abort.
  - One login node, `runq.sh`, `REPRO OK` first, no Slurm.
- **R-H5: PASS.** The stale "A1 line 156" citation is corrected. The Lookups are otherwise unchanged and valid (knowledge re-checked the lines).
- **R-H0: PASS** (unchanged from v2). v3 adds the Theorem 5 row: the exact counterpart is named, it is shown unaffordable with its cost (MALA about 2.5e16 flops), and the 4-start solve is labelled a stand-in ("candidate for d*"). That satisfies the charter's §2 "Exact before estimate": an exact computation shown unaffordable, with the cost stated and the owner told.
- **R-H6, R-H13, R-H14, R-S3: PASS**, unchanged.
  - R-H14: v3 is new content, and A1-T-asym stays closed.
- **New in v3, checked:** iterates are not certified (B1).
  - Per-iterate certification is costed at about 9 h per start (36 h in all) and judged unaffordable. The owner is told in §9(d).
  - Iterates are certified at 8 points per start and at the end point; an end point that fails its count gets no name.
  - This complies with "Exact before estimate", and it goes to the owner as a decision (item 3 below).
- **Per-flop case:** not applicable. This is the stage-1 reference, not an optimizer arm. The compute is justified as stage 1 of §3.

## Before any run (main agent, not the owner)

1. Set `YH1MD5=f2788f61dc4899e21a583f968982b9e4` (the merged copy at HEAD) in the smoke, Phase A and Phase B commands. `YPREDMD5=c24a892894da9eecec3a8afa121d8db0` is already in them.
2. Write the wrapper and code (`run_a1s1b.sh`, `a1s1b.py`, `srcR.py`, `validate_srcR.py`). They get their own independent code audit before they run (USER_RULES A2). In that code, settle theory note n2: forward or central difference in the derivative acceptance; use one and state it.
3. The compute rules (owner's global rules) apply: any run on Perlmutter needs the owner's yes as those rules state it. That includes the smoke test (about 3e12 flops, under 5 min) and Phase A (about 2.0e14 flops, about 20 min, 40 min hard abort), each on one login node through `runq.sh` with no Slurm. If the project's standing permission for short login-node runs is used for these two, say so in the request.
4. Update the A1-T-rootlin title in `STATUS.json` if the main agent decides to. That file is the main agent's alone, and no admin edits it.

## Decisions the owner must make before Phase B

1. **The new tolerances in §11** (none is derived; each is the owner's choice):
   - **D stands for the data:** the ratio of the decrease on F to the decrease on D at the point within [0.9, 1.1], and |L_D − L_F| at the point within 10% of the decrease on D;
   - **E3 (edge KKT check):** residual 1e-3; ν against −∇L_D·d̄ to 1e-3;
   - **active set:** r̂_u ≥ m̂(1 − 1e-5);
   - **(S) annulus:** (1 ± 1e-4)|τ̂_u|;
   - **interior margin (E2):** m̂ ≤ 1 − 1e-3;
   - **the Phase A cap:** 40 min.
   - Already approved in 1a: the interior gradient 1e-4.
2. **The Phase B yes:**
   - about **1.6e15 flops** and about **2.2 h** expected (range 1–5 h, 5 h hard abort);
   - one login node through `runq.sh`, no Slurm, 4 starts (5 with the optional check-1 start);
   - given only after Phase A, with the request stating (a) the Phase A G′ verdicts at the attaining sources and (c) the measured projection in flops and wall time.
3. **Accepting iterate certification at 8 points per start plus the end point** (§9(d)). Certifying every iterate would cost about 9 h per start (about 36 h in all). Iterates are feasible for the tracked zeros only, and only certified end points get a name.
4. **Accepting the stand-in for the best step** (§0, §8 item 5):
   - Theorem 5 gives d* exactly, but the integral is unaffordable: in 82 144 dimensions, the MALA cross-check alone costs about 2.5e16 flops and needs its own contract.
   - The result is named "candidate for d*" from 4 local solves, never "d*".
5. **Choosing among the alternatives in §9(e):**
   - (i) run Phase B now. Per P13 (95%), D is expected to fail the "stands for the data" criterion, so the likely name is "candidate for d* on D (stand-in)";
   - (ii) the N = 2048 rerun first, so that the label can drop "on D";
   - (iii) wait for a theory ruling on any inconclusive inner-LN monodromy (P7c, about 10%; inner-LN G′ is [open] in `theory/H1_removable_sources.md` §3.5).
   - **Gap:** the contract gives no cost for alternative (ii). The Phase B request must give its flops and wall time, or the owner cannot compare the options per compute. This blocks no audit, but the request must include it.

## Non-blocking notes carried forward (for the worker and the scorers)

- **Theory n1:** evaluate the dropped-share bound at the indices the envelope actually selects (down to K/2 − 7). This bears only on whether a cross-check is labelled "meaningful".
- **Theory n2:** forward against central difference (see "Before any run", item 2).
- **Theory, pcg2:** the corrected order-24 value (0.815) is below the order-32 value (0.821), so the order-32 central value there is a choice, not a bound.
- **Knowledge note 1:** P6's range (0.19–0.20) follows order 32. The order-24 corrected values are 0.201–0.204.
- **Closed N-b:** the expected outcome is a stand-in (see decision 5).
- **Scoring after the run:** the theory admin's own predictions in `s1b_v2_theory.md` and the worker's v3 predictions are both scored. v2's P2, P4 and P6 are scored as written there.
