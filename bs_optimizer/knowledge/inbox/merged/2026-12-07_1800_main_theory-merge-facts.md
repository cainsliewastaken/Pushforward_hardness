# Facts taken out of theory/ when it was merged into theory/THEORY.md (2026-12-07)

**MERGED (knowledge, 2026-12-08):** where each block went. ACCOUNTS (1) → AF3, AF4 (scoring; account in theory/THEORY.md §10.10 item 1); (2) → F16, F17 (scoring, admissible seeds; account §10.10 item 2); (3) → F15 (scoring; account §10.10 item 3); (4) → DF42, DF46, DF47, DF48, DF1, DF25 (numbers already held; added: DF46 v2 1.3320/1.3321 note, DF48 C3/C4 measurements and pi1 χ̂ range reconciliation; account §10.10 item 4); (5) and (5, addendum) → F20 (scoring, labels), F23 (new: E9 spot-check); Run scoring OH1 v2 → DF50 (CE), DF49 (MSE); A1 stage 2 scoring → F19; (6) → F15, F16, F17, F18, F19, AF3, AF4 (rule in §10.10 item 7); (7) → F18, F19, F20 labels (rule in §10.10 item 6, KG3); H1 §4 predictions for the 1a points → not a measurement, no fact (theory/history/H1_removable_sources_before_merge_2026-12-07.md L205-225; its ρ̂ inputs are F10/F12's); DESIGN L5 → F6; DESIGN L209 → F21 (text in §10.7); ESTIMATORS E2 → DF47; E3 → DF48; E5 → DF43; E6 → DF23 (MSE), DF42 (CE); E8 → F20; E9 → F23 (new); MEMORY_GAIN Prop. 2 → DF48, DF47, DF46, DF45; Prop. 6 N_eff → DF42; §9 → DF30; §11.2 grid counts → DF1, DF2; §11.5 → DF24, DF2, DF1 (readings in §10.9); PERFLOP L10 → DF39, DF42; Prop. 2.4 → FL1; O2-a → DF23, DF42, F5, DF39; Prop. 3.4, Prop. 4.1 → counts, not measurements (THEORY.md Propositions 5.11a, 5.13a; FL1); Prop. 4.2 → F19; Prop. 4.4 → FL1, DF39, DF42, F21; §R1 → DF26, DF37 (text §10.9); §R2 → DF37, FL1 (text §10.8). DF38 entries 2, 6, 7, 8 updated.

Submitted by the main agent at the owner's request (owner, 2026-12-07: measured results are knowledge, not theory: "that is all supposed to be in knowledge right? none of this is theory"; "Install now").

Each block below is copied verbatim from the theory file named, at commit fbf8ae0 (the files are now in `theory/history/*_before_merge_2026-12-07.md`, same line numbers). Nothing here was re-measured. For the knowledge admin: merge each fact into the right knowledge file with its labels, and reconcile where the theory files disagreed with each other, e.g. pi1's mean chi-hat along OH1-r3 is given as 0.44-0.49 (ESTIMATORS E3), 0.41-0.58 (ACCOUNTS (4), MEMORY_GAIN Prop. 2) and 0.45-0.52 (RUNS.md, as cited in MEMORY_GAIN).

## ACCOUNTS lines 1-122: whole file (accounts of measured results and run scoring)

# Theory accounts of measured results [open: interpretations, not theorems]

Each account says which statement of BEST_STEP or `DESIGN.md` bears on a result, and what the statement predicts. Each account is **[open]** until a validated prediction holds.

The results are facts with their labels (preliminary unless stated). Numbers are from the cited logs.

**Scope.** BEST_STEP §8 (line 191) lists as not proved: "Anything about more than one step or about the final loss." Where an account below explains an end loss, a per-flop outcome over training, or a mechanism over many steps, that part is a **facts-based model, not theory**, and is marked so. Theory statements cited inside it (Theorems 5, 9, 10, 12; DESIGN O1–O5) are one-step statements about one state; they do not by themselves predict the end of a run. Predictions of end loss are facts-based predictions; their misses are not theory misses.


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
- **Re-assessment of "the remaining gap" (to be checked by a separate theory fork).** Result: **the earlier M4-decay reading is retired** (its text is in `history/`). The step-1 account and its diagnostics above are unchanged, and the account stays [open]. Inputs, all facts with their labels, read in the gate notes at HEAD 6f4cf25:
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
- **Label:** "the region" in this account is the root-test estimate {ρ̂₃₂ > 1}. At F20's corners its 24→32 change is 5.0–11.8% (account (7)), so whether the corners are on the edge of R is undetermined at K = 24/32. The account explains the small operator effect by the estimate binding, not by R. P5 (the split on MSE) builds on this account.
- **Account.**
  - At θ_150, three of the four corners sit on the edge of the root-test estimate of R, so they compare rays inside a region (ESTIMATORS E8).
  - The corner −G⁺m was not a G⁺ solve (CG residual 3.41 after 250 iterations): a stand-in.
  - At θ_500, where the full-data SOAP corner is inside the region, the operator effect shows (+0.006).
- **Status.** [open]. The memory share was predicted at 0.80 (0.60–0.95) and measured at 0.954 (nats reading), a narrow miss. The miss came from those two causes, not from a theory gap.

## Run scoring for tasks without a gate note (SWARM_SETUP §2b, R-H2b0)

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

## (6) Predictions scored after the fact (A1 stage 1b, A1 stage 2, A2, A3, A5) [R-H2b]
Item by item, with the cited prediction lines re-read and a spot-check of the 24→32 values (lbmin m 0.8620 → 0.9698, +12.5%; zero +1.08%; pcg2 +6.0%).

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


## H1_removable_sources lines 205-225: §4 predictions for the 1a points

**Predictions for the 1a points** (blind; 1 seed, 1 state, preliminary). The 1a values are root-test estimates, read from the pinned 1a `results.json` at run time and quoted here from F10/F12 and run.log lines 31–42.
- The rows are the 1a points.
- The columns are the 1a estimate at orders 24/32; the regime; $\hat\rho_{24}$ and $\hat\rho_{32}$ divided by their Lemma E0 factors; the predicted $1/\hat m$; and the predicted ratio $(1/\hat m)/(1/m)$.

| Point | 1a $\hat\rho$ 24 / 32 | Regime | ÷ E0 factor (24 / 32) | $1/\hat m$ | $(1/\hat m)/(1/m)$ |
|---|---|---|---|---|---|
| $d_{\rm SOAP}$ on $D$ | 2.560 / 2.447 | decaying | 2.438 / 2.371 | 2.35 (2.22–2.42) | 1.000 (75%); otherwise ≤1.05 |
| $d_{\rm SOAP}$ on $F$ | 2.618 / 2.451 | decaying | 2.493 / 2.375 | 2.35 (2.22–2.42) | same |
| pcg2 start | 0.8389 / 0.8394 | growing | 0.815 / 0.821 | 0.815 (0.79–0.83) | same |
| `lbmin` start | 1.0125 / 0.9184 | growing | 0.984 / 0.899 | 0.89 (0.84–0.92) | same |
| check-1 points (3) | 0.207–0.210 / 0.201–0.204 | growing | 0.201–0.204 / 0.197–0.200 | 0.197 (0.19–0.20) | same |

- **How the central values follow.** Where the two orders disagree after correction, more than one term contributes. $\hat\rho_K$ then decreases toward $\rho$ (log-convexity of the envelope), so the order-32 corrected value is an upper bound, and the central value is placed slightly below it.
- **Ratio 1.000:** a created LNf zero lies generically inward of its pole, by near-antipodality of the pair. Theorem 3's disc then contains it as well, and the same zero attains both $m$ and $\hat m$. This corrects v2's median 1.03, as the theory admin found.
- **Attaining source at $d_{\rm SOAP}$:** an LNf zero created next to a tanh1 pole (80%), another created LNf zero (12%), an inner LN (8%).
- **Darboux predicted against saved:**
  - at order 32, within 3% at $d_{\rm SOAP}$ (60%) and within 1% (30%);
  - order 24 worse than order 32 at most points (70%, a4);
  - pcg2 within 3% (65%);
  - `lbmin` and the check-1 points within 5% (60%);
  - "meaningful" (dropped-share bound below 0.1) at $d_{\rm SOAP}$ for $k\ge16$ (60%).

## DESIGN lines 5-5: status header: knowledge F6

> - Measured facts: knowledge F6 shows that a diagonal-in-basis truncation (O1–O4 with $\tilde G$ diagonal) fails to predict SOAP's decrease at the state measured, while the full Gauss–Newton quadratic passes.

## DESIGN lines 209-209: §8 radius on the batch: F21 scope note

- **Radius on the batch.** $R$ involves every data point. The code evaluates the sources on the batch only, which can only overstate the radius **[batch estimate]**. With streaming data, the population's $R$ is not available to any step. (Scope note, from knowledge F21 / `../active/gates/notes/P1_theory.md` SCORED: P1_rough_direction: as estimates, the batch-only root test exceeded the order-32 pool-and-batch reference by more than 2× at 13 of 40 MSE points, up to 75.84× (k32), and at none on CE (1 seed, preliminary); 12 of the 13 along the order-1 GN direction at early states (k = 10, 50, 150); along SOAP's step 1 of 20, max 4.53×; on MSE it is outside the owner's factor-2 tolerance, and OH1 v4's MSE leg is signed to cap at a held-out pool instead (not yet run).)

