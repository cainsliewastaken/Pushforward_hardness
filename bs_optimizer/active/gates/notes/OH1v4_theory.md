# Gate note: OH1 v4 rev 1 (the memory direction on MEMORY_GAIN §7's gain) — theory admin t6, 2026-11-29
- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/OH1_v4.md`, md5 d9b9ae31b3dc8c4a0c9bbff41c7a5900 (the revision that adds the late-phase readout; first read at 8d232aa7…, diffed).
- **Calibration:** PASS 12/12 (PC1–PC12) this session. **Authorship:** not the author. **Split:** one sub-auditor (`$SCRATCH/hn_logs/held/theory_admin6/subaudit/OH1v4_draft.md`). I re-checked the blocking quotes, the code lines oh1.py 180–184 and 458–468 and run_oh1.sh line 119, and the sub-auditor's halves arithmetic.

RULINGS:
- BEST_STEP line 9, "The only cap is the edge of $R$.": obeyed (0.999·ρ̂₃₂ guard, owner-allowed; the estimate is not called R).
- BEST_STEP line 23, "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": obeyed (moment-based gain; Theorem 7 not used, so no owner question).
- BEST_STEP line 21, "no partial sum is a result": obeyed (m = 1, order 1 labelled).
- BEST_STEP line 191, "Anything about more than one step or about the final loss.": obeyed in the predictions (labelled fact-based); branch (b) needs the label (fix 4).
- Owner, 2026-11-29, "Yes, if it diverges inside the radius of convergence, it's a software bug." / ESTIMATORS E10 item 5: violated at rule (iii) (finding 1).
- Owner, OH1 hold "until P3 derives the memory gain estimator": P3 is merged (theory/MEMORY_GAIN.md); the main agent confirms with the owner.
OWNER QUESTION: none.

R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | with every step inside the estimates is a fault of the design's steps, a finding to explain (BEST_STEP L191).
- (1) Steps inside the root-test estimates are "unclassified as to R" (E10 (i)); the contract says so itself at lines 90–91. Class (iii) needs R membership shown.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | ρ̂ on the batch can only overstate the full-data radius (BEST_STEP L40).
- (2) This holds for the exact radii, not for a finite-K root test (ACCOUNTS (7); F15). The wording came from my own P1 round-3 note; it is corrected in P1's round-4 note. The code runs the root test on the xsep sequences (kR = 24), not on "the step's batch": name the point set and make the code match.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | the logged clip bias of g_t at g ≈ 0 does not exceed ½√(v_pool/T*) [exact inequality];
- (3) The bound is first order, with a plug-in v_pool, and one run cannot measure an expected bias. The "theory parts" of the prediction are not measurable as written (line 137 is an O(·) term; line 138 says "most tensors").
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | Bind frequency (ρ̂₃₂ binds): 0.3–0.7 of steps on CE, higher on MSE (50%).
- (4) v2's logs show 37–41 of 600 binding steps on CE (about 0.06). The prediction ignores a measured fact (R-H8). This is also consistent with edge_lin: SOAP's late steps sit 20–30× inside the estimated radius.

## §7 conformance (MEMORY_GAIN, as merged; md5 ba2ff1b2… plus the line-236 fix)
- Predictable time-averaged per-tensor pool, the current reading excluded, the clip, b from its own plug-in moments: conform in the contract text. Not yet written in code (`gain=ppool` missing).
- The noise reading and its f are unnamed. The code uses two halves, f = 1 (oh1.py line 182), which doubles v_pool against within-batch (f = 31) and changes T* and the sd.
- w = E[g trS]/E trS and the lag −(T+1)/2·ġ: absent; to be logged as predicted quantities.
- EMA β = (T* − 1)/(T* + 1) with T* varying over time: an unstated truncation (§4's lag and 1/Σa_j² = T hold at fixed T).
- T bounds: the sufficient ε-bounds are reported, not used, and T* is primary. This conforms.

## Row
- R-H0 PASS (blocks present). R-H0a: PARTLY_ANSWERED (the contract's own answer is correct).
- R-H00 FAIL: arm 3 is a third of the 18 runs and enters no branch (r3 arm 9 already gives a per-step pool on the same base). The late-phase readout serves P7's decision, which is not named.
- R-H1 FAIL (the noise reading unnamed; the χ̂ shadow undefined; N_eff, κ_u and v_pool not labelled "estimate of"; κ_u's per-sequence pass is not "no extra pass").
- R-H1b FAIL: the cap in the existing code is one-sided (oh1.py line 464 caps only η > top), one order only, logged every 10 steps; ppool is not written; the run estimate of 10–18 min exceeds run_oh1.sh line 119's `timeout 15m`.
- R-H2 FAIL (1, 2). R-H2a FAIL: no stated error for ġ, v_pool, N_eff, the 3-seed paired SE (2 dof) or the captured fraction against their uses, and no reason why a per-step order-32 test is needed given v2's bind rate.
- R-H3 FAIL (the EMA truncation). R-H6 FAIL: branch (a) "adopted" rests on underived constants; lamavg = pi1 for λ and gne = 2 are undisclosed (charter §5.4: interim use only, disclosed).
- R-H7 FAIL for the MSE leg: P1's MSE line-over-jvp gap is unexplained.
- R-H8 FAIL (3, 4; the cost totals disagree, 210F vs 250F per step).
- R-H11 PASS (3 seeds; MSE preliminary). R-H14 PASS (each move carried new content).

## Theory admin's prediction
The theory decides the one-step quantities, marked; the rest is fact-based (BEST_STEP §8 line 191). Numbers are for the code's two-halves reading.
- [exact, Theorem 5] Target: the window's S-weighted mean of g* = trP/trS per tensor; its value is not decided.
- [first order] At g ≈ 0: b = 2/(T N_eff) ≈ 5e-5 to 5e-3; sd √(v_pool/T); clip bias ≤ ½ sd.
  - Unaudited arithmetic, checked by me: with independent halves at g* = 0, D = ξ₁·ξ₂ gives v_pool = 4/N_eff with N_eff = (tr C_h)²/tr C_h² for any law. So the 4th-order uncorrelation condition is not needed at g ≈ 0 with halves. To theory/inbox through a worker if used.
- Fact-based (|ġ| ≈ 3.5e-4 mid-run from F5):
  - T* ≈ 40–175 mid-run (N_eff 1000–10), sd 0.01–0.05, lag 0.007–0.03;
  - late T* ≥ 150 on ≥ 60% of tensors (70%);
  - the ε = 0.05 bounds are met on ≥ 70% of tensors late (65%; the proposer says unmet on ≥ half);
  - if g* decays like 1/t (M4), late g_t sits at its clip floor 0.005–0.03;
  - late energy-weighted g_t: CE 0.06 (0.02–0.15), MSE 0.15 (0.05–0.45), below arm 3's on ≥ 80% of tensor-steps (75%);
  - |w − mean g_t| < 0.01 late (70%);
  - pi1 shadow κ ∈ {0, 1} on ≥ 90% of tensor-steps;
  - N_eff 5–200, median about 30 (50%);
  - bind frequency CE 0.02–0.15, MSE 0.2–0.6 (65%);
  - non-finite losses 0 (any would be a bug).
- End loss (fact-based): CE seed 5, arm 2 1.34 (1.32–1.36), arm 1 1.335 (1.31–1.37), arm 3 1.37 (1.355–1.39); paired arm 1 − arm 2 −0.005 (−0.02 to +0.015); branches (a) 30%, (b) 55%, (c) 15%. MSE arm 2 5–8, arm 1 4.5–7.5, mostly "not resolved".

## Required fixes
1. Rule (iii) under E10's classes (inside the estimates = unclassified); disclose the 50-step window as a reporting setting.
2. Line 49 as in finding 2; name the root test's point set and make the code match.
3. State the errors for ġ, v_pool, N_eff, the paired SE and the captured fraction; justify the per-step order-32 test against v2's bind rate.
4. Label branch (b) fact-based (an end-loss tie says nothing about the per-step limit, §8).
5. Branch (a) is "interim, conditional on b2, pf, GG decay, lamavg = pi1, gne, jsub and the 0.999 guard"; disclose lamavg and gne.
6. Name the ς̂² reading and f; define the χ̂ shadow; label the estimates; cost κ_u's pass.
7. The EMA-weights truncation, or a fixed T over a stated span.
8. Log w and the lag beside g_t.
9. Late-phase readout: name its denominator as a stand-in, label the owner's sentence as an expectation, and name P7's decision (or drop it).
10. Arm 3: give it a branch or drop it.
11. Code: a two-sided cap; ρ̂ at K = 24 and 32 from one series; per-step logging; the EMA update after use; the timeout.
12. Measurable "theory parts"; the bind prediction consistent with v2; one cost total; pin MEMORY_GAIN's md5.
13. The MSE leg waits for, or is argued independent of, P1's explanation.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=d9b9ae31b3dc8c4a0c9bbff41c7a5900 items=R-H0a
ROW: FAIL
SIGN gate=OH1v4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=d9b9ae31b3dc8c4a0c9bbff41c7a5900 items=R-H0p,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 5: OH1 v4 rev 2 (2026-11-30; R-H0p on the whole contract, then my round-4 fixes, then new text and §7 conformance; the round-4 sub-auditor re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/OH1v4_r5_draft.md`; lines 30, 58 and 182 and oh1.py lines 176–179 re-read by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/OH1_v4.md`, md5 2d802d1f37887e7b62d08a8f7422e8b1.
RULINGS: BEST_STEP line 191, "Anything about more than one step or about the final loss.": violated at line 30 (finding 2). The owner's divergence classes (E10 item 5) are now obeyed. BEST_STEP line 9 (the cap): obeyed in the text; the code is unchanged (finding 4).
OWNER QUESTION: none.
- Round-4 fixes:
  - Fixed: 1, 3, 4, 5, 7, 8, 9 and 13, plus fix 2's text.
  - Not fixed: 10 (arm 3's branch, now with a reading that is itself wrong, finding 2), 11 (code) and part of 12 (measurable theory parts).
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | A resolved difference is read against MEMORY_GAIN Theorem 1 / Proposition 2 (current-reading inclusion biases the gain).
- (2) An end-loss difference between arms is read against one-step results. MEMORY_GAIN Theorem 1 and Proposition 2 are about a step's gain, and §8 line 191 forbids reading end losses against theory. The comparison is also confounded: arm 3 uses the two-halves noise reading, arm 1 the 31-dof xsep reading. Report arm 3's logged gain against Theorem 1's one-step prediction instead, or drop the reading.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | The derivation above puts ppool at or below the per-step pool, within √(v_pool/T) of it.
- (3) The contract's own floors (line 69) allow a gap up to ½√v_pool (the per-step pool's clip bias), not √(v_pool/T). Header A4 concerns w, not the logged g. Lines 174 and 175 are not numbers, and the unclipped ĝ needed to check them is not logged.
- Row:
  - R-H1 FAIL (1): line 58 defines ν² as the squared gradient reading. MEMORY_GAIN §1 and Theorem 5 use the innovation ν = reading − prior (as oh1.py line 179 computes it). With the raw reading, 1 − Σς̂²/Σν² is not an estimate of g* = trP/trS.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md |   - ν_t² = Σ over the tensor's entries of the squared mean gradient reading;
  - R-H1b FAIL (4): no code is written. oh1.py and run_oh1.sh are unchanged: a one-sided cap at line 464, one order, logging every 10 steps, `timeout 15m`. So line 50's "The code is changed to match" is not yet true; state it as a requirement.
  - R-H8 FAIL (3).
  - R-H00, R-H2, R-H2a, R-H3, R-H6, R-H7, R-H11, R-H14 PASS.
- Prediction: unchanged from round 4, except that the late g_t band is read with the innovation as defined in MEMORY_GAIN (CE 0.06, 0.02–0.15).
- Required fixes:
  1. ν = reading − prior (the transported prior), as in MEMORY_GAIN §1 and oh1.py line 179.
  2. Arm 3: report its logged gain against Theorem 1's one-step prediction, with the noise-reading confound stated, or drop the end-loss reading.
  3. Line 182's bound as ≤ ½√v_pool; log the unclipped ĝ; make lines 174 and 175 numbers.
  4. Write the code (two-sided cap, both orders, per-step logging, timeout) and present it for the R-H1b trace before the gate.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=2d802d1f37887e7b62d08a8f7422e8b1 items=R-H0a
ROW: FAIL
SIGN gate=OH1v4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=2d802d1f37887e7b62d08a8f7422e8b1 items=R-H0p,R-H1,R-H1b,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 6: OH1 v4 rev 3 (2026-11-30; R-H0p on the whole contract, then round-5 findings; the round-5 sub-auditor re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/OH1v4_r6_draft.md`; lines 61 and 74 and the code md5s re-checked by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/OH1_v4.md`, md5 e53c8b434b85f1b70e5c54784a9581ef.
RULINGS: BEST_STEP line 191, obeyed (no end-loss reading against MEMORY_GAIN). Owner divergence classes, obeyed. BEST_STEP line 9, obeyed in the text.
OWNER QUESTION: none.
R-H0p: PASS
- Round-5 findings, all fixed:
  - ν is the innovation (L61: reading − transported prior, as oh1.py line 179);
  - arm 3 is read by its per-step gain, with the noise-reading confound stated (L26, L32);
  - the ½√v_pool bound is restated;
  - the unclipped ĝ is logged;
  - the checks are numbers.
- Row:
  - R-H1b FAIL, the only blocker: the code is not written. bench/oh1.py (md5 14479047…) and run_oh1.sh (md5 7dfd0455…) are unchanged: no `ppool`, a one-sided cap at line 464, one order, logging every 10 steps, `timeout 15m`. The contract text needs no change for this; the block lifts with a delta trace of the written code.
  - All other items PASS.
- Text-only, to the author for a diff-confirm (not a new round):
  - T1 (L32, L73, L186): header A4's coupling concerns w, not the offset between logged gains, and it is not valid at a₀ = 1.
  - T2 (L74): v = 2(1 + 1/31) ≈ 2.06 is law-free only when ς̂² and ν come from the same batch (Theorem 3(ii)). For the independent xsep reading c = 0, so v = (k_ν − 1) + v_ς depends on κ_u. State it as a plug-in.
  - T3 (L177): the upper value is about 0.04, not 0.03.
- Prediction: unchanged from round 4 (late CE g_t 0.06, 0.02–0.15; end loss fact-based).
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=e53c8b434b85f1b70e5c54784a9581ef items=R-H0a
ROW: FAIL
SIGN gate=OH1v4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=e53c8b434b85f1b70e5c54784a9581ef items=R-H1b

---
# theory_admin:t6, round 6 delta: OH1 v4 rev 3.1 (2026-11-30; diff from e53c8b43: branch (b) and CHANGES only)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/OH1_v4.md`, md5 8a2fa97a622da0dda1487d7a9c71fba9.
- Branch (b) now points to P7. It is labelled fact-based, with §8 line 191 stated; no theory claim is added, and R-H0p still passes.
- The verdict is unchanged: R-H1b blocks until the code is written and traced. The text-only items T1–T3 still go to the author.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0a
ROW: FAIL
SIGN gate=OH1v4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H1b

---
# theory_admin:t6, round 6: R-H1b as a stated precondition (2026-11-30; OH1 v4 rev 3.1, md5 8a2fa97a622da0dda1487d7a9c71fba9)
- The contract itself passes: R-H0p PASS, and every round-5 finding is fixed. The only open item was R-H1b on code that cannot be written before the contract is signed (task-start hook). As for P5, P7 and P1, R-H1b is a stated precondition, enforced at GPU time by the gate's CODE: PASS on the exact files.
- **R-H1b: theory-to-code trace required before GPU (delta trace on the written code).** It covers:
  - ppool as MEMORY_GAIN §7: the innovation ν, EMAs of Σν² and Σς̂² with the current reading excluded, b by plug-in, the clip, T*;
  - the two-sided cap at 0.999·ρ̂ at both orders;
  - per-step logging;
  - the timeout.
- Text-only items T1–T3 go to the author for a diff-confirm.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0a
ROW: PASS
SIGN gate=OH1v4 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0p,R-H1,R-H2,R-H8,R-H1b-precondition

---
# theory_admin:t6, gate v5 binding lines (2026-11-30; append only, per NOTE_FORMAT.md and G1 INSTALL.md §3)
DECISION: which memory task opens next, and with what the derived gain is carried into it.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | **Theorem 5.** Let $\mathbf P=\mathrm{Cov}\tilde x$, $\boldsymbol\Sigma=\mathrm{Cov}\xi$ and $\mathbf S=\mathbf P+\boldsymbol\Sigma$.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0a
ROW: PASS
SIGN gate=OH1v4 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0p,R-H1,R-H2,R-H8

