#!/usr/bin/env python
"""tb_split.py -- T-b rev 2.2 (contract active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, md5 8d32940bed856ac2b553a5ff10d6c772):
published Muon's one-step decrease split by parameter group at Muon's own step s = 1, and each part's direction quality (scale
removed) against the order-1 ray restricted to its group.  MEASURE-ONLY.  Built on F20's pipeline (a1s3_split.py dd0ce4ed: data sets,
the stepgap.cg call, corner()'s line / root test / into_S), with a group mask.  Muon is a reference point, not a bar; no rankings.

Modes (one file, so the group mask is defined once):
  replay    once per loss.  bso.run_muon (unmodified; published SingleDeviceMuonWithAuxAdam, muon.py 94073fa1 unmodified) at the
            input rate pair YTB_LRM (Muon rate lr_M) and YTB_LRAUX (auxiliary Adam rate), seed YSEED (5), K steps, on bso.make_pool(K).
            A global optimizer step hook (torch.optim.optimizer.register_optimizer_step_{pre,post}_hook) copies the weights just before
            and just after call k+1 for every k in YTB_STATES: theta_k and theta_{k+1}, so Muon's step d = theta_{k+1} - theta_k is the
            one run_muon takes.  The hooks only read; run_muon, muon.py and the trajectory are untouched.  The hook also names each
            tensor of the optimizer's two param groups (call 1: values equal ys.init(YSEED) by name) and logs the rates of the call.
            Replay check (contract): the replayed held-out loss at steps 10 and 20 equals MF3's logged value (YTB_MF3 json, md5
            YTB_MF3MD5, the arm with this rate pair, loss, seed and K) to |diff| <= 1e-6 [gate: exit 3 otherwise]; every other logged
            step and MF3's saved states at each k are compared and reported (flag on a difference > 1e-6, not a gate).
            Writes YOUT/results.json and YOUT/tensors/theta_<j>.pt (float32, as captured) with an md5 manifest.
  analysis  (default) one state k = YTB_STATE from a replay dir (YIN, YRESMD5), as a1s3_split.py's main:
            d = theta_{k+1} - theta_k in float64; P_mu, P_a = the published split (bso.muon_split, which bso.muon_build hands to the class;
            checked against the replay's optimizer groups); d_mu = P_mu d, d_a = P_a d (d_mu + d_a = d checked to 1e-6).
            Sets D (YN 1024, seed 31001), F (YNF 2048, seed 31002), A (YNA 1024, seed 31021), drawn TF32 off (a1s3_split.py:234, 246).
            (1) s = 1 shares on F: share_mu = dec(d_mu)/dec(d), share_a = dec(d_a)/dec(d), interaction = dec(d) - dec(d_mu) - dec(d_a);
                90% intervals and sd from F's per-sequence bootstrap (paired).
            (2) restricted rays r_x = -(G_D)_xx^+ g_{D,x}, (G_D)_xx u = P_x G_D P_x u, g_{D,x} = P_x g_D [stand-in: order 1; block
                restriction]: stepgap.cg (stepgap.py:94) with stepgap's own Gv call (stepgap.py:105) bound, for the solve only, to the
                masked product; YCGIT 250 iterations [truncation: iteration count], snapshots YSNAPS 64, 250: relative residual (cg's
                recursive one and the true |P_x G_D u + g_{D,x}| / |g_{D,x}|), order-1 decrease -(g_D.u + u.G_D u / 2) at each, and the
                label "against an unconverged ray (residual r)" when it changes by > 20% between the snapshots.
            (3) d, d_mu, d_a, r_mu, r_a each at its line optimum on A inside {rho_hat_32 > 1} with the 0.999 rho_hat_32 guard
                (a1s3_split.py corner(): stepgap.line, a1s1b_red.rho_of on D, into_S), scored on F: s_line, bind flag (s_line at
                0.999 rho_hat_32), E8 label, fractions dec(d_x at s_line)/dec(r_x at its s_line), labelled "direction quality, scale
                removed".  Per s = 1 direction (d, d_mu, d_a): whether 1 < 0.999 rho_hat_32, else the "left the estimate" label.
            Writes YOUT/results.json, YOUT/tensors (directions, F per-sequence losses).
  combine   tb_split.py combine <results_k1.json> <results_k2.json> [<results_k3.json>] <out.json>: the outcome (a)/(b)/(c) for one
            loss by the contract's Decision, and whether one more state (k = 300) is due.
Env: YDEV (required in replay/analysis; must equal the device in use), YLOSS, YSEED; replay: YOUT YTB_LRM YTB_LRAUX YTB_MF3 YTB_MF3MD5,
  YK (600), YTB_STATES ("150,500"); analysis: YOUT YIN YRESMD5 YTB_STATE, YN YNF YNA YCGIT YSNAPS YNBOOT YEVALMAX.
  YTB_SMOKE=1: replay may run without MF3 json or with a failed check, and the analysis may use such a replay only with YN <= 64; every
  such output carries "SMOKE: not usable".  YSTATE must be unset (run_muon would save states there).  YBENCH: bench dir (staged copy).
Labels: 1 seed, 2 states per loss, preliminary; restricted rays are stand-ins, never d*; cap-set labels; one-step readings only; a
partial answer to R8 (F17).  rho_hat_32: [truncation: finite K = 32, root-test estimate of R].
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
CONTRACT = "active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md 8d32940bed856ac2b553a5ff10d6c772"
LABEL = "1 seed (5), 2 states per loss, preliminary; one-step readings only; a partial answer to R8 (F17); no rankings"
CAPSET = "cap-set, E8: ray length inside the estimate, not operator quality"
UNCONV = "against an unconverged ray (residual %.3g)"
LEFT = "Muon's step left the estimate (E10 class (i), unclassified)"
SCALE_REMOVED = "direction quality, scale removed"
RAY_LABEL = "[stand-in: order 1; block restriction] r_x = -(G_D)_xx^+ g_{D,x}; never d*; CG iterate [truncation: iteration count]"
RHO_LABEL = "[truncation: finite K = 32, root-test estimate of R]"
NONFINITE = ("non-finite value: classified E10 item 5 class (i) 'left R or unclassified' (the step is not shown inside R; inside "
             "{rho_hat_32 > 1} is not shown inside R); a non-finite value after a finite real step is arithmetic on this bench "
             "(ESTIMATORS L102): the fault is found and fixed before any result of this code is used")
ACC7 = ("region = {rho_hat_32 > 1}, the root-test estimate of R at order 32 [truncation: finite K]; the 24->32 change is a "
        "self-consistency spread, not an error bound against R; no error bound against R exists at edge or solver points "
        "(ACCOUNTS (7))")
SEED_D, SEED_F, SEED_A = 31001, 31002, 31021      # contract (F20's sets)
SEED_BOOT = 31091                                 # bootstrap resampling [disclosed choice; not fixed by the contract]
SEED_PROBE = 31061                                # operator-mask check probe [disclosed choice]
CONV_TOL = 0.2                                    # contract: order-1 decrease changes by > 20% between the snapshots -> unconverged
REPLAY_TOL = 1e-6                                 # contract: replay matches MF3's held-out at steps 10 and 20 "to 1e-6" (absolute, nats)
REPLAY_STEPS = (10, 20)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def check_finite(obj, path=""):                 # a1late.py:181 (verbatim logic)
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            bad += check_finite(v, "%s/%s" % (path, k))
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            bad += check_finite(v, "%s[%d]" % (path, i))
    elif isinstance(obj, float) and not math.isfinite(obj):
        bad.append(path)
    return bad


# ================================================================================================================ combine (no torch)
def place(sh, thr):
    """contract Thresholds: a share whose 90% bootstrap interval contains thr is not placed on either side"""
    lo, hi = sh["boot_q05_q95"]
    if lo <= thr <= hi:
        return "straddles %g" % thr
    return ">= %g" % thr if sh["ratio"] >= thr else "< %g" % thr


def combine(files, out):
    if os.path.exists(out):
        sys.exit("combine: %s exists (never overwritten)" % out)
    R = [json.load(open(f)) for f in files]
    keys = [(r["settings"]["loss"], r["settings"]["seed"], r["settings"]["lr_M"], r["settings"]["lr_aux"], r["settings"]["replay_md5"])
            for r in R]
    if len(set(keys)) != 1:
        sys.exit("combine: the inputs differ in loss, seed, rate pair or replay: %s" % keys)
    st = [r["settings"]["state"] for r in R]
    if len(set(st)) != len(st) or not all(r.get("complete") for r in R):
        sys.exit("combine: states repeat or an input is incomplete: %s" % st)
    res = {"contract": CONTRACT, "labels": LABEL, "inputs": {f: md5(f) for f in files}, "loss": keys[0][0], "seed": keys[0][1],
           "lr_M": keys[0][2], "lr_aux": keys[0][3], "states": st, "per_state": {}, "reasons": [],
           "smoke": any(r.get("smoke") for r in R)}
    a_all, b_all = True, True
    for r in R:
        s, k = r["s1"], r["settings"]["state"]
        sa, fr = s["share_a"], r["fractions"]["a"]
        pa5, pa3 = place(sa, 0.5), place(sa, 0.3)
        a_ok = (pa5 == ">= 0.5" and fr["readable_for_a"] and fr["ratio"] is not None and fr["ratio"] >= 0.5)
        b_ok = pa3 == "< 0.3"
        if s["dec_d"]["value"] <= 0:
            a_ok = b_ok = False
            res["reasons"].append("k=%d: dec(d) <= 0 on F: shares are not parts of a decrease -> (c)" % k)
        res["per_state"][str(k)] = {"share_a": sa, "share_mu": s["share_mu"], "interaction_over_dec_d": s["interaction_over_dec_d"],
                                    "share_a_vs_0.5": pa5, "share_a_vs_0.3": pa3, "fraction_a": fr,
                                    "fraction_a_readable": fr["readable_for_a"], "a_condition": a_ok, "b_condition": b_ok,
                                    "s1_labels": s["labels"]}
        if not a_ok:
            why = [] if pa5 == ">= 0.5" else ["aux share %s" % pa5]
            if not fr["readable_for_a"]:
                why.append("fraction of r_a not readable (%s)" % "; ".join(fr["unreadable_because"]))
            elif fr["ratio"] is None or fr["ratio"] < 0.5:
                why.append("fraction of r_a %s < 0.5" % fr["ratio"])
            res["reasons"].append("k=%d: (a) not met: %s" % (k, ", ".join(why) or "dec(d) <= 0"))
        if not b_ok:
            res["reasons"].append("k=%d: (b) not met: aux share %s" % (k, pa3))
        a_all, b_all = a_all and a_ok, b_all and b_ok
    res["outcome"] = "(a)" if a_all else ("(b)" if b_all else "(c)")
    res["outcome_text"] = {"(a)": "the non-matrix group carries Muon's decrease with a good direction: open a design task whose first "
                                  "step measures OH1 v4's step at the same split; no per-group rule is adopted from T-b alone (1 seed; F17)",
                           "(b)": "R8's dependence is not a one-step group effect at the tuned pair: no per-group design task; R8's "
                                  "end-loss part stays open; answered provisionally (1 seed, preliminary; a fact with caveats)",
                           "(c)": "recorded as a fact; no task"}[res["outcome"]]
    res["reading_of_both"] = "'at both states' is read as 'at every state given' (2, or 3 with the extra k = 300)"
    # stop condition: "If the two states' shares differ by more than 20%, one more state (k = 300) per loss"
    if len(R) == 2:
        diff = {}
        for nm in ("share_a", "share_mu"):
            v = [r["s1"][nm]["ratio"] for r in R]
            den = max(abs(v[0]), abs(v[1]))
            diff[nm] = {"values": v, "abs_diff": abs(v[0] - v[1]), "rel_diff": abs(v[0] - v[1]) / den if den > 0 else None}
        need = any(d_["rel_diff"] is None or d_["rel_diff"] > 0.2 for d_ in diff.values())
        res["extra_state"] = {"diff": diff, "rule": "relative difference |s1 - s2| / max(|s1|, |s2|) > 0.2 for share_a or share_mu",
                              "needed": need, "action": "run k = 300 (replay must contain it) and combine all three; nothing more"
                              if need else "none"}
        if need:
            res["outcome_status"] = "PROVISIONAL: the contract's extra state k = 300 is due before the outcome is read"
    if res["smoke"]:
        res["outcome_status"] = "SMOKE: not usable"
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("loss", "states", "outcome", "reasons") if k in res}, indent=1))
    print("OUTCOME %s %s%s" % (res["loss"], res["outcome"], (" [" + res["outcome_status"] + "]") if "outcome_status" in res else ""))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "combine":
    if len(sys.argv) not in (5, 6):
        sys.exit("usage: tb_split.py combine <results_k1.json> <results_k2.json> [<results_k3.json>] <out.json>")
    combine(sys.argv[2:-1], sys.argv[-1])
    sys.exit(0)

MODE = "replay" if (len(sys.argv) > 1 and sys.argv[1] == "replay") else "analysis"
sys.path.insert(0, HERE)
sys.path.insert(1, os.environ.get("YBENCH", HERE))      # staged copy: the bench modules (in the repo HERE is bench)
if "YSTATE" in os.environ:
    sys.exit("tb_split.py: YSTATE is set; run_muon would save states there (this script uses YTB_STATES / YTB_STATE)")
for _v in (("YOUT", "YDEV", "YTB_LRM", "YTB_LRAUX") if MODE == "replay" else ("YOUT", "YDEV", "YIN", "YRESMD5", "YTB_STATE")):
    if _v not in os.environ:
        sys.exit("tb_split.py %s: %s must be set" % (MODE, _v))
SMOKE_FLAG = os.environ.get("YTB_SMOKE", "") == "1"
import torch  # noqa: E402


# ================================================================================================================ replay
def replay():
    from torch.optim.optimizer import register_optimizer_step_pre_hook, register_optimizer_step_post_hook
    import yardstick_seq as ys
    import bso
    if os.environ["YDEV"] != ys.DEV:
        sys.exit("tb_split.py replay: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))
    T0 = time.time()
    OUT = os.environ["YOUT"]
    if os.path.exists(OUT):
        sys.exit("tb_split.py replay: %s exists (never overwritten)" % OUT)
    os.makedirs(os.path.join(OUT, "tensors"))
    LRM, LRAUX = float(os.environ["YTB_LRM"]), float(os.environ["YTB_LRAUX"])
    K = int(os.environ.get("YK", "600"))
    STATES = sorted(int(v) for v in os.environ.get("YTB_STATES", "150,500").replace(",", " ").split())
    assert all(1 <= k < K for k in STATES), "states must lie in [1, K-1]"
    arm = {"opt": "muon", "lr0": LRM, "lr_aux": LRAUX}
    label = " ".join("%s=%s" % (kk, vv) for kk, vv in arm.items())          # bso.main's label
    log = lambda s: print("[%7.1fs] %s" % (time.time() - T0, s), flush=True)  # noqa: E731
    init = ys.init(ys.SEED)
    mk, ak = bso.muon_split(init)                                          # what bso.muon_build hands to the class (bso.py:482-489)
    want = {k + 1: k for k in STATES}                                      # call k+1 takes theta_k -> theta_{k+1}
    calls, cap, names_ok = [0], {}, {}

    def named(opt):
        """(name, tensor) for both groups, in the order muon_build passes them (Muon group: mk, aux group: ak)"""
        gm = [g for g in opt.param_groups if g["use_muon"]]
        ga = [g for g in opt.param_groups if not g["use_muon"]]
        assert len(gm) == 1 and len(ga) == 1 and len(opt.param_groups) == 2, "not the two published groups"
        assert len(gm[0]["params"]) == len(mk) and len(ga[0]["params"]) == len(ak), "group sizes differ from muon_split"
        return list(zip(mk, gm[0]["params"])) + list(zip(ak, ga[0]["params"])), gm[0]["lr"], ga[0]["lr"]

    def pre(opt, args, kwargs):
        calls[0] += 1
        c = calls[0]
        if c == 1:                                                         # name every tensor: at call 1 the weights are ys.init(SEED)
            nt, _, _ = named(opt)
            names_ok["values_equal_init_by_name"] = all(torch.equal(t.detach(), init[n]) for n, t in nt)
            names_ok["muon_group"], names_ok["aux_group"] = list(mk), list(ak)
            names_ok["use_muon_flags"] = [bool(g["use_muon"]) for g in opt.param_groups]
        if c in want:
            nt, lm, la = named(opt)
            cap[c] = {"before": {n: t.detach().clone() for n, t in nt}, "lr_M_call": lm, "lr_aux_call": la}

    def post(opt, args, kwargs):
        c = calls[0]
        if c in want:
            nt, _, _ = named(opt)
            cap[c]["after"] = {n: t.detach().clone() for n, t in nt}

    tf32 = torch.backends.cuda.matmul.allow_tf32
    log("REPLAY published Muon loss=%s seed=%d K=%d lr_M=%g lr_aux=%g states %s device %s TF32 %s (torch default, as bso.py)"
        % (ys.LOSS, ys.SEED, K, LRM, LRAUX, STATES, ys.DEV, tf32))
    h1, h2 = register_optimizer_step_pre_hook(pre), register_optimizer_step_post_hook(post)
    try:
        pool = bso.make_pool(K)
        hl, _, mem = bso.run_muon(arm, K, pool, label)
    finally:
        h1.remove()
        h2.remove()
    extra = bso.MUON_EXTRA.pop(label)
    mu = sys.modules["muon"]
    res = {"mode": "replay", "contract": CONTRACT, "labels": LABEL, "smoke": SMOKE_FLAG, "flags": [], "complete": False,
           "report_flags": [],                                         # reported, not gated (contract gates steps 10 and 20 only)
           "settings": {"loss": ys.LOSS, "seed": ys.SEED, "K": K, "lr_M": LRM, "lr_aux": LRAUX, "arm": arm, "states": STATES,
                        "device": ys.DEV, "matmul_allow_tf32": tf32, "torch": torch.__version__},
           "md5": {"tb_split": md5(os.path.realpath(__file__)), "bso": md5(bso.__file__), "yardstick_seq": md5(ys.__file__),
                   "muon": md5(mu.__file__), "muon_pinned": bso.MUON_MD5},
           "calls": calls[0], "names": names_ok, "split_run_muon": extra["split"], "diverged": extra["diverged"],
           "settings_run_muon": extra["settings"], "hl": hl, "flops_replay": hl[-1][1] if hl else None}
    if res["md5"]["muon"] != bso.MUON_MD5:
        res["flags"].append("muon.py md5 differs from the pin")
    if not names_ok.get("values_equal_init_by_name"):
        res["flags"].append("GROUP NAMING FAILED: call-1 weights do not equal ys.init by name")
    if extra["split"] != {"muon": mk, "aux": ak}:
        res["flags"].append("run_muon's split differs from muon_split")
    # ---- captured states
    man, caps = {}, {}
    for c, k in sorted(want.items()):
        if c not in cap or "after" not in cap[c]:
            res["flags"].append("call %d (state %d) was not captured (run ended at call %d)" % (c, k, calls[0]))
            continue
        b, a = cap[c]["before"], cap[c]["after"]
        dec = 1 - (c - 1) / K                                              # bso.muon_set_lr
        fin = all(bool(torch.isfinite(v).all()) for v in list(b.values()) + list(a.values()))
        caps[str(k)] = {"call": c, "lr_M_call": cap[c]["lr_M_call"], "lr_aux_call": cap[c]["lr_aux_call"],
                        "lr_schedule_ok": cap[c]["lr_M_call"] == LRM * dec and cap[c]["lr_aux_call"] == LRAUX * dec,
                        "finite": fin, "step_norm": math.sqrt(sum(float(((a[n].double() - b[n].double()) ** 2).sum()) for n in a))}
        for j, t in ((k, b), (k + 1, a)):
            f = os.path.join(OUT, "tensors", "theta_%d.pt" % j)
            if os.path.exists(f):                                          # adjacent states share a file: must be identical
                old = torch.load(f)
                assert all(torch.equal(old[n], t[n].cpu()) for n in t), "theta_%d captured twice with different values" % j
                continue
            torch.save({n: v.cpu() for n, v in t.items()}, f)
            man["tensors/theta_%d.pt" % j] = md5(f)
        if not caps[str(k)]["lr_schedule_ok"]:
            res["flags"].append("state %d: the call's rates are not the linear-decay schedule" % k)
        if not fin:
            res["flags"].append("state %d: a captured weight is non-finite" % k)
    res["captured"], res["manifest"] = caps, man
    # ---- replay check against MF3 (contract: held-out at steps 10 and 20 to 1e-6)
    chk = {"steps_gated": list(REPLAY_STEPS), "tol_abs_nats": REPLAY_TOL}
    mf3 = os.environ.get("YTB_MF3", "")
    if mf3:
        if md5(mf3) != os.environ.get("YTB_MF3MD5", ""):
            sys.exit("ABORT: YTB_MF3 md5 %s is not YTB_MF3MD5" % md5(mf3))
        run = json.load(open(mf3))
        arms = [r for r in run["res"] if r["arm"].get("opt") == "muon" and math.isclose(r["arm"]["lr0"], LRM, rel_tol=1e-12)
                and math.isclose(r["arm"]["lr_aux"], LRAUX, rel_tol=1e-12) and r.get("loss") == ys.LOSS and r.get("seed") == ys.SEED
                and r.get("K") == K]
        chk.update({"mf3_json": mf3, "mf3_md5": md5(mf3), "arms_matching": len(arms)})
        if len(arms) != 1:
            sys.exit("ABORT: %d arms of %s match lr_M=%g lr_aux=%g loss=%s seed=%d K=%d (exactly one needed)"
                     % (len(arms), mf3, LRM, LRAUX, ys.LOSS, ys.SEED, K))
        ref = {int(k): h for k, _, h in arms[0]["hl"]}
        mine = {int(k): h for k, _, h in hl}
        per = {str(k): {"replay": mine.get(k), "mf3": ref.get(k), "abs_diff": (abs(mine[k] - ref[k]) if k in mine and k in ref else None)}
               for k in sorted(set(ref) | set(mine))}
        gated = [per.get(str(k), {}).get("abs_diff") for k in REPLAY_STEPS]
        chk["per_step"] = per
        chk["reproduces"] = all(v is not None and v <= REPLAY_TOL for v in gated)
        others = [v["abs_diff"] for k, v in per.items() if int(k) not in REPLAY_STEPS and v["abs_diff"] is not None]
        chk["other_steps_max_abs_diff"] = max(others) if others else None
        if others and max(others) > REPLAY_TOL:
            res["report_flags"].append("held-out differs from MF3 by > %g at a step other than 10/20 (max %.3g): reported, not gated"
                                % (REPLAY_TOL, max(others)))
        sv = {}                                                            # MF3's saved states at the analysed k (bso.muon_save)
        saved = {int(k): (f, h) for k, f, h in arms[0].get("states", [])}
        for k in STATES:
            if k in saved and str(k) in caps:
                f, h = os.path.join(arms[0]["state_dir"], saved[k][0]), saved[k][1]
                if not os.path.exists(f) or md5(f) != h:
                    sv[str(k)] = "saved state missing or md5 differs from MF3's json"
                    continue
                st = torch.load(f, map_location="cpu")["params"]
                b = cap[k + 1]["before"]
                sv[str(k)] = max(float((b[n].cpu() - st[n]).abs().max()) for n in b)
                if not sv[str(k)] <= REPLAY_TOL:
                    res["report_flags"].append("STATE DIFFERS FROM MF3's SAVED STATE at k=%d (max abs %.3g)" % (k, sv[str(k)]))
            else:
                sv[str(k)] = "not saved by MF3"
        chk["saved_state_max_abs_diff"] = sv
    else:
        chk["reproduces"] = None
        chk["note"] = "NO MF3 JSON GIVEN: replay not checked"
        if not SMOKE_FLAG:
            sys.exit("ABORT: YTB_MF3 (MF3's run json) is required outside smoke runs")
    res["replay_check"] = chk
    res["usable"] = bool(chk["reproduces"]) and not res["flags"] and not SMOKE_FLAG
    if SMOKE_FLAG:
        res["status"] = "SMOKE: not usable"
    res["seconds"], res["complete"] = time.time() - T0, True
    with open(os.path.join(OUT, "results.json.tmp"), "w") as fh:
        json.dump(res, fh, indent=1)
    os.replace(os.path.join(OUT, "results.json.tmp"), os.path.join(OUT, "results.json"))
    log("GROUPS muon %s | aux %s | call-1 values equal init by name: %s" % (mk, ak, names_ok.get("values_equal_init_by_name")))
    for k, c in caps.items():
        log("CAPTURED state %s (call %d): lr_M %.6g lr_aux %.6g schedule ok %s finite %s |d| %.6g"
            % (k, c["call"], c["lr_M_call"], c["lr_aux_call"], c["lr_schedule_ok"], c["finite"], c["step_norm"]))
    if mf3:
        log("REPLAY CHECK steps 10, 20: %s (%s); other steps max |diff| %s; saved states %s"
            % ("REPRODUCES" if chk["reproduces"] else "REPLAY DOES NOT REPRODUCE",
               ", ".join("k=%d %s" % (k, chk["per_step"].get(str(k))) for k in REPLAY_STEPS),
               chk["other_steps_max_abs_diff"], chk["saved_state_max_abs_diff"]))
    log("REPLAY DONE flops %.4g usable %s flags %s report_flags %s -> %s" % (res["flops_replay"] or 0, res["usable"], res["flags"] or "none",
                                                                          res["report_flags"] or "none", OUT))
    if not SMOKE_FLAG and (not chk["reproduces"] or res["flags"]):
        return 3
    return 0


if MODE == "replay":
    sys.exit(replay())

# ================================================================================================================ analysis
import a1s1b_red as A  # noqa: E402  (root test rho_of, into_S, losses, grad, CNT, dump, imported_md5s; checks YOUT YIN YRESMD5)
import rootR  # noqa: E402,F401  (via A.rho_of; imported so its md5 is listed)
ys, sg, DEV, F64, log = A.ys, A.sg, A.DEV, A.F64, A.log
if os.environ["YDEV"] != DEV:
    sys.exit("tb_split.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
A.TOL["root_test_error"] = ACC7                     # replaces a1s1b_red.py:50's "2-9%" string in what is written (as a1late.py:85)
E = A.E
STATE = int(os.environ["YTB_STATE"])
NA = int(E("YNA", str(A.N)))
CGIT = int(E("YCGIT", "250"))
SNAPS = tuple(int(v) for v in E("YSNAPS", "64,250").replace(",", " ").split())
NBOOT = int(E("YNBOOT", "200" if A.SMOKE else "2000"))
FT = sg.bso.F_TOK * ys.T                            # forward matrix-product flops per sequence (bso.F_TOK)
ATT = ys.NB * 4 * ys.T * ys.D / sg.bso.F_TOK        # attention share (oh1.py:57)
OPS = {"gprod_D": 0, "gprod_probe": 0, "line_points": 0, "F_evals": 0}
PROBE_ROWS = 64
RES = A.RES
RES.update({"mode": "analysis", "contract": CONTRACT, "labels": LABEL, "acc7": ACC7, "rho_label": RHO_LABEL, "ray_label": RAY_LABEL,
            "nonfinite_rule": NONFINITE, "smoke": A.SMOKE, "dirs": {}, "rays": {}, "s1": {}, "fractions": {}})


def series_flops_row(k):
    """series_flops (FLOP_RULING 2026-11-30; oh1.py:103-105) per sequence for one Taylor pass at order k (a1late.py:128)"""
    return (1 + 2 * k) * FT * (1 - ATT) + (k + 1) * (k + 2) / 2 * FT * ATT


def cost(n_d, n_a, n_f):
    """series_flops of this state's measurements at set sizes (n_d, n_a, n_f), from the operation counts"""
    rt = A.N_EVAL[0]
    return (rt * series_flops_row(A.K32) * n_d + 3 * FT * OPS["gprod_D"] * n_d + 3 * FT * OPS["gprod_probe"] * min(PROBE_ROWS, n_d)
            + FT * OPS["line_points"] * n_a + FT * OPS["F_evals"] * n_f + 3 * FT * n_d + FT * (n_d + n_a + n_f))


