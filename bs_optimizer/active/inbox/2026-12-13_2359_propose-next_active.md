# LSORD rev 5: the MSE leg, decided from `lsord_mse`'s saved output; the CE leg is task LSORD.u3

Proposer: active role (dispatcher jobs 20261214-000106_LSORD_draft_97f4, 004120 (rev 2), 045745 (rev 3), 061152 (rev 4), 062724 (rev 5: `## Lookups` added and two theory line numbers updated; no rule, number or verdict changed)). Unsigned draft for audit. No run and no code. Rev 3 (commit b5f1fcbc, md5 5ae6957913da717b90930fc18e4a5ed2) holds the arms, checks and rule under which `lsord_mse` is read; they are not changed here.

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
So every order here is a truncation, a design choice of the scale rule, never the best step; one step is read and nothing is said about end loss.

## Decision (R-H00)
- Next decision this changes: whether designs on squared error keep the order-1 line scale or raise it to order 2 (or 4, 8), by Proposition 5.13's test. Read from saved output: keep order 1.
- Precision: per state, the sign at 2 SE of Δ_k − (1+δ_k)·Δ_1 (Δ_k = one-step decrease on the scoring set at the order-k line scale; δ_k = extra step cost of order k over order 1 as a fraction). 1 seed, preliminary.
- Effort: small, because the output exists and is scored; no run, no code.
- Stop: the MSE verdict below. The cross-entropy decision is not taken here.

## Needed? (R-H0)
- R-H0a theory: PARTLY. Proposition 5.13 gives the rule (`theory/THEORY.md:709`) and Theorem 2.6 the order-k model (`theory/THEORY.md:177`); the shortfall by order that the rule needs is listed open (§9 O4-a, `theory/THEORY.md:923`).
- R-H0b knowledge: MEASURED on squared error (`knowledge/facts/DF69.md:6`, from `lsord_mse`).
- R-H0c closed: not tried. OH1 (`closed/INDEX.md:16`) compared order-k arms by end loss, not the order of one step's scale. LSORD.u1 (`closed/INDEX.md:37`, on hold) is the several-step MSE cause, a different question.

## Why rev 4: `lsord_ce` exit 8
- `$SCRATCH/hn_logs/node/lsord_ce.log`: check E1 at a2 k = 60 reproduced η* at rel 0 and read the U check (rebuilt u against the saved u_taken) at 6.21e-06 against rev 3's 1e-6; exit 8 before any arm. No CE scale or decrease exists (`records/facts/lsord_ce.json`).
- Cause: rev 3 applied 1e-6 to every CE state. The a2 states are fixed-gain ("const") states, whose recorded U difference on the GPU is 6.23e-06 (k = 60) and 3.06e-06 (k = 100), within BGPRIOR's signed const-arm level 1e-4 (`knowledge/facts/DF79.md:16`). So no a2 state could pass rev 3's level. DF79's reason for the difference is a labelled estimate, not read on the GPU.
- The fix is a check level by the state's gain rule and a rerun under a new label. The CE difference's record opened task LSORD.u3 for exactly this (`records/facts/lsord_ce.json`; draft `theory/inbox/LSORD.u3.md`, label `lsord_ce_r2`). So this task does not plan the same rerun: LSORD.u3 carries the CE contrast, its predictions and its verdict. Nothing about CE is decided or closed here, and R23 (a)'s CE leg stays owed.

## The MSE verdict (rev 3's rule on the saved output; scored by the theory role)
- Saved output: `$SCRATCH/hn_logs/bso_LSORD/mse/lsord_mse.json` (md5 9a972385) and `lsord_mse.pt` (md5 be6b7aff); fact DF69.
- Under C-des on u_c, **keep order 1** for k = 2, 4, 8 at δ = 0 and δ = δ_k. States k = 60, 100 are cap-set with every batch the same step; k = 500 has Δ_1 not resolved positive. 4 states, 1 seed, preliminary; states of OH1 v4's trajectory, a stand-in for current designs' states.
- `lsord_mse` exited 5 (other tasks' installs changed `bench/` during the run; the files it lists have no diff, DF69). It is not rerun.
- R23 (a): under neither cap is order 2 ahead on u_c, so one step does not explain OH1 v2's end losses; it stays open (LSORD.u1). R23 (b) stays REQUESTED.

## Cost and runs
None.

## Done means
The MSE verdict is recorded as decided from the saved output; the two CE predictions of LSORD_theory.md for label `lsord_ce` are not scored (the run made no reading); CE is LSORD.u3's.

## Lookups
- Theory relied on (no new mathematics submitted): Theorem 2.6 (`theory/THEORY.md:177`; squared error, the order-k line model and the radius along u, hypotheses met on the MSE leg); Proposition 5.13 (`theory/THEORY.md:709`; one-step per-flop test of an order raise); §8(d) resolvability (`theory/THEORY.md:881`); the cap is the edge of R (§6, Theorem 6.1), with ρ̂ a labelled estimate.
- Facts used: DF69 (`knowledge/facts/DF69.md`; MSE, seed 5, 1 seed, preliminary; 4 states of OH1 v4's trajectory, a stand-in). DF79 (`knowledge/facts/DF79.md`; CE, seed 5, 1 seed, preliminary; used only for the U-check level in the CE note).
- Assets: reused, `$SCRATCH/hn_logs/bso_LSORD/mse/` (`lsord_mse.json`, `lsord_mse.pt`; ASSETS row `knowledge/ASSETS.md:183`). Produced: none.
- Tried before: OH1 (`closed/INDEX.md:16`; order-k arms compared by end loss, not one step's scale order) and LSORD.u1 (`closed/INDEX.md:37`, on hold; the several-step MSE cause, which this verdict neither meets nor closes). What differs here: the one-step per-state test of Proposition 5.13 on saved output. The CE rerun is carried by LSORD.u3 (`theory/inbox/LSORD.u3.md`), not repeated here.
- Movement history: LSORD has no `STATUS.json` entry; revs 1 to 5 of this draft; stuck loop: no.
