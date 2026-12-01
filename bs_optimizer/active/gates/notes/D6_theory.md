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
