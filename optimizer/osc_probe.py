"""ANALYSIS (2026-10-18): does a SOAP-family run oscillate, per mode, measured identically for SOAP, SOAP + per-tensor Kalman gain and
SOAP + per-mode Kalman gain (swin_kalman.py --osc_dir, from a --resume checkpoint at constant lr). Runs inside the harness, so each
optimizer runs its own code; it only reads the state and takes extra gradients on a fixed probe batch (no batch noise between steps).

The linearised step per mode (y = P^-1/2 w, step operator M = lr cf (2/N) P^1/2 J^T J P^1/2, eigenvalue a, EMA momentum beta = 1 - gain):
    y_t+1 = y_t - m_t,  m_t = beta m_t-1 + (1 - beta) a y_t   ->   z^2 - (1 + beta - (1 - beta) a) z + beta = 0
a < (1 - sqrt b)^2 / (1 - b): real roots, no ringing; above: complex roots, ringing at angle theta = arccos((1 + b - (1 - b) a) / (2 sqrt b));
theta -> pi (sign flip every step) as a -> a_edge = 2 (1 + b) / (1 - b), the stability edge (SOAP b1 0.98: 198; gain 0.005: 798).

Recorded:
 A. smooth end: the top NTOP eigen-directions u_j of M at the start (Lanczos, finite-difference J v on a copy of the net), their a_j and
    effective beta_j (the direction's beta averaged over its coordinates' gains); per step the coordinates y_j(t) = u_j . P0^-1/2 (w_t - w_0)
    and the probe-gradient coordinates u_j . P0^1/2 g_t (P0 = the preconditioner frozen at the start); Lanczos again at the end (drift).
 B. every mode of every 2-D SOAP-preconditioned tensor, in SOAP's own current basis (modes labelled by SOAP's sort position, as SOAP labels
    v): sums over consecutive steps that share the same basis of g_t g_t-1, g_t-1^2, g_t^2 for the probe gradient and the same for the
    weight change; the mode's stiffness a_k = lr cf h_k / (sqrt v_k + eps) with h_k the Gauss-Newton diagonal in that basis (NZ random-sign
    output probes), at the start and at the end; beta_k at the start.
 C. per step: probe loss, training-batch loss, clip factor, the cosine of consecutive preconditioned probe gradients.
Everything is saved to --osc_dir/osc.pt; the tables are made by osc_report.py without rerunning."""
import copy, math, time
import torch, torch.nn.functional as F


