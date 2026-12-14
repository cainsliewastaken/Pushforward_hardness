# MCOS.u2: why SOAP's first moment holds so little of the current mean gradient at k = 105 to 305

Drafted by the theory expert's dispatcher fork (job 20261214-055334_MCOS.u2_draft_c895, HEAD f427d700); revised after audit (job 20261214-062256_MCOS.u2_revise_9c30, HEAD 6d99844c). Difference 2 of `bs_optimizer/records/facts/mcos_ce.json`. Derived from saved output: no run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

Labels: CE, seed 5, published SOAP's trajectory (rate 0.025, decay $1-(k-1)/600$), states $k$ = 105, 150, 305 (500, 545, 585 for contrast), single problem, preliminary. Published SOAP is where the states come from; it is not a bar. Nothing here is about the cap, R or a best step. Sibling MCOS.m1 (`theory/inbox/MCOS.m1.md`) splits the rise of the noise share and leaves open why the past gradients cancel; this note is about that open part only.

## Decision (R-H00)
Next decision: whether a memory design takes it as a premise that the mean gradient persists over the momentum window (an untransported average carried as the prior), or whether an age-by-age replay is run first.
Precision: coherent past gradients (their share of $\bar g$ near 1) against not coherent (near 0), yes or no. Telling removal, turnover and alternation apart would need the share by age; no decision reads that now.
Effort: small (arithmetic on two saved files; no run).
Result: **the premise is not taken from these states; the replay is not run.** A share near 1 is excluded at the three states. This note asks no design change: the transported prior of Theorem 3.2 is already the form that does not assume persistence.

## Needed? (R-H0a–c)
R-H0a theory: partly. A partial step carries a changed mean, with its sign flipped beyond $\eta\lambda\tilde p=1$ (bs_optimizer/theory/THEORY.md:138), and momentum drops the transport term (bs_optimizer/theory/THEORY.md:268); neither gives a size at a state, and nothing is proved about training over steps (bs_optimizer/theory/THEORY.md:912).
R-H0b knowledge: partly. The share of $m$ along the current mean gradient is measured (bs_optimizer/knowledge/facts/DF81.md:29, bs_optimizer/knowledge/facts/DF81.md:34, bs_optimizer/knowledge/facts/F22.md:9); at $k=150$ the carried memory before the current batch was read pointing against the gradient (bs_optimizer/knowledge/facts/DF21.md:5); the line scales of the same run are saved (bs_optimizer/knowledge/facts/DF75.md:12). Why the share is small is recorded as requested R20 (bs_optimizer/knowledge/SUMMARY.md:123). No record joins these or splits the share by age.
R-H0c closed: not_tried. No closed task asks it. The neighbouring holds OH2, OH3, OH5, OH1v5 and CR56 (bs_optimizer/closed/INDEX.md:17, :18, :20, :22, :30) concern transport, a measured gain or a carried prior's alignment in other variants; none reads this share on published SOAP's states.

