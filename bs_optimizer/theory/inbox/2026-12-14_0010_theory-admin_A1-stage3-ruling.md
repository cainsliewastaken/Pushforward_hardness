# Theory ruling: do DERIV S2/S4 + S5COMMON cover A1 stage 3? (job 20261214-000417_A1_followup_2305, HEAD 103613e)

Unaudited. No run, no GPU. Request: `closed/inbox/2026-12-14_0000_propose-next_closed.md`, Follow-up items (a)–(d). All measured numbers below are preliminary (1 seed, CE, stand-ins).

## Ruling
**No: DERIV S2/S4 + S5COMMON do not cover A1 stage 3. No pending decision needs what remains (R-H00).** So no stage-3 contract is written now; A1 goes on hold with a machine trigger, and OH4's settle condition moves to OH4's own entry.

What the two named items are:
- DERIV S2 is a derivation. Its identity (information, operator, cross) is already in `theory/THEORY.md` Proposition 5.3 and Proposition 5.5(2). It measures nothing.
- DERIV S4 is a per-flop objective on Φ₁ (order 1; order k only as a line correction). Its contract says M-op's diagonal arm does not settle OH4.
- S5COMMON (rev 1.4) reads real-loss pair differences of S, D3, D4 and D6 at four CE states, seed 5. It has no diagonal-model arm, no series ladder and no reference step. Its readout has not finished (`s5c_readout13_ce_s5`, exit=6); the ruling does not depend on it.

| Item | Covered? | Needed by a pending decision? |
|---|---|---|
| (a) OH4 settle: diagonal against coupled one-step, several states, both losses, 3 seeds, logs | not covered | no |
| (b) F19: do orders 2–3 change the rung at θ_150 | not covered | no |
| (c) other undecided comparisons of F18/F19 | not covered | no |
| (d) stage 3 itself | partly given by F20 and F19; the rest not covered | no |

## (a) OH4
- Not covered: neither item predicts a decrease with a diagonal (weight-basis) G and compares it with the measured one.
- Theory: the diagonal model is a truncation of G (it drops the coupling). No statement says it is accurate, and the difference from the coupled Φ₁ is a computation, not a theory question. A result would be a fact about a truncation (charter §2).
- No pending decision uses a diagonal model's predicted decrease to choose a step: DERIV S4 and S5COMMON take G products with the full coupling, and S5COMMON decides on the real loss. D6's diagonal transport term is judged by D6's own real-loss readings, not by OH4. OH2's missing part is a coupled stability prediction, a different object.
- Further evidence already recorded, not the settle condition: BESTGAIN's diagonal stand-in disagrees at all five states (1 seed; ON_HOLD OH4 cross-reference).

## (b) F19, orders 2–3
- Not covered: nothing in DERIV or S5COMMON minimises Φ₂ or Φ₃.
- The theory does not give the minimiser of Φ_n without solving for it. F19's rungs did not move because the solves accepted no step from d_(1), on the edge and not converged along it (tangential ratio 0.582). That is a solver result, not evidence that orders 2–3 agree with order 1.
- No signed or drafted design takes a direction of order above 1. A rerun would also need an edge-aware solver, which is blocked and never ran. It would be needed if a design proposed an order-2 or higher direction (§10.2 item 6 and its template keep the order-1 direction).

## (c) F18/F19 comparisons
- Not covered: S5COMMON compares other steps, at the saved states, and reads no solver end point.
- Undecided: SOAP's decrease on F over the lowest point's (F18, 0.0032); SOAP's decrease on D, 2.97e-6 (F18); F19's ladder decreases and its ratio 0.0036. The facts record no SE over F. Under the current §8(d) there is no default nat floor, so the old "below the floor" reading is replaced by "not resolvable without an SE"; the verdict stays "indeterminate".
- No decision rests on them: the design choice is read from S5COMMON's own paired differences with SE. These stay as readouts.

## (d) Stage 3 (A1 plan item 4)
Already given:
- **Information and operator split** (F20, θ_150 and θ_500): I 0.0636 / 0.0193, O 0.0011 / 0.0028 nats; memory share 0.954. O at θ_150 is undetermined in sign; corner c is not a G⁺ solve.
- **SOAP's fraction** (stand-ins only): its step lowers F by 3.2356e-4 / 8.715e-4 (F20), against 0.06659 / 0.02314 for corner d at its line optimum; at θ_150 against the F18 and F19 points, ratios 0.0032 and 0.0036.
- **Which order predicts SOAP's decrease**: state-dependent. θ_500: Φ₁ misses the loss by 8.0e-6 against a decrease on D of 6.56e-4 (F20), about 1%. θ_150: the decrease on D is only 2.97e-6, while Φ_n misses by 3.21e-4 (n=1), 3.20e-6 (n=2), 1.26e-6 (n=3), 1.30e-7 (n=4) (F19), so order 4 is the first within 5% of it.

Remains:
- the fraction of a converged reference's decrease. No d* exists (F18 INCONCLUSIVE), and the batch best step is never computed (BEST_STEP §0);
- the order part against such a reference (only the stand-in difference 0.01066 exists);
- a clean operator part (corner c redone with m projected on range(G));
- more states and seeds. MSE is P5, on the owner's hold, and is not asked for here. C10 stays closed.

Why none is pending: F20's use (information first) already fed P3; DERIV S4 ranks designs by its own one-step objective and S5's paired differences; operator estimators are DERIV S3-op/M-op.

## Records to change (not theory's files)
- **A1:** `blocked_on` ("ruling: …") is answered and has to be cleared, or restated, by whoever can edit the task record. Proposed: HELD, revive trigger `task DERIV state DONE`. At that point, check whether the chosen update needs a direction of order above 1, a diagonal model's prediction, or SOAP's fraction of a reference. If none, A1 stays held.
- **OH4:** its settle condition no longer goes "as an A1 stage-3 extension". It stands on its own: the same validation at several states, both losses, 3 seeds, logs saved, to be run when a contract uses a diagonal model's predicted decrease or stability to choose a step.

FOLLOW-UP: A1 -> trigger: task DERIV state DONE
TRIGGER: task DERIV state DONE

## Follow-up (closed role, job 20261214-001012_OH4_followup_3d2b, HEAD 28d4b59): OH4-settle-place

Unaudited by any other role. No run, no GPU. Nothing reopened or closed; OH4 stays on hold. This answers the request and is the closed role's delta audit of the changed on-hold condition.

**Verdict: accepted, with the wording below.** A1 stage 3 was only the place where OH4's settlement was to be done (`active/ON_HOLD_2026-11-28.md` #oh4, cross-reference). Moving it does not change what would settle OH4, and it is not a directory move (R-H14 N/A). The settle condition keeps its full content, which the short wording of the request must not drop:

- **Settles when:** the same validation is run at several states, both losses, 3 seeds, with logs saved, comparing the diagonal and full-coupled models at orders n = 1, 2, … (the detail under "Notes from the closed admin", OH4 item 5, stays).
- **Run when:** a contract uses a diagonal model's predicted decrease or stability to choose a step. It stands on its own and is no longer an A1 stage-3 extension.

Two files still say "A1 stage-3 extension" and are outside this job's write set, so each gets a routed request: `closed/INDEX.md` (OH4 line, closed role) and `active/ON_HOLD_2026-11-28.md` (OH4 cross-references, active role). The row in `closed/FOLLOWUP_2026-12-01.md` is a dated review record and is not rewritten.

FOLLOW-UP: OH4-settle-place -> answered: bs_optimizer/theory/inbox/2026-12-14_0010_theory-admin_A1-stage3-ruling.md
