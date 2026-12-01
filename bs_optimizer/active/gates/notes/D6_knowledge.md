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

## rev 4.7 (8d8f9dc4…) — knowledge delta round (km3 fork; brief from active_admin:am4, socket 913615; 2026-11-30)

RULES_AT: e804811 HEAD: ee45cc4 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1933_active-admin_D6-GN-diag-transport-rev4.7.md md5 8d8f9dc443b586038d3bece66f51757c (verified)
Frame diff read (CHARTER +4: closed admin's standing triggers; restart line ~400k; one GPU node, quick CPU jobs anywhere (owner's own wording); SWARM_SETUP 200k → 400k). None changes this row. HOLD respected: P7i2's run chain is active, so no RUNS/FACTS write in this round.

RULINGS (BEST_STEP.md, verbatim; obeyed?):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the cap stays at ρ̂₂₄, labelled "cap-set (estimate; may have left R), never 'inside R'" (L23). T2's s_c = 0.5·min ρ̂₂₄ is a common readout scale held equal across arms and read at two values (L21), not a cap or step rule (W15).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: GN, order-1 transport, diagonal G̃, 4-reading G̃, w_a/w_b and ḡ_D are listed truncations or stand-ins (L24).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one-step readout only.

### Items
- **R-H0p: PASS (whole rev 4.7).** Per-step cause first: the rev 4.6 miss is attributed to the scale's numerator (self-projection ⟨mix, u⟩, a stand-in for ḡ·u; L3), the per-step estimator, not the trajectory. The capped results are read as "a comparison of capped directions" only, never as evidence about transport (L3, L10). The cap is the edge of R (estimate labelled). ḡ_D is a 1024-sequence estimate with its SE (E12 (c)), not ḡ. No ranking, no theory claim from a stand-in.
- **Already measured (item R-H0b): PARTLY_MEASURED.**
  - Saved states: md5sum gives state_k150.pt 5cdec3c8e22cdb2cd93a933d38d86dd5 and state_k500.pt 67f6af5b753ed3e6d8d4902bdd52e6dd ($SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states/). These equal the SAVE lines of states_wrap/replay.log ("STATE SAVED k=150 md5=5cdec3c8…", "k=500 md5=67f6af5b…"; REPLAY OK k=10,20 rel 0; STATE MATCHES F20 max rel 0; ALLDONE 157 s) and onestep.log L4/L13 (md5 4d5ceab4d8079840886a040b804f0143). They hold θ and SOAP's state at k, as rev 4.6's onestep read them, so step 1's arms can be rebuilt without a replay.
  - Cited rev 4.6 numbers, all matching onestep.log: dec_a k=150 −0.01571 SE 0.0017 (L7); k=500 −0.05845 SE 0.0025 (L16); BRANCH CE C/C/C (L22); 235 s (L23). They also match tm5's SCORED lines (D6_theory.md L598–609) and WHY-OPEN L610. "Every arm cap-set" is right per arm but not per batch: 64/60/64/60 of 64 at k=150 and 53/56/52/56 at k=500 (L6, L15; W11).
  - D3 citations against the primary log d3.log (md5 0ab992b2…), not our fact file: η*_D/s_A at the resolvable states is 0.76 (k105, L22/L26), 1.01 (k150, L29/L33), 0.79 (k305), 1.23 (k545), 0.90 (k585), so 0.76–1.23, not "~0.8–1.5×". The prediction's "D3 k=150 η*_D/s_A 0.48" is wrong: 0.479 is η*_D itself (L33); η*_D/s_A = 1.01 and η*_D/cap = 0.25 (W12).
  - Searched F20, F21, F22, the D3 fact (active/inbox/…_1920_…, 4e6c30b9…), the S5COMMON notes, RUNS.md (L477, L502; D3 L491–495), held/ and bso_D6/. No fact gives transport's one-step gain at an independent-numerator scale, or η*_D along D6's arms. Step 1 is not already answered.
