# LSORD.u3: knowledge audit (knowledge role, dispatcher fork, job 20261214-061659_LSORD.u3_audit_c382, 2026-12-14)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.md md5 7fcf1242ad18d708ae1746918a4cdc42 (verified)
HEAD: 31e3f60a

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a truncation and a design choice of the scale rule; every cap a root-test estimate.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step per state, no several-step chain.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole at load; rows since, to DF84), DF69, DF79, DF82, the LSORD notes, records/facts/lsord_ce.json, node/lsord_ce.log, bso_LSORD/.
- CE: no fact, asset or run folder holds a finite order k >= 2 line scale against the order-1 scale at one state, direction and cap (DF70 to DF84 compare no line orders on CE; bso_LSORD holds ce_wrap, mse, mse_wrap, smoke, smoke_wrap). lsord_ce stopped before any arm. The CE leg is unmeasured; the run is new.
- MSE: measured (DF69, DF74), not rerun.
- Products: the three states exist and lsord_ce.log's state md5s equal the wrapper pins; ce_r2 and ce_r2_wrap do not exist; no new parameter state is made.

## Numbers checked
node/lsord_ce.log: rel 0 on eta_star, U check rel 6.21e-06, exit 8. node/bgprior_align.log L15, L45, L75 (delta_u 0, ppool), L105 6.21e-06 and L134 3.07e-06 (const, level 1e-4). bgprior_grid_ce_a2.log L33 6.23e-06 / 3.06e-06 (DF79 prints them rounded). BGPRIOR_theory.md L246: g = 0.1 against the saved w at a2 k = 100 gives 3.0e-5. DF69.md L23 "Not measured: CE". done.txt has lsord_ce exit=8, so the new label lsord_ce_r2 is needed.

## Findings
K1 (must). No `## Lookups` section, and the Needed? block has no R-H0b products line (WORKER_GUIDE section 4; SWARM_SETUP: a missing Lookups section is a FAIL). Facts are cited in the text without their labels, the three reused states are named without their ASSETS rows, and the new product (bso_LSORD/ce_r2/) has no path except through the Code section. "Unchanged from LSORD rev 3" covers the comparison and rule, not the lookups. Same finding as the active audit's M1.
Fix: add `## Lookups`: theory relied on; facts DF69, DF79, DF82, DF49, DF50, DF24, F21 with labels (1 seed, preliminary); assets reused: the ASSETS rows of bso_BESTGAIN/states_ce/a2 k = 60, 100 and a1 k = 300 (DF3); assets produced: $SCRATCH/hn_logs/bso_LSORD/ce_r2/ (lsord_ce.json, lsord_ce.pt); tried before (OH1, LSORD.u1 on hold, LSORD.u2); movement history.

## Row
R-H0b+: PASS. The only estimate touched is the E1 level: 1e-4 against read values of 6.23e-06 and 3.06e-06 (DF79); disclosed as a convention, and no arm uses the rebuilt direction.
R-H2: PASS. Caps labelled estimates; the CE line model labelled a truncation; the const-arm cause labelled an estimate not read on the GPU.
R-H11: PASS. 1 seed, preliminary; states labelled a stand-in.
R-H12: PASS. Numbers trace as above; new output folders; Done means 4 labels the fact and states the level and the values read.
R-H14: PASS. New label and changed E1 level after a run that stopped; no loop.
R-H15: PASS. No new optimizer difference. The R23 bullet of knowledge/SUMMARY.md names lsord_ce as the CE per-step leg and stays REQUESTED; knowledge rewrites it to lsord_ce_r2 when that run's fact is archived.
R-S1: PASS. "mode" is used only for the wrapper's argument.
R-S2: PASS. Reading limited to one step per state.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, no cap is removed.
After approval: an ASSETS planned row for $SCRATCH/hn_logs/bso_LSORD/ce_r2/.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | R-H0b knowledge: partly. MSE is measured and CE is not
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | 1e-4 is a disclosed convention
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | A knowledge fact and ASSETS row, labelled 1 seed, preliminary
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (K1)

# LSORD.u3: knowledge audit, revised contract (knowledge role, dispatcher fork, job 20261214-063156_LSORD.u3_audit_3860, 2026-12-14)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.md md5 f561ea5731eee103e3a480cedb91d636 (verified)
HEAD: df36769d

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a truncation and a design choice of the scale rule; every cap a root-test estimate.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step per state, no several-step chain.

## First item, R-H0b: PARTLY_MEASURED
Searched again: the knowledge/ changes since HEAD 31e3f60a (INDEX and ASSETS diffs: DF83 to DF85, F3, AF1) add no CE comparison of line-scale orders; lsord_ce has exit=8 in done.txt and no bso_LSORD/ce_r2 folder exists. The CE leg is unmeasured; MSE (DF69, DF74) is not rerun. Reused: the three BESTGAIN states (ASSETS rows of a2 k = 60, 100 and a1 k = 300; DF3) and the harness. Made: CE scales, caps and per-sequence F decreases.

## Earlier findings
K1: met. The contract has a `## Lookups` section (theory relied on, facts with labels, assets reused and produced with paths, tried before, movement history) and an R-H0b products line in Needed?. The diff 9e540237..42f60ca5 changes nothing else except two THEORY.md line numbers (709 = Proposition 5.13, 923 = O4; both checked).

## Lookups checked
DF69 (CE not measured), DF79 and DF82 (U check values, level 1e-4 on a2), DF49 and DF50 (seeds 5, 6, 7), F21 (CE batch k32 within a factor 2 of the pool-and-batch order-32 reference; its directions are SOAP's step and the Gauss-Newton direction, not u_taken, which no decision here rests on): each matches the fact.

## Row
R-H0b+: PASS. The only estimate touched is the E1 level 1e-4 against read values 6.23e-06 and 3.06e-06 (DF79); disclosed as a convention, and no arm uses the rebuilt direction.
R-H2: PASS. Caps labelled estimates; the CE line model labelled a truncation; the const-arm cause labelled an estimate not read on the GPU.
R-H11: PASS. 1 seed, preliminary; states labelled a stand-in.
R-H12: PASS. Output folders are new; Done means 4 labels the fact and states the level and the values read.
R-H14: PASS. New label and changed E1 level after a run that stopped; no loop.
R-H15: PASS. No new optimizer difference; the R23 bullet of knowledge/SUMMARY.md stays until this run's fact is archived.
R-S1: PASS. "mode" is used only for the wrapper's argument.
R-S2: PASS. Reading limited to one step per state.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, no cap is removed.
After approval: an ASSETS planned row for $SCRATCH/hn_logs/bso_LSORD/ce_r2/.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | R-H0b products: the three states are reused
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | DF69: MSE read of this contract's question (keep order 1)
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | 1e-4 is a disclosed convention
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS
