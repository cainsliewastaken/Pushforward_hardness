# LSORD.u2: why the order-2 line scale decreases the F loss less than order 1 on the pooled-gain direction u1 at MSE k = 60 and k = 500

Drafted by the theory expert's dispatcher fork (job 20261214-032000_LSORD.u2_draft_4d5d). Opened by `bs_optimizer/records/facts/lsord_mse.json`, difference 2 (fact DF69). A reduction of the parent run's saved output: no run, no code change. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Every order here is a truncation and a design choice of the scale rule, not the best step. Every cap is a root-test estimate, not R. One step per state, MSE, 1 seed: preliminary.

## Decision (R-H00)
Next decision: whether a design that steps along the pooled-gain direction keeps the order-1 line scale and treats the scale's miss as a question about the estimate of the scale (Proposition 5.12, 5.12a) and about the cap, or raises the line order to get it.
Precision: the sign, per state, of D = mean(Δ_2 − Δ_1) and of the F line decrease between the two scales.
Effort: small (one CPU reduction of the saved per-batch output, already done below).

## Needed? (R-H0a–c)
R-H0a theory: partly. Proposition 5.13 (theory/THEORY.md:667) gives the rule for raising the order and Proposition 5.12 (theory/THEORY.md:653) the target of a noisy step's scale; the shortfall by order is listed open (theory/THEORY.md:868). Neither gives the sign of D at a state.
R-H0b knowledge: partly. DF69 has D on u1 (bs_optimizer/knowledge/facts/DF69.md:18); theory's post-hoc account of the overshoot covers u_c only (bs_optimizer/active/gates/notes/LSORD_theory.md:97; DF69 cites it as L493-L499, which the file, 101 lines, does not have).
R-H0c closed: not_tried. OH1 (bs_optimizer/closed/INDEX.md:16) compared order-k arms by end loss, not the order of one step's scale.

## Premise (R-H0p)
The difference holds in the saved output at C-des: D = −0.0049125 (SE 0.0016) at k = 60 (`lsord_mse.log` L54) and −6.79686e-05 (SE 2.9e-05) at k = 500 (L192). Both repeat at k = 4 and 8 (L55, L193 for k = 4), so they are not particular to order 2 on the batch.

## Method
Δ(η) = the mean over the F sequences of the real-loss decrease at θ + η·u1. It is one deterministic curve per state; every batch and arm samples it at its own η. For batch b let s_b = [Δ(η_2) − Δ(η_1)]/(η_2 − η_1), the secant slope of that curve. Then, exactly,

  D = mean_b s_b (η_2,b − η_1,b)   (same-step batches contribute 0).

So the sign of D is fixed by which way order 2 moves each batch scale and whether F's curve rises or falls there. No model enters. Separately, a least-squares fit Δ(η) ≈ aη − ½hη² to all distinct (η, Δ) points of the five arms is printed as a description **[truncation: order 2 in η]**; c* is the multiplier on the order-1 batch scales that maximises the fitted mean decrease; it is read only where no scaled step c*·η_1 lies above its batch's cap estimate.

## Result (from `lsord_mse.pt`, md5 be6b7aff1df042f01b402faa5153959a; script below)
u1, C-des, order 2 against order 1.

| k | D (SE) | batches shorter / longer / same | secant sign on the changed batches | c* (fit) | D from fit |
|---|---|---|---|---|---|
| 60 | −0.0049125 (0.0016) | 13 / 0 / 51 | positive on 13 of 13 | not read | −0.0050 |
| 100 | +0.0041 (0.0022), unresolved | 0 / 64 / 0 | positive 42, negative 22 | 1.08 | +0.0042 |
| 300 | −0.00012 (7.6e-05), unresolved | 0 / 64 / 0 | positive 30, negative 34 | 0.93 | −0.00012 |
| 500 | −6.79686e-05 (2.9e-05) | 1 / 62 / 1 | longer batches: positive 29, negative 33 | 0.80 | −6.8e-05 |

c* at k = 60 is not read: the fitted multiplier puts c*·η_1 above the batch's cap estimate on all 64 batches, and above every applied step on 62.

The two resolved states have **opposite causes**.

- **k = 60: order 2 shortens a step that should not be shortened.** All of D comes from 13 batches where η_2 < η_1. On 10 of them η_1 sits at the cap estimate and η_2 sits at none of them (median η_2/top = 0.950). F's secant over [η_2, η_1] is positive on all 13. The order-2 batch model turns up before the cap where the order-1 batch model does not. This is not the overshoot found on u_c.
- **k = 500: order 2 lengthens a step that is already long on average.** 62 batches have η_2 > η_1; their part of D is −6.9e-05. The fitted multiplier is 0.80, so the order-1 batch scales are on average above F's line optimum and order 2 moves them further. Lengthening still helps the batches below the optimum (secant positive on 29) and costs those above it (33). This is the u_c account (c* = 0.49 there) on u1.

Under C-arm: at k = 60, D = −0.00696 (SE 0.0033), 43 batches shorter and none longer, secant positive on 30 and negative on 13, c* not read (the fitted multiplier puts 42 of 64 scaled steps above their cap estimate); 58 of 64 order-1 steps there are above the C-des estimate, "left R or unclassified". At k = 500 the numbers equal C-des's to the printed figures (no step is capped).

What this does not show: why the batch's order-2 term has the sign it has at a state (its sign is not fixed by the theory: the residual-curvature coefficient a_2 = r_0·z_2/N is signed); whether the offset of the batch scales from F's optimum comes from the 32-sequence batch or from the truncation; anything about several steps or end loss. At cap-set points the F optimum beyond the cap estimate is not claimed: only secants between two applied scales are used.

## Answer to the decision
Keep the order-1 line scale. On u1 the order-2 scale is ahead by 2 SE at none of the four states and behind by 2 SE at two (the parent's rule, applied to u1 at δ = 0, reads "keep" at k = 60 and 500 and "indeterminate" at k = 100 and 300; at δ = 0.18 it reads "keep" at all four: `lsord_mse.log` L54, L100, L146, L192). Raising the order moves each batch scale by the batch's own order-2 term, which at these states is not a move toward F's optimum in any consistent direction. An offset remains where it is read (c* from 0.80 to 1.08 at k = 100, 300, 500). Line orders 4 and 8 give D close to order 2's (k = 60: −0.0042 against −0.0049, L55, L56; k = 500: −6.77e-05 against −6.80e-05, L193, L194). Whether the offset comes from the 32-sequence batch or from the truncation is not read.

## Predictions
None: every number is computed from the output of a finished run.

## Done means
1. A knowledge inbox submission records the table and the two causes with the labels above (post hoc, 1 seed, preliminary), naming the saved file, its md5 and the parent's commit (13edff0).
   The same entry records as **uncovered and open**, not closed by this task: (i) why the batch's order-2 term has its sign at a state; (ii) whether the offset of the batch scales from F's optimum comes from the 32-sequence batch or from the truncation. Both point at the open rows O4-a and O4-b (theory/THEORY.md:868). Revive condition for both: a design that steps along the pooled-gain direction has to choose its line order or its scale estimator. No run is asked for.
2. One line in theory/THEORY.md beside Proposition 5.13: D = mean_b s_b(η_k − η_1) exactly (one direction, one scoring set; s_b the secant slope of the scoring set's line decrease Δ(η)). [shape: Δ concave in η on the applied range] Then D_b > 0 implies Δ'(η_1,b)(η_k,b − η_1,b) > 0: a move uphill from η_1 is necessary, not sufficient, for a batch to gain, and a gain must also exceed the order's cost (Proposition 5.13).

## Run and cost
No run, no code. The reduction was done in the drafting session on a login-node CPU (seconds, no GPU, nothing written outside this file). Script, for the audit (`shifter --image=nersc/pytorch:26.01.01 python -I`):

```python
import torch, math
p = '/pscratch/sd/c/cainslie/hn_logs/bso_LSORD/mse/lsord_mse.pt'
S = torch.load(p, map_location='cpu', weights_only=False)
for key, R in S['raw'].items():
    for c in ('Cdes', 'Carm'):
        e1 = torch.tensor(R['eta'][c]['L1'], dtype=torch.float64)
        e2 = torch.tensor(R['eta'][c]['L2'], dtype=torch.float64)
        top = torch.tensor(R['top'][c], dtype=torch.float64)
        d = R['D'][c]['L2'] - R['D'][c]['L1']                 # (batches, F)
        de = e2 - e1
        sec = d.mean(1) / torch.where(de == 0, torch.ones_like(de), de)
        for nm, g in (('shorter', de < 0), ('longer', de > 0)):
            if int(g.sum()):
                print(key, c, nm, int(g.sum()), float(d[g].sum() / 64 / d.shape[1]),
                      int((sec[g] > 0).sum()), int((sec[g] < 0).sum()), int((e1[g] == top[g]).sum()),
                      int((e2[g] == top[g]).sum()), float((e2[g] / top[g]).median()))
        pts = {}
        for a, et in R['eta'][c].items():
            for b, v in enumerate(et):
                if v != 0:
                    pts[v] = float(R['D'][c][a][b].mean())
        x = torch.tensor(list(pts), dtype=torch.float64)
        y = torch.tensor([pts[v] for v in pts], dtype=torch.float64)
        a, h = torch.linalg.lstsq(torch.stack([x, -0.5 * x * x], 1), y[:, None]).solution[:, 0].tolist()
        print(key, c, 'c*', a * float(e1.sum()) / (h * float((e1 * e1).sum())),
              'D_fit', float((a * de - 0.5 * h * (e2 * e2 - e1 * e1)).mean()))
```

## Lookups
Theory relied on: Theorem 2.6 (theory/THEORY.md:175); Propositions 5.12, 5.13; Theorem 6.1 (classification of steps above an estimate).
Facts used: DF69 (preliminary, 1 seed, MSE).
Tried before: none found in closed/INDEX.md for the order of one step's line scale. In active/: the sibling LSORD.u1 (several steps, order 2 against jvp) and request R23; the one-step u1 reading here settles neither R23 (a) nor the several-step order question.
Reused product: `bso_LSORD/mse/lsord_mse.pt` (knowledge/ASSETS.md:174); the fact produced is the entry of Done means 1. Movement history: new task from fact difference 2; no stuck loop.
