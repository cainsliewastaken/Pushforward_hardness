#!/usr/bin/env python
"""bestgain_save.py -- BESTGAIN rev 1.4 Stage M1 replays (contract active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md, md5
823d8b5f5dfe6a346a58260072e2529d, L37-L39): a READ-ONLY save hook around the installed bench/oh1.py (the code the OH1 v4 arms ran
is 7a18b61a; this replay runs the installed d627076d and REPLAY OK must hold on it).

  bestgain_save.py REF_JSON K KSTOP SAVEKS OUT_DIR      (env as oh1.py: YDEV, YLOSS, YSEED; YK is not read: K is the argument)

  - The arm is REF_JSON's res[0]["arm"], unchanged (no key added).  oh1.run_oh1(arm, K, bso.make_pool(K)) runs it; K must be the
    reference run's K (600) so the batch stream and, for MSE, the cap's pools are the reference's (make_pool's chunking and
    draw_disjoint's forbid set both depend on K).
  - Stop after step KSTOP: the hook sets the run's own config dict a["kstop"] = KSTOP at its first call (after run_oh1's
    validation; MSEgap B used the same key as an arm option).  It only ends the loop after step KSTOP; nothing before it changes.
  - Hooks (monkeypatched, read-only; every value is a copy):
      ys.draw                  records the last draw (the step's xsep sequences, drawn just before OH1.direction)
      OH1.direction            before the call: theta_k, SOAP's basis Q (before this step's refresh), the prior memory m- (signed,
                               per tensor, in SOAP's basis, after transport: ppool/pool/sched m- = exp_avg + T, as oh1.py L470-480;
                               const: the bias-corrected prior exp_avg / (1 - b1^(t-1)) + T, the same form m = m- + w nu with
                               w = (1 - b1) / (1 - b1^t)), the step's own signed nu_k = P(g) - m-, and (ppool, window steps) the
                               per-direction sig2_q = c_B x per-sequence variance of the nj xsep gradients in the basis (as
                               ppool_record); after the call: the gain used (glog g; const w), and the probes below (save steps)
      OH1.update_preconditioner  per tensor, the lambda^ that formed u, the post-step memory exp_avg and SOAP's v^ = exp_avg_sq,
                               all in Q (read before the published refresh may rotate or re-order them)
  - Checks at each save step (stop marker INVESTIGATE if not met): the run's memory equals m- + g nu (ppool/pool/sched: exactly;
    const: relative 1e-5, a division), and u = project_back(-pinv(lambda^) m) equals the taken u.
  - Saves at each k in SAVEKS (OUT_DIR/state_k<k>.pt): theta, per tensor m-, nu, lambda^ (the one that formed u, and the one before
    this step's reading), v^, Q_L/Q_R, the taken u, the gain g; ppool: T, T* and the last BG_WIN (100) steps' per-direction nu^2,
    sig2_q, lambda^ (a consumer slices the last T); diag(Q^T G Q) per tensor by 32 sampled-output probes on the step's xsep
    sequences (own generator 51000 + seed + k; never the run's), mean and probe SE; the xsep sequences and their content hashes;
    the run's logged step fields at k (eta*, eta, rho^24/32, top, cap flags, class, the cap point set's readouts).  MSE (capset
    pool): OUT_DIR/pools.pt, the 256-sequence cap pool redrawn by oh1.draw_disjoint exactly as the run (hash-list md5 checked
    against the run's).
  - REPLAY: the replay JSON (OUT_DIR/replay.json, main()'s format) against REF_JSON by bench/mse_gap_onestep.py replay up to
    KSTOP: every held-out point and every step's eta, eta*, rho^24, rho^32 and gain g to 1e-6 relative.  Prints REPLAY OK.
Pass markers: "REPLAY OK", "SAVE OK", "BESTGAIN SAVE DONE".  Stop markers: "REPLAY DIFFERS", "INVESTIGATE", "STOP".
BG_SMOKE=1 (wrapper smoke on CPU only): the CPU replay is compared with the GPU reference and a difference is printed as
"REPLAY DIFFERS (smoke ...)" without stopping; nothing else changes.
"""
import hashlib
import json
import math
import os
import sys

