# P12141142ac: knowledge audit of the draft (dispatcher fork of the knowledge expert, job 20261214-115709_P12141142ac_audit_7a8d, HEAD 99422f7b)
Contract: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md, contract_md5 79e05d0f10b66fda9998ff539bcb5d4c (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding)

QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | ln θ of the body block (below) is split exactly into three log ratios between the two runs.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: nothing is stepped; G_D is used as an operator read per state and no series result is claimed. The "half of the total" criterion is disclosed as chosen and reads factors, not a step.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: per state only.

## R-H0b (first item): PARTLY_MEASURED, PASS
- Searched: knowledge/INDEX.md and ASSETS.md, the DF facts after DF55, DF68, DF92, DF99, F15, the q1.r1 sibling contracts, their debug folders and q1r1 node logs under $SCRATCH/hn_logs.
- Measured already: theta_max of G_D at the six states (DF92's saved results.json; reused and cited). DF104/DF90 give theta_max for output-weighted and unweighted block solves at a Muon state: other optimizer, loss or operator. theory/inbox/q1.r1.u2.u3.md splits kappa into a theta_max term and a b term, not theta_max itself.
- Not measured: no fact or asset splits theta_max, holds its eigenvector, or records LayerNorm scales, head norm or weight norms at these states. No other pending contract found that does (q1.r1.u2.u2 solves with the saved b; q1.r1.u3.m1 reads the displacement).
- Products reused: q1.r1 seed 6 states (ASSETS.md row, DF68), DF92's results.json. Left: one fact, one run row, results.json.

## Row
- R-H0p PASS: G_D is used as an operator read per state; no theory object is made a design choice; predictions are labelled judgement.
- R-H0b+ PASS: Verification 2 compares the new theta_max with DF92's to 1e-3 at every state.
- R-H2 PASS: theta_max, L_D recomputed from results.json (md5 9d69a6b9d1ea4b6f232466de145a8757, checked): failing 2.476e5 / 9.899e4 / 8.716e4 with L_D 120.2 / 113.9 / 100.8, fine 56.74 / 83.32 / 126.7 with 116.7 / 81.5 / 38.1. DF92.md:21 and F15.md:9 say what the contract cites. See finding 1 on what the split is of.
- R-H11 PASS: 1 seed, preliminary, per state only.
- R-H12 PASS: run folder, md5-pinned inputs; STATE_MD5 in bench/q1r1u2_cg.py holds the six states.
- R-H14 N/A: no move.
- R-H15 N/A for optimizers (rate against rate of published SOAP); the difference is request R25 and this task covers (a). On archiving the DF92 bullet gets COVERED: P12141142ac.
- R-S1 reported (finding 2). R-S2 reported (finding 1).

## Findings (all non-must)
1. The split is of theta_b, not theta_max. The contract shows theta_b carries theta_max in the failing run only. In the fine run theta_max - 49 <= theta_b leaves theta_b as low as 7.7 (call 22), 34 (52), 78 (97), so Delta can exceed ln(theta_max ratio) by up to about 2.0 / 0.9 / 0.5. The fact should give theta_b/theta_max per run and call and name the split as the body block's.
2. The factor names R and K collide with the region R and with kernel / batch-count K; the fact should write them out (read-out gain, singularity factor).
3. The fact carries [truncation: order 1 Gauss-Newton G_D on D, 1024 sequences, seed 43006]; the Labels line omits it.
4. Saving the top eigenvector v (body block and whole G_D) with results.json would let a follow-up reuse it instead of redoing Lanczos.
