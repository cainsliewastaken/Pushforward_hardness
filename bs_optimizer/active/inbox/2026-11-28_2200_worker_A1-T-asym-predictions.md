# A1-T-asym predictions (worker submission, 2026-11-28 22:00)

RESULTS_JSON_MD5: b4d0304246309797baa13dc571fe59bc

**What this file is.**
- The pre-registered predictions of contract v2 (`2026-11-28_2100_worker_A1-T-asym-contract-v2.md`, §2.5 item 2), with the consolidated notes applied (`calib/asym_v2_consolidated.md`).
- Derivation: `theory/inbox/2026-11-28_2200_worker_A1-T-asym-derivation.md` (cited below as "Deriv.").
- Pinned md5 of the pilot `$SCRATCH/hn_logs/bso_A1s1a_pilot/results.json` (line above): read by the main agent; the check wrapper aborts on a mismatch.
- **No norm vector or full array of the pilot was seen when this file was written.**
- The inputs below are the logged $\hat\rho_{24}$ and $\hat\rho_{32}$, already known (F10, F12, pilot `results.json` check-1 records). Every number is 1 seed (5), 1 state (θ_150), preliminary.

**Machine-read block.** `a1tasym_check.py` reads the fenced block below, between the markers, before it opens any vector.

```json PREDICTION_INPUTS
{
 "points": [
  {"point": "d_soap",          "set": "D", "rho24": 2.5602, "rho32": 2.4465, "leader": "tanh1", "row": "2a", "C1": "decaying", "C2": "hlc",  "scored_E2": true},
  {"point": "d_soap",          "set": "F", "rho24": 2.6182, "rho32": 2.4514, "leader": "tanh1", "row": "2a", "C1": "decaying", "C2": "hlc",  "scored_E2": true},
  {"point": "start_lbmin",     "set": "D", "rho24": 1.0125, "rho32": 0.9184, "leader": "tanh1", "row": "2a", "C1": "none",     "C2": "hlc",  "scored_E2": true},
  {"point": "start_pcg2",      "set": "D", "rho24": 0.8389, "rho32": 0.8394, "leader": "tanh1", "row": "2a", "C1": "none",     "C2": "flat", "scored_E2": true},
  {"point": "run_zero_chk1",   "set": "D", "rho24": 0.2072, "rho32": 0.2010, "leader": "tanh1", "row": "2a", "C1": "growing",  "C2": "hlc",  "scored_E2": true},
  {"point": "run_d_soap_chk1", "set": "D", "rho24": 0.2076, "rho32": 0.2042, "leader": "tanh1", "row": "2a", "C1": "growing",  "C2": "hlc",  "scored_E2": true},
  {"point": "run_lbmin_chk1",  "set": "D", "rho24": 0.2096, "rho32": 0.2018, "leader": "tanh0", "row": "2b", "C1": "growing",  "C2": "osc",  "scored_E2": false}
 ],
 "orders_scored": [48, 64, 96, 128],
 "hit_tol_ln": 0.01,
 "pass_E2": {"of": 24, "need": 18},
 "report_E1": {"of": 28},
 "C4": {"run": true, "top1_seqpos_share_max": 0.5, "n_seq_for_half_min": 3, "fastest_seq_share_max": 0.2}
}
```

The point names are the `records[].point` and `set` values of the pilot `results.json` (`root_test` names: `d_soap`, `start_<name>` and `run_<name>_chk1`, with the start names `zero`, `d_soap`, `lbmin`, `pcg2` of `a1s1a.py`). If a name differs, C0 fails and the script stops.

## 1. C1, envelope regime (contract v2 §3; exact prediction, Deriv. T2(b), (e))
- $d_{\rm SOAP}$ on $D$ and on $F$ ($\hat\rho\approx2.5$, decaying): $j_k=k-7$ at $\ge$90% of the $k$ in each fit range (orders 24 and 32).
- The three check-1 points ($\hat\rho\approx0.2$, growing): $j_k=k$ at $\ge$90%.
- The `lbmin` and pcg2 starts: not scored (mixed regime).

