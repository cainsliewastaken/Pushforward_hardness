
## Active audit, job 20261214-114838_Tb.u1.u1.u2.u1_audit_5afc (md5 5e78c616736e23fb6d1fcb9293020414, HEAD 4d0ece5e)

RULINGS (best_step/BEST_STEP.md, verbatim): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (L21) "Anything about more than one step or about the final loss." (L191)

Row
R-H00: PASS. The decision (run, change of a scale rule, or neither) is named; arithmetic on saved output; no run.
- R-H0a-c: PASS. THEORY.md L722 and L731, DF102 L18, L25-L26 and the Tb row of closed/INDEX.md say what the draft cites.
- R-H5: PASS. Not a repeat: Tb.u1.u1.u2 read MSE only; no record holds the joint multiplier's range.
- R-H6: PASS. No design or constant is adopted. The 5 % is Tb.u1's bar (tbu1 contract L14, L44), disclosed.
- R-H8, R-H10, R-H13: N/A (no run). R-H14: PASS. R-S3: PASS.
- R-S2: FAIL, soft (finding 2).

Checked (login node, CPU, stdout only; nothing changed)
- md5 of the contract; results.json (3c309935) and tbu1_ce.log (6a09b5db) match.
- Every table entry reproduces from DF102 and DF85 with the three identities; so do 0.945 / 0.858, q^2, zq and reading 4's predictions and F readings. Triggers agree with THEORY.md L730.
- Order-1 loss from D* at CE 500, aux re-optimised, as a fraction of D* (joint s_mu 0.393): s_mu = 0.920: 4.8 %; 0.976: 5.8 %; 0.989: 6.1 %; 1: 6.3 %. At the common 0.565: 0.5 %.
- Paired SEs from tensors/F_seq_losses_k{150,500}.pt (2048 sequences; script outside the repo). dec(d) - dec(d_a): -6.896e-3 se 4.72e-4 (150), -6.018e-4 se 1.19e-4 (500). dec(d) - dec(d_mu): -2.817e-2 se 1.63e-3, -5.365e-4 se 3.69e-4. Taking c_mumu from A, a_mu - c_mua read on F is -5.6e-4 +- 4.7e-4 (150) and -1.8e-4 +- 1.2e-4 (500); on A it is -1.1e-3 and -1.9e-4.

Findings
1. MUST. theory/inbox reading 3, last two sentences: "'0.42 against MSE's value near 1' is not a difference that one step's loss resolves at the 5 % level" contradicts the draft's own range (-0.15 to 0.93). CE 150's 0.99, MSE 500's 0.976 and the value 1 are all outside it (5.8 to 6.3 % below D*); only MSE 150's 0.920 is inside (4.8 %). Overlap of two ranges shows that a common value exists, not that the two joint values are not separated. The gain of 0.005 is about the common 0.565, not about 1, so it does not "say the same". The sentence also sets the factor-scaled 0.42 against ranges in order-1 units (centre 0.39). Fix, minimal: state what is true (one common value, 0.54 to 0.93, is within 5 % at both CE states; at CE 500 a multiplier near 1 costs about 6 % of D*, so it is separated from 0.39 only at about the bar itself) in order-1 units, and carry that wording into the THEORY.md and knowledge records.
2. Not must (no decision reads it). Reading 1 states the sign of s_mu|a (below 0) without its error, which is the precision the Decision asks for. The point values are below 0 on A and on F, but on F only by about 1.2 se (150) and 1.5 se (500) (above). Below 1/2 is clear (about 15 and 5 se). Say "point value below 0, sign not resolved at 2 se", and replace "no SE of the difference is saved" in reading 4 by the paired values: they can be computed from the saved per-sequence losses.
3. Not must. Reading rule: "with the flat range stated" adds a requirement on later designs that rests on the 5 % reporting bar and on no theory statement. Drop it, or call it a reporting habit.

Verdict: BLOCK (finding 1). The decision "neither: no run" is sound and does not change with the fix.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md | is not a difference that one step's loss resolves at the 5 % level
