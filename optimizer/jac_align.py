"""ANALYSIS (2026-10-19; LIT_FEATURE_LEARNING.md 4.1): does the network's input Jacobian match the solver's tangent linear operator,
and do the roughness theory's own quantities (computable from the network and data alone) predict that match and the rollout error?

Ground truth (computed ONCE per start and cached, never used in training): the torch reimplementation of py2d in multistep/turb2d/solver.py
at the data's own parameters (N 256, Re 1000, forcing k = 4, drag 0.1, beta 20, solver step h = 1e-4, emulator step dt = 0.1 = LEAD frames),
float64; J_Phi v by central differences along NR white and NB band-limited unit directions v on each of NS validation fields omega_t.
Validation of the solver against the stored data: ||G(omega_t) - omega_{t+LEAD}|| relative to the increment, for the first starts.

Per checkpoint (SOAP / per-tensor Kalman / per-mode Kalman v4, seeds and steps in CKS), in raw vorticity units:
  network map F(omega) = omega + TS YSC net((omega - TM) / TS);  increment tangent inc_F(v) = YSC jvp(net, x, v)  (forward mode, fp32, TF32 off);
  truth increment tangent inc_Phi(v) = J_Phi v - v.
  1. per direction: relative error ||inc_F - inc_Phi|| / ||inc_Phi||, cosine, amplification ||J v|| / ||v|| of both maps; the Frobenius
     cosine of the two increment Jacobians, <inc_F, inc_Phi> / (||inc_F|| ||inc_Phi||) averaged over white directions (the AGOP-type
     alignment of two linear operators, estimated by random probes); the error's energy by wavenumber band.
  2. network-only (no solver): the one-step residual on the same fields, its held share at gamma = GAMMA (Krylov-slow part, Lanczos MS
     from the residual on these NS fields), the residual's energy by band, and the network's own amplification on band-limited
     perturbations (inc_F per band).
  3. rollout: NMSE of the autoregressive network against the stored trajectory for horizons 1..NH (the harness's definition: squared error
     over the variance of the validation fields), from the same starts; and the one-step validation loss on NV pairs of the test region.
  python jac_align.py  (env CKS 'soap:3:24000,kal:3:24000,...' or ALL=1, NS, NR, NB, NH, NV, MS, GAMMA, H, OUT, CACHE)"""
import os, sys, json, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'multistep', 'turb2d'))
import numpy as np, torch, torch.nn.functional as F
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend
import lift_probe as LP
from solver import Turb2D
torch.set_default_dtype(torch.float32)                               # solver.py sets float64 globally; the network runs in fp32
K = LP.K; log = LP.log; net = LP.net; params = LP.params; DEV = LP.DEV; E = os.environ.get; NAMES = K.NAMES
TM, TS, YSC, LEAD, om = K.TM, K.TS, K.YSC, K.LEAD, K.om
NS = int(E('NS', 4)); NR = int(E('NR', 4)); NB = int(E('NB', 4)); NH = int(E('NH', 20)); NV = int(E('NV', 128)); MS = int(E('MS', 32))
GAMMA = float(E('GAMMA', 0.2)); H = float(E('H', 1e-4)); TEST0 = int(E('TEST0', 420000)); CS = 8
OUT = os.path.expandvars(E('OUT', '$SCRATCH/kx_tests/jac/jac_align.json')); CACHE = os.path.expandvars(E('CACHE', '$SCRATCH/kx_tests/jac/truth_tangents.pt'))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
BANDS = [(1, 4), (4, 16), (16, 48), (48, 129)]
if E('ALL'): CKS = [f'{k}:{s}:{st}' for k in ('soap', 'kal', 'v4') for s in (3, 4, 5) for st in (6000, 12000, 18000, 24000)]
else: CKS = E('CKS', 'soap:3:24000').split(',')
# a checkpoint is 'kind:seed:step' (the stored runs) or 'label:seed:step:/path/to/state.pt' (an explicit state file, e.g. a --save_final output)

def ck_path(kind, s, st, path=None):
    if path: return os.path.expandvars(path)
    return os.path.expandvars(f'$SCRATCH/swin_v4long/state/v4_s{s}/state_{st}.pt' if kind == 'v4' else f'$SCRATCH/swin_long24/state/L_{kind}_s{s}/state_{st}.pt')

# ---- fields: NS starts spread over the validation region, each with NH leads of truth; NV validation pairs
N = 256; span = LEAD * NH
starts = [TEST0 + 256 + int(j * (2000)) for j in range(NS)]
TRUTH = torch.stack([torch.from_numpy(np.asarray(om[s:s + span + 1:LEAD], dtype=np.float64)) for s in starts])     # (NS, NH+1, N, N) raw
XV0 = torch.from_numpy(np.asarray(om[TEST0:TEST0 + NV + LEAD], dtype=np.float32))
XV, YV = ((XV0[:NV] - TM) / TS)[:, None], (((XV0[LEAD:] - XV0[:-LEAD]) / TS) / YSC)[:, None]; del XV0
VAR0 = float(((TRUTH - TM) / TS).var())                                # the harness normalises the rollout error by the variance of the normalised fields

