# LSORD rev 1: knowledge audit (knowledge role, dispatcher fork, job 20261214-003545_LSORD_audit_2ec9)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 9983828d5ef33f01e2fbda98682e9263
HEAD: f0220de

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a design choice of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step is read, no end loss.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole); DF24, DF49, DF50, DF54, F19, F21; bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json (CPU read); the diag records of the OH1 v2 run json.
- No fact holds a finite order k >= 2 scale against the order-1 scale at one state, direction and cap. OH1 v2's line and jvp arms log one scale per step on their own trajectories only. So the run is new.
- Products: the MSEgap_B states and pools.pt and the BESTGAIN CE states exist. pools.pt has no ASSETS row (knowledge's own gap, below).
- Held and understated by the contract (W1): onestep.json saves seq_dh_i and seq_dh_ii (1024 per-sequence values), so a paired SE between the order-1 scale and the line optimum does exist. Computed here from those lists (not a fact; one scale batch per state), line optimum minus order-1 scale: u_c 0 (k=60), -0.000196 SE 0.000069 (k=100), -0.000517 SE 0.00034 (k=300), -0.00111 SE 0.00053 (k=500); u1 -0.0288 SE 0.0066 at k=100, the one large resolved gap, which the contract does not quote. On u_c at k=60, 100, 300 the line optimum gains under 18% of the order-1 decrease on that batch.

## Findings

**K1 (must). Held data show the rule reads a cap-set state from line-search placement (R-H0b+, R-H2).**
`line_min` returns the midpoint of its last bracket (bench/oh1.py L672), never `top` itself, while the jvp step is clipped to `top` exactly. In the held data a cap-set state already shows this: MSE k=100, u_c, both arms cap-set, the two etas differ by 1.3e-4 relative (that run's own line search) and the paired difference reads 2.8 SE. The paired SE shrinks with the step difference, so any nonzero difference of placement is "resolved". In the contract's harness a cap-set state (MSE k=60 and k=100 for u_c) can then read D <= -2 SE and veto "raise", or with equal steps satisfy both "raise" and "keep". The fact recorded would be about the search, not the order.
Fix: set eta_k = top when the search ends at the cap, and give same-step batches Delta_k - Delta_1 = 0 (the theory note's M1 asks the same).

**K2 (must). The CE contrast would be recorded as an order contrast and is not one (R-H2).**
On CE the jvp step minimises the Gauss-Newton quadratic (bench/oh1.py L1039-L1045), while the line arm minimises the exact softmax cross-entropy of the truncated outputs (`batch_loss_grid`, L624-L629). Order and loss model change together; the contract counts two differences and this is not one of them.
Fix: add the line search at k=1 on CE (no new series) and decide the order against it (the theory note's M2 asks the same).

## Wording (non-blocking)
W1. R-H0b knowledge: correct "no paired SE between the two"; cite the saved per-sequence lists, the u1 k=100 gap and the headroom above. At k=100 the two u_c values are not equal (-2.55745 against -2.55765).
W2. "pools.pt (ASSETS; DF24)": neither names pools.pt; cite the folder.

## Row
R-H2: FAIL (K1, K2).
R-H11: PASS. Seed 5 only, labelled preliminary; states are OH1 v4 trajectories, labelled a stand-in for R23's arms.
R-H12: PASS. DF24, DF49, DF50, F19, F21 numbers and the onestep.json values match; code commit 8b899a1 named; delta_2, delta_4, delta_8 recomputed from 3.88, 4.58, FL1 and Proposition 5.13a.
R-H14: PASS. First contract for R23 (a).
R-H15: PASS. No new optimizer difference. The R23 bullet of knowledge/SUMMARY.md becomes COVERED: LSORD for part (a) on approval; part (b) stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. The reading is limited to one step, and R23 (b) is stated as not covered.
R-H0p on this row: PASS. No order is called the best step and no reference is a bar.

## Owed by knowledge
OWED: add an ASSETS row for pools.pt of MSEgap_B and the per-sequence lists in onestep.json | knowledge | none
After approval: an ASSETS planned row for $SCRATCH/hn_logs/bso_LSORD/.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | no paired SE between the two, no finite order k ≥ 2, only the pool cap, MSE only.
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | or all batches give identical scales (cap-set) with δ > 0.
QUOTE: bs_optimizer/bench/oh1.py | eta = 0.5 * (lo + hi) if min(v) < 0 else 0.0
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (K1, K2)
