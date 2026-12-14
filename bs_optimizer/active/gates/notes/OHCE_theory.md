# OHCE — theory admin note (theory_admin:tm5, fork of the calibrated theory master), 2026-11-30
Contract: active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md, md5 c3f52a2304838ec41cfc607fd91f4e30 (verified); theory extract 3834b43b. Round 1, full theory row.
RULES_AT: cb34432 HEAD: d4c0bfb FRAME_DIFF: none

RULINGS:
- L191 "Anything about more than one step or about the final loss." — the why question is an end-loss tie over 600 steps; the contract labels it a multi-step fact, "never a theory result" (L6). OBEYED in labelling; but see S1 (E12 cited for a multi-step reading).
- L189 "The per-mode form of the expected residual for cross-entropy." — the gain is called "MEMORY_GAIN Thm 5 estimator, a per-tensor stand-in for DESIGN M3's gain" (L3), not χ_k. OBEYED.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — no Gaussian or per-mode weight enters; ppool is a per-tensor gain (Th 5, I-weighted). OBEYED.
- L21 "no partial sum is a result" / L22 "the kernel is the one at the end of the step" — the account cites PERFLOP L30's order-1 reading rule (R dropped, kernel at θ); see S2 for how it is used.

DECISION: for the memory design (DERIV S2/S4; D4, D6 build on ppool), whether the early-phase gain (k ≤ 300) is worth its 4.5 F/step on CE or a fixed gain does as well; second, a report only on the shared 106 F/step per-step root test after k > 100.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md | the sign of the paired k = 100 and k = 300 held-out differences, per E12
QUOTE: bs_optimizer/theory/ESTIMATORS.md | End-loss SEs over seeds (e.g. F1c paired, 2 dof) are outside E12 (L191).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md | the early-phase gain difference reaches the decrease only on the unbound 73–86% of early steps

## Log numbers re-read ($SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt, read-only)
- F/step: arm 1 253.4, arm 2 248.9 (L4, L274); parts arm 1 rot 2.2 perseq 3.0, arm 2 rot 0.7 perseq 0.0 (L5, L275): gain's own cost 1.5 + 3.0 = 4.5 F/step. series_x 106.2, pool 87.5, late 46.4 in both. CONFIRMED. Code: bench/oh1.py (md5 7a18b61a…) L983–990 (fresh root test, fparts["series_x"]), L1141–1154 (pool_check, late_readout every pchk) — CONFIRMED as cited.
- arm 1 g_ew medians: k≤100 0.3271/0.502/0.4064 (L32/122/212); 100<k≤300 0.1376/0.1864/0.1496 (L61/151/241); k>300 0.09552/0.1196/0.09486 (L90/180/270). CONFIRMED.
- bind32 k≤100: arm 1 0.273/0.192/0.141 (L6/96/186) — CONFIRMED; **arm 2 0.394/0.263/0.323 (L276/291/306)** — not cited by the contract; arm 2 also binds at 100<k≤300 (0.020/0.005/0.005) and k>300 at s5 (0.010).
- Per-tensor late g, s5 arm 1: head 0.0903, hb 0.1572 (L88–89); s6 hb 0.1497; s7 hb 0.1554 — tensors differ from 0.1 by up to ~0.06 while the energy-weighted median is within 0.02.
- THEORY CHECKS, arm 1, "corrected-estimator bias against the phase's long-window reference (prediction < 1e-3)": k≤100 0.01521/0.0331/0.03311 (L34/124/214), 100<k≤300 0.005836/0.002469/0.007836, k>300 0.002372/0.005044/0.002294 — 2–33× the prediction at every phase and seed. No SCORED line in OH1v4_theory.md scores these checks; no MISS-ROUTED line; INVESTIGATED L253 covers only the g_t ≥ 0.4 trigger.
- json fields the script will read: ce_s{5,6,7}_a{1,2}.json → res[0].hl = [k, flops, loss] every 10 steps; res[0].info.steps_log[k] has g_ew, bind32, capped, cls, eta, rho32. Present (checked s5 a1).

## R-H0p — FAIL (S1, S2)
Each reading in BEST_STEP terms:
- Items 1 (flop split) and 4 (compute held-out losses): computations from logs; allowed.
- Item 2, "the derived gain equals the fixed gain where most steps are taken ... a tie is expected for that half": per step at a fixed state, MEMORY_GAIN Lemma 0(ii)/Th 5 give equal information excess for equal predictable gains, but the states of the two arms differ from k = 1 on, and "a tie is expected" for an end loss is a multi-step statement (L191) — allowed only as a facts-based account, labelled (W1). Also the equality is read on the energy-weighted median, not on the per-tensor gains Th 5's excess sums over (S3).
- Item 3 (S2, STRUCTURAL): "Where the gains differ, the cap binds often ... PERFLOP L30: where the cap binds, Prop 1.3's split is a property of the model ... so the early-phase gain difference reaches the decrease only on the unbound 73–86% of early steps." Misreads the theory. PERFLOP L30 (from E10 "For contracts") is a reading rule: the order-1 quantities (Δ₁, I, O, X, b*) are not read as decreases at cap-bound steps. It does not say the gain has no effect there: at a bound step the realised step is u's minimiser on [0, ρ̂(u)) (E10 item 2), and u = −P̃m depends on the gain through m, so the gain changes the decrease on bound steps too. And binding itself depends on the arm: arm 2 (const) binds at 0.394/0.263/0.323 of early steps against arm 1's 0.273/0.192/0.141, so "where the gains differ, the cap binds" is gain-dependent, a candidate part of the answer the account omits. The held-out loss is the real loss and is read at every step regardless of binding.
- Precision, L20 (S1, STRUCTURAL): "the sign of the paired k = 100 and k = 300 held-out differences, per E12 (theory/ESTIMATORS.md E12 (a), paired contrast over the three seeds with seed as the unit, 3 units, 2 dof, factor per E12 (e))". E12's Setting is "One step at a fixed state θ (BEST_STEP §8 L191: nothing here is about more than one step or the final loss)" and its Scope: "End-loss SEs over seeds (e.g. F1c paired, 2 dof) are outside E12 (L191)." Held-out losses at k = 100/300 after 100/300 training steps, with seed as the unit, are multi-step readings over seeds: E12 does not apply (WORKER_GUIDE §1 step 3: a statement whose hypotheses fail cannot support a reading). The paired seed contrast can be used as a facts-based reading with its own stated error (3 seeds, 2 dof; the end-of-run paired sd was 0.028, SE 0.016, OH1v4 L233), never as an E12 instance.

