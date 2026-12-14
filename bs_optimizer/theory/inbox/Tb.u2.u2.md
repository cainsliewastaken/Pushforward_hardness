# Tb.u2.u2: is CE's low relative position of the restricted decrease the loss or the state? A split of Tb.u2's ratio from saved output

Drafted by the theory expert's dispatcher fork (job 20261214-070536_Tb.u2.u2_draft_f061). Opened by `bs_optimizer/records/facts/tb_u2_mse64.json`, difference 1. Decided by derivation and saved output: no run, no code. Unaudited. Muon is a reference point; no ranking. HEAD 253ab394.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state per loss: a stand-in. A Ritz value at degree k is a truncation.

## Restatement
Goal: the highest accuracy per flop, no bar. Tb.u2 found q := ρ50(CE, H)/ρ50(MSE) far below 1 (ρ50 = θ50/θ_max, θ50 the Ritz value that halves the CG iterate's decrease Δ_k). This task asks what in the CE state produces it, the Jacobian or where g lies, and whether the loss or the trajectory does.

## Decision (R-H00)
Next decision: whether this cause gets a crossed run (each saved state on each loss's inputs and output metric), or not.
Precision: yes or no; for q, which factor carries it, to Tb.u2's own factor of about 3.
Effort: small (arithmetic on two saved files; no run).
Result: **no run.** No decision reads the cause: Tb is done at (c) on both losses (`closed/INDEX.md`, row Tb), and no design takes a CG or Krylov iterate as its step (`theory/THEORY.md` §2.8b).

## Needed? (R-H0a–c)
R-H0a theory: partly. An iterate and its Ritz values belong to (operator, right-hand side, count) (`bs_optimizer/theory/THEORY.md:216`). No statement places the spectrum of a network's Jacobian at a state, or g's energy over it.
R-H0b knowledge: partly. DF90 has q and says it isolates no property (`bs_optimizer/knowledge/facts/DF90.md:16`); DF86 has h = ρ50(Hc)/ρ50(H) (`bs_optimizer/knowledge/facts/DF86.md:18`), Hc the CE operator with H replaced by the centring matrix. The split of q into the three factors below is in no fact.
R-H0c closed: not_tried. closed/ has no entry. Tb.u2.u1 (`theory/inbox/Tb.u2.u1.md`, item 6) left this open and named this arithmetic as possible once the MSE solve existed; it exists now. That is the only part added to Tb.u2.u1.

## The premise (R-H0p)
"CE's decrease sits at much smaller Ritz values than MSE's" is a statement about positions relative to each operator's largest Ritz value. In absolute units it holds under H and not under the unit output metric (table: θ50 of Hc against MSE).

## What differs between the two solves
Same architecture and output count (256). The loss enters three ways: the output metric H, the right-hand side g, and the inputs (CE: sequences sampled from the teacher; MSE: uniform tokens; `bench/yardstick_seq.py`, `draw`). The trajectory is θ, itself produced by the loss.

## Derivation
**1. Identity [exact].** With M for the MSE solve,
q = [ρ50(H)/ρ50(Hc)] × [θ50(Hc)/θ50(M)] × [θ_max(M)/θ_max(Hc)] = F1 × F2 × F3.
F1 = 1/h changes only H (same θ, inputs and g). F2 compares the half-decrease points under a unit output metric. F3 compares the operators' largest values only.

**2. What F3 can depend on [exact].** θ_max is a Ritz value of the block operator, so θ_max ≤ λ_max, and λ_max does not contain g. In all the saved solves θ_max is the same from k = 32 to 1000, so it is read as λ_max to the printed digits (a converged reading, not a bound from above). F3 therefore depends on (θ, inputs) under the unit metric, and not on where g lies.

**3. The reading** (post hoc; `$SCRATCH/hn_logs/bso_Tbu2/ce64/results.json` md5 d4ba40c4c0122e867d03bc5526c9bd8b and `mse64/results.json` md5 b6e14ade1fc30ee680b12abcf02032a0; state 150, N = 64, seed 5; 1 seed, preliminary).
θ_max: MSE 20.33 (μ), 5.464 (a); Hc 2170, 58.07. So F3 = 1/106.7 (μ), 1/10.6 (a) at every k.

| group | k | θ50 M | θ50 Hc | θ50 H | F1 = 1/h | F2 | q |
|---|---|---|---|---|---|---|---|
| μ | 64 | 0.114 | 0.223 | 6.46e-4 | 0.95 | 1.96 | 0.0175 |
| μ | 250 | 0.0690 | 0.0642 | 1.87e-4 | 0.96 | 0.93 | 0.0083 |
| μ | 1000 | 0.0666 | 0.0288 | 5.23e-5 | 0.60 | 0.43 | 0.0024 |
| a | 64 | 0.0202 | 0.0268 | 1.06e-4 | 0.28 | 1.33 | 0.035 |
| a | 250 | 0.0204 | 0.0297 | 4.82e-5 | 0.12 | 1.46 | 0.016 |
| a | 1000 | 0.0200 | 0.0284 | 1.94e-5 | 0.049 | 1.42 | 0.0065 |

Over all saved k (32 to 1000): F2 lies in 0.43–3.46 (μ) and 1.33–1.52 (a). For Hc μ, θ50 is the smallest Ritz value at k ≤ 128.

**4. What it says.**
- **Muon group:** q is carried by F3. Under the unit metric the half-decrease points of the two states agree within the factor of about 3 at k = 64 to 250 (F2 = 1.96, 0.93; 0.43 at k = 1000), and the CE state's largest value is 107 times larger. H moves θ50 and θ_max of this block by about the same factor (F1 near 1 at k ≤ 250).
- **Aux group:** two factors of similar size at k = 250, F3 = 1/10.6 (state and inputs) and F1 = 1/8.6 (H). F1 grows to 1/20 at k = 1000 with the H solve unconverged. F2 is above 1, so the half-decrease point under the unit metric does not contribute.
- So of "Jacobian or where g lies": the state-side factor that is below 1 in both groups is F3, a property of the operator and not of g. This does not show that g has no part: F1 and F2 are g-weighted readings, and θ50 moves with k.
- Of "loss or trajectory": H, a direct part of the loss, carries no resolved share for μ (k ≤ 250) and about half of log q for a. **The rest is not separated [open]:** F3 compares two (θ, inputs) pairs, and why λ_max of the CE pair is larger (the trained weights, or CE's input sequences) is not decided.

## Reading rule
- Recorded as exact: items 1 and 2's inequality. Recorded as preliminary, post hoc (1 seed, one state per loss, N = 64): the table, F3, item 4.
- DF86's and DF90's numbers are unchanged. No C1 or C2 row of Tb.u2 is re-read.
- F1–F3 are factors of a reading, not a decomposition of cause: Hc with CE's g is another problem, not the H solve with one property removed.
- `bso_Tbu2/ce1024/results.json` is Tb.u2's own output with no MSE partner yet; no number is taken from it here.
- Revive: Tb.u2.u1's triggers, unchanged: (T1) a design contract uses an iterative (CG or Krylov) or preconditioned solve on a block operator on CE and needs what limits its convergence; (T2) a design contract chooses the output metric of its operator on CE. The first measurement then is the largest Ritz value of that design's block operator on each state with each input distribution (a short solve per cell), which separates θ from the inputs.

## Done means
This note is signed; Tb.u2.u2 closes from the saved output; the knowledge record takes the identity, the table and item 4 beside DF90, with "why the CE pair's λ_max is larger is open". No THEORY.md change. No run, no code.

## Predictions
None: no run; every number above is post hoc.

## Lookups
Theory relied on: §2.8b item 1 and the Ritz-value bound (Rayleigh–Ritz, quoted). Facts: DF86, DF90 (1 seed, preliminary). Saved output: the two files in item 3. Tried before: Tb.u2 (measured q and h), Tb.u2.u1 (split h between the groups; left this open). Movement history: one new split with the MSE solve's absolute values; no repeat of a failed attempt.
