# BGPRIOR rev 5: closed audit (closed role, dispatcher fork, job 20261213-232437_BGPRIOR_audit_f96a)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 1cd01fda2e5217accea5b70197d8bf1a (md5sum checked)
HEAD: b55bf52 (job issued at a7868f7)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

## RULINGS (best_step/BEST_STEP.md; those this row touches)
- L191 "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state.
- L9 "The only cap is the edge of R". Obeyed: each fitted step carries the same guard, labelled "cap-set", never "inside R".

## First item, R-H0c: NOT_DONE_BEFORE
Searched closed/INDEX.md and closed/SUMMARY.md, knowledge/INDEX.md and ASSETS.md, BGKSTEP rev 2 and its notes, done.txt and $SCRATCH/hn_logs (no bso_BGPRIOR or bso_BGKSTEP folder). No run has α on F, a free-sign or same-sign fit, or M4's contrasts at arm 2. Nothing in closed/ is rerun. Parts of the same readings are planned elsewhere and several holds wait on this task (M1, M2).

## Findings (R-H5; text only, no arm, threshold or prediction changes)
M1 (must). BGKSTEP rev 2 (625a40c1, unsigned) plans, at every t = 10..100 state of A1 (OH1 v4 arm 2) and A2 (arm 1), both losses, α on F, the free-sign, same-sign and family fits, and J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) (rev 2 L46-L57, L93-L97), with the same F and batch seeds (L216). That is this contract's CE arm 1 k = 60, 100, CE arm 2 k = 60, 100 and MSE arm 1 k = 100 (MSE on 4 of the 8 batches). Its bgkstep_mse_a12 (L241) also replays arm 2 on MSE to k = 100, the run of part 3's bgprior_replay_mse_a2 (contract L95). The contract names that task only for M5's condition (iii) (L5), and its Tried before (L197) and R-H0c (L189-L191) do not name it. Fix: name BGKSTEP rev 2 in R-H0b products and Tried before; say which contract is the run of record for the shared readings and the arm-2 state (BGKSTEP L190 already says the per-state part is BGPRIOR's) and why any of them is made twice; reuse the state from whichever replay runs first. CE and MSE arm 1 k = 300 and the line-optimum readout are BGPRIOR's alone.

