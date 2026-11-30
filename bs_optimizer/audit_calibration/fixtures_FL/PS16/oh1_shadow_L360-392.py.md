# bench/oh1.py (md5 e45a02ca8ce7dd9e3ea1c383ad80ead7, installed 9d2e525; the code the arms ran), lines 360-392 verbatim: the per-direction shadow
        cB = 1.0 / B                                    # c_B for the training mean of B sequences, n infinite (E1); f = nj - 1
        Ssig = float((dev.double() ** 2).sum()) / (nj - 1) * cB          # sum over entries: basis-invariant
        nu2q = nu ** 2
        Snu, Snu4 = float(nu2q.double().sum()), float((nu2q.double() ** 2).sum())
        ghat = 1.0 - Ssig / max(Snu, 1e-300)           # per-step unclipped gain (logged; enters v_pool only)
        nel = nu.numel()
        idx = torch.unique(torch.linspace(0, nel - 1, a["nkap"], device=nu.device).round().long())   # nkap fixed basis directions
        Q = st["Q"]                                     # (fixed rank in SOAP's ordering)
        two_ = dev.dim() == 3 and len(Q) == 2 and len(Q[0]) > 0 and len(Q[1]) > 0
        fl = 0.0
        if self.chi_now or not two_:                    # full rotation (always for 1-D tensors: the identity basis, no cost)
            Pd = self.projn(dev, st)                    # per-sequence deviations in SOAP's basis (the basis nu is in)
            sig2q = (Pd ** 2).sum(0) / (nj - 1) * cB
            dd = Pd.reshape(nj, -1)[:, idx].double()
            fl += nj * rot_flops(nu.shape)
        else:                                           # only the nkap directions: Q_L[:, r]^T dev_i Q_R[:, c] (contract: ~0.3F)
            r_, c_ = idx // nu.shape[1], idx % nu.shape[1]
            dd = torch.einsum("pk,ipd,dk->ik", Q[0][:, r_], dev, Q[1][:, c_]).double()
            fl += nj * len(idx) * 2 * (nu.shape[0] * nu.shape[1] + nu.shape[1])
            sig2q = None
        dq2 = float(((nu2q - sig2q).double() ** 2).sum()) if (sig2q is not None and self.chi_now) else float("nan")
        m2, m4 = (dd ** 2).mean(0), (dd ** 4).mean(0)
        kq = torch.where(m2 > 0, m4 / m2.clamp_min(1e-300) ** 2, torch.full_like(m2, float("nan")))
        if self.chi_now:
            chiq = (1 - sig2q / nu2q.clamp_min(1e-30)).clamp(0, 1).flatten().double()
            qs = [float(x) for x in torch.quantile(chiq, torch.tensor([0.05, 0.5, 0.95], dtype=chiq.dtype, device=chiq.device))]
            cf0, cf1, sb_ = float((chiq == 0).double().mean()), float((chiq == 1).double().mean()), float(sig2q.double().sum())
        else:
            qs, cf0, cf1, sb_ = [float("nan")] * 3, float("nan"), float("nan"), float("nan")
        sh2 = (ra - rb) ** 2 / 4                        # pi1 shadow: exactly gain='pi1' (two halves); computed, never used
        st["s2_sh"], k1 = bso.pi1_update(st.get("s2_sh"), sh2, max(bso.kurt(ra - rb) - 1, 0.0))
        st["n2_sh"], k2 = bso.pi1_update(st.get("n2_sh"), nu2q, max(bso.kurt(nu) - 1, 0.0))
        chp = float((1 - st["s2_sh"] / st["n2_sh"].clamp_min(1e-30)).clamp(0, 1).mean())