## 2. C2, profile classes (contract v2 §3; classes fixed there)

The rows are the points; the columns give the assigned class and its basis.

| Point | Class | Basis |
|---|---|---|
| $d_{\rm SOAP}$ $D$, $d_{\rm SOAP}$ $F$, `lbmin` start, check-1 (runs from 0 and from $d_{\rm SOAP}$) | H-lc-consistent | Deriv. T2(c), (d): 2a leaders, with drift from competing terms (Deriv. §8) |
| pcg2 start | **flat** | derived: a 2a pair can only lower $\hat\rho$; +0.06% means the pole-like regime, $K\zeta\ll1$ (Deriv. §8). This changes the contract-time expectation ("oscillating") |
| check-1, run from `lbmin` | oscillating | **an expectation, not a derived class**: 2b has no derived form (consolidated note 2) |

**Expected C2 count:** 5–6 of 7 in the assigned class.

## 3. C3, out-of-sample in $k$ (the target ratios were known; the procedure was fixed in contract v2)
- **Expected:** a pass at 4–6 of 7 points; an overall pass about 35%.
- **Likeliest failures:**
  - the `lbmin` start, if its competing crossover lies beyond order 24;
  - the 2b point, uninformative about T1;
  - $d_{\rm SOAP}$ on $F$, whose drift needs competing terms; M3 can carry that only if the crossover is visible by order 24.
- **Expected selected model:** M3 (two competing terms) at $d_{\rm SOAP}$ $D$/$F$ and the 2a check-1 points; M0 or M1 at pcg2.

## 4. C4: settled, included

**Decision.**
- Consolidated note 4 asks that C4 be settled with the main agent before this file is final. I cannot reach the main agent from this step, so I include C4 (`"C4": {"run": true}`), as the active admin recommends.
- **If the main agent declines, it sets `YC4=0`. This section is then void, and nothing else in the file changes.**
- Input: `coeffs/d_soap_D_K32_full.npy` (manifest md5 4e19aff1…, checked in C0).

**Prediction (Deriv. §8: the drift of $d_{\rm SOAP}$ needs competing terms, (g)).** C4 passes if all three hold:
1. The largest single (sequence, position) share of $n_{32}^2$ is **< 0.5**.
2. At least **3** sequences are needed to reach half of $n_{32}^2$.
3. The sequence with the largest per-sequence $1/\hat\rho_{32}$ (E1) carries **< 0.2** of $n_{32}^2$: the nearest term has the smaller weight.

**Reported, not scored:** the coherence estimate $\kappa$ and the two-dimensional fraction at the top (sequence, position). My expectation is $\kappa$ above 0.5 for a single tanh1 pair.

**If C4 fails** (one (sequence, position) dominates): the §8 reading "competing terms" is wrong for $d_{\rm SOAP}$ on $D$, and the excess drift must come from row-3 terms or the pair itself (D3).

## 5. Higher-order blind predictions (contract v2 §5; Deriv. §10, rule PR)

**What is scored.**
- **The scored values are the exact output of rule PR**, computed by `a1tasym_check.py` step P from the block above (with exact $s_K$) and logged before any vector is opened. The table below is approximate (approximate $s_K$) and is for reading only.
- **Scoring (consolidated note 1, first option):**
  - the 2b point (check-1, run from `lbmin`) is scored **under E1 only**, as an expectation;
  - the derived estimator, **E2** (Deriv. §9), is scored at the six 2a points: **out of 24, pass at 18** (75%);
  - E1 is reported at all seven: out of 28, no pass rule.
  - A hit is $|\ln(\text{pred}/\text{meas})|\le0.01$.

The rows are the points. The columns give $\alpha_{\rm eff}$ and $\rho_\infty$ from PR, and the predicted E1 values at orders 48, 64, 96 and 128 (E2 is predicted as $\rho_\infty$ at every order).

