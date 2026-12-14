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

# E9R.u1.u1: knowledge audit of the revision (dispatcher fork of the knowledge expert, job 20261214-120833_E9R.u1.u1_audit_24b4, job HEAD b131b43b)
Contract: bs_optimizer/theory/inbox/E9R.u1.u1.md, contract_md5 a465294b8cad2fec275bbec6c3c66f80 (md5sum checked). Labels: 1 seed, CE, two states, preliminary.

VERDICT: BLOCK (one must finding; two non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u1.md | Signed; the task closes as covered by E9R.u1. Difference 1 of `records/facts/e9ru1_mem.json` is answered there.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: nothing is claimed about either.

## First item, R-H0b: PASS
"Measured" is right: DF103 has every factor and E9R.u1 revision 1 (L79) reads end state (b) from the same results.json (md5 6c7acfd83152a963d9eddbad10efc323, checked). The note makes and remakes nothing. My earlier finding 1 (two contracts carrying one read) is fixed; findings 2 and 3 go with the withdrawn table.

## Row
- R-H0p PASS: no theory object is a choice. R-H0b+ N/A. R-H2 N/A: no estimate made.
- L25, L70 of the parent: ln(0.10203/0.102026) and ln(0.0315278/0.031550) are under 0.001 in size. PASS.
- R-H11 PASS: 1 seed, two states, preliminary.
- R-H12 FAIL: finding 1 (a record named that does not exist).
- R-H14 PASS: no move. R-H15 FAIL: finding 1.
- R-S1 PASS. R-S2 PASS.

## Findings
1. (must) L30 says the open gap (what sets Γ, and C_n against C_g) is filed as active/inbox/2026-12-14_1205_theory_why-task-request-E9R.u1-gamma.md. No such file exists, and no other active/inbox file asks the question (grep). The one request on the SUMMARY.md L81 bullet (2026-12-14_0255, the share difference) is what end state (b) answers in part; it does not ask what sets Γ. So the difference left after (b) has no cover or request, and the note says it has one. Minimal fix, no run: name a request file that exists, or say the request is not filed, state the question, facts (DF103) and revive triggers, and have it filed by a job that may write active/inbox.
2. (non-must, wording) L30 cites triggers "T1, T2" that this revision no longer defines (they are in the draft, commit 04e7bfa3).
3. (non-must, wording) L27 is out of date: the knowledge and closed audits of E9R.u1 revision 1 have passed (records/pipeline/E9R.u1/audit_*_c8a1ba69.json).

## Owed in the knowledge directory (not contract findings)
- DF103's open item (1) and the SUMMARY.md L81 bullet ("no factor is named") are updated when end state (b) is recorded: Γ, and C_n against C_g, become the open difference and the bullet ends REQUESTED or COVERED on a file or task that exists.

# E9R.u1.u1: knowledge audit of revision 2 (dispatcher fork of the knowledge expert, job 20261214-123222_E9R.u1.u1_audit_eef2, job HEAD 2e738cc1, read at c89d9a23)
Contract: bs_optimizer/theory/inbox/E9R.u1.u1.md, contract_md5 b60a029aaa2f9bcec17a284b6056aac4 (md5sum checked). Labels: 1 seed, CE, two states, preliminary.

VERDICT: PASS (no must finding; two non-must)

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u1.md | Signed; the task closes as covered by E9R.u1. Difference 1 of `records/facts/e9ru1_mem.json` is answered there.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: nothing is claimed about either.

## First item, R-H0b: PASS
DF103 has every factor and E9R.u1 revision 1 (md5 c8a1ba696a591cffafefd4a74ee1b36e, checked) reads end state (b), Γ and C_n, from them. The note makes and remakes nothing. INDEX.md and ASSETS.md held whole by the expert this fork comes from.

## Delta against revision a465294b (commit 0fd2a8cb), then the whole note
- Finding 1 of the last round is fixed: no record that does not exist is named; the gap is stated as not filed, with its question, facts (DF103), why unexplained and both triggers. Findings 2 (T1, T2 defined) and 3 (audits reported passed; records/pipeline/E9R.u1/audit_{active,closed,knowledge}_c8a1ba69.json read, all pass) are fixed.
- The request now exists: active/inbox/2026-12-14_1205_theory_why-task-request-E9R.u1-gamma.md (commit 5420fe53), answered by active "not now" with "TRIGGER: task DERIV state DONE" (T1); T2 kept in prose. The difference has its cover or request.

## Row
- R-H0p PASS: no theory object is a choice. R-H0b+ N/A. R-H2 N/A: no estimate made.
- R-H11 PASS: 1 seed, two states, preliminary. R-H12 PASS: every record named exists. R-H14 PASS: no move.
- R-H15 PASS for the contract; see owed items. R-S1 PASS. R-S2 PASS.

## Findings
1. (non-must, wording) "Not filed" (section "The open gap") was true of the revision; the file has since been written and answered (commit 5420fe53).
2. (non-must, wording) "Until that file exists, the gap has no cover" is likewise past; apply with the next revision, if any.

## Owed in the knowledge directory (not contract findings)
- DF103's open item (1) and the SUMMARY.md share-difference bullet (L82, "no factor is named") have to carry end state (b): Γ and C_n, with SOAP's Verification 2 changed after the run. What sets Γ, and C_n against C_g, is then the open difference, requested by the 1205 file above (not taken now, trigger DERIV done).
