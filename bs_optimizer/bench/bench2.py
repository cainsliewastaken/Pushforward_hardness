#!/usr/bin/env python
"""bench2.py -- BENCH2 harness: one training line of a published reference optimizer on one of three problems.

Contract: active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md (signed 638d3571, CARRY 518fcac2);
spec 2026-11-30_1620_active-admin_BENCH2-harness-spec.md (57a2c52c); rulings rev 2 2026-11-30_1651_..._rulings-rev2.md (c86f462b).
Data are read only from $SCRATCH/training_data (never written).  Outputs only where YOUT / YSAVE point.

Problems (env YPROB):
  cls  CIFAR-100: conv 3->32->64->128 (3x3, padding 1), each followed by exact GELU (erf form x Phi(x), approximate='none')
       and 2x2 average pooling; global average pool; linear 128->100; biases; no BatchNorm, no LayerNorm.  106 148 weights.
       Train: the 50k train images, batches of 128 from seeded per-epoch permutations; per-channel mean/std from the train
       images (printed); no augmentation.  Held-out: 2000 test images fixed by seed 31002.  Loss CE; metric held-out CE and
       accuracy at K.
  lm   FineWeb-Edu (GPT-2 tokens, uint16, memmapped read only): the yardstick family (yardstick_seq.py L9-10) scaled: tied
       embedding/read-out V 50257 x D 128, learned position embedding, 4 blocks of [single-head causal attention, tanh MLP
       4D], parameter-free LayerNorm before each sub-block and the read-out; no read-out bias.  7 238 272 weights.  Train: 32
       windows of 128 (+1 target) tokens at seeded random offsets of train.bin.  Held-out: 256 windows of test.bin, offsets
       fixed by seed 31021.  Loss next-token CE; metric held-out CE in nats/token at K.
  dyn  KS with variable coefficients (1d_KS_var/KS_var_1024.h5; the file's train/val/test trajectory split): one-step map
       (u_t, lam_t) -> u_{t+1}, 5 periodic 1-D conv layers 4->32, 32->32 x3, 32->1, kernel 5, tanh between layers, biases;
       every kernel stored as a 2-D parameter (out, in*5), viewed to (out, in, 5) in the forward (muon.py docstring L56-58
       conv view; the same parametrisation for every optimizer).  16 289 weights.  u scaled by s_u = std of u over all train
       trajectories and frames (printed); lam mapped by (lam - 1)/0.5 (file attr lam_range [0.5, 1.5]).  Train pairs (t, t+1)
       of one train trajectory, t uniform in 0..848, B 64.  Held-out: 512 pairs, 128 per test trajectory, t drawn without
       replacement from 0..848 (seed 31003).  Loss MSE (mean over samples and grid points); metric held-out MSE / Var(u_{t+1}
       - u_t) over the held-out pairs (scale-free), with its SE over the 512 pairs at END.
Optimizers (env YOPT), published and unmodified, weight decay 0 everywhere, no clipping, linear decay of every rate to 0 over K:
  soap  soap.py (md5 d90c23e2...) class SOAP: betas (0.9, 0.95) (F1c's), weight_decay 0, precondition_frequency 10, the rest
        the class defaults (eps 1e-8, max_precond_dim 10000, merge_dims False, precondition_1d False, normalize_grads False,
        correct_bias True).
  adam  torch.optim.Adam: betas (0.9, 0.999), eps 1e-8, weight_decay 0.
  muon  muon.py (md5 94073fa1...) class SingleDeviceMuonWithAuxAdam: Muon group lr = YLR, momentum 0.95, weight_decay 0
        (Nesterov and ns_steps 5 fixed in muon_update); aux Adam group lr = M_AUX, betas (0.8, 0.95), eps 1e-10 (MF3),
        weight_decay 0.  Split per problem (rev 2 L19): hidden weight matrices / conv kernels to Muon, the rest to aux.
Flops (bso.py's convention): matrix products only, 2 flops per multiply-add; F = one forward of the batch; per step 3F, plus
  SOAP's 4 rotations per step and its refresh (10 d^3 per preconditioned side at step 1, 4 d^3 every 10 steps), plus Muon's
  Newton-Schulz products; elementwise optimizer arithmetic and evaluations are not counted.  As in bso.py, SOAP's per-step
  factor update (one tensordot per preconditioned side, 2 d N, = 25% of the counted rotation term) is not counted and SOAP's
  first step (basis initialisation only) is counted as a full step; every flop line of a SOAP run says so (code audit fix 2).
Env: YDEV (required: cpu|cuda, equal to the device used), YPROB, YOPT, YLR, M_AUX (muon), YSEED (5), YK (1000), YEVAL (50),
  YOUT (result json), YSAVE (directory: saves weights and optimizer state at YSAVE_STEPS, default 15% and 50% of K).
  Smoke/debug only (printed as NONSTANDARD): YB, YHO, YT (lm window).  OMP_NUM_THREADS sets torch's CPU threads.
"""
import hashlib
import json
import math
import os
import pickle
import sys
import time