- **R-H0b+: PASS (with W14).** η*_D's estimator (−ḡ_D·u/uᵀGu with an SE from D's per-sequence spread, r_max √0.1) is D3's, which d3.log shows resolvable at 5/6 states (r_η 0.06–0.19 against r_max 0.316, L27/L34/L41). So T1 is plausible, consistent with the 45–60% prediction.
  - Cost: rev 4.6's onestep ≈ 8.3e4 F (235 s, L23) ✓.
  - ḡ_D is 1024/32 = 32 batch passes × ≈ 3 F ≈ 96 F per state (FL1 per-sequence 3.0 F; YB = 32, yardstick_seq.py L36), not "16 × 4.14 ≈ 70 F".
  - SE_η needs per-sequence ḡ_i·u for each (arm, batch). If that is a jvp over 1024 sequences per arm and batch, it adds ≈ 4 × 64 × 2 × 64 F ≈ 3.3e4 F (+40%, still ≤ ~12 min). Either way the cost class is unchanged (W14).
- **R-H12: PASS (plan; W13).**
  - The states are read by md5, with STATE MD5 MISMATCH as a stop marker. Set D (seed 31003, 1024) is distinct from F 31002, the batches 61000–61063, the G̃ seeds 62000–62003, the training pool (generator seed 555 + 1000·(SEED−5) = 555, bso.py L65) and the held-out set (77 + SEED = 82, yardstick_seq.py L97). Each set is drawn by its own seeded generator (ys.draw, d6_onestep.py L401–402, L468), and the overlap check is printed (L19; code L455, L516).
  - 31003 was used earlier as the ρ̂ pool in S5COMMON/DERIV and as A1's ceiling seed. That is a different task, and this one has no shared set.
  - Device stream: under the CPU TEST (YDEV=cpu), torch.Generator(device='cpu') seeded 61000+j / 31002 / 31003 draws different sequences from rev 4.6's CUDA draws. So "a 4-batch subset of rev 4.6's scored batches" and F are fresh draws, and the TEST's set D is not the GPU readout's set D. Say so, or draw on rev 4.6's device stream. A code-audit item (W13).
- **R-H2: PASS.** Every capped step is labelled "cap-set (estimate; may have left R)" (L23); ρ̂₂₄ is an estimate; R is not the focus (CHARTER L401).
- **R-H11: PASS.** "1 seed, 2 states, CE only, one bench: preliminary, single-problem. Conditional on the 4-reading G̃, on w_a, w_b, and on the TEST's selected numerator (stated)." (L49).
- **R-H14: PASS.** D6 is active with no move; new evidence (the scored run and its cause); "Stuck loop: no" (L46).
- **R-S1: PASS.** **R-S2: PASS.**
- **Earlier knowledge items** (km2 W1–W10, rev 1/4.2): carried through rev 4.6, which was CONSOLIDATED ALL_FOUR_PASS, and rev 4.7 changes none of their objects ("all else unchanged", L22). The W6 exponent and W10 MSE hold stand (L5).
- **Knowledge debt (reported to the master; not written under the hold):** the successful d6_replay_ce_s5 run (done.txt L195–196, exit 0, login01) has no RUNS row; RUNS L477 is the failed exit=6 attempt (done.txt L177). The auto rows L477 and L502 carry no numbers, so a knowledge read is due after the hold.

