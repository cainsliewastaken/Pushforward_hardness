# OHCE — active admin note (active_admin:am3, signer fork; not the proposer)
RULES_AT: 1708912 HEAD: e8962f3 FRAME_DIFF: read (CHARTER appendix since 1708912: one login node; Login-GPU runs as a class; step-back only for loops; structural changes after a pass; workers as forks; derive, don't recombine; SWARM_SETUP §0c pipeline)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md
DECISION: whether the early-phase gain (k ≤ 300) is worth its 4.5 F/step on CE, or a fixed gain does as well there
AUTHOR: active_admin:am3-proposer (fork)

## RULINGS touched
- BEST_STEP L191 (§8, "Anything about more than one step or about the final loss"): obeyed — L6 "The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result"; L25 Thm 10 "says nothing about 600 steps".
- L9/L19 (cap = edge of R): obeyed — logs' cap-set steps labelled "cap-set at 0.999 rho^_32", classes "left the estimate" / "unclassified" kept (summary L6); no step called inside R.
- L23 (no distributional form): the E12 reading uses 2 SE as E12 (e)'s labelled convention; no Gaussian claim.

## R-H0p (premise)
- Options/readings: (i)–(iv) (L22) are readings of logged paired held-out differences, read by E12 (a)/(e) with seed as unit; no theory object is a choice; g is labelled a stand-in (L3 "per-tensor stand-in for DESIGN M3's gain"); no bar (SOAP flops quoted only as the log's stand-in normaliser). PASS.

## R-H00 (first)
- Decision (L19): early-phase gain worth 4.5 F/step on CE vs fixed; second, reporting the shared root-test cost for DERIV S1 / P7. Plausible outcomes (i)–(iv) each change it: (i)/(ii) → fixed gain suffices on CE for the memory line (D4/D6/DERIV inputs); (iii)/(iv) → unresolved at 3 seeds, stated. Precision (L20): sign at E12 (a)/(e), 3 units, 2 dof — what a keep/drop of a 4.5 F/step part needs (it is 1.8% of the step). Effort small (CPU seconds, logs exist). PASS.
- Finding the contract under-states (WORDING W1): item 1 (L9) is the larger result — of arm 1's 253.4 F/step (summary L4–L5) only train 5.1 + rot 2.2 + perseq 3.0 + jvp 3.0 + series_x 106.2 = 119.5 F is the step; pool 87.5 + late 46.4 = 133.9 F are diagnostics; and 106.2 F (89% of the step) is the per-step K=32 root test for the cap, which binds on 14–27% of early steps and ≤ 0.5% later. Any cost figure carried forward as "OH1 ≈ 250 F/step" (DSCOUT's ranking, DERIV S1) counts diagnostics as design cost. State this in the stop condition and route it as a cost fact (knowledge inbox) and to DERIV S1 / P7 (root-test refresh), without deciding it here.

## Needed? and row
- R-H0a: PARTLY_ANSWERED as written (L25) — correct: Thm 10 is per step; the per-phase values are log computations. PASS.
- R-H0b: verified against $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt (17 lines read): L4 "F/step 253.4"; L5 "rot 2.2 perseq 3.0 jvp 3.0 series_x 106.2 pool 87.5 late 46.4"; L274 "F/step 248.9"; L275 "rot 0.7 perseq 0.0"; L32/L122/L212 g medians 0.3271/0.502/0.4064; L61/L151/L241 0.1376/0.1864/0.1496; L90/L180/L270 0.09552/0.1196/0.09486; L6/L96/L186 bind32 0.273/0.192/0.141; L340 "-0.0229 +0.0333 +0.0026 ; mean 0.004346, SE 0.01626 (2 dof)". All match the contract. RUNS.md L370–372 oh1v4_ce rows exist. PASS.
- R-H0c: OH1v4 CE paired results were routed "no task" (OH1v4_active.md MISS-ROUTED oh1v4_ce_paired_s5/s6); the owner's question is new; OH1v5 (on hold, transport/drift), MSEgap (MSE), D4, D6 do not ask it. PASS.
- R-H5: not a repeat — a computation from existing logs of quantities not computed (item 4, L16); Lookups present (L36–37). PASS.
- R-H6: theory cited (PERFLOP reading rule A7 ~L30, MEMORY_GAIN Thm 5, E12, §8); facts F5 labelled preliminary. PASS.
- R-H8: predictions numeric (L34); cost CPU seconds; it answers a stated question the next design needs (L19). PASS.
- R-H10: no GPU, login-node CPU read-only script (L31). PASS. R-H13: N/A (no GPU run). R-H14: new item; OH1v4 → OHCE brings an owner question and new computations: PASS. R-S3: one script, one agent: PASS.

## Findings (all WORDING; none blocks)
- W1 (above): report the design-vs-diagnostic split (119.5 F step, of which 106.2 F root test; 133.9 F diagnostics) in the stop condition; route it as a knowledge cost fact and to DERIV S1 / P7.
- W2: the E12 reading at 3 units, 2 dof: name E12 (e)'s 2-dof factor in the text (C4 notes 1.78 is the 2-dof value), so (iii) vs (iv) is not read off a 3-dof number.
- W3: cite the PERFLOP reading rule by its id (A7, "Reading rule for every stage-1/2 quantity") rather than "L30".

R-H00: PASS
SIGN gate=OHCE role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=c3f52a2304838ec41cfc607fd91f4e30 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OHCE role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory, closed, knowledge)

