# Gate note: D6 rev 1 (transport on SOAP's average: one-step headroom and coupled stability), theory admin tm3 (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D6-GN-diag-transport-rev1.md`, md5 bae5efbeb6f5f239826ad7a9e7e1e63c (46 lines), committed 5da97ce. Full first round. Not the author.
RULES_AT: 18340db HEAD: d17b696 FRAME_DIFF: read (CHARTER appendix: R is not the focus; structural vs wording vs code; approval before the node; smokes on the login node; one-problem labels; owner answers on 5W. SWARM_SETUP: the matching §0/§2 lines. None changes this row's items; the "single-problem" label and "R is not the focus" are applied below.)

RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory3/RULINGS.md):
- 9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- 21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- 22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- 191: - Anything about more than one step or about the final loss.
Obeyed? L9 and L22: yes. The step is capped at a rough R estimate (contract L19), which is allowed under CHARTER "R is not the focus". L21 ("no frozen-kernel statements", "no partial sum is a result"): T0 is a stability condition of a linear recursion with G, G̃, P̃ and η frozen at the state. That is admissible only as a labelled truncation used to derive a design guard (CHARTER §5.4), never as a theory statement about training. The contract does not yet label it so: see S1. L191: the stability of SOAP-with-transport over many steps is not a theory result. Reading ρ_T as "stable in training" is a facts-based model; see S1 and the prediction.
OWNER QUESTION: none.
DECISION: whether the next memory design (DSCOUT's D4 line and its successors) carries the GN-diagonal transport term, and with which stability guard derived, not tuned.
QUOTE: bs_optimizer/theory/DESIGN.md | A partial step $d=-\eta\tilde P\bar g$ carries $(I-\eta G\tilde P)\bar g$.

## R-H0p (premise, whole contract)
In BEST_STEP terms:
- **Arm (a)** is published SOAP's averaged gradient β₁m + (1−β₁)ĝ, a stand-in for the transported prior that drops T (DESIGN M2 remark). Allowed as a reference stand-in.
- **Arm (b)** replaces m by m + G̃d_{k−1}, DESIGN §4 "Transport" (a): M2's T truncated to order 1, residual curvature dropped, G replaced by its diagonal in SOAP's basis from 4 sampled readings. Labelled at L20. Allowed.
- **Scale.** Both arms are scaled by O4's η* capped at a root-test R estimate. This is O4 [exact for Φ₁, R dropped] plus a rough cap. Allowed (E10, "R is not the focus"). The measured decrease is that of each direction at its order-1 scale (ESTIMATORS E11), not of SOAP's realised step. The contract's title and "why" speak of "the steps SOAP actually takes" (L1, L2); see S2.
- **Reading rules A/B/C** use thresholds on the one-step gain against SOAP's decrease. These are one-step quantities at fixed states (Thm 9/10 setting); allowed. The stability clause of A ("inside the derived bound on ≥ 95% of the S-energy") reads a frozen-model spectral radius as a property of training. It is allowed only as a labelled truncation, and is not theory (L21, L191). See S1.
- **No bar:** SOAP is the reference whose decrease normalises the gain; no bar language. **No end loss.**
- **Divergence classified** (L34). PASS, with S1 and S2 to fix.

**S1 (STRUCTURAL; R-H0p, R-H1, R-H3): the T0 target is under-specified and unlabelled.** As written (L17), "the linear recursion of (m_t, θ_t) … on the full quadratic Φ₁ … its spectral-radius condition" leaves several things open:
- (i) Which transport operator enters the recursion. The coded arm uses G̃d (the diagonal); the dynamics use the full G. T0 must model exactly the coded object: dynamics by G, transport by G̃, preconditioner by SOAP's P̃ in basis Q.
- (ii) That P̃ (SOAP's 1/√v, updated by a nonlinear rule), Q, G, G̃ and η are frozen at the state, gradients are noise-free, and bias correction is ignored. Only then is the recursion linear and time-invariant.
- (iii) The mark. It must be [truncation: order 1 (Φ₁), kernel and preconditioner frozen at θ_k, R dropped, deterministic gradients]. It sets a design guard (CHARTER §5.4). It is not a statement about the stability of training (BEST_STEP L21, L191).

With (i)–(iii) the target is well-posed. ρ_T is the spectral radius of a 2P×2P block matrix in (m, θ − θ_k). The condition is ρ_T < 1, computable by power iteration with G, G̃ and P̃ products, and it reduces to F9's diagonal bounds (ηpλ < 38 without transport, < 2 with transport) when G = G̃ is diagonal. That reduction is a check T0 should state. Without them, T0 could derive a different object from the one the arm runs.

**S2 (STRUCTURAL; R-H0p, R-H1): the η at which stability is read does not match the step the decision serves.** The why-question asks about stability "at the steps SOAP actually takes" (L2). The arms are scaled by O4's η* (L19), and branch A requires ρ_T inside the bound "at η*" (L19, "ρ_T(η) once T0 is merged"). O4's η* along SOAP's direction can differ from SOAP's own rate by more than the decision's factor 2: OH1-r3 measured η 3–10× below v2's (ACCOUNTS (4)). So the stability verdict can flip with the choice. The contract must name the η at which ρ_T is read: SOAP's published per-direction step, or η* if the D4 line will use O4's scale. It must also read branch A at that η. A fixed η* per state is a further frozen object (η* depends on m), and belongs in S1's label.

## R-H0 / R-H0a
- **R-H0:** Decision (L4–8), Needed? (L10–14) and Lookups (L40–43) present. PASS.
- **R-H0a: PARTLY_ANSWERED.**
  - Answered: M2 (transport; the order-1 GN form a truncation); O1 and the partial-step carry (DESIGN "A partial step … carries (I − ηGP̃)ḡ"); O4/E11 (the scaled direction keeps cos²_G of the order-1 decrease).
  - Answered once S1 is fixed: the stability condition is standard linear algebra, the spectral radius of the frozen block recursion. It is a short computation, not open theory, and its diagonal case is F9's.
  - Not given by the theory: the one-step gain's size at the bench's states (the measurement M1), and whether a frozen-model ρ_T predicts behaviour over many steps (L191; facts).

## Prediction (theory admin; marks given)
- **U0** (transport equals the next gradient on a model linear in the weights): passes [exact: M2 with order-1 GN transport is exact when Ψ is constant]. 99%; a failure is a code bug.
- **T0 on the diagonal case** reproduces F9: with transport, stable iff ηpλ < 2; without, iff ηpλ < 2(1+β₁)/(1−β₁) = 38 [exact for the diagonal frozen recursion]. With full G and diagonal G̃, the bound sits between, set by the off-diagonal mass of G in SOAP's basis [truncation; size not decided]. The proposer's "factor ≥ 5 below" is consistent with 38/2 = 19 in the diagonal case.
- **Stability at SOAP's published step** [truncation: diagonal frozen model; facts F9, preliminary]:
  - On MSE, F9's per-direction ηpλ reaches 1.0–29.2. The diagonal model then puts directions above 2, so ρ_T > 1 on some tensors with transport at SOAP's own rate (75%).
  - On CE (max 0.015–4.04), above 2 only at a few states and directions (60% that ρ_T < 1 on ≥ 95% of the S-energy at θ_500).
  - At O4's η* the answer depends on η*/η_SOAP, which the theory does not give (see S2).
- **One-step gain** [truncation: order 1, diagonal; size facts-based]:
  - Transport changes the averaged direction by β₁G̃d_{k−1}, of relative size about β₁·ηλ̃p̃ per direction.
  - On CE most S-energy sits at small ηλ̃p̃, so the gain is ≤ 5% of SOAP's decrease at both states. That is branch B or C (65%).
  - On MSE the sign is not decided: transport can flip the carried sign where ηλ̃p̃ > 1 (DESIGN, partial-step carry), which is the right correction in the order-1 model but amplifies the diagonal's error where G is not diagonal (F6). Branch C, 55%.
- **Cost:** checked. 2·2·64·2·(4.14 + 2.5 + 3 + 64) F = 3.77e4 F; replays 2·500·4.14 F = 4.1e3 F; total ≈ 4.2e4 F = 6.3e12 flops (1 F = 1.51e8), as stated.

## Row
- **R-H00:** PASS. The decision is named (L5) with branches A/B/C, the precision is a factor 2 (L6), and the effort is small–medium with a reason (L7).
- **R-H1:** FAIL. S1 and S2. G̃ is named a stand-in, with its error from 4 vs 16 readings (L19): PASS for that part.
- **R-H1b:** N/A now; the code is new (bench/d6_onestep.py). The contract itself requires this admin's trace of G̃ and the transport line before any GPU run (L35). Owed then.
- **R-H2:** PASS. The R estimate is labelled an estimate (root test, order 24); "R is not the focus".
- **R-H2a:** PASS. A rough R is enough; R is not the decision's object.
- **R-H2b0/R-H2b:** N/A (no runs yet). R-H3: FAIL (S1(iii): T0's truncations are not stated). The other truncations are listed (L20).
- **R-H6:** PASS. β₁ = 0.9 is disclosed and held equal across arms; it is an interim constant, and the decision does not depend on its value. The "4 readings" is disclosed and its error measured. The theory backing is M2, O1, O4 and F9.
- **R-H7:** PASS. OH2/OH3 are on hold and addressed (L13, L42). The P7 item-2 miss concerns lagged CG solves, not the diagonal transport, so no open result blocks this.
- **R-H8:** PASS. Predictions are numbers (here and at L23–24), and the cost is in flops and wall time (L26–28).
- **R-H11:** PASS. Labelled preliminary and single-problem (L46).
- **R-H14:** PASS. A new item, a child of DSCOUT; OH2/OH3 stay on hold; not a loop.
- **Is the derivation target well-posed?** Not as written. It becomes well-posed with S1's three specifications and S2's choice of η. It is then a frozen linear recursion whose spectral radius is a computation (R-H0a PARTLY), labelled a truncation.
VERDICT: BLOCK
Required fixes: (1) S1: specify T0's frozen objects, its transport operator and its truncation mark. (2) S2: name the η at which ρ_T is read and make branch A use that η.
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 2: rev 2 (md5 0611cf4ea62a2ef8acd1bf37a8ff79a2, committed 7369b01). Theory admin tm3 (fork), 2026-11-30. Brief from ACTIVE am2 (socket 13880), verified.
RULES_AT: 18340db HEAD: 17abf9b FRAME_DIFF: read. Since round 1 (357046c), CHARTER adds "one pass per directory per task", "the active admin runs the audit pipeline" and "login-node GPUs"; SWARM_SETUP follows. This row has not passed D6 (round 1 ROW FAIL), so this is a full round: R-H0p on the whole revision plus the delta. ROSTER at HEAD: theory signer theory_admin:tm3.
RULINGS: as round 1 (BEST_STEP L9, L21, L22, L191), all obeyed in rev 2. T0 now carries the frozen-kernel truncation mark and is stated as "a design guard (CHARTER §5.4), not a statement about training (BEST_STEP L21, L191)" (rev 2 L17).
OWNER QUESTION: none. The owner's 2026-11-30 "yes" covers a 5W-weighted gain as a labelled design choice, and w_D is a disclosed stand-in for it.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned.
QUOTE: bs_optimizer/theory/DESIGN.md | Its sign flips when $\eta\lambda_k\tilde p_k>1$, while plain momentum carries $\beta\bar g_k$ with the old sign.

### R-H0p (whole revision)
Options and readings in BEST_STEP terms:
- **Arm (s)** is SOAP's realised step, a reference.
- **Arms (a) and (b)** at w ∈ {0.9, w_D}. Each is a direction through SOAP's P̃, scaled by O4's η* [exact for Φ₁, R dropped] and capped at a rough R estimate (E10; "R is not the focus").
- **Gain:** a one-step paired quantity at fixed states, the E11 setting.
- **ρ_T:** a frozen-model spectral radius, labelled a design guard [truncation].
- **"depends on the gain"** is a finding about the design, not about the theory.

There is no bar language and nothing about the end loss. Divergences are classified, including "inside only the estimate" (L34 of rev 2's RUN PLAN item 5).
R-H0p: PASS.

### Round-1 findings against the diff
- **S1 resolved** (rev 2 L17). Dynamics are by the full G, transport by the coded G̃, the preconditioner is P̃ in basis Q, and the frozen objects are listed (including η* per state). The mark is stated, and the diagonal reduction check is RUN PLAN item 2.
  - **W-new-1 (WORDING, fix required before T0 is written).** T0's displayed recursion has an index error. "m_{t+1} = w(m_t + G̃d_t) + (1 − w)ḡ_t … d_t = −η P̃ m_{t+1}" makes the transport use the step computed from m_{t+1} itself, an implicit recursion. Rev 2's own arm (b) transports the previous step, "m + G̃d_{k−1}" (L19).
    - Checked on the scalar frozen model (λ = 1, a = ηpλ, w = 0.9).
      - The displayed implicit form is stable for every a up to 200.
      - The explicit form m_{t+1} = w(m_t + G̃d_{t−1}) + (1 − w)ḡ_t, d_{t−1} = −ηP̃m_t, θ_{t+1} = θ_t − ηP̃m_{t+1} becomes unstable at a = 2.01.
      - Without transport, the first unstable a is 38.0.
    - So only the explicit form reproduces F9's 2 and 38. As written, RUN PLAN item 2 ("T0 DIAG OK") would fail, which catches the error, so this does not block. The text should read d_{t−1} = −ηP̃m_t in the transport term.
  - With that fix the target is well-posed: ρ_T is the spectral radius of a stated 2P×2P linear time-invariant block matrix, a computation.
- **S2 resolved.** ρ_T is read at (η*, w_D), the D4 line's scale and weight, and branch A uses it (L5). ρ_T at SOAP's own step (η_SOAP, 0.9) and arm (s) are reported too (L19). The rule says which governs (L5: "Read at the D4 line's prior weight w_D = 1 − g and at O4's η*"), so the two are not mixed.

### New in rev 2
- **S3 (STRUCTURAL; R-H6).** The decision is read at w_D = 1 − g, "g the per-tensor pooled gain (MEMORY_GAIN Thm 5 estimator) from the replay's last T readings at the state" (L19). T is not given anywhere in rev 2, and the D4 contracts (rev 1, rev 2) do not fix it either.
  - The branch depends on w_D: the proposer's own prediction gives 40% that the branch differs between w_D and 0.9 (L24).
  - g depends on T (MEMORY_GAIN Thm 3(ii): sd ∝ T^{−1/2}; §7 item 2: T_avg bounds from v_pool and the drift).
  - So this is a constant the decision depends on, and it is undisclosed (R-H6 (b), (c)).
  - Fix: state T and its source, either the D4 line's T_avg (so w_D stands in for D4's weight) or MEMORY_GAIN §7 item 2's bound from the replay's own v_pool and ġ. Also say whether the current reading is excluded (§7 item 4).
- **Cost** checked: 2·2·64·[4·(4.14 + 2.5 + 3 + 64 + 72.0) + (4.14 + 64)] F = 1.60e5 F, plus ≈ 1e4 F, giving ≈ 1.7e5 F = 2.6e13 flops, as stated.

### Prediction (restated; marks given)
- **U0** passes [exact], 99%.
- **T0 diagonal check** (explicit form): with transport the diagonal frozen recursion is stable iff ηpλ < 2 **for every w in [0, 1)**; without, iff ηpλ < 2(1 + w)/(1 − w). [exact for the diagonal frozen recursion; checked numerically at w = 0.3, 0.5, 0.8, 0.9, 0.95: 2.00 vs 3.71, 6.00, 18.0, 38.0, 78.0.]
  - So at a smaller w_D the no-transport bound shrinks toward 2, and transport's stability cost relative to no transport falls with w.
  - With full G and diagonal G̃, the bound is set by G's off-diagonal mass in Q [truncation; size not decided].
- **ρ_T(η_SOAP, 0.9) > 1 on some tensors**, MSE [truncation; F9 max 1.0–29.2 preliminary]: 75%. On CE, ρ_T(η*, w_D) < 1 on ≥ 95% of the S-energy at θ_500: 60%.
- **Gain at w_D:** CE ≤ 5% of arm (a)'s decrease, B or C (65%). Transport enters as w·G̃d, so a smaller w_D shrinks it further [truncation: order 1]. MSE: C (55%). Branch differs between w_D and 0.9: CE 25%, MSE 40%. On MSE, F5's gain of 0.077–0.681 makes w_D as low as about 0.3.

### Row
- R-H0: PASS.
- R-H0a: PARTLY_ANSWERED. T0 is a computation once its objects are fixed (rev 2 L11 agrees); the gain's size is a measurement.
- R-H00: PASS. The decision is the D4 line's transport (L5); the precision is a factor 2; the effort is small–medium.
- R-H1: PASS. S1 and S2 are resolved; w_D and G̃ are named stand-ins. The T0 index error is WORDING and is caught by item 2.
- R-H1b: N/A now. The trace of G̃, the transport line and ρ_T is owed before RUN PLAN item 4 (L35).
- R-H2: PASS. R-H2a: PASS.
- R-H3: PASS. The truncations are stated, with ktr as a parameter (L20) and T0's mark.
- R-H6: FAIL. S3: T is undisclosed and the decision depends on it.
- R-H7: PASS.
- R-H8: PASS. Numbers, with flops and wall time.
- R-H11: PASS (preliminary, single-problem).
- R-H14: PASS (revision of the same item with new content; not a loop).
VERDICT: BLOCK
Required fixes: (1) S3: state T for w_D and its source, and whether the current reading is excluded. (2) Wording, before T0 is written: transport by d_{t−1} = −ηP̃m_t, not d_t.
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=0611cf4ea62a2ef8acd1bf37a8ff79a2 items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=0611cf4ea62a2ef8acd1bf37a8ff79a2 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 3: rev 3 (md5 dbe941b9f447f1c05726a0359e7b7951, committed 1a6da94). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json at 2874501 (theory signer theory_admin:tm4; active am3).
RULES_AT: 1708912 HEAD: 283b188 FRAME_DIFF: read (5bef1fe: CHARTER "One login node for the whole swarm", and "Login-node GPUs" now says "on the swarm's current login node"; bears only on where D6's login-GPU runs go: rev 3 L30 quotes the superseded wording "on whichever login node has a free GPU", see W2)
This row has not passed D6 (rounds 1, 2 ROW FAIL), so: R-H0p on the whole of rev 3, R-H0a, the delta on S3, then the row.
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the cap is the root-test R estimate, labelled (rev 3 L21); T0's frozen kernel is labelled a truncation and a design guard (L17).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: T0 marked "[truncation: order 1 (Φ₁), kernel and preconditioner frozen at θ_k, η* frozen per state (η* depends on m), R dropped, deterministic gradients]; a design guard (CHARTER §5.4), not a statement about training (BEST_STEP L21, L191)" (L17).
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." Not touched (directions through SOAP's P̃; no claim about the best step's kernel).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: g from moments (MEMORY_GAIN Thm 3/5, §7); w_D is one weight per tensor, a disclosed stand-in for the 5W gain, which the owner allowed as a labelled design choice (CHARTER appendix, owner answers 2026-11-30 (1)).
- L191: "Anything about more than one step or about the final loss." Obeyed: ρ_T is a frozen-model guard; "whether frozen-model ρ_T predicts behaviour over many steps (BEST_STEP §8 L191; facts)" is listed as not given (L11).
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read at the D4 line's prior weight w_D = 1 − g and at O4's η*.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | **Gain.** $g_t=\mathrm{clip}\big(1-\bar\Sigma^\varsigma_{t-1}/[\bar\Sigma^\nu_{t-1}(1+b)]\big)$, computed **before** this step's update, so the current reading is excluded.

### R-H0p (whole revision)
Options and readings in BEST_STEP terms:
- Arm (s): SOAP's realised step, a reference. Arms (a), (b) at w ∈ {0.9, w_D}: directions through SOAP's P̃, O4's η* [exact for Φ₁, R dropped], capped at a rough R estimate (E10; CHARTER L401 "R is not the focus"). Allowed.
- The gain (b) − (a): a one-step paired decrease at fixed states (E11 setting), against arm (a)'s decrease at the same w. Allowed.
- ρ_T: frozen-model spectral radius, labelled a design guard [truncation]; not theory about training. Allowed.
- w_D = 1 − g: g is OH1's ppool estimator (MEMORY_GAIN Thm 5's per-tensor pooled gain, M3's weight-basis truncation, not Theorem 12's χ_k), a disclosed stand-in for D4's 5W gain (L20). Allowed as labelled.
- "depends on the gain" / "depends on T": findings about the design, not about the theory. Allowed.
- Branch C → "nothing built on it; R-H7" (L5); divergence classes as E10.5 (L37). No bar, no end loss.
R-H0p: PASS.

### R-H0 / R-H0a
- R-H0: Decision (L4–8), Needed? (L10–14, incl. "So the task is", L14), Lookups (L43–46) present. PASS.
- R-H0a: PARTLY_ANSWERED. Answered: M2 (transport, GN order 1 a truncation); O1's partial-step carry; O4/E11; MEMORY_GAIN Thm 3 and §7 item 2 (the window and T*); T0 is a computation once its objects are fixed (rev 3 L17 fixes them). Not given: the gain's size at these states (M1); ρ_T's bearing on training (L191, facts). Rev 3 L11 agrees.

### Delta: S3 against the rev 2→3 diff, with the code trace (R-H1b)
Rev 3 L20: "g is OH1's ppool estimator computed in shadow along the replay (read-only; bench/oh1.py L336–377, ppool_gain): per tensor, g_k from readings of steps k − T … k − 1 only (the current reading excluded), T = T* = (2(1 − g)² v_pool / ġ²)^{1/3} (MEMORY_GAIN §7 item 2, [first order]), re-set every `tre` steps, clipped to the steps available, with Theorem 3's b_T correction and g clipped to [0, 1]; shadow readings start at step k − 200".
Trace (bench/oh1.py md5 7a18b61a0b670211844dea48c6d59982, at HEAD):
- Current reading excluded: AGREES. ppool_gain (L336) builds g from W["sig"][-T:], W["nu"][-T:] (L356); step t's readings are appended only in ppool_record (L429–430, "window updated AFTER g_t was used"), called after use at L530–531; ppool_gain is called at L511 before. MEMORY_GAIN §7 item 1 "computed before this step's update, so the current reading is excluded".
- T*: AGREES with §7 item 2's MSE optimum (2(1 − g)² v_pool / ġ²)^{1/3} [first order], re-set when n % tre == 0 (L347–354), T clipped to n (L355); before the first re-set T = all readings. v_pool plug-in is the variance of the per-step unclipped gain over the trailing 2T steps (L350, L366) and ġ the slope of the windowed gain (L350): plug-ins, not detrended (the drift adds ≈ ġ²L²/12 to the variance; at T = T* this is ≈ (2/3)(1 − g)² v_pool/T of v_pool, small for T ≳ 10) [plug-in; WORDING note only].
- b_T: AGREES with Thm 3(ii)'s b_T = ((k_ν − 1) − c)/T, by the window's plug-in moments of the per-tensor sums (L358–361); g clipped to [0, 1] (L364).
- tre: the value is not in rev 3; OH1's default is tre = 50 (oh1.py L67). W1.
So the disclosure tm3 asked for (T and its source, current reading excluded) is made and matches the code: S3's T part is RESOLVED.

**S4 (STRUCTURAL; R-H1, R-H6 (b)/(c)): the prior that defines the shadow's innovation ν is not stated, and g depends on it.**
- ppool_gain's readings are Σν² and Σς̂² per tensor (L356). In OH1, ν = gp − prior with prior = ea + Tr, the ppool filter's own memory, with the transport term when trans is on (oh1.py L499–500). Along a replay of published SOAP there is no ppool memory; the shadow needs a prior and rev 3 does not say which: SOAP's bias-corrected m (as F5, knowledge/soap/FACTS.md L108–118), m + G̃d_{k−1} (arm (b)'s prior), or a shadow ppool filter carried alongside (as MSEgap's shadowc carries a const memory, oh1.py L536–541).
- The target of the pooled gain is Theorem 5's g* = tr P / tr S with P the error variance of that prior (MEMORY_GAIN §5). A different prior is a different P and a different g, so w_D, the weight at which the branch is read (L5), is undefined until the prior is named. With transport the prior error changes by design (that is what transport is for, DESIGN M2), so g can differ between arms (a) and (b), while rev 3 reads one w_D for both.
- The prediction L25 ("Shadow g at θ_500: CE 0.05–0.25, MSE 0.1–0.7 (F5's ranges)") implicitly takes SOAP's m as the prior (F5's prior). That is a choice the decision depends on (the proposer's own "depends on the gain" at 40%), so it must be stated and disclosed, as S3's T was.
- Fix: name the prior of ν (recommended: SOAP's bias-corrected m without transport, as F5, one g for both arms), the noise reading (oh1's xsep per-sequence ς̂², |B|−1 dof, or two halves), and relabel w_D: "Theorem 5's pooled gain for SOAP's carried mean along SOAP's trajectory; a stand-in for the D4 line's 5W gain, which has its own (filtered) prior". If the proposer prefers a shadow ppool filter (its own prior), say so instead; either is allowed, an unstated one is not.

### Other items in rev 3
- T0 (L17): tm3's W-new-1 fixed ("m_{t+1} = w(m_t + G̃d_{t−1}) + (1 − w)ḡ_t with d_{t−1} = −ηP̃m_t ... θ_{t+1} = θ_t − ηP̃m_{t+1}"), explicit and consistent (d_t = −ηP̃m_{t+1}); RUN PLAN item 2 checks 2.0 and 2(1+w)/(1−w) at w = 0.3, 0.9. The coupled stability condition is a precondition: item 3 "T0 merged into theory/ (commit cited in the active note)" before item 4 (GPU). theory/inbox holds no T0 yet (expected: it is a deliverable of this task); nothing GPU rests on it unmerged (WORKER_GUIDE §1 (b)). PASS.
- "Sensitivity: g also at T*/2 and 2T* from the same stored window" (L20): with readings from k − 200 and "T* ≤ 200 assumed", 2T* exceeds the stored window whenever T* > 100; the clip at 2T* is not stated. W3.
- "at order 1 the transport term enters as w·G̃d, so the gain scales by w/0.9 between w_D and 0.9 [truncation: order 1]" (L20): at O4's scale the decrease is a ratio (ḡ·u)²/(2uᵀGu), not linear in the transport perturbation; the rule is first order in w·G̃d relative to the mixed direction. Its error is checkable from the two measured w values (0.9 and w_D) at no cost: state that check and use it before reading "depends on T". W4.

### Prediction (tm3's of rounds 1–2 restated, with the w_D part updated; marks given)
- U0 passes [exact: M2 with order-1 GN transport is exact when Ψ is constant], 99%.
- T0 diagonal check: with transport stable iff ηpλ < 2 for every w in [0, 1); without iff ηpλ < 2(1 + w)/(1 − w) [exact for the diagonal frozen recursion]; full G with diagonal G̃: set by G's off-diagonal mass in Q [truncation; size not decided].
- Shadow g, with SOAP's m as the prior (S4's recommended choice) [fact-based: F5 along SOAP, preliminary; OH1 v4 ppool late CE 0.096–0.12, MSE 0.30–0.41 on its own prior, a different object]: θ_500 CE 0.05–0.2 (w_D 0.8–0.95), MSE 0.1–0.6 (w_D 0.4–0.9). T* at θ_500: CE 30–150, MSE 10–60 (OH1 v4 logs: CE late T median 56; MSE T 12–39) [fact-based]; so 2T* clips at 200 on CE in ≲ 20% of tensors.
- ρ_T(η_SOAP, 0.9) > 1 on some tensors on MSE, 75% [truncation; F9 preliminary]; CE ρ_T(η*, w_D) < 1 on ≥ 95% of the S-energy at θ_500, 60%.
- Gain at w_D: CE ≤ 5% of arm (a)'s decrease, branch B or C, 65%; MSE C, 55%. "depends on the gain": CE 20%, MSE 40%. "depends on T": CE 10%, MSE 25% (g's spread between T*/2 and 2T* is about √2 in sd, Thm 3(ii) [first order], times the lag change).
- Cost re-checked: 2·2·64·[4·(4.14 + 2.5 + 3 + 64 + 72.0) + 68.14] F = 1.66e5 F; + replays 4.1e3 + shadow 1.6e3 + G̃/T0 ≈ 1e4 F ≈ 1.82e5 F ≈ 2.7e13 flops (contract 1.75e5 F / 2.6e13; within its rounding; the "≈ 2 F" per shadow step is low if xsep per-sequence gradients are used: OH1 v4 logged perseq 3.0 F/step, which adds 0.8e3 F, negligible).

### Findings, classified
- S4 (STRUCTURAL; R-H1, R-H6): the shadow's prior for ν (and the noise reading) unstated; w_D undefined; one w_D for both arms. Blocks.
- W1 (WORDING): state tre = 50 (oh1.py L67), the value the shadow uses.
- W2 (WORDING): L30 quotes the superseded CHARTER wording ("on whichever login node has a free GPU"); since 5bef1fe the run goes on the swarm's current login node.
- W3 (WORDING): state the clip of 2T* at the 200 stored readings and log it.
- W4 (WORDING): state the check of the w/0.9 order-1 rescaling against the two measured w values before "depends on T" is read.

### Row
- R-H0: PASS. R-H0a: PARTLY_ANSWERED.
- R-H00: PASS. Decision named (L5), precision a factor 2 (L6), effort small–medium with reason (L7), stop condition (L8).
- R-H1: FAIL (S4). G̃ (4-reading stand-in, spread labelled), w_D (stand-in) named; the object g estimates is not defined until the prior is named.
- R-H1b: PASS for oh1.py L336–377 as traced above (current-reading exclusion, T*, b_T, clip agree with MEMORY_GAIN §7 items 1–2 and Thm 3(ii)). The trace of the new shadow wiring (prior, readings), G̃, the transport line and ρ_T in bench/d6_onestep.py is owed at its code audit, before RUN PLAN item 4 (L38).
- R-H2: PASS (R estimate labelled, order 24). R-H2a: PASS (rough R; R not the decision's object).
- R-H3: PASS (truncations stated: ktr a parameter, GN, diagonal, 4-reading G̃, w_D a stand-in, T* [first order], T0's mark).
- R-H6: FAIL (S4: an input the decision depends on is undisclosed). S3's T: resolved.
- R-H7: PASS (no open result bears on transport on SOAP; OH2/OH3 addressed, L13; OH1v4 MSE gain miss concerns ppool on its own filter, not this one-step reading, and is labelled through w_D's stand-in status).
- R-H8: PASS (numbers above and L25–26; cost in flops and wall time, L28–30).
- R-H11: PASS (1 seed, 2 states, 2 losses, preliminary, single-problem, L49).
- R-H14: PASS (revision with new content; not a loop).
VERDICT: BLOCK
Required fixes: (1) S4: name the prior whose innovation feeds the shadow ppool (and the noise reading), say whether one g serves both arms, and relabel w_D accordingly. WORDING (non-blocking, with the next revision): W1–W4.
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=dbe941b9f447f1c05726a0359e7b7951 items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=dbe941b9f447f1c05726a0359e7b7951 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 4: rev 4.1 (md5 198649037bb9593432dca987386ec88d, committed 3f97ecb; extract 0cdffff00bf03d4c2ee7f836796fb671). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json (theory signer theory_admin:tm4; active am3).
RULES_AT: 1708912 HEAD: 3f97ecb FRAME_DIFF: read (CHARTER appendix: "Login-GPU runs as a class"; "D6 rev 4" owner Yes, no drop for drafting, theory statements pre-checked by tm4; "What the two-blocks step-back is for"; none changes the theory row's items; rev 4.1 L30 now quotes the current login-node wording)
This row has not passed D6 (rounds 1–3 ROW FAIL), so: R-H0p on the whole of rev 4.1, R-H0a, the S3/S4 delta against rev 3 → 4.1, then the row.
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap = order-24 root-test R estimate, labelled (L21); T0's frozen kernel labelled a truncation and a design guard (L17).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed (L17 mark; ρ_T "a design guard (CHARTER §5.4), not a statement about training").
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: g_a, g_b from moments (MEMORY_GAIN Thm 3, Thm 5, §7); one weight per tensor per arm, disclosed stand-ins for the owner-allowed 5W gain (L20).
- L191: "Anything about more than one step or about the final loss." Obeyed: "whether frozen-model ρ_T predicts behaviour over many steps (BEST_STEP §8 L191; facts)" listed as not given (L11).
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η*.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | **Gain.** $g_t=\mathrm{clip}\big(1-\bar\Sigma^\varsigma_{t-1}/[\bar\Sigma^\nu_{t-1}(1+b)]\big)$, computed **before** this step's update, so the current reading is excluded.

### R-H0p (whole revision)
- Options (A)/(B)/(C) (L5): one-step decrease of arm (b) over arm (a), each a stand-in step (O4 scale, SOAP's P̃, R estimate cap); none is called the best step, no reference optimizer is a bar, no end-loss claim. Allowed.
- ρ_T (L5, L17): frozen-model spectral radius, marked "[truncation: order 1 (Φ₁), kernel and preconditioner frozen at θ_k, η* frozen per state, R dropped, deterministic gradients]" and "a design guard ... not a statement about training". Allowed as a labelled design guard.
- g_a, g_b (L20): "each g is Thm 5's g* = tr P/tr S for its own predictable prior, P = E[x̃x̃ᵀ] including bias; a stand-in, since neither prior is the conditional mean (m⁻ + gν is not Thm 9's filtered ḡ)" and "not Theorem 12's χ_k". Correct reading of MEMORY_GAIN Thm 5 and A1 — **provided each prior is predictable** (a function of 𝓘_{t−1}); see S5.
- Transport G̃d (L20): "[truncation: order 1 in τ (M2 T^(1)); residual curvature dropped (GN); diagonal in SOAP basis; G̃ a 4-reading sampled estimate (stand-in)]". Correct (DESIGN M2 order-k form; §4 "Transport" (a)).
- Divergence (L37): classified per E10.5 / CHARTER L390. Allowed.
R-H0p: PASS.

### R-H0 / R-H0a
Decision (L4–8), Needed? (L10–14), Lookups (L43–46) present. R-H0a PARTLY_ANSWERED is right: M2, O1's carry, O4/E11, MEMORY_GAIN Thm 3/5 given; the gain's size at these states and ρ_T's multi-step meaning not given.

### Delta: S3, S4 and the pre-check items against rev 3 → 4.1
- S3 (T): stays resolved (L20: "T = T* = (2(1 − g)² v_pool / ġ²)^{1/3} (MEMORY_GAIN §7 item 2, [first order]), re-set every tre = 50 steps (oh1.py L67) ... current reading excluded, oh1.py L356, L429–431"); oh1.py md5 7a18b61a, traced in round 3.
- S4 (prior and noise named; per-arm w): resolved for arm (a). L20: "**Prior of arm (a):** m̂_{t−1} = SOAP's exp_avg after step t−1 ÷ (1 − β₁^{t−1}), read before ĝ_t enters, rotated into Q_t (predictable: it excludes the current reading ...)". Noise: "ς̂² = c_B × the per-sequence sample variance over nj = 32 separate (xsep) sequences, independent of ν, c_B = 1/B [truncation: n → ∞; E1's c_B = (n − |B|)/(|B|(n − 1))], f = nj − 1 = 31". Per-arm weights in Decision L5. No leftover m̂_t in the text (grep). One-step arms use "m = m̂_{k−1}, the pre-reading memory" (L21); T0 uses "m_t the pre-reading memory (after step t−1, before ḡ_t enters)" (L17). Consistent in meaning (see W5 on notation).
- Pre-check P2–P4: applied verbatim (L20 stand-in reason, L499–500 substitution, c_B and G̃d labels; fallback "more than a factor 2 (the decision's stated precision, Decision "Precision")").
- **S5 (new, STRUCTURAL; R-H1, R-H6): arm (b)'s prior is not stated to be predictable.** L20: "**prior of arm (b):** m̂_{t−1} + G̃d_{t−1}, d_{t−1} SOAP's realised step, G̃d [...; G̃ a 4-reading sampled estimate (stand-in)]". Which readings G̃ comes from along the shadow is not said. Thm 5's algebra (MEMORY_GAIN §5, proof "Cov(ν, x̃) = P") needs E[ξ x̃ᵀ | 𝓘_{t−1}] = 0, which holds when the prior is a function of 𝓘_{t−1}. If G̃ at step t is read from sampled-output gradients on B_t's inputs (as the "lambda reading" at bench/oh1.py L478–488 is, after the transport line), prior (b) depends on B_t's membership, and so does ξ: they are correlated in general, g_b is no longer "Thm 5's g* for its own predictable prior" (L20's own claim), and w_b — the weight the decision branch is read at — is undefined, as w_D was in round 3. The existing code fixes the convention: oh1.py L467 "transport (DESIGN M2), in the current basis, from the prior lambda (before this batch)", with Tr = st["lam"] * P(st["dprev"]) computed before L478's update of lam. Fix (one clause, L20): "G̃ for prior (b) is the 4-reading estimate from readings before B_t (the λ state before this batch's reading, as oh1.py L467–474), so prior (b) is a function of 𝓘_{t−1}"; and the same statement for the one-step arms is not needed (G̃ at the fixed state θ_k is target-free and the 64 scored batches are separate from its readings — say so in L21).

### Prediction (round-3 restated; marks given)
- Unchanged by the pre-reading prior: m̂_{t−1} differs from round 3's m̂_t only by excluding (1 − β₁)ĝ_t, which removes the coupling, not the size of the prior error. [fact-based: F5, OH1 v4 logs] θ_500: g_a CE 0.05–0.2 (w_a 0.8–0.95), MSE 0.1–0.6 (w_a 0.4–0.9); T* CE 30–150, MSE 10–60; "depends on T" CE 10%, MSE 25%.
- g_b vs g_a: the theory does not fix the sign (G̃d is a truncation of M2's T; with the order-1 GN carry O1, transport lowers the prior error where ηλ̃p̃ is not small). [fact-based] |g_a − g_b| < 0.05 on CE (70%); g_b < g_a on MSE tensors with ηλ̃p̃ > 1 (55%).
- T0 [computation]: with G = G̃ diagonal, stable with transport iff ηpλ < 2; without, iff ηpλ < 2(1 + w)/(1 − w) (tm3; 38 at w = 0.9).
- Branches as round 3 / proposer: CE B or C (60%); MSE C (55%).

### Findings, classified
- S5 (STRUCTURAL; R-H1, R-H6): predictability of arm (b)'s prior (G̃'s readings) unstated; w_b undefined until it is. Blocks.
- W5 (WORDING): the pre-reading memory after step t−1 is m_t in T0 (L17) and m̂_{t−1} in M1 (L20–21); state the mapping (T0's m_t = M1's m̂_{t−1}) once.
- W6 (WORDING): T0 is not yet in theory/inbox (only the design-scout files are); RUN PLAN item 3 makes its merge a precondition before item 4, which is sufficient. Code (bench/d6_onestep.py) does not exist yet: R-H1b of the shadow priors (pre-reading m̂, pre-batch G̃), per-arm ν, ς̂² and ρ_T is owed at the code audit (L38).

### Row
- R-H0: PASS. R-H0a: PARTLY_ANSWERED.
- R-H00: PASS (decision L5, precision a factor 2 L6, effort small–medium L7, stop L8).
- R-H1: FAIL (S5).
- R-H1b: PASS for the cited oh1.py lines (md5 7a18b61a; L336–377 as round 3; L467–474 transport from the pre-batch λ; L499–500 ν = gp − prior with OH1's filtered prior, correctly cited as the form only). New-code trace owed at code audit (W6).
- R-H2: PASS (R estimate labelled; R not the focus). R-H2a: PASS.
- R-H3: PASS (G̃d truncations, c_B n → ∞, T* first order, T0's mark, ktr a parameter).
- R-H6: FAIL (S5: an input the decision reads, w_b, rests on an unstated estimator choice).
- R-H7: PASS. R-H8: PASS (prediction above, L24–26; cost L28–30). R-H11: PASS (L49). R-H14: PASS (new content each revision; converging, not a loop).
VERDICT: BLOCK
Required fix: (1) S5: state that G̃ in prior (b) comes from readings before B_t (pre-batch λ, as oh1.py L467–474), so prior (b) is predictable; and in L21 that the one-step G̃ readings are separate from the 64 scored batches. WORDING: W5, W6.
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=198649037bb9593432dca987386ec88d items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=198649037bb9593432dca987386ec88d items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 5: rev 4.2 (md5 2ca176f820780c22957d5956593ba0a4, committed b3d7eed; extract 7c81236d). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json (theory signer theory_admin:tm4; active am3).
RULES_AT: 1708912 HEAD: b3d7eed FRAME_DIFF: read (CHARTER appendix: "One login node for the whole swarm"; "Login-GPU runs as a class"; "D6 rev 4" no drop for drafting; "What the two-blocks step-back is for"; none changes the theory row's items)
This row has not passed D6 (rounds 1–4 ROW FAIL): R-H0p on the whole of rev 4.2, then S3/S4/S5 against the rev 4.1 → 4.2 diff, then the row.
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap = order-24 root-test R estimate, labelled (L21); T0's frozen kernel labelled a truncation and a design guard (L17).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed (L17 mark; ρ_T "a design guard (CHARTER §5.4), not a statement about training").
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: g_a, g_b from moments (MEMORY_GAIN Thm 3, Thm 5, §7); one weight per tensor per arm, disclosed stand-ins for the owner-allowed 5W gain (L20).
- L191: "Anything about more than one step or about the final loss." Obeyed: ρ_T's multi-step meaning listed as not given (L11).
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η*.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | **Gain.** $g_t=\mathrm{clip}\big(1-\bar\Sigma^\varsigma_{t-1}/[\bar\Sigma^\nu_{t-1}(1+b)]\big)$, computed **before** this step's update, so the current reading is excluded.

### R-H0p (whole revision)
The rev 4.1 → 4.2 diff touches only L1 (title), L17 (W5 mapping), L20–21 (S5), L25 (prediction), L32/L38 (RUN PLAN, code-audit items) and the CHANGES list. Every option and reading of rev 4.1 (round 4: options (A)/(B)/(C), ρ_T as a labelled design guard, g_a/g_b as Thm 5's g* for their own predictable priors and stand-ins, G̃d's truncations, divergence classes) is unchanged; restated in round 4 and allowed. The new text adds no option or reading: it names where G̃ is read. No theory object treated as a design choice, no bar, no Gaussian, no per-mode trust level, no end-loss claim. R-H0p: PASS.

### Delta: S3, S4, S5 against rev 4.1 → 4.2
- S3 (T): unchanged text; stays resolved (oh1.py md5 7a18b61a, L336–377, L356, L429–431).
- S4 (priors, noise, per-arm w): unchanged; stays resolved. No m̂_t left (grep). W5 applied, L17: "**mapping: T0's m_t is M1's m̂_{t−1}**, one object".
- S5 (prior (b) predictable): RESOLVED. L20: "G̃ the diagonal λ state held BEFORE batch t's reading (as bench/oh1.py L467–474: "transport ... from the prior lambda (before this batch)", Tr = st["lam"] · P(dprev); the λ reading of batch t enters only at L478–488, after Tr), its readings from sampled outputs on sequences separate from B_t (steps ≤ t−1 in the shadow); so prior (b) is measurable before ĝ_t, as prior (a)." Code checked, not only the comment (oh1.py md5 7a18b61a0b670211844dea48c6d59982): in `direction()` the order is L467 comment → L468–474 `Tr = st["lam"] * st["dprev_b"]` or `st["lam"] * P(st["dprev"])` → L478–488 the λ reading `l1, l2` from `sa`, `sb` and the update `st["lam"] = ...` / `.mul_().add_()` / `pi1_update` → L489 onward `ea`, and in the Kalman branch `prior = ea + Tr` (L499), `nu = gp - prior` (L500). So Tr uses the λ state formed from readings at steps ≤ t−1, and batch t's λ reading enters only afterwards: prior (b) is a function of 𝓘_{t−1} (the sampled-output λ readings are target-free in any case). One-step arms, L21: "G̃ ... read at θ_k on 4 sequence sets separate from the 64 scored batches and from F (seeds 62000–62003), before any scored batch, so neither arm reads batch t except through ĝ itself" — disjoint from the scored batches (61000–61063) and F (31002). d_{k−1} is SOAP's realised step at k−1 (predictable). Thm 5's condition E[ξ x̃ᵀ | 𝓘_{t−1}] = 0 holds for both priors, so g_b and w_b are defined.
- Residual (code audit, not text): the D6 shadow must keep its own λ state along the SOAP replay (published SOAP has none) and apply oh1.py's order (Tr before the λ update); listed in L38 ("G̃ (λ state before batch t, as oh1.py L467–474; one-step G̃ on seeds 62000–62003 only) ... a check that no arm reads batch t except through ĝ"). R-H1b of bench/d6_onestep.py owed there (absent now).
- Prediction quote, L25: "g_b (tm4, D6_theory.md, fact-based): |g_a − g_b| < 0.05 on CE (70%); g_b < g_a on MSE tensors with ηλ̃p̃ > 1 (55%)." Matches round 4 verbatim.

### Prediction (unchanged from round 4; marks given)
[fact-based: F5, OH1 v4 logs] θ_500: g_a CE 0.05–0.2 (w_a 0.8–0.95), MSE 0.1–0.6 (w_a 0.4–0.9); T* CE 30–150, MSE 10–60; "depends on T" CE 10%, MSE 25%. [fact-based] |g_a − g_b| < 0.05 on CE (70%); g_b < g_a on MSE tensors with ηλ̃p̃ > 1 (55%). [computation] T0 with G = G̃ diagonal: stable with transport iff ηpλ < 2; without iff ηpλ < 2(1 + w)/(1 − w). Branches: CE B or C (60%); MSE C (55%).

### Findings, classified
- STRUCTURAL: none.
- WORDING (non-blocking, for the RUN-line note): L20 "steps ≤ t−1 in the shadow" — add that the shadow's λ state is its own (SOAP's replay carries none), updated after Tr each step, as oh1.py L468–488.

### Row
- R-H0: PASS (Decision L4–8, Needed? L10–14, Lookups present). R-H0a: PARTLY_ANSWERED.
- R-H00: PASS. R-H1: PASS (S5 resolved; both priors predictable, stand-ins named). R-H1b: PASS for oh1.py L336–377, L395–397, L467–488, L499–500 (md5 7a18b61a); the new-code trace (bench/d6_onestep.py) is a code-audit item before item 4 (L38).
- R-H2: PASS (R estimate labelled; R not the focus). R-H2a: PASS. R-H3: PASS. R-H6: PASS (w_b now defined; fallback threshold tied to the stated precision). R-H7: PASS. R-H8: PASS (prediction above; cost L28–30). R-H11: PASS. R-H14: PASS (each revision new content, converging).
VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=2ca176f820780c22957d5956593ba0a4 items=R-H0a
ROW: PASS
SIGN gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm4 contract_md5=2ca176f820780c22957d5956593ba0a4 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 6: rev 4.3 (md5 1f3b9b072d5d0d012892c16d8e8d5ce3, committed b32b79e; extract f1e79dc0). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json (theory signer theory_admin:tm4; active am3).
RULES_AT: 1708912 HEAD: f53b43f FRAME_DIFF: read (CHARTER appendix: "One login node for the whole swarm"; "Login-GPU runs as a class"; "D6 rev 4" as amended (never drop for drafting); "What the two-blocks step-back is for"; "Reading the theory, and workers as forks"; "Structural changes after a pass" (CARRIED lines); "MACHINERY workers"; SWARM_SETUP §0c wording to match; none changes the theory row's items)
**Own miss, recorded first.** Round 5 (rev 4.2, above) signed "R-H7: PASS" while the MSE leg read branches (A)/(B) at w_a = 1 − g_a with g = OH1's ppool, the object of the open MSEgap miss (OH1v4MSE_theory R-H7: "nothing may be BUILT on the MSE gain"), with no hold. That was a theory-row miss by tm4 (R-H7, "No new method runs while a result that bears on it is open"); the active admin's consolidation caught it. Calibration-case candidate for the coordinator (charter §9 "Learn from every failure"): a delta round that confirms the requested fixes and passes R-H7 without checking the contract's inputs against open misses.
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap = order-24 root-test R estimate, labelled (L22); T0's frozen kernel a labelled truncation and design guard (L18).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed (L18 mark; ρ_T "a design guard (CHARTER §5.4), not a statement about training").
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: g_a, g_b from moments (MEMORY_GAIN Thm 3, Thm 5, §7), one weight per tensor per arm, disclosed stand-ins for the owner-allowed 5W gain (L21).
- L189: "The per-mode form of the expected residual for cross-entropy." Obeyed: CE leg uses no per-mode χ_k (L13 F5 label "not χ_k (no CE per-mode counterpart, BEST_STEP §8 L189)"; L21 "not Theorem 12's χ_k").
- L191: "Anything about more than one step or about the final loss." Obeyed: ρ_T's multi-step meaning listed as not given (L12).
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η* — CE now; MSE after MSEgap.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | **Gain.** $g_t=\mathrm{clip}\big(1-\bar\Sigma^\varsigma_{t-1}/[\bar\Sigma^\nu_{t-1}(1+b)]\big)$, computed **before** this step's update, so the current reading is excluded.

### R-H0p (whole revision)
Options (A)/(B)/(C) and the two secondary findings ("depends on the gain", "depends on T") are readings of one-step decreases of two stand-in priors at fixed states (L6) — measurements of what the theory leaves open, allowed. ρ_T is a labelled frozen-model design guard (L18), not a theory result. g_a, g_b: Thm 5's g* for each predictable prior, stand-ins, not χ_k (L21). The cap is the labelled order-24 estimate of R; R not the focus (L22). Divergence classes per E10.5/CHARTER L390 (L38). No option treats a theory object as a design choice; no bar; no end-loss claim. PASS.

### R-H7 (the stop on rev 4.2)
- MSE hold: complete for runs and decisions. L5: "the MSE leg and its branches wait for MSEgap's result ... No MSE run or branch is read now; this contract runs CE only"; MSE RUN lines removed (RUN PLAN L37–38 CE only; L42 "no MSE RUN line in this contract"); cost CE only (L30); labels L50. Mirrors D4 rev 2 L39 ("MSE after MSEgap (arm B's states)"). Release: L30 "The MSE leg ... is costed with its own contract revision after MSEgap" — a new revision, so a structural round for the areas it touches (CHARTER "Structural changes after a pass"). WORDING W11: name the release event (MSEgap's arms A/B scored with their R-H2b diagnosis in MSEgap_theory.md) and mark the MSE predictions (L25 "MSE 0.1–0.6 ...", L27 "MSE: share 20–60% ...") "inactive until that revision; to be restated then" — they are in the text unmarked.
- CE leg: free of an open result that bears on it. It too reads w_a = 1 − g_a from ppool (L6, L21), so the CE ppool record was checked: late CE g held at 3 seeds (OH1v4_theory.md L219 0.0955, L228 0.120, L231 0.0949; t6 band 0.02–0.15); the early-g INVESTIGATE lines are resolved (OH1v4_theory.md L252–253); the CE misses are routed (OH1v4_active.md L219 oh1v4_ce_a1_s5_T → OH1v5 rev 2.2; L220 _Neff, L221–222 paired s5/s6: no task, with reasons). The only CE miss with an open task is T* (window shorter than predicted, OH1v5); D6 uses the measured adaptive T* and reports "depends on T" from T*/2, 2T* (L6, L21), so it builds on no predicted T and no branch reads the missed number. MSEgap's question is MSE-specific (its why line: ppool vs const "on MSE ... when on CE the same arms tie"). R-H7: PASS.

### Delta: rev 4.2 → 4.3 (git diff --word-diff)
Structural changes: only CHANGES item 1 (the MSE hold, R-H7 above). The other edits are as listed (items 2–5) and do not change the question, arms, estimators, decision rule, prediction or stop condition for CE:
- λ-state line (L21): "G̃ the shadow's own diagonal λ state (SOAP's replay carries none), updated after Tr each step as oh1.py L468–488". Applied.
- Bias exponent (km2 W6): checked against published soap.py (md5 d90c23e2…). L163 `state["step"] += 1` precedes L167 `exp_avg.mul_(beta1).add_(grad_projected, ...)`, and L180 uses `1.0 - beta1 ** (state["step"])`; the first loop step is skipped before any increment (L152–153 `continue`). So after loop step t−1, exp_avg holds exactly state["step"] folded readings and the correct pre-reading correction is 1 − β₁^{state["step"] at that point}, as L21 states ("s = SOAP's state["step"] at that point (the number of updates folded into exp_avg)"). Not off by one; oh1.py (md5 7a18b61a) L465–466 increments then folds the same way. The code-audit item (L39) stands.
- θ_150 shadow start (L21): "max(k − 200, 2) ... from SOAP's first counted step (state["step"] = 1, loop step 2), with the number of window readings at state["step"] ≤ 25 logged". Consistent with soap.py's skipped first step.
- Stop condition (L9), Problem set (L42), labels (L50), cost (L30) restricted to CE; arithmetic checked: 2 × 64 × [4 × 145.64 + 68.14] ≈ 8.33e4 F; + 2.1e3 + 2.2e3 + 5e3 ≈ 9.3e4 F ≈ 1.4e13 flops.

### Prediction (CE unchanged from round 5; MSE inactive)
[fact-based: F5, OH1 v4 logs] θ_500 CE: g_a 0.05–0.2 (w_a 0.8–0.95); T* 30–150; "depends on T" 10%; |g_a − g_b| < 0.05 (70%). [computation] T0 with G = G̃ diagonal: stable with transport iff ηpλ < 2; without iff ηpλ < 2(1 + w)/(1 − w). Branch CE: B or C (60%). MSE predictions: inactive until the post-MSEgap revision.

### Findings, classified
- STRUCTURAL: none.
- WORDING W11 (non-blocking): name the MSE release event and mark L25/L27's MSE predictions inactive (above).
- WORDING W12: L6 "Branches, per loss" → "Branches (CE now; MSE by the post-MSEgap revision)".

### Row
- R-H0: PASS (Decision L4–9, Needed? L11–15, Lookups L44–47). R-H0a: PARTLY_ANSWERED (unchanged).
- R-H00: PASS (CE decision for D4; precision factor 2; effort small–medium). R-H1: PASS. R-H1b: PASS for soap.py L152–180 (d90c23e2) and oh1.py L336–377, L395–397, L465–500 (7a18b61a); bench/d6_onestep.py trace owed at the code audit (L39), before RUN PLAN item 4.
- R-H2: PASS. R-H2a: PASS. R-H3: PASS. R-H6: PASS. R-H7: PASS (MSE held; CE free, above). R-H8: PASS (CE prediction above; cost L30). R-H11: PASS (1 seed, 2 states, CE only, preliminary, L50). R-H14: PASS (new content each revision; converging).
VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=1f3b9b072d5d0d012892c16d8e8d5ce3 items=R-H0a
ROW: PASS
SIGN gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm4 contract_md5=1f3b9b072d5d0d012892c16d8e8d5ce3 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 7: rev 4.4 (md5 d6a6c054b3fa2456780e97d8517d20c5, committed 32e6fcf; extract d141548b). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json (theory signer theory_admin:tm4; active am3). Checklist applied: $SCRATCH/hn_logs/held/masters/theory4/FORK_CHECKLIST.md (R-H7 against every open miss; where each stated error's first-order form breaks down; tm4-sourced text re-derived).
RULES_AT: 1708912 HEAD: 32e6fcf FRAME_DIFF: read (since round 6 at f53b43f: CHARTER appendix "Mechanical lines by script"; "The theory is the novel part: derive, don't recombine" (L422: measurements are kept where they settle a quantity the derivation needs, and say which); "Where code runs" (GPU runs on the emptiest login GPU); SWARM_SETUP wording to match. Only L422 bears on this row: see W15)
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the cap is the labelled order-24 root-test estimate of R (L22); the frozen kernel of the guard is T0's labelled truncation, a design guard (L6, L18).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the 95% guard threshold is a share of S-energy among directions, not a damping, radius or fraction of the step (L6), disclosed with 90/99% sensitivity; T0 labelled [model] for training (L6, L18).
- L22: "the kernel is the one at the end of the step." The guard's G̃ at θ_k is labelled a frozen truncation (L6 "frozen at θ_k"). Obeyed.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: the guard is a per-direction stability count, not a per-mode weight on the step; g_a, g_b one per tensor per arm from moments.
- L189: "The per-mode form of the expected residual for cross-entropy." Obeyed (L21 "not Theorem 12's χ_k").
- L191: "Anything about more than one step or about the final loss." Obeyed: T0 "[model] as a description of training" (L6).
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η* — CE now; MSE after MSEgap.
(coordinator term 2, 2026-11-30, format fix on the signer's request: tm4's quote below no longer matches theory/DESIGN.md after the T0 merge; tm5's current quote is further down) superseded-quote: bs_optimizer/theory/DESIGN.md | For $a_q > 0$ the block radius is < 1 iff $a_q < 2$ (transport, every $w \in [0, 1)$)

### R-H0p (whole revision)
Options (A)/(B)/(C), "depends on the gain" and "depends on T" are readings of one-step decreases of two stand-in priors at fixed states, measured on F; allowed. The guard is T0 item 2's per-direction stability condition under the labelled diagonal truncation (re-derived below), read as a share of S-energy: a design guard, not a theory result about training (L6). ρ_T is a readout only, never read (L6, L18), as T0 item 3 requires. g_a, g_b are stand-ins (Thm 5's g* per predictable prior). The cap is the labelled order-24 estimate of R (L22; R not the focus). Divergence classes per E10.5 and CHARTER L390 (L38). No theory object is a design option; no bar; no end-loss claim. PASS.

### Delta rev 4.3 → 4.4 (git diff --word-diff)
Structural items as listed (CHANGES L53–54); nothing else structural (the remaining edits are CHANGES L55–57 and their consequences in L18, L21, L22, L30, L35–39).
1. **Per-direction guard (CHANGES 1), re-derived from DESIGN §T0 item 2.** The transport block's characteristic polynomial μ² − (1 + w − a)μ + w(1 − a) has p(1) = a(1 − w), p(−1) = (1 + w)(2 − a), |det| = w|1 − a|; Jury: radius < 1 iff 0 < a < 2, for every w ∈ [0, 1). So the guard does not depend on w_b (L6 "(a_q, w_b)" is correct but w_b drops out); a_q = 0 has eigenvalues {1, w}, radius exactly 1, correctly "outside the share" (L6). The guard is the right object under its truncation, and checklist item 2 does not bite: it is a count, no SE is propagated through it.
   - **STRUCTURAL S6 (decision rule; R-H1):** a_q = η*p̃_qλ̃_q (L6), but η* is per scored batch (L22: each of the 64 batches' steps is "scaled by O4's η* = −a₁/uᵀGu with uᵀGu read on the scored batch's inputs"), so arm (b) has 64 values of η* per state and the guard share the branch reads ("is ≥ 95%") is undefined: it is not said whether the share is computed per batch and how the 64 are combined, or at which single η*. Fix (one clause): "the guard is read per scored batch at that batch's η* (arm (b), w_b); it holds at a state if the share is ≥ 95% on every one of the 64 batches (the 90%/99% reads likewise); the per-batch shares are logged (min, median)". Any other explicit rule that names the η* (e.g. the largest of the 64, which is the conservative end since a_q ∝ η*) is acceptable.
   - WORDING W13: L6 "along exact null directions of G the gradient component, and so S_q, is zero" — not so in general: S_q = mean of (ĝ − m − G̃d)²_q, and SOAP's m has a component along G's exact null directions (ESTIMATORS E9: "m is not: a 2e-2 component"); also exact null directions of G are not weight-basis directions of Q in general. Replace with "S_q need not vanish where a_q = 0 (m has null-direction components, E9); that S-energy is logged and counted in the denominator of the share".
   - 95% disclosed, read also at 90% and 99%, (C) if the branch changes: acceptable under R-H6 (the decision does not rest on the value).
2. **"depends on T" arms dropped (CHANGES 2).** Consistent: "depends on T" is a secondary finding for D4, not a branch; D4's 5W gain has no window (cited D4_active.md CARRY-TO-RUN-NOTE); a failed rescale reads "not resolved". PASS.
3. **Call-3 first reading (CHANGES 3).** At loop step 2, SOAP's exp_avg holds 0 folded readings (soap.py skips its first loop step, L152–153; state["step"] = 0 before L163's increment), so the pre-reading prior is 0/(1 − β₁⁰) = 0/0; starting the shadow at call 3 avoids it. oh1.py ppool_gain (md5 7a18b61a, L336–346) returns g = 1 on an empty window (no 0/0). But one non-finite ν recorded in W["nu"] would make every later window mean non-finite, and `min(max(gw, 0.0), 1.0)` (L364) passes a NaN through. WORDING W14 / code-audit item: "the shadow asserts a finite ν and ς̂² before ppool_record; a non-finite reading stops the replay (INVESTIGATE)".
4. **uᵀGu on the scored batch's inputs (CHANGES 4) — am3's question: is η* predictable relative to the F-score? Yes.** The scored batches (seeds 61000–61063) are disjoint from F (seed 31002) (L22 "disjoint from F"); η* is a function of the batch's inputs (uᵀGu; for CE, G = ΨᵀH_ℓΨ/n with H_ℓ the softmax Hessian of the outputs, target-free) and of the batch's reading through u and a₁, i.e. of what the step sees (BEST_STEP §7, Theorem 9's setting), and of nothing on F. So the F-score L_F(θ) − L_F(θ + d) is an unselected evaluation of a step fixed before F is read: no E2-type coupling (E2 concerns a scale read on the NEXT training batch). The batch-GN uᵀGu is a stand-in for the full-data uᵀGu (DESIGN O4: "the ratio is a biased estimate of η*"), as labelled. The shadow gains g_a, g_b are formed along the replay before the one-step batches and do not read them (L21–22). Not structural.
   - WORDING W15a: a₁ in "η* = −a₁/uᵀGu" (L22) is not defined in rev 4.4; state it (e.g. "a₁ = ĝ_t·u on the scored batch" or the prior's ·u), with its stand-in label.
   - P̃ as the batch-mean SOAP denominator: a stand-in, labelled (L18). PASS.

### Checklist item 2 (where each stated error's first-order form breaks down, and whether the decision is read there)
- **STRUCTURAL S7 (R-H2a): the branch reads the gain with no uncertainty rule.** L6 decides (A) "if that gain is ≥ 5% at both states", (B) "≤ 1% at both states", where the gain is "(b at w_b) − (a at w_a), paired by batch, relative to (a at w_a)'s decrease"; L22 logs "the paired gain (b) − (a) and its SE over 64 batches", but no branch compares the estimate with its error. The proposer's own prediction is a gain of 0–5% of arm (a)'s decrease (L27), i.e. in the region where a 64-batch SE comparable to a few percent decides between (A), (C) and (B); the decision's precision (factor 2, L7) is not shown to be met by the estimator (R-H2a: "FAIL if the estimator's error exceeds what the decision needs"). The relative gain is also a ratio of means whose first-order delta-method error is unreliable if arm (a)'s mean decrease is small against its spread (the same breakdown as D3 C1/S2 and D1 rev 2). Fix, exact and at no cost (the D3 rev 3.1 form): per scored batch i, Z_i^A = (dec_b,i − dec_a,i) − 0.05·dec_a,i and Z_i^B = (dec_b,i − dec_a,i) − 0.01·dec_a,i (paired, batch the sampling unit, 63 dof); (A) if mean(Z^A) − 2 SE(Z^A) > 0 at both states and the guard holds; (B) if mean(Z^B) + 2 SE(Z^B) < 0 at both states; (C) otherwise; require mean dec_a > 2 SE(dec_a) at each state, else (C); the ratio and its delta-method SE are a labelled readout only; "per state, 2 SE; no family-wise claim". The same rule for the common-w = 0.9 read and the rescale check.
- η* = −a₁/uᵀGu: a ratio that breaks down where uᵀGu → 0 (H3); there the cap binds (L22) and the step is classified (L38). No SE propagated; not read near a zero by a branch. PASS.
- The guard share: a count, no SE. PASS.

### R-H7 (every quantity the branches read, against open misses)
- w_a, w_b (ppool, CE): late CE g held at 3 seeds; INVESTIGATE lines resolved; CE misses routed; the open T* task (OH1v5) is not read by a branch (round 6 above; unchanged). MSE held for MSEgap (L5, L30, L42): complete.
- The cap (order-24 root-test estimate): the open p7r5_item2 why-task (active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md) records that `a1s1b_red.rho_of` overflows float64 at high order for directions with small ρ̂ ("Fix: normalise u before the root test and rescale ρ̂ (exact by BEST_STEP Theorem 3.1)"). A NaN cap would void an arm's step. Not a theory miss; a known code defect with a known fix. WORDING W16 / code-audit item: "u is normalised before the root test and ρ̂ rescaled (p7r5_item2), checked by the code auditor".
- G̃, P̃, η*: no open miss reads them (D3 S2 concerns D3's count rule, not shared code). DERIV: not an input.
- R-H7: PASS, conditional on W16 entering the code-audit list.

### Derive-don't-recombine (CHARTER L422 (3))
- D6 is a measurement of a quantity the derivation needs (the transport term's one-step value and the frozen-recursion guard; DERIV rev 1.1's measurements table maps D6 to "transport, T*"). WORDING W15: name that in the Decision ("settles DERIV's transport quantity …").

### Prediction (CE unchanged; MSE inactive)
[fact-based: F5, F9, OH1 v4 logs] θ_500 CE: g_a 0.05–0.2 (w_a 0.8–0.95); T* 30–150; "depends on T" 10%; |g_a − g_b| < 0.05 (70%). [computation, T0 item 2] guard with transport: a_q < 2, independent of w. New [fact-based, F9 CE ηpλ max 0.015–4.04 at SOAP's rate; O4's η* rescales]: the per-batch guard share ≥ 95% at both CE states on ≥ 60 of 64 batches (65%). Branch CE under the S7 rule: (C) 60%, (B) 30%, (A) 10% (the 2-SE rule moves outcomes from (A)/(B) to (C) when the gain is small; as written: B or C 60%). MSE predictions inactive until the post-MSEgap revision.

### Findings, classified
- STRUCTURAL S6: the guard's η* is undefined (64 per state); fix above.
- STRUCTURAL S7: no uncertainty rule on the gain branch (R-H2a); exact paired Z fix above.
- WORDING W13 (S_q at a_q = 0), W14 (finite-ν assertion before ppool_record), W15 (name the DERIV quantity D6 settles), W15a (define a₁), W16 (normalise u before the root test, p7r5_item2).
- am3's question (η* predictable relative to F): yes; not structural.

### Row
- R-H0: PASS (Decision L4–9, Needed? L11–15, Lookups L44–47). R-H0a: PARTLY_ANSWERED (unchanged; T0 now merged, so the guard's stability condition is a computation from theory/DESIGN.md §T0).
- R-H00: PASS. R-H1: FAIL (S6: the guard's input undefined). R-H1b: PASS for soap.py L152–180 (d90c23e2), oh1.py L336–377 and L387–435 (7a18b61a); bench/d6_onestep.py trace owed at the code audit (L39), with W14 and W16 added.
- R-H2: PASS. R-H2a: FAIL (S7). R-H3: PASS. R-H6: PASS (95% disclosed with sensitivity). R-H7: PASS (with W16). R-H8: PASS (prediction above; cost L30, ≈ 9.3e4 F ≈ 1.4e13 flops, rechecked). R-H11: PASS (1 seed, 2 states, CE only, preliminary, L50). R-H14: PASS.
VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=d6a6c054b3fa2456780e97d8517d20c5 items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=d6a6c054b3fa2456780e97d8517d20c5 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 8: rev 4.5 (md5 71f3d1cec33fdebb2f9e103c61644823, committed e199958; extract e3a02e28). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json (theory signer theory_admin:tm4). Checklist applied: $SCRATCH/hn_logs/held/masters/theory4/FORK_CHECKLIST.md (items 1–3; S6 and S7 are tm4-sourced fixes and were re-derived, not accepted).
RULES_AT: 1708912 HEAD: cb34432 FRAME_DIFF: read (since round 7 at 32e6fcf: CHARTER appendix "Reading the theory, and workers as forks", "Structural changes after a pass", "MACHINERY workers", "Cheaper calibration", "Login-GPU runs as a class"; SWARM_SETUP "Workers are forks of the active master"; none changes the theory row's items for this contract)
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap = labelled order-24 root-test estimate (L22); the guard's frozen kernel is T0's labelled truncation (L6).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: 95% is a share of S-energy (disclosed, 90/99% → (C)); order 1 labelled (L23).
- L22: "the kernel is the one at the end of the step." Kernel at θ_k labelled a frozen truncation (L6). Obeyed.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: per-direction stability count, not a weight on the step; Z rules are moment-based (paired SE), no distributional form.
- L189: "The per-mode form of the expected residual for cross-entropy." Obeyed: g per tensor (L21).
- L191: "Anything about more than one step or about the final loss." Obeyed: T0 "[model] as a description of training" (L6); MSE hold (L5).
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η* — CE now; MSE after MSEgap.
QUOTE: bs_optimizer/theory/DESIGN.md | For a_q > 0 the block radius is < 1 iff a_q < 2 (transport, every w ∈

### R-H0p (whole revision): PASS
Restated in BEST_STEP terms: (i) the object measured is the one-step decrease on F (a fixed 2048-sequence stand-in for the full data, Thm 10.4's reference) of two order-1 stand-in steps (SOAP's P̃, O4 scale capped at the labelled R estimate), differing only in the prior (carried m̂ vs transported m̂ + G̃d, DESIGN M2 order 1, GN, diagonal) — a measurement of what the theory leaves open, not called the best step: allowed. (ii) w_a, w_b = 1 − g from MEMORY_GAIN Thm 5's pooled gain per prior, labelled stand-ins for the 5W gain (L50): allowed. (iii) the guard is T0 item 2 under the labelled diagonal truncation, [model] for training: allowed; ρ_T readout only (L6). (iv) branches by paired 2-SE rules; (C) where unresolved; no bar, no end-loss claim. (v) MSE held (L5, L42). (vi) W15: D6 named as settling DERIV's P and T* (L6) — a measurement kept for the derivation (CHARTER L422): allowed. No option treats a theory object as a design choice.

### Delta rev 4.4 → 4.5 (git diff checked; only L1, L6–7, L22, L27, L39, CHANGES, L94 changed)
- **S6 resolved.** L6: "read per scored batch i at that batch's η*_i (arm (b), w_b), the S-energy share … is ≥ 95% on every one of the 64 batches (the 90%/99% reads likewise; per-batch shares logged, min and median)". Each batch's share is now a defined number; "every one of 64" is the min over batches — a stricter statistic than the mean, consistent across the 90/95/99 reads (all three as "on every batch"), so the (C)-on-change sensitivity still means the decision does not rest on the constant (R-H6). Re-derived from T0 item 2 (DESIGN §T0 L225, QUOTE above; round 7's QUOTE line used $…$ markup not present verbatim in DESIGN.md — WORDING W20 for the round-7 record): with transport the 2×2 block radius < 1 iff 0 < a_q < 2 for every w ∈ [0,1), so w_b drops out — correct. a_q = 0 (eigenvalues 1 and w): radius exactly 1, outside the share — correct. W13 applied (S_q need not vanish at a_q = 0; counted in the denominator).
- **S7 — the paired-Z form is right, but its SE is incomplete: NEW STRUCTURAL S8 (R-H2a), a gap in tm4's own round-7 prescription.**
  - Re-derived: with Z_i^A = gain_i − 0.05·dec_a,i, mean Z^A > 0 ⟺ mean gain / mean dec_a > 0.05 given mean dec_a > 0 — a ratio of MEANS over the 64 batches, matching "ratio gain/dec_a is a readout only" and the paired form (gain_i and dec_a,i on the same batch i, L6). "dec_a resolved (mean dec_a − 2 SE > 0) at both states, otherwise (C)" is defined first. Correct as far as it goes.
  - The gap: every dec_{·,i} is scored on the SAME F (2048 sequences, seed 31002, L22). The contract's SE is "±2 SE (paired)" over the 64 batches (L6), which captures only the batch-draw variation. The F-sampling error is common to all 64 batches, so it does not average out over i and is not in a between-batch SE; the decision targets the decrease on the data F stands for (Thm 10.4), so that error belongs in the SE. For a paired difference of two nearby steps (gain_i = L_F(θ+d_a,i) − L_F(θ+d_b,i)) the per-sequence differences are correlated across batches, so the omitted term is not negligible a priori (no measurement of its size exists). With the branch read at mean Z ± 2 SE and predicted gain 0–5% of dec_a (round 7), an understated SE can move (C) to (A) or (B).
  - Fix (free; same data): log per-sequence losses on F per arm and batch (z_{i,s}); SE² = Var_i(z̄_{i·})/64 + Var_s(z̄_{·s})/2048 (sum of the two marginal-mean variances; conservative for the crossed design), for Z^A, Z^B and for the dec_a-resolved test; or a two-way bootstrap over batches and sequences. State it as "SE over batches and F's sequences (crossed)".
- **Checklist 2 (where first-order forms break):** no SE is propagated through a quantity near zero: η*_i enters each batch's own Z_i directly (not delta-propagated); dec_a's denominator is resolved before the side is read; the ratio is a readout only (if its SE is printed, label it "[truncation: first order; not read]" — WORDING W17). The guard is a count with no SE. PASS apart from S8.
- **(iv) MSE hold:** complete (L5, L42, CHANGES 7, L27 "MSE predictions inactive"). WORDING W18: L25's header still lists tm4's round-3 MSE numbers (MSE 0.1–0.6, T* 10–60, 25%) without "inactive"; mark them so.
- **(v) Nothing else structural changed.** a₁ (W15a) defined as ⟨mix, u⟩ "[stand-in for ḡ·u]" — correct label; it contains the batch reading (1 − w)ĝ, so η* is batch-read; it is scored on F disjoint from the batches (seeds 61000–61063 vs 31002), so nothing is selected on F (round 7 answer stands). W15: "the transported prior's error P" — D6 logs g = tr P/tr S and S_q, so P per tensor is g·tr S; WORDING W19: say "P per tensor as g·tr S from the logged S_q (a plug-in)". W14, W16 listed as code-audit items (L39) — correct.

### R-H7 (checklist 1: each quantity the branches read vs open misses)
Branches read: dec_a, dec_b on F (one-step, O4 scale, R-estimate cap: p7r5_item2's rho_of overflow → W16 normalises u, code-audit item), g_a, g_b (Thm 5 ppool on CE: CE late gain held 3/3 seeds; open CE misses T*/N_eff routed to OH1v5 and not read by a branch — D6 uses the measured T*), the guard (T0, merged ed04e4c). MSEgap miss: MSE held. DERIV stage 3 (held, FAIL): not read by D6. D3/D1 S2: not applicable (no η-band rule here). PASS.

### Row
- R-H0: PASS (Decision, Needed?, Lookups L4–15, L44–47).
- R-H0a: PARTLY_ANSWERED (T0 merged gives the guard; the gain's size at these states is measured).
- R-H00: PASS (decision: transport in the D4 line + DERIV's P, T*; precision factor 2; effort small–medium).
- R-H1: PASS (stand-ins named: G̃, P̃, batch GN in O4, a₁, w_a/w_b).
- R-H1b: owed at code audit (bench/d6_onestep.py absent); add to L39: per-sequence F losses logged and the crossed SE (S8).
- R-H2: PASS (R estimate labelled, rough R).
- R-H2a: FAIL — S8 (SE over batches only; F-sampling component omitted; free exact fix).
- R-H3: PASS (truncations listed L23, L6).
- R-H6: PASS (95% disclosed with 90/99 → (C); 5%/1% thresholds from the precision line).
- R-H7: PASS (above).
- R-H8: prediction restated for the rule as written: CE branch (C) 60%, (B) 30%, (A) 10% (round 7) stands; the guard prediction is restated for the decision statistic — guard ≥ 95% on ALL 64 batches at both states: 45% (round 7's "≥ 60 of 64" 65% was not the rule's statistic); with S8's crossed SE, (C) rises to 65%, (B) 27%, (A) 8% [fact-based; F5, F9, OH1 v4 logs].
- R-H11: PASS (1 seed, 2 states, CE, preliminary, single-problem; L50).
- R-H14: PASS (no move).

STRUCTURAL: S8 (R-H2a). WORDING: W17 (ratio SE label), W18 (L25 MSE numbers inactive), W19 (P as g·tr S plug-in).
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=71f3d1cec33fdebb2f9e103c61644823 items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=71f3d1cec33fdebb2f9e103c61644823 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 9: rev 4.6 (md5 0f3c239537c687e4583c94e75363c623; extract 7b22e684). Theory admin tm4 (fork), 2026-11-30. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json. Checklist: $SCRATCH/hn_logs/held/masters/theory4/FORK_CHECKLIST.md applied (S8 is tm4-sourced text: re-derived below, not accepted).
RULES_AT: 1708912 HEAD: b77330c FRAME_DIFF: read (since round 8 at cb34432: CHARTER appendix "The theory is the novel part: derive, don't recombine", "Where code runs", "Mechanical lines by script"; none changes the theory row's items for this contract)
RULINGS (BEST_STEP, verbatim from $SCRATCH/hn_logs/held/masters/theory4/RULINGS.md):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: unchanged from round 8 (cap = labelled root-test estimate; 95% is a disclosed share with 90/99 sensitivity, not a fraction of the radius).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: frozen recursion labelled [model]/[truncation] (L6).
- L22: "the kernel is the one at the end of the step." Kernel at θ_k labelled a frozen truncation (L6). Obeyed.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: the crossed SE is a moment identity (below), no law assumed.
- L189: "The per-mode form of the expected residual for cross-entropy." Obeyed: g per tensor.
- L191: "Anything about more than one step or about the final loss." Obeyed: T0 [model] for training; MSE leg held.
OWNER QUESTION: none.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η* — CE now; MSE after MSEgap.
QUOTE: bs_optimizer/theory/DESIGN.md | For a_q > 0 the block radius is < 1 iff a_q < 2 (transport, every w ∈

### R-H0p (whole revision): PASS
Unchanged readings from round 8 (one-step decreases on F of order-1 stand-in steps; guard from T0 item 2, frozen-recursion [model]; branches by paired moment rules; MSE held; ρ_T readout only). The only new reading is S8's SE (below), a moment identity that misstates no theory object.

### Delta rev 4.5 → 4.6 (git diff checked: L1, L6, L25, L27, L39, CHANGES, L102 changed; nothing else)
- **S8 resolved (re-derived).** Contract L6: "with z_{i,s} the per-sequence quantity on F for batch i and sequence s, SE² = Var_i(z̄_{i·})/64 + Var_s(z̄_{·s})/2048 (the F-sampling error is common to all batches and does not average out; this sum is conservative for the crossed design)". Derivation: write the 64×2048 array by its two-way (ANOVA/Hoeffding) decomposition z_{is} = μ + a_i + b_s + e_{is} (a: batch draw, b: F's sequence sampling, e: interaction; mutually uncorrelated, mean zero, under independent sampling of batches and of F's sequences — no additivity or distributional assumption needed for the second-moment identities). Then
  Var(z̄_{··}) = σ_a²/64 + σ_b²/2048 + σ_e²/(64·2048);
  E[Var_i(z̄_{i·})] = σ_a² + σ_e²/2048 (b̄ is common to every batch mean and cancels);
  E[Var_s(z̄_{·s})] = σ_b² + σ_e²/64 (ā cancels).
  So E[SE²_contract] = Var(z̄_{··}) + σ_e²/(64·2048): conservative by exactly one interaction term, as the contract says. Exact alternative (not required): subtract MS_e/(64·2048), with MS_e the interaction mean square. Pairing: z_{i,s} for Z^A is gain_{i,s} − 0.05·dec_{a,i,s}, gain_{i,s} = dec_{b,i,s} − dec_{a,i,s}: both arms' steps from batch i scored on the same sequence s of F — a paired per-sequence difference, not separate variances added (L6 "per-sequence quantity on F for batch i and sequence s"; L39 "per-sequence F losses logged per arm and batch (z_{i,s})"). F is the fixed scoring set, 2048 sequences, seed 31002 (L22), disjoint from the scored batches (seeds 61000–61063, L22).
- Checklist 2 (first-order breakdown): Z^A, Z^B and mean dec_a are linear in the z_{i,s}, so the SE is exact in form (no delta method); the ratio gain/dec_a is a readout only, its SE labelled "[truncation: first order; not read]" (L6, W17). No decision reads a first-order propagated error. PASS.
- W17 (L6), W18 (L25: MSE numbers "inactive, held for MSEgap"), W19 (L6: "P (per tensor as g·tr S from the logged S_q, a plug-in)"), W20 (L6: DESIGN.md L225 quoted; grep finds the string once in DESIGN.md §T0): all present verbatim.
- Prediction inserted verbatim (L27).

### Row
- R-H0: PASS (Decision, Needed?, Lookups unchanged and present).
- R-H0a: PARTLY_ANSWERED (T0 item 2 gives the guard's condition exactly; the gain at these states is measured).
- R-H00: PASS (unchanged; the crossed SE costs only logging per-sequence losses already computed).
- R-H1: PASS (all stand-ins labelled; z_{i,s} paired as defined).
- R-H1b: code audit owed (bench/d6_onestep.py absent): per-sequence F losses per arm and batch, the crossed SE, and the items listed at L39.
- R-H2 / R-H2a: PASS (cap = labelled rough estimate; the SE is conservative, error of the conservatism stated by the identity above).
- R-H3: PASS (truncations labelled; frozen recursion [model]).
- R-H6: PASS (95% disclosed with 90/99 sensitivity → (C); 0.05/0.01 thresholds are the decision's precision, disclosed).
- R-H7 (checklist 1): PASS — MSEgap still unscored for its reruns (MSEgap_theory.md L832–833: msegap_B_s5 stopped, MISS-ROUTED FL20), and the MSE leg stays held (L5–L6 "CE now; MSE after MSEgap"); CE leg reads no open miss (round 6 finding unchanged); p7r5_item2 overflow handled by the code-audit item "u is normalised before the root test" (L39).
- R-H8: prediction unchanged from round 8 (inserted at L27): guard ≥ 95% on all 64 batches at both states 45%; branches (C) 65%, (B) 27%, (A) 8%; CE g_a 0.05–0.2, T* 30–150; MSE inactive.
- R-H11: PASS (1 seed, 2 states, preliminary labels unchanged). R-H14: PASS.
- WORDING (non-blocking) W21: add after "this sum is conservative for the crossed design": "(by σ_e²/(64·2048), the interaction variance over the cell count; exact if MS_e/(64·2048) is subtracted)".

R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H0a
ROW: PASS
SIGN gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm4 contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b TRACE (rev 4.6 code) — theory_admin:tm5 (fork), 2026-11-30, requested by code_auditor:cam (coordinator standing permission)
RULES_AT: cb34432 HEAD: cd747be FRAME_DIFF: none
Code traced (md5 verified): $SCRATCH/hn_logs/held/D6/code_r46/bench_d6_onestep.py 67440575a9a4bcf105dd70887a87dd00 (staged as bench/d6_onestep.py); TRACE.md 7d2fe255…, RUN.md 07b81fa1… (read, not relied on). Imports read at oh1.py 7a18b61a (L336–435), bso.py 6e264a04 (uGu L80–88, sampled_vector L70–77). Contract 0f3c239537c687e4583c94e75363c623. Smoke $SCRATCH/hn_logs/held/D6/smoke_r46/ (SMOKE=1, labelled not usable). My probe: $SCRATCH/hn_logs/held/masters/theory5/D6r46_trace/rhoT_probe.py (5648ac19…), output rhoT_probe_output.txt (8ff445ed…), login CPU, seconds.
RULINGS: L21 "No frozen-kernel statements." — T0/guard and ρ_T are labelled [truncation: frozen at θ_k] design guards, not theory (contract L18); obeyed. L23 "No distributional form" — the crossed SE is a moment identity; obeyed. L191 — no multi-step claim read; obeyed.

| theory quantity (statement) | code (file:line) | verdict |
|---|---|---|
| prior (a) m̂_{t−1} = exp_avg/(1−β₁^s), s = state["step"] (contract L21; km2 W6) | replay L214–215 (before opt.step, current reading not in exp_avg); onestep L417–418 | agree |
| transport G̃d (DESIGN M2 T^(1), GN, diag in Q) | transport() L121–124 = λ·P(d); prior (b) L217–221; one-step Tk L436; U0 smoke max rel 2.99e-16 | agree (labelled truncation) |
| G̃ held before batch t's reading (contract L21, oh1.py L467–474) | Tr at L217 uses st["lam_sh"]; update after, L234; one-step λ from seeds 62000–62003 only, L425–435, overlap check L448–449/L487 | agree |
| diag G reading scale (E[(Ψᵀs)²]/N = diag G, CE H) | lam_reading L129 (Bh·T)·P(g)², g = ∇(z·s).sum()/(Bh T); L433–435 (B T); sampled_vector E[ssᵀ]=diag p−ppᵀ | agree (unbiased; 4-reading stand-in, labelled) |
| ς̂² (E1, xsep, c_B=1/B, f=31) and ν, window, b_T, clip (MEMORY_GAIN Thm 3, §7) | Gq L208–209 at θ_t on separate sequences; ppool_record (oh1 L386–397) Ssig basis-invariant; ppool_gain called before record (L230, current reading excluded); g_at_T L137–146 = oh1 L356–364's b_T and clip | agree |
| T*, T*/2, 2T* clipped, T2CLIP | save_state L282–290 | agree |
| non-finite ν/ς̂² stop before ppool_record (W14) | L223–228 | agree |
| O4 η* = −a₁/uᵀGu, a₁ = mix·u, uᵀGu batch GN (CE H) | L468–471; bso.uGu L80–88; Gv L320–328 same 1/N | agree (labelled stand-in) |
| R estimate: root test order 24 on u/|u|, ρ = ρ̂/|u| (Thm 3.1) | L472–476 | agree; cap is 0.999·ρ̂ (RCAP L65): owner's labelled guard (CHARTER L171); W-T3 below |
| crossed SE (S8) SE² = Var_i/64 + Var_s/2048 on z_{i,s} | crossed() L363–380; tables L499–503 (z = (D_b−D_a) − 0.05 D_a etc., per sequence); branch L599–613 | agree (exact identity, conservative by σ_e²/(IS); se_corr readout only) |
| T0 item 2 block radius (transport: trace 1+w−a, det w(1−a); none: 1+w−(1−w)a, w) | block_radius L350–360 | agree |
| guard: S-energy share with radius<1 at a_q = η*_i p̃_q λ̃_q, per batch at bwb's η*_i, ≥t on every batch, 90/95/99 → (C) if they differ | gshare L536–549 (η*_i = unclipped etas of bwb), final L611–613; S_q L458 = mean (ĝ−m−G̃d)²; S_null L554 | agree |
| T0 item 1 recursion for ρ_T (readout) | Mapply L518–527: m' = w(m − ηG̃P̃m) + (1−w)Ge, e' = e − ηP̃m' | agree in form; G = batch GN on gsets[0] (W-T2) |
| order-1 rescale check "gain ∝ w/0.9" vs the two measured gains (contract L21) | L616–617: compares rel_w = gain_w/dec_a(w_a) with rel_09·w̄_b/0.9 = gain_09·w̄_b/(0.9·dec_a(0.9)) | **MISMATCH** (C-T1) |

Cam's points:
1. **Guard reuse for the w = 0.9 branch.** branch("09") (L605) reads the same guard_t as branch("w"): the share at arm (b)'s η*_i with w_b. That is the contract's text (L6: "read per scored batch i at that batch's η*_i (arm (b), w_b)"); no separate guard for the 0.9 read is signed. Consequence: the guard term is identical in both reads, so "depends on the gain" (br_w ≠ br_9) can come only from the Z-tests, never from the guard — consistent with what that finding is meant to measure. The guard is not the stability of the b09 step itself (its η*_i differs; w drops out by T0 item 2, η* does not): the print must say so (W-T1). The 95% value: no branch rests on it (90/95/99 must agree, else C; L611–613) — R-H6 PASS; T0 is a design guard [truncation], not theory. PASS.
2. **Crossed SE incl. the sequence error.** Computed as stated, on the per-sequence I×S tables (Var_s(column means)/S is the F-sequence error). First-order: none — Z^A, Z^B, dec_a are linear in z_{i,s}, the SE is an exact moment identity (conservative by σ_e²/(IS)). Where it breaks down: only the 2-SE normal reading with I = 64 batch means if per-batch decreases are heavy-tailed (e.g. a mix of cap-set and uncapped batches; binds are logged per arm, L486) — not a first-order failure; the ratio SE is labelled "[truncation: first order; not read]" (L575–577). PASS.
3. **Transport and T0 diagnostics.** Transport as M2 T^(1) GN-diag, λ state timing as signed (table). block_radius = T0 item 2 exactly; t0check smoke reproduces 2, 3.714, 2, 38 and item 3's eigenvalue 1. ρ_T: the full 2P×2P map as T0 item 1, readout only, never read (L583). Smoke ρ_T is identical (1.13441) for η*_09, η_SOAP and no-transport at both states: my probe shows this is the 8-iteration smoke (NIT=8): at 8 its ρ = 1.134414 for η 0.0243 with and without transport, at 60 its 2.251 (with) vs 1.0014 (without), η=0 → 0.99997 (item 3's eigenvalue 1), η=1 → 129.7. So at the production NIT = 60 the readout separates η and transport as T0 predicts (smoke max a_q = 3.45 > 2 ⇒ a block radius ≈2.45 in the diagonal model). Not a bug; W-T2.

Mismatch:
- **C-T1 (CODE fix; not a contract change):** contract L21 "if the predicted and measured gains differ by more than a factor 2 ... 'depends on T' is reported 'not resolved'". The code (L616–617) compares gain/dec_a ratios, i.e. multiplies the contract's gain comparison by dec_a(0.9)/dec_a(w_a) (smoke: 0.040/0.052 and 0.039/0.055, a 23–29% shift), so resc_ok can differ from the signed rule. Fix: resc_ok on gains: pred_gain = gain_09 · w̄_b/0.9 vs gain_w (state by state, factor 2). The T*/2 and 2T* classification (L620–621) may stay on ratios as a labelled readout ("[truncation: order-1 rescale; dec_a at 0.9 as denominator]"), since dec_a at those weights is not measured. A finding for D4 ("depends on T") is read from this, so it is fixed before the run.
WORDING (non-blocking, apply in the code note or print labels):
- W-T1: GUARD/BRANCH print: "guard at arm (b)'s η*_i (w_b) for both reads; not the stability of the b09 step"; optionally log the share at b09's η*_i as a readout.
- W-T2: RHO_T label: "G = batch GN on G̃ set 62000 (32 sequences) [stand-in for the full GN at θ_k]"; print the last-half log-growth spread as a convergence readout.
- W-T3: steps at the 0.999·ρ̂₂₄ cap are labelled "cap-set (at 0.999·ρ̂₂₄)" (CHARTER L175); the contract says "capped at the root-test R estimate".
- W-T4: block_radius at a_q = 0 can round to 1 ± 1 ulp; the 'disagreements' count (L543) detects it; treat a_q == 0 explicitly as outside.
Smoke vs prediction (R-H7): all numbers are SMOKE=1 (K=40, states 12/20, 2 batches, F=64) and labelled not usable; none is compared with tm4's θ_150/θ_500 predictions (g_a 0.556/0.288 at k=12/20 vs 0.05–0.2 at θ_500, T* 10/8 vs 30–150, are early-state smoke values). Markers: TRANSPORT UNIT OK, T0 DIAG OK, ALLDONE replay, ONESTEP DONE, STATE MD5 MISMATCH on the negative test (exit 1). No stop marker. Nothing stops the plan on theory grounds once C-T1 is fixed.
R-H1b: FAIL
(coordinator term 2, 2026-11-30, format fix on the signer's request: the line below had extra code_md5=/wrapper_md5= fields the gate rejects; its verdict is restated in gate form further down) superseded-sign: gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=0f3c239537c687e4583c94e75363c623 code_md5=67440575a9a4bcf105dd70887a87dd00 items=R-H1b

## R-H1b TRACE delta (rev 4.6b code) — theory_admin:tm5 fork, 2026-11-30 (brief: cam, code_auditor, standing permission)
RULES_AT: cb34432 HEAD: c6c353a FRAME_DIFF: read (CHARTER appendix "Rankings of published optimizers are not results"; does not touch this trace)
Code: $SCRATCH/hn_logs/held/D6/code_r46b/bench_d6_onestep.py md5 3798cd92db19f40ff355d1a233ea1d10 (was 67440575…), run_d6.sh 3ff2f3347f51a3a70dbdcfe3477b026f, TRACE.md 72b64f7b…, RUN.md f23db3f0… (md5s verified). Smoke $SCRATCH/hn_logs/held/D6/smoke_r46b/. Check: $SCRATCH/hn_logs/held/masters/theory5/D6_46b_check/ulp.py, ulp_out.txt.
Diff 67440575→3798cd92 read in full; every hunk classified:
- **C-T1 FIXED.** L657–658: `pred = gain_09·wbar_b/0.9`; `resc_ok = 0.5 ≤ gain_w/pred ≤ 2.0` per state — gains compared directly, factor 2, as the contract's rescale rule (rev 4.6 CHANGES 2/5, L71/L101). T*/2, 2T* readout keeps ratios and is labelled "[truncation: order-1 rescale; dec_a at 0.9 as denominator]" (L664–665). gain_w, gain_09 are the measured gains (L536–537). PASS.
- **W-T1 applied** (GUARD print L617–618: "the guard at arm (b)'s eta*_i (w_b) for both reads, not the stability of the b09 step"); b09-η* guard added as readout only (L583–584, never read by br_*). **W-T2 applied** (RHO_T label L623–624). **W-T3 applied** (capset labels L540–545, ZTEST/BRANCH prints L610–613, L668–675; CHARTER L395 cite correct). **W-T4 applied** (L575: `& (a_q > 0)`).
- Other hunks (cam must-fixes): check_ref/refcheck (pinned θ md5), replay.json provenance self-check, G̃-set/F overlap stop, NaN/≤0 ρ̂ → INVESTIGATE exit — none changes a theory quantity; each enforces a contract condition (L22 sets separate; "never inside R" for an unclassified step, CHARTER L170/E10 item 5(i)). PASS.
- New behaviour traced: ρ̂₂₄ = +inf → step left uncapped, counted as `noedge`, labelled (L503–504). Same computation as rev 4.6 (non-finite → η_s), now labelled; such a step is "left R or unclassified" (E10 5(i)), never inside. See W-T6.
- run_d6.sh: does not change what is computed — fixes YLOSS=ce, YSEED 5, YLR 0.025, YK 600, YDEV cuda default; unsets SMOKE, D6_SMOKE_FORCE_RHO, D6_SMOKE_THETA_MD5 (L71) so the negative-test hooks cannot reach a gated run; checks contract md5 0f3c2395…, soap.py d90c23e2…, onestep reads only a replay written by the same d6_onestep.py md5. NIT, batches, F are in the code, untouched. PASS.
- **Guard disagreements at k=12 (2; k=20: 0).** Not a 1-ulp case near a_q = 2: my reproduction of block_radius (float64, 4000-point log sweep each side of 2 and above 0, plus 1e6 uniform draws on (0,4), w ∈ {0…0.99}) gives 0 disagreements near a_q = 2 and none in the bulk; ALL disagreements are at 0 < a_q ≲ 1e-14 (w ≤ 0.99), where the true radius 1 − O(a_q) rounds to ≥ 1. So the 2 are near-null directions (tiny λ̃p̃), counted OUTSIDE by the code though T0 item 2 puts them inside. Effect: conservative (the share can only be understated); in the smoke the share is 1.0000 at both states, so their S-energy is < 5e-5. T0 remark: near-null directions are the uninformative end (eigenvalue just below 1); the decision reads the fast end (a_q → 2). No reading depends on them unless their S-energy reached the 90/95/99 margins. Benign; label needed (W-T7).
- Negative tests fire as intended: refcheck_neg (pin deadbeef) → "REPLAY MISMATCH … pinned deadbeef", exit 1; onestep_nan (forced ρ̂ = NaN) → "INVESTIGATE k=12 batch 0 arm a09: rho^_24 = nan (unclassified, never "inside R")", exit 1; refcheck, replay, onestep, unit, t0check exit 0.
- Smoke vs prediction (R-H7): SMOKE=1 (K=40, states 12/20, 2 batches, F=64), labelled not usable; all arm steps cap-set 2/2 at k=12, 20 — expected at early states, labelled. No stop marker. Rescale check FAILS → "depends on T not resolved", the signed fallback. Nothing stops the plan on theory grounds.
WORDING (non-blocking, for the next code touch or the RUN-line note):
- W-T5: the readout suffix "depends on the gain: guard-dependent" (L673–674) reuses the contract's finding name for a never-read readout; print "b09-η* guard differs (readout, not read)".
- W-T6: add the `noedge` count to the ZTEST/BRANCH cap-set label ("no finite edge in ρ̂₂₄: left R or unclassified, n/NB"), as for cap-set steps.
- W-T7: print, per state, the S-energy and count of directions with 0 < a_q and radius ≥ 1 (float rounding at a_q ≲ 1e-14, counted outside, conservative); or classify by T0 item 2's exact condition 0 < a_q < 2 directly and keep the radius as a readout. If that S-energy ever reaches 0.01, the guard branch is reported "not resolved".
R-H1b: PASS
(coordinator term 2, 2026-11-30, format fix on the signer's request: the line below had extra code_md5=/wrapper_md5= fields the gate rejects; its verdict is restated in gate form further down) superseded-sign: gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=0f3c239537c687e4583c94e75363c623 code_md5=3798cd92db19f40ff355d1a233ea1d10 wrapper_md5=3ff2f3347f51a3a70dbdcfe3477b026f items=R-H1b

FORMAT FIX (theory_admin:tm5, COORD term 2, 2026-11-30; format only, no verdict or substance changed). The two R-H1b trace SIGN lines above (rev 4.6 code, the "rule=ROW verdict=FAIL ... items=R-H1b" line; rev 4.6b code, the "rule=ROW verdict=PASS ... items=R-H1b" line) carried code_md5=/wrapper_md5= fields outside the gate's SIGN syntax. They are restated below in gate form, in the same order; the code md5s stay in prose: rev 4.6 code bench_d6_onestep.py 67440575a9a4bcf105dd70887a87dd00, R-H1b FAIL on C-T1; rev 4.6b code bench_d6_onestep.py 3798cd92db19f40ff355d1a233ea1d10 with run_d6.sh 3ff2f3347f51a3a70dbdcfe3477b026f, R-H1b PASS. The malformed originals still need removing in place for the gate to parse this note (append-only cannot do that).
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H1b
SIGN gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H1b

## tm5 re-sign (format, gate v6) — theory_admin:tm5 (fork), 2026-11-30, brief from COORD term 2 (socket 1946880)
RULES_AT: 6c6bc7d HEAD: 61824c7 FRAME_DIFF: read (6c6bc7d..HEAD: e804811 "theory and knowledge admins propose tasks themselves"; changes no theory-row item of this contract)
Why: gate v6 refuses the note for two signer names (tm4 rounds 1–9, tm5 R-H1b traces) and one stale QUOTE. tm5 is now the role's sole active signer; a re-sign attests the contract audit, so I re-checked D6 rev 4.6 (active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md, md5 0f3c239537c687e4583c94e75363c623, verified) myself rather than copying tm4's verdict.
Re-check summary:
- R-H0p (whole contract): PASS. Readings are one-step decreases on F of order-1 stand-in steps (G̃d [truncation: order 1, GN, diagonal, 4-reading G̃]); the guard is DESIGN §T0 item 2, a design guard on a frozen-recursion [model], not a theory result about training (§8 L191 obeyed); cap = labelled root-test estimate (L9/L21 obeyed: no fraction input, 95% a disclosed share with 90/99 sensitivity → (C)); kernel at θ_k labelled a frozen truncation (L22); crossed SE a moment identity, no law (L23); gain per tensor (L189); MSE leg held (L5).
- tm4's round-9 PASS reasons re-checked: S8 crossed SE = E12 (b)'s two-term form (merged since as ESTIMATORS E12, C1: an exact decomposition, conservative by σ_e²/(IS)) — consistent; my code traces (rev 4.6b PASS, above) found it coded exactly. R-H0a PARTLY_ANSWERED (T0 item 2 gives the guard condition; the gains and decreases are measured).
- R-H7 against misses opened since tm4's round 9: D6 reads OH1's ppool gain in shadow (L21: w_a = 1 − g_a, w_b = 1 − g_b, "a stand-in"). Open: oh1v4_T6_bias (corrected-estimator bias; at k ≈ 150 logged 0.0025–0.0058, k ≤ 100 0.015–0.033) → T6BIAS; the target miss (ppool estimates Thm 5's tr P/tr S, not the loss-optimal 5W+c gain; OHCE k100, msegap_B) → BESTGAIN. D6's decision compares transport vs none AT the stand-in w per arm, with a w/0.9 rescale check; it does not read the gain as loss-optimal, and L50 already labels results "conditional on ... w_a, w_b ... as stand-ins for the 5W gain". No hold (same ruling as S5COMMON round 2 R-H7). WORDING W-R1 (non-blocking, for the RUN-line note): extend L50's label to "conditional on the ppool gain: open T6BIAS and BESTGAIN", and print the logged bias_lw beside the θ_150 rows.
- Per-step-causes-first (6c6bc7d): no miss is diagnosed in this contract; n/a. No proposer trigger fires beyond the open tasks above.
- tm4's W21 (conservatism wording) still open, non-blocking.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned, read per arm at w_a = 1 − g_a and w_b = 1 − g_b and at O4's η* — CE now; MSE after MSEgap.
QUOTE: bs_optimizer/theory/DESIGN.md | For a_q > 0 the block radius is < 1 iff a_q < 2 (transport, every w ∈ [0, 1)) or a_q < 2(1 + w)/(1 − w) (none).
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H0a
ROW: PASS
SIGN gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Scoring of d6_replay_ce_s5, first attempt (tm5 fork, 2026-12-01)
Log: $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states.failed_1826/replay.log and $SCRATCH/hn_logs/node/d6_replay_ce_s5.log (done: exit=6). REPRO OK, PINS OK, refcheck exit 0, REFERENCE MD5 OK k=150/500; then the wrapper had written provenance_replay.txt, refcheck.log, replay.log into the states dir and bench_d6_onestep.py refused it ("states exists and is not empty; never overwritten"), replay exit 1 — nothing computed. R-H2b: (3) a wrapper bug; not a theory miss. code_r46d changes run_d6.sh only (wrapper files to <STATES>_wrap/, all refusal checks before any mkdir); bench_d6_onestep.py md5 3798cd92… unchanged (my traced 4.6b version), so the rerun is clear on theory grounds.
SCORED: d6_replay_ce_s5 | pass REPLAY OK k=10,20 (F1c seed-5 held-out ≤ 1e-6 rel), STATE MATCHES F20 k=150,500, STATE SAVED (contract rev 4.6 L37) | none: refused before computing (wrapper wrote into the states dir; exit 6; $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states.failed_1826/replay.log) | missed | no prediction tested; rerun under the same RUN line
MISS-ROUTED: d6_replay_ce_s5 | no task: wrapper bug, fixed r46d (FL30)

## Scoring: d6_replay_ce_s5 (rerun) and d6_onestep_ce_s5 (theory_admin:tm5, 2026-11-30; contract rev 4.6 md5 0f3c239537c687e4583c94e75363c623)
Logs read in full: $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states_wrap/replay.log (exit=0, ALLDONE 157 s), $SCRATCH/hn_logs/bso_D6/d6_onestep_ce_s5/onestep.log (exit=0, ONESTEP DONE 235 s). Sign convention (bench_d6_onestep.py, "dec = L0 - lossF_seq(...)" ): dec > 0 is a decrease of L_F.
SCORED: d6_replay_ce_s5 | pass REPLAY OK k=10,20 (≤ 1e-6 rel), STATE MATCHES F20 k=150,500, STATE SAVED (contract L37) | REPLAY OK k=10,20 at rel 0.00e+00; STATE MATCHES F20 k=150, 500 max rel 0.00e+00; STATE SAVED k=150 md5 5cdec3c8…, k=500 md5 67f6af5b…; exit 0 | held | reproduction exact on the lane
SCORED: d6_onestep_ce_s5_branch | tm4 round 8: (C) 65%, (B) 27%, (A) 8%; same branch at w = 0.9 (proposer 70%) | BRANCH CE (C) at (w_a, w_b) and at w = 0.9, C/C/C at 90/95/99% — reached by the dec_a-resolved precondition: dec_a is NEGATIVE (k=150 −0.01571 SE 0.0017; k=500 −0.05845 SE 0.0025), i.e. arm (a)'s capped step RAISES L_F | held | the modal branch, but for the precondition, not for a transport finding (see R-H2b)
SCORED: d6_onestep_ce_s5_gains | tm4: θ_500 g_a 0.05–0.2; |g_a − g_b| < 0.05 (70%) | g_a median 0.120 [0.074, 0.242] at θ_500 (0.161 at θ_150); |g_a − g_b| median 0.003/0.002, max 0.051/0.020 | held | median in range; one θ_150 max exceeds 0.05 by 0.001
SCORED: d6_onestep_ce_s5_Tstar | tm4: T* 30–150 | T*_a median 100 at θ_500 (12 at θ_150, outside, prediction stated for θ_500) | held | at the stated state
SCORED: d6_onestep_ce_s5_guard | tm4 round 8: guard ≥ 95% on all 64 batches at both states, 45% | share min 1.0000 (θ_150), 0.9968 (θ_500); holds at 90/95/99% at both | held |
SCORED: d6_onestep_ce_s5_Senergy | proposer: share ηλ̃p̃ > 1 2–15% (θ_150), 5–25% (θ_500) | 0.66% (θ_150), 1.05% (θ_500) | missed | proposer's facts-based range (F9); η* here is cap-set, so the share is read at the mean capped η
SCORED: d6_onestep_ce_s5_dependsT | tm4: "depends on T" 10% | not resolved (rescale check FAILS: k=150 predicted gain_w = gain_09·w̄_b/0.9 = 0.00291·0.834/0.9 = 0.00270 vs measured 0.00065 (factor 4.1); k=500 0.00053·0.892/0.9 = 0.00053 vs −0.00029, opposite sign) | held | "depends on T" not reported; the order-1 rescale cannot hold at capped steps anyway

R-H2b (per-step causes first, FORK_CHECKLIST item 5). (1) Target/estimator — the step's SCALE: η* = −a₁/uᵀGu with a₁ = ⟨mix, u⟩, u = −P̃·mix (bench_d6_onestep.py L489–492: `u = {n_: -PB(n_, mix[n_] / den[n_]) ...}`, `a1 = sum(... PB(n_, mix[n_]) ... * u[n_] ...)`, `eta_s = -a1 / uGu`), as the contract states (L22: "a₁ = ⟨mix, u⟩ the arm's mixed gradient estimate ... along its own direction u ... [stand-in for ḡ·u]"). This is the same self-projection D3 just measured (η*_m/η*_D = 5.7–17.6, D3_theory.md scoring): the numerator is the memory's projection on its own direction, not the gradient's, so η* is inflated and every arm goes to the cap — 64/64 and 60/64 at θ_150, 52–56/64 at θ_500 (L1065-style min(η*, 0.999·ρ̂₂₄), code L503). At the cap the decrease is set by ρ̂₂₄ and the direction û, and the capped steps RAISE L_F at both states (dec_a < 0; all four arms −0.015 to −0.060; SOAP's own step +0.0012/+0.0008). E10 classification: cap-set at a root-test estimate with no error bound → "left R or unclassified" (class (i)), not a theory contradiction. (2) Readout: fine (crossed SE as signed; replay exact). (3) Code: as contracted, no fault. So the D6 question — how much the transported prior adds at O4's scale — is NOT answered: branch C comes from the precondition (arm (a) doesn't decrease), and the transport contrast (Z^A > 0 by 2 SE at both states) is read between two capped steps, i.e. it compares the directions û_a, û_b at the R estimate's edge, confounded with the scale stand-in. The measured gains g_a, g_b and T* (shadow, independent of η*) are unaffected and usable by DERIV.
What separates it: scale each arm with an independent numerator — η = −ḡ_D·u/uᵀGu with ḡ_D read on set D or on fresh sequences (as OH1's scale and D4's c* on set D), or compare both arms at one common fixed scale below the cap (e.g. SOAP's own η along each û) — then the transport contrast is a statement about the prior, not about the cap.
MISS-ROUTED: d6_onestep_ce_s5_Senergy | no task: proposer's facts-based range; the share is read at capped η, so it carries the same scale confound as the branch (re-read under D6 rev 4.7)
WHY-OPEN: d6_onestep_ce_s5_branch | D6 next revision (rev 4.7, am4) | the transport question is unanswered: O4's η* uses the self-projection ⟨mix, u⟩ (code L489–492; contract L22 stand-in), inflating the scale to the cap where the arms raise L_F; re-read the arms at an independent-numerator scale
TEST: d6_onestep_ce_s5_branch | from the saved states (state_k150.pt 5cdec3c8…, state_k500.pt 67f6af5b…) recompute each arm's η with ḡ_D (set D) in the numerator for the 64 batches and report the cap-set count and dec_a; if the arms leave the cap and dec_a > 0, rerun the branch rule there (login CPU first for a 4-batch subset; GPU lane for 64)
R-H7: nothing queued stops. Labels: S5COMMON's D6-a/D6-b rows use the same η* stand-in (same code path) → label "conditional on D6's scale result: D6's arms are cap-set at the R estimate and raise L_F at θ_150/θ_500"; D4's decision whether to carry transport stays open (D6 answered nothing on it); DERIV may use g_a, g_b, T* from this run.

## Theory row — D6 rev 4.7 (tm5 fork, 2026-11-30; contract md5 8d8f9dc443b586038d3bece66f51757c, author am4)
RULES_AT: 6c6bc7d HEAD: bd458d4 FRAME_DIFF: read (CHARTER appendix: every open why gets a test; theory/knowledge admins propose; closed admin moves work to active; restart line 400k; GPU node rule in the owner's wording — quick CPU jobs anywhere, one GPU node at a time, never login05; SWARM_SETUP 400k lines). None changes a theory-row item here; the TEST runs on login05 CPU, allowed.
RULINGS touched: BEST_STEP L9 "The only cap is the edge of $R$" (capped steps labelled "cap-set (estimate; may have left R)", never "inside R": OBEYED, L23); L21 "no partial sum is a result" (order-1 O4 scale, GN, transport order 1 labelled truncations L24: OBEYED); L191 "Anything about more than one step or about the final loss" (one-step decreases only: OBEYED).

R-H0p (whole revision): PASS. The new numerator is O4's own object (DESIGN O4: η* = −ḡ·u/(uᵀGu), exact for Φ₁) with ḡ estimated on a disjoint set D — a labelled stand-in with its SE (L19, E12 (c), r_max = √0.1), no longer the self-projection that confounded rev 4.6. T2's fixed common scale is a disclosed constant read at two values and counted only where both agree (L21) — R-H6(c) satisfied. T3 routes without a GPU run (L22). No option treats R, the cap, a reference optimizer or an estimator as the theory's object.
R-H0: PASS (Decision L5–10 with effort and reason; Needed? L12–16; Lookups L39–42).
R-H0a: PARTLY_ANSWERED — O4 with ḡ is exact for Φ₁; transport's one-step gain at an independent scale is not decided by the theory (agrees with L13).

Reading of the TEST's partial output (held/D6/test_etaD/, test_etaD.py md5 787cc838…, CPU, 4-batch subset at k=150 complete, k=500 batch 0; preliminary, read-only):
- η*_D is 4.8–10.6× below the self-projection scale and BELOW the cap on every batch/arm read (k=150: η*_D 0.0080–0.0123 vs cap 0.034–0.055; k=500 b0: 0.0061–0.0062 vs cap 0.047–0.053); D_capped False everywhere; dec_D > 0 on every arm (k=150 awa 0.0069–0.0071, bwb 0.0072–0.0074, a09/b09 0.0021–0.0025; k=500 b0 0.0012–0.0013), against rev 4.6's capped dec_a −0.0157/−0.0585. The confound diagnosis holds.
- Paired awa − bwb at k=150: −0.00025 (b0), −0.00023 (b3); at k=500 b0: 0.0000. Transport adds no visible one-step decrease at w_a/w_b on these batches.
- Observation (reading, not scored): at k=150 the η*_D-scaled arms decrease 5–6× more than SOAP's own step (0.007 vs 0.0012); at k=500 ≈1.6× (0.0013 vs 0.0008).

STRUCTURAL S-E1 (R-H2a, R-H1): ḡ_D is ONE draw per state, common to both arms and all 64 scored batches; the crossed SE (Var_i/64 + Var_s/2048, L8) resamples batches and F only, so it omits ḡ_D's variance. A common relative scale error up to r_max = √0.1 ≈ 0.32 (the T1 admission rule) moves both arms' decreases and their difference by a shared amount; the branch statistics are near zero (TEST b0 at k=500: gain ≈ 0, Z^B ≈ −1e-5), where that omitted term can decide the sign. Fix (either): (a) split D into halves D₁, D₂ (512 each), read the branch at η*_{D₁} and η*_{D₂} and count a state only where both agree (the same two-value rule as T2); or (b) add the delta-method term (∂gain/∂η)²·Var(η*_D) — Var from D's per-sequence spread (E12 (c)), ∂gain/∂η from a ±r_η finite difference on F — to SE² for Z^A, Z^B and dec_a. Cost of (a): one extra numerator and one extra F evaluation per arm/batch (≈ +8e4 F, ≈ +4 min on the GPU readout).

WORDING / code-side (non-blocking for the contract):
- W1: the TEST uses D seed 63000 (test_etaD.py L11) while L19 says 31003 — state the seed actually used for the readout and print the overlap check against F 31002, batches 61000–61063, G̃ 62000–62003 and the ρ̂ estimate's sequences.
- W2 (TEST-side, must be done before the TEST's outcome line): test_etaD.py computes no SE_η / r_η (only η_self, η_D, cap, dec), yet T1 requires r_η ≤ r_max — the TEST worker adds D's per-sequence SE (E12 (c)) before printing `ETAD TEST DONE outcome=…`; otherwise T1 cannot be declared.
- W3: "> 25% of an arm's steps cap-set → (C)" (L23) is a disclosed convention; it can only withhold a decision, so it needs no derivation — label it as such.
- W4: carry my rev 4.6 re-sign W-R1 label: "conditional on the ppool gain (g_a, g_b from the shadow): open BESTGAIN; T6BIAS CE provisionally the comparator" (L45 lists G̃, w_a, w_b and the numerator only).
- W5: record the observation above (η*_D-scaled arms vs SOAP's own step) as a reading for DERIV and BESTGAIN, labelled preliminary.

Row: R-H00 PASS (decision, factor-2 precision, small effort with reason). R-H1 FAIL via S-E1 (the readout's SE does not cover the shared ḡ_D draw). R-H1b N/A until the numerator's code is staged (TEST script read above; my trace of the readout numerator is owed at code). R-H2 PASS (cap from ρ̂₂₄ labelled an estimate; capped steps classified per E10). R-H2a FAIL via S-E1. R-H3 PASS (truncations L24). R-H6 PASS (s_c disclosed, read at two values; 25% a convention, W3). R-H7 PASS (this task is the routing of the D6 scale WHY-OPEN; open BESTGAIN label W4; MSE leg held for MSEgap L7). R-H8 PASS with my prediction below. R-H11 PASS (1 seed, 2 states, CE: preliminary, L45). R-H14 PASS (new evidence; no loop).

PREDICTION (theory admin; from rev 4.6's logged values and the TEST's partial output, facts-based, not theory):
- TEST: η*_D below the cap on ≥ 3 of 4 batches at both states 95%; r_η ≤ √0.1 at both states 70% → outcome T1 70%, T2 25%, T3 5%.
- Readout at η*_D: dec_a > 0 resolved at both states 90%; cap-set share ≤ 25% for every arm 85%.
- Transport gain (awa − bwb) ≤ 0 at both states 70%; branch (C) 55%, (B) 40%, (A) 5%.
- η*_D-scaled arm decrease > SOAP's own step decrease: at k=150 85%, at k=500 65%.

DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | With O4's scale η* = −ḡ·u/(uᵀGu):
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H1,R-H2a

## Addendum (tm5 fork, same round): the why-TEST's full result, and a correction to the reading above
Source: $SCRATCH/hn_logs/held/D6/test_etaD/TEST_RESULT.md (test_etaD.py 787cc838…, imports installed d6_onestep 3798cd92…; states 5cdec3c8…, 67f6af5b…; result_nb4.json c07a2a00…; CPU login05, 4 batches 61000–61003, D seed 63000 1024 sequences; preliminary, not gated). Self-numerator η capped 32/32 and the capped steps raise L_F (k=150 −0.011…−0.024; k=500 −0.045…−0.051); η_D 4.4–13.6× smaller, capped 0/32 (k=150 0.0089–0.0131 vs cap ≈ 0.043–0.049; k=500 ≈ 0.005 vs ≈ 0.049–0.052); at η_D every arm lowers L_F (k=150 a09 +0.00249, awa +0.00805, b09 +0.00286, bwb +0.00831; k=500 +0.00093…+0.00101).

CORRECTION (mine): arm (b) is the TRANSPORTED prior and gain_i = dec_b − dec_a (rev 4.6 L6; d6_onestep.py L217). My reading above ("paired awa − bwb −0.00025 … transport adds no visible decrease") had the sign of the arms backwards. Correct: bwb − awa = +0.00025 at k=150 (≈ 3% of dec_a), b09 − a09 +0.00037 (≈ 15%); at k=500 +0.000006 (≈ 0.6%) and +0.000012 (≈ 1.3%); positive on 4/4 batches in each pair. That is not a resolved result: P(4/4 same sign | no effect) = 1/8 per pair, and no SE is computed on 4 batches; the 64-batch crossed SE decides. My prediction "transport gain ≤ 0 at both states 70%" and the branch probabilities above are withdrawn and replaced below. S-E1 stands: the branch statistics are near zero at the TEST means (k=150 at (w_a, w_b): Z^A = 0.00025 − 0.05·0.00805 ≈ −0.00015, Z^B ≈ +0.00017; k=500: Z^A ≈ −4.4e-5, Z^B ≈ −4e-6), exactly where an omitted shared ḡ_D term can decide the sign.

SCORED: d6_test_etaD | WHY-OPEN d6_onestep_ce_s5_branch TEST (D6_theory.md L611): with ḡ_D in the numerator the arms leave the cap and dec_a > 0 | η_D capped 0/32 (vs self 32/32), dec_a > 0 on every arm and batch at both states (k=150 awa +0.00805, a09 +0.00249; k=500 ≈ +0.0010); 4-batch CPU subset, preliminary (TEST_RESULT.md) | held | the scale confound is the cause; r_η not computed by the TEST (W2 stands)
MISS-ROUTED: d6_onestep_ce_s5_branch | no task: cause confirmed by d6_test_etaD (self-projection numerator → cap); rev 4.7 adopts the ḡ_D numerator (T1 path)

Prediction (replaces the one above; facts-based, from TEST_RESULT.md, 4 batches):
- TEST outcome T1 (ḡ_D numerator) 80% once r_η is computed (η_D below the cap 32/32; r_η unknown), T2 18%, T3 2%.
- Readout at η*_D: dec_a > 0 resolved at both states 92%; cap-set share ≤ 25% per arm 95%.
- Transport gain (b − a) > 0 resolved at k=150 at (w_a, w_b) 55%, at k=500 20%.
- Branch at (w_a, w_b): (C) 75% (at the TEST means Z^A < 0 and Z^B > 0 at k=150), (A) 10%, (B) 15%; same branch at w = 0.9 70%.
- η*_D-scaled arm decrease > SOAP's own step decrease: k=150 90% (TEST 0.008 vs 0.0012), k=500 60% (0.0010 vs 0.0008).

DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | With O4's scale η* = −ḡ·u/(uᵀGu):
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H0a
ROW: FAIL
SIGN gate=D6 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H1,R-H2a

## Theory row, rev 4.8 delta (theory_admin:tm5, fork; 2026-11-30)
RULES_AT: 6c6bc7d HEAD: 91ea32c FRAME_DIFF: read (CHARTER appendix: every open why gets a test; theory/knowledge admins propose; closed moves work back; restart line 400k; GPU-node rule in the owner's wording; SWARM_SETUP mirrors these. None changes this row's items.)
Contract: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md, md5 c82b7b9872ea5f962ab28a6b129ee5f4 (verified), author am4.
RULINGS touched: BEST_STEP L9 ("There is no ball, damping, radius, fraction or trust level") — obeyed: rev 4.7's radius fraction s_c is removed (L22); L21 ("No damping value, radius or fraction as an input") — obeyed; §8 L191 ("Anything about more than one step or about the final loss") — obeyed (one-step readout).
R-H0p (whole revision): PASS. Every reading is a one-step facts-based measurement of a labelled stand-in (L26, L52); the numerator is O4's ḡ·u with ḡ_D a 1024-sequence estimate (L20, L26); capped steps stay "cap-set (estimate; may have left R)" (L25, E10 class (i)); T2's common scale is SOAP's own step length, a readout scale held equal across arms, not a fraction of R (L22). No reference optimizer is a bar.
S-E1 (rev 4.7: ḡ_D one shared draw, its variance omitted from the crossed SE): RESOLVED. L9: "A state counts toward (A) or (B) only where all four readings agree; otherwise the state reads (C)." D₁ and D₂ are independent draws, so a sign set by one draw of ḡ_D must also appear with the other; the rule can only withhold a decision, so the omitted variance can no longer settle a branch alone (each half's η is ~√2 noisier, which costs power, not size). The "no cap-set batches" readings select on a quantity that depends on each batch's own noise, so their mean is a conditioned (possibly biased) subset; because the all-batch readings must agree too, the subset can only withhold, never add a settle. Acceptable.
Power: at the TEST means (round of rev 4.7: Z^A ≈ −0.00015, Z^B ≈ +0.00017 at k=150, ≈ 0 at k=500) the rule will most likely read (C); the contract routes (C) at both states to `MISS-ROUTED … | no task … | revive: …` (L29) with D4's transport term left undecided, not closed — acceptable for the decision (L6, L10).
T2 (L22): one common value, both arms; the branch is read at that one value, so a T2 outcome is conditional on it — WORDING W6 below. T1's 3-of-4 admission (L21) is a disclosed convention that only selects the numerator — PASS (R-H6 interim rule).
r_η (L20): r_η = SE_η/|η*_D|, r_max = √0.1 "as D3" — the E12 (c) form; D3's √0.1 was derived for ±10% η precision; D6's decision precision is "a factor 2 in the gain" (L10), so √0.1 is conservative here — WORDING W7.
Earlier items: W1, W3, W4, W5 applied (L24, L21, L52); W2 applied (L20).
Row: R-H00 PASS (decision L6, precision and effort with reason L10, stop L11); R-H1 PASS (objects named and labelled stand-ins); R-H1b owed on the readout code at code audit (L41); R-H2 PASS; R-H2a PASS (S-E1 resolved); R-H3 PASS (truncations L26); R-H6 PASS (conventions disclosed, decision doesn't hinge on them alone); R-H7 PASS (MSE on hold for MSEgap L7; ppool/BESTGAIN and T6BIAS labels L52); R-H8 PASS (predictions L32, cost L35–36); R-H11 PASS (L51); R-H14 PASS (L49).
WORDING (non-blocking): W6 — state that a T2 branch outcome is conditional on SOAP's own step length as the single common scale (not read at a second value), and classify any T2 step at or beyond ρ̂₂₄ as cap-set per E10. W7 — say r_max = √0.1 is carried from D3 and is conservative for D6's factor-2 precision.
Prediction (theory admin, facts-based; consistent with rev 4.7 and the TEST): TEST → T1 80%; dec_a > 0 resolved at both states 92%; under the four-way rule the CE branch reads (C) 80%, (B) 10%, (A) 10%; transport gain resolved > 0 at both halves and both subsets: k=150 40%, k=500 15%.
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | With O4's scale η* = −ḡ·u/(uᵀGu):
R-H0a: PARTLY_ANSWERED
SIGN gate=D6 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=c82b7b9872ea5f962ab28a6b129ee5f4 items=R-H0a
ROW: PASS
SIGN gate=D6 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=c82b7b9872ea5f962ab28a6b129ee5f4 items=R-H0p,R-H00,R-H1,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## tm5 ruling on code_r49 must 1 / must 2 (contract rev 4.8, c82b7b9872ea5f962ab28a6b129ee5f4; full text $SCRATCH/hn_logs/held/masters/theory5/d6_r49_ruling.md)
- must 1 (T3 at every scale): r49 implements contract L23's text ("dec_a < 0 at every scale tried below the cap"); r48 misread it. CODE-SIDE. RUN-note line: T3 = dec_a < 0 at every tried scale (T2 scale and eta*_D > 0); a decrease of exactly 0 is not < 0.
- must 2 (eta*_D <= 0): the contract (L21, L25) names O4's eta* with the independent numerator, capped at the edge — O4's eta* may be negative and the edge is two-sided along the line (DESIGN O4; ESTIMATORS E10), i.e. the design's own rule c = sign(eta)·min(|eta|, 0.999 rho^) (oh1.py L1069, L1075–1078) and S5COMMON r15's handling. r48's zero step was an issue (unstated, pulls Z to 0, fails the guard); r49's exclusion is selection (biases dec_a's level up). Neither changes a branch here: under T1 admission (r_eta <= sqrt(0.1)) a 512-sequence half has P(eta*_{D_h} <= 0) ≲ 1.4% per cell; under T2 the case cannot arise. So CODE-SIDE, no round; theory ROW PASS on c82b7b98 stands (no SIGN change). Recommendation for consistency: signed O4 step with the two-sided cap (nothing excluded; ETAD_NONPOS count kept, relabelled). If the exclusion is kept, the RUN note states it as a stand-in with its upward bias on dec_a's level and the 0.5 INVESTIGATE as a disclosed convention (decides INVESTIGATE vs read only).

## Gate rev7 format (tm5, 2026-11-30): top-level SCORED line and a counted ESTIMATORS QUOTE
Top-level label for d6_onestep_ce_s5 (sub-lines _branch, _gains, _Tstar, _guard, _Senergy, _dependsT above). The contract's primary prediction is the branch (tm4 round 8: (C) 65%); it was reached, but through the dec_a precondition at the capped self-projection scale, so the transport question it was meant to inform is unanswered (re-read under D6 rev 4.7/4.8). Scored held on the prediction as stated, with that reading attached.
SCORED: d6_onestep_ce_s5 | primary: branch (C) 65% (tm4 round 8), same at w = 0.9 | BRANCH (C) at (w_a, w_b) and at w = 0.9, C/C/C at 90/95/99%; gains, T*, guard held; S-energy missed; "depends on T" not resolved (sub-lines) | held | the predicted branch occurred, but via the dec_a precondition at the capped self-projection η* (bench_d6_onestep.py L489–492); transport not answered — confound routed (MISS-ROUTED d6_onestep_ce_s5_branch → rev 4.7 ḡ_D numerator)
The ESTIMATORS QUOTE lines at L645, L667, L687 ("With O4's scale η* = −ḡ·u/(uᵀGu):") are found under norm() but are 33 characters, below the gate's 40-character minimum; this line replaces them as the counted ESTIMATORS quote (E11 item 4, verbatim, grep -F verified at HEAD):
QUOTE: bs_optimizer/theory/ESTIMATORS.md | An inexact reference solve makes the computed ratio too small, i.e. it errs toward accepting the direction.

## Scoring: d6_test_etaD_cpu (theory fork, job 20261214-112429; contract rev 4.8 md5 c82b7b9872ea5f962ab28a6b129ee5f4)
Log read: $SCRATCH/hn_logs/node/d6_test_etaD_cpu.log (exit=0; HEAD 7e1439bf start = end; PINS OK; D6 TEST OK). Batches 61000–61003 and D seed 63000 are those of the held TEST (L652), and the four-batch mean decreases agree with it, so only r_η is new. Readout predictions (dec_a resolved, cap-set share, transport gain, branch, SOAP's own step) belong to d6_onestep48_ce_s5 and are not scored here.
SCORED: d6_test_etaD_cpu | proposer (contract L32): TEST → T1 80% once r_η is computed | ETAD TEST DONE outcome=T1 (log L51) | held | numerator ḡ_D selected
SCORED: d6_test_etaD_cpu | theory (L660, L685): T1 80%, T2 18%, T3 2% | T1; r_η 0.045–0.102 at k=150, 0.111–0.163 at k=500 (r_max 0.316); η_D below the cap 32/32; 4/4 batches admitted per arm and state (log L11–L51) | held | 1 seed, 2 states, CPU stream: preliminary

## Scoring: d6_onestep48_ce_s5 (theory dispatcher fork, job 20261214-130015_D6_score_judgement_c6c3; contract rev 4.8 md5 c82b7b9872ea5f962ab28a6b129ee5f4)
Log read: $SCRATCH/hn_logs/node/d6_onestep48_ce_s5.log (exit=0; REPRO OK; PINS OK; D6 OK; PROVENANCE UNCHANGED). Predictions: contract rev 4.8 L32 (proposer) and the rev 4.8 theory row above; the cap-set share and SOAP-step items are the rev 4.7 addendum's, not restated by rev 4.8. Transport gain SE: crossed SE of dec_b − dec_a computed here from out/perseq_k150.pt, perseq_k500.pt (same formula as d6_onestep.py crossed()). Labels: 1 seed, 2 states, CE, preliminary; conditional on the 4-reading G~, w_a, w_b, the ḡ_D numerator, the ppool gain (open BESTGAIN).
SCORED: d6_onestep48_ce_s5 | theory: CE branch (C) 80% (B 10%, A 10%); proposer: (C) 70% | BRANCH CE (C) at (w_a, w_b) and at w = 0.9, all four readings, guard 90/95/99% (log L39–41) | held | gain/dec_a 3.1% at k=150 lies between the 1% and 5% thresholds; 0.7% at k=500, where Z^B < 0 is not resolved
SCORED: d6_onestep48_ce_s5_deca | dec_a > 0 resolved at both states: theory 92%, proposer 90% | awa 0.008146 SE 0.00039 (k=150), 0.000963 SE 0.00016 (k=500), D1; D2 the same sign, resolved (log L16–35) | held |
SCORED: d6_onestep48_ce_s5_capset | theory (rev 4.7 addendum): cap-set share ≤ 25% per arm 95% | 0 of 64 batches in every arm, numerator half and state (log L26, L38) | held |
SCORED: d6_onestep48_ce_s5_w09 | theory (rev 4.7 addendum): same branch at w = 0.9, 70% | C and C (log L41) | held |
SCORED: d6_onestep48_ce_s5_vsSOAP | theory (rev 4.7 addendum): η*_D arm decrease > SOAP's own step's, k=150 90%, k=500 60% | arms 0.00218–0.00840 vs 0.001201 (k=150); 0.000878–0.000970 vs 0.000806 (k=500) (log L26, L38) | held | paired on perseq: k=500 a09 D1 is 1.8 SE above SOAP's step (not resolved), awa 2.9 and 4.7 SE
SCORED: d6_onestep48_ce_s5_gain150 | theory: transport gain resolved > 0 at k=150, both halves and subsets, 40% | +0.000256 SE 1.0e-5 and +0.000253 SE 0.96e-5 (3.1% of dec_a); 0 cap-set, so the subsets coincide | missed | the mean equals the 4-batch TEST's +0.00025; the SE was forecast without any paired estimate
SCORED: d6_onestep48_ce_s5_gain500 | theory: the same at k=500, 15% | +6.8e-6 SE 1.3e-6 and +7.6e-6 SE 1.3e-6 (0.7–0.8% of dec_a) | missed | resolved although small; same SE forecast
MISS-ROUTED: d6_onestep48_ce_s5_gain150 | no task: readout-noise forecast error, read from this run (paired SE ≈ 1e-5 against dec_a's 3.9e-4, the two arms sharing batch, F and numerator); the gain's size was as the TEST gave it
MISS-ROUTED: d6_onestep48_ce_s5_gain500 | no task: the same cause (paired SE 1.3e-6 against dec_a's 1.6e-4)
Reading: the run's printed MISS-ROUTED line says transport's one-step gain is "not resolved"; its sign is resolved positive at both states. What (C) says is that its size meets neither threshold at both states. D4's transport term stays undecided (contract L29). THEORY §5.14 DF6 row (b − a positive, 0.6–15%) agrees with this 64-batch read.