os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")      # deterministic cuBLAS (needed by use_deterministic_algorithms)
import numpy as np  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as Fn  # noqa: E402

T0 = time.time()
E = lambda n, d: os.environ.get(n, d)
DEV = "cuda" if torch.cuda.is_available() else "cpu"
if E("YDEV", "") != DEV:                                         # device pinning (SWARM_SETUP 2c): YDEV is required
    sys.exit("ABORT: bench2 needs YDEV (cpu or cuda) equal to the device in use (%s); got '%s'" % (DEV, E("YDEV", "")))
if E("OMP_NUM_THREADS", ""):
    torch.set_num_threads(int(E("OMP_NUM_THREADS", "4")))         # ruling #8: thread count read from OMP_NUM_THREADS
torch.backends.cudnn.deterministic = True
torch.backends.cudnn.benchmark = False
torch.backends.cudnn.allow_tf32 = False                           # full fp32 (no TF32) in convolutions and matmuls
torch.backends.cuda.matmul.allow_tf32 = False
torch.use_deterministic_algorithms(True)

DATA = os.path.join(os.environ["SCRATCH"], "training_data")
SOAP_DIR = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap")
MUON_DIR = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/muon")
SOAP_MD5, MUON_MD5 = "d90c23e2042f506e7f6919e286a5982f", "94073fa1508c12445c0ffe369281d84b"
SOAP_KW = dict(betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)   # F1c's constructor settings (rulings W1)
ADAM_KW = dict(betas=(0.9, 0.999), eps=1e-8, weight_decay=0.0)                   # AF3
MUON_MOMENTUM, AUX_BETAS, AUX_EPS = 0.95, (0.8, 0.95), 1e-10                     # MF3 (muon.py L238; example L159)
MAX_PRECOND_DIM = 10000                                                          # soap.py default (L56), not passed

PROB, OPT = E("YPROB", ""), E("YOPT", "")
if PROB not in ("cls", "lm", "dyn") or OPT not in ("soap", "adam", "muon"):
    sys.exit("ABORT: YPROB must be cls|lm|dyn and YOPT soap|adam|muon (got %r, %r)" % (PROB, OPT))
SEED, K, EVAL = int(E("YSEED", "5")), int(E("YK", "1000")), int(E("YEVAL", "50"))
LR = float(E("YLR", "0"))
AUX = float(E("M_AUX", "0")) if OPT == "muon" else None
if not LR > 0 or (OPT == "muon" and not AUX > 0):
    sys.exit("ABORT: YLR (and M_AUX for muon) must be positive rates")
STD = dict(cls=dict(B=128, HO=2000), lm=dict(B=32, HO=256, T=128), dyn=dict(B=64, HO=512))[PROB]
NONSTD = [n for n, k in (("YB", "B"), ("YHO", "HO"), ("YT", "T")) if E(n, "") and k in STD and int(E(n, "")) != STD[k]]
B = int(E("YB", STD["B"]))
HO = int(E("YHO", STD["HO"]))
HOSEED = dict(cls=31002, lm=31021, dyn=31003)[PROB]


def md5f(path, chunk=1 << 24):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def gen(seed):
    return torch.Generator().manual_seed(seed)        # CPU generators: indices and initial weights do not depend on the device


def rnd(g, *shape):
    """initial weights: N(0, 1/fan_in), fan_in = product of all dims but the first (the yardstick's r(); disclosed)"""
    return torch.randn(*shape, generator=g) / math.sqrt(int(np.prod(shape[1:])))


# ================================================================ problems
DATAFILES = {}                     # path -> md5, or "size=<bytes> mtime=<epoch>" for fineweb train.bin (1.5 GB)
PROBINFO = {}                      # problem constants printed in SETTINGS

