# Knowledge admin gate: P4, the information gap against a perfect K-step memory (`held/active_admin/proposals/P4_memory_horizon.md`, rev 1), 2026-11-29
Calibration: PASS this session.

**R-H0b: not measured.** No fact measures the decrease of a transported K-batch mean. P2 gives the two ends: SOAP's EMA m (corner a) and $g_D$ (corner b) [F20]. F4 gives only m's error energy.
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "The 1024-sequence gradient uses 32× the data, so it is not what memory gives."

**Numbers checked against F20 and `bso_A1s3_r1`:** θ_150 a 0.00188, b 0.06896 (edge); θ_500 a 0.00098, b 0.01709. All match. F8's quote is verbatim.

**Row items:**
- **R-H2 PASS.** The region is labelled as the root-test estimate, and the edge flag is reported per corner.
- **R-H11 PASS.** Labelled 1 seed, 2 states, CE, preliminary.
- **R-H12 PASS** once the citations below are fixed. The fact goes to `knowledge/inbox/`, which is right: it is a fact about SOAP's memory.
- **R-H14 PASS.**
- **R-S1 PASS.**
- **R-S2 PASS.** I_K is named a stand-in (equal weights), and the decision does not rest on the ½.

**Required fixes:**
1. **Cite F20 by id.** QUOTE: "the P2 result (`bso_A1s3_r1`; 1 seed, 2 states, CE; preliminary; to go through the knowledge admin)". It is now merged as F20.
2. **Give F4's full label.** QUOTE: "F4 gives m's noise energy, 0.20 of the batch gradient's (one seed)". F4 is one state (CE, rate 0.02, step 105, an untuned rate) and session output only, with no saved log. Say so, and do not use it as a basis for predictions.
3. **Carry F20's flag.** At θ_500, the stage-3 and late-state code paths disagree on $L_D(\theta)$ (2.548147 vs 2.549817). I_K must be computed in the stage-3 path (`a1s3_split.py`) so that R(K) shares one denominator with F20's corners. State this.
4. **Pin the replay.** I_K uses SOAP's own past batches, replayed by the state code. The fact must pin the replayed pool (the indices or md5 of the K batches) and the state md5s (theta_500 abecb63c…, d_soap 76869d38…, as in F20).

R-H0b: NOT_MEASURED
ROW: PASS

---
## Rev 2 audit (2026-11-29, md5 47856bfc0aeb69f86d2d5456bb2c3b89)
A knowledge NUMBER AUDITOR checked the numbers and the R-H0b+ search (part-audit). 25 numbers match: F20 corner a, the KG2 flag values, the state md5s, F4's 0.20 with its label, the F8 quote and the cost arithmetic. My rev-1 fixes are applied.

**R-H0b: not measured.** No replayed or windowed K-batch mean appears in any log or inbox. Partly related, and to be cited (R-H0b+): F8 gives the two fresh-data ends of the curve at CE 50/150/300/500. These are soapP_b (one fresh batch) 1.9 / 14.8 / 5.1 / 4.0 and soapP_L (1024 fresh sequences) 6.1 / 70 / 21 / 29, at rate 0.02, one draw, as multiples of SOAP's own decrease. F4's ḡ is a mean of 32 fresh batches.
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "| CE 150 | 14.8 | 70 | 108 | 93 | 13.6 / 10.7 / 7.3 | 107 |"

**ROW: PASS** (with required fixes)
1. **Cite F8's soapP_b and soapP_L columns** as the fresh-batch ends of the dec(K) curve: different rate, linearised cap, one draw.
2. **Fix the root-test time source.** "about 1.7 s each, F20" is not in F20's text; it comes from `bso_A1s3_r1/s150.log` and `s500.log` (1.63–1.75 s). Cite those.
3. **Source or recompute the "5e11 root test" flop figure.** It was not found in any source checked.
4. **Draw the sets under F20's TF32 setting** (off before the draws, as `a1s3_split.py` does), so that R(K) shares its denominator with F20 (KG2).

R-H0b: NOT_MEASURED
ROW: PASS

## Round 3 delta (knowledge admin knowledge_admin4, 2026-11-29; proposal $SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md md5 1480161e10711b60a3e6703a9d7376b2)

