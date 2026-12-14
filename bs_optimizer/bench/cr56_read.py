#!/usr/bin/env python
"""cr56_read.py -- CR56.r1 read (contract active/inbox/2026-12-14_CR56.r1.md, md5 fbf9934ec6bfa63947e5b8cd4333b919): at the five
BGPRIOR CE states, the slope alpha(m; F) = grad L_F . G+ m of the carried prior m- and of the same memory with one ingredient
replaced.

  cr56_read.py OUT_BASE      reads OUT_BASE/trace_ce/{a1,a2}/trace.pt and BESTGAIN's states; writes OUT_BASE/read/summary.json
  (env as oh1.py: YDEV, YLOSS, YSEED)

Objects (stand-ins: G+ is the pinv of the run's diagonal order-1 lambda in SOAP's basis, F stands in for the full data):
  alpha(m; F) = -(mean over F of the per-sequence derivative of the loss along -G+ m); alpha < 0: the step -G+ m is uphill on F.
  w_j = chi_j prod_{i=j+1}^{k-1} (1 - chi_i) (per tensor), v_j = prod_{i=j}^{k-1} (1 - chi_i), v_k = 1
  s- = sum_j w_j g_j ; u- = sum_j v_j T_j ; m- = s- + u-                       (as run)
  m_fresh,r = sum_j w_j g(theta_j; B'_j,r) + u-                               (C-R5: same points and weights, fresh batches)
  m_full = grad L_A(theta_k) + sum_j w_j (g_j - grad L_A(theta_j))            (C-R6: T_j -> grad L_A(theta_j) - grad L_A(theta_{j-1});
           A's labels stand in for the conditional mean; also from each half of A)
  m_both,r = m_full + (m_fresh,r - m-)                                         (printed, no verdict)
SE over F's sequences, paired for contrasts; fresh: SE^2 = F part + s_r^2/R, contrast to m-: paired F part + s_r^2 (1 + 1/R).
Verification before any number is read (INVESTIGATE, exit 8; printed readouts in the smoke): theta_k against the state's
(CR56_THETA_MAX <= 1e-6), s- + u- against the state's m- (CR56_MEM_MAX <= 1e-3), alpha(m-) against BGPRIOR's (DF82;
CR56_ALPHA_REPRO_MAX <= 1e-3), content-hash overlaps of F, A, B', training batches 0.
BG_SMOKE=1 (CPU only): states are the trace's own records at the smoke's cut steps, F 64, A 64, 2 fresh draws.
Pass marker "READ OK".
"""
import json
import math
import os
import sys
import time

import torch
from torch.func import jvp

import bgprior_align as bga          # F set, State arithmetic (pinv, basis), installs the NaN/inf guard

bg, oh1, ys = bga.bg, bga.oh1, bga.ys
DEV, LOSS, B, SMOKE = bga.DEV, bga.LOSS, bga.B, bga.SMOKE
NF, NA, CHUNK = bga.NF, bga.NA, bga.CHUNK_F
F64 = torch.float64
NDRAW = 2 if SMOKE else 16
SEED_FRESH = 57000
THETA_TOL, MEM_TOL, ALPHA_TOL = 1e-6, 1e-3, 1e-3
# alpha(m-; F) of BGPRIOR part 1 (DF82; bso_BGPRIOR/align/summary.json md5 7ca06ebbecd83b0033d070bef920deef, full precision)
DF82 = {"a1_k60": -0.5565147512243129, "a1_k100": -1.208417203884892, "a1_k300": -0.0773800205970474,
        "a2_k60": 0.1219327022881771, "a2_k100": -0.13357502532016952}


def stop(msg):
    bga.stop(msg)


def finite(x, what):
    return bga.finite(x, what)


class SmokeState(bga.State):
    """CPU smoke only: the trace's own record at a cut step in place of a BESTGAIN state (same arithmetic)."""

    def __init__(self, arm, k, tr, sopt):
        r, names = tr["recs"][k], tr["names"]
        self.arm_label, self.k, self.tag, self.names, self.sopt = arm, k, "%s_k%d" % (arm, k), names, sopt
        self.th = {nm: tr["steps"][k]["theta"][i].to(DEV) for i, nm in enumerate(names)}
        self.Qs = {nm: [q.to(DEV) if torch.is_tensor(q) else q for q in r["Q"][i]] for i, nm in enumerate(names)}
        self.mm = {nm: r["m_minus"][i].to(DEV) for i, nm in enumerate(names)}
        self.pinv = {}
        for i, (nm, shp) in enumerate(zip(names, tr["shapes"])):
            lam = r["lam"][i].to(DEV)
            tol = max(shp) * torch.finfo(lam.dtype).eps * float(lam.max())
            self.pinv[nm] = torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
        self.md5 = "trace record (smoke)"