def mask(t, names):
    """P_x: the group's tensors kept, every other tensor zero (a coordinate projection on the weights)"""
    return {k: (v if k in names else torch.zeros_like(v)) for k, v in t.items()}


def dot(a, b):
    return sum(float((a[k] * b[k]).sum()) for k in a)


def Gfull(p, x, v):
    """stepgap.Gv (the full G_D product, stepgap.py:73), counted: on the set D itself, or on the operator check's probe rows"""
    OPS["gprod_D" if x is XD else "gprod_probe"] += 1
    return GV0(p, x, v)


class restricted:
    """(G_D)_xx u = P_x G_D P_x u: stepgap.cg calls the module-level stepgap.Gv (stepgap.py:105); for the solve only, that name is bound
    to the masked product (input and output masked), then restored.  stepgap.py itself is not edited."""
    def __init__(self, names):
        self.names = names

    def __enter__(self):
        names = self.names

        def Gxx(p, x, v):
            return mask(Gfull(p, x, mask(v, names)), names)
        assert sg.Gv is GV0, "stepgap.Gv is not the original"
        sg.Gv = Gxx
        return Gxx

    def __exit__(self, *a):
        sg.Gv = GV0


def seq_losses(p, x, y):
    """per-sequence loss (mean over the T positions of yardstick_seq.loss_fn's terms), float64 on the CPU, chunks of 128; the mean over
    sequences equals ys.loss_fn on the set (checked at theta)"""
    out = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            z, yc = ys.fwd(p, x[i:i + 128]), y[i:i + 128]
            if ys.LOSS == "mse":
                out.append((0.5 * ((z - yc) ** 2).sum(-1)).mean(-1).to(F64))
            else:
                out.append(torch.nn.functional.cross_entropy(z.reshape(-1, ys.O), yc.reshape(-1), reduction="none")
                           .reshape(-1, ys.T).mean(1).to(F64))
    OPS["F_evals"] += 1
    return torch.cat(out).cpu()


