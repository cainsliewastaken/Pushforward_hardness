# Tb.u6: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-033641_Tb.u6_audit_3445, HEAD 161986a)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 1f7fc922292bb2e08dc0ddbe89295029 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the tuned rate's end loss is left unexplained; one-step readings are read as one-step readings; nothing is claimed about which rate ends lower.

## First item, R-H0b: no run or product is asked for; no fact reads Muon's aux-rate end loss from a one-step quantity (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds; rows DF56-DF70 re-read at HEAD. Opened: records/facts/tb_ce.json (difference 3, as the contract states it), MF3, DF70, DF65, F17 (head), theory/inbox/Tb.u4.md, R8 request.
- Measured: end losses against the aux rate (MF3, 3 seeds); one-step parts at the tuned pair, CE states 150/500 (DF70, 1 seed). Tb.u1 and tb_ce_k300 have no run in done.txt.
- Saved and not named: the per-rate held-out trajectories of MF3's aux grid (bso_P6_muon/auxcheck_ce, auxgrid_ce json). They show when rates separate, not why; the decision does not need them.
- Sibling Tb.u4 (difference 5 of the quarantined record) has the same decision, triggers and dec(d) - dec(d_mu) numbers. Tb.u6 is the one the committed record opens.

## Row
- R-H0p PASS: the one-step multiplier and the initial rate of a 600-step run are kept apart; no claim on the best step, R or training; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: line readings named; the root-test estimate labelled; no stand-in taken for a theory object.
- R-H11 PASS with W1: labels present in Needed? and What follows; F17's seed count is wrong.
- R-H12 PASS with W2: facts by id and line. Cited fact lines checked: MF3 L1, DF70 L10-L12, L19, L30; theory L157-L159, L512-L515, L848; BEST_STEP L191; INDEX L31; Tb.u4 L30, L37-L42.
- R-H14 PASS: a deferral with revive triggers, no new attempt.
- R-H15 PASS with W3: the difference is recorded and stays requested through R8; F17 is not transferred to Muon.
- R-S1 PASS. R-S2 PASS apart from W1.

## Findings (none blocks: no number here changes the deferral)
- W1 (What follows, L37): "F17 ... 3 seeds" is wrong: two admissible seeds (5, 7), seed 6 not admissible. knowledge/CONVENTIONS.md L19 says F14-F17 have three, which is wrong for F17 (knowledge's own page to correct).
- W2 (item 1, L30): 1.359131e-04 - 6.723992e-04 = -5.3649e-04, so -5.365e-4, not -5.366e-4. Label this reading preliminary (1 seed) where it is stated.
- W3 (Reading rule): R8 as filed asks why the aux rate dominates lr_M, not why the rate best over training is not the one-step best (difference 3 of tb_ce.json). knowledge/SUMMARY.md's R8 bullet should name this second question (knowledge's page), or it is carried only by this note.
- W4 (T4): Tb.u1's contract prints a_a, c_mua, c_aa but asks no one to form s*_{a|mu}, so T4 has no carrier. An OWED line naming the Tb.u1 scorer would keep it from being lost.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Result: **no new test.** It stays where it is (rule below).
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**

## Revision audit, md5 06e2f92b (dispatcher fork of the knowledge expert, job 20261214-034510_Tb.u6_audit_a4b0, HEAD 458866a)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 06e2f92b56e8cc94e4c580fbdb41369a (md5sum checked). Not the author. No signature line: the verdict goes in the job's record. It now asks for one run (tbu6_ce), so the whole contract is read again, not only the diff.

DECISION: whether a new test of the gap between the tuned aux rate and the one-step best is opened now, or it stays with R8's end-loss part and the open P6_aux WHY held by Tb

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: the run reads one step at two states; no end-loss value or cause is read from it.