---
# theory_admin:t6, R-H1b precondition trace: OH1 v4 code (2026-11-30; done directly; the code read at the lines below, the worker's TRACE.md and smoke results used)
Traced: `$SCRATCH/hn_logs/held/OH1v4/code/bs_optimizer/bench/oh1.py` (md5 c42358b65f52e157038d297bfc50fddf), `run_oh1.sh` (md5 a4f089c249869032f396e8273f3c9b10) and `oh1v4_summary.py` (md5 e3b7abef15ad5fe1004d3096e18ad181), against `theory/MEMORY_GAIN.md` §§1, 3–5, 7 (header corrections included) and the signed contract (md5 8a2fa97a622da0dda1487d7a9c71fba9).
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | **Theorem 5.** Let $\mathbf P=\mathrm{Cov}\tilde x$, $\boldsymbol\Sigma=\mathrm{Cov}\xi$ and $\mathbf S=\mathbf P+\boldsymbol\Sigma$.

**Checked against MEMORY_GAIN, line by line:**
- **ν = reading − transported prior** (lines 345–346: prior = ea + Tr, nu = gp − prior). This is §1's innovation, with gnd transport [order 1].
- **ς̂²** (lines 258–260): Σ of per-entry sample variances of the 32 xsep per-sequence gradients at θ_t, divided by nj − 1 = 31, times c_B = 1/B. That is E1's unbiased within-batch estimate with f = 31, at n = ∞ [w.r.]. It is independent of ν's batch, so c = 0 (ERRATA T2), and Σ over entries is basis-invariant (smoke ratio 1.000000). Agrees.
- **Predictable window** (ppool_gain lines 204–250, called at line 357 before ppool_record at line 373, which appends after `ea.copy_` at line 369). The current reading is excluded, as §7 item 1 and header A4 require. The smoke's recomputation from steps < t matches on 120/120 tensor-steps, and including step t changes it on 120/120, so the test has power. Agrees.
- **Gain**: g = clip(1 − X̄/(Ȳ(1 + b))) (lines 224–232), as §7 item 1.
- **b**: `b = (vy/Yb² − cxy/(Xb·Yb))/T` (line 227). This is Theorem 3(ii)'s b_T = ((k_ν − 1) − c)/T, with the window's plug-in moments of the tensor sums (the delta method for X̄/Ȳ). It is the general form; it needs no 4th-order uncorrelation, so it is the right default (§7 item 1, as corrected). Agrees.
- **T\*** = (2(1 − g)²v_pool/ġ²)^{1/3}, re-set every 50 steps from the trailing min(2T, n) steps and clipped to the steps available (lines 215–223), as §7 item 2.
- **v̂_pool** = the variance of the per-step unclipped ĝ, the first-order v_pool of Proposition 6. Agrees.
- **w = E[g trS]/E trS** with trS read as Σν² [plug-in] (line 235): Lemma 0(ii) as corrected after t7's check. Agrees.
- **Lag, sd, clip-bias bound ½√(v_pool/T), ε-bounds** (lines 243–248): reported, not used. Agrees with §7 and the contract.
- **The two-sided cap**: η = sign(η\*)·min(|η\*|, 0.999·ρ̂₃₂), with the 0.999 a numerical guard (owner), at lines 773 and 782–785. ρ̂₂₄ and ρ̂₃₂ come from one series on the xsep set (lines 718–727; rootR's K + 1 entries). Bind flags at both orders (lines 829–831).
- **E10 classes**: "left the estimate" or "unclassified as to R" per step, never "inside R" (lines 869–872). A non-finite value stops the run and names the first non-finite tensor (nf_report at 498–510, called at every listed point). The 50-step held-out rise is labelled "(i) unclassified as to R". Agrees with E10 item 5 and the owner's ruling.

**Rulings on the worker's choices:**
1. g = 1 at the first gain step (empty window, so m₁ is the first reading): accepted. No window exists, and §7 gives no value; disclose it.
2. An expanding boxcar before the first re-set (T\* = ∞, "clipped to the steps available"): accepted. It is the literal reading of §7 item 2.
3. ġ from the unclipped window gain: accepted, and correct. The clipped g has zero slope at the clip and would make T\* infinite there.
4. (1 − g) from g_{t−1}: accepted. T\* is set before g_t exists.
5. T\* rounded with a floor of 1, and b = 0 at T = 1: accepted. One reading has no variance.
6. The χ ≈ 0 plug-ins for N̂_eff and xm4: accepted as labelled estimates. At χ > 0, k_ν carries the prior error's 4th moment (MEMORY_GAIN "Open"). The raw sums are logged, so another plug-in can be applied after the run.
7. κ̂_u (8 fixed basis indices, biased sample kurtosis of 32 values): accepted as an estimate. With 32 values the kurtosis is biased low for heavy tails; label it so.
8. Late readout on the same fixed held-out pool, scored on F1c's set: accepted. The pool is never trained on.
9. One fixed pool, evaluated in chunks: accepted. The summed squared norms equal one pass, the same union-set object as P1's reference.
10. The pi1 shadow with two-halves noise: accepted. It is comparable with the measured 0.41–0.58.
11. The +120 s start-up for runs under 100 steps: accepted.
12. The χ̂-shadow rotation cost (about 7.7F/step, not in the contract's cost): non-blocking. Computing the shadow every 10 steps keeps its purpose, which is to log quantiles, and drops most of the cost. Either way, T6's measured F/step goes into the cost.
13. Bootstrap settings: accepted as disclosed settings.

**"Not implemented":**
- No automatic switch of b to 2/(T N_eff): correct. b_T is valid without the uncorrelation hypothesis, and §7 offers 2/(T N_eff) only under it; b_alt is logged.
- The "re-check (106F)" in the contract's pool cost: the code runs the pool test plus η\*_p. That is a cost-text mismatch for the author (non-blocking); T6 measures it.
- No script compares T3c with v2's logs, and the batch loss after the step is not logged: non-blocking. Classification uses the held-out rise.

**Non-blocking, to the author:** label κ̂_u's small-sample bias; the χ̂-shadow cadence; the pool-cost text.
R-H1b: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0a
ROW: PASS
SIGN gate=OH1v4 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0p,R-H1,R-H1b,R-H2,R-H8
SCORED: oh1v4_smoke | runs to completion, all outputs finite, wrapper OK | 20 steps, nonfinite none, rises 0, bind32 19/20, class L 4 U 16, F/step 248.2; ALLDONE and wrapper OK (bso_OH1_v4_ce_smoke/smoke_a1_s5.log; node/oh1v4_smoke.log) | held | finiteness and code paths only; bind and F/step are smoke readings, not results
SCORED: oh1v4_T6_a1 | T6: runs 100 steps, finite, F/step ≈ 251F (contract), s/step 2.0–3.1 (contract wall) | 100 steps, nonfinite none, rises 0, F/step 252.5, about 0.7 s/step (68–75 s) | held | finiteness and F/step held; s/step missed (about 3× faster than the r3-based estimate); the timeout is to be reset from the measured 0.7 s/step
SCORED: oh1v4_T6_a2 | T6: as a1 (const arm, F/step ≈ 248F) | 100 steps, nonfinite none, F/step 248.0 | held | timing/finiteness check only; end/floor 1.7461 at 100 steps is not a result
SCORED: oh1v4_T6_a3 | T6: as a1 (pool arm) | 100 steps, nonfinite none, F/step 248.5 | held | timing/finiteness check only; end/floor 1.7714 at 100 steps is not a result
SCORED: oh1v4_T6_bind | contract: CE bind 0.1–0.4 over the run; t6: CE 0.02–0.15 over the run, higher early (edge_lin 1.41 early → 0.05 late) | first 100 steps only: bind32 0.27 / 0.39 / 0.25 (arms 1/2/3); class L 0.07–0.13 | held | early-phase rates, consistent with the edge binding early; not yet comparable with full-run predictions (t6's 0.02–0.15 is a run average and is scored after the 600-step runs); v2's 0.06 was a carried cap over 600 steps
(t6 note: the late-CE gain prediction, 0.06 (0.02–0.15) at k > 300, does not apply to the 100-step T6 runs; it is scored on the full 600-step runs.)
SCORED: oh1v4_ce_a1_s5_gain | t6: late CE energy-weighted g_t 0.06 (0.02–0.15), k > 300 | median 0.0955 (0.086–0.118) over k 301–600 (300 steps; bso_OH1_v4_ce/ce_s5_a1.json, g_ew); mid-run (k 101–300) 0.138 | held | inside the band, above the point. The gain levels off at about 0.1 instead of decaying like 1/t, i.e. DESIGN M4's second case (q > 0), not the clip floor
SCORED: oh1v4_ce_a1_s5_bind | t6: whole-run CE bind 0.02–0.15, higher early (contract: 0.1–0.4) | 27/600 = 0.045, all 27 in k ≤ 100; class L 7, U 593 | held | t6's band held; the contract's 0.1–0.4 missed. The cap binds only early, as the edge_lin facts suggested
SCORED: oh1v4_ce_a1_s5_T | t6: late T* ≥ 150 on ≥ 60% of tensors (70%); ε = 0.05 bounds met on ≥ 70% of tensors late (65%) | late T median 56, T ≥ 150 on 12% of tensor-steps; ε-bounds met on 84% | missed | T* missed (the gain drifts more than F5's |ġ| suggested); the ε-bound prediction held
SCORED: oh1v4_ce_a1_s5_Neff | t6: N̂_eff 5–200, median about 30 (50%) | late median 203 (q10 49, q90 923) | missed | N̂_eff is about 7× higher than predicted. The arm-9 inference from the 0.15–0.27 floor was too pessimistic, consistent with the per-step pool's higher bias
SCORED: oh1v4_ce_a1_s5_end | t6 (fact-based, not theory): arm 1 CE seed 5 end/floor 1.335 (1.31–1.37); non-finite 0 | 1.3359; nonfinite none, rises 0; F/step 253 | held | fact-based expectation; the paired arm 1 − arm 2 is scored when a2_s5 ends
SCORED: oh1v4_ce_a2_s5 | t6 (fact-based): arm 2 (const) CE seed 5 end/floor 1.34 (1.32–1.36); non-finite 0 | 1.3588; bind32 46/600; class L 15, U 585; nonfinite none (bso_OH1_v4_ce/ce_s5_a2.json) | held | inside the band, near its top
SCORED: oh1v4_ce_a3_s5 | t6 (fact-based): arm 3 (per-step pool) 1.37 (1.355–1.39); late arm-1 gain below arm 3's on ≥ 80% of tensor-steps (75%) | 1.3681; bind32 25/600; nonfinite none. Late g_ew median 0.119 against arm 1's 0.096; arm 1 below arm 3 on 61% of late tensor-steps | held | the end/floor held. The gain ordering held in direction, but at 61% the ≥ 80% figure missed: the per-step pool's clip bias is smaller than predicted, consistent with the higher N̂_eff
SCORED: oh1v4_ce_paired_s5 | t6 (fact-based, not theory; BEST_STEP §8 line 191): paired arm 1 − arm 2 at CE seed 5 −0.005 (−0.02 to +0.015) | −0.0229 (a1 − a3 = −0.0322) | missed | outside the band, in arm 1's favour. One seed against a paired spread of about 0.003–0.01, so preliminary; the 2-SE branch is read only after seeds 6 and 7
SCORED: oh1v4_ce_a1_s5 | t6: late CE g_t 0.06 (0.02–0.15); bind 0.02–0.15; ε-bounds met ≥ 70%; T* ≥ 150 on ≥ 60%; N̂_eff median ~30; end/floor 1.335 (1.31–1.37, fact-based) | g_t late median 0.096; bind 0.045; ε-bounds 84%; T ≥ 150 on 12%; N̂_eff median 203; end/floor 1.3359; nonfinite none | held | gain, bind, ε-bounds and end held; T* and N̂_eff missed (detail lines oh1v4_ce_a1_s5_*)
SCORED: oh1v4_ce_a1_s6 | t6 (fact-based): arm 1 at seed 6 = seed 5 + v2's offset (−0.04), about 1.295 (1.27–1.33); late g_t 0.06 (0.02–0.15); bind 0.02–0.15; non-finite 0 | end/floor 1.3146; late g_ew median 0.120 (0.099–0.150); bind32 19/600 = 0.032; L 5, U 595; nonfinite none (bso_OH1_v4_ce/ce_s6_a1.json) | held | all inside their bands; the late gain is again about 0.1, not decaying
SCORED: oh1v4_ce_a2_s6 | t6 (fact-based): arm 2 at seed 6 about 1.30 (1.28–1.32) | end/floor 1.2813; bind32 27/600; L 8, U 592; nonfinite none | held | inside the band
SCORED: oh1v4_ce_paired_s6 | t6 (fact-based, not theory): paired arm 1 − arm 2 −0.005 (−0.02 to +0.015) | +0.0333 at seed 6 (seed 5: −0.0229) | missed | outside the band, in the opposite direction from seed 5. The seed-to-seed spread of the paired difference (about 0.056) is far above v2's 0.003–0.01, so the branch is "not resolved" unless seed 7 changes the picture
SCORED: oh1v4_ce_a1_s7 | t6 (fact-based, not theory; BEST_STEP §8 L191): arm 1 at seed 7 = seed 5 + v2's offset (−0.03; theory_admin6/subaudit/OH1v4_draft.md:223), about 1.305 (1.28–1.34); late g_t 0.06 (0.02–0.15); bind 0.02–0.15; non-finite 0 | end/floor 1.3308; late g_ew median 0.0949 (0.079–0.114) over k 301–600; bind32 15/600 = 0.025 (bind24 15), 14 of them at k ≤ 100; L 3, U 597; nonfinite none, rises 0; F/step 253.4 (bso_OH1_v4_ce/ce_s7_a1.log, ce_s7_a1.json md5 b9d3ca82f34649a7934c9342bc95c226; node/oh1v4_ce_a1_s7.log ALLDONE) | held | all inside their bands (end/floor near the top). The late gain is again about 0.1 and not decaying, as at s5/s6 (DESIGN M4 second case)
SCORED: oh1v4_ce_a2_s7 | t6 (fact-based, not theory): arm 2 (const) at seed 7 = 1.34 − 0.03, about 1.31 (1.29–1.33); non-finite 0 | end/floor 1.3282; bind32 33/600 (bind24 32), 32 of them at k ≤ 100; L 6, U 594; nonfinite none, rises 0; F/step 248.9 (bso_OH1_v4_ce/ce_s7_a2.log, ce_s7_a2.json md5 9fee4404b32b526343e25fd47ea244f0; node/oh1v4_ce_a2_s7.log ALLDONE) | held | inside the band, near its top
SCORED: oh1v4_ce_paired_s7 | t6 (fact-based, not theory): paired arm 1 − arm 2 −0.005 (−0.02 to +0.015); branches (a) 30%, (b) 55%, (c) 15% | +0.0026 at seed 7. Over 3 seeds the values are −0.0229 / +0.0333 / +0.0026: mean +0.0043, sd 0.028, paired SE 0.016 (2 dof); |mean| < 2 SE | held | s7 is inside the band. The 3-seed reading is branch (b), "within 2 paired SE": a fact-based tie that does not resolve the gain choice (§8 L191), the modal branch. The seed-to-seed spread of the paired difference (sd 0.028) is 2–5× the contract's assumed 0.006–0.014, so the 2-SE resolution is about ±0.032, coarser than the decision's stated precision

# theory_admin:tm (fork of the calibrated master), score of oh1v4_T3c (R-H2b0), 2026-11-30; not the author
RULES_AT: 1919c28 HEAD: 7076f83 FRAME_DIFF: none
- Criterion: signed contract OH1 v4 rev 3.1 (md5 8a2fa97a622da0dda1487d7a9c71fba9, pinned at `active/inbox/2026-11-30_OH1-v4-rev3.1.md`), L207 "T3c: arm 2 at v2's settings (xfit = 1), edge = R with carry, against v2's logged values". No numeric tolerance is stated, so the reproduction rule is exact equality of the logged values, as in OH1_T3c of r3 ("max abs held diff 0").
- The v2 value: `bso_OH1_v2_ce/ce_s5_a1.json` (v2 CE s5 arm 1, const, jvp, carried cap; ACCOUNTS "oh1_v2 (CE s5 arm 1, jvp capped) 1.3321"). The arm dict is identical: basis samp, prec gn, trans gnd, gne 2, rint 10, gain const, eta jvp, xfit 1.
- Measured (`bso_OH1_v4_T3c/ce_s5_a4.json`, md5 bffdddbf41194503ba06a903d422c6f7, against v2's md5 3c818129b4e7c81666227435c9651837):
  - end 1.3320612174480473 = 1.3320612174480473;
  - held-out curve: all 60 points equal (max abs diff 0.0);
  - diag list equal; capped 37 = 37 of 600; floor, P, F equal;
  - wall 37.1 s vs 37.8 s (not a criterion).
  - node/oh1v4_T3c.log: REPRO OK, ALLDONE, OH1_v1 OK.
- summary_v4.txt "no v4 runs (plog=1) in the files" is benign. `bench/oh1v4_summary.py` (usage line 3, message line 97) summarises only v4 design arms run with plog=1. T3c's arm 4 is v2's settings with no plog, so it has nothing to summarise. No contract output is missing: T3c needs only end, the curve and the binds, which are logged.
- Order: the contract (L203–211) puts T3c before T6, the smoke and the CE runs; it ran after them (12:46–12:47). All eight provenance files (`bso_OH1_v4_ce/provenance_a{1,2}_s{5,6,7}.txt`, `provenance_a3_s5.txt`, `bso_OH1_v4_T3c/provenance_a4_s5.txt`) carry the identical set of bench and pinned md5s (oh1.py da34adee…, run_oh1.sh 7e84bd1b…, bso.py 6e264a04…, series.py, rootR.py, soap.py d90c23e2…, contract 8a2fa97a…), and T3c reproduces v2 exactly. So the late order does not change how the CE design results read: the bench they ran on reproduces v2. The breach of the contract's pre-run order is a process finding for the active master, not a theory finding.
SCORED: oh1v4_T3c | arm 4 (v2 settings: const, jvp, xfit 1, carried cap rint 10) reproduces v2's logged CE s5 arm 1 values (contract L207; exact, no tolerance stated): end/floor 1.3321, capped 37/600 | end 1.3320612174480473 = v2's; 60/60 held-out points equal (max abs 0.0); diag equal; capped 37 = 37; flops 1.46e12; REPRO OK (bso_OH1_v4_T3c/ce_s5_a4.json vs bso_OH1_v2_ce/ce_s5_a1.json; node/oh1v4_T3c.log) | held | exact reproduction; ran after the design runs (contract L203–211 order broken: for the active master), same bench md5 set in all 8 provenance files, so the CE reading is unchanged

# theory_admin:tm (fork): INVESTIGATE lines in the OH1v4 CE summaries, 2026-11-30 14:20 (process miss; SWARM_SETUP §0c "Run summaries are read in full")
RULES_AT: 1919c28 HEAD: 2e68e43 FRAME_DIFF: read
- Rule: OH1_v4.md L107–108 "A g_t of 0.4 or more, the current-reading level, is investigated before the runs." The printed CE ranges (r3 arm 9 0.033–0.270 for k>110; F5 0.046–0.224, k≥105) are the right loss but a later phase than k≤100; no written prediction (t6 or contract) covered early CE g; t6's bands were late g 0.06 (0.02–0.15).
INVESTIGATED: $SCRATCH/hn_logs/bso_OH1_v4_T6/summary_v4.txt | L32: arm 1 (ppool) s5, k≤100, g_t median 0.3271 (5–95% 0.2314–0.3894), ≥ 0.4 on 5/99 steps; clip floor ½√v_pool 0.050, so resolved. The rule fired on 5 early steps and was not investigated before the CE runs. Investigated now: the median and 95th percentile are below 0.4; an early gain above the late band is what DESIGN M4 gives (the gain is largest early and decays); the late gain then held at all three seeds (0.096/0.120/0.095, in 0.02–0.15). Bears on no verdict (oh1v4_T6_a1 held on its T6 criteria; the check does not change them). R-H7 should have stopped: formally yes (5 steps ≥ 0.4 trigger the contract's investigation), substantively no (the investigation is benign).
INVESTIGATED: $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt | L32/122/212: arm 1 k≤100 g_t median 0.3271 (s5, 5 steps ≥ 0.4), 0.502 (s6, 51 steps), 0.4064 (s7, 50 steps); clip floors 0.050/0.072/0.054 (resolved); 100<k≤300 medians 0.138/0.186/0.150, k>300 0.096/0.120/0.095. Post-run. Early CE gain at the 0.4–0.5 level on 2 of 3 seeds, decaying to the late band by k≈150 (M4's direction). Does not contradict the CE SCORED lines (late g held at all seeds; the paired tie (b) stands) and changes no verdict or diagnosis. It shows the early phase is outside every written prediction on both losses; on CE it was transient and resolved, on MSE it was not (see OH1v4MSE_theory.md). R-H7 should have stopped: n/a post-run.

# theory_admin:tm5 (fork): scoring of the OH1 v4 CE corrected-estimator bias check, 2026-11-30 17:51 (COORD term 2 brief)
RULES_AT: cb34432 HEAD: 098e9a0 FRAME_DIFF: read (CHARTER +1 line: rankings of published optimizers are not results; no bearing)
- Prediction source: active/inbox/2026-11-30_OH1-v4-rev3.1.md L178 "the corrected estimator's bias against a long-window reference within the run is below 1e-3, under its plug-in sd [first order; 1/(T N_eff)² is ≤ 1e-5 at these values]". Readout: bench/oh1v4_summary.py (md5 e3b7abef…) L174 lw = 1 − Σsig2/Σnu2 over the phase's steps; L185 bias_lw = nanmean_t(gw_t) − lw; L212–214 median over tensors. gw_t = oh1.py (md5 7a18b61a…) ppool_gain: 1 − X̄/(Ȳ(1+b)) over the T*-window before step t (the corrected, unclipped predictable estimate). Decomposition (theory5/T6bias_check/decomp.py a36159ff…, output decomp_out.txt 32de80e9…; medians over tensors, components need not add): lag = mean logged lagbias −(T+1)/2·ġ; agg = unweighted step-mean of gw − Σν²-weighted mean.
- CE logged (bso_OH1_v4_ce/summary_v4.txt, arm 1 ppool): s5 L34/63/92 0.01521 / 0.005836 / 0.002372; s6 L124/153/182 0.0331 / 0.002469 / 0.005044; s7 L214/243/272 0.03311 / 0.007836 / 0.002294 (phases k≤100 / 100<k≤300 / k>300); T6 100-step run (bso_OH1_v4_T6) L34 0.01521.
- R-H2b: (1) stand-in/first-order: the prediction counted only Theorem 3(ii)'s O(T⁻²) remainder after b; MEMORY_GAIN Th 3(iv)/§7 item 1 state a first-order lag −(T+1)/2·ġ that the readout contains and the prediction omitted (CE early lag +0.017–0.021 with T* 13–20, the size of the miss); T* is 5–60, so b itself is 1e-4–2.4e-2 (MSE early b 0.022–0.024), i.e. the first-order terms are not small. (2) object not the theory's: Th 3(i)'s target is the S-weighted window mean of χ; bias_lw compares an unweighted step mean of gw with one phase-wide pooled ratio of the same steps, so it adds an aggregation term (MSE: −0.024 to −0.064, the whole MSE miss) and has no 'plug-in sd' (the reference uses the same readings; overlapping windows). (3) bug: none found — oh1v4_summary.py computes what its comment says and gw is oh1.py's corrected estimate; the fault is the readout's definition vs the prediction's object. So not a gap in the theory; the estimator g_t used by the runs is unaffected. Residual after lag+agg: −0.04 to +0.024 (CE s6/s7 early +0.018/+0.024), comparable to the step-mean's sd with ~100/T* effective windows; not attributed.
SCORED: oh1v4_T6_bias | contract L178: corrected-estimator bias vs the phase's long-window reference < 1e-3 [first order] | bias_lw median 0.0152 (s5) / 0.0331 (s6, s7) at k≤100; 0.0025–0.0078 at 100<k≤300; 0.0023–0.0050 at k>300 (all 9 phase-seed readings > 1e-3) | missed | readout ≠ predicted object: it contains Th 3(iv)'s first-order lag (+0.017–0.021 early) and a step-weighting term the prediction omitted; no bug; not a theory gap (R-H2b above)
R-H7: the runs' gain g_t is computed as derived (oh1.py ppool_gain) and is not the readout; no queued OH1 v4 / D4 run stops on this. Any reading that cites bias_lw, or "the corrected gain is unbiased early", is held until the why-task below reports; OHCE rev 1.1 already labels its early readings conditional on this miss (its L21, L59).
MISS-ROUTED: oh1v4_T6_bias | why-task requested: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (readout correction on saved logs, CPU)

## Miss triage (owner PS12 rule) — theory_admin:tm5 (fork), 2026-11-30
Per-step causes first (target, estimator, readout, code). Four missed labels here had no routing line.
- Group A (plug-in horizon/effective-count guesses): oh1v4_ce_a1_s5_T (L221) and oh1v4_ce_a1_s5_Neff (L222). T* and N̂_eff are measured inputs of MEMORY_GAIN Th 3 / Prop 6, not theory predictions; the t6 bands were fact-based guesses from F5 and arm 9 (readout of a guess, not an estimator or code fault). The values are now recorded (late T median 56; N̂_eff late median 203, also cited in the MEMORY_GAIN Prop 6 scope note). No current decision reads the predicted values: BESTGAIN rev 1.5 measures the T*-window moments directly in M1.
- Group B (CE paired arm 1 − arm 2 per seed): oh1v4_ce_paired_s5 (L226), oh1v4_ce_paired_s6 (L230). Single-seed reads; the 3-seed reading at L233 is branch (b), a fact-based tie (§8 L191). Why the derived CE gain ties the fixed gain was asked by OHCE and is routed at OHCE_theory.md L210–211 to BESTGAIN (target: loss-optimal gain at the design's scale and cap; CE estimator bias negative per T6BIAS, not the cause).
MISS-ROUTED: oh1v4_ce_a1_s5_T | no task: measured plug-in input (MEMORY_GAIN Th 3), the t6 band was a fact-based guess; value recorded at L221; no decision reads it (BESTGAIN M1 measures the windowed moments) — Group A above
MISS-ROUTED: oh1v4_ce_a1_s5_Neff | no task: measured plug-in input (MEMORY_GAIN Prop 6), the t6 band was a fact-based guess; value recorded at L222 and in the Prop 6 scope note; no decision reads it — Group A above
MISS-ROUTED: oh1v4_ce_paired_s5 | no task here: single-seed read superseded by the 3-seed branch (b) reading at L233; the why (CE gain tie) is routed at OHCE_theory.md L210–211 → BESTGAIN rev 1.5 — Group B above
MISS-ROUTED: oh1v4_ce_paired_s6 | no task here: as oh1v4_ce_paired_s5 (3-seed reading at L233; why routed at OHCE_theory.md L210–211 → BESTGAIN rev 1.5) — Group B above
