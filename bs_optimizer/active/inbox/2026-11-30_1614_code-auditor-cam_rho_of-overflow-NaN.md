# Finding: `a1s1b_red.rho_of` overflows on large-norm directions and stores a NaN radius as m = 0.0 (code auditor cam, 2026-11-30 16:14)

RULES_AT: 1919c28 HEAD: a9a2b53 FRAME_DIFF: read
Source: the bug report from km2 (knowledge/RUNS.md L447, FLAG) and tm3 (active/gates/notes/P7_theory.md L696, INVESTIGATED) on run p7r5_item2. This is a proposal only. No bench file was edited; a gated worker implements the fix and the code auditor audits it.

## 1. The bug (confirmed from the code and the run)
- **Overflow.** `bench/a1s1b_red.py` L162–186 `rho_of`:
  - Coefficients come from `series.taylor(th, d, …, K32)`. Then L171 runs `sq += torch.stack([z.to(F64).pow(2).sum() for z in zs])`, then `nk = sq.sqrt()` and `rootR.radius_from_norms(nk)`.
  - The order-k coefficient scales exactly as |d|^k (P_k(sd) = s^k P_k(d), BEST_STEP §2 L33). So ‖P_k‖ ≈ ρ̂(d)^(−k).
  - For the final CG iterates of p7r5_item2, |u| was 4.9e5–1.9e6 and ρ̂₂₄ was 1.8e-6–1.1e-5, so ‖P₃₂‖ ≈ 1e160–1e182. Its square exceeds the float64 limit (1.8e308) and becomes inf.
  - `rootR.radius_from_norms` (`bench/rootR.py` L20–30) then takes log(inf) inside the envelope. The slope fit subtracts inf − inf, so it returns `exp(NaN)` = NaN. ρ̂₂₄ stays finite because its squares are about 1e240–1e275.
- **NaN stored as 0.** `a1s1b_red.py` L178:
  - `"m": (1.0 / r32 if (math.isfinite(r32) and r32 > 0) else 0.0)` maps NaN to m = 0.0. That is the same value as a genuine infinite radius (`radius_from_norms` returns `inf` only when every envelope entry is below ENV_ZERO, L25–26).
  - m = 0 reads as "ρ̂ = ∞, the cap never binds". The callers then take a NaN radius as "inside":
    - `into_S` L192: `while r["m"] >= 1` does no rescale.
    - L216/L259/L269 accept the step.
    - `a1late.py` L589–593 sets `in_S32 = m32 < 1` (True) and `edge_bound = mc >= EDGE_M` (False).
    - `tb_split.py` L494–495 sets `in_S` True and `edge` False.
    - `a1s3_split.py` L164 does the same.
    - `a1s2_ladder.py` L87 (`if r["m"] > 0`) silently skips the rescale.
  - A NaN m would also give False in every comparison, so a NaN sentinel by itself would still fail silently in these comparisons. The callers must check it explicitly.
  - `a1late.py` L945: `R_dropped = eta >= c["rho_u"]["rho32"]` is False when ρ̂₃₂ is NaN, which claims "R not dropped".
- **The run.** `$SCRATCH/hn_logs/bso_P7r5_item2/out/results.json` has exactly five entries with rho32 = NaN and m = 0.0: /item2/{500/lags/30, 500/lags/100, 550/lags/100, 400/lags/30, 400/lags/100}/scored/final/rho_u. All five are the unscaled direction u_L. `node/p7r5_item2.log` shows `NONFINITE 5`.
  - In all five, `corner()` (`a1late.py` L571–575) checked ρ̂₃₂ for finiteness, skipped cap 32 ("rho_hat_32 not finite and positive (nan)") and used cap 24.
  - The rescaled direction du = s_A·u (|du| ≈ 1) has finite root tests everywhere. For example at k=500, L=30: rho_final ρ̂₃₂ = 5.22, ρ̂₂₄ = 5.83, m = 0.191.
  - So no step, in_S, edge or bind flag in this run rested on a NaN radius. The stored `rho_u.m = 0.0` is wrong but was not read.
  - The code's own label "(i) left R or unclassified" for these is also wrong, as tm3 notes: no step was taken at cap 32.

## 2. Proposed fix (for a gated worker; then a code delta audit)
**Basis.** BEST_STEP Theorem 3.1 (L57): r_u(sd) = s·r_u(d) for s > 0, so the radius along sd is ρ(d)/s. The root-test estimator has the same property up to two things: its fixed constants (ENV_ZERO, FLOOR) and rounding. Its norms scale as nk_k(sd) = s^k nk_k(d), so the log-slope shifts by log s, and the estimate scales as ρ̂(sd) = ρ̂(d)/s. Normalising d to unit norm before the series and dividing ρ̂ by |d| afterwards is therefore the same estimate, computed without overflow.