class OscProbe:
    def __init__(self, net, opt, a, XP, YP, eps=1e-8):
        self.net, self.opt, self.a, self.XP, self.YP, self.eps = net, opt, a, XP, YP, eps
        self.P = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]
        self.NOUT = XP.numel(); self.gen = torch.Generator(device=XP.device); self.gen.manual_seed(7700 + a.seed)
        self.T = a.osc_T; self.NTOP = a.osc_top; self.MS = a.osc_lanczos; self.NZ = a.osc_nz
        self.rec = dict(step=[], loss_probe=[], loss_train=[], clip=[], cos_prev=[], lr=[])

    # ---------- optimizer state views
    def beta_of(self, p):                          # momentum coefficient(s) of parameter p: tensor of p's shape in SOAP's basis, or a float
        s = self.opt.state.get(p, {})
        if s.get('Kv') is not None: return 1 - s['Kv'].float()
        if 'K' in s and self.a.soap_kal: return float(1 - s['K'])
        for g in self.opt.param_groups:
            if any(q is p for q in g['params']): return float(g['betas'][0])
        return float('nan')

    def mode_tensors(self):                        # indices of 2-D tensors preconditioned in a two-sided SOAP basis (v in that basis)
        out = []
        for i, p in enumerate(self.P):
            s = self.opt.state.get(p, {}); Q = s.get('Q', [])
            if p.dim() == 2 and len(Q) == 2 and len(Q[0]) and len(Q[1]) and tuple(s['exp_avg_sq'].shape) == tuple(p.shape): out.append(i)
        return out

    def ops(self):                                 # the current preconditioner per parameter
        res = []
        for p in self.P:
            s = self.opt.state.get(p, {}); v = s.get('exp_avg_sq')
            if v is None: res.append(None); continue
            Q = s.get('Q', []); d = 1 / (v.float().sqrt() + self.eps)
            if p.dim() == 2 and len(Q) == 2 and len(Q[0]) and len(Q[1]) and tuple(v.shape) == tuple(p.shape):
                res.append(('rot', Q[0].float().clone(), Q[1].float().clone(), d))
            elif tuple(v.shape) == tuple(p.shape) and not (len(Q) and any(len(q) for q in Q)): res.append(('ew', d))
            else: res.append(None)
        return res

    @staticmethod
    def Ppow(ops, G, pw):
        out = []
        for g, op in zip(G, ops):
            if op is None: out.append(torch.zeros_like(g, dtype=torch.float32))   # not preconditioned by v: outside the measured space
            elif op[0] == 'rot': out.append(op[1] @ ((op[1].T @ g.float() @ op[2]) * op[3] ** pw) @ op[2].T)
            else: out.append(g.float() * op[1] ** pw)
        return out

    def flat(self, G): return torch.cat([g.reshape(-1) for g in G])
    def unflat(self, x):
        out, i = [], 0
        for q in self.P: out.append(x[i:i + q.numel()].view_as(q)); i += q.numel()
        return out

    def probe_grad(self):
        with torch.enable_grad():
            l = F.mse_loss(self.net(self.XP), self.YP); g = torch.autograd.grad(l, self.P, allow_unused=True)
        return float(l.detach()), [torch.zeros_like(q) if gi is None else gi.detach() for gi, q in zip(g, self.P)]

    # ---------- A: top eigen-directions of the step operator
    def lanczos(self, ops, lr):
        net2 = copy.deepcopy(self.net); p2 = list(net2.parameters()); w0 = [q.detach().clone() for q in self.P]
        with torch.enable_grad(): f0 = self.net(self.XP)
        live = self.flat([torch.zeros_like(q) if op is None else torch.ones_like(q) for q, op in zip(self.P, ops)]) > 0
        nq = math.sqrt(sum(float((q * q).sum()) for q in w0))
        def Mv(x):
            W = self.Ppow(ops, self.unflat(x * live), 0.5)
            h = 1e-3 * nq / (math.sqrt(sum(float((w * w).sum()) for w in W)) + 1e-30)
            with torch.no_grad():
                for q, q0, w in zip(p2, w0, W): q.copy_(q0 + h * w)
                fp = net2(self.XP)
                for q, q0, w in zip(p2, w0, W): q.copy_(q0 - h * w)
                fm = net2(self.XP)
            g = torch.autograd.grad(f0, self.P, grad_outputs=(fp - fm) / (2 * h), retain_graph=True, allow_unused=True)
            g = [torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, self.P)]
            return lr * (2 / self.NOUT) * self.flat(self.Ppow(ops, g, 0.5)) * live
        n = int(live.numel()); MS = self.MS; Qb = torch.zeros(MS, n, device=self.XP.device); al = torch.zeros(MS, dtype=torch.float64); be = torch.zeros(MS, dtype=torch.float64)
        q = torch.randn(n, device=self.XP.device, generator=self.gen) * live; Qb[0] = q / q.norm(); m = MS
        for j in range(MS):
            w = Mv(Qb[j]); al[j] = float(w @ Qb[j])
            w = w - Qb[:j + 1].T @ (Qb[:j + 1] @ w); w = w - Qb[:j + 1].T @ (Qb[:j + 1] @ w)   # full reorthogonalisation, twice
            b = float(w.norm())
            if j + 1 < MS:
                if b < 1e-12: m = j + 1; break
                be[j] = b; Qb[j + 1] = w / b
        Tm = torch.diag(al[:m]) + torch.diag(be[:m - 1], 1) + torch.diag(be[:m - 1], -1); th, V = torch.linalg.eigh(Tm)
        th, V = th.flip(0), V.flip(1)                              # largest first
        U = Qb[:m].T @ V[:, :self.NTOP].float().to(Qb.device)
        # Ritz residuals: how well each top Ritz pair is converged (|M u - theta u| / theta)
        res = []
        for j in range(min(self.NTOP, U.shape[1])):
            r = Mv(U[:, j]) - float(th[j]) * U[:, j]; res.append(float(r.norm() / max(float(th[j]), 1e-30)))
        del Qb, f0, net2
        return U, th[:self.NTOP].tolist(), th.tolist(), res

    def dir_beta(self, U, ops):                    # effective beta of each direction: mean of the coordinates' beta, weighted by the squared coefficient
        B = []
        for p, op in zip(self.P, ops):
            b = self.beta_of(p)
            if op is None: B.append(torch.full_like(p, float('nan'), dtype=torch.float32)); continue
            if torch.is_tensor(b): B.append(('rotb', b))
            else: B.append(torch.full_like(p, b, dtype=torch.float32))
        mean, spread = [], []
        for j in range(U.shape[1]):
            parts = self.unflat(U[:, j]); num = 0.0; den = 0.0; num2 = 0.0
            for x, op, bb in zip(parts, ops, B):
                if op is None: continue
                if op[0] == 'rot': c2 = (op[1].T @ x @ op[2]) ** 2      # the coefficient in SOAP's basis (P^1/2 is diagonal there)
                else: c2 = x ** 2
                bt = bb[1] if isinstance(bb, tuple) else bb
                num += float((c2 * bt).sum()); num2 += float((c2 * bt * bt).sum()); den += float(c2.sum())
            mu = num / max(den, 1e-30); mean.append(mu); spread.append(math.sqrt(max(num2 / max(den, 1e-30) - mu * mu, 0.0)))
        return mean, spread

    # ---------- B: Gauss-Newton diagonal per mode in SOAP's current basis
    def gn_diag(self, idx):
        acc = {i: torch.zeros_like(self.P[i], dtype=torch.float32) for i in idx}
        with torch.enable_grad(): f = self.net(self.XP)
        for k in range(self.NZ):
            z = torch.randint(0, 2, f.shape, device=f.device, generator=self.gen).float() * 2 - 1
            g = torch.autograd.grad(f, [self.P[i] for i in idx], grad_outputs=z, retain_graph=k + 1 < self.NZ, allow_unused=True)
            for i, gi in zip(idx, g):
                if gi is None: continue
                Q = self.opt.state[self.P[i]]['Q']; acc[i] += (Q[0].float().T @ gi.float() @ Q[1].float()) ** 2
        return {i: (2 / self.NOUT) * acc[i] / self.NZ for i in idx}

    def stiffness(self, idx, lr, cf):
        h = self.gn_diag(idx); out = {}
        for i in idx:
            v = self.opt.state[self.P[i]]['exp_avg_sq'].float(); out[i] = (lr * cf * h[i] / (v.sqrt() + self.eps)).cpu()
        return out, {i: h[i].cpu() for i in idx}

    # ---------- the run
    def start(self, step, lr, cf=1.0):
        t0 = time.time(); self.lr0 = lr
        self.idx = self.mode_tensors()
        self.ops0 = self.ops()
        self.w0 = [q.detach().clone() for q in self.P]
        U, top, allth, res = self.lanczos(self.ops0, lr * cf); self.U = U
        bm, bs = self.dir_beta(U, self.ops0)
        a_k, h_k = self.stiffness(self.idx, lr, cf)
        self.out = dict(step0=step, lr=lr, cf0=cf, names=self.names, idx=self.idx,
                        A=dict(a_top=top, ritz_all=allth, ritz_res=res, beta_mean=bm, beta_spread=bs),
                        B=dict(a_start=a_k, h_start=h_k, beta_start={i: (self.beta_of(self.P[i]).cpu() if torch.is_tensor(self.beta_of(self.P[i])) else self.beta_of(self.P[i])) for i in self.idx},
                               v_start={i: self.opt.state[self.P[i]]['exp_avg_sq'].float().cpu() for i in self.idx}))
        self.Y = [self.coords()]; self.G = []
        self.acc = {i: dict(gg=torch.zeros_like(self.P[i], dtype=torch.float32), g0=torch.zeros_like(self.P[i], dtype=torch.float32), g1=torch.zeros_like(self.P[i], dtype=torch.float32),
                            uu=torch.zeros_like(self.P[i], dtype=torch.float32), u0=torch.zeros_like(self.P[i], dtype=torch.float32), u1=torch.zeros_like(self.P[i], dtype=torch.float32), n=0, nu=0) for i in self.idx}
        self.gprev = {i: None for i in self.idx}; self.dprev = {i: None for i in self.idx}; self.Qs = {}
        self.Wprev = [q.detach().clone() for q in self.P]; self.zprev = None
        lp, g = self.probe_grad(); self.after_grad(g, first=True)
        print(f'osc: start at step {step}: {len(self.idx)} mode tensors ({sum(self.P[i].numel() for i in self.idx)} modes), top a {top[0]:.1f}, '
              f'Ritz residual of the top 5 {[round(r, 3) for r in res[:5]]}, setup {time.time() - t0:.0f} s', flush=True)

    def coords(self):
        D = [q.detach() - w for q, w in zip(self.P, self.w0)]
        return (self.U.T @ self.flat(self.Ppow(self.ops0, D, -0.5))).cpu()

    def after_grad(self, g, first=False):
        """pairs of consecutive steps, both projected into ONE basis: the probe gradients g_t-1, g_t into SOAP's current basis (the one
        that will process g_t); the weight changes of steps t-1, t into the basis step t used (SOAP refreshes after its update)"""
        z = self.flat(self.Ppow(self.ops0, g, 0.5)); self.G.append((self.U.T @ z).cpu())
        cp = float((z @ self.zprev) / (z.norm() * self.zprev.norm() + 1e-30)) if self.zprev is not None else float('nan'); self.zprev = z
        for i in self.idx:
            Q = self.opt.state[self.P[i]]['Q']; A_ = self.acc[i]
            if not first:
                d = self.P[i].detach().float() - self.Wprev[i].float()
                if self.dprev[i] is not None:
                    QL, QR = self.Qs[i]; u1 = QL.T @ d @ QR; u0 = QL.T @ self.dprev[i] @ QR
                    A_['uu'] += u1 * u0; A_['u0'] += u0 ** 2; A_['u1'] += u1 ** 2; A_['nu'] += 1
                self.dprev[i] = d
            QL, QR = Q[0].float(), Q[1].float(); gi = g[i].float()
            if self.gprev[i] is not None:
                g1 = QL.T @ gi @ QR; g0 = QL.T @ self.gprev[i] @ QR
                A_['gg'] += g1 * g0; A_['g0'] += g0 ** 2; A_['g1'] += g1 ** 2; A_['n'] += 1
            self.gprev[i] = gi.clone(); self.Qs[i] = (QL.clone(), QR.clone())
        self.Wprev = [q.detach().clone() for q in self.P]
        return cp

    def after_step(self, step, lr, loss_train, cf):
        lp, g = self.probe_grad(); self.Y.append(self.coords()); cp = self.after_grad(g)
        for k, v in (('step', step), ('loss_probe', lp), ('loss_train', float(loss_train)), ('clip', float(cf)), ('cos_prev', cp), ('lr', lr)): self.rec[k].append(v)

    def finish(self, path, lr, cf):
        t0 = time.time()
        U1, top1, all1, res1 = self.lanczos(self.ops(), lr * cf)
        ov = torch.linalg.svdvals(self.U.T @ U1).cpu()                 # cosines of the principal angles between the start and end top subspaces
        a_end, h_end = self.stiffness(self.idx, lr, cf)
        self.out['A'].update(Y=torch.stack(self.Y), G=torch.stack(self.G), a_top_end=top1, ritz_res_end=res1, subspace_cos=ov.tolist())
        self.out['B'].update(a_end=a_end, h_end=h_end, beta_end={i: (self.beta_of(self.P[i]).cpu() if torch.is_tensor(self.beta_of(self.P[i])) else self.beta_of(self.P[i])) for i in self.idx}, sums={i: {k: (v.cpu() if torch.is_tensor(v) else v) for k, v in A_.items()} for i, A_ in self.acc.items()})
        self.out['C'] = self.rec
        torch.save(self.out, path)
        print(f'osc: wrote {path}; end top a {top1[0]:.1f}; top-{len(ov)} subspace cosines median {float(ov.median()):.3f}; finish {time.time() - t0:.0f} s', flush=True)