# ---- band-limited unit directions and band energies (rfft2 layout)
kx = torch.fft.fftfreq(N, d=1.0 / N); ky = torch.fft.rfftfreq(N, d=1.0 / N); KK = torch.sqrt(kx[:, None] ** 2 + ky[None, :] ** 2)
def band_mask(lo, hi): return ((KK >= lo) & (KK < hi)).to(torch.float64)
def band_energy(f):                                                    # energy fraction of a real field (..., N, N) in each band
    fh = torch.fft.rfft2(f.to(torch.float64)); w = torch.ones_like(KK).to(fh.device); w[:, 1:-1] = 2.0; p = w * fh.abs() ** 2; tot = p.sum((-2, -1)).clamp_min(1e-300)
    return [float((p * band_mask(lo, hi).to(p.device)).sum((-2, -1)).mean() / tot.mean()) for lo, hi in BANDS]
def directions(seed):
    g = torch.Generator().manual_seed(seed); vs = []
    for _ in range(NR): v = torch.randn(N, N, generator=g, dtype=torch.float64); vs.append(v / v.norm())
    for lo, hi in BANDS[:NB]:
        v = torch.fft.irfft2(torch.fft.rfft2(torch.randn(N, N, generator=g, dtype=torch.float64)) * band_mask(lo, hi), s=(N, N)); vs.append(v / v.norm())
    return torch.stack(vs)                                             # (ND, N, N)
ND = NR + NB; LABELS = [f'white{i}' for i in range(NR)] + [f'band{lo}-{hi}' for lo, hi in BANDS[:NB]]

# ---- the truth tangents (cached)
def truth_tangents():
    if os.path.exists(CACHE):
        d = torch.load(CACHE, weights_only=False)
        if d['starts'] == starts and d['H'] == H and d['ND'] == ND: log(f'   truth tangents from {CACHE}'); return d
    torch.set_default_dtype(torch.float64); solver = Turb2D(N=N, Re=1000.0, fkx=4, fky=4, alpha=0.1, beta=20.0, h=H, dev=DEV); torch.set_default_dtype(torch.float32)
    dt = LEAD * 0.01; t0 = time.time()
    om0 = TRUTH[:, 0].to(DEV); om1 = TRUTH[:, 1].to(DEV)
    with torch.no_grad(): g1 = solver.G(om0, dt)
    val = [float((g1[i] - om1[i]).norm() / (om1[i] - om0[i]).norm()) for i in range(NS)]
    log(f'   solver check (h {H:g}, dt {dt:g}): ||G(omega_t) - omega_t+LEAD|| / ||increment|| per start: ' + ', '.join(f'{x:.3e}' for x in val) + f'; {time.time() - t0:.0f}s')
    V = directions(123).to(DEV); tang = torch.zeros(NS, ND, N, N, dtype=torch.float64); amp = torch.zeros(NS, ND)
    for i in range(NS):
        base = om0[i]; eps = 1e-4 * float(base.std())
        batch = torch.cat([base[None] + eps * V, base[None] - eps * V], 0)
        with torch.no_grad(): out = solver.G(batch, dt)
        Jv = (out[:ND] - out[ND:]) / (2 * eps); tang[i] = (Jv - V).cpu(); amp[i] = (Jv.flatten(1).norm(dim=1) / V.flatten(1).norm(dim=1)).cpu()
        log(f'   start {i} (frame {starts[i]}): truth tangents done, amplification ||J_Phi v|| / ||v|| ' + ' '.join(f'{LABELS[j]} {float(amp[i, j]):.3f}' for j in range(ND)) + f'; {time.time() - t0:.0f}s')
    d = dict(starts=starts, H=H, ND=ND, labels=LABELS, V=V.cpu(), tang=tang, amp=amp, solver_check=val); torch.save(d, CACHE); return d

def net_inc_jvp(x, v):                                                 # YSC jvp(net, x, v): the network's increment tangent in raw units; x (1,1,N,N) fp32, v (ND,N,N)
    out = []
    for c0 in range(0, v.shape[0], CS):
        vb = v[c0:c0 + CS].float()[:, None].contiguous(); xb = x.expand(vb.shape[0], -1, -1, -1).contiguous()
        with sdpa_kernel(SDPBackend.MATH): out.append(jvp(lambda z: net(z), (xb,), (vb,))[1].detach()[:, 0])
    return YSC * torch.cat(out).to(torch.float64)