def alpha_seq(st, a, XF, YF):
    """per-sequence -(derivative of the loss along a) over F (bgprior_align.alpha_on_F's arithmetic); alpha = their mean"""
    d = []
    for c0 in range(0, XF.shape[0], CHUNK):
        x, y = XF[c0:c0 + CHUNK], YF[c0:c0 + CHUNK]
        z_, dz_ = jvp(lambda q_: ys.fwd(q_, x), (st.th,), (a,))
        d.append((oh1.resid0(z_, y) * dz_).sum(-1).mean(-1).double().cpu())
    return -torch.cat(d)


def alpha_of(st, m, XF, YF):
    """m: list of weight-space tensors (float64); a = -G+ m in the state's basis"""
    a = st.back({nm: st.pj(m[i].to(st.th[nm].dtype), nm) for i, nm in enumerate(st.names)})
    return alpha_seq(st, a, XF, YF)


def mean_se(v, what):
    m, se = float(v.mean()), float(v.std(unbiased=True)) / math.sqrt(v.numel())
    return finite(m, what), finite(se, what + " SE")


def draws_stat(A, what):
    """A (R, F) per-sequence alpha of R fresh draws -> (mean, SE, s_r)"""
    al = A.mean(1)
    sr2 = float(al.var(unbiased=True))
    se2 = float(A.mean(0).var(unbiased=True)) / A.shape[1] + sr2 / A.shape[0]
    return finite(float(al.mean()), what), finite(math.sqrt(se2), what + " SE"), math.sqrt(sr2)


def grad_at(names, theta, x, y, chunk=CHUNK):
    """gradient of the mean loss over (x, y) at theta, as float64 weight-space tensors"""
    q = [t.detach().requires_grad_(True) for t in theta]
    qd = dict(zip(names, q))
    acc = None
    for c0 in range(0, x.shape[0], chunk):
        xx, yy = x[c0:c0 + chunk], y[c0:c0 + chunk]
        g = torch.autograd.grad(ys.loss_fn(ys.fwd(qd, xx), yy), q)
        w = xx.shape[0] / x.shape[0]
        acc = [w * g_.double() for g_ in g] if acc is None else [s + w * g_.double() for s, g_ in zip(acc, g)]
    return acc


def gnorm(v):
    return math.sqrt(sum(float((t.double() ** 2).sum()) for t in v))


def weights(tr, k):
    """per-tensor w_j (j = 2..k-1) and v_j (j = 2..k) at state step k"""
    nt = len(tr["names"])
    w, v, acc = {}, {k: [1.0] * nt}, [1.0] * nt
    for j in range(k - 1, 1, -1):
        chi = tr["steps"][j]["chi"]
        w[j] = [chi[i] * acc[i] for i in range(nt)]
        acc = [acc[i] * (1.0 - chi[i]) for i in range(nt)]
        v[j] = list(acc)
    if any(abs(sum(w[j][i] for j in w) - 1.0) > 1e-9 for i in range(nt)):
        stop("the reading weights do not sum to 1 at k=%d (chi_2 != 1?)" % k)
    return w, v


