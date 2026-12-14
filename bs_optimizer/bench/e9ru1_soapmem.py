#!/usr/bin/env python
"""e9ru1_soapmem.py -- E9R.u1.u2 (contract theory/inbox/E9R.u1.u2.md, revision 1).  MEASURE-ONLY.
Is the 0.2% between sum_t c_t g_t and published SOAP's first moment the TF32 rounding inside SOAP's optimizer step?

Input: replay_soap.pt of e9ru1_mem (g_t of the 12 tensors of the Muon block group mu, calls 1..501; live_memory at k = 150, 500).
Two arms that differ in one flag (bso.tf32_set(True) / (False) around the whole arm): published soap.py (md5 pinned), betas
(0.9, 0.95), weight_decay 0, precondition_frequency 10, all else default, on zero-valued float32 parameters; call t sets
p.grad = g_t and calls step().  At k, before call k+1: m_arm = project_back(0.9 exp_avg + 0.1 project(g_{k+1})) (the replay's
live record, e9ru1_mem.py replay_soap).  e_arm,k = |m_arm - a_k| / |a_k|, a_k = sum_{t<=k+1} c_t g_t in float64, c_1 = 0,
c_t = 0.1 * 0.9^(k+1-t) for t >= 2 (E9R.u1's weights).  r_k = e_off,k / e_on,k.

End: "E9RU1SM OK" (exit 0), or "E9RU1SM INVESTIGATE: <why>" (exit 9, no end state).  Real mode needs YDEV=cuda.
--smoke (CPU allowed): k = (50, 60), no live memory or Verification limit is compared, every key carries the prefix SMOKE_;
no number is usable.
"""
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time

T0 = time.time()
HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.environ.get("YBENCH", HERE)                      # staged copy: the bench modules (in the repo HERE is bench)
CONTRACT = "theory/inbox/E9R.u1.u2.md revision 1"
LABEL = "1 seed (5), CE, two states, one synthetic bench, preliminary"
REPLAY_REL = "bso_E9Ru1/mem/replay_soap.pt"                 # under $SCRATCH/hn_logs
REPLAY_MD5 = "e7be0973c85e082c74ea6b91b8b6b2ec"
SOAP_DIR_REL = "swin_long24/code/optimizer/bench/third_party/soap"
SOAP_MD5 = "d90c23e2042f506e7f6919e286a5982f"
B1, B2, PF = 0.9, 0.95, 10
STATES_REAL, STATES_SMOKE = (150, 500), (50, 60)
CALLS_SAVED, NTENSOR = 501, 12
TOL_FEED, TOL_AGREE = 1e-4, 0.1                             # contract, Verification 1 and 2 (chosen limits)
R_TF32, R_NOT = 0.1, 0.5                                    # contract, Stop condition (chosen criteria)

ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
ap.add_argument("--out", required=True)
ap.add_argument("--smoke", action="store_true")
ARGS = ap.parse_args()
SMOKE = ARGS.smoke
if not os.environ.get("YDEV"):
    sys.exit("e9ru1_soapmem.py: YDEV is required")
if os.path.exists(ARGS.out):
    sys.exit("e9ru1_soapmem.py: %s exists (never overwritten)" % ARGS.out)
