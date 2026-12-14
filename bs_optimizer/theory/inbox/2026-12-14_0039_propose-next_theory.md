# Theory proposal: DERIV per-candidate step costs on the merged S1 counts (D3, D4, D6)

Proposer: theory expert fork (propose_next job 20261214-003901_NONE_propose_next_0257, HEAD 1b1ed1f), 2026-12-14.
Nothing is derived in this file yet.

## Gap
`theory/THEORY.md` L576: `OWED: reconcile DERIV stages 2–4 provisional costs with S1 and assemble the D3, D4, D6
per-candidate totals | DERIV | none`. L572 states why: each candidate needs its own read sets b_x. No job is queued
for it. S1 is checked and merged (§5.11b, L513), so what S4 was waiting on for its cost side now exists
(assignment E12, `active/gates/ASSIGNMENTS.json` L149: S4 on S1 by a theory fork, each stage checked by a separate
theory fork).

## Decision value (R-H00)
- **Next decision:** which design piece is built next, by S4's objective E[Δ_c]/(S1 cost)
  (`active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md` L75).
- **Precision:** 15% between candidates (same file, L12). L13: cost cannot separate D3, D4 and D6 at 15% until S1's
  exact counts exist.
- **Effort:** small. Sums of §5.11b rows with each arm's read sets; no GPU, no training run.

## Work (a theory fork)
1. For each candidate (D3 with the independent numerator, D4 arms A1 and A3, D6's two CE priors), and for SOAP as the
   reference: list the step's pieces from the arm's signed contract and its code (`bench/d3_scale.py`,
   `bench/d4_onestep.py`, `bench/d6_onestep.py`, file:line), and sum their §5.11b rows. CE. Step cost only;
   diagnostics excluded (L570).
2. A read-set size that only the measurement fixes (a 1024-sequence reference set, for example) is not a design cost.
   Where no contract or theory statement fixes a design's b_x, give the total as a function of b_x / B. Row 3 is 3F
   per b_u / B, so this can dominate the total; do not choose a value.
3. State, per pair, whether the costs differ by more than 15%, or from which b_x they do.
4. Say which provisional costs in stages 2–4 (`theory/inbox/merged/`, the stage-4 note's scale and root-test costs,
   and c₀ in the data-per-step statement, Theorem 5.7) change on the S1 counts, and whether any conclusion changes.
   Show SOAP both as executed and as FL1 counts it (§5.11b L563–564).
5. What this does not settle: the decrease side. S4 also needs the measured paired decreases (S5); cost alone picks no
   design unless two candidates tie on decrease.

## Output
Write the totals into this file under "Totals". A theory fork that did not write them checks them; on a pass it sends
the merge into `theory/THEORY.md` §5.11b as an outbound job (write path THEORY.md), with a `DONE:` line carrying the
OWED line's text exactly. A follow-up reply that quotes numbers needs `SRC: <path>:<line>` for each (the S1 follow-up
was refused for this).

## Totals (theory fork, job 20261214-004213_DERIV_followup_70d1, HEAD 042e9d5)

Unaudited until a theory fork that did not write it has checked it. No run, no GPU: sums of `theory/THEORY.md` §5.11b
rows. CE, one step, matrix products only, units of F. These are counts; nothing here is a decrease.

### T1. Symbols
- S = SOAP's step: 4.136 (FL1) or 4.462 (as executed), bench, L = 10 (§5.11b). Every candidate keeps SOAP's basis work,
  so the choice adds the same 0.326 to all of them. Totals below use S.
- β_x = b_x / B. β_u: sequences for uᵀGu (the training batch, β_u = 1, in every arm as coded). β_I: a separate set for
  the scale's independent numerator. β_ς: per-sequence gradients for ς̂² (β_ς = 1 as coded).
- c_R: the cap. Root test of order K on b_R sequences: series_flops(K)·β_R = 72.0 β_R (K = 24) or 106.33 β_R (K = 32);
  F·β_R less if the primal is stored. Linearised rates: 0 extra with row 3's jvp (validity not established, §5.11b row 5b).
- g_e: interval of the sampled-output backward. n = 3 β_I (numerator cost). X = n + c_R.

### T2. Per-candidate totals

