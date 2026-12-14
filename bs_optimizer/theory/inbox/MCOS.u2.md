# MCOS.u2: why SOAP's first moment holds so little of the current mean gradient at k = 105 to 305

Drafted by the theory expert's dispatcher fork (job 20261214-055334_MCOS.u2_draft_c895, HEAD f427d700); revised after audit (job 20261214-062256_MCOS.u2_revise_9c30, HEAD 6d99844c). Difference 2 of `bs_optimizer/records/facts/mcos_ce.json`. Derived from saved output: no run, no code. Revised again after audit (job 20261214-064353_MCOS.u2_revise_bf5d, HEAD 7c4dde39; findings closed.1, knowledge.1, active.1). Unaudited.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

Labels: CE, seed 5, published SOAP's trajectory (rate 0.025, decay $1-(k-1)/600$), states $k$ = 105, 150, 305 (500, 545, 585 for contrast), single problem, preliminary. Published SOAP is where the states come from; it is not a bar. Nothing here is about the cap, R or a best step. Sibling MCOS.m1 (`theory/inbox/MCOS.m1.md`) splits the rise of the noise share and leaves open why the past gradients cancel; this note is about that open part only.

## Decision (R-H00)
Next decision: whether a memory design takes it as a premise that the mean gradient persists over the momentum window (an untransported average carried as the prior), or whether an age-by-age replay is run first.
Precision: whether the mean gradient stays the same over the momentum window, so that an untransported average of the used batch gradients holds $\bar g$ (share near 1), yes or no. The share of the past mean gradients alone, and telling removal, turnover and reversal apart, would need the mean gradient by age; no decision reads that now.
Effort: small (arithmetic on two saved files; no run).
Result: **the premise is not taken from these states; the replay is not run.** A mean gradient unchanged over the window is excluded at the three states. This note asks no design change: the transported prior of Theorem 3.2 is already the form that does not assume persistence.

## Needed? (R-H0a–c)
R-H0a theory: partly. A partial step carries a changed mean, with its sign flipped beyond $\eta\lambda\tilde p=1$ (bs_optimizer/theory/THEORY.md:138), and momentum drops the transport term (bs_optimizer/theory/THEORY.md:268); neither gives a size at a state, and nothing is proved about training over steps (bs_optimizer/theory/THEORY.md:903).
R-H0b knowledge: partly. The share of $m$ along the current mean gradient is measured (bs_optimizer/knowledge/facts/DF81.md:29, bs_optimizer/knowledge/facts/DF81.md:34, bs_optimizer/knowledge/facts/F22.md:9); at $k=150$ the carried memory before the current batch was read pointing against the gradient (bs_optimizer/knowledge/facts/DF21.md:5); the line scales of the same run are saved (bs_optimizer/knowledge/facts/DF75.md:12). Why the share is small is recorded as requested R20 (bs_optimizer/knowledge/SUMMARY.md:124). No record joins these or splits the share by age.
R-H0c closed: not_tried. No closed task asks it. The neighbouring holds OH2, OH3, OH5, OH1v5 and CR56 (bs_optimizer/closed/INDEX.md:17, :18, :20, :22, :30) concern transport, a measured gain or a carried prior's alignment in other variants; none reads this share on published SOAP's states.