def add(acc, w, ten):
    for i, t in enumerate(ten):
        acc[i].add_(t, alpha=w[i])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    base = sys.argv[1]
    odir = os.path.join(base, "read")
    if SMOKE and (DEV != "cpu" or os.environ.get("GATE")):
        sys.exit("cr56_read.py: STOP: BG_SMOKE=1 is for the CPU smoke only (YDEV=cpu, GATE unset)")
    if LOSS != "ce" or ys.SEED != 5:
        sys.exit("cr56_read.py: STOP: CE, seed 5 only (YLOSS=%s YSEED=%d)" % (LOSS, ys.SEED))
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("cr56_read.py: STOP: %s exists and is not empty; never overwritten" % odir)
    t0 = time.time()
    me = os.path.abspath(__file__)
    print("PROVENANCE cr56_read.py md5 %s ; bgprior_align.py md5 %s ; bestgain_grid.py md5 %s ; oh1.py md5 %s ; smoke %s" % (
        bg._md5f(me), bg._md5f(bga.__file__), bg._md5f(bg.__file__), bg._md5f(oh1.__file__), SMOKE), flush=True)
    TR, trmd5 = {}, {}
    for arm in ("a1", "a2"):
        p_ = os.path.join(base, "trace_ce", arm, "trace.pt")
        if not os.path.exists(p_):
            stop("no trace %s" % p_)
        tr = torch.load(p_, map_location="cpu", weights_only=False)
        if (tr["arm_label"], tr["seed"], tr["loss"], tr["smoke"]) != (arm, ys.SEED, LOSS, SMOKE):
            stop("trace %s is not arm %s, seed %d, %s, smoke %s" % (p_, arm, ys.SEED, LOSS, SMOKE))
        if tr["code"]["oh1"] != bg._md5f(oh1.__file__):
            stop("trace %s was made with another oh1.py" % p_)
        TR[arm], trmd5[arm] = tr, bg._md5f(p_)
        print("TRACE %s md5 %s ; steps %d ; CR56 trace check %.3g" % (p_, trmd5[arm], len(tr["steps"]), tr["trace_max"]))
    names = TR["a1"]["names"]
    for arm in TR:                                             # trace tensors to the device
        for st_ in TR[arm]["steps"].values():
            for key in ("theta", "g", "T"):
                st_[key] = [t.to(DEV) for t in st_[key]]

    sopt = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])      # only for SOAP's project / project_back
    (XF, YF, _), (XA, YA) = bga.draw_sets()                    # F 2048 seed 31021, A 1024 seed 31031, TF32 off (DF82's)
    states = []
    for arm in ("a1", "a2"):
        for k in TR[arm]["state_steps"]:
            if SMOKE:
                st = SmokeState(arm, k, TR[arm], sopt)
            else:
                d = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_BESTGAIN/states_ce", arm)
                st = bga.State(arm, k, d, sopt)
            states.append(st)
    if not SMOKE and [s.tag for s in states] != list(DF82):
        stop("the states are not the five of DF82")

    # ---- B': NDRAW independent streams, one batch of B per step j = 2..jmax-1 (TF32 as in the run), drawn as make_pool draws ----
    jmax = max(st.k for st in states)
    nfr = (jmax - 2) * B
    fresh = []
    for r in range(NDRAW):
        gen = torch.Generator(device=DEV).manual_seed(SEED_FRESH + r)
        ch = [ys.draw(min(1024, nfr - c0), gen) for c0 in range(0, nfr, 1024)]
        fresh.append((torch.cat([c[0] for c in ch]), torch.cat([c[1] for c in ch])))
    hF, hA = set(oh1.seq_hashes(XF)), set(oh1.seq_hashes(XA))
    hT = set(TR["a1"]["train_hashes"]) | set(TR["a2"]["train_hashes"])
    hP = set()
    for x, _ in fresh:
        hP |= set(oh1.seq_hashes(x))
    ov = dict(F_A=len(hF & hA), F_train=len(hF & hT), A_train=len(hA & hT), fresh_F=len(hP & hF), fresh_A=len(hP & hA),
              fresh_train=len(hP & hT))
    print("SETS F %d (seed 31021), A %d (seed %d), B' %d draws x %d batches of %d (seeds %d..%d), training %d ; overlaps %s" % (
        NF, NA, bga.SEED_A, NDRAW, jmax - 2, B, SEED_FRESH, SEED_FRESH + NDRAW - 1, len(hT), ov), flush=True)
    if any(ov.values()):
        stop("set overlap")

    # ---- verification: s-, u-, theta, m-, alpha(m-) before anything else ----
    W, acc, rec = {}, {}, {}
    th_max, mem_max, rep_max = 0.0, 0.0, 0.0
    for st in states:
        tr, k = TR[st.arm_label], st.k
        w, v = W[st.tag] = weights(tr, k)
        zero = lambda: [torch.zeros_like(t, dtype=F64) for t in tr["steps"][k]["theta"]]
        s_, u_ = zero(), zero()
        for j in range(2, k + 1):
            if j < k:
                add(s_, w[j], tr["steps"][j]["g"])
            add(u_, v[j], tr["steps"][j]["T"])
        mm_w = [st.pb(st.mm[nm], nm).double() for nm in names]
        th_tr = tr["steps"][k]["theta"]
        eth = gnorm([th_tr[i].double() - st.th[nm].double() for i, nm in enumerate(names)]) / gnorm([st.th[nm] for nm in names])
        emem = gnorm([s_[i] + u_[i] - mm_w[i] for i in range(len(names))]) / gnorm(mm_w)
        al_saved = alpha_seq(st, st.back(st.mm), XF, YF)       # DF82's own arithmetic (saved m-, no rotation round trip)
        am, ase = mean_se(al_saved, "alpha(m-) %s" % st.tag)
        erep = None if SMOKE else abs(am - DF82[st.tag]) / abs(DF82[st.tag])
        th_max, mem_max = max(th_max, finite(eth, "theta")), max(mem_max, finite(emem, "memory"))
        rep_max = rep_max if erep is None else max(rep_max, erep)
        print("CHECK %s: theta rel %.3g ; s- + u- against saved m- rel %.3g ; alpha(m-) %.8g (SE %.3g)%s" % (
            st.tag, eth, emem, am, ase, "" if SMOKE else " against DF82 %.8g rel %.3g" % (DF82[st.tag], erep)), flush=True)
        acc[st.tag] = dict(s=s_, u=u_, q1=zero(), q2=zero(), fr=[zero() for _ in range(NDRAW)])
        rec[st.tag] = dict(arm=st.arm_label, k=k, state_md5=st.md5, theta_rel=eth, mem_rel=emem, alpha_mm_saved=am,
                           alpha_mm_saved_se=ase, repro_rel=erep)
    print("CR56_THETA_MAX = %.6g" % th_max)
    print("CR56_MEM_MAX = %.6g" % mem_max)
    if SMOKE:
        print("alpha reproduction not formed (smoke: cut sets)", flush=True)
    else:
        print("CR56_ALPHA_REPRO_MAX = %.6g" % rep_max, flush=True)
        if th_max > THETA_TOL or mem_max > MEM_TOL or rep_max > ALPHA_TOL:
            stop("verification failed (theta %.3g level %g ; memory %.3g level %g ; alpha %.3g level %g)" % (
                th_max, THETA_TOL, mem_max, MEM_TOL, rep_max, ALPHA_TOL))

    # ---- gradients at every theta_j: A's halves (j = 2..k) and the fresh batches (j = 2..k-1) ----
    half = NA // 2
    for arm in ("a1", "a2"):
        tr = TR[arm]
        sts = [s for s in states if s.arm_label == arm]
        kmax = max(s.k for s in sts)
        for j in range(2, kmax + 1):
            th = tr["steps"][j]["theta"]
            a1 = grad_at(names, th, XA[:half], YA[:half])
            a2 = grad_at(names, th, XA[half:], YA[half:])
            gj = tr["steps"][j]["g"]
            for st in sts:
                w, _ = W[st.tag]
                if j < st.k:                                    # sum w_j (g_j - grad A_h(theta_j))
                    for i in range(len(names)):
                        acc[st.tag]["q1"][i].add_(gj[i].double() - a1[i], alpha=w[j][i])
                        acc[st.tag]["q2"][i].add_(gj[i].double() - a2[i], alpha=w[j][i])
                elif j == st.k:                                 # + grad A_h(theta_k)
                    add(acc[st.tag]["q1"], [1.0] * len(names), a1)
                    add(acc[st.tag]["q2"], [1.0] * len(names), a2)
            if j < kmax:
                for r in range(NDRAW):
                    xs, ysx = (t[(j - 2) * B:(j - 1) * B] for t in fresh[r])
                    gp = grad_at(names, th, xs, ysx)
                    for st in sts:
                        if j < st.k:
                            add(acc[st.tag]["fr"][r], W[st.tag][0][j], gp)
            if j % 50 == 0:
                print("  grads %s j=%d of %d (%.0fs)" % (arm, j, kmax, time.time() - t0), flush=True)

    # ---- slopes, contrasts, verdicts ----
    n_data = n_full = n_small = n_up = 0
    for st in states:
        tag, ac, R_ = st.tag, acc[st.tag], rec[st.tag]
        s_, u_ = ac["s"], ac["u"]
        m_re = [s_[i] + u_[i] for i in range(len(names))]
        full1, full2 = ac["q1"], ac["q2"]
        full = [0.5 * (full1[i] + full2[i]) for i in range(len(names))]
        al_m, al_s, al_u = (alpha_of(st, m, XF, YF) for m in (m_re, s_, u_))
        al_f, al_f1, al_f2 = (alpha_of(st, m, XF, YF) for m in (full, full1, full2))
        Fr, Bo = [], []
        for r in range(NDRAW):
            d = [ac["fr"][r][i] - s_[i] for i in range(len(names))]        # sum w (g' - g) = m_fresh - m-
            Fr.append(alpha_of(st, [ac["fr"][r][i] + u_[i] for i in range(len(names))], XF, YF))
            Bo.append(alpha_of(st, [full[i] + d[i] for i in range(len(names))], XF, YF))
        Fr, Bo = torch.stack(Fr), torch.stack(Bo)
        vals = {}
        for key, v in (("mm", al_m), ("s", al_s), ("u", al_u), ("full", al_f), ("full_A1", al_f1), ("full_A2", al_f2)):
            vals[key] = mean_se(v, "alpha_%s %s" % (key, tag))
        for key, v in (("full_minus_mm", al_f - al_m), ("full_A1_minus_mm", al_f1 - al_m), ("full_A2_minus_mm", al_f2 - al_m)):
            vals[key] = mean_se(v, "%s %s" % (key, tag))
        fm, fse, sr = draws_stat(Fr, "alpha_fresh %s" % tag)
        bm, bse, bsr = draws_stat(Bo, "alpha_both %s" % tag)
        dfr = Fr.mean(0) - al_m
        dm = finite(float(dfr.mean()), "fresh - mm %s" % tag)
        dse = finite(math.sqrt(float(dfr.var(unbiased=True)) / dfr.numel() + sr ** 2 * (1 + 1 / NDRAW)), "fresh - mm SE %s" % tag)
        vals.update(fresh=(fm, fse), fresh_minus_mm=(dm, dse), both=(bm, bse))
        npos = int((Fr.mean(1) > 0).sum())
        up = lambda key: vals[key][0] > 2 * vals[key][1]
        uphill = R_["alpha_mm_saved"] < 0
        if uphill:
            c5 = ("explains" if up("fresh") else "contributes") if up("fresh_minus_mm") else "not"
            if up("full") and up("full_A1") and up("full_A2"):
                c6 = "explains"
            elif up("full_minus_mm"):
                c6 = "contributes"
            else:
                c6 = "not"
            cT = "T made it uphill" if up("s") else "not shown"
            both = "not alone; together downhill" if (c5 != "explains" and c6 != "explains" and up("both")) else None
            n_up += 1
            n_data += c5 == "explains"
            n_full += up("full")
        else:
            c5 = c6 = cT = both = None
        n_small += abs(vals["u"][0]) < abs(vals["mm"][0]) / 2
        print("STATE %s (%s): alpha(m-) %.6g (SE %.3g; saved %.6g)" % (
            tag, "uphill" if uphill else "downhill, no verdict", vals["mm"][0], vals["mm"][1], R_["alpha_mm_saved"]))
        print("  data: alpha_fresh %.6g (SE %.3g ; s_r %.3g ; %d of %d draws > 0) ; fresh - m- %.6g (SE %.3g)" % (
            fm, fse, sr, npos, NDRAW, dm, dse))
        print("  full transport: alpha_full %.6g (SE %.3g) ; A1 %.6g (SE %.3g) ; A2 %.6g (SE %.3g) ; full - m- %.6g (SE %.3g)" % (
            vals["full"] + vals["full_A1"] + vals["full_A2"] + vals["full_minus_mm"]))
        print("  included T: alpha(s-) %.6g (SE %.3g) ; alpha(u-) %.6g (SE %.3g)" % (vals["s"] + vals["u"]))
        print("  both: alpha_both %.6g (SE %.3g ; s_r %.3g)" % (bm, bse, bsr))
        if uphill:
            print("  VERDICT %s: C-R5 %s ; C-R6 missing parts %s ; included part: %s%s" % (
                tag, c5, c6, cT, " ; " + both if both else ""), flush=True)
        R_.update(uphill=uphill, values={kk: dict(mean=x[0], se=x[1]) for kk, x in vals.items()}, fresh_sr=sr, both_sr=bsr,
                  fresh_draws=[float(x) for x in Fr.mean(1)], both_draws=[float(x) for x in Bo.mean(1)], fresh_pos=npos,
                  verdict=dict(C_R5=c5, C_R6_missing=c6, C_R6_included=cT, together=both))
    print("uphill states %d of %d" % (n_up, len(states)))
    print("CR56_DATA_EXPL_N = %d" % n_data)
    print("CR56_FULLT_DOWN_N = %d" % n_full)
    print("CR56_T_SMALL_N = %d" % n_small, flush=True)
    os.makedirs(odir, exist_ok=True)
    out = dict(states=rec, overlaps=ov, smoke=SMOKE, ndraw=NDRAW, theta_max=th_max, mem_max=mem_max,
               alpha_repro_max=None if SMOKE else rep_max, data_expl_n=n_data, fullt_down_n=n_full, t_small_n=n_small,
               trace_md5=trmd5, code=dict(cr56_read=bg._md5f(me), oh1=bg._md5f(oh1.__file__)),
               scope="each verdict is about this state with the run's theta_j held; 1 seed (5), CE, preliminary")
    bga.dump(os.path.join(odir, "summary.json"), out)
    print("SAVE %s md5 %s" % (os.path.join(odir, "summary.json"), bg._md5f(os.path.join(odir, "summary.json"))))
    print("wall %.0fs ; labels: 1 seed (%d), CE, preliminary" % (time.time() - t0, ys.SEED))
    print("READ OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
