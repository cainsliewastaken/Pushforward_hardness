"""TEST COPY of swin_study.py (2026-10-16, decay/mechanism chat) with weight checkpoints and the REWIND test for early commitment:
  --ckpt_dir D --ckpt_at 0.1,0.2,0.3   save the initial parameters (step 0) and the parameters at those fractions of the run
  --rewind D,STEP,ALPHA               start from W0 + ALPHA (W_STEP - W0) (every parameter, gains included; fresh optimizer state) and
                                      train steps STEP+1 .. --steps on the same schedule; waits for the checkpoint to appear
Diagnosis of the late-training floor (2026-10-16):
  --kq_step adam        KronQ's basis and statistics, but the step in the basis is Adam's m_hat / (sqrt(v_hat) + eps) (b1 0.9, --adam_b2);
                        the second moment is kept in KronQLM's per-mode multiplier slot (moved between bases by squared overlaps)
  --kq_ceil_late F      from fraction F of the run the multiplier ceiling falls linearly from u_clamp to 0 at the end
  --kq_ushrink H        multipliers shrink toward 1 with half-life H steps (u <- u 2^(-1/H) every step)
  --kq_ureset N         multipliers reset to 1 (u = 0) every N steps
  --lr_pow P            lr decays as (1 - t/T)^P after warmup (P = 1 linear)
Everything else is swin_study.py as of commit 3b7feb9 (the Swin chat's file, not edited).

Swin transformer on full-resolution 2D turbulence: KronQ (llm/kronq_lm.KronQLM, the main optimizer's method on any Linear / Conv2d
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
import kronq_lm
from kronm_main import swapped


class KronQAdam(KronQLM):
    """KronQLM with Adam's step in the Kronecker basis (diagnosis only): D = m_hat / (sqrt(v_hat) + eps) on live modes; v lives in L.u."""
    def __init__(self, *args, b2=0.95, eps=1e-8, **kw):
        super().__init__(*args, **kw); self.b2, self.eps = b2, eps
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max()
            C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); gf = g.float()
            v = u.float().mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); u.copy_(v.to(u.dtype))
            t = max(self.t, 1); D = (C.float() / (1 - b1 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)
            return torch.where(live, D, torch.zeros_like(D))
        self._upd = upd
        for L in self.layers: L.u.zero_()

    def _push(self, L, g):
        t = max(self.t, 1); v = L.u.float(); return (L.C.float() / (1 - 0.9 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)

    def step(self, lr=None):
        with swapped(kronq_lm, self._upd): super().step(lr)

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
p.add_argument('--kq_step', default='sign', choices=['sign', 'adam']); p.add_argument('--adam_b2', type=float, default=0.95); p.add_argument('--kq_ceil_late', type=float, default=0.0); p.add_argument('--lr_pow', type=float, default=1.0); p.add_argument('--kq_ushrink', type=float, default=0.0); p.add_argument('--kq_ureset', type=int, default=0)
p.add_argument('--ckpt_dir', default=''); p.add_argument('--ckpt_at', default='0.1,0.2,0.3'); p.add_argument('--rewind', default='')
p.add_argument('--decay', choices=['tied', 'cut', 'constcut'], default='tied'); p.add_argument('--decay_cut', type=float, default=0.6667)
p.add_argument('--grad_clip', type=float, default=1.0, help='baselines only (the source clips at 1)')
p.add_argument('--wd', type=float, default=0.01, help='baselines: decoupled decay coefficient (torch convention)')
p.add_argument('--stats_rows', type=int, default=0, help='KronQ: rows per factor update (0 = all tokens of the batch)')
p.add_argument('--kq_exclude', default='', help='KronQ: comma list of layer names given to AdamW instead (e.g. patch_embed,pos_embed,head,q,k)')
p.add_argument('--u_clamp', type=float, default=4.6, help='KronQ: clamp on the learned log-multiplier')
p.add_argument('--kq_ramp', type=float, default=0.0, help='KronQ TEST: ceiling on the log-multiplier u rises from --kq_ramp_c0 to the clamp over this fraction of the run (0 = off)')
p.add_argument('--kq_ramp_c0', type=float, default=0.0)
p.add_argument('--kq_order', type=float, default=0.0, help='KronQ TEST: per-mode ceiling c_t + q_t log(lam / lam_max), q_t fading from this value to 0 over the --kq_ramp fraction (0 = off)')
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
    opt = (KronQAdam if a.kq_step == 'adam' else KronQLM)(net, lr=a.lr, lr_adam=a.lr_adam, loss='mse', exclude=tuple(x for x in a.kq_exclude.split(',') if x), u_clamp=a.u_clamp, stream=not a.kq_exclude,   # with the embeddings excluded the streamed probe would stop at the first q layer and miss k, v
                   weight_decay=a.wd_abs, lam_scale=2.0 / NOUT,
                  **(dict(b2=a.adam_b2) if a.kq_step == 'adam' else {}), stats_rows=a.stats_rows, seed=a.seed, draw_probe=lambda shape: torch.randint(0, 2, shape, device=DEV, generator=gp).float() * 2 - 1)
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

@torch.no_grad()
def val_mse():
    return float(sum(F.mse_loss(net(XVA[i:i + 64]), YVA[i:i + 64], reduction='sum') for i in range(0, a.nval, 64)) / (a.nval * NOUT))

# ---------------- checkpoints and rewind
CKPT = {}
if a.ckpt_dir:
    os.makedirs(a.ckpt_dir, exist_ok=True); CKPT = {max(1, int(float(f_) * a.steps)) for f_ in a.ckpt_at.split(',')}
    torch.save({n_: q.detach().cpu() for n_, q in net.named_parameters()}, f'{a.ckpt_dir}/W_0.pt')
START = 1
if a.rewind:
    _d, _s, _al = a.rewind.split(','); _d = os.path.expandvars(_d); _s = int(_s); _al = float(_al); _f = f'{_d}/W_{_s}.pt'
    _t0 = time.time()
    while not (os.path.exists(_f) and os.path.exists(_f + '.ok')):
        if time.time() - _t0 > 7200: raise SystemExit(f'checkpoint {_f} did not appear')
        time.sleep(20)
    W0_ = torch.load(f'{_d}/W_0.pt'); WS_ = torch.load(_f)
    with torch.no_grad():
        for n_, q in net.named_parameters(): q.copy_((W0_[n_] + _al * (WS_[n_] - W0_[n_])).to(q.device, q.dtype))
    START = _s + 1
    if a.opt == 'kronq': opt.t = _s
    print(f'rewound to W0 + {_al} (W_{_s} - W0), continuing from step {START}', flush=True)

# ---------------- training
tw = 0.0
for step in range(START, a.steps + 1):
    fac = (min(1.0, step / a.warmup) if a.warmup else 1.0) * (1 - (step - 1) / a.steps) ** a.lr_pow; lr = a.lr * fac
    xb, yb = draw(a.batch); torch.cuda.synchronize(); t0 = time.time()
    out = net(xb); loss = F.mse_loss(out, yb)
    upd_now = a.log_upd and step % a.log_upd == 0
    if upd_now: W0 = {n_: q.detach().clone() for n_, q in net.named_parameters()}
    if a.opt == 'kronq':
        if a.decay != 'tied':
            on = step <= a.decay_cut * a.steps
            opt.h['weight_decay'] = 0.0 if not on else (a.wd_abs if a.decay == 'cut' else a.wd_abs / max(fac, 1e-12))   # step() multiplies by fac
        opt.backward(loss, out); opt.step(lr); opt.zero_grad()
        if a.kq_ramp > 0 and step < a.kq_ramp * a.steps: ceil_u(step / (a.kq_ramp * a.steps))
        if a.kq_ushrink > 0:
            for L in opt.layers: L.u.mul_(2.0 ** (-1.0 / a.kq_ushrink))
        if a.kq_ureset > 0 and step % a.kq_ureset == 0:
            for L in opt.layers: L.u.zero_()
        if a.kq_ceil_late > 0 and step > a.kq_ceil_late * a.steps:
            _c = a.u_clamp * (1 - (step / a.steps - a.kq_ceil_late) / (1 - a.kq_ceil_late))
            for L in opt.layers: L.u.clamp_(max=_c)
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
    if step in CKPT:
        torch.save({n_: q.detach().cpu() for n_, q in net.named_parameters()}, f'{a.ckpt_dir}/W_{step}.pt'); open(f'{a.ckpt_dir}/W_{step}.pt.ok', 'w').close()
    if step % a.eval_every == 0 or step == a.steps:
        v = val_mse(); emit('val', v, step)
        if a.opt == 'kronq' and step % (5 * a.eval_every) == 0: emit('u_stats', opt.u_stats(), step)
        if a.opt == 'kronq' and a.kq_ramp > 0 and CEIL['n']: emit('at_ceiling', CEIL['hit'] / CEIL['n'], step)
        print(f'step {step} val {v:.5g} train_batch {float(loss.detach()):.5g} wall {time.time() - T0:.0f}s', flush=True)
        if not math.isfinite(v): emit('diverged', 1, step); break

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
