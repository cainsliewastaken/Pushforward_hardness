# D4MSE.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-055229_D4MSE.u1_audit_b40d, HEAD dbbe9abb)
Submission: bs_optimizer/theory/inbox/D4MSE.u1.md, contract_md5 a15de0343dd772c9561d8e52e1419944 (md5sum checked).

QUOTE: bs_optimizer/theory/inbox/D4MSE.u1.md | s_b/c < ½ at k = 150 and 300 and nowhere else, which is where the loss rises.

## RULINGS (BEST_STEP, verbatim; the ones the submission touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ is named a truncation (L5), the reading is one step on the kernel at θ, the k = 150 rise is "left R or unclassified" and no R is claimed (L43), and nothing is claimed about training or the best step.

## First item, R-H0b: PARTLY_MEASURED (PASS)
INDEX.md and ASSETS.md were read by the expert this fork holds; rows added since (DF56 to DF80) were searched at HEAD. Opened: DF80, DF63, DF64, DF67, DF24.
- The run's answer (why the pooled gain at SOAP's scale raises the squared-error loss at k = 150, 300): not in knowledge/. DF80 L38 open (2) records that no scale or spread reading exists for squared error; DF64 and DF67 are cross-entropy only.
- Partly made elsewhere: active/inbox/2026-12-14_D4MSE.m1.md L27-L32 already has s_b/c* of arm A2 (arm A1's direction and gains), which with DF80's c*/c gives s_b/c of A1; theory/inbox/D4MSE.m1.u2.md (same batch) tabulates s_b/c and V of A1 with the same values. Neither has arm A0, the Q and L ratios, the own-scale A0 to A1 values or the cross-entropy comparison. See W1.
- Cross-entropy values: s_b/c, c_u/c, V are DF64's and DF63's; DF64's own-scale A2 column equals item 5's cross-entropy A1 values.
- Products: onestep_mse_r1 (DF80) and dump_u2 (DF67) reused. Nothing new is made.

## Row
- R-H0b+ PASS: recomputed on the login node (CPU) from gain_k{150,300,500,550}.pt of onestep_mse_r1 (md5 a4f2c990, e9ab6fd9, 27545a19, ff16adc4, as stated) and of dump_u2, with eta_star from results.json: the whole squared-error table (s_b/c, c_u/c, V, the Φ₁ change), items 2 to 5 (A0 s_b/c, the Q and L ratios, the cross-entropy values, all own-scale pairs) agree. results.json md5 c0e3bd460338d0a559290c92407219ec matches. The real-loss column equals DF80 L12-L15; the r_lin counts 2 and 56 of 64 equal the log's A1 lines.
- R-H2 PASS: DF80 L38, DF64 L6, DF24 L4-L9 and closed/INDEX.md L20 say what the submission cites them for.
- R-H11 PASS: L3 "1 seed, single problem, 4 states of one trajectory per loss, preliminary".
- R-H12 PASS: run folders and md5s named; the producing commits are DF80's (1a38a5f1 to 6f787701) and DF67's (35595d2). The recompute script is not named (W2).
- R-H14 PASS: a new task from difference 2 of records/facts/d4mse_onestep_s5.json; no move.
- R-H15 PASS: difference 2 (pooled gain against 0.1 on squared error, against cross-entropy and DF24) is explained at order 1 (L40-L41, Premise). The residual (the level of the line optimum in units of SOAP's rate; why V takes its values) is kept open with a pointer (L46); it is recorded as such when the fact is archived.
- R-S1 PASS. R-S2 PASS: item 5 is labelled Φ₁ on D, not the real loss.

## Wording findings (do not block)
- W1: the R-H0b answer and the Lookups do not name active/inbox/2026-12-14_D4MSE.m1.md L27-L32 or theory/inbox/D4MSE.m1.u2.md, which hold s_b/c of A1. Record s_b/c and V once when archiving.
- W2: the CPU recompute has no script (inline or named), and the cross-entropy arrays have no md5: gain_k150/300/500/550.pt of dump_u2 are 9209bf2a, 7572626e, d8490005, 198087c6. The fact says "recompute script outside the repo".
- W3: the Lookups omit the assets reused and the fact to be produced (WORKER_GUIDE §4); "Done means" names two tables and there is one, plus items 3 to 5. Owed on signing: one preliminary fact with the table and items 3 and 5.
- W4: the corollary of Proposition 5.10 starts at THEORY.md L530 at this HEAD, not L518.

VERDICT: pass