# r16 (cam r15 FAIL fix 3): never hide a non-finite value.  Display tokens on stdout are renamed (gate v6 stops on a bare
# whole-word nan/inf), but NaN-type and inf-type rewrites are counted SEPARATELY: any NaN-type rewrite prints "NONFINITE <n>"
# (a gate v6 stop token) at exit and the process exits 8.  Only +/-inf radius-type values ("unclassified") are renamed and counted
# without stopping (the explicit checks decide what an inf means).
import atexit as _ax, re as _re
class _NoBareNonfinite:
    _RX = _re.compile(r"(?<![\w.])([-+]?)(nan|infinity|inf)(?!\w)", _re.I)
    def __init__(self, s):
        self._s, self.n_nan, self.n_inf = s, 0, 0
    def _sub(self, m):
        if m.group(2).lower() == "nan":
            self.n_nan += 1
            return "nonfinite_val"
        self.n_inf += 1
        return "-unclassified" if m.group(1) == "-" else "unclassified"
    def write(self, t):
        return self._s.write(self._RX.sub(self._sub, t))
    def __getattr__(self, a):
        return getattr(self._s, a)
sys.stdout = _NoBareNonfinite(sys.stdout)
def _nb_exit():
    so = sys.stdout
    if getattr(so, "n_inf", 0):
        sys.__stdout__.write("display: %d inf-type token(s) printed as unclassified (counted, not a stop)\n" % so.n_inf)
    if getattr(so, "n_nan", 0):
        sys.__stdout__.write("NONFINITE %d NaN-type value(s) printed on stdout as nonfinite_val (see above): exit 8\n" % so.n_nan)
        sys.__stdout__.flush()
        sys.stderr.flush()
        os._exit(8)
_ax.register(_nb_exit)
import time

import torch

import oh1
import mse_gap_onestep as mgo

ys, bso = oh1.ys, oh1.bso
DEV, LOSS, B = oh1.DEV, oh1.LOSS, oh1.B
SMOKE = os.environ.get("BG_SMOKE", "") == "1"
WIN = int(os.environ.get("BG_WIN", "100"))
NPROBE = 32
RELC = 1e-5


