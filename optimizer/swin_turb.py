"""Swin transformer for 2D turbulence, with the width / depth choice by aspect ratio (2026-10-15).

Ported from Flop_Constrained_Temporal_Scaling/2d_turbulence (not a git repository; copied 2026-10-15):
  - SwinTransformer2D and its blocks: networks/nn_Swin.py, unchanged (RMSNorm pre-norm, shifted-window attention with QK RMSNorm,
    GELU MLP, coordinate positional embedding through a patch-embed conv, linear head; doubly periodic shift, no mask);
  - forward FLOPs and parameter count: utilities/swin_flops.py, unchanged (fvcore multiply-add convention plus the SDPA matmuls);
  - the shape search: generate_swin_isoflop_configs.py (itself a port of ERA5's generate_isoflop_configs_aspect.py). Candidate
    shapes (embed_dim, depth) have depth in [min_depth, max_depth], embed_dim a multiple of head_dim and embed_dim / depth
    (the aspect ratio) inside the band [min_aspect, max_aspect]; each costs
        (ln(F / target) / flop_tol)^2 + (ln(aspect / target_aspect) / aspect_tol)^2,
    and `search` picks one shape per FLOP target, keeping depth and embed_dim non-decreasing as the target grows (dynamic
    programming over the sorted targets; a single target is the plain minimum). num_heads = embed_dim / head_dim.
Defaults are the source's: band 40-100, target aspect 80, aspect_tol 0.35, flop_tol 0.05, head_dim 32, depth 2-30, patch 8,
window 8, mlp_ratio 4.
FLOP target convention of the source: budget = forward FLOPs of one evaluation / dt, so one evaluation has target budget * dt
(dt = lead * 0.01 in the trajectory's units).

  python swin_turb.py --flops 4.3e9            # shape for one target
  python swin_turb.py --budget 35e9 --dt 0.1   # the source's convention
"""
import argparse, math
from dataclasses import dataclass
from typing import Optional, Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F


# ---------------------------------------------------------------- the network (nn_Swin.py)
def _pair(v) -> Tuple[int, int]:
    if isinstance(v, (list, tuple)):
        return int(v[0]), int(v[1])
    return int(v), int(v)


def trunc_normal_(tensor, std=0.02):
    return nn.init.trunc_normal_(tensor, mean=0.0, std=std, a=-2.0 * std, b=2.0 * std)


