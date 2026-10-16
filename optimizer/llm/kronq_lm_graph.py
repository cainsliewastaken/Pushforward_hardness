"""TEST (2026-10-16): KronQLM with the per-layer step replayed as CUDA graphs, to remove Python and kernel-launch overhead.
kronq_lm.py and kronq_main.py are not edited; the arithmetic is theirs.

Why: profiled on the Swin (embed 256, depth 4; job 59868039) the optimizer step took ~113 ms of CPU time for ~40 ms of GPU work
(27 layers, ~6000 kernel launches per training step), so the GPU waited on Python.

What changes, and only this:
  - a layer with no refresh due (and with has_prev) runs its step - rotation into the basis, kronq_main._update, rotation back,
    the weight update - as one recorded CUDA graph, replayed each step. A refresh step, and the step right after one, run eagerly
    as in KronQLM. The graph reads fixed buffers, so after a refresh the new bases / eigenvalues / transported state are copied
    into them (same values);
  - the KronQ layers' gradients are zeroed in place instead of set to None, so their buffers keep their addresses;
  - the statistics EMA and the decay use foreach calls over all layers (same arithmetic);
  - the per-mode update inside the graph is the uncompiled kronq_main._update (KronQLM uses its torch.compile'd copy, which can
    differ in rounding; with KL._update_c = KM._update the two optimizers agree bit for bit, see test_kronq_lm_graph in swin_study).
Single process only (no DDP).
"""
import torch
import kronq_lm as KL
import kronq_main as KM
from kronq_lm import KronQLM, _fp32