## The expectation, stated
With $m=\sum_{j\ge0}w_j\hat g_{k-j}$, $w_j\approx0.1\cdot0.9^j$, the share of the current mean gradient in $m$'s mean is
$$a=\sum_{j\ge0}w_j\,C_j,\qquad C_j=\frac{\bar g(\theta_{k-j})\cdot\bar g(\theta_k)}{|\bar g(\theta_k)|^2}\qquad\text{[exact over the batch noise at the realised states]}.$$
Here $\bar g$ is the true mean gradient (of the full-data loss $\bar L$), not the gradient at the prior's posterior-mean residual. $C_0=1$, and by the fundamental theorem of calculus along the steps taken, with $d_i=\theta_{i+1}-\theta_i$,
$$1-C_j=\frac{\bar g(\theta_k)\cdot\sum_{i=k-j}^{k-1}\int_0^1\nabla^2\bar L(\theta_i+\tau d_i)\,d\tau\,d_i}{|\bar g(\theta_k)|^2}\qquad\text{[exact; }\bar L\text{ twice continuously differentiable on the segments]}.$$
(Theorem 3.2 is the one-step counterpart for the prior's loss gradient, not this sum.) So "an EMA holds most of $\bar g$" is the statement that this change, along $\bar g$, is small against $|\bar g|$ over about ten steps. **No statement in the theory gives that**: an average of gradients holds the current one only if the gradient did not move, and the steps are taken to move it.

## What the saved states say
| k | 105 | 150 | 305 | 500 | 545 | 585 |
|---|---|---|---|---|---|---|
| a = c/S | 0.020 | 0.030 | 0.019 | 0.125 | 0.240 | 0.484 |
| past share $(a-0.1)/0.9$ | −0.09 | −0.08 | −0.09 | 0.03 | 0.16 | 0.43 |
| sd of the past share | 0.036 | 0.033 | 0.034 | 0.064 | 0.078 | 0.099 |

- **Not coherent [measured].** $a\approx0.02$ against 1 for a constant gradient. It is below 0.1, the current batch's own expected share, so in this reading the past steps' gradients subtract from $m$ along $\bar g$.
- **The sign of the past share [first order; 1 seed, preliminary].** The batch noise of $m$ along $\bar g$ follows from the saved jackknife SE of $S$: ${\rm sd}(a)=\sqrt{S_2n}\,{\rm SE}_S/(2S)$ ($n=96$ groups, $S_2=\sum_iw_i^2$) $=0.033,0.030,0.031$ at $k$ = 105, 150, 305; the table's sd is ${\rm sd}(a)/0.9$ **[truncation: batch covariance at $\theta_k$ for all past calls; delta method]**. Estimating $\bar g$ itself adds little (saved SE of $c$ over $S$: 0.002, 0.004, 0.006). The past share is below 0 by 2.4, 2.3, 2.6 sd: the sign is resolved at about 2.5 sd at each of the three states. DF21's direct reading at $k=150$, $\cos(m^-,\bar g)=-0.12$, has the same sign (same state and $D$ draw, so not independent).
- **What follows for "cancel".** A negative weighted sum with positive weights needs some past gradients with a negative component along the current mean gradient [exact, for the true values]. So past gradients with no component along $\bar g(\theta_k)$ do not account for the reading; some are reversed along it. Which ages, and whether this is step-to-step alternation or a longer reversal, is not read. The norm says less: Euclidean $|m|^2-V$ is 0.00024, −0.00013, −0.00015, with one realisation's scatter about 0.0009 ($\approx\sqrt{2/r_{\rm eff}}\,V$). Coherent gradients would give about $S$ (0.027, 0.021, 0.011): excluded. Mutually orthogonal past gradients of the current size would give about $S/19$ (0.0014, 0.0011, 0.0006): not excluded. So turnover can be part of it beside the reversal.
- F4's reading of $m-\bar g$ along $\bar g$ as "−1% to −8%", which as a fraction would mean a coherent memory, disagrees with this one; DF81 records the disagreement and MCOS.u3 (`theory/inbox/MCOS.u3.md`) reads it as a unit error.

## A cause the same run's line output points to
`$SCRATCH/hn_logs/bso_A5_line_r2/ce_s5.json` (seed 5, same rate; DF75, run commit ac220ff) has the loss along each step taken, on 1024 fresh sequences. If the loss along the step is quadratic **[truncation: order 2 along the line]** with minimum at scale $s$, the slope at the end of the step over the slope at its start is $1-1/s$: negative when the step passes the minimum.

| steps (DF75's bands) | 105–195 | 205–295 | 305–395 | 405–495 | 505–595 |
|---|---|---|---|---|---|
| median $s$ | 0.79 | 0.73 | 0.67 | 0.92 | 3.08 |
| end slope / start slope, $1-1/s$ | −0.27 | −0.37 | −0.49 | −0.09 | 0.68 |

- In steps 105–395 the step typically goes past its line minimum (none of 10 checkpoints short in 105–195; 2 in each of the next two bands). The next gradient then has, along the step just taken, the opposite sign at a quarter to a half of the size. In the last band the step is short and two thirds of the slope remains.
- The past share changes sign over the same part of the run: about −0.09 at 105–305, then 0.03, 0.16, 0.43.
- **[reading, not proved]** A step at or past its line minimum removes or reverses the gradient's component along that step's direction (not along every direction). Where that component is a large part of what earlier gradients share with the current one, they do not carry into it. This would fit the small $a$, the negative past share and its late growth.
- What it does not show: the line is along the preconditioned step, one step back; $a$ is along $\bar g$ in the Euclidean product over about ten ages. The correspondence is between two saved readings on one seed, post hoc. The part of $\bar g$ that is new at $\theta_k$ (turnover) is not excluded.

## Answer
The expectation rested on the gradient staying put over the window, which the theory does not give and the states contradict ($a\approx0.02$; past share negative at about 2.5 sd per state, 1 seed). A candidate cause is that SOAP's steps in 105–395 reach or pass their line minimum, so the gradient along them is used up or reversed each step **[reading, not proved]**. That some past gradients point against the current one is read; how much is step-to-step alternation and how much turnover stays **[open]**, as does why the steps sit where they do against the line minimum (DF75's open items).

## Limits
- $a$, $S$ are estimates (groups on D and F); $V$ takes $\sigma^2$ at $\theta_k$ for all past calls **[truncation]**.
- 1 seed, 3 early states, one optimizer, CE only. $R$ membership of the line minima is not checked.

## Revive
(T1) A design contract proposes that the mean gradient persists over the momentum window (to set a momentum decay or to carry an untransported mean); or (T2) a design needs to know whether the past gradients alternate or turn over. Then run MCOS.m1's age-by-age replay, one run serving both notes. When this note is signed the replay is a hold, with a `closed/INDEX.md` line beside MCOS.m1's.

## Merge text for THEORY.md (after Theorem 3.2's Momentum bullet, when this note is signed)
- Task MCOS.u2 (signed derivation `theory/inbox/MCOS.u2.md`; saved output, no run): on published SOAP's CE states at steps 105–305 the momentum's share of the current mean gradient read about 0.02, with the past calls' share negative at about 2.5 sd per state (1 seed, one trajectory, preliminary; numbers in knowledge). Persistence of the mean gradient over the window is not taken from these states; this says nothing about other states or designs. That steps at or past their line minimum cause it is **[reading, not proved]**; the split between alternation and turnover is **[open]**.

## Done means
This note is signed; MCOS.u2 closes as decided from the saved output. No prediction is owed (no run).

## Lookups
Theory relied on: Theorem 2.1 (partial step), Theorem 3.2 (transport). Facts: DF21, DF81, DF75, F22, F4 (preliminary). Output read: `$SCRATCH/hn_logs/bso_MCOS/ce/results.json` (md5 cf4f5dce), `$SCRATCH/hn_logs/node/mcos_ce.log`, `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s5.json`. Code read: `bench/a5_line.py`.
