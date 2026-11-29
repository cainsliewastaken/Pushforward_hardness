# A1-T-asym: contract v3 (worker submission, 2026-11-28 23:00)

**Task:** `active/A1-T-asym.md`. **Supersedes** contract v2 (`2026-11-28_2100_worker_A1-T-asym-contract-v2.md`, PASS ×4).

**Why v3: the blind check landed in branch D3** (commit a358ee1, A1TASYM CHECK OK, `calib/proj/asym_check/`):

The rows are the checks; the columns give the result and the frozen prediction it missed or met.

| Check | Result | Frozen prediction |
|---|---|---|
| C0 | PASS | pass |
| C1 | 3 of 5 points; $d_{\rm SOAP}$ $D$/$F$ at 88% against the 90% threshold | 5 of 5 |
| C2 | FAIL: 2 of 7 in their assigned class | at least 6 of 7 |
| C3 | FAIL: 2 of 7; M3 worst by BIC everywhere | 4–6 of 7 |
| C4 | PASS by its letter | pass |

- Theory admin's record: `calib/asym_after_theory.md` (11 held, 14 missed). Its audit of the derivation: `calib/asym_derivation_theory.md` (B1–B3).
- I have now read `check.json`, `check.log` and `pred.json`. The v2 predictions are frozen (commit 4d7c950), and nothing in v3 changes how they are scored.
- **v3 is new content**: an explanation of the miss, one CPU diagnostic on saved data, and new frozen predictions. It is not a return without change (R-H14).

## v3 changes

The rows are the required changes; the columns give the source and where each is applied.

| Change | Source | Where |
|---|---|---|
| Split the paths by **position**: at position 0, causal attention has one key, so it is linear and its softmax is trivial. An LN output then enters the residual stream linearly (attention value path), and B1's "no linear path" fails there | coordinator; after-run §3.1 | §2.1 (L2′-pos), §2.2 catalogue |
| **Coherence is the leading case**: one position-0 function, copied into the about 6 sequences of $D$ that share its first token, carries about all of $n_{32}^2$; $\kappa=0.844$ | after-run §2.1(a) | §1, §2.3 (model M-coh), D0 (§3) |
| **ζ is complex** (measured $k^*$ = 2.2–6.5; slow beats of period $\pi/\mathrm{Im}\,\zeta$ = 7–22); a beat-covering estimator **E4w** and a vector-pencil estimator **E4c** | after-run §2.1(c), §3.3, §3.5; derivation audit B2 | §2.2 (L2.4c), §2.4 (E4w, E4c), §5 |
| **§8's competing-terms reading is dropped**: C4 refutes it in substance (one function, not many competitors), and M3 is never selected. T2(g) is kept only as a property of the model | after-run §2.1(a), §3.4 | §1, §2.5 |
| **C2 is judged against the bound of T2(f)**: at orders 20–32 the bound allows ±8%, so the C2 result is uninformative there; at order 128 the rule is informative | after-run §2.1(b), §3.6 | §2.4 (bounds table), §5 (C2-128) |
| **Fix B1** (row 3): restored at position 0 only, with the induced-zero caveat (H-3/2); absent at positions ≥ 1 | derivation audit B1, as amended by after-run §2.2 | §2.2 (L3-pos, catalogue) |
| **Fix B2** (complex ζ generic): the pair can raise $\hat\rho$; the rate gap is $\mathrm{Re}\,\zeta$; coherent dips; T2(f)'s "only mechanisms" withdrawn; the pcg2 basis was an expectation, not a derivation | derivation audit B2 | §2.2 (L2.4c), §2.4 |
| **Fix B3** (T3): $K_{\rm rt}>32$ is required by the measurement, not implied by the model; the model cases are stated with their conditions | derivation audit B3 | §2.5 |
| Minor derivation edits: L1 $\lvert\Gamma\rvert^2$; L2.6 addition; L2′ 2b attention precision; T2(c) "H-lc only"; T2(g) sign and the 2.3% figure as a truncation | derivation audit | §2.6 |
| **First measurement D0**: dedupe the saved full array by position-0 function (CPU only, saved data), with its rule and predictions fixed now | after-run §4 (recommendation 1) | §3 |
| **New frozen blind predictions for §5** (rule PR3, structural predictions S1–S3, E4w), scored alongside v2's frozen PR | after-run §4; derivation audit P1 | §4 |
| §5 delta: save position-0 coefficient vectors; add E4w, E4c, PR3 and C2-128 | after-run §3.5, §4 | §5 |
| **What v3 can and cannot deliver for 1b**, plainly | coordinator; after-run §4 | §6 |

