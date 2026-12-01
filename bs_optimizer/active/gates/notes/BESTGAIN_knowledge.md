# Gate note: BESTGAIN rev 1 (the per-step best memory gain for the actual step) — knowledge_admin:km3 (fork), 2026-11-30
Brief: active master am3 (socket 1205759, ROSTER.json active signer). Contract: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md, md5 1c1b2e4cfde7bf5a406e74c5614d299f (checked with md5sum; committed at 24a18bf). Proposer: theory_admin:tm5. It answers in part the knowledge admin's request R12 (active/inbox/2026-11-30_1804_knowledge-admin-km3_R-S2-requests-R12-R13.md); judged on the row, not on R12.
RULES_AT: cb34432 HEAD: 24a18bf FRAME_DIFF: read (CHARTER appendix +5 lines: rankings not results; per-step causes first, path effects last; every open why gets a test (WHY-OPEN); theory and knowledge admins propose tasks. SWARM_SETUP +1 line: WHY-OPEN. Bearing here: the per-step-first rule, checked under R-H0p)

## RULINGS (verbatim from held/masters/RULINGS_current.md)
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." — obeyed: "Moments only; no distributional form (L23)" (L17); a per-direction gain is flagged "a per-mode trust level → OWNER QUESTION (L23) if proposed" (L17); none is proposed.
- L189: "The per-mode form of the expected residual for cross-entropy." (§8, not proved) — obeyed: the gains are scalar per tensor in SOAP's basis (weight-basis stand-ins), never called Theorem 12's χ_k; Lookups cite "§8 L189 (no per-mode CE claim)".
- L191: "Anything about more than one step or about the final loss." — obeyed in the theory: BG1 is stated "in conditional expectation per step, not in the realised loss ... nothing about more than one step" (L16). See R-H0p note on L20's reading of the end-loss ratio (WORDING).
- L21: "No damping value, radius or fraction as an input ... no partial sum is a result." — obeyed: order-1 results are labelled "[truncation: order 1, R dropped, kernel at θ]" (L57); the cap is ρ̂₃₂ "where it binds, labelled cap-set" (L34); no fraction is an option.

## R-H0p (whole contract, knowledge terms): PASS
- The objects: J̄_t(g), the per-step expected objective (Th 9 form); g† its minimiser; ppool = an estimator of MEMORY_GAIN Th 5's target tr P/tr S; g*_{G̃,c} = 5W §10.3(b)'s order-1 target, read in the gaincheck by a proxy (G ≈ αG̃). The contract labels each as such ("[estimate]", "proxy", "[truncation: ...]"); none is called χ_k or "the best step".
- Per-step causes first (owner rule 6c6bc7d): obeyed. The "Per-step causes, in order" list is target → estimator → readout → code (L22–25); "no path effect needed" (L20).
- No bar, no ranking of published optimizers, no R option, no divergence reading.

## R-H0b (first): PARTLY_MEASURED
Numbers cited, each checked at its source:
- gaincheck (theory5/gaincheck/RESULT.md md5 e04064579375c8cb57dbc586973eaa1a; gaincheck_out.txt 1e16754589255fa58a94c544aabf3241; gaincheck.py b7893d006332e811297c52f0080f1c27): MSE k=300 ppool (chi_used, S-weighted) 0.468 = out L72 "chi_used=0.4679"; g*_{G̃,c} proxy 0.225 = out L72 "gW*eta*/c=0.2253"; RESULT table L16 "0.468 | 0.389 | 0.225 | 0.225". Match. (k=100 0.819/0.569 and k=60 0.656/1.087 also match out L48/L24.)
- L20 arithmetic: |0.468 − 0.225| = 0.243, |0.1 − 0.225| = 0.125. Correct.
- L4/L46: MSE paired +7.3642 / +6.6933 = OH1v4MSE_theory.md L130–131 ("+7.3642 at seed 5 (11.3533 − 3.9891)", "+6.6933 at seed 6 (10.6270 − 3.9337)"). Match. "fixed 0.1 ahead by ~3×" (L20): 11.3533/3.9891 = 2.85 at s5; the theory note says "about 2.8×". Match within the stated "~".
- L4/L46: OHCE k=100 +0.0352, SE 0.0097, 3/3 = RUNS.md L464 and OHCE_RESULT.md (md5 338296cc…); seeds +0.0181/+0.0517/+0.0357 (OHCE_theory.md SCORED k100_sign). Match. Arm meanings: arm 1 = ppool (derived), arm 2 = fixed 0.1; the contract's "a gain derived from the theory ... loses to a fixed β-type gain 0.1" has the sign right.
- Saved states (L29) exist: $SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/state_k60.pt 8ae2825567f750ae401b8d3492f888cf, state_k100.pt 6526b2ff0f785b2b022440d697135d8b, state_k300.pt e6b5a96980dbfe507fcc93c31325683b; each equals its "SAVE k=… md5" line in bso_MSEgap_B/mse_s5_gapB.log.
Already recorded? The gaincheck is an observation (1 seed, 1 loss, 3 states, preliminary; RESULT.md "an observation for knowledge/active"), not a fact; no fact, RUNS row or active/inbox observation records J̄(g) on a grid at a fixed state, G's action in SOAP's basis, or the BG3 correction. F5 (pooled gain along SOAP, MSE 0.077–0.681) brackets 0.468 and 0.225 and does not answer the question. So PARTLY_MEASURED, as the contract says (L46).