def main():
    t00 = time.time(); R = dict(cks=CKS, starts=starts, ns=NS, nd=ND, labels=LABELS, bands=BANDS, nh=NH, nv=NV, ms=MS, gamma=GAMMA, H=H, rows=[])
    log(f'== jac_align: {len(CKS)} checkpoints; {NS} starts from frame {starts[0]} (test region), {ND} directions ({NR} white, {NB} bands), horizons {NH}, val {NV} pairs')
    T = truth_tangents(); V = T['V'].to(DEV); tang = T['tang'].to(DEV); R['solver_check'] = T['solver_check']; R['truth_amp'] = T['amp'].tolist()
    R['truth_tangent_band_energy'] = [[band_energy(tang[i, j]) for j in range(ND)] for i in range(NS)]
    for ck in CKS:
        parts = ck.split(':', 3); kind, s, st = parts[:3]; p = ck_path(kind, int(s), int(st), parts[3] if len(parts) > 3 else None)
        if not os.path.exists(p): log(f'   {ck}: no checkpoint'); continue
        t0 = time.time(); sd = torch.load(p, weights_only=False, map_location='cpu'); net.load_state_dict(sd['net']); del sd
        net.eval(); row = dict(ck=ck, kind=kind, seed=int(s), step=int(st)); torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        # validation loss
        with torch.no_grad(): row['val'] = float(sum(F.mse_loss(net(XV[i:i + 32].to(DEV)), YV[i:i + 32].to(DEV), reduction='sum') for i in range(0, NV, 32)) / (NV * N * N))
        # rollout from the NS starts
        xr = ((TRUTH[:, 0] - TM) / TS).float().to(DEV)[:, None]; nm = []
        with torch.no_grad():
            for k in range(1, NH + 1):
                xr = xr + YSC * net(xr); xt = ((TRUTH[:, k] - TM) / TS).float().to(DEV)[:, None]; nm.append(float(((xr - xt) ** 2).mean() / VAR0))
        row['roll_nmse'] = nm
        # Jacobian alignment per start
        rel, cos, ampF, err_band, fro_num, fro_a, fro_b, incF_amp = [], [], [], [], 0.0, 0.0, 0.0, []
        for i in range(NS):
            x = ((TRUTH[i, 0] - TM) / TS).float().to(DEV)[None, None]; incF = net_inc_jvp(x, V); incT = tang[i]
            d = incF - incT; rel.append((d.flatten(1).norm(dim=1) / incT.flatten(1).norm(dim=1)).tolist())
            cos.append(((incF * incT).flatten(1).sum(1) / (incF.flatten(1).norm(dim=1) * incT.flatten(1).norm(dim=1))).tolist())
            ampF.append(((V + incF).flatten(1).norm(dim=1)).tolist()); incF_amp.append(incF.flatten(1).norm(dim=1).tolist())
            err_band.append([band_energy(d[j]) for j in range(ND)])
            w = slice(0, NR); fro_num += float((incF[w] * incT[w]).sum()); fro_a += float((incF[w] ** 2).sum()); fro_b += float((incT[w] ** 2).sum())
        row.update(rel_err=rel, cosine=cos, amp_F=ampF, inc_F_norm=incF_amp, err_band_energy=err_band, frobenius_cosine_white=fro_num / math.sqrt(fro_a * fro_b))
        # network-only roughness quantities: residual on the NS start fields, its band energies and held share
        X0 = ((TRUTH[:, 0] - TM) / TS).float().to(DEV)[:, None]; Y0 = (((TRUTH[:, 1] - TRUTH[:, 0]) / TS) / YSC).float().to(DEV)[:, None]
        with torch.no_grad(): f0 = net(X0)
        r = (f0 - Y0).flatten(); Nout = r.numel(); row['res_energy_per_output'] = float(r @ r) / Nout
        row['res_band_energy'] = band_energy((f0 - Y0)[:, 0])
        Kop = lambda u: (2 / Nout) * LP.Jv(X0, LP.JT(X0, u))
        LB = LP.lanczos_out(Kop, r, MS); top = float(LB['th'].max()); Eg = LP.slow_part(LB, GAMMA)
        row.update(top_K=top, held_share=float(Eg @ Eg) / float(r @ r), held_band_energy=band_energy(Eg.view(NS, N, N)))
        row['secs'] = time.time() - t0; R['rows'].append(row); json.dump(R, open(OUT, 'w'))
        rb = np.array(rel).mean(0); cb = np.array(cos).mean(0)
        hz = lambda k: nm[min(k, NH) - 1]
        log(f'   {ck:14s}: val {row["val"]:.4e}; rollout nmse h1 {hz(1):.3e} h5 {hz(5):.3e} h10 {hz(10):.3e} h20 {hz(20):.3e}; Jacobian rel. error (mean over starts) '
            + ' '.join(f'{LABELS[j]} {rb[j]:.3f}' for j in range(ND)) + f'; Frobenius cosine (white) {row["frobenius_cosine_white"]:.4f}; held share {row["held_share"]:.3f} '
            f'(top {top:.3g}); residual by band ' + '/'.join(f'{e:.2f}' for e in row['res_band_energy']) + f'; {row["secs"]:.0f}s')
    R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w')); log(f'wrote {OUT} ({R["secs"]:.0f}s)')

if __name__ == '__main__':
    main()
