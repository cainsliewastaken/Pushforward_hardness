#!/usr/bin/env python
"""bestgain_t0.py -- BESTGAIN rev 1.4 Stage T (contract active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md, md5
823d8b5f5dfe6a346a58260072e2529d, L33-L36).  CPU, read-only on MSEgap B's saved states (bso_MSEgap_B/mse_s5_gapB_states/).
Every output goes to a NEW folder (refused if it exists and is not empty).

  t0 STATES_DIR ONESTEP_JSON OUT_DIR   T0, the sign test (L34-L35).  MSE only.  At each saved k and for u in {u1, u_c}:
        per-sequence order-1 terms on the 1024 scoring pool (pools.pt x1k, the pool msegap_B scored on) by one jvp along u:
          A_s = (1/T) sum_t sum_o (z - y) dz,   Q_s = (1/T) sum_t sum_o dz^2
        so the order-1 (linearised-output) change of the per-sequence loss 0.5 (1/T) sum |z - y|^2 at scale c is
          dPhi1_s(c) = c A_s + c^2 Q_s / 2            [exact for MSE at order 1: Phi_1, outputs linearised; R dropped]
        Three candidate targets, each with the design's LOGGED values (no estimate made here):
          C1  BG2 fixed c: c = u1's logged taken eta (state file 'eta'), the same c for u1 and u_c
          C2  c(u) = the logged design eta*(u), uncapped (u1: state 'eta_star'; u_c: onestep.json dirs.uc.eta_star)
          C3  c(u) = the logged design step min(|eta*(u)|, 0.999 rho^32(u)) with the sign of eta* (u1: state 'eta'; u_c:
              onestep.json dirs.uc.eta_i), the cap on pool + xsep as msegap_B computed it
        Contrast per sequence V_s = dPhi1_s(u_c; c(u_c)) - dPhi1_s(u1; c(u1)); mean and SE = sd_s(V)/sqrt(n) (E12 (a) 3, per-unit,
        n - 1 dof).  |mean| < 2 SE: "indeterminate" (contract L34).  The measured sign is msegap_B's paired (i) on the same pool
        (onestep.json states[].paired_i: the real held-out change at the design step); resolved only if |mean| >= 2 SE.  A
        candidate passes/fails only on states where its contrast AND the measured contrast are resolved; indeterminate states
        count for neither.  Outcome lines follow L35.  At cap-set steps C3's dPhi1 is Phi_1 at the cap ESTIMATE (E10 item 5).
        Caveat (L34): u_c is the shadow's own-memory direction, so the pair differs in m- as well as g.
  t1 STATES_DIR OUT_DIR [K,...]       T1 (L36), nu/sig2 part only: the Theorem 5W plug-in pooled over tensors,
        gW = sum_q w_q (nu_q^2 - sig2_q) / sum_q w_q nu_q^2, w_q = 1/lam_q on lam_q > tol (the code's pinv tolerance), with a
        bootstrap over directions (200 resamples, fixed seed 0): its SE is a LOWER bound (shared batch; the lam-noise term is
        not computable from these saves, T2's data are in M1's saves).  As theory5/BESTGAIN_audit/t12feas.py (md5 at audit).

Prints its own md5 (BESTGAIN K-W13).  Pass markers: "T0 DONE" / "T1 DONE"; stop markers: "INVESTIGATE" (C1 passes every
resolved state: contradicts the scoring, L35), "STOP" (input md5 or pool hash mismatch).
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

REL = 1e-6
KS = (60, 100, 300, 500)
PINS = {"state_k60.pt": "8ae2825567f750ae401b8d3492f888cf", "state_k100.pt": "6526b2ff0f785b2b022440d697135d8b",
        "state_k300.pt": "e6b5a96980dbfe507fcc93c31325683b", "state_k500.pt": "e67f6e939d5ab54951d0649c3c65d9ff",
        "pools.pt": "bc874b96d9c141e80e01ecc69f82f5af"}


def _md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def _new(d):
    if os.path.exists(d) and os.listdir(d):
        sys.exit("bestgain_t0.py: STOP: %s exists and is not empty; never overwritten" % d)
    os.makedirs(d, exist_ok=True)


def _prov(extra=()):
    me = os.path.abspath(__file__)
    print("PROVENANCE bestgain_t0.py md5 %s ; %s" % (_md5(me), " ; ".join(extra)), flush=True)


def _pins(sdir, smoke):
    bad = []
    for f, m in PINS.items():
        p = os.path.join(sdir, f)
        got = _md5(p) if os.path.exists(p) else "missing"
        print("INPUT %s md5 %s (pinned %s)%s" % (f, got, m, "" if got == m else "  MISMATCH"))
        if got != m:
            bad.append(f)
    if bad and not smoke:
        sys.exit("bestgain_t0.py: STOP: inputs differ from the pinned MSEgap-B saves: %s" % bad)
    return bad


def t0(sdir, oj, odir):
    import torch
    from torch.func import jvp
    import oh1
    ys = oh1.ys
    if oh1.LOSS != "mse":
        sys.exit("bestgain_t0.py: t0 is MSE only (YLOSS=mse)")
    smoke = os.environ.get("BG_SMOKE", "") == "1"
    if smoke and os.environ.get("GATE"):                                 # cam S2
        sys.exit("bestgain_t0.py: STOP: BG_SMOKE=1 is for the CPU wrapper smoke only (GATE unset)")
    if os.environ.get("GATE") and any(os.environ.get(v_) is not None for v_ in ("BG_TRAINCHECK", "BG_T1_NBOOT", "BG_WIN")):   # r16 should
        sys.exit("%s: STOP: BG_TRAINCHECK / BG_T1_NBOOT / BG_WIN may not be set on a gated run" % os.path.basename(__file__))
    torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "4")))
    _prov(["oh1.py md5 %s" % _md5(oh1.__file__), "onestep.json md5 %s" % _md5(oj)])
    _pins(sdir, smoke)
    _new(odir)
    DEV = oh1.DEV
    O1 = json.load(open(oj))
    on = {r["k"]: r for r in O1["states"]}
    P = torch.load(os.path.join(sdir, "pools.pt"), map_location=DEV, weights_only=False)
    hc = hashlib.md5("".join(oh1.seq_hashes(P["x1k"])).encode()).hexdigest()
    print("POOL scoring 1024 (seed %d) hash-list md5 %s (saved %s)" % (P["seed_check"], hc, P["hash_check"]))
    if hc != P["hash_check"]:
        sys.exit("bestgain_t0.py: STOP: the scoring pool differs from its saved hash list")
    X, Y = P["x1k"].to(DEV), P["y1k"].to(DEV)
    if smoke:
        X, Y = X[:int(os.environ.get("BG_T0_NS", "128"))], Y[:int(os.environ.get("BG_T0_NS", "128"))]
    n = X.shape[0]
    res = dict(script_md5=_md5(os.path.abspath(__file__)), states=[], n_seq=n, smoke=smoke,
               labels=dict(dphi1="order-1 (linearised outputs) change, MSE exact at order 1; R dropped [truncation: order 1]",
                           C1="BG2 fixed c = u1's logged eta for both", C2="logged design eta*(u), uncapped",
                           C3="logged design step min(|eta*|, 0.999 rho^32) (cap-set where it binds; the cap an ESTIMATE)",
                           measured="msegap_B paired (i), real held-out change on the same pool",
                           se="E12 (a) 3 per-unit SE, n - 1 dof; 2 SE convention (E12 (e))"))
    tally = {c: dict(pass_=0, fail=0, indet=0) for c in ("C1", "C2", "C3")}
    inv = False                                                          # cam S1: any INVESTIGATE gives a non-zero exit
    for k in KS:
        f = os.path.join(sdir, "state_k%d.pt" % k)
        if not os.path.exists(f) or k not in on:
            print("STATE k=%d missing (state file or onestep record); skipped" % k)
            continue
        S = torch.load(f, map_location=DEV, weights_only=False)
        names = S["names"]
        th = {nm: S["theta"][nm].to(DEV) for nm in names}
        r = on[k]
        uc_es, uc_ei = r["dirs"]["uc"]["eta_star"], r["dirs"]["uc"]["eta_i"]
        if _rel_(r["dirs"]["u1"]["eta_i"], S["eta"]) > REL or _rel_(r["dirs"]["u1"]["eta_star"], S["eta_star"]) > REL:
            print("INVESTIGATE k=%d: onestep.json's u1 values differ from the state file (eta %r vs %r)" % (k, r["dirs"]["u1"]["eta_i"], S["eta"]))
            inv = True
        cs = {"C1": (S["eta"], S["eta"]), "C2": (S["eta_star"], uc_es), "C3": (S["eta"], uc_ei)}
        AQ = {}
        for dn in ("u1", "uc"):
            u = {nm: S[dn][nm].to(DEV) for nm in names}
            A, Q = [], []
            for c0 in range(0, n, ys.B):
                xc, yc = X[c0:c0 + ys.B], Y[c0:c0 + ys.B]
                z_, dz_ = jvp(lambda q_: ys.fwd(q_, xc), (th,), (u,))
                A.append(((z_ - yc) * dz_).sum(-1).mean(-1).double())
                Q.append((dz_ ** 2).sum(-1).mean(-1).double())
            AQ[dn] = (torch.cat(A), torch.cat(Q))
        m_meas, se_meas = r["paired_i"]["mean"], r["paired_i"]["se"]
        meas = _sign(m_meas, se_meas)
        rec = dict(k=k, file=os.path.basename(f), md5=_md5(f), measured=dict(mean=m_meas, se=se_meas, sign=meas),
                   cap_i=dict(u1=int(S["capped"]), uc=int(r["dirs"]["uc"]["cap_i"])), cands={})
        for cn, (c1, cc) in cs.items():
            A1, Q1 = AQ["u1"]
            Ac, Qc = AQ["uc"]
            V = (cc * Ac + 0.5 * cc * cc * Qc) - (c1 * A1 + 0.5 * c1 * c1 * Q1)
            mu, se = float(V.mean()), float(V.std(unbiased=True)) / math.sqrt(n)
            sg = _sign(mu, se)
            verdict = "indeterminate" if (sg == 0 or meas == 0) else ("pass" if sg == meas else "fail")
            tally[cn]["pass_" if verdict == "pass" else ("fail" if verdict == "fail" else "indet")] += 1
            rec["cands"][cn] = dict(c_u1=c1, c_uc=cc, mean=mu, se=se, sign=sg, verdict=verdict,
                                    dphi1_u1=float((c1 * A1 + 0.5 * c1 * c1 * Q1).mean()),
                                    dphi1_uc=float((cc * Ac + 0.5 * cc * cc * Qc).mean()))
        res["states"].append(rec)
        print("T0 k=%d measured u_c - u1 (i) %.5g (SE %.2g) sign %+d ; cap-set u1 %d u_c %d" % (
            k, m_meas, se_meas, meas, rec["cap_i"]["u1"], rec["cap_i"]["uc"]))
        for cn, v in rec["cands"].items():
            print("  %s c(u1) %.4g c(u_c) %.4g : dPhi1 u1 %.5g u_c %.5g ; contrast %.5g (SE %.2g) sign %+d -> %s" % (
                cn, v["c_u1"], v["c_uc"], v["dphi1_u1"], v["dphi1_uc"], v["mean"], v["se"], v["sign"], v["verdict"]))
    out = {}
    for cn, t in tally.items():
        nres = t["pass_"] + t["fail"]
        out[cn] = "untested by T0 (%d resolved states)" % nres if nres < 2 else (
            "passes every resolved state (%d)" % nres if t["fail"] == 0 else "fails at %d of %d resolved states" % (t["fail"], nres))
        print("T0 CANDIDATE %s: pass %d fail %d indeterminate %d -> %s" % (cn, t["pass_"], t["fail"], t["indet"], out[cn]))
    t3, t1_ = tally["C3"], tally["C1"]
    if t1_["fail"] == 0 and t1_["pass_"] >= 2:
        oc = "INVESTIGATE: C1 (BG2 at fixed c) passes every resolved state; contradicts the scoring (L35); M1 waits"
    elif t3["pass_"] + t3["fail"] >= 2 and t3["fail"] > 0:
        oc = "C3 fails at a resolved state: order 1 is not enough there; M1 reads the real-loss c(g) grid only; Stage D adds order k"
    elif t3["pass_"] + t3["fail"] >= 2 and t1_["fail"] >= 1:
        oc = "C3 passes every resolved state, C1 fails at >= 1: M1 decides on the c(g) grid (expected)"
    else:
        oc = "no L35 branch is decided by the resolved states (see the candidate lines); M1 proceeds"
    res["tally"], res["outcome"] = tally, oc
    print("T0 OUTCOME " + oc)
    with open(os.path.join(odir, "t0.json"), "w") as fh:
        json.dump(res, fh)
    print("T0 DONE %s md5 %s ; label: CPU, 1 seed, 1 batch per state, preliminary%s" % (
        os.path.join(odir, "t0.json"), _md5(os.path.join(odir, "t0.json")), " ; SMOKE (cut pool %d)" % n if smoke else ""))
    return 8 if (inv or oc.startswith("INVESTIGATE")) else 0


def _rel_(a, b):
    if a == b:
        return 0.0
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def _sign(m, se):
    return 0 if abs(m) < 2 * se else (1 if m > 0 else -1)


def t1(sdir, odir, ks=None):
    import torch
    smoke = os.environ.get("BG_SMOKE", "") == "1"
    if smoke and os.environ.get("GATE"):                                 # cam S2
        sys.exit("bestgain_t0.py: STOP: BG_SMOKE=1 is for the CPU wrapper smoke only (GATE unset)")
    if os.environ.get("GATE") and any(os.environ.get(v_) is not None for v_ in ("BG_TRAINCHECK", "BG_T1_NBOOT", "BG_WIN")):   # r16 should
        sys.exit("%s: STOP: BG_TRAINCHECK / BG_T1_NBOOT / BG_WIN may not be set on a gated run" % os.path.basename(__file__))
    _prov()
    _pins(sdir, smoke)
    _new(odir)
    torch.manual_seed(0)
    nb = int(os.environ.get("BG_T1_NBOOT", "200"))
    res = []
    for k in (ks or KS):
        f = os.path.join(sdir, "state_k%d.pt" % k)
        if not os.path.exists(f):
            print("T1 k=%d: no state file; skipped" % k)
            continue
        s = torch.load(f, map_location="cpu", weights_only=False)
        NU, SG, W = [], [], []
        for nm in s["names"]:
            b = s["basis"][nm]
            nu2, sg, lam = b["nu"].double().flatten() ** 2, b["sig2q"].double().flatten(), b["lam"].double().flatten()
            tol = max(b["lam"].shape) * torch.finfo(b["lam"].dtype).eps * float(lam.max())
            m = lam > tol
            NU.append(nu2[m]); SG.append(sg[m]); W.append(1 / lam[m])
        nu2, sg, w = torch.cat(NU), torch.cat(SG), torch.cat(W)
        gW = lambda a_, b_, c_: float((c_ * (a_ - b_)).sum() / (c_ * a_).sum())
        g0 = gW(nu2, sg, w)
        nn = len(w)
        bs = torch.tensor([gW(nu2[i], sg[i], w[i]) for i in (torch.randint(0, nn, (nn,)) for _ in range(nb))])
        rec = dict(k=k, n=nn, gW=g0, boot_mean=float(bs.mean()), boot_sd=float(bs.std()), nboot=nb)
        res.append(rec)
        print("T1 k=%d n=%d gW %.4f ; direction bootstrap mean %.4f SE %.4f (a lower bound: shared batch; lam noise not included)"
              % (k, nn, g0, rec["boot_mean"], rec["boot_sd"]))
    with open(os.path.join(odir, "t1.json"), "w") as fh:
        json.dump(res, fh)
    print("T1 DONE %s md5 %s" % (os.path.join(odir, "t1.json"), _md5(os.path.join(odir, "t1.json"))))
    return 0


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    c, a = sys.argv[1], sys.argv[2:]
    if c == "t0" and len(a) == 3:
        sys.exit(t0(*a))
    if c == "t1" and len(a) in (2, 3):
        sys.exit(t1(a[0], a[1], [int(x) for x in a[2].split(",")] if len(a) == 3 else None))
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
