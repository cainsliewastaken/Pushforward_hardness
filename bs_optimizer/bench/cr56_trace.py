#!/usr/bin/env python
"""cr56_trace.py -- CR56.r1 trace (contract active/inbox/2026-12-14_CR56.r1.md, md5 fbf9934ec6bfa63947e5b8cd4333b919, Method 1):
a READ-ONLY hook around the unchanged bench/oh1.py that records, at every step of one OH1 v4 CE reference run, what the run's
memory took.

  cr56_trace.py ARM OUT_DIR        ARM = a1 (k <= 300) | a2 (k <= 100)   (env as oh1.py: YDEV, YLOSS, YSEED)

Recorded per step j = 2..KSTOP (oh1.py's loop step; step 1 is SOAP's published first step, no reading), all copies on the CPU:
  theta_j  the weights the step's gradient was taken at
  g_j      the gradient OH1.direction received (the reading the mean takes: oh1.py gp = P(g), the mean of the two halves)
  T_j      the transport in weight space: project_back(lam * project(d_{j-1})) in the step's basis, lam the one before this step's
           reading (oh1.py L475-L481, trans=gnd; zero when there is no previous step or lambda)
  chi_j    the gain per tensor (glog g; for gain=const checked against (1 - b1) / (1 - b1^t))
Memory (read by cr56_read.py): m_j = (1 - chi_j)(m_{j-1} + T_j) + chi_j g_j, m-_k = m_{k-1} + T_k.
At the state steps the hook also keeps m- (SOAP's basis), Q and the lambda that formed u (the CPU smoke reads these; the gated
read uses BESTGAIN's saved states).
Check (INVESTIGATE, exit 8; printed readout in the smoke): every step's eta and g_ew equal the reference json's to 1e-6 relative
(CR56_TRACE_MAX).  Writes OUT_DIR/trace.pt only after the check.  Pass marker "TRACE OK".
BG_SMOKE=1 (CPU only, GATE unset): KSTOP = BG_SMOKE_K (8), training stream K = 32, no pool checks or late readouts (pchk 0,
late 0; read-only diagnostics of the run).
"""
import json
import math
import os
import sys
import time

import torch

import bestgain_grid as bg          # installs the NaN/inf guard on stdout; TF32Off, _md5f, SMOKE

oh1, ys = bg.oh1, bg.oh1.ys
bso = oh1.bso
DEV, LOSS, B = oh1.DEV, oh1.LOSS, oh1.B
SMOKE = bg.SMOKE
TOL = 1e-6                                   # contract Verification (CR56_TRACE_MAX)
REF_MD5 = {"a1": "9827064c9ab612698a0f51db3d497da9", "a2": "2f8618a891582a1c0181b7f4e6efee4e"}
RULE = {"a1": "ppool", "a2": "const"}
KSTOPS = {"a1": 300, "a2": 100}
STEPS = {"a1": [60, 100, 300], "a2": [60, 100]}
if SMOKE:
    KS_ = int(os.environ.get("BG_SMOKE_K", "8"))
    KSTOPS = {"a1": KS_, "a2": KS_}
    STEPS = {"a1": [KS_ - 4, KS_ - 2, KS_], "a2": [KS_ - 4, KS_]}


def stop(msg):
    print("INVESTIGATE " + msg + ": STOP", flush=True)
    sys.exit(8)


c_ = lambda t: t.detach().to("cpu").clone()


