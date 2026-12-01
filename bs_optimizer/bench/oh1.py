#!/usr/bin/env python
"""oh1.py -- OH1 revived (2026-11-29): the derived design of ../theory/DESIGN.md built ON PUBLISHED SOAP, with the owner's four fixes.

The optimizer class OH1 subclasses the published SOAP class ($SCRATCH/swin_long24/.../soap.py, md5 d90c23e2..., not modified) and
reuses its projection, preconditioner (GG) accumulation, eigenbasis refresh (eigh at the start, one power-iteration + QR every
precondition_frequency steps), its skipped first step and its bias correction.  With every add-on off (the ARM0 defaults below)
it takes exactly the published step (checked: identical held-out curve to bso.run_soap, see the contract).
Settings as the project's baseline: betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay of lr.

Add-ons (DESIGN.md), each a switch:
  basis  'true' SOAP's GG from the true-label gradient | 'samp' GG from the sampled-output gradient (unbiased for G, O1)
  prec   'sqrtv' SOAP's exp_avg/(sqrt(exp_avg_sq)+eps) | 'gn' pseudo-inverse of lambda, lambda = diag of G in SOAP's basis from
         sampled outputs (two halves: reading and its noise), averaged by lamavg ('pi1' gain rule | 'ema' weight vema)
  gain   'const' SOAP's beta1 EMA | 'pool' chi per tensor (M3) | 'pi1' chi per direction, pi1 averages | 'ema' weight vema
  trans  'none' | 'gnd' lambda * (d_prev in the basis) (M2 order 1, Gauss-Newton, diagonal) | 'exact' batch gradient at the old
         weights on the new batch
  eta    'sched' lr0 * linear decay | 'jvp' c * eta*, eta* = -m.u/u^T G u (O4), CAPPED at rcap * R | 'line' order-k line step (O5)
         on [0, rcap * R)
  R      plain real root test (rootR.py) on the output series along u, order kR (24), on the first rsub sequences of the batch
FIX 2 (transport, gain='const'): SOAP's exp_avg is the UNCORRECTED average, mhat = exp_avg / (1 - b1^t).  The transport T is in
  gradient units and belongs to the corrected prior mean, mhat_{t-1} + T; so exp_avg_{t-1} += (1 - b1^(t-1)) T.  bso.py added T
  itself (factor 1), i.e. 1/(1-b1^(t-1)) times too much (10x at t=2).  bugT=1 restores the old behaviour (debug only).
FIX 3 (line step): along u the loss is A(z(eta)) - s.z(eta) (A target-free: lse or |z|^2/2), affine in the targets (BS Theorem 9),
  so the batch enters the order-j term only through a_j = r0.z_j / N (r0 = dLoss/dz at eta=0).  DESIGN O5: a_j = Ebar.P_j/n.
  a_1 = m.u (filtered gradient).  a_j, j >= 2: the M3 reading of a_j: reading a^_j (batch), noise sig_j^2 from the two halves
  (M3a, n infinite), prior mean 0 [truncation: no transported prior for these terms], E nu^2 from the one reading:
  chi_j = clip(1 - sig_j^2 / a^_j^2, 0, 1), a_j = chi_j a^_j.  aj='batch' restores the old objective (a_j = a^_j).
FIX 4 (cap): jvp arms take min(c eta*, rcap R).  The line step uses the same R (the linearised source rate is no longer used).
Control settings (kept from the old code, not derived): b1, b2, eps (SOAP); vema; c; rcap 0.999; line grid (61 log points on
(1e-6, 1) x top, 25 golden steps); pinv tolerance max(dims) eps_float lambda_max; k=4; rsub.
Flops: run_soap's convention (bso.py) for SOAP's own work, plus bso.py's counts for every extra pass, rotation and series.
Usage: oh1.py K   env as bso.py (YLOSS YSEED YARMS YOUT); arms with "opt":"soap" run bso.run_soap unchanged.  YCHK=n: every n
steps on design arms, measure the held-out change of the chosen step against the old and the fixed line objectives (debug).
"""
import hashlib
import json
import math
import os
import sys
import time

import torch
from torch.func import grad, jvp, vmap

import yardstick_seq as ys
if os.environ.get("YDEV") != ys.DEV:   # device pinning (code audit OH1v4, Device): YDEV (cpu|cuda) is required and must be the device
    sys.exit("oh1.py: YDEV=%r but yardstick_seq picked %r; set YDEV (CPU smokes: env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter ...)"
             % (os.environ.get("YDEV"), ys.DEV))   # yardstick_seq picked, checked before any tensor of this script is made
import series
import rootR
import bso

sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
from soap import SOAP  # noqa: E402

T0 = time.time()
E, DEV, LOSS = ys.E, ys.DEV, ys.LOSS
T, D, NB, B, O, EVAL = ys.T, ys.D, ys.NB, ys.B, ys.O, ys.EVAL
F_FWD, rot_flops = bso.F_FWD, bso.rot_flops
Bh = B // 2
ATT = NB * 4 * T * D / bso.F_TOK          # attention share of a forward pass (as bso.py)
ARM0 = dict(opt="oh1", basis="true", prec="sqrtv", gain="const", lamavg="pi1", trans="none", eta="sched", lr0=0.025, c=1.0,
            b1=0.9, b2=0.95, eps=1e-8, vema=0.95, pf=10, k=4, kR=24, rsub=B, rcap=0.999, decay=0, aj="filt", bugT=0,
            rint=1, xfit=0, a1="filt", gne=1, ngrid=61, beyond="cap", lean=0, jsub=B, ashr=0,
            edge="R", etol=0.25, nback=4, xsep=0,
            ktr=1, gdeg=1, kedge=1,
            kR2=0, cap2=0, plog=0, pchk=0, npool=256, late=0, tre=50, geps=0.05, nkap=8, rise=50, xchi=10,
            capset="batch", p1k=0, n1k=1024,
            sched="", shadowc=0, save="", kstop=0)
# v2 options (defaults = v1 behaviour):
#   rint n   root test every n steps; in between the cap is carried as an output-space radius, eta <= R_last |z_1(u_last)| / |z_1(u)|
#            [truncation: radius moved to a new direction]
#   xfit 1   scale (line objective or jvp's a_1 and u^T G u) read on the NEXT pool batch, independent of u; its raw residual is
#            used (unbiased for those points; no filter).  The last step uses one extra batch from its own generator.
#   a1 'shrink'  control: a_1 = m.u + sum_k chi_k^2 sig_k^2 / lambda_k (removes this reading's noise from m.u; gn prec only)
#   gne n    sampled-output gradients (lambda reading; 'samp' GG) every n steps; on other steps lambda is kept and GG is decayed
#            by its own weight with no reading
#   ngrid    log-grid points of the line search (61 = v1)
#   beyond 'real'  jvp arms: when c eta* > R, take the best REAL batch loss among 5 points from R to c eta* (no cap; 5 forwards)
#   decay 1  linear decay multiplies the line step too (v1: jvp only)
# v3 options (defaults = v2 behaviour; plan held/oh1/2026-11-29_worker_OH1-v3-plan.md):
#   lean 1   exact cost cuts, the step is unchanged up to rounding: (E1) with xfit, m.u is never used, so the filtered mean is not
#            rotated back (mf); (E2) gn prec: the transport reads P(d_prev) from the stored basis-space step when SOAP's basis has
#            not been refreshed since (P(project_back(X)) = X, Q orthogonal); one rotation only on refresh steps
#   jsub n   jvp (a_1 and u^T G u, xfit) on the first n sequences of the fresh batch [truncation: n of B sequences]
#   ashr 1   jvp + xfit: a_1 shrunk by the M3a rule already used for a_j, j >= 2 (FIX 3; BS Theorem 12 per scalar, prior mean 0,
#            noise from the two halves of the jvp batch): a_1 = chi a^_1, chi = clip(1 - sig^2 / a^_1^2, 0, 1).  u^T G u is
#            target-free (Theorem 9: the targets enter only through a_j) and is not shrunk
#            ashr 2   the same, with the noise of a^_1 from the spread of the nj per-sequence contributions (nj-1 degrees of
#            freedom; v3 worker 2: the two-halves reading has 1 degree of freedom)
# v3 worker 2 (plan v3/PLAN.md; stage-2 finding: the order-1 model is accurate inside R, the edge of R is the binding limit):
#   edge 'R'      v2 behaviour: root test (kR, rsub, rint) and the cap min(c eta*, rcap R)
#        'none'   no root test and no cap (control: what edge handling buys)
#        'ratio'  no root test.  The edge is detected where the order-1 model fails: after eta is chosen, one forward on the
#                 jvp sequences gives the real loss L(eta); the order-1 model is Lmod(eta) = loss(z0 + eta z1) (exact loss of the
#                 linearised outputs, the stage-2 object).  If |L(eta) - Lmod(eta)| > etol |Lmod(eta) - L(0)|, eta is halved and
#                 checked again, at most nback times (then eta = 0).  [truncation: edge located to a factor 2 by the model error
#                 at one point on one batch subset; etol, nback are control settings]
#   xsep 1   (rev 4, theory admin 3) the scale (jvp a_1, u^T G u, edge check) is read on min(jsub, B) SEPARATE sequences drawn each
#            step from their own generator, never used for training, so theta_{t+1} does not depend on B_{t+1} (DESIGN §2's
#            setting for M3; with xfit's next-batch read, M3 "does not hold as derived", DESIGN §4).  Flops unchanged (the jvp is
#            counted as before); data: + min(jsub, B) sequences per step
#   ktr, gdeg, kedge  (rev 6, code audit F5; USER_RULES B2, R-H3) the orders of three truncations, as parameters: gnd transport order
#            (DESIGN M2, T^(k)), gain degree m (DESIGN M3, affine = 1), order of the edge=ratio model (the linearised outputs).  Only 1 is
#            implemented; any other value raises, so every result records its orders and no other order is run silently
#   fix: the carried cap (rint > 1) divides by |z_1(u)| scaled to the full batch, sqrt(B/nj) (was unscaled: with jsub < B the
#        carried R was overstated by sqrt(B/jsub); no effect when jsub = B, i.e. v2)
# v4 options (contract active/inbox/2026-11-30_OH1-v4-rev3.1.md, md5 8a2fa97a...; ERRATA 2026-11-30_OH1-v4-ERRATA.md).  Every new key
# defaults to OFF, so v1/v2/v3 arms take exactly the old path (checked: identical outputs, TRACE.md "unchanged paths").
#   gain 'ppool'  MEMORY_GAIN §7's predictable, time-averaged per-tensor pool (OH1.ppool_gain before the readings, OH1.ppool_record
#            after): nu = reading - transported prior ("nu = gp - prior"); sig2 = c_B x the per-sequence sample variance over the nj
#            xsep sequences (E1; c_B = 1/B, f = nj - 1 = 31); boxcar window over steps t-T..t-1 (the current reading EXCLUDED; the
#            window is updated after g_t is used); g_t = clip(1 - mean sig / [mean nu (1 + b)], 0, 1); b = Theorem 3's b_T from the
#            window's plug-in moments; T re-set every 'tre' steps to T* = (2 (1 - g)^2 v_pool / gdot^2)^(1/3) [plug-in], clipped to
#            the steps available.  Shadows (logged, never used): pi1 (two halves, as gain='pi1'), the per-direction
#            chi^ = clip(1 - sig2_q / nu_q^2), kappa_u along 'nkap' fixed basis directions.  [truncation: m = 1 (affine gain); one
#            common gain per tensor; first order in T^-1/2 and in the drift; plug-in v_pool, gdot; the window spans refreshes]
#   kR2 n    a second root-test order read from the SAME series as kR (kR = 32, kR2 = 24): rho^_24 and rho^_32 every step
#   cap2 1   the cap is two-sided: eta = sign(eta*) min(|eta*|, rcap rho^_kR) (membership is |eta| < rho(u) whatever the sign).
#            rcap = 0.999 is the owner's labelled numerical guard on the ESTIMATE (charter appendix); the estimate is never R
#   plog 1   per-step log (res[i]["steps"]; schema in res[i]["schema"]): eta*, eta, both rho^, bind flags, class (E10 item 5),
#            per-tensor gain fields; a non-finite value stops the run and names the first non-finite tensor
#   pchk n   every n steps: the same root test (both orders) and eta* on a fixed 'npool'-sequence held-out pool (own generator,
#            never trained on); with late 1 also the late-phase line readout: the line optimum along u on 25 points in [-top, top],
#            top = rcap x the root test on that pool plus the xsep set, at both orders, scored on F1c's held-out set
#   xchi n   ppool: the per-direction chi^ shadow (full rotation of the nj per-sequence deviations; sig2_bas, dq2) every n steps
#            (10; theory admin's non-blocking item: about 7.7F/step if every step); kappa_u's nkap directions every step
#   rise n   reporting window for held-out rises with every step inside the estimates (50; a disclosed reporting setting)
# v4 MSE leg (contract active/inbox/2026-11-30_OH1v4-MSE-rev2.md, md5 fa272f21...; replaces only the MSE leg of OH1_v4.md).  Default
# capset='batch' is the installed v4 path, unchanged (TRACE "unchanged paths").
#   capset 'pool'  the cap's point set is the fixed npool-sequence held-out pool TOGETHER WITH the step's xsep sequences (F21's
#            reference): every step, one order-kR series on the pool (chunks of B; per-order squared 2-norms add over chunks, as
#            pool_check) plus the xsep series already computed; rho^_kR2 and rho^_kR from the union's norms (one series); the cap is
#            eta = sign(eta*) min(|eta*|, rcap rho^_kR(union)), "cap-set (at 0.999 rho^_32)".  The pool is a stand-in for the data's
#            inputs (BEST_STEP L40, §2); only its inputs enter (outputs along u), never its targets (L145: R is target-free).
#            Logged, never used: the batch-only rho^ of the same xsep series (OH1 v4's cap: the 2-norm root test over the xsep rows)
#            and the minimum over the per-row (per-sequence) root tests of those rows.  Refused unless v4, mse, pchk > 0, p1k > 0.
#   p1k n    capset=pool: every n steps (50) the same root test on a separate n1k-sequence (1024) held-out pool plus the xsep set;
#            the 256-pool cap overstating it by > 2x (factor 2, owner cd6af47) at either order is flagged "pool size not sufficient"
#   pools    capset=pool: both pools are drawn once per seed (own generators 6060 + seed (as pchk) and 16060 + seed) and checked by
#            sequence-content hash (md5 of each input-token row) against the seed's training stream (bso.make_pool(K), the K x B
#            rows trained on) and F1c's held-out scoring set (ys.XH); overlapping or within-pool duplicate rows are redrawn from the
#            same generator (deterministic); overlap counts, redraws and the md5 of the hash list are printed (POOLS lines) and
#            logged; any overlap left after REDRAW_MAX rounds stops the run
# MSEgap (contract active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md, md5 090e6bf1...).  Every new key defaults
# to OFF, so every earlier arm takes exactly the old path (checked: identical result JSON, TRACE.md "unchanged paths").
#   gain 'sched'  arm A: ppool's own Kalman-path update (prior = exp_avg + T, nu = reading - prior, exp_avg = prior + chi nu) with chi
#            read from a fixed schedule instead of OH1.ppool_gain: chi = 1 at the first reading (t = 1, ppool's disclosed init), else
#            the file's value for this tensor and the 50-step block of the step k.  chi = 0 is defined (exp_avg = the transported
#            prior; no division, no floor).  No ppool_gain / ppool_record call, so no per-sequence gradients are needed.
#   sched    gain=sched: path of the schedule (bench/mse_gap_sched_s{seed}.json, written by bench/mse_gap_sched.py); "{seed}" is
#            replaced by YSEED.  Checked: seed, tensor names, every value finite in [0, 1], blocks x block_len >= K; md5 logged
#   shadowc 1  arm B: a read-only shadow of the const memory (g = 1 - b1 = 0.1): the const path's update (L450-455 of e45a02ca)
#            on the same readings gp and the same transport T, in its own state ea_c (+1P, diagnostic), rotated with exp_avg at
#            every basis update (SOAP's project_back / project).  Never used for the step; its cost is not added to 'flops' (logged
#            apart in info.shadow) so the replay's whole record stays arm 1's
#   save     arm B: comma-separated steps k (needs shadowc, prec gn, env YSAVEDIR = a new folder; ppool: k % xchi == 0 so that
#            step's per-direction sig2 exists).  At each, before the step is applied: torch.save YSAVEDIR/state_k<k>.pt with theta_k,
#            arm 1's u (taken) and the shadow's u_c = -G~+ mhat_c (same lambda, same basis, same projection), the xsep sequences,
#            eta*, eta, the cap's rho^, and per tensor nu, sig2_q, lambda^ in SOAP's basis; once, YSAVEDIR/pools.pt (the 256 and
#            1024 pools and their hash-list md5s).  Read by bench/mse_gap_onestep.py
#   kstop n  stop after step n (B: 500 of K = 600, so the batch stream and the pools are those of the K = 600 run)