class KronQLMGraph(KronQLM):
    def __init__(self, *args, graphs=True, **kw):
        super().__init__(*args, **kw)
        assert self.world == 1, 'KronQLMGraph: single process only'
        self.use_graphs = graphs
        self._g = {}                     # layer index -> (graph, buffers)
        self.n_replay = self.n_eager = self.n_capture = 0

    def zero_grad(self):
        kron = {id(p) for L in self.layers for p in L.mod.parameters()}
        keep = [p.grad for L in self.layers for p in L.mod.parameters() if p.grad is not None]
        if keep: torch._foreach_zero_(keep)
        for p in self.model.parameters():
            if id(p) not in kron: p.grad = None

    # ---------------- the per-layer step (same arithmetic as KronQLM.step's phase 2 for a layer with no refresh)
    def _plain(self, L):
        h = self.h
        with _fp32(): G = L.to_basis(L.grad())
        D = KM._update(G, L.C, L.u, L.hv[0], L.hv[1], True, L.S.e, L.A.e, self._lr_t, self.lam_scale,
                       h['b1'], h['beta_u'], h['u_clamp'], h['reltol'])
        with _fp32(): L.apply(self._lr_t * L.from_basis(D))

    def _bind(self, L, buf):
        """point the layer's state at the graph's buffers, copying the current values in."""
        for name, obj, attr in (('C', L, 'C'), ('u', L, 'u'), ('SU', L.S, 'U'), ('SUr', L.S, 'Ur'), ('Se', L.S, 'e'),
                                ('AU', L.A, 'U'), ('AUr', L.A, 'Ur'), ('Ae', L.A, 'e')):
            v = getattr(obj, attr)
            if v is None: continue
            if name not in buf: buf[name] = v.clone()
            elif buf[name].data_ptr() != v.data_ptr(): buf[name].copy_(v)
            setattr(obj, attr, buf[name])
        for i in (0, 1):
            k = f'hv{i}'
            if k not in buf: buf[k] = L.hv[i].clone()
            elif buf[k].data_ptr() != L.hv[i].data_ptr(): buf[k].copy_(L.hv[i])
        L.hv = (buf['hv0'], buf['hv1'])

    def _run_plain(self, l, L):
        if not self.use_graphs or L.mod.weight.grad is None:
            self._plain(L); self.n_eager += 1; return
        ptrs = tuple(p.grad.data_ptr() for p in L.mod.parameters())
        if l in self._g and self._g[l][1]['grad_ptrs'] != ptrs:     # autograd gave this layer a new gradient buffer: record again
            del self._g[l]
        if l not in self._g:
            buf = {'grad_ptrs': ptrs}; self._bind(L, buf)
            g = torch.cuda.CUDAGraph()
            torch.cuda.synchronize()
            with torch.cuda.graph(g): self._plain(L)          # recorded, not executed
            self._g[l] = (g, buf); self.n_capture += 1
        else:
            self._bind(L, self._g[l][1])                       # after a refresh: new values into the same buffers
        self._g[l][0].replay(); self.n_replay += 1

    # ---------------- one step: KronQLM.step with the plain layers replayed and foreach EMA / decay
    def step(self, lr=None):
        h = self.h; self.t += 1; t = self.t
        lr = self.lr if lr is None else lr; frac = lr / self.lr_max
        if (t - 1) % max(1, h['stats_every']) == 0:
            pend = [L.name for L in self.layers if L.nA is None or L.nS is None]
            if pend: raise RuntimeError(f'statistics step {t} without statistics for {pend[:3]}')
            with torch.no_grad(), _fp32():
                beta = h['beta_stats']; olds, news = [], []
                for L in self.layers:
                    for B, nF in ((L.A, L.nA), (L.S, L.nS)):
                        newF, newR = nF
                        if B.F is None: B.F, B.Fr = newF, newR; continue
                        olds.append(B.F); news.append(newF)
                        if B.rem: olds.append(B.Fr); news.append(newR)
                    L.nA = L.nS = None
                if olds: torch._foreach_mul_(olds, beta); torch._foreach_add_(olds, news, alpha=1 - beta)
        with torch.no_grad():
            self._lr_t.fill_(float(lr))
            due = [l for l, L in enumerate(self.layers) if t >= L.next_ref and L.S.F is not None and L.A.F is not None]
            old = {}; mine = []
            for l in due:                                            # phase 1 (as KronQLM)
                L = self.layers[l]; ok = L.S.e is not None and L.A.e is not None; gd = 0.0
                if ok:
                    with _fp32(): G = L.to_basis(L.grad())
                    gd = float((G * self._push(L, G)).sum()); del G
                old[l] = (ok, gd, L.S.U, L.S.Ur, L.A.U, L.A.Ur)
                mine += [L.S, L.A]
            if mine:
                with _fp32(): KL._refresh_many(mine, h['eig_iters'])
            for l, L in enumerate(self.layers):                      # phase 2
                if l in old:
                    ok, gd_old, SU, SUr, AU, AUr = old.pop(l)
                    with _fp32():
                        VS = self._sync(L.S, SU, SUr, 0); VA = self._sync(L.A, AU, AUr, 0)
                        tr = lambda T, sq=False: L.A.transport(L.S.transport(T, VS, 'L', sq), VA, 'R', sq)
                        L.C = tr(L.C.float()).to(L.C.dtype)
                        L.u = tr(L.u.float(), True).to(L.u.dtype)
                        L.hv = (L.S.transport(L.hv[0][:, None], VS, 'L', True)[:, 0], L.A.transport(L.hv[1][None, :], VA, 'R', True)[0])
                    L.has_prev = False
                    with _fp32(): G = L.to_basis(L.grad())
                    if ok and h['adapt_refresh'] > 0:
                        gd_new = float((G * self._push(L, G)).sum()); e_ = abs(gd_new - gd_old) / max(abs(gd_new), 1e-300)
                        L.period = int(min(max(L.period * min(max(h['adapt_refresh'] / max(e_, 1e-12), 0.5), 2.0), h['refresh_min']), 1000))
                    L.next_ref = t + L.period
                elif L.has_prev:
                    self._run_plain(l, L); continue
                else:
                    with _fp32(): G = L.to_basis(L.grad())
                D = KL._update_c(G, L.C, L.u, L.hv[0], L.hv[1], L.has_prev, L.S.e, L.A.e, self._lr_t, self.lam_scale,
                                 h['b1'], h['beta_u'], h['u_clamp'], h['reltol'])
                del G
                L.has_prev = True; self.n_eager += 1
                with _fp32(): L.apply(lr * L.from_basis(D))
                del D
            if h['weight_decay'] > 0:
                torch._foreach_mul_([L.mod.weight.data for L in self.layers], 1.0 - h['weight_decay'] * frac)
        if self.adam is not None:
            for g in self.adam.param_groups: g['lr'] = self.lr_adam * frac
            self.adam.step()
        self._cap = None if self._cap is None else False; self._ncap = 0
