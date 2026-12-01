# T6BIASMSE rev 1: knowledge row (knowledge_admin:km3, fork of the calibrated knowledge master), 2026-11-30
Brief: from active_admin:am4 (socket 913615, the active signer in committed ROSTER.json). The contract is `bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md`, md5 bb4498778f137a5659435097ab6edd3f (checked with md5sum; committed b7d19e6).
RULES_AT: e804811 HEAD: b080f0a FRAME_DIFF: read (CHARTER 7d8eaea "closed admin moves work back into active itself": a standing job for the closed role; it does not change this row's items)

## RULINGS (verbatim, $SCRATCH/hn_logs/held/masters/RULINGS_current.md)
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." Obeyed. The test is a bootstrap and a difference of saved readouts, with no distributional model stated as theory. Per tensor here means weight-basis tensors (weight-basis stand-ins), not per kernel mode.
- L189 (§8): "The per-mode form of the expected residual for cross-entropy." Not touched: MSE only.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed. The test reads a per-step estimator bias over a phase, not an end loss.
- Scope rule (R-H0p): the gain g / gw and the "long-window reference" 1 − Σsig2/Σnu2 are the design's weight-basis estimators (OH1 v4), not Theorem 12's χ_k. The contract treats them as estimators throughout (L3, L12). Obeyed.

## R-H0p (whole contract, knowledge-row terms)
- What it claims about theory objects: none. The question is whether a logged readout (bias_lw, a comparator built from estimators) or the estimator's own finite-window bias (m) carries the MSE miss. Both are estimator readouts. L12 says correctly that MEMORY_GAIN Thm 3 does not decide it (its drift condition fails on MSE).
- Per-step causes first (CHARTER appendix): yes. It tests the readout and the estimator, both per-step causes, and invokes no path effects.
- E12: the SE is at 1 dof with t₁ = 12.71, two-sided, and "not decidable" is an outcome (L28–31). No ratio is read as a result.
- No ranking; no bar; no end-loss claim.
- PASS.

## R-H0b (first): is it already answered?
Sources searched: boot14_out.txt, jack_out.txt, clipfrac_out.txt, boot13_out.txt; T6BIAS_theory.md (WHY-OPEN L280); the result-from-logs note 999391c0; RUNS L479–482; tm5's `theory5/T6BIAS_res_check/`; knowledge FACTS (no fact holds any T6BIAS number).
- boot14_out.txt (66c737630f047e4e157bd64c0463933b, on disk; its self-printed "a1435bda" is stale, as the contract says at L48) L35: "mse k(0, 52): seeds [-0.01616 -0.01659] mean -0.01637 SE 0.00021 dof 1". L36: "mse k(52, 100): seeds [-0.00328 -0.01121] mean -0.00724 SE 0.00396 dof 1". These match the contract's L13. They give m S-weighted by phase split at 52, not on the logged phase k ≤ 100, and not per tensor nor as a median. Contract L13 is right that boot14 does not give m on k ≤ 100.
- summary_v4.txt (bso_OH1_v4_mse, c356eea40f7d259b421d5666f96d33e0) L34: "corrected-estimator bias against the phase's long-window reference median -0.02395"; L124: "... median -0.0648". These match the contract's L3. The per-tensor values quoted at L19 (b0.k +0.1267, b0.q +0.1242, emb +0.05407, b0.o −0.1003; s5, L12–31 column bias_lw) match.
- tm5's earlier attempt: `T6BIAS_res_check/match_mse.py` (881c13e96dda34f8cc8e27fba3a8a17d) and `match_mse_out.txt` (53a3a2bfd92840075fc0c464a5d23f56). Its header (L2) says "k in (1,100]", but the code uses K ≤ 52 (L18, L25), so the output is the k ≤ 52 phase, as the contract says.
  - Output L1: "d_pertensor_sw: seeds [0.12848 0.13301] mean +0.13075 SE 0.00226".
  - Output L3: "matched S-wtd: d ... mean +0.13075 SE 0.00226 | ... two-sided(1dof) m-12.71SE +0.10202".
  - Output L4: "matched median: d seeds [0.11399 0.03492] mean +0.07446 SE 0.03954 | ... two-sided(1dof) m-12.71SE -0.42788".
- Finding K-T1 (WORDING): contract L13 says tm5's attempt "got bias_lw S-weighted +0.13, median +0.07". Those numbers are d = bias_lw − m, not bias_lw (match_mse_out L3–L4). With m ≈ −0.016 at k ≤ 52 (boot14 L35), bias_lw ≈ d + m is still positive, so "opposite to the logged medians" holds. Name them d, and cite match_mse_out L1–L4 with md5s.
- Finding K-T2 (WORDING, R-H0b): the k ≤ 52 rows of the planned table (matched median, matched S-weighted, per-tensor S-weighted) already exist from tm5's script (match_mse_out L1–L4). The contract's run recomputes them in its step 3. That is acceptable, because the contract says what is different (its step 1 reproduces the logged k ≤ 100 per-tensor column first, which tm5's run never did) and the k ≤ 52 rows are "reported, not decided" (L32). But the contract should say the k ≤ 52 rows exist and that its run reproduces them as a cross-check of tm5's script. Not a re-measurement of the decisive row.
- What the test adds beyond boot14 and the S7-type comparator: (1) the decisive row, the matched median at k ≤ 100 (the logged statistic and phase), which no saved output holds; (2) m per tensor on k ≤ 100 and 52–100 (boot14 gives only S-weighted phase splits); (3) d on k ≤ 100 and 52–100 at both MSE seeds, s5 and s6 (jack had MSE s5 only; T6BIAS's S7 comparator was CE only); (4) a reproduction of the logged per-tensor bias_lw column (L22), which settles whether tm5's non-reproducing match comes from the phase or the statistic.
- Verdict R-H0b: PARTLY_MEASURED. m at the phase splits and the k ≤ 52 d rows are measured; the decisive k ≤ 100 matched median and the per-tensor m are not.

## R-H12: inputs
- `bso_OH1_v4_mse/mse_s5_a1.json` md5 a0bf2041cd0c170d2de88d482634c52c; `mse_s6_a1.json` 18d2a1a16840bfcb454a011b365f0909. These equal RUNS L387 (a0bf2041cd0c…) and L388 (18d2a1a16840…).
- Fields: res[0].info.schema.gain lists n, T, Tstar, Snu_bar, Ssig_bar, gw, g, gdot, nu2, sig2, kap_u, … (per tensor, by schema index). steps_log has 600 steps, each with a per-tensor gain dict. On 1 < k ≤ 100 there are 99 steps × 20 tensors = 1980 rows per seed, of which 1960 have finite nu2, sig2 and gw at both seeds. So the reproduction of bias_lw = mean(gw) − (1 − Σsig2/Σnu2) (oh1v4_summary.py e3b7abef15ad5fe1004d3096e18ad181 L174–185, the contract's L18) has its inputs. Of the 20 non-finite rows per seed, the most likely source is the k = 2 warm-up. WORDING K-T3: the script should print how many rows each tensor drops, since bias_lw's nanmean must match the summary's dropping exactly for step 1 to reproduce to 4 significant digits.
- boot14.py md5 abff0c0d065522923bc2435f42803dd7 = contract L23 "abff0c0d". summary script e3b7abef = L18. tm5's TEST request 204fb6944bafda6f9fb25628c4fec918 (committed 188ba98) = L2.
- Every cited number is traced (above). The new script's md5 is left to the code audit; L25 requires that it print its own and the inputs' md5s. PASS.

## Rest of the row
- R-H0b+: N/A (no design estimate is compared with a fact; the test diagnoses the logged readout itself).
- R-H2: PASS (no R quantity; every estimator is labelled as an estimator).
- R-H11: WORDING K-T4. 2 seeds (dof 1), MSE only, one bench. L7 says "2 seeds, dof 1", but no label reads "preliminary, single-problem" on the result (CHARTER L408). Add it to the result's labels.
- R-H14: PASS (a new item from tm5's WHY-OPEN L280; no move).
- R-S1: PASS (tensors are weight-basis, called tensors).
- R-S2: PASS. "No design reads the MSE estimator bias" (L6) is stated as the reason the reader is "none", not as a result.
- Standing triggers: none new. The MSE why is already routed (WHY-OPEN L280, TEST filed, this contract). No fact contradicts a theory statement.
- For the theory admin, not a knowledge item: the reading rules (L29–31) have no outcome for |d| − 12.71·SE > 0.003 with d's sign opposite to the miss's. tm5's k ≤ 52 matched S-weighted row is that case (d +0.13075, m−12.71SE +0.10202). Under the rules as written it reads "not decidable" although it is decided.
- Missing column-0 DECISION line in the contract: WORDING K-T5 (the gate reads one). The DECISION below copies T6BIASMSE_active.md L9, which is the contract's L6 verbatim.
- Knowledge debt found (outside this row): tm5's `T6BIAS_res_check/match.py` / `match_out.txt` (CE) and `match_mse.py` / `match_mse_out.txt` (MSE) CPU runs have no RUNS.md rows. Reported to the master.

Findings: STRUCTURAL 0. WORDING 5 (K-T1 d not bias_lw at L13; K-T2 say the k ≤ 52 rows exist and are a cross-check; K-T3 print dropped rows per tensor; K-T4 preliminary, single-problem label; K-T5 column-0 DECISION line).

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | The decisive row is matched median on k ≤ 100 (the logged statistic and phase); the other rows explain the mismatch and are reported, not decided.
DECISION: Reader: none. No design reads the MSE estimator bias: D4's MSE leg is held, BESTGAIN reads the gain target, and the bias proper is negative (the sign that lowers the gain).
R-H0b: PARTLY_MEASURED
SIGN gate=T6BIASMSE role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H0b
ROW: PASS
SIGN gate=T6BIASMSE role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Result note (2026-11-30_1844_active-admin_T6BIASMSE-result.md, md5 a6cfb9b5092f3727ffdba110dcecaa79, commit 6a74dba): knowledge row, km3 fork, 2026-11-30
RULES_AT: e804811 HEAD: 2383f80 FRAME_DIFF: read (CHARTER: closed admin moves work back into active; master restart line ~400k; SWARM_SETUP 88bf914 restart line. Neither changes this row's items)
- md5 of the note verified (a6cfb9b5…).
- R-H0p (whole note): PASS. bias_lw and m are labelled readouts of the logged runs (2 seeds, preliminary, single problem); decisions are stated per E12-type margins at dof 1 (two-sided t₁ = 12.71 vs the 0.003 floor); no theory result from a stand-in; the cause is tested per step (comparator vs estimator) before any path reading; no ranking; the k ≤ 52 reading is sent to the theory admin as an observation, not a theory result.
- R-H12 / R-H0b, every number (md5sum run by this fork):
  - script `held/T6BIASMSE/check_k100/match_mse_k100.py` a6f287646c1030c7c8706e93b7a56838; diff `match_mse.diff` cfbc0ad2f652f88bf6479d11e348668f (only KMAX replaces 52 at L18/L25, plus a header comment); tm5's `theory5/T6BIAS_res_check/match_mse.py` 881c13e96dda34f8cc8e27fba3a8a17d: MATCH note L8, L11.
  - inputs mse_s5_a1.json a0bf2041cd0c170d2de88d482634c52c, mse_s6_a1.json 18d2a1a16840bfcb454a011b365f0909 (= RUNS L387/388): MATCH L12.
  - out_k100.txt 0b3e080bc13a31e15ce683832ab53b61, out_k52.txt 9846b8a3c436917cf6f75a1a42acd537: MATCH L13.
  - out_k52 last 4 lines = tm5's match_mse_out.txt (53a3a2bfd92840075fc0c464a5d23f56) L1–4 digit for digit; = RUNS L489 (+0.13075 SE 0.00226; +0.07446 SE 0.03954): MATCH L14, L24 (margin +0.10202 → "+0.102").
  - k ≤ 100 table, out_k100.txt: matched median d −0.0171 / −0.04327, mean −0.03019, SE 0.01308, two-sided −0.19641 (L9); matched S-wtd +0.00722 / −0.01589, mean −0.00433, SE 0.01155 (L8, L6); as-note −0.01296 / −0.0365, mean −0.02473, SE 0.01177 (L7): MATCH note L20–22.
  - m_med −0.00624 / −0.00724, SE 0.00050; blw_med −0.02335 / −0.0505 (out_k100 L1–4): MATCH L15, L23.
  - logged bias_lw: bso_OH1_v4_mse/summary_v4.txt (c356eea40f7d259b421d5666f96d33e0) L34 "median -0.02395", L124 "median -0.0648": MATCH L3, L15. Ratios: s5 0.02335/0.02395 = 0.975 ("2.5%"), s6 0.0505/0.0648 = 0.779 ("22% smaller"): MATCH.
  - MISS-ROUTED line (L28) values rounded from the same lines: MATCH.
  - Fact search verdict: MEASURED (the note is the measurement; nothing in knowledge/ answered it before; the k ≤ 52 rows are cited, not re-measured).
- The s6 gap (−0.0505 recomputed vs −0.0648 logged): labelled "unexplained here … not used to decide" (L15) and "Open, labelled" (L30), with both values and sources. Strictly d at s6 IS computed from the script's −0.0505 (am4's own active note L75 says the same). Does the decision depend on it? Substituting the logged value shifts d_s6 by −0.0143: matched median d −0.0171 / −0.0576, mean −0.0373, SE 0.0202 at dof 1, two-sided margin ≈ −0.295 vs 0.003: still not resolved, routing unchanged. So WORDING, not STRUCTURAL.
- R-H0b+: N/A (no design estimator; no reader).
- R-H2: PASS (no R quantity). R-H11: PASS (2 seeds, dof 1, preliminary, single problem stated L17). R-H14: PASS (each revision changed the test; L35). R-S1: PASS. R-S2: see K-T7.
- Earlier K-T1–K-T5: superseded by this result note (rev 1/1.1 withdrawn); K-T1 (call d not bias_lw) is respected here (L17 "d = bias_lw − m"); K-T4 label present (L17); K-T5 DECISION line present (L4).
- WORDING (non-blocking):
  - K-T6: L15/L30 say the s6 gap is "not used to decide", but d_s6 uses the script's −0.0505; say so, and add that with the logged −0.0648 the decisive row stays unresolved (mean −0.0373, SE 0.0202, margin ≈ −0.295).
  - K-T7: L25 "m is 15–27% of bias_lw's size" is 14–27% (0.00724/0.0505 = 14.3%; 0.00624/0.02335 = 26.7%); say against which bias_lw (recomputed).
  - K-T8: L13 "Both exit 0": no exit file in check_k100/; cite where the exit status is recorded, or drop it.
- Standing trigger: the s6 reproduction gap is an unexplained difference between a recomputation and a logged estimator readout, with no WHY-OPEN or test (T6BIAS_theory.md, T6BIASMSE notes, active/inbox searched). It does not bear on a design now (DECISION: no reader), so it is reported to the active master, not filed.
- RUNS row: none existed for this CPU check; written at knowledge/RUNS.md (t6biasmse_check_k100).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1844_active-admin_T6BIASMSE-result.md | the s6 gap is unexplained here and is labelled, not used to decide.
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).
R-H0b: MEASURED
SIGN gate=T6BIASMSE role=knowledge rule=R-H0b verdict=MEASURED by=knowledge_admin:km3 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H0b
ROW: PASS
SIGN gate=T6BIASMSE role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H0p,R-H0b,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
