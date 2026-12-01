# Gate note: T6BIAS rev 1 (corrected readout of the OH1v4 gain-estimator bias from saved logs) — knowledge_admin:km3 (fork), 2026-11-30
Brief: active master am3 (socket 1205759, ROSTER.json active signer). Contract: bs_optimizer/active/inbox/2026-11-30_1753_active-admin_T6BIAS-corrected-readout-rev1.md, md5 94ff29b6221df03381326d84a4318241 (checked with md5sum).
RULES_AT: cb34432 HEAD: 81c25b9 FRAME_DIFF: read (CHARTER +1 line: rankings of published optimizers are not results; no bearing on this task)

## RULINGS (verbatim from held/masters/RULINGS_current.md)
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." — obeyed: the readout is a per-tensor estimator property with block-bootstrap SE; no distributional model; MEMORY_GAIN Thm 3(ii)'s hypotheses are flagged (finite 4th moments via xm4/kap_u, T* ≫ 1), not assumed.
- L189: "The per-mode form of the expected residual for cross-entropy." (§8, not proved) — obeyed: the contract measures ppool's per-tensor g_t against MEMORY_GAIN Thm 3(i)'s window target; it does not call g_t Theorem 12's χ_k. The json's own label: "N_eff, kap_u, chi^ and pi1 are ESTIMATES (plug-in), never the theory's quantities".
- L191: "Anything about more than one step or about the final loss." — obeyed: Reading rule "a one-step estimator property per tensor and phase, not an E12 paired contrast and not a multi-step claim"; Lookups "BEST_STEP §8 L191 (not invoked)".
- L21: "No damping value, radius or fraction as an input ... no partial sum is a result." — obeyed: first-order terms (Thm 3(ii), 3(iv)) are labelled [truncation: first order]; the residual is "named, not decided" where hypotheses fail.

