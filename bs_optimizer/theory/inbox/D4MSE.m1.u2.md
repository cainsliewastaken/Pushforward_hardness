# D4MSE.m1.u2: does the batch spread V read the sign of c* against c on squared error?

Drafted by a dispatcher fork of the theory expert (job 20261214-054124_D4MSE.m1.u2_draft_ba84, HEAD 5c8514b6). Opened by difference 3 of records/facts/d4mse_onestep_s5.json. Parent contract: active/inbox/2026-12-14_D4MSE.md (md5 a49ddb93). Sibling: active/inbox/2026-12-14_D4MSE.m1.md (md5 9ad6de85). A derivation on saved output: no run, no code change.

Why question: on squared error the pooled gain does better at the common scale c* than at published SOAP's scale c at k = 150 and 300, and worse at k = 500 and 550 (A2 − A1, DF80). DF64 reads this sign from the spread V of the batch steps, on cross-entropy only. Does the same reading hold on squared error, at all four states?

## Decision (R-H00)
Next decision: the scale at which a gain arm is stepped in the next squared-error comparison, and which scale a squared-error step-scale estimator has to target: the line scale of the batch steps s_b, or that of their mean direction c*.
Precision: the sign of the Φ₁ contrast c* against c at the four states, from the identity, and whether it equals the sign of the saved real-loss contrast A2 − A1.
Effort: small (arithmetic on one saved results.json; seconds on a login node).
Stop: after this reading. No new state, seed or run.

## Needed? (R-H0a–c)
R-H0a theory: partly. theory/THEORY.md L518–L528 gives the identity for Φ₁ (s_b = c_u/(1 + V); mean Φ₁ at c' minus at c). It gives no value on squared error.
R-H0b knowledge: partly. knowledge/facts/DF80.md L23–L26 has the real-loss signs of A2 − A1; L38 open item (2) records that no scale or spread reading exists for squared error. knowledge/facts/DF64.md L34 and its table are cross-entropy only. active/inbox/2026-12-14_D4MSE.m1.md L27–L32 has s_b/c* at the four states, not c, V or the contrast against c.
R-H0c closed: not_tried (no D4 entry on this reading in closed/INDEX.md).
R-H0b products: reused: $SCRATCH/hn_logs/bso_D4/onestep_mse_r1/results.json (md5 c0e3bd460338d0a559290c92407219ec). Made: none.

## Object (R-H1)
Arms A1 and A2 have the same pooled gain and the same m_b; only the scale differs (c against c*). Checked on the records: the per-batch dGd/s² of the two arms agree to 2.3e-16 relative, and L and Q agree to the six digits printed. So the corollary of Proposition 5.10 applies to the 64 batches as a finite set.
For each state, from each arm's records at scale s: Q = mean dGd/s², L = (½ mean dGd − mean Φ₁)/s; V = Q/uᵀG u − 1 (uᵀG u = cstar.uGu_D), s_b = L/Q, c_u = L/uᵀG u (= cstar.eta_star at all four states), r = c*/c. Identity: mean Φ₁ at c minus at c* = −L(c* − c)[(c + c*)/(2 s_b) − 1].
Where c* is not cap-set, s_b = c*/(1 + V). At k = 150 c* is cap-set (0.999·ρ̂₃₂ = 0.005856 against c_u = 0.007289), so s_b = c_u/(1 + V) there, not c*/(1 + V).

## Reading
Post hoc: computed while drafting, so nothing here is a prediction. Φ₁ on D (order 1, R dropped, kernel at θ: a truncation); the real loss is on A, from DF80. Contrasts are positive when c* is better.

| k | r = c*/c | V | s_b/c | c/s_b | c*/s_b | Φ₁, c* against c | real loss A2 − A1 (SE) |
|---|---|---|---|---|---|---|---|
| 150 | 0.5207 | 0.694 | 0.383 | 2.61 | 1.36 | +1.660 | +1.491 (0.066) |
| 300 | 0.5471 | 0.687 | 0.324 | 3.08 | 1.69 | +1.082 | +1.007 (0.038) |
| 500 | 1.0685 | 0.905 | 0.561 | 1.78 | 1.90 | −0.0153 | −0.0157 (0.0009) |
| 550 | 2.0900 | 0.693 | 1.235 | 0.81 | 1.69 | −0.0078 | −0.0059 (0.0015) |

**Answer: the reading holds on squared error.** The sign of the Φ₁ contrast equals the sign of the real-loss contrast at 4 of 4 states. What sets it differs by state:
- k = 150, 300: r < 1. The midpoint (c + c*)/2 is 1.99 and 2.39 times s_b, so c, the longer step, is the further one from the batch steps' line scale. With c* < c and c* not cap-set, s_b = c*/(1 + V) ≤ c* < (c + c*)/2, so c* is better on Φ₁ for every V ≥ 0 [exact for Φ₁]; V does not decide the sign there. At k = 150 the cap breaks that bound, and the sign is read from the midpoint (1.99 > 1).
- k = 500, 550: r > 1, where c* is better on Φ₁ iff V < (r − 1)/(r + 1) = 0.033 and 0.353. V = 0.905 and 0.693 are above both, so c* is worse.
- c/s_b > 2 at k = 150 and 300: there the step at c raises mean Φ₁ above no step (corollary item 4). This is the Φ₁ side of DF80's open item (2); its cause in the real loss is not read here (the question of D4MSE.u1's line).
- Against cross-entropy (DF64): there r > 1 at all four states and V falls from 1.23 to 0.10, so V moves across the threshold. Here r crosses 1 between k = 300 and 500 and V stays between 0.69 and 0.90, so the sign change on squared error comes from c against c*, not from V falling.

