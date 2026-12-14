# RUN.u2: is the offset of the batch order-1 scales from F's line optimum on u1 (MSE, k = 100, 300, 500) from the 32-sequence batch or from the order truncation

Drafted by the theory expert's dispatcher fork (job 20261214-045231_RUN.u2_draft_7938). Opened by difference 2 of `bs_optimizer/records/facts/bs_optimizer/knowledge/inbox/2026-12-14_0345_theory_LSORD.u2.md.json` (fact DF74). Answered from the saved output of the run `lsord_mse`: no run, no code change. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Every line order here is a truncation and a design choice of the scale rule, not the best step. Every cap is a root-test estimate, not R. One step per state, MSE, 1 seed, post hoc: preliminary.

## Decision (R-H00)
Next decision: whether a design that steps along the pooled-gain direction u1 treats the miss of its order-1 line scale as a matter of the scale's estimate from the batch (Propositions 5.12, 5.12a) or of the line order (Proposition 5.13).
Precision: per state, which of the two factors of c* is the larger, and the loss of the batch scales against F's best single scale split into mean offset and scatter, each at 2 SE of a crossed bootstrap (a convention).
Effort: small (one login-CPU reduction of the saved file, about 10 s, done in drafting).

## Needed? (R-H0a–c)
R-H0a theory: partly. The Corollary of Proposition 5.10, item 2 (theory/THEORY.md:518) gives s_b = c_u/(1+V) for Φ₁; Proposition 5.13 gives when an order pays. Neither gives the size of either part at a state (rows O4-a, O4-b, theory/THEORY.md:903).
R-H0b knowledge: partly. DF74 has c* and records this question open (bs_optimizer/knowledge/facts/DF74.md:26); DF64 reads the spread factor for CE gain steps, with no order-truncation part (bs_optimizer/knowledge/facts/DF64.md:1).
R-H0c closed: not_tried. No item of closed/INDEX.md splits a line scale's offset. LSORD.u1 (on hold) is about several steps.

## Premise (R-H0p)
The offset is in the saved output: c* = 1.079, 0.933, 0.797 at k = 100, 300, 500 (C-des), as DF74 has it. Under the bootstrap below their SEs are 0.023, 0.040, 0.063, so at k = 300 the offset from 1 is 1.7 SE: unresolved. k = 60 is not read, as in DF74 (61 of 64 order-1 scales are at the cap estimate).

## The split
Objects, per state: η_b the order-1 line scale of batch b (arm L1), η8_b the order-8 line scale of the same batch (arm L8), m = mean_b η_b, m8 = mean_b η8_b, V = var_b(η_b)/m² (divisor 64), Δ(η) the mean over F of the real-loss decrease at θ + η·u1, η† its maximiser. u1 is one saved direction per state: the batch sets only the scale.

**Identity.** [shape: Δ(η) = aη − ½hη² on the applied range, h > 0] mean_b Δ(c·η_b) = a c m − ½ h c² m² (1+V), maximised at c* = (η†/m)/(1+V), η† = a/h. Writing η†/m = (m8/m)·(η†/m8),

  c* = T · B · 1/(1+V),  T = m8/m,  B = η†/m8.

- T is the order truncation, read on the batch: how much longer the batch's own line optimum (order-8 series) is than its order-1 optimum.
- B is the batch: how the mean of the batches' own order-8 optima differs from F's optimum.
- 1/(1+V) is the batch: the scatter of the scales between batches (Corollary of 5.10, item 2).
The split is a definition once the identity holds; "from the batch" means B/(1+V). Orders 4 and 8 give m within 0.05 % of each other at all three states, so order 8 stands for the batch's line optimum **[truncation: series order 8]**. No step at these states is at the cap estimate.

**Shape check.** η† from a fit of degree 2, 3 and 4 in η through all distinct (η, Δ) points of the five arms agrees to 0.07 % at each state, and η† lies inside the sampled range.

## Result (`lsord_mse.pt`, md5 be6b7aff1df042f01b402faa5153959a; C-des; script below)
Bootstrap SE in brackets (1000 draws, batches and F sequences resampled together, seed 0).

