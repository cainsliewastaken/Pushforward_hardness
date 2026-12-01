# D6 rev 1 — knowledge admin audit (knowledge_admin:km2), round 1
Contract: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D6-GN-diag-transport-rev1.md, md5 bae5efbeb6f5f239826ad7a9e7e1e63c (verified).
RULES_AT: 1a605cf HEAD: d17b696 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +9 (owner answers incl. L401 "R is not the focus", L408 single-problem, L409 5W weighting / summaries via Edit), SWARM_SETUP +12; none changes this verdict.

RULINGS:
- BEST_STEP l.9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the scale is O4's η* capped at the R estimate (root test, order 24, labelled estimate, L19); no fraction or trust level.
- BEST_STEP l.21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order-1 GN, diagonal, 4-reading λ̃ are stated truncations/stand-ins (L20), not called the theory's step.
- BEST_STEP l.23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: no distributional model; β₁ = 0.9 fixed and equal across arms (disclosed interim constant).
- BEST_STEP l.191 (§8): "Anything about more than one step or about the final loss." Obeyed: one-step only; no end-loss claim; T0's stability condition is a derivation to be submitted to theory/inbox, nothing rests on it until merged (L17).

## Items
- **R-H0p: PASS.** Each object in BEST_STEP terms: the transported prior m + G̃d is DESIGN M2's transport at order-1 GN, diagonal in SOAP's basis — a named truncation/stand-in ("Truncations: order 1, GN …, diagonal in SOAP's basis, 4-reading λ̃", L20); G̃ "a stand-in for diag G, as F9" (L19); the cap is "the R estimate (root test, order 24, labelled estimate)" (L19); classification "a step outside the R estimate is classified 'left R or unclassified', never 'inside'; a divergence inside R is a software bug" (L34). No gain is called Theorem 11/12's (MEMORY_GAIN "gain unchanged here", L41). No reference optimizer is a bar; branches compare against SOAP's own one-step decrease as a measured quantity.
- **R-H0b: PARTLY_MEASURED — PASS.** Search: F6 (diagonal order-1 model fails validation at one state, coupling dominates), F7, F9 (ηpλ: CE 0.02 max 0.015–4.04; MSE 0.01 max 1.0–29.2; diagonal-model bounds 38 / 2), F20, OH2/OH3 (ON_HOLD L66–98; OH2 "was C2", closed/SUMMARY L53), OH1 v1 grid trans=exact (re-implementation, C6), OH1 v5 (on hold), RUNS.md (C2/soapT blow-ups classed undetermined, (ii-b)/(i) for the known bug). Nothing measures transport on published SOAP, bug fixed, at a fixed state. The contract cites F9 with its numbers and stand-in label verbatim ("CE rate 0.02 max 0.015–4.04; MSE 0.01 max 1.0–29.2; λ a 4-reading stand-in for diag G; preliminary", L12), states the diagonal-model caveat (F6/OH4, L11), and quotes OH2's settle condition verbatim ("the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds", ON_HOLD L84) and says D6 does not settle it (L13). What differs and why it can change the answer is stated (L42). One label slip (W3).
- **R-H0b+: PASS (with W1, W2).** Estimators vs measured values: G̃ is F9's 4-reading stand-in with its error measured 4 vs 16 readings at one state (L19); the S-energy share with ηλ̃p̃ > 1 is predicted from F9's ranges (L24), consistent with F9's maxima. Cost against [FL1] (knowledge/soap/FACTS.md (FL1)): F = 1.51e8 ✓ (FL1 §1: 150994944); SOAP 4.14 F/step ✓ (FL1 §3); replays 2×500×4.14 = 4.14e3 F ✓; one-step 512 × 73.64 F = 3.77e4 F ✓ as written. But the per-(batch, arm) cost omits the R estimate the cap needs: the order-24 root test is series_flops(24) = 72.0 F (FL1 §4; F21 design cost "k24 72.0"), per direction, i.e. per (batch, arm): +512 × 72.0 = 3.69e4 F, and the 4-reading G̃ is not costed. Corrected total ≈ 4.1e3 + 512 × 145.6 ≈ 7.9e4 F ≈ 1.2e13 flops (about 1.9× the stated 6.3e12). Still minutes on one lane; the decision does not depend on it: WORDING (W1). "2.9 ms per F, OH1v4 T6" (L27): not found in the OH1 v4 T6 outputs ($SCRATCH/hn_logs/bso_OH1_v4_T6/) or RUNS.md; give the log line or label it an estimate (W2).
- **R-H2: PASS.** "R estimate (root test, order 24, labelled estimate; R is not the focus, CHARTER L401)" (L19); no estimate called R.
- **R-H11: PASS.** "1 seed, 2 states, 2 losses, one bench: preliminary, single-problem. Conditional on fixed β₁ = 0.9 and the 4-reading G̃." (L46).
- **R-H12: PASS (plan).** Outputs to $SCRATCH/hn_logs/bso_D6/ per label, "md5s, commit, clean tree, ALLDONE" (L35); replay pinned to F1c seed-5 held-out values (L19); state files read by printed md5 (L34). W2 is the one untraced number.
- **R-H14: PASS.** "new item (child of DSCOUT D6); OH2/OH3 stay on hold. Stuck loop: no." (L43). No move of OH2/OH3 proposed.
- **R-S1: PASS with W5.** GN is not called curvature ("residual curvature dropped" refers to the term beyond GN, correct). "ηλ_k p̃_k" (L1, L11) indexes SOAP's weight-basis directions in M1; say "weight-basis direction k" there (λ_k elsewhere in BEST_STEP/DESIGN is a kernel-mode eigenvalue).
- **R-S2: PASS.**

