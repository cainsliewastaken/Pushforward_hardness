# Tb.u2.u2: closed audit (dispatcher fork of the closed expert, job 20261214-102658_Tb.u2.u2_audit_60b8)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u2.md, contract_md5 768d3f99e177e63a32902ed3539266e9 (md5sum checked, 72 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state per loss, Ritz values labelled truncations; nothing about the best step, R or training.

DECISION: whether the cause of CE's low relative half-decrease point gets a crossed run; the contract answers "no run"

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md and closed/SUMMARY.md read whole: no closed, held or retired item asks which factor of q = ρ50(CE)/ρ50(MSE) carries it. Row Tb (done at (c)) is another question.
- Tb.u2 measured q and h; Tb.u2.u1 split h and left "why the small Ritz values" open, naming this arithmetic once the MSE solve existed. New here: the MSE solve's absolute θ50 and θ_max (DF90) and the split q = F1 × F2 × F3. Not a repeat.
- q1.r1.u2.u3 splits a κ into a top-eigenvalue term and a right-hand-side term on MSE, another operator and pair of runs, and also does not study why λ_max differs: it does not settle this.
- Tb.u2.u1's triggers not met: (T1) the A1 M-op contract runs CG-k on the full G_O on CE (rev 2, older than Tb.u2.u1), a per-flop class measurement, not a design needing what limits a block solve's convergence; (T2) no design contract chooses CE's output metric.
- Not flawed by design: the theory does not place a network Jacobian's spectrum; the reading is arithmetic on saved output.
- Table spot-check: recomputed from ce64 and mse64 results.json for both groups and k = 32 to 1000; F1, F2, q and F1 × F2 × F3 agree; θ_max ratios 106.75 (μ), 10.628 (a).

## Row
- R-H0p PASS: the premise is stated as a relative position, and no factor is read as a causal decomposition (reading rule).
- R-H9 PASS: nothing is closed as a research direction; the cause is recorded open with revive triggers. See N1.
- R-H14 PASS: Tb.u2 → Tb.u2.u1 → Tb.u2.u2 on one cause, each with something new (here the MSE absolute values); no STATUS move back.
- R-H5 PASS: Lookups present; "Tried before" (Tb.u2, Tb.u2.u1) holds against the search above.
- R-H1 PASS: q, h and ρ50 are those of DF86 and DF90; Hc is named another problem. See N2.
- R-H3 PASS: order 1, block restriction, Krylov degree k stated; no stand-in called best.
- R-H4 N/A: no baseline or comparison between optimizers.
- R-H11 PASS: 1 seed, one state per loss, preliminary, post hoc.

## Not blocking
- N1 (closed housekeeping): the triggers (T1), (T2) live only in theory/inbox drafts; closed/INDEX.md has no line for the Tb.u2 why chain. It takes one line when Tb.u2.u2 closes, so a later difference record on the same cause is checked against the triggers and does not open a further why-task by itself.
- N2, L53: the "unit output metric" is I on MSE and the centring matrix on CE (the active note's N2); the knowledge record names both. L39: 1/106.8 for μ.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u2.md | Result: **no run.** No decision reads the cause
QUOTE: bs_optimizer/closed/SUMMARY.md | published Muon's one-step group split opened no per-group design task

DECISION: Tb.u2.u2 closes from saved output with no run; closed row PASS

## Task decision text (copied from the active note)
DECISION: whether why CE's restricted decrease sits low relative to the top Ritz value gets a crossed run; answer "no run"
DECISION: Tb.u2.u2 closes from saved output with no run; audit row PASS
