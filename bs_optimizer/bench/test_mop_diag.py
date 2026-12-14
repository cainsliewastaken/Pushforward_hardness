#!/usr/bin/env python
"""test_mop_diag.py -- A1.u2 unit checks (CPU): chunked D, A, B (one sampled-output generator carried across the chunks) equal
the one-shot mop.build_diag / mop.build_kron on 64 sequences of the small bench model; the record function and the reading rule
on made-up inputs.
Run:  env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter --image=nersc/pytorch:26.01.01 python -u test_mop_diag.py
Prints 'TEST_MOP_DIAG OK' or stops at the first failed check."""
import math
import os
import sys

os.environ.setdefault("YDEV", "cpu")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import mop_diag as md  # noqa: E402
import torch  # noqa: E402

mop, F64 = md.mop, md.F64
torch.manual_seed(1)


def check(name, ok, detail=""):
    print("%-4s %s %s" % ("ok" if ok else "FAIL", name, detail), flush=True)
    if not ok:
        sys.exit("TEST_MOP_DIAG FAILED: " + name)


def rel(a, b):
    d = math.sqrt(sum(float(((a[k] - b[k]) ** 2).sum()) for k in b))
    return d / math.sqrt(sum(float((b[k] ** 2).sum()) for k in b))


# ---------------- chunked set statistics against the one-shot builders
th = {k: v.to(F64) for k, v in md.ys.init(md.ys.SEED).items()}
x = mop.draw(64, md.SEED_L)[0]
V = mop.seq_grads(th, x, torch.Generator(device=md.DEV).manual_seed(md.SEED_SV_L))
D, keep, zeroed = mop.build_diag(V)
kf = mop.build_kron(V)
DL, D1, D2, A, B = md.set_stats(th, x, torch.Generator(device=md.DEV).manual_seed(md.SEED_SV_L))
check("chunked D = build_diag's D", rel(DL, D) <= 1e-9, "rel %.2e" % rel(DL, D))
h1 = {k: (v[:32] ** 2).mean(0) for k, v in V.items()}
h2 = {k: (v[32:] ** 2).mean(0) for k, v in V.items()}
check("half diagonals", rel(D1, h1) <= 1e-9 and rel(D2, h2) <= 1e-9, "rel %.2e %.2e" % (rel(D1, h1), rel(D2, h2)))
A0 = {k: (v @ v.transpose(1, 2)).mean(0) for k, v in V.items() if v.dim() == 3}
B0 = {k: (v.transpose(1, 2) @ v).mean(0) for k, v in V.items() if v.dim() == 3}
check("chunked A, B = one-shot", set(A) == set(A0) and rel(A, A0) <= 1e-9 and rel(B, B0) <= 1e-9,
      "rel %.2e %.2e over %d tensors" % (rel(A, A0), rel(B, B0), len(A)))
kp, z = md.keep_of(DL)
check("keep mask and zeroed counts", all(bool((kp[k] == keep[k]).all()) for k in keep) and z == zeroed)
kfc = md.kron_from_AB(A, B)
check("Kronecker ranks", md.ranks(kfc) == md.ranks(kf))
g = {k: torch.randn(v.shape, dtype=F64) for k, v in th.items()}
r = rel(mop.apply_kron(g, kfc, DL, kp), mop.apply_kron(g, kf, D, keep))
check("Kronecker action = build_kron's", r <= 1e-6, "rel %.2e" % r)

# ---------------- the D record on two tensors
names = ["a", "b"]
D32 = {"a": torch.tensor([1.0, 1e-6], dtype=F64), "b": torch.tensor([1.0, 1.0], dtype=F64)}
DLt = {"a": torch.tensor([1.0, 1.0], dtype=F64), "b": torch.tensor([1.0, 1.0], dtype=F64)}
ghat = {n: torch.ones(2, dtype=F64) for n in names}
rec = md.diag_records(names, D32, DLt, DLt, DLt, [mop.apply_diag(ghat, D32, md.keep_of(D32)[0])],
                      [mop.apply_diag(ghat, DLt, md.keep_of(DLt)[0])])
check("D record: the one small entry holds 99%", rec["mass_entries"] == 1 and rec["mass_split"] == {"a": 1}
      and abs(rec["med_DL_over_D32"] / 1e6 - 1) < 1e-9, str((rec["mass_entries"], rec["med_DL_over_D32"])))
check("D record: diagL split", rec["diagL_small_share_u2"] == 0.0 and abs(rec["diagL_u2_by_tensor"]["a"] - 0.5) < 1e-12)


# ---------------- the reading rule
def arm(level):
    d = level + 1e-6 * torch.randn(8, 64, dtype=F64)
    return {"dec": d, "lo": d, "hi": d}


t = mop.t_quantile(0.05, 7)


def letter(a32, al, fl=()):
    avg = {"identity": arm(1.0), "x32": arm(a32), "xL": arm(al)}
    return md.read_class(avg, "x32", "xL", [], list(fl), t)[0]


check("reading (C): both below identity", letter(0.1, 0.5) == "C")
check("reading (E): 32 below, L not below and above 32", letter(0.1, 1.5) == "E")
check("reading: flagged L is unresolved", letter(0.1, 1.5, ["flag"]) == "unresolved")
check("reading: 32 not below is unresolved", letter(1.5, 1.5) == "unresolved")
check("reading: L not below identity, not resolved above 32",
      md.read_class({"identity": arm(1.0), "x32": {"dec": arm(0.1)["dec"], "lo": arm(0.1)["dec"], "hi": arm(2.0)["dec"]},
                     "xL": arm(1.5)}, "x32", "xL", [], [], t)[0] == "unresolved")
res = {150: {"identity": {"scale": {"se_over_s": 0.1}, "shape_viol": 0}, "x": {"scale": {"se_over_s": 0.5}, "shape_viol": 1}}}
check("flags: both conditions", len(md.flags_of(res, "x")) == 2)
print("TEST_MOP_DIAG OK", flush=True)