def rel(x, y):
    if x == y or (x != x and y != y):
        return 0.0
    e = abs(x - y) / max(abs(y), 1e-300)
    return e if e == e else float("inf")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in KSTOPS:
        sys.exit(__doc__)
    arm_label, odir = sys.argv[1], sys.argv[2]
    if SMOKE and (DEV != "cpu" or os.environ.get("GATE")):
        sys.exit("cr56_trace.py: STOP: BG_SMOKE=1 is for the CPU smoke only (YDEV=cpu, GATE unset)")
    if LOSS != "ce" or ys.SEED != 5:
        sys.exit("cr56_trace.py: STOP: CE, seed 5 only (YLOSS=%s YSEED=%d)" % (LOSS, ys.SEED))
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("cr56_trace.py: STOP: %s exists and is not empty; never overwritten" % odir)
    os.makedirs(odir, exist_ok=True)
    refj = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_OH1_v4_ce/ce_s5_%s.json" % arm_label)
    if bg._md5f(refj) != REF_MD5[arm_label]:
        stop("reference %s md5 is not %s" % (refj, REF_MD5[arm_label]))
    R = json.load(open(refj))["res"]
    if len(R) != 1:
        stop("one arm per reference file expected")
    arm = dict(R[0]["arm"])
    kref = max(k for k, _, _ in R[0]["hl"])
    a_full = dict(oh1.ARM0, **arm)
    if a_full["trans"] != "gnd" or a_full["prec"] != "gn" or a_full["lean"] or a_full["gain"] != RULE[arm_label] or not a_full["plog"]:
        stop("the reference arm is not trans=gnd, prec=gn, lean=0, plog=1, gain=%s" % RULE[arm_label])
    KSTOP, saveks = KSTOPS[arm_label], STEPS[arm_label]
    K = kref                                                   # make_pool(K) and so the batch stream are the reference's
    if SMOKE:
        K = 32
        arm.update(pchk=0, late=0)
    me = os.path.abspath(__file__)
    print("PROVENANCE cr56_trace.py md5 %s ; oh1.py md5 %s ; bestgain_grid.py md5 %s ; reference %s md5 %s" % (
        bg._md5f(me), bg._md5f(oh1.__file__), bg._md5f(bg.__file__), refj, REF_MD5[arm_label]), flush=True)
    print("ARM %s %s ; K %d stop after %d ; state steps %s ; smoke %s" % (arm_label, json.dumps(arm), K, KSTOP, saveks, SMOKE),
          flush=True)

    HK = dict(armed=False, cap=None, steps={}, recs={})

    orig_up = oh1.OH1.update_preconditioner

    def up_hook(self, grad, state, *args, **kw):
        if HK["cap"] is not None:                               # before the published refresh may permute lambda
            HK["cap"][id(state)] = None if state.get("lam") is None else c_(state["lam"])
        return orig_up(self, grad, state, *args, **kw)
    oh1.OH1.update_preconditioner = up_hook

    orig_dir = oh1.OH1.direction

    def dir_hook(self, g, ga=None, gb=None, s=None, sa=None, sb=None, gold=None, sq=None):
        k, a, (b1, _) = self.k_now, self.a, self.param_groups[0]["betas"]
        if not HK["armed"]:
            a["kstop"] = KSTOP                                  # ends the loop after step KSTOP (as bestgain_save.py)
            HK["armed"] = True
        if not all("Q" in self.state[p] for p in self.params):  # SOAP's published first step: no reading
            return orig_dir(self, g, ga, gb, s, sa, sb, gold, sq)
        th = [c_(p) for p in self.params]
        gl = [c_(x) for x in g]
        Tw, pre = [], []
        with torch.no_grad():
            for i, p in enumerate(self.params):
                st = self.state[p]
                fs = {"Q": [q.clone() if torch.is_tensor(q) else q for q in st["Q"]]}
                Tr = None
                if st.get("dprev") is not None and st.get("lam") is not None:   # oh1.py L475-L481, lean=0
                    Tr = st["lam"] * self.project(st["dprev"], fs)
                Tw.append(torch.zeros_like(th[i]) if Tr is None else c_(self.project_back(Tr, fs)))
                if k in saveks:
                    t = st["step"] + 1
                    ea = st["exp_avg"]
                    if a["gain"] == "const":
                        mm = ea / (1.0 - b1 ** (t - 1)) + (Tr if Tr is not None else 0.0)
                    else:
                        mm = ea + Tr if Tr is not None else ea.clone()
                    pre.append(dict(Q=fs["Q"], mm=c_(mm), t=t))
        HK["cap"] = {}
        out = orig_dir(self, g, ga, gb, s, sa, sb, gold, sq)
        cap, HK["cap"] = HK["cap"], None
        chi = [float(self.glog[i]["g"]) for i in range(len(self.params))]
        if a["gain"] == "const":
            t = self.state[self.params[0]]["step"]
            w = (1 - b1) / (1 - b1 ** t)
            if any(abs(x - w) > 1e-12 for x in chi):
                stop("gain=const: glog g is not (1 - b1)/(1 - b1^t) at k=%d" % k)
        HK["steps"][k] = dict(theta=th, g=gl, T=Tw, chi=chi)
        if k in saveks:
            HK["recs"][k] = dict(Q=[[c_(q) if torch.is_tensor(q) else q for q in r["Q"]] for r in pre],
                                 m_minus=[r["mm"] for r in pre], lam=[cap[id(self.state[p])] for p in self.params])
        return out
    oh1.OH1.direction = dir_hook

    t0 = time.time()
    pool = bso.make_pool(K)
    hl, diag, mem, info = oh1.run_oh1(arm, K, pool, "cr56 trace")
    print("RUN steps %d (stop after %d) in %.0fs" % (info["steps"], KSTOP, time.time() - t0), flush=True)
    if info["steps"] != KSTOP or info["nonfinite"] is not None:
        stop("the replay did not reach step %d (steps %d, nonfinite %s)" % (KSTOP, info["steps"], info["nonfinite"]))
    if sorted(HK["steps"]) != list(range(2, KSTOP + 1)) or sorted(HK["recs"]) != saveks:
        stop("the hook did not record steps 2..%d and states %s" % (KSTOP, saveks))
    ref = {r["k"]: r for r in R[0]["info"]["steps_log"]}
    log = {r["k"]: r for r in info["steps_log"]}
    worst, where = 0.0, None
    for k in range(1, KSTOP + 1):
        for key in ("eta", "g_ew"):
            e = rel(float(log[k][key]), float(ref[k][key]))
            if e > worst:
                worst, where = e, (k, key)
    print("CR56_TRACE_MAX = %.6g" % worst, flush=True)
    print("TRACE CHECK %s: eta and g_ew of %d steps against the reference, level %g, worst at %s%s" % (
        arm_label, KSTOP, TOL, where, " (smoke: CPU against the GPU reference, readout)" if SMOKE else ""), flush=True)
    if not SMOKE and worst > TOL:
        stop("TRACE CHECK %s: %.6g above %g" % (arm_label, worst, TOL))
    names = list(ys.init(ys.SEED).keys())
    train = oh1.seq_hashes(pool[0][:KSTOP * B])
    out = dict(arm_label=arm_label, arm=arm, names=names, shapes=[list(v.shape) for v in ys.init(ys.SEED).values()], K=K,
               kstop=KSTOP, state_steps=saveks, seed=ys.SEED, loss=LOSS, smoke=SMOKE, ref=refj, ref_md5=REF_MD5[arm_label],
               trace_max=worst, train_hashes=train, steps=HK["steps"], recs=HK["recs"],
               code=dict(cr56_trace=bg._md5f(me), oh1=bg._md5f(oh1.__file__)))
    p_ = os.path.join(odir, "trace.pt")
    torch.save(out, p_ + ".tmp")
    os.replace(p_ + ".tmp", p_)
    print("SAVE %s md5 %s ; steps %d ; label: 1 seed (%d), preliminary" % (p_, bg._md5f(p_), len(HK["steps"]), ys.SEED), flush=True)
    print("TRACE OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
