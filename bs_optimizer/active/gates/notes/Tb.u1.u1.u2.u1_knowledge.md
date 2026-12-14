# Tb.u1.u1.u2.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-114838_Tb.u1.u1.u2.u1_audit_f2be, HEAD 4d0ece5e)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md, contract_md5 5e78c616736e23fb6d1fcb9293020414 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (BEST_STEP, the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (L21) Obeyed: the multipliers are marked order 1, R dropped; no input constant in a step.
- "Anything about more than one step or about the final loss." (L191, §8) Obeyed: the link to the end-loss rates is left with R8; no run.

## First item, R-H0b: nothing needs to be run or made (PASS)
INDEX.md and ASSETS.md read for the same quantities: CE one-step parts DF70, DF76, DF84, DF102; MSE DF71, DF85. DF102 already holds the conditional and joint multipliers (L25-L26) and says the CE 500 one-step loss hardly separates two scales from one common multiplier; no fact holds the within-5 % range, which is new arithmetic on DF102 and DF85. Products: none new. Existing and not used by the draft: the per-sequence F losses of tbu1_ce (ASSETS.md, DF102 row: tensors/F_seq_losses at k150 and k500).

## Numbers checked
- Every table entry and 0.945 / 0.858, q^2 = 2.40, reading 4's predictions recomputed from DF102 and DF85 values (login node, CPU, stdout only): all reproduce.
- DF102 L18, L25, L26 say what is cited; results.json md5 3c309935 and tbu1_ce.log md5 6a09b5db match.
- Paired over the 2048 saved F sequences: dec(d) - dec(d_mu) = -2.817e-2 se 1.63e-3 (150), -5.36e-4 se 3.69e-4 (500); dec(d) - dec(d_a) = -6.90e-3 se 4.72e-4 (150), -6.02e-4 se 1.19e-4 (500).

## Row
- R-H0b+: N/A, nothing is estimated in a design.
- R-H2: PASS. Order-1 quantities labelled; no estimate read as R.
- R-H11: PASS. Seed 5, two states, one step, preliminary, stated (finding 2 on the batch).
- R-H12: PASS. Numbers trace to DF102 and DF85, log and results.json md5; commits are in those facts.
- R-H14: PASS. First contract on this difference; no move, no run.
- R-H15: PASS. The CE part of the difference in records/facts/tbu1_ce.json is read here; the end-loss part stays with R8 (SUMMARY.md, requested).
- R-S1: PASS. R-S2: FAIL (finding 1).

## Findings
1. MUST. Reading 3, last two sentences. "'0.42 against MSE's value near 1' is not a difference that one step's loss resolves at the 5 % level" does not follow from the draft's own range and is false for two of the three near-1 values: at CE 500, with the aux part re-optimised, order-1 loss below D* as a fraction of D* is 4.8 % at 0.920, 5.8 % at 0.976, 6.1 % at 0.989, 6.3 % at 1. Ranges that overlap show a common value, not that the two joint values are within 5 %. The CE 500 gain of 0.005 is about the common multiplier 0.565 (0.5 % below D*), not about 1, so it does not "say the same"; DF102 L26 says "common multiplier" only. State instead: a common multiplier in 0.54 to 0.93 is within 5 % at both CE states; at CE 500 a multiplier near 1 costs about 6 % of D*, at the edge of the bar. Keep order-1 units (0.39, not the factor-scaled 0.42). Carry that wording to THEORY.md and the knowledge record.
2. Not must. The multipliers are those of one batch's call (the run's pool batch). DF84: at state 150 the pool batch's aux sign holds over 64 fresh batches but its size is above the mean (0.0282 against 0.0187); at state 500 the sign is stated for the pool batch only (share positive 0.609). DF76 and Proposition 5.12c say "one batch"; the draft's Scope and its knowledge table should say it too.
3. Not must. Reading 4: "no SE of the difference is saved" holds for results.json only; the paired values above come from the saved per-sequence losses. The conclusion (aux multiplier at CE 500 against 1/2 not resolved) stands. Reading 1's "below 0" is a point value: on F, with c_mumu taken from A, a_mu - c_mua is -5.6e-4 se 4.7e-4 (150) and -1.8e-4 se 1.2e-4 (500).

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md | is not a difference that one step's loss resolves at the 5 % level
QUOTE: bs_optimizer/knowledge/facts/DF102.md | At 500 the order-1 gain of two scales is 0.005, so the one-step loss hardly separates this from one common multiplier.

## Verdict
VERDICT: BLOCK (finding 1). The decision "neither: no run" is sound and does not change with the fix.

# Delta audit: revised contract (dispatcher fork of the knowledge expert, job 20261214-120833_Tb.u1.u1.u2.u1_audit_86f3, job HEAD b131b43b)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md, contract_md5 54ae6c6362b52f857c735ebc97768a24 (md5sum checked). Not the author.

## RULINGS (BEST_STEP, the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (L21) Obeyed: reading 3 is marked order 1, no real-line factor.
- "Anything about more than one step or about the final loss." (L191, §8) Obeyed: the end-loss link stays with R8.

## First item, R-H0b: nothing needs to be run or made (PASS)
Unchanged from the first audit: DF102 and DF85 hold the inputs; no fact holds the within-5 % range; no new product.

## Checked (login node, CPU, stdout only)
- Diff ebd8b8bb to 0bc1eb27: two line citations, the triggers citation, reading 3, the Done means sentence. Table and other readings unchanged, so the first audit's recompute stands.
- The THEORY.md citations (L724, L733, L732) point at the cited items at 0bc1eb27; a later theory commit moved them by one line (wording only).
- First audit's finding 1 (MUST) is fixed. From DF102's raw a, c, c_mua at CE 500, aux re-optimised, order-1 loss below D* as a fraction of D*: 4.74 % at 0.920, 5.81 % at 0.976, 6.07 % at 0.989, 6.29 % at 1, 0.51 % at 0.565; range -0.149 to 0.934.

## Row
R-H0b+ N/A. R-H2 PASS. R-H11 PASS (finding 2). R-H12 PASS. R-H14 PASS. R-H15 PASS. R-S1 PASS. R-S2 PASS (finding 1 is wording).

## Findings (none must)
1. Reading 3 (L44) calls 0.565 "the CE 500 common multiplier". In DF102 that term means one scale on both parts, and in that sense 0.565 is not within 5 % of D* at CE 150 (about 18 % below). The range is for the Muon part's multiplier with the aux part re-optimised. The knowledge record will say: one Muon-part value used at both states, the aux part re-optimised at each; not one scale for both parts.
2. Still open from the first audit: the multipliers are those of one batch's call (DF84); Scope and the knowledge record should say one batch per state.
3. Still open from the first audit: reading 4 says no SE of the difference is saved; it follows from the saved per-sequence F losses (dec(d) - dec(d_mu) at 500: -5.36e-4 se 3.69e-4). The conclusion stands.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md | a common Muon multiplier in 0.54–0.93 is within 5 % of D* at both CE states, and a multiplier near 1 costs about 6 % of D* at CE 500
QUOTE: bs_optimizer/knowledge/facts/DF102.md | At 500 the order-1 gain of two scales is 0.005, so the one-step loss hardly separates this from one common multiplier.

## Verdict
VERDICT: PASS. The decision "neither: no run" is sound.