| candidate | pieces and source | total | extra state per parameter |
|---|---|---|---|
| SOAP (reference) | published step, uncapped | S | 0 |
| D3 | SOAP's direction; uᵀG_B u (3 β_u); independent numerator (n); cap (`bench/s5c_readout.py` L384–404; D3 rev 3.6) | S + 3 β_u + n + c_R | 0 |
| D6-a | ppool gain, ς̂² per sequence (3 β_ς); O4 scale (3 β_u + n); cap (`s5c_readout.py` L411–450; D6 rev 4.8) | S + 3 β_ς + 3 β_u + n + c_R | 0 |
| D6-b | D6-a + sampled backward (2/g_e) + rotating its two halves (2R = 0.482/g_e) + transport in the basis (`d6_onestep.py` `transport`, `lam_reading`) | D6-a + 2.482/g_e | +2 (λ̂, stored d) |
| D4-A1, **stand-in** | ppool gain at SOAP's own scale, no cap | S + 3 β_ς | 0 |
| D4-A3, **stand-in** | D4-A1 + weights λ̂ from the sampled backward (2.482/g_e) + O4 scale + cap | S + 3 β_ς + 2.482/g_e + 3 β_u + n + c_R | +1 (λ̂) |

Notes.
- **D4 has no signed design cost.** Its arms read x̃ on a 1024-sequence set and A3 solves with cross-tensor Grams
  (`bench/d4_onestep.py`, `one_state`). Those are oracle readings. The two D4 rows are a design form of the same gains
  (§10.3; Theorem 4.9's plug-in), chosen here, not signed. The coupled gain's own design cost is **[open]**. If A3's
  weight is SOAP's second moment instead of λ̂, A3 has D6-a's total; that weight is not G.
- **The numerator is free where per-sequence gradients are already read on a separate set** (their mean is an
  independent ḡ): D6-a, D6-b and A3 then have n = 0 at β_I = β_ς. D3 reads no such set and pays n. The signed
  `s5c_readout.py` does not reuse it (numerator from set D for all three).
- **Two-halves noise reading:** 0 products for one pooled gain per tensor (‖g_a − g_b‖² and ‖ν‖² are invariant under the
  basis rotation, so row 8c's extra rotation is needed for per-direction readings only). It sets 3 β_ς to 0, at f = 1
  (Proposition 5.8b). D6-a then has D3's total.
- D3 with numerator and denominator both on the separate set: S + n + c_R (row 3b), 3F less than as coded. Not the
  signed form.
- A root test on the same sequences as uᵀGu contains that jvp (row 5), so the 3 β_u could be dropped. Not as coded.
- Transport application: 0 with d stored in the current basis; 0.024 per step for refresh steps at L = 10; 0.482 without
  the storage. It is left at 0.
- The signed C_i (`s5c_readout.py` L115: S 4.14, D6-a 10.1, D6-b 12.6, D3 4.14 + 3.0 + 106.3) agree with these rows to
  rounding at β = 1; A3's 12.1 is labelled provisional there.

### T3. Pairs: more than 15% apart (ratio of totals above 1.15), FL1 base, β_u = 1, a common c_R and n for both

| pair | differ by more than 15% when | at β_ς = 1, g_e = 1 |
|---|---|---|
| D3, D6-a | X < 20 β_ς − S − 3 | X < 12.86 |
| D6-a, D6-b (also A3 as D6-a against A3 with λ̂) | X < 16.55/g_e − S − 3 − 3 β_ς | X < 6.41 (never for g_e ≥ 2) |
| D3, D6-b (and D3, A3) | X < 20 β_ς + 16.55/g_e − S − 3 | X < 29.41 |
| D4-A1, D3 (A1 uncapped as signed) | 3 + X − 3 β_ς > 0.15 (S + 3 β_ς) | X > 1.07 |
| D4-A1, D6-a or D6-b or A3 | always at β_ς = 1 (D6-a − A1 = 3 + X) | always |
| D4-A3 with λ̂, D6-b | identical counts | never |

- As executed (S = 4.462) the three X bounds are 12.54, 6.09 and 29.09.
- With the numerator free in D6-a and D6-b (β_I = β_ς = 1) and paid by D3 at β_I = 1: D3 and D6-a are **equal**.
- **In the cap's terms** (c_R = 72.0 β_R and X = c_R alone, the case most favourable to a difference): D3 and D6-a differ by more
  than 15% only if β_R < 0.18, D6-a and D6-b only if β_R < 0.089, D3 and D6-b only if β_R < 0.41.
- **With a root test on the whole batch (β_R = 1) in all three, D3, D6-a and D6-b are within 15%** at either order:
  totals 82.14, 85.14, 87.62 (K = 24) and 116.47, 119.47, 121.95 (K = 32), n = 3. By the contract's rule they are then
  ties on cost, decided by memory per parameter: D3 and D6-a add none, D6-b adds 2.
- **With the caps as each contract codes them** (D3 K = 32, D6 K = 24, β_R = 1): D3 116.47, D6-a 85.14, D6-b 87.62, so D3
  reads 37% and 33% above the D6 arms. That difference is the cap's order, a parameter of the measurement protocol, not a
  property of the candidate. S4 should compare at one cap rule.
- The cap dominates every capped total: at β_R = 1 the candidates cost 20 to 30 times S. Proposition 6.2 buys the cap
  only where a cheaper certificate cannot show the step is inside; how often that happens per arm is **[open]**, so the
  expected c_R is not a count.

### T4. What changes against the provisional costs (stages 2–4, `theory/inbox/merged/`)
- Unchanged: 3F per base batch; 3F for the per-sequence pass at β_ς = 1; series 72.0F and 106.3F; 2F per sampled
  backward; 4F per CG iteration (tm5's correction of stage 3's 2F stands).
- Stage 4's "the scale is order 1 (O4, 3F)": 3F covers numerator and denominator only when both are read on one set. An
  independent numerator beside a batch denominator costs 3 β_I F more (row 3b).
- Theorem 5.7's c₀. SOAP: (S − 3)/3 = 0.38 (FL1), 0.49 (as executed). A candidate's extra pieces held at fixed read
  sizes add to c₀ at one third of their count. A piece read on the training batch itself (uᵀG_B u, a root test on the
  batch) scales with b: with per-step cost 3Fκb + C₀, ε(b) = Δ₁(b)/(3Fκ(b + C₀/(3Fκ))), so Theorem 5.7 holds with
  c₀ = C₀/(3Fκ) [exact, same proof]; κ = 1 for SOAP. The FL1-to-executed change moves SOAP's b* by 13%, inside the
  factor-2 precision §5 says b* needs: no statement changes.
- **One conclusion changes.** The contract's L12 reads DSCOUT's estimate that D3, D4 and D6 each cost 1.55–1.8× SOAP, so
  differ by at most 1.16×. On S1's counts that range does not hold: from 1.00× (A1 with two halves) and 1.73× (A1 per
  sequence) to about 20–30× for any candidate that pays a root test on the whole batch. The estimate left the cap out.

### T5. Not settled here
The decrease side (S4 needs S5's paired decreases); 1/m̂'s count; the validity of the cheap cap certificates; D4's signed
design form and the coupled gain's cost; how often each arm needs the cap. Cost alone picks no design except between
candidates tied on decrease.

FOLLOW-UP: DERIV -> answered: bs_optimizer/theory/inbox/2026-12-14_0039_propose-next_theory.md

## Totals check (theory fork that did not write the totals, job 20261214-004636_DERIV_followup_b315, HEAD 5162a81)

Verdict: PASS for the merge, with the three corrections C1–C3 below applied to the merged text. No run, no GPU.

Checked and right:
- T2's rows against `theory/THEORY.md` §5.11b (rows 1b, 3, 3b, 5, 8, 9d) and against `bench/s5c_readout.py` L384–404 (D3) and
  L411–450 (D6); the two half-batch sampled backwards and the transport rotation in `bench/d6_onestep.py` L121–134, L206–207.
- T3's four X bounds (FL1 base and as executed), the three β_R bounds, the K = 24 and K = 32 totals at n = 3, and the ratios
  to SOAP at n = 3 (recomputed).
- T4: the c₀ values, the κ form of Theorem 5.7 (same proof), the b* shift, stage 4's L27 and the contract's L12.

Corrections. The totals leave out that a signed contract prices the independent numerator: c_num, a 512-sequence numerator
gradient per step (`active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md` L36), counted as 48.0 F
(`bench/s5c_readout.py` L114), that is β_I = 16 and n = 48 for D3, D6-a and D6-b.
- **C1** (T2, the note on the signed C_i): the signed values agree with the rows only after c_num is left out on both sides.
  The signed C_i are S 4.14; D3 4.14 + 3.0 + 106.3 + c_num; D6-a 10.1 + 72.0 + c_num; D6-b 12.6 + 72.0 + c_num.
- **C2** (T3, caps as coded): n = 3 is β_I = 1, a case of the function and not the contract's price. At the signed c_num the
  totals are D3 161.4, D6-a 130.1, D6-b 132.6, so D3 reads 24% and 22% above the D6 arms (not 37% and 33%). At one common
  cap, or with no cap, D3, D6-a and D6-b are within 10% of each other: at n = 48 they are ties on cost for every cap rule.
- **C3** (T4): "about 20–30×" is at β_I = 1. At the signed c_num with a whole-batch root test it is about 31–40× SOAP.
No pair threshold in T3 (they are bounds on X = n + c_R) and no conclusion of T4 changes.

FOLLOW-UP: DERIV-totals-check -> answered: bs_optimizer/theory/inbox/2026-12-14_0039_propose-next_theory.md
