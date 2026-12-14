# MCOS.u1: CLOSED as a duplicate of MCOS.m1, with one limit to carry into it

Drafted by the theory expert's dispatcher fork (job 20261214-055334_MCOS.u1_draft_8984, HEAD f427d700). No run, no code. Unaudited. Revised by job 20261214-061152_MCOS.u1_revise_a718 (findings closed.1, knowledge.1, active.1: the limit section).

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
R-H0a theory: partly. Theorem 3.2 gives the transport term at one step (bs_optimizer/theory/THEORY.md:248); nothing is claimed about more than one step (bs_optimizer/theory/THEORY.md:9).
R-H0b knowledge: partly. The split is measured and its cause is not (bs_optimizer/knowledge/facts/DF81.md:37).
R-H0c closed: not tried. No closed entry asks it.

## The answer as it stands (MCOS.m1's, not restated as a new result)
- The rise is the fall of the lag against the batch noise (bs_optimizer/theory/inbox/MCOS.m1.md:42), mostly the current gradient getting small against the noise (L43).
- The lag is not proportional to the rate (L44). That does **not** show the decay plays no part: what the trajectory would be under another schedule is a statement about many steps (BS §8), and one run with one schedule cannot separate it. The cause stays **[open]**.

## One limit MCOS.m1 does not carry (for its audit)
$a=c/S$ holds the realised batch noise of $m$ along $\bar g$. MCOS.m1's SE of $a$ (its table) is the SE from estimating $\bar g$ only; it says this scatter for $q$ (L51) but not for $a$. The saved jackknife SE of $S$ gives it. To first order ${\rm SE}_S^2=4\,\bar g^\top C\bar g/n$, with $C$ the noise covariance of one group of 32 sequences (one batch) and $n=96$ groups, so
$${\rm sd}(a)^2=\frac{S_2\,n\,{\rm SE}_S^2}{4S^2},\qquad S_2=0.05263$$
**[truncation: first order; $C$ at $\theta_k$ for all past states, as in MCOS.m1's $V$]**. Arithmetic on `$SCRATCH/hn_logs/bso_MCOS/ce/results.json` (md5 cf4f5dce), Euclidean:

| $k$ | 105 | 150 | 305 | 500 | 545 | 585 |
|---|---|---|---|---|---|---|
| sd($a$) | 0.033 | 0.030 | 0.031 | 0.058 | 0.070 | 0.089 |
| $(a-0.1)$ / sd($a$) | −2.4 | −2.4 | −2.6 | 0.4 | 2.0 | 4.3 |

Since $a_{\rm past}=(a-0.1)/0.9$, the second row is $a_{\rm past}$ in units of its own standard deviation. With MCOS.m1's SE from estimating $\bar g$ added in quadrature, the last two entries are 1.9 and 3.6.
- The late positive past share (MCOS.m1 L45) is away from zero at $k=585$, marginal at 545 (about 2 sd) and not resolved from zero at 500.
- The lag along $\bar g$, $(1-a)^2S$, is computed from $a$ and $S$. The noise of $m$ gives it a relative sd of about $2\,{\rm sd}(a)/|1-a|$: 6–7 % at $k=105$–305, 13 % at 500, 18 % at 545, 35 % at 585. So MCOS.m1's factor 60 from 105 to 585 is rough at the late end, and resolved as a large fall.
- MCOS.m1 L44 says $S$ has no recorded SE. It has one (the EST lines of `$SCRATCH/hn_logs/node/mcos_ce.log`; `results.json`).

So this limit weakens MCOS.m1's late past share at $k=500$ (and leaves 545 marginal); its other readings stand. No number here decides anything, and no run is asked.

## Done means
This note is signed; MCOS.u1 closes as a duplicate of MCOS.m1. No prediction is owed. Nothing is merged into THEORY.md from this note; the items above go into MCOS.m1's merge text if its auditors take them.

## Lookups
Theory relied on: Theorem 3.2. Output read: `$SCRATCH/hn_logs/node/mcos_ce.log`, `$SCRATCH/hn_logs/bso_MCOS/ce/results.json`; `bench/mcos.py` (the estimators). Precedent: Tb.u3 closed as a duplicate of Tb.u5 (`bs_optimizer/theory/inbox/Tb.u3.md`). Movement history: first pass of this task.
