# active admin audit of P4 rev 4 (equal-weight K-batch memory against SOAP's information gap, CE θ_150/θ_500) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
SUPERSEDES: every earlier active note on P4 in this file (instances a2–a3, revs ≤ 3). Those verdicts are void; this note is a full audit of rev 4.
CONTRACT: held/active_admin/proposals/P4_memory_horizon.md, md5 f6e815315bbfa787c8ddf25b2ed1d756 (rev 4, 165 lines)
DECISION (L7): "the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold."

## RULINGS (BEST_STEP.md, read in full; full list in held/active_admin4/RULINGS.md)
- L13 "The batch best step ... the uncertainty on each true kernel mode ... an infinite series in the moments" — I_K is named a stand-in, not the conditional mean (L37): OBEYED.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — E6 is an independence/isotropy truncation, not a distributional form; labelled (L16, L24): OBEYED.
- L9/L21 cap and fraction — corners inside {ρ̂₃₂ > 1}, capped at 0.999 ρ̂₃₂ (L17, `a1s3_split.py:157`): see OQ-1 in P1_active.md.
- L189 (§8) "The per-mode form of the expected residual for cross-entropy." — L44 "Theorems 11–12 are squared-error statements, used here at CE by analogy, as stated": labelled, and the decision does not rest on r (L18): OBEYED.
- L191 (§8) multi-step/final loss — one-step decreases only: OBEYED.
- Charter C11 no bar; C25 older work redone (F8 is a project fact, cited as context, L48): OBEYED. C379–C380 OH1 hold: no gain or OH1 code (L67): OBEYED.

## R-H0p (whole contract) — PASS
- Option: K, the horizon of a memory design — a design choice, not a theory object.
- Readings: Δ(K) from measured capped real-loss decreases on F (L10); O4 readout "[truncation: R dropped; read as a model quantity, not a loss decrease, wherever η* ≥ ρ̂₃₂(u)]" (L18); E6's r is a model parameter and "the decision does not rest on it" (L18); window spreads "not used as error bounds" (L65); 24→32 "a spread" (L106, ACCOUNTS (7) wording); transport reading conditional and limited to K ≤ 3–6 (L11–L14); seen-vs-fresh difference "an estimate of E5's bias plus scatter" (L27). No estimate is stated as the theory's quantity, no bar, no §8 claim.

## Row
- **R-H00: PASS** — decision named; precision Δ(K) ±20% with KG1's 1e-4 floor and a bootstrap (L29); reachability shown by window spreads by age (L30); effort small–medium with a code change and code audit (L31–L33); stop condition L34.
- **R-H0a–c / Needed? block: PASS** — R-H0a PARTLY_ANSWERED (Theorem 11 law for fresh batches; E5 for seen; dec(K) measured); R-H0b PARTLY_MEASURED with F8's within-path ratios and F20's cosine; R-H0c NOT_DONE_BEFORE (OH2/OH3 a different object).
- **R-H5: PASS** — Lookups L103–L108; R(1) named a re-measurement of F8's soapP_b with the labels it changes (L52).
- **R-H6: PASS** — E5, E6, E8, M2, O4 cited; constants (0.999, 25-point grid, KG1 floor) disclosed and common to all corners; the decision reads the measured curve.
- **R-H8: PASS on form, pending** — proposer and theory t5 numbers present; knowledge N1 asks the theory admin to revise t5's r bands against F8 (L69); the revised theory prediction (t6) must be on file before the run. Cost: 71 × (25 × 4.8e9 + 4.8e11) ≈ 4.3e13 per state, ~9e13 total, ~10 min — checked.
- **R-H10: PASS** — owner-approved allocation lane, gate, check_repro, smoke of the exact command, 30 min timeout, code audit before GPU time.
- **R-H13: PASS** as planned.
- **R-H14: PASS** — A1 stage 3 continuing; each revision answers new findings.
- **R-S3: PASS** (69–71 directions at two states, one run).

## Referred to the theory admin (its row, R-H2a; not scored here)
- At θ_150 corners a, b are edge-bound; their capped decreases depend on ρ̂₃₂, whose error against R is not bounded (ACCOUNTS (7)). Whether the ±20% precision on Δ(K) survives that is for R-H2a; a cheap check is to report Δ(K) with corners capped at ρ̂₂₄ as well as ρ̂₃₂, or an inner bound 1/m̂.

## Owner questions
- OQ-1 (shared with P1, P5): the 0.999 × ρ̂₃₂ cap in `a1s3_split.py:157` (BEST_STEP L21). No decision here depends on its value.

R-H0p: PASS
R-H00: PASS
SIGN gate=P4 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P4 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory t6, closed c4, knowledge k5 notes on md5 f6e81531 not yet seen; theory t6's revised prediction (knowledge N1) and the code audit needed before GPU time)