## Findings (none blocking; all WORDING)
- W1 (WORDING): add the R-estimate cost (series_flops(24) = 72.0 F per evaluation, [FL1] §4) and the 4-reading G̃ cost to the one-step line; total ≈ 7.9e4 F ≈ 1.2e13 flops. Cite [FL1] for F and SOAP's 4.14 F.
- W2 (WORDING): "2.9 ms per F, OH1v4 T6": give the log path/line or label it an estimate.
- W3 (WORDING): F20's 0.954 is the memory share in nats averaged over θ_150 and θ_500 (per-state shares 0.983, 0.872), not "at CE θ_150"; carry F20's labels (1 seed; O at θ_150 undetermined in sign, corner c a stand-in; edge-bound).
- W4 (WORDING): the cost line's unit "1 F = 1.51e8 flops" should cite [FL1].
- W5 (WORDING): R-S1 wording above.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Here $\eta p$ is SOAP's per-direction step size and $\lambda$ an estimate of diag G in SOAP's basis from 4 sampled-output readings
DECISION: whether the next memory design (DSCOUT's D4 line and its successors) carries the GN-diagonal transport term, and with which stability guard derived, not tuned.
R-H0b: PARTLY_MEASURED
SIGN gate=D6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0b
ROW: PASS
SIGN gate=D6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## rev 4.2 (2ca176f8…) — knowledge delta round (km2 fork; brief from active_admin:am3, socket 1205759)

RULES_AT: 1a605cf HEAD: fc80909 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1710_active-admin_D6-GN-diag-transport-rev4.2.md md5 2ca176f820780c22957d5956593ba0a4 (verified)

Frame diff read (CHARTER +20, SWARM_SETUP +14): applied here are "Structural vs wording vs code" (CHARTER L402: wording-only findings are non-blocking), "Structural changes after a pass" (this round: the shadow gains g_a, g_b and w are structural on this row), "R is not the focus".

RULINGS (BEST_STEP.md, verbatim; obeyed?):
- L9: "There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — about the theory's step; D6's frozen recursion T0 is marked a design guard with its truncations ("[truncation: order 1 (Φ₁), kernel and preconditioner frozen at θ_k …]", "a design guard (CHARTER §5.4), not a statement about training (BEST_STEP L21, L191)", rev 4.2 L17). Obeyed.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — the pooled gains are Thm 5's g* = tr P/tr S "a stand-in, since neither prior is the conditional mean" (L20); no Gaussian model is presented as theory. Obeyed.
- L189: "The per-mode form of the expected residual for cross-entropy." (not proved) — g_a, g_b "are not Theorem 12's χ_k" (L20). Obeyed.
- L191: "Anything about more than one step or about the final loss." (not proved) — "whether frozen-model ρ_T predicts behaviour over many steps (BEST_STEP §8 L191; facts)" is listed as not given (L11). Obeyed.

### Items
- **R-H0p: PASS (whole rev 4.2).** g_a, g_b: per-tensor pooled gains of MEMORY_GAIN Thm 5 for two predictable priors, "stand-ins for the D4 line's 5W gain … not Theorem 12's χ_k" (L20); transport "[truncation: order 1 in τ (M2 T^(1)); residual curvature dropped (GN); diagonal in SOAP basis; G̃ a 4-reading sampled estimate (stand-in)]" (L20; "curvature" here is the term beyond GN, correct); cap "root-test R estimate (order 24; labelled estimate; R is not the focus, CHARTER L401)" (L21); divergence classing per CHARTER L390 (L37); no reference optimizer as a bar; no end-loss claim; ρ_T a design guard.
- **R-H0b: PARTLY_MEASURED.** Searched F5, AF2, F9, F20, RUNS.md (OH1v4 CE/MSE rows incl. oh1v4_ce_a3 per-step pool L372; OH1r3_diag_a9 pooled χ̂ 0.37 (k=10) → 0.27 (k=100, 300) → 0.15 (600), L348; P7 rows L438, L447; MSEgap rows L450–453), MEMORY_GAIN.md, D4 notes, held/, dbg_*. g_a's object class is measured only as F5: "$\chi=1-\sum\varsigma^2/\sum\nu^2$ pooled per tensor, weighted by gradient energy across tensors. The prior is SOAP's $m$, with no transport." — CE rate 0.02 0.046–0.224, MSE rate 0.01 0.077–0.681, one seed, from step 105, a stand-in, with the bias-exponent caveat (FACTS L118). Different from g_a in rate (0.025/0.015), noise reading (xsep, 31 dof vs diag.py's), window (T* vs none), state (θ_150/θ_500 read at a window, not the run range). The OH1r3/OH1v4 pool readings use OH1's filtered prior, not SOAP's m̂: not the same object. g_b (prior m̂ + G̃d): never measured (OH1 v2–v4 trans=gnd arms ran gain=const). w at θ_500: not measured. So PARTLY_MEASURED; the contract's own verdict matches.
- **R-H0b+: PASS (no mismatch shown).** tm4's fact-based prediction g_a at θ_500 CE 0.05–0.2, MSE 0.1–0.6 (L24) lies inside F5's ranges; |g_a − g_b| < 0.05 on CE is untested by any fact. The OH1r3 pool readings 0.27–0.37 (CE, k ≤ 300) exceed F5's top 0.224, but with a different prior, so not a mismatch of this estimator; noted for the shadow's smoke check (print g_a beside F5's range).
  - **Bias-correction exponent.** Rev 4.2: "m̂_{t−1} = SOAP's exp_avg after step t−1 ÷ (1 − β₁^{t−1})" (L20) and, in the one-step arms, "m = m̂_{k−1}, … exp_avg after step k−1 ÷ (1 − β₁^{k−1})" (L21). Published soap.py (d90c23e2…) skips its first call (L148–153, `continue`) and increments state["step"] before each fold (L163–166), so exp_avg holds exactly state["step"] updates and the correct exponent is state["step"] (FACTS L118). bench/oh1.py (7a18b61a…) uses that convention: `st["step"] += 1; t = st["step"]` (L465–466), `mh = ea / (1.0 - b1 ** t)` (L495). So the contract's (1 − β₁^{t−1}) is exact if t is SOAP's state["step"] (oh1.py's t), but off by one (F5's error) if t or k is the loop step, which is how k is used in the replay ("to k = 150 and 500", L19). Effect: at the one-step states (k = 150, 500) the off-by-one changes the prior by < 1e-7 relative — negligible. In the shadow, readings "start at step k − 200" (L20), i.e. before step 1 at θ_150: if the window T* (CE 30–150 predicted) reaches the first ~25 steps, a loop-index exponent would change those priors by 1–43% (FACTS L118) and those early steps carry the largest ν². WORDING + code-audit item (below), not structural: the stated formula is correct under the named code's convention.
- **R-H2: PASS.** "root-test R estimate (order 24; labelled estimate …)" (L21); no estimate called R.
- **R-H11: PASS with W8.** Result labels: "1 seed, 2 states, 2 losses, one bench: preliminary, single-problem" (L49). The R-H0b citation "F5 / closed/SUMMARY: measured gain along SOAP 0.046–0.224 (CE), 0.077–0.681 (MSE)" (L12) drops F5's labels (one seed; rates 0.02/0.01; stand-in, not χ_k; FACTS L118 caveat) — a label, so WORDING under CHARTER L402 (W8).
- **R-H12: PASS (plan).** Outputs "$SCRATCH/hn_logs/bso_D6/<label>/; provenance md5s, commit, clean tree, ALLDONE" (L38), a new folder; replay pinned to theta_150.pt (9fd7c960…) and theta_500.pt (abecb63c…) ≤ 1e-6 (L19); states read by printed md5 (L37). Cost recomputed with [FL1] (knowledge/soap/FACTS.md L546): replays 4.14e3 F; shadow 4.4e3 F; one-step 256 × [4 × 145.64 + 68.14] = 1.666e5 F; total ≈ 1.85e5 F ≈ 2.8e13 flops — matches L29. "[FL1] §4" (L29): FL1 has no §4; the 72.0 F is FL1's series_flops(24) line (W9).
- **R-H14: PASS.** "new item (child of DSCOUT D6); OH2/OH3 stay on hold. Stuck loop: no." (L46).
- **R-S1: PASS.** "weight-basis direction k" (L21); GN not called curvature.
- **R-S2: PASS.**
- **Rev-1 WORDING items:** W1 (R-estimate and G̃ cost) now in the cost line (L29) — fixed; W2 ("2.9 ms per F") no longer appears; the wall time is labelled "(estimate)" — fixed; W3 F20 per-state shares 0.983/0.872 and nats mean (L12) — fixed; W4 [FL1] cited (L29) — fixed; W5 "weight-basis direction k" (L21) — fixed. FL1 path: knowledge/soap/FACTS.md, FL1 (L546).

### Findings (all WORDING; non-blocking under CHARTER L402; for the proposer and the code audit)
- W6 (WORDING + code-audit item): define t in "(1 − β₁^{t−1})" as SOAP's state["step"] (updates folded into exp_avg; soap.py L163–166; oh1.py L465–466, L495), and write the one-step prior as exp_avg after loop step k−1 ÷ (1 − β₁^{state["step"]}); cite FACTS L118 (F5's off-by-one). Code audit of bench/d6_onestep.py checks the exponent against state["step"].
- W7 (WORDING): state the shadow start at θ_150 (k − 200 < 1): readings from SOAP's first counted step (state["step"] = 1, i.e. loop step 2), and log how many window readings fall at state["step"] ≤ 25.
- W8 (WORDING): give F5 its labels where cited (L12): one seed; rates CE 0.02 / MSE 0.01; pooled weight-basis stand-in, not χ_k (no CE counterpart, §8 L189); prior one bias-correction step off at early steps (FACTS L118).
- W9 (WORDING): "[FL1] §4" → [FL1] (series_flops(24) = 72.0 F, as F21).
- W10 (WORDING): cite the open MSE gain gap (OH1v4 MSE rows, RUNS L387–390; task MSEgap, contract_pending_audit) where the MSE leg reads w_a from the same pooled estimator; whether R-H7 holds the MSE leg until MSEgap is explained is for the theory and active admins (D4's MSE leg waits for MSEgap; D6 says nothing).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | pooled per tensor, weighted by gradient energy across tensors. The prior is SOAP's $m$, with no transport.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned
R-H0b: PARTLY_MEASURED
SIGN gate=D6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=2ca176f820780c22957d5956593ba0a4 items=R-H0b
ROW: PASS
SIGN gate=D6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=2ca176f820780c22957d5956593ba0a4 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
