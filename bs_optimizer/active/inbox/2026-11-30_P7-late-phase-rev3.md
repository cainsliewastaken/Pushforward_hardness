# Proposal P7 (rev 3, P4 merged): the late-phase step. The kernel's measured drift, the lag it allows, and the one-step decrease of memory and lagged-kernel directions at late states (active admin as proposer, 2026-11-30)
**Why question:** late in training SOAP's step captures only 0.038 of the full-information order-1 ray's decrease (F20, θ_500). Why: is the missing part information that a longer memory (window T_avg, horizon K) would recover, or the operator? And does a slowly drifting kernel let a design reuse its operator (lag L) to pay for it?
Status: rev 3 answers round 2 (t6, c4, k5, a4 on md5 287b48e6…; all four blocked). It also folds in P4 (owner, 2026-11-30, commit 265735c: "if this really is a duplicate of p7, then merge them"), with P4 rev 6's round-5 findings (md5 53774575…). P7 is the one owner of the K decision. Rev 2 and P4 are in history.

**Owner, verbatim:**
- "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest." This is an expectation; item 1 reads it.
- Lagged kernel, CHARTER line 393: "Allow, labelled": "a design may reuse an operator estimate from L steps ago (G at k−L) as a labelled stand-in, with its error measured against the current kernel at each lag; **that error sets L**. It is never called the theory's kernel."