**Not derived:** the value of V or of r at a state; why V does not fall on squared error. The agreement of Φ₁ with the real loss in size is an observation on two different sets (D and A), not a bound. At k = 150 only 2 of 64 A1 batches and 24 of 64 A2 batches are inside the r_lin estimate: those steps are "left R or unclassified" (THEORY §6.1(i)).

## What each outcome changes
The reading holds: a squared-error gain comparison states each arm's scale against s_b, as D4MSE.m1 does for A2 and A3, and a scale estimator is read against s_b, not against c*. No change to D4MSE.m1's method or predictions. No follow-up is opened.

## Code (R-H1b)
No code change. The table is reproduced by this script (login node, `shifter --image=nersc/pytorch:26.01.01 python -I`, run in the folder of results.json):

```python
import json
r=json.load(open('results.json'))
m=lambda a:sum(a)/len(a)
for k in ['150','300','500','550']:
    s=r['states'][k]; c=s['c']; cs=s['cstar']['cstar']; uGu=s['cstar']['uGu_D']
    for n,sc in (('A1',c),('A2',cs)):
        a=s['arms'][n]; Q=m([b['dGd'] for b in a])/sc**2
        P=m([b['phi1'] for b in a]); L=(0.5*m([b['dGd'] for b in a])-P)/sc
        print(k,n,'r',cs/c,'V',Q/uGu-1,'sb/c',L/Q/c,'c/sb',c*Q/L,'c*/sb',cs*Q/L,'c_u',L/uGu,'Phi1',P,'dec',m([b['dec'] for b in a]))
```

## Lookups (WORKER_GUIDE §4)
- Theory relied on: THEORY.md Proposition 5.10 and its corollary (L508–L528); §6.1.
- Facts used: DF80, DF64.
- Assets reused: D4MSE's results.json.
- Tried before: D4.u1 (the same algebra, cross-entropy).
- Stuck loop: no.

## Labels
Preliminary, single-problem; squared error; 1 seed (5); four states of one trajectory of published SOAP; oracle quantities (c*, s_b, u read on D); one step. Nothing here is about training, the best step or R, and no ranking of optimizers is read from it.