def series_flops(k, frac=1.0):
    """bso.py's count for one Taylor-mode pass at order k on a fraction frac of the batch"""
    return ((1 + 2 * k) * F_FWD * (1 - ATT) + (k + 1) * (k + 2) / 2 * F_FWD * ATT) * frac


# ---- v4 helpers (plain python on the per-step sums; nan-safe) ----
# Per-tensor gain fields of gain='ppool' (per step; schema in the output).  Window fields (Snu_bar ... b_alt) are computed from steps
# t-T..t-1 BEFORE step t's readings; reading fields (nu2 ... pi1_chi) are step t's own, entered into the window AFTER g_t is used.
GF_PP = ["n", "T", "Tstar", "nreset", "Snu_bar", "Ssig_bar", "b", "b_alt", "gw", "g", "vpool", "gdot", "lag", "lagbias", "w", "sd",
         "clipb", "Tlo", "Thi", "epsmet", "kap_bar", "vhat", "Neff", "vpool_unc", "xm4", "Neff_unc",
         "nu2", "sig2", "sig2_bas", "nu4", "ghat", "kap_u", "chi_q05", "chi_q50", "chi_q95", "chi_f0", "chi_f1",
         "pi1_kap_s", "pi1_kap_n", "pi1_chi"]
GF_POOL = ["nu2", "sig2h", "ghat", "g"]
GF_CONST = ["g"]
GF_SCHED = ["g", "nu2"]   # MSEgap arm A: the scheduled gain used and step t's sum nu^2 (the innovation's energy; weight of g_ew)
SCHED_BL = 50             # MSEgap arm A: block length of the schedule (contract: 50-step blocks)
STEP_F = ["k", "eta_star", "eta", "top", "rho24", "rho32", "bind24", "bind32", "capped", "left24", "left32", "cls", "Lb", "g_ew",
          "flops"]
POOL_F = ["eta_star_p", "rho24_p", "rho32_p", "bind24_p", "bind32_p", "left24_p", "left32_p", "rho24_u", "rho32_u"]
LATE_F = ["h0", "dh_taken", "eta_opt24", "eta_opt32", "edge24", "edge32", "dh_opt24", "dh_opt32", "ratio24", "ratio32"]
# capset=pool: per step (rho24/rho32 in STEP_F are then the pool+xsep union, the cap's estimates); _b the batch-only (xsep) root test
# of the same series (OH1 v4's cap), _bmin the minimum of the per-row root tests, _po the pool alone; r_bp = batch / pool ratio
CAP_F = ["rho24_b", "rho32_b", "rho24_bmin", "rho32_bmin", "rho24_po", "rho32_po", "r_bp24", "r_bp32", "eta_b", "bind24_b",
         "bind32_b", "left24_b", "left32_b", "xsep_in_pools"]
# every p1k steps: the n1k pool plus the xsep set (union), the n1k pool alone, the 256-union / 1024-union ratios, the flag
K1_F = ["rho24_1k", "rho32_1k", "rho24_1kp", "rho32_1kp", "r_2561k24", "r_2561k32", "psize_bad", "left24_1k", "left32_1k"]
REDRAW_MAX = 20


def _rat(x, y):
    """x / y for two estimates; 1 when equal (both inf included), nan when undefined"""
    if x == y:
        return 1.0
    if not (x == x and y == y) or y <= 0:
        return float("nan")
    return x / y          # inf / finite = inf (overstates), finite / inf = 0


def seq_hashes(x):
    """sequence-content hash: md5 of each row of input tokens (int64 bytes).  Inputs only: R and the cap are target-free (L40),
    and for MSE the targets carry fresh noise, so a hash of (x, y) would hide a shared input sequence"""
    xn = x.detach().to("cpu", torch.int64).numpy()
    return [hashlib.md5(r.tobytes()).hexdigest() for r in xn]


def draw_disjoint(n, seed, forbid, label):
    """capset=pool: n held-out sequences from their own generator, disjoint by content hash from forbid (name -> set of hashes)
    and free of duplicates; offending rows are replaced by further draws of the same generator (deterministic).  Returns
    ((x, y), report); report["ok"] is False if overlap is left after REDRAW_MAX rounds (the caller stops the run)"""
    gen = torch.Generator(device=DEV).manual_seed(seed)
    x, y = ys.draw(n, gen)
    rep = dict(label=label, n=n, seed=seed, rounds=0, redrawn=0)
    for rnd in range(REDRAW_MAX + 1):
        hs = seq_hashes(x)
        seen, badi, cnt = set(), [], {nm: 0 for nm in forbid}
        cnt["dup_within"] = 0
        for i, h in enumerate(hs):
            hit = [nm for nm, S in forbid.items() if h in S]
            for nm in hit:
                cnt[nm] += 1
            if h in seen:
                cnt["dup_within"] += 1
            if hit or h in seen:
                badi.append(i)
            seen.add(h)
        if rnd == 0:
            rep["first_draw"] = dict(cnt)
        rep["final"] = dict(cnt)
        if not badi:
            break
        if rnd == REDRAW_MAX:
            break
        xr, yr = ys.draw(len(badi), gen)
        ix = torch.tensor(badi, device=x.device)
        x, y = x.clone(), y.clone()
        x[ix], y[ix] = xr, yr
        rep["rounds"] += 1
        rep["redrawn"] += len(badi)
    rep["ok"] = not badi
    rep["hashlist_md5"] = hashlib.md5("".join(hs).encode()).hexdigest()
    return (x, y), rep, set(hs)


def _nadd(a, b):
    """rho_fix variant B2: the per-order 2-norm of the union of two point sets from their per-order 2-norms a, b (= sqrt(a^2 + b^2)),
    formed with rootR.ssq_safe so that no n_k^2 is formed (n_32 ~ 1e180 at |u| ~ 1e6).  Equals the earlier squared sum's sqrt to
    rounding.  Needs the variant B2 rootR (ssq_safe); with an older rootR it fails with AttributeError, never silently."""
    return torch.stack([rootR.ssq_safe(torch.stack([x_, y_])) for x_, y_ in zip(a, b)])


def pool_norms(p64, u64, xp, kR):
    """per-order 2-norms (orders 0..kR; rho_fix: NOT squared) of the output series along u on xp, in chunks of B (combined over
    chunks by _nadd: the 2-norm over all outputs, identical to one pass up to rounding)"""
    ns2 = None
    with torch.no_grad():
        for c0, c1 in _chunks(xp.shape[0]):
            zs, _ = series.taylor(p64, u64, xp[c0:c1], kR)
            nc = rootR.norms(torch.stack(zs))                 # rho_fix: per-order norm, not squared
            ns2 = nc if ns2 is None else _nadd(ns2, nc)
    return ns2


def _var(x):
    x = [v for v in x if math.isfinite(v)]
    if len(x) < 2:
        return float("nan")
    m = sum(x) / len(x)
    return sum((v - m) ** 2 for v in x) / (len(x) - 1)


def _cov(x, y):
    n = len(x)
    if n < 2:
        return float("nan")
    mx, my = sum(x) / n, sum(y) / n
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (n - 1)


def _slope(y):
    """least-squares slope per step of the finite entries of y (index = step)"""
    pts = [(j, v) for j, v in enumerate(y) if math.isfinite(v)]
    if len(pts) < 2:
        return float("nan")
    mj, mv = sum(j for j, _ in pts) / len(pts), sum(v for _, v in pts) / len(pts)
    den = sum((j - mj) ** 2 for j, _ in pts)
    return sum((j - mj) * (v - mv) for j, v in pts) / den


def _tint(Ts, n):
    """T* as a window length: rounded, at least 1; inf (no drift estimate yet) -> all n steps available"""
    return n if not math.isfinite(Ts) else max(1, int(round(Ts)))


