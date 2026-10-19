"""ANALYSIS (fork, 2026-10-18): which approximation breaks the per-mode rule inside a layer, the Kronecker factorisation or the
curvature batch? (STABLE_PER_MODE_OPTIMIZER.md, open question 1.) For one layer l at a time, the step restricted to that layer,
F_l g = c (G_l + mu)^-1 g, with G_l = (2/N) J_l^T J_l the EXACT Gauss-Newton block of the layer on a curvature batch (applied by conjugate
gradient: exact J_l^T u by autograd, J_l v by central differences), against the Kronecker form of kfac_topa.py. True top a of
(2/N) J_l F_l J_l^T on the probe batch (Lanczos). With the curvature from the probe batch itself the exact block gives at most c by
construction (a check of the machinery); from another batch it measures the batch-to-batch mismatch alone.
  SET=blocks.1. (or all): every layer of the set at once, each from its exact block (block-diagonal), against the Kronecker form.
  python kfac_exact.py  (env SEED, CK, LAYERS or SET, DELTAS, FORMS, MAL, CGIT, CGTOL; data, net and probe batches as kfac_topa.py)"""
import os, math, json, time, copy, torch
import kfac_topa as K
E = os.environ.get; CK = E('CK', 'soap:24000'); MAL = int(E('MAL', 15)); CGIT = int(E('CGIT', 150)); CGTOL = float(E('CGTOL', 1e-4))
LAYERS = E('LAYERS', 'blocks.0.attn.proj,blocks.2.attn.v,blocks.1.mlp.fc1').split(','); DELTAS = [float(x) for x in E('DELTAS', '1e-2,1e-3').split(',')]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/kfac_exact_s{K.SEED}.json')); log = K.log; net, params = K.net, K.params

def layer_gn(X, keep):                                               # v (layer params only) -> G_l v on batch X
    f = net(X); N = f.numel(); idx = sorted(keep); P = [params[i] for i in idx]; net2 = copy.deepcopy(net); p2 = list(net2.parameters())
    w0 = [params[i].detach().clone() for i in idx]
    @torch.no_grad()
    def Jv(V):
        nv = math.sqrt(sum(float((v * v).sum()) for v in V)) + 1e-30; nq = math.sqrt(sum(float((q * q).sum()) for q in w0)); h = 1e-3 * nq / nv
        for i, q0, v in zip(idx, w0, V): p2[i].copy_(q0 + h * v)
        fp = net2(X)
        for i, q0, v in zip(idx, w0, V): p2[i].copy_(q0 - h * v)
        fm = net2(X)
        for i, q0 in zip(idx, w0): p2[i].copy_(q0)
        return (fp - fm) / (2 * h)
    def G(V): return [(2 / N) * g for g in torch.autograd.grad(f, P, grad_outputs=Jv(V), retain_graph=True)]
    return G, idx

def cg(Aop, B, mu):                                                  # solve (A + mu) x = B, lists of tensors
    dot = lambda a, b: sum(float((x * y).sum()) for x, y in zip(a, b))
    x = [torch.zeros_like(b) for b in B]; r = [b.clone() for b in B]; p = [b.clone() for b in B]; rr = dot(r, r); b0 = math.sqrt(rr); it = 0
    for it in range(CGIT):
        Ap = [a + mu * q for a, q in zip(Aop(p), p)]; al = rr / dot(p, Ap)
        x = [xi + al * pi for xi, pi in zip(x, p)]; r = [ri - al * ai for ri, ai in zip(r, Ap)]; rn = dot(r, r)
        if math.sqrt(rn) < CGTOL * b0: break
        p = [ri + (rn / rr) * pi for ri, pi in zip(r, p)]; rr = rn
    STATS.append((it + 1, math.sqrt(rn) / (b0 + 1e-30))); return x

def exact_F(X, keep, mu):
    G, idx = layer_gn(X, keep)
    def Fn(Gall):
        sol = cg(G, [Gall[i] for i in idx], mu); out = [torch.zeros_like(g) for g in Gall]
        for i, s in zip(idx, sol): out[i] = K.C * s
        return out
    return Fn

def exact_F_set(X, keeps, mu):                                       # every layer of the set steps at once, each from its own exact block
    f = net(X); N = f.numel(); net2 = copy.deepcopy(net); p2 = list(net2.parameters()); w0 = [q.detach().clone() for q in params]
    def G_of(idx):
        P = [params[i] for i in idx]
        @torch.no_grad()
        def Jv(V):
            nv = math.sqrt(sum(float((v * v).sum()) for v in V)) + 1e-30; nq = math.sqrt(sum(float((w0[i] * w0[i]).sum()) for i in idx)); h = 1e-3 * nq / nv
            for i, v in zip(idx, V): p2[i].copy_(w0[i] + h * v)
            fp = net2(X)
            for i, v in zip(idx, V): p2[i].copy_(w0[i] - h * v)
            fm = net2(X)
            for i in idx: p2[i].copy_(w0[i])
            return (fp - fm) / (2 * h)
        return lambda V: [(2 / N) * g for g in torch.autograd.grad(f, P, grad_outputs=Jv(V), retain_graph=True)]
    ops = [(sorted(k), G_of(sorted(k))) for k in keeps]
    def Fn(Gall):
        out = [torch.zeros_like(g) for g in Gall]
        for idx, G in ops:
            for i, x in zip(idx, cg(G, [Gall[i] for i in idx], mu)): out[i] = K.C * x
        return out
    return Fn