BOOTIDX = {}


def boot_idx(n):
    if n not in BOOTIDX:
        g = torch.Generator().manual_seed(SEED_BOOT + n)
        BOOTIDX[n] = torch.randint(0, n, (NBOOT, n), generator=g)
    return BOOTIDX[n]


def boot_ratio(num, den):
    """paired per-sequence bootstrap on F of mean(num) / mean(den) (same resampled rows for both)"""
    ix = boot_idx(num.numel())
    r = num[ix].mean(1) / den[ix].mean(1)
    val = float(num.mean() / den.mean())
    q = [float(r.quantile(0.05)), float(r.quantile(0.95))]
    return {"ratio": val, "boot_sd": float(r.std()), "boot_q05_q95": q,
            "half_width_rel": (q[1] - q[0]) / 2 / abs(val) if val != 0 else None,
            "precision_20pct_met": bool(val != 0 and (q[1] - q[0]) / 2 <= 0.2 * abs(val))}


def boot_mean(v):
    ix = boot_idx(v.numel())
    m = v[ix].mean(1)
    return {"value": float(v.mean()), "boot_sd": float(m.std()), "boot_q05_q95": [float(m.quantile(0.05)), float(m.quantile(0.95))]}


def line_dir(key, u, th, xD, xA, yA, xF, yF, LF):
    """a1s3_split.py corner() (L155-172) for one direction: root test on D, line on A over (0, 0.999 rho_hat_32], rho re-checked at
    s_A u and into_S, scored on F per sequence; plus the bind flag, the E8 label and (s = 1 directions) the 1 < 0.999 rho check"""
    rec = {"norm_u": A.norm(u), "labels": [LABEL, RHO_LABEL]}
    if rec["norm_u"] == 0:
        rec["skipped"] = "zero direction"
        RES["flags"].append("%s is the zero direction: not line-searched" % key)
        return rec, None
    r = A.rho_of(th, u, xD, "%s" % key)
    rec["rho_u"] = r
    if r["nonfinite"]:                                      # rho_fix: NaN root test = unclassified (E10 (i)), never inside
        rec["class"] = A.UNCLASSIFIED
    if not (math.isfinite(r["rho32"]) and r["rho32"] > 0):
        rec["skipped"] = "rho_hat_32 not finite or not positive (%r): line not run" % r["rho32"]
        RES["flags"].append("%s: %s" % (key, rec["skipped"]))
        return rec, None
    smax = 0.999 * r["rho32"]
    sA, LA, flag = sg.line(th, u, xA, yA, smax)           # 25 points, 1e-4 smax .. smax, log-spaced (stepgap.py:137)
    OPS["line_points"] += 25
    du = A.scale(u, sA)
    r2 = A.rho_of(th, du, xD, "%s at s_A" % key)
    du, r2, nres = A.into_S(th, du, xD, r2, key)
    if r2["nonfinite"]:                                     # rho_fix: unclassified at s_A u: in_S, edge, bind not set; not scored
        rec.update({"smax": smax, "s_A": sA, "L_A_at_s_A": LA, "grid_end": flag or None, "rescales": nres, "rho_at_s": r2,
                    "m": r2["m"], "in_S": None, "edge": None, "bind": None, "class": A.UNCLASSIFIED,
                    "s1_inside_estimate": bool(1.0 < smax),
                    "skipped": "rho_hat_32 non-finite at s_A u after %d rescales: %s; not scored" % (nres, A.UNCLASSIFIED)})
        RES["flags"].append("%s: %s" % (key, rec["skipped"]))
        log("LINE %-5s |u| %.4g rho32 %.4g -> s_A %.4g: %s" % (key, rec["norm_u"], r["rho32"], sA, rec["skipped"]))
        return rec, None
    lf = seq_losses(A.add(th, du), xF, yF)
    rec.update({"smax": smax, "s_A": sA, "L_A_at_s_A": LA, "grid_end": flag or None, "rescales": nres, "rho_at_s": r2,
                "m": r2["m"], "in_S": bool(r2["m"] < 1), "s_line": A.norm(du) / rec["norm_u"],
                "bind": bool(flag == "hi"), "edge": bool(flag == "hi" or r2["m"] >= A.TOL["interior_m"]),
                "s1_inside_estimate": bool(1.0 < smax), "dec_F": boot_mean(LF - lf)})
    rec["cap_set"] = bool(rec["bind"] or nres > 0)
    if rec["cap_set"]:
        rec["labels"].append(CAPSET)
    if not rec["in_S"]:
        RES["flags"].append("%s is not in {rho_hat_32 > 1} after %d rescales" % (key, nres))
    log("LINE %-5s |u| %.4g rho32 %.4g rho24 %.4g -> s_A %.4g (smax %.4g%s) s_line %.4g rescales %d m %.4g bind %s cap-set %s "
        "dec_F %.4e  s=1 inside 0.999 rho32: %s" % (key, rec["norm_u"], r["rho32"], r["rho24"], sA, smax, " " + flag if flag else "",
                                                   rec["s_line"], nres, r2["m"], rec["bind"], rec["cap_set"], rec["dec_F"]["value"],
                                                   rec["s1_inside_estimate"]))
    A.save_t("line_%s" % key, du)
    return rec, lf


