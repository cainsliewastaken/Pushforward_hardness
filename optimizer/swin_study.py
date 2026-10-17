"""Swin transformer on full-resolution 2D turbulence: KronQ (llm/kronq_lm.KronQLM, the main optimizer's method on any Linear / Conv2d
network) against AdamW, with KronQ's decay schedules (2026-10-15).

Model: swin_turb.SwinTransformer2D (ported from Flop_Constrained_Temporal_Scaling), shape by --embed/--depth or by the aspect-ratio
search from a FLOP target (--flops, forward FLOPs of one evaluation; or --budget, the source's forward FLOPs / dt with dt = lead *
0.01). Data: the 256x256 trajectory streamed from the HDF5 (whole chunks in shuffled order into a rolling buffer, as
scale_study --turb_h5; train frames 20000-420000, validation and rollout from 420000). Target: the increment over --lead frames
divided by its std YSC, so the network is an Euler step x + YSC * net(x) (the source's Euler wrapper with a fixed scale). The
reported val is the mean squared error of that normalised increment, the same quantity as scale_study's turbulence val.
KronQ: every Linear and Conv2d (patch / position embeddings, q k v proj, MLP, head) gets the KronQ step; the RMSNorm gains get AdamW
at --lr_adam. Squared-loss Gauss-Newton probe (random +-1 output signs), lam_scale 2 / outputs as kronq_main. Decay per step at peak
lr: tied (follows lr), cut (tied, zero from --decay_cut of the run), constcut (constant, zero from --decay_cut).
Baselines (grad clip 1, decoupled decay --wd in torch's convention, none on gains / biases): adamw (betas 0.9 / 0.999, the source's);
soap and muon (bench/third_party, unmodified; settings as bench/cifar.py; Muon on the block matrices, AdamW at --lr_adam on the
embeddings, head, gains and biases).
Schedule: linear warmup over --warmup steps, then linear decay to 0.

  python swin_study.py --opt kronq --budget 35e9 --steps 3000 --lr 1e-4 --wd_abs 1e-2 --out OUT.jsonl
"""
import argparse, json, math, os, queue, subprocess, sys, threading, time
import numpy as np, torch, torch.nn.functional as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _d in ('llm', 'bench/third_party/soap', 'bench/third_party/muon'): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), _d))
import swin_turb as SW
from kronq_lm import KronQLM

p = argparse.ArgumentParser()
p.add_argument('--opt', choices=['kronq', 'adamw', 'soap', 'muon'], required=True)
p.add_argument('--embed', type=int, default=0); p.add_argument('--depth', type=int, default=0)
p.add_argument('--flops', type=float, default=0.0); p.add_argument('--budget', type=float, default=0.0)
p.add_argument('--patch', type=int, default=8); p.add_argument('--window', type=int, default=8); p.add_argument('--head_dim', type=int, default=32)
p.add_argument('--h5', default=os.path.expandvars('$SCRATCH/training_data/2d_turbulence/full_index.h5'))
p.add_argument('--train0', type=int, default=20000); p.add_argument('--train1', type=int, default=420000); p.add_argument('--test0', type=int, default=420000)
p.add_argument('--lead', type=int, default=10); p.add_argument('--buffer', type=int, default=16)
p.add_argument('--batch', type=int, default=64); p.add_argument('--steps', type=int, default=2000); p.add_argument('--eval_every', type=int, default=200)
p.add_argument('--nval', type=int, default=512); p.add_argument('--rollout', type=int, default=50); p.add_argument('--rollout_starts', type=int, default=16)
p.add_argument('--lr', type=float, default=1e-4); p.add_argument('--lr_adam', type=float, default=5e-4); p.add_argument('--warmup', type=int, default=0)
p.add_argument('--wd_abs', type=float, default=0.0, help='decay per step at peak lr')
p.add_argument('--decay', choices=['tied', 'cut', 'constcut'], default='tied'); p.add_argument('--decay_cut', type=float, default=0.6667)
p.add_argument('--grad_clip', type=float, default=1.0, help='baselines only (the source clips at 1)')
p.add_argument('--wd', type=float, default=0.01, help='baselines: decoupled decay coefficient (torch convention)')
p.add_argument('--stats_rows', type=int, default=0, help='KronQ: rows per factor update (0 = all tokens of the batch)')
p.add_argument('--kq_exclude', default='', help='KronQ: comma list of layer names given to AdamW instead (e.g. patch_embed,pos_embed,head,q,k)')
p.add_argument('--u_clamp', type=float, default=4.6, help='KronQ: clamp on the learned log-multiplier')
p.add_argument('--kq_ramp', type=float, default=0.0, help='KronQ TEST: ceiling on the log-multiplier u rises from --kq_ramp_c0 to the clamp over this fraction of the run (0 = off)')
p.add_argument('--kq_ramp_c0', type=float, default=0.0)
p.add_argument('--kq_order', type=float, default=0.0, help='KronQ TEST: per-mode ceiling c_t + q_t log(lam / lam_max), q_t fading from this value to 0 over the --kq_ramp fraction (0 = off)')
p.add_argument('--stats_every', type=int, default=1, help='KronQ: probe and factor statistics every this many steps')
p.add_argument('--probe_batch', type=int, default=0, help='KronQ: probe and statistics from the first this many samples of the batch (0 = all)')
p.add_argument('--probe', choices=['fisher', 'emp'], default='fisher', help="KronQ: 'emp' only to time the probe's backward (not the method)")
p.add_argument('--bf16', type=int, default=0, help='bf16 autocast for the model (fp32 parameters); KronQLM then forms the factor products in TF32')
p.add_argument('--batch_factors', type=int, default=0, help='KronQ TEST: defer the factor products and run all layers of one shape as one batched product')
p.add_argument('--kq_graph', type=int, default=0, help='KronQ TEST: llm/kronq_lm_graph.KronQLMGraph (per-layer step replayed as CUDA graphs)')
p.add_argument('--kq_hg_bc', type=int, default=0, help='KronQ TEST: bias-correct the hypergradient normaliser (its EMAs start at 0 with rate 0.01): '
               'beta_u x sqrt(1 - 0.99^k) at the k-th hypergradient step, which equals dividing the EMAs by (1 - 0.99^k) as Adam does')