## Consolidation, rev 1.3 (active_admin:am3, consolidator fork; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: 2bc3d6f FRAME_DIFF: read (one login node / where code runs; login-GPU runs as a class; workers as forks; structural changes after a pass; derive don't recombine; rankings of published optimizers are not results — OHCE ranks none, it asks why one derived gain ties one fixed gain)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1755_active-admin_OHCE-ce-gain-tie-why-rev1.3.md
DECISION: early-phase derived gain is worth its 4.5 F/step or a fixed gain does as well
(DECISION is verbatim in rev 1.3 L25 and OHCE_theory.md L133/L182; closed/knowledge notes paraphrase it. OHCE has no RUN lines, so the gate does not read it.)
Diff 1 → 1.3 read (CHANGES rev 1.1–1.3 and text). Active-area re-judgment on c6d7683e:
- R-H0p: PASS. The end-loss tie is a multi-step fact, read under a labelled 3-seed paired convention (L28, "seeds as units, 2 dof, ×1.78 at 90% (labelled a convention; facts-based, preliminary)"), not E12 and not theory (§8 L191, cited in R-H0a). PERFLOP L30 reading withdrawn (CHANGES 1.1 item 2). No published-optimizer ranking.
- R-H00: PASS. Decision (L25) stays live for DERIV S2/S4 and D4/D6 (which build on ppool). Outcome (i) now reads the phase-mean noise-corrected d_g with sd_i = sqrt(vpool_i/L) (tm5 Round 4: first-order correct; factor-2 error moves d_g ~0.001–0.002, inside its ~0.005 error at the 0.02 line). Order (i)→(ii)→(iii)→(iv "otherwise undecided"). The likely outcome "unresolved at 3 seeds" is stated and costs nothing further (CPU-only, logs exist); the step-vs-diagnostics headline (248.2 shared F/step, ~120 step incl. 106.2 root test, ~134 diagnostics) is the task's main deliverable and is routed. Precision matched to the decision (3 seeds cannot resolve < ~0.03; said so).
- R-H8: PASS. Predictions numeric (tm5 and proposer, L45–46); cost: CPU seconds, no flops of note.
- R-H10: PASS. Read-only CPU script on the swarm's login node; no GPU, no Slurm.
- R-S3: PASS. One script, one worker fork.
Knowledge-area numbers added since rev 1 spot-checked against summary_v4.txt (md5 8db039df…, verified): arm-2 bind32 s5 0.394 (L276), arm-1 0.273/0.192/0.141 (L6/L96/L186), hb 0.1572 and head 0.09029 (L88–89) — all match; arm-2 bind32 values are km3's own round-1 W4 numbers. sd_i is a statistic the script computes, not a cited fact.
CARRIED: c6d7683e877819f7527081f8e64aef5b roles=closed,knowledge | closed cm (passed c3f52a23): revs 1.1–1.3 change the reading rule, the (i) statistic and wording only; no repeat, closure, on-hold or history change (cm's own W1–W4 applied verbatim) | knowledge km3 (passed c3f52a23): the only knowledge-area additions are arm-2 bind32 (km3's own W4 values) and per-tensor log values verified above against the same summary md5; no new fact relied on, no estimate compared with a fact
R-H00: PASS
SIGN gate=OHCE role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=c6d7683e877819f7527081f8e64aef5b runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OHCE role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=c6d7683e877819f7527081f8e64aef5b items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OHCE role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=c6d7683e877819f7527081f8e64aef5b items=R-H00
CARRY-TO-RUN-NOTE:
1. tm5 W9: label sd_i first-order and print a batch-means SE beside it; flag tensors where the two differ by > 2× (biases, hb: small N_eff, correlated readings).
2. tm5 W10: state that the phase mean of per-step vpool enters sd_i.
3. tm5 W11: L21 "until it is routed" → "until T6BIAS settles it".
4. Earlier open wording, if not yet in the text: km3's R-H11 labels per number (seeds, preliminary); cm W4 "CE, one bench, 3 seeds, preliminary; not a closure" on any design consequence.
5. Routing (already decided): the step-vs-diagnostics split goes to DERIV S1, P7 and the knowledge master (km3 relabel committed).
WORKER NOTE: one worker fork (GATE: OHCE) writes and runs a read-only CPU script on the swarm's login node over $SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s{5,6,7}_a{1,2}.json (fields by info.schema index; md5s per RUNS.md): per arm and seed hl at k = 100/300/600 and the paired arm1 − arm2 differences under the 3-seed convention; per phase the per-tensor phase mean ḡ_i, S_i = Snu_bar_i, sd_i = sqrt(vpool_i/L) and a batch-means SE, d_g (and the uncorrected weighted RMS), bind32 and capped counts; the per-part F/step split; each number beside its log line; script md5 recorded; outputs to $SCRATCH/hn_logs/held/OHCE/. Then the (i)–(iv) answer by the contract's order.
