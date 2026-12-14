# Theory proposal: independent check of DERIV stage S1 (the cost model), then its merge

Proposer: theory expert fork (propose_next job 20261214-002910_NONE_propose_next_1ae5), 2026-12-14, HEAD 1846010.
Unaudited. No run, no GPU.

## Gap
- S1 is written: `theory/inbox/2026-12-14_0013_propose-next_theory.md`, section "S1 cost model" (md5 9fcfc5d438edfaba9b40d2bbd9745f43). It marks itself unaudited: nothing may rest on it until a theory fork that did not write it has checked it (DERIV contract rev 1.10, L37).
- No live job does that check. The theory job that was to answer the check request (20261214-002045_DERIV_followup_c873) is in `queue/theory/held/`, refused on form (files outside its write set, a number without SRC). The held job does not run again by itself.

## Decision value (R-H00)
Next decision: which design piece is built next, by DERIV S4's objective E[Δ_c]/(S1 cost). S4 cannot use S1 before the check and merge. Precision: exact counts; amortised terms marked [model]. Effort: small (one reading of the counted code lines, a seconds-long CPU recount with the flop counter; no GPU).

## Task for the checking fork
1. Rows 1–10 of the step-cost table against the code lines they cite (md5s in S1 §5); recount rows marked [count, run] on CPU. The S1 count script is not in the repo, so those marks are not reproducible from committed files: say so beside the marks or save the script.
2. The published SOAP step (§2): state per parameter and the per-step count against `soap.py`.
3. One error to correct, found by hand in this job: §2 gives the gap between SOAP's step and FL1 as 0.32 F (7.7 %). From S1's own counts (R = 36421632, E = 64442368, F = 150994944, L = 10) SOAP is 4.462 F and FL1 is 4.136 F, so the gap is 0.33 F (7.9 % of FL1).
4. On a pass: send the merge of the corrected S1 into `theory/THEORY.md` §5 as an outbound job whose write path is THEORY.md, and the FL1-count difference to the knowledge role (already asked: 20261214-002045_DERIV_followup_92fd).