class RingProbe:
    """F12's ring test (GRADIENT_FLUCTUATION_FACTS.md; $SCRATCH/kx_tests/ring_test.py) inside the harness, so the optimizer runs its own code
    (the Kalman gains adapt; the per-mode gains of --soap_kal_permode 4 are used). Identical measurement: every mode of the BLK block's 2-D
    weight matrices, the clipped training-batch gradient in SOAP's basis fixed at the start, TSTEPS steps, the first DROP dropped; per mode
    a = lr lambda / sqrt(v) (lambda: Gauss-Newton diagonal from NPR Gaussian output cotangents on HB random training pairs) and the
    autocorrelation of the centred series to MAXLAG. Added: lags 2-4, and a second table by deciles of the mode's own momentum b = 1 - K."""
    def __init__(self, net, opt, a, xh, blk='blocks.1.', npr=32, drop=50, maxlag=400):
        self.net, self.opt, self.a, self.xh, self.blk, self.npr, self.drop, self.maxlag = net, opt, a, xh, blk, npr, drop, maxlag
        self.t = 0

    def beta(self, p):
        s = self.opt.state[p]
        if s.get('Kv') is not None: return (1 - s['Kv'].float()).clone()
        if 'K' in s and self.a.soap_kal: return torch.full_like(p, float(1 - s['K']), dtype=torch.float32)
        g = next(g for g in self.opt.param_groups if any(q is p for q in g['params'])); return torch.full_like(p, float(g['betas'][0]), dtype=torch.float32)

    def start(self, lr, T):
        t0 = time.time(); self.lr = lr; self.L = []
        for n_, p in self.net.named_parameters():
            if not (n_.startswith(self.blk) and p.dim() == 2): continue
            s = self.opt.state[p]; Q = s.get('Q', [])
            if len(Q) != 2 or not len(Q[0]) or not len(Q[1]): continue
            v = s['exp_avg_sq'].float() / (1 - 0.95 ** s['step'])
            self.L.append(dict(n=n_, p=p, QL=Q[0].float().clone(), QR=Q[1].float().clone(), v=v, b0=self.beta(p)))
        with torch.enable_grad(): f = self.net(self.xh)
        gen = torch.Generator(device=f.device); gen.manual_seed(4243); lam = [torch.zeros_like(l['v']) for l in self.L]
        for k in range(self.npr):
            u = torch.randn(f.shape, device=f.device, generator=gen)
            g = torch.autograd.grad(f, [l['p'] for l in self.L], grad_outputs=u, retain_graph=k < self.npr - 1)
            for i, (l, gi) in enumerate(zip(self.L, g)): lam[i] += (l['QL'].T @ gi.float() @ l['QR']) ** 2
        for l, x in zip(self.L, lam): l['a'] = (lr * x * (2 / f.numel()) / self.npr / (l['v'].sqrt() + 1e-8)).flatten()
        self.H = [torch.empty(T, l['v'].numel(), device=f.device) for l in self.L]; del f
        print(f'ring: {len(self.L)} matrices of {self.blk} ({sum(l["v"].numel() for l in self.L)} modes), {T} steps; setup {time.time() - t0:.0f} s', flush=True)

    def after_step(self):                                  # p.grad still holds this step's clipped training gradient
        for i, l in enumerate(self.L): self.H[i][self.t] = (l['QL'].T @ l['p'].grad.float() @ l['QR']).flatten()
        self.t += 1

    def finish(self, path, tag):
        nT = self.t - self.drop                                # lags must be shorter than the series (a 200-step run crashed on lag 200, 2026-10-18)
        LAGS = tuple(k for k in (1, 2, 3, 4, 5, 10, 20, 50, 100, 200, 400) if k <= self.maxlag and k < nT); A_, B0, B1, ACF = [], [], [], []
        for i, l in enumerate(self.L):
            X = self.H[i][self.drop:self.t]; X = X - X.mean(0); n = X.shape[0]
            for c0 in range(0, X.shape[1], 32768):
                Xc = X[:, c0:c0 + 32768]; Fx = torch.fft.rfft(Xc, n=2 * n, dim=0); ac = torch.fft.irfft(Fx * Fx.conj(), n=2 * n, dim=0)[:self.maxlag + 1]
                ACF.append((ac / ac[:1].clamp_min(1e-30))[list(LAGS)].T.cpu())
            A_.append(l['a'].cpu()); B0.append(l['b0'].flatten().cpu()); B1.append(self.beta(l['p']).flatten().cpu())
        a = torch.cat(A_); b0 = torch.cat(B0); b1 = torch.cat(B1); acf = torch.cat(ACF); M = a.numel(); out = dict(tag=tag, lags=LAGS, modes=M, steps=self.t - self.drop)
        def hb(am, bm):
            c = (1 + bm - (1 - bm) * am) / (2 * math.sqrt(bm)) if bm > 0 else 2.0
            return 2 * math.pi / math.acos(c) if -1 < c < 1 else float('inf')
        print(f'== {tag}: {len(self.L)} matrices of {self.blk} ({M} modes), {self.t - self.drop} steps after a {self.drop}-step settle', flush=True)
        for key, val in (('a', a), ('b', b0)):
            o_ = torch.argsort(val); rows = []
            print(f'   by deciles of {"a = lr lambda / sqrt(v)" if key == "a" else "the mode own momentum b = 1 - K at the start"}:  mean ACF at lags ' + '/'.join(map(str, LAGS)), flush=True)
            for j in range(10):
                ix = o_[j * M // 10:(j + 1) * M // 10]; am = float(a[ix].median()); bm = float(b0[ix].median()); m_ = acf[ix].mean(0)
                row = dict(a=am, b=bm, b_end=float(b1[ix].median()), pred_period=hb(am, bm), acf=[float(x) for x in m_], frac_lag1_neg=float((acf[ix, 0] < 0).float().mean()))
                rows.append(row)
                print(f'   decile {j + 1:2d}: a {am:.2e}  b {bm:.4f} (end {row["b_end"]:.4f})  predicted own period {row["pred_period"]:7.0f} | share lag-1 < 0 {row["frac_lag1_neg"]:.2f} | '
                      + ' '.join(f'{x:+.2f}' for x in row['acf']), flush=True)
            out[key] = rows
        out['b_quantiles_start'] = [float(x) for x in torch.quantile(b0[torch.randperm(M)[:500000]], torch.tensor([0.01, 0.1, 0.5, 0.9, 0.99]))]
        out['b_quantiles_end'] = [float(x) for x in torch.quantile(b1[torch.randperm(M)[:500000]], torch.tensor([0.01, 0.1, 0.5, 0.9, 0.99]))]
        print(f'   momentum b = 1 - K over the modes, quantiles 1/10/50/90/99 %: start {out["b_quantiles_start"]}, end {out["b_quantiles_end"]}', flush=True)
        import json; json.dump(out, open(path, 'w')); print(f'ring: wrote {path}', flush=True)


class RespProbe:
    """STABLE_PER_MODE_OPTIMIZER.md 17.7 M1: the per-mode response a_k = 1 - g_k(after) / g_k(before) of the run's own steps. For NM modes
    of the BLK block's 2-D weight matrices in SOAP's basis fixed at the start, sampled evenly over the deciles of a = lr lambda / sqrt(v)
    (lambda: Gauss-Newton diagonal from NPR Gaussian output cotangents, as RingProbe), it records per step:
      G0: the step's raw (unclipped) training-batch gradient coordinate (p.grad / clip factor),
      G1: the gradient coordinate on the SAME batch at the weights after the step (one extra forward and backward),
      D:  the weight change's coordinate.
    Nothing else is changed; the optimizer runs its own code. Saved to --resp_dir/resp_s{seed}.pt; analysed by resp_report.py."""
    def __init__(self, net, opt, a, xh, blk='blocks.1.', npr=32, nm=16384, seed=0):
        self.net, self.opt, self.a, self.xh, self.blk, self.npr, self.nm, self.seed = net, opt, a, xh, blk, npr, nm, seed
        self.t = 0

    def start(self, lr, T):
        t0 = time.time(); self.L = []
        for n_, p in self.net.named_parameters():
            if not (n_.startswith(self.blk) and p.dim() == 2): continue
            s = self.opt.state[p]; Q = s.get('Q', [])
            if len(Q) != 2 or not len(Q[0]) or not len(Q[1]): continue
            v = s['exp_avg_sq'].float() / (1 - 0.95 ** s['step'])
            self.L.append(dict(n=n_, p=p, QL=Q[0].float().clone(), QR=Q[1].float().clone(), v=v))
        with torch.enable_grad(): f = self.net(self.xh)
        gen = torch.Generator(device=f.device); gen.manual_seed(4243); lam = [torch.zeros_like(l['v']) for l in self.L]
        for k in range(self.npr):
            u = torch.randn(f.shape, device=f.device, generator=gen)
            g = torch.autograd.grad(f, [l['p'] for l in self.L], grad_outputs=u, retain_graph=k < self.npr - 1)
            for i, (l, gi) in enumerate(zip(self.L, g)): lam[i] += (l['QL'].T @ gi.float() @ l['QR']) ** 2
        del f
        lam_all = torch.cat([(x * (2 / self.xh[0].numel() / self.xh.shape[0]) / self.npr).flatten() for x in lam])
        v_all = torch.cat([l['v'].flatten() for l in self.L]); a_all = lr * lam_all / (v_all.sqrt() + 1e-8)
        owner = torch.cat([torch.full((l['v'].numel(),), i, device=v_all.device) for i, l in enumerate(self.L)])
        local = torch.cat([torch.arange(l['v'].numel(), device=v_all.device) for l in self.L])
        o_ = torch.argsort(a_all); M = a_all.numel(); per = self.nm // 10; gsel = torch.Generator(device='cpu'); gsel.manual_seed(77 + self.seed); idx = []
        for j in range(10):
            dec = o_[j * M // 10:(j + 1) * M // 10]; idx.append(dec[torch.randperm(dec.numel(), generator=gsel)[:per].to(dec.device)])
        self.idx = torch.cat(idx); self.own, self.loc = owner[self.idx], local[self.idx]
        self.sel = [(i, self.loc[self.own == i]) for i in range(len(self.L))]
        order = torch.cat([torch.nonzero(self.own == i).flatten() for i in range(len(self.L))]); self.order = order
        self.meta = dict(a=a_all[self.idx][order].cpu(), lam=lam_all[self.idx][order].cpu(), v=v_all[self.idx][order].cpu(),
                         decile=(torch.arange(self.nm // 10 * 10, device=v_all.device) // per)[order].cpu(), lr=lr,
                         names=[self.L[int(i)]['n'] for i in self.own[order]])
        n = self.idx.numel(); dev = v_all.device
        self.G0 = torch.empty(T, n, device=dev); self.G1 = torch.empty(T, n, device=dev); self.D = torch.empty(T, n, device=dev)
        self.cf, self.L0, self.L1 = [], [], []
        self.prev = [l['p'].detach().float().clone() for l in self.L]
        print(f'resp: {len(self.L)} matrices of {self.blk} ({M} modes), {n} sampled over the deciles of a, {T} steps; setup {time.time() - t0:.0f} s', flush=True)

    def coords(self, mats):
        return torch.cat([(l['QL'].T @ m.float() @ l['QR']).flatten()[ix] for (i, ix), l, m in zip(self.sel, self.L, mats)])

    def after_step(self, xb, yb, cf, loss):              # p.grad holds this step's clipped training gradient; weights are already updated
        g0 = self.coords([l['p'].grad / max(cf, 1e-12) for l in self.L])
        with torch.enable_grad():
            l1 = F.mse_loss(self.net(xb), yb); g = torch.autograd.grad(l1, [l['p'] for l in self.L])
        g1 = self.coords(g); d = self.coords([l['p'].detach().float() - pv for l, pv in zip(self.L, self.prev)])
        self.prev = [l['p'].detach().float().clone() for l in self.L]
        self.G0[self.t] = g0; self.G1[self.t] = g1; self.D[self.t] = d
        self.cf.append(float(cf)); self.L0.append(float(loss)); self.L1.append(float(l1)); self.t += 1

    def finish(self, path):
        torch.save(dict(G0=self.G0[:self.t].cpu(), G1=self.G1[:self.t].cpu(), D=self.D[:self.t].cpu(), cf=self.cf, loss_before=self.L0,
                        loss_after=self.L1, **self.meta), path)
        print(f'resp: wrote {path} ({self.t} steps)', flush=True)
