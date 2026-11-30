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


---
## P4 rev 4: knowledge admin k5 (calibrated on PC1–PC12, 2026-11-29), full row, R-H0p first on the whole contract
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/` file, md5 f6e815315bbfa787c8ddf25b2ed1d756.
Method: one sub-auditor (KNOWLEDGE AUDITOR, briefed with BEST_STEP in full and no other admins' views) drafted the audit below (`$SCRATCH/hn_logs/held/knowledge_admin5/drafts/P4_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 37 ("flat-prior case of Theorem 12", confirmed); line 62 ("nothing is read from outside R", confirmed); bso_A1s3_r1/s500.log:15 (corner a at θ_500: m 0.113636, confirmed, against the 0.41 used for both states).

# P4 rev 4, knowledge row audit (knowledge admin k5, draft, 2026-11-29)

Audited file: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md` (md5 f6e815315bbfa787c8ddf25b2ed1d756, 165 lines). Header line 1: "Proposal P4 (rev 4)". Rev 4 confirmed.
Read in full: BEST_STEP.md (199 lines), AUDIT_RUBRIC.md, CHARTER §1–§5 and both appendices, WORKER_GUIDE §4, SWARM_SETUP §2b, knowledge_admin5/RULINGS.md, knowledge/SUMMARY.md, soap/adam/muon FACTS.md. Also ESTIMATORS E3–E10, DESIGN §1–§2 (M1–M4), ACCOUNTS (7), RUNS.md (grep), `bso_gap/ce.log` (md5 cdbed3d3…), `bso_A1s3_r1/s150.log` (06b5ed58…) and `s500.log` (023f2fb9…), `bench/a1s3_split.py` (dd0ce4ed…, = F20's), `bench/stepgap.py` (8d397113…), `held/oh1/v3/PLAN.md`, STATUS.json.
Not read: audit_calibration/, other admins' notes, active/gates/notes/*.md.

## RULINGS (verbatim from knowledge_admin5/RULINGS.md; L = BEST_STEP line)

- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Partly obeyed.** The corners are capped at the estimated edge, which matches E10 (P4:17, P4:39). But the code's cap "0.999 ρ̂₃₂" (P4:17) is not labelled as the numerical stand-in for the supremum at the open edge (L19). And P4:62 calls the root-test region "R" (see R-H2).
- **L11–12:** "The interior and the capped step are the same formula; the edge enters only through $\mathcal D$ ..." **Obeyed.** Capped readings are treated as the target's own kind of object (E8/E10 cited, P4:17).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees ... The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13)." **Obeyed.** I_K is named a stand-in, not the conditional mean (P4:37). Dropping the target is not offered as an option.
- **L14:** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeyed.** No CE best step is assumed; every corner is a stand-in.
- **L19:** "... The region can be open: 'we can just take the limit or the supremum ...' The only cap is the edge of the region of convergence: 'there should be no ball or anything similar'." **Partly obeyed.** There is no cap-or-no-cap option. But (a) the cap 0.999·ρ̂₃₂ is unlabelled (it should be "stand-in for the limit; 0.1% in scale, below KG3"), and (b) a root-test value is used as M2's radius to declare readings "invalid beyond" (P4:13–14; R-H2).
- **L20:** "It must hold for any network, any smooth loss including cross-entropy ..." (break: "a statement proved for MSE only (e.g. Theorem 12's per-mode form) applied to CE as theory"). **Not obeyed at P4:37 and P4:104.** P4:44 states the CE analogy, but P4:37 ("The weights are equal, the flat-prior case of Theorem 12") and P4:104 ("BEST_STEP Theorems 9, 11 and 12 (noise law for fresh batches; flat-prior weights)") present Theorem 12 as theory behind the CE design (R-H0p).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Partly obeyed.** The O4 readout and E6 are tagged as truncations (P4:16–18), and P4:18 says "the decision does not rest on it". But the branches at P4:22–23 draw design conclusions from E6's fitted r (OWNER QUESTION below). The O4 readout also uses G_D at θ_k, the start kernel, with no "kernel at the current θ" tag (E9's label).
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." **Partly obeyed.** The readout is a start-kernel order-1 quantity, labelled "R dropped" but not "start kernel" (see L21).
- **L23:** "... No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." (break: "a weight-basis per-direction gain called Theorem 12's per-kernel-mode χ_k"). **Obeyed for Gaussian and trust levels.** E6's "noise isotropic" is a covariance truncation, not a law (ESTIMATORS E6). The equal-weight memory, however, is called a Theorem 12 case (P4:37), which is a near relative of the listed break.
- **L24:** "Status: the best step is 'a theoretical object that can't ever be computed ...'" (break: "reading an estimator's or truncation's failure ... as a fact about the theory"). **Obeyed.** A large fit residual is read as E6's truncation failing (P4:24).
- **§8 L183/L184** ((U); CE existence): **not relied on.** Obeyed.
- **§8 L185** (G′ unchecked; 1/max r_u is not "the radius"): **Obeyed for R** (root-test region, P4:106). For M2 the output radius is used as a validity limit (P4:13–14). M2 gives only "at least 1/max_u r_u", so it is a lower bound, and for CE the loss's own softmax singularities are outside that argument (off-row note 5).
- **§8 L189:** "The per-mode form of the expected residual for cross-entropy." **Not obeyed at P4:37 and P4:104** (see L20).
- **§8 L190:** "A rate of convergence in β ... or in m ..." (break: "|Π_{m+1}−Π_m| bounds the truncation error"). **Obeyed.** The 24→32 change is called "a self-consistency spread, not an error bound against R" (P4:106).
- **§8 L191:** "Anything about more than one step or about the final loss." **Obeyed as theory.** But the decision uses the one-step Δ(K)/cost as the per-flop criterion for a training-long design without F17's caution (R-S2). The "K-step displacement m ≈ 0.41 K" (P4:13) is an extrapolation of a one-step estimate, not a theory claim. Read so, it is obeyed.

## Items

### R-H0p (premise check, whole contract): **FAIL**

What each option and reading rule claims, in BEST_STEP terms:
1. **Decision option: horizon K** (P4:7, P4:10: "The design takes K at the largest Δ(K)/cost_reeval(K) within the memory budget, read from the measured curve"). This is a design parameter, not a theory object. No threshold, no bar (P4:15, P4:65). **Allowed.**
2. **R and its edge.** Corners are at a grid line optimum "capped at 0.999 ρ̂₃₂" (P4:17), inside {ρ̂₃₂ > 1}, the root-test estimate. The cap at the edge is the target's own (E10 item 1), so it is allowed. The 0.999 is a numerical stand-in for the supremum and must say so (L19). P4:62, "corners are taken inside the root-test region; nothing is read from outside R", equates the estimate with R. KG3 / ACCOUNTS (7) say {ρ̂₃₂>1} may reach 3–10% past R at edge points (F20's corners: 24→32 change 5.0–11.8%; s150.log:61.3 corner b ρ̂₂₄ 1.13971 / ρ̂₃₂ 1.0639). **Misstated** (scored under R-H2).
3. **Best step.** The reference is the batch best step (P4:4). Every measured object is a named stand-in: I_K (P4:37), corners a–d (F20). Nothing is called best or d*. **Allowed.**
4. **Φ_k.** The O4 readout −(g_D·u)²/(2uᵀG_D u) is Φ₁'s minimum with R dropped, read "as a model quantity, not a loss decrease, wherever η* ≥ ρ̂₃₂(u)" (P4:18, E10 item 3). **Allowed.** It lacks the start-kernel tag (L21, L22, E9).
5. **χ_k and the gain.** No gain estimator is used (P4:67), and the OH1 hold is untouched. **But** P4:37 says "The weights are equal, the flat-prior case of Theorem 12", and P4:104 lists "Theorems 9, 11 and 12 (... flat-prior weights)" as theory relied on. Theorem 12 [exact] is shrinkage of one reading of one kernel mode for squared error. An equal-weight mean of K readings is not one of its cases: it would also need K independent readings, which E5 says fail here. At CE the per-mode form is a §8 L189 non-result. P4:44 states the analogy, but P4:37 and P4:104 do not. **This misstates what the theory says (FAIL).**
6. **E6 model and r.** E6 is [truncation: order-1 model, O4 scale, fixed weights]. Its r is "a property of the order-1 model's information content, and the decision does not rest on it" (P4:18). **But** P4:22 ("Then the decision reduces to the memory budget, not to a fitted r") and P4:23 ("K_opt ... Re-evaluated memory beyond a few batches would then not pay per flop, and the memory design's value lies in weighting and transport, not in horizon") make the design conclusion depend on which E6 branch the fit lands in. E6 fitted to the readout is a partial sum (order 1, R dropped). Under the R-H0p scope this is an owner question, not an automatic FAIL. The contract must also stop saying both "does not rest on it" and that a conclusion follows from the fit.
7. **Reference optimizers.** "no reference optimizer is a bar" (P4:66). SOAP's corner a is the zero point of Δ, not a threshold. **Allowed.**
8. **Errors of estimates.** Window spreads are "not used as error bounds" (P4:30, P4:65), and the 24→32 change is a spread (P4:106). **Allowed.** The per-sequence bootstrap is the floor (P4:29), which is allowed. Not allowed: the estimators listed under R-H2 that carry no error (F8-inverted r; the transport limit).
9. **Owner design decisions.** Cap = edge of R: kept. No bar: kept. Older work redone: F8 (2026-11-28, in knowledge/) is used as context with its labels, which charter §2 allows. OH1 held: kept. **Allowed.**

`OWNER QUESTION:` Ruling: BEST_STEP §1 L21, "The infinite series is the result; no partial sum is a result" (and §0 L9 "nothing is truncated"). Design choice: P4:22–23 let the memory-horizon conclusion ("decision reduces to the memory budget"; "K_opt ≈ 0.2 r ... the memory design's value lies in weighting and transport, not in horizon") follow from E6's fitted r. E6 is fitted to the order-1 O4 readout, R dropped and start kernel (P4:18). What depends on it: whether the horizon decision may be framed by the order-1 fit at all, or only by the measured capped curve Δ(K)/cost(K) (P4:10, P4:18). If the owner says "capped curve only", the r-branches become descriptive side readings and P4:22–23 are reworded so.

### R-H0 (Decision, Needed?, Lookups present): **PASS**
- Decision: P4:6 "## Decision (R-H00)". It has the next decision (P4:7), precision (P4:29 "Δ(K) to about ±20% at the K the trade-off selects"), effort (P4:31) and stop condition (P4:34).
- Needed?: P4:42 "## Needed? (R-H0)". It answers R-H0a (P4:43), R-H0b (P4:47) and R-H0c (P4:56), and gives "So the task is" (P4:57).
- Lookups: P4:103 "## Lookups". It has theory, facts used and produced, tried before, and movement history (P4:104–108).

### R-H0b (already measured?): **PASS** (with notes)
Claim checked, P4:47: "R-H0b, knowledge: PARTLY_MEASURED". I agree. No fact, observation or log measures the decrease from re-evaluated seen-batch gradients, any K > 1 memory, or a window spread. I searched `knowledge/` (FACTS, RUNS.md: no I_K, seen-batch or horizon row) and `held/`, `dbg_*` and `node/` (grep "I_K|seen batch|re-evaluat|horizon|soapP_b": hits only in theory notes, contract drafts and copies of code). The K = 1 object and the fresh K = 32 end are measured in F8 at other states and another path (P4:49). The contract says so, and names the labels a re-measurement changes (P4:52). That meets R-H0b's re-measurement clause.

Cited ids and numbers, checked against the facts and logs:
- F20 corner a s_A 0.527 / 1.894: FACTS F20 table and s150.log:59.6 "s_A 0.5266", s500.log:63.8 "s_A 1.894". ✓. "about 6×" SOAP's actual: 0.0018832/3.2356e-4 = 5.8 ✓.
- F10 m ≈ 0.41: F10 1/ρ̂ at 32 on D 0.4087; s150.log:57.7 "m 0.408744" ✓.
- F8 soapP_b 1.9/14.8/5.1/4.0 and soapP_L 6.1/70/21/29: F8 table ✓.
- Within-path ratios: ce.log k=150 soapP_b 1.442e-02 / soapP_L 6.812e-02 = 0.212; k=300 1.105e-02 / 4.660e-02 = 0.237; k=500 2.504e-03 / 1.847e-02 = 0.136 ✓. (dec(1)−a)/(b−a) with a = soap_act "best in R": (1.442−0.1796)/(6.812−0.1796) = 0.190 and (0.2504−0.0690)/(1.847−0.0690) = 0.102 ✓.
- Implied r = (1−ρ)/(ρ−1/32): 4.37 / 3.71 / 8.28; CE 50 2.46 ✓.
- F20 cos(m, g_D) 0.049 / 0.075 ✓. The "150–240" reproduces as cos² ≈ 1/[(1+0.20 r)(1+r/32)] (r = 240 gives 0.049, r = 150 gives 0.075). But it uses F4 (see R-H12; and P4:54 says F4 "is not used as a basis for any prediction here", which conflicts with P4:53).
- F4 label (one state, CE, rate 0.02, step 105, session output only, no saved log) ✓. "untuned" is right (0.02 ≠ F1c's 0.025).
- KG1 1e-4, KG2 TF32, KG3 5–12% (F20 5.0–11.8%) ✓. F20 L_D flag 2.548147 / 2.549817 ✓.
- State md5s θ_500 abecb63c…, d_soap 76869d38…, θ_150 9fd7c960…, 6c6fbf1a… ✓ (F20 provenance).
- Root-test time 1.63–1.75 s: s150.log/s500.log ✓. Code lines `a1s3_split.py` 107 (make_pool), 156–158 (rho_of, 0.999·ρ̂₃₂, 25-point line) ✓ at md5 dd0ce4ed….
- OH1 v2 series_flops(24) = 72F: `held/oh1/v3/PLAN.md:19` ✓. F = 1.5e8 per 32 sequences is consistent with AF4 (Adam 3.714e11 / 828 steps / 3).

Notes:
- (n1) F8's label at P4:49 omits "1 seed (5), preliminary" (F8 header and FACTS labels).
- (n2) "where 'best in R' equals 'free'" (P4:50) holds only to the 25-point log grid (step ×1.468, `stepgap.py:138`). At k=150, soapP_L's in-R optimum sits at the grid top under the linearised cap (ce.log "s=1.3hi").
- (n3) F5 (pooled gain along SOAP, CE 0.046–0.224), the fact on how much information SOAP's m holds against one batch, is not cited. F18 and F19 are listed as used (P4:105) but are not used in the text.

### R-H0b+ (design estimates against measured facts): **FAIL**
1. **Transport-validity limit at θ_500 against a measured value.** P4:13–14: "F10's m = 1/ρ̂ ≈ 0.41 for one SOAP step at θ_150 ... So the transport reading is given only for K ≤ 3 (aligned bound) to 6 (unaligned), and is marked invalid beyond." This limit is applied at both states (P4:34: "the transport reading for K ≤ 3–6"). At θ_500 the root test along SOAP's own direction is measured in F20's own run: `bso_A1s3_r1/s500.log:15` "root test 1 (corner a): rho32 8.80005 rho24 9.2431 m 0.113636" (also RUNS.md:202 and :274, ρ̂₃₂ 8.8). With m = 0.114, the contract's own rule gives K ≲ 9 aligned and ≈ 77 unaligned at θ_500, not 3–6. The mismatch is a factor of 3.6 in m, and no error is stated.
2. **Live predictions against F8, beyond their stated bands.** t5's side reading at θ_150 is "R(1) 0.03 (0.00–0.08)" (P4:74) and "P(fitted r > 64 at both states) = 70%" (P4:76). The proposer's is "R(1) ≈ 0.02" (P4:83). F8's within-path value (dec(1)−a)/(b−a) is 0.19 at CE 150 (ce.log, above), more than 2× the top of t5's band, and the implied r is 4–8. The contract itself flags this ("For the theory admin (knowledge N1, blocking for the predictions)", P4:69), but rev 4 leaves the predictions unrevised. A contract whose own blocking item is open cannot pass.
3. **The new O4-scale readout has no smoke comparison against what F20 measured.** The readout is a new estimator of the decrease at corners a, b and I_K (P4:18, P4:27). F20 measured the capped decreases at a and b. The proposer predicts the readout and the capped value differ by more than 20% at θ_150 for K ≥ 16 (P4:87). The smoke (P4:101: "N = 64, K ≤ 4, one window per K") prints nothing that is compared with F20's a = 0.001883 / 0.000984 or b = 0.06896 / 0.01709 before the real run (SWARM_SETUP §2b, "Pre-run checks compare values").
4. **Observation, not by itself a FAIL item; it bears on E6.** The facts already show that the energy reading and the decrease reading of SOAP's m disagree. F4 puts m's error energy at 0.20 of one batch's (about five batches' worth), and F5's gain is 0.05–0.22. Yet in F8, m's direction at its line optimum decreases less than one fresh batch: CE 150 soap_act 1.796e-3 against soapP_b 1.442e-2, and CE 500 6.90e-4 against 2.50e-3 (ce.log). Under E6 with independent readings no single r places corner a on the same curve as I_1. P4:53 anticipates an E6 failure of this kind. The fit should not treat corner a as a point on the E6 curve (P4 does not, but should say so).

### R-H2 (an estimate stated as the theory's quantity): **FAIL**
1. P4:62: "corners are taken inside the root-test region; nothing is read from outside R". The root-test estimate {ρ̂₃₂>1} is stated as R. KG3 and ACCOUNTS (7) say there is no error bound against R at these points, and P4:106 itself has the right wording. **FAIL.**
2. P4:11–14: "valid only while the K-step displacement is inside the radius of DESIGN M2's series ... m ≈ 0.41 K ... marked invalid beyond." M2 (DESIGN §2) states the radius of τ ↦ ∇L̄(θ+τd) "is at least 1/max_u r_u(d)". So the root-test m of the output series estimates a lower bound of a different series' radius, and it can show validity but not invalidity. It is taken at θ_150 only (θ_500 is measured, R-H0b+ 1), with no error (F10 24→32 change −4.4%/−6.4%), and the "0.41 √K unaligned" scaling has no source. Since the transport reading is conditional, the error must be stated against what that reading needs. It is not (R-H2a). **FAIL.**
3. P4:51: "Inverted through E6, these imply r ≈ 4.4 / 3.7 / 8.3". This is an estimate of E6's r with no error. It inverts capped real-loss line optima (linearised cap, 25-point log grid of ratio 1.468, one draw, rate 0.02), while P4:17–18 says E6's object is the O4-scale readout, not the capped real-loss decrease. Its error against the needed "factor of 2" on r (P4:29) is not stated, yet it drives the K_opt branch (P4:23) and the request for revised predictions (P4:69). **FAIL (R-H2a: estimator without its error against the needed precision).**
- Not found: no stand-in is called best or d*. The root-test "error" is not used for the 24→32 spread (P4:48, P4:106 use "change" and "spread") ✓.

### R-H11 (seeds and states labels): **FAIL**
- The produced fact is labelled "1 seed, 2 states, CE; preliminary" (P4:106) ✓, and the predictions header says "1 seed, CE" (P4:71) ✓.
- **Unlabelled:** P4:23's branch conclusion ("Re-evaluated memory beyond a few batches would then not pay per flop, and the memory design's value lies in weighting and transport, not in horizon. This branch is stated before the run.") would be a design conclusion drawn from a 1-seed, 2-state, CE-only, one-draw fit. It is not labelled preliminary and not kept out of design explanations (USER_RULES D2; charter §3, "More seeds are added ... before a claim is used to close or adopt something"). The F8-derived r ≈ 4–8 used in that branch (P4:23, P4:51) is from 1 seed and one draw per state, and P4:49 omits "1 seed, preliminary". **FAIL.**

### R-H12 (traceability of numbers entered): **FAIL**
- P4:53, "the implied one-batch noise-to-signal ratio is about 150–240 (using F4's 0.20 as context)", depends on F4, which has no saved log ("Session output only, not saved; rerun needed for a file record", FACTS F4). A number with no log path cannot be entered.
- P4:50–51 enter derived numbers (0.21/0.24/0.14; 0.19/0.10; r 4.4/3.7/8.3) with the log `bso_gap/ce.log` but without the script md5 (`stepgap.py` 8d397113…, available in F8).
- The planned fact (P4:106) lists the replay pins and state md5s but does not require the md5 of every script it will depend on: the modified `a1s3_split.py`, its wrapper copy, `a1s1b_red.py`, `rootR.py`, `series.py`, `stepgap.py`, `bso.py`, `yardstick_seq.py`, `soap.py`, and the pinned contract. P4:33 says only "its own pinned contract and YCONMD5". **FAIL.**

### R-H14 (movement history): **PASS**
P4:108: "Movement history: A1 (stage 3 continuing). Stuck loop: no." STATUS.json entry A1 has no `history` list (never moved; status "proposed"). P4 has no entry yet. No return to an earlier directory is proposed. Note: the main agent appends a P4 (or A1 stage 4) entry when it is accepted.

### R-S1 (vocabulary): **FAIL (soft)**
P4:46, "it depends on the per-mode SNR", does not say whether these are kernel modes or SOAP weight-basis modes. P4's whole metric is P0's (weight basis, P4:21), so "mode" here likely means weight-basis mode, which the charter (§4) requires naming as such. Gauss–Newton is not called curvature: "Gauss–Newton matrix on D" (P4:18). "residual curvature dropped" (P4:11) is DESIGN M2's second term of H̄, correctly named ✓.

### R-S2 (scope of claims): **FAIL (soft)**
- P4:62 "nothing is read from outside R" (see R-H2 1).
- P4:14 "marked invalid beyond": M2 shows validity only (lower bound), so this should read "not shown valid beyond".
- P4:10, P4:23: per-step Δ(K)/cost is used as the design's per-flop criterion without F17's caution ("one-step gains do not predict end-loss effects", F20 interpretation; F17).
- P4:44, "and so the shape C/(1+r/K)": Theorem 11 does not give that shape at CE. P4:45 corrects it, but the sentence should not say "so".

## Off-row notes (brief)
1. **Root-test flops undercounted about 2×.** Each corner runs two root tests: s150.log:57.7 "root test 1 (corner a)" and :59.6 "root test 2 (corner a at s_A)". So the total is about 71×(1.2e11 + 2×4.8e11) ≈ 7.7e13 per state, about 1.5e14 for both, not 9e13. Wall time is unaffected (measured 3.6–5.2 s per corner, s150.log 56.0→72.0).
2. "up to 63 backward passes" (P4:95): only 32 distinct batch gradients are needed, since every window is a mean of the same 32 re-evaluated gradients. "69 directions" (P4:98) counts the main K = 1…16 corners twice (they are also windows).
3. Cost model (P4:9, P4:23): K = 1 is the batch SOAP already evaluates. The extra cost is (K−1)×3F plus a fixed per-step cost c₀ (SOAP's own step). With c₀ > 0, K_opt from Δ(K)/cost(K) moves up from r√(a/C)/(1−√(a/C)). That formula also takes C ≈ b, where C = b(1 + r/32).
4. Code fact: the replay pool is drawn inside `state()` under the image default TF32 on (`a1s3_split.py:106–107`, before line 234 sets it off). That is correct for the batches SOAP trained on (state rebuilt bit-exact, s150.log:4.2). D, F, A and the new 4096 set are drawn with TF32 off (line 245). Seen-vs-fresh decreases are both scored on the same F, so KG2 does not forbid the comparison, but the fact should state both draw settings.
5. Theory (for the theory admin): M2's radius lower bound uses the network's sources. For CE, ∇L̄ also contains softmax(Ŷ), whose denominator zeros are not among them. So even the "at least 1/max_u r_u" bound needs checking for the CE transport series.

VERDICT: BLOCK

Required fixes (minimal):
1. P4:37 and P4:104: remove "the flat-prior case of Theorem 12" and "flat-prior weights". State that equal weights are a design choice that no BEST_STEP statement gives (Theorem 12: one reading, one kernel mode, squared error; CE per-mode form not proved, §8 L189).
2. Answer the OWNER QUESTION, or reword P4:22–23 so the r-branches are descriptive side readings and the horizon decision reads only the measured capped Δ(K)/cost(K), consistent with P4:18.
3. P4:62: replace "nothing is read from outside R" with "nothing is read from outside the root-test estimate {ρ̂₃₂>1}; edge corners may lie outside R (KG3; no error bound against R)". Label the 0.999·ρ̂₃₂ cap as the numerical stand-in for the supremum (L19), and tag the O4 readout "start kernel".
4. Transport limit (P4:11–14, P4:34): use θ_500's measured m = 0.1136 (`bso_A1s3_r1/s500.log:15`), or better, root-test the actual K-step displacements θ_k − θ_{k−K} from the replay (about 1.7 s each, 6 per state). Say "not shown valid beyond" instead of "invalid", and state the error.
5. P4:51 (r from F8): state its error against the factor-2 need (one draw, capped real-loss on a 1.468× grid, linearised cap, other rate and path), or mark it "context, not an estimate of E6's r". Label F8 "1 seed, preliminary" (P4:49) and label P4:23's branch conclusion preliminary, not to be used to close or adopt without more seeds or states.
6. Predictions: the theory admin's revision, or written reasons, for N1 (P4:69) must be in the contract before audit passes. Add to the smoke (P4:101) printed comparisons of the O4 readout and the capped decrease at corners a and b against F20 (0.001883 / 0.06896 at θ_150; 0.000984 / 0.01709 at θ_500), with a stop rule.
7. R-H12: drop the "150–240" number (F4 has no log) or mark it untraceable and keep it out of the reasoning. Add `stepgap.py` 8d397113… to the F8-derived numbers. In P4:106, require the md5 of every script and of the pinned contract in the produced fact.

R-H0b: PARTLY_MEASURED
ROW: FAIL


---
## P4 rev 5 (header unbumped): knowledge admin k5, round 4, R-H0p on the whole contract, then earlier findings, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 f09d0b9c6408c54b0d122604313b8d2a.
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r4.md`) drafted the audit below (`drafts/r4/P4_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: lines 65, 70, 72 ("shown valid", "θ_150 early, θ_500 late", "transport-valid K": confirmed); line 141 md5 list omits diag.py, which the stage-3 path imports (bso_A1s3_r1/s500.log:7, e8510814…): confirmed.

# P4 rev 5, knowledge row audit, round 4 (knowledge admin k5 sub-auditor, draft, 2026-11-29)

Audited file: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md`, **md5 f09d0b9c6408c54b0d122604313b8d2a** (179 lines; the version named by the knowledge admin mid-audit, which adds the "Late-phase readout" block P4:69–75 and CHANGES 19; the brief's e49d4c2c… was audited first and is otherwise identical, shifted by 8 lines after P4:68). Header line 1 still reads "Proposal P4 (rev 5)": the content changed without a revision bump (see R-H14 note). Line numbers below are of f09d0b9c….
Read: the whole f09d0b9c… file; BEST_STEP.md (199 lines), AUDIT_RUBRIC.md, knowledge_admin5/RULINGS.md, soap/adam FACTS (F2, F3, F4, F5, F8, F10, F16, F17, F20, KG1–KG3, AF1, AF4), RUNS.md (grep; "Flags" and "Divergences classified" in full), ESTIMATORS E1, E5–E10, DESIGN M2, ACCOUNTS (7), STATUS.json (A1), the last k5 section of `active/gates/notes/P4_knowledge.md`. Logs: `bso_A1s3_r1/s150.log`, `s500.log`, `bso_gap/ce.log`. Code: `bench/a1s3_split.py` (dd0ce4ed…), `a1s1b_red.py` (974d947d…), `stepgap.py` (8d397113…). Searched dbg_*, bso_*, node/, held/ (other admins' folders excluded) for I_K / seen-batch / K-window / displacement root tests: no text hits (only binary corner tensors in held/P2).
Not read: other roles' notes, audit_calibration/, other admins' held/ folders.

RULINGS:
- **L9** "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeyed.** Cap 0.999·ρ̂ labelled a numerical stand-in for the supremum, owner-allowed (P4:5); "ρ̂₃₂ is an estimate of the edge, never R" (P4:5, P4:48).
- **L13** "The batch best step is the same formula with the expected objective given what the step sees ..." **Obeyed.** Reference = batch best step (P4:19); I_K a named stand-in, "not the conditional mean of DESIGN M1–M2" (P4:45).
- **L14** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeyed.** No CE best step assumed.
- **L19** "we can just take the limit or the supremum ... The only cap is the edge of the region of convergence". **Obeyed** (P4:5; owner allows the 0.999 guard).
- **L20** "It must hold for any network, any smooth loss including cross-entropy ..." (break: Theorem 12's per-mode form applied to CE as theory). **Obeyed.** "No CE design claim rests on it" (P4:7); "Theorems 11–12 are squared-error statements" (P4:80); "flat-prior" removed (grep: only in CHANGES:157).
- **L21** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed.** O4 readout and E6 fit are side readings tagged order 1, start kernel, R dropped (P4:51–60); "The decision reads only the measured capped curve" (P4:8, P4:23).
- **L22** "... the kernel is the one at the end of the step." **Obeyed.** G_D "at the start weights θ_k [truncation: start kernel ...]" (P4:54).
- **L23** "No distributional form (no Gaussian) is assumed. No per-mode trust levels." **Obeyed.** E6 isotropy "[assumed; checkable on data, pending]" (P4:60); no per-mode weights. See R-S2 for F5's wording.
- **L24** "... a theoretical object that can't ever be computed ..." **Obeyed.** Fit residual read in R-H2b order (P4:59), not as a fact about the theory.
- **§8 L189** "The per-mode form of the expected residual for cross-entropy." **Obeyed** (P4:7, P4:80, P4:101).
- **§8 L190** "A rate of convergence ... in $m$ ..." **Obeyed.** 24→32 change "a self-consistency spread, not an error bound" (P4:140).
- **§8 L191** "Anything about more than one step or about the final loss." **Obeyed.** "a one-step decrease per step-flop; the theory decides nothing about training per flop" with F17 (P4:26).
- Owner design decisions: cap = edge of R kept; no bar kept (P4:26 "No threshold"); older work redone (F8/F20 cited as facts with labels, not reused as results); OH1 hold untouched (P4:15). Owner answers (0.999 guard; 24→32 spread; inside-R divergence = bug) all respected (P4:5, P4:13, P4:100).

## 1. R-H0p on the whole contract: **PASS**
- **R and its edge.** Corners at their A-line optimum inside {ρ̂₃₂ > 1}, capped at 0.999·ρ̂ (the target's own cap, E10 item 1); "Edge corners may lie outside R (KG3; no error bound against R, ACCOUNTS (7))" (P4:48). Both caps reported, Δ read only where they agree within ±20%, else "cap-dependent" (P4:30). This is ACCOUNTS (7)'s R-H2a rule ("Report both orders, and where they disagree ... undetermined"); agreement is a reading filter, not called an error bound (P4:100). Allowed. (Note: agreement of 24 and 32 bounds nothing against R; the fact label at P4:140 says so.)
- **Best step / batch best step.** Reference only (P4:19); every measured object a named stand-in (I_K P4:43–46; corners as F20). "I_K ... is not an upper bound on what a weighted memory can recover" (P4:46). Allowed.
- **Φ_k.** O4 readout = order-1 Φ minimum, "a model quantity, not a loss decrease, wherever η* ≥ ρ̂₃₂(u)" (P4:55, E10 item 3), CE loss order 2 and start kernel tagged (P4:54). Side reading. Allowed.
- **χ_k and the gain.** No gain estimator; Theorem 12 not used at CE; equal weights "a design choice that no BEST_STEP statement gives" (P4:7). E1 [exact] is used only for "fresh reading noise ∝ 1/K at fixed weights" (P4:79), which E1 extends to any batch-mean scalar reading. E5 cited for seen batches. Allowed.
- **Reference optimizers.** Corner a (SOAP's direction at s_A) is Δ's zero point, not a bar (P4:24, 26). Allowed.
- **Errors of estimates.** KG1 floor (P4:29); window spreads limit reach, not bounds (P4:31, 92); 24→32 a spread (P4:140). Allowed. Note: "the 25-point grid's step (≤ 4.5% per decrease)" (P4:30) is a quadratic-line figure (ratio 10^(4/24) = 1.468, offset √1.468 → 1 − (2·1.21 − 1.21²) = 4.5%); it should carry [model: quadratic line near the optimum].
- **Divergence classification.** No training run; a non-finite corner value is "left R or unclassified" (P4:13), and each corner logs s, ρ̂₂₄, ρ̂₃₂ (E10 item 5's per-step scale + ρ̂ with its order). Allowed.
- **Late-phase readout (P4:69–75, new).** Claims: chosen K and "transport-valid K" by state; "captured fraction" = dec_F at s_A ÷ corner d's dec_F, with d "F20's full-information order-1 direction, the room reference inside the estimate, a stand-in" (P4:73); one-step label L191/F17 (P4:75). d is named a stand-in, not d* or a bar: allowed. "transport-valid" states a root-test estimate as M2 validity: scored under R-H2. No new theory claim; no OWNER QUESTION.
- Earlier OWNER QUESTION (horizon from E6 fit): resolved by design, decision on the capped curve only (P4:23). No new OWNER QUESTION.

## 2. Earlier k5 findings on P4 (rev 4)
1. "flat-prior case of Theorem 12" on CE: **fixed** (P4:7, P4:80, P4:101; CHANGES 11).
2. Transport limit used θ_150's m = 0.41 at both states: **fixed.** P4:91 "At θ_500 it is 0.1136 (`bso_A1s3_r1/s500.log`:15)" — verified: s500.log:15 "root test 1 (corner a): rho32 8.80005 rho24 9.2431 m 0.113636". Displacements now root-tested directly (P4:63–64). (Attribution nit: F10 is θ_150 only; the θ_500 value is F20's run log, which P4 does give.)
3. Predictions not revised against F8's 0.19 and r≈4–8: **fixed.** t6's predictions replace t5's and withdraw t5's P(r>64)=70% (P4:104–112). See R-H0b+ flag.
4. No smoke check of the readout against F20's a, b: **fixed.** P4:135 prints a, b capped at both caps and on the readout against F20, with a stop rule on the capped values.
5. "nothing is read from outside R": **fixed** (P4:48, P4:97).
6. Output-series m (lower bound, M2) used to mark readings invalid: **partly fixed.** "not shown valid" instead of "invalid" and the CE softmax caveat (P4:65–66). But "shown valid" is now claimed from a root-test estimate (R-H2 below).
7. F8-inverted r without error: **fixed** — "Context, not an estimate of E6's r ... Its error against a factor-2 need on r is not bounded" (P4:88). (t6's P4:105 still reads F8 as r ≈ 8–9 "under that model"; R-S2.)
8. Horizon conclusion from a 1-seed E6 fit, unlabelled, + OWNER QUESTION: **fixed** (P4:23, P4:27 "an interim design input, 1 seed, preliminary").
9. "150–240" from F4 (no log): **fixed** (dropped, P4:84; grep finds it only in CHANGES:162).
10. stepgap.py md5 missing: **fixed** (P4:86, P4:139 "8d397113…" = actual md5 8d3971133a4a…).
11. Planned fact lacks script md5s: **partly fixed** (P4:141), but `diag.py` is missing (R-H12).

## 3. The row

### Late-phase readout (P4:69–75), audited as asked
- **R-H0b, already measured: FAIL (not cited).** (a) SOAP's fractions at s = 1 and at s_A (P4:74) are already computable from F20 alone, no run: a/d = 0.001883/0.06659 = **0.0283** (θ_150), 0.000984/0.02314 = **0.0425** (θ_500); s = 1: 3.2356e-4/0.06659 = **0.0049**, 8.715e-4/0.02314 = **0.0377**. The contract should cite them as F20-derived now, not list them as outputs. (b) The early/late contrast of SOAP's step against its line optimum is already measured and not cited: F3 (CE 0.02: s_line 0.59–1.33 at steps 105–405, 1.9–8 at ≥ 505, "SOAP's steps are too short late"), **F16** (CE 0.025, 3 seeds: s_A > 1 throughout from k_x = 495; membership in R not checked), F2 (edge_lin 0.30 at 105 → 0.05 at 505), AF1 (Adam CE s_line up to 8 late), F17 (greedy tail line optimum raises end loss). F20's s_A 0.527 → 1.894 agrees with them. The Needed? block (P4:77–93) has no entry for this readout. (c) Transport/kernel drift in RUNS.md: no kernel-drift reading exists (grep "drift" hits only the root-test 24→32 drift); transport rows are `bso_soapT_*` (OH2/C6, transport on SOAP's EMA, divergences "undetermined", RUNS.md:44–47, :384) and the OH1 gain=const "transport bug" (RUNS.md:19), a different object (P4:92 says so). No displacement root test exists: "transport-valid K" is new. 
- **R-H11: FAIL.** "θ_150 early, θ_500 late" (P4:70) reads a phase from one state per phase at 1 seed, for use in P7 (P4:69). The block carries only the one-step label (P4:75), not "1 seed, one state per phase, preliminary, kept out of explanations"; the produced-fact label (P4:140) does not cover it.
- **R-H2: FAIL** (adds to the item below). "the measured transport-valid K (displacement m < 1 at both orders)" (P4:72) names a root-test estimate of M2's lower-bound radius, unchecked at CE (P4:66), as validity.
- **R-H0b+ / R-H2a (denominator): FAIL.** Corner d is edge-bound at both states (F20: m 0.9764 at θ_150, 0.9857 at θ_500, "edge True") and exists only at the 0.999·ρ̂₃₂ cap; the contract's own rule (P4:30: read only where both caps agree within ±20%) cannot be applied to a ratio over d with no new run (P4:75), and no error is given for it. Either recompute d at both caps in this run or label the fraction "cap-dependent, denominator at ρ̂₃₂ only, no error".
- **R-S2 (soft):** "captured fraction" suggests ≤ 1, but d is a stand-in, not the best step: at θ_150 F20's b (0.06896) already exceeds d (0.06659), so the I_K ratio can exceed 1. Call it "ratio to corner d". The numerator's cap (24 or 32) is unstated.

### R-H0 (Decision, Needed?, Lookups present): **PASS**
"## Decision (R-H00)" P4:22 (decision P4:23, precision P4:28, effort P4:32, stop P4:36); "## Needed? (R-H0)" P4:77 (R-H0a P4:78, R-H0b P4:82, R-H0c P4:92, "So the task is" P4:93); "## Lookups" P4:137.

### R-H0b (already measured?): **FAIL** (repeat clause)
- "R-H0b, knowledge: PARTLY_MEASURED" (P4:82): agreed. No fact, ledger row or log measures a seen-batch I_K corner, a K>1 memory, window spreads or K-step displacement root tests at these states (search above; RUNS.md has no such row).
- Ids/numbers checked: F20 a/b 0.001883 / 0.06896, 0.000984 / 0.01709 (s150.log:17,19; s500.log:16,18 region) ✓; s_A 0.527 / 1.894 ✓; cos 0.049 / 0.075 ✓; F5 CE 0.046–0.224, one run (RUNS.md:28), rate 0.02 untuned ✓; F8 ratios 1.442e-2/6.812e-2 = 0.212, 1.105e-2/4.660e-2 = 0.237, 2.504e-3/1.847e-2 = 0.136 (ce.log:32–33, 58–59, 84–85) ✓; F8 labels ✓; m 0.4087 (F10 D, s150.log:15 0.408744) and 0.1136 ✓; state md5s ✓ (F20 provenance); code lines a1s3_split.py 106–107 (pool in `state()`), 117–121 (gB), 156–158 (0.999·ρ̂₃₂, 25-point line), 245 (D/F/A draws) and a1s1b_red.py:50 ("root_test_error": "2-9% ...") ✓.
- **FAIL:** the repeat R(1) (P4:90) "re-measures F8's soapP_b object at F20's states. The labels it changes: rate 0.025 states, the root-test region, the stage-3 path and the readout." It lists the labels but not **why that can change the answer**, which R-H0b/R-H5 require (e.g. F8's points were not root-tested and may lie beyond R, F8 note; KG2 makes the two paths' sets different; Δ(1) is needed at the decision states as the K = 1 point of the same curve). (This differs from k5's rev-4 PASS on the same sentence; the clause was not checked then.)
- Note: "SOAP's 4.14F/step, F1c" (P4:25): F1c gives no flop count; 4.14 = AF4's SOAP 3.753e11 / 600 / F (1.51e8). Cite AF4.

### R-H0b+ (estimates against measured facts): **PASS** (one flag)
- Smoke compares corners a, b with F20 at both caps and on the readout, stop rule at 1e-6 relative (P4:135) ✓ (fixes rev-4 item 3). m values against F10/F20 logs ✓. No gain estimate, so F5, AF2 and the pi1/pooled χ̂ rows are N/A. F15 (MSE) N/A.
- **Flag (to the theory admin, not a design-estimator mismatch):** t6 predicts "dec(1)/a: 2–8 at θ_150, 1.5–3.5 at θ_500 (75%)" (P4:107). F8's within-path value of the same ratio (soapP_b / soap_act "best in R") is 1.442e-2/1.796e-3 = **8.03** at CE 150 and 2.504e-3/6.899e-4 = **3.63** at CE 500 (ce.log:31–32, 83–84): at the top of the first band and outside the second. F8 is another rate, path and cap (context), but the prediction does not say why these states should sit lower.
- Smoke detail: the 1e-6 relative check must be against F20's results.json full-precision values (`s150/results.json` 4a822ed3…, `s500/results.json` 10aea5cc…), not the 4-digit table values quoted at P4:135.

### R-H2 (estimate stated as the theory's quantity): **FAIL**
- P4:120 (proposer prediction) "Transport 'shown valid' (m < 1 at both orders)", and the reading rule P4:65 "the transport reading is given where m < 1 at both orders". m is the root-test estimate (orders 24/32, no error bound against the true radius, ACCOUNTS (7)) of M2's **lower bound** 1/max_u r_u, and at CE that bound itself is unchecked (softmax denominator, P4:66). So "shown valid" states an estimate as M2's validity, the same kind as "inside R" for "inside the root-test estimate". Fix: "inside the root-test estimate (orders 24 and 32) of M2's lower-bound radius; at CE the bound is unchecked, so validity is not shown".
- Otherwise ✓: no stand-in called best/d*; ρ̂ never called R (P4:5, 48, 89); r a model parameter (P4:60); F8 context (P4:88); I_K a stand-in (P4:45).

### R-H11 (seeds and states): **PASS**
Produced fact "1 seed, 2 states, CE; preliminary" (P4:140); chosen K "interim ..., 1 seed, preliminary, not to be used to close or adopt anything until replicated" (P4:27); F20 and F8 labelled 1 seed, preliminary (P4:83, 78); t6's imprint model "new, unaudited and a model" (P4:104).

### R-H12 (traceability; planned provenance): **FAIL**
- Numbers in the contract: all carry a log path or fact (s150/s500.log, ce.log + stepgap md5, F20) ✓; the F4-derived number is gone ✓.
- **FAIL:** the planned fact's script list (P4:141: modified `a1s3_split.py`, wrapper, `a1s1b_red.py`, `rootR.py`, `series.py`, `stepgap.py`, `bso.py`, `yardstick_seq.py`, `soap.py`) omits **`diag.py`**, which this code path imports: `bso_A1s3_r1/s500.log` line 8 "import md5 e851081437f46d213ab43b1effd3e002 .../bench/diag.py" (also in F20's md5 list). Add it. (θ_500's builder `a1late_state.py` c823921c… is covered by the state md5 pin; citing F20's provenance for it would complete the chain.)

### R-H14 (movement history): **PASS**
Note: the file changed (md5 e49d4c2c… → f09d0b9c…, CHANGES 19) with the header still "rev 5"; a content version needs its own label (rev 5.1) for the STATUS/gate record.
P4:143 "A1 (stage 3 continuing). Stuck loop: no." STATUS.json A1 has no history list; P4 has no entry; no return to an earlier directory. (Note: STATUS A1 "next" says "late-state task R-H00 FAIL on CE, re-point to MSE"; P4 uses the existing CE θ_500 state, not a new late-state task — for the active admin to confirm no conflict.)

### R-S1 (vocabulary): **PASS**
"weight-basis directions at P0's metric" (P4:81); "Gauss–Newton matrix" (P4:54); "residual curvature dropped" is DESIGN M2's term (P4:67).

### R-S2 (no overstatement): **FAIL (soft)**
- P4:85 calls F5's pooled χ̂ "the measured information SOAP's m holds against one batch". F5 is the pooled weight-basis stand-in (E4), "not BEST_STEP Theorem 12's per-kernel-mode χ_k" (F5 k5 label); carry that label instead.
- P4:105 "F8 and F20 at θ_500 agree on r ≈ 8–9 under that model" reads F8 as an r estimate, against P4:88 ("Context, not an estimate of E6's r"); say it is t6's imprint-model r, not E6's, and unbounded in error.
- P4:30 "≤ 4.5%" is a quadratic-model figure (see R-H0p).

## 4. Off-row (brief)
1. Cost (P4:128–129) ✓: 25×4.8e9 + 2×4.8e11 = 1.08e12; 64 directions (6 + 57 windows [32+16+8+4+2 − 5] + 1) → 7.0e13 + 2.4e12 ≈ 7.2e13 per state, 1.45e14 total. It omits the 32 + 128-batch gradients and JVPs (≈ 5e11, <1%). Wall 3.6–5.2 s per corner (s150.log 56.0→59.6→64.8) ✓.
2. c₀ = 4.14F is AF4-derived, not F1c (R-H0b note).
3. Code fact: `state()`'s `K` is the training length (a1s3_split.py:107 `make_pool(K)`, :114 rate decay), not the memory horizon; the stage-3 change should use another name for the horizon.

VERDICT: BLOCK

Required fixes (minimal):
1. P4:90: add why the R(1) re-measurement can change the answer (F8 not root-tested and possibly beyond R; KG2 set difference; rate 0.025 states; needed as the K = 1 point of the decision curve).
2. P4:65, P4:72 and P4:120: replace "shown valid" / "transport-valid" with "inside the root-test estimate (orders 24/32) of M2's lower-bound radius; at CE the bound is unchecked, so validity is not shown".
3. P4:141: add `diag.py` (e8510814…) to the planned fact's script md5s (and cite F20's provenance for `a1late_state.py`).
4. Late-phase readout (P4:69–75): (a) cite F20's SOAP ratios now (a/d 0.0283 / 0.0425; s = 1: 0.0049 / 0.0377) and F2, F3, F16, AF1 for the early/late contrast, with a Needed? entry; (b) label it "1 seed, one state per phase, preliminary, kept out of explanations"; (c) "transport-valid K" → "K inside the root-test estimate of M2's lower bound (unchecked at CE)"; (d) recompute corner d at both caps or label the ratio cap-dependent with no error; (e) "captured fraction" → "ratio to corner d", numerator cap stated.
5. Bump the header to rev 5.1.
6. (Soft, recommended) P4:85 carry F5's stand-in label; P4:105 say "imprint-model r, not E6's r"; P4:30 tag the 4.5% as a quadratic-line figure; P4:25 cite AF4 for 4.14F; P4:135 compare against results.json full-precision values. Theory admin to answer the F8 flag on P4:107's bands.

R-H0b: PARTLY_MEASURED
ROW: FAIL


---
## P4 rev 6: knowledge admin k5, round 5 (2026-11-30), R-H0p on the whole contract, then each round-4 finding, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 53774575ae44….
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r5.md`) drafted the audit below (`drafts/r5/P4_knowledge.md`); I own the verdict. Flop convention: matrix products only, `series_flops` (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`). I re-read the cited lines for the items I rely on: the F2, F3, F16, AF1 and F20 citations are now present (fix 4a). Line 91 (F5 "the measured information SOAP's m holds") is soft (R-S2). Line 65 compares I_32 with F20's corner b: P4 runs the modified a1s3_split.py, the same TF32-off draw path as F20 (KG2), so the comparison is same-path. **The run must state TF32 off at the draws, as F20 does; a TF32-on path would make line 65 a cross-path comparison (KG2).** Flop figure at line 136: by the knowledge admin's convention ruling (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`) the matrix-product cost is about 1.5–2.1e14; 0.7–1.1e15 is a1s1b_red's upper bound. Soft, since the decision uses one convention.

# P4 rev 6, knowledge row audit, round 5 (knowledge admin k5 sub-auditor, draft, 2026-11-30)

Audited file: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md`, **md5 53774575ae44cadc2edc8aaed181fe70** (201 lines). Header line 1: "Proposal P4 (rev 6)". Line numbers below are P4:n of this file.
Read: the whole contract; BEST_STEP.md (199 lines, in full); AUDIT_RUBRIC.md; knowledge_admin5/RULINGS.md; BRIEF_r5.md; CHARTER §1, §2, §4, §5 and both appendices; WORKER_GUIDE §4; SWARM_SETUP §2b; soap FACTS (F2, F3, F5, F8 and notes, F10, F16, F17, F18, F20, KG1–KG3), adam FACTS (AF1, AF2, AF4); RUNS.md (grep; "Flags" and "Divergences classified" in full); ESTIMATORS E1, E5, E6, E8, E10; DESIGN §2 (M1–M4, M2 CE scope note); ACCOUNTS (7); STATUS.json; the last k5 section ("round 4") of `active/gates/notes/P4_knowledge.md`. Logs: `bso_A1s3_r1/s150.log`, `s500.log`, `s{150,500}/results.json`. Code: `bench/a1s3_split.py` (dd0ce4ed…), `a1s1b_red.py` (974d947d…), `bso.py` (567a977a…), `oh1.py` (`series_flops`), `diag.py` (e8510814…).
Searched: `$SCRATCH/hn_logs/dbg_*`, `bso_*`, `node/`, `held/` (other admins' folders excluded), `active/inbox/`, `knowledge/inbox/` for I_K, seen-batch, K-window, memory horizon, displacement root tests, 4096-sequence gradients: no measurement (text hits only in held/P2/test_repo copies of unrelated contracts and OH1 code). No bso_/dbg_ run is newer than `bso_A1s3_r1` (2026-11-29 15:13) except OH1 v3 and check_repro logs.
One light login-node computation (Shifter, seconds): the flop constants of `bso.py`/`yardstick_seq.py` (F_TOK 147456, F_FWD 1.510e8, ATT 1/12) to check the cost lines.
Not read: other roles' notes, audit_calibration/, other admins' held/ folders.

RULINGS:
- **L9** "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeyed.** Guard 0.999·ρ̂₃₂ labelled a numerical stand-in for the supremum, owner-allowed; "ρ̂₃₂ is an estimate of the edge, never R" (P4:5); "Edge corners may lie outside R" (P4:52).
- **L13** "The batch best step is the same formula with the expected objective given what the step sees ... (what a method with perfect memory could track)." **Obeyed.** Reference only (P4:19); I_K "not the conditional mean of DESIGN M1–M2" (P4:48–49).
- **L14** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeyed.** No CE best step assumed; corner d "not a room reference" (P4:64).
- **L19** "we can just take the limit or the supremum ... The only cap is the edge of the region of convergence". **Obeyed** (P4:5; owner answer: 0.999 guard allowed; charter line 395 cap-set label, P4:28).
- **L20** "It must hold for any network, any smooth loss including cross-entropy ..." (break: Theorem 12's per-mode form applied to CE). **Obeyed.** "No CE design claim rests on it" (P4:7); "Theorems 11–12 are squared-error statements" (P4:86).
- **L21** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed.** O4 readout and E6 fit are side readings tagged order 1, R dropped, start kernel (P4:55–63); the decision reads only the measured capped curve (P4:8, P4:23).
- **L22** "... the kernel is the one at the end of the step." **Obeyed.** G_D "at the start weights θ_k [truncation: start kernel ...]" (P4:57), side reading only.
- **L23** "No distributional form (no Gaussian) is assumed. No per-mode trust levels." **Obeyed.** E6's isotropy "[assumed; checkable on data, pending]" (P4:63); no per-mode weights; equal weights are across batches, not per mode (P4:7).
- **L24** "... a theoretical object that can't ever be computed ..." **Obeyed.** Fit residual read in R-H2b order (E5 first, P4:61–62), not as a fact about the theory.
- **§8 L189** "The per-mode form of the expected residual for cross-entropy." **Obeyed** (P4:7, P4:86, P4:107).
- **§8 L190** "A rate of convergence ... in $m$ ..." **Obeyed.** The 24→32 change is "a self-consistency spread, not an error bound" (P4:29–31, P4:147).
- **§8 L191** "Anything about more than one step or about the final loss." **Obeyed.** "a one-step decrease per step-flop; the theory decides nothing about training per flop" with F17 (P4:29); late-phase readout "one-step readings (L191; F17)" (P4:81).
- Owner design decisions: cap = edge of R kept; no bar ("No threshold", P4:27; P4:14); older work redone (F8 used as context only, P4:94; STATUS A6 "F8 reuse waits for A1-T-rootlin" respected); OH1 hold untouched (P4:15). Owner answers: 0.999 guard (P4:5), 24→32 a spread (P4:29), inside-R divergence a bug (P4:13) all respected.

## 1. R-H0p on the whole contract: **PASS**
- **R and its edge.** Every corner is a direction scaled to its A-line optimum inside {ρ̂ > 1} at each cap (P4:51), capped at the 0.999 guard; "Corners are taken inside the root-test estimate {ρ̂₃₂ > 1}. Edge corners may lie outside R (KG3; no error bound against R, ACCOUNTS (7))" (P4:52). Both caps reported; their difference "a spread, never an error bound" (P4:30). Edge-bound decreases are "cap-set (at 0.999·ρ̂₃₂)" (P4:28), per charter line 395. Allowed. Note: ACCOUNTS (7) also says that where the two orders disagree on edge membership the verdict is "undetermined at K = 24/32"; the edge flag (P4:52) and the rule's "corners that are not edge-bound" (P4:27) should carry that label.
- **Best step / batch best step.** Reference only (P4:19). I_K a named stand-in (P4:47–50); corner d "a stand-in, not a room reference" (P4:64, P4:79). Allowed.
- **Φ_k.** The O4 readout is the order-1 model quantity, "not a loss decrease, wherever η* ≥ ρ̂₃₂(u)" (P4:58, E10 item 3), start kernel and CE loss order 2 tagged (P4:57); side reading. Allowed.
- **χ_k and the gain.** No gain estimator in the task. Equal weights "a design choice that no BEST_STEP statement gives" (P4:7). E1 used only for fresh reading noise ∝ 1/K at fixed weights (P4:85). M3–M4 and MEMORY_GAIN cited as "a different object from K" (P4:85). Allowed.
- **Reference optimizers.** SOAP's corner a is Δ's zero point (P4:24); the rule ranks dec/cost with "No threshold" (P4:27). Not a bar. Allowed.
- **Errors of estimates.** KG1 floor (P4:32); cap dependence a spread (P4:33); 4.5% grid step "a quadratic-line figure" (P4:33); Δ(1)'s fresh-draw error sets the reachable precision (P4:34); window spreads "limit nothing" (P4:35). Allowed. Note (to the theory admin, R-H2a): the precision is stated for Δ(K) (±20%, P4:31) while the rule ranks dec_F(I_K)/cost(K) (P4:27); the error is stated for K = 1 only; for K ≥ 2 it follows from E1's 1/K only for fresh readings, which seen batches are not (E5). Not a FAIL on this row: the error sources are named, and the decision is labelled interim and preliminary (P4:30).
- **Divergence classification.** No training run; a non-finite corner value is "left R or unclassified" (P4:13), as E10 item 5 class (i) for steps known only by an estimate; each corner logs s, ρ̂₂₄, ρ̂₃₂ (as F20's code does, s150.log:57.7–72.0). Allowed.
- **Transport reading.** "the largest K with m < 1 at both orders (the outputs-only root-test estimate; transport validity not shown)" and "on CE, this is not the transport radius (DESIGN M2 ...)" (P4:69–70). Matches DESIGN M2's t6 scope note (CE: the softmax denominator is a further source). Allowed.
- No OWNER QUESTION arises: nothing in the design uses a distributional model, per-mode weight, damping, fraction or partial sum as a decision input.

## 2. Earlier k5 findings (round 4, on f09d0b9c…)
1. R(1) repeat without "why that can change the answer": **fixed.** P4:96 "**Why that can change the answer** (k5 fix 1): F8's points were not root-tested and may lie beyond R; F8 is a different set draw (KG2); the states are at the tuned rate; and R(1) is the K = 1 point of the decision curve itself." Matches F8's note (FACTS F8, "F8's points were not root-tested").
2. "shown valid" / "transport-valid": **fixed.** P4:69, P4:78, P4:128 read "validity not shown"; "transport-valid" survives only in the rev-5 CHANGES record (P4:175).
3. diag.py md5 missing: **fixed.** P4:148 "`diag.py` (e8510814…)" (actual e851081437f4…), and "`a1late_state.py` as in F20's provenance".
4. Late-phase readout:
   - (a) cite F20's SOAP ratios and F2, F3, F16, AF1: **fixed in substance.** P4:75 "Already measured (k5 fix 4a), from F20: ... 0.0283 / 0.0425 ...; SOAP's step at s = 1, 0.0049 / 0.0377. The early/late contrast is also in F2/AF1 (edge_lin), F3 and F16." Re-computed: 0.001883/0.06659 = 0.0283, 0.000984/0.02314 = 0.0425, 3.2356e-4/0.06659 = 0.0049, 8.715e-4/0.02314 = 0.0377 ✓. **Not done literally:** the Needed? block (P4:83–99) still has no entry for the readout; its R-H0b answer sits in the readout block. One-line fix (below); not a wrong answer, so not a FAIL.
   - (b) label: **fixed.** P4:74 "Labelled "1 seed, one state per phase, CE; preliminary; kept out of explanations"", also in the produced-fact label (P4:147).
   - (c) "transport-valid K": **fixed** (P4:78).
   - (d) corner d at both caps: **fixed.** P4:64 "recomputed at both caps"; P4:79 "corner d at both caps, edge-bound".
   - (e) "captured fraction" → "ratio to corner d", numerator cap stated: **fixed** at P4:79; one leftover "the same fraction for SOAP's step" (P4:80) (R-S2, soft).
5. Header bump: **fixed** ("rev 6", P4:1). Note: P4:2 says rev 6 "answers round 5 (... on md5 f09d0b9c…)"; k5's audit of f09d0b9c… is headed "round 4" (`P4_knowledge.md`:239). The round label is off by one (R-H14 note).
6. Soft items:
   - F5 label: **partly fixed.** P4:91 adds "a stand-in estimator" but keeps "the measured information SOAP's m holds against one batch" and does not carry F5's label "not BEST_STEP Theorem 12's per-kernel-mode χ_k" (R-S2).
   - imprint-model r: **fixed** at P4:118 ("the imprint model's r, not E6's r"); P4:113's "agree on r ≈ 8–9 under that model" now refers to the imprint model named at P4:112. Accepted.
   - 4.5% quadratic-line figure: **fixed** (P4:33).
   - AF4 for 4.14F: **fixed** (P4:25); 3.753e11/600/1.510e8 = 4.14 ✓.
   - smoke against results.json full precision: **fixed** (P4:142, `bso_A1s3_r1/s{150,500}/results.json`).
   - F8 flag on t6's dec(1)/a bands: **partly answered.** t6's round-4 update widens θ_500 to 1.5–5 (P4:110), which now contains F8's 3.63; θ_150's 2–8 (P4:115) still has F8's 8.03 at its top with no reason given. Theory admin's item; flag kept.

## 3. The row

### R-H0 (Decision, Needed?, Lookups present): **PASS**
"## Decision (R-H00)" P4:22 (decision P4:23, precision P4:31, effort P4:36, stop P4:40); "## Needed? (R-H0)" P4:83 (R-H0a P4:84, R-H0b P4:88, R-H0c P4:98, "So the task is" P4:99); "## Lookups" P4:144.

### R-H0b (already measured?): **PASS**
- "R-H0b, knowledge: PARTLY_MEASURED" (P4:88): agreed after the search above. No fact, ledger row, observation or log holds a seen-batch I_K corner, a K > 1 memory, window spreads, a 4096-sequence corner or K-step displacement root tests at these states. RUNS.md has no such row (grep "window", "replay", "displacement", "4096": only the P3 sim2 row, a different object).
- Ids and numbers checked:
  - F20 corners a / b 0.001883 / 0.06896 (θ_150), 0.000984 / 0.01709 (θ_500) = s150.log "dec_F 1.8832e-03", "6.8956e-02"; s500.log:17, :19 ✓. s_A 0.527 / 1.894 ✓. cos(m, g_D) 0.049 / 0.075 ✓. Corner d edge-bound at both states (m 0.9764 / 0.9857) ✓; b (0.06896) and F18's lowest point (0.10045) exceed d (0.06659) at θ_150 ✓.
  - m values in t6's update (P4:110): a 0.216 / 0.215 (s150.log:59.6 "m 0.2165"; s500.log:17 "m 0.2152"), b 0.9965 / 0.462 (s150.log:64.8; s500.log:19 "m 0.4623"), d ≈ 0.98 ✓.
  - F10 m 0.4087 (s150.log:57.7 "m 0.408744") and θ_500 0.1136 (s500.log:15 "m 0.113636") ✓.
  - F5 CE 0.046–0.224 ✓ (label: see R-S2). F8 within-path ratios 0.21 / 0.24 / 0.14 ✓ (round-4 check of ce.log); F8 labels and stepgap md5 8d397113… ✓ (actual 8d3971133a4a…).
  - State pins θ_150 9fd7c960…, d_soap 6c6fbf1a…; θ_500 abecb63c…, d_soap 76869d38… ✓ (F20 provenance).
  - Code: `a1s3_split.py`:106–107 (`state()`, `make_pool(K)`) ✓; :220 (settings with `A.TOL`) ✓; :245 (D/F/A draws, after TF32 set off at :234) ✓; `a1s1b_red.py`:50 ("root_test_error": "2-9% ...") ✓. "lines 117–121" for the K = 1 batch (P4:25): the gradient copy `gB` is at line 122 (backward at 119); cite 119–122 (R-H12 note).
  - Charter line 395 (cap-set label) ✓; AF4 4.14F ✓.
- Repeat (R(1), P4:96): label changed and why it can change the answer, both stated ✓ (item 2.1). Corner a, b and SOAP's s = 1 decreases are re-measured as the smoke's reproduction check against F20 (P4:142), which is a check, not a new fact ✓.

### R-H0b+ (estimates against measured facts): **PASS** (two flags)
- No gain estimator, so F5, AF2 and the pi1 / pooled χ̂ rows are N/A as comparisons; F15 (MSE) N/A.
- F20: the smoke prints a and b at both caps and on the readout against F20's results.json values, with a 1e-6 relative stop rule at full N (P4:142). F18–F20 m values match the predictions' inputs (above).
- **Flag 1 (to the theory admin):** t6's "dec(1)/a: 2–8 at θ_150" (P4:115) against F8's within-path 8.03 at CE 150 (ce.log, round-4 check): at the band's top, no reason given why F20's state sits lower. Context only (F8 is another rate, path and cap).
- **Flag 2 (KG2):** I_K uses replay batches drawn TF32 on (P4:53), while corner b's D, the 4096 set and Δ(1)'s fresh batches are drawn TF32 off (P4:53, P4:34). The seen-against-fresh difference is read as "E5's bias plus scatter (one draw)" (P4:65) and Δ(1)'s error comes from TF32-off fresh batches against a TF32-on K = 1 reading. KG2's draw-path difference is a third component of both and is not named there (it is named on the fact, P4:147). Recommend adding "plus the KG2 draw-path difference (unmeasured)" at P4:65 and P4:34.

### R-H2 (estimate stated as the theory's quantity): **PASS**
- ρ̂ never called R: P4:5 "never R", P4:52, P4:103 "The estimate is never called R; edge corners may lie outside R".
- Transport: "outputs-only root-test estimate; transport validity not shown" and "not the CE transport radius (DESIGN M2)" (P4:69–70, P4:78, P4:128) ✓.
- r a model parameter (P4:63); F8 "Context, not an estimate of E6's r" (P4:94); I_K a stand-in (P4:49); corner d a stand-in (P4:64); Δ(K) built from stand-in corners, never "best" ✓.
- No d*, χ_k or R stated from an estimate.

### R-H11 (seeds and states): **PASS**
Chosen K "an interim design input, 1 seed, preliminary, not to be used to close or adopt anything until replicated" (P4:30); produced fact "1 seed, one state per phase, CE; preliminary" (P4:147); late-phase readout labelled (P4:74); F20 and F8 labelled 1 seed, preliminary (P4:89, P4:92); t6's imprint model "new, unaudited and a model, not theory" (P4:112).

### R-H12 (traceability; planned provenance): **PASS** (notes)
- Numbers in the contract carry a log path or fact: s150/s500.log lines, ce.log + stepgap md5, F20 results.json, AF4; the F4-derived number is gone.
- Planned fact (P4:147–148): md5s of modified `a1s3_split.py`, wrapper, `a1s1b_red.py`, `rootR.py`, `series.py`, `stepgap.py`, `diag.py` (e8510814…), `bso.py`, `yardstick_seq.py`, `soap.py`, `a1late_state.py` (via F20), the pinned contract, the check_repro log, replay indices with a token-tensor md5 and the state md5s ✓.
- Notes (recommended): (i) the generator seeds of the 4096 set, of the 16–32 fresh error batches and of the F halves are not named (KG2: a seed plus the TF32 flag names a set); (ii) P4:25 cites `a1s3_split.py` 117–121 for the K = 1 gradient, which is copied at line 122; (iii) the "3.18e13" (P4:136) is `bso_A1s3_r1/s150/results.json` "flops_total" 3.177e13; give the path.

### R-H14 (movement history): **PASS**
P4:150 "A1 (stage 3 continuing). Stuck loop: no." STATUS.json (md5 d55dbc96…) A1 has no history list and P4 has no entry; no return to an earlier directory; rev 6 is a new content version. Note: P4:2's round label (rev 6 "answers round 5" on f09d0b9c…) does not match k5's record (round 4 on f09d0b9c…); the gate record should use one numbering.

### R-S1 (vocabulary): **PASS** (note)
"weight-basis direction" (P4:87); "Gauss–Newton matrix" (P4:57); "residual curvature dropped" (P4:72) is DESIGN M2's term. Note: P4:23 calls Δ(K) "the gain over SOAP's direction"; in this project "gain" is χ (M3, F5). "decrease over SOAP's direction" avoids the clash.

### R-S2 (no overstatement): **FAIL (soft)**
1. P4:91 F5 "the measured information SOAP's m holds against one batch": F5 is the pooled weight-basis stand-in (E4), "**not** BEST_STEP Theorem 12's per-kernel-mode χ_k" (F5 k5 label); "the measured information" overstates it.
2. P4:136 "the total is about 0.7–1.1e15 flops ... The rev-5 figure (1.45e14) used the oh1 per-32-sequence convention and was 5–7× low." Under the flop convention settled by the knowledge admin (2026-11-30), the project's count is matrix products (`series_flops`); `a1s1b_red.flops()` charges the whole forward at (K+1)(K+2)/2 per row and is an upper bound. Checked: a root test on 1024 rows is 2.71e12 by `flops()` against 5.14e11 by `series_flops(32)` (ratio 5.28; F_TOK 147456, ATT 1/12). So 0.7–1.1e15 is the upper bound, and rev 5's 1.45e14 (4.8e11 per root test) was close to the project's convention, not "5–7× low". Saying so compares the two conventions as if one were an error.
3. P4:80 "the same fraction for SOAP's step": a leftover of "captured fraction" (d is a stand-in; ratios can exceed 1). Use "the same ratio to corner d".

## 4. Off-row (brief)
1. **Flops.** The decision's cost(K) = c₀ + (K − 1)·3F with c₀ = 4.14F "counted as in AF4 (matrix products only)" (P4:25) uses one convention throughout, so the comparison is consistent. The run cost (P4:136) uses the `a1s1b_red` upper bound. By `series_flops`: 64 directions × (2–3 root tests × 5.14e11 + one 25-point line, 1.21e11) ≈ 7.3e13–1.06e14 per state, **about 1.5–2.1e14 for both states**; the a1s1b_red figure is ≈ 5× that. Report both, the upper bound labelled as such, and do not log or compare the run's `flops_total` (a1s1b_red counter) beside cost(K) (matrix products).
2. **Rule wording** (to the active and theory admins): P4:27 restricts K to "corners that are not edge-bound", while P4:28 lets a cap-set corner be read and the choice be labelled "conditional on the cap estimate". The two lines disagree on whether an edge-bound corner can set K.
3. **Precision of the ranked quantity** (to the theory admin, R-H00/R-H2a): see §1, errors of estimates.
4. Code fact: `state()`'s `K` (a1s3_split.py:107, :114) is the training length; the stage-3 change needs another name for the horizon (round-4 off-row 3; not mentioned in rev 6).

VERDICT: PASS

Required fixes (minimal; none is a hard-item FAIL; recommended before the pinned contract):
1. P4:136: label 0.7–1.1e15 as the `a1s1b_red` upper bound (whole forward at (K+1)(K+2)/2 per row, ≈ 5.3× `series_flops` at order 32), give the matrix-products figure (≈ 1.5–2.1e14 for both states), and drop "the rev-5 figure ... was 5–7× low".
2. P4:91: replace "the measured information SOAP's m holds against one batch" with F5's label ("pooled weight-basis stand-in, E4; not Theorem 12's per-kernel-mode χ_k").
3. P4:80: "the same fraction" → "the same ratio to corner d".
4. Needed? block (P4:88): one line pointing to the late-phase readout's R-H0b answer (F20 ratios; F2, F3, F16, AF1) at P4:75.
5. P4:65 and P4:34: name the KG2 draw-path difference (replay TF32 on; D, 4096 set and fresh batches TF32 off) as a component of the seen-against-fresh difference and of Δ(1)'s error.
6. P4:148: name the generator seeds (and TF32 flag) of the 4096 set, the fresh error batches and the F halves; P4:25 cite `a1s3_split.py` 119–122; P4:136 give the results.json path for 3.18e13; P4:2 align the round label with the audit record.
7. (Soft, recommended) P4:52/P4:27: carry ACCOUNTS (7)'s "undetermined at K = 24/32" where the two orders disagree on edge membership; P4:23 "gain" → "decrease". Theory admin to answer Flag 1 (θ_150 band against F8's 8.03).

R-H0b: PARTLY_MEASURED
ROW: PASS