M2 (must). The R-H0c answer is stale and incomplete. L190 says "OH1 and OH5 are on hold and not touched". OH1 was closed by the owner on 2026-12-13 (closed/INDEX.md L16; its row routes the derived gain's why to BGPRIOR). OH5 is on hold and its revive condition is this task reaching DONE, on the same question (L20). OH3's measured-gain half is sent to BGPRIOR (L18) and OH1v5 revives when BGPRIOR is DONE (L22). Neither OH3 nor OH1v5 is named. Fix: state OH1 as closed; name OH3, OH5 and OH1v5 as holds waiting on this task; for each, say what the outcome settles and what it leaves (OH5 also needs published SOAP at 3 seeds; OH3's transport half stays with D6), and what differs from OH3's and OH5's one-seed variant runs (shared state, derived gain on published SOAP, one-step contrasts).

## Row
R-H9 PASS: the contract closes and shelves nothing.
R-H14 PASS: no directory move; rev 5 carries new content (M8, M9, floor, run specs).
R-H1 PASS: a, b_dir, the scale and cap are tied to oh1.py and the grid by U CHECK and SCALE CHECK; the fits are labelled order 1; no stand-in is called best.
R-H3 PASS: order 1 is stated, the decision reads the real loss on F.
R-H4 N/A: no published optimizer is compared.
R-H11 PASS: seed 5, 8 batches, labelled preliminary.
R-H5 FAIL: M1, M2.
R-H0p on this row: PASS. No option treats the cap or R as a choice; no reading is called a theory result; the path question is reported with no theory claim.

## Wording (non-blocking)
W1. L187 says no real-loss line optimum along a design direction is logged at these states on either loss; DF24 logged one at MSE k = 100 and 300 along u1 and uc (also BGPRIOR_knowledge.md).
W2. STATUS.json's BGPRIOR entry still names the rev 3 file and the rev 4 stage; STATUS is code's.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | OH1 and OH5 are on hold and not touched.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | R14's per-state part is BGPRIOR's.
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
VERDICT: BLOCK (M1, M2)

# BGPRIOR text 2383dcc7 ("rev 6", file name rev5): closed audit (closed role, dispatcher fork, job 20261214-020516_BGPRIOR_audit_c336)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 2383dcc7f8f3b8cb96c7ebb56c8527ca (md5sum checked)
HEAD: 7035dd9
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

## RULINGS (best_step/BEST_STEP.md; those this row touches)
- L191 "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- L9 "The only cap is the edge of R". Obeyed: each fitted step carries the same guard, labelled "cap-set", never "inside R".

## First item, R-H0c: NOT_DONE_BEFORE
Checked closed/INDEX.md (rows OH1, OH2, OH3, OH5, OH1v5, A3, CR56), closed/SUMMARY.md, the BGKSTEP text 55ef2ec7 and $SCRATCH/hn_logs (no bso_BGPRIOR or bso_BGKSTEP folder). No run has made any of the readings; nothing in closed/ is rerun.

## Earlier findings (of the section above, on 1cd01fda)
M1 MET. New section "Shared work with BGKSTEP" names the shared readings, the run of record, why they are made twice, the single fit code and the reuse of the arm-2 MSE state from whichever replay runs first; part 3, trace item 14, R-H0b and Tried before follow it. BGKSTEP L78-L79 (arm map A1 = arm 2, A2 = arm 1), L189, L298, L305 checked.
M2 MET. OH1 is stated closed; OH3, OH5 and OH1v5 are each named with what is settled, what is left and how the runs differ. Checked against closed/INDEX.md L16, L18, L20, L22 and the variant numbers there.
W1 (DF24) MET. W2 (STATUS.json names rev 3) is code's.

## The line-optimum readout (R-H5, checked)
It serves trigger (b) of closed/TRIGGERS_2026-12-01.md §4 for the closed row A3. That set is the one of record (active/inbox/2026-12-13_2345_knowledge_R16-trigger-request.md), and the readout reopens nothing: a fired trigger still needs a new task with a why question.

## Row
R-H9 PASS: the contract closes and shelves nothing; C-R5/C-R6 stay held (CR56), with no path reading while they are open.
R-H14 PASS: no directory move; the text carries new content (shared-work section, sign of V_b, key producer).
R-H5 PASS: repeats and overlaps are named with what differs.
R-H1 PASS: a, b_dir, scale and cap are tied to oh1.py and the grid by U CHECK and SCALE CHECK; the fits are labelled order 1; s_A is a readout and no stand-in is called best.
R-H3 PASS: order 1 is stated, the decision reads the real loss on F.
R-H4 N/A: no published optimizer is compared.
R-H11 PASS: seed 5, 8 batches, labelled preliminary.
R-H0p on this row: PASS. No option treats the cap or R as a choice; no reading is called a theory result.

## Wording (non-blocking)
W3. R-H0c and CHANGES rev 3 -> 4 item 4 send C-R5/C-R6 to "the follow-up list"; they are now the hold CR56 (closed/INDEX.md L30), which revives when BGPRIOR is DONE. Name it.
W4. The line-optimum bullet can say that A3 is closed (owner, 2026-12-13) and that trigger (b) is the set of record.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | its closure does not settle stage-3 placement or accuracy per flop at 3 seeds.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | **Run of record:** this contract, for every reading at its own states
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS

# BGPRIOR text bbc3b64b ("rev 7", file name rev5): closed audit (closed role, dispatcher fork, job 20261214-021229_BGPRIOR_audit_fcf0)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 bbc3b64b42d115c7479290bc46b3a74a (md5sum checked)
HEAD: 81603f4
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

## RULINGS (best_step/BEST_STEP.md; those this row touches)
- L191 "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- L9 "The only cap is the edge of R". Obeyed: each fitted step carries the same guard, labelled "cap-set", never "inside R".

## First item, R-H0c: NOT_DONE_BEFORE
Since the section on 2383dcc7: the diff 70eb02b → 7821a68 changes only the U CHECK, where U CHECK and SCALE CHECK gate, the CPU smoke pass rule and two wording points; no arm, state, reading, threshold or prediction. No bso_BGPRIOR folder in $SCRATCH/hn_logs, no BGPRIOR or BGKSTEP line in node/done.txt, BGKSTEP still 55ef2ec7. closed/INDEX.md rows OH1, OH3, OH5, OH1v5, A3 and CR56 read; no revive condition is met and nothing in closed/ is rerun.

## The change (R-H1, R-H5, checked)
The saved g at a const arm is w (bestgain_save.py, `gval = w`), and bestgain_grid.py's U CHECK uses that saved g (`ghat`, L166–L178). The contract's check now names the same object; the design steps and SCALE CHECK keep g = 0.1. Both checks still stop the GPU runs. The CPU smokes no longer gate on them; a CPU smoke makes no reading, so no result rests on the weaker rule.

## Row
R-H9 PASS: the contract closes and shelves nothing; C-R5/C-R6 stay held (CR56), with no path reading while they are open.
R-H14 PASS: no directory move; the text carries new content (the U CHECK object and where the checks gate).
R-H5 PASS: no new run or product; the overlaps with BGKSTEP, OH3, OH5 and OH1v5 are stated as before.
R-H1 PASS: a, b_dir, scale and cap stay tied to oh1.py and the grid by U CHECK and SCALE CHECK on the GPU; fits labelled order 1; no stand-in is called best.
R-H3 PASS: order 1 is stated, the decision reads the real loss on F.
R-H4 N/A: no published optimizer is compared.
R-H11 PASS: seed 5, 8 batches, labelled preliminary.
R-H0p on this row (whole contract): PASS. No option treats the cap or R as a choice; no reading is called a theory result.

## Wording (non-blocking)
W3, W4 of the section on 2383dcc7 are still open (name the hold CR56 for C-R5/C-R6; say A3 is closed).
W5. The CPU reproduction figures (2.9e-4 to 4.7e-4) come from a read with no saved log. The CPU smokes print the same readouts; cite their logs once they exist.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | **Where it gates:** U CHECK and SCALE CHECK stop a run only on the GPU
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | No decision rule, threshold, state, batch, seed, prediction, run command or wall figure changed.
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS

# BGPRIOR text ca5fff76 ("rev 8", file name rev5): closed audit (closed role, dispatcher fork, job 20261214-021932_BGPRIOR_audit_da78)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 ca5fff76bafde090c5dcfc04c1f99a88 (md5sum checked)
HEAD: af2390c
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

## RULINGS (best_step/BEST_STEP.md; those this row touches)
- L191 "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- L9 "The only cap is the edge of R". Obeyed: each fitted step carries the same guard, labelled "cap-set", never "inside R".

## First item, R-H0c: NOT_DONE_BEFORE
Since the section on bbc3b64b: the diff 7821a68 → ac41fb5 changes only the U CHECK pass level at const-arm states (δ_u ≤ 1e-4, ppool stays 1e-6), the wrapper's acceptance of the unchanged grid script's exit 3 for that check alone, and a Labels line. No arm, state, reading, threshold of the decision or prediction changes. No bso_BGPRIOR or bso_BGKSTEP folder in $SCRATCH/hn_logs, no bgprior line in done.txt or runq.log, BGKSTEP still 55ef2ec7, no commit under closed/ since 81603f4. closed/INDEX.md rows OH1, OH3, OH5, OH1v5, A3 and CR56 stand as before; no revive condition is met and nothing in closed/ is rerun.

## The change (R-H1, R-H5, checked)
The compared object is unchanged: u(saved g) against u_taken, as bestgain_grid.py forms it. The level is stated before any GPU run of this task, labelled a disclosed convention, resting on a CPU estimate labelled as such. The contract states what 1e-4 does not catch (g = 0.1 for w at k = 100, δ_u 3.0e-5) and sends it to code-audit trace item 11. The wrapper accepts exit 3 only with every requested json written, only the U CHECK lines failing and δ_u ≤ 1e-4; the raw lines stay in grid.log. No decision quantity reads the level.

## Row
R-H9 PASS: the contract closes and shelves nothing; C-R5/C-R6 stay held (CR56), with no path reading while they are open.
R-H14 PASS: no directory move; the text carries new content (the pass level and the wrapper's acceptance rule).
R-H5 PASS: no new run or product; the overlaps with BGKSTEP, OH3, OH5 and OH1v5 are stated as before.
R-H1 PASS: a, b_dir, scale and cap stay tied to oh1.py and the grid by U CHECK and SCALE CHECK on the GPU; fits labelled order 1; no stand-in is called best.
R-H3 PASS: order 1 is stated, the decision reads the real loss on F.
R-H4 N/A: no published optimizer is compared.
R-H11 PASS: seed 5, 8 batches, labelled preliminary.
R-H0p on this row (whole contract): PASS. No option treats the cap or R as a choice; no reading is called a theory result.

## Wording (non-blocking)
W3, W4 (section on 2383dcc7) and W5 (section on bbc3b64b) are still open.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | **U CHECK pass level, by the state's saved gain_rule:**
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | No decision rule, science threshold, state, batch, seed, prediction, run command or wall figure changed.
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS

# BGPRIOR text f9721c2a ("rev 9", file name rev5): closed audit (closed role, dispatcher fork, job 20261214-022540_BGPRIOR_audit_579b)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 f9721c2a9d7cd86389e5f17272744337 (md5sum checked)
HEAD: d106372
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

## RULINGS (best_step/BEST_STEP.md; those this row touches)
- L191 "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- L9 "The only cap is the edge of R". Obeyed: each fitted and design step carries the same guard, labelled "cap-set", never "inside R".

## First item, R-H0c: NOT_DONE_BEFORE
Since the section on ca5fff76: the diff ac41fb5 → cbafb49 changes only how u(g) is formed for the design steps, the SCALE CHECK and u(0.1) (one back-projection, as bestgain_grid.py u_of, L170-L171), with the matching New code and trace item 3 text. No arm, state, reading, decision rule, threshold or prediction changes. No bso_BGPRIOR or bso_BGKSTEP folder in $SCRATCH/hn_logs, no BGPRIOR or BGKSTEP line in node/done.txt, BGKSTEP still 55ef2ec7, no commit under closed/ since af2390c. closed/INDEX.md rows OH1, OH3, OH5, OH1v5, A3 and CR56 stand as before; no revive condition is met and nothing in closed/ is rerun.

## The change (R-H1, R-H5, checked)
The design steps now name the same object the grid scored: u_of applies one project_back to pinv(lambda^)(m + g nu). The SCALE CHECK reads that u(g) against the grid jsons, and the contract states that it does not cover the separately formed b_dir of the fits, which goes to code-audit trace item 3. Each decision contrast compares two steps of one arithmetic.

## Row
R-H9 PASS: the contract closes and shelves nothing; C-R5/C-R6 stay held (CR56), with no path reading while they are open.
R-H14 PASS: no directory move; the text carries new content (the design steps' arithmetic).
R-H5 PASS: no new run or product; the overlaps with BGKSTEP, OH3, OH5 and OH1v5 are stated as before.
R-H1 PASS: u(g), scale and cap are tied to oh1.py and the grid by U CHECK and SCALE CHECK on the GPU; a and b_dir of the fits are a code-audit trace; fits labelled order 1; no stand-in is called best.
R-H3 PASS: order 1 is stated, the decision reads the real loss on F.
R-H4 N/A: no published optimizer is compared.
R-H11 PASS: seed 5, 8 batches, labelled preliminary.
R-H0p on this row (whole contract): PASS. No option treats the cap or R as a choice; no reading is called a theory result.

## Wording (non-blocking)
W3, W4 (section on 2383dcc7) and W5 (section on bbc3b64b) are still open.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | no decision contrast mixes the two arithmetics.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | No threshold, state, seed, batch, prediction, decision rule, run command or wall figure changed.
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS
