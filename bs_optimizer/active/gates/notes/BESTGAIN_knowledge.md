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