def main():
    global XD
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    torch.backends.cuda.matmul.allow_tf32 = False                # a1s3_split.py:234 (analysis and draws TF32 off)
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    log("T-b analysis: state %d loss %s N=%d NA=%d NF=%d CG %d snaps %s boot %d smoke=%s device %s"
        % (STATE, ys.LOSS, A.N, NA, A.NF, CGIT, SNAPS, NBOOT, A.SMOKE, DEV))
    T0 = time.time()
    try:
        rj = os.path.join(A.YIN, "results.json")
        if A.md5(rj) != os.environ["YRESMD5"]:
            sys.exit("ABORT: %s md5 is not YRESMD5" % rj)
        rp = json.load(open(rj))
        st_ = rp["settings"]
        if rp.get("mode") != "replay" or not rp.get("complete"):
            sys.exit("ABORT: %s is not a complete tb_split.py replay" % rj)
        if (st_["loss"], st_["seed"]) != (ys.LOSS, ys.SEED):
            sys.exit("ABORT: replay is loss=%s seed=%s, this process loss=%s seed=%s" % (st_["loss"], st_["seed"], ys.LOSS, ys.SEED))
        if str(STATE) not in rp.get("captured", {}):
            sys.exit("ABORT: state %d was not captured by the replay (states %s)" % (STATE, list(rp.get("captured", {}))))
        if not rp.get("usable"):
            if not (A.SMOKE and SMOKE_FLAG):
                sys.exit("ABORT: the replay is not usable (reproduces %s, flags %s); only a smoke (YN <= 64, YTB_SMOKE=1) may read it"
                         % (rp["replay_check"].get("reproduces"), rp["flags"]))
            RES["flags"].append("SMOKE: replay not usable (reproduces %s): outputs are not usable" % rp["replay_check"].get("reproduces"))
        RES["settings"] = {"state": STATE, "loss": ys.LOSS, "seed": ys.SEED, "K": st_["K"], "lr_M": st_["lr_M"], "lr_aux": st_["lr_aux"],
                           "replay_dir": A.YIN, "replay_md5": os.environ["YRESMD5"], "replay_check": rp["replay_check"].get("reproduces"),
                           "YN": A.N, "YNA": NA, "YNF": A.NF, "YCGIT": CGIT, "YSNAPS": list(SNAPS), "YNBOOT": NBOOT,
                           "seeds": {"D": SEED_D, "F": SEED_F, "A": SEED_A, "boot": SEED_BOOT, "probe": SEED_PROBE},
                           "conv_tol": CONV_TOL, "tolerances": A.TOL, "torch": torch.__version__, "device": DEV,
                           "matmul_allow_tf32": torch.backends.cuda.matmul.allow_tf32, "replay_flops": rp.get("flops_replay")}
        RES["replay_report_flags"] = rp.get("report_flags", [])
        for f_ in RES["replay_report_flags"]:
            log("REPLAY REPORT (not gated): %s" % f_)
        man = rp["manifest"]
        th = A.load_checked("tensors/theta_%d.pt" % STATE, man)          # float32 as captured -> float64 (exact)
        th1 = A.load_checked("tensors/theta_%d.pt" % (STATE + 1), man)
        A.KEYS = list(th.keys())
        d = A.add(th1, th, -1.0)                                       # Muon's step d = theta_{k+1} - theta_k (muon_replay.py:202)
        # ---------------- group mask: the published split (bso.muon_split -> muon_build's two groups), checked against the replay
        mk, ak = sg.bso.muon_split(th)
        if [mk, ak] != [rp["names"]["muon_group"], rp["names"]["aux_group"]] or not rp["names"]["values_equal_init_by_name"]:
            sys.exit("ABORT: group mask differs from the replay's optimizer groups")
        if set(mk) & set(ak) or set(mk) | set(ak) != set(A.KEYS):
            sys.exit("ABORT: the groups do not partition the weights")
        G = {"mu": set(mk), "a": set(ak)}
        dx = {x: mask(d, G[x]) for x in G}
        recon = A.norm(A.add(A.add(dx["mu"], dx["a"]), d, -1.0)) / A.norm(d)
        RES["groups"] = {"mu": mk, "a": ak, "rule": "bso.muon_split: 2-D tensors not named emb/pos/head -> Muon; the rest -> aux Adam",
                         "numel": {x: sum(th[k].numel() for k in G[x]) for x in G},
                         "norm_d": {"d": A.norm(d), "mu": A.norm(dx["mu"]), "a": A.norm(dx["a"])},
                         "norm_d_per_tensor": {k: float(d[k].norm()) for k in A.KEYS},
                         "d_mu_plus_d_a_minus_d_rel": recon, "lr_of_call": {k: rp["captured"][str(STATE)][k]
                                                                            for k in ("lr_M_call", "lr_aux_call")}}
        log("GROUP NORMS |d| %.6g |d_mu| %.6g |d_a| %.6g ; |d_mu + d_a - d|/|d| = %.3g" % (A.norm(d), A.norm(dx["mu"]), A.norm(dx["a"]), recon))
        if not recon <= 1e-6:
            sys.exit("ABORT: d_mu + d_a differs from d by %.3g > 1e-6" % recon)
        # ---------------- sets (a1s3_split.py:246-250), TF32 off
        dr = {}
        for nm_, sd_, n_ in (("D", SEED_D, A.N), ("F", SEED_F, A.NF), ("A", SEED_A, NA)):
            dr[nm_] = ys.draw(n_, torch.Generator(device=DEV).manual_seed(sd_))
        (xD, yD), (xF, yF), (xA, yA) = dr["D"], dr["F"], dr["A"]
        XD = xD
        L0 = {k_: A.loss_on(th, *dr[k_]) for k_ in dr}
        LF = seq_losses(th, xF, yF)
        RES["theta"] = {"L": L0, "perseq_mean_minus_loss_on_F": float(LF.mean()) - L0["F"]}
        if abs(float(LF.mean()) - L0["F"]) > 1e-10 * max(1.0, abs(L0["F"])):
            RES["flags"].append("per-sequence F losses do not average to loss_on (%.3g)" % (float(LF.mean()) - L0["F"]))
        A.save_t("d", d)
        A.dump()
        # ---------------- (1) shares at Muon's own scale s = 1, on F
        lf1 = {nm: seq_losses(A.add(th, v), xF, yF) for nm, v in (("d", d), ("mu", dx["mu"]), ("a", dx["a"]))}
        dd, dmu, da = LF - lf1["d"], LF - lf1["mu"], LF - lf1["a"]
        inter = dd - dmu - da
        s1 = {"dec_d": boot_mean(dd), "dec_mu": boot_mean(dmu), "dec_a": boot_mean(da), "interaction": boot_mean(inter),
              "share_mu": boot_ratio(dmu, dd), "share_a": boot_ratio(da, dd), "interaction_over_dec_d": boot_ratio(inter, dd),
              "identity_check": float(dmu.mean() / dd.mean() + da.mean() / dd.mean() + inter.mean() / dd.mean()) - 1.0,
              "labels": [], "set": "F (%d sequences, seed %d)" % (A.NF, SEED_F), "scale": "Muon's own step, s = 1 (not line-searched)"}
        if s1["dec_d"]["value"] <= 0:
            s1["labels"].append("dec(d) <= 0 on F: shares are not parts of a decrease")
            RES["flags"].append("dec(d) <= 0 on F at s = 1")
        RES["s1"] = s1
        torch.save({"theta": LF, "d": lf1["d"], "mu": lf1["mu"], "a": lf1["a"]}, os.path.join(A.OUT, "tensors", "F_seq_losses_s1.pt"))
        log("S1 dec(d) %.6e dec(d_mu) %.6e dec(d_a) %.6e interaction %.6e | share_mu %.4f [%.4f, %.4f] share_a %.4f [%.4f, %.4f] "
            "interaction/dec(d) %.4f" % (s1["dec_d"]["value"], s1["dec_mu"]["value"], s1["dec_a"]["value"], s1["interaction"]["value"],
                                         s1["share_mu"]["ratio"], *s1["share_mu"]["boot_q05_q95"], s1["share_a"]["ratio"],
                                         *s1["share_a"]["boot_q05_q95"], s1["interaction_over_dec_d"]["ratio"]))
        A.dump()
        # ---------------- (2) restricted rays
        gD = A.grad_on(th, xD, yD)
        A.save_t("g_D", gD)
        gp = {k: torch.randn(v.shape, generator=torch.Generator().manual_seed(SEED_PROBE + i), dtype=F64).to(DEV)
              for i, (k, v) in enumerate(th.items())}                    # probe with every tensor non-zero
        xP = xD[:PROBE_ROWS]
        rays = {}
        for x in ("mu", "a"):
            gx = mask(gD, G[x])
            with restricted(G[x]) as Gxx:                               # operator-mask check (R-H1b precondition)
                o1, o2 = Gxx(th, xP, gp), Gxx(th, xP, mask(gp, G[x]))
                w = mask({k: v.flip(0) for k, v in gp.items()}, G[x])
                sym = (dot(w, Gxx(th, xP, mask(gp, G[x]))), dot(mask(gp, G[x]), Gxx(th, xP, w)))
            full = mask(Gfull(th, xP, gp), G[x])
            opchk = {"output_outside_group_norm": math.sqrt(sum(float(o1[k].pow(2).sum()) for k in A.KEYS if k not in G[x])),
                     "input_masked_bitwise": all(torch.equal(o1[k], o2[k]) for k in A.KEYS),
                     "P_G_v_vs_P_G_P_v_rel": A.norm(A.add(full, o1, -1.0)) / max(A.norm(full), 1e-300),
                     "symmetry_rel": abs(sym[0] - sym[1]) / max(abs(sym[0]), 1e-300), "rows": xP.shape[0]}
            t = time.time()
            with restricted(G[x]):
                snaps = sg.cg(th, xD, gx, iters=CGIT, snaps=SNAPS)          # stepgap.py:94, the same call as a1s3_split.py:257
            last = max(snaps)
            ray = {"label": RAY_LABEL, "operator_check": opchk, "iterations": last, "seconds": time.time() - t,
                   "norm_g_Dx": A.norm(gx), "snapshots": {}}
            for it_, (u, rr) in sorted(snaps.items()):
                Gu = Gfull(th, xD, u)
                o1d = -(dot(gD, u) + 0.5 * dot(u, Gu))                      # order-1 decrease with the full g_D, G_D (= restricted: u = P_x u)
                true_res = A.norm(A.add(mask(Gu, G[x]), gx)) / A.norm(gx)
                ray["snapshots"][str(it_)] = {"residual_cg": rr, "residual_true": true_res, "order1_decrease": o1d,
                                              "norm": A.norm(u), "outside_group_norm": math.sqrt(sum(float(u[k].pow(2).sum())
                                                                                                    for k in A.KEYS if k not in G[x]))}
            ks = sorted(snaps)
            o_lo, o_hi = ray["snapshots"][str(ks[0])]["order1_decrease"], ray["snapshots"][str(ks[-1])]["order1_decrease"]
            ray["order1_change_first_to_last"] = abs(o_hi - o_lo) / abs(o_hi) if o_hi != 0 else None
            ray["snapshots_compared"] = [ks[0], ks[-1]]
            ray["converged"] = bool(len(ks) > 1 and ray["order1_change_first_to_last"] is not None
                                    and ray["order1_change_first_to_last"] <= CONV_TOL)
            ray["residual_reported"] = ray["snapshots"][str(last)]["residual_cg"]
            if not ray["converged"]:
                ray["unconverged_label"] = UNCONV % ray["residual_reported"]
            if last < CGIT:
                ray["early_stop"] = "CG stopped at iteration %d < YCGIT %d (q^T G q <= 0)" % (last, CGIT)
                RES["flags"].append("CG r_%s stopped early at iteration %d" % (x, last))
            if tuple(ks) != tuple(s_ for s_ in SNAPS if s_ <= last) + (() if last in SNAPS else (last,)):
                RES["flags"].append("CG r_%s snapshots %s differ from YSNAPS %s" % (x, ks, SNAPS))
            RES["rays"][x] = ray
            rays[x] = snaps[last][0]                                   # r_x = the last CG iterate (a1s3_split.py:259-260)
            A.save_t("r_%s" % x, rays[x])
            log("RAY r_%s: operator check out-of-group %.3g, input masked %s, |PGv - PGPv|/|PGv| %.3g, sym %.2g | %s [%.0fs]%s"
                % (x, opchk["output_outside_group_norm"], opchk["input_masked_bitwise"], opchk["P_G_v_vs_P_G_P_v_rel"], opchk["symmetry_rel"],
                   " ".join("it%s: res %.3g (true %.3g) dec1 %.4e" % (i_, s_["residual_cg"], s_["residual_true"], s_["order1_decrease"])
                            for i_, s_ in ray["snapshots"].items()), ray["seconds"],
                   "" if ray["converged"] else "  UNCONVERGED (change %.3g)" % (ray["order1_change_first_to_last"] or float("nan"))))
            A.dump()
        # ---------------- (3) direction quality, scale removed: line optimum on A inside {rho_hat_32 > 1}, scored on F
        U = {"d": d, "d_mu": dx["mu"], "d_a": dx["a"], "r_mu": rays["mu"], "r_a": rays["a"]}
        lfl = {}
        for key, u in U.items():
            RES["dirs"][key], lfl[key] = line_dir(key, u, th, xD, xA, yA, xF, yF, LF)
            RES["dirs"][key]["reading"] = SCALE_REMOVED
            A.dump()
        for key, x in (("d", None), ("d_mu", "mu"), ("d_a", "a")):              # per s = 1 direction: 1 < 0.999 rho_hat_32 ?
            rec = RES["dirs"][key]
            ins = rec.get("s1_inside_estimate")
            if ins is False:
                s1["labels"].append("%s: %s" % (key, LEFT))
            elif ins is None and rec.get("class") == A.UNCLASSIFIED:      # rho_fix: rho_hat_32(u) non-finite at s = 1
                s1["labels"].append("%s: %s (E10 class (i))" % (key, A.UNCLASSIFIED))
        RES["s1"]["inside_estimate"] = {k: RES["dirs"][k].get("s1_inside_estimate") for k in ("d", "d_mu", "d_a")}
        for x in ("mu", "a"):
            dk, rk = RES["dirs"]["d_" + x], RES["dirs"]["r_" + x]
            fr = {"reading": SCALE_REMOVED, "of": "dec_F(d_%s at its s_line) / dec_F(r_%s at its s_line)" % (x, x), "labels": [],
                  "s_line_d": dk.get("s_line"), "s_line_r": rk.get("s_line"), "d_cap_set": dk.get("cap_set"), "r_cap_set": rk.get("cap_set"),
                  "ray_converged": RES["rays"][x]["converged"], "ratio": None}
            if lfl["d_" + x] is not None and lfl["r_" + x] is not None:
                fr.update(boot_ratio(LF - lfl["d_" + x], LF - lfl["r_" + x]))
            if not RES["rays"][x]["converged"]:
                fr["labels"].append(RES["rays"][x]["unconverged_label"])
            if dk.get("cap_set") or rk.get("cap_set"):
                fr["labels"].append(CAPSET + " (%s)" % ", ".join(n for n, c in (("d_" + x, dk.get("cap_set")), ("r_" + x, rk.get("cap_set"))) if c))
            why = []
            if not RES["rays"][x]["converged"]:
                why.append("r_%s unconverged" % x)
            if dk.get("cap_set") is not False:
                why.append("d_%s line optimum cap-set" % x if dk.get("cap_set") else "d_%s not line-searched" % x)
            if fr["ratio"] is None:
                why.append("no ratio")
            fr["readable_for_a"], fr["unreadable_because"] = not why, why
            RES["fractions"][x] = fr
            log("FRACTION %s: %s  %s  readable for (a): %s %s" % (x, ("%.4f [%.4f, %.4f]" % (fr["ratio"], *fr["boot_q05_q95"]))
                                                                   if fr["ratio"] is not None else "none", fr["labels"], fr["readable_for_a"], why))
        lsave = {k: v for k, v in lfl.items() if v is not None}
        torch.save(lsave, os.path.join(A.OUT, "tensors", "F_seq_losses_line.pt"))
        # ---------------- non-finite values (contract; ESTIMATORS E10 item 5)
        RES["nonfinite_paths"] = check_finite({k: RES[k] for k in ("theta", "s1", "rays", "dirs", "fractions", "groups")})
        if RES["nonfinite_paths"]:
            RES["flags"].append("NON-FINITE: " + NONFINITE)
            RES["nonfinite_class"] = "(i) left R or unclassified"
        # ---------------- cost (series_flops, FLOP_RULING) for this state, and at the contract's sizes
        RES["cost"] = {"series_flops_this_run": cost(A.N, NA, A.NF), "series_flops_at_1024_1024_2048": cost(1024, 1024, 2048),
                       "ops": dict(OPS, root_tests=A.N_EVAL[0]), "seconds": time.time() - T0,
                       "contract_estimate_per_state": 1.61e13, "replay_flops_per_loss": rp.get("flops_replay"),
                       "convention": "matrix products only; root test series_flops(32) per row on D; G product 3F per row; line point F "
                                     "per row of A; F scoring F per row; g_D 3F per row; L0 on D, A, F"}
        RES["complete"] = True
        log("SUMMARY state %d %s: share_mu %.4f share_a %.4f interaction/dec %.4f | s=1 inside estimate %s | fractions mu %s a %s | "
            "rays converged mu %s a %s | cost %.3g flops (at full sizes %.3g) | flags %s"
            % (STATE, ys.LOSS, s1["share_mu"]["ratio"], s1["share_a"]["ratio"], s1["interaction_over_dec_d"]["ratio"],
               RES["s1"]["inside_estimate"], RES["fractions"]["mu"]["ratio"], RES["fractions"]["a"]["ratio"],
               RES["rays"]["mu"]["converged"], RES["rays"]["a"]["converged"], RES["cost"]["series_flops_this_run"],
               RES["cost"]["series_flops_at_1024_1024_2048"], RES["flags"] or "none"))
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        RES["flops_total_a1s1b_counter_upper_bound_not_used"] = A.flops()
        A.dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - A.T0, RES["complete"], RES["flags"] or "none"))
    if "IMPORTS CHANGED during the run" in RES["flags"]:
        return 7
    return 8 if RES.get("nonfinite_paths") else 0


GV0 = sg.Gv
XD = None

if __name__ == "__main__":
    sys.exit(main())