STATS = []
kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
Ad, JT, N = K.operator(lambda G: [g * K.C for g in G]); th, _ = K.lanczos(Ad, N, K.MA); ltop = float(th[0]) / K.C
log(f'== {CK} seed {K.SEED}: true top lambda {ltop:.4e}; c {K.C}; layers {LAYERS}; deltas {DELTAS}')
KF = {src: K.curvature(K.XO if src == 'other' else K.XP) for src in ('other', 'same')}
R = dict(ck=CK, seed=K.SEED, lambda_top=ltop, rows=[])
SET = E('SET', '')
if SET:                                                              # all layers of the set together: Kronecker and exact blocks
    mods = [(n, m) for n, m in K.MODS if (SET == 'all' or n.startswith(SET))]
    keeps = [{K.PIDX[id(m.weight)]} | ({K.PIDX[id(m.bias)]} if m.bias is not None else set()) for n, m in mods]; allk = set().union(*keeps)
    log(f'   set {SET}: {len(mods)} layers ({", ".join(n for n, _ in mods)})')
    for delta in DELTAS:
        mu = delta * ltop
        for form in E('FORMS', 'kron,exact').split(','):
            t0 = time.time(); STATS.clear()
            if form == 'kron':
                F0 = K.make_F(*KF['other'], 'kron', mu); Fn = lambda G, F0=F0: [y if i in allk else torch.zeros_like(y) for i, y in enumerate(F0(G))]
            else: Fn = exact_F_set(K.XO, keeps, mu)
            Ad, JT, N = K.operator(Fn); th, q = K.lanczos(Ad, N, MAL); sh = K.shares(Fn, JT, q)
            cgi = (max(x[0] for x in STATS), max(x[1] for x in STATS)) if STATS else (0, 0.0)
            R['rows'].append(dict(set=SET, layers=[n for n, _ in mods], delta=delta, form=form, src='other', top_a=[float(x) for x in th[:5]], shares=sh, cg_max_iter=cgi[0], cg_max_relres=cgi[1]))
            log(f'   set {SET} delta {delta:.0e} {form:5s} curvature other: top a {th[0]:8.3f} (next {th[1]:.2f}, {th[2]:.2f}, {th[3]:.2f}, {th[4]:.2f}) | top direction: '
                + ', '.join(f'{k} {v:.2f}' for k, v in sh) + (f' | CG <= {cgi[0]} it, res <= {cgi[1]:.1e}' if STATS else '') + f' ({time.time() - t0:.0f}s)')
            json.dump(R, open(OUT, 'w'))
    LAYERS = []
for name in LAYERS:
    li = [i for i, (n, m) in enumerate(K.MODS) if n == name][0]; m = K.MODS[li][1]
    keep = {K.PIDX[id(m.weight)]} | ({K.PIDX[id(m.bias)]} if m.bias is not None else set())
    for delta in DELTAS:
        mu = delta * ltop
        for form in ('kron', 'exact'):
            for src in ('other', 'same'):
                if form == 'exact' and src == 'same' and (name != LAYERS[0] or delta != DELTAS[0]): continue   # the check: one case
                t0 = time.time(); STATS.clear()
                if form == 'kron':
                    F0 = K.make_F(*KF[src], 'kron', mu); Fn = lambda G, F0=F0: [y if i in keep else torch.zeros_like(y) for i, y in enumerate(F0(G))]
                else: Fn = exact_F(K.XO if src == 'other' else K.XP, keep, mu)
                Ad, JT, N = K.operator(Fn); th, _ = K.lanczos(Ad, N, MAL)
                cgi = (max(s[0] for s in STATS), max(s[1] for s in STATS)) if STATS else (0, 0.0)
                R['rows'].append(dict(layer=name, delta=delta, form=form, src=src, top_a=[float(x) for x in th[:3]], cg_max_iter=cgi[0], cg_max_relres=cgi[1]))
                log(f'   {name:20s} delta {delta:.0e} {form:5s} curvature {src:5s}: top a {th[0]:8.3f} (next {th[1]:.2f}, {th[2]:.2f})'
                    + (f'  | CG at most {cgi[0]} iterations, residual <= {cgi[1]:.1e}' if STATS else '') + f'  ({time.time() - t0:.0f}s)')
        json.dump(R, open(OUT, 'w'))
log('wrote', OUT)