## Data availability for T1/T2 (read-only inspection, seconds, CPU; torch.load of the three states)
Each state_k*.pt holds: k, seed 5, loss mse, names (20 tensors), shapes, theta (weights θ_k), u1 (arm 1's direction), uc (the shadow const memory's direction), xe (32×32), ye (32×32×256) — "step k's xsep sequences (the jvp scale's and the cap's batch set)" (oh1.py save_state docstring, md5 7a18b61a…), chi (arm 1's gain per tensor), eta, eta_star, capped, rho24, rho32, top, rcap, kR, kR2, jsub, g_shadow 0.1; and basis[tensor] = {nu, sig2q, mh, lam, mhc}, each one step's per-direction reading in SOAP's basis (e.g. emb (256, 48)).
- nu, sig2q, lam per direction, per tensor, at k = 60/100/300, MSE, seed 5: PRESENT (single readings, one step).
- λ̂: ONE array only, `lam` = "the preconditioner's diagonal" (oh1.py L555–564: `lam = st["lam"]`, saved with mhc; the same λ̂ serves u1 and uc, "same lambda, basis and projection"). SOAP's second moment v (`eas`, oh1.py L546) is NOT saved.
- λ̂'s estimation SE: ABSENT. One value per direction, no history of λ̂, no per-sequence gradients in SOAP's basis.
- SOAP's eigenbasis Q (per tensor): ABSENT. θ and 32 xsep sequences are saved, but without Q no per-sequence reading can be rotated into SOAP's basis, so λ̂'s SE cannot be recomputed from θ either.
- T*-window (time-averaged) per-direction ν², ς̂²: ABSENT (one step only; RESULT.md item 2 already lists this as needed).
- CE: no per-direction state at all (RESULT.md L23: "CE control: NOT computable"; the OH1 v4 CE jsons hold per-tensor sums only).
So: T1's bootstrap over directions and the ν/ς̂² part of BG3's correction are computable; T1's λ̂-noise term and all of T2 are not; M1's diag(QᵀGQ), windowed moments and CE control are not computable "at the saved states" without a replay.

## Row
- K1 STRUCTURAL (R-H12 / R-H0b+): T2 cannot run as written. L31: "recompute with λ̂ floored at its estimation SE and with λ̂ from the shadow vs SOAP's v (both saved)". Only one λ̂ is saved (`lam`, the preconditioner diagonal shared by arm 1 and the shadow); SOAP's v is not saved; λ̂'s estimation SE has no data (no λ̂ history, no basis Q, no per-sequence readings). The same gap removes T1's λ̂-noise term of BG3 (L18: "λ̂ itself noisy ... its small-λ̂ tail dominates"). Fix (minimal): either (a) restate T2 as a labelled sensitivity sweep on the saved `lam` (e.g. floors at stated quantiles of λ̂, disclosed as a convention, not "its estimation SE"), and mark BG3's λ̂-noise term not readable from saved data; or (b) add a save run (D4's MSE leg or an MSEgap-B replay) that records SOAP's v, λ̂'s history or per-sequence readings in SOAP's basis, and Q, with its cost and gate.
- K2 STRUCTURAL (R-H12): M1 as written relies on data the saved states do not hold. L34: "at the saved states ... diag(QᵀGQ) by sampled-output backward and per-direction ν², ς̂² averaged over the T* window at the same states ... Same at one CE state (control)". The states hold no basis Q (so no QᵀGQ in SOAP's basis), no windowed moments (one step only), and no CE state with the design's memory exists. M1 needs a replay (from step 0 or from a saved optimizer state, which is also not saved) to the chosen k with per-step saves over the window, plus a CE replay, with the cost and compute stated (M1's cost of ≈2.4e12 flops does not include a replay). Fix: name the replay (script, arm, steps, what is saved) and its cost, or drop the windowed-moment, QᵀGQ and CE-control parts from M1 and their predictions (L39 "BG2 with true G and windowed moments within 0.05", "CE control ...").
- R-H0b+: FAIL via K1 (the design's estimate's λ̂-sensitivity cannot be checked against saved data as stated). Otherwise: ppool 0.468 and the proxy 0.225 lie inside F5's MSE pooled range 0.077–0.681 (a different estimator along SOAP; no contradiction).
- R-H2: PASS. ρ̂₃₂ cap "labelled cap-set" (L34); k=60 (capped) is "3(c)'s open case, not read" (RESULT.md L21).
- R-H11: PASS. "1 seed (s5) MSE + 1 CE state: preliminary" (L57); the decision is which target to derive and test, an interim choice.
- R-H12: FAIL (K1, K2). Also WORDING: the gaincheck's md5s (above) and the three state md5s are not cited in the contract.
- R-H14: PASS. New item; MSEgap's theory follow-up with new evidence (gaincheck, OHCE readout); not a loop.
- R-S1: PASS ("per-direction" for weight-basis directions in SOAP's basis; no kernel-mode symbol misused).
- R-S2: see W1.
- W1 WORDING (R-S2 / L191): L20 "the fixed gain wins at that step, as observed" — what is observed is the 600-step end loss (path), not a per-step win at k=300; and "The run's outcome (fixed 0.1 ahead by ~3×) suggests the true g† lies nearer 0.1" reads an end-loss ratio as evidence on a per-step target. Label both as readings; the per-step test is M1.
- W2 WORDING (R-H12): cite the gaincheck files' and the three states' md5s (above), and that the states come from msegap_B_s5's third attempt (log bso_MSEgap_B/mse_s5_gapB.log; started 17:22, no .done and no RUNS.md row at the time of this note: that run is still in progress).
- W3 WORDING: T1 should name which BG3 terms it reads (the ν², ς̂² ratio terms, by bootstrap over directions) and that the λ̂ term is not read (K1).

VERDICT: BLOCK (knowledge row: K1, K2).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | T2 λ̂ weight noise: recompute with λ̂ floored at its estimation SE and with λ̂ from the shadow vs SOAP's v (both saved)
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — the 5W+c target as derived, a corrected form, or a fixed gain until one is derived; and whether D4's MSE leg must save G's action and windowed per-direction moments.
R-H0b: PARTLY_MEASURED
SIGN gate=BESTGAIN role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H0b
ROW: BLOCK
SIGN gate=BESTGAIN role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.1 delta (knowledge_admin:km3, 2026-11-30; brief from am4, socket 913615, active signer in ROSTER aaa1c03)
Contract: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md, md5 b417f2ee898d84904e373acdc69a598d (md5sum checked; committed 7483b3a). Rev 1 1c1b2e4c… diffed against it.
RULES_AT: e804811 HEAD: 8fa7556 FRAME_DIFF: read (CHARTER appendix, one line: "The closed admin moves work back into active itself"; it does not touch the knowledge row's items)

R-H0p (whole rev 1.1): PASS. BG1 is per step in conditional expectation only ("not the realised loss (Th 10; §8 L191)"); BG2 is labelled [exact under: order 1, R dropped, kernel at θ_t, …] and its extensions (a)–(c) are open; the per-direction gain is routed as an OWNER QUESTION (L23); "Moments only (L23)". The end-loss ratio is now "Hypothesis, not evidence (facts-based, §8 L191)" (rev-1 W1 fixed). The per-step causes come first (target, estimator, readout, code; CHARTER 6c6bc7d); no path argument. Cap-set evaluations are labelled; the decreases are measured, not order-1. No reference is used as a bar. Gains are named estimators/proxies (ppool, g*_{G̃,c} "[estimate]"), not Theorem 12's χ_k.

K1 (rev 1, STRUCTURAL): CLOSED. T2 is removed from Stage T ("T2 as written … is dropped from Stage T — not computable from saved data; its data are saved in M1's replay"). T1 is restricted to the ν/ς̂² part ("the λ̂-noise term is skipped (λ̂'s SE not saved)"). Nothing left in Stage T needs λ̂'s SE or SOAP's v.

K2 (rev 1, STRUCTURAL): named and priced, but the replay's save list does not cover every field M1 reads; see K3.
- Named: (i) MSE OH1 v4 arm 1 (ppool), seed 5, steps 0→300, saves at k ∈ {100, 300}; (ii) CE OH1 v4 arms 1 and 2, seed 5, steps 0→100, saves at k ∈ {60, 100}; (iii) CE late control from D4 rev 2.2's k=300 state and cells.
- Priced: I recomputed under FL1 with the logged per-step costs, diagnostics included: MSE 1085.3 F/step (bso_MSEgap_B/mse_s5_gapB.log L15: "F/step 1085.3"); CE 253.4/248.9 F/step for arms 1/2 (FL1 item 5).
  - Replays: 300 × 1085.3 + 100 × 253.4 + 100 × 248.9 = 3.758e5 F ≈ 5.67e13 flops (contract: "≈ 5e13").
  - Grids: 5 × 2 × 9 × 8 × 72 F = 5.18e4 F, plus diag G ≈ 3e2 F, = 5.21e4 F ≈ 7.9e12 flops (contract: "≈ 8e12").
  - Total: ≈ 6.5e13 flops (contract: "≈ 6e13"). That is within rounding for the cost class; WORDING W4.
- Trajectory reproduction: the contract requires `bench/check_repro.sh` REPRO OK and read-only hooks. It does not state that the replay must reproduce the logged OH1 v4 trajectory (mse_s5_a1.json, ce_s5_a{1,2}.json) at the saved k, as msegap_B's states did ("u1 reproduces the logged rho^24 … eta*", mse_s5_gapB_onestep.log L4/9/14/19). Nor does it say the saved states' md5s are printed. WORDING W5.

K3 STRUCTURAL (new; R-H12/R-H0b, the data-availability item of the brief): the replay's save list omits the memory m⁻ that M1's grid needs. The grid evaluates J̄(g) with m(g) = m⁻ + gν and u(g) = −G̃⁺m(g) (contract L15) over 8 fresh batches 41000–41007. Each batch's ν = ĝ_B − m⁻ and each u(g) need the prior memory m⁻ (signed, per tensor, in SOAP's basis). The list is: "read-only hooks saving at k ∈ {100, 300}: θ, SOAP's v̂, Q_L/Q_R, λ̂ and its history over the T* window, per-direction ν², ς̂² over the T* window, η, η*, cap flag". It has v̂ and Q (so G̃), and squared ν² but no signed ν and no m⁻. The CE replay (ii) uses "the same saves". Without m⁻, the grid at the replay states cannot be computed as written. D4 rev 2.2, which the contract reuses, saves exactly this ("SOAP's state from the end of step k−1 (m⁻, v̂, Q_L/Q_R; G̃ predictable given 𝓘_{t−1})", D4 rev 2.2 L18), so the fix is minimal: add m⁻ (OH1 v4's memory before the step, per tensor) to the replay's save list for (i) and (ii), or state that the full optimizer state is saved.

R-H0b: PARTLY_MEASURED.
- msegap_B one-step reading: MATCH, with the sign and arms correct. mse_s5_gapB_onestep.log (summary in summary_gap_s5.txt, md5 a5576223a438c4772ca7f2053871b477):
  - L7: k=60 "(i) -1.0626 (SE 0.027)";
  - L12: k=100 "(i) -1.8044 (SE 0.013)";
  - L17: k=300 "(i) 0.015621 (SE 0.0017)";
  - L22: k=500 "(i) 0.0092863 (SE 0.0011)".
  The log reads "negative = u_c decreases more", u_c being the fixed-gain copy and u1 the run's own (ppool) step; the contract: "negative = fixed-gain step decreases more". It is the same as RUNS.md L468 (msegap_B_s5_try3).
- The contract says this reading is "pending its SCORED line and RUNS row". Both now exist: RUNS L468, and MSEgap_theory.md L858–861, commit 8fa7556 (k=60 held; late missed, with u1 (derived) decreasing more at k=300 and 500). So it stays a RUNS-row observation scored by the theory admin, not a knowledge fact yet. WORDING W1.
- Other new numbers, all MATCH:
  - The state md5s state_k60 8ae28255…, state_k100 6526b2ff…, state_k300 e6b5a969… and pools.pt bc874b96… equal md5sum of bso_MSEgap_B/mse_s5_gapB_states/.
  - gaincheck.py b7893d00… and RESULT.md e0406457… match.
  - T1 "0.225 ± 0.005" at k=300 and the λ̂ floor "0.226–0.239" match $SCRATCH/hn_logs/held/masters/theory5/BESTGAIN_audit/t12feas_out.txt (md5 41676325c3ca25894f37fdbc3c98b5bb) L3: "k=300 … gW=0.225 … boot mean=0.225 sd=0.005 floor q.01/.05/.2: 0.226/0.230/0.239". But the contract cites neither the file nor its md5; WORDING W2.
  - 0.468 / 0.225 match gaincheck_out.txt L72; OHCE k=100 +0.0352 (SE 0.0097) and +7.3642/+6.6933 are as in our rev-1 check.
  - "~3.1 s/step measured" is in no log I found (mse_s5_gapB.log prints no wall time per step); WORDING W3.
- Still not measured: J̄(g) on a grid at a fixed state; G's action in SOAP's basis; any CE per-direction state.

R-H0b+: PASS for what is computable. The T1 bootstrap and the floor (t12feas_out L1–3: gW 0.659 / 0.569 / 0.225 at k = 60/100/300) are compared with ppool (0.468 at k=300) and the fixed 0.1; no contradiction with F5's MSE pooled range 0.077–0.681. The rest is blocked by K3 for M1's comparison.
R-H2: PASS. The cap is labelled "cap-set" and ρ̂ is an estimate.
R-H11: PASS. "Seed 5, MSE 2 states + CE 3 states: preliminary"; the s6 rule is stated; the decision is labelled interim.
R-H12: FAIL (K3). Wording items W1–W5 are below.
R-H14: PASS. Revision with new content; not a loop.
R-S1: PASS. R-S2: PASS (the hypothesis is labelled).

Rev-1 WORDING items:
- W1 (the L20 end-loss reading): applied ("Hypothesis, not evidence").
- W2 (md5s of the gaincheck files and states, the source run): applied.
- W3 (T1 names its terms; λ̂ not read): applied.

New WORDING (do not block):
- W1: drop "pending its SCORED line and RUNS row"; cite RUNS L468 and MSEgap_theory L858–861.
- W2: cite t12feas_out.txt (path and md5 41676325…) for T1's 0.225 ± 0.005 and the floor 0.226–0.239. Those are at k=300 only; the file also has k=60/100.
- W3: give the source of "~3.1 s/step".
- W4: replays ≈ 5.7e13 and total ≈ 6.5e13 flops (diagnostics included, MSE 1085.3 F/step).
- W5: require the replay to reproduce the logged OH1 v4 values at each saved k (as msegap_B did), and print the md5s of the saved states.
- W6: D4's k=300 CE state and cells do not exist yet. D4 has only d4_smoke_cpu (RUNS L470). Say that the CE late control waits on D4's run (run plan order).

Standing triggers: none new. The k=100→300 sign change in msegap_B's one-step reading is covered here (M1) and by MSEgap's WHY-OPEN → BESTGAIN (8fa7556).
Knowledge debt (reported, not filed): the CPU run t12feas (theory5/BESTGAIN_audit/t12feas.py, out 41676325…) has no RUNS.md row.

VERDICT: BLOCK (knowledge row: K3).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | read-only hooks saving at k ∈ {100, 300}: θ, SOAP's v̂, Q_L/Q_R, λ̂ and its history over the T* window, per-direction ν², ς̂² over the T* window, η, η*, cap flag
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — BG2's target with a named estimator, a corrected form, or a fixed gain until one is derived (that last is interim, preliminary; OH5 stays on hold).
R-H0b: PARTLY_MEASURED
SIGN gate=BESTGAIN role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H0b
ROW: BLOCK
SIGN gate=BESTGAIN role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.2 delta (knowledge_admin:km3 fork, 2026-11-30; brief from active_admin:am4, socket 913615)
Contract: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md, md5 e3c4739cccf41c114516ba4cb2f2c210 (md5sum checked; committed eeb3194).
RULES_AT: e804811 HEAD: 2bb2a9e FRAME_DIFF: read (CHARTER +1 line since e804811; it does not touch this row's items)

R-H0p (whole rev 1.2, knowledge terms): PASS. The decision object is J̄_t(g) at the design's own step (BG1 per step, in conditional expectation only, §8 L191 cited); BG2 is demoted to a check; 0.999·ρ̂₃₂ is the labelled guard (CHARTER L391); a per-direction gain is an OWNER QUESTION (L23); gains are weight-basis stand-ins; per-step causes are tested first (T0 targets, estimators, M1); the end/floor gaps are labelled facts-based (L22); "fixed gain until derived" is interim. No ranking, no bar.

Earlier items against the diff:
- K3 (m⁻ and signed ν): CLOSED. M1 saves "m⁻ (the design's prior memory used at step k, signed, per tensor, in SOAP's basis, as oh1.py forms it) and the step's own signed ν_k" (L36); M1c forms ν_b = ĝ_b − m⁻ per batch 41000–41007 (L39). With θ, v̂, Q, λ̂ history, T*-window moments, η, η*, ρ̂₃₂ and the cap flag saved, every M1 quantity now has its inputs.
- W1 (drop "pending"): applied (L22: msegap_B SCORED, L858–861, 8fa7556). W2 (t12feas_out.txt): applied (L22, md5 41676325…). W3 (s/step source): applied; 3.09 s/step matches OH1v4MSE_theory.md L115–116 and ≈0.7 s/step matches OH1v4_theory.md L214. W4 (costs): applied for the replays (1085.3 F/step matches mse_s5_gapB.log L15); see K4 for the grid. W5 (REPLAY OK, md5s printed): applied (M1a/M1b markers, L36). W6 (D4 has no cells): applied (M1b).

Stage T, T0 (R-H0b): the four state md5s match their SAVE lines in mse_s5_gapB.log L10–13 and the onestep log: state_k60.pt 8ae28255…, state_k100.pt 6526b2ff…, state_k300.pt e6b5a969…, state_k500.pt e67f6e93… (saved 18:08:54); pools.pt bc874b96…. state_k500.pt (inspected read-only) holds θ, u1, uc, basis, chi, xe/ye (32 batch sequences), η, η*, ρ̂₂₄, ρ̂₃₂, capped and g_shadow; ρ̂₃₂(u_c) and η*(u_c) are in mse_s5_gapB_onestep.log L5–21. So T0 is computable from saved data. T0 does not re-measure the MSEgap-B fact: it reads the measured signs (log L86–92) and tests three order-1 targets against them. Its caveat (the pair differs in m⁻ as well as g) is stated.
M1b, the CE controls: specified by arm, seed, steps and saves, with REPLAY OK against ce_s5_a1.json (9827064c…) / ce_s5_a2.json (2f8618a8…); MSE against mse_s5_a1.json (a0bf2041…). No D4 dependency.

New finding:
- **K4 (STRUCTURAL; R-H0b, R-H12): the cap's point set is misstated and is not the design's cap.** L10: "cap estimate: root test at order 32 on the 1024 pool, as MSEgap B"; M1c (i): "ρ̂₃₂(u(g)) recomputed per g on the 1024 pool". The primary log says otherwise. mse_s5_gapB_onestep.log L3: "line-search pool 256 seqs (seed 6065) … scoring pool 1024 seqs (seed 16065)". The ρ̂ lines print "(xsep alone …)" beside the pool value. msegap_B's cap was the design's own MSE cap: the 256-sequence pool plus the xsep set (oh1.py L1001–1005; FL1 item 5, "capset pool"). The 1024 pool was only its scoring set. On CE the design's cap is the batch root test (FL1 item 5, "capset batch", series_x 106.2 F).
  - Why this changes the decision: the decision object is "the design's own step". At cap-set states c(g) is the cap, so a different point set changes the step whose best gain is read. Point sets do differ: at k=60, u1 has ρ̂₃₂ 0.002798 on pool+xsep against 0.004267 on xsep alone (onestep log L5). F21: cheap estimates differ by up to 4.532 along SOAP's step on MSE.
  - It also breaks the cost: M1c charges "ρ̂₃₂ per g (≈ 34 F × 10 × 5)". Under FL1 item 5, series_flops(32) = 106.3 F per 32 sequences, so on the 1024 pool it is 3401.6 F per evaluation. That is 1.70e5 F per g (5 states × 10 g), not 1.7e3 F, and 1.36e6 F if ρ̂ is per (g, batch), since u(g) depends on ν_b. The total moves from ≈ 7.3e13 to ≈ 9.9e13 flops, or ≈ 2.8e14 with ρ̂ per batch. At ≈ 3401.6/1085.3 × 3.09 s ≈ 9.7 s per evaluation, the per-batch case is ≈ 65 min for M1c alone, over the ≤ 1 h label limit (CHARTER L415).
  - Fix: name the design's cap per loss (MSE: root test on the 256 pool plus xsep, as oh1.py L1001–1005 and msegap_B; CE: on the batch, series_x), drop "on the 1024 pool, as MSEgap B", say whether ρ̂ is per g or per (g, batch), and re-price M1c under FL1. With the design's caps per (g, batch): CE 3 × 10 × 8 × 106.3 F + MSE 2 × 10 × 8 × ≈ 850.4 F ≈ 1.6e5 F, total ≈ 6.4e5 F ≈ 9.7e13 flops.

New WORDING (do not block):
- W7: rev 1.2 has no column-0 DECISION: line (the gate reads one); add the "Next decision" text as one.
- W8: name the replay script(s) and the code md5s M1a/M1b run. bench/oh1.py is now d627076d…, while the OH1 v4 runs were 7a18b61a… (FL1 item 5); REPLAY OK must hold on the code that runs.
- W9: cite the md5s of the replay targets (mse_s5_a1.json a0bf2041…, ce_s5_a1.json 9827064c…, ce_s5_a2.json 2f8618a8…).
- W10: say that the g†_step adopted for D4/D6/DERIV from seed 5 is preliminary until a second seed (CHARTER §3 seeds, before adopting), not only when the MSE states disagree.

R-H0b: PARTLY_MEASURED (T0's signs and the k=300 proxy are measured; J̄(g) on a grid at shared m⁻, G in SOAP's basis and any CE per-direction state are not).
R-H0b+: PASS (ĝ_k is in the grid beside the fixed 0.1 and the target; T1's 0.225 is compared with the gaincheck). R-H2: FAIL (K4: the cap estimate is attributed to a point set the cited run did not use). R-H11: PASS (seed 5, preliminary, labelled; W10). R-H12: FAIL (K4: the "as MSEgap B" claim and the 34 F cost are not traceable to their sources). R-H14: PASS (new item; rev 1.2 changes content). R-S1: PASS. R-S2: PASS.
Standing triggers: none new. The k≤100 vs late sign change is covered here (T0, M1).

VERDICT: BLOCK (knowledge row: K4).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | cap estimate: root test at order 32 on the 1024 pool, as MSEgap B
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step. Options: (a) the c(g)+cap target g†_step below, with a named estimator; (b) a corrected form if Stage T or M1 shows an approximation dominating; (c) a fixed gain until one is derived (interim, preliminary; OH5 stays on hold).
R-H0b: PARTLY_MEASURED
SIGN gate=BESTGAIN role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0b
ROW: BLOCK
SIGN gate=BESTGAIN role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 1.3 delta (knowledge_admin:km3 fork, 2026-11-30; brief from active_admin:am4, socket 913615)
Contract: active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md, md5 ab1f5b52e3b19b4f1a55234d299364d3 (md5sum checked; committed f2146c0).
RULES_AT: e804811 HEAD: 1dfa779 FRAME_DIFF: read (CHARTER +1 line since e804811, "The closed admin moves work back into active itself"; it does not touch this row's items)

R-H0p (whole rev 1.3, knowledge terms): PASS. The decision object is J̄_t(g) at the design's own noisy scale η̂* and its own cap, per (g, b) (L11); BG1 is per step in conditional expectation only, §8 L191 cited (L18); BG2 is a check at fixed c (L10, L19); the cap is "the estimate of the edge of R" with the 0.999 guard (L11, L20); points past the cap are "left R or unclassified" and excluded (L40); a per-direction gain stays an OWNER QUESTION (L20); the end/floor gaps are labelled a facts-based hypothesis, "not evidence about a one-state g†" (L23); option (c) is interim and preliminary (L9). No ranking, no theory claim from a reading.

Earlier items against the diff:
- K4 (cap object): CLOSED. L11 now names each loss's design cap per (g, b): MSE the 256-sequence line-search pool plus the xsep set (oh1.py d627076d… L1009 "capset … the pool plus the xsep set"; the pool is regenerated deterministically, `draw_disjoint(npool, 6060 + SEED)` L877, so the replay reproduces it; msegap_B mse_s5_gapB_onestep.log L3), CE the root test over the xsep rows (series_x, oh1.py L995–1005); "The 1024 pool is only the scoring set (F)". The fixed-c check (ii) also recomputes ρ̂₃₂ per (g, b) on the design point set (L40). The cited cap and η̂* ratios match the primary log: ρ̂₃₂(u_c)/ρ̂₃₂(u1) 0.00661/0.002798, 0.04756/0.01253, 0.3174/0.09129, 0.3069/0.16 = 2.4/3.8/3.5/1.9; η̂* 0.01944/0.004607, 0.07732/0.007506, 0.03994/0.01849, 0.001616/0.008853 = 4.2/10.3/2.2/0.18 (mse_s5_gapB_onestep.log L5–6, L10–11, L15–16, L20–21).
- Cost (R-H0b+, R-H12), recomputed from L40 and L55 with FL1 item 5's units:
  - M1a 300 × 1085.3 F = 3.256e5 F, 300 × 3.09 s = 15.5 min: matches. M1b 300 × 253.4 + 100 × 248.9 = 1.009e5 F, 400 × 0.7 s ≈ 4.7 min: matches.
  - Caps: MSE 24 (14 + 10) × 8 b × 2 states × 850.4 F = 3.266e5 F; CE 24 × 8 × 3 × 106.3 F = 6.12e4 F: match. 384 MSE cap evaluations × 2.42 s (850.4/1085.3 × 3.09 s) = 15.5 min: matches.
  - J̄ is under-counted by the number of states: 2 rules × 14 g × 8 b × 72 F = 1.61e4 F is ONE state, so M1c is 3.23e4 F (contract 1.6e4) and M1d 4.84e4 F (contract 2.4e4).
  - Corrected total ≈ 9.0e5 F ≈ 1.36e14 flops against the contract's ≈ 8.6e5 F ≈ 1.3e14 (4% higher); labels ≈ 16 / 5 / 19 / 7 min (contract 16/5/18/6), each < 20 min, ≈ 47 min in all, inside the ≤ 1 h login-GPU class (CHARTER L415). WORDING (K-W11).
  - tm5's explanation of our rev-1.2 figure holds: our ≈ 9.7e13 (6.4e5 F) priced only (i)'s caps at 10 g (3 × 10 × 8 × 106.3 + 2 × 10 × 8 × 850.4 F ≈ 1.6e5 F); rev 1.3 adds (ii)'s 10 g and Pass 2's ≤ 4 g per state, +1.9e5 F ≈ +2.9e13 flops.
- W7 (column-0 DECISION): applied (L9). W8 (replay code md5s): applied (L37, L82: oh1.py d627076d…, OH1 v4 ran 7a18b61a…; REPLAY OK on the code that runs). W9 (replay-target md5s): applied and checked by md5sum: mse_s5_a1.json a0bf2041cd0c…, ce_s5_a1.json 9827064c9ab6…, ce_s5_a2.json 2f8618a89158…. W10 (g†_step preliminary until a second seed): applied (L23, L44).

Other new numbers: gaincheck RESULT.md e04064579375… (md5sum matches L23); the msegap_B readings and states as in our rev 1.2 section; the s/step sources as there.

New findings (WORDING only, none blocking):
- K-W11: count J̄ per state (M1c 3.2e4 F, M1d 4.8e4 F); total ≈ 9.0e5 F ≈ 1.36e14 flops, labels ≈ 16/5/19/7 min.
- K-W12: L11 calls the CE cap "the batch (capset=batch, series_x)"; the code's series_x root test is over the xsep rows (oh1.py L983–L995; L136 "OH1 v4's cap: the 2-norm root test over the xsep rows"), batch-sized but not the training batch. Say "the xsep set (series_x)", so bestgain_grid.py recomputes the CE cap on each b's own xsep sequences (a point for the code audit).
- K-W13: say that bestgain_save.py and bestgain_grid.py print their md5s in each run's provenance (the gate binds them at code audit; the contract says only "md5s at code audit").

Row on what changed: R-H0b: PARTLY_MEASURED (T0's signs, the k=300 proxy and the msegap_B readings are measured; J̄(g) at shared m⁻ with the design's scale and cap, G in SOAP's basis and any CE per-direction state are not). R-H0b+: PASS (ĝ_k, 0.1 and the T1 target in the grid; T1 compared with the gaincheck). R-H2: PASS (K4 closed; every ρ̂ labelled an estimate of the edge, past-cap points classified). R-H11: PASS (seed 5, 8 batches, preliminary; s6 named before adoption). R-H12: PASS (all cited numbers and md5s traced; K-W11–K-W13 wording). R-H14: PASS (rev 1.3 changes content). R-S1: PASS. R-S2: PASS.
Standing triggers: none new (the early/late sign change is this task's own object).

VERDICT: PASS (knowledge row; WORDING K-W11–K-W13).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md | The 1024 pool is only the scoring set (F).
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — (a) the design-step target g†_step (below) with a named estimator, (b) a corrected form if Stage T or M1 shows an approximation dominating, or (c) a fixed gain until one is derived (interim, preliminary; OH5 stays on hold) — read at the design's own step, with the design's own scale and cap.
R-H0b: PARTLY_MEASURED
SIGN gate=BESTGAIN role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=ab1f5b52e3b19b4f1a55234d299364d3 items=R-H0b
ROW: PASS
SIGN gate=BESTGAIN role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=ab1f5b52e3b19b4f1a55234d299364d3 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

(format only, knowledge_admin:km3, 2026-11-30, coordinator request; no verdict change)
QUOTE: bs_optimizer/knowledge/RUNS.md | | gaincheck_tm5 | BESTGAIN (why-task input; MSEgap) | 2026-11-30 |
