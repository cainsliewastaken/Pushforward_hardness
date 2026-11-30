# HOUSEKEEPING_theory: delta check of theory/ edits (charter §9), brief COORD term 2, 2026-11-30

## theory_admin:tm, a separate fork that did not write the edits: delta check, 2026-11-30
RULES_AT: 1919c28 HEAD: 2ac759b FRAME_DIFF: read
- The frame changes are the CHARTER line on node 62316800 (future nodes need explicit approval) and SWARM_SETUP §0c. Neither bears on these lines.
- Scope: the uncommitted `git diff -- bs_optimizer/theory/` (ACCOUNTS.md:44, DESIGN.md:209, ESTIMATORS.md:63), and 85d82ce's MEMORY_GAIN.md lines 3, 33 and 264.
- Marks: none changed in any of the five lines. Every edit is an added parenthetical or sub-bullet; no statement text was altered.

- MEMORY_GAIN.md:3 and :33 (path fix): CONFIRMED.
  - The target `active/inbox/merged/2026-11-29_active-admin_P3-memory-estimator-rev2.2.md` exists, with md5 d1e934449fb4b72b3765844ca0150507, equal to the md5 cited at L33. The old path is gone.
  - Only the path changed.
- MEMORY_GAIN.md:264 (Prop. 6 scope note): CONFIRMED.
  - "late median 203 (q10 49, q90 923)" is verbatim from OH1v4_theory.md `SCORED: oh1v4_ce_a1_s5_Neff`.
  - The logged quantity is Prop. 6's own definition: `bench/oh1.py:254` `Neff=vhat / vp`, i.e. N_eff := v/v_pool.
  - Its labels (plug-in, 1 seed, preliminary) are present. R-H0p: sound; the proposition is untouched.
- ACCOUNTS.md:44 (citation correction): CONFIRMED.
  - STATUS.json direction OH1 `next` reads "superseded by the OH1v4 entry (derived gain, MEMORY_GAIN); OH1-r3 RUN lines are not to be run".
  - `active/inbox/2026-11-30_OH1-v4-rev3.1.md` exists (STATUS OH1v4 `file`).
  - The note correctly defers the account's re-assessment; it makes no new claim.
- DESIGN.md:209 (radius-on-the-batch scope note): FIX (text). The numbers mostly check against knowledge/soap/FACTS.md F21 (lines 519–531):
  - k32 batch-only out: 1 (SOAP's step) + 12 (GN direction) = 13 of 40 MSE points, and CE out 0;
  - 1 seed, preliminary.
  - But "up to 76×" is not F21's batch-only k32 value. That is 75.84× ("MSE, GN direction … k32 (batch) 4.867, 75.84, out 12"); 76.49× is k24's.
  - The note also drops F21's split: "along SOAP's step … max 4.53 (1 of 20 points out) … along the Gauss–Newton direction it reaches 75.84× (12 of 20 out), at the early states (k = 10, 50, 150)". That split is the scope that matters for the design's step.
  - "OH1 v4's MSE leg caps at a held-out pool" describes a run not yet made: STATUS OH1v4_MSE is `approved_to_run`.
  - R-H0p: sound ("as estimates" keeps it off the exact statement, which BEST_STEP line 40 supports).
- ESTIMATORS.md:63 (E5 scope note): FIX (label; R-H2: a model-relative number given as a measurement).
  - QUOTE (the note): "a first measurement of the seen-against-fresh gap, as one-step decreases at CE θ_500 for K = 8–32 seen batches: about 0.4–0.5 of the fresh law (1 seed, 2 states, preliminary)".
  - The source, P7_theory.md `SCORED: p7_item3_shape`, gives "θ_500 at K = 8–32, about 0.4–0.5 of the fresh law". There is no measured fresh K-batch curve in `bso_P7_item3/out/results.json`, only fresh K = 1 (mean 1.818e-3, 16 draws) and the full-data corner b.
  - Against E6's fresh-law curve [truncation: order 1, O4 scale, isotropic noise] with the fresh-law r ≈ 12 of `SCORED: p7_item3_r`, the seen decreases 4.90/4.96/6.62e-3 (K = 8/16/32) are 0.52/0.37/0.38 of that curve. So the 0.4–0.5 is relative to E6's model, not to a measured fresh law.
  - It holds at θ_500 only (1 state), not "2 states".
  - The directly measured ratio is seen I_32 against the fresh full-data corner b: 0.00662/0.01709 = 0.39 at θ_500 and 0.0496/0.0690 = 0.72 at θ_150 (results.json `seen_I32_vs_fresh_b`).
FIX:
1. ESTIMATORS.md:63: replace "about 0.4–0.5 of the fresh law (1 seed, 2 states, preliminary)" with "about 0.4–0.5 of E6's fresh-law curve at r ≈ 12 [truncation: E6], at θ_500 only; measured directly, seen I_32 ÷ fresh full-data corner b = 0.39 (θ_500) and 0.72 (θ_150) (1 seed, CE, preliminary)".
2. DESIGN.md:209: "up to 76×" → "up to 75.84× (k32)". Add: "12 of the 13 along the order-1 GN direction at early states (k = 10, 50, 150); along SOAP's step 1 of 20, max 4.53×". Change "caps at a held-out pool instead" → "is signed to cap at a held-out pool instead (not yet run)".
Both are text-only; they confirm against the diff with no re-audit. ACCOUNTS.md:44 and 85d82ce's MEMORY_GAIN lines stand as CONFIRMED.
SIGN gate=HOUSEKEEPING role=theory rule=DELTA verdict=FIX by=theory_admin:tm

## theory_admin:tm checker fork, text-only confirmation of the 2 fixes (SWARM_SETUP §2a), 2026-11-30
RULES_AT: 1919c28 HEAD: c94a04a FRAME_DIFF: read
- **Diff scope.** The uncommitted `git diff -- bs_optimizer/theory/` touches only 3 lines: ACCOUNTS.md:44 (already confirmed, unchanged since), DESIGN.md:209 and ESTIMATORS.md:63. No other line changed, and no mark changed.
- **FIX 1, ESTIMATORS.md:63.** The note now reads "about 0.4–0.5 of E6's fresh-law curve at r ≈ 12 [truncation: E6], at θ_500 only; measured directly, seen I_32 ÷ fresh full-data corner b = 0.39 (θ_500) and 0.72 (θ_150) (1 seed, CE, preliminary)". This matches the item.
  - 0.39 is 0.00662/0.01709 and 0.72 is 0.0496/0.0690, from results.json `seen_I32_vs_fresh_b`.
  - r ≈ 12 is from `SCORED: p7_item3_r`.
- **FIX 2, DESIGN.md:209.** "up to 75.84× (k32)", "12 of the 13 along the order-1 GN direction at early states (k = 10, 50, 150)", "along SOAP's step 1 of 20, max 4.53×" and "is signed to cap at a held-out pool instead (not yet run)" all match the item. The numbers are verbatim from F21 (FACTS.md lines 525, 531).
CONFIRMED
SIGN gate=HOUSEKEEPING role=theory rule=DELTA verdict=CONFIRMED by=theory_admin:tm
