# Tb.u2.u3: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-120833_Tb.u2.u3_audit_13fd, HEAD b131b43b)
Contract: bs_optimizer/theory/inbox/Tb.u2.u3.md, contract_md5 3ba21d6ec3f97f648317eba24448ff0e (md5sum checked). Not the author. Knowledge row only.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract L6-L7)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state, named as such; nothing about the best step, R, training or end loss.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u3.md
DECISION: whether the dependence of the block-restricted order-1 decrease on N gets a test of its own; answer "no test"

## R-H0b (first): PASS
- INDEX and ASSETS read. Matches: DF86 (N = 64), DF104 (N = 1024; its L20 gives 8.14x / 6.36x and records the sample-size part as open), DF28 and DF70 (the rays' real-loss readings at the two sizes), DF90 (MSE, N = 64). No fact or planned row answers why. No planned product duplicates anything: the task runs nothing.
- ASSETS rows bso_Tbu2/ce64 and ce1024 (L325, L327): no saved vectors, so "no vector was saved" holds.
- Made since the draft, no fact yet: tb_u2_mse1024 (node/tb_u2_mse1024.log, md5 a1c1081e, commit b480f928 at start; scored in Tb.u2_theory.md). It holds the same N = 64 against N = 1024 comparison on MSE. See K1.

## Row
- R-H0b+ N/A: no estimator designed or run.
- R-H0p PASS: two order-1 problems, not one at two precisions; Delta_k is not a loss decrease; Hc is not a step.
- R-H2 PASS: all 16 table ratios recomputed from node/tb_u2_ce64.log and tb_u2_ce1024.log, they agree; so do residuals, Delta lower bounds 8.70 / 8.50 / 0.792 / 1.057, B 116 / 258, theta_max, the theta50 ratios 2.53 / 1.04 and the rho50 ratios 2.55 / 1.10. No estimate is called the quantity.
- R-H11 PASS: 1 seed, one state, preliminary, post hoc (L40, L56); seed 31001 at both sizes and nesting not shown (L38).
- R-H12 PASS: logs and run folders named; commits are in the cited facts (DF86 2e92ddc, DF104 b0ae430e). See K3.
- R-H14 PASS: a new question on saved output; the cause stays recorded open with a revive trigger (L58).
- R-H15 N/A: Muon only; no other optimizer's restricted-operator spectrum is measured, so no optimizer difference arises.
- R-S1 PASS. R-S2 PASS with K2.
- What current optimizers do / can it improve: a reading of published Muon's state; no design takes a CG iterate as its step (L18), and nothing here is a ranking.
ROW: PASS

## Not blocking (for the merge)
- K1: MSE pair, block-restricted arm H, Delta(N = 64)/Delta(N = 1024) at k = 32 / 64 / 128 / 250 (arithmetic on node/tb_u2_mse64.log and tb_u2_mse1024.log; 1 seed, one state, preliminary, post hoc): mu 1.78 / 1.81 / 1.85 / 1.87, a 1.57 / 1.58 / 1.58 / 1.59. Relative residuals at k = 250: 0.0147 / 0.0083 (N = 64), 0.0068 / 0.0033 (N = 1024). Same sign as items 1-2, near-converged iterates, ratio nearly flat in k. It is another loss on another trajectory, so it does not give the CE factor or its cause and does not change "no test". The knowledge record of item 3 should carry it beside the CE table.
- K2: L50 "the fall with N does not come from the count": record as a reading on the saved iterates (the ratio is still 3.40 at k = 250), not a statement about the converged values.
- K3: the fact submission of item 3 should name the commits and log md5s: ce64 2e92ddc (md5 3dbc3164), ce1024 b0ae430e (md5 87a8fe1f).
- K4: L53 "at capped scales" does not hold for DF28's r_a, which is not cap-set (DF28 L12). The reason for not reading the rays (different D sizes, F sets and A sets, unpaired) stands.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u3.md | It needs each iterate's value on sequences that did not build it

DECISION: Tb.u2.u3 knowledge row PASS

DECISION: Tb.u2.u3 closes from saved output with no run; audit row PASS