## R-H0p (whole contract, knowledge terms): PASS
- Options: early readings treat g_t as unbiased, or carry the lag and early-window term as a stated error. Both are claims about an estimator (ppool's g_t, a weight-basis per-tensor stand-in), not about a theory object; the contract names it so ("ppool's estimator", "readout").
- The miss is read as "estimator or readout?", with tm5's R-H2b (stand-in / object / bug ruled out) cited; no divergence, no R object, no bar, no end loss.
- The "|bias| ≤ max(1e-3, 2 SE)" rule is labelled "a stated convention", not theory.
- Note for the theory admin (not a knowledge finding): method (a)'s reference, "the same ratio on readings independent of that window (the next T* steps)", is itself an estimate of Thm 3(i)'s target, which drifts between windows by the same lag the readout nets out; whether next-window minus lag is Thm 3(i)'s target is the theory row's check.

## R-H0b (first): PARTLY_MEASURED
Data availability (am3's question), checked read-only with python3 json on all five input files:
- Files and md5s (all five equal RUNS.md L370/L373/L378/L387/L388): ce_s5_a1.json 9827064c9ab612698a0f51db3d497da9; ce_s6_a1.json 63248db7891f5c748cdc7e492d1c0af6; ce_s7_a1.json b9d3ca82f34649a7934c9342bc95c226; mse_s5_a1.json a0bf2041cd0c170d2de88d482634c52c; mse_s6_a1.json 18d2a1a16840bfcb454a011b365f0909.
- Layout: res[0].info.steps_log is a list of 600 per-step dicts; from k = 2 on (599 steps), each has gain = {tensor: list of 40 values} for all 20 tensors, ordered by res[0].info.schema.gain (['n','T','Tstar','nreset','Snu_bar','Ssig_bar','b','b_alt','gw','g',…,'gdot','lag','lagbias',…,'xm4',…,'nu2','sig2',…,'kap_u',…]). The names appear once in the json because they are stored positionally under the schema, not as per-step keys; the data are per step and per tensor.
- Per field, finite entries out of 599 steps × 20 tensors = 11980, identical in all five files:
  - nu2 [26] 11980; sig2 [27] 11980; g [9] 11980; T [1] 11980; kap_u [31] 11980: present per step and tensor.
  - gw [8] 11960; Snu_bar [4], Ssig_bar [5] 11960; lag [12] 11960: present (one step missing per tensor).
  - gdot [11] 11920; lagbias [13] 11920: present from k = 5 (NaN at k = 2–4, checked on mse_s5_a1).
  - Tstar [2] 10980: present from k = 52 (NaN at k = 2–51 in mse_s5_a1, the warm-up).
  - xm4 [24] 11800: present (9 steps missing per tensor).
- So every field the Method names (nu2, sig2, g, T*, gdot) and the hypothesis flags (xm4, kap_u) are stored per step and per tensor. The task can run as written, CPU only, from these files. Not a STRUCTURAL problem.
Cited numbers against their lines:
- CE bias_lw "+0.015 to +0.033 at k ≤ 100": bso_OH1_v4_ce/summary_v4.txt L34 0.01521, L124 0.0331, L214 0.03311 (as tm5, OH1v4_theory.md). "+0.002 to +0.008 later": L63/92/153/182/243/272, 0.005836/0.002372/0.002469/0.005044/0.007836/0.002294. Match.
- MSE "−0.024 to −0.065 at k ≤ 300": bso_OH1_v4_mse/summary_v4.txt L34 −0.02395, L63 −0.03754, L124 −0.0648, L153 −0.05443. "−0.001 to −0.002 late": L92 −0.00217, L182 −0.0007483 (−0.0007, rounded to −0.001). Match, with that rounding.
- Prediction "< 1e-3 (OH1-v4 rev 3.1 L178, first order)": active/inbox/2026-11-30_OH1-v4-rev3.1.md L178. Match.
- Readout "bench/oh1v4_summary.py L174/L185": L174 `lw = 1 - sum(sig2)/sum(nu2)`, L185 `bias_lw=…nanmean(gw) - lw` (md5 e3b7abef15ad5fe1004d3096e18ad181). Match.
- tm5's decomposition: decomp.py a36159ff7a3c3853831797165c29a471, decomp_out.txt 32de80e91ebc0ab709c77debe90e088c. Match. Request file fbc90bf35fb836c88c9cc1a0d6f6053d. Match.
- OH1v4_theory.md L260 and OH1v4MSE_theory.md L215 are the SCORED … missed lines. Match. MSEgap_theory.md L304 is the cited use. Match.
Already recorded? knowledge/ FACTS (soap/adam/muon) hold no bias_lw or ppool bias fact; RUNS.md rows L362–364, L370–379, L383–390 record the runs, not this readout; active/inbox holds only tm5's request and am3's theory extract; nothing in held/ computes the corrected readout except tm5's decomposition (lag and aggregation terms, not the corrected per-tensor bias). So: the logged bias_lw is measured; the corrected readout is not.

## Rest of the row
- R-H0b+: N/A. The design estimator (ppool g_t) is checked here against its own theory target; F5/AF2 are pooled gains along SOAP/Adam with their own priors, not comparable quantities.
- R-H2: PASS. No R quantity. g_t, kap_u and xm4 are estimates and are not stated as the quantity.
- R-H11: PASS. "CE 3 seeds, MSE 2 seeds; preliminary", seeds reported separately.
- R-H12: PASS. The json md5s are "per RUNS.md" (verified above); the script's md5 is recorded and each number is printed next to its source field. WORDING W2 below.
- R-H14: PASS. New item; why-task from tm5's MISS-ROUTED lines; no move.
- R-S1: PASS ("per tensor", no "mode"). R-S2: PASS.
- R-S2 effect: covers no "Unexplained differences" bullet of knowledge/SUMMARY.md (it is within one design's estimator).

## Findings (all WORDING; none blocks)
- W1: Method should say how T*-dependent parts treat k = 2–51, where Tstar is NaN (and gdot at k = 2–4). The k ≤ 100 phase has about 48 usable steps per tensor, which also bounds the block bootstrap there (block ≥ T*).
- W2: cite the MSE summary lines directly (bso_OH1_v4_mse/summary_v4.txt L34/63/92/124/153/182) and both summaries' md5s; the contract cites only the CE lines.
- W3: name the fields' storage, "stored positionally under info.schema.gain", so the worker reads them by index; the Method's stop rule "If the jsons lack a needed per-step field" will not trigger on these five files.

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1753_active-admin_T6BIAS-corrected-readout-rev1.md | If the jsons lack a needed per-step field, the task stops and lists the missing fields; no rerun is proposed here.
DECISION: whether early-phase readings may treat ppool's g_t as unbiased, or must carry the lag and early-window term as a stated error
R-H0b: PARTLY_MEASURED
SIGN gate=T6BIAS role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=94ff29b6221df03381326d84a4318241 items=R-H0b
ROW: PASS
SIGN gate=T6BIAS role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=94ff29b6221df03381326d84a4318241 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.3 delta audit (knowledge_admin:km3, fork of the calibrated master, 2026-11-30)
Contract: bs_optimizer/active/inbox/2026-11-30_1808_active-admin_T6BIAS-corrected-readout-rev1.3.md, md5 72a2d7e273afeb0d46aa83457a89b48b (md5sum checked). The rev-1 pass (94ff29b6…) does not carry: rev 1.3 is STRUCTURAL (CHANGES 1–3) and rests on new numbers in this row's area.
RULES_AT: cb34432 HEAD: d35fc1a FRAME_DIFF: read
Frame diff read: CHARTER appendix "Rankings of published optimizers are not results", "Per-step causes first; path effects last", "Every open why gets a test at once", "The theory and knowledge admins propose tasks themselves", "The closed admin moves work back into active itself"; SWARM_SETUP WHY-OPEN line. Bearing here: per-step-first (this task is a per-step cause test: PASS) and WHY-OPEN (present, rev 1.3 L5).

RULINGS (from $SCRATCH/hn_logs/held/masters/RULINGS_current.md, unchanged from the rev-1 block): L23 ("No distributional form (no Gaussian) is assumed. No per-mode trust levels."): obeyed (jackknife is distribution-free; no per-mode weights). L189 (§8: per-mode form of the expected residual for CE not proved): obeyed (the target is MEMORY_GAIN Thm 3(i)'s per-tensor window ratio, not Theorem 12's χ_k). L191 (§8: nothing about more than one step or the final loss): obeyed (OHCE's k = 100 held-out difference is read as a fact, labelled preliminary; no end-loss theory claim).

R-H0p (whole rev 1.3, knowledge row's terms): PASS. The gain is named as the gain the run used (ppool's g_t) against MEMORY_GAIN Thm 3(i)'s same-window target, not as χ_k; the 2-SE "meets/exceeds" is labelled a convention, no family-wise claim; the "±" on bias_lw is said to be the old comparator's spread, not an error bound (CHANGES 4); per-step causes are tested first, and outcome A routes the remaining account to the target (D4/BESTGAIN), not to a path effect; no ranking.

R-H0b (new numbers, against primary sources):
- (a) OHCE k = 100: MATCH. $SCRATCH/hn_logs/held/OHCE/OHCE_RESULT.md (md5 338296cc5112c05ae246e0ab18087125) L4: arm 1 (ppool) − arm 2 (gain=const 0.1) held-out/floor +0.0181/+0.0517/+0.0357, mean +0.0352, SE 0.0097, "the advantage is arm 2's (gain=const)". The contract's "the fixed gain ahead at k = 100 (+0.0352, SE 0.0097; 3 seeds, preliminary)" has the sign and arm meaning right.
- (b) "derived 0.23–0.35 above the fixed 0.1": MISMATCH with the primary logs (carried from tm5's OHCE_theory.md L201/L206, not from a log). Primary: bso_OH1_v4_ce/summary_v4.txt (8db039df…) arm 1 k ≤ 100 "gain used, energy-weighted over tensors: median" 0.3271 (L9, s5), 0.502 (L99, s6), 0.4064 (L189, s7), i.e. 0.227/0.402/0.306 above 0.1; OHCE_RESULT.md L8 d_g (noise-corrected weighted RMS of ḡ_i − 0.1) k ≤ 100 0.221/0.338/0.281. Neither gives 0.23–0.35; seed 6's median gap is 0.40. The decision rule's thresholds (≤ 0.01 / ≥ 0.1) are absolute and do not use this range, so the outcome is unaffected: WORDING (K-W1).
- (c) tm5's feasibility medians: MATCH. $SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/jack_out.txt (md5 d55201a9635ff9e71d221f65308512a7; jack.py 51096dd7…, = contract) L1 ce s5 k∈(0,52] −0.0014; L5 ce s6 −0.0030; L2/L6 (52,100] −0.0005/−0.0009; L9 mse s5 (0,52] −0.0084. The k ranges match ("k ≤ 52" is (0,52]). Seeds: CE from s5 and s6 only (no s7), MSE from s5 only; the contract does not say so (K-W2). Note the logged b medians in the same lines are positive (+0.0021, +0.0066, +0.0259): the applied correction and the raw-ratio jackknife bias have opposite signs, which is what "bias proper = jackknife − b effect" measures; covered by this task.
- (d) other numbers in the diff: bias_lw CE +0.015 to +0.033 at k ≤ 100 = CE summary L34/124/214 (0.01521, 0.0331, 0.03311): MATCH. MSE −0.024 to −0.065 at k ≤ 300 = MSE summary (c356eea40f7d259b421d5666f96d33e0, md5 matches the contract's c356eea4…) L34/63/124/153 (−0.02395, −0.03754, −0.0648, −0.05443): MATCH. mse_s7_a1 never run: confirmed (bso_OH1_v4_mse/ holds s5, s6 a1/a2 only). oh1.py 7a18b61a… L355–363: T = min(T*, n), equal-weight trailing window of sig/nu, b = (vy/Yb² − cxy/(Xb·Yb))/T: MATCH with the stated target and b.
- Already recorded? No fact, observation or RUNS row holds the corrected readout (bias proper by tensor and phase); bias_lw and tm5's feasibility values are on disk, preliminary. Verdict: PARTLY_MEASURED.

Rev-1 WORDING items: W1 addressed (k < 52 read under (a); steps with T < 3 → "hypotheses fail"); residual WORDING K-W3: say that at k < 52, where Tstar is NaN, T is the logged per-step field T (= steps available), as oh1.py L355 computes it. W2 applied (MSE summary md5 and L34/63/92/124/153/182 cited). W3 applied ("read by schema index from res[0].info.steps_log[*].gain[tensor], with names from info.schema.gain").

Row on what changed:
- R-H0b+: PASS. The readout compares the design's estimator with its own target from the same logged readings; the measured values it touches (bias_lw, OHCE k = 100) are cited from their logs.
- R-H2: N/A (no R quantity).
- R-H11: PASS. CE 3 seeds / MSE 2, preliminary, 2-SE convention stated; feasibility values labelled preliminary (seed coverage: K-W2).
- R-H12: PASS with WORDING K-W4: cite OHCE's source by path and md5 (OHCE_RESULT.md 338296cc…, or the filed fact active/inbox/2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md) and jack_out.txt's md5 d55201a9…; the Lookups say only "OHCE (k = 100 result)".
- R-H14: PASS (new item, revisions change content).
- R-S1: PASS. R-S2: PASS.
- Format, WORDING K-W5: rev 1.3 has no column-0 DECISION: line; the DECISION below quotes the Decision section's sentence verbatim.
Findings: STRUCTURAL none. WORDING 5 (K-W1 the 0.23–0.35 range against the logs; K-W2 the feasibility values' seed coverage; K-W3 T at k < 52; K-W4 OHCE and jack_out.txt citations; K-W5 a column-0 DECISION line).
Standing triggers: none new. The early-gain gap and the b/jackknife sign difference are covered by this task, BESTGAIN and the gaincheck.

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1808_active-admin_T6BIAS-corrected-readout-rev1.3.md | Steps with T < 3 → "hypotheses fail".
DECISION: This task decides whether the estimator's own early bias can account for the early gain gap (derived 0.23–0.35 above the fixed 0.1).
R-H0b: PARTLY_MEASURED
SIGN gate=T6BIAS role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=72a2d7e273afeb0d46aa83457a89b48b items=R-H0b
ROW: PASS
SIGN gate=T6BIAS role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=72a2d7e273afeb0d46aa83457a89b48b items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.4 delta (knowledge_admin:km3, fork for am4, 2026-11-30)
Contract: bs_optimizer/active/inbox/2026-11-30_1814_active-admin_T6BIAS-corrected-readout-rev1.4.md, md5 1d91e18aa9db472e640ec5395884c68d (verified; commit 9e1b8b0). Supersedes rev 1.3 (72a2d7e2), which this row passed.
RULES_AT: e804811 HEAD: 9e1b8b0 FRAME_DIFF: read (CHARTER appendix: closed admin moves work back into active; does not touch this row)

R-H0p (whole rev 1.4): PASS. The gain is still the gain the run used against MEMORY_GAIN Thm 3(i)'s same-window target, not χ_k; the bootstrap is labelled "[truncation: readings iid within the window (Thm 3(ii)); O(T⁻²) remainder]"; the bias is read signed (only a positive bias can account for the fixed gain being ahead), per-step causes first (CHARTER L426), outcome A routes to the target (D4/BESTGAIN), not to a path effect; A labelled preliminary; no ranking; MSE reported, not OHCE's reader.

R-H0b / R-H12 on the new numbers:
- d_g 0.221/0.338/0.281: MATCH. $SCRATCH/hn_logs/held/OHCE/OHCE_RESULT.md (md5 338296cc5112c05ae246e0ab18087125) L8 "d_g per phase … k≤100 0.221/0.338/0.281".
- jack_out.txt: md5 d55201a9635ff9e71d221f65308512a7: MATCH; coverage "CE seeds 5, 6 and MSE seed 5 only" now stated.
- Medians 0.227/0.402/0.306: MATCH as median − 0.1. summary_v4.txt (8db039df937caf9d2a5ff9d837103161) L9/L99/L189 give the gain medians 0.3271/0.502/0.4064; the contract writes the medians "give 0.227/0.402/0.306" without saying "minus the fixed 0.1" (WORDING K-W6).
- Cut-offs: 0.1 × 0.221 = 0.0221 → 0.022; 0.5 × 0.221 = 0.1105 → 0.11: MATCH with rule 4 ("0.1 and 0.5 of gap_low"). t₂,0.95 = 2.92 (one-sided, dof 2): correct.
- gap_low as the smallest seed's d_g: stated ("gap_low = 0.221, the smallest seed's d_g at k ≤ 100").
- Same quantity as the decision's gap? Yes on phase (k ≤ 100, CE, arm 1), unit (gain) and weight: d_g (OHCE rev 1.3 L28) weights tensors by S_i = Snu_bar_i, as rule 4's S-weighting of the bias. The difference: d_g is a noise-corrected, unsigned weighted RMS of (ḡ_i − 0.1), lag included, while the bias is a signed S-weighted mean against the same-window target, lag excluded. Taking gap_low from d_g, the smaller of the two measures at every seed (0.221 < 0.227, 0.338 < 0.402, 0.281 < 0.306), gives the lower cut-offs, i.e. the harder bar for outcome A, so the choice does not favour ruling the estimator out. Not STRUCTURAL; say so in the contract (WORDING K-W7).
- Feasibility/prediction numbers: "Bootstrap medians from probe13 (84 windows, s5): CE k ≤ 52 −0.0001, 52–100 −0.0002; MSE k ≤ 52 −0.0017" are in $SCRATCH/hn_logs/held/masters/theory5/T6BIAS13_check/boot13_out.txt (md5 caf41177a3c320774518fe3702f21b04) part (B), not in probe13's output; the values MATCH there. The drift part "MSE k ≤ 52 −0.0015" MATCHES probe13_out.txt (md5 bfedbb1f14696279a9399007536babd3) "mse s5 k(0,52] … drift part med -0.0015". probe13.py 9925d15b… and boot13.py c09acba5… match the contract. Cite boot13_out.txt for the medians, and both outputs' md5s (WORDING K-W8). Note: boot13 (B) MSE s5 (52,100] has q90 +0.1375 (clip-driven positive tail), consistent with the contract's "clip-driven tail".
- Fact citation: active/inbox/2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md md5 9f4f9109853d261e7fa5ccbf588e1253: MATCH. Installed oh1.py d627076d…: MATCH; the readout uses 7a18b61a (the version the arms ran), stated.
- Already recorded? No fact or RUNS row holds the bias proper. Verdict: PARTLY_MEASURED.

Rev-1.3 items: K-W1 applied (the 0.23–0.35 range replaced by d_g from OHCE_RESULT L8); K-W2 applied; K-W3 applied ("At k < 52, where T* is NaN, T is the logged per-step field T"); K-W4 applied (OHCE_RESULT 338296cc… L4/L8, the fact 9f4f9109, jack_out d55201a9); K-W5 applied (column-0 DECISION line, L6).

Row on what changed:
- R-H0b+: PASS (the estimator is compared with its own target from the same logged readings).
- R-H2: N/A.
- R-H11: PASS. CE 3 seeds (dof 2), MSE 2 seeds (dof 1), preliminary; gap_low is one seed's value, chosen as the smallest and stated.
- R-H14: PASS (revisions change content).
- R-S1: PASS. R-S2: PASS.
Findings: STRUCTURAL none. WORDING 3 (K-W6 "minus 0.1" on the medians; K-W7 d_g is an unsigned RMS, and the smaller of the two gap measures, so the cut-offs are the harder bar for A; K-W8 cite boot13_out.txt for the bootstrap medians, with output md5s).
Standing triggers: none new.

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1814_active-admin_T6BIAS-corrected-readout-rev1.4.md | gap_low = 0.221, the smallest seed's d_g at k ≤ 100
DECISION: whether the estimator's own early bias can account for the early gain gap (arm 1's noise-corrected d_g at k ≤ 100: 0.221/0.338/0.281 above the fixed 0.1, seeds 5/6/7).
R-H0b: PARTLY_MEASURED
SIGN gate=T6BIAS role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=1d91e18aa9db472e640ec5395884c68d items=R-H0b
ROW: PASS
SIGN gate=T6BIAS role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=1d91e18aa9db472e640ec5395884c68d items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.5 delta (knowledge_admin:km3, 2026-11-30)
RULES_AT: e804811 HEAD: 62b00fc FRAME_DIFF: read
Contract: active/inbox/2026-11-30_1824_active-admin_T6BIAS-corrected-readout-rev1.5.md, md5 21c51025a6e99698e7f486db1f213bb8 (verified; committed 52d3371). Frame diff since e804811: one CHARTER appendix line (the closed admin moves work back into active); it does not touch this row.

R-H0p on the whole rev 1.5: PASS. Gains are read as the estimator against Thm 3(i)'s same-window target, labelled with its truncation (iid within window, O(T⁻²)); the bias is a per-step cause checked first (CHARTER L426); the cut-offs are labelled disclosed conventions, not theory; no end-loss or ranking claim; MSE labelled dof 1, preliminary.

R-H12 / R-H0b on the two new numbers ($SCRATCH/hn_logs/held/masters/theory5/T6BIAS14_check/; boot14.py abff0c0d065522923bc2435f42803dd7, clipfrac.py d9a9f869dd953f31e91e812c3e9757bd, both match the contract):
- 0.003 floor, boot14_out.txt md5 66c737630f047e4e157bd64c0463933b: MATCH by file md5 (the md5 printed inside the file, L38 a1435bda…, was taken before that line was appended; the file on disk is 66c73763). No line prints "0.003": it is a reading of part (A), synthetic true bias vs mean bootstrap bias, L2–19. At χ = 0.30 and 0.95, |true − boot| ≤ 0.0022 (largest at L15, ρ 0.5, T 5, χ 0.30: +0.0012 vs −0.0010), so "about ±0.002–0.003" holds there. At χ = 0.05 the bootstrap recovers only 0.18–0.44 of the true bias (L2, L5, L8, L11, L14, L17; true +0.020 to +0.047), which the contract's label "understates positive clip bias where r < 0.1" covers. WORDING K-W9: say 0.003 is read from boot14 (A) L2–19 (max |true − boot| 0.0022 at χ 0.30/0.95, rounded up), and that it does not hold at small χ.
- Clip S-weight ≤ 0.7%, clipfrac_out.txt md5 e5063d45e97bfd9bc23256fa552e511a: MATCH. L1–3: CE k ≤ 100, S-weight with r < 0.1 is 0.003 / 0.000 / 0.007 (s5/s6/s7), with r > 0.9 0.000 at all three; 0.7% is the max over CE seeds (s7). The phase is k ≤ 100 as one block (not split at 52). WORDING K-W10: MSE is not small (L4–5: s5 r < 0.1 0.008, r > 0.9 0.013; s6 r > 0.9 0.124). The contract quotes only CE, while rule 3 reads the MSE WHY-OPEN; quote the MSE values beside CE's, with the seed coverage (CE 5–7, MSE 5–6).
- Other new numbers: t₂,0.975 = 4.30 and t₁,0.975 = 12.71: correct. Cut-offs 0.022 / 0.11 are unchanged and correct.

STRUCTURAL K5 (R-H0b): the readout's own outcomes are already measured at a preliminary level in boot14_out.txt part (B), and the contract cites T6BIAS14_check only by folder.
- L34, CE k ≤ 100: seed means −0.00118 / −0.00264 / −0.00133, mean −0.00172, SE 0.00047, m + t·SE −0.00036. That is outcome A under rule 4, with a margin of 0.022.
- L35, MSE k ≤ 52: −0.01637, SE 0.00021. That is "exceeds" under rule 3.
- L36, MSE k 52–100: −0.00724, SE 0.00396. That is "not decidable".
- Under rule 3 the CE reading is "not decidable": |m| + 4.30·SE = 0.00374 > 0.003, and |m| − 4.30·SE < 0.003.
R-H0b allows a re-measurement only when it states the label it changes and why that can change the answer. The contract does neither. Its predictions ("CE meets 80%", "MSE k ≤ 52 exceeds about −0.016") restate values already in L34–35 without citing them.
Fix, one paragraph:
- cite boot14_out.txt (B) L21–36 as the preliminary readout (every 2nd step, 200 resamples);
- state what the full run changes (every step, B = 2000, the per-tensor and per-phase table, the signed share with its interval);
- state which outcomes it can move. Rule 4's A cannot plausibly move (margin 0.022 against −0.00036), so the run's decision value is rule 3's CE reading, which sits in "not decidable" at the feasibility numbers, plus the per-tensor table.
Earlier items: K-W6 applied (L10: "0.3271/0.502/0.4064 − 0.1 = 0.227/0.402/0.306"); K-W7 applied (L10: "d_g is an unsigned RMS … the smaller of the two gap measures"); K-W8 applied (L40, L33: boot13_out.txt caf41177).

Row on what changed:
- R-H0b item: FAIL (K5).
- R-H0b+: PASS.
- R-H2: N/A.
- R-H11: PASS (CE 3 seeds dof 2; MSE 2 seeds dof 1, preliminary); add clipfrac's seed coverage (K-W10).
- R-H12: PASS (all md5s and lines found).
- R-H14: PASS.
- R-S1: PASS. R-S2: PASS.
Findings: STRUCTURAL 1 (K5). WORDING 2 (K-W9, K-W10).
For the theory admin, not this row: tm5's prediction "CE WHY-OPEN meets (80%)" is against its own feasibility reading, which is "not decidable" under rule 3 (0.00374 > 0.003).
Standing triggers: none new.

VERDICT: BLOCK (knowledge row, R-H0b K5).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1824_active-admin_T6BIAS-corrected-readout-rev1.5.md | 0.003 is the bootstrap's accuracy (boot14), the smallest bias it can resolve
DECISION: whether the estimator's own early bias can account for the early gain gap (arm 1's noise-corrected d_g at k ≤ 100: 0.221/0.338/0.281 above the fixed 0.1, seeds 5/6/7).
R-H0b: PARTLY_MEASURED
SIGN gate=T6BIAS role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=21c51025a6e99698e7f486db1f213bb8 items=R-H0b
ROW: BLOCK
SIGN gate=T6BIAS role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=21c51025a6e99698e7f486db1f213bb8 items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Delta: T6BIAS result from saved logs (2026-11-30_1829_active-admin_T6BIAS-result-from-logs.md, md5 999391c0199041be68efb84df755018e, commit 1dfa779), knowledge_admin:km3 fork, 2026-11-30
Brief: am4 (active_admin:am4, socket 913615, active signer in ROSTER.json). md5 verified by md5sum.
RULES_AT: e804811 HEAD: 1dfa779 FRAME_DIFF: read
Frame diff e804811..HEAD: one CHARTER appendix line (closed admin moves work back into active; all four admins can put work into active). It does not touch this row.

R-H0p (whole note): PASS. Estimators are named as estimates ("S-weighted bootstrap bias", "bias_lw ... a median over tensors against a phase-long target", L10, L17–19), never as Theorem 12's χ_k. No CE per-mode claim. The diagnosis is per-step first: the OHCE early result is routed to the target (BESTGAIN, D4: is Thm 5's g* the right gain early, L23); no trajectory reading. No ranking. No §8 claim. Stopping from saved data rests on boot14 part B, as our K5 asked.

R-H12 / R-H0b, every number, against its primary source:
- L3, L11: OHCE k=100 +0.0352, SE 0.0097, positive = fixed better: OHCE_RESULT.md (338296cc5112c05ae246e0ab18087125) L4: match. Arms are read correctly (arm 1 ppool − arm 2 const).
- L6: boot14_out.txt 66c737630f047e4e157bd64c0463933b, boot14.py abff0c0d065522923bc2435f42803dd7: match (md5sum). The file's own trailing line L38 prints a1435bda… for itself, because it was hashed before that line was appended. The note cites the right md5.
- L10: CE per seed −0.00118/−0.00264/−0.00133 (boot14_out L21/L24/L27), m −0.00172, SE 0.00047 (L34): match.
- L11: m + 2.92·SE = −0.00036 (L34): match. m/gap_low = −0.00172/0.221 = −0.78% → "−0.8%"; interval −0.00308/0.221 = −1.39% to −0.00036/0.221 = −0.16% → "−1.4% to −0.2%": match. gap_low 0.221 = OHCE_RESULT L8: match.
- L12: |m| + 4.30·SE = 0.00172 + 0.00202 = 0.00374; |m| − 4.30·SE < 0: match (recomputed).
- L13: MSE k ≤ 52 m −0.01637, SE 0.00021 (L35); |m| − 12.71·SE = 0.0137: match. MSE k 52–100 m −0.00724, SE 0.00396 (L36), not decidable: match.
- L14: part A L2–19 understates a positive clip bias near χ = 0.05 by ratios 0.18–0.44, i.e. 2.3–5.6×; the note says "3–5×" (WORDING K-W11). clipfrac_out.txt e5063d45e97bfd9bc23256fa552e511a (script clipfrac.py d9a9f869dd953f31e91e812c3e9757bd) L1–3, CE r<0.1 S-weight 0.003/0.000/0.007: match. "at most ≈0.0004 against 0.022" has no stated derivation; 0.007 × part A's largest true bias 0.0469 gives 0.00033 (WORDING K-W12: state it). MSE s6 r>0.9 0.124 = clipfrac L5: match. Floor 0.003 = part A's largest |true − boot| off the clip rows (L15: +0.0012 vs −0.0010, 0.0022), rounded up: match.
- L17: bias_lw +0.01521/+0.0331/+0.03311 = summary_v4.txt (8db039df937caf9d2a5ff9d837103161) L34/L124/L214, all [k ≤ 100] phase of arm 1 s5/s6/s7 (phase headers L6/L96/L186): match. oh1v4_summary.py md5 e3b7abef15ad5fe1004d3096e18ad181 (bs_optimizer/bench/): match.
- L17–18, S7 comparator: per seed +0.01639/+0.03574/+0.03444, mean +0.028857, SE 0.006245 (recomputed), so "+0.0164/+0.0357/+0.0344; +0.0289, SE 0.0062": match. One-sided 0.0289 − 2.92·0.0062 = +0.0106; two-sided 0.0289 − 4.30·0.0062 = +0.0020: match.
- S7 provenance: the comparator is hand arithmetic on the cited lines (summary_v4 L34/124/214 minus boot14 L21/24/27). There is no separate script or output file, and none is needed for traceability, since every input is pinned by path, line and md5. The note should say "arithmetic on the cited lines; no script" (WORDING K-W13). m is defined (L10: S-weighted mean bootstrap bias, CE, k ≤ 100, 3 seeds, all tensors, every 2nd step, 200 resamples); bias_lw is defined at L17 with its phase. The statistic mismatch is stated at L19.
- RUNS.md: the S7 arithmetic is not a run, so it needs no row. Knowledge debt (outside this row): tm5's CPU runs boot13 (boot13_out.txt), jack (jack_out.txt), boot14 and clipfrac (T6BIAS14_check/) have no RUNS.md rows (grep: none). Reported to the master, not written here.

Sign robustness (R-S2): "The bias is NEGATIVE (L11)" rests on the bootstrap, which understates positive clip bias. With the clipfrac allowance (≤ 0.007 S-weight × at most (1 − 0.18)·0.047 missing ≈ 0.0003), m + 2.92·SE is about −0.0001, still negative. Outcome A (margin 0.022) is unaffected. WORDING K-W14: state that the sign survives the allowance, narrowly.

Earlier items: K5 addressed (L6–7 cite boot14 part B L21–33 and L34–36, and say that a full run could move only rule 3's CE reading and the per-tensor table). K-W9 applied (L14: the floor's provenance and "it does not hold at small χ"). K-W10 applied (L14: MSE s6 r>0.9 0.124 quoted, with the label).
Column-0 DECISION line: present (L3).

Row:
- R-H0b item: PASS. The answer was already in saved data (boot14 part B); the note cites it and re-measures nothing, so the verdict is MEASURED.
- R-H0b+: PASS.
- R-H2: PASS (estimates labelled as such).
- R-H11: PASS (CE 3 seeds dof 2, MSE 2 seeds dof 1, "preliminary", L9).
- R-H12: PASS (every number traced; K-W13 wording).
- R-H14: PASS (the task ends; no move).
- R-S1: PASS.
- R-S2: PASS (K-W14 wording).
Findings: STRUCTURAL 0. WORDING 4 (K-W11 "3–5×" → "2.3–5.6×"; K-W12 derivation of ≈0.0004; K-W13 S7 is arithmetic on cited lines; K-W14 sign margin after the clip allowance).
Standing triggers: none new. The CE miss is closed as "the comparator" (preliminary). MSE is MISS-ROUTED with a reason. OHCE's early result is routed to BESTGAIN/D4.

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1829_active-admin_T6BIAS-result-from-logs.md | So the task ends here (stop condition met from saved data).
DECISION: whether the estimator's own early bias can account for OHCE's early result (fixed gain ahead at k = 100, +0.0352, SE 0.0097, positive = fixed better; OHCE_RESULT.md 338296cc L4).
R-H0b: MEASURED
SIGN gate=T6BIAS role=knowledge rule=R-H0b verdict=MEASURED by=knowledge_admin:km3 contract_md5=999391c0199041be68efb84df755018e items=R-H0b
ROW: PASS
SIGN gate=T6BIAS role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=999391c0199041be68efb84df755018e items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.2 of the result note (delta, knowledge_admin:km3 fork, 2026-11-30)
RULES_AT: e804811 HEAD: c593f06 FRAME_DIFF: read (CHARTER +1 line, 7d8eaea: the closed admin moves work back into active; does not touch this row)
Contract: bs_optimizer/active/inbox/2026-11-30_1838_active-admin_T6BIAS-result-from-logs-rev1.2.md, md5 c5e83e08563a4faac8b562f826b4a185 (verified). Diff read against rev 1 (999391c0) and rev 1.1 (1836).

R-H0p (whole note): PASS. The estimators are named as stand-ins: bias_lw is a median over tensors against a phase-long target, and m is S-weighted. E12-style margins are given for both sidednesses. CE reads "provisionally the comparator", not closed; the routing is MISS-ROUTED with a reason and a revive trigger. There is no theory claim about the end loss and no ranking. The per-step target is routed to BESTGAIN/D4.

L20 (R-H12, R-H0b): MATCH. match_out.txt is at $SCRATCH/hn_logs/held/masters/theory5/T6BIAS_res_check/match_out.txt, md5 7bd98f9d84ee4981a5351a251a17482a (verified).
- matched S-weighted: L11 gives +0.02922, SE 0.00683, one-sided +0.00928; the note's +0.0292 / 0.0068 / +0.0093 match.
- matched median: L12 gives +0.03101, SE 0.00662, one-sided +0.01168; the note's +0.0310 / 0.0066 / +0.0117 match.
- Two-sided: L11 −0.00017, L12 +0.00252; the note's L19 −0.0001 / +0.0026 match.
- Both agree with RUNS L488 (CE s5/6/7, k ≤ 100).
Margins (cm's sidedness record, L11–L13, L19), recomputed:
- 0.0289 − 2.92·0.0062 = +0.0108; − 4.30·0.0062 = +0.0022.
- m + 2.92·SE = −0.00035 (the note says −0.00036, a rounding difference).
- |m| + 4.30·SE = 0.00374; |m| − 4.30·SE = −0.0003.
- m/gap_low = −0.78%; the interval is −1.40% to −0.16%.
- MSE: |m| − 12.71·SE = 0.0137.
All match.
Earlier WORDING K-W11 to K-W14: all applied (L14, L11, L16).
New WORDING, none blocking:
- K-W15: L20 gives match_out's md5 but not its path (T6BIAS_res_check/).
- K-W16: "the averaging mismatch moves d by < 0.002". Against the note's S7 d (+0.0289), the matched median moves it by +0.0021. Say "≤ 0.0021", or compare with match_out L10's own "as note" d, +0.03056: the moves are then −0.0013 and +0.0005. Also note that match.py's recomputed bias_lw for s5 (0.01616) differs from summary_v4's logged 0.01521, which is why L10 is 0.03056 and not 0.0289.
Row on what changed: R-H0b MEASURED (unchanged); R-H0b+, R-H2, R-H11, R-H12, R-H14, R-S1, R-S2 PASS. Findings: STRUCTURAL 0, WORDING 2. Standing triggers: none new.

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1838_active-admin_T6BIAS-result-from-logs-rev1.2.md | So the task ends here with its stop condition narrowed
DECISION: whether the estimator's own early bias can account for OHCE's early result (fixed gain ahead at k = 100, +0.0352, SE 0.0097, positive = fixed better; OHCE_RESULT.md 338296cc L4).
R-H0b: MEASURED
SIGN gate=T6BIAS role=knowledge rule=R-H0b verdict=MEASURED by=knowledge_admin:km3 contract_md5=c5e83e08563a4faac8b562f826b4a185 items=R-H0b
ROW: PASS
SIGN gate=T6BIAS role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=c5e83e08563a4faac8b562f826b4a185 items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
