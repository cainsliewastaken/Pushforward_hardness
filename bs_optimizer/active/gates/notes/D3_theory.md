# Gate note: D3 rev 1 (O4's scale along SOAP's step) — theory admin tm3 (fork), 2026-11-30, first full round
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md`, md5 aa534f3be46716351ba87835c105c879 (41 lines), committed 5da97ce. Not the author. Calibrated (ROSTER b68d9c3). The design-scout predictions (theory/inbox 1602, 1620) were written by forks of this master: used as prediction basis only, not audited here.
RULES_AT: 18340db HEAD: d17b696 FRAME_DIFF: read (CHARTER appendix: R is not the focus; structural vs wording vs code; approval before the node; smokes on the login node; GPU only for approved work; coordinator creates masters; do not optimize for one problem; 5W owner answer; calibration results. SWARM_SETUP: CARRY, RUN PLAN, watcher. None changes this row's items; 'structural vs wording' sets the marking used below).

RULINGS:
>   9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
>  21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
>  22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
>  23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
> 191: - Anything about more than one step or about the final loss.
- Obeyed: one step only, end loss not predicted (contract L2: "end loss not predicted (BEST_STEP §8 L191; F17)"); η*_D called "a stand-in, never d*" (L16); no fraction of R as an option (L18). Not obeyed: the real-loss line optimum s_A at new states comes from an uncapped grid (finding S3), against L9 "The only cap is the edge of $R$".
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (cost +0.48–0.72× SOAP/step, DSCOUT rev 2 cost line) and gets a training-stage contract (D3 stage 2), or keeps SOAP's fixed rate schedule, or (if only the full-data η*_D recovers) routes the gap to the memory candidates (D4, D6).
QUOTE: bs_optimizer/theory/ESTIMATORS.md | The cap binds exactly when the minimiser along u of the objective being used lies at or beyond $\rho(u)$; then the step is the minimiser on $[0,\rho(u))$

## R-H0p (whole contract; each option and reading in BEST_STEP terms)
- **The measured objects.** u = SOAP's actual step (a stand-in direction). η*_B = −m·u/(uᵀG_B u) and η*_D = −g_D·u/(uᵀG_D u): O4's minimiser of Φ₁ along u [truncation: order 1, R dropped, kernel at θ; CE G to order 2 in the loss, DESIGN L101], batch and set-D versions. s_A = the real-loss line minimiser along u on set A. Allowed as objects, labelled.
- **Reading (a), "stage-2 contract if R(η*_B) ≥ 0.5 ...":** a design choice (whether to use the O4 scale), decided by a one-step measurement. Allowed. It is not a claim about the end loss.
- **Reading (b), "route to memory if R(η*_D) ≥ 0.5 but R(η*_B) < 0.5 (the batch estimate, not the order, loses it)":** η*_B and η*_D differ in two places, the numerator (m against g_D, the memory/information) and the denominator (G_B against G_D, the batch estimate of the kernel, an operator estimate). Routing every B–D difference to the memory candidates attributes to memory what may be the kernel estimate. **STRUCTURAL S1** (R-H1: the object compared is not what the reading says it is).
- **Reading (c), "keep the fixed rate otherwise (order-1 scale does not carry the headroom along u)":** allowed as a design choice. But "order-1 does not carry it" reads a theory truncation as the cause, and that needs both η*_B and η*_D to fail at resolvable states. Under the rule as written, (c) is also the default when the late states are not resolvable (S2). So (c) can be reached with no evidence about the order. Folded into S2.
- **The reference s_A.** The best step and every line step that stands for it lie in R (BEST_STEP L9; CHARTER L386; ESTIMATORS E10 items 1–4). At θ_150/θ_500, F20's s_A lies inside {ρ̂₃₂ > 1}, the order-32 root-test estimate (FACTS F20 labels). At the three new states the contract takes s_A from `a5_line.py`'s grid (L17). That grid is uncapped: `bench/a5_line.py:16` "Grid: s in {64 * 10^(-3 (1 - i/44)), i = 0..44} plus s = 1 (no cap)." F3 (cited, L11) has s_line 1.9–8 at k ≥ 505, while ρ̂ ≈ 2.5 along SOAP's step (F10). So the late-state reference can lie past the edge. There it is a stand-in outside Theorem 5's target (E10 item 4), and R would measure recovery of a step the theory excludes. The contract caps the η's against r_lin (L18) but not s_A. **STRUCTURAL S3** (R-H0p, R-H2). R is not the focus (CHARTER L401), so a rough cap suffices: the same r_lin (or ρ̂₃₂) used for the η's.
- No reference optimizer is a bar; SOAP is the direction being studied. No Gaussian, per-mode trust or fraction of R. No §8 item is called theory. Uncapped η's are reported "may have left R (estimate)" (L18), as E10 (i) requires.

## Items
- **R-H0** (blocks): PASS. Decision (L4–7), Needed? (L9–12) and Lookups (L39–41) are present.
- **R-H0a: PARTLY_ANSWERED.** The theory gives η* exactly for Φ₁ (DESIGN O4), the order-k line limit inside ρ(u) (O5), the cap (E10), and ê (E11). Not decided, so measured: where the order-1 η* sits against the real line optimum at these states, and the batch/full split. Agreed with L10. WORDING: L10 cites "a scale is read on unseen sequences" to the theory admin's unmerged DSCOUT prediction. The merged statement is ESTIMATORS E2 (Remedy, L27). Here η*_B is read on step k's own training batch, which is in 𝓘_k, so E2's setting holds (E2 concerns the *next* batch). PASS on substance.
- **R-H00: FAIL. STRUCTURAL S2.** Rule (a) requires "R(η*_B) ≥ 0.5 at ≥ 2 of the 3 late states (k ≥ 500)", but the state list (L15) has only **two** states with k ≥ 500 (θ_500, θ_545). At θ_500, F20's gap ΔL_F(s_A) − ΔL_F(1) = 0.000984 − 0.0008715 = 1.13e-4. That is at the sampling floor below which knowledge does not read differences (FACTS, F10–F13/F18–F20 set-size note: "differences below about 1e-4 nats ... are not read"). So θ_500 will likely be "not resolvable" by the contract's own clause. Then (a) and (b) cannot be reached, and (c) wins by default (see R-H0p). The rule cannot serve the decision as written. Minimal fix: state the late states that exist (or add one, e.g. θ_590 or θ_600, by the same replay), and make "not resolvable at every late state" its own outcome, "undecided at this precision", not (c).
- **R-H1: FAIL. STRUCTURAL S1** (above). Minimal fix: add η*_{m,D} = −m·u/(uᵀG_D u) (one more uᵀG_D u-type product on D, ≈ 3|D|/32 F, cost already counted for η*_D's denominator, so it is free: reuse uᵀG_D u). Then B → (m, G_D) isolates the kernel estimate, and (m, G_D) → D isolates the memory. Route (b) only on the memory part. WORDING: L16 should say m is the bias-corrected EMA that *includes step k's batch*, so η*_B's numerator and G_B share that batch (DESIGN L131: the ratio is biased).
- **R-H1b:** N/A now. `bench/d3_scale.py` does not exist yet (L34). To be traced at the code audit: η*_B/η*_D against DESIGN O4, H_ℓ in G (DESIGN L101), uᵀGu from a JVP, the cap comparison and its label, and s_A's grid capped (S3).
- **R-H2: FAIL. STRUCTURAL S3** (above). The η's: PASS. r_lin is a labelled rough estimate (F21, CE median ratio 1.158 against order 32, inside factor 2), and "may have left R" is never called inside.
- **R-H2a:** PASS. The rough r_lin meets the decision's need (owner, CHARTER L397, L401). No exact method is asked for.
- **R-H2b0 / R-H2b:** N/A (no runs yet). The RUN PLAN (L29–33) has pass and stop markers. Stop on non-finite with classification (L33) follows CHARTER L390 and E10.
- **R-H3:** PASS. Order 1, batch, CE only, one seed (L19), with order 1 named as O4's truncation. WORDING: add "CE G to order 2 in the loss" to L19 (it is at L16).
- **R-H6:** PASS. The constants 0.5 (factor-2 precision), 2×SE (resolvability) and ±10% are disclosed decision thresholds; the scale itself has no tuned constant.
- **R-H7:** PASS, with one condition passed to the code audit (KG2, open). F20's sets were drawn TF32-off (a1s3_split.py), while `a1late_state.py` replays (the new states) and `a5_line.py` (no allow_tf32 setting, image default on) draw TF32-on. "seed 31021/31002" therefore does not name one set across paths (FACTS KG2). Step 2's 1e-6 reproduction of F20 at θ_150 only holds on F20's path. So d3_scale.py draws every set (A, D, F) TF32-off, and s_A at new states is recomputed in that path, not taken from a5_line.py as is. This is a code condition, not a block.
- **R-H8:** PASS. Cost: 1.0e4 F + D terms ≈ 2e12 flops, 5–10 min, at SOAP 4.14F (L25). Recomputed: replays 955 × 4.14 = 3.95e3 F; grids 3 × 46 × 32 = 4.42e3 F. Matches. The prediction is below. It answers a question the next design needs (whether to derive the scale).
- **R-H11:** PASS. "1 seed, 5 states, CE, single-problem, preliminary" (L37).
- **R-H14:** PASS. New item, child of DSCOUT; not a loop.

## Prediction (theory admin; written before any run)
- **[exact, identity]** With u = −c·P·m (SOAP's step: c > 0, P = SOAP's preconditioner in its basis):
  η*_B / η*_D = (mᵀPm / g_DᵀPm) · (uᵀG_D u / uᵀG_B u).
  The first factor is the memory term, the second the kernel-estimate term (this is why S1 asks for (m, G_D)).
- **[facts-based]** F20: cos(m, g_D) is 0.049 (θ_150) and 0.075 (θ_500), and the information share is 0.954 (1 seed). So m is mostly batch noise relative to g_D, and mᵀPm ≫ g_DᵀPm is expected. Prediction: η*_B / η*_D ≥ 3 at ≥ 4 of 5 states (65%), and η*_B ≥ s_A at ≥ 4 of 5 (60%). η*_B lies above r_lin ("may have left R") at ≥ 2 states (55%). ΔL_F(η*_B) < ΔL_F(1) at ≥ 2 states (50%), which fails (a)'s second clause.
- **[facts-based]** η*_D within a factor 2 of s_A at θ_500 (60%). At θ_150 F18's order-1 miss (3.21e-4, the size of SOAP's whole decrease) makes η*_D off by more than a factor 2 (50%).
- **[facts-based]** θ_500 "not resolvable" by the 2×SE clause (60%), from F20's gap of 1.13e-4.
- **Branches as the rule is written:** (a) 10%, (b) 40%, (c) 50%. Most of (c)'s mass comes from non-resolvable late states, not from evidence about the order (S2). With S1's arm added: the B → (m, G_D) step carries most of the B–D gap (memory, not kernel estimate) (60%).
- No end-loss prediction (BEST_STEP §8 L191). F17's measured fact, that line-optimal tail steps raised the end loss, is why no branch claims a training gain. The stage-2 contract (branch (a)) must predict its end loss as facts-based, citing F17.

## Required fixes (STRUCTURAL; minimal)
1. **S1:** add the (m, G_D) arm, η*_{m,D} = −m·u/(uᵀG_D u), with no extra cost, and route (b) on the memory part only.
2. **S2:** make the late-state count match the states, adding a state if needed. Make "not resolvable at the late states" an outcome of its own, "undecided", not (c).
3. **S3:** cap s_A's grid at the same rough R estimate used for the η's (r_lin or ρ̂₃₂, labelled), at every state, or exclude a state whose s_A lies past it. Do not take new-state s_A from a5_line.py's uncapped grid.

VERDICT: BLOCK (STRUCTURAL S1, S2, S3; wording notes on L10, L16, L19; code condition on KG2 for the code audit)
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0a
ROW: FAIL
SIGN gate=D3 role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 2: D3 rev 2 — theory admin tm3 (fork), 2026-11-30, brief from active_admin:am2 (socket 13880, verified against ROSTER; CHARTER: the active admin runs the audit pipeline)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D3-o4-scale-on-soap-rev2.md`, md5 bde60c8a8030b1564285a3722d597f17 (53 lines), committed bd9d265. The ROSTER at HEAD lists theory_admin:tm3 as the theory signer.
RULES_AT: 18340db HEAD: 8893e2c FRAME_DIFF: read (new since round 1: one pass per directory per task; the active admin runs the audit pipeline; login-node GPUs. None changes this row's items.)
RULINGS: as round 1 (BEST_STEP L9, L21, L22, L23, L191). Obeyed: one step, no end-loss prediction (L2, L9's F17 condition); the set-D reference is "never d*, never 'full-data'" (L22); s_A and every η are capped at a labelled estimate of R (L23); no non-finite value is called "inside R" (L38).
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision
- The objects are as in round 1, plus η*_m = −m·u/(uᵀG_D u), the same O4 truncation (order 1, R dropped, kernel at θ, CE G to order 2) with a mixed numerator and operator. All are labelled stand-ins. Readings (u), (a), (b-mem), (b-op) and (c) are design routings from a one-step measurement. None claims an end loss or a theory result; (c) is "not a closure" (L12). No bar, no fraction of R, no Gaussian, no per-mode weight. PASS.

### Round-1 findings against the diff
- **S1, resolved.** η*_m added (L6, L22). Using the exact identity of round 1, η*_B/η*_m = uᵀG_D u / uᵀG_B u (the batch operator only) and η*_m/η*_D = m·u / g_D·u (the gradient estimate only). The routing matches: (b-op) on B vs m (L11), (b-mem) on m vs D (L10). It costs nothing extra (reuses uᵀG_D u).
- **S2, resolved.** There are now three late states {500, 545, 585} (L7, L21). Counts are over resolvable late states only, with resolvable meaning ≥ 2 SE and ≥ 1e-4 nats (KG1) (L6). θ_500's 1.13e-4 is handled by that clause. (u) "undecided … nothing is routed" (L8) is an outcome in its own right, and (c) now needs η*_D to fail at ≥ 2 resolvable states (L12), so it is no longer a default. (a) is reachable if θ_545 and θ_585 are resolvable.
- **S3, resolved.** The s_A grid and every η are capped at one labelled per-state ρ̂₃₂(u) (batch k32 root test, F21/P1's choice), with s_A labelled "membership in R by estimate only" (L23). r_lin is reported, never a cap. A rough R suffices (CHARTER L401; F21: k32 is within a factor 2 at all 40 CE points).
- **KG2, resolved.** "D, A, F drawn with TF32 off, flag logged" (L23), and the repro is on the TF32-off path (L36).

### New items
- **(d) Divergence rule: PASS, one WORDING note and one code condition.** "Any non-finite → class (i) 'left R or unclassified' … never 'inside R'" (L38) is E10 item 5 (i) applied to a step whose membership is known by estimate only. The extra bug search for η ≤ ρ̂₃₂/2 rests on F21's CE band (factor 2 at 40/40 CE points; the MSE >2× at 13/40 does not apply, since this is CE only). This is a labelled, conservative trigger, not a statement about R. WORDING W1: E10's classes concern a non-finite *loss*. A non-finite *diagnostic* (ρ̂₃₂ itself, a ratio) is neither a step nor a loss. P7's five non-finite ρ̂₃₂ were float64 overflow in `a1s1b_red.rho_of` on unnormalised u (P7_theory.md, p7r5_item2 scoring). L38 should say a non-finite diagnostic is a code defect → INVESTIGATE, not class (i). **Code condition (for the R-H1b trace):** d3_scale.py normalises u before the root test (the P7 fix).
- **(c) Cap-set values: WORDING W2.** η's above ρ̂₃₂ are capped (L23). A capped η is the step the O4-scale design would take (the cap is the edge of R), so reading R(η) there is legitimate for branch (a), labelled "cap-set (at ρ̂₃₂)" per CHARTER L395. But when both η and s_A are cap-set, R = 1 by construction, and the diagnostic branches (b-mem), (b-op) and (c) then compare caps, not scales. The table prints a cap-set flag per arm and per s_A, and any branch reached on cap-set states is reported as such. Using the 0.999 guard (CHARTER L391) instead of ρ̂₃₂ itself is optional, labelled.
- **Branch completeness: WORDING W3, and a code condition.** The branches can overlap ((a) with (c) when η*_B ≥ 0.5 by R but η*_D < 0.5; (a) with (b-mem)), and some outcomes match none (e.g. η*_B passes R but ΔL_F(η*_B) < ΔL_F(1) at 2 states while η*_D and η*_m pass). The code prints the branch (L38), so the contract states a precedence (e.g. u, a, b-mem, b-op, c in list order) and "otherwise (u)". This is a one-sentence fix; it does not change the method.

### Items (rev 2)
- R-H0: PASS. R-H0a: PARTLY_ANSWERED (L16 agrees; E2 cite and shared-batch bias now present). R-H00: PASS (S2 resolved; precision factor 2; effort small). R-H1: PASS (S1 resolved; W3). R-H1b: N/A until d3_scale.py exists (trace η*_B, η*_m, η*_D against O4 with H_ℓ, the cap flags, normalised u for ρ̂₃₂, TF32 off). R-H2: PASS (S3 resolved). R-H2a: PASS. R-H2b0/R-H2b: N/A (no runs). R-H3: PASS (L24 + L22: order 1, batch, CE G order 2, CE only, one seed). R-H6: PASS (disclosed thresholds 0.5, 2 SE, 1e-4, ρ̂₃₂/2). R-H7: PASS. R-H8: PASS (≈1.5e4 F + D terms ≈ 2.5e12 flops, 10–15 min, one login GPU lane; recomputed: replays 1540 × 4.14 = 6.38e3 F; grids 4 × 46 × 32 = 5.89e3 F; ρ̂₃₂ 6 × 106 = 636 F). R-H11: PASS (L42). R-H14: PASS.

### Prediction (restated; changed by the third late state, the (u) outcome and the cap)
- [exact] As round 1, plus η*_B/η*_m = uᵀG_D u / uᵀG_B u and η*_m/η*_D = m·u / g_D·u.
- [facts-based, F20 cos(m, g_D) 0.049–0.075, information share 0.954, 1 seed]:
  - η*_m/η*_D ≥ 3 at ≥ 4 of 6 states (65%);
  - η*_B/η*_m in [0.5, 2] at ≥ 4 of 6 (60%);
  - so the m → D step, not B → m, carries most of the B–D gap (60%).
- [facts-based] η*_B is cap-set at ≥ 2 late states (55%), and s_A is cap-set at ≥ 1 late state (50%; F3's s_line 1.9–8 late against ρ̂ ≈ 2.5, F10). θ_500 is not resolvable (60%).
- **Branches:** (u) 25%, (a) 30% (about half of it on cap-set states, labelled), (b-mem) 20%, (b-op) 5%, (c) 20%. No end-loss prediction (L191); F17 stays the reason (a) carries its condition.

VERDICT: PASS (no STRUCTURAL finding; WORDING W1–W3 to the author; code conditions for the R-H1b trace: normalised u in the root test, cap-set flags, branch precedence, TF32 off)
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H0a
ROW: PASS
SIGN gate=D3 role=theory rule=ROW verdict=PASS by=theory_admin:tm3 contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 3: D3 rev 3 — theory admin tm4 (fork), 2026-11-30, delta round, brief from active_admin:am3 (socket 1205759, verified against ROSTER.json at 2874501)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1645_active-admin_D3-o4-scale-on-soap-rev3.md`, md5 9de90d0911b2b5c44712e85a91018aef (48 lines, verified). Diff read against rev 2 (bde60c8a…). tm3's rev-2 PASS does not carry (CARRIED roles=closed,knowledge; owner rule fc80909). Not the author.
RULES_AT: 1708912 HEAD: 6a57766 FRAME_DIFF: read (CHARTER: one login node for the whole swarm; login-GPU runs as a class; D6 rev 4 owner line; two-blocks step-back is for loops; theory read by theory and active masters only, workers as forks; structural changes after a pass (fc80909); MACHINERY workers. SWARM_SETUP: the same. None changes this row's items; fc80909 is why this round exists.)
RULINGS: as rounds 1–2, verbatim there (BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level"; L21 "No damping value, radius or fraction as an input ... no partial sum is a result"; L22; L23 "No distributional form (no Gaussian) is assumed"; L191 "Anything about more than one step or about the final loss"). Obeyed: one step, no end-loss prediction (L2); every η and s_A capped at a labelled ρ̂₃₂ (L26); no fraction of R as an option; no distributional assumption (the SE is a sampling SE over F's sequences).
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision: PASS
- Objects unchanged from rev 2 (η*_B, η*_m, η*_D: O4's Φ₁ minimiser [truncation: order 1, R dropped, kernel at θ; CE G to order 2 in the loss], batch / mixed / set-D; s_A the real-loss line optimum on set A capped at ρ̂₃₂; all labelled stand-ins or estimates, L6). Readings (u), (a), (b-mem), (b-op), (c) are design routings from one-step measurements; (c) "not a closure" (L14); (a) carries F17's condition (L11). No end-loss claim, no bar, no fraction of R, no Gaussian, no per-mode weight, no §8 item as theory.
- New reading, cap-set states (L8): "where η and s_A are both cap-set, R = 1 by construction; such a state counts for (a) labelled 'cap-set (at ρ̂₃₂)' (CHARTER L395) and does not count for (b-mem), (b-op) or (c)". In BEST_STEP terms: both steps sit at the same point of u, the edge of the root-test estimate of R (the cap = edge of R by definition, E10 items 1–2; R known here by a rough estimate, CHARTER L401). For (a) this is a legitimate reading: the capped O4-scale design would take exactly that step and it reaches the best point along u that the cap admits; the owner allows decreases at cap-set steps to be read, labelled (L395). For the diagnostic branches it compares two caps, not two scales, so excluding them is correct. Allowed. (No result is read from the 0.999 guard factor: the cap is ρ̂₃₂ itself.)
- New stop reading (L36): a non-finite diagnostic is a code defect, not class (i). Every diagnostic named (ρ̂/rho_of, uᵀGu) is computed at the state θ, not at a stepped point θ + ηu; at a real θ the bench network has no real singularity (H1 §3.2, cited in E10 item 5), so a non-finite value there can only be arithmetic. Consistent with E10 item 5 (which classifies losses after a step). Allowed; see W2 for the definition.

### Delta, rev 2 → rev 3
1. **SE_R by the paired delta method (CHANGES 2): STRUCTURAL S1, FAIL (R-H2a, R-H3).**
   - The object is right: N and Dn are means over F's 2048 sequences of paired per-sequence loss differences, s_A is chosen on the independent set A (no selection on F), and SE_R² ≈ (SE_N² + R²SE_Dn² − 2R Cov)/Dn² is the first-order delta method for a ratio of paired means.
   - But it is used outside its range, and its error is not stated. L7 itself says "At that edge SE_Dn/Dn reaches 0.5". The delta method for a ratio is first order in SE_Dn/Dn; at a denominator coefficient of variation of 0.5 its neglected terms are of relative size (SE_Dn/Dn)² ≈ 0.25 and the ratio's sampling law is skewed (the interval R ± 2 SE_R is not a ~2-SE statement there). The decision reads exactly these edge states. The truncation is not labelled ("the delta-method SE is standard", L43), and its error against the decision's precision is not given (R-H2a: every estimator's error against what the decision needs; R-H3: every truncation stated with its parameter).
   - A simpler and exact method is free (R-H2a: "the simplest method that meets the decision's precision"). The rule only asks on which side of 0.5 R lies. For Dn > 0 (guaranteed by resolvability, Dn ≥ 2 SE_Dn), R > 0.5 ⟺ N − 0.5·Dn > 0. So read the side from the paired per-sequence statistic Z_i = N_i − 0.5·Dn_i on F: the state counts above 0.5 if mean(Z) ≥ 2 SE(Z), below if mean(Z) ≤ −2 SE(Z), else indeterminate. SE(Z) is the plain paired sample SE (no ratio, no delta method; the same per-sequence terms the code already holds), plus the η's set-D SE propagated through ΔL_F's slope as now.
   - **Minimal fix:** replace the delta-method SE_R rule by the paired Z_i rule above (keep printing R and the delta-method SE_R as a labelled readout, "[truncation: first order in SE_Dn/Dn]"). Alternatively keep SE_R for the decision but state its error at SE_Dn/Dn = 0.5 and show it is within the factor-2 precision — the Z rule is the cheaper route.
   - The threshold 0.5 (factor 2 in R) is a disclosed decision threshold of an interim, one-seed test, equal to the stated precision (L16): R-H6 PASS (as tm3, round 1).
2. **Cap-set exclusion (L8): STRUCTURAL in substance; misclassified as WORDING** (CHANGES 3: "tm3 ... W2 (cap-set flags; R = 1 when both cap-set)"). It changes which states count for (b-mem), (b-op), (c) (and lets cap-set states count for (a), which is checked first), so it is a decision-rule change (SWARM_SETUP §0c: "an estimator or decision rule" is STRUCTURAL). Recorded as a classification finding for the classifier (am2-proposer); it is audited here, so it does not block on its own. On substance it PASSes (R-H0p above), with:
   - **W1 (WORDING; code condition):** say the exclusion is per arm: an arm's R at a state is "cap-set" when that arm's η and s_A are both cap-set; a branch counts a state only if every R in its condition is not cap-set (for (a): counts, labelled). Print, with the branch, how many of its counting states are cap-set. (Selection: cap-set states can only add to (a), which precedes (b)/(c); the count makes that visible. tm3 round 2 W2 asked that a branch reached on cap-set states be reported as such.)
3. **Stop rule (L36): PASS.** See R-H0p. **W2 (WORDING):** define "diagnostic" as a quantity computed at θ (ρ̂₃₂, rho_of, uᵀG_Bu, uᵀG_Du, the η's); anything evaluated at θ + ηu is a loss at a scored step and follows class (i).
4. **Precedence (L9–L15): PASS.** The list with "Otherwise (u)" is total and deterministic; (a) is checked first and requires both its R clause and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of 6. (u) as fallback is an outcome, not a hidden non-result: "nothing is routed". **W3 (WORDING):** print which (u): fewer than 2 resolvable late states (step 1) or no rule met (step 6, including indeterminate states). **W4 (WORDING):** in (b-mem) and (b-op), the two clauses hold at the same state ("at ≥ 2 states where both hold").
5. **W5 (WORDING):** L35 quotes the superseded "on whichever login node has a free GPU"; since 5bef1fe the swarm uses its one current login node (CHARTER "One login node for the whole swarm").

### Items (rev 3)
- **R-H0:** PASS (Decision L4–L16, Needed? L18–L21, Lookups L42–L43).
- **R-H0a: PARTLY_ANSWERED** (L19 agrees: η* exact for Φ₁ by O4, O5's order-k limit, the cap E10, E11, E2; not decided: where η* sits against the real optimum, and the m/G split).
- **R-H00:** PASS (decision named; factor-2 precision; effort small), conditional on S1's fix keeping the side-of-0.5 reading valid at the edge states it is written for.
- **R-H1:** PASS (objects named and labelled; W1).
- **R-H1b:** N/A now; `bench/d3_scale.py` is being written. Code audit must trace: η*_B, η*_m, η*_D against DESIGN O4 (L102–103) with H_ℓ in G (L78); uᵀGu by JVP; u normalised to unit norm before the root test, ρ̂₃₂ rescaled; every η and the s_A grid capped at ρ̂₃₂, with per-arm and s_A cap-set flags; s_A on set A (seed 31021) and all scores on F (seed 31002), D/A/F drawn TF32 off, flag logged; N_i, Dn_i paired per sequence on F and the side-of-0.5 statistic (S1); η's set-D SE and its propagation; the per-arm exclusion (W1); the precedence in list order with the (u) reason (W3); diagnostics vs scored-step classification (W2); F20 corner a reproduction at θ_150 to 1e-6.
- **R-H2:** PASS (ρ̂₃₂ a labelled batch k32 estimate; s_A "membership in R by estimate only"; r_lin never a cap; never "inside R").
- **R-H2a: FAIL — STRUCTURAL S1.**
- **R-H2b0 / R-H2b:** N/A (no runs).
- **R-H3: FAIL as part of S1** (delta-method truncation unlabelled); otherwise PASS (order 1, batch, CE G order 2, CE only, one seed).
- **R-H6:** PASS (0.5, 2 SE, 1e-4, ρ̂₃₂/2, 5 of 6: disclosed thresholds of an interim test).
- **R-H7:** PASS. **R-H8:** PASS (cost unchanged from rev 2, ≈ 1.5e4 F + D terms ≈ 2.5e12 flops, 10–15 min, recomputed by tm3 round 2; prediction below). **R-H11:** PASS (L40). **R-H14:** PASS (new item; revisions narrow the contract).

### Prediction (restated; changed by the side-of-0.5 rule and the cap-set counting)
- [exact] As round 2: η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m·u / g_D·u.
- [facts-based, F20 cos(m, g_D) 0.049–0.075, information share 0.954; A5 stage-1 seed-5 gaps on set A 1.86e-4, 7.23e-4, 2.39e-4, 1.84e-3 at k = 105, 305, 545, 585; 1 seed]: θ_585 resolvable (75%) and s_A cap-set there (65%); θ_545 resolvable (50%) but counting on a side under a 2-SE rule only 35%; θ_500 not resolvable (60%). η*_m/η*_D ≥ 3 at ≥ 4 of 6 states (65%); η*_B/η*_m in [0.5, 2] at ≥ 4 of 6 (60%).
- **Branches:** (u) 45% (mostly step 6, indeterminate late states), (a) 25% (most of it with θ_585 cap-set, labelled), (b-mem) 10%, (b-op) 5%, (c) 15%. Under the Z rule of S1 the counts change little at θ_585 (large Dn) and are better calibrated at θ_545. No end-loss prediction (L191).

### Required fix (STRUCTURAL; minimal)
1. **S1:** read the side of 0.5 from the paired per-sequence statistic Z_i = N_i − 0.5·Dn_i on F (±2 SE(Z), plus the η's propagated set-D SE); keep R and the delta-method SE_R only as a labelled readout "[truncation: first order in SE_Dn/Dn]". Or state the delta method's error at SE_Dn/Dn = 0.5 against the factor-2 precision.
WORDING W1–W5 above (non-blocking; applied at the next revision or in the RUN-line note). Classification finding: CHANGES 3's cap-set item is STRUCTURAL.

VERDICT: BLOCK (STRUCTURAL S1: R-H2a, R-H3)
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=9de90d0911b2b5c44712e85a91018aef items=R-H0a
ROW: FAIL
SIGN gate=D3 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=9de90d0911b2b5c44712e85a91018aef items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 4: D3 rev 3.1 — theory admin tm4 (fork), 2026-11-30, gate round (delta), brief from active_admin:am3 (socket 1205759, verified against ROSTER.json at 2874501)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D3-o4-scale-on-soap-rev3.1.md`, md5 f6142a701cdac9e3b7c31d0e0e62b9ee (verified); extract `2026-11-30_1705_active-admin_D3-rev3.1-theory-extract.md` read first. Diff read against rev 3 (9de90d09…). The S1 fix is tm4's own prescription; it is re-derived here, not taken on trust. Not the author.
RULES_AT: 1708912 HEAD: 87fc6c5 FRAME_DIFF: read (CHARTER/SWARM_SETUP since 1708912: one login node for the whole swarm; login-GPU runs as a class; D6 rev 4 owner line; two-blocks step-back is for loops; theory read by theory and active masters only, workers as forks; structural changes after a pass (fc80909); MACHINERY workers; none changes this row's items)
RULINGS: as rounds 1–3, verbatim there (BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level"; L21 "No damping value, radius or fraction as an input ... no partial sum is a result"; L23 "No distributional form (no Gaussian) is assumed"; L191 "Anything about more than one step or about the final loss"). Obeyed: one step, "end loss not predicted (BEST_STEP §8 L191; F17)" (L2); every η and s_A capped at a labelled ρ̂₃₂ (L27); no fraction of R; SE(Z) is a sampling SE over F's sequences, no law assumed.
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision: PASS
- Objects, readings and branches as round 3 (η*_B, η*_m, η*_D: O4's Φ₁ minimiser [truncation: order 1, R dropped, kernel at θ; CE G to order 2 in the loss]; s_A the real-loss line optimum on set A capped at ρ̂₃₂; (u)/(a)/(b-mem)/(b-op)/(c) design routings from one-step measurements; (c) "not a closure" (L15)). No end-loss claim, bar, fraction of R, Gaussian, per-mode weight or §8 item as theory. Cap-set reading and stop rule as round 3 (allowed).
- New reading (L8): "for a resolvable state (Dn > 0) R > 0.5 ⟺ mean(Z) > 0". Re-derived: L7 defines R(η) = N/Dn with N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), each ΔL_F a mean over F's 2048 sequences, so R is a ratio of means over the same sequences (not a mean of per-sequence ratios). mean(Z) = N − 0.5·Dn exactly, and for Dn > 0, N/Dn > 0.5 ⟺ N − 0.5·Dn > 0. Resolvability ("Dn ≥ 2 SE_Dn and Dn ≥ 1e-4", L8) guarantees Dn > 0, so the sign of Dn is checked before the equivalence is used. Exact; no new mathematics (L45 agrees).

### Delta, rev 3 → rev 3.1
1. **S1 (STRUCTURAL, round 3): RESOLVED.** The count now reads "Z_i = N_i − 0.5·Dn_i over F's 2048 sequences (paired per-sequence terms); SE(Z) the paired sample SE ... counts above 0.5 if mean(Z) ≥ 2 SE(Z), below 0.5 if mean(Z) ≤ −2 SE(Z), else it is indeterminate" (L8). The sampling unit is the sequence; N_i and Dn_i are formed on the same F sequences (paired); s_A is chosen on the independent set A (L26), so there is no selection on F. The delta-method SE_R survives only as "Readout (labelled, not used for the count) ... [truncation: first order in SE_Dn/Dn], printed only" (L7). Rules (a)–(c) now say "counts above/below 0.5" (L12–L15); precision line reads "outside 2 SE(Z)" (L17).
2. **Cap-set exclusion: reclassified STRUCTURAL** (CHANGES 2), content as round 3 plus W1 per-arm wording (L9). Audited on substance in round 3: PASS. Classification finding closed.
3. **W1–W5 applied verbatim:** W1 per-arm cap-set and its count per branch (L9, L39); W2 "diagnostic" = a quantity computed at θ (L6, L38); W3 which (u) printed (L16); W4 "at ≥ 2 states where both hold" in (b-mem), (b-op) (L13, L14); W5 the one-login-node rule replaces the superseded quote (L37). Prediction inserted verbatim and attributed (L31).
4. **No other structural change** in the diff (cost unchanged, L34; R-H0a/b/c unchanged apart from wording).
- **WORDING (non-blocking):**
  - W6: "plus the η's set-D SE propagated through ΔL_F's slope" (L8) is a linearisation; label it "[truncation: first order in SE_η]". It only widens SE(Z), so it cannot make a state count wrongly on the narrow side; at a line optimum the slope is near 0.
  - W7: the 2-SE rule is per state and per arm, applied at up to 3 late states × 3 arms; say "per state, 2 SE; no family-wise error claim" next to the 1-seed, preliminary label (R-S2).

### R-H7: every quantity the branches read, against open results
- Read by the branches: η*_B (SOAP's m, G_B on step k's batch), η*_m, η*_D (g_D, G_D on set D), s_A (real loss on set A), ρ̂₃₂ (batch k32 root test on unit-normalised u), ΔL_F on F, cap-set flags.
- Checked against open misses (`grep "| missed |"` over active/gates/notes/*_theory.md, MISS-ROUTED lines, active/inbox why-tasks):
  - MSEgap / OH1v4 CE misses (ppool gain, N̂_eff, T*, paired ends): D3 uses no gain estimator (fixed-β memory M-a, SOAP's own m), CE only. Not read.
  - p7r5_item2 why-task (2026-11-30_1606): (H1) failure of lagged right-hand sides, and `a1s1b_red.rho_of` float64 overflow at order 32 for ρ̂ ≲ 1.5e-5. D3 has no lag (kernel at θ; O4 needs only (H3)), and normalises u to unit norm before the root test and rescales ρ̂ (L27, L39), which is exactly that why-task's fix; a residual overflow would be a non-finite diagnostic → INVESTIGATE (L38).
  - P1_rough (missed modal): "k32 stays"; batch k32 within factor 2 of the order-32 reference at 40/40 CE points (F21, cited L21); its >2× failures are MSE. D3 is CE only, and R is not the focus (CHARTER L401).
  - P2 corner a θ_150 "4x high" and OH1r3 η* shrinkage (pi1 noise): facts cited as such (F20) or about a different estimator; no branch rests on a prediction they falsified.
- No branch rests on an open miss without a hold: **PASS**.

### Items (rev 3.1)
- **R-H0:** PASS (Decision L4–L17, Needed? L19–L22, Lookups L44–L45).
- **R-H0a: PARTLY_ANSWERED** (L20: η* exact for Φ₁ by O4, O5, the cap E10, E11, E2; not decided: where η* sits against the real optimum, and the m/G split).
- **R-H00:** PASS (decision named; factor 2 in R read outside 2 SE(Z), now valid at the edge states; effort small).
- **R-H1:** PASS (objects named and labelled; stand-ins named; R a labelled readout).
- **R-H1b:** N/A now (`bench/d3_scale.py` being written). Code audit must trace: η*_B, η*_m, η*_D against DESIGN O4 (L102–103) with H_ℓ in G (L78); uᵀGu by JVP; u normalised before the root test, ρ̂₃₂ rescaled; every η and the s_A grid capped at ρ̂₃₂, per-arm and s_A cap-set flags; s_A on set A (seed 31021), all scores on F (seed 31002), TF32 off; N_i, Dn_i paired per sequence on F; mean(Z), SE(Z) per arm and state; resolvability (Dn ≥ 2 SE_Dn, ≥ 1e-4) checked before the side is read; the η's set-D SE and its propagation; per-arm exclusion and cap-set count per branch; precedence in list order with the (u) reason; diagnostics vs scored-step classification; F20 corner a at θ_150 to 1e-6.
- **R-H2:** PASS. **R-H2a:** PASS (exact paired statistic for the decision; SE_R a labelled readout). **R-H2b0/R-H2b:** N/A (no runs). **R-H3:** PASS (delta-method truncation labelled; W6). **R-H6:** PASS (0.5, 2 SE, 1e-4, ρ̂₃₂/2, 5 of 6 disclosed thresholds of an interim one-seed test, L8 extract item 8). **R-H7:** PASS (above). **R-H8:** PASS (cost ≈ 2.5e12 flops, 10–15 min, unchanged; prediction below). **R-H11:** PASS (1 seed, 6 states, CE, single-problem, preliminary, L42; W7). **R-H14:** PASS (revisions narrow the contract).

### Prediction (unchanged from round 3)
- [exact] η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m·u / g_D·u.
- [facts-based, 1 seed] θ_585 resolvable (75%), s_A cap-set there (65%); θ_545 resolvable (50%), counting on a side 35%; θ_500 not resolvable (60%); η*_m/η*_D ≥ 3 at ≥ 4 of 6 (65%); η*_B/η*_m in [0.5, 2] at ≥ 4 of 6 (60%).
- Branches: (u) 45%, (a) 25%, (b-mem) 10%, (b-op) 5%, (c) 15%. No end-loss prediction (L191).

VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=f6142a701cdac9e3b7c31d0e0e62b9ee items=R-H0a
ROW: PASS
SIGN gate=D3 role=theory rule=ROW verdict=PASS by=theory_admin:tm4 contract_md5=f6142a701cdac9e3b7c31d0e0e62b9ee items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b code trace, rev 3.1 staged code (tm4)
theory_admin:tm4 (fork), 2026-11-30, at COORD term 2's brief (socket 1946880; requested by code_auditor:cam). Contract bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D3-o4-scale-on-soap-rev3.1.md md5 f6142a701cdac9e3b7c31d0e0e62b9ee (verified). Staged code (verified): $SCRATCH/hn_logs/held/D3/code_r31/bs_optimizer/bench/d3_scale.py md5 ead875e63e6eb3a3d2d8abc0f7181654, run_d3.sh md5 36a59a295c2553f7627d1f56dece27f8; TRACE.md md5 c8d7900761f77ad913f4935e9776723b (cross-checked against the code, not relied on). Published soap.py d90c23e2042f506e7f6919e286a5982f. CPU smoke read in full: $SCRATCH/hn_logs/held/D3/smoke_cpu_r31/run_20261130_171049_308288 (onestep.log, repro1/2.log, states.log, branch_test.log, refuse_*.log, provenance.txt).
RULES_AT: 1708912 HEAD: b4ca758 FRAME_DIFF: read (CHARTER appendix: one login node, login-GPU runs as a class, D6 rev 4 owner line, two-blocks step-back, reading the theory, structural changes after a pass, MACHINERY workers, mechanical lines by script, derive-don't-recombine; SWARM_SETUP: workers as forks, structural-after-pass. None changes the R-H1b trace.)
RULINGS touched: BEST_STEP L9 "The only cap is the edge of R ... There is no ball, damping, radius, fraction or trust level" (cap = rho32 itself, RCAP = 1.0, d3_scale.py:118; 0.999 only in the F20 reproduction, :439–440, labelled; obeyed). L191 "Anything about more than one step or about the final loss" (docstring :4, one step; obeyed). L23 "No distributional form" (only sample moments and delta-method SEs; obeyed).

### Trace (theory/contract statement → code line → verdict)
| quantity | theory / contract | code (d3_scale.py) | verdict |
|---|---|---|---|
| u | SOAP's own step d_SOAP = θ_{k+1} − θ_k, c = 1 (contract L2, L6) | replay :265–278 (dS = p after opt.step − th); bit-exact against pins :354–357, :447–450 | agree |
| m | SOAP's bias-corrected first moment of call k+1 (incl. step k's batch), t = soap.py's own count (soap.py:163, :180) | soap_parts :311–334: ea = exp_avg·0.9 + 0.1·rot(g) (published SOAP stores exp_avg in the rotated basis: soap.py:167, :176), m = Q ea Qᵀ; t = step+1 :328; mh = m/(1−0.9^t) :565; step rebuilt to ≤1e-4 rel or ABORT :561–563 | agree |
| G, H_ℓ | G = ΨᵀH_ℓΨ/N, H_ℓ = diag p − ppᵀ per position (DESIGN L78) [truncation: CE loss to order 2] | jvp_terms :374–387: b_i = mean_t(Σp dz² − (Σp dz)²) = dzᵀH_ℓdz; mean over sequences = uᵀGu with N = nT; cross-checked vs sg.Gv on D and B to 1e-6 (:590–602; smoke 0–1.5e-16) | agree |
| g·u | ∇L·u, same normalisation as G | a_i = mean_t (softmax − onehot)·dz :382–383; cross-checked vs big_grad(D)·u (:591–593) | agree |
| η*_B, η*_m, η*_D | DESIGN O4 L102–103: η* = −ḡ·u/(uᵀGu) [exact for Φ₁; truncation: order 1, R dropped, kernel at θ]; labels per contract L6 | :608: B = −mh·u/uᵀG_B u, m = −mh·u/uᵀG_D u, D = −g_D·u/uᵀG_D u; labels :621–622 | agree |
| SE(η*_m), SE(η*_D) | set-D per-sequence delta method (contract L6) | :609 (η*_m = −c/b̄: |c|·s_b/(√n b̄²)); se_ratio :536–543 (−ā/b̄, with covariance) | agree; η*_B none (design's own value) |
| cap ρ̂₃₂(u) | root test order 32 on step k's batch along u/|u|, rescaled (contract L27; P7 overflow fix) — a labelled estimate, never R (E10; CHARTER L401) | :568–571 (root_test on scale(u,1/|u|), xB; ρ = r/|u|), root_test :390–400 (series.taylor, rootR.radius_from_norms; order 24 = prefix); label :575–577; r_lin reported only :572–577 | agree |
| η capping | every η capped two-sided at the cap; cap-set flag (contract L6, L9) | :616–622 | agree |
| s_A | real-loss line optimum on A (seed 31021), capped grid (E7; contract L6) | :624–640 (45 log points over 3 decades up to the cap, + s = 1 if 1 < cap); cap-set iff top point :638; "lo" at bottom | agree; A independent of F (no selection on F) |
| N_i, Dn_i | N_i = L_i(θ+u) − L_i(θ+ηu), Dn_i = L_i(θ+u) − L_i(θ+s_A u), paired on F (contract L7–L8) | paired :546–549, used :662, :667; per-sequence CE mean = sg.loss_on checked to 1e-12 :652–656 | agree |
| resolvability | Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 (KG1), before any side is read (contract L8) | :663–664; side only if resolvable :696–698 | agree |
| Z rule | Z_i = N_i − 0.5 Dn_i; mean(Z) ≥ 2 SE(Z) above, ≤ −2 SE(Z) below, else indeterminate; SE with the sequence as unit (contract L8) | :672–674 (z_i, mean, sd(unbiased)/√n), side :699–700; R ratio of means, so mean(Z) > 0 ⟺ R > 0.5 for Dn > 0 | agree |
| SE_η propagation | the η's set-D SE propagated through ΔL_F's slope [truncation: first order in SE_η] (contract L8; tm4 W6) | :675–682: slope = −mean a_i at θ+ηu on F (one JVP), dropped when the cap binds by > 2 SE_η; label :682 | agree with the contract (see C1 below on the contract's own rule) |
| R, SE_R | readout only, delta method [truncation: first order in SE_Dn/Dn] (contract L7) | :685–693 (covariance of the means :686); R = 1, SE_R = 0 when both cap-set :691–692; not used by branch() | agree |
| cap-set per arm | arm's η and s_A both cap-set → R = 1, counts for (a) labelled, excluded from (b-mem)/(b-op)/(c) with counts printed (contract L9; W1) | both_cap_set :669; branch :709–720 (excl over the arms of each condition), counts printed :716–720, :726–737 | agree |
| branch precedence | (u)<2 resolvable late; (a); (b-mem); (b-op); (c); else (u), which (u) printed (contract L10–L16; W3) | branch :705–739; 8 synthetic cases pass (branch_test.log: "BRANCH TESTS OK (8 cases)") | agree |
| (a) second clause | ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6, sign without 2 SE, N and SE_N printed (contract L12) | :717 (N_B ≥ 0 over all rows), printed :811–812 | agree |
| stop markers | non-finite scored loss → class (i) "left R or unclassified", INVESTIGATE if |s| ≤ ρ̂₃₂/2; non-finite or non-positive diagnostic (computed at θ) → INVESTIGATE, code defect (contract L38; E10.5; CHARTER L390) | :578–580, :587–589, :611–613 (diagnostics → investigate, exit 8 :794–795); :629–632, :646–651 (class i, exit 9) | agree |
| TF32 / float64 | TF32 off at draws and measurements (KG2), float64 | draw_sets :417–419; F64 throughout | agree |

### Findings
- **C1 (contract-level, STRUCTURAL; R-H2a, R-H3 — missed by tm4's own rev 3.1 pass).** The count's SE(Z) carries the η's set-D SE through ΔL_F's slope at first order (contract L8; code :675–682, faithful). The first-order term's error is O((SE_η/|η|)²) relative and is unstated; near the line optimum the slope → 0, so the propagated term → 0 while the real spread of N from the η uncertainty is second order (≈ ½|∂²ΔL_F/∂η²|·SE_η²) — SE(Z) is then understated exactly in the regime where R ≈ 1 is read. The smoke shows the range can be left: state 35, η*_D 6.635 with SE_η 6.203 (SE_η/|η| = 0.93; ND = 16 on the tiny model). This is the same class as rev 3's S1 (a first-order SE read outside its range in the count). Fix (one clause + two scores): per arm and state, print SE_η/|η| and the second-order term (ΔL_F at η ± SE_η on F, two extra scores, ≈ 2×64 F per arm-state, or the second derivative from one more JVP); where the second-order term exceeds the first-order one, or SE_η/|η| > 0.3, the arm's side at that state is "indeterminate (first order in SE_η outside range)". Affects η*_m and η*_D only (η*_B has no sampling SE), hence (b-mem), (b-op), (c). Needs a contract revision (decision-rule change) and the code change; R-H1b on the code itself is unaffected.
- **W1 (WORDING / code condition).** P(m) round-trip is reported, not aborting (:557–563). D3 reads m (mh), never P(m); P(m) rel measures the non-orthogonality of the float32 bases (F20: 3.0e-4 at θ_150; smoke 3–4e-3), which bounds the ambiguity of m's original-space form and so of η*_B, η*_m at that relative size, far below the ±10% η precision (contract L17). The contract does not mention it; allowed. Add a bound so it cannot silently reach the precision: INVESTIGATE if P(m) rel > 1e-2.
- **W2 (WORDING).** SWARM_SETUP §2b: the smoke runs the tiny model, where no prediction applies; the check against values is d3_repro (F20 corner a to 1e-6). Say so in the RUN PLAN note so the smoke is not read as a value check.
- Smoke verdict: all modes rc 0; "D3 REPRO OK" (smoke reference), "STATE <k> OK" ×3, "D3 ONESTEP OK", branch step 1 (u) as expected for 1 resolvable late state; no INVESTIGATE, no class (i), no non-finite value; JVP cross-checks 0–2.4e-16; refusal tests behave (refuse_*.log). Note k = 15, 25 show all three arms cap-set with R = 1 by construction (labelled), as the contract allows.

VERDICT (R-H1b): PASS for the code against the signed contract and the theory; C1 is a STRUCTURAL finding on the contract's count rule (rev 3.2 needed before d3_onestep is read).
SIGN gate=D3 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm4 contract_md5=f6142a701cdac9e3b7c31d0e0e62b9ee items=R-H1b

## Round 5: D3 rev 3.2 — theory admin tm4 (fork), 2026-11-30, gate round (delta, C1), brief from active_admin:am3 (socket 1205759, verified against ROSTER.json at 2874501)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1717_active-admin_D3-o4-scale-on-soap-rev3.2.md`, md5 babeda83d0627ba3cf53fcfd71e21a57 (verified); C1 extract `2026-11-30_1717_active-admin_D3-rev3.2-C1-extract.md` read first; diff read against rev 3.1 (f6142a70…). The C1 finding and its fix outline are tm4's own (R-H1b trace above); the fix as drafted is re-derived here, not taken on trust. Not the author.
RULES_AT: 1708912 HEAD: 1671edd FRAME_DIFF: read (CHARTER/SWARM_SETUP since 1708912 as in the R-H1b trace above, plus derive-don't-recombine (68c9b8f), workers as forks; none changes this row's items)
RULINGS: BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed (every η, s_A and the new η ± SE_η points capped at the labelled ρ̂₃₂, L9, L27); L21 "No damping value, radius or fraction as an input ... no partial sum is a result" — obeyed (the propagation is labelled a truncation, not a result); L23 "No distributional form (no Gaussian) is assumed" — obeyed in the text (no law named); see S2 for where the rule's guarantee silently depends on the law of δ; L191 "Anything about more than one step or about the final loss" — obeyed (L2: one step, end loss not predicted).
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision: PASS
- Objects, readings and branches unchanged from round 4 (η*_B, η*_m, η*_D: O4's Φ₁ minimiser [truncation: order 1, R dropped, kernel at θ; CE G to order 2]; s_A the capped real-loss line optimum on A; Z rule exact for the ratio of means with Dn > 0 checked first; (c) "not a closure"). New text (L9) is a decision rule on an estimate's range, not a claim about a theory object. No end-loss claim, bar, fraction of R, Gaussian or per-mode weight. PASS.

### C1 against the rev 3.1 → 3.2 diff, derived
Setting: arm η̂ (η*_m or η*_D) is a set-D estimate of the arm's scale; write η̂ = η + δ with E δ ≈ 0, E δ² = SE_η². The count reads Z(η̂) on F; N(η) = ΔL_F(η) − ΔL_F(1) depends on η through ΔL_F only.
- **(a) Which "second-order term" and is it the right one.** By Taylor in δ (ΔL_F is analytic inside ρ(u), O5): N(η + δ) = N(η) + N'δ + ½N''δ² + O(δ³). The contract's t₂ = ½|ΔL_F(η+SE_η) + ΔL_F(η−SE_η) − 2ΔL_F(η)| (L9) is the central second difference = ½|N''|SE_η² + O(SE_η⁴) — exactly the magnitude of the second-order term, and its expectation: E[½N''δ²] = ½N''SE_η² is a **bias** of known sign (sign of N''), law-free; the first-order term t₁ = |N'|SE_η is a spread with mean zero. Its variance adds ¼N''²(E δ⁴ − SE_η⁴) = t₂²(k_δ − 1) and a skew cross-term N'N''E δ³, both law-dependent (k_δ, E δ³ of η̂ are not measured). So t₂ is the right object, and its finite-difference step is SE_η-scaled as it should be; the three scores are on the same F sequences, so its own sampling noise is paired and small, but its SE is not printed (WORDING).
- **(b) The test "t₂ > t₁ → indeterminate" is the wrong rule — STRUCTURAL S2 (R-H2a, R-H0p reading).** Two defects:
  1. **It removes exactly the arms that recover the headroom.** At the line optimum N' = 0 (s_A maximises ΔL_F along u; on F ≈ A), so t₁ → 0 while t₂ = ½|N''|SE_η² > 0, and the rule marks the arm indeterminate for any SE_η > 0. An arm with η ≈ s_A has R ≈ 1 — the clearest "counts above 0.5" case — and becomes uncountable. So (b-mem) (needs R(η*_D) above 0.5) cannot fire when O4 on set D nails the scale, and (b-op) likewise for η*_m: the rule selects on the outcome. The contract notes the regime ("near the line optimum t₁ → 0, t₂ does not", L9) but draws the wrong conclusion: the side there is decidable — N has a maximum, so η-uncertainty only lowers N, and the question is whether N stays above 0.5·Dn over the band.
  2. **Where t₂ ≤ t₁ the 2-SE margin is not kept.** SE(Z)² = SE_paired² + t₁² omits the bias (up to t₂ ≤ t₁ ≤ SE(Z)) and the variance t₂²(k_δ − 1). Worst admissible case (t₁ dominant, t₂ = t₁): the margin mean(Z) ≥ 2 SE(Z) leaves (2 − 1)/√(1 + (k_δ − 1)) = 1/√k_δ of the true SE — 0.58 at k_δ = 3, lower for heavier tails. "Read only outside 2 SE(Z)" (L18) is then not true, and how far it fails depends on an unmeasured law (L23 caution).
  - **Fix (exact in N, law-free in shape, same cost):** drop the linearisation for the count. Score ΔL_F on F at η̂ − 2SE_η and η̂ + 2SE_η (clipped to [0, ρ̂₃₂], flagged) in place of η̂ ± SE_η — the same two extra scores — and let an arm-state **count above 0.5 only if mean(Z) ≥ 2 SE_paired(Z) at all three points η̂, η̂ ± 2SE_η; below only if mean(Z) ≤ −2 SE_paired(Z) at all three; else indeterminate**. This evaluates N, so no derivative and no law of δ beyond the 2-SE band convention the rule already uses; at the optimum the band edges are scored directly (no spurious indeterminacy); a band clipped at 0 (r_η ≥ 0.5) scores N(0) = −ΔL_F(1) and will usually be indeterminate, correctly. Keep t₁, t₂ and SE(t₂) as printed readouts.
- **(c) The 0.3 limit.** The rationale in the text ("the neglected relative error is O(r_η²) ≈ 0.09, inside the ±10% η precision", L9) governs the wrong thing for the propagation: the linearisation of N in δ fails at SE_η ≈ 2|N'/N''| (t₂/t₁), not at a fixed r_η = SE_η/|η|. But r_η is the right quantity for a different, real condition: η̂ = −ā/b̄ is a ratio of set-D means, and its delta-method SE_η (d3_scale.py :536–543, :609) is itself first order, with relative bias and SE error O(r_η²) (dominated by (SE_b̄/b̄)²). So 0.3 is derived at first order from the stated ±10% η precision (r² ≤ 0.1 → r ≤ 0.32; L18) as **the validity limit of SE_η itself**, and the decision may depend on it (it gates arms) — R-H6 (c) satisfied by that derivation. Keep 0.3 with this reason (WORDING W8 below); under the S2 fix it remains needed, since the ±2SE_η band is only as good as SE_η.

### Rest of the diff
- P(m) round-trip rel > 1e-2 → INVESTIGATE (L40): applied (tm4 W1). Smoke is a mechanics check, value check is d3_repro (L38): applied (tm4 W2). W6 label applied (L8), but with the ratio named as SE_η/|η| — see W8.
- No other structural change. Cost: 2 extra F-scores × 2 arms × 6 states × 64 F = 1,536 F ≈ 1.5e3 F; 1.65e4 F × 1.51e8 = 2.49e12 + D terms ≈ 2.7e12 flops (L35): arithmetic checks. The S2 fix moves the two points, cost unchanged.
- **WORDING (non-blocking):**
  - W7 (carried from round 4, not applied in 3.1 or 3.2): "per state, 2 SE; no family-wise error claim" next to the 1-seed, preliminary label (L43) (R-S2).
  - W8: re-word the 0.3 rationale as the validity limit of the ratio estimator's SE_η (first order in r_η, from the ±10% η precision), and the propagation's truncation as "first order in SE_η·|N''/N'|" (not "in SE_η/|η|") (L8, L9).
  - W9: print SE(t₂) (paired over F) with t₂ if t₂ is kept as a readout.

### R-H7: every quantity the branches read, against open results
- Unchanged set from round 4 plus N at η̂ ± SE_η (or ± 2SE_η under the fix) on F, same model, same cap. Open misses re-checked (MSEgap / OH1v4 ppool, N̂_eff, T*; p7r5_item2 rho_of; P1_rough; D6 MSE hold): none is read by D3 (no gain estimator, no lag, u normalised before the root test, CE only). PASS.

### Items (rev 3.2)
- **R-H0:** PASS (Decision L4–L18, Needed? L20–L23, Lookups L45–L46).
- **R-H0a: PARTLY_ANSWERED** (unchanged: η* exact for Φ₁ by O4; O5; cap E10; E11; E2; not decided: η* against the real optimum here, and the m/G split).
- **R-H00:** PASS (decision, factor 2 in R, effort small).
- **R-H1:** PASS (objects and stand-ins labelled).
- **R-H1b:** N/A for the contract; the code change is owed to the code audit: the two extra F-scores (at η̂ ± 2SE_η under the fix), clipping and flag, the three-point side rule, r_η > 0.3 → indeterminate, P(m) > 1e-2 → INVESTIGATE, printed t₁, t₂, SE(t₂).
- **R-H2:** PASS. **R-H2a: FAIL** (S2: the range rule removes the arms with R ≈ 1 and keeps the first-order SE where the 2-SE margin can fall to 1/√k_δ; an exact evaluation at the same cost is available). **R-H2b0/R-H2b:** N/A (no runs). **R-H3:** PASS (truncations labelled; W8 corrects the named ratio). **R-H6:** PASS (0.3 derived at first order from the ±10% η precision as SE_η's validity limit; other thresholds disclosed as round 4). **R-H7:** PASS. **R-H8:** PASS (cost 2.7e12 flops, 11–16 min; prediction below). **R-H11:** PASS (1 seed, 6 states, CE, single-problem, preliminary; W7). **R-H14:** PASS (each revision narrows a finding; not a loop).

### Prediction
- [exact] as round 4: η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m·u / g_D·u.
- [facts-based, 1 seed] r_η > 0.3 for η*_D at ≥ 1 resolvable late state (35%; ND = 1024 vs the smoke's 16); for η*_m (20%).
- As written (range rule t₂ > t₁): η*_D or η*_m marked indeterminate at ≥ 1 resolvable late state (60%) — mostly near-optimal arms; branches (u) 50%, (a) 25%, (b-mem) 6%, (b-op) 4%, (c) 15%.
- With the S2 fix: branches as round 4 — (u) 45%, (a) 25%, (b-mem) 10%, (b-op) 5%, (c) 15%. No end-loss prediction (L191).

VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=babeda83d0627ba3cf53fcfd71e21a57 items=R-H0a
ROW: FAIL
SIGN gate=D3 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=babeda83d0627ba3cf53fcfd71e21a57 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 6: D3 rev 3.3 — theory admin tm4 (fork), 2026-11-30, gate round (delta, S2), brief from active_admin:am3 (socket 1205759, verified against ROSTER.json at 2874501)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1721_active-admin_D3-o4-scale-on-soap-rev3.3.md`, md5 600a372654aa558d6ad317c398444c74 (verified); extract `2026-11-30_1721_active-admin_D3-rev3.3-threepoint-extract.md` md5 583396ed… read first; diff read against rev 3.2 (babeda83…). The three-point rule is tm4-sourced text (round 5, S2 fix): re-derived below, not accepted on authorship (FORK_CHECKLIST item 3). Not the author.
RULES_AT: 1708912 HEAD: c8d9068 FRAME_DIFF: read (CHARTER/SWARM_SETUP since 1708912: one login node; "Where code runs" (GPU runs to the emptiest login GPU); D6 rev 4 / no drop for drafting; two-blocks step-back is for loops; workers as forks; structural changes after a pass; MACHINERY workers; mechanical lines by script; derive-don't-recombine. None changes this row's items; "Where code runs" bears on wording W12)
RULINGS: BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed (every η, s_A and the band points η̂ ± 2SE_η clipped to the labelled ρ̂₃₂ estimate, L9, L28); L21 "No damping value, radius or fraction as an input ... no partial sum is a result" — obeyed (t₁, t₂ labelled readouts, not results); L23 "No distributional form (no Gaussian) is assumed" — obeyed (the rule needs no law of δ; see (i) for the shape hypothesis it does need); L191 "Anything about more than one step or about the final loss" — obeyed (L2: one step, end loss not predicted).
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision: PASS
- Objects, readings and branches unchanged from rounds 4–5 (η*_B, η*_m, η*_D: O4's Φ₁ minimiser [truncation: order 1, R dropped, kernel at θ; CE G to order 2]; s_A the capped real-loss line optimum on A; Z rule exact for the ratio of means with Dn > 0 checked first; (c) "not a closure"). The new text (L9) is a decision rule on an estimate's uncertainty band, not a claim about a theory object. No end-loss claim, bar, fraction of R, Gaussian or per-mode weight. PASS.

### S2 against the rev 3.2 → 3.3 diff, re-derived
Setting as round 5: η̂ = η + δ, E δ² ≈ SE_η² (set-D delta-method SE, valid for r_η ≤ 0.3, round 5 (c)); Z(η) = N(η) − 0.5·Dn with N(η) = ΔL_F(η) − ΔL_F(1).
- **(i) Is "all three points clear on the same side" a valid decision for the side given η̂'s error?** Dn = ΔL_F(s_A) − ΔL_F(1) does not depend on the arm's η (s_A is fixed on the independent set A; L7), so Z(η) has the η-shape of ΔL_F(η) = L_F(θ) − L_F(θ + ηu). The rule's claim is that min over the 2-SE band [η̂ − 2SE_η, η̂ + 2SE_η] of mean Z clears (above) — resp. the max clears (below). Three point values bound the band's min/max exactly when ΔL_F has no interior local minimum on the band (for "above") / no interior local maximum (for "below"): true if ΔL_F is concave on the band (L_F convex along u there — which holds near the line optimum, where L_F along u has a local minimum, and in a neighbourhood of it by continuity of the second derivative inside ρ(u), O5), or monotone on the band (the descending part between s = 1 and s_A). The ends alone suffice in either case; the centre point adds nothing for those shapes but costs nothing (it is scored anyway). The bound fails only if L_F along u has a local maximum (resp. a second local minimum) strictly inside the band — not excluded by the theory. So the rule is exact under a **shape hypothesis that the text does not state** (L9 says "This evaluates N, so no derivative and no law of δ", which is true at the three points but not for the band). This is a hypothesis to state and check, not a defect of the rule: the s_A grid on A (L6, L28) already evaluates ΔL along u on a grid; printing whether ΔL_A has an interior local extremum inside each arm's band is free. → **WORDING W10** (not STRUCTURAL: generic losses along a descent direction near the optimum are unimodal on a 2-SE band, and the check costs nothing; if it fails at a counting state the arm-state should be read as indeterminate — the proposer may make that the rule at the next revision).
- **Each point's SE_paired(Z):** F-sampling only, η held fixed at each point — correct for a min/max-over-band test (the η-uncertainty is carried by the band, the F-uncertainty by the 2 SE_paired at each point); F, A and D are disjoint sets, so η̂ (D), s_A (A) and the scores (F) are independent, no selection on F. Coverage per point: one-sided 2 SE; with the band as a 2-SE convention the decision is conservative relative to either alone. Stated as "per state, 2 SE; no family-wise error claim" (L43, W7 applied). PASS.
- **(ii) Band leaving [0, cap):** L9 "clipped to [0, ρ̂₃₂], flagged when clipped". Upper clip: an arm's step is capped at ρ̂₃₂ (L28), so band values beyond the cap are not steps the arm can take; scoring at the cap is the capped step (cap-set flag applies; any non-finite loss there is class (i) by the stop markers, L39). Lower clip: N(0) = −ΔL_F(1) (L9), correctly read as usually indeterminate; with r_η > 0.3 already indeterminate (L9), the lower clip binds only for 0.3 < r_η — i.e. never on a counting arm-state (clip at 0 needs 2SE_η ≥ |η̂|, r_η ≥ 0.5). Handled and stated. PASS.
- **(iii) Multiplicity:** three points per arm-state, each at 2 SE_paired; W7 present (L43). PASS.
- **(iv) Cost:** the two extra scores move from η̂ ± SE_η to η̂ ± 2SE_η: 2 × 2 × 6 × 64 F = 1,536 F, unchanged; total ≈ 1.65e4 F + D terms ≈ 2.7e12 flops (L35). PASS.
- **t₂ readout:** ⅛|ΔL_F(η̂+2SE_η) + ΔL_F(η̂−2SE_η) − 2ΔL_F(η̂)| = ½|N''|SE_η² + O(SE_η⁴) — correct (second difference with step h = 2SE_η is N''h² = 4N''SE_η²). Undefined when a band point is clipped (asymmetric stencil). → **WORDING W11**: print t₂ as "n/a (clipped)" when either band point is clipped.
- **S2: RESOLVED.** The t₂ > t₁ rule and the first-order SE_η term in SE(Z) are gone (L8, L9); near-optimal arms are now countable; the 0.3 limit carries round 5's derivation (W8 applied, L9, L50).

### Checklist item 2: every SE the contract states, and where its first-order form breaks
- SE_paired(Z), SE_Dn: standard errors of paired means over 2048 sequences; no ratio, no linearisation; the 2-SE convention is the only approximation (CLT for a mean). No breakdown in the decision's range.
- SE_η: delta method for a ratio of set-D means, first order in r_η; breaks where uᵀG_D u's relative SE is large or η → 0 — both make r_η large, and r_η > 0.3 → indeterminate (L9). The decision is not read there. PASS.
- SE_R: delta method, first order in SE_Dn/Dn — breaks as Dn → 0 (the edge states); it is a printed readout only, not read by the count (L7). PASS.
- t₁ (first order in SE_η·|N''/N'|, breaks at the optimum): readout only. SE(t₂): readout only. PASS.
- (a)'s 5-of-6 sign of N (L13, "the sign read without 2 SE, deliberately") is a point sign, no SE propagated; unchanged since round 4. PASS.

### Rest of the diff
- No other structural change (header, CHANGES, code conditions list updated to print the three-point means, SE_paired(Z), clip flags and the indeterminate reason — L40). The code change is owed to the code audit (R-H1b below).
- **WORDING (non-blocking):**
  - W10: state the band shape hypothesis (no interior local extremum of ΔL_F along u on [η̂ − 2SE_η, η̂ + 2SE_η]) and print, per arm-state, whether the A-grid of s_A (ΔL_A along u) shows one inside the band; if it does at a counting state, read it as indeterminate at the next revision.
  - W11: t₂ printed as "n/a (clipped)" when a band point is clipped.
  - W12: the compute line (L38) quotes "One login node for the whole swarm" for where the GPU run goes; CHARTER "Where code runs" (owner, later the same day) sends GPU runs to the emptiest login-node GPU, with sessions on login05. Re-cite.

### R-H7: every quantity the branches read, against open results (FORK_CHECKLIST item 1)
- Read by the branches: η*_B, η*_m, η*_D (O4 on batch/set-D quantities), SE_η, s_A (A-grid, capped), ρ̂₃₂ (batch k32, u normalised), N and Dn on F at η̂ and η̂ ± 2SE_η, cap-set flags. Open results re-checked: MSEgap (ppool on MSE) and OH1v4 CE T*/N̂_eff misses — no gain estimator in D3; p7r5_item2 rho_of overflow — u normalised before the root test (L28); P1_rough / F21 batch root test >2× off on MSE — D3 is CE, F21 within 2× at all 40 CE points; D6 MSE hold, DERIV S1–S3 — not read by D3. No branch rests on an open miss. PASS.

### Items (rev 3.3)
- **R-H0:** PASS (Decision L4–L18, Needed? L20–L23, Lookups L45–L46).
- **R-H0a: PARTLY_ANSWERED** (unchanged: η* exact for Φ₁ by O4; O5; cap E10; E11; E2; not decided: η* against the real optimum here, and the m/G split).
- **R-H00:** PASS (decision, factor 2 in R, effort small).
- **R-H1:** PASS (objects and stand-ins labelled).
- **R-H1b:** N/A for the contract; owed to the code audit of `bench/d3_scale.py`: the two extra F-scores at η̂ ± 2SE_η with clip to [0, ρ̂₃₂] and flag; Z_i paired per sequence at each of the three points; the three-point side rule and its indeterminate reasons; r_η > 0.3 → indeterminate; t₁, t₂ (⅛ second difference, n/a when clipped), SE(t₂) printed only; P(m) > 1e-2 → INVESTIGATE; W10's A-grid band check if added.
- **R-H2:** PASS. **R-H2a:** PASS (S2 resolved; the rule evaluates N at the band points, exact under the stated-to-be shape hypothesis, W10). **R-H2b0/R-H2b:** N/A (no runs). **R-H3:** PASS (truncations labelled; W10 names the shape hypothesis). **R-H6:** PASS (0.3 derived at first order from the ±10% η precision as SE_η's validity limit; 2 SE disclosed convention). **R-H7:** PASS. **R-H8:** PASS (cost 2.7e12 flops, 11–16 min; prediction below). **R-H11:** PASS (1 seed, 6 states, CE, single-problem, preliminary; per state, 2 SE; no family-wise claim). **R-H14:** PASS (each revision narrows a finding; not a loop).

### Prediction (unchanged from round 5 with the S2 fix; inserted verbatim at L32)
- [exact] η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m·u / g_D·u.
- [facts-based, 1 seed] r_η > 0.3 for η*_D at ≥ 1 resolvable late state (35%); for η*_m (20%). A band point clipped at the cap at ≥ 1 late arm-state (30%). W10's band check finds an interior extremum at a counting arm-state (≤ 5%).
- Branches: (u) 45%, (a) 25%, (b-mem) 10%, (b-op) 5%, (c) 15%. No end-loss prediction (L191).

VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=600a372654aa558d6ad317c398444c74 items=R-H0a
ROW: PASS
SIGN gate=D3 role=theory rule=ROW verdict=PASS by=theory_admin:tm4 contract_md5=600a372654aa558d6ad317c398444c74 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 7: D3 rev 3.4 — theory admin tm4 (fork), 2026-11-30, gate round (delta, S3), brief from active_admin:am3 (socket 1205759, verified against ROSTER.json)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1728_active-admin_D3-o4-scale-on-soap-rev3.4.md`, md5 b89a5d8c4e7f6fa59892d160a4a30b53 (verified); diff read against rev 3.3 (600a3726…): header, L9 (the "below" clause), CHANGES rev 3.4. The S3 clause is tm4-sourced (D1_theory.md L164–207): re-derived below, not accepted on authorship (FORK_CHECKLIST item 3).
- **tm4 miss recorded (calibration candidate):** round 6 (rev 3.3, L291–347) passed the three-point rule on both sides; its "below" side needs the band MAXIMUM, which three points do not bound when ΔL_F is concave with its maximiser inside the band. Found only in D1 rev 2.2 (S3). Below: the S3 clause as applied here (s_A) does not close it either — a second tm4-sourced gap.
RULES_AT: 1708912 HEAD: be1cd24 FRAME_DIFF: read (CHARTER/SWARM_SETUP since 1708912 as in round 6, plus "Login-GPU runs as a class", "Where code runs", cheaper calibration, workers as forks of the active master; none changes this row's items)
RULINGS: BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed (band points and s_A clipped to the labelled ρ̂₃₂ estimate, L9, L28); L21 "No damping value, radius or fraction as an input ... no partial sum is a result" — obeyed (t₁, t₂ readouts only); L23 "No distributional form (no Gaussian) is assumed" — obeyed (the rule needs only a shape hypothesis, below; no law of δ); L191 "Anything about more than one step or about the final loss" — obeyed (L2: one step, end loss not predicted).
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision: PASS
- Objects, branches, cap, stop markers unchanged from round 6; the change (L9) is a decision rule on an estimate's uncertainty band, not a claim about a theory object.

### S3 against the rev 3.3 → 3.4 diff, re-derived
Setting (round 6): Dn does not depend on the arm's η (L7), so Z(η) = ΔL_F(η) − ΔL_F(1) − 0.5·Dn has the η-shape of ΔL_F along u on F. Band [a, c] = [η̂ − 2SE_η, η̂ + 2SE_η], midpoint b = η̂, spacing h (h₁, h₂ when clipped). "Above" needs min_band Z ≥ 2 SE; "below" needs max_band Z ≤ −2 SE.
- **(a) "Above" unchanged — correct under the stated hypothesis.** L9 now states it: "The three points bound the band's minimum where ΔL_F is concave or monotone on it". A concave or monotone function has no interior local minimum, so its band minimum is at a or c, both scored. W10's check (print whether the A-grid of s_A, ΔL_A along u, shows an interior extremum inside the band) is the right free check of that hypothesis for "above" — ΔL_A and ΔL_F are the same smooth line function up to set sampling — with the caveat that it resolves only extrema wider than the grid spacing; **it is not in the rev 3.4 text** (no "grid" print in L9/L40) → owed WORDING W10 (round 6).
- **(b) "Below" with the s_A clause — NOT a bound; STRUCTURAL S4 (R-H2a, R-H3).** Under concavity the band maximum is at F's own line maximiser η_F* (clipped to the band), not at s_A, which is A's maximiser (an independent 1024-sequence set): s_A − η_F* is set-sampling noise. Two failures: (1) "s_A ∉ band" does not imply η_F* ∉ band (s_A just outside an edge, η_F* just inside); (2) for s_A ∈ band, Z(s_A) ≤ max_band Z, with shortfall ≈ ½|N''|(η_F* − s_A)², not bounded by anything the contract states. So the clause can count "below" while the band maximum is above −2 SE, feeding (b-mem) (R(η*_m) below) and (c) (R(η*_D) below). Numerical check (`$SCRATCH/hn_logs/held/masters/theory4/D3_r34_check/tent.py` md5 b5e6e706…, output 2d95e8be…; concave quadratics on a unit band, s_A = vertex + independent noise): the three points plus Z(s_A) under-read the band maximum in 99,227 of 200,000 cases.
- **Exact, free fix (no extra F-score, no s_A):** for f concave on [a, c] with equal spacing, the chord through (b, c) extended bounds f on [a, b] and the chord through (a, b) bounds it on [b, c], so max_band f ≤ U = max(f(b), 2f(b) − f(c), 2f(b) − f(a)) [exact under concavity]; with clipped spacings h₁ = b − a, h₂ = c − b: U = max(f(b), f(b) + (f(b) − f(c))·h₁/h₂, f(b) + (f(b) − f(a))·h₂/h₁). For monotone f the maximum is an endpoint. So: **an arm-state counts below 0.5 only if mean ≤ −2 SE_paired holds for all five paired per-sequence quantities Z(a), Z(b), Z(c), 2Z(b) − Z(a), 2Z(b) − Z(c)** (clipped weights as above) — valid under "concave or monotone" (the same hypothesis as "above"), exact paired SEs (linear combinations of per-sequence terms on F, no propagation). Same check: 0 violations in 200,000 concave cases; for a convex monotone case the tent alone fails (1.86 vs 7.39) and the endpoints cover it, hence all five. Looseness: exact for linear f, loose by up to the band's curvature step, so more arm-states read indeterminate (conservative). The s_A clause may be dropped.
- **Applies to D1 too:** D1 rev 2.2's S3 (D1_theory.md L164–207, tm4-sourced) proposed the s_A clause; D1 rev 2.3 (commit b77330c) applies it → same S4 there; the five-point rule is the fix for both.

### Checklist item 2 (first-order breakdown)
- Z at the three points and the two tent combinations: means of per-sequence linear combinations on F — exact paired SEs; no linearisation; the decision is read only through these. SE_η: delta method, valid for r_η ≤ 0.3 (indeterminate beyond, L9). SE_R, t₁, t₂, SE(t₂): readouts only. PASS.

### R-H7 (checklist item 1)
- Quantities read by the branches unchanged from round 6 (η*_B, η*_m, η*_D, SE_η, s_A capped, ρ̂₃₂ batch k32 with u normalised, N and Dn on F, cap-set flags). Open results re-checked: MSEgap / OH1v4 ppool misses (no gain estimator here); p7r5_item2 rho_of (u normalised, L28); F21 (k32 within ×2 at 40/40 CE points); D6 S8 (a common-F SE over batches) does not apply — D3's SE is over F's sequences, the right unit; DERIV / PERFLOP stage-3 held content is not read. PASS.

### Items (rev 3.4)
- **R-H0:** PASS. **R-H0a: PARTLY_ANSWERED** (unchanged). **R-H00:** PASS. **R-H1:** PASS. **R-H1b:** N/A for the contract; owed to the code audit: the five-point "below" test (tent combinations with clipped weights) and its indeterminate reason, plus round 6's list.
- **R-H2:** PASS. **R-H2a: FAIL** (S4: the "below" side reads a quantity that is not a bound on the band maximum, with an exact free alternative). **R-H3: FAIL** (the clause's implicit hypothesis "max at s_A or at the three points" is neither stated nor true under concavity). **R-H6:** PASS. **R-H7:** PASS. **R-H8:** PASS (below). **R-H11:** PASS. **R-H14:** PASS.
- **WORDING (non-blocking, owed since round 6, not applied in rev 3.4):** W10 (print the A-grid interior-extremum check per arm-state; hypothesis now stated at L9), W11 (t₂ "n/a (clipped)"), W12 (re-cite the compute line, L38, against "Where code runs").

### Prediction
- [exact] η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m·u / g_D·u.
- As written (s_A clause): unchanged, (u) 45%, (a) 25%, (b-mem) 10%, (b-op) 5%, (c) 15%. With the five-point rule (more "below" arm-states indeterminate): (u) 47%, (a) 25%, (b-mem) 9%, (b-op) 5%, (c) 14%. No end-loss prediction (L191).

VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=b89a5d8c4e7f6fa59892d160a4a30b53 items=R-H0a
ROW: FAIL
SIGN gate=D3 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=b89a5d8c4e7f6fa59892d160a4a30b53 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 8: D3 rev 3.6 — theory admin tm5 (fork), 2026-11-30, gate round (delta: E12 adoption; also confirms tm4's S4 against rev 3.5's five-point rule, which no theory round audited), brief from active_admin:am3 (socket 1205759, ROSTER.json active role; tm5 confirmed at 1b59f3d)
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md`, md5 93809a460ebdbe7c29380364ca64a0b9 (verified); read in full; diff against rev 3.4 (round 7) via rev 3.5/3.6 CHANGES and L8–L18; E12 read at HEAD (`theory/ESTIMATORS.md` §E12, merged by a tm5 fork; this fork did not write it). Verifier at its merged path: md5 b5e6e706… (verified).
RULES_AT: cb34432 HEAD: cd747be FRAME_DIFF: none
RULINGS: BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed (band clipped to the labelled ρ̂₃₂ estimate, cap-set points "left R or unclassified", L9, L28); L21 "No damping value, radius or fraction as an input ... no partial sum is a result" — obeyed (r_max is a validity limit of a ratio estimator's SE, not a step input; t₁, t₂ readouts); L23 "No distributional form (no Gaussian) is assumed" — obeyed (shape hypothesis only; "2 SE" a convention, E12 (e), no probability claimed); L191 "Anything about more than one step or about the final loss" — obeyed (L2).
OWNER QUESTION: none.
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Then the verdict is "left R or unclassified", never "inside"

### R-H0p on the whole revision: PASS
- Objects unchanged: η*_B/η*_m/η*_D are O4 stand-ins (exact for Φ₁, R dropped), labelled; s_A capped at ρ̂₃₂ "membership in R by estimate only"; cap = edge of R, not an option; no reference optimizer as bar; one step, no end-loss claim; E2's bias of η*_B stated (L21). The rev 3.6 changes are decision rules on measurement uncertainty, citing E12; none treats a theory object as a design choice or an estimate as the quantity.

### E12 equivalence of the D3 instance (cm's W3 on MEASERR)
- (a)1/(a)4: Z_i = N_i − 0.5·Dn_i per F sequence, SE = sd/√2048, units iid and F independent of u, η's, s_A, batch (L8) — equivalent. R > 0.5 ⟺ Z̄ > 0 only for D̄n > 0 — stated (L8).
- (d): resolvability D̄n > 0, ≥ 2 SE(Dn), ≥ 1e-4 floor (KG1), resolved-negative its own outcome, then the side test, else indeterminate — equivalent.
- (c)1(i): r_max = √p with p = 0.1 = D3's η precision (L18 "η to ±10%") → 0.316 — equivalent (the old 0.3 was this limit rounded; round 6 derived it the same way). (c)1(ii): no decision uses propagated SE_η (t₁ printed only) — equivalent. Since r_η ≤ 0.316 ⇒ a = η̂ − 2SE_η ≥ 0.37η̂ > 0, the band is never clipped at 0; only the cap clips, as (c)3 C3 / (c)4 cover.
- (c)2 "above" with "concave or monotone"; (c)3 "below" with the five quantities, E12's T_R/T_L clipped-spacing weights, each its own per-sequence SE (C2), indeterminate as h_R → 0 (C3), shape class "concave, convex or monotone" — equivalent; (c)4 clipped band ends at the cap, no straddle — equivalent; (c)5 t₂ printed, not a decision term — equivalent.
- (e): "2 SE" per state, 2047 dof (factor ≈ 1 under C4's table), no family-wise claim (L8, L43) — equivalent. (b) crossed designs: not used (one batch per state; η*_B has no sampling SE) — N/A.
- **Verdict: the D3 instance is equivalent to E12 (a), (c), (d), (e) with C1–C4.** CARRIED-line support for am3: equivalence holds; the rev 3.6 changes are STRUCTURAL as the proposer classed them (c changes branch (a)).

### The listed STRUCTURAL differences, re-derived
- **a. r_max 0.3 → √0.1:** correct (above).
- **b. resolved negative D̄n reported:** E12 (d); it does not count — correct; no branch reads it.
- **c. branch (a)'s 5-of-6 → "not resolved negative" (mean(N) > −2 SE(N)):** superset of the old count (any N̄ > 0 has N̄ > −2SE; 0 violations in 2e5 draws). Rates under the normal-units convention (illustration, E12 (e); `$SCRATCH/hn_logs/held/masters/theory5/D3_36_check/guard_rates.py` md5 8b99eda1…, output 8e7d2f79…): at true N = 0 at every state, ≥5/6 pass 0.993 new vs **0.109 old** — the old bare sign failed a harmless η*_B 89% of the time on noise, so the change removes a noise-driven branch decision; at true N = −1 SE every state 0.756, −2 SE 0.109, −3 SE 0.0005. So the guard detects only harm ≳ 2 SE(N) per state; harm below that passes. That is acceptable for this decision (a training-stage contract that is itself gated and measured; the positive evidence is R(η*_B) above 0.5 at ≥ 2 late states, which needs N̄ ≥ 0.5·D̄n + 2SE there). Not blocking; the tolerance must be visible → W1.
- **d. convex added to "below":** E12 (c)3 (with C3): the five-point bound is exact for convex as well (maximum at an endpoint) — correct; "above" keeps concave or monotone (a convex Z with an interior minimum is not bounded by three points) — correct.
- **tm4's S4 (round 7) against rev 3.5/3.6:** the s_A clause is gone; "below" uses the five quantities with stated weights; s_A not used for counting (L9) — S4 RESOLVED. Round 6/7 WORDING W10 (A-grid interior-extremum record printed, L9), W11 (t₂ "n/a (clipped)", L9), W12 (compute line vs "Where code runs", L38) — applied.

### Checklist
- (1) R-H7: quantities read (η*_B, η*_m, η*_D, SE_η, s_A capped, ρ̂₃₂ batch k32 on normalised u, N, Dn, Z at band points, T_R, T_L) checked against open misses/MISS-ROUTED lines and why-tasks: MSEgap launch/stop misses, P6/P7 routed items, OH1v4/OH1v4MSE gain misses — none bears on an O4 scale along SOAP's step on CE; F21 (k32 within ×2 at 40/40 CE points). DERIV S6/S7 are open findings on another contract, not read here. PASS.
- (2) First-order breakdown: every decision term is a mean of per-sequence linear combinations on F (exact paired SEs, (a)3–4); SE_η's delta-method form is used only for r_η ≤ √0.1 (E12 (c)1(i)), and it breaks down exactly where it is not used; propagated SE through N (breaks at N' = 0, the line optimum where O4 sits) is not used; T_L/T_R break down as h_R → 0 and the rule goes indeterminate there (C3). The decision is not read where a first-order form fails. PASS.
- (3) tm4-sourced text: the five-point rule and r_max derivation were re-derived above and in E12's tm5 check, not accepted on authorship.
- (4) R-H00 incl. expected effort: decision L5, precision L18, effort "small" (L18) — the line has no reason clause; the reason is in Cost L35 (≈ 2.7e12 flops, 11–16 min on one GPU) → W2 (wording; substance present and checkable).

### Items (rev 3.6)
- **R-H0:** PASS (Decision L4–18, Needed? L20–23, Lookups L45–46). **R-H0a: PARTLY_ANSWERED** (O4, O5, E10, E11, E2, E12 give the objects and the rules; where η* sits against the real optimum on this bench and the m/G split are not decided). **R-H00:** PASS (W2). **R-H1:** PASS (stand-ins named; Z, N, Dn, band points, T_R/T_L per E12). **R-H1b:** N/A for the contract; owed at the code trace: the five quantities each with its own per-sequence SE, E12's clipped weights and the h_R → 0 indeterminate reason, the resolved-negative outcome, N and SE_N per state with the "not resolved negative" count, r_η vs √0.1, plus rounds 6–7's list. **R-H2:** PASS. **R-H2a:** PASS (each rule is the simplest that meets its precision; no exact R method). **R-H2b0/R-H2b:** N/A (no run). **R-H3:** PASS (truncations and the shape hypothesis stated; first-order items labelled). **R-H6:** PASS (r_max derived from p; 1e-4 floor from KG1; 2 SE a labelled convention). **R-H7:** PASS. **R-H8:** PASS (below). **R-H11:** PASS (1 seed, 6 states, preliminary, L43). **R-H14:** PASS (each revision answers a new finding or adopts E12; not a loop).
- **WORDING (non-blocking):** W1 — at L13, state the guard's tolerance: "not resolved negative" passes harm below ≈ 2 SE(N) per state (E12 (e) convention); print SE(N) next to D̄n per state so the tolerance can be read against the headroom (early D̄n ≈ 1.9e-4 at k = 105 is of the order of 2 SE at the 1e-4 floor). W2 — L18: "Effort: small, because ≈ 2.7e12 flops, 11–16 min on one GPU (Cost)".

### Prediction (tm5; facts-based for branch rates — the theory does not decide them)
- [exact] η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m·u / g_D·u (O4 algebra).
- The convex widening changes no computed count (same five quantities); the branch-(a) guard change removes noise failures at early states. Branch probabilities: (u) 45%, (a) 28%, (b-mem) 9%, (b-op) 5%, (c) 13%. r_η > √0.1 for η*_D at ≥ 1 resolvable late state 35%, for η*_m 20% (unchanged from tm4's, re-derived from the same facts: set D 1024 sequences, F20's D-based SEs). At ≥ 5 of 6 states N(η*_B) not resolved negative: 85%. No end-loss prediction (L191).

R-H0a: PARTLY_ANSWERED
SIGN gate=D3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=93809a460ebdbe7c29380364ca64a0b9 items=R-H0a
ROW: PASS
SIGN gate=D3 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=93809a460ebdbe7c29380364ca64a0b9 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