---

## 0. Restatement (charter §6)
- **Goal (owner):** an optimizer derived from the theory's target $d^*$ (BEST_STEP Theorem 5: the lowest-loss step inside $R$). $R$ is the owner's definition and is not in question.
- **Object:** the finite-order estimator $\hat\rho_K$ of the Cauchy–Hadamard radius $\rho$ along a direction [truncation: finite $K_{\rm rt}$, a parameter].
- **Stage:** a theory task that blocks the A1 stage 1b contract ($K_{\rm rt}$, $\delta$, and the edge criterion).
- **Scope:** θ_150, seed 5, CE, the 1a points; 1 seed, 1 state, preliminary throughout.

## 1. What the check showed (measured; preliminary)

**(a) One function dominates.**
- The top (sequence, position) is (56, 0), with share 0.1666660 of $n_{32}^2$. The "fastest sequence" (364) has the same share and the same $\hat\rho_{32}$ = 2.443865.
- **Position 0 depends only on its own token.** Causal attention over one key is the identity mixing, so every sequence with the same first token has an identical position-0 read-out function.
- So about 6 identical copies carry about 0.99999 of $n_{32}^2$, and the aggregate is one real-analytic function of $\eta$ with values in $\mathbb R^{V}$, repeated.
- The coherence estimate is $\kappa$ = 0.844 (two-dimensional fraction 1.000).
- **This refutes §8's competing-terms reading.** C4 passed only because it counted sequences, not distinct functions.