## The expectation, stated
With $m=\sum_{j\ge0}w_j\hat g_{k-j}$, $w_j\approx0.1\cdot0.9^j$, and $\hat g_i=\bar g(\theta_i)+\xi_i$ the batch gradient used in training at call $i+1$, the share of the current mean gradient in the $m$ of the run is
$$\frac{m\cdot\bar g(\theta_k)}{|\bar g(\theta_k)|^2}=\sum_{j\ge0}w_j\,C_j+N,\qquad C_j=\frac{\bar g(\theta_{k-j})\cdot\bar g(\theta_k)}{|\bar g(\theta_k)|^2},\qquad N=\sum_{j\ge0}w_j\,\frac{\xi_{k-j}\cdot\bar g(\theta_k)}{|\bar g(\theta_k)|^2}\qquad\text{[exact]}.$$
$a=c/S$ estimates this ratio. The $j=0$ term of $N$ has mean zero (the current batch does not move $\theta_k$). For $j\ge1$, $\theta_k$ depends on batch $k-j$, so the term does not have mean zero in general (bs_optimizer/theory/THEORY.md:279, Lemma 3.5(3)). Its size is **[open]**. So $\sum_jw_jC_j$, the share for the mean gradients alone, is not read by $a$.
Here $\bar g$ is the true mean gradient (of the full-data loss $\bar L$), not the gradient at the prior's posterior-mean residual. $C_0=1$, and by the fundamental theorem of calculus along the steps taken, with $d_i=\theta_{i+1}-\theta_i$,
$$1-C_j=\frac{\bar g(\theta_k)\cdot\sum_{i=k-j}^{k-1}\int_0^1\nabla^2\bar L(\theta_i+\tau d_i)\,d\tau\,d_i}{|\bar g(\theta_k)|^2}\qquad\text{[exact; }\bar L\text{ twice continuously differentiable on the segments]}.$$
(Theorem 3.2 is the one-step counterpart for the prior's loss gradient, not this sum.) So "an EMA holds most of $\bar g$" is the statement that this change, along $\bar g$, is small against $|\bar g|$ over about ten steps. **No statement in the theory gives that**: an average of gradients holds the current one only if the gradient did not move, and the steps are taken to move it.

## What the saved states say
| k | 105 | 150 | 305 | 500 | 545 | 585 |
|---|---|---|---|---|---|---|
| a = c/S | 0.020 | 0.030 | 0.019 | 0.125 | 0.240 | 0.484 |
| past share $(a-0.1)/0.9$ (used batch gradients) | −0.09 | −0.08 | −0.09 | 0.03 | 0.16 | 0.43 |
| sd of the past share | 0.036 | 0.033 | 0.034 | 0.064 | 0.078 | 0.099 |

- **The memory does not hold the current gradient [measured].** $a\approx0.02$. It is below 0.1, the current batch's own expected share, so in this reading the past calls' gradients, as computed (mean plus batch noise), subtract from $m$ along $\bar g$.
- **The sign, for the used batch gradients only [first order; 1 seed, preliminary].** The batch noise of $m$ along $\bar g$, taken from the saved jackknife SE of $S$ as if every call's noise were independent of $\bar g(\theta_k)$, is ${\rm sd}(a)=\sqrt{S_2n}\,{\rm SE}_S/(2S)$ ($n=96$ groups, $S_2=\sum_iw_i^2$) $=0.033,0.030,0.031$ at $k$ = 105, 150, 305; the table's sd is ${\rm sd}(a)/0.9$ **[truncation: batch covariance at $\theta_k$ for all past calls; delta method]**. Estimating $\bar g$ itself adds little (saved SE of $c$ over $S$: 0.002, 0.004, 0.006). The past share is below 0 by 2.4, 2.3, 2.6 of this sd at the three states. The past calls' own noise is part of the used gradients, so for their share this sd, which also counts it, is on the large side. It is not an error bar on the past mean gradients' share $\sum_{j\ge1}w_jC_j/0.9$. DF21's direct reading at $k=150$, $\cos(m^-,\bar g)=-0.12$, has the same sign (same state and $D$ draw, so not independent).
- **What follows for persistence [first order; noise at the sd above].** If $\bar g(\theta_{k-j})=\bar g(\theta_k)$ over the window, then $\xi_{k-j}\cdot\bar g(\theta_k)=\xi_{k-j}\cdot\bar g(\theta_{k-j})$, which has mean zero at every age, and $a$ would be 1 up to a noise of the size of ${\rm sd}(a)$. The measured 0.02 excludes that. It does not give the sign of any past $C_j$: the term $N$ can make $a$ small with every $C_j\ge0$. Whether some past mean gradients are reversed along $\bar g(\theta_k)$ is **[open]**, beside turnover. The norm says less: Euclidean $|m|^2-V$ is 0.00024, −0.00013, −0.00015, with one realisation's scatter about 0.0009 ($\approx\sqrt{2/r_{\rm eff}}\,V$); reading it as the energy of the weighted mean gradients takes the noise as uncorrelated with later states **[truncation]**. Coherent gradients would give about $S$ (0.027, 0.021, 0.011): excluded. Mutually orthogonal past gradients of the current size would give about $S/19$ (0.0014, 0.0011, 0.0006): not excluded.
- F4's reading of $m-\bar g$ along $\bar g$ as "−1% to −8%", which as a fraction would mean a coherent memory, disagrees with this one; DF81 records the disagreement and MCOS.u3 (`theory/inbox/MCOS.u3.md`) reads it as a unit error.

## A cause the same run's line output points to
`$SCRATCH/hn_logs/bso_A5_line_r2/ce_s5.json` (seed 5, same rate; DF75, run commit ac220ff) has the loss along each step taken, on 1024 fresh sequences. If the loss along the step is quadratic **[truncation: order 2 along the line]** with minimum at scale $s$, the slope at the end of the step over the slope at its start is $1-1/s$: negative when the step passes the minimum.

| steps (DF75's bands) | 105–195 | 205–295 | 305–395 | 405–495 | 505–595 |
|---|---|---|---|---|---|
| median $s$ | 0.79 | 0.73 | 0.67 | 0.92 | 3.08 |
| end slope / start slope, $1-1/s$ | −0.27 | −0.37 | −0.49 | −0.09 | 0.68 |

- In steps 105–395 the step typically goes past its line minimum (none of 10 checkpoints short in 105–195; 2 in each of the next two bands). The next gradient then has, along the step just taken, the opposite sign at a quarter to a half of the size. In the last band the step is short and two thirds of the slope remains.
- The past share changes sign over the same part of the run: about −0.09 at 105–305, then 0.03, 0.16, 0.43.
- **[reading, not proved]** A step at or past its line minimum removes or reverses the gradient's component along that step's direction (not along every direction). Where that component is a large part of what earlier gradients share with the current one, they do not carry into it. This would fit the small $a$, the negative past share and its late growth. The used-batch term $N$ is a second candidate for the same sign: a batch's noise moves $\theta$, which changes the later gradient along that noise **[reading, not proved; its sign and size are not derived]**.
- What it does not show: the line is along the preconditioned step, one step back; $a$ is along $\bar g$ in the Euclidean product over about ten ages. The correspondence is between two saved readings on one seed, post hoc. The part of $\bar g$ that is new at $\theta_k$ (turnover) is not excluded.

## Answer
The expectation rested on the gradient staying put over the window, which the theory does not give and the states contradict ($a\approx0.02$, where an unchanged mean gradient would give about 1). The past calls' gradients as computed have a negative share (1 seed, preliminary); how much of that is the past mean gradients and how much the used batches' own noise through the states they moved is **[open]**, as are reversal and turnover of the mean gradient. A candidate cause is that SOAP's steps in 105–395 reach or pass their line minimum, so the gradient along them is used up or reversed each step **[reading, not proved]**; why the steps sit where they do against the line minimum stays open (DF75's open items).

## Limits
- $a$, $S$ are estimates (groups on D and F); $V$ takes $\sigma^2$ at $\theta_k$ for all past calls **[truncation]**.
- 1 seed, 3 early states, one optimizer, CE only. $R$ membership of the line minima is not checked.

## Revive
(T1) A design contract proposes that the mean gradient persists over the momentum window (to set a momentum decay or to carry an untransported mean); or (T2) a design needs to know whether the past mean gradients reverse or turn over. Then run MCOS.m1's age-by-age replay, one run serving both notes. When this note is signed the replay is a hold, with a `closed/INDEX.md` line beside MCOS.m1's.

## Merge text for THEORY.md (after Theorem 3.2's Momentum bullet, when this note is signed)
- Task MCOS.u2 (signed derivation `theory/inbox/MCOS.u2.md`; saved output, no run): on published SOAP's CE states at steps 105–305 the momentum's share of the current mean gradient read about 0.02, with the past calls' used batch gradients, as computed, holding a negative share (1 seed, one trajectory, preliminary; numbers in knowledge). That reading excludes a mean gradient unchanged over the window at these states, so persistence is not taken from them; it says nothing about other states or designs. It does not give the past mean gradients' share: the used batches' noise is correlated with the states they moved (Lemma 3.5(3)), and the size of that term is **[open]**, as are reversal and turnover of the mean gradient. That steps at or past their line minimum cause the small share is **[reading, not proved]**.

## Done means
This note is signed; MCOS.u2 closes as decided from the saved output. No prediction is owed (no run).

## Lookups
Theory relied on: Theorem 2.1 (partial step), Theorem 3.2 (transport). Facts: DF21, DF81, DF75, F22, F4 (preliminary). Output read: `$SCRATCH/hn_logs/bso_MCOS/ce/results.json` (md5 cf4f5dce), `$SCRATCH/hn_logs/node/mcos_ce.log`, `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s5.json`. Code read: `bench/a5_line.py`.