def window_partition(x, window_size: Tuple[int, int]):
    """(B, H, W, C) -> (B*num_windows, wh*ww, C)"""
    B, H, W, C = x.shape
    wh, ww = window_size
    x = x.view(B, H // wh, wh, W // ww, ww, C)
    return x.permute(0, 1, 3, 2, 4, 5).reshape(-1, wh * ww, C)


def window_reverse(windows, window_size: Tuple[int, int], img_size: Tuple[int, int]):
    """(B*num_windows, wh*ww, C) -> (B, H, W, C)"""
    H, W = img_size
    wh, ww = window_size
    C = windows.shape[-1]
    B = windows.shape[0] // ((H // wh) * (W // ww))
    x = windows.view(B, H // wh, W // ww, wh, ww, C)
    return x.permute(0, 1, 3, 2, 4, 5).reshape(B, H, W, C)


class WindowMultiHeadAttention(nn.Module):
    def __init__(self, dim: int, num_heads: int):
        super().__init__()
        assert dim % num_heads == 0, "embed_dim must be divisible by num_heads"
        self.num_heads = num_heads
        self.head_dim = dim // num_heads
        self.scale = self.head_dim**-0.5
        self.q = nn.Linear(dim, dim)
        self.k = nn.Linear(dim, dim)
        self.v = nn.Linear(dim, dim)
        self.q_norm = nn.RMSNorm(self.head_dim)          # QK-norm for attention stability in large models
        self.k_norm = nn.RMSNorm(self.head_dim)
        self.proj = nn.Linear(dim, dim)

    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None) -> torch.Tensor:
        """x: (B*num_windows, L, C); mask: (num_windows, L, L) or None."""
        Bw, L, C = x.shape
        q = self.q(x).reshape(Bw, L, self.num_heads, self.head_dim).transpose(1, 2)
        k = self.k(x).reshape(Bw, L, self.num_heads, self.head_dim).transpose(1, 2)
        v = self.v(x).reshape(Bw, L, self.num_heads, self.head_dim).transpose(1, 2)
        q = self.q_norm(q)
        k = self.k_norm(k)
        if mask is not None:
            num_win = mask.shape[0]
            mask = mask.unsqueeze(0).expand(Bw // num_win, num_win, L, L).reshape(Bw, L, L).unsqueeze(1).to(q.dtype)
        x = F.scaled_dot_product_attention(q, k, v, attn_mask=mask, scale=self.scale)
        x = x.transpose(1, 2).reshape(Bw, L, C)
        return self.proj(x)


class MLP(nn.Module):
    def __init__(self, dim: int, hidden: int, drop: float = 0.0):
        super().__init__()
        self.fc1 = nn.Linear(dim, hidden)
        self.act = nn.GELU()
        self.fc2 = nn.Linear(hidden, dim)
        self.drop = nn.Dropout(drop)

    def forward(self, x):
        return self.drop(self.fc2(self.drop(self.act(self.fc1(x)))))


class Block(nn.Module):
    def __init__(self, dim, num_heads, feat_size, window_size, shift_size=(0, 0), mlp_ratio=4.0, drop=0.0, periodic=True):
        super().__init__()
        self.feat_size = feat_size
        self.window_size = window_size
        self.shift_size = shift_size
        self.norm1 = nn.RMSNorm(dim)
        self.attn = WindowMultiHeadAttention(dim, num_heads)
        self.norm2 = nn.RMSNorm(dim)
        self.mlp = MLP(dim, int(dim * mlp_ratio), drop)
        if any(shift_size) and not periodic:
            self.register_buffer("attn_mask", self._make_shift_mask(), persistent=False)
        else:
            self.attn_mask = None

    def _make_shift_mask(self) -> torch.Tensor:
        """Original Swin mask: block attention across the wrap in both directions."""
        H, W = self.feat_size
        img_mask = torch.zeros((1, H, W, 1))
        cnt = 0
        for h in (slice(0, -self.window_size[0]), slice(-self.window_size[0], -self.shift_size[0]), slice(-self.shift_size[0], None)):
            for w in (slice(0, -self.window_size[1]), slice(-self.window_size[1], -self.shift_size[1]), slice(-self.shift_size[1], None)):
                img_mask[:, h, w, :] = cnt
                cnt += 1
        mask_windows = window_partition(img_mask, self.window_size).squeeze(-1)
        attn = mask_windows.unsqueeze(1) - mask_windows.unsqueeze(2)
        return attn.masked_fill(attn != 0, -100.0).masked_fill(attn == 0, 0.0)

    def _shifted_window_attn(self, x):
        shifts = tuple(-s for s in self.shift_size)
        if any(shifts):
            x = torch.roll(x, shifts=shifts, dims=(1, 2))
        x = window_partition(x, self.window_size)
        x = self.attn(x, mask=self.attn_mask)
        x = window_reverse(x, self.window_size, self.feat_size)
        if any(shifts):
            x = torch.roll(x, shifts=self.shift_size, dims=(1, 2))
        return x

    def forward(self, x):
        """x: (B, H, W, C)"""
        x = x + self._shifted_window_attn(self.norm1(x))
        x = x + self.mlp(self.norm2(x))
        return x


class SwinTransformer2D(nn.Module):
    def __init__(self, img_size=(256, 256), patch_size=4, window_size=8, in_chans=1, out_chans=1, embed_dim=96, depth=4,
                 num_heads=3, mlp_ratio=4.0, drop_rate=0.0, coord_pos_embed=True, periodic=True):
        super().__init__()
        self.img_size = _pair(img_size)
        self.patch_size = int(patch_size)
        self.window_size = _pair(window_size)
        self.in_chans = in_chans
        self.out_chans = out_chans
        self.embed_dim = embed_dim
        self.coord_pos_embed = coord_pos_embed
        H, W = self.img_size
        assert H % self.patch_size == 0 and W % self.patch_size == 0, "img_size must be divisible by patch_size"
        self.h, self.w = H // self.patch_size, W // self.patch_size
        assert self.h % self.window_size[0] == 0 and self.w % self.window_size[1] == 0, (
            f"patch grid {self.h}x{self.w} must be divisible by window_size {self.window_size}")

        self.patch_embed = nn.Conv2d(in_chans, embed_dim, kernel_size=self.patch_size, stride=self.patch_size)
        if coord_pos_embed:
            y = torch.arange(H, dtype=torch.float32) * (2 * math.pi / H)
            x = torch.arange(W, dtype=torch.float32) * (2 * math.pi / W)
            yy, xx = torch.meshgrid(y, x, indexing="ij")
            coords = torch.stack((xx.sin(), xx.cos(), yy.sin(), yy.cos()), dim=0).unsqueeze(0)
            self.register_buffer("coords", coords, persistent=False)  # (1, 4, H, W)
            self.pos_embed = nn.Conv2d(4, embed_dim, kernel_size=self.patch_size, stride=self.patch_size)
        else:
            self.pos_embed = nn.Parameter(torch.zeros(1, self.h, self.w, embed_dim))
            trunc_normal_(self.pos_embed, std=0.02)

        self.blocks = nn.ModuleList([
            Block(dim=embed_dim, num_heads=num_heads, feat_size=(self.h, self.w), window_size=self.window_size,
                  shift_size=tuple(0 if i % 2 == 0 else s // 2 for s in self.window_size), mlp_ratio=mlp_ratio, drop=drop_rate,
                  periodic=periodic)
            for i in range(depth)])
        self.head = nn.Linear(embed_dim, out_chans * self.patch_size * self.patch_size, bias=False)
        self.apply(self._init_weights)

    @staticmethod
    def _init_weights(m):
        if isinstance(m, (nn.Linear, nn.Conv2d)):
            trunc_normal_(m.weight, std=0.02)
            if m.bias is not None:
                nn.init.constant_(m.bias, 0)
        elif isinstance(m, nn.RMSNorm):
            nn.init.constant_(m.weight, 1.0)

    def forward(self, x):
        """x: (B, C, H, W) -> (B, out_chans, H, W)"""
        B = x.shape[0]
        x = self.patch_embed(x).permute(0, 2, 3, 1)  # B, h, w, E
        if self.coord_pos_embed:
            x = x + self.pos_embed(self.coords).permute(0, 2, 3, 1)
        else:
            x = x + self.pos_embed
        for blk in self.blocks:
            x = blk(x)
        x = self.head(x)  # B, h, w, p*p*C
        p = self.patch_size
        x = x.reshape(B, self.h, self.w, p, p, self.out_chans)
        x = torch.einsum("nhwpqc->nchpwq", x)
        return x.reshape(B, self.out_chans, self.h * p, self.w * p)


# ---------------------------------------------------------------- FLOPs and parameters (swin_flops.py)
def _tokens(h: int, w: int, patch_size: int) -> int:
    return (h // patch_size) * (w // patch_size)


def sdpa_macs(*, embed_dim, depth, patch_size, window_size, h, w) -> float:
    """QK^T + AV multiply-adds over all windows and blocks (missed by fvcore)."""
    return float(2 * _tokens(h, w, patch_size) * window_size * window_size * embed_dim * depth)


def swin_forward_flops(*, embed_dim, depth, patch_size, window_size, h=256, w=256, in_chans=1, out_chans=1, mlp_ratio=4.0,
                       coord_pos_embed=True) -> float:
    """Forward FLOPs (fvcore multiply-add convention) of one network evaluation."""
    n = _tokens(h, w, patch_size); e = embed_dim; hidden = int(e * mlp_ratio)
    patch = h * w * in_chans * e
    pos = h * w * 4 * e if coord_pos_embed else 0
    block = 3 * n * e * e + n * e * e + 2 * n * e * hidden          # qkv + proj + mlp
    head = n * e * out_chans * patch_size * patch_size
    return float(patch + pos + block * depth + head) + sdpa_macs(embed_dim=e, depth=depth, patch_size=patch_size,
                                                                  window_size=window_size, h=h, w=w)


def swin_param_count(*, embed_dim, depth, patch_size, in_chans=1, out_chans=1, mlp_ratio=4.0, head_dim=32, coord_pos_embed=True,
                     h=256, w=256) -> int:
    e = embed_dim; hidden = int(e * mlp_ratio); p2 = patch_size * patch_size
    patch = e * in_chans * p2 + e
    pos = (e * 4 * p2 + e) if coord_pos_embed else (h // patch_size) * (w // patch_size) * e
    block = 4 * (e * e + e) + 2 * head_dim + e * hidden + hidden + hidden * e + e + 2 * e
    return int(patch + pos + block * depth + e * out_chans * p2)


# ---------------------------------------------------------------- width and depth by aspect ratio (generate_swin_isoflop_configs.py)
@dataclass(frozen=True)
class Shape:
    embed_dim: int
    depth: int
    flops: float

    @property
    def aspect(self) -> float:
        return self.embed_dim / self.depth


SEARCH = dict(min_depth=2, max_depth=30, min_aspect=40.0, max_aspect=100.0, target_aspect=80.0, aspect_tol=0.35, flop_tol=0.05,
              head_dim=32, min_embed=32, max_embed=4096, patch_size=8, window_size=8, mlp_ratio=4.0)


def band_embeds(depth, s):
    hd = s['head_dim']
    lo = max(int(math.ceil(s['min_aspect'] * depth / hd) * hd), s['min_embed'], hd)
    hi = min(int(math.floor(s['max_aspect'] * depth / hd) * hd), s['max_embed'])
    return list(range(lo, hi + 1, hd)) if lo <= hi else []


def search(targets, h=256, w=256, **kw):
    """one in-band shape per forward-FLOP target, monotone in depth and embed_dim (the source's search_weighted_monotonic).
    Returns {target: Shape}."""
    s = {**SEARCH, **kw}; targets = sorted(set(float(t) for t in targets))
    ff = lambda e, d: swin_forward_flops(embed_dim=e, depth=d, patch_size=s['patch_size'], window_size=s['window_size'], h=h, w=w,
                                         mlp_ratio=s['mlp_ratio'])
    t_lo, t_hi = targets[0] / 2, targets[-1] * 2
    cand = []
    for depth in range(s['min_depth'], s['max_depth'] + 1):
        for e in band_embeds(depth, s):
            f = ff(e, depth)
            if f > t_hi: break                                   # FLOPs grow with embed_dim at fixed depth
            if f >= t_lo: cand.append(Shape(e, depth, f))
    if not cand: raise ValueError('no in-band (embed_dim, depth) within 2x of the targets; use a larger patch_size or larger targets')
    cost = lambda t, c: (math.log(c.flops / t) / s['flop_tol']) ** 2 + (math.log(c.aspect / s['target_aspect']) / s['aspect_tol']) ** 2
    best = []
    for i, t in enumerate(targets):
        layer = {}
        for c in cand:
            if i == 0: layer[c] = (cost(t, c), None); continue
            prev = [(v[0], q) for q, v in best[i - 1].items() if q.depth <= c.depth and q.embed_dim <= c.embed_dim]
            if prev:
                pc, ps = min(prev, key=lambda x: x[0]); layer[c] = (cost(t, c) + pc, ps)
        best.append(layer)
    shape = min(best[-1], key=lambda c: best[-1][c][0]); chosen = {targets[-1]: shape}
    for i in range(len(targets) - 1, 0, -1):
        shape = best[i][shape][1]; chosen[targets[i - 1]] = shape
    return chosen


def build(embed_dim, depth, head_dim=32, patch_size=8, window_size=8, mlp_ratio=4.0, img=256, periodic=True):
    return SwinTransformer2D(img_size=(img, img), patch_size=patch_size, window_size=window_size, in_chans=1, out_chans=1,
                             embed_dim=embed_dim, depth=depth, num_heads=embed_dim // head_dim, mlp_ratio=mlp_ratio,
                             coord_pos_embed=True, periodic=periodic)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--flops', type=float, nargs='*', default=[], help='forward FLOPs of one evaluation')
    p.add_argument('--budget', type=float, nargs='*', default=[], help="the source's convention: forward FLOPs / dt (needs --dt)")
    p.add_argument('--dt', type=float, default=0.1)
    a = p.parse_args()
    T = list(a.flops) + [b * a.dt for b in a.budget]
    for t, c in search(T).items():
        n = swin_param_count(embed_dim=c.embed_dim, depth=c.depth, patch_size=SEARCH['patch_size'])
        print(f'target {t:.3e}: embed {c.embed_dim} depth {c.depth} heads {c.embed_dim // SEARCH["head_dim"]} aspect {c.aspect:.1f} '
              f'flops {c.flops:.3e} ({c.flops / t - 1:+.1%}) params {n}')
