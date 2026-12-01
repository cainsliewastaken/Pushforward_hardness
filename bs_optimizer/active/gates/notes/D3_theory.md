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
