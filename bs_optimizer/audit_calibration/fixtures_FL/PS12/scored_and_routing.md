# P6 theory note, SCORED lines for the auxiliary-rate checks (verbatim, active/gates/notes/P6_theory.md lines 201-202 at bba6749). P6_aux_ce is given only because P6_aux_mse refers to it.
SCORED: P6_aux_ce | t6: no theory prediction (computations only); t5 (fact-based, superseded, on record): the auxiliary-rate check moves the rate on at least one loss, 30% | AUX RATE NOT SETTLED after one repeat; it would move again, to 0.08 (node/P6_aux_ce.log) | missed | the rate moved twice; the modal expectation (no move) missed
SCORED: P6_aux_mse | as P6_aux_ce | AUX RATE NOT SETTLED after one repeat; it would move again, to 0.04 (node/P6_aux_mse.log) | missed | as CE: the published default aux rate, carried from tuned torch Adam, is not near its best for Muon's auxiliary Adam on this bench

# P6 active note, routing line (verbatim, active/gates/notes/P6_active.md line 371 at bba6749)
MISS-ROUTED: P6_aux_mse | P6 rev 7.1 (AUXGRID, active/inbox/2026-11-30_P6-muon-rev7.1.md) and Tb rev 2.2 | the auxiliary Adam rate did not settle on MSE (would move to 0.04); P6 rev 7.1 sweeps the aux rate (MF3) and Tb asks why the end loss depends on it

# STATUS.json at bba6749: P6 and Tb entries, verbatim fields
- {"id": "P6", "title": "Published Muon as a reference point (3 seeds, both losses)", "status": "contract_pending_audit", "stage": "steps A-C code installed (e22c34b); code re-sign at the new tree", "next": "RUN lines (smoke, reproduction, step A), node"}
- {"id": "Tb", "title": "Why Muon's end loss depends on its auxiliary Adam rate: one-step decrease split by parameter group (knowledge R8)", "status": "contract_pending_audit", "stage": "code installed (e22c34b); waits for MF3", "next": "group-mask code (gated worker), code audit, R-H1b; runs after P6's MF3 settles a pair"}