Not in this task: the per-candidate totals C_i for S4 (they need each contract's read sets), and 1/m̂'s count (open).

## S1 check (theory fork, job 20261214-003107_DERIV_followup_8991, HEAD 7d67e54)

This fork did not write S1. Checked: `theory/inbox/2026-12-14_0013_propose-next_theory.md` (md5 d76bfe47, commit 88ddc8a).
The md5s of the six counted code files match S1 §5. CPU only, no GPU, no training run.

**Verdict: S1 passes with the two corrections below. Merge it with them applied.**

### Recount (CPU, FlopCounterMode, bench model, CE and MSE, seed 5; script below)
| S1 row | recounted | agrees |
|---|---|---|
| F; 1 gradient | F = 150994944; gradient 3 F | yes |
| 2, 2b | tangent + one pullback 5 F including the tangent's own primal (4 F beyond a stored primal); full product with gradient 9 F | yes |
| 3 | jvp 3 F | yes |
| 4 (k = 1, 2, 24, 32) | 3, 5.083, 72, 106.333 F | yes |
| 7a–7c, §2 | R = 36421632, E = 64442368, Q2 = 332544, P = 82144; published soap.py step 1.2060546875 F, refresh step 3.7667643 F (the difference is 6E) | yes |
| §2 state | 829376 numbers, 10.097 per parameter | yes |

Read against the cited code and by derivation: rows 1b, 3c, 5, 5b, 6a–6d, 8–8c, 9a–9c, 9e, 10, §0, §3, §4. Row 6c: with X_0 = alpha G
(Theorem 2.2(6)) the k-th iterate has degree 2^(k+1) − 1, as written. Row 9c: j = 1 gives 6 F; j ≥ 2 is derived, not run.
Not checkable against code: row 9d (no code line cited; a stand-in with no signed design). Row 5c stays open.

### Correction 1 (§2, the gap between SOAP's step and FL1)
SOAP 4.462 F, FL1 4.136 F (`bench/bso.py` L405–407 at L = 10). The gap is R/F + 2E/(L·F) = 0.241 + 0.085 = **0.33 F (7.9 % of FL1)**,
not 0.32 F (7.7 %).

### Correction 2 (row 3b, the O4 numerator)
On the sequences of row 3 the numerator costs **0 extra**: 3 F b/B for both, not 5 F b/B. Reason [exact, chain rule]:
−g·u = −⟨∂ℓ/∂z, dz⟩, and dz is row 3's jvp. `oh1.py` L1045 computes it that way (`resid0(z_, yj) * dz_`). Recount: g·u and
⟨∂ℓ/∂z, dz⟩ agree to 6 digits (CE, MSE). No backward pass is needed for the numerator at any read set.
- On a separate set I: one jvp there, 3 F b_I/B (the row's first figure stands).
- "Independent sequences (the default)" is not what `oh1.py` does: its numerator and denominator share the jvp sequences. The
  contract's S2 requires the numerator's data to be independent of x̂ and of u's batch, not of the denominator's; sharing costs
  the first-order ratio bias of S3.

### Wording, applied at the merge
- §3: rows 8b and 8c scale with r, not with F.
- Row 6a: a warm start carried to a new step (new G) costs one more G-product, to form the starting residual, besides +1 state.
- The [count, run] marks are reproducible with the script below (the S1 job's script was not saved).

### Count script (run from any folder; `env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce|mse YSEED=5 PYTHONDONTWRITEBYTECODE=1`,
image nersc/pytorch:26.01.01)
```python
import os, sys, torch
from torch.func import jvp, vjp, grad
from torch.utils.flop_counter import FlopCounterMode as FC
B_ = os.path.expanduser("~/Pushforward_hardness/bs_optimizer/bench")
sys.path.insert(0, B_); sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
import yardstick_seq as ys, series
from soap import SOAP
torch.set_num_threads(4)
F = 150994944
def cnt(f):
    c = FC(display=False)
    with c: out = f()
    return c.get_total_flops() / F, out
p = ys.init(5); names = list(p)
x, y = ys.draw(ys.B, torch.Generator().manual_seed(1))
g0 = torch.Generator().manual_seed(2)
u = {k: torch.randn(v.shape, generator=g0) * 1e-2 for k, v in p.items()}
fz = lambda q: ys.fwd(q, x)
L = lambda q: ys.loss_fn(ys.fwd(q, x), y)
print("loss", ys.LOSS, "forward", cnt(lambda: fz(p))[0])
q = {k: v.clone().requires_grad_(True) for k, v in p.items()}
print("gradient", cnt(lambda: ys.loss_fn(ys.fwd(q, x), y).backward())[0])
nj, (z, dz) = cnt(lambda: jvp(fz, (p,), (u,)))
print("jvp (primal+tangent)", nj)
# output Hessian applied to dz, then one backward (stored primal)
z_, pull = vjp(fz, p)
def gv():
    _, t = jvp(fz, (p,), (u,))
    pr = torch.softmax(z_, -1)
    hz = (pr * t - pr * (pr * t).sum(-1, keepdim=True)) / (t.shape[0] * t.shape[1]) if ys.LOSS == "ce" else t / (t.shape[0] * t.shape[1])
    return pull(hz)
print("Gv incl. a primal in jvp (stored vjp primal)", cnt(gv)[0])
print("full Hv incl. gradient", cnt(lambda: jvp(grad(L), (p,), (u,)))[0])
# one jvp gives the O4 numerator: g.u == <dl/dz, dz>
g = grad(L)(p)
gu = sum(float((g[k].double() * u[k].double()).sum()) for k in names)
r = grad(lambda zz: ys.loss_fn(zz, y))(z)
print("g.u", gu, "<dl/dz,dz>", float((r.double() * dz.double()).sum()))
for k in (1, 2, 24, 32):
    print("series k", k, cnt(lambda: series.taylor(p, u, x, k))[0])
# SOAP step alone, published soap.py, L = 10
q = [v.clone().requires_grad_(True) for v in p.values()]
opt = SOAP(q, lr=1e-3, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
gen = torch.Generator().manual_seed(3)
S = [v.shape for v in q if v.dim() == 2]
R = sum(2*m*n*(m+n) for m, n in S); E = sum(m**3 + n**3 for m, n in S)
Q2 = sum(m*m + n*n for m, n in S); P = sum(v.numel() for v in q); P2 = sum(m*n for m, n in S)
print("R", R, "E", E, "Q2", Q2, "P", P, "P2d", P2, "R/F", R/F, "6E/F", 6*E/F)
for k in range(1, 22):
    for v in q: v.grad = torch.randn(v.shape, generator=gen) * 1e-3
    n, _ = cnt(opt.step)
    if k in (2, 9, 10, 11, 12, 20, 21): print("soap step", k, n, "state.step", opt.state[q[0]]["step"])
tot = 0
for st in opt.state.values():
    for key, val in st.items():
        if key in ("exp_avg", "exp_avg_sq"): tot += val.numel()
        elif key in ("GG", "Q") and val is not None: tot += sum(m.numel() for m in val if len(m))
print("state numbers", tot, "per parameter", tot / P)
```

FOLLOW-UP: DERIV -> checked, merge requested into theory/THEORY.md (outbound of job 20261214-003107_DERIV_followup_8991)