## R-H0 — PASS (Decision L18–22 with next decision, precision and "Effort: small, agent effort and CPU seconds; no GPU" — effort line present with reason; Needed? L24–28; Lookups L36–37).
## R-H0a — PARTLY_ANSWERED
- Answered by theory (one step, fixed state): MEMORY_GAIN Lemma 0(ii) and Th 5 — for a predictable per-tensor gain the information excess is S(ĝ − g*)² summed over tensors; equal gains give equal excess at the same state. DESIGN M4: with q_t > 0 the gain levels off (second case) — consistent with the plateau near 0.1 (OH1v4 L219 "levels off at about 0.1 instead of decaying like 1/t"); that the plateau equals const's 0.1 is not decided by the theory (a coincidence of this bench's q and ς²).
- Not decided (L191): whether an early gain difference changes the end loss; the end-loss tie itself.
- The flop split is a computation (counts, PERFLOP S1-style); already done in item 1.
Theory admin prediction (facts-based where marked; written before the script runs):
- Flop table: reproduces item 1 exactly (deterministic counts): 99%.
- Late per-tensor gains (k > 300): energy-weighted mean |ĝ_i − 0.1| over tensors 0.02–0.05 at each seed (60%); the hb-type tensors stay 0.15–0.16 (from L88–89) — so "equal where most steps are taken" holds on the median, not per tensor [facts-based].
- Paired arm1 − arm2 held-out at k = 100 negative (ppool lower) at ≥ 2 of 3 seeds: 60%; |mean| > 2 seed-SE at k = 100: 25%; at k = 300: 15% [facts-based; per step the theory favours the larger, less biased early gain where g* ≫ 0.1, but arm 1's corrected bias early is 0.015–0.033 and binding differs].
- Outcomes: (i) 40%, (ii) 30%, (iii) 15%, (iv) 15% [facts-based].

## Row
- R-H00 PASS on form (next decision, precision, effort small with reason); the precision cites E12 outside scope → see S1 (R-H2a).
- R-H1 FAIL (S3, STRUCTURAL): outcome (i) "the gains coincide where it matters" is decided on the energy-weighted median g_ew (item 2), while Th 5's excess is a sum over tensors of S_i(ĝ_i − g*_i)², and const applies 0.1 to every tensor. Late per-tensor gains differ from 0.1 by up to ~0.06 (hb 0.157/0.150/0.155 vs head 0.090) while the median is within 0.02. Fix: report per-tensor late ĝ_i and an S-weighted (or energy-weighted) mean |ĝ_i − 0.1| next to the median, and decide (i) on that.
- R-H1b PASS as planned: fields located (res[0].hl, info.steps_log g_ew/bind32/capped/cls) and the flop code paths oh1.py L983–990, L1141–1154 match; the read-only script's md5 is to be recorded (L40). The trace of the script itself is due when it exists.
- R-H2 PASS (no R claim; cap classification read from the logs as cap-set, CHARTER L175).
- R-H2a FAIL (S1): the stated error rule is E12 outside its scope; with 3 seeds (2 dof) and the end-of-run paired sd 0.028, the sign of a mean is resolvable only for |mean| ≳ 2·0.016 ≈ 0.03 — state this error against the decision's need (a sign) and label the reading facts-based.
- R-H2b N/A for this contract's own runs (none); for the OH1v4 CE misses: oh1v4_ce_a1_s5_T and _Neff and paired_s5/s6 were diagnosed and routed (OH1v4_active L219–222); this why-task re-opens the paired_s5/s6 "no task" routing at the owner's request — consistent.
- R-H3 PASS (order-1 PERFLOP reading rule named; but see S2 on its use).
- R-H6 PASS (no constants beyond const's logged 0.1).
- R-H7 FAIL (S4, STRUCTURAL; checklist item 1): the decision reads the early-phase ppool gain, and that gain's own theory check missed without scoring: "corrected-estimator bias against the phase's long-window reference median" 0.0152/0.0331/0.0331 at k≤100 (prediction < 1e-3; summary_v4.txt L34/124/214), also above prediction at both later phases; no SCORED line, no MISS-ROUTED, no INVESTIGATED covers it. A "why" for the early gain's value cannot be read until that miss is scored and diagnosed (R-H2b: estimator, wrong object, bug) or the contract takes it on as part of its why and says so. Fix: add it to the task's work (item 4) with its own diagnosis, or cite the routing once filed.
- R-H8 PASS once the theory prediction above is adopted (proposer's numbers L34 are facts-based; costs zero GPU).
- R-H11 PASS (3 seeds, one bench, "preliminary", L3, L8).
- R-H14 PASS (new item; the "no task" routing changed by the owner's request — new owner decision).

FINDINGS:
- S1 STRUCTURAL (R-H0p, R-H2a): E12 cited for a multi-step paired seed contrast; E12's scope excludes it. Restate as a facts-based reading with its own 2-dof error.
- S2 STRUCTURAL (R-H0p): PERFLOP L30 misread as "the gain does not reach the decrease on bound steps"; it is a rule about reading order-1 quantities. The gain changes u and so the bound step; arm 2 binds more often early (0.394/0.263/0.323 vs 0.273/0.192/0.141) — report binding per arm and treat it as part of the answer.
- S3 STRUCTURAL (R-H1): "gains coincide" read on the median; decide (i) on per-tensor late ĝ_i vs 0.1 (S- or energy-weighted mean deviation).
- S4 STRUCTURAL (R-H7): the early gain's corrected-estimator bias check missed by 15–33× (k≤100) and is unscored/unrouted; include and diagnose it, or wait for its routing.
- W1 WORDING: item 2's "a tie is expected for that half" → "a facts-based expectation (L191)".
- W2 WORDING: item 4 should also read hl at k = 600 (stop condition lists it; method lists 600 — consistent) and say whether hl uses one held-out set shared by both arms within a seed (pairing).
- For the theory role (not this contract): the CE and MSE THEORY CHECKS "corrected-estimator bias" lines owe SCORED lines (R-H2b0) — flagged to am3.

## Addendum: km3's knowledge-row flag, via am3/coordinator (E12 scope) — answered within S1
- Outside E12's scope: yes. E12's Setting: "One step at a fixed state θ (BEST_STEP §8 L191: nothing here is about more than one step or the final loss)"; Scope: "End-loss SEs over seeds (e.g. F1c paired, 2 dof) are outside E12 (L191)." Held-out losses at k = 100/300/600 are multi-step readings over seeds.
- The arithmetic itself (paired per-seed difference, SE = sd/√3, 2 dof) is valid statistics on seed-level units, but it is not a theory statement. What to cite instead: "3-seed paired convention, seeds as units, dof = 2, factor 1.78 at 90% under a normal-units reading (the same convention as E12 (e)/C4, used here as a facts-based convention, not as E12), labelled preliminary and facts-based (R-H11, BEST_STEP §8 L191)".
- Reachability at 3 seeds: the end-of-run paired sd was 0.028 (SE 0.016; OH1v4_theory L233), so only |mean| ≳ 0.03 (2 SE; ≈0.029 at factor 1.78) resolves at k = 600; at k = 100 the scale of the early differences is not yet known (that is item 4's computation). So the decision's precision (a sign) is reachable only if early differences are ≳ 0.03; the contract must say that "unresolved at 3 seeds" (its outcome iii/iv) is the expected reading otherwise, and that more seeds would be a new contract (L31 already says so).
- Classification: STRUCTURAL (it is S1). The decision rule reads a theory label (E12) it does not have; replacing the citation changes the basis and the stated error of the decision rule, not just its wording.

R-H0a: PARTLY_ANSWERED
SIGN gate=OHCE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0a
ROW: FAIL
SIGN gate=OHCE role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0p,R-H1,R-H2a,R-H7

## Round 2 — rev 1.1 delta (theory_admin:tm5 fork), 2026-11-30
Contract: active/inbox/2026-11-30_1750_active-admin_OHCE-ce-gain-tie-why-rev1.1.md, md5 d9c480347cb9f02b07c7e6344ffac5ab (verified); extract 0aff6b12.
RULES_AT: cb34432 HEAD: 098e9a0 FRAME_DIFF: read (CHARTER +1 line: "Rankings of published optimizers are not results"; OHCE compares two gains of our own design, not published optimizers — not touched)

RULINGS:
- L191 "Anything about more than one step or about the final loss." — OBEYED: "The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result" (L6); E12 not cited for seed contrasts (L26).
- L189 (per-mode CE form not proved) — OBEYED: gain is "a per-tensor stand-in for DESIGN M3's gain" (L3).
- L23 (no Gaussian, no per-mode trust) — OBEYED.
- L21/L22 — PERFLOP L30 now read as a reading rule for order-1 quantities (L20). OBEYED.

## R-H0p — PASS on the whole revision
Restated: items 1–3 are log readings (facts); item 4 and outcomes (i)–(iv) are facts-based readings of multi-step paired seed contrasts under a stated convention; none is called theory; R-H0a correctly limits the theory to one step at a fixed state (L34). No theory object is a design option; no estimator is called the theory's quantity; no reference optimizer is a bar.

## Earlier findings against the 1 → 1.1 diff
- S1 RESOLVED. L26: "paired held-out differences at k = 100/300/600 under a 3-seed paired convention: seeds as units, 2 dof, factor ×1.78 at 90% (labelled a convention; facts-based, preliminary). E12 does not cover multi-step seed contrasts (§8 L191) ... 'unresolved at 3 seeds' is the likely outcome; that is stated in advance".
- S2 RESOLVED. L20: "The gain changes u and hence the capped step itself. PERFLOP L30 (A7) governs only how order-1 quantities are read at bound steps"; arm 2's 0.394/0.263/0.323 included.
- S3 RESOLVED as asked (L19, L28: "weighted late |ĝ_i − 0.1| ≤ 0.02 at all seeds") — but see new S5 on the error of that criterion.
- S4 RESOLVED for this contract: L21 states the miss as open (R-H7) and labels early-phase readings "conditional on it until it is routed". Checklist item 1: the branches read (a) measured paired held-out losses, which the gain-estimator bias does not enter, and (b) late ĝ_i, where the logged bias is 0.0023–0.0050 (k>300), a quarter or less of the 0.02 threshold. A labelled condition is a sufficient hold. The routing (oh1v4_T6_bias, scoring fork in progress; no SCORED/MISS-ROUTED line at 098e9a0) is to be cited when written (W3).
- W1 (rev 1) applied (L28 "tie expected (reading)"). W2 (rev 1: pairing — say hl uses one held-out set shared by both arms within a seed) NOT applied; carried (W4).
- Prediction copied correctly (L46 = round 1 text verbatim in substance).

## New finding
- **S5 STRUCTURAL (R-H2a; checklist item 2).** Outcome (i) is decided on the S-weighted mean of |ĝ_i − 0.1| against 0.02 (L28). An absolute deviation of a noisy estimate is biased upward by up to its sd (E|ĝ_i − 0.1| ≤ |g_i − 0.1| + sd_i, and ≥ the noise mean deviation when g_i = 0.1); its first-order error form breaks down exactly at the decision point (|x| at x = 0). The logged per-step estimator sd is "sd sqrt(v_pool/T) median 0.01318" (summary_v4.txt L91, k>300, s5), 0.66 of the threshold, larger for small-N_eff tensors (hb, c-type biases); phase medians of an EMA estimate over ~30 logged steps are strongly autocorrelated, so the median does not average it away. So (i) is read where its error is comparable to the threshold, with no error stated. Fix (any one): (a) decide on the noise-corrected weighted RMS, sqrt(max(0, Σ_i S_i[(ĝ_i − 0.1)² − sd_i²]/Σ_i S_i)) ≤ 0.02, using the logged per-tensor sd_i; or (b) count a tensor as differing only if |ĝ_i − 0.1| > 0.02 + 2 sd_i; and print the weighted sd beside the statistic. Either is a few lines in the read-only script.

## Row
- R-H00 PASS (next decision L25; precision and reading rule L26; "Effort: small, agent work and CPU seconds; no GPU" with stop condition L27).
- R-H0 PASS (Decision, Needed? L33–37, Lookups L49–53).
- R-H1 PASS (stand-ins named: ppool per-tensor stand-in L3; cap-set label L20).
- R-H1b PASS as planned (json fields located in round 1: res[0].hl, info.steps_log g_ew/bind32/capped/cls; flop code paths oh1.py L983–990, L1141–1154); trace of the script when it exists. The script must also read the per-tensor sd_i for S5.
- R-H2 PASS. R-H2a FAIL (S5).
- R-H2b PASS (why-task re-opens the OH1v4 CE "no task" routing at the owner's request; the bias miss is being routed by the scoring brief).
- R-H3 PASS. R-H6 PASS with WORDING W5: the 0.02 threshold is a disclosed but underived constant on which outcome (i) depends; acceptable here only because no design is adopted ("not a closure", L25) — label (i) "conditional on the 0.02 convention".
- R-H7 PASS (S4 above). R-H8 PASS; revised theory prediction (facts-based) for the new criterion: with S5's noise correction, outcome (i) 25%, (ii) 30%, (iii) 25%, (iv) 20% (round 1's 40% for (i) was written before the 0.02 threshold existed and is inconsistent with my own 60% for 0.02–0.05 per seed; uncorrected |·| would push (i) lower still); other items unchanged.
- R-H11 PASS (3 seeds, one bench, preliminary, L25–26). R-H14 PASS.

FINDINGS:
- S5 STRUCTURAL (R-H2a): outcome (i)'s weighted |ĝ_i − 0.1| ≤ 0.02 is read at the noise floor (logged estimator sd median 0.013); correct for noise (weighted RMS minus sd², or 0.02 + 2 sd_i per tensor) and print the sd.
- W3 WORDING: cite the oh1v4_T6_bias SCORED / MISS-ROUTED line once the scoring fork writes it.
- W4 WORDING (carried W2): state that both arms' hl within a seed use one shared held-out set (pairing).
- W5 WORDING: label outcome (i) conditional on the 0.02 convention.
- W6 WORDING: replace my L46 outcome probabilities with the revised ones above.

R-H0a: PARTLY_ANSWERED
SIGN gate=OHCE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=d9c480347cb9f02b07c7e6344ffac5ab items=R-H0a
ROW: FAIL
SIGN gate=OHCE role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=d9c480347cb9f02b07c7e6344ffac5ab items=R-H2a

## Round 3 — rev 1.2 delta (theory_admin:tm5 fork), 2026-11-30
Contract: active/inbox/2026-11-30_1752_active-admin_OHCE-ce-gain-tie-why-rev1.2.md, md5 acf9ab96c3e99c2a7f353195da95d70e (verified); extract 15ecb1a2.
RULES_AT: cb34432 HEAD: 81c25b9 FRAME_DIFF: read (CHARTER +1 line, rankings of published optimizers are not results — not touched: both arms are our design)

RULINGS:
- L191 "Anything about more than one step or about the final loss." — OBEYED (L6, L26: seed contrasts under a stated convention, facts-based).
- L189 (per-mode CE form not proved) — OBEYED (L3: per-tensor stand-in for DESIGN M3's gain).
- L23 (no Gaussian, no per-mode trust) — OBEYED: sd_i from plug-in moments, no distributional form.
- L21/L22 — OBEYED (L20 PERFLOP L30 as a reading rule).

DECISION: for the memory design on CE, whether the early-phase derived gain is worth its 4.5 F/step or a fixed gain does as well (L25), read by (i)–(iv) (L27–31).
QUOTE: "sd_i = sqrt(vpool_i / T*_i), the windowed estimator's sd, from the per-tensor table's vpool and T* columns"

## R-H0p — PASS on the whole revision
No change to the premise since round 2: logs are facts, (i)–(iv) are facts-based readings under stated conventions, the 0.02 threshold is a labelled convention (L28), nothing multi-step is called theory, no reference optimizer is a bar. R-H00 (checklist item 4): decision, precision and effort all present (L25–27: "small, agent work and CPU seconds; no GPU").

## S5 against the 1.1 → 1.2 diff, re-derived — and am3's question on sd_i
Code (bench/oh1.py, ppool_gain L336–386): the window actually used IS T = round(T*) clipped to the steps available (L347–355: T* = (2(1−g)²v_pool/ġ²)^{1/3}, re-set every tre steps); boxcar over t−T..t−1. vpool = variance over the trailing 2T steps of the per-step unclipped ratio ĝ_t = 1 − Σς̂²/Σν² (L365–366, L400). The logged field sd = sqrt(vpool/T) (L377) is the sd of ONE step's windowed gain g_t.
- (1−g)² factor: not missing. vpool is the empirical variance of the per-step ratio itself, which already carries MEMORY_GAIN Th 3(ii)'s (1−χ)² (Var(1 − X/Y) ≈ (1−χ)²·v per reading). First order, readings uncorrelated across steps.
- T* vs the window: T* (rounded, clipped) is the window used, not a separate horizon; the table's T* column is its phase median. Consistent.
- Lag (Th 3(iv)): −(T+1)/2·ġ is a deterministic shift (logged as lagbias), not variance; it is not in sd and need not be: (i) asks whether the gain USED differs from 0.1, and the used gain includes the lag. Late sizes from the s5 k>300 table: |ġ|(T+1)/2 ≈ 0.003–0.006 typical, 0.010 (b0.o), 0.023 (b0.c2). → WORDING W7.
- **S6 STRUCTURAL (R-H2a): sd_i is the noise of the wrong statistic.** ĝ_i in d_g is the tensor's MEDIAN over the phase (summary_v4.txt L68 "medians over the phase"; L69–89), i.e. a summary of 300 overlapping boxcar windows, not one g_t. Its noise is far below sqrt(vpool/T*). Toy (theory5/OHCE12_check/median_sd.py e25da12a, out 523d99f9; not a bench fact; iid per-step readings, boxcar T, 300-step phase): sd(phase median)/sd(g_t) = 0.24/0.33/0.42/0.56 at T = 16/30/50/100 (logged late T* 16–116, median ≈ 50). So d_g² subtracts sd_t² where sd_med² belongs: over-correction 1.2–1.6e-4 per tensor against threshold² = 4e-4 (30–40%). The bias is toward outcome (i) exactly at its threshold: a true weighted RMS of 0.023 reads ≈ 0.020 and passes. Fix: use the phase MEAN of g_t with sd_i = sqrt(vpool_i/L) (L = steps in the phase; toy: sd(phase mean) = 0.0029/0.0040/0.0052/0.0070 = s/√L to 2%, independent of T), or keep the median with a batch-means SE over non-overlapping T*-blocks; print the uncorrected and corrected d_g and the sd used.
- d_g's own sampling error at the threshold: with the fix, sd_i ≈ 0.003–0.007, so d_g's error is ~0.005, well inside 0.02 — the decision is then resolvable; with the current sd_i it is biased, not merely noisy.

## Wording carried
- W3 PARTLY: L21 still says "routing pending (theory)"; the line now exists — OH1v4_theory.md L262 MISS-ROUTED oh1v4_T6_bias → active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (bias is a readout artefact; the runs' g_t is unaffected). Cite it. WORDING.
- W4 APPLIED (L26). W5 APPLIED (L28). W6 APPLIED (L46 matches my revised prediction).
- W7 (new): state that d_g measures the used gain, lag included (lagbias column), so no lag correction is applied.
- W8 (new): name S_i (the energy weight Σν² of the window, Snu_bar, as for the g_ew median).

## Row
- R-H00 PASS. R-H1 FAIL (S6: sd_i is not the noise of the statistic it corrects). R-H1b PASS (oh1.py L336–386, L400 traced above). R-H2 N/A. R-H2a FAIL (S6). R-H2b N/A. R-H3 PASS (first-order, plug-in labelled in code header L110–117; contract should carry "first order, readings uncorrelated across steps" — WORDING within S6's fix). R-H6 PASS (0.02 disclosed convention). R-H7 PASS (open miss oh1v4_T6_bias is a readout artefact; late d_g reads g_t, unaffected). R-H8 PASS (predictions numeric). R-H11 PASS (3 seeds, preliminary). R-H14 PASS.
Prediction (unchanged): (i) 25%, (ii) 30%, (iii) 25%, (iv) 20%; with S6 as written (not fixed), (i) would read ~5 points higher from the over-correction.

R-H0a: PARTLY_ANSWERED
SIGN gate=OHCE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=acf9ab96c3e99c2a7f353195da95d70e items=R-H0a
ROW: FAIL
SIGN gate=OHCE role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=acf9ab96c3e99c2a7f353195da95d70e items=R-H1,R-H2a

## Round 4 — OHCE rev 1.3 delta (theory_admin:tm5, fork; 2026-11-30)
RULES_AT: cb34432 HEAD: ac1b636 FRAME_DIFF: read (CHARTER +1 line, rankings of published optimizers are not results — not touched: both arms are our design)
Contract: bs_optimizer/active/inbox/2026-11-30_1755_active-admin_OHCE-ce-gain-tie-why-rev1.3.md, md5 c6d7683e877819f7527081f8e64aef5b (verified).
RULINGS: L191 "Anything about more than one step or about the final loss." — obeyed (L6 "never a theory result"; L26 3-seed convention, E12 not cited). L23 "No distributional form (no Gaussian) is assumed." — obeyed (sd from measured vpool; 3-seed factor labelled a convention). L189 — obeyed (gain is the weight-basis pooled stand-in, L3). L21/L22 — not touched (no theory step claimed).
R-H0p (whole revision): PASS. Options (i)–(iv) read facts about two of our own arms; the end-loss tie is labelled multi-step fact (L6, L26); the gain is named a stand-in (L3); no cap, fraction or trust input; no reference optimizer as bar; open miss carried with routing (L21).
S6 (rev 1.2) against the diff — RESOLVED. L28: "ḡ_i is the PHASE MEAN of the used gain g_t ... sd_i = sqrt(vpool_i / L), with L the number of steps in the phase. The phase median is not used". Checked:
- What vpool is: bench/oh1.py L400 `ghat = 1.0 - Ssig / max(Snu, 1e-300)` (per-step unclipped ratio), L366 `vp = _var(W["ghat"][-L:])` over the trailing 2T steps, logged as `vpool` (L377); the code's own `sd=math.sqrt(vp / T)` is one g_t's sd. So vpool is the per-step READING variance, not the variance of g_t. For a phase mean of L boxcar-window means of uncorrelated readings, Var = vpool·Σw² ≈ vpool/L·(1 − O(T/L)) (trapezoidal weights; ≈0.96 at T=40, L=300). So sqrt(vpool_i/L) is the right first-order noise of ḡ_i, and the overlapping windows do not reduce the effective count below L.
- Where that first-order form breaks down (checklist 2): (a) readings correlated across steps (the innovation ν carries the memory m; uncorrelated only for a well-specified filter); (b) small-N_eff tensors (biases, LayerNorm, hb), where per-step Σν² has a large relative spread and var(ghat) exceeds the delta-method var of a ratio of window sums, so sd_i is overstated → d_g over-corrected toward (i); (c) drift of the reading's mean inside the 2T trailing window (late ġ ≈ 2e-4/step: contributes ~2e-5 to vpool ≈ 1e-2, negligible).
- Empirical check on the saved logs (arm 1, k > 300, 3 seeds; $SCRATCH/hn_logs/held/masters/theory5/OHCE13_check/bm_check.py md5 9b5ec224bfa7e66070abf7d216bf641d, output md5 03ca35ae30348ba187458aad10aef644): batch-means SE of the phase mean of the logged g_t (blocks 2T̄) against the claimed sqrt(vpool̄_i/L), on the 13 tensor-seeds with ≥ 3 blocks: ratio median 0.85, q10 0.48, q90 2.09 (each with 2–7 dof, so consistent with 1; no systematic over- or under-statement shown). Claimed sd_i²/thr² = 0.015–0.31 per tensor (thr = 0.02); so a factor-2 error in sd_i moves the S-weighted d_g² by at most ~0.3 thr² for the noisiest tensors and by much less in aggregate — about 0.001–0.002 in d_g near 0.02, inside the stated d_g error ≈ 0.005 (L28). The decision is not read where the first-order form fails by more than its precision.
- Answer to the delta: sd_i = sqrt(vpool_i/L) is correct at first order (uncorrelated readings, L ≫ T, large N_eff) and matches a batch-means check on the logs within its noise.
W3 — applied (L21 cites OH1v4_theory.md L262 MISS-ROUTED → T6BIAS rev 1, 398b61a; L262 verified). W7 — applied (L28 "lag included; d_g measures the used gain, not Thm 5's target"). W8 — applied (L28 "S_i = Snu_bar_i").
Earlier findings S1–S5: unchanged in the diff (L19, L20, L21, L26, L28 carry them). Prediction copied correctly (L46).
Row:
- R-H0 PASS (Decision L24–31 with effort "small, agent work and CPU seconds" L27; Needed? L33–37; Lookups L49–53). R-H00 PASS (decision L25; precision L26; effort L27).
- R-H1 PASS (ḡ_i, S_i, sd_i, d_g each defined against the code fields; vpool traced above). R-H1b PASS (oh1.py L366, L377, L400 traced; script not yet written — its md5 is recorded per L43).
- R-H2 N/A (no R quantity read beyond the logged bind32 counts, labelled cap-set). R-H2a PASS (above). R-H2b N/A (no run). R-H3 PASS (first-order sd stated via L28's d_g error; see W9). R-H6 PASS (0.02 labelled a convention, L28; ×1.78 labelled, L26). R-H7 PASS (open T6 bias miss carried and routed, early readings conditional, L21). R-H8 PASS (predictions numeric, L46–47; cost CPU seconds). R-H11 PASS (3 seeds, preliminary, L25–26). R-H14 PASS (new item, L53).
WORDING (non-blocking):
- W9: say at L28 that sd_i = sqrt(vpool_i/L) is first order (uncorrelated per-step readings, L ≫ T, large N_eff), and print beside it a batch-means SE of the phase mean (blocks of 2T̄) from the stored g_t series as a check; flag a tensor where they differ by > 2×.
- W10: state which vpool_i enters — the phase mean of the logged per-step vpool (my check uses that).
- W11: L21 "until it is routed" — it is routed; read "until T6BIAS settles it".
DECISION: for the memory design on CE, whether the early-phase derived gain is worth its 4.5 F/step or a fixed gain does as well (L25), read by (i)–(iv) (L28–31).
QUOTE: "sd_i = sqrt(vpool_i / L), with L the number of steps in the phase"
R-H0a: PARTLY_ANSWERED
SIGN gate=OHCE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=c6d7683e877819f7527081f8e64aef5b items=R-H0a
ROW: PASS
SIGN gate=OHCE role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=c6d7683e877819f7527081f8e64aef5b items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Scoring of the OHCE readout (theory_admin:tm5 fork, 2026-11-30, COORD term 2 scoring brief)
RULES_AT: 6c6bc7d HEAD: 6352b5d FRAME_DIFF: none
Inputs checked: $SCRATCH/hn_logs/held/OHCE/ — ohce_readout.py md5 cf297bc9aa2e910772c92687f72eac6a (= PROVENANCE.txt; read-only CPU script described in OHCE_active.md WORKER NOTE L64; no separate code-audit note exists for it, so "no bug" below rests on the reproductions listed, not on a code signature), ohce_results.json ac60e533…, ohce_readout.log c3749dac…; inputs ce_s{5,6,7}_a{1,2}.json and summary_v4.txt (8db039df…, = contract R-H0b). Contract OHCE rev 1.3 md5 c6d7683e877819f7527081f8e64aef5b, predictions L46. Numbers re-read from the log: k=100 diffs +0.0181/+0.0517/+0.0357, mean +0.0352, SE 0.0097 (recomputed: sd 0.0168/√3), t +3.63 > 2.92; k=300 mean +0.0122 SE 0.0130 t +0.94; k=600 +0.0038 SE 0.0166 t +0.23; late d_g 0.0207/0.0308/0.0221; hb late ḡ 0.1580/0.1511/0.1542; F/step 253.4 / 248.9 (= summary_v4 L4/L274); bind32 k≤100 arm1/arm2 0.270/0.390, 0.190/0.260, 0.140/0.320. Measured objects are the predicted ones (paired held-out/floor at fixed k, same held-out set per seed per arm, 3-seed convention 2 dof ×1.78; d_g as rev 1.3 defines it, sd_i first order printed beside). All readings facts-based, CE, one bench, 3 seeds, preliminary (BEST_STEP §8 L191).
SCORED: ohce_readout_flops | flop table reproduces summary_v4 exactly (99%) | 253.4 / 248.9 F/step, parts identical to L4/L5/L274/L275 | held | exact reproduction
SCORED: ohce_readout_dg_late | late d_g 0.02–0.05 at each seed (60%) | 0.0207 / 0.0308 / 0.0221 | held | all three in band (s5, s7 within d_g's ≈0.005 error of the 0.02 edge)
SCORED: ohce_readout_hb_late | hb-type late ḡ 0.15–0.16 | 0.1580 / 0.1511 / 0.1542 | held | in band
SCORED: ohce_readout_k100_sign | k=100 arm1−arm2 negative at ≥2 of 3 seeds (60%) | positive at 3/3 (+0.0181, +0.0517, +0.0357) | missed | fixed gain better early at every seed
SCORED: ohce_readout_k100_resolved | |mean| > 2 seed-SE at k=100: 25% (i.e. unresolved favoured 75%) | t +3.63, resolved (> 2.92) | missed | resolved, toward the fixed gain
SCORED: ohce_readout_k300_resolved | |mean| > 2 seed-SE at k=300: 15% | t +0.94, unresolved | held | unresolved
SCORED: ohce_readout_outcome | (i) 25%, (ii) 30%, (iii) 25%, (iv) 20% | (ii) "an early advantage closes by k = 600" (the fixed arm's) | held | the modal outcome, weakly (30%); (i) fails since late d_g > 0.02 at all seeds
R-H2b (k100_sign, k100_resolved; one fact: the fixed gain 0.1 gives a lower held-out loss at k=100 than ppool, whose early energy-weighted median is 0.327/0.451/0.389 and early d_g 0.22–0.34). Per-step causes first (owner rule 6c6bc7d; FORK_CHECKLIST item 5); no path account is made:
- (1) Target — LEAD, not ruled out. ppool estimates MEMORY_GAIN Theorem 5's target tr P/tr S, the minimiser of the gradient-estimation error with equal weight per direction. The step's order-1 loss is minimised by 5W §10.3(b)–(c)'s g*_{G̃,c} = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) for SOAP's preconditioner and the scale c actually used. They differ when Cov_S(w, χ) < 0 under w ~ 1/λ (5W §4(a)) and when c ≠ 1. If early g*_{G̃,c} lies near 0.1 while tr P/tr S reads 0.33–0.45, a fixed 0.1 is closer to the loss-optimal gain per step and the k=100 sign follows per step. Not measured here (needs per-direction P, S, λ̂, c at saved CE states). Routed to the gaincheck.
- (2) Estimator — contributes, cannot be the lead. The open early corrected-estimator bias (0.015–0.033 at k≤100, oh1v4_T6_bias) is an upward bias of ppool against its own target; it is ≤ 0.033, while early ppool sits 0.23–0.35 above 0.1. So it cannot carry ppool from ≈0.1 to 0.33–0.45; it can shift the gap by at most that amount. The many small-N_eff tensors flagged >2× early (log L14, L17, L20) make per-tensor early ḡ_i noisy, but the pooled median gap is far outside that noise. Routed to T6BIAS for its part.
- (3) Readout — ruled out as a cause. The object is the predicted one (paired, same held-out set, fixed k). Reading caveat, not a cause: the fixed arm is cap-set on more early steps (0.39/0.26/0.32 vs 0.27/0.19/0.14). On those steps the decrease does not count as an order-1 decrease (PERFLOP L30), so part of the k=100 gap comes from steps whose size the edge of R set, not the gain. The gain still changes u and so the capped step (my rev 1 S2).
- (4) Code — no bug found, not exhaustive. The flops reproduce exactly. End diffs equal summary_v4 L340 (−0.0229/+0.0333/+0.0026). The arms differ only in the gain parts (rot, perseq). There are no non-finite values. The script has no code-audit signature (above).
- Prediction basis: the k=100 sign prediction was facts-based (an early cap-limit reading for the fixed arm), not a theory prediction, so the miss is not a theory miss. Only the target question (1) bears on theory/MEMORY_GAIN; it is the lead to settle.
MISS-ROUTED: ohce_readout_k100_sign | gaincheck (COORD term 2 brief to tm5, $SCRATCH/hn_logs/held/masters/theory5/gaincheck/, then theory/inbox): per-step target — Thm 5's tr P/tr S vs 5W's g*_{G̃,c} at CE (and MSE) states; it asks exactly whether the loss-optimal gain is near 0.1 where ppool reads 0.3–0.45. D4 (5W gain on SOAP) is the run-level test of the same target.
MISS-ROUTED: ohce_readout_k100_resolved | same fact as k100_sign; the gaincheck for the target (lead), and T6BIAS (rev 1.1, active/inbox/2026-11-30_1759_active-admin_T6BIAS-corrected-readout-rev1.1.md) for the estimator's early bias share (≤ 0.033 of a 0.23–0.35 gap).
R-H7: Nothing queued stops. D4 tests the 5W target itself, and S5COMMON's D4-A1/A3 and D6 readings are one-step Δ₁ at fixed states. Hold until the gaincheck reports: any reading or design text that treats ppool (tr P/tr S) as the loss-optimal gain for SOAP-basis memory, or adopts ppool's early-phase gain as derived (DERIV S2/S4 memory piece; OH1 v4 line). Early-phase OHCE readings remain conditional on T6BIAS.

## WHY-OPEN (theory_admin:tm5, 2026-11-30, COORD term 2 brief; theory follow-up proposed by the theory admin)
WHY-OPEN: ohce_readout_k100_sign | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (md5 1c1b2e4cfde7bf5a406e74c5614d299f) | per-step best gain for SOAP's actual step: by BG2 (order 1) the fixed gain wins at a step iff |0.1 − g†| < |ppool − g†|; derive g† and isolate which approximation of the 5W+c estimate leaves the rest
WHY-OPEN: ohce_readout_k100_resolved | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (md5 1c1b2e4cfde7bf5a406e74c5614d299f) | same fact as k100_sign; CE control state in BESTGAIN M1

## Routing after BESTGAIN rev 1.5 (theory_admin:tm5, fork, 2026-12-01)
RULES_AT: 66e622a HEAD: a46c90c FRAME_DIFF: read (ca437b7, def7b26: owner rulings recorded in the CHARTER appendix; GPU node need not be empty; none bears on this routing)
The cause stated at L200 and L210–L211 is contradicted at a shared prior. That cause was ppool's target (Thm 5's tr P/tr S) sitting above the per-step loss-optimal gain, so that 0.1 is closer to it. BESTGAIN rev 1.5's CE grids (BESTGAIN_theory.md L384, L388, L394; node/bestgain_grid_ce.log L57–L80; seed 5, 8 batches per state, F 2048, preliminary) were read at saved CE states of arm 1's trajectory (k=60, 100, 300) at a shared m⁻ and the design's own c(g) and cap. There the per-step best gain is at the grid's top, g = 1 (censored), at all three states. ĝ beats 0.1 at all three: J̄(ĝ) − J̄(0.1) = −0.00792 (SE 0.00076), −0.00304 (SE 0.00066) and −0.000132 (SE 2.6e-5). J̄(0.1) ≥ 0 was logged at all three, but its sign is a readout (its SE was not saved; BESTGAIN_theory.md "Readout caution (knowledge, 2026-12-01)", 540c945), so "the fixed-gain step raises the F loss in expectation at that prior" is not established. This is the opposite of OHCE's own-trajectory k=100 result, where the fixed gain was better by +0.0352 (SE 0.0097, 3/3 seeds, L191, L195–L196). OHCE's arms differ in their prior m⁻ as well as in g.
R-H2b, per-step causes first:
- (i) Target: not supported as the lead.
- (ii) Estimator: the leading candidate is the carried prior m⁻. At arm 1's states the median design η̂* at g = 0 is negative (−0.0027, −0.0072, −0.0015). Per 540c945 the prior points uphill on fresh data at CE k=60 and k=100 (η̂*(u(0)) < 0 in 7/8 and 8/8 batches, mean/SE −2.6 and −6.3); at k=300 it is a readout (6/8, −1.4, unresolved). Arm 2's own prior is untested.
- (iii) Readout: unchanged from L202. The cap-set share differs between the arms; it is a reading caveat, not a cause.
- (iv) Code: BESTGAIN's replay of ce_s5_a1 and ce_s5_a2 is exact (BESTGAIN_theory.md L382; worst relative difference 0).
The T6BIAS share (L201, L206) is unchanged. These lines supersede L205–L206 and L210–L211 as the theory routing for these labels.
WHY-OPEN: ohce_readout_k100_sign | estimator: the arms' priors m⁻ differ; at a shared m⁻ (arm 1's CE states) ĝ beats 0.1 at k=60/100/300 (k=100 −0.00304 SE 0.00066) and the best gain is at g = 1; prior uphill resolved at k=60/100 only, sign of J̄(0.1) a readout (540c945) | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: ohce_readout_k100_resolved | estimator: as ohce_readout_k100_sign (same fact); test steps 1–2 read arm 2's own prior at CE k=60, 100 | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md

## Routing to contracted tests (2026-12-01) — theory_admin:tm5 (expert fork theory2), 2026-12-01
RULES_AT: 100f12d HEAD: 6f4cf25 FRAME_DIFF: none
Rule applied: CHARTER appendix "debt_check: tests and outcomes owed" (100f12d). L222–L223 named the request 2026-12-01_1227_theory-admin_bestgain-prior-why.md; the test (arm 2's own prior at CE k=60, 100) runs in BGPRIOR, current revision rev 3 (md5 99d99ab2387df3cd878f52ee4ced36fe, 5e1be87, with an INDEX.md row). Causes unchanged. These lines supersede L222–L223 (last line wins); the TEST path is revision-specific (re-append at BGPRIOR rev 4).
WHY-OPEN: ohce_readout_k100_sign | estimator: the arms' priors m⁻ differ; at a shared m⁻ (arm 1's CE states) ĝ beats 0.1 at k=60/100/300 and the best gain is at g = 1; sign of J̄(0.1) a readout (540c945) | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: ohce_readout_k100_resolved | estimator: as ohce_readout_k100_sign (same fact) | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md

## Follow-up for RT-8d6368a779 (theory expert fork, job 20261213-160440_OHCE_followup_970f)
The WHY-OPEN for ohce_readout_k100_resolved (L229) names BGPRIOR rev 3, which INDEX marks superseded. The test it routes to (the prior m⁻ each arm carries, read at arm 2's own CE states k=60, 100) continues in the live BGPRIOR contract, rev 5.
FOLLOW-UP: RT-8d6368a779 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for FU-1562099c2c (theory expert fork, job 20261213-160440_OHCE_followup_b0d5)
The phrase "unresolved" in the estimator item of the routing section above leaves the fixed-gain arm's own carried prior unread and the late-state reading of the ppool arm's prior open. Both are what the live BGPRIOR contract reads (the prior each arm carries, at the saved CE states of both arms), so the follow-up is that contract.
FOLLOW-UP: FU-1562099c2c -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for FU-c4415e6e80 (theory expert fork, job 20261213-160440_OHCE_followup_695a)
The "owed" item at L227 is the test the CHARTER rule "debt_check: tests and outcomes owed" requires for the WHY-OPEN lines of ohce_readout_k100_sign and ohce_readout_k100_resolved: the prior m⁻ each arm carries, read at arm 2's own saved CE states k=60, 100. L227 named BGPRIOR rev 3. INDEX.md now marks revs 1–4 superseded, and the test continues in the live BGPRIOR contract, rev 5 (md5 896046e1ec3ecc36336000035d96a369), which has its own INDEX row.
FOLLOW-UP: FU-c4415e6e80 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for FU-80c641a4bc (theory expert fork, job 20261213-182351_OHCE_followup_3677)
The hit is the prose of the follow-up section for FU-1562099c2c, which quotes the estimator item's wording. The two readings it names (arm 2's own carried prior; the ppool arm's prior at the late CE state) are read by the live BGPRIOR contract, rev 5 (INDEX.md L227).
FOLLOW-UP: FU-80c641a4bc -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for FU-2b67ba9afd (theory expert fork, job 20261213-182821_OHCE_followup_cb2a)
The hit is the prose of the follow-up section for FU-c4415e6e80, which quotes the CHARTER rule's name. The test it names (the prior m⁻ each arm carries, read at arm 2's own saved CE states k=60, 100) is read by the live BGPRIOR contract, rev 5 (INDEX.md L227).
FOLLOW-UP: FU-2b67ba9afd -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