p.add_argument('--kq_nullproj', type=int, default=0, help='KronQ TEST: remove from each q / k step its part along the per-head scale directions '
               '(head h rows of [W | b], exactly flat under QK-norm), every step')
p.add_argument('--kq_rule', default='', choices=['', 'adam', 'ekfac', 'kfac', 'shampoo', 'trunc'], help='KronQ TEST: llm/kronq_lm_rules.KronQRule per-mode allocation')
p.add_argument('--rule_rho', type=float, default=1.0); p.add_argument('--rule_b2', type=float, default=0.95)
p.add_argument('--stop_at', type=int, default=0, help='stop after this step, keeping the --steps schedule (early-training diagnostics)')
p.add_argument('--log_u', type=int, default=0, help='KronQ: every this many steps, log each layer\'s u quantiles (live modes) and weight norm')
p.add_argument('--log_upd', type=int, default=0, help='every this many steps, log each parameter tensor\'s relative update |dW| / |W|')
p.add_argument('--tf32', type=int, default=1); p.add_argument('--seed', type=int, default=1); p.add_argument('--out', required=True)
a = p.parse_args()
try: GIT = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
except Exception: GIT = 'unknown'
torch.backends.cuda.matmul.allow_tf32 = bool(a.tf32); torch.backends.cudnn.allow_tf32 = bool(a.tf32)
DEV = 'cuda'; torch.manual_seed(a.seed); T0 = time.time()
rows = []
def emit(metric, value, step=None): rows.append(dict(git=GIT, args=' '.join(sys.argv[1:]), opt=a.opt, step=step, metric=metric, value=value))

# ---------------- the shape
if a.embed and a.depth: E, D = a.embed, a.depth
else:
    tgt = a.flops if a.flops else a.budget * a.lead * 0.01
    if tgt <= 0: p.error('give --embed and --depth, or --flops / --budget')
    sh = SW.search([tgt], patch_size=a.patch, window_size=a.window, head_dim=a.head_dim)[float(tgt)]; E, D = sh.embed_dim, sh.depth