if PROB == "cls":
    CD = os.path.join(DATA, "cifar100/cifar-100-python")
    for n in ("train", "test", "meta"):
        DATAFILES[os.path.join(CD, n)] = md5f(os.path.join(CD, n))
    with open(os.path.join(CD, "train"), "rb") as f:
        tr = pickle.load(f, encoding="bytes")
    with open(os.path.join(CD, "test"), "rb") as f:
        te = pickle.load(f, encoding="bytes")
    xtr = np.asarray(tr[b"data"], dtype=np.uint8).reshape(-1, 3, 32, 32)
    xte = np.asarray(te[b"data"], dtype=np.uint8).reshape(-1, 3, 32, 32)
    assert xtr.shape[0] == 50000 and xte.shape[0] == 10000
    CMEAN = xtr.astype(np.float64).mean((0, 2, 3)) / 255.0
    CSTD = xtr.astype(np.float64).std((0, 2, 3)) / 255.0           # per channel, population std over all train pixels
    PROBINFO.update(channel_mean=[round(float(v), 6) for v in CMEAN], channel_std=[round(float(v), 6) for v in CSTD])
    nrm = lambda a: ((torch.from_numpy(a).double() / 255.0 - torch.tensor(CMEAN).view(1, 3, 1, 1))
                     / torch.tensor(CSTD).view(1, 3, 1, 1)).float()
    XTR, YTR = nrm(xtr).to(DEV), torch.tensor(tr[b"fine_labels"], dtype=torch.long).to(DEV)
    hoi = torch.randperm(10000, generator=gen(HOSEED))[:HO]
    XH, YH = nrm(xte[hoi.numpy()]).to(DEV), torch.tensor(te[b"fine_labels"], dtype=torch.long)[hoi].to(DEV)
    PROBINFO.update(heldout="%d of the 10000 test images, torch.randperm(10000, seed %d)[:%d]" % (HO, HOSEED, HO),
                    heldout_idx_md5=hashlib.md5(hoi.numpy().astype(np.int64).tobytes()).hexdigest())

    def init(seed):
        g = gen(seed)
        p = {}
        for n, (o, i) in (("c1", (32, 3)), ("c2", (64, 32)), ("c3", (128, 64))):
            p[n], p[n + "b"] = rnd(g, o, i, 3, 3), torch.zeros(o)
        p["head"], p["hb"] = rnd(g, 100, 128), torch.zeros(100)
        return p

    def fwd(p, x):
        h = x
        for n in ("c1", "c2", "c3"):
            h = Fn.avg_pool2d(Fn.gelu(Fn.conv2d(h, p[n], p[n + "b"], padding=1), approximate="none"), 2)
        return h.mean((2, 3)) @ p["head"].T + p["hb"]                # global average pool, then the linear read-out

    def loss_fn(z, y):
        return Fn.cross_entropy(z, y)

    F_FWD = B * (2 * 32 * 3 * 9 * 32 * 32 + 2 * 64 * 32 * 9 * 16 * 16 + 2 * 128 * 64 * 9 * 8 * 8 + 2 * 128 * 100)
    MUON_NAMES = ("c2", "c3")                                         # hidden conv kernels (4-D; muon.py L37 flattens them)

    def batches(seed):
        g = gen(1000000 + seed)
        idx = torch.cat([torch.randperm(50000, generator=g) for _ in range(K * B // 50000 + 1)])[:K * B]
        for k in range(K):
            j = idx[k * B:(k + 1) * B].to(DEV)
            yield XTR[j], YTR[j]

    @torch.no_grad()
    def held(p):
        ce, acc = 0.0, 0
        for a in range(0, HO, 500):
            z = fwd(p, XH[a:a + 500])
            ce += float(Fn.cross_entropy(z, YH[a:a + 500], reduction="sum"))
            acc += int((z.argmax(1) == YH[a:a + 500]).sum())
        return ce / HO, dict(acc=acc / HO)

elif PROB == "lm":
    LD = os.path.join(DATA, "fineweb_edu/gpt2")
    V, D, NB = 50257, 128, 4
    T = int(E("YT", STD["T"]))
    trp, tep = os.path.join(LD, "train.bin"), os.path.join(LD, "test.bin")
    st = os.stat(trp)
    DATAFILES[trp] = "size=%d mtime=%d" % (st.st_size, int(st.st_mtime))
    DATAFILES[tep] = md5f(tep)
    DATAFILES[os.path.join(LD, "meta.json")] = md5f(os.path.join(LD, "meta.json"))
    meta = json.load(open(os.path.join(LD, "meta.json")))
    TRN, TEN = np.memmap(trp, dtype=np.uint16, mode="r"), np.memmap(tep, dtype=np.uint16, mode="r")
    assert TRN.shape[0] == meta["train_tokens"] and TEN.shape[0] == meta["test_tokens"], (TRN.shape, TEN.shape)
    ho_off = torch.randint(0, TEN.shape[0] - T, (HO,), generator=gen(HOSEED)).numpy()
    XHO = torch.from_numpy(np.stack([TEN[o:o + T + 1].astype(np.int64) for o in ho_off])).to(DEV)
    PROBINFO.update(heldout="%d windows of %d+1 tokens of test.bin, offsets torch.randint(0, %d, seed %d)" % (HO, T, TEN.shape[0] - T, HOSEED),
                    heldout_off_md5=hashlib.md5(ho_off.astype(np.int64).tobytes()).hexdigest(), T=T, V=V, D=D, blocks=NB)
    MASK = torch.full((T, T), float("-inf"), device=DEV).triu(1)

    def init(seed):
        """the yardstick's init (yardstick_seq.py L43-53) with the read-out tied to the embedding; tied table and position
        embedding at 1/sqrt(D) of the yardstick's scale so the tied read-out starts at the yardstick head's scale (disclosed)"""
        g = gen(seed)
        p = {"emb": torch.randn(V, D, generator=g) / math.sqrt(D), "pos": 0.5 * torch.randn(T, D, generator=g) / math.sqrt(D)}
        for b in range(NB):
            for n in ("q", "k", "v", "o"):
                p["b%d.%s" % (b, n)] = rnd(g, D, D)
            p["b%d.w1" % b], p["b%d.c1" % b] = rnd(g, 4 * D, D), torch.zeros(4 * D)
            p["b%d.w2" % b], p["b%d.c2" % b] = rnd(g, D, 4 * D), torch.zeros(D)
        return p

    def ln(h):
        h = h - h.mean(-1, keepdim=True)
        return h / (h.pow(2).mean(-1, keepdim=True) + 1e-6).sqrt()

    def fwd(p, x):
        """x: (n, T) tokens -> (n, T, V) logits (yardstick_seq.fwd, NB = 4, read-out = the tied embedding, no bias)"""
        h = p["emb"][x] + p["pos"]
        for b in range(NB):
            a = ln(h)
            att = torch.softmax((a @ p["b%d.q" % b].T) @ (a @ p["b%d.k" % b].T).transpose(-1, -2) / math.sqrt(D) + MASK, -1)
            h = h + (att @ (a @ p["b%d.v" % b].T)) @ p["b%d.o" % b].T
            m = ln(h)
            h = h + torch.tanh(m @ p["b%d.w1" % b].T + p["b%d.c1" % b]) @ p["b%d.w2" % b].T + p["b%d.c2" % b]
        return ln(h) @ p["emb"].T

    def loss_fn(z, y):
        return Fn.cross_entropy(z.reshape(-1, V), y.reshape(-1))

    F_FWD = (NB * (24 * D * D + 4 * T * D) + 2 * D * V) * B * T        # bso.F_FWD with O = V
    MUON_NAMES = tuple("b%d.%s" % (b, n) for b in range(NB) for n in ("q", "k", "v", "o", "w1", "w2"))

    def batches(seed):
        g = gen(1000000 + seed)
        off = torch.randint(0, TRN.shape[0] - T, (K, B), generator=g).numpy()
        for k in range(K):
            w = torch.from_numpy(np.stack([TRN[o:o + T + 1].astype(np.int64) for o in off[k]])).to(DEV)
            yield w[:, :T], w[:, 1:]

    @torch.no_grad()
    def held(p):
        s = 0.0
        for a in range(0, HO, 16):
            w = XHO[a:a + 16]
            s += float(Fn.cross_entropy(fwd(p, w[:, :T]).reshape(-1, V), w[:, 1:].reshape(-1), reduction="sum"))
        return s / (HO * T), {}

else:  # dyn
    import h5py
    KP = os.path.join(DATA, "1d_KS_var/KS_var_1024.h5")
    DATAFILES[KP] = md5f(KP)
    with h5py.File(KP, "r") as f:
        tri, tei = [int(v) for v in f.attrs["train"]], [int(v) for v in f.attrs["test"]]
        lam_lo, lam_hi = [float(v) for v in f.attrs["lam_range"]]
        UTR, LTR = np.asarray(f["u"][tri], dtype=np.float32), np.asarray(f["lam"][tri], dtype=np.float32)
        UTE, LTE = np.asarray(f["u"][tei], dtype=np.float32), np.asarray(f["lam"][tei], dtype=np.float32)
    assert (lam_lo, lam_hi) == (0.5, 1.5), (lam_lo, lam_hi)
    NT, NF, NX = UTR.shape
    SU = float(UTR.astype(np.float64).std())                         # one scalar over all train trajectories and frames
    PROBINFO.update(train_traj=tri, test_traj=tei, s_u=round(SU, 8), lam_map="(lam - 1)/0.5", frames=NF, points=NX)
    UTR_t = torch.from_numpy(UTR / SU).to(DEV)
    LTR_t = torch.from_numpy((LTR - 1.0) / 0.5).to(DEV)

    def inputs(u, lam):
        """u (n, X) scaled field, lam (n, 3) mapped coefficients -> (n, 4, X)"""
        return torch.cat([u[:, None, :], lam[:, :, None].expand(-1, -1, u.shape[-1])], 1)

    gho = gen(HOSEED)
    hp = [(j, int(t)) for j in range(len(tei)) for t in torch.randperm(NF - 1, generator=gho)[:HO // len(tei)]]
    assert len(hp) == HO, (len(hp), HO)
    hj, ht = np.array([a for a, _ in hp]), np.array([b for _, b in hp])
    XH = inputs(torch.from_numpy(UTE[hj, ht] / SU), torch.from_numpy((LTE[hj, ht] - 1.0) / 0.5)).to(DEV)
    YH = torch.from_numpy(UTE[hj, ht + 1] / SU).to(DEV)
    VARD = float(((YH - XH[:, 0]).double() - (YH - XH[:, 0]).double().mean()).pow(2).mean())   # Var(u_{t+1} - u_t), held-out pairs
    PROBINFO.update(heldout="%d pairs, %d per test trajectory, t = torch.randperm(%d, seed %d)[:%d] per trajectory in file order"
                    % (HO, HO // len(tei), NF - 1, HOSEED, HO // len(tei)),
                    heldout_pairs_md5=hashlib.md5(np.stack([hj, ht]).astype(np.int64).tobytes()).hexdigest(),
                    var_du_scaled=VARD)
    CH = [(4, 32), (32, 32), (32, 32), (32, 32), (32, 1)]
    KW = 5

    def init(seed):
        g = gen(seed)
        p = {}
        for i, (ci, co) in enumerate(CH, 1):
            p["k%d" % i], p["b%d" % i] = rnd(g, co, ci * KW), torch.zeros(co)   # kernel stored 2-D (out, in*5)
        return p

    def fwd(p, x):
        h = x
        for i, (ci, co) in enumerate(CH, 1):
            h = torch.cat([h[..., -(KW // 2):], h, h[..., :KW // 2]], -1)      # periodic padding by 2 on each side
            h = Fn.conv1d(h, p["k%d" % i].view(co, ci, KW), p["b%d" % i])
            if i < len(CH):
                h = torch.tanh(h)
        return h[:, 0]

    def loss_fn(z, y):
        return ((z - y) ** 2).mean()

    F_FWD = B * NX * 2 * KW * sum(ci * co for ci, co in CH)
    MUON_NAMES = ("k2", "k3", "k4")                                   # hidden convs (stored 2-D (32, 160))

    def batches(seed):
        g = gen(1000000 + seed)
        r = torch.randint(0, NT, (K, B), generator=g)
        t = torch.randint(0, NF - 1, (K, B), generator=g)
        for k in range(K):
            rr, tt = r[k].to(DEV), t[k].to(DEV)
            yield inputs(UTR_t[rr, tt], LTR_t[rr, tt]), UTR_t[rr, tt + 1]

    @torch.no_grad()
    def held(p):
        e = torch.cat([((fwd(p, XH[a:a + 128]) - YH[a:a + 128]) ** 2).mean(1) for a in range(0, HO, 128)]) / VARD
        return float(e.mean()), dict(se=float(e.std() / math.sqrt(HO)))


# ================================================================ optimizers and flops
def rot_flops(shape):
    """bso.rot_flops generalised: one projection of a tensor onto SOAP's eigenbases = one tensordot per preconditioned side
    (soap.py L250-256), 2 d N flops each; 1-D tensors and sides above max_precond_dim are not preconditioned (L221-234)."""
    if len(shape) < 2:
        return 0
    n = int(np.prod(shape))
    return sum(2 * d * n for d in shape if d <= MAX_PRECOND_DIM)


def refresh_flops(shape, first):
    """bso.run_soap: (10 if k == 1 else 4) * d^3 per preconditioned side (eigh at the first step, power step + QR after)"""
    if len(shape) < 2:
        return 0
    return (10 if first else 4) * sum(d ** 3 for d in shape if d <= MAX_PRECOND_DIM)


def ns_flops(shape):
    """bso.ns_flops on the matrix muon_update orthogonalises (4-D viewed (out, in*kh*kw), muon.py L37-38)"""
    m, n = sorted((shape[0], int(np.prod(shape[1:]))))
    return 5 * (4 * m * m * n + 2 * m ** 3)


def import_published(d, name, pin):
    f = os.path.join(d, name + ".py")
    got = md5f(f)
    if got != pin:
        raise RuntimeError("%s md5 %s != pinned %s: not the published file" % (f, got, pin))
    return f


def make_opt(p):
    """-> (optimizer, groups' base rates, flops(k) per step, settings dict, Muon/aux split)"""
    names = list(p)
    if OPT == "soap":
        import_published(SOAP_DIR, "soap", SOAP_MD5)
        sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
        from soap import SOAP
        opt = SOAP([p[n] for n in names], lr=LR, **SOAP_KW)
        d = {k: (list(v) if isinstance(v, tuple) else v) for k, v in opt.defaults.items()}
        assert d["betas"] == [0.9, 0.95] and d["weight_decay"] == 0.0 and d["precondition_frequency"] == 10
        assert d["max_precond_dim"] == MAX_PRECOND_DIM and not d["merge_dims"] and not d["precondition_1d"]
        shapes = [tuple(p[n].shape) for n in names]
        rot = 4 * sum(rot_flops(s) for s in shapes)
        pf = d["precondition_frequency"]
        fl = lambda k: 3 * F_FWD + rot + (sum(refresh_flops(s, k == 1) for s in shapes) if (k == 1 or k % pf == 0) else 0)
        unpre = ["%s%s" % (n, list(p[n].shape)) for n in names if p[n].ndim >= 2 and max(p[n].shape) > MAX_PRECOND_DIM]
        fu = sum(rot_flops(s) for s in shapes)        # update_preconditioner: one tensordot per preconditioned side per step
        note = ("flop convention as bso.py: SOAP's per-step factor update (soap.py update_preconditioner L290-298, 2*d*N per "
                "preconditioned side per step = %.6g flops/step = %.4f F = 25%% of the counted rotation term) is NOT counted; "
                "SOAP's first step (basis initialisation only, soap.py L139-153) is counted as a full step" % (fu, fu / F_FWD))
        return opt, [LR], fl, dict(cls="SOAP (published soap.py, unmodified)", **d, one_sided=unpre, factor_update_flops_not_counted=fu,
                                   flop_note=note), None
    if OPT == "adam":
        import torch.optim.adam as adam_mod
        opt = torch.optim.Adam([p[n] for n in names], lr=LR, **ADAM_KW)
        d = {k: (list(v) if isinstance(v, tuple) else v) for k, v in opt.defaults.items() if k in ("lr", "betas", "eps", "weight_decay", "amsgrad")}
        return opt, [LR], lambda k: 3 * F_FWD, dict(cls="torch.optim.Adam", adam_py="%s md5 %s" % (adam_mod.__file__, md5f(adam_mod.__file__)), **d), None
    import_published(MUON_DIR, "muon", MUON_MD5)
    if MUON_DIR not in sys.path:
        sys.path.insert(0, MUON_DIR)
    import muon
    assert os.path.abspath(muon.__file__) == os.path.abspath(os.path.join(MUON_DIR, "muon.py")), muon.__file__
    mk = [n for n in names if n in MUON_NAMES]
    ak = [n for n in names if n not in MUON_NAMES]
    assert set(mk) == set(MUON_NAMES) and all(p[n].ndim in (2, 4) for n in mk), (mk, MUON_NAMES)
    opt = muon.SingleDeviceMuonWithAuxAdam([
        dict(params=[p[n] for n in mk], lr=LR, momentum=MUON_MOMENTUM, weight_decay=0, use_muon=True),
        dict(params=[p[n] for n in ak], lr=AUX, betas=AUX_BETAS, eps=AUX_EPS, weight_decay=0, use_muon=False)])
    nsf = sum(ns_flops(tuple(p[n].shape)) for n in mk)
    sett = dict(cls="SingleDeviceMuonWithAuxAdam (published muon.py, unmodified)", lr_M=LR, momentum=MUON_MOMENTUM,
                nesterov="fixed True in muon_update", ns_steps="fixed 5 in muon_update", muon_weight_decay=0,
                aux_lr=AUX, aux_betas=list(AUX_BETAS), aux_eps=AUX_EPS, aux_weight_decay=0, ns_flops_per_step=nsf)
    return opt, [LR, AUX], lambda k: 3 * F_FWD + nsf, sett, dict(muon=mk, aux=ak)


# ================================================================ one line
def main():
    p = {n: v.to(DEV).requires_grad_(True) for n, v in init(SEED).items()}
    P = sum(v.numel() for v in p.values())
    opt, lr0, flk, sett, split = make_opt(p)
    with torch.no_grad():
        h0, x0 = held({n: v.detach() for n, v in p.items()})
    print("SETTINGS bench2 ; problem=%s opt=%s rate=%g%s seed=%d K=%d B=%d held-out=%d (seed %d) eval every %d ; weights %d ; "
          "dev %s ; F(batch fwd) %.6g ; flops/step %.6g (step 1: %.6g)%s ; schedule linear decay to 0 over K, from step 0, "
          "no warm-up, every group ; weight decay 0 ; no clipping ; fp32 (TF32 off), deterministic algorithms"
          % (PROB, OPT, LR, (" aux=%g" % AUX) if AUX else "", SEED, K, B, HO, HOSEED, EVAL, P, DEV, F_FWD, flk(2), flk(1),
             " [bso.py convention; SOAP factor update not counted, see SETTINGS flops]" if OPT == "soap" else " [bso.py convention]"), flush=True)
    print("SETTINGS optimizer %s" % json.dumps(sett, sort_keys=True), flush=True)
    tag = (" (SOAP factor update not counted, as bso.py: +%.4f F/step)" % (sett["factor_update_flops_not_counted"] / F_FWD)
           if OPT == "soap" else "")                 # code audit fix 2: on every flop line of a SOAP run
    if OPT == "soap":
        print("SETTINGS flops %s" % sett["flop_note"], flush=True)
    if split:
        print("SETTINGS split muon=%s aux=%s" % (",".join(split["muon"]), ",".join(split["aux"])), flush=True)
    print("SETTINGS problem %s" % json.dumps(PROBINFO, sort_keys=True), flush=True)
    print("SETTINGS data %s" % " ; ".join("%s %s" % (os.path.relpath(k, DATA), v) for k, v in sorted(DATAFILES.items())), flush=True)
    print("SETTINGS code bench2.py %s ; torch %s ; numpy %s" % (md5f(os.path.abspath(__file__)), torch.__version__, np.__version__), flush=True)
    if NONSTD or K != 1000 or EVAL != 50:
        print("SETTINGS NONSTANDARD (smoke, timing or debug only): %s" % ", ".join(
            ["%s=%s" % (n, E(n, "")) for n in NONSTD] + (["YK=%d" % K] if K != 1000 else []) + (["YEVAL=%d" % EVAL] if EVAL != 50 else [])), flush=True)
    xs = "".join(" %s=%.6f" % kv for kv in sorted(x0.items()))
    print("EVAL k=0 heldout=%.6f%s flops=0%s" % (h0, xs, tag), flush=True)
    sdir = E("YSAVE", "")
    ssteps = sorted(set(int(a) for a in E("YSAVE_STEPS", "%d,%d" % (round(0.15 * K), round(0.5 * K))).split(","))) if sdir else []
    saved, hist = [], [(0, 0.0, h0, x0)]
    flops, nonfin, ttrain, sync = 0.0, None, 0.0, (torch.cuda.synchronize if DEV == "cuda" else (lambda: None))
    teval, neval, tloop = 0.0, 0, time.time()
    for k, (x, y) in enumerate(batches(SEED), 1):
        sync(); t1 = time.time()
        dec = 1 - (k - 1) / K
        for g, r in zip(opt.param_groups, lr0):
            g["lr"] = r * dec
        opt.zero_grad()
        L = loss_fn(fwd(p, x), y)
        L.backward()
        lv = float(L.detach())
        if not math.isfinite(lv):
            nonfin = "batch loss non-finite at step %d (at the weights after step %d)" % (k, k - 1)
        else:
            opt.step()
            flops += flk(k)
        sync(); ttrain += time.time() - t1
        if nonfin is None and sdir and k in ssteps:
            os.makedirs(sdir, exist_ok=True)
            f = os.path.join(sdir, "state_%s_%s_s%d_%05d.pt" % (PROB, OPT, SEED, k))
            assert not os.path.exists(f), "state file exists (never overwritten): %s" % f
            torch.save(dict(k=k, params={n: v.detach().cpu() for n, v in p.items()}, opt=opt.state_dict(), settings=sett), f)
            saved.append([k, f, md5f(f)])
            print("SAVED k=%d %s md5 %s" % (k, f, saved[-1][2]), flush=True)
        if nonfin is None and (k % EVAL == 0 or k == K):
            sync(); t2 = time.time()
            with torch.no_grad():
                h, xx = held({n: v.detach() for n, v in p.items()})
            sync(); teval += time.time() - t2; neval += 1
            hist.append((k, flops, h, xx))
            print("EVAL k=%d heldout=%.6f%s flops=%.6g%s batchloss=%.6f" % (k, h, "".join(" %s=%.6f" % kv for kv in sorted(xx.items())), flops, tag, lv), flush=True)
            if not math.isfinite(h):
                nonfin = "held-out metric non-finite at step %d" % k
        if nonfin is not None:
            print("NONFINITE 1 : %s" % nonfin, flush=True)
            break
    kend, _, hend, xend = hist[-1]
    hmin = min(hist, key=lambda r: r[2] if math.isfinite(r[2]) else float("inf"))
    res = dict(problem=PROB, opt=OPT, lr=LR, aux=AUX, seed=SEED, K=K, B=B, HO=HO, heldout_seed=HOSEED, weights=P, F=F_FWD,
               flops=flops, flops_per_step_mean=flops / max(kend, 1), F_per_step=flops / max(kend, 1) / F_FWD,
               end=hend if (nonfin is None and kend == K) else float("nan"), end_extra=xend, k_end=kend, nonfinite=nonfin,
               heldout_min=hmin[2], k_min=hmin[0], hist=[[a, b, c, d] for a, b, c, d in hist], settings=sett, split=split,
               problem_info=PROBINFO, data=DATAFILES, nonstandard=NONSTD + (["YK"] if K != 1000 else []) + (["YEVAL"] if EVAL != 50 else []),
               s_per_step=ttrain / max(k, 1), wall=time.time() - T0, saved=saved, dev=DEV, t_setup=tloop - T0,
               s_per_eval=teval / max(neval, 1),
               gpu=torch.cuda.get_device_name(0) if DEV == "cuda" else "cpu", code_md5=md5f(os.path.abspath(__file__)))
    if E("YOUT", ""):
        tmp = E("YOUT", "") + ".tmp"
        json.dump(res, open(tmp, "w"), sort_keys=True)
        os.replace(tmp, E("YOUT", ""))                                 # atomic: a reader sees the whole json or none
    print("END problem=%s opt=%s rate=%g%s seed=%d K=%d heldout=%s%s heldout_min=%.6f at k=%d flops=%.6g F/step=%.4f "
          "s/step=%.4f s/eval=%.3f setup=%.1fs wall=%.1fs%s" % (PROB, OPT, LR, (" aux=%g" % AUX) if AUX else "", SEED, K,
                                     ("%.6f" % hend) if res["end"] == res["end"] else "nan",
                                     "".join(" %s=%.6f" % kv for kv in sorted(xend.items())) if res["end"] == res["end"] else "", hmin[2], hmin[0], flops,
                                     res["F_per_step"], res["s_per_step"], res["s_per_eval"], res["t_setup"], res["wall"], tag), flush=True)
    return 0 if nonfin is None else 3


if __name__ == "__main__":
    sys.exit(main())