**(b) Fast oscillation (L1, coherent).**
- At $d_{\rm SOAP}$ the second differences of $\log e_k$ alternate in sign with period about 2 ($\theta'\approx\pi/2$).
- At the solver points they repeat with period 3 ($\theta'\approx\pi/3$), and the envelope is a staircase: $j$ = 17, 17, 17, 20, 20, 20, …
- C1's 88% at order 32 is two dips that skip an index ($11\to13$, $18\to20$).

**(c) Slow beats (complex ζ).**
- M2 selects complex ζ with $\mathrm{Im}\,\zeta>\mathrm{Re}\,\zeta$ everywhere: $d_{\rm SOAP}$ $0.040+0.445i$ ($D$) and $0.045+0.445i$ ($F$); elsewhere $\mathrm{Re}\,\zeta$ 0.055–0.095 and $\mathrm{Im}\,\zeta$ 0.14–0.18.
- So $k^*=1/|\zeta|$ = 2.2 ($d_{\rm SOAP}$) and 4.9–6.5 (elsewhere). The beat period $\pi/\mathrm{Im}\,\zeta$ is 7.1 ($d_{\rm SOAP}$, covered by $W=8$) and 17–22 (elsewhere, **not covered**).
- C3's failures at the growing points are linear extrapolations through part of one beat (M0 predicted 1.016–1.022; measured 0.96–1.00).

**(d) The prefactor.** M1's free exponent sits at 1.44–1.5 at six of the seven points (the clip is 1.5). This is unreliable under (b) and (c), since M1 cannot carry the oscillation, but it does not exclude $\alpha=\tfrac32$ (position-0 row 3, §2.2).

## 2. The revised derivation (to be submitted as derivation v2 to `theory/inbox/`; the statements below are its content)

Kept from derivation v1, as merged by the theory admin: L1, L2.1–L2.3, L2.5, L2.6, L2′ 2a, the existence and location parts of L2′ 2b, T1 (H-iso restated below), and T2(a)–(e′). Withdrawn or replaced: L2.4's consequences for complex ζ, L3, catalogue row 3, T2(f)'s "only mechanisms", §8's reading, and T3's "implied".

### 2.1 L2′-pos: the path split by position [exact for the operation order of `series.taylor` with a causal mask]

**Position 0** (one admissible key):
- the attention weights are identically 1, so there is no softmax source;
- attention output $=W_o W_v\,\mathrm{LN}_a(h)$ is **linear in the attention-LN output**, so an LN_a output enters the residual stream linearly;
- the MLP path stays non-linear: $\tanh(W_1\mathrm{LN}_m(h))$.

**Positions $t\ge1$:** as derivation v1 (L2′), as audited. Attention mixes ≥ 2 keys, and every LN output reaches the residual stream only through softmax or tanh.

Position-0 functions also feed every later position (as a key and a value). There they enter through a softmax, so the 2b and row-4 rules of positions ≥ 1 apply to their effect on later positions.

### 2.2 Catalogue by position (replaces the v1 catalogue)

The rows are the source types; the columns give the result at position 0 and at positions ≥ 1, each with its exponent $\alpha$ and mark.

| Source | Position 0 | Positions ≥ 1 |
|---|---|---|
| 1. final-LN variance zero | −1/2 point; ½; exact | same |
| 2a. last-block MLP tanh pole | L2 pair at the final-LN zeros, generic complex ζ (L2.4c); ½ once $k\gg k^*$; exact under H-A | same |
| 2b-softmax pole | **does not occur** (softmax ≡ 1); exact | row 4; open |
| 2b-tanh pole of a block that is not last | **two paths:** via the next block's LN_a and the linear value path → −1/2 induced points (L2) plus a +½ point at the final LN (L3-pos); via the next block's LN_m and tanh → accumulation (row 4). Mixed; the row-4 part is open | row 4; open |
| 3. LN_a variance zero (genuine or induced) → value path → residual stream → final LN | **+½ point plus induced −1/2 points nearby** (L3-pos); exponent 3/2 only under H-3/2; exact under H-A$'$ | **absent**: no linear path (B1) |
| 3′. LN_m variance zero → tanh | row 4 (accumulation); open | row 4; open |
| 5. coalescing LN zeros | pole-like; 0; exact | same |

**L3-pos [exact under H-A$'$; position 0 only].**
- $h=b(\eta-\eta_1)^{-1/2}+$ analytic, so $\mathrm{LN}_f(h)$ is analytic in $\varsigma=(\eta-\eta_1)^{1/2}$ (the proof of L2.1 with $\varepsilon\to\varsigma$).
- Its odd part gives a +½ point ($\alpha=\tfrac32$). The zeros $\varsigma_\pm$ of the corresponding $Q(\varsigma)$ give −1/2 points at $\eta_1+\varsigma_\pm^2$ (B1's note).
- **H-3/2** (a hypothesis): those induced points lie farther than $|\eta_1|$. Only under H-3/2 does $\alpha=\tfrac32$ lead.

### 2.3 Model M-coh: the leading case (one dominant function, coherent) [exact given T1 and H-iso for that function]

**H-iso (restated):** within $|\eta|<\rho e^{g}$, the dominant position-0 function $f^{(0)}:\mathbb C\to\mathbb C^{V}$ has finitely many algebraic singularities: rows 1, 2a, 3 (position 0), 5.

Then $n_k^2=m\,\|c^{(0)}_k\|^2+r_k$:
- $m$ is the number of copies (sequences sharing the token);
- $r_k$ is the rest, decaying at a rate gap $\ge g$ relative to $f^{(0)}$;
- $c^{(0)}_k=2\,\mathrm{Re}\sum_qa_q\,k^{-\alpha_q}\eta_q^{-k}/\Gamma(1-\alpha_q)\,(1+O(1/k))$, summed over the singularities in the upper half-plane.

For an L2 pair with complex $\zeta$ around $\eta_0$ (members $\eta_\pm\approx\sqrt{\eta_+\eta_-}\,e^{\mp\zeta}$):
$$\|c^{(0)}_k\|^2\approx|\eta_+\eta_-|^{-k}\,|P_k(\cosh\zeta)|^2\,\big(S+\mathrm{Re}(Q\,e^{-2ik\arg\eta_0})\big),$$
with $\kappa=|Q|/S$. So the norm has three factors:
- **rate:** the geometric mean for $k|\zeta|\ll1$, tending to the nearer member, with log-rate gap $\mathrm{Re}\,\zeta$, as $k\,\mathrm{Re}\,\zeta\gg1$;
- **fast oscillation:** period $\pi/\theta'$, depth $\kappa$ (L1);
- **slow beat:** $|P_k(\cosh\zeta)|$ near $x\in[-1,1]$ behaves like $|\cos((k+\tfrac12)\mathrm{Im}\,\zeta-\pi/4)|\,k^{-1/2}$, damped by $e^{k\,\mathrm{Re}\,\zeta}$. It has period $\pi/\mathrm{Im}\,\zeta$, with coherent near-zeros.

[truncation: L2.4c's uniform form; the interaction of the fast and slow terms is taken as a product (an approximation); parameters $\zeta$, $\kappa$, $\theta'$.]

### 2.4 The estimator's response under M-coh (exact bounds; replaces T2(f))

**L2.4c [quoted plus exact].**
- For complex $\zeta=u+iv$ the pair's log-slope is $\mathrm{Re}[\zeta\,g((k+\tfrac12)\zeta)]$, with the uniform expansion extended off the real axis [quoted; the truncation as L2.4].
- The rate gap is $u=\mathrm{Re}\,\zeta$.
- For $k|\zeta|\ll1$ the slope term is $\tfrac12k|\zeta|^2\cos2\varphi$, which is negative for $\varphi>\pi/4$. So **a pair alone can raise $\hat\rho_K$**, and T2(f)'s "only mechanisms" is withdrawn.

**T2(f′) [exact].**
- **The slope error from a bounded perturbation.** If $\log e_k=$ linear $+\,p_k$ with $|p_k|\le P$ over the fit range of length $L$ (odd), the slope error is at most $c_LP$, with $c_L=\sum|k-\bar k|/\sum(k-\bar k)^2=3/L$.
- The rows below are the orders; the columns give $c_L$, the bound with covered dips ($P=\tfrac12\log2=0.347$), and E1's prefactor bias $\alpha s_K$ for a decaying sequence at $\alpha=\tfrac12$ and $\alpha=\tfrac32$ ($s_{128}$ = 0.01155 exact, theory admin; the others approximate, exact values in the scripts).

| $K$ | $c_L$ | $c_L\cdot0.347$ | $\tfrac12s_K$ (decaying) | $\tfrac32s_K$ |
|---|---|---|---|---|
| 24 | 0.231 | 8.0% | 4.9% | 14.7% |
| 32 | 0.176 | 6.1% | 3.1% | 9.3% |
| 48 | 0.120 | 4.2% | 1.8% | 5.4% |
| 64 | 0.0909 | 3.2% | 1.3% | 3.8% |
| 96 | 0.0612 | 2.1% | 0.80% | 2.4% |
| 128 | 0.0462 | 1.6% | 0.58% | 1.73% |

- "Covered" needs every period ($\pi/\theta'$ and $\pi/\mathrm{Im}\,\zeta$) at most $W$. When a beat period exceeds $W$, $P$ has no bound (coherent near-zeros), and so neither has E1's error.
- **Consequence:** the 24→32 changes (1.7–9.3%) are within the covered-case bound at orders 24–32. **E1 cannot reach 1% at any order up to 128**: its worst case at 128 is 1.6% + 0.58% = 2.2% (α = ½, covered), and 3.3% under H-3/2.

**E4w (new estimator; a stated parameter $W_4$) [exact on M-coh's pure single-type form, with beats covered].**
1. Start with $b_0$ = the E1 slope.
2. For each $k$ in the fit range $[\lfloor(K+1)/2\rfloor,K]$, select $j_k=\arg\max\{\log n_j-b\,j:\ |j-k|\le W_4/2,\ j\in\text{fit range}\}$.
3. Fit $(1,j,\log j)$ by least squares through the distinct $j_k$. That gives $b_1$, and $\rho=e^{-b_1}$.
4. Iterate steps 2–3 three times (fixed).
5. Settings: $W_4=24$, which is at least the longest measured beat period (22). Fewer than 3 distinct points gives NaN.

Detrending makes the envelope pick beat peaks whether the sequence grows or decays. The centred window avoids v1's left-end shift. The log term removes the prefactor (as E2).

**E4c (new estimator; parameters stated).**
- The vector matrix pencil on the dominant position-0 function's coefficient vectors $c^{(0)}_k\in\mathbb R^V$, $k=k_0..K$, with $k_0=8$, pencil length $L_p=12$ and rank $Q=4$ (two conjugate pairs; $Q$ = 2 and 6 are reported too).
- Its outputs are the eigenvalues $\lambda_q$, with $\rho^{\rm E4c}=1/\max|\lambda_q|$, the angles $\arg\lambda_q$ and the modulus ratios.
- [truncation: an exponential model of $k^{-\alpha}$ prefactors; the bias in $\log\rho$ is $O(\alpha/\bar k)$; parameters $k_0$, $L_p$, $Q$.]

**C2 judged against T2(f′) (replaces the 1e-3 rule).**
- **At orders 20–32:** a step $|\Delta\log\hat\rho^{\rm E1}|$ is consistent with M-coh if it is at most $(c_{L(K')}+c_{L(K'+1)})P+\alpha|s_{K'+1}-s_{K'}|$. With covered $P$ that allows about 0.15 per step, so every observed step is consistent.
- **The 1a C2 result is uninformative** about H-lc against oscillation. This is a post hoc reading, not a re-score; the v2 scores stand.
- **At order 128** the rule becomes informative (§5, C2-128).

### 2.5 $K_{\rm rt}$ (fix B3) and the dropped reading
- **$K_{\rm rt}>32$ is required by the measurement:** five 2a points change by at least 1.7% from 24 to 32.
- **Model cases with their conditions:**
  - E1 with an isolated −1/2 point needs $K\approx80$ for the prefactor alone, and never reaches 1% once the T2(f′) term is added;
  - E2 or E4w with a pair needs $K\zeta$ large: with the measured $|\zeta|\ge0.15$, $K\ge32$ already passes the crossover ($k^*\le6.5$). What remains is the beat-coverage condition ($W_4\ge\pi/\mathrm{Im}\,\zeta$) and $c_L P_{W_4}\le1\%$, i.e. $P_{W_4}\le0.22$ at $K$ = 128.
  - $P_{W_4}$ is not derived; it is measured in §5.
- **§8's competing-terms reading is dropped.** T2(g) stays as a property of the two-term model, with the sign typo fixed: $\Delta\log n_k=\log r_1-\alpha\Delta\log k+\tfrac12\Delta\log(1+we^{-2gk})$. Its "about 3%" is replaced by about 2.3% [truncation: the window-centre approximation].

### 2.6 Minor edits carried into derivation v2
- L1: write $|\Gamma(\gamma)|^2$ in the $S$ term and $\Gamma(\gamma)^2$ in the $Q$ term.
- L2.6: an induced zero with $|\eta_\pm|>|\eta_0|$ is not a Theorem 3 source, but it is a read-out singularity. Theorem 3.2 stands.
- L2′ 2b, into attention: only the diagonal score $S_{t,t}$ has $(\eta-\eta')^{-1}$; the off-diagonal scores have $(\eta-\eta')^{-1/2}$. Both give essential singularities.
- T2(c) step 4: "under H-lc" only.

## 3. D0, the first measurement: dedupe the saved full array by position-0 function (CPU only, saved data; rule and predictions fixed now)

**Input:** `$SCRATCH/hn_logs/bso_A1s1a_pilot/coeffs/d_soap_D_K32_full.npy`, shape (33, 1024, 32, 256), float64.
- Its md5 is checked against the pilot manifest (4e19aff1…), and the md5 of `results.json` against the pinned b4d0304246309797baa13dc571fe59bc.
- No other input. The tokens are not needed.

**Rule (exact).**
1. Let $v_s=c[:,s,0,:]$ (33 × 256), the position-0 coefficient vectors. Key: $v_s[0]$ and $v_s[1]$, each divided by $\max|c[0,:,0,:]|$ and rounded to 9 significant digits. Group the sequences by key.
2. Verify each group: $\max|v_s-v_{s'}|/\max|v_s|\le10^{-12}$ over all 33 orders. A group that fails is split by exact equality of the full $v_s$, and the split is reported.
3. Report the number of distinct functions $G$, the group sizes, and the largest group $g^*$ with size $m^*$ (largest share of $n_{32}^2$).
4. Decompose $n_k^2$ at $k$ = 16, 24, 32 into four shares: $m^*\|v_{g^*}[k]\|^2$; the other position-0 groups; positions ≥ 1; and the total.
5. For the dominant function's $\|v_{g^*}[k]\|$: E1, E2 and E4w at orders 24 and 32; E4c with $Q$ = 2, 4, 6 ($k_0=8$, $L_p=12$), giving $|\lambda_q|$, $\arg\lambda_q$, and the modulus ratio of the two largest pairs; and the coherence $\kappa$ as in C4.
6. Write `d0.json` with a manifest. The log carries provenance as in `run_a1tasym_check.sh`: commit, clean tree, md5s, REPRO line, dtype.

**Predictions (fixed now; D0's pass rule is items 1–3).**
1. $G\in[245,256]$. The first token is uniform over $V=256$ (`ys.draw`: `x[:, 0] = randint`), so the expected count of distinct tokens is $256(1-(255/256)^{1024})=251.3$.
2. $m^*=6$. The C4 share is $0.1666660\approx1/6$ per copy.
3. The dominant function's share of $n_{32}^2$ is at least 0.999, and at least 0.99 at $k=24$.
4. *Reported, not in the pass rule:*
   - the share at $k=16$ is at least 0.9;
   - E4c with $Q=4$: two conjugate pairs with $|\arg\lambda|\approx\pi/2\pm0.445$, i.e. 1.13 and 2.02 (each ±0.2); modulus ratio $e^{2\,\mathrm{Re}\,\zeta}\approx1.08$ (1.03–1.15); $\rho^{\rm E4c}\in[2.30,2.45]$, central 2.38.

**If D0 fails** ($m^*\ne6$, the share below 0.999, or $G$ outside the range): the coherence reading is wrong. Stop: no §5 request, and a revised explanation first (D3′).

**Cost:** numpy on the login-node CPU, reading 2.2 GB through mmap: about 2–4 min. No GPU. Through `bench/runq.sh` under the owner's compute rules. The scripts `a1tasym_d0.py` and `run_a1tasym_d0.sh` follow `run_a1tasym_check.sh`'s provenance standard and are written and audited before they run.

## 4. New frozen blind predictions for §5 (order 128), written before any order above 32 is seen

These are frozen with this contract's commit (md5 logged by the §5 wrapper). They are scored alongside v2's frozen PR (commit 4d7c950), which stays as it was. Machine-read block:

```json PREDICTION_INPUTS_V3
{
 "rule": "PR3: rho_inf = rho32_E1 * exp(-0.5 * s_32(regime)); E1_K = rho_inf * exp(0.5 * s_K(regime of rho_inf)); E4w_K = rho_inf",
 "points": [
  {"point": "d_soap",          "set": "D", "rho32": 2.4465, "scored": true},
  {"point": "d_soap",          "set": "F", "rho32": 2.4514, "scored": true},
  {"point": "start_lbmin",     "set": "D", "rho32": 0.9184, "scored": true},
  {"point": "start_pcg2",      "set": "D", "rho32": 0.8394, "scored": true},
  {"point": "run_zero_chk1",   "set": "D", "rho32": 0.2010, "scored": true},
  {"point": "run_d_soap_chk1", "set": "D", "rho32": 0.2042, "scored": true},
  {"point": "run_lbmin_chk1",  "set": "D", "rho32": 0.2018, "scored": false}
 ],
 "E4w_orders_scored": [64, 96, 128], "E1_orders_reported": [48, 64, 96, 128],
 "hit_tol_ln": 0.01, "pass_E4w": {"of": 18, "need": 14},
 "S1_tol_P": 0.347, "S3_tol": 0.005
}
```

**Rule PR3 (derived).**
- The leading case is 2a with $k^*\le6.5\ll32$, so its exponent is $\alpha=\tfrac12$ (§2.3).
- The oscillation is zero-mean in the slope, to the size of T2(f′).
- So E1 at 32 is biased by $\tfrac12s_{32}$ in its regime, and the limit is $\rho_\infty=\hat\rho_{32}e^{-\frac12s_{32}}$.

**Approximate values** (the scored values are the script's exact outputs, with exact $s_K$). The rows are the points; the columns give $\rho_\infty$ (= E4w at every order) and E1 at orders 48, 64, 96 and 128.

| Point | $\rho_\infty$ (= E4w) | E1 48 | E1 64 | E1 96 | E1 128 |
|---|---|---|---|---|---|
| $d_{\rm SOAP}$ $D$ | 2.372 | 2.415 | 2.402 | 2.391 | 2.385 |
| $d_{\rm SOAP}$ $F$ | 2.377 | 2.420 | 2.407 | 2.396 | 2.390 |
| `lbmin` start | 0.899 | 0.912 | 0.909 | 0.906 | 0.904 |
| pcg2 start | 0.822 | 0.833 | 0.831 | 0.828 | 0.826 |
| check-1, run from 0 | 0.1968 | 0.1996 | 0.1989 | 0.1982 | 0.1978 |
| check-1, run from $d_{\rm SOAP}$ | 0.1999 | 0.2028 | 0.2020 | 0.2013 | 0.2010 |
| check-1, run from `lbmin` (2b; reported only) | 0.1975 | 0.2004 | 0.1997 | 0.1990 | 0.1986 |

- **Agreement with M2:** an independent read of PR3 is M2's nearer-member rate, $e^{-(b+u)}$ from check.json. It gives 2.382 ($D$), 2.391 ($F$), 0.822 (pcg2) and 0.938 (`lbmin` start, outside PR3's range), and 0.207 at the check-1 points (above PR3's 0.197–0.200, where M2 is poorly identified with beat period 17–22). It is reported, not scored.
- **Scored:**
  - E4w hits ($|\ln\text{err}|\le0.01$) at orders 64, 96 and 128 at the six 2a points: pass at 14 of 18;
  - E1 against PR3: reported out of 28;
  - v2's frozen PR: scored as frozen.

**Structural predictions (derivation audit P1, revised for M-coh).**
- **S1:** at the six 2a points, $|\log\hat\rho^{\rm E1}_K-\log\hat\rho^{\rm E1}_{128}|\le(c_{L(K)}+c_{L(128)})\cdot0.347+\tfrac12|s_K-s_{128}|$ for $K$ = 48, 64, 96. This is **C2-128**. A violation means a drift beyond oscillation plus prefactor, so the mechanism is incomplete. Predicted: holds at 6 of 6.
- **S2:** $\hat\rho^{\rm E4w}_{128}\le\hat\rho^{\rm E1}_{128}$ at the six 2a points (removing the prefactor lowers the estimate). Predicted: 6 of 6.
- **S3:** $|\hat\rho^{\rm E1}_{F,128}/\hat\rho^{\rm E1}_{D,128}-1|\le0.5\%$ along $d_{\rm SOAP}$. The dominant position-0 function is a function of the token alone, so if that token occurs in $F$ (about 8 copies expected), both sets share it [exact for identical functions; the occurrence is probable, not certain: $1-(255/256)^{2048}\approx0.9997$]. This replaces v1's T2(g)-based "$\rho_F\le\rho_D$".

**My expectations:** E4w 10–16 of 18 (a pass about 45%); S1 about 70%; S2 about 80%; S3 about 85%.

## 5. §5 (order 128), revised: the delta from contract v2 §5
- **Unchanged:** the 7 points and 8 tests, $K_{\max}=128$, checks (i) and (ii) (non-dyadic $s$ = 1.1 and 3), the input md5 checks, `run_a1tasym_hi.sh`'s provenance (which follows `run_a1s1a.sh`), the smoke test and its gates (900 s, 60 GB), cost about 4.4 min, memory 15–25 GB.
- **Added (code delta, audited before the run):**
  - (a) Save the position-0 coefficient vectors $c[:,s,0,:]$ for all sequences: $(129\times N\times256)$ float64, 0.27 GB per $D$ test and 0.54 GB for $F$, about 2.4 GB in total on `$SCRATCH`; and run D0's dedupe (rule of §3) on each test at order 128.
  - (b) Compute E4w at every order, and E4c on the dominant function at order 128.
  - (c) Score PR3, S1–S3 and v2's PR; report $P_{W_4}$, the measured residual range of the E4w fit.
  - (d) Disk about 2.7 GB in all; time about +1 min (writes).
- **Run gate:** after v3 is audited and D0 has passed, the main agent asks the owner for the smoke test and then the run, each described, under the compute rules. Without the owner's yes it does not run.

## 6. What v3 can and cannot deliver for stage 1b (θ_150, seed 5, preliminary)

**Can:**
- **An explanation** of the 1a instability: one coherent position-0 function, its fast L1 oscillation, its complex-ζ beats, and the prefactor. This is checked by D0 on saved data.
- **E1's error bound** at each order (§2.4 table): at $K_{\rm rt}=128$ it is about 2.2% when the beats are covered by $W=8$ and α = ½ (3.3% under H-3/2). Where beats are not covered (the solver points), there is no bound; only a measured spread.
- **A measured test** (§5) of whether E4w is stable to 1% at order 128 at these points.

**Cannot:**
- **A derived 1% guarantee** at any affordable order. The theory admin's conclusion stands: **E1 cannot reach 1%** at orders up to 128. E4w reaching it depends on $P_{W_4}$, which is measured, not derived.
- Anything at other states, seeds or losses.
- Membership at $\rho=1$ (BEST_STEP §8).
- Bounds at 2b- or row-4-led points.
- A verification of H-lc or H-3/2.

**So 1b's choice, for the owner:**
- **(i) E1 at $K_{\rm rt}=128$ with δ about 2–3%:** 2.2% where beats are covered, and the measured spread elsewhere. About 26 s per root test at $N$ = 1024.
- **(ii) E4w at $K_{\rm rt}=128$ with δ about 1%,** only if §5 passes (E4w at least 14 of 18 hits, and $|\hat\rho^{\rm E4w}_{96}/\hat\rho^{\rm E4w}_{128}-1|\le1\%$ at 5 or more of the 6 2a points).

δ and the 1% target are 1b tolerances that need the owner's approval (consolidated note 5).

## 7. Decision rule
- **D0 fails:** stop. A revised explanation first (D3′). No §5 request.
- **D0 passes:** request §5 from the owner.
- **§5, E4w passes** (as in §6 (ii)), and S1 holds at ≥ 5 of 6: 1b may take option (ii), with δ = the measured E4w spread + $O(1/K^2)$, once the owner approves.
- **§5, E4w fails, S1 holds:** 1b takes option (i), δ about 2–3%, as numbers for the owner.
- **§5, S1 fails at ≥ 2 points** (drift beyond the bound): M-coh is incomplete, so D3 again. 1b takes nothing from this task.
- **Where results go:** the SOAP fact ($\hat\rho$ of $d_{\rm SOAP}$ to order 128 on $D$ and $F$) to `knowledge/inbox/`, labelled preliminary; derivation v2 to `theory/inbox/`; the rest to `active/inbox/`.

## 8. Pre-run checklist (charter §6)
- **Objects:** $\hat\rho$ by E1, E2, E4w and E4c, against each other and against M-coh. $\rho$ itself is not computed; no stand-in gets a theory name.
- **Orders:** 0–32 (D0) and 0–128 (§5), all parameters.
- **Predictions:** §3 (D0) and §4 (§5), frozen with this contract.
- **Cost:** D0 about 2–4 min of CPU; §5 about 5.5 min of GPU plus a 40 s smoke.
- **What would change the next step:** §7.

## 9. Done, and verification
- **Done:**
  - derivation v2 submitted;
  - D0 has run, with its verdict;
  - §5 has run if the owner approves, with PR3, S1–S3, v2's PR and E4w scored;
  - the 1b options in §6 are stated as numbers.
- **Verified by:**
  - the theory admin's audit of derivation v2 and its after-run records;
  - the pre-registered rules in §3–§4, applied by audited scripts with provenance;
  - the four-admin audit of this contract.

  I do not grade my own work.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorems 1.1, 3.1, 3.2 and 5, and §8, as in v2 (G′ not assumed);
  - derivation v1 parts merged by the theory admin (L1, L2.1–L2.3, L2.5, L2.6, L2′ 2a and 2b location, T2(a)–(e′)).
  - New: L2′-pos, L3-pos, M-coh, L2.4c, T2(f′), E4w and E4c, to be submitted as derivation v2 (`theory/inbox/`). Nothing in 1b rests on them until they are merged.
  - Quoted results: Olver's uniform asymptotics (extended to complex ζ, marked), the transfer theorem, and the Legendre generating function.
- **Facts used:**
  - F10 and F12 (preliminary);
  - the pilot `results.json` (md5 pinned);
  - the check outputs `calib/proj/asym_check/` (commit a358ee1; preliminary): C1, C2, C3 and C4 values, the M2 parameters, κ.

  **To be produced:** D0's result (to `active/inbox/`); the §5 SOAP fact (to `knowledge/inbox/`).
- **Tried before:**
  - contract v2 and its check (D3), which v3 explains;
  - `closed/`: nothing on this;
  - OH6: covers part 1 of its settle conditions only;
  - A1-T-rootlin: L2′-pos matters to it too (position-0 leaders); shared through `theory/inbox/`.
  - **What is different:** the position split, coherence, complex ζ, and the new estimators. **Why it can change the answer:** the 1a and check data are explained by mechanisms v2 assumed away.
- **Movement history:** `STATUS.json` A1-T-asym: proposed; v1 blocked; v2 PASS; check run in branch D3. v3 brings new content (an explanation and new predictions). **Stuck loop: no.**
