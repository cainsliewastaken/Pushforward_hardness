# Tb.m1.u1 audit, knowledge role (dispatcher fork of the knowledge expert, job 20261214-122259_Tb.m1.u1_audit_3d21, HEAD f53c4e5b)

CONTRACT: bs_optimizer/theory/inbox/Tb.m1.u1.md, contract_md5 6345020dc0b1449579a67a897125df6c (md5sum checked). Not the author. No SIGN line: the verdict goes in the job's record. Reading only; nothing run.

DECISION: the contract's "Decision (R-H00)": whether a per-group design contract's first change to the aux group's information is against batch noise or against staleness.

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: one state, one step, no training, end-loss, best-step or R statement (L62). Muon is a reference point (L3). The rays are block-restricted stand-ins, never d* (L47).

## First item, R-H0b (PARTLY_MEASURED, PASS)
INDEX.md and ASSETS.md read; active/inbox searched.
- DF106: K00, K10, K01 at state 500 are measured (tbm1_gpu2 log L80-L82). The contract reuses them and reproduces them as gate 3. No noise or memory split is in it (its L20).
- DF81: noise against lag for published SOAP's first moment (CE, its own metrics). Another optimizer, loss, window and metric; no kept fraction.
- DF84: 64 fresh batches on published Muon (CE, states 150 and 500), read as one-step decrease of the parts of the step; not a fresh-batch moment as operator input.
- DF89, DF94: noise-to-prior ratio at OH1 v4 states; not Muon's aux group and no kept fraction.
- No fact, asset row or planned row holds a corner of Muon's step on fresh-batch or single-batch information. bso_Tbm1.u1 does not exist.
- Inputs on disk: s500/tensors/{g_B,u_a,v_a,d_lin}.pt present, s500/results.json md5 b9f7722066e77194a5b74566f17e74e0 as cited.

## Row
- Numbers checked against $SCRATCH/hn_logs/node/tbm1_gpu2.log: 0.2822, 0.0939, 0.0459, 0.1103 (L71-L82); cos2 0.1670, 0.0331, 0.0463, 0.0815 (same lines); CG residuals 0.0746, 0.0102 (L63, L64). All agree.
- Weights: AUX_BETAS = (0.8, 0.95) (bench/bso.py:514); sum of squared weights 0.111 at 0.8 and about 0.030 for Muon's blended buffer at 0.95 (muon.py:34-36), recomputed. Agree.
- R-H0p PASS: the two readings are about which part of the step's information falls short, on stand-ins; no theory object is an option.
- R-H0b+ PASS: the measured corners are reproduced, tolerance 1e-3 (gate 3).
- R-H2 PASS (predictions labelled guesses, L49). R-H11 PASS (1 seed, one state, preliminary, L47; three batch draws are not seeds). R-H12: W2. R-H14 PASS (new measurement from a recorded difference). R-H15 PASS: the contract takes up the second half of the DF106 difference; see W3 and the owed line.
- R-S1 PASS. R-S2 PASS (L62, L88).

## Wording, none blocks
- W1: L15 cites "DF106.md L14-L16" for "the four corners"; those lines hold the aux rows only.
- W2: the reused numbers and tensors come from tbm1_gpu2; the contract names no commit. $SCRATCH/hn_logs/bso_Tbm1/mse_r1/provenance.txt records git 11869a0e.
- W3: the sign difference between groups is restated by items 1-2 as an identity; why the matrix group's information is nearer x stays item 4's guess (L31). The difference's cover is partial on that half.
- W4: Done means (L70) saves no fresh-batch gradient or moment. A per-group design contract on the noise side would need the same draws; saving the aux-group m_f per draw and saying so would let it reuse them.

Owed by knowledge, not by this contract: knowledge/SUMMARY.md L109 ends REQUESTED: active/inbox/2026-12-14_knowledge_R-H15-DF106-information-request.md, a file that was reverted and does not exist (active/inbox/2026-12-14_1219_propose-next_active.md records it); the bullet should read COVERED: Tb.m1.u1, partial as in W3. ASSETS planned row for tbm1u1_gpu after sign-off.

QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | Made, because not saved: batch gradients of fresh batches at θ_500, and the steps built on them.
QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | MSE, seed 5, state 500, 1 run, preliminary.

VERDICT: PASS (knowledge row).

## DECISION line as the active note words it (added for note_lint; nothing above changes)
DECISION: Next decision: the first change a per-group design contract makes to the vector (aux) group's information: a change against batch noise (the average and its gain, Theorem 4.9(5), 4.13(2)), or a change against staleness (transport, Theorem 3.2, or a shorter window).