| Point | $\alpha_{\rm eff}$ | $\rho_\infty$ (= E2) | E1 48 | E1 64 | E1 96 | E1 128 |
|---|---|---|---|---|---|---|
| $d_{\rm SOAP}$ $D$ | 1.255 | 2.263 | 2.368 | 2.336 | 2.309 | 2.296 |
| $d_{\rm SOAP}$ $F$ | 1.818 | 2.190 | 2.338 | 2.293 | 2.254 | 2.236 |
| `lbmin` start | 1.756 | 0.852 | 0.896 | 0.885 | 0.874 | 0.868 |
| pcg2 start | 0 (clipped from −0.04) | 0.8394 | 0.8394 | 0.8394 | 0.8394 | 0.8394 |
| check-1, run from 0 | 2.123 | 0.1836 | 0.1950 | 0.1921 | 0.1892 | 0.1878 |
| check-1, run from $d_{\rm SOAP}$ | 1.154 | 0.1944 | 0.2009 | 0.1992 | 0.1976 | 0.1968 |
| check-1, run from `lbmin` (2b; E1 only) | 2.650 | 0.1802 (not scored) | 0.1944 | 0.1907 | 0.1871 | 0.1854 |

**Expected score:** E2 about 8–14 of 24, so the pass at 18 is unlikely (about 25%). If the competing crossover finishes by order 64, E1 and E2 fall below PR at the decaying points. The theory admin's central values (2.39 for $d_{\rm SOAP}$ $D$) are higher than PR's. The disagreement is recorded, not resolved.

**Also expected, not scored:**
- $\hat\rho^{\rm E1}_K$ nonincreasing from 32 to 128 at the five H-lc points;
- the rounding check (ii) at most $5\times10^{-12}$;
- reproduction (i) at most $10^{-13}$.

## 6. The $K_{\rm rt}$ this implies (Deriv. §9; θ_150 only, preliminary)
- The derived $K_{\rm rt}$ exceeds 32 at every 2a point: E1's prefactor alone needs about 80 (decaying regime); a pair needs about $4k^*$ ([bench] $k^*\approx30$ gives about 120).
- Competing terms have no derived bound.
- **Candidate:** $K_{\rm rt}=128$, E2, $W=8$, $f=\tfrac12$; $\delta(128)=\beta_{\rm E2}(\le0.1\%)+$ the measured spread. §5 is triggered.
- **Expected branch:** D2′ about 50%, D2 about 25%, D3 about 20%, D4 about 5%.

## 7. Provenance items the check logs (consolidated note 7)
- `REPRO OK`/`FAIL`: the verdict of the newest `check_repro` log on the node, recorded; it is not an abort for the numpy check.
- The dtype of every vector read (float64 expected).
- The actual largest relative discrepancy between `rootR.radius_from_norms` and the logged $\hat\rho$, and between `rootR` and the numpy port of `tf_check.radius`.

## 8. Note to A1-T-rootlin (consolidated note 8; the main agent relays it)
- **Either sign of the ratio is possible.** Deriv. L2 and L2.6 show that a last-block tanh pole (tanh1, the logged leader at six of the seven 1a points) is **not** a singularity of the read-out under H-A. The LayerNorm after it replaces it by a pair of −1/2 points, at relative distance about $|A/C|^{1/2}/|\eta_0|$:
  - one member inside $|\eta_0|$ makes R smaller than the linearised edge (ratio > 1, as pcg2's 1.19);
  - both outside make it larger (ratio < 1, F2's sign).
- **Earlier-block and softmax leaders (2b, L2′)** can put singularities nearer than their pair (accumulation), with no derived asymptotics.
- **For your orders:** the root test at 24/32 is not stable at these points (Deriv. §8–§9). Use the $K_{\rm rt}$ this task settles, or state 24/32 as a truncation.
- Nothing here is a measurement of your ratio. The lemmas are in `theory/inbox/` until merged.
