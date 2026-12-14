# E9R.u1.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-115424_E9R.u1.u1_audit_42a3, job HEAD 82aaf67f, read at b480f928)
Contract: bs_optimizer/theory/inbox/E9R.u1.u1.md, contract_md5 ca35bea0b61e5897fc6d8ca343b469f9 (md5sum checked). Labels: 1 seed, CE, two states, preliminary.

VERDICT: BLOCK (one must finding; four non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u1.md | - **Result:** end state **(b) several factors: Γ, C_n**, under E9R.u1's rule.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: arithmetic on stored factors; no statement about training.

## First item, R-H0b: FAIL at the current HEAD (the answer "partly" was right when drafted, 11:53:16)
INDEX.md and ASSETS.md read whole by the expert this fork holds; DF103, DF66 and the DF103 asset rows (ASSETS.md:386) checked. DF103 holds every factor and no end state. But the same product is now planned by another contract: E9R.u1 revision 1 (commit f8447f7f, 11:55:56; md5 c8a1ba696a591cffafefd4a74ee1b36e) reads end state (b), Γ and C_n, from the same results.json by the same rule. Two contracts needing one product share one run or read; this note states nothing the parent lacks that changes the answer.

## Checks on the numbers (all agree)
- Recomputed from results.json (md5 6c7acfd83152a963d9eddbad10efc323; login-node CPU, python -I, seconds; script not kept): Δ 0.5967, 0.6017; the ten δ; δ/Δ ranges; e^δ for Γ 1.58, 1.53; ln(C_n/C_g) −0.050, +0.098; η within [−0.0217, +0.0212] and [−0.0694, +0.0649].
- V2 residuals 0.00198, 0.00204 (log.txt L28, L64); Muon 1.06e-07, 9.44e-08. DF66's shares of the saved m agree as stated.
- The set C = {Γ, C_n} holds at both states across the η range; λ at θ_150 only.

## Row
- R-H0p PASS: an identity on measured series; post hoc and not blind, both stated; no theory object is a choice.
- R-H0b+ N/A. R-H2 PASS: factors from the run's own gradients; the failed check stated with its bound.
- R-H11 PASS: 1 seed, two states, one block group, one problem, preliminary.
- R-H12: run folder and md5 named, numbers reproduce (finding 2).
- R-H14 PASS: new task; no move.
- R-H15: finding 4.
- R-S1 PASS. R-S2 PASS: "Γ is measured, not explained" and the no-intervention limit are stated.

## Findings
1. (must) Repeat of a planned record: exactly one of E9R.u1 revision 1 and this note carries the end state and the DF103 update (L65-L66). Minimal fix, no run: if revision 1 passes, this note becomes "covered by E9R.u1 revision 1"; if revision 1 is blocked on reading the end state there, re-submit this note saying so. Same block as the active audit (R-H5).
2. (non-must, wording) Name the commit of the run that wrote results.json (b0ae430e) and say the table's script is not saved.
3. (non-must, wording) L59: "not measured" is out of date against the parent's revision 1 (L68), which reads from replay_soap.pt the sum against the replay's own memory (0.00203, 0.00209) and that memory against the saved m (0.00022, 0.00021). Those bear on E9R.u1.u2.
4. (non-must) "Why Γ is about 1.5 times larger on SOAP's trajectory" is an unexplained difference between the two optimizers; L58 opens no task. It needs a bullet in knowledge/SUMMARY.md with a cover or a request, by whichever contract carries the end state.

## Owed in the knowledge directory (not contract findings)
- DF103's open item (1) and the SUMMARY.md bullet at L81 ("no factor is named") change once the carrying contract is signed; the bullet then records Γ as the open difference (finding 4).