Read in full: the proposal (rev 3, md5 checked), the existing note `active/gates/notes/P4_knowledge.md` (rev-1 and rev-2 findings), knowledge/RUNS.md (all rows and the Flags section), FLAGS_2026-11-29.md, soap/FACTS.md F4, F5, F8, F20, KG1–KG3, AUDIT_RUBRIC.md (knowledge row), NOTE_FORMAT.md, theory/ESTIMATORS.md E5–E8. Checked in logs and code: `$SCRATCH/hn_logs/bso_gap/ce.log` (F8), `bso_A1s3_r1/s150.log`, `s500.log`, `held/oh1/v3/PLAN.md`, `bench/stepgap.py` (md5 8d397113…, = F8's), `bench/a1s3_split.py`.

**Rev-1 findings**
- Fix 1 (cite F20 by id): FIXED. Line 46: "F20 gives the two ends: SOAP's EMA m (corner a, at s_A) and g_D (corner b)."
- Fix 2 (F4's full label): FIXED as to the label. Line 48: "It is one state (CE, rate 0.02, step 105, untuned), session output only, with no saved log, and is not used as a basis for any prediction here." Checked: RUNS.md has no xmodel row and no F4 log path; "no log" holds. But the same line calls the quantity "m's noise energy, 0.20 of the batch gradient's", which is new wrong wording (see N4).
- Fix 3 (F20's L_D flag, stage-3 path): FIXED. Line 30: "at θ_500 the stage-3 and late-state paths disagree on L_D, 2.548147 vs 2.549817, F20's flag". `a1s3_split.py`:107 is `pool = sg.bso.make_pool(K)` as cited.
- Fix 4 (pin the replay): FIXED. Line 38: "The fact pins the replayed pool: the K batch indices and an md5 of their token tensors, plus the state md5s (θ_500 abecb63c…, d_soap 76869d38…, as in F20; θ_150 9fd7c960…, 6c6fbf1a…)." The md5 prefixes match F20's provenance.

**Rev-2 findings**
- Fix 1 (cite F8's soapP_b, soapP_L): FIXED as a citation. Line 47: "soapP_b (one fresh batch) 1.9 / 14.8 / 5.1 / 4.0, and soapP_L (1024 fresh sequences) 6.1 / 70 / 21 / 29." These match F8's table. They are cited but never compared with the predictions (N1).
- Fix 2 (root-test time source): FIXED. Line 75: "1.63–1.75 s each in `bso_A1s3_r1/s150.log` and `s500.log`". The logs give 1.73, 1.63, 1.64 s (s150.log:15–18) and 1.75, 1.67, 1.67 s (s500.log:15–18).
- Fix 3 (source of the root-test flops): FIXED. Line 77: "scaled from OH1 v2's counted series_flops(24) = 72F per 32 sequences (held/oh1/v3/PLAN.md §1)". PLAN.md:19 has "series_flops(24) = 49·0.917F + 325·0.083F = 72.0F". At order 32 the same count gives 65·0.917 + 561·0.083 ≈ 106F, so "about 100F" holds. Side note for the active admin: `corner()` uses a 25-point grid (`a1s3_split.py`:158, "25 points"), not 20, so the line term of the cost is about 25% low. That is not a knowledge item.
- Fix 4 (TF32 at the draws, KG2): FIXED. Line 30: "with the sets drawn under F20's TF32 setting (TF32 off before the draws, as `a1s3_split.py` does; KG2)". `a1s3_split.py`:234 sets `allow_tf32 = False`.
- FLAG-6 (root-test error label): FIXED. Line 84 uses the 24→32 self-consistency wording from ACCOUNTS (7), not "error 2–9%". The range +1.1% to +12.5% covers F18's end points. F20's corners (5.0–11.8%) fall inside it.

**New findings in rev 3**
- **N1 (R-H0b+, hard): the predictions are not compared with F8, and F8 contradicts them.**
  - What F8 measures. In `stepgap.py`, `gB = grad_on(th, x, y)` is taken at θ_{k−1} on batch k, the batch SOAP's step from θ_{k−1} uses. So soapP_b is SOAP's P on the current, unseen batch, which is the proposal's K = 1 object (line 35, "K = 1 is the batch SOAP's own step from θ_k uses … which θ_k has not seen"). soapP_L is the same P on 1024 fresh sequences, which is corner b's object.
  - The region cap does not bind at these states. In `bso_gap/ce.log`, "best in R" equals "free" (the uncapped line optimum) for both directions at k = 150, 300 and 500 (lines 32–33, 58–59, 84–85; e.g. k = 150 soapP_b 1.442e-02 both, soapP_L 6.812e-02 both).
  - Ratios read within one path (no cross-path division, so KG2 is respected): dec(1)/dec(32 fresh) = 0.21 / 0.24 / 0.14 at CE 150 / 300 / 500. With SOAP's own line-optimum decrease (the corner-a analogue, `soap_act` "best in R") subtracted: (dec(1) − a)/(b − a) = 0.19 at CE 150 and 0.10 at CE 500.
  - Theory t5's bands (line 56–57) are R(1) 0.03 (0.00–0.08) at θ_150 and about 0.8× that at θ_500 (about 0.024). The F8 values are 2–8 times those bands.
  - Inverted through E6, dec(32)/dec(1) = (1 + r)/(1 + r/32) gives r ≈ 4.4 / 3.7 / 8.3 (CE 150 / 300 / 500) and 2.5 at CE 50. Against this, line 58 has "P(fitted r > 64 at both states) = 70%", and line 59 has the linear-regime branch (K set by the memory budget, 60%), which is the decision branch of line 22.
  - Caveats that may explain part of the gap, none of them stated in the proposal: rate 0.02, not 0.025; a different trajectory; one draw; the F8/stepgap path, not the stage-3 path; real-loss line optima, not the O4 readout. None explains a factor of 3–8 by itself.
  - This is the R-H0b+ worked case (an estimate never compared with a measured fact; cf. FLAG-4). FAIL.
- **N2 (R-H0b+, context): F20's cos(m, g_D) is not cited.** F20 measures cos(m, g_D) at 0.049 (θ_150) and 0.075 (θ_500), and the proposal's Lookups cite F20, but not this reading.
  - Reading. With independent errors, cos² ≈ 1/[(1 + |e_m|²/|ḡ|²)(1 + |e_D|²/|ḡ|²)], and the product is about 416 / 178. With m's error at F4's 0.20 of one batch's noise (other state, context only), the one-batch noise-to-signal ratio is about 240 / 150. F20 does not state the metric of the cosine.
  - This points to r ≫ 32, the opposite of N1. A cosine reading that is dominated by energy and a decrease ratio that is dominated by high-SNR directions disagree by more than an order of magnitude. That is E6's own truncation ("single direction scale; noise isotropic in that metric") failing.
  - This bears directly on line 22's identifiability branch, so the fit must report whether one r fits the whole curve.
- **N3 (R-H0b label).** F8 has measured the K = 1 object and the fresh K = 32 end at four CE states (rate 0.02). So "NOT_MEASURED" (line 45) should read PARTLY_MEASURED. R(1) at F20's states is then a re-measurement at new states, and R-H0b requires the proposal to state which labels it changes: rate 0.025 states, the root-test region, the O4 readout.
- **N4 (R-S2).** Line 48 reads: "F4 gives m's noise energy, 0.20 of the batch gradient's". F4's quantity is |m−ḡ|²/|ĝ−ḡ|²: m's total error energy (including the staleness that F4 itself measures, −1% to −8% along ḡ, and ḡ's own 1/32 reading noise) relative to the batch gradient's error energy. It is not noise only, and it is not a fraction of the batch gradient's energy. The rev-1 note called it "error energy".
- **N5 (KG1 against the needed precision).** At θ_500, the proposal's own prediction gives Δ(1) ≈ 0.024 × (0.01709 − 0.000984) ≈ 3.9e-4, so the ±20% it needs (line 27) is about 8e-5. That is below KG1's floor ("differences below about 1e-4 nats … are not read"). The window spreads measure batch-to-batch reading noise; they do not measure the F/A set-draw floor KG1 names.
- **Specific checks with nothing to fix:**
  - F20's E9 corner-c label: N/A. P4 uses corners a and b and P0 only; it does not use corner c, P1 or O.
  - OH1-r3 diagnostic arms 9/10 and pooled χ: in no fact (RUNS.md Flags, "OH1-r3 step 1 and its diagnostic arms are in no fact"). They come from a different trajectory and estimator, and P4 makes no claim about them. Arm 9's pooled χ 0.033–0.270 after step 110 gives a prior-to-noise ratio χ/(1−χ) of about 0.03–0.37, consistent with F4's 0.20 and F5's 0.046–0.224 (χ/(1−χ) 0.05–0.29). No conflict.
  - FLAG-4: P4 has no χ estimate. Its lesson applies here as N1.
  - CAL34 search: no ledger row, `$SCRATCH/hn_logs` bso_*/dbg_* log or json, `active/inbox` file or `node/` log holds a re-evaluated or windowed K-batch mean. The repo matches for "I_K"/"K-batch" are notation in theory notes, contracts and `xmodel.py`'s docstring, not measurements.

**Items**
- R-H0b: PASS for the search. Nothing measures the seen-batch I_K curve at F20's states. The proposal's label should be PARTLY_MEASURED (N3).
- R-H0b+: **FAIL.** F8's measured fresh K = 1 / K = 32 ratios and the r they imply under E6 conflict with the stated predictions and with the decision branch, and the proposal never compares them (N1). F20's cos is also uncited (N2).
- R-H2: PASS. The region is labelled as the root-test estimate at order 32 with the 24→32 spread, not R; the O4 readout carries "[truncation: order-1]"; corners are stand-ins. The fact label's "fitted C and r" should carry E6's truncation tag (fix 5).
- R-H11: PASS. Labelled "1 seed, 2 states, CE; preliminary" (line 84).
- R-H12: PASS. The replay pool, token md5s, state md5s, a pinned contract and YCONMD5 are promised. Script md5s must go on the fact, as in F20's provenance.
- R-H14: PASS. "Movement history: A1 (stage 3 continuing). Stuck loop: no."; no loop with closed/ or ON_HOLD (OH2/OH3 are a different object).
- R-S1: PASS. "per-mode SNR" (line 44) should say weight-basis direction or kernel mode, whichever is meant (optional wording). "Curvature" (line 11) refers to the loss's higher-order terms, not Gauss–Newton.
- R-S2: FAIL (soft). F4's quantity is misnamed (N4).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | cos(m, $g_D$) is 0.049 at θ_150 and 0.075 at θ_500
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | | CE 150 | 14.8 | 70 | 108 | 93 | 13.6 / 10.7 / 7.3 | 107 |

Required fixes:
1. (R-H0b+, blocking) Compare the predictions with F8 within its own path:
   - dec(1)/dec(32 fresh) = 0.21 / 0.24 / 0.14 at CE 150 / 300 / 500, uncapped (`bso_gap/ce.log` best-in-R = free);
   - the r these imply under E6, ≈ 4.4 / 3.7 / 8.3.
   The theory admin then either revises t5's R(1) bands and P(r > 64), or states why F8 (rate 0.02, other trajectory, stepgap path, real-loss line optimum) does not apply. State what the decision becomes if r ≈ 5, i.e. r identified, not the linear branch.
2. (R-H0b+) Cite F20's cos(m, g_D) 0.049 / 0.075 beside it. Report the E6 fit's residual, i.e. whether one r fits both ends; a large residual is E6's isotropy truncation failing.
3. (R-H0b) Relabel to PARTLY_MEASURED. Name R(1) as a re-measurement of F8's soapP_b object at F20's states, with the labels it changes.
4. (R-S2) Line 48: "m's error energy |m−ḡ|²/|ĝ−ḡ|² = 0.20 (noise and staleness, relative to the batch gradient's error energy)".
5. (KG1, R-H2) State that a Δ(K) whose ±20% is below 1e-4 nats (Δ below about 5e-4, likely at small K at θ_500) is not read under KG1, or add a per-sequence bootstrap of the F losses. Tag "fitted C and r" on the fact with E6's truncation [order-1, O4 scale, single r, isotropic noise, independence; seen batches biased, E5].

R-H0b: PARTLY_MEASURED
ROW: FAIL