| k | c* | T (truncation) | B (batch mean) | 1/(1+V) (batch scatter) | abs(ln T) − abs(ln B/(1+V)) | read |
|---|---|---|---|---|---|---|
| 100 | 1.079 (0.023) | 1.0822 (0.0014) | 1.010 (0.022) | 0.987 (0.002) | +0.076 (0.013) | truncation |
| 300 | 0.933 (0.040) | 1.0276 (0.0012) | 0.964 (0.043) | 0.941 (0.009) | −0.070 (0.042) | unresolved; offset itself unresolved |
| 500 | 0.797 (0.063) | 1.0172 (0.0010) | 0.952 (0.082) | 0.823 (0.027) | −0.227 (0.078) | batch (its scatter; B unresolved) |

- At all three states the truncation part is above 1: order 1 is shorter than the batch's own line optimum, by 8.2 %, 2.8 % and 1.7 %.
- At k = 300 and 500 the batch part is below 1 and the truncation part above 1: they act against each other. This is why a higher order, which acts on T only, lengthens an already long mean step at k = 500 (DF74).

**Loss of the batch scales (same shape, same bootstrap).** Against F's best single scale η† (an oracle reference), with r = m/η† = 1/(T·B):

  1 − mean_b Δ(η_b)/Δ(η†) = (1 − r)² + r²·V.

(1 − r)² is what the mean of the scales loses by missing η† (truncation and batch mean together); r²·V is what their scatter between batches loses.

| k | loss, order-1 scales | (1 − r)² mean offset | r²·V scatter | (1 − 1/c*)² | loss, order-8 scales |
|---|---|---|---|---|---|
| 100 | 1.8 % (0.35) | 0.73 % (0.34) | 1.09 % (0.18) | 0.5 % (0.3) | 1.3 % (0.22) |
| 300 | 6.4 % (1.2) | 0.01 % (0.30) | 6.36 % (1.08) | 0.5 % (0.7) | 6.8 % (1.3) |
| 500 | 23.1 % (5.1) | 0.11 % (1.4) | 22.96 % (4.5) | 6.5 % (5.4) | 23.8 % (5.4) |

- (1 − 1/c*)² is a different quantity: the fraction by which the order-1 scales fall short of the same scattered scales times c*, so only the part one common multiplier recovers. After that multiplier the scales still lose V/(1+V) = 1.3, 5.9, 17.7 % against η†.
- The order-1 loss computed from the measured per-batch decreases (denominator Δ(η†) from the fit) is 1.80, 6.37, 23.06 %.

## Answer to the decision
The line order is not the lever on u1 late in the run. The 32-sequence order-1 scales lose 1.8, 6.4 and 23.1 % of the best single scale's decrease at k = 100, 300, 500. At k = 300 and 500 this is the batch's scatter (6.4 %, 23.0 %, resolved against a mean offset of 0.01 % and 0.11 %): a design question about the scale's estimate from the batch (Propositions 5.12, 5.12a). At k = 300, c* is near 1 and unresolved from it because the truncation and batch factors of the mean cancel; that does not show the scales are good. At k = 100 the scatter loses 1.1 % and the mean offset 0.7 % (the two not resolved from each other); the mean offset there is the order truncation (order-8 scales: 0.01 %), and DF74 reads order 2 against order 1 at this state as unresolved (D = +0.0041, SE 0.0022). The order-8 scales lose 1.3, 6.8, 23.8 %: a higher order leaves the scatter loss in place. Order 1 stays.

What this does not show: why the batch's order-2 term has its sign at a state (difference 1 of the same fact, task RUN.u1); how B splits into the ratio bias of the batch scale and other parts; how V or B depend on the batch size (one size, 32); what any computable scale estimator would lose (η† is read on F); anything at k = 60, on CE, on other directions, over several steps or about end loss.

## Predictions
None: every number is computed from the output of a finished run.

## Done means
1. A knowledge inbox submission records both tables and the answer with the labels above (post hoc, 1 seed, preliminary, MSE, u1), naming the saved file, its md5 and the parent's commit (13edff0), as covering part (ii) of DF74's "Not explained"; part (i) stays open.
2. One line in theory/THEORY.md under the Corollary of Proposition 5.10: with a quadratic real-loss line curve, the best multiplier on batch scales η_b along one fixed direction is (η†/m)/(1+V), so it splits into truncation m8/m, batch mean η†/m8 and batch scatter 1/(1+V); the loss of the unmultiplied η_b against η† is (1−r)² + r²V, r = m/η†, of which one multiplier recovers (1−c*⁻¹)²/(1+V).

