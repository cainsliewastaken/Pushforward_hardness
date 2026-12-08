# Theory accounts of measured results [open: interpretations, not theorems]

Theory admin, 2026-11-29. Each account says which statement of BEST_STEP or `DESIGN.md` bears on a result, and what the statement predicts. Each account is **[open]** until a validated prediction holds.

The results are facts with their labels (preliminary unless stated). Numbers are from the cited logs.

**Scope (theory admin t6, 2026-11-29; `$SCRATCH/hn_logs/held/theory_admin6/RULINGS.md` Part D items 9–14).** BEST_STEP §8 (line 191) lists as not proved: "Anything about more than one step or about the final loss." Where an account below explains an end loss, a per-flop outcome over training, or a mechanism over many steps, that part is a **facts-based model, not theory**, and is marked so. Theory statements cited inside it (Theorems 5, 9, 10, 12; DESIGN O1–O5) are one-step statements about one state; they do not by themselves predict the end of a run. Predictions of end loss are facts-based predictions; their misses are not theory misses.

**Merged from:**
- `inbox/merged/2026-11-29_theory-admin_accounts-A2-A3-A5.md` (accounts 1–3);
- the theory admin's after-run notes in `$SCRATCH/hn_logs/held/theory_admin3/` (accounts 4–5);
- `inbox/merged/2026-11-29_1600_theory-admin5_corrections-knowledge-flags.md` (theory admin instance 5; corrections C1–C4 in (2), (4), (7), from the knowledge admin's verified flags `$SCRATCH/hn_logs/held/knowledge_admin4/FLAGS_2026-11-29.md`).

## (1) A3: SOAP is ahead of Adam per step; on CE Adam is ahead per flop; on MSE SOAP is ahead (AF3, AF4)
- **Account [facts-based model, not theory; §8 line 191].** BEST_STEP decides one step, not training (§8). The per-step lead is read as an operator effect: SOAP's Kronecker eigenbasis is a closer stand-in for the Gauss–Newton operator than a diagonal (DESIGN O1–O3). SOAP costs about 1.38× Adam per step.
  - **On CE**, late steps are limited by information. With batch 32, the batch best step follows conditional means. Theorem 12 shrinks noisy modes in its affine (m = 1) form, which is exact only under its hypothesis (squared error). For cross-entropy the per-mode form is not proved (BEST_STEP §8 line 189). A better operator on a noisy gradient gains less than its cost.
  - **On MSE**, the residual is ill-conditioned across kernel modes. Errors cost in proportion to the eigenvalue (DESIGN O3 [truncation: order 1, kernel at θ, R dropped]), so the operator matters more.
- **Status.** [open]. The theory gives no prediction of per-flop outcomes over training (§8 line 191). The prediction was a facts-based prediction resting on weak facts, and its miss is a miss of that prediction, not of the theory. (Corrected by t6: the earlier text called it "R-H2b cause (1), not a theory gap".)
- **Consistent with:** A1 stage 3 (P2) on CE, with information about 0.95 of the order-averaged one-step split at θ_150 and θ_500 (1 seed, preliminary).

## (2) A5: line-optimal tail steps raise the end loss (F16, F17)
- **Account [facts-based model, not theory; §8 line 191].** The line optimum is a one-step quantity (Theorems 5 and 9 at fixed $\mathcal I$). The end loss involves every later step (§8).
  - SOAP's direction carries batch noise. Scaling it scales signal and noise together. The noise deposited in the weights accumulates, and the decay of the schedule is what damps it.
  - Fresh sequences that inform only the scale cannot remove the direction's noise.
- **Status.** [open]. R-H2b cause (1): a one-step truncation was used for a multi-step quantity.
- **Admissible seeds** (correction C1, 2026-11-29): 5 and 7 only (Δ −0.0046 and −0.0057 × floor). Seed 6 is not admissible (F17: FRESH SETS OVERLAP 6, exit 4). The merged source's "on all 3 seeds" is superseded; its P7 (Δ positive on at least 2 seeds) stays missed.
- **What it suggests (a design hypothesis, not a theory consequence for the end loss):** minimise the expected objective given the batch (Theorem 9), with the conditional mean of Theorem 13 (the infinite series in the moments) in place of the raw batch residual. The per-mode form $\bar e_k=m_k+\chi_k(\hat e_k-m_k)$ (Theorem 12) is that series' m = 1 truncation, exact only under Theorem 12's hypothesis (squared error). Whether this lowers the end loss is not decided by the theory (§8).

## (3) A2: leaving the root-test estimate of R does not separate SOAP's MSE stalls (F15)
- **Account.** R bounds where the best step is sought (Theorem 5). No theorem says that a step outside R raises the loss. The stall is a multi-step plateau (§8).
  - Fine and failing runs are both far outside the estimate at almost every step. The estimator is also not validated at $m\gg1$.
- **Status.** [open]. The prediction (branch C at 20%, with B the most likely) held in its mixed outcome.
- **For designs:** the step's cap is the edge of R (BEST_STEP §0 line 9: "The only cap is the edge of $R$"; ESTIMATORS E10). An estimate of R too inaccurate for a decision is replaced by a better estimate (R-H2a), never by dropping the cap. A truncated series stands in for the loss only inside the radius (ESTIMATORS E7). (Corrected by theory admin t6, 2026-11-29, RULINGS Part D item 11: the earlier line "do not cap steps at an estimate of R. R matters where a truncated series stands in for the loss" contradicted the cap ruling and E10 item 1.)

## (4) OH1-r3 step 1: the per-direction clipped gain made the design worse than v2 (CE, 3 seeds; diagnostics at seed 5)
- **Account.** The gain estimator `gain=pi1` is a stand-in for M3's χ: one reading per direction per step, clipped at 0 (ESTIMATORS E3).
  - Under E3's Gaussian illustration [model], a true gain of 0 would make the step follow batch noise with effective weight about 0.48–0.64 (E3 table, w column). The true χ along OH1 is not known (below), so this is a model reading, not a measurement of the effect.
  - Noise in the direction lowers O4's $\eta^*$, because noise adds to $u^\top Gu$ and not to $\bar g\cdot u$. The measured η was 3–10× below v2's from step 50.
  - The descent slowed once the signal stopped dominating [facts-based model of a multi-step outcome, not theory; §8 line 191].
- **Status.** [open], with the diagnostic held in direction:
  - pooled gain 1.3741 against pi1's 1.4971 and v2's 1.3320 (seed 5);
  - reading the scale on separate sequences changed nothing (1.4987);
  - the cap was ruled out by the per-step curves.
- **The remaining gap** [RETIRED 2026-12-01: the M4-decay reading; text kept for the record; see the re-assessment below] (pool +0.04 against v2's fixed 0.1, opening after step 100; an end-loss gap, so this reading is a facts-based model, not theory) is consistent with DESIGN M4: the gain should decay as the prior sharpens. The pooled ratio stays at 0.15–0.27 (ESTIMATORS E4). [open: it is tested by control arm 3 of the OH1-r3 main run.] (Citation correction, theory_admin:tm, 2026-11-30: the OH1-r3 main run is superseded and its RUN lines are not to be run (STATUS.json, direction OH1, `next`); the test moved to OH1 v4's CE runs, `../active/inbox/2026-11-30_OH1-v4-rev3.1.md`, scored in `../active/gates/notes/OH1v4_theory.md`. Their bearing on this account is a pending re-assessment, not made here.) [Re-assessed 2026-12-01, below.]
- **Re-assessment of "the remaining gap" (theory_admin:tm5, expert fork theory2, 2026-12-01; follow-up request #8 of `../active/inbox/2026-12-01_1301_theory-admin_followup-requests.md`; to be checked by a separate theory fork, charter §9).** Result: **the M4-decay reading above is retired.** The step-1 account and its diagnostics above are unchanged, and the account stays [open]. Inputs, all facts with their labels, read in the gate notes at HEAD 6f4cf25:
  1. *The predictable pooled gain levels off and does not decay like 1/t* [fact, 3 seeds, CE, preliminary]. OH1 v4 arm 1 (gain=ppool, the windowed predictable estimator of MEMORY_GAIN Thm 3/Thm 5) has a late (k > 300) energy-weighted gain median of 0.0955 / 0.120 / 0.0949 at seeds 5/6/7 (`../active/gates/notes/OH1v4_theory.md` L219, L228, L231). By phase (k ≤ 100 / 100–300 / > 300) the medians are 0.327/0.502/0.406, 0.138/0.186/0.150 and 0.096/0.120/0.095 (OH1v4_theory.md L253). That is DESIGN M4's second case (q > 0, the gain levels off), not its first case (q = 0, decay like 1/t). M4 [exact for the scalar recursion] allows both cases, so it gives no prediction that the gain "should decay" on this bench.
  2. *The end-loss gap does not appear with the predictable pool* [fact-based, 3 seeds, §8 L191]. Paired arm 1 − arm 2 (fixed 0.1) end/floor at seeds 5/6/7 is −0.0229 / +0.0333 / +0.0026: mean +0.0043, paired SE 0.016 (2 dof), branch (b), a tie (OH1v4_theory.md L233). Arm 9's +0.04 is not reproduced by ppool.
  3. *The per-step pool, the estimator family arm 9 used, still trails* [fact, 1 seed]. OH1 v4 arm 3 (gain=pool, per-step, two-halves noise reading) at CE seed 5 has end/floor 1.3681 against arm 1's 1.3359 (a1 − a3 = −0.0322) and a late gain median of 0.119 against 0.096 (OH1v4_theory.md L225, L226). Confound: arm 3 uses the two-halves noise reading and arm 1 the 31-dof xsep reading (summary_v4.txt L50). This is consistent with the per-step pool's clip floor (MEMORY_GAIN Prop. 6: clip bias ≤ ½√v_pool for the per-step pool, ≤ ½√(v_pool/T) for the T-step window, so time-averaging lowers the floor by √T, it does not remove it; P3's misses routed there, `../active/gates/notes/P3_theory.md` L162). It is a facts-based reading, 1 seed and not validated, of why arm 9's pooled ratio stayed at 0.15–0.27. It does not replace "a gain that should decay".
  4. *At a shared prior a larger per-step gain is better, not a smaller one* [fact, 1 seed, 8 batches per state, preliminary]. BESTGAIN rev 1.5 at arm 1's CE states k = 60/100/300: the derived ĝ beats 0.1 at all three (J̄(ĝ) − J̄(0.1) = −0.00792 SE 0.00076, −0.00304 SE 0.00066, −0.000132 SE 2.6e-5; resolved), and the per-step best gain sits at the grid top g = 1, censored (`../active/gates/notes/BESTGAIN_theory.md` L388, L416). So no per-step reading supports "the gain should be smaller late". The knowledge readout caution (BESTGAIN_theory.md L404–L429) is applied here: "J̄(0.1) ≥ 0" is not used, since its SE was not saved. What is resolved is that the carried prior points uphill on fresh data at k = 60 and k = 100 (η̂*(u(0)) < 0, mean/SE −2.6 and −6.3), but not at k = 300.
  5. *Why the fixed 0.1 is not beaten on the arms' own trajectories* is open. It is routed per-step-first to the prior m⁻ each arm carries (estimator): WHY-OPEN at BESTGAIN_theory.md L429 (the last line for bestgain_grid_ce) and `../active/gates/notes/OHCE_theory.md` L228–L229 (the last lines; L222–L223 superseded), TEST in the request `../active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md`, contracted as BGPRIOR (rev 3, `../active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md`, theory row BLOCK on M7 with M1–M6 met, BGPRIOR_theory.md L131; rev 4 `../active/inbox/2026-12-01_1330_active-admin-am4_BGPRIOR-rev4.md` filed, not yet audited at this check). The early k = 100 advantage of the fixed gain, resolved at 3 seeds, closes by k = 600 (OHCE_theory.md L195–L198). The CE estimator's bias is negative per T6BIAS and is not the cause (`../active/gates/notes/T6BIAS_theory.md` L272, L279; §9 check fork: the earlier citation OH1v4_theory.md L267 is about the paired reads, not the bias).
  6. *TF32 judgement:* it does not bear on these inputs. bso.py (OH1-r3, arm 9) and oh1.py (OH1 v4) build their pools at the default flag, as their references did, and the BESTGAIN replays reproduced the OH1 v4 trajectories exactly (`../active/gates/notes/TF32POOL_code.md` L51, L108, L123, L128).
  - **What replaces the reading:** arm 9's late gap is attributed, as a facts-based hypothesis (1 seed, unvalidated), to the per-step pool's estimator floor (item 3). The question it pointed to, why a fixed gain matches a derived one on its own trajectory, is the open prior-m⁻ question of item 5, with its test owned by BGPRIOR. No M4-based statement is used.
  - Consistency for the MEMORY_GAIN maintainer (not edited here): MEMORY_GAIN.md L265 ("arm 9's late 0.15–0.27, and its 0.04 gap to v2, are not attributed") can cite item 3 as a facts-based, unvalidated attribution.
- **Measurements added (correction C3, 2026-11-29; knowledge FLAG-3, FLAG-4):**
  - The OH1 v3 rev 3 prediction "pi1 against const: 0 ± 0.02 (not measured with jvp ...)" (`held/oh1/v3/dbg/CONTRACT_rev3.md:138`) scored: like-for-like 100-step debug +0.1406 (`dbg_oh1_gpu1/log.txt:13, 23`; CE seed 5, eta=line), missed by 7× its band. Its basis "not measured with jvp" was false (pi1 jvp debugs 1.8875, 1.8432). This was an end-loss prediction, so a facts-based prediction (the theory decides no end loss, §8 line 191); it missed on a false fact (an R-H0b failure of its basis), not as a theory miss.
  - pi1's mean χ̂ 0.41–0.58 along OH1-r3 is 2–10× above F5's pooled gain along SOAP (CE 0.02: 0.046–0.224) and above E3's χ = 0 single-reading value 0.36 (1 dof). The true χ along OH1 is not known, so this alone does not measure the effect of pi1's averaging (P3 item 1). It is the R-H0b+ comparison no gate made.
  - Arm 9 (gain=pool): run mean χ 0.172 over 60 logged steps (min 0.033, max 0.367); χ 0.27 at k = 100. The prediction "0.1–0.25 ... at k=100" (`held/theory_admin3/oh1r3_miss.md:66`) held on the run mean and missed at k = 100 by 0.02.
  - The four step-1 runs that failed the end-of-run provenance check (`bso_OH1_v3_ce/failed_provchange_1506/ce_s5_a{1,2,7,8}.json`) finished, with ends 1.4971 / 1.4933 / 1.4944 / 1.4977, equal to the _r2 reruns (correction C4). They are measurements with a provenance flag, not "no measurement"; rescored in `../active/gates/notes/OH1r3_theory.md`.

## (5) A1 stage 3 (P2): the operator effect at CE θ_150 is small because the region estimate binds (edge membership undetermined at K = 24/32) and one corner is not the operator
- **Label (theory admin t6, 2026-11-29, R-H2):** "the region" in this account is the root-test estimate {ρ̂₃₂ > 1}. At F20's corners its 24→32 change is 5.0–11.8% (account (7)), so whether the corners are on the edge of R is undetermined at K = 24/32. The account explains the small operator effect by the estimate binding, not by R. P5 (the split on MSE) builds on this account.
- **Account.**
  - At θ_150, three of the four corners sit on the edge of the root-test estimate of R, so they compare rays inside a region (ESTIMATORS E8).
  - The corner −G⁺m was not a G⁺ solve (CG residual 3.41 after 250 iterations): a stand-in.
  - At θ_500, where the full-data SOAP corner is inside the region, the operator effect shows (+0.006).
- **Status.** [open]. The memory share was predicted at 0.80 (0.60–0.95) and measured at 0.954 (nats reading), a narrow miss. The miss came from those two causes, not from a theory gap.

## Run scoring for tasks without a gate note (SWARM_SETUP §2b, R-H2b0; theory admin 3, 2026-11-29)

### OH1 v2 (task OH1, contract `active/inbox/merged/2026-11-29_worker_OH1-revive-v2.md`)
- No theory prediction was written: the theory column of the contract's prediction slots is empty.
- The worker's guesses for CE seed 5 were 1.34–1.38 for arms 1–3, 1.33–1.37 for arm 4, and a per-flop win "unlikely".
- Runs with no prediction score as missed: the duty to predict before the run (R-H8) was not met.
- **Scope (t6, 2026-11-29):** these lines score end losses and per-flop outcomes. The theory decides no end loss (BEST_STEP §8 line 191), so a prediction owed here is one labelled as resting on facts (R-H8: "Where it rests on facts instead, it says so and why the theory does not decide it"), and a miss is not a theory miss.
- Values are end/floor from `$SCRATCH/hn_logs/bso_OH1_v2_*/*.json`.

SCORED: oh1_v2 (CE s5 arm 1, jvp capped) | worker 1.34–1.38 | 1.3321 | missed | below the guess; no theory prediction
SCORED: oh1_v2 (CE s5 arm 2) | worker 1.34–1.38 | 1.3863 | missed | above the guess; no theory prediction
SCORED: oh1_v2 (CE s5 arm 3, line k=2) | worker 1.34–1.38 | 1.3309 | missed | below the guess; no theory prediction
SCORED: oh1_v2 (CE s5 arm 4) | worker 1.33–1.37 | 1.3712 | held | at the guess's edge, at its 2-decimal precision
SCORED: oh1_v2 (per-flop win) | worker "unlikely" | no arm reached SOAP's end with fewer flops (2.9–4.0x SOAP's flops on CE) | held |
SCORED: oh1_v2_s6 | none | no measurement (provenance) | missed | exit 1, broken first attempt
SCORED: oh1_v2_s7 | none | no measurement (provenance) | missed | exit 1, broken first attempt
SCORED: oh1_v2_s6_r2 | none | no measurement (provenance) | missed | exit 2, broken attempt
SCORED: oh1_v2_s7_r2 | none | no measurement (provenance) | missed | exit 2, broken attempt
SCORED: oh1_v2_ce_s6_r3 | none written | arms 1–4: 1.2900 / 1.3400 / 1.2964 / 1.3180 (SOAP 1.3168) | missed | no prediction (R-H8)
SCORED: oh1_v2_ce_s7_r3 | none written | arms 1–4: 1.3016 / 1.3455 / 1.3281 / 1.3371 (SOAP 1.3486) | missed | no prediction (R-H8)
SCORED: oh1_v2_mse_s5 | none written | arms 1–4: 5.288 / 10.175 / 4.3353 / 6.2797 (SOAP 12.3312) | missed | no prediction (R-H8)
SCORED: oh1_v2_mse_s6 | none written | arms 1–4: 7.5699 / 12.2223 / 3.6367 / 11.1753 (SOAP 9.2698) | missed | no prediction (R-H8)
SCORED: oh1_v2_mse_s7 | none written | arms 1–4: 5.6717 / 3.9863 / 4.9297 / 6.9086 (SOAP 11.0251) | missed | no prediction (R-H8)

### A1 stage 2 (run s2_full_r6, F19)
SCORED: s2_full_r6 | 23 items (stage-2 contract v3 §predictions) | 10 held, 4 missed, 9 not measurable (orders 2–3 never moved; orders 4–6 never ran; start (b) off) | missed | S2-6a/6c/7b: the reference and d_(1) are unconverged stall points, not the theory's minimiser; S2-9: the output-tail rate 0.429 held for its own object, and the transfer to the mean loss error did not (details in the scoring file)

## (6) Predictions scored after the fact (A1 stage 1b, A1 stage 2, A2, A3, A5) [R-H2b; theory admin 3, 2026-11-29]
Item by item: `$SCRATCH/hn_logs/held/theory_admin3/scoring_unscored.md`. It was written by a prediction auditor under the theory admin; I re-read the cited prediction lines and spot-checked the 24→32 values (lbmin m 0.8620 → 0.9698, +12.5%; zero +1.08%; pcg2 +6.0%).

| task | held | missed | not measurable | causes of the misses (R-H2b) |
|---|---|---|---|---|
| A1 stage 1b (reduced, F18) | 7 | 5 | 4 groups (v2, a region never run) | solver stalls (all four solves ended on 3 reverts), the root test's non-homogeneity, and a fact from another code path (F13's sign on D) |
| A1 stage 2 (F19) | 10 | 4 | 9 | the objects compared were stall points, not the theory's minimiser; one rate moved from the output tail to the mean loss error |
| A2 (F15) | 3 | 5 | 0 | the predictions were for Theorem 3's m and were scored against the root test (the restatement was never done); the root test was used far outside its validated range |
| A3 (AF3, AF4) | 3 parts | 2 parts | — | weak [W] bases |
| A5 (F16, F17) | 4 | 2 | 1 | a grid-capped F3 value used as a point estimate; a bias band with no derivation |

- **No miss is a theory gap.** Every one traces to a stand-in or solver, an estimator outside its range, an object that is not the theory's, or a weak fact. For A3 and A5 (end-loss and per-flop predictions) the theory decides nothing (§8 line 191): those were facts-based predictions, outside the theory's scope (t6, 2026-11-29).
- **Common lesson** (now rubric R-H8, ce0d9be): each prediction is made for the object the run computes, from the theory and the code's estimator, and restated when the object changes.

## (7) The "error 2–9%" label on F18/F19 is not supported at solver points [measured; label fix]
- **Where the range came from.** The 2–9% is the 24→32 drift of the root test at the seven stage-1a points (F10, F12). It was then carried onto every estimate as an error band.
- **What the solver points show.** At the six F18/F19 end points the change from order 24 to 32 is +1.08% to +12.50%. Only three of the six lie in 2–9%, and the lowest-L_D point (lbmin) has +12.5%.
- **The change is not homogeneous.** It shifts under the radial rescale (lbmin 10.2% → 12.5%), though exact homogeneity would leave it fixed. So it is not even a property of the direction.
- **The edge verdict depends on the order.** At lbmin, m is 0.970 at order 32 and 0.862 at order 24.
- **Right label** (for F18, F19 and any fact at solver or edge points):
  - "region = {ρ̂₃₂ > 1}, the root-test estimate of R at order 32 [truncation: finite K];
  - 24→32 change at these points +1.1% to +12.5% (measured), a self-consistency spread, not an error bound against R;
  - no error bound against R exists at these points".
- **Keep "2–9%" only where measured:** the stage-1a points, at ρ̂ ≈ 2.5, as the stage-1a self-consistency spread, not an error (owner, 2026-11-29: the 24→32 change is a spread; charter §2).
- **R-H2a consequence:** a decision needing about 10% precision on whether a point is on the edge cannot rest on order 32 alone near the edge. Report both orders, and where they disagree on edge membership, the verdict is "undetermined at K = 24/32".
- **The same holds at F20's corners** (correction C2, 2026-11-29; knowledge FLAG-6): their 24→32 changes are 5.0–11.8% (knowledge admin's measurement), and F18's lbmin point 12.5%. Contracts that label the root-test region "error 2–9%" at solver or edge points (P2 rev 5.2; A1 1b reduced v3) carry the corrected label above. The contract text belongs to the active admin.
- **This is a fact-label change, routed to the knowledge admin for F18/F19 (and F20).** theory/ only states the rule.

## (5, addendum) Why corner c is not a G⁺ solve [code-trace finding; spot-check pending; spot-checked 2026-12-01 (ESTIMATORS E9): reproduced in kind, m about 8% null-space at CE θ_150; numbers not to 2 digits]
SOAP's m has components along G's exact null directions at θ, which g_D does not have (ESTIMATORS E9). So CG on m does not converge, and corner c (F20, θ_150) is not −G_D⁺m. This changes F20's operator effect O through its c − a half, which comes from an unconverged iterate.
- **Fix before reuse (P5, and any rerun of F20):** project m onto range(G), or remove the null directions, before the CG solve.
- **For the knowledge admin:** F20's O at θ_150 is to be labelled "corner c not a G⁺ solve (null-space component of m)".
