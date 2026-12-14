# MCOS.u1: CLOSED as a duplicate of MCOS.m1, with one limit to carry into it

Drafted by the theory expert's dispatcher fork (job 20261214-055334_MCOS.u1_draft_8984, HEAD f427d700). No run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

Labels: 1 seed (5), CE, published SOAP's trajectory, 6 states, single problem, preliminary. Published SOAP is where the states come from; it is not a bar.

## The duplicate
MCOS.u1 is difference 1 of `bs_optimizer/records/facts/mcos_ce.json`. MCOS.m1 (`bs_optimizer/theory/inbox/MCOS.m1.md`, opened by the miss `rhoE_585`, unaudited) asks the same: why the noise share rises, and whether the rate decay is the cause. Same saved output, same identity $E=Q+(1-a)^2S$. MCOS.m1 was drafted first, so it carries the question. This task adds no statement and no derivation.

## Decision (R-H00)
Next decision: whether this task calls for a measurement or a design change of its own, apart from MCOS.m1.
Precision: yes or no.
Effort: small (nothing to run).
Result: **no.** MCOS.m1's result (not run) and its revive triggers apply; this task has none of its own. If MCOS.m1 is withdrawn or fails audit for a reason other than a repair of its text, this question reopens under MCOS.u1.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 3.2 gives the transport term at one step (bs_optimizer/theory/THEORY.md:248); nothing is proved about more than one step (bs_optimizer/theory/THEORY.md:899).
R-H0b knowledge: partly. The split is measured and its cause is not (bs_optimizer/knowledge/facts/DF81.md:37).
R-H0c closed: not tried. No closed entry asks it.

## The answer as it stands (MCOS.m1's, not restated as a new result)
- The rise is the fall of the lag against the batch noise (bs_optimizer/theory/inbox/MCOS.m1.md:42), mostly the current gradient getting small against the noise (L43).
- The lag is not proportional to the rate (L44). That does **not** show the decay plays no part: what the trajectory would be under another schedule is a statement about many steps (BS §8), and one run with one schedule cannot separate it. The cause stays **[open]**.

## One limit MCOS.m1 does not carry (for its audit)
$a=c/S$ holds the realised batch noise of $m$ along $\bar g$. MCOS.m1's SE of $a$ (its table) is the SE from estimating $\bar g$ only; it says this scatter for $q$ (L51) but not for $a$. The noise of $m$ along $\bar g$ is not in `results.json`.
**[reading, not proved]** If its variance is of the order $V/r_{\rm eff}$ ($r_{\rm eff}\approx88$), the standard deviation of $a$ is about 0.05, 0.06, 0.08, 0.12, 0.14, 0.21 at $k$ = 105, 150, 305, 500, 545, 585 (arithmetic from the printed $V$, $S$, $r_{\rm eff}$; `$SCRATCH/hn_logs/node/mcos_ce.log`). On that scale:
- The late positive past share (MCOS.m1 L45: 0.03, 0.16, 0.43) is within about 2 standard deviations of zero or of the early value −0.09. It is not resolved.
- The factor 60 between the lag at 105 and at 585 is not resolved as a number: at 585 the lag is the small difference of $E/\sigma^2$ and the noise share. From 105 to 500 the split is firmer: $S/\sigma^2$ falls 5.7 times and $(1-a)^2$ 1.25 times, and from 105 to 305 it is all $S/\sigma^2$.
So MCOS.m1's item 2 holds up to $k=500$; its item 4 (a second, late part) should be read as unresolved.
No number here decides anything, and no run is asked: MCOS.m1's age-by-age measurement, if it is ever ordered, would read the noise along $\bar g$ from the group vectors.

## Done means
This note is signed; MCOS.u1 closes as a duplicate of MCOS.m1. No prediction is owed. Nothing is merged into THEORY.md from this note; the limit above goes into MCOS.m1's merge text if its auditors take it.

## Lookups
Theory relied on: Theorem 3.2. Output read: `$SCRATCH/hn_logs/node/mcos_ce.log`; `bench/mcos.py` (the estimators). Precedent: Tb.u3 closed as a duplicate of Tb.u5 (`bs_optimizer/theory/inbox/Tb.u3.md`). Movement history: first pass of this task.