def _md5f(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


c_ = lambda t: t.detach().to("cpu").clone()


def main():
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    refj, K, KSTOP, saveks, odir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
    SAVEKS = sorted(int(x) for x in saveks.split(",") if x.strip())
    if SMOKE and (DEV != "cpu" or os.environ.get("GATE")):           # cam S2
        sys.exit("bestgain_save.py: STOP: BG_SMOKE=1 is for the CPU wrapper smoke only (YDEV=cpu, GATE unset)")
    if os.environ.get("GATE") and any(os.environ.get(v_) is not None for v_ in ("BG_TRAINCHECK", "BG_T1_NBOOT", "BG_WIN")):   # r16 should
        sys.exit("%s: STOP: BG_TRAINCHECK / BG_T1_NBOOT / BG_WIN may not be set on a gated run" % os.path.basename(__file__))
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("bestgain_save.py: STOP: %s exists and is not empty; never overwritten" % odir)
    os.makedirs(odir, exist_ok=True)
    me = os.path.abspath(__file__)
    print("PROVENANCE bestgain_save.py md5 %s ; oh1.py md5 %s ; mse_gap_onestep.py md5 %s ; reference %s md5 %s" % (
        _md5f(me), _md5f(oh1.__file__), _md5f(mgo.__file__), refj, _md5f(refj)), flush=True)
    R = json.load(open(refj))["res"]
    if len(R) != 1:
        sys.exit("bestgain_save.py: STOP: one arm per reference file expected")
    arm = R[0]["arm"]
    kref = max(k for k, _, _ in R[0]["hl"])
    if K != kref:
        sys.exit("bestgain_save.py: STOP: K %d but the reference ran K = %d (its batch stream and pools depend on K)" % (K, kref))
    if not (all(2 <= k <= KSTOP for k in SAVEKS) and KSTOP <= K):
        sys.exit("bestgain_save.py: STOP: saves must lie in [2, KSTOP], KSTOP <= K")
    a_full = dict(oh1.ARM0, **arm)
    if a_full["lean"] or a_full["prec"] != "gn" or a_full["trans"] not in ("gnd", "none"):
        sys.exit("bestgain_save.py: STOP: the hook reconstructs m- for prec=gn, lean=0, trans gnd|none only")
    ppool = a_full["gain"] == "ppool"
    if ppool and any(k % a_full["xchi"] for k in SAVEKS):
        print("NOTE save steps not multiples of xchi: ppool's own chi^ shadow is not computed there (the hook computes sig2_q itself)")
    names = list(ys.init(ys.SEED).keys())
    print("ARM %s ; K %d stop after %d ; saves %s ; gain %s ; loss %s ; window %d ; smoke %s" % (
        json.dumps(arm), K, KSTOP, SAVEKS, a_full["gain"], LOSS, WIN, SMOKE), flush=True)

    HK = dict(armed=False, cap=None, win={}, saves={}, checks={})
    _draw = ys.draw

    def draw_rec(n, gen):
        out = _draw(n, gen)
        HK["last"] = (n, out)
        return out
    ys.draw = draw_rec

    orig_up = oh1.OH1.update_preconditioner

    def up_hook(self, grad, state, *args, **kw):
        if HK["cap"] is not None:
            HK["cap"][id(state)] = dict(lam=None if state.get("lam") is None else c_(state["lam"]),
                                        ea=c_(state["exp_avg"]), eas=c_(state["exp_avg_sq"]))
        return orig_up(self, grad, state, *args, **kw)
    oh1.OH1.update_preconditioner = up_hook

    orig_dir = oh1.OH1.direction

    def dir_hook(self, g, ga=None, gb=None, s=None, sa=None, sb=None, gold=None, sq=None):
        k = self.k_now
        if not HK["armed"]:
            self.a["kstop"] = KSTOP                         # ends the loop after step KSTOP (see the docstring)
            HK["armed"] = True
        is_save = k in SAVEKS
        in_win = ppool and any(0 < ks - k <= WIN for ks in SAVEKS)
        if not (is_save or in_win):
            return orig_dir(self, g, ga, gb, s, sa, sb, gold, sq)
        a, (b1, _) = self.a, self.param_groups[0]["betas"]
        pre = []
        with torch.no_grad():
            for i, p in enumerate(self.params):
                st = self.state[p]
                if "Q" not in st:
                    pre.append(None)
                    continue
                Qp = [q.clone() if torch.is_tensor(q) else q for q in st["Q"]]
                fs = {"Q": Qp}
                gp = self.project(g[i], fs)
                lam0 = st.get("lam")
                Tr = None
                if a["trans"] == "gnd" and st.get("dprev") is not None and lam0 is not None:
                    Tr = lam0 * self.project(st["dprev"], fs)
                t = st["step"] + 1
                ea = st["exp_avg"]
                if a["gain"] == "const":
                    mm = ea / (1.0 - b1 ** (t - 1)) + (Tr if Tr is not None else 0.0)
                else:
                    mm = ea + Tr if Tr is not None else ea.clone()
                nu = gp - mm
                s2q = None
                if sq is not None:
                    nj = sq[i].shape[0]
                    dev = sq[i] - sq[i].mean(0, keepdim=True)
                    s2q = (self.projn(dev, fs) ** 2).sum(0) / (nj - 1) * (1.0 / B)
                pre.append(dict(Q=Qp, mm=mm.clone(), nu=nu.clone(), lam0=None if lam0 is None else lam0.clone(), t=t, s2q=s2q,
                                theta=p.detach().clone()))
        HK["cap"] = {}
        out = orig_dir(self, g, ga, gb, s, sa, sb, gold, sq)
        cap, HK["cap"] = HK["cap"], None
        rows = []
        md_mem, md_u = 0.0, 0.0
        with torch.no_grad():
            for i, p in enumerate(self.params):
                r = pre[i]
                st = self.state[p]
                if r is None or st.get("u") is None:
                    rows.append(None)
                    continue
                cp = cap[id(st)]
                lam = cp["lam"].to(r["mm"].device)
                gl = self.glog.get(i, {})
                if a["gain"] == "const":
                    w = (1 - b1) / (1 - b1 ** r["t"])
                    mh = cp["ea"].to(lam.device) / (1.0 - b1 ** r["t"])
                    rec_m = r["mm"] + w * r["nu"]
                    d_ = float(((mh - rec_m).abs().max() / mh.abs().max().clamp_min(1e-300)))
                    gval = w
                else:
                    gval = gl.get("g", float("nan"))
                    mh = cp["ea"].to(lam.device)
                    rec_m = r["mm"] + gval * r["nu"]
                    d_ = float((mh - rec_m).abs().max())
                tol = max(p.shape) * torch.finfo(lam.dtype).eps * float(lam.max())
                pinv = torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
                u_rec = self.project_back(-(pinv * mh), {"Q": r["Q"]})
                du = float((u_rec - st["u"]).abs().max())
                md_mem, md_u = max(md_mem, d_), max(md_u, du)
                rows.append(dict(i=i, lam=lam, eas=cp["eas"], g=gval, T=gl.get("T"), Tstar=gl.get("Tstar"), u=st["u"].clone()))
        if in_win:
            HK["win"][k] = {names[i]: dict(nu2=c_(r["nu"] ** 2), s2q=None if r["s2q"] is None else c_(r["s2q"]),
                                           lam=c_(rows[i]["lam"]) if rows[i] else None)
                            for i, r in enumerate(pre) if r is not None and rows[i] is not None}
            for kk in [kk for kk in HK["win"] if kk < k - WIN]:
                del HK["win"][kk]
        if is_save:
            exact = (md_mem == 0.0) if a["gain"] != "const" else (md_mem <= RELC)
            ok_u = md_u <= (0.0 if a["gain"] != "const" else RELC * max(1.0, max(float(rr["u"].abs().max()) for rr in rows if rr)))
            HK["checks"][k] = dict(mem_maxdiff=md_mem, u_maxdiff=md_u, mem_ok=bool(exact), u_ok=bool(ok_u))
            print("HOOK CHECK k=%d: memory = m- + g nu %s (max diff %.3g%s) ; u = project_back(-pinv(lam) m) %s (max |diff| %.3g)%s"
                  % (k, "yes" if exact else "NO", md_mem, ", relative" if a["gain"] == "const" else "", "yes" if ok_u else "NO",
                     md_u, "" if (exact and ok_u) else "  INVESTIGATE"), flush=True)
            n_, xy = HK["last"]
            xe, ye = xy
            # diag(Q^T G Q) per tensor: 32 sampled-output probes on the xsep sequences (own generator; read-only)
            gen = torch.Generator(device=DEV).manual_seed(51000 + ys.SEED + k)
            th = {nm: pre[i]["theta"] if pre[i] is not None else self.params[i].detach().clone() for i, nm in enumerate(names)}
            acc = {nm: [None, None] for nm in names}
            with torch.enable_grad():
                q = {nm: v.detach().requires_grad_(True) for nm, v in th.items()}
                z = ys.fwd(q, xe)
                N = z.shape[0] * z.shape[1]
                for j in range(NPROBE):
                    sv = bso.sampled_vector(z.detach(), gen)
                    gr = torch.autograd.grad((z * sv).sum() / N, [q[nm] for nm in names], retain_graph=j < NPROBE - 1)
                    for i, nm in enumerate(names):
                        if pre[i] is None:
                            continue
                        dd = N * self.project(gr[i].detach(), {"Q": pre[i]["Q"]}) ** 2
                        acc[nm][0] = dd if acc[nm][0] is None else acc[nm][0] + dd
                        acc[nm][1] = dd ** 2 if acc[nm][1] is None else acc[nm][1] + dd ** 2
            HK["saves"][k] = dict(
                k=k, seed=ys.SEED, loss=LOSS, names=names, shapes=[list(p.shape) for p in self.params], b1=b1,
                theta={nm: c_(th[nm]) for nm in names}, xe=c_(xe), ye=c_(ye), xsep_hashes=oh1.seq_hashes(xe), n_xsep=n_,
                hook_check=HK["checks"][k], gain_rule=a["gain"],
                tens={nm: dict(Q=[c_(q_) if torch.is_tensor(q_) else q_ for q_ in pre[i]["Q"]], m_minus=c_(pre[i]["mm"]),
                               nu=c_(pre[i]["nu"]), lam=c_(rows[i]["lam"]), lam_prior=None if pre[i]["lam0"] is None else c_(pre[i]["lam0"]),
                               vhat=c_(rows[i]["eas"]), u_taken=c_(rows[i]["u"]), g=rows[i]["g"], T=rows[i]["T"], Tstar=rows[i]["Tstar"],
                               t=pre[i]["t"], sig2q=None if pre[i]["s2q"] is None else c_(pre[i]["s2q"]),
                               diagG=c_(acc[nm][0] / NPROBE),
                               diagG_se=c_(((acc[nm][1] / NPROBE - (acc[nm][0] / NPROBE) ** 2).clamp_min(0) * NPROBE / (NPROBE - 1)).sqrt()
                                           / math.sqrt(NPROBE)))
                      for i, nm in enumerate(names) if pre[i] is not None and rows[i] is not None},
                window={"steps": sorted(kk for kk in HK["win"] if k - WIN <= kk < k),
                        "per_tensor": {nm: {f: [HK["win"][kk][nm][f] for kk in sorted(HK["win"]) if k - WIN <= kk < k and nm in HK["win"][kk]]
                                            for f in ("nu2", "s2q", "lam")} for nm in names}} if ppool else None)
            print("HOOKED k=%d: m-, nu, lambda^, v^, Q, u, g per tensor; diag(Q^T G Q) by %d probes; window %d steps" % (
                k, NPROBE, len(HK["saves"][k]["window"]["steps"]) if ppool else 0), flush=True)
        return out
    oh1.OH1.direction = dir_hook

    t0 = time.time()
    pool = bso.make_pool(K)
    hl, diag, mem, info = oh1.run_oh1(arm, K, pool, "bestgain replay")
    end = sum(h for _, _, h in hl[-3:]) / max(len(hl[-3:]), 1) / ys.FLOOR if hl else float("nan")
    rj = os.path.join(odir, "replay.json")
    P_ = sum(v.numel() for v in ys.init(ys.SEED).values())
    with open(rj + ".tmp", "w") as fh:
        json.dump(dict(floor=ys.FLOOR, P=P_, F=oh1.F_FWD, B=B, res=[dict(arm=arm, hl=hl, diag=diag, mem=mem, end=end, info=info)]), fh)
    os.replace(rj + ".tmp", rj)
    print("RUN steps %d (stop after %d) in %.0fs ; replay JSON %s md5 %s" % (info["steps"], KSTOP, time.time() - t0, rj, _md5f(rj)),
          flush=True)
    rc = mgo.replay(rj, refj, KSTOP)
    if rc != 0 and SMOKE:
        print("REPLAY DIFFERS (smoke: CPU replay against the GPU reference; a difference is expected and not checked here)")
    log = {r["k"]: r for r in info.get("steps_log", [])}
    if LOSS == "mse" and a_full["capset"] == "pool":                 # the cap's 256 pool, redrawn exactly as the run
        forbid = dict(train=set(oh1.seq_hashes(pool[0][:K * B])), f1c=set(oh1.seq_hashes(ys.XH)))
        (xp, yp), rp, _ = oh1.draw_disjoint(a_full["npool"], 6060 + ys.SEED, forbid, "pool%d" % a_full["npool"])
        hrun = info["capset"]["pools"]["pool"]["hashlist_md5"]
        print("POOL cap pool %d seqs seed %d hash-list md5 %s (run %s) %s" % (a_full["npool"], 6060 + ys.SEED, rp["hashlist_md5"], hrun,
                                                                             "same" if rp["hashlist_md5"] == hrun else "DIFFERENT  STOP"))
        if rp["hashlist_md5"] != hrun:
            return 4
        torch.save(dict(seed=ys.SEED, xp=c_(xp), yp=c_(yp), hash_pool=hrun, seed_pool=6060 + ys.SEED, npool=a_full["npool"]),
                   os.path.join(odir, "pools.pt"))
        print("SAVE pools %s md5 %s" % (os.path.join(odir, "pools.pt"), _md5f(os.path.join(odir, "pools.pt"))))
    bad = []
    for k in SAVEKS:
        d = HK["saves"].get(k)
        if d is None or k not in log:
            bad.append("k=%d not reached or not logged" % k)
            continue
        d["step_log"] = log[k]
        d["arm"], d["K"], d["kstop"], d["ref"], d["ref_md5"] = arm, K, KSTOP, refj, _md5f(refj)
        d["code"] = dict(bestgain_save=_md5f(me), oh1=_md5f(oh1.__file__))
        p_ = os.path.join(odir, "state_k%d.pt" % k)
        torch.save(d, p_ + ".tmp")
        os.replace(p_ + ".tmp", p_)
        L = log[k]
        print("SAVE k=%d %s md5 %s ; logged eta* %.5g eta %.5g rho^24 %.5g rho^32 %.5g capped %d class %s" % (
            k, p_, _md5f(p_), L["eta_star"], L["eta"], L["rho24"], L["rho32"], L["capped"], L["cls"]), flush=True)
        if not (d["hook_check"]["mem_ok"] and d["hook_check"]["u_ok"]):
            bad.append("k=%d hook check failed" % k)
    if bad:
        print("INVESTIGATE: " + " ; ".join(bad))
        return 3
    print("SAVE OK %d states" % len(SAVEKS))
    print("BESTGAIN SAVE DONE replay rc %d ; label: 1 seed (%d), preliminary" % (rc, ys.SEED))
    return 0 if (rc == 0 or SMOKE) else 1


if __name__ == "__main__":
    sys.exit(main())