(a) `a1s1b_red.py` `rho_of`, normalise and rescale:
```python
def rho_of(th, d, x, ctx=""):
    nd = norm(d)                                   # |d| (flat 2-norm, float)
    if not (math.isfinite(nd) and nd > 0):
        return {"rho32": float("nan"), "rho24": float("nan"), "m": float("nan"), "nonfinite": True,
                "gap_32_24": None, "norm_d": nd, "top_sources (linearised estimate)": [], "seconds": 0.0}
    dh = scale(d, 1.0 / nd)                        # unit direction; BEST_STEP Thm 3.1: rho(d) = rho(dh) / |d|
    ... (unchanged loop on dh instead of d) ...
    r32u, r24u = rootR.radius_from_norms(nk), rootR.radius_from_norms(nk[:K24 + 1])
    r32, r24 = r32u / nd, r24u / nd                # inf / nd = inf, NaN stays NaN
    # per-source linearised rates: series.LAST["rates"] are degree-1 homogeneous in the direction: multiply by nd
```
(b) A NaN sentinel in place of 0.0, so that NaN and a genuine infinite radius are kept apart:
```python
    if math.isnan(r32):   m = float("nan"); nonfinite = True       # estimate failed: never "inside"
    elif r32 == float("inf"): m = 0.0; nonfinite = False           # genuine: every coefficient below ENV_ZERO
    elif r32 > 0:         m = 1.0 / r32; nonfinite = False
    else:                 m = float("nan"); nonfinite = True
    out = {..., "m": m, "nonfinite": nonfinite, "norm_d": nd, ...}
```
(c) Callers refuse or flag rather than compare. Every `r["m"] >= 1`, `m < 1` or `m >= EDGE_M` gets a guard first:
```python
    if r.get("nonfinite"):                         # E10.5 (i): classified "left R or unclassified", never "inside"
        flag(...); rec["in_S"] = None; rec["edge"] = None; rec["class"] = "unclassified (root test non-finite)"; continue/return
```
Sites:
- `a1s1b_red.py`: L192 (`into_S`), L216, L259, L269, L293, L318.
- `a1late.py`:
  - L544 (`into_region`'s mm(); its NaN → 0.0 mapping is the same defect for ρ̂₂₄).
  - L589–593 (m32, m24, in_S32, edge_bound).
  - L861 (`m24` with `rr["rho24"] > 0`).
  - L945: `R_dropped` should be None when ρ̂₃₂ is not finite.
- `tb_split.py` L494–495.
- `a1s3_split.py` L157 (smax from a NaN ρ̂₃₂) and L164.
- `a1s2_ladder.py` L87.

(d) Check in the delta audit: the same arithmetic appears in the copies in `p1_rough.py` L263–278 and `a1late_state.py` L72–74 (the `pow(2)` squares). P1 already treats a non-finite ρ̂ as NONFINITE and withholds the result (`p1_rough.py` L282–289), which is safe. The normalisation in (a) would still remove the overflow there.

(e) Unit checks to add, CPU, seconds:
1. On a saved state (theta_150, d_SOAP_150), compare ρ̂(s·d) with ρ̂(d)/s for s ∈ {1e-3, 1, 1e3, 1e6}. The relative difference must be ≤ 1e-9 after the fix. Before the fix, s = 1e6 gives NaN.
2. A direction with |d| = 1e6 returns finite ρ̂₃₂ and ρ̂₂₄ equal to the s = 1 values ÷ 1e6.
3. A forced NaN (nk with an inf entry) returns `nonfinite: True` and m = NaN. `into_S`, `into_region` and `corner` mark the record unclassified and never set in_S True.
4. A zero-coefficient direction (e.g. one that touches only the output bias) still returns ρ̂ = ∞ and m = 0.0.

## 3. Impact on committed results
- **Search.**
  - Every `results.json` under `$SCRATCH/hn_logs/*/`, `*/out/` and `*/*/`: every dict holding both `rho32` and `m`, flagged when rho32 is non-finite (not +inf) and m == 0.0, plus every history row with m == 0.0. Result: one file, `bso_P7r5_item2/out/results.json`, with exactly the five entries above. No history row has m = 0.
  - The committed notes and facts: knowledge/RUNS.md, knowledge/*/FACTS.md, active/gates/notes/P7_*.md.
- **Committed numbers resting on a NaN-as-0 radius: none.**
  - The five NaN entries were never used for a step, a cap, an in_S, edge or bind flag, or a decrease. Cap 32 was skipped there and cap 24 was used.
  - The RUNS row for p7r5_item2 (knowledge/RUNS.md L447) marks those cells "(c24)" and gives "no fact".
  - tm3's scoring (P7_theory.md L696) records "VOIDS: no reported number". P7's item-2 numbers are already stopped for a separate reason (unconverged CG iterates, R-H7 STOP at P7_theory.md L714).
- **Relabel.**
  - The stored `rho_u.m = 0.0` for the five entries should read "root test non-finite (overflow), unclassified", not "m = 0".
  - The code's printed label "(i) left R or unclassified" for them is not a step classification: no step was taken at cap 32 (tm3, L696). This belongs as a note in the run's RUNS row or the P7 why-task. Nothing needs to be relabelled in knowledge/.
- **p7r5_item2 usable?** Not as a result. The cap-24 readings are as labelled. Item 2's numbers are already withheld for the CG/(H1) reason (P7_theory.md L704–L714), not for this bug.
- **Unrelated, noted only:** `oh1.py` has its own root test. `bso_OH1_v4_mse_smoke/smoke_a1_s5.log` L10 shows `rho24 nan rho32 nan ... cls U` at step k=1, already classified U (unclassified). That is outside this finding.

## 4. Code signatures affected by the fix
The files that call `rho_of`, or carry its arithmetic, are `a1s1b_red.py`, `a1late.py`, `tb_split.py`, `a1s3_split.py`, `a1s2_ladder.py`, plus `p1_rough.py` and `a1late_state.py` if (d) is applied. Signed tasks whose RUN lines reach them:
- **P7:** `run_a1late.sh` → a1late.py → a1s1b_red.
- **Tb:** `run_tb.sh` → tb_split.py → a1s1b_red. Not signed yet; it waits on its RUN lines.
- **P1:** `run_p1.sh`'s FILES list includes a1s1b_red.py, a1s3_split.py and rootR.py.

After the fix is installed, these code signs need a delta audit at the new tree: P7, P1, and Tb when its RUN lines are written. OH1v4, OH1v4MSE, P6 and MSEgap don't use these files.
