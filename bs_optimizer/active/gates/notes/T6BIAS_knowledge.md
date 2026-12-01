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
