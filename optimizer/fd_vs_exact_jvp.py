"""ANALYSIS (2026-10-18): finite-difference vs exact Jacobian-vector products on the SOAP 24k checkpoint (seed 3, the 32-pair batch R of
repr_routes.py). Part 1 (fd_steps): J v error for a random and the gradient direction at central-difference steps h = h_rel x weight norm.
Part 2 (top): top Ritz values of (2/N) J^T J by 40 Lanczos steps with the h_rel = 1e-3 central difference (used by kfac_topa.py,
recon_a.py, ring_lr.py, ring_test.py, spectral.py, aeos.py, osc_probe.py before 2026-10-18) vs exact forward-mode AD, and the error of
the finite-difference G u along the exact top eigenvector. Results 2026-10-18: h_rel 1e-3 is 0.04 % off along a random direction and 67 %
along the gradient; top eigenvalue 194.0 exact vs 180.3, next four 143/141/126/122 vs 105/78/71/61; 20 % off along the top eigenvector.
Login GPU, about 3 min.  PART=fd_steps|top python fd_vs_exact_jvp.py"""
import os
if os.environ.get('PART', 'top') == 'fd_steps':
    import os, sys, math, copy; sys.path.insert(0, '/global/u2/c/cainslie/Pushforward_hardness/optimizer'); os.environ['SMOKE'] = '1'
    import torch, repr_routes as R
    from torch.func import jvp, functional_call
    net, params = R.net, R.params
    net.load_state_dict(torch.load(os.path.expandvars('$SCRATCH/swin_long24/state/L_soap_s3/state_24000.pt'), weights_only=False, map_location='cpu')['net'])
    X = R.XR; names = [n for n, _ in net.named_parameters()]; w0 = {n: p.detach().clone() for n, p in net.named_parameters()}
    nq = math.sqrt(sum(float((p * p).sum()) for p in w0.values())); print('total weight norm', nq)
    torch.manual_seed(0)
    g = R.grad(R.XR, R.YR)
    dirs = {'random': [torch.randn_like(p) for p in params], 'gradient': [-x for x in g]}
    from torch.nn.attention import sdpa_kernel, SDPBackend
    for tag, V in dirs.items():
        vn = math.sqrt(sum(float((v * v).sum()) for v in V)); V = [v / vn for v in V]
        with sdpa_kernel(SDPBackend.MATH):
            _, Jv = jvp(lambda *ps: functional_call(net, dict(zip(names, ps)), (X,)), tuple(w0[n] for n in names), tuple(V))
        for hrel in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
            h = hrel * nq
            with torch.no_grad():
                for p, n, v in zip(params, names, V): p.copy_(w0[n] + h * v)
                fp = net(X)
                for p, n, v in zip(params, names, V): p.copy_(w0[n] - h * v)
                fm = net(X)
                for p, n in zip(params, names): p.copy_(w0[n])
            fd = (fp - fm) / (2 * h)
            print(f'{tag:8s} h_rel {hrel:.0e} (perturbation norm {h:.3g}): |FD - exact| / |exact| = {float((fd - Jv).norm() / Jv.norm()):.3e}, |exact| {float(Jv.norm()):.3e}')
else:
    import os, sys, math; sys.path.insert(0, '/global/u2/c/cainslie/Pushforward_hardness/optimizer'); os.environ['SMOKE'] = '1'
    import torch, repr_routes as R
    from torch.func import jvp, functional_call
    from torch.nn.attention import sdpa_kernel, SDPBackend
    net, params = R.net, R.params; names = [n for n, _ in net.named_parameters()]
    net.load_state_dict(torch.load(os.path.expandvars('$SCRATCH/swin_long24/state/L_soap_s3/state_24000.pt'), weights_only=False, map_location='cpu')['net'])
    X = R.XR; f0 = net(X); N = f0.numel(); w0 = tuple(p.detach().clone() for p in params)
    def Jv_exact(V):
        with sdpa_kernel(SDPBackend.MATH):
            return jvp(lambda *ps: functional_call(net, dict(zip(names, ps)), (X,)), w0, tuple(V))[1]
    def G_exact(V):
        u = Jv_exact(V); g = torch.autograd.grad(f0, params, grad_outputs=u, retain_graph=True, allow_unused=True)
        return [(2 / N) * (torch.zeros_like(q) if gi is None else gi) for gi, q in zip(g, params)]
    G_fd, _ = R.gn(X)
    for tag, Gv in (('finite difference 1e-3', G_fd), ('exact jvp', G_exact)):
        th, U, res = R.lanczos_param(Gv, 40, seed=0)
        print(f'{tag:24s}: top Ritz values {[round(t, 2) for t in th[:6]]}, rel. residual of the top {res[0] / th[0]:.2e}', flush=True)
        if tag == 'exact jvp':
            u = R.unflat(U[:, 0]); a = R.flat(G_exact(u)); b = R.flat(G_fd(u))
            print(f'   along the exact top eigenvector: u.G_exact.u {float(U[:,0] @ a):.3f}, u.G_fd.u {float(U[:,0] @ b):.3f}, |G_fd u - G_exact u| / |G_exact u| {float((a - b).norm() / a.norm()):.3e}')