net = SW.build(E, D, head_dim=a.head_dim, patch_size=a.patch, window_size=a.window).to(DEV)
P = sum(q.numel() for q in net.parameters())
FL = SW.swin_forward_flops(embed_dim=E, depth=D, patch_size=a.patch, window_size=a.window)
print(f'swin embed {E} depth {D} heads {E // a.head_dim} aspect {E / D:.1f} params {P} forward flops {FL:.3e}', flush=True)
emit('shape', dict(embed=E, depth=D, heads=E // a.head_dim, aspect=E / D, params=P, flops=FL))

# ---------------- data: streamed from the HDF5 (as scale_study --turb_h5)
import h5py
_H5 = h5py.File(a.h5, 'r'); _OM = _H5['omega']; TL = a.lead; CH = _OM.chunks[0] if _OM.chunks else 1024; HW = _OM.shape[1:]
starts = np.arange(((a.train0 + CH - 1) // CH) * CH, a.train1 - CH - TL + 1, CH)
_rs = np.random.default_rng(1000 + a.seed)
_st = np.concatenate([_OM[c:c + 256].reshape(256, -1) for c in _rs.choice(starts, 8, replace=False)]).astype(np.float64)
TM, TS = float(_st.mean()), float(_st.std()); del _st
def pairs(c0):
    fr = (torch.from_numpy(np.asarray(_OM[c0:c0 + CH + TL], dtype=np.float32)) - TM) / TS
    x = fr[:-TL]; return x, fr[TL:] - x
_x0, _y0 = pairs(int(starts[0])); YSC = float(_y0.std()); del _x0, _y0
NTR = len(starts) * CH
XB = torch.empty(a.buffer * CH, *HW).pin_memory(); YB = torch.empty(a.buffer * CH, *HW).pin_memory()
_q = queue.Queue(maxsize=4); STAT = {'chunks': 0, 'wait': 0.0}
def _loader():
    rng = np.random.default_rng(2000 + a.seed)
    while True:
        for c0 in rng.permutation(starts):
            x, y = pairs(int(c0)); _q.put((x, y / YSC))
threading.Thread(target=_loader, daemon=True).start()
for k in range(a.buffer):
    x, y = _q.get(); XB[k * CH:(k + 1) * CH] = x; YB[k * CH:(k + 1) * CH] = y
STAT['chunks'] = a.buffer; REPL = max(1, int(round(CH / a.batch))); _slot = [0]; _calls = [0]
_gs = torch.Generator(device='cpu'); _gs.manual_seed(1000 + a.seed)
def draw(m):
    _calls[0] += 1
    if _calls[0] % REPL == 0:
        t0 = time.time(); x, y = _q.get(); STAT['wait'] += time.time() - t0
        s0 = _slot[0] * CH; XB[s0:s0 + CH] = x; YB[s0:s0 + CH] = y; _slot[0] = (_slot[0] + 1) % a.buffer; STAT['chunks'] += 1
    idx = torch.randint(0, a.buffer * CH, (m,), generator=_gs)
    return XB[idx].to(DEV, non_blocking=True)[:, None], YB[idx].to(DEV, non_blocking=True)[:, None]
_vf = (torch.from_numpy(np.asarray(_OM[a.test0:a.test0 + a.nval + TL * (a.rollout + 1) + 1], dtype=np.float32)) - TM) / TS
XVA = _vf[:-TL].to(DEV)[:, None]; YVA = ((_vf[TL:] - _vf[:-TL]) / YSC).to(DEV)[:, None]; del _vf
print(f'h5 stream: {len(starts)} chunks of {CH} pairs ({NTR} pairs), buffer {a.buffer}, lead {TL}, YSC {YSC:.4g}, val {a.nval}', flush=True)

# ---------------- the optimizer
NOUT = HW[0] * HW[1]
if a.opt == 'kronq':
    gp = torch.Generator(device=DEV); gp.manual_seed(a.seed)
    if a.kq_graph: from kronq_lm_graph import KronQLMGraph as _KQ
    else: _KQ = KronQLM
    _rule_kw = {}
    if a.kq_rule:
        from kronq_lm_rules import KronQRule as _KQ
        _rule_kw = dict(rule=a.kq_rule, rho=a.rule_rho, b2=a.rule_b2)
    opt = _KQ(net, **_rule_kw, lr=a.lr, lr_adam=a.lr_adam, loss='mse', exclude=tuple(x for x in a.kq_exclude.split(',') if x), u_clamp=a.u_clamp, stats_every=a.stats_every, probe=a.probe, stream=not a.kq_exclude,   # with the embeddings excluded the streamed probe would stop at the first q layer and miss k, v
                   weight_decay=a.wd_abs, lam_scale=2.0 / NOUT,
                  stats_rows=a.stats_rows, seed=a.seed, draw_probe=lambda shape: torch.randint(0, 2, shape, device=DEV, generator=gp).float() * 2 - 1)
    print(f'kronq on {len(opt.kron_names)} layers; AdamW on {sum(q.numel() for g in opt.adam.param_groups for q in g["params"]) if opt.adam else 0} params', flush=True)
else:                                   # baselines: torch-style decoupled decay --wd (p *= 1 - lr wd) on matrices, none on gains / biases
    dec = [q for q in net.parameters() if q.dim() >= 2]; nod = [q for q in net.parameters() if q.dim() < 2]
    if a.opt == 'adamw':
        opt = torch.optim.AdamW([dict(params=dec, weight_decay=a.wd), dict(params=nod, weight_decay=0.0)], lr=a.lr, betas=(0.9, 0.999))
    elif a.opt == 'soap':               # third_party/soap, unmodified; settings as bench/cifar.py
        from soap import SOAP
        # the position-embedding conv sees only the fixed coordinate grid, so its input-side factor is near singular and SOAP's
        # update on it grew ~10x per step (2026-10-16, any lr); that one tensor gets SOAP's unpreconditioned path (Adam)
        pe = [net.pos_embed.weight]; dec = [q for q in dec if q is not net.pos_embed.weight]
        opt = SOAP([dict(params=dec, weight_decay=a.wd), dict(params=pe, weight_decay=a.wd, max_precond_dim=1, merge_dims=False),
                    dict(params=nod, weight_decay=0.0)], lr=a.lr, betas=(0.95, 0.95), precondition_frequency=10, merge_dims=True)
    else:                               # third_party/muon, unmodified: Muon on the block matrices, AdamW (--lr_adam) on embeddings, head, gains, biases
        from muon import SingleDeviceMuonWithAuxAdam
        hid = [q for n_, q in net.named_parameters() if q.dim() == 2 and n_.startswith('blocks.')]; hs = {id(q) for q in hid}
        aux = [q for q in net.parameters() if id(q) not in hs]
        opt = SingleDeviceMuonWithAuxAdam([dict(params=hid, lr=a.lr, momentum=0.95, weight_decay=a.wd, use_muon=True),
                                           dict(params=aux, lr=a.lr_adam, betas=(0.9, 0.95), eps=1e-10, weight_decay=0.0, use_muon=False)])
    BASE = [g['lr'] for g in opt.param_groups]

# ---------------- TEST: batched factor products (kronq_lm untouched; its _batch_factor is replaced by a deferral)
PEND = []
if a.opt == 'kronq' and a.batch_factors:
    import kronq_lm as KL
    class _Def:
        def __init__(self, B, Z): self.B, self.Z, self.tf = B, (Z.clone() if Z._base is not None else Z), torch.backends.cuda.matmul.allow_tf32   # a view of a gradient buffer may be reused
    def _defer(B, Z): d = _Def(B, Z); PEND.append(d); return d
    KL._batch_factor = _defer
    @torch.no_grad()
    def resolve_factors():
        """the block factors of every deferred row set, one bmm per (rows, block, precision) group; same values as _batch_factor."""
        groups = {}
        for d in PEND: groups.setdefault((d.Z.shape[0], d.B.b, d.tf), []).append(d)
        prev = torch.backends.cuda.matmul.allow_tf32
        try:
            for (m, b, tf), ds in groups.items():
                torch.backends.cuda.matmul.allow_tf32 = tf
                full = [d for d in ds if d.B.nf]
                if full:
                    X = torch.cat([d.Z[:, :d.B.nf * b].reshape(m, d.B.nf, b).transpose(0, 1) for d in full], 0)
                    Fa = torch.bmm(X.transpose(1, 2), X) / m; i = 0
                    for d in full: d.F = Fa[i:i + d.B.nf]; i += d.B.nf
                for d in ds:
                    nb = d.B.nf * b
                    if not d.B.nf: d.F = None
                    d.R = (d.Z[:, nb:].T @ d.Z[:, nb:] / m) if d.B.rem else None
        finally: torch.backends.cuda.matmul.allow_tf32 = prev
        for L in opt.layers:
            if isinstance(L.nA, _Def): L.nA = (L.nA.F, L.nA.R)
            if isinstance(L.nS, _Def): L.nS = (L.nS.F, L.nS.R)
        PEND.clear()

QK_MODS = [m for n_, m in net.named_modules() if n_.endswith('attn.q') or n_.endswith('attn.k')]
NP_LOG = []
@torch.no_grad()
def nullproj(old):
    """TEST: for each q / k layer and head h, remove the step's component along N_h = head h's rows of the old [W | b] (QK-norm makes
    the loss flat along N_h). Logs the removed share of the step's squared norm."""
    rem = tot = 0.0
    for m, (W0, b0) in zip(QK_MODS, old):
        M0 = torch.cat([W0, b0[:, None]], 1); D = torch.cat([m.weight - W0, (m.bias - b0)[:, None]], 1); tot += float((D * D).sum())
        Nh = M0.reshape(-1, HDIM, M0.shape[1]); Dh = D.reshape(-1, HDIM, D.shape[1])
        c = (Dh * Nh).sum((1, 2)) / (Nh * Nh).sum((1, 2)).clamp_min(1e-30)                 # one coefficient per head
        R = c[:, None, None] * Nh; rem += float((R * R).sum()); D = (Dh - R).reshape(D.shape)
        m.weight.copy_(W0 + D[:, :-1]); m.bias.copy_(b0 + D[:, -1])
    NP_LOG.append(rem / max(tot, 1e-30))
HDIM = a.head_dim

@torch.no_grad()
def ceil_u(fr):
    """TEST (not in kronq_lm): ceiling on each mode's log-multiplier, applied after the step (it acts from the next step on), so the
    hypergradient cannot inflate a mode past it. Uniform part c_t from c0 to the clamp; curvature part q_t log(lam / lam_max) with q_t
    fading from --kq_order to 0 (low-curvature modes start with small multipliers and are released gradually)."""
    c = a.kq_ramp_c0 + (a.u_clamp - a.kq_ramp_c0) * fr; q = a.kq_order * (1 - fr); CEIL['n'] = CEIL['hit'] = 0
    for L in opt.layers:
        uf = L.u.float()
        if q > 0 and L.S.e is not None and L.A.e is not None:
            lam = (L.S.e[:, None] * L.A.e[None, :]).clamp_min(0); cl = (c + q * torch.log((lam / lam.max()).clamp_min(1e-30))).clamp(-a.u_clamp, a.u_clamp)
        else: cl = torch.full_like(uf, c)
        CEIL['hit'] += int((uf >= cl - 1e-2).sum()); CEIL['n'] += uf.numel()
        L.u.copy_(torch.minimum(uf, cl).to(L.u.dtype))
CEIL = {'n': 0, 'hit': 0}

import contextlib
AC = (lambda: torch.autocast('cuda', dtype=torch.bfloat16)) if a.bf16 else contextlib.nullcontext
@torch.no_grad()
def val_mse():
    return float(sum(F.mse_loss(net(XVA[i:i + 64]).float(), YVA[i:i + 64], reduction='sum') for i in range(0, a.nval, 64)) / (a.nval * NOUT))

# ---------------- training
BETA_U0 = opt.h['beta_u'] if a.opt == 'kronq' else None
tw = 0.0
for step in range(1, a.steps + 1):
    fac = (min(1.0, step / a.warmup) if a.warmup else 1.0) * (1 - (step - 1) / a.steps); lr = a.lr * fac
    xb, yb = draw(a.batch); torch.cuda.synchronize(); t0 = time.time()
    split = a.opt == 'kronq' and 0 < a.probe_batch < a.batch and opt.stats_due()
    if split:                            # statistics from the first probe_batch samples; the rest only add to the gradient
        m = a.probe_batch; NE = yb.numel()
        with opt.capture(True), AC(): out = net(xb[:m])
        l1 = F.mse_loss(out.float(), yb[:m], reduction='sum') / NE
        with opt.capture(False), AC(): o2 = net(xb[m:])
        l2 = F.mse_loss(o2.float(), yb[m:], reduction='sum') / NE; loss = (l1 + l2).detach()
    else:
        with AC(): out = net(xb)
        loss = F.mse_loss(out.float(), yb)
    upd_now = a.log_upd and step % a.log_upd == 0
    if upd_now: W0 = {n_: q.detach().clone() for n_, q in net.named_parameters()}
    if a.opt == 'kronq':
        if a.decay != 'tied':
            on = step <= a.decay_cut * a.steps
            opt.h['weight_decay'] = 0.0 if not on else (a.wd_abs if a.decay == 'cut' else a.wd_abs / max(fac, 1e-12))   # step() multiplies by fac
        if a.kq_hg_bc: opt.h['beta_u'] = BETA_U0 * math.sqrt(1.0 - 0.99 ** max(1, step - 1))
        if split: opt.backward(l1, out); opt.backward(l2)
        else: opt.backward(loss, out)
        if PEND: resolve_factors()
        if a.kq_nullproj:
            with torch.no_grad(): QK_OLD = [(m.weight.detach().clone(), m.bias.detach().clone()) for m in QK_MODS]
        opt.step(lr); opt.zero_grad()
        if a.kq_nullproj: nullproj(QK_OLD)
        if a.kq_ramp > 0 and step < a.kq_ramp * a.steps: ceil_u(step / (a.kq_ramp * a.steps))
    else:
        opt.zero_grad(set_to_none=True); loss.backward()
        if a.grad_clip > 0: torch.nn.utils.clip_grad_norm_(net.parameters(), a.grad_clip)
        for g, b in zip(opt.param_groups, BASE): g['lr'] = b * fac
        opt.step()
    torch.cuda.synchronize(); tw += time.time() - t0
    if upd_now:
        with torch.no_grad(): emit('rel_upd', {n_: float((q - W0[n_]).norm() / (W0[n_].norm() + 1e-30)) for n_, q in net.named_parameters()}, step)
        del W0
    if step % 50 == 0: emit('train_batch_loss', float(loss.detach()), step)
    if a.opt == 'kronq' and a.log_u and (step % a.log_u == 0 or step == 1):
        with torch.no_grad():
            us = {}
            for L in opt.layers:
                u = L.u.float()
                if L.S.e is not None and L.A.e is not None:
                    lam = L.S.e[:, None] * L.A.e[None, :]; u = u[lam > opt.h['reltol'] * lam.max()]
                u = u.flatten(); u = u[torch.randperm(u.numel(), device=u.device)[:200000]] if u.numel() > 200000 else u
                q = torch.quantile(u, torch.tensor([0.05, 0.5, 0.95], device=u.device))
                us[L.name] = dict(q05=float(q[0]), q50=float(q[1]), q95=float(q[2]), mean_exp=float(torch.exp(u).mean()), wnorm=float(L.mod.weight.norm()))
            emit('u_early', us, step); emit('lr_now', lr, step)
    if step % a.eval_every == 0 or step == a.steps:
        v = val_mse(); emit('val', v, step)
        if a.opt == 'kronq' and step % (5 * a.eval_every) == 0: emit('u_stats', opt.u_stats(), step)
        if a.opt == 'kronq' and a.kq_ramp > 0 and CEIL['n']: emit('at_ceiling', CEIL['hit'] / CEIL['n'], step)
        if a.kq_nullproj and NP_LOG: emit('nullproj_share', sum(NP_LOG) / len(NP_LOG), step); NP_LOG.clear()
        print(f'step {step} val {v:.5g} train_batch {float(loss.detach()):.5g} wall {time.time() - T0:.0f}s', flush=True)
        if not math.isfinite(v): emit('diverged', 1, step); break
    if a.stop_at and step >= a.stop_at: break

vals = [r['value'] for r in rows if r['metric'] == 'val']
emit('val_final', vals[-1], a.steps); emit('val_best', min(v for v in vals if math.isfinite(v)) if any(map(math.isfinite, vals)) else math.nan, a.steps)
if a.rollout > 0 and math.isfinite(vals[-1]):
    with torch.no_grad():
        span = TL * a.rollout; st0 = torch.linspace(0, XVA.shape[0] - 1 - span, a.rollout_starts, device=DEV).long()
        xr = XVA[st0].clone(); var0 = float(XVA.var())
        for k in range(1, a.rollout + 1):
            xr = xr + YSC * net(xr); xt = XVA[st0 + TL * k]
            emit('roll_nmse', float(((xr - xt) ** 2).mean()) / var0, k)
    print('rollout nmse ' + ' '.join(f"h{r['step']}:{r['value']:.3g}" for r in rows if r['metric'] == 'roll_nmse' and r['step'] in (1, 2, 5, 10, 20, 50)), flush=True)
emit('h5_stream', dict(chunks=STAT['chunks'], passes=STAT['chunks'] * CH / NTR, wait_s=round(STAT['wait'], 1)), a.steps)
emit('wall', dict(total=time.time() - T0, train=tw, s_per_step=tw / max(1, step)), a.steps)
emit('peak_gib', torch.cuda.max_memory_allocated() / 2**30, a.steps)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
with open(a.out, 'w') as fh:
    for r in rows: fh.write(json.dumps(r) + '\n')
print(f'{a.opt} swin E{E} D{D}: val {vals[-1]:.5g} train {tw:.0f}s ({tw / max(1, step):.3f} s/step) peak {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB wall {time.time() - T0:.0f}s', flush=True)
