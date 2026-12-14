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