sys.path.insert(0, BENCH)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("e9ru1_soapmem.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))
if not SMOKE and ys.DEV != "cuda":
    sys.exit("e9ru1_soapmem.py: the run is on the GPU (YDEV=cuda); CPU only with --smoke")
torch.set_num_threads(min(4, torch.get_num_threads()))      # shared login node
F64 = torch.float64
DEV = ys.DEV
SD = os.path.join(os.environ["SCRATCH"], "hn_logs")
STATES = STATES_SMOKE if SMOKE else STATES_REAL
ARMS = (("on", True), ("off", False))
os.makedirs(ARGS.out)
LOGF = open(os.path.join(ARGS.out, "log.txt"), "w")
RES = {"contract": CONTRACT, "labels": LABEL, "smoke": SMOKE, "complete": False, "stop": [], "inputs": {}, "arms": {},
       "checks": {}, "states": {}, "end_state": None,
       "settings": {"states": list(STATES), "betas": [B1, B2], "precondition_frequency": PF, "weight_decay": 0.0,
                    "torch": torch.__version__, "device": DEV,
                    "gpu": torch.cuda.get_device_name() if DEV == "cuda" else None}}


def log(s):
    line = "[%7.1fs] %s" % (time.time() - T0, s)
    print(line, flush=True)
    LOGF.write(line + "\n")
    LOGF.flush()


def key(s):
    """a summary line: column 0, no time stamp (node/predict_score.py takes the last number after the key)"""
    s = ("SMOKE_" if SMOKE else "") + s
    print(s, flush=True)
    LOGF.write(s + "\n")
    LOGF.flush()


def dump():
    with open(os.path.join(ARGS.out, "results.json.tmp"), "w") as fh:
        json.dump(RES, fh, indent=1, default=str)
    os.replace(os.path.join(ARGS.out, "results.json.tmp"), os.path.join(ARGS.out, "results.json"))


def halt(why):
    RES["stop"].append(why)
    dump()
    key("E9RU1SM INVESTIGATE: %s" % why)
    sys.exit(9)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def nrm(v):
    return float(torch.linalg.vector_norm(v))


def linear_sum(g, k):
    """a_k = sum_{t<=k+1} c_t g_t in float64 (row t-1 of g is g_t); c_1 = 0 (soap.py skips the first step)"""
    t = torch.arange(1, k + 2, dtype=F64)
    c = (1 - B1) * B1 ** (k + 1 - t)
    c[0] = 0.0
    return c @ g[:k + 1].to(F64)


def orth_defect(opt, params):
    """max |Q^T Q - I| over every Q of every tensor (float64)"""
    worst = 0.0
    for p in params:
        for q in opt.state[p]["Q"]:
            if len(q):
                q = q.to(F64)
                worst = max(worst, float((q.T @ q - torch.eye(q.shape[1], dtype=F64, device=q.device)).abs().max()))
    return worst


def run_arm(SOAP, g, shapes, on):
    """one pass over calls 1..max(STATES)+1 -> ({k: m_arm flat float64 CPU}, {k: max|Q^TQ - I|}, flags at start and end)"""
    sizes = [math.prod(s) for s in shapes]
    with bso.tf32_set(on):
        # torch 2.10: once a tf32_set block has exited (it restores by set_float32_matmul_precision), the legacy setter alone
        # leaves a mixed state in which the precision cannot be read (bso.tf32_flags raises); set the new API to match.
        torch.set_float32_matmul_precision("high" if on else "highest")
        flags = [bso.tf32_flags()]
        log("arm %s: TF32 FLAGS %s" % ("on" if on else "off", flags[0]))
        params = [torch.zeros(s, dtype=torch.float32, device=DEV) for s in shapes]
        opt = SOAP(params, betas=(B1, B2), weight_decay=0.0, precondition_frequency=PF)
        mem, orth = {}, {}
        for t in range(1, max(STATES) + 2):
            for p, v, s in zip(params, torch.split(g[t - 1].to(DEV), sizes), shapes):
                p.grad = v.reshape(s).clone()
            k = t - 1
            if k in STATES:                                 # before call k+1, as the replay's live record
                live = []
                with torch.no_grad():
                    for p in params:
                        st = opt.state[p]
                        ea = st["exp_avg"] * B1 + opt.project(p.grad, st) * (1 - B1)
                        live.append(opt.project_back(ea, st).detach().reshape(-1))
                mem[k] = torch.cat(live).cpu().to(F64)
                orth[k] = orth_defect(opt, params)
            if k < max(STATES):
                opt.step()
        flags.append(bso.tf32_flags())
    return mem, orth, flags


def provenance():
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = {n: md5(f) for n, f in (("e9ru1_soapmem", os.path.realpath(__file__)), ("yardstick_seq", ys.__file__),
                                   ("bso", bso.__file__))}
    return {"commit": head or "unknown", "md5": mods}


def main():
    RES["provenance"] = provenance()
    log("E9R.u1.u2 %s | %s | commit %s%s" % (CONTRACT, LABEL, RES["provenance"]["commit"], "  [SMOKE: not usable]" if SMOKE else ""))
    soap_path = os.path.join(os.environ["SCRATCH"], SOAP_DIR_REL, "soap.py")
    for path, want in ((soap_path, SOAP_MD5), (os.path.join(SD, REPLAY_REL), REPLAY_MD5)):
        got = md5(path)
        if got != want:
            halt("input md5 %s: %s != pinned %s" % (path, got, want))
        RES["inputs"][path] = got
    sys.path.insert(0, os.path.dirname(os.path.realpath(soap_path)))
    from soap import SOAP

    d = torch.load(os.path.join(SD, REPLAY_REL), map_location="cpu")
    names, shapes, g = d["names"], [tuple(s) for s in d["shapes"]], d["g_mu"]
    sizes = [math.prod(s) for s in shapes]
    if not (d["calls"] == CALLS_SAVED and len(names) == NTENSOR and all(len(s) == 2 for s in shapes)
            and g.dtype == torch.float32 and tuple(g.shape) == (CALLS_SAVED, sum(sizes))):
        halt("replay_soap.pt does not have the layout of the contract")
    a = {k: linear_sum(g, k) for k in STATES}

    mem, flags = {}, {}
    for arm, on in ARMS:
        mem[arm], orth, flags[arm] = run_arm(SOAP, g, shapes, on)
        RES["arms"][arm] = {"tf32_flags": flags[arm][0], "tf32_flags_end": flags[arm][1], "max_orth_defect": orth}
        log("arm %s done; max|Q^TQ - I| %s" % (arm, " ".join("k=%d %.3g" % kv for kv in orth.items())))
        dump()

    fails, e = [], {}
    for k in STATES:
        rec = {"e": {}, "e_per_tensor": {}}
        for arm, _ in ARMS:
            diff = mem[arm][k] - a[k]
            e[(arm, k)] = rec["e"][arm] = nrm(diff) / nrm(a[k])
            rec["e_per_tensor"][arm] = {n: nrm(x) / nrm(y) for n, x, y in
                                        zip(names, torch.split(diff, sizes), torch.split(a[k], sizes))}
        rec["on_minus_off_rel"] = nrm(mem["on"][k] - mem["off"][k]) / nrm(mem["off"][k])
        log("k=%d: e on %.6g off %.6g; |m_on - m_off|/|m_off| %.6g" % (k, e[("on", k)], e[("off", k)], rec["on_minus_off_rel"]))
        if not all(math.isfinite(v) for v in (e[("on", k)], e[("off", k)], rec["on_minus_off_rel"])):
            fails.append("non-finite at k=%d" % k)
        if not SMOKE:
            live = d["live_memory"][k].to(F64)
            rec["v1_feed_rel"] = nrm(mem["on"][k] - live) / nrm(live)
            rec["d_replay"] = nrm(a[k] - live) / nrm(live)
            log("V1 k=%d: |m_on - live|/|live| = %.3g (limit %g)" % (k, rec["v1_feed_rel"], TOL_FEED))
            log("V2 k=%d: e_on %.6g against |a - live|/|live| %.6g (within %g%%)" % (k, e[("on", k)], rec["d_replay"], 100 * TOL_AGREE))
            if not rec["v1_feed_rel"] <= TOL_FEED:
                fails.append("V1 k=%d %.3g" % (k, rec["v1_feed_rel"]))
            if not abs(e[("on", k)] / rec["d_replay"] - 1.0) <= TOL_AGREE:
                fails.append("V2 k=%d %.4g against %.4g" % (k, e[("on", k)], rec["d_replay"]))
            if not rec["on_minus_off_rel"] > 0:
                fails.append("V3 k=%d: the arms give the same memory (the flag did not reach the arithmetic)" % k)
        RES["states"][k] = rec
    if not SMOKE:
        for arm, on in ARMS:
            for fl in flags[arm]:
                if (fl["cuda.matmul.allow_tf32"] is not on or fl["float32_matmul_precision"] != ("high" if on else "highest")
                        or fl["NVIDIA_TF32_OVERRIDE"] != "unset"):
                    fails.append("V3 flags of arm %s: %s" % (arm, fl))
    dump()
    if fails:
        halt("verification failed (%s); no end state" % "; ".join(fails))

    for arm, _ in ARMS:
        for k in STATES:
            key("E9RU1SM_E_%s_%d = %.6g" % (arm.upper(), k, e[(arm, k)]))
    if SMOKE:
        end = "not read (smoke)"
    else:
        r = {k: e[("off", k)] / e[("on", k)] for k in STATES}
        RES["ratio_off_on"] = r
        nums = "; ".join("k=%d e_on %.6g e_off %.6g r %.6g" % (k, e[("on", k)], e[("off", k)], r[k]) for k in STATES)
        if all(v <= R_TF32 for v in r.values()):
            end = "(a) TF32 rounding"
        elif all(v >= R_NOT for v in r.values()):
            end = "(b) not TF32"
        else:
            end = "(c) partly or state-dependent"
        end += " | " + nums
    RES["end_state"] = end
    RES["seconds"] = time.time() - T0
    RES["complete"] = True
    dump()
    key("E9RU1SM END STATE: %s" % end)
    log("done in %.1f s%s" % (time.time() - T0, "  SMOKE: not usable" if SMOKE else ""))
    key("E9RU1SM OK")


if __name__ == "__main__":
    main()