## RULINGS (BEST_STEP.md, read in full)
- **L9 / L19** (the only cap is the edge of R): every direction is scaled inside the root-test estimate at 0.999·ρ̂, a labelled numerical guard (charter line 391). Decreases at the guard are read, labelled "cap-set (at 0.999·ρ̂₃₂)" (line 395). No error bound against R exists at these points (ACCOUNTS (7)). **Obeyed.**
- **L9, L21, L22** (no frozen kernel; the kernel is the one at the end of the step): (o) at L > 0 is **[stand-in: kernel lag L]**. Its error against the current operator sets L (line 393). G_k is labelled the start-of-step operator. **Obeyed by the owner's ruling.**
- **L32** (the kernel K = ΨΨᵀ/n): item 1 reads the kernel's drift through ΨᵀΨ/n (the same nonzero spectrum). G's drift (G = ΨᵀH_ℓΨ/n on CE [truncation: loss order 2, DESIGN §3]) is reported beside it, labelled the CE GN stand-in (c4 P2, k5 2).
- **L13:** the memories are named stand-ins. **L23:** scored on held-out F. **§8 L189:** the pooled gain on CE has no theory counterpart (F5's label). **§8 L191:** one-step decreases only; F17. **All obeyed.**
- **Owner decisions:** cap = edge; no training run; any non-finite value is checked as a bug, and the label is "(i) left R or unclassified" (E10; root test only); no rankings. OH1's hold condition is recorded met (STATUS 0c46487); no OH1 code runs.

## Decision (R-H00): T_avg, K and L for the late-phase design, each by its own rule
- **L (set by its error, line 393).**
  - At each state and lag L ∈ {0, 5, 10, 30, 100}, the lagged operator's error against G_k is e(L) = O3's order-1 excess ½(u_L − u_0)ᵀG_k(u_L − u_0) divided by the L = 0 order-1 decrease [theory: O3; Φ₁, R dropped], with E9's range residual |P_null(G_{k−L})ḡ|/|ḡ| beside it.
  - **L is the largest lag with e(L) < 0.2** (the decision's ±20% precision, disclosed).
  - The measured decrease and the per-flop figure are reported beside it. The per-flop figure is the decrease averaged over lags 0..L−1 (interpolated from the measured lags), with operator cost amortised over L (t6 7b).
  - Item 1's δ_G(k, Δ = L), the relative change of G's action on fixed probes, is reported beside e(L). It is a different measure, not the same error (t6 T1).
- **T_avg (the gain's averaging horizon, MEMORY_GAIN §7; a4 2).** T_avg = T* = (2(1 − g)²v_pool/ġ²)^{1/3} from (e) below. There is no trade-off and no constant.
  - Precision: T* to a factor of about 1.4. Under §7's first-order MSE form a/T + bT², the gain's MSE stays within about 15% of its minimum over [T*/1.4, 1.4·T*] [first order].
  - The ε-bounds (ε = 0.05, P3's precision on w) are reported, not used.
- **K (item 3):** the largest measured dec_F(I_K)/cost(K) over K ∈ {1, 2, 4, 8, 16, 32}. Cap-set corners may carry it, labelled; a choice that rests on one is "conditional on the cap estimate".
- **Readings and labels:**
  - each is a one-step decrease per step-flop; the theory decides nothing about training per flop (L191; F17);
  - two-cap agreement is a self-consistency spread, not a bound;
  - 1 seed (5), CE only: preliminary and interim (charter §5.4).
- **Precision:** each decrease to about ±20%, from F's per-sequence bootstrap (KG1: differences below about 1e-4 nats are not read).
- **Effort: medium.** One new script in the stage-3 path, `bench/a1late.py`, from `a1s3_split.py` and `a1late_state.py`, plus the I_K code (P4's). Code audit and the theory admin's R-H1b trace first.
- **Stop condition:** item 1's table; L, T_avg and K with errors, or "not resolved"; item 2's ratios. Nothing tightened.

## Item 1: the drift, along SOAP's CE trajectory (rate 0.025, seed 5, F1c's, replayed bit-exact as F20)
- **States:** k ∈ {50, 150, 300, 500} and k + Δ, Δ ∈ {1, 5, 10, 30, 100}.
- **(a) Action drift on fixed probes,** two sets reported separately (16 random unit directions; the top 8 Lanczos eigenvectors, 30 iterations at every base and neighbour state, residuals logged):
  - for the kernel, δ_K = ‖(ΨᵀΨ)_{k+Δ}V − (ΨᵀΨ)_kV‖/‖(ΨᵀΨ)_kV‖ (one JVP + VJP per probe, no H_ℓ);
  - for G, δ_G the same with G.
- **(b) Subspace drift:** principal angles of the top-8 eigenspaces, with the eigengap λ₈ − λ₉.
- **(c) SOAP's operator:** SOAP's second moment v in its basis, and the sampled-output diag-G stand-in in that basis (F9). SOAP's basis rotation is exactly 0 between its 10-step refreshes (code-determined).
- **(d) m along displacements:** m = 1/ρ̂ (orders 24, 32) along θ_{k+Δ} − θ_k. Labelled "outputs-only root test; on CE not the transport radius: the loss softmax's zeros are one more source (DESIGN M2 scope correction, t6; t7's check relayed by the main agent); a spread, no bound".
- **(e) ġ and v_pool along SOAP:**
  - ν_t = ĝ_t − m_{t−1}, the innovation against the memory's prior [truncation: no transport];
  - ς̂_t² = the per-sequence sample variance over the replay batch's 32 sequences × 1/32 (31 dof);
  - g_t = clip(1 − Σ̄ς̂²/Σ̄ν²) over a boxcar of steps t − T_avg … t − 1, the current reading excluded (MEMORY_GAIN §7). The existing per-step pool code (`oh1.py`:183, `bso.py`:252) includes the current reading and is not used;
  - v̂_pool and ġ come from the trailing 2T steps [truncation: plug-in], with block-bootstrap errors.
  - [truncation: MEMORY_GAIN's (1 + b) correction is omitted from g_t; its size is ≤ 0.007 (t6 T3)].
- **Errors:**
  - a TF32 floor (float64 repeats at Δ = 1);
  - the eigengap;
  - the probe bootstrap;
  - one D redraw at k = 500;
  - the plug-in bootstrap;
  - the 24→32 spread.

## Item 2: one-step decreases at late states (CE θ_400, θ_500, θ_550; θ_150 for contrast)
Each direction is scaled to its line optimum on set A (25 points) inside the root-test estimate at both caps, and scored on F. ḡ and every choice among memories are made **on A**, never on F (c4 R-H1).
- **The directions (11 per state; k5 5):**
  - (r0) SOAP's step at s = 1;
  - (r1) SOAP's direction at s_A (F20's corner a);
  - (m-T) the memory m_t = m_{t−1} + g_t ν_t at T_avg, through SOAP's P [truncations: no transport (DESIGN M2 dropped); m = 1; one gain per tensor; first order in T^{-1/2} and the drift; plug-ins (MEMORY_GAIN §7 item 5)];
  - (m-K) I_K at item 3's K, through SOAP's P;
  - (o) u_L = −G_{k−L}⁺ḡ at L ∈ {0, 5, 10, 30, 100}, **[stand-in: kernel lag L]**. ḡ is the memory gradient ((m-T) or (m-K)) with the larger decrease on A. CGLS, 250 iterations, ḡ projected onto range(G_{k−L}) first (E9), residual logged;
  - (ref) the full-information order-1 ray −G_k⁺g_D at its line optimum (F20's corner d object): a stand-in for the full-data best step's order-1 decrease (Theorem 10.4's case), not the batch best step and not d*.
- **Readout:** ratios are reported as "ratio to (ref)". Ratios above 1 occur (F20 corner b/d 1.036 at θ_150; F18 pcg2 1.60× d), and no theorem bounds them by 1.
- **Labels:**
  - edge-bound directions are cap-set and read under E8;
  - a direction capped at 0.999·ρ̂₂₄ lies outside {ρ̂₃₂ > 1} wherever ρ̂₂₄ > ρ̂₃₂ (as at every F20 point), and is labelled so (P4 a4 1).

## Item 3 (from P4): the memory horizon K at θ_150 and θ_500
- **I_K** is the equal-weight mean of K batch gradients at θ_k. K = 1 is the batch SOAP's step from θ_k uses (unseen). K ≥ 2 adds batches k, k − 1, …, which θ_k was trained on.
  - [Stand-in: not the conditional mean of DESIGN M1–M2. Equal weights are a design choice. E5: re-evaluated seen batches are not unbiased; size and direction open.]
  - I_K is the target that order-k transport of the same readings approximates only inside DESIGN M2's radius (P4 a4 1).
- **cost(K)** = c₀ + (K − 1)·3F per step (c₀ = SOAP's 4.14F, AF4's matrix-product count; the K = 1 batch is SOAP's own gradient, `a1s3_split.py`:119–122). Memory: K − 1 stored batches of 32 × 32 tokens.
- **Corners:** P0 applied to each gradient, at its line optimum on A at both caps, scored on F.
  - **One term:** "cap-set" = the line optimum at the 0.999·ρ̂ guard (code flag `hi`). The code's other flag "edge-bound" (`hi` or m ≥ 0.97) is reported, defined so (P4 t6 2, a4 2).
- **Errors** (P4 c4, a4 2):
  - dec_F(I_K)'s per-sequence bootstrap on F for every K;
  - Δ(1)'s draw error from 16–32 fresh 32-sequence batches from the 4096 set;
  - the window spread (disjoint K-windows by age) as an upper envelope. It is not attributed to E5, whose size is open.
  - The KG2 draw-path difference (replay TF32 on; D, A, F, the 4096 set and fresh batches TF32 off, `a1s3_split.py`:106–107; TF32 off at lines 234 and 246–248 (t6 T2)) is a named component of the seen-against-fresh difference and of Δ(1)'s error. Generator seeds and the TF32 flag of each set are logged.
- **Side readings (descriptive):**
  - O4 readout on disjoint halves of F [truncation: start kernel; R dropped where η* ≥ ρ̂₃₂];
  - the E6 fit dec(K) = C/(1 + r/K), with residual, read in R-H2b order (E5 first);
  - seen I_32 against fresh corner b (E5's bias plus scatter);
  - the 4096 corner;
  - transport: root tests along θ_k − θ_{k−K}, labelled "outputs-only; not the CE transport radius (DESIGN M2)".
- **Why M3–M4 do not settle K** (P4 a4 3): they give the gain of a transported memory of unseen readings. E5 leaves the bias of seen readings open, so K is measured.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given: MEMORY_GAIN's T* and bounds; O3's excess; E9; E1, E5, E6, E8, E10; DESIGN M2 (corrected scope), M3–M4. Not given: the drift, ġ along SOAP, the late decreases, Δ(K). These are measured.
- **R-H0b: PARTLY_MEASURED.**
  - F20 at θ_500 (ratios to corner d: SOAP's step 0.0377, at s_A 0.0425; at θ_150 0.0049 / 0.0283), reproduced as a check.
  - F5: pooled χ̂ along SOAP (`bso_diag/ce-soap-0.02.log`, rate 0.02, CE 0.046–0.224).
  - AF2: along Adam (`bso_diag/ce-adam-0.003.log`, rate 0.003 untuned, CE 0.038–0.241).
  - F5 and AF2 are both E4 stand-ins with a current-reading estimator, preliminary. Expected: (e)'s predictable gain sits below F5's (current reading excluded; rate 0.025 vs 0.02).
  - F2/AF1: edge_lin is linearised (no order): CE 1.41 → 0.05 at step 505; one seed, preliminary.
  - F3, F16, F17, F18, F8 (context, not E6's r), F10 / `s500.log`:15 (m 0.4087 → 0.1136).
- **R-H0c: NOT_DONE_BEFORE.**
  - A5 (F16, F17) tested scale only; F17's line optima were uncapped (evidence about that oracle).
  - OH6 (F3) is not touched. OH1 v2's line step k = 2 was a design-step line, not these directions.
  - OH2 and OH3 (transport on SOAP's EMA) are a different object.
  - `srcR.py` is not used (A1_reference_and_ladder.md L183).

## R-H0p self-check
- Options: T_avg, K, L, each by a stated rule. L is set by its error (line 393). The cap is not an option.
- (ref) is a stand-in, read as a ratio. The kernel is read through ΨᵀΨ, and G is labelled a stand-in.
- No "best" names a stand-in. The two caps give a spread. Cap-set labels throughout.
- No multi-step claim. Transport on CE is outputs-only.

## Predictions (before the run; fact-based unless marked)
- **Theory admin t6** (P7 and P4 notes):
  - [theory] any non-finite value at a real finite scale is a bug;
  - [theory] no theorem bounds the ratio to (ref) by 1;
  - [theory, O3] e(L) ≥ 0, and 0 at L = 0;
  - [theory, E9] the residual is ≥ |P_null ḡ|/|ḡ|;
  - [theory, first order] δ_G(k, 1) is of degree 1 in the step;
  - δ_G at Δ = 1 falls 4–12× from k = 50 to 500 (65%);
  - m along the 10-step displacement at 500 is 0.35–0.8 (55%);
  - the T upper bound from F5's drift is 50–300 (50%);
  - (r0) and (r1) reproduce F20 (90%);
  - (o) at L = 0 does no better than the memory at θ_500 (55%);
  - (o) and (ref) are edge-bound late (70%);
  - reuse at L = 30 loses 0–30% at θ_500 (50%);
  - P(K ≤ 2) is 70%;
  - the chosen K rests on an interior corner at both states (70%);
  - the relative sd of dec_F(I_1) over fresh batches is 0.10–0.40 (50%);
  - dec(1)/a at θ_500 is 1.5–5;
  - K-step displacements stay inside the estimate for K ≤ 2–4 at θ_150 and K ≤ 8–16 at θ_500 (65%).
- **Proposer:**
  - T* late is 30–200 steps (50%);
  - L at θ_500 ≥ 30 and at θ_150 ≤ 10 (50%);
  - δ_K falls faster than δ_G from 50 to 500 (55%);
  - (m-T) reaches 1.5–4× (r1) at θ_500 (50%).

## Cost (series_flops, matrix products only; FLOP_RULING 2026-11-30)
- **Units:** a root test at order 32 on 1024 rows is about 5.5e11 flops; a G or ΨᵀΨ product on 1024 sequences about 1.45e10.
- **Item 1:** 20 displacement root tests ≈ 1.1e13; Lanczos ≈ 8.7e12; probes for K and G ≈ 1.4e13; float64 repeats and (e) ≈ 3e12. ≈ 3.7e13.
- **Item 2, per state:** 11 directions × (25 line forwards ≈ 1.2e11 + three root tests ≈ 1.65e12) ≈ 2e13; the (o) solves 5 × 250 products ≈ 1.8e13; the (ref) solve ≈ 3.6e12. ≈ 4.1e13 per state, 1.6e14 for 4 states.
- **Item 3:** both states, with the fresh-draw directions and both caps ≈ 2e14 (P4's count restated by series_flops).
- **Total ≈ 4e14 flops.** a1s1b_red's counter, an upper bound, would give about 2e15; it is not used.
- **Wall:**
  - item 3 ≈ 16–24 min and item 1 ≈ 15 min, in parallel on 2 lanes;
  - then item 2 (it needs item 3's K) ≈ 30 min;
  - ≈ 55 min. Timeout 90 min.
- **Compute:**
  - two lanes of an owner-approved node (account, QOS and time asked at the request);
  - runq.sh with GATE=<id>;
  - check_repro, then the smoke: N = 64; one state pair; Δ = 1; 5 probes; one (o) at L = 10; K ≤ 4. It prints (e)'s gain against F5's range, and corners a and b against F20's values (0.001883 / 0.06896 at θ_150; 0.000984 / 0.01709 at θ_500; full N to 1e-6 relative, or stop).
- **Provenance:** `$SCRATCH/hn_logs/bso_P7_late/`. md5s at start and end of:
  - `runq.sh`, `a1late.py`, `a1s3_split.py` (dd0ce4ed… before the change; the modified file's md5 is recorded at start and end and pinned in the contract at the code audit), `a1late_state.py` (c823921c…), `a1s1b_red.py`, `rootR.py` (2b5086e0…), `series.py`, `stepgap.py`, `diag.py`, `bso.py`, `yardstick_seq.py`, `soap.py`;
  - the contract and the check_repro log;
  - F20's `combined.json` (f70a8d3e…), `s500/results.json` (10aea5cc…) and `theta_500.pt` (abecb63c…);
  - the state and batch pins (from P4): the batch indices and an md5 of their token tensors; θ_150 9fd7c960…, d_SOAP 6c6fbf1a…; θ_500 abecb63c…, d_SOAP 76869d38…;
  - the TF32 settings.
  - The `"root_test_error": "2-9%"` string that `a1s1b_red.py`:50 writes is replaced by ACCOUNTS (7)'s label.

## Lookups
- **Theory:**
  - BEST_STEP §7, §8, L32, Theorem 10.4;
  - DESIGN M1–M4, M2 (corrected scope), O1, O3, O4, §3;
  - ESTIMATORS E1, E5, E6, E8, E9, E10;
  - MEMORY_GAIN §4, §7;
  - ACCOUNTS (7).
  - New mathematics: none.
- **Facts:** F2, AF1, AF2, AF4, F3, F5, F8, F9, F10, F16, F17, F18, F20; `s500.log`:15.
- **Facts produced:**
  - "the kernel's (ΨᵀΨ) and the CE GN stand-in's drift along SOAP's CE trajectory, with ġ and v_pool by the predictable estimator";
  - "L by lagged-operator error, T_avg = T*, K by decrease per flop, and late one-step ratios to (ref)";
  - both 1 seed, CE, preliminary, with ACCOUNTS (7) wording and cap-set labels.
  - To `knowledge/inbox/` and `active/inbox/`.
- **Tried before:** A5; OH6; OH1 v2's line step; P4 (merged here); F8 (context). Stuck loop: no.

## CHANGES
- **Rev 3 (2026-11-30):**
  1. **L is set by its error** (line 393; c4 P1, a4 1). The per-flop figure averages over lags 0..L−1 (t6 7b).
  2. **The kernel is read through ΨᵀΨ/n,** and G is labelled the CE GN stand-in (c4 P2, k5 2).
  3. **No "best";** ḡ is chosen on A (c4 R-H1, k5 4).
  4. **T_avg** is named, with its rule (T*), its precision (factor 1.4 from §7's MSE form), ν's prior and the g_t window (a4 2).
  5. **P4 merged** as item 3, with P4's round-5 fixes:
     - one "cap-set" term with the code flags;
     - errors for every K;
     - the window spread as an envelope;
     - the ρ̂₂₄-outside-ρ̂₃₂ label;
     - the M2 condition on I_K;
     - why M3–M4 do not settle K;
     - KG2 named;
     - facts and theory lists completed.
  6. **Cost** by series_flops (about 4e14), with the upper bound labelled; the (m-K) and (ref) solves are costed (a4 3, ruling).
  7. **Labels:**
     - F5 and AF2 split, with the expected direction of (e);
     - edge_lin linearised;
     - F20 file pins;
     - the a1late_state md5;
     - "room" removed;
     - ς̂² named;
     - G_k start-of-step;
     - OH1 v2's line step in Tried before;
     - the hold "recorded met";
     - the srcR citation (k5 1, 3, 5; t6; c4).
  8. **Why question** added (owner).
  9. **Rev 3.1 (text-only, round 6):** δ_G is a different measure from e(L) (t6 T1); TF32-off lines 234, 246–248 (T2); the (1 + b) omission as a truncation (T3); modified a1s3_split.py md5 recorded, P4's batch-hash and d_SOAP pins restored, runq.sh listed (k5).