### Findings (no STRUCTURAL; WORDING, non-blocking under CHARTER L402)
- W11: replace "every arm cap-set" by the counts (k=150 64/60/64/60, k=500 53/56/52/56 of 64; onestep.log L6, L15).
- W12: R-H0b's "η*_D within ~0.8–1.5× of s_A" → 0.76–1.23 at the resolvable states (d3.log L22–55). In the predictions, "D3 k=150 η*_D/s_A 0.48" → η*_D 0.479, η*_D/s_A 1.01, η*_D/cap 0.25.
- W13: say that the CPU TEST's batches, F and D are fresh draws on the CPU stream (not rev 4.6's batches, and not the GPU readout's D), and print the overlap hashes; or draw on rev 4.6's device stream.
- W14: say how SE_η's per-sequence ḡ_i·u is computed and cost it. ḡ_D is ≈ 96 F per state (32 passes × 3 F), not ≈ 70 F.
- W15: label s_c a readout scale held equal across arms, not a cap or step rule (BEST_STEP L9, L21).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | - **Design cost per step** (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3.
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
R-H0b: PARTLY_MEASURED
SIGN gate=D6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H0b
ROW: PASS
SIGN gate=D6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 4.8 delta (knowledge_admin:km3 fork, 2026-11-30; brief from am4, socket 913615)
RULES_AT: e804811 HEAD: 91ea32c FRAME_DIFF: read
Frame diff e804811..HEAD read: CHARTER appendix adds the closed admin's standing triggers, the ~400k restart line, and the GPU-node rule (owner's own wording); SWARM_SETUP restart line 400k. None changes this row.
Contract: active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md, md5 c82b7b9872ea5f962ab28a6b129ee5f4 (md5sum checked). Diff against rev 4.7 (8d8f9dc4) read in full.
- R-H0p (whole rev 4.8): PASS. Rev 4.7's radius-fraction s_c is removed; (T2) now reads at SOAP's own step length as a readout scale held equal across arms, not a cap (BEST_STEP L9, L21). Capped steps stay "cap-set (estimate; may have left R)". The four-way agreement rule can only withhold a decision (no threshold constant). η*_D carries its truncation label. Preliminary, single-problem; end loss not claimed.
- R-H12, cost: readout = rev 4.6 onestep ≈ 8.3e4 F + second half-D numerator and F evaluation ≈ 8e4 F + ḡ_D ≈ 1e2 F/state ≈ 1.6e5 F ≈ 2.5e13 flops (× 1.51e8): the arithmetic matches. Wall at rev 4.6's rate (8.3e4 F in 235 s) ≈ 450 s ≈ 7.6 min, inside the stated 8–12 min and the ~1 h login-GPU class; GPU on the one GPU node per the RUN PLAN. TEST completion ≈ 96 F/state = 32 passes × 3 F (1024 / 32): matches W14.
- R-H12, seeds: TEST D seed 63000, CPU stream (test_etaD.py L11, md5 787cc838…; TEST_RESULT.md 47761eca… L6); readout D seed 31003 split into D₁, D₂ (512 each). Each set comes from its own seed: F 31002, batches 61000–61063, G̃ 62000–62003, pool 555 + 1000·(SEED−5) = 555 (bso.py L64–65), held-out 77+SEED = 82; 31003 and 63000 are distinct from all of these and from each other, and neither has the pool's form 555 + 1000k. An overlap check is printed. Disjointness: PASS.
- W11–W15 (rev 4.7): all applied (cap-set counts in the Parent line; 0.76–1.23; CPU stream with D seed 63000; SE_η method and ≈96 F; s_c removed, so W15 is moot).
- New WORDING (none blocks):
  - W16: say how D₁ and D₂ are split from the seed-31003 draw (e.g. the first and last 512 sequences, fixed) and on which generator the readout's D is drawn (the readout's F is on the device stream, onestep.log L3). The code audit checks it.
  - W17: the "+8e4 F" is high by my count. A second numerator changes only η, so each (state, arm, batch) needs one more F evaluation at 64 F: 2 × 4 × 64 × 64 F ≈ 3.3e4 F, plus ≈ 50 F for ḡ_{D₂}. Give the count used; the total stays inside the class either way.
  - W18: the Labels' reading "SOAP's own step's decrease 0.0012 (k=150), 0.0008 (k=500)" has no cited source. It is not in TEST_RESULT.md (47761eca…) or onestep.log (4d5ceab4…), and D6_theory.md L625 gives it as an unsourced reading ("0.007 vs 0.0012"; this contract says 0.008). The TEST's η*_D arm decreases are 0.00249–0.00831 (k=150) and 0.00093–0.00101 (k=500) (TEST_RESULT.md L11–18). Cite the source of SOAP's numbers or drop them; no decision reads them.
- Fact search verdict PARTLY_MEASURED (the TEST: 4 batches, no SE, CPU stream; the 64-batch readout at an independent scale is not measured). R-H0b+, R-H2, R-H11 (1 seed, 2 states, preliminary), R-H14 (D6 active, new evidence: the scored TEST), R-S1, R-S2: PASS.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | - **Design cost per step** (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3.
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
R-H0b: PARTLY_MEASURED
SIGN gate=D6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=c82b7b9872ea5f962ab28a6b129ee5f4 items=R-H0b
ROW: PASS
SIGN gate=D6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=c82b7b9872ea5f962ab28a6b129ee5f4 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