## ESTIMATORS lines 25-25: E2 fact

- **Fact, not theory:** at CE, seed 5, OH1-r3 arm 10 against arm 1, this changed the end loss by less than the run noise (1.4987 against 1.4971; σ_r ≈ 0.003). The setting matters for the derivation; its numerical effect was small there.

## ESTIMATORS lines 49-49: E3 measured mean

- **[open]** The bias after the code's time-averaging (`bso.pi1_update`, level-2 gain with a kurtosis rule) is not derived. The measured mean χ̂ along OH1-r3 was 0.44–0.49 (fact, 3 seeds, preliminary).

## ESTIMATORS lines 60-60: E5 scope note

  - Scope note (from `../active/gates/notes/P7_theory.md` SCORED: p7_item3_shape, p7_item3_r): a first measurement of the seen-against-fresh gap, as one-step decreases at CE θ_500 for K = 8–32 seen batches: about 0.4–0.5 of E6's fresh-law curve at r ≈ 12 [truncation: E6], at θ_500 only; measured directly, seen I_32 ÷ fresh full-data corner b = 0.39 (θ_500) and 0.72 (θ_150) (1 seed, CE, preliminary). The size stays [open] as a statement.

## ESTIMATORS lines 65-70: E6 saved-data readings

- **What the isotropy is used for, and what saved data says**.
  - [truncation: order 1, oracle O4 scale with the true ḡ, P̃ fixed (predictable), ratio of expectations in place of the expectation of the ratio] With u = −P̃(ḡ + ξ̄_K), E ξ̄_K = 0, Cov ξ̄_K = Σ/K: E(ḡ·u)² = (ḡᵀP̃ḡ)² + ḡᵀP̃ΣP̃ḡ/K and E uᵀGu = ḡᵀP̃GP̃ḡ + tr(P̃GP̃Σ)/K. So the decrease is C(1 + s/K)/(1 + r/K), with C = (ḡᵀP̃ḡ)²/(2ḡᵀP̃GP̃ḡ), r = tr(WΣ)/(ḡᵀWḡ) for W = P̃GP̃, and s = ḡᵀP̃ΣP̃ḡ/(ḡᵀP̃ḡ)². E6's C/(1 + r/K) is the case s ≪ r. The isotropy is what makes s small: the noise's projection on the one signal direction is a small share of its trace. r itself needs no isotropy; it is a W-weighted ratio.
  - [fact, plug-in estimates, seed 5 (CE also seed 6), preliminary] A single noise share of the innovation for all directions (Σ ∝ S, S = P + Σ, so that tr(WΣ)/tr(WS) is the same for every W) is contradicted by saved data. This is a different hypothesis from E6's isotropy above (s ≪ r): R_W compares the reading noise with the innovation (prior error + noise), while E6's r compares it with the signal ḡḡᵀ, so these data do not decide s against r (§9 check fork, 2026-12-01: label corrected from "noise-to-signal ratio"):
    - MSE, MSEgap arm B states k = 60, 100, 300 (`$SCRATCH/hn_logs/held/masters/theory5/gaincheck/`, RESULT.md md5 e0406457…, gaincheck_out.txt md5 1e167545…; one-step readings, diagonal in SOAP's basis, λ̂ for G): R_W = 1 − g_W with W = G̃⁺ is 0.341 / 0.431 / 0.775, against R_I = 1 − g_I = 0.173 / 0.144 / 0.611. Per tensor, one-step g_I runs from −0.14 to 0.94 (gaincheck_out.txt; §9 check fork: was 0.93).
    - CE, OH1 v4 arm 1 (ppool) seeds 5 and 6, k > 300 (`$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s{5,6}_a1.json`, md5 9827064c… / 63248db7…; the per-tensor windowed sums Snu_bar, Ssig_bar): 1 − Ssig_bar/Snu_bar per tensor is 0.05–0.26 (s5) and 0.06–0.29 (s6), so the ratio (1 − g)/g varies about 2.5–20 across tensors (W = I by tensor block). [§9 check fork, 2026-12-01: per-tensor medians over k > 300, read from the json's steps_log gain lists (fields 4, 5 taken as Snu_bar, Ssig_bar; they reproduce the logged g at field 8), give 0.055–0.252 (s5) and 0.054–0.268 (s6), ratio about 3–18; the sibling's aggregation is not recorded, so its 2-digit ends are not reproduced. (1 − g)/g here is tr Σ/tr P per tensor, noise against prior error, not E6's r.]
  - So E6's scalar r is a W-weighted quantity, to be measured with the step's own W, and s against r is unmeasured [open]. Not in the saved data: any CE per-direction λ-weighted reading, G itself in place of λ̂, ḡ for s. The test request is PERFLOP O2-a.

## ESTIMATORS lines 82-82: E8 fact

- **Fact, not theory:** A1 stage 3 (P2), CE θ_150. Corners b, c and d were on the edge of the root-test estimate, and the operator effect there was 0.0011 against 0.0636 for information (1 seed, preliminary).

## ESTIMATORS lines 88-99: E9 code trace and spot-check

- **Code-trace finding** (`$SCRATCH/hn_logs/held/theory_admin3/codetrace_P1_P4_P5_P6.md`, a sub-auditor's measurement on the saved tensors; spot-check pending; spot-checked 2026-12-01, see the next bullet: reproduced qualitatively, its numbers not to 2 digits):
  - g_D and corner d are orthogonal to the network's exact null directions (the attention q/k and v/o symmetries, and the LayerNorm scale) to 1e-14;
  - m is not: a 2e-2 component;
  - corner c's CG iterate is 0.13 along them, 0.33 of it along the LayerNorm direction.
  - This accounts for corner c's residual growing from 1.05 to 3.41 (F20).
- **Spot-check** [fact: 1 seed, CE, one state θ_150, preliminary]. Script `$SCRATCH/hn_logs/held/admins/theory5/E9_spotcheck/e9_spotcheck.py` (md5 3abc803d2ff69b0819e7d8f63b4ddc9e), output `e9_spotcheck_output.txt` (md5 a1bc5c5ff38b34df78bf90c6e1cbbbd4); CPU, float64. Inputs: `bso_A1s1a_pilot/tensors/theta_150.pt` (9fd7c960…), F20's `bso_A1s3_r1/s150/tensors/` m (e7cdf71f…), g_D (5ce01f4c…), corner_c (afc8b1f3…), corner_d (fc4ac1ed…). The projector is the INSTALLED one, `bench/a1late.py` L323–L393 (`lin_proj`, `_sylv`, `make_project`, extracted verbatim by ast; a1late.py md5 479e1284…); `bench/d1_scale.py` L169–L233 is a copy with a `scale_term` switch, `bench/p7i2.py` L51, L245, L308 imports it.
  - Reproduced in kind: g_D and corner d lie in range(G) to rounding (q/k and v/o gauge residuals ≤ 1.3e-12 relative, cosine with the LayerNorm radial direction ≤ 1.3e-8, the projector removes ≤ 1.4e-8 of the norm); m does not (the projector removes 0.082 of ‖m‖; gauge residuals 0.22–0.35; LayerNorm cosine −0.021); corner c is mostly null-space (0.85 of its norm removed; LayerNorm cosine 0.22).
  - Not reproduced to 2 digits: the sub-auditor's "2e-2", "0.13" and "0.33" use normalisations its note does not record (its `held/P2/nullchk.py` computes only the LayerNorm and linear parts). Read the finding as: m carries a null-space part of about 8% of its norm at CE θ_150.
  - The removed parts are null directions of the outputs: output change per unit step along them 2.6e-9 (g_D) and 2.8e-5 (m), against 0.11 along m's kept part. The LayerNorm radial direction is null only up to LayerNorm's ε = 1e-6 (yardstick_seq.py), not exactly.
  - The installed `project` is 6 rounds of alternating projections [truncation: 6 rounds]; a second application removes a further 2.7e-3 of ‖P m‖, so it is idempotent to 3e-3, not to rounding.
  - Scope [exact, by inspection]: `lin_proj` also removes the mean of `hb` and of `head` over outputs (a logit shift). These are null directions of G for cross-entropy only (softmax is shift-invariant), not for squared error. Every installed caller is CE-only (a1late.py L52; p7i2.py YLOSS=ce; d1_scale.py L69–L70). An MSE use must drop those two terms first.
  - Not re-checked here: the residual growth 1.05 → 3.41 attributed above (F20).

## MEMORY_GAIN lines 141-144: Prop. 2 against the measurements

- **Against the measurements.** The logged pi1 mean χ̂ is flat from k = 10 to 600 (0.41–0.58 on arm 1, s5–s7; 0.43–0.49 on arm 10, s5; RUNS.md 0.45–0.52; all preliminary). That is what either stuck regime gives.
  - The knowledge admin's pi1-vs-pool contrast (arm 9 pool 0.033–0.367; F5 0.046–0.224) compares two estimators, not an estimator against the true χ.
  - Theorem 1(c) caps E χ̂ at P(same sign) (½ for symmetric halves at χ = 0). So values of 0.58 need one of: χ > 0 directions, sparse or asymmetric per-sequence contributions (sparse gives 0.53 at χ = 0), or the unweighted mean over tensors.
  - [open]: $\kappa_u$, the per-direction χ̂ quantiles and pi1's κ are not logged.

## MEMORY_GAIN lines 231-232: Prop. 6 N_eff note

- [open] $N_{\rm eff}$ is not logged. So arm 9's late 0.15–0.27, and its 0.04 gap to v2, are not attributed.
  - Scope note (from `../active/gates/notes/OH1v4_theory.md` SCORED: oh1v4_ce_a1_s5_Neff): $\hat N_{\rm eff}$ is now logged by OH1 v4 (gain=ppool, CE seed 5): late median 203 (q10 49, q90 923), a plug-in estimate, 1 seed, preliminary. The proposition is unchanged; arm 9's numbers remain unattributed (a different run).

## MEMORY_GAIN lines 326-351: §9 predictions scored

## 9. Predictions scored (rev 2) [record, not theory]

- **Item-1 table:** held only as an [illustration: Gaussian].
  - Distribution-free, w at χ = 0 is at least 1/k_a with halves, and at most 0.718 within batch.
  - The value depends on the law: sparse gives 0.34 / 0.32.
- **T ≳ 130:** Gaussian-dependent. The distribution-free sufficient values are 206 (31 dof) and 400 (halves).
- **Pooling forced:** held under M4 decay (Corollary 4).
- **Item 3:** held, and strengthened (Theorem 5).

**t5**
- **Unclipped w = χ:** held, exactly.
- **Unbounded variance:** holds when ν has a density at 0. With finite data the variance is finite but not bounded by moments.
- **O(1/T_avg) bias under a drift condition:** held at first order, for the predictable corrected estimator and any law with a finite 4th moment.
  - It does not hold for the clipped estimator at χ ≈ 0.
  - It needs the current reading excluded, a condition I added.
- **Per-direction T_avg longer than the refresh interval:** held.
- **A second dropped term, rotation or σ² drift:** missed on both named candidates. The term found is the estimation floor $v_{\rm pool}$.

**Proposer**
- **E χ̂ in 0.3–0.5:** not a distribution-free result. The bound is P(same sign). Four laws give 0.357–0.366 and the sparse law 0.526.
- **Pooling forced, and the pool exact:** held.
- **Second dropped term:** as for t5.

**Active admin.** "T ≳ 1/(1−χ)²" missed: T_min falls as χ grows.

**Knowledge admin's note.** Cited in §3.

## MEMORY_GAIN lines 469-472: §11.2 scope note: grid counts

  - *Scope note (to be checked by a separate theory fork, charter §9).* "g only picks the direction" holds for this subsection's object only: the oracle scale η*(u) (true x, exact G, signed, no cap), for which f(g) is invariant to the sign and length of u(g). The design's scale (§0: numerator −â₁ on the step's 32 xsep sequences, denominator uᵀĜu on the batch, two-sided cap at 0.999·ρ̂₃₂) is outside these assumptions in two ways, and both were present in BESTGAIN rev 1.5's grids (grid_{mse,ce}/grid_k*.json, info[g].es = per-batch scale before the cap; seed 5, 8 batches per state, preliminary):
    - **noise in the scale:** by §4 the realised Φ₁ gains +½(ε_F·u)²/uᵀGu, whose size depends on g through b = −G̃⁺ν, so g also sets a noise term, not only the direction. Measured size: the sign of the per-batch scale is mixed at 2/15, 3/15 and 6/15 gains (CE k = 60, 100, 300), i.e. the numerator's noise there is as large as its mean; 0/22 and 0/19 gains on MSE (k = 100, 300; no negative scale in 176 and 152 cells).
    - **the cap:** at cap-set cells the step length is rρ̂(û(g)), set by the radius along the direction (§3), so g sets the length too. Cap-set cells: MSE k=100 81/176, MSE k=300 0/152, CE k=60 23/120, CE k=100 0/120, CE k=300 0/120.
  - So the design's J̄(g) is §3's capped form with §4's noisy numerator (MSE k=100, CE k=60), or §4's uncapped noisy form (MSE k=300, CE k=100, 300). It is not §2's f. §2 stays exact for its own object. [exact for the statement of scope; the counts are facts, 1 seed, preliminary]

## MEMORY_GAIN lines 500-514: §11.5 sign reproduction and scope note

### 11.5. Sign reproduction [reading: facts, 1 seed, 1 batch per state, preliminary]
Facts (MSEgap_theory.md L858–872, msegap_B_s5, cap2=1, rcap 0.999, ashr 0): u_c (g = 0.10) − u1 (ppool) one-step real-loss difference: k=60 −1.0626 (both cap-set), k=100 −1.8044 (u_c cap-set, η 0.0475 vs η* 0.0773; u1 not cap-set, η = η* = 0.00751), k=300 +0.0156, k=500 +0.0093; radius 2.4–3.8× and η* 4–10× larger under g = 0.10 early. gaincheck: fixed-c g† 0.225 at k=300 [estimate]. Note the comparison is one batch per state, i.e. the realised objective j(g) of §3, with its kinks.
- **k=100 [reading CONTRADICTED at a shared prior, 2026-12-01; kept for the record; see the scope note at the end of this subsection]:** the derived-gain step is uncapped (η > 0, so cap2 = one-sided here) yet its scale is 10× smaller than the fixed-gain step's capped scale: f(g) at the large g is far below its value at g = 0.10 (noise in b inflates C and uᵀΣ_F u). The uncapped c(g) objective itself favours the small gain. This uses §2's per-realisation form and §4's exact numerator, not the plug-in, so tmB's C2 correction does not change it. Consistent with BG1′ with c(g) [qualitative].
- **k=60 [reading NOT SUPPORTED, 2026-12-01: its pair differs in m⁻; k=60 untested at a shared prior; see the scope note]:** both cap-set with η > 0; §3's cap mechanism (radius along û(g) 2.4–3.8× smaller at the derived gain) gives the shorter step [qualitative; the falling radius is a reading].
- **k=300, 500 [restated, conditional]:** both uncapped; the derived gain wins slightly. Under the PLUG-IN form only, the reading would need c/η*(a) ≳ 1.5–2. After C2 that condition is not the theory's: the second-moment form can by itself move the target by ~2× (tmB's illustration), so k=300/500 is compatible with BG1′ without any condition on c/η*(a) being established — [open: needs α, β, C and their second moments at the state, i.e. m⁻, signed ν, x and G products; M1 saves them].
- Net [CONTRADICTED for k=100, 2026-12-01; see the scope note below]: c(g) + the two-sided cap explains k=60 and k=100 qualitatively (per-realisation forms); k=300/500 is untested, now without a stated condition. Fixed-c g† cannot explain k=100 or k=300 (BESTGAIN S3; MSEgap L866–870). No quantitative J̄(g) computed here.
- **Scope note (follow-up request entry 2, active/inbox/2026-12-01_1301_theory-admin_followup-requests.md; to be checked by a separate theory fork, charter §9).** [facts: BESTGAIN rev 1.5, seed 5, 1 seed, 8 batches per state, F 2048, preliminary; order-1 parts as marked]
  - **What §11 says about the per-step best gain at a shared prior.** BG1′ (§1) defines g° as the minimiser of J̄_t(g) = E[J(θ_t + c(g)u(g)) | 𝓘_{t−1}] at ONE predictable prior m⁻. Only g varies. §2–§4 give its form (per-realisation optimum, second-moment quadratic, capped piecewise form, noisy numerator) and no location: "a closed form of g°" is not claimed (§6). So §11 makes no prediction of where g° lies on the bench. A comparison of two steps built on different priors is not a reading of J̄_t(g) at all.
  - **Which sentence the grids contradict.** The k=100 bullet's "The uncapped c(g) objective itself favours the small gain", and the Net line's "c(g) + the two-sided cap explains … k=100". msegap_B's u_c is the step of a separate shadow const memory, so u_c and u1 differ in m⁻ as well as in g (MSEgap_theory.md L855, L878). BESTGAIN rev 1.5 measures J̄(g) at the SHARED prior of this same MSE trajectory (replay exact, worst rel 0; BESTGAIN_theory.md L381) at the design's own scale and two-sided cap:
    - **MSE k=100:** argmin 0.62, bracket [0.595, 0.645], 2-SE union [0.52, 0.72], so unresolved. J̄(0.1) = −0.274, J̄(ĝ) = −0.932, J̄(0.62) = −1.006, J̄(1) = −0.751. J̄(ĝ) − J̄(0.1) = −0.658 (SE 0.065, crossed E12 (b), 7 dof): more gain is better, not the small gain. Cap-set cells 81/176, so this holds with the cap active (§3).
    - **MSE k=300:** g†_step in [0.45, 0.55], resolved. J̄(ĝ) − J̄(0.1) = −0.0171 (SE 0.0020). Cap-set cells 0/152. This is consistent with the k=300 bullet's "the derived gain wins slightly". That bullet's open part (α, β, C at the state) is not needed for the sign, which is now measured.
    - **CE (not in §11.5's MSE facts; for the same statement).** ĝ beats 0.1 at k=60, 100, 300: −0.00792 (SE 0.00076), −0.00304 (SE 0.00066), −0.000132 (SE 2.6e-5). The argmin is at the grid's top g = 1 at all three states, so the CE best gain is CENSORED at 1, not located (the grid ends at 1). The level J̄(0.1) = +5.3e-5 / +2.5e-4 / +1.5e-4 has no saved SE, so its sign is a READOUT, not a result (BESTGAIN_theory.md L419, readout caution 540c945).
  - **k=60 bullet.** No MSE k=60 state was gridded, so that bullet is not contradicted by measurement. It is also not supported: its pair differs in m⁻ in the same way, and the radius mechanism it cites (§3, "the radius falls", a reading) did not stop ĝ from beating 0.1 at k=100 with 81/176 cells cap-set. Its test is follow-up entry 1 (a k=60 save and grid, request to the active administrator).
  - **What replaces the reading.** The leading per-step candidate for the msegap_B / OH1 v4 MSE signs is the prior m⁻ each arm carries (estimator, not the gain target). It is [open] and tested by BGPRIOR (active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md → its contract; rev 3, md5 99d99ab2…, theory row BLOCK on M7 with M1–M6 met, BGPRIOR_theory.md L131; rev 4 filed 2026-12-01_1330, not yet audited at this check; corrected by the §9 check fork, 2026-12-01: it said "BLOCK at rev 2"). Nothing here is about more than one step or the end loss (BEST_STEP §8 L191).
  - **For citing contracts (D4, D6, DERIV S2).** Do not cite §11.5's k=100 or k=60 bullets, or its Net line, as the gain's per-step account. Cite this note's measured J̄(g) contrasts (preliminary, 1 seed) and §2–§4 for the form. §2's "g only picks the direction" does not describe the design's scale (scope note under §2).

## PERFLOP lines 10-10: reading rule: cap-binding counts

**Reading rule for every stage-1/2 quantity (ESTIMATORS E10).** Δ₁, I, O, X, b* and Lemma 2.0 drop R (R dropped, order 1, kernel at θ, L22). They are read as one-step decreases only at steps where the order-1 step is inside R and the cap does not bind; where it binds (OH1 v4 MSE: 77–93 of the first 99 steps; CE: 27 of 600, all k ≤ 100; facts, 1–2 seeds, preliminary) the step is the minimiser on [0, ρ(u)) (E10 item 2) and these formulas are properties of the model, not of the loss.

## PERFLOP lines 122-122: Prop. 2.4 cost

**Proposition 2.4 (the price of the noise reading) [exact for the estimator; cost is a fact, not theory].** The gain needs ς̂², from the spread of per-sequence gradients (ESTIMATORS E1, f = |B| − 1, unbiased) or from two halves (DESIGN M3a, f = 1). At χ ≈ 0, the estimator's sd at horizon T is √(2(1 + 1/f)/T) for any law with a finite 4th moment (MEMORY_GAIN Theorem 3(ii)), so f = 1 doubles the variance of the gain against f = 31 [exact at first order in T^{−1/2}]. Cost: the per-sequence pass is 3.0 F per step in OH1 v4 (FL1 §5, "perseq 3.0") on separate sequences; its cost against the 2× variance of halves (whose cost is one extra buffer, DESIGN M3a) is a flop trade the theory states but does not price at other scales [open: per-sequence gradient cost at LLM scale].

## PERFLOP lines 133-135: O2-a saved-data readings

- O2-a. r_k (or its pooled, W-weighted form R_W = tr(WΣ_ς)/tr(WS)) and A at saved states, both losses. **Not settled by a running task.** Partly measured: F5/ppool gains along SOAP and OH1 v4 (g ≈ 0.1 CE late, 0.3–0.4 MSE; g = P/S so r = (1 − g)/g pooled, preliminary, wrong weight W = I). The MSE gains (0.3–0.4) are the object of the open MSEgap miss and are not a reading of r on MSE until MSEgap is scored. ESTIMATORS E6's isotropy (s ≪ r) is [open], not measured; the different single-ratio hypothesis Σ ∝ S is contradicted by saved data (E6).
  - Settled from saved data [fact, plug-in, preliminary]: on MSE, R_W with W = G̃⁺ (λ̂, diagonal in SOAP's basis, one step) is above R_I at all three MSEgap-B states (0.341 / 0.431 / 0.775 against 0.173 / 0.144 / 0.611 at k = 60 / 100 / 300; gaincheck, `$SCRATCH/hn_logs/held/masters/theory5/gaincheck/RESULT.md` md5 e0406457…). On CE at W = I, the late per-tensor ratio (1 − g)/g = tr Σ/tr P varies about 3–18 across tensors (OH1 v4 arm 1, seeds 5 and 6, k > 300; per-tensor medians, §9 check fork recomputation). So no single r serves every W; r must be read in the design's own metric.
  - Still open; a test request for the active administrator (saved states, no training run; not run here because it takes more than seconds of CPU): at saved states, compute R_W for W = P̃GP̃ and G̃⁺ with G applied by jvp/vjp (not λ̂), and s = ḡᵀP̃ΣP̃ḡ/(ḡᵀP̃ḡ)² against r (E6). Inputs: CE from the BESTGAIN `states_ce` (per-sequence gradients recomputed at θ; ḡ from a disjoint pool); MSE from the MSEgap-B states. What must be recorded is as gaincheck RESULT.md items 1–3. Prediction (fact-based, 55%): R_W with W = P̃GP̃ is above R_I on both losses. Request file: `../active/inbox/2026-12-01_1345_theory-admin_E6-RW-s-vs-r.md`.

## PERFLOP lines 186-196: Prop. 3.4 cost counts

**Proposition 3.4 (cost classes) [count, FL1 convention; per weight matrix a × b, N_t tokens per batch; a forward costs ≈ 2abN_t in that layer].**
| piece | matrix-product flops per step (per layer) | ratio to the layer's forward | extra state |
|---|---|---|---|
| diagonal in a fixed basis | 0 | 0 | +1 per parameter |
| diagonal in a rotated Kronecker basis (rotate in, rotate out) | 2 × 2ab(a + b) = 4ab(a + b) | 2(a + b)/N_t | a² + b², +1 per parameter |
| Kronecker factor statistics (two Grams per step) | 2ab(a + b) | (a + b)/N_t | a² + b² |
| factor eigendecomposition, refresh every ρ_f steps | c_eig(a³ + b³)/ρ_f (not a matrix product; c_eig an implementation constant) | c_eig(a³ + b³)/(2abN_tρ_f) | — |
| sampled-output backward (DESIGN §4) | ≈ 2F per estimate (whole network) | 2/3 of a training pass | — |
| CG on the batch | ≈ 4F per iteration (tangent ≈ 2F, backward ≈ 2F, with the primal forward computed once and reused across iterations [check fix C5]); iterations grow with the condition number | unbounded | 2–3 vectors |
- At a = b = d the rotated-basis row is 4d/N_t of the layer's forward. The decrease side (Δ* per class) is not given by the theory [open, measured at states].
- Published SOAP, Muon, Adam are points on this table, measured as references (CHARTER appendix, "derive, don't recombine" (2)); no class is chosen because a published optimizer uses it.

## PERFLOP lines 210-210: Prop. 4.1 cost count

**Proposition 4.1 (cost of an order-k scale) [count, FL1 §4, not re-derived here].** series_flops(k) = [(1 + 2k)(1 − a) + (k + 1)(k + 2)a/2]·F, a the attention share (0.0833 on the bench); order 1 (one jvp) ≈ 3F; each further order ≈ [2(1 − a) + (2k + 3)a/2]F, i.e. ≈ 2F at low k and ≈ 4F per order at k = 24 (the attention part grows linearly in k) [check fix C4]. A root-test estimate ρ̂_K at K = k comes with the same coefficients at no extra matrix-product cost.

## PERFLOP lines 213-213: Prop. 4.2 fact F19

- Fact (not theory; F19, CE θ_150, 1 seed, preliminary): along SOAP's step order 1 misses the real loss by 3.21e-4, order 2 by 3.2e-6.

## PERFLOP lines 224-225: Prop. 4.4 cost and binding facts

- **Cost.** ρ̂ at K = 24 or 32: series_flops(K) = 72.0F or 106.3F (FL1 §4) [count]. Cheap certificates: one hidden layer of tanh, r(p) from a jvp (BEST_STEP Th 2); elsewhere a linearised bound (DESIGN O6) **[truncation: source inputs linearised]**; on the pre-LN bench 1/m̂ (H1_removable_sources.md, exact where G′ holds); its per-step cost [open].
- **Facts (not theory), binding frequency:** OH1 v4 CE arm 1 seed 5: 27 of 600 steps capped, all k ≤ 100; MSE arms 1–2 seeds 5–6: 77–93 of the first 99 steps, 0 after k = 300; F21: CE batch root test within factor 2 of the order-32 pool reference at 40/40 points, MSE not (up to 75.84×, 13/40). All preliminary.

## PERFLOP lines 276-307: §R1 and §R2 records

# Records: not theory
Both sections below are records: facts with their labels, and design guidance that cites existing statements. Neither adds a theory statement. End-loss and per-flop-over-training numbers are fact-based (BEST_STEP §8 L191).

## §R1. MSEgap arm A, for O2-a (fact, 1 seed, MSE, preliminary; fact-based, not theory)
- **Fact (checked against the note's sources).** Arm A replays OH1 v4 arm 1's (ppool) gain level as a predictable block schedule; the logged g equals the schedule over 11980 tensor-steps. End/floor at k = 600: arm A 11.6658; arm 1 (ppool) 11.3533; arm 2 (const 0.1) 3.9891. Sources: `$SCRATCH/hn_logs/bso_MSEgap_A/summary_gap_s5.txt`, `mse_s5_gapA.json`; scored held in `../active/gates/notes/MSEgap_theory.md` (SCORED: msegap_A_s5, L840). Caveats: one 1024-pool check over 2× (k = 150); 28 early steps in class (i) (left the root-test estimate).
- **Reading merged:** on this run the MSE end-loss gap goes with the gain's level, not with ppool's per-step estimation noise (a predictable replay of the level reproduces it).
- **Reading not merged, superseded on 2026-12-01:** the note's "the pooled target tr P/tr S under the S-weight is the suspect, consistent with 5W §4(b)". BESTGAIN rev 1.5's grids (`../active/gates/notes/BESTGAIN_theory.md`, scoring 2026-12-01; seed 5, 8 batches per state, preliminary) put the per-step best gain at the design's own scale and cap above 0.1 at every MSE state. At a shared prior m⁻, ppool's ĝ beats 0.1 (MSE k = 100: J̄(ĝ) − J̄(0.1) = −0.658, SE 0.065; k = 300: −0.0171, SE 0.0020). So the per-step gain target does not account for the gap. The leading per-step cause routed now is the prior m⁻ each arm carries (estimator). It is open: WHY-OPEN lines in `../active/gates/notes/OH1v4MSE_theory.md`, `../active/gates/notes/MSEgap_theory.md` and `../active/gates/notes/BESTGAIN_theory.md`, with TEST `../active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md`. A level that sets the prior over many steps is a multi-step effect (L191); it stays a fact-based reading until that test is scored.
- **O2-a's restriction stands:** the MSE pooled-gain readings are not a reading of r (stage 2, Th 2.1) while that WHY-OPEN is open.

## §R2. Design-scout candidate predictions (design guidance and facts-based; not theory)
Written for the design scout (DSCOUT rev 1.3). What is kept here is what still holds, with the corrections below. Every statement it cites was checked against its source at HEAD: DESIGN M1–M3, O1–O6; ESTIMATORS E1, E2, E7, E9, E10, E11; MEMORY_GAIN Lemma 0(ii), Thms 1, 3, 5, 5W, Prop. 2, Cor. 4, §4. Its measured numbers are facts with their own labels (mostly 1 seed, CE, preliminary) and were not re-measured here.

**R2.1 Choices the theory already decides (R-H0a: computations, not experiments).** These are pointers to existing statements; each was checked:
1. The cap is the edge of R, never an option; a rough estimate of R suffices (ESTIMATORS E10 items 1–4; BEST_STEP L9; CHARTER L386, L401).
2. A divergence inside R is a software bug; a rise over many steps inside R is a fault of the design's steps (E10 item 5; CHARTER L390).
3. The gain target follows the design's objective: tr P/tr S for the S-weighted gradient error (MEMORY_GAIN Thm 5); tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) for the order-1 loss at a fixed predictable scale (Thm 5W §10.3(b)). **Narrowed (2026-12-01):** with a gain-dependent scale (O4's η* and the two-sided cap), the per-step target is §11's g° (BG1′), not 5W's fixed-c form (MEMORY_GAIN §11.1).
4. The current reading is excluded from the gain (Lemma 0(ii); MEMORY_GAIN §4). Single-reading clipped gains (pi1) are not used (Thm 1, Prop. 2). Clipping a predictable gain to [0, 1] never raises its excess (Lemma 0(ii)).
5. Pooling is forced under M4's decay; a single direction never meets the horizon (Cor. 4) [first order].
6. ς² is read from one batch with |B| − 1 dof; halves are the noisiest unbiased choice (E1).
7. The right-hand side is projected onto range(G) before CG or any G⁺ form (E9; O1 needs ḡ ∈ range(G)).
8. O4's η* computed with the true G is exactly 1 for G̃ = G, so it reads G̃'s error along u for one JVP (DESIGN O4). Its numerator must be independent of the reading that builds u (FORK_CHECKLIST 9′: a self-projection numerator overshot 5.7–17.6× at D3's CE states; `../active/gates/notes/D3_theory.md`).
9. Order-k line models are used only inside ρ(u) (E7).
10. The scale is read on sequences no later step trains on (E2 remedy).
11. Momentum drops transport. After a full order-1 GN step the GN prior mean is 0 (O1), so carrying β₁m after such a step contradicts M2.

**R2.2 Candidates, side by side (no ranking; CHARTER L11, L425).** Memory axis: M-a fixed β₁ (SOAP, Adam, Muon); M-b the derived pooled gain (MEMORY_GAIN §7); M-c the 5W weighted gain; M-d transport (DESIGN M2, order k; (a) GN diagonal, (b) old weights on the new batch, which breaks M3's gain formula, E2); M-e K past batches (E5: biased; E6). Operator axis: O-a diagonal; O-b Kronecker eigenbasis (SOAP); O-c the polar factor (Muon; no theory statement gives it as an approximation of G⁺, and its ê = 1 − cos²_G is an E11 readout); O-d K CG/resolvent steps (O2.5); O-e low-rank GN [open as a statement]; O-f lagged operator (owner L393; E11 readout ê(L)). Scale: O4 / O5; cap: E10. The submission's one-step predictions for these are [facts-based] on F20 (1 seed, two CE states, corners edge-bound, corner c a stand-in, E8, E9). Two of its readings are now superseded:
- "Only M-c is the order-1 loss target" is narrowed as in R2.1 item 3.
- MSE ppool readings: see §R1. The 5W §4(b) hypothesis is not supported as the cause of the MSE gap at a shared prior (BESTGAIN rev 1.5).

**R2.3 Cost per step (matrix-product flops; knowledge admin's convention, F = F_FWD = 1.51e8; the 1620 correction applied; arithmetic checked).** SOAP 6.255e8 = 4.14 F per step (F1c 3.753e11/600), basis work included. Adam 4.53e8 (0.724× SOAP). Muon 5.193e8 (0.830×). Extra over SOAP: O4 scale every step +2–3 F ≈ +0.48–0.72×; K CG steps ≈ +0.48K–0.72K×; K past batches (K − 1)·0.72×; Lanczos r ≈ 0.48r–0.72r×. OH1 v4's O5 order-k line plus k32 R every step: 248–253 F per step on CE ≈ 60× SOAP (59.9–61.1×), 1073–1081 F on MSE ≈ 260× (259–261×). Rough R (F21 r_lin) 3.0 F ≈ 0.72× against k32's 106.3 F ≈ 25.7×. State memory: candidates at ≤ 2P plus O(1) per tensor (M-b, M-c, M-d(a), O4) fit the LLM-scale criterion (CHARTER L13); per-direction gain states (+2P each) and O-e with r > O(1) do not.

**R2.4 Owner questions as of 2026-12-01.** The 5W weighting is settled ("yes", labelled as a design choice; CHARTER L409). Still owner questions if a design proposes them (BEST_STEP L23): Thm 7 shrinkage toward the pool; any per-direction gain (also excluded on the theory's own grounds, Thm 1, Cor. 4); any Gaussian-model constant (E3, E4's √(2/T)). Not owner questions: O6's μc_k (a KKT multiplier), O4's η*, the lagged operator (L393).