First item, R-H0b: not measured; the run is needed (PASS). INDEX.md and ASSETS.md as held by this fork, DF65-DF70 rows re-read at HEAD. No fact reads published Muon's step on a second batch: DF28, DF65 and DF70 use the pool batch; DF43 and F4 read published SOAP. No made asset holds Muon's optimizer state (the Tb replay tensors are weights only; D1's replay folders hold no saved state), so the replay to call 501 is needed. Seed 31111 is used by no other file here. Reused and correctly cited: MF3, DF70, the Tb CE replay tensors, F (seed 31002).

Row:
- R-H0p PASS: Delta(k) is a mean over batches of a one-step F loss difference, stated as such; F called a stand-in; Muon a reference, no ranking, no bar.
- R-H0b+ PASS: the pool batch's mean of z is checked against DF70. Recomputed from bso_Tb/ce/s150 and s500 results.json: 0.028168348930 and 5.3648604588e-4, within 1e-8 of the contract's targets.
- R-H2 PASS: rho-hat labelled a root-test estimate; no stand-in taken for a theory object.
- R-H11 PASS: 1 seed, 2 states, one step, preliminary. F17 now reads 2 admissible seeds.
- R-H12 PASS with W1: facts cited by id and line (theory L157, L512, L848 at d764b30 checked; L848 is L854 at HEAD).
- R-H14 PASS: a new test that reads a cause none of Tb, Tb.u1, Tb.u4 reads.
- R-H15 PASS with W3.
- R-S1 PASS. R-S2 PASS.

Findings (none blocks; no number or decision changes):
- W1: Lookups lists no facts or assets the run will produce, and the test names no output folder (WORKER_GUIDE section 4). Name the folder and save the per-batch per-sequence z (64 x 2048 per state), so a later read of the same population needs no second run.
- W2: bso_Tb/ce/s150 and s500 tensors/F_seq_losses_s1.pt (ASSETS.md, tb_ce row) already hold the pool batch's per-sequence losses (theta, d, mu, a). Name it under Assets reused: the pool-batch check can be made per sequence, and the pool value's SE over sequences ("at state 500 it is not shown resolved") can be read from it without a run.
- W3: knowledge's own page: the R8 bullet of knowledge/SUMMARY.md asks only why the aux rate dominates; difference 3 of records/facts/tb_ce.json (the rate best over training is not the one-step line optimum) is not named there.
- Note: tb_mse has run (done.txt, TB OK) and has no fact yet; it changes T1's wording only ("after ... the MSE full run") once that fact is read.

OWED: name difference 3 of records/facts/tb_ce.json in an Unexplained-differences bullet of knowledge/SUMMARY.md, covered by Tb.u6 | knowledge | none

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | DF70 has one batch per state.
QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Assets reused: the Tb CE replay tensors, `tb_split`'s F set and per-sequence loss.
QUOTE: bs_optimizer/knowledge/SUMMARY.md | Why Muon's end loss depends far more on its auxiliary Adam rate than on lr_M: no task explains it; P6 only measured it [MF3].

VERDICT: PASS

## Revision audit, md5 369c2e2e (dispatcher fork of the knowledge expert, job 20261214-035545_Tb.u6_audit_a78a, HEAD c3f91c2)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md, contract_md5 369c2e2e74316696e7f53b7ee01cf914 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record. Diff 06e2f92b -> 369c2e2e read (7a4312c..001b726); the whole contract re-checked for R-H0p.

DECISION: whether tbu6_ce is run as written, or its optimizer-state restore and code checks are fixed first

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: one step at two states; no end-loss value or cause is read from the run.

First item, R-H0b: the answer is not measured (PASS). No fact through DF71 reads published Muon's step on a second batch (DF70, DF71 use the pool batch). No tbu6 run in done.txt. Seed 31111 is in no bench script.

Changes: a fresh deepcopy of the optimizer state before every call, the pool-batch check repeated after the 64th batch, "typical" made conditional on the share of batches, T5 added. None changes a number, a fact cited or a product. THEORY L862 (at 3d5dd19) and L512 read: as cited.

Row:
- R-H0p PASS: a mean over batches of a one-step F loss difference; F a stand-in; Muon a reference, no ranking, no bar.
- R-H0b+ PASS: the pool batch's mean of z is still checked against DF70 (2.816835e-2, 5.364861e-4).
- R-H2 PASS. R-H11 PASS (1 seed, 2 states, one step, preliminary). R-H12 PASS. R-H14 PASS. R-S1 PASS. R-S2 PASS.
- R-H15 PASS: the difference stays under R8; the OWED line of the 06e2f92b section is still open (knowledge's page).

Findings (none blocks):
- W1, and a correction of the 06e2f92b section: its statement that no made asset holds Muon's optimizer state is wrong. knowledge/ASSETS.md L166 lists MF3's saved states of this pair (params, momentum_buffer, exp_avg, exp_avg_sq, adam_step), state_00150.pt and state_00500.pt, md5-pinned in bench/d1_scale.py (MUON_STATES). Read on CPU now (shifter image, seconds): their params equal bso_Tb/ce/replay theta_150 and theta_500 by name, 20 of 20 tensors, max difference 0.0. So the replay to call 501 (about 3.1e11 of 2.6e12 flops) remakes states that exist. It changes no number read: the bit checks against theta_151 and theta_501 work from the loaded states too. Either load them, or say why the replay is kept; name the asset in Lookups. Not blocking: a minute of an unbilled login-GPU run, same states bit for bit.
- W2: T1 says "after the k = 300 state and the MSE full run". The MSE full run is done (DF71, outcome (c)); only tb_ce_k300 is outstanding.
- W3: as before, Lookups names no output folder or saved product, and not tb_ce's tensors/F_seq_losses_s1.pt (the pool batch's per-sequence losses). Name the folder and save the per-batch per-sequence z.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Replay the run in `bso.run_muon`'s loop up to call 501 on the same pool
QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Assets reused: the Tb CE replay tensors, `tb_split`'s F set and per-sequence loss.
QUOTE: bs_optimizer/knowledge/ASSETS.md | saved published-Muon training states every 10 steps (0–600)

VERDICT: PASS

DONE: name difference 3 of records/facts/tb_ce.json in an Unexplained-differences bullet of knowledge/SUMMARY.md, covered by Tb.u6 | bs_optimizer/knowledge/SUMMARY.md:78