## Run and cost
No run, no new or changed bench code. The reduction was done on a login-node CPU (about 10 s, no GPU), in drafting and again with the loss terms in this revision. Script, for the audit (`shifter --image=nersc/pytorch:26.01.01 python -I`):

```python
import torch
p = '/pscratch/sd/c/cainslie/hn_logs/bso_LSORD/mse/lsord_mse.pt'
S = torch.load(p, map_location='cpu', weights_only=False)
for key, R in S['raw'].items():
    if not key.endswith('u1') or key.startswith('k60'): continue
    E = {a: torch.tensor(v, dtype=torch.float64) for a, v in R['eta']['Cdes'].items()}
    pts = {}
    for a, et in R['eta']['Cdes'].items():
        for b, v in enumerate(et):
            if v != 0: pts[v] = R['D']['Cdes'][a][b]
    x = torch.tensor(list(pts), dtype=torch.float64); Y = torch.stack(list(pts.values()))   # (points, F)
    Ap = torch.linalg.pinv(torch.stack([x, -0.5 * x * x], 1))
    def factors(ib, jf):
        a, h = (Ap @ Y[:, jf].mean(1)).tolist()
        m = float(E['L1'][ib].mean()); m8 = float(E['L8'][ib].mean())
        V = float(E['L1'][ib].var(unbiased=False)) / m**2
        T, B = m8 / m, (a / h) / m8
        return torch.tensor([T * B / (1 + V), T, B, 1 / (1 + V)], dtype=torch.float64)
    nf = Y.shape[1]
    f0 = factors(torch.arange(64), torch.arange(nf))
    g = torch.Generator().manual_seed(0)
    bs = torch.stack([factors(torch.randint(64, (64,), generator=g), torch.randint(nf, (nf,), generator=g)) for _ in range(1000)])
    gap = lambda f: f[..., 1].log().abs() - (f[..., 2].log() + f[..., 3].log()).abs()
    print(key, f0.tolist(), bs.std(0).tolist(), float(gap(f0)), float(gap(bs).std()))
    D = {a: torch.tensor(R['D']['Cdes'][a], dtype=torch.float64) for a in ('L1', 'L8')}   # (batches, F)
    def loss(ib, jf):
        a, h = (Ap @ Y[:, jf].mean(1)).tolist(); ep, best = a / h, a * a / (2 * h)
        out = []
        for arm in ('L1', 'L8'):
            e = E[arm][ib]; m = float(e.mean()); V = float(e.var(unbiased=False)) / m**2; r = m / ep
            out += [(1 - r)**2 + r * r * V, (1 - r)**2, r * r * V, 1 - float(D[arm][ib][:, jf].mean()) / best]
        e = E['L1'][ib]; m = float(e.mean()); V = float(e.var(unbiased=False)) / m**2; c = ep / m / (1 + V)
        out += [V / (1 + V), (1 - 1 / c)**2]
        return torch.tensor(out, dtype=torch.float64)
    g = torch.Generator().manual_seed(0)
    ls = torch.stack([loss(torch.randint(64, (64,), generator=g), torch.randint(nf, (nf,), generator=g)) for _ in range(1000)])
    print(key, loss(torch.arange(64), torch.arange(nf)).tolist(), ls.std(0).tolist())
```

Shape and order checks (same file): `torch.linalg.lstsq` of Δ on (η, …, η^d), d = 2, 3, 4, over the same points, maximiser on a grid of 200001 points of the sampled range; and mean(η_Lk)/mean(η_L1) for k = 2, 4, 8.

## Lookups
Theory relied on: Corollary of Proposition 5.10 (theory/THEORY.md:518); Propositions 5.12, 5.12a, 5.13, 5.13b.
Facts used: DF74, DF69 (both preliminary, 1 seed, MSE); DF64 (the same spread factor on CE).
Tried before: none found in closed/INDEX.md; in active/, LSORD.u1 and request R23 ask about several steps and are not settled by this.
Reused product: `$SCRATCH/hn_logs/bso_LSORD/mse/lsord_mse.pt`. Movement history: new task from a fact difference; no stuck loop.