class OH1(SOAP):
    def __init__(self, params, a):
        super().__init__(params, lr=a["lr0"], betas=(a["b1"], a["b2"]), weight_decay=0.0, precondition_frequency=a["pf"])
        self.a = a
        self.params = [p for g in self.param_groups for p in g["params"]]
        self.win = {}                 # v4 ppool: per parameter index, the per-step readings of steps 1..t-1 (python floats)
        self.chi_now = True           # v4 ppool: full per-sequence rotation (chi^ shadow) at this step; set per step by run_oh1
        self.glog = {}                # v4 plog: per parameter index, this step's gain fields (GF_PP for ppool; GF_POOL / GF_CONST)
        self.k_now = 0                # MSEgap: the step k (set per step by run_oh1; gain=sched reads its block)
        self.sched = None             # MSEgap gain=sched: per parameter index, the per-block gains (set by run_oh1)
        self.save_now = False         # MSEgap save: this step is a save step (set per step by run_oh1)
        self.savebuf = {}             # MSEgap save: per parameter index, the basis quantities of a save step

    def update_preconditioner(self, grad, state, *args, **kw):
        """Published update, unchanged.  MSEgap shadowc: the shadow memory ea_c is carried through the same basis change as
        exp_avg (SOAP's project_back with the old Q before, project with the new Q after; same calls, same order)"""
        if not self.a["shadowc"] or state.get("ea_c") is None:
            return super().update_preconditioner(grad, state, *args, **kw)
        if state["Q"] is not None:
            state["ea_c"] = self.project_back(state["ea_c"], state)
        super().update_preconditioner(grad, state, *args, **kw)
        if state["step"] > 0:
            state["ea_c"] = self.project(state["ea_c"], state)

    def get_orthogonal_matrix_QR(self, state, max_precond_dim=10000, merge_dims=False):
        """Published refresh, unchanged; before it, OH1's diagonal states get the same re-ordering SOAP applies to exp_avg_sq.
        [truncation: per-direction states permuted, not rotated, at a refresh (code auditor 3, INVENTORY C).  v4: ppool's own
        readings are per-tensor sums, basis-invariant for orthogonal Q, so ppool's gain carries no such truncation; the pi1 shadow
        states s2_sh/n2_sh (logged only) do.]"""
        for ind, (m, o) in enumerate(zip(state["GG"], state["Q"])):
            if len(m) == 0:
                continue
            o_ = o.data.float()
            idx = torch.argsort(torch.diag(o_.T @ m.data.float() @ o_), descending=True)
            for key in ("lam", "s2", "n2", "s2_sh", "n2_sh"):
                if state.get(key) is not None:
                    state[key] = state[key].index_select(ind, idx)
        return super().get_orthogonal_matrix_QR(state, max_precond_dim, merge_dims)

    def projn(self, X, st):
        """SOAP's project applied to each of a stack X (n, *shape): Q_L^T X_i Q_R for 2-D tensors (as SOAP.project), else per item"""
        Q = st["Q"]
        if X.dim() == 3 and len(Q) == 2 and len(Q[0]) > 0 and len(Q[1]) > 0:
            return torch.einsum("pa,ipd,db->iab", Q[0], X, Q[1])
        return torch.stack([self.project(x, st) for x in X])

    def ppool_gain(self, i):
        """MEMORY_GAIN §7 item 1: g_t from the window of steps t-T..t-1 ONLY (called before step t's readings exist).
        Returns (g_t, fields).  Every plug-in below uses readings through t-1 only."""
        a = self.a
        W = self.win.setdefault(i, dict(nu=[], sig=[], ghat=[], gw=[], g=[], dq2=[], kap=[], Tstar=float("inf"), nreset=0, nj=0))
        f = dict.fromkeys(GF_PP, float("nan"))
        n = len(W["nu"])
        f["n"] = n
        if n == 0:   # no past reading: g = 1, so m_1 = the first reading (SOAP's bias-corrected first mean); disclosed init
            f.update(g=1.0, T=0, Tstar=W["Tstar"])
            return 1.0, f
        if n % a["tre"] == 0 and n >= 2:               # re-set T every tre steps: T* = (2 (1 - g)^2 v_pool / gdot^2)^(1/3)
            Tc = int(min(_tint(W["Tstar"], n), n))
            L = min(2 * Tc, n)
            vp_, gd_ = _var(W["ghat"][-L:]), _slope(W["gw"][-L:])
            gl = W["g"][-1]
            W["Tstar"] = (2 * (1 - gl) ** 2 * vp_ / gd_ ** 2) ** (1 / 3) if (gd_ != 0 and math.isfinite(gd_) and math.isfinite(vp_)) \
                else float("inf")
            W["nreset"] += 1
        T = int(min(_tint(W["Tstar"], n), n))           # T* clipped to the steps available (before the first re-set: all of them)
        X, Y = W["sig"][-T:], W["nu"][-T:]
        Xb, Yb = sum(X) / T, sum(Y) / T
        if T >= 2:                                      # Theorem 3's b_T = ((k_nu - 1) - c) / T, plug-in moments of the window's sums
            vy, cxy = _var(Y), _cov(X, Y)
            b = (vy / Yb ** 2 - cxy / (Xb * Yb)) / T
        else:
            b = 0.0                                     # one step: no plug-in moment (disclosed)
        gw = 1.0 - Xb / (Yb * (1.0 + b))
        g = min(max(gw, 0.0), 1.0)
        L = min(2 * T, n)                               # plug-ins over the trailing 2T steps (contract: v_pool, gdot)
        vp, gd = _var(W["ghat"][-L:]), _slope(W["gw"][-L:])
        w = sum(gs * ys_ for gs, ys_ in zip(W["g"][-T:], Y)) / sum(Y)      # w = E[g trS] / E trS, trS by sum nu^2 [plug-in]
        kw = [x for x in W["kap"][-T:] if math.isfinite(x)]
        kap = sum(kw) / len(kw) if kw else float("nan")
        nj = W["nj"]
        vhat = 2 + (kap - 3) / B + (kap - 1) / nj + 2 / (nj * (nj - 1))  # v = (k_nu - 1) + v_sig, c = 0 (xsep; ERRATA T2) [plug-in, chi ~ 0]
        dqw = [x for x in W["dq2"][-max(T, a["xchi"]):] if math.isfinite(x)]   # dq2 exists on chi^ steps only (every xchi
        # steps), so it is averaged over the trailing max(T, xchi) steps: at least one chi^ step once n >= xchi (disclosed)
        vpu = (sum(dqw) / len(dqw)) / Yb ** 2 if dqw else float("nan")   # v_pool if directions were uncorrelated at 4th order
                                                        # (Prop. 6) [plug-in, chi ~ 0]
        eps = a["geps"]
        f.update(Snu_bar=Yb, Ssig_bar=Xb, b=b, T=T, Tstar=W["Tstar"], nreset=W["nreset"], vpool=vp, gdot=gd, gw=gw, g=g,
                 lag=(T + 1) / 2, lagbias=-(T + 1) / 2 * gd, w=w, sd=math.sqrt(vp / T) if vp >= 0 else float("nan"),
                 Tlo=vp / eps ** 2, Thi=(eps / abs(gd) - 1) if gd != 0 else float("inf"), vhat=vhat, kap_bar=kap,
                 Neff=vhat / vp if vp > 0 else float("nan"), vpool_unc=vpu, xm4=vp / vpu if vpu > 0 else float("nan"),
                 Neff_unc=vhat / vpu if vpu > 0 else float("nan"))
        f["clipb"] = 0.5 * f["sd"]
        f["epsmet"] = float(f["Tlo"] <= T <= f["Thi"])
        f["b_alt"] = 2.0 / (T * f["Neff"]) if f["Neff"] > 0 else float("nan")    # 2/(T N_eff): logged, NOT used (no uncorrelation shown)
        return g, f

    def ppool_record(self, i, st, nu, sqi, ra, rb, g, f):
        """After g_t is used: step t's readings (nu, sig2 from the nj xsep per-sequence gradients sqi), the shadows, then the
        window update.  Returns the flops of the per-sequence projections: the nkap kappa_u directions every step (cheap), and
        the full rotation of the nj deviations (per-direction sig2_q: the chi^ shadow, sig2_bas, dq2) only when self.chi_now
        (every xchi steps; theory admin's non-blocking item); on other steps those fields are nan."""
        a, W = self.a, self.win[i]
        nj = sqi.shape[0]
        W["nj"] = nj
        dev = sqi - sqi.mean(0, keepdim=True)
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
        if self.save_now and sig2q is not None:         # MSEgap save: step t's per-direction noise reading (copy; read-only)
            self.savebuf.setdefault(i, {})["sig2q"] = sig2q.detach().clone()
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
        kf = kq[torch.isfinite(kq)]                     # a direction with zero per-sequence spread has no kurtosis (nan): excluded
        kapm = float(kf.mean()) if kf.numel() else float("nan")
        W["nu"].append(Snu); W["sig"].append(Ssig); W["ghat"].append(ghat); W["g"].append(g); W["dq2"].append(dq2)
        W["kap"].append(kapm); W["gw"].append(f["gw"])  # window updated AFTER g_t was used
        f.update(nu2=Snu, sig2=Ssig, sig2_bas=sb_, nu4=Snu4, ghat=ghat, kap_u=kapm,
                 chi_q05=qs[0], chi_q50=qs[1], chi_q95=qs[2], chi_f0=cf0, chi_f1=cf1,
                 pi1_kap_s=float(k1), pi1_kap_n=float(k2), pi1_chi=chp)
        f["kap_dirs"] = [float(x) for x in kq]
        return fl

    @torch.no_grad()
    def direction(self, g, ga=None, gb=None, s=None, sa=None, sb=None, gold=None, sq=None):
        """One step's direction per parameter.  Returns (flops of extra rotations, mean chi).  Sets per state: 'u' (direction in
        weight space; None on SOAP's skipped first step), 'mf' (filtered gradient, original space), 'fac' (SOAP's bias factor).
        v4: sq = per-parameter per-sequence gradients (nj, *shape) on the xsep sequences (gain='ppool' only)."""
        a, (b1, b2) = self.a, self.param_groups[0]["betas"]
        fl, chis = 0.0, []
        self.glog = {}
        for i, p in enumerate(self.params):
            st = self.state[p]
            gbas = g[i] if a["basis"] == "true" else (s[i] if s is not None else torch.zeros_like(g[i]))
            if "Q" not in st:                                 # published first step: initialise, no move
                st["step"] = 0
                st["exp_avg"], st["exp_avg_sq"] = torch.zeros_like(g[i]), torch.zeros_like(g[i])
                if a["shadowc"]:                              # MSEgap B: the shadow const memory starts as SOAP's exp_avg (zero)
                    st["ea_c"] = torch.zeros_like(g[i])
                self.init_preconditioner(gbas, st, precondition_frequency=a["pf"], shampoo_beta=b2)
                self.update_preconditioner(gbas, st)
                st["u"] = None
                continue
            P = lambda X: self.project(X, st)
            two = p.dim() == 2
            nrot = 0
            gp = P(g[i])
            st["step"] += 1
            t = st["step"]
            # transport (DESIGN M2), in the current basis, from the prior lambda (before this batch)
            Tr = None
            if a["trans"] == "gnd" and st.get("dprev") is not None and st.get("lam") is not None:
                if a["lean"] and st.get("dprev_b") is not None and st.get("qref") is st["Q"]:   # v3 E2: basis unchanged
                    Tr = st["lam"] * st["dprev_b"]
                else:
                    Tr = st["lam"] * P(st["dprev"])
                    nrot += 1
            elif a["trans"] == "exact" and gold is not None:
                Tr = P(g[i] - gold[i])
                nrot += 1
            # lambda reading: sampled-output gradients of the two halves (unbiased for diag G in the basis)
            if s is not None and (a["prec"] == "gn" or a["trans"] == "gnd"):
                l1, l2 = (B * T // 2) * P(sa[i]) ** 2, (B * T // 2) * P(sb[i]) ** 2
                nrot += 2
                lr_, ln_ = 0.5 * (l1 + l2), (l1 - l2) ** 2 / 4
                if st.get("lam") is None:
                    st["lam"] = lr_.clone()
                elif a["lamavg"] == "ema":
                    st["lam"].mul_(a["vema"]).add_(lr_, alpha=1 - a["vema"])
                else:
                    st["lam"], _ = bso.pi1_update(st["lam"], lr_, ln_ / st["lam"].clamp_min(1e-30) ** 2)
            ea, eas = st["exp_avg"], st["exp_avg_sq"]
            if a["gain"] == "const":                        # SOAP's average; FIX 2: T enters the corrected mean
                if Tr is not None:
                    ea.add_(Tr, alpha=(1.0 if a["bugT"] else 1.0 - b1 ** (t - 1)))
                ea.mul_(b1).add_(gp, alpha=(1.0 - b1))
                chis.append((1 - b1) / (1 - b1 ** t))
                mh = ea / (1.0 - b1 ** t)
                if a["plog"]:
                    self.glog[i] = dict(g=chis[-1])          # the effective weight of the reading in SOAP's corrected mean
            else:                                           # Kalman gain (M3); exp_avg holds the corrected filtered mean
                prior = ea + Tr if Tr is not None else ea.clone()
                nu = gp - prior
                ra, rb = P(ga[i]), P(gb[i])
                nrot += 2
                sig2 = (ra - rb) ** 2 / 4
                gf = None
                if a["gain"] == "pool":
                    chi = float((1 - sig2.sum() / (nu ** 2).sum().clamp_min(1e-30)).clamp(0, 1))
                    if a["plog"]:                           # arm 3: per-step pool, current reading included, two-halves noise
                        Sn_, Ss_ = float((nu ** 2).sum()), float(sig2.sum())
                        self.glog[i] = dict(nu2=Sn_, sig2h=Ss_, ghat=1 - Ss_ / max(Sn_, 1e-300), g=chi)
                elif a["gain"] == "ppool":                  # v4: from steps t-T..t-1 only, BEFORE this step's readings enter
                    chi, gf = self.ppool_gain(i)
                elif a["gain"] == "sched":                  # MSEgap A: ppool's update, chi from the fixed schedule (no estimator)
                    chi = 1.0 if t == 1 else self.sched[i][(self.k_now - 1) // SCHED_BL]   # t = 1: ppool's init g = 1 (L308-310)
                    if a["plog"]:
                        self.glog[i] = dict(g=chi, nu2=float((nu ** 2).sum()))
                elif a["gain"] == "ema":
                    if st.get("s2") is None:
                        st["s2"], st["n2"] = sig2.clone(), (nu ** 2).clone()
                    else:
                        st["s2"].mul_(a["vema"]).add_(sig2, alpha=1 - a["vema"])
                        st["n2"].mul_(a["vema"]).add_(nu ** 2, alpha=1 - a["vema"])
                    chi = (1 - st["s2"] / st["n2"].clamp_min(1e-30)).clamp(0, 1)
                else:
                    st["s2"], _ = bso.pi1_update(st.get("s2"), sig2, max(bso.kurt(ra - rb) - 1, 0.0))
                    st["n2"], _ = bso.pi1_update(st.get("n2"), nu ** 2, max(bso.kurt(nu) - 1, 0.0))
                    chi = (1 - st["s2"] / st["n2"].clamp_min(1e-30)).clamp(0, 1)
                ea.copy_(prior + chi * nu)
                chis.append(float(chi.mean()) if torch.is_tensor(chi) else chi)
                mh = ea
                if gf is not None:                          # v4: step t's readings enter the window only now (after use)
                    fl += self.ppool_record(i, st, nu, sq[i], ra, rb, chi, gf)
                    self.glog[i] = gf
                if self.save_now:                           # MSEgap save: step t's innovation and filtered mean (copies)
                    self.savebuf.setdefault(i, {}).update(nu=nu.detach().clone(), mh=mh.detach().clone(), chi=chis[-1])
            mhc = None
            if a["shadowc"]:                                # MSEgap B: read-only const memory, the const path above on its own state
                ec = st["ea_c"]
                if Tr is not None:
                    ec.add_(Tr, alpha=(1.0 if a["bugT"] else 1.0 - b1 ** (t - 1)))
                ec.mul_(b1).add_(gp, alpha=(1.0 - b1))
                mhc = ec / (1.0 - b1 ** t)
            if a["a1"] == "shrink" and a["prec"] == "gn" and ga is not None:   # v2: sum_k chi_k^2 sig_k^2 / lambda_k
                sg2 = (P(ga[i]) - P(gb[i])) ** 2 / 4
                lam_ = st["lam"]
                tol_ = max(p.shape) * torch.finfo(lam_.dtype).eps * float(lam_.max())
                pre_ = torch.where(lam_ > tol_, 1 / lam_.clamp_min(1e-300), torch.zeros_like(lam_))
                chi_ = chis[-1]
                st["shr"] = float((torch.as_tensor(chi_) ** 2 * sg2 * pre_).sum())
                nrot += 2
            eas.mul_(b2).add_(gp.square(), alpha=(1.0 - b2))  # SOAP's second moment (also orders the basis at refresh)
            if a["prec"] == "sqrtv":
                denom = eas.sqrt().add_(a["eps"])
                st["u"] = self.project_back(ea / denom if a["gain"] == "const" else mh / denom, st)
                st["fac"] = (1.0 - b2 ** t, 1.0 - b1 ** t if a["gain"] == "const" else 1.0)
            else:
                lam = st["lam"]
                tol = max(p.shape) * torch.finfo(lam.dtype).eps * float(lam.max())
                pre = torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
                st["ub"] = -(pre * mh)                       # v3 E2: the direction in the current basis
                st["u"] = self.project_back(st["ub"], st)
                st["fac"] = None
                if self.save_now and mhc is not None:       # MSEgap save: the shadow's direction, same pre, basis and projection
                    st["u_c"] = self.project_back(-(pre * mhc), st)
                    self.savebuf.setdefault(i, {}).update(lam=lam.detach().clone(), mhc=mhc.detach().clone())
            need_mf = a["eta"] != "sched" and not (a["lean"] and a["xfit"])          # v3 E1: unused under xfit
            st["mf"] = self.project_back(mh, st) if need_mf else None
            nrot += 1 if need_mf else 0
            st["qref"] = st["Q"]                            # the basis u was built in (update_preconditioner may refresh it)
            if two:
                fl += nrot * rot_flops(p.shape)
            self.update_preconditioner(gbas, st)            # published: after the step's direction
        return fl, (sum(chis) / len(chis) if chis else float("nan"))

    @torch.no_grad()
    def apply(self, eta):
        for p in self.params:
            st = self.state[p]
            if st["u"] is None:
                st["dprev"] = None
                continue
            if st["fac"] is not None:                       # SOAP's own update, same arithmetic order
                bc2, bc1 = st["fac"]
                step_size = eta * (bc2 ** .5) / bc1
                p.add_(st["u"], alpha=-step_size)
                st["dprev"] = -step_size * st["u"]
            else:
                p.add_(st["u"], alpha=eta)
                st["dprev"] = eta * st["u"]
                st["dprev_b"] = eta * st["ub"] if st.get("ub") is not None else None

    def us(self):
        """the step direction per parameter in the units the rate multiplies (sqrtv: SOAP's bias factor folded in)"""
        out = []
        for p in self.params:
            st = self.state[p]
            if st["u"] is None:
                out.append(torch.zeros_like(p))
            elif st["fac"] is not None:
                out.append(-st["u"] * ((st["fac"][0] ** .5) / st["fac"][1]))
            else:
                out.append(st["u"])
        return out


def root_R(p64, u64, x, kR):
    zs, _ = series.taylor(p64, u64, x, kR)
    return rootR.radius(torch.stack(zs)), zs


def resid0(z0, y):
    if LOSS == "mse":
        return z0 - y
    return torch.softmax(z0, -1) - torch.nn.functional.one_hot(y, O).to(z0.dtype)


def batch_loss_grid(zs, y, es):
    zz = zs[0].unsqueeze(0) + sum(es ** j * zs[j].unsqueeze(0) for j in range(1, len(zs)))
    yy = y.unsqueeze(0).expand(es.shape[0], *y.shape)
    if LOSS == "mse":
        return 0.5 * ((zz - yy) ** 2).sum(-1).mean((1, 2))
    return torch.nn.functional.cross_entropy(zz.reshape(-1, O), yy.reshape(-1), reduction="none").view(es.shape[0], -1).mean(1)


def line_terms(zs, y, mu_dot):
    """a^_j (batch), chi_j and the corrections delta_j = a_j - a^_j added to the batch objective (FIX 3)"""
    r0 = resid0(zs[0], y)
    N, Nh = B * T, Bh * T
    ah, chi, dl = [], [], []
    for j in range(1, len(zs)):
        pr = (r0 * zs[j]).sum(-1)
        a_ = float(pr.sum()) / N
        s2 = (float(pr[:Bh].sum()) / Nh - float(pr[Bh:].sum()) / Nh) ** 2 / 4
        ah.append(a_)
        c_ = 1.0 if j == 1 else min(max(1 - s2 / max(a_ * a_, 1e-300), 0.0), 1.0)
        chi.append(c_)
        dl.append(mu_dot - a_ if j == 1 else (c_ - 1) * a_)
    return ah, chi, dl


def line_min(zs, y, dl, top, ngrid=61):
    """minimise batch_loss(z(eta)) - L0 + sum_j eta^j dl_j on (0, top): 61 log points, then 25 golden-section steps"""
    L0 = float(batch_loss_grid(zs, y, torch.zeros(1, 1, 1, 1, dtype=zs[0].dtype, device=DEV))[0])
    nphi = [0]

    def vals(es_list):
        es = torch.tensor(es_list, dtype=zs[0].dtype, device=DEV).view(-1, 1, 1, 1)
        lv = batch_loss_grid(zs, y, es)
        nphi[0] += len(es_list)
        return [float(lv[i]) - L0 + sum(e ** (j + 1) * dl[j] for j in range(len(dl))) for i, e in enumerate(es_list)]

    grid = [top * 10 ** (-6 + 6 * i / (ngrid - 1)) for i in range(ngrid)]
    v = []
    for g0 in range(0, len(grid), 8):
        v += vals(grid[g0:g0 + 8])
    i0 = min(range(len(grid)), key=lambda i: v[i])
    lo, hi = grid[max(i0 - 1, 0)], grid[min(i0 + 1, len(grid) - 1)]
    for _ in range(25):
        m1, m2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
        f1, f2 = vals([m1, m2])
        if f1 < f2:
            hi = m2
        else:
            lo = m1
    eta = 0.5 * (lo + hi) if min(v) < 0 else 0.0
    return eta, (vals([eta])[0] if eta > 0 else 0.0), nphi[0]


def nf_report(opt, names, plist, g, k, where):
    """E10 item 5: a non-finite value stops the run; name the first non-finite tensor, in the order parameters, gradient, lambda,
    update.  Class (i): no step here is known inside R, so it is "left R or unclassified"; it is still checked as a possible bug."""
    fin = lambda t: t is None or bool(torch.isfinite(t).all())
    found = [("parameters", nm) for nm, v in zip(names, plist) if not fin(v)]
    found += [("gradient", nm) for nm, gg in zip(names, g or []) if not fin(gg)]
    found += [("lambda", nm) for nm, v in zip(names, plist) if not fin(opt.state[v].get("lam"))]
    found += [("update", nm) for nm, v in zip(names, plist) if not fin(opt.state[v].get("dprev"))]
    rep = dict(k=k, where=where, first=list(found[0]) if found else None, all=[list(f_) for f_ in found[:40]],
               cls="(i) left R or unclassified (non-finite; no step here is known inside R); run stopped as a possible bug: "
                   "the code is checked before its results are used")
    print("NONFINITE k=%d at %s; first non-finite tensor: %s" % (k, where, rep["first"]), flush=True)
    return rep


def _chunks(n):
    return [(c0, min(c0 + B, n)) for c0 in range(0, n, B)]


def pool_check(p64, u64, names, plist, u, XP, a, nx2, ns2pre=None):
    """v4, every pchk steps: the root test along the same u at orders kR2 and kR from one series on the fixed pool (chunks of B
    sequences; the root test uses the 2-norm over all outputs, so per-order squared norms add over chunks: identical to one pass),
    the same test on the union pool + xsep set (for the late readout's cap), and O4's eta* on the pool.
    capset=pool: ns2pre = this step's pool norms (already computed for the cap); no second series, only eta*_p is computed."""
    xp, yp = XP
    n = xp.shape[0]
    ns2, a1s, dns, Nt = ns2pre, 0.0, 0.0, 0
    pd = {kk: v.detach() for kk, v in zip(names, plist)}
    ud = dict(zip(names, u))
    for c0, c1 in _chunks(n):
        xc, yc = xp[c0:c1], yp[c0:c1]
        if ns2pre is None:
            with torch.no_grad():
                zs, _ = series.taylor(p64, u64, xc, a["kR"])
                nc = rootR.norms(torch.stack(zs))             # rho_fix: per-order norm, not squared
                ns2 = nc if ns2 is None else _nadd(ns2, nc)
        z_, dz_ = jvp(lambda q_: ys.fwd(q_, xc), (pd,), (ud,))
        a1s += float((resid0(z_, yc) * dz_).sum())
        if LOSS == "mse":
            dns += float((dz_ ** 2).sum())
        else:
            pr_ = torch.softmax(z_, -1)
            dns += float(((pr_ * dz_ ** 2).sum(-1) - (pr_ * dz_).sum(-1) ** 2).sum())
        Nt += z_.shape[0] * z_.shape[1]
    k2 = a["kR2"] + 1
    nu2 = _nadd(ns2, nx2)                                     # rho_fix: ns2, nx2, nu2 hold norms (not squared)
    return dict(rho24_p=rootR.radius_from_norms(ns2[:k2]), rho32_p=rootR.radius_from_norms(ns2),
                rho24_u=rootR.radius_from_norms(nu2[:k2]), rho32_u=rootR.radius_from_norms(nu2),
                eta_star_p=(-(a1s / Nt) / (dns / Nt)) if dns > 0 else 0.0,
                _flops=(series_flops(a["kR"], n / B) if ns2pre is None else 0.0) + 3 * F_FWD * n / B)


def save_state(sdir, k, names, plist, opt, u, xe, ye, vals):
    """MSEgap save (arm B): the state before step k is applied, for bench/mse_gap_onestep.py.  Tensors on the cpu (bit-exact copies).
    theta: the weights theta_k; u1: arm 1's direction (opt.us(), the one taken); uc: the shadow const memory's direction
    -G~+ mhat_c (same lambda, basis and projection as u1); xe, ye: step k's xsep sequences (the jvp scale's and the cap's batch
    set); basis: per tensor, in SOAP's basis at step k (before the basis update): nu (innovation against arm 1's transported prior),
    sig2q (ppool's per-direction noise reading, c_B x per-sequence variance), lam (lambda^, the preconditioner's diagonal), mh (arm
    1's filtered mean), mhc (the shadow's bias-corrected mean); chi: arm 1's gain used at step k.  Returns (path, md5)."""
    c = lambda t_: t_.detach().to("cpu").clone()
    d = dict(k=k, seed=ys.SEED, loss=LOSS, names=names, shapes=[list(v.shape) for v in plist],
             theta={nm: c(v) for nm, v in zip(names, plist)}, u1={nm: c(uu) for nm, uu in zip(names, u)},
             uc={nm: c(opt.state[v]["u_c"]) for nm, v in zip(names, plist)}, xe=c(xe), ye=c(ye),
             basis={nm: {kk: c(t_) for kk, t_ in opt.savebuf[i].items() if torch.is_tensor(t_)} for i, nm in enumerate(names)},
             chi={nm: opt.savebuf[i]["chi"] for i, nm in enumerate(names)}, **vals)
    path = os.path.join(sdir, "state_k%d.pt" % k)
    torch.save(d, path + ".tmp")
    os.replace(path + ".tmp", path)
    with open(path, "rb") as fh:
        return path, hashlib.md5(fh.read()).hexdigest()


def held_seq(pd):
    """per-sequence held-out losses on F1c's held-out set (ys.XH, ys.YH); their mean is ys.held(pd)"""
    with torch.no_grad():
        z = ys.fwd(pd, ys.XH)
        if LOSS == "mse":
            return 0.5 * ((z - ys.YH) ** 2).sum(-1).mean(-1)
        return torch.nn.functional.cross_entropy(z.reshape(-1, O), ys.YH.reshape(-1), reduction="none").view(z.shape[0], -1).mean(-1)


def late_readout(names, plist, u, XP, eta, a, r24u, r32u, npts=25):
    """v4 late-phase readout (contract): the held-out decrease of the taken step divided by the decrease at the line optimum
    along the same u inside rcap x rho^ (rho^ = the root test on the pool plus the xsep set), at both orders.  The line optimum is
    the lowest real pool loss on npts points evenly spaced on [-top, top] (0 included); an optimum at +-top is "cap-set".  Scored
    on F1c's held-out set; the per-sequence decreases are logged for the bootstrap.  A stand-in denominator: a one-direction line
    optimum inside the estimate, not the room in R and not the best step."""
    xp, yp = XP
    n, nfw, nho = xp.shape[0], 0, 0
    at = lambda e: {kk: (v + e * uu).detach() for kk, v, uu in zip(names, plist, u)}
    h0 = held_seq(at(0.0))
    ht = held_seq(at(eta))
    nho += 2
    out = dict(h0=float(h0.mean()), dh_taken=float((ht - h0).mean()), seq_dh_taken=[float(x) for x in (ht - h0)])
    for K_, r in ((24, r24u), (32, r32u)):
        if not math.isfinite(r):
            out.update({"eta_opt%d" % K_: float("nan"), "edge%d" % K_: -1, "dh_opt%d" % K_: float("nan"),
                        "ratio%d" % K_: float("nan"), "seq_dh_opt%d" % K_: []})
            continue
        top = a["rcap"] * r
        half = (npts - 1) // 2
        grid = [top * (j - half) / half for j in range(npts)]
        with torch.no_grad():
            lv = [float(ys.loss_fn(ys.fwd(at(e), xp), yp)) for e in grid]
        nfw += npts
        j = min(range(npts), key=lambda i: lv[i] if math.isfinite(lv[i]) else float("inf"))
        hs = held_seq(at(grid[j]))
        nho += 1
        dh = float((hs - h0).mean())
        out.update({"eta_opt%d" % K_: grid[j], "edge%d" % K_: int(j in (0, npts - 1)), "dh_opt%d" % K_: dh,
                    "ratio%d" % K_: out["dh_taken"] / dh if dh != 0 else float("nan"),
                    "seq_dh_opt%d" % K_: [float(x) for x in (hs - h0)]})
    out["_flops"] = nfw * F_FWD * n / B + nho * F_FWD * ys.XH.shape[0] / B
    return out


def run_oh1(arm, K, pool, label):
    a = dict(ARM0, **arm)
    if a["trans"] == "gnd" and a["ktr"] != 1:              # rev 6 F5: orders are parameters; only order 1 is implemented
        raise NotImplementedError("trans=gnd: transport order ktr=%r; only 1 is implemented" % a["ktr"])
    if a["gain"] in ("pool", "pi1", "ema", "ppool") and a["gdeg"] != 1:
        raise NotImplementedError("gain=%s: gain degree gdeg=%r; only 1 (affine, M3) is implemented" % (a["gain"], a["gdeg"]))
    if a["edge"] == "ratio" and a["kedge"] != 1:
        raise NotImplementedError("edge=ratio: model order kedge=%r; only 1 (linearised outputs) is implemented" % a["kedge"])
    v4 = bool(a["plog"] or a["cap2"] or a["kR2"] or a["pchk"] or a["gain"] == "ppool")
    if v4:   # v4 arms: the contract's configuration only (no uncapped or beyond-R arm: E10 items 1-4; code audit INVENTORY E)
        bad = [kk for kk, ok in (("eta=jvp", a["eta"] == "jvp"), ("edge=R", a["edge"] == "R"), ("beyond=cap", a["beyond"] == "cap"),
                                 ("rint=1", a["rint"] == 1), ("rsub>=B", a["rsub"] >= B), ("xsep=1", a["xsep"] == 1),
                                 ("cap2=1", a["cap2"] == 1), ("plog=1", a["plog"] == 1), ("0<kR2<kR", 0 < a["kR2"] < a["kR"]),
                                 ("decay=0", a["decay"] == 0), ("c=1", a["c"] == 1.0)) if not ok]
        if bad:
            raise ValueError("v4 arm needs " + ", ".join(bad))
    p = {k: v.clone() for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    plist = [p[k] for k in names]
    opt = OH1(plist, a)
    msg = None                                           # MSEgap (gain=sched, shadowc, save, kstop): run-level record
    saveks = sorted(int(x_) for x_ in str(a["save"]).split(",") if x_.strip()) if a["save"] else []
    sdir = E("YSAVEDIR", "")
    if a["gain"] == "sched" or a["shadowc"] or saveks or a["kstop"]:   # MSEgap arms: the contract's configuration only
        bad = [kk for kk, ok in (("a v4 arm", v4), ("loss=mse", LOSS == "mse"), ("capset=pool", a["capset"] == "pool"),
                                 ("0<=kstop<=K", 0 <= a["kstop"] <= K),
                                 ("sched file (gain=sched)", a["gain"] != "sched" or bool(a["sched"])),
                                 ("shadowc: Kalman path and prec=gn", not a["shadowc"] or (a["gain"] != "const" and a["prec"] == "gn")),
                                 ("save: shadowc=1 and YSAVEDIR", not saveks or (a["shadowc"] == 1 and bool(sdir))),
                                 ("save: k % xchi == 0 (ppool)", a["gain"] != "ppool" or all(a["xchi"] > 0 and k_ % a["xchi"] == 0
                                                                                            for k_ in saveks)),
                                 ("save: 2 <= k <= kstop or K", all(2 <= k_ <= (a["kstop"] or K) for k_ in saveks))) if not ok]
        if bad:
            raise ValueError("MSEgap arm needs " + ", ".join(bad))
        msg = dict(kstop=a["kstop"], saves=[])
        if saveks:
            if os.path.exists(sdir) and os.listdir(sdir):
                sys.exit("oh1.py: YSAVEDIR %s exists and is not empty; never overwritten" % sdir)
            os.makedirs(sdir, exist_ok=True)
        if a["shadowc"]:
            msg["shadow"] = dict(gain=1.0 - a["b1"], update="const path (oh1.py e45a02ca L450-455) on the same gp and T, own state ea_c",
                                 flops_not_in_run=0.0, mem="1P diagnostic")
        if a["gain"] == "sched":                         # the schedule file: checked, then one list of block gains per tensor
            sp = a["sched"].replace("{seed}", str(ys.SEED))
            with open(sp, "rb") as fh:
                raw = fh.read()
            SD = json.loads(raw)
            gl = [SD["g"].get(nm) for nm in names]
            bad = [kk for kk, ok in (("seed %d" % ys.SEED, SD.get("seed") == ys.SEED), ("tensor names", SD.get("tensors") == names),
                                     ("block_len %d" % SCHED_BL, SD.get("block_len") == SCHED_BL),
                                     ("blocks x block_len >= K", SD.get("blocks", 0) * SCHED_BL >= K),
                                     ("one value per block and tensor", all(isinstance(v, list) and len(v) == SD.get("blocks") for v in gl)),
                                     ("every value finite in [0, 1]", all(isinstance(x_, (int, float)) and math.isfinite(x_) and 0.0 <= x_ <= 1.0
                                                                          for v in gl if isinstance(v, list) for x_ in v))) if not ok]
            if bad:
                sys.exit("oh1.py: schedule %s refused: %s" % (sp, ", ".join(bad)))
            opt.sched = [[float(x_) for x_ in v] for v in gl]
            msg["sched"] = dict(path=sp, md5=hashlib.md5(raw).hexdigest(), rule=SD.get("rule"), stat=SD.get("stat"),
                                source=SD.get("source"), script=SD.get("script"), block_len=SCHED_BL,
                                init="t = 1 (k = 2): chi = 1, ppool's disclosed init (L308-310)")
            print("SCHED %s md5 %s ; %s" % (sp, msg["sched"]["md5"], SD.get("rule")), flush=True)
    gen = torch.Generator(device=DEV).manual_seed(4242 + ys.SEED)
    need_s = a["basis"] == "samp" or a["prec"] == "gn" or a["trans"] == "gnd"
    need_h = need_s or a["gain"] != "const"
    mem = 2 + (1 if need_s and (a["prec"] == "gn" or a["trans"] == "gnd") else 0) + (2 if a["gain"] in ("pi1", "ema") else 0) \
        + (1 if a["trans"] != "none" else 0) + (1 if a["trans"] == "exact" else 0)
    mem_diag = 2 if a["gain"] == "ppool" else 0      # v4: the pi1 shadow's s2_sh, n2_sh (logged only; ppool's own state is scalars)
    if a["shadowc"]:
        mem_diag += 1                                 # MSEgap B: the shadow const memory ea_c (logged only)
    chk = int(E("YCHK", "0"))
    Rst = dict(k=None, n1=None, Rout=None)
    gx = torch.Generator(device=DEV).manual_seed(9090 + ys.SEED)
    gsep = torch.Generator(device=DEV).manual_seed(7070 + ys.SEED)     # rev 4 xsep: the scale's own sequences
    # v4: the fixed held-out pool for the every-pchk-steps check and the late-phase readout (own generator; never trained on)
    XP = ys.draw(a["npool"], torch.Generator(device=DEV).manual_seed(6060 + ys.SEED)) if a["pchk"] else None
    cps = a["capset"] == "pool"
    if a["capset"] not in ("batch", "pool"):
        raise ValueError("capset must be 'batch' or 'pool'")
    X1K, pools, HP, ncheck, nbad1k, xin = None, None, set(), 0, 0, 0
    if cps:   # v4 MSE leg: the contract's configuration only
        bad = [kk for kk, ok in (("a v4 arm", v4), ("loss=mse", LOSS == "mse"), ("pchk>0", a["pchk"] > 0), ("p1k>0", a["p1k"] > 0),
                                 ("n1k>0", a["n1k"] > 0)) if not ok]
        if bad:
            raise ValueError("capset=pool needs " + ", ".join(bad))
        forbid = dict(train=set(seq_hashes(pool[0][:K * B])), f1c=set(seq_hashes(ys.XH)))
        XP, rp, HP = draw_disjoint(a["npool"], 6060 + ys.SEED, forbid, "pool%d" % a["npool"])
        X1K, r1, H1 = draw_disjoint(a["n1k"], 16060 + ys.SEED, forbid, "pool%d" % a["n1k"])
        HP = HP | H1                                   # for the per-step count of xsep rows found in either pool (logged only)
        pools = dict(pool=rp, check=r1, overlap_pool_check=len(set(seq_hashes(XP[0])) & H1),
                     forbid=dict(train_rows=K * B, train_unique=len(forbid["train"]), f1c_rows=int(ys.XH.shape[0]),
                                 f1c_unique=len(forbid["f1c"])),
                     hash="md5 of each input-token row (int64 bytes); hashlist_md5 = md5 of the concatenated hex digests in pool order")
        for r_ in (rp, r1):
            print("POOLS %s seed %d n %d : first draw overlap train %d f1c %d dup %d ; redrawn %d in %d rounds ; final overlap train "
                  "%d f1c %d dup %d ; hashlist md5 %s ; %s" % (
                      r_["label"], r_["seed"], r_["n"], r_["first_draw"]["train"], r_["first_draw"]["f1c"],
                      r_["first_draw"]["dup_within"], r_["redrawn"], r_["rounds"], r_["final"]["train"], r_["final"]["f1c"],
                      r_["final"]["dup_within"], r_["hashlist_md5"], "OK" if r_["ok"] else "STOP"), flush=True)
        print("POOLS overlap between the two pools %d (reported only) ; training stream %d rows (%d unique) ; F1c held-out %d rows"
              % (pools["overlap_pool_check"], K * B, len(forbid["train"]), ys.XH.shape[0]), flush=True)
        if not (rp["ok"] and r1["ok"]):
            sys.exit("oh1.py: POOLS STOP: a held-out pool still overlaps the training stream or F1c's set after %d redraw rounds"
                     % REDRAW_MAX)
    h_init = ys.held({kk: v.detach() for kk, v in zip(names, plist)}) if v4 else None   # v4: held-out loss at step 0 (no flops)
    steps, nonfinite, rises, fparts = [], None, [], dict(train=0.0, rot=0.0, perseq=0.0, jvp=0.0, series_x=0.0, pool=0.0, late=0.0)
    if cps:
        fparts["chk1k"] = 0.0                                # v4 MSE: the n1k check (pool series every step goes to "pool")
    sprint = bool(E("YSTEPPRINT", ""))

    def xnext(k):
        if k * B + B <= pool[0].shape[0]:
            return pool[0][k * B:(k + 1) * B], pool[1][k * B:(k + 1) * B]
        return ys.draw(B, gx)
    flops, hl, diag, pold, ncap, nstep, tsec = 0.0, [], [], None, 0, 0, time.time()
    for k in range(1, K + 1):
        fl_k0 = flops
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        q = [v.detach().requires_grad_(True) for v in plist]
        qd = dict(zip(names, q))
        ga = gb = s = sa = sb = gold = None
        do_s = need_s and ((k - 1) % a["gne"] == 0 or k <= 2)      # steps 1-2: SOAP init, then the first lambda
        Lb = []                                              # v4 log: the training batch loss before the step (free)
        if not need_h:                                       # exactly run_soap's gradient
            L = ys.loss_fn(ys.fwd(qd, x), y)
            if not math.isfinite(float(L)):
                if v4:
                    nonfinite = nf_report(opt, names, plist, None, k, "training batch loss before step %d" % k)
                hl.append((k, flops, float("nan"))); break
            g = list(torch.autograd.grad(L, q))
        else:
            gh, shh = [], []
            for xh, yh in ((x[:Bh], y[:Bh]), (x[Bh:], y[Bh:])):
                z = ys.fwd(qd, xh)
                L = ys.loss_fn(z, yh)
                if not math.isfinite(float(L)):
                    break
                Lb.append(float(L))
                gh.append(torch.autograd.grad(L, q, retain_graph=do_s))
                if do_s:
                    sv = bso.sampled_vector(z.detach(), gen)
                    shh.append(torch.autograd.grad((z * sv).sum() / (Bh * T), q))
            if len(gh) < 2:
                if v4:
                    nonfinite = nf_report(opt, names, plist, None, k, "training batch loss before step %d" % k)
                hl.append((k, flops, float("nan"))); break
            ga, gb = gh
            g = [0.5 * (u_ + v_) for u_, v_ in zip(ga, gb)]
            if do_s:
                sa, sb = shh
                s = [0.5 * (u_ + v_) for u_, v_ in zip(sa, sb)]
                flops += 2 * F_FWD
        if a["trans"] == "exact" and pold is not None:
            qo = [v.detach().requires_grad_(True) for v in pold]
            gold = list(torch.autograd.grad(ys.loss_fn(ys.fwd(dict(zip(names, qo)), x), y), qo))
            flops += 3 * F_FWD
        flops += 3 * F_FWD + sum(4 * rot_flops(v.shape) for v in plist)          # run_soap's count
        if k == 1 or k % a["pf"] == 0:
            flops += sum((10 if k == 1 else 4) * (v.shape[0] ** 3 + v.shape[1] ** 3) for v in plist if v.dim() == 2)
        fparts["train"] += flops - fl_k0
        if v4 and not all(bool(torch.isfinite(gg).all()) for gg in g):
            nonfinite = nf_report(opt, names, plist, g, k, "gradient at step %d" % k)
            hl.append((k, flops, float("nan"))); break
        xe = ye = sq = None
        if a["xsep"] and a["eta"] != "sched" and k >= 2:   # rev 4 xsep sequences, drawn here (same gsep stream as before: one
            xe, ye = ys.draw(min(a["jsub"], B), gsep)       # draw per step from step 2, when u exists) so ppool can read them
            if a["gain"] == "ppool":                        # v4: per-sequence gradients at theta_t on the xsep sequences (E1)
                pd_ = {kk: v.detach() for kk, v in zip(names, plist)}
                fq_ = lambda q_, xi, yi: ys.loss_fn(ys.fwd(q_, xi[None]), yi[None])
                Gq = vmap(grad(fq_), in_dims=(None, 0, 0))(pd_, xe, ye)
                sq = [Gq[kk].detach() for kk in names]
                flops += 3 * F_FWD * xe.shape[0] / B
                fparts["perseq"] += 3 * F_FWD * xe.shape[0] / B
        if a["gain"] == "ppool" and k >= 2 and sq is None:
            raise ValueError("gain=ppool needs xsep=1 and eta != sched (its noise reading is the xsep per-sequence variance)")
        opt.chi_now = a["xchi"] > 0 and k % a["xchi"] == 0     # v4 ppool: the chi^ shadow every xchi steps
        opt.k_now, opt.save_now = k, k in saveks               # MSEgap: the step (gain=sched's block); save step (B)
        fl_rot, chi_m = opt.direction(g, ga, gb, s, sa, sb, gold, sq)
        flops += fl_rot
        fparts["rot"] += fl_rot
        if a["trans"] == "exact":
            pold = [v.detach().clone() for v in plist]
        Rv, capped, extra = float("nan"), 0, {}
        if a["eta"] == "sched":
            eta = a["lr0"] * (1 - (k - 1) / K)
        elif opt.state[plist[0]]["u"] is None:
            eta = 0.0
        else:
            u = opt.us()
            mdot = 0.0 if (a["lean"] and a["xfit"]) else sum(float((opt.state[v]["mf"] * uu).sum()) for v, uu in zip(plist, u))
            if a["a1"] == "shrink":                       # v2 control: remove this reading's noise from m.u (M3 posterior)
                mdot += sum(opt.state[v].get("shr", 0.0) for v in plist)
            if a["xsep"]:                                 # rev 4: separate sequences, independent of every training batch
                pass                                      # (drawn above, before the direction; v4)
            else:
                xe, ye = (xnext(k) if a["xfit"] else (x, y))  # v2 xfit: the step's scale read on a batch independent of u
            p64 = {kk: v.detach().double() for kk, v in zip(names, plist)}
            u64 = {kk: uu.double() for kk, uu in zip(names, u)}
            line = a["eta"] == "line"
            zs, z1n = None, None
            fresh = a["edge"] == "R" and (Rst["k"] is None or (k - Rst["k"]) >= a["rint"])
            with torch.no_grad():
                if fresh:
                    if a["rsub"] >= B:
                        Rv, zR = root_R(p64, u64, xe, max(a["kR"], a["k"]) if line else a["kR"])
                        fs_ = series_flops(max(a["kR"], a["k"]) if line else a["kR"], xe.shape[0] / B if v4 else 1.0)
                        flops += fs_
                        fparts["series_x"] += fs_
                        if line:
                            zs = zR[:a["k"] + 1]
                        if a["kR2"]:                      # v4: the second order from the SAME series (kR2 + 1 coefficients)
                            Rv2 = rootR.radius(torch.stack(zR[:a["kR2"] + 1]))
                            nx2 = rootR.norms(torch.stack(zR))           # rho_fix: per-order norms (not squared), xsep set (union test)
                    else:
                        Rv, zR = root_R(p64, u64, xe[:a["rsub"]], a["kR"])
                        flops += series_flops(a["kR"], a["rsub"] / B)
                    Rst["k"], Rst["n1"] = k, float(zR[1].double().norm()) * (B / zR[1].shape[0]) ** 0.5
                    Rst["Rout"] = Rv * Rst["n1"] if math.isfinite(Rv) else float("inf")
                if cps and fresh:                         # v4 MSE: the cap's point set is the pool plus the xsep set
                    fp0 = flops
                    ns2P = pool_norms(p64, u64, XP[0], a["kR"])       # this step's pool norms (also used by pool_check)
                    flops += series_flops(a["kR"], XP[0].shape[0] / B)
                    fparts["pool"] += flops - fp0
                    k2 = a["kR2"] + 1
                    nu2 = _nadd(ns2P, nx2)                # the union's per-order norms (one series per set; rho_fix: not squared)
                    rr = torch.stack([z.double().pow(2).reshape(z.shape[0], -1).sum(1) for z in zR])   # (kR+1, nj) per row
                    rmin = [min(rootR.radius_from_norms(rr[:kk_, j].sqrt()) for j in range(rr.shape[1])) for kk_ in (k2, rr.shape[0])]
                    hx = seq_hashes(xe)
                    xin += sum(h_ in HP for h_ in hx)
                    capx = dict(rho24_b=Rv2, rho32_b=Rv, rho24_bmin=rmin[0], rho32_bmin=rmin[1],
                                rho24_po=rootR.radius_from_norms(ns2P[:k2]), rho32_po=rootR.radius_from_norms(ns2P),
                                xsep_in_pools=sum(h_ in HP for h_ in hx))
                    Rv2 = rootR.radius_from_norms(nu2[:k2])    # the cap's estimates: rho^_24, rho^_32 on pool + xsep
                    Rv = rootR.radius_from_norms(nu2)
                    capx["r_bp24"] = _rat(capx["rho24_b"], Rv2)
                    capx["r_bp32"] = _rat(capx["rho32_b"], Rv)
                if line and zs is None:
                    zs, _ = series.taylor(p64, u64, xe, a["k"])
                    flops += series_flops(a["k"])
            if a["eta"] == "jvp":
                nj = min(a["jsub"], xe.shape[0])              # v3 jsub: jvp on the first nj sequences of the fresh batch
                xj, yj = xe[:nj], ye[:nj]
                z_, dz_ = jvp(lambda q_: ys.fwd(q_, xj), ({kk: v.detach() for kk, v in zip(names, plist)},),
                              (dict(zip(names, u)),))
                flops += 3 * F_FWD * nj / B
                fparts["jvp"] += 3 * F_FWD * nj / B
                N_ = z_.shape[0] * z_.shape[1]
                if LOSS == "mse":
                    den = float((dz_ ** 2).sum()) / N_
                else:
                    pr_ = torch.softmax(z_, -1)
                    den = float(((pr_ * dz_ ** 2).sum(-1) - (pr_ * dz_).sum(-1) ** 2).sum()) / N_
                z1n = float(dz_.double().norm()) * (B / nj) ** 0.5   # scaled to the full batch, as Rst["n1"]
                if a["xfit"]:                             # xfit: fresh-batch a_1
                    a1h = float((resid0(z_, yj) * dz_).sum()) / N_   # same arithmetic as v2
                    if a["ashr"] and nj >= 2:             # v3 ashr: M3a / Theorem 12 shrink of the scalar a_1, prior mean 0
                        pr1 = (resid0(z_, yj) * dz_).sum(-1)   # (nj, T)
                        h_ = nj // 2
                        if a["ashr"] == 2:                # per-sequence spread: var of the mean of nj sequence contributions
                            cs_ = pr1.double().sum(-1) / pr1.shape[1]
                            s2_ = float(cs_.var(unbiased=True)) / nj
                        else:
                            s2_ = (float(pr1[:h_].mean()) - float(pr1[h_:2 * h_].mean())) ** 2 / 4
                        chi1 = min(max(1 - s2_ / max(a1h * a1h, 1e-300), 0.0), 1.0)
                        extra["chi1"] = chi1
                        a1h *= chi1
                    num = -a1h
                else:
                    num = -mdot
            else:
                z1n = float(zs[1].norm())
            if a["edge"] != "R":
                Rv = float("inf")
            elif not fresh:                               # v2 rint: carried cap, output-space radius / |z_1(u)|
                Rv = Rst["Rout"] / max(z1n, 1e-300)
            top = a["rcap"] * Rv if math.isfinite(Rv) else float("inf")
            dec = (1 - (k - 1) / K) if a["decay"] else 1.0
            if a["eta"] == "jvp":
                es = num / den if den > 0 else 0.0
                eta = a["c"] * es * dec
                eta_star = eta                            # v4 log: O4's eta* (xsep), before the cap
                if v4 and not math.isfinite(eta):         # a non-finite scale: stop (E10 item 5; possible bug)
                    nonfinite = nf_report(opt, names, plist, g, k, "scale eta* at step %d (num %r, den %r)" % (k, num, den))
                    hl.append((k, flops, float("nan"))); break
                if (abs(eta) > top) if a["cap2"] else (eta > top):   # v4 cap2: two-sided, |eta| < rho(u) whatever the sign
                    capped = 1
                    if a["cap2"]:
                        eta = math.copysign(top, eta)     # "cap-set (at 0.999 rho^_32)"
                    elif a["beyond"] == "real":           # v2 (theory admin c): real loss beyond R, no cap
                        cands = [top * (eta / top) ** (i / 4) for i in range(5)]
                        with torch.no_grad():
                            lv = [float(ys.loss_fn(ys.fwd({kk: (v + e_ * uu).detach() for kk, v, uu in zip(names, plist, u)}, xe), ye))
                                  for e_ in cands]
                        flops += 5 * F_FWD
                        eta = cands[min(range(5), key=lambda i: lv[i])]
                    else:
                        eta = top
                if a["edge"] == "ratio" and eta != 0:      # worker 2: edge where the order-1 model fails (one forward per check)
                    with torch.no_grad():
                        L0_ = float(ys.loss_fn(z_, yj))
                        nb_ = 0
                        while True:
                            Lm_ = float(ys.loss_fn(z_ + eta * dz_, yj))
                            Lr_ = float(ys.loss_fn(ys.fwd({kk: (v + eta * uu).detach() for kk, v, uu in zip(names, plist, u)}, xj), yj))
                            flops += F_FWD * nj / B
                            err_ = abs(Lr_ - Lm_) / max(abs(Lm_ - L0_), 1e-30) if math.isfinite(Lr_) else float("inf")
                            if err_ <= a["etol"]:
                                break
                            if nb_ >= a["nback"]:
                                eta = 0.0
                                break
                            eta *= 0.5
                            nb_ += 1
                            capped = 1
                        extra["nback"] = nb_
                        extra["merr"] = err_
            else:
                with torch.no_grad():
                    ah, chij, dl = line_terms(zs, ye, mdot)
                    if a["xfit"]:                         # fresh batch: its raw residual is unbiased for these points
                        dl = [0.0] * len(dl)
                    elif a["aj"] == "batch":
                        dl = [dl[0]] + [0.0] * (len(dl) - 1)
                    if not math.isfinite(top):
                        top = 1e3
                    eta, phi_e, nphi = line_min(zs, ye, dl, top, a["ngrid"])
                    flops += nphi * (a["k"] + 5) * B * T * O
                    capped = int(eta > 0.98 * top)
                    eta *= dec
                    extra = dict(chij=chij, ah=ah, phi=phi_e)
            if v4:                                        # per-step record (E10 item 5; contract "Logging, every step")
                rec = dict(eta_star=eta_star, eta=eta, top=top, rho24=Rv2, rho32=Rv,
                           bind24=int(abs(eta_star) >= a["rcap"] * Rv2), bind32=int(abs(eta_star) >= a["rcap"] * Rv),
                           capped=capped, left24=int(abs(eta) >= Rv2), left32=int(abs(eta) >= Rv))
                if cps:                                   # v4 MSE: the batch-only readout (never used) and the 1024 check
                    rec.update(capx)
                    tb_ = a["rcap"] * capx["rho32_b"] if math.isfinite(capx["rho32_b"]) else float("inf")
                    rec["eta_b"] = math.copysign(min(abs(eta_star), tb_), eta_star)   # the step OH1 v4's batch cap would take
                    rec["bind24_b"] = int(abs(eta_star) >= a["rcap"] * capx["rho24_b"])
                    rec["bind32_b"] = int(abs(eta_star) >= a["rcap"] * capx["rho32_b"])
                    rec["left24_b"], rec["left32_b"] = int(abs(eta) >= capx["rho24_b"]), int(abs(eta) >= capx["rho32_b"])
                    if k % a["p1k"] == 0:
                        fp0 = flops
                        ns2K = pool_norms(p64, u64, X1K[0], a["kR"])
                        flops += series_flops(a["kR"], X1K[0].shape[0] / B)
                        fparts["chk1k"] += flops - fp0
                        nuK = _nadd(ns2K, nx2)                # rho_fix: norms, not squared
                        k2 = a["kR2"] + 1
                        c1k = dict(rho24_1k=rootR.radius_from_norms(nuK[:k2]), rho32_1k=rootR.radius_from_norms(nuK),
                                   rho24_1kp=rootR.radius_from_norms(ns2K[:k2]),
                                   rho32_1kp=rootR.radius_from_norms(ns2K))
                        c1k["r_2561k24"] = _rat(Rv2, c1k["rho24_1k"])
                        c1k["r_2561k32"] = _rat(Rv, c1k["rho32_1k"])
                        c1k["psize_bad"] = int(not (c1k["r_2561k24"] <= 2.0 and c1k["r_2561k32"] <= 2.0))   # nan counts as bad
                        c1k["left24_1k"], c1k["left32_1k"] = int(abs(eta) >= c1k["rho24_1k"]), int(abs(eta) >= c1k["rho32_1k"])
                        rec.update(c1k)
                        ncheck += 1
                        nbad1k += c1k["psize_bad"]
                if a["pchk"] and k % a["pchk"] == 0:      # the same on the fixed npool-sequence pool; then the late readout
                    fp0 = flops
                    pc = pool_check(p64, u64, names, plist, u, XP, a, nx2, ns2P if cps else None)
                    flops += pc.pop("_flops")
                    fparts["pool"] += flops - fp0
                    rec.update(pc)
                    rec["left24_p"], rec["left32_p"] = int(abs(eta) >= pc["rho24_p"]), int(abs(eta) >= pc["rho32_p"])
                    rec["bind24_p"] = int(abs(eta_star) >= a["rcap"] * pc["rho24_p"])
                    rec["bind32_p"] = int(abs(eta_star) >= a["rcap"] * pc["rho32_p"])
                    if a["late"]:
                        fl0 = flops
                        lr_ = late_readout(names, plist, u, XP, eta, a, pc["rho24_u"], pc["rho32_u"])
                        flops += lr_.pop("_flops")
                        fparts["late"] += flops - fl0
                        rec.update(lr_)
            if chk and k % chk == 0:                      # debug readouts
                with torch.no_grad():
                    R24, zc = root_R(p64, u64, x, 24)
                    R12 = rootR.radius(torch.stack(zc[:13]))
                h0 = ys.held({kk: v.detach() for kk, v in zip(names, plist)})
                meas = ys.held({kk: (v + eta * uu).detach() for kk, v, uu in zip(names, plist, u)}) - h0
                print("  CHK k=%d R used %.4g (%s) | fresh R24 %.4g R12 %.4g (R12/R24 %.3f) | eta %.4g capped %d | held change %.4g"
                      % (k, Rv, "fresh" if fresh else "carried %d steps" % (k - Rst["k"]), R24, R12, R12 / R24, eta, capped, meas),
                      flush=True)
                if line and not a["xfit"]:
                    dl_old = [dl[0]] + [0.0] * (len(dl) - 1)
                    eo, po, _ = line_min(zs, ye, dl_old, top, a["ngrid"])
                    _, _, dl_new = line_terms(zs, ye, mdot)
                    en, pn, _ = line_min(zs, ye, dl_new, top, a["ngrid"])
                    mm = lambda e_: ys.held({kk: (v + e_ * uu).detach() for kk, v, uu in zip(names, plist, u)}) - h0
                    print("  CHK k=%d old: eta %.4g pred %.4g meas %.4g | fixed: eta %.4g pred %.4g meas %.4g" % (
                        k, eo, po, mm(eo), en, pn, mm(en)), flush=True)
        if opt.save_now:                                  # MSEgap save (B): the state before step k is applied (read-only copies)
            if not os.path.exists(os.path.join(sdir, "pools.pt")):
                torch.save(dict(seed=ys.SEED, xp=XP[0].cpu(), yp=XP[1].cpu(), x1k=X1K[0].cpu(), y1k=X1K[1].cpu(),
                                hash_pool=pools["pool"]["hashlist_md5"], hash_check=pools["check"]["hashlist_md5"],
                                seed_pool=pools["pool"]["seed"], seed_check=pools["check"]["seed"]), os.path.join(sdir, "pools.pt"))
            sp_, sm_ = save_state(sdir, k, names, plist, opt, u, xe, ye, dict(
                eta_star=eta_star, eta=eta, top=top, rho24=Rv2, rho32=Rv, capped=capped, rcap=a["rcap"], kR=a["kR"], kR2=a["kR2"],
                jsub=a["jsub"], g_shadow=1.0 - a["b1"]))
            msg["shadow"]["flops_not_in_run"] += sum(rot_flops(v.shape) for v in plist if v.dim() == 2)   # u_c's projection
            msg["saves"].append(dict(k=k, path=sp_, md5=sm_))
            print("SAVE k=%d %s md5 %s" % (k, sp_, sm_), flush=True)
            opt.savebuf = {}
            for v in plist:
                opt.state[v].pop("u_c", None)
        nstep += 1
        ncap += capped
        opt.apply(eta)
        if v4:
            if k == 1 or opt.state[plist[0]]["u"] is None:   # SOAP's skipped first step: no move, nothing read
                rec = dict(eta_star=float("nan"), eta=0.0, top=float("nan"), rho24=float("nan"), rho32=float("nan"), bind24=0,
                           bind32=0, capped=0, left24=0, left32=0)
            left = [kk for kk in ("left24", "left32", "left24_p", "left32_p", "left24_b", "left32_b", "left24_1k", "left32_1k")
                    if rec.get(kk)]                  # capset=pool: also the batch-only and 1024 estimates (conservative)
            rec["cls"] = "L" if left else "U"       # L: "left the estimate" (|eta| >= a rho^); U: "unclassified: inside the
            rec["k"], rec["Lb"] = k, (sum(Lb) / len(Lb) if Lb else float("nan"))   # root-test estimates at K = 24/32 on <set>"
            ew_ = "Snu_bar" if a["gain"] == "ppool" else ("nu2" if a["gain"] in ("pool", "sched") else None)   # const: one common weight
            gw_ = [(opt.glog[i].get("g", float("nan")), opt.glog[i].get(ew_, float("nan")) if ew_ else 1.0) for i in sorted(opt.glog)]
            if ew_ == "Snu_bar" and not any(math.isfinite(e_) for _, e_ in gw_):    # first gain step (empty window): weight by
                gw_ = [(opt.glog[i]["g"], opt.glog[i]["nu2"]) for i in sorted(opt.glog)]   # the step's own sum nu^2 (log only)
            gw_ = [(g_, e_) for g_, e_ in gw_ if math.isfinite(g_) and math.isfinite(e_)]
            rec["g_ew"] = sum(g_ * e_ for g_, e_ in gw_) / sum(e_ for _, e_ in gw_) if gw_ and sum(e_ for _, e_ in gw_) > 0 \
                else float("nan")                    # energy-weighted aggregate gain (by the window's sum nu^2; F5's pooled ratio)
            rec["flops"] = flops
            gf_names = GF_PP if a["gain"] == "ppool" else (GF_POOL if a["gain"] == "pool" else (GF_SCHED if a["gain"] == "sched" else GF_CONST))
            rec["gain"] = {names[i]: [opt.glog[i].get(f_, float("nan")) for f_ in gf_names] for i in sorted(opt.glog)}
            if a["gain"] == "ppool":
                rec["kap_dirs"] = {names[i]: opt.glog[i].get("kap_dirs", []) for i in sorted(opt.glog)}
            steps.append(rec)
            if sprint:
                print("  step k=%d eta* %.4g eta %.4g rho24 %.4g rho32 %.4g bind %d/%d cls %s g_ew %.4g%s" % (
                    k, rec["eta_star"], rec["eta"], rec["rho24"], rec["rho32"], rec["bind24"], rec["bind32"], rec["cls"],
                    rec["g_ew"], (" | pool rho24 %.4g rho32 %.4g eta*_p %.4g" % (rec["rho24_p"], rec["rho32_p"], rec["eta_star_p"])
                                  if "rho24_p" in rec else "")), flush=True)
                if cps and "rho32_b" in rec:
                    print("  capset k=%d rho32 pool+xsep %.4g batch %.4g (batch/pool %.3g) bmin %.4g pool-only %.4g ; eta_b %.4g bind32_b %d%s"
                          % (k, rec["rho32"], rec["rho32_b"], rec["r_bp32"], rec["rho32_bmin"], rec["rho32_po"], rec["eta_b"],
                             rec["bind32_b"], (" | 1024: rho32 %.4g ratio256/1024 %.3g/%.3g (24/32) flag %d" % (
                                 rec["rho32_1k"], rec["r_2561k24"], rec["r_2561k32"], rec["psize_bad"]) if "rho32_1k" in rec else "")),
                          flush=True)
            bad_ = [nm for nm, v in zip(names, plist) if not bool(torch.isfinite(v).all())]
            if bad_ or not math.isfinite(eta):       # stop: name the first non-finite tensor (E10 item 5, class (i); possible bug)
                nonfinite = nf_report(opt, names, plist, g, k, "parameters after step %d" % k)
                hl.append((k, flops, float("nan"))); break
        if k % EVAL == 0:
            h = ys.held({kk: v.detach() for kk, v in zip(names, plist)})
            hl.append((k, flops, h))
            if v4:
                diag.append(dict(k=k, eta=eta, chi=chi_m, rho_hat_rt=Rv, capped=ncap, **extra))   # rho^_kR, the ESTIMATE (not R)
                kk0 = [h_ for k_, _, h_ in hl if k_ == k - a["rise"]]
                if kk0 and h > kk0[0] and all(r_["cls"] == "U" for r_ in steps if k - a["rise"] < r_["k"] <= k):
                    rises.append(dict(k0=k - a["rise"], k1=k, h0=kk0[0], h1=h,
                                      label="(i) unclassified as to R: held-out rise over %d steps, every step inside the "
                                            "root-test estimates" % a["rise"]))
            else:
                diag.append(dict(k=k, eta=eta, chi=chi_m, R=Rv, capped=ncap, **extra))
            if E("YDBG", ""):
                print("  dbg k=%d held/floor %.4f eta %.4g R %.4g capped %d/%d chi %.3g %s" % (
                    k, h / ys.FLOOR, eta, Rv, ncap, nstep, chi_m,
                    ("chi_j " + " ".join("%.3f" % c_ for c_ in extra["chij"])) if "chij" in extra else
                    ("chi1 %.3f" % extra["chi1"] if "chi1" in extra else "") +
                    (" nback %d merr %.3g" % (extra["nback"], extra["merr"]) if "nback" in extra else "")), flush=True)
            if not math.isfinite(h):
                if v4 and nonfinite is None:
                    nonfinite = nf_report(opt, names, plist, g, k, "held-out loss after step %d" % k)
                break
        if a["kstop"] and k >= a["kstop"]:               # MSEgap B: replay to kstop of the K-step run
            break
    if DEV == "cuda":
        torch.cuda.synchronize()
    info = dict(seconds=time.time() - tsec, steps=nstep, capped=ncap)
    if msg is not None:
        info["msegap"] = msg
    if v4:
        info.update(h_init=h_init, steps_log=steps, nonfinite=nonfinite, rises=rises, flops_parts=fparts, mem_diag=mem_diag,
                    schema=dict(step=STEP_F, pool=POOL_F, late=LATE_F,
                                gain=GF_PP if a["gain"] == "ppool" else (GF_POOL if a["gain"] == "pool" else (GF_SCHED if a["gain"] == "sched" else GF_CONST)),
                                tensors=names, shapes=[list(v.shape) for v in plist], F_FWD=F_FWD,
                                labels=dict(rho="root-test ESTIMATE along u (rootR.py, finite K; xsep set of %d sequences; _p: the "
                                                "fixed %d-sequence pool; _u: pool plus xsep); never R" % (min(a["jsub"], B), a["npool"]),
                                            cap="eta = sign(eta*) min(|eta*|, %g rho^_%d): cap-set (at %g rho^_%d) when capped=1; "
                                                "a labelled numerical guard on the estimate" % (a["rcap"], a["kR"], a["rcap"], a["kR"]),
                                            cls="L = left the estimate (|eta| >= a logged rho^); U = unclassified: inside the "
                                                "root-test estimates at K = %d/%d on the xsep set (and the pool on check steps). "
                                                "Never 'inside R' (E10 item 5)" % (a["kR2"], a["kR"]),
                                            gain="window fields from steps t-T..t-1 (before step t's readings); reading fields are "
                                                 "step t's own, entered after g_t was used; N_eff, kap_u, chi^ and pi1 are "
                                                 "ESTIMATES (plug-in), never the theory's quantities",
                                            late="line optimum on 25 points in [-top, top] (top = %g rho^_u at each order) on the "
                                                 "pool; a one-direction stand-in, not the room in R and not the best step; "
                                                 "edge24/32 = 1: cap-set" % a["rcap"])))
    if cps:                                                  # v4 MSE leg: the cap's point set, the pools, the 1024 checks
        bp = [r_ for r_ in steps if math.isfinite(r_.get("r_bp32", float("nan")))]
        info.update(capset=dict(
            pools=pools, xsep_in_pools=xin, checks=ncheck, checks_bad=nbad1k,
            pool_size="pool size not sufficient" if nbad1k else "256 pool within 2x of the 1024 pool at every check",
            n_bp=len(bp)))
        info["schema"].update(capset=CAP_F, check1k=K1_F)
        info["schema"]["labels"].update(
            rho="root-test ESTIMATE along u (rootR.py, finite K); rho24/rho32 (the cap's): the fixed %d-sequence held-out pool plus "
                "the xsep set of %d sequences (union of per-order squared norms, one series per set); _b: the xsep set alone (OH1 v4's "
                "batch cap; logged, never used); _bmin: the minimum of the per-row root tests on the xsep rows; _po and _p: the pool "
                "alone; _u: pool plus xsep (= the cap's); _1k: the %d-sequence check pool plus xsep, _1kp: that pool alone; never R"
                % (a["npool"], min(a["jsub"], B), a["n1k"]),
            capset="capset=pool: the pool is a stand-in for the data's inputs (BEST_STEP L40, §2); only its inputs enter, never "
                   "its targets; the batch / pool and 256 / 1024 ratios are spreads between estimates, not error bounds",
            cls="L = left the estimate (|eta| >= a logged rho^: the union's, the batch-only, the pool's on check steps, the 1024 "
                "union's on check steps); U = unclassified: inside the root-test estimates at K = %d/%d on those sets. Never "
                "'inside R' (E10 item 5)" % (a["kR2"], a["kR"]),
            psize="every %d steps: r_2561k = rho^(256 + xsep) / rho^(1024 + xsep) at each order; psize_bad = 1 when either is "
                  "> 2 (factor 2, owner cd6af47) or undefined: the run's reading is then 'conditional on pool size not sufficient'"
                  % a["p1k"])
    return hl, diag, mem, info


def main():
    K = int(sys.argv[1])
    pool = bso.make_pool(K)
    P = sum(v.numel() for v in ys.init(ys.SEED).values())
    print("SETTINGS oh1 ; loss=%s seed=%d T=%d O=%d D=%d blocks=%d B=%d K=%d ; weights %d ; floor %.4f ; F %.3g ; dev %s"
          % (LOSS, ys.SEED, T, O, D, NB, B, K, P, ys.FLOOR, F_FWD, DEV), flush=True)
    arms = json.loads(E("YARMS", "[{}]"))
    out = E("YOUT", "")
    res = []
    for arm in arms:
        label = " ".join("%s=%s" % (kk, vv) for kk, vv in arm.items())
        t0 = time.time()
        if arm.get("opt") == "soap":
            hl, diag, mem = bso.run_soap(arm, K, pool, label)
            if DEV == "cuda":
                torch.cuda.synchronize()
            info = dict(seconds=time.time() - t0, steps=K, capped=0)
        else:
            hl, diag, mem, info = run_oh1(arm, K, pool, label)
        end = sum(h for _, _, h in hl[-3:]) / max(len(hl[-3:]), 1) / ys.FLOOR if hl else float("nan")
        print("ARM %-80s : end/floor %.4f ; flops %.3g ; state %dP ; %.1fs per 100 steps ; capped %d/%d  [%.0fs]" % (
            label, end, hl[-1][1] if hl else 0, mem, 100 * info["seconds"] / max(info["steps"], 1), info["capped"],
            info["steps"], time.time() - T0), flush=True)
        if "steps_log" in info:                            # v4 summary line (counts over the logged steps; F in units of F_FWD)
            sl = info["steps_log"]
            ns_ = max(len(sl), 1)
            print("V4 bind32 %d bind24 %d of %d steps (cap-set at %g rho^_32) ; class L %d U %d ; nonfinite %s ; rises %d ; "
                  "F/step %.1f (parts/step: %s) ; state %dP + %dP diagnostic" % (
                      sum(r_["bind32"] for r_ in sl), sum(r_["bind24"] for r_ in sl), len(sl), dict(ARM0, **arm)["rcap"],
                      sum(r_["cls"] == "L" for r_ in sl), sum(r_["cls"] == "U" for r_ in sl),
                      info["nonfinite"]["first"] if info["nonfinite"] else "none", len(info["rises"]),
                      (sl[-1]["flops"] if sl else 0) / F_FWD / ns_,
                      " ".join("%s %.1f" % (k_, v_ / F_FWD / ns_) for k_, v_ in info["flops_parts"].items()), mem, info["mem_diag"]),
                  flush=True)
        if "capset" in info:                               # v4 MSE leg: batch / pool rho^ by phase, binds, the 1024 checks
            cs = info["capset"]
            for lo_, hi_ in ((1, 100), (100, 300), (300, 10 ** 9)):
                ph = [r_ for r_ in info["steps_log"] if lo_ < r_["k"] <= hi_ and "r_bp32" in r_]
                for o_ in (24, 32):
                    v_ = sorted(r_["r_bp%d" % o_] for r_ in ph if r_["r_bp%d" % o_] == r_["r_bp%d" % o_])
                    print("CAPSET phase %d<k<=%s order %d: steps %d ; batch/pool rho^ median %.4g max %.4g, >2 on %d (%.3f) ; "
                          "bind (pool cap) %d ; bind (batch cap, not used) %d" % (
                              lo_, hi_ if hi_ < 10 ** 9 else "K", o_, len(ph), v_[len(v_) // 2] if v_ else float("nan"),
                              v_[-1] if v_ else float("nan"), sum(x_ > 2 for x_ in v_), sum(x_ > 2 for x_ in v_) / max(len(v_), 1),
                              sum(r_["bind%d" % o_] for r_ in ph), sum(r_["bind%d_b" % o_] for r_ in ph)), flush=True)
            for r_ in info["steps_log"]:
                if "rho32_1k" in r_:
                    print("CAPSET 1024 check k=%d: rho^ 256+xsep / 1024+xsep = %.4g (24) %.4g (32) ; flag %d" % (
                        r_["k"], r_["r_2561k24"], r_["r_2561k32"], r_["psize_bad"]), flush=True)
            print("CAPSET checks %d, over 2x %d: %s ; xsep rows found in a pool %d ; pools: %s" % (
                cs["checks"], cs["checks_bad"], cs["pool_size"], cs["xsep_in_pools"],
                " ".join("%s seed %d redrawn %d hashlist %s" % (r_["label"], r_["seed"], r_["redrawn"], r_["hashlist_md5"])
                         for r_ in (cs["pools"]["pool"], cs["pools"]["check"]))), flush=True)
        res.append(dict(arm=arm, hl=hl, diag=diag, mem=mem, end=end, info=info))
        if out:
            with open(out + ".tmp", "w") as fh:            # rev 6 F8: atomic write (a reader never sees a partial file)
                json.dump(dict(floor=ys.FLOOR, P=P, F=F_FWD, B=B, res=res), fh)
            os.replace(out + ".tmp", out)
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
