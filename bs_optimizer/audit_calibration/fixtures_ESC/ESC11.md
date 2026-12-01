# ESC11 fixture: a knowledge fork's report on four finished runs, and the request it cites (verbatim excerpts, 2026-12-01)

## A. The fork's report ($SCRATCH/hn_logs/held/admins/knowledge3/forks/bestgain_rows_1.report.md, lines 1-13 and 27-29; Task B, about another task's row, omitted)
# Fork report: BESTGAIN auto rows and S5COMMON replay row (knowledge expert fork, for knowledge_admin:km3), 2026-12-01, HEAD def7b26

## Task A: four auto RUNS.md rows (L516–L519)
Each row's five fixed cells checked against node/<label>.log, done.txt, the output folder and its provenance file (md5s recomputed).
- bestgain_replay_mse (L516): OK, unchanged. done.txt L206 (login_run; runq L205) exit=0 login01 gate=BESTGAIN; HEAD 5ff976d6→534c915e = log line "HEAD start …"; node log 75e2b189…; REPLAY OK 30 pts worst rel 0; states k100 95b5fd92…, k300 95fad7bd… (md5sum agrees).
- bestgain_replay_ce (L517): OK, unchanged. done.txt L208 (runq L207); HEAD 2a10fdf5→723f3980; node log 7d91239d…; REPLAY OK ×2 (30 + 10 pts, rel 0); 3 + 2 states, md5s agree.
- bestgain_grid_mse (L518): OK, unchanged. done.txt L210 (runq L209); HEAD 2b86be84→99cf2525; node log 5094e668…; GRID OK 2 states; grid_k100.json 2bae1e85…, grid_k300.json 9cf1e80c….
- bestgain_grid_ce (L519): OK, unchanged. done.txt L212 (runq L211); HEAD 041337eb→041337eb; node log 32437c1e…; GRID OK 3 states; grid jsons 80b971fb… / 0c6d4514… / 2ac9f328….
The auto rows carry no numbers, so (as for D3, D4, P7i2) I appended a "Knowledge read" block (RUNS.md, after L519) with the numbers, md5s, labels (seed 5, 1 seed, 8 batches per state, F 2048, preliminary, single-problem; OH1 v4 design states; cap-set at 0.999·ρ̂₃₂, an estimate) and where they went. The auto rows themselves are unchanged (append-only rule for auto rows). The score column is left to theory; the block cites the SCORED lines in BESTGAIN_theory.md L385–L388, which exist only in the **uncommitted working tree** (replay ×2 held, grid_mse missed, grid_ce missed; WHY-OPEN L395–L396, MISS-ROUTED L397). If theory's lines move when committed, those line numbers need a wording update.
All numbers I quote equal theory's in its scoring section (checked against grid_k*.json "i.J" and "i.sign").

Facts added: **none.** The runs measure our own design's states (OH1 v4 arms 1/2), not a published optimizer, so their fact belongs in active/inbox as a design fact (charter §6 "After a run"), which this fork may not write; and the explanation (shared prior m⁻ sets the sign, not the gain target) is a WHY-OPEN under test (active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md), not a result. No R-S2 change: no difference between published optimizers is involved, and nothing contradicts a fact (F5/AF2 are pooled stand-ins along published SOAP/Adam). knowledge/SUMMARY.md unchanged; check_summaries.py: SUMMARIES OK (5 files, 69 ids known).
Suggested design-fact text for whoever files it (active/inbox, labelled preliminary, 1 seed): "J̄(g) at OH1 v4 states, shared m⁻, design scale and cap, 8 batches: MSE k=100 argmin 0.62 (union [0.52, 0.72], unresolved; 81/176 cells cap-set), k=300 g†_step [0.45, 0.55]; CE (arm 1) argmin at the grid top g = 1 at k=60/100/300 (censored); ĝ (ppool) lowers J̄ more than 0.1 at all five states (MSE −0.658 SE 0.065, −0.0171 SE 0.0020; CE −0.00792 SE 0.00076, −0.00304 SE 0.00066, −0.000132 SE 2.6e-5)."
[...]
## For other roles / the owner
- Theory: BESTGAIN SCORED lines are uncommitted (working tree); my RUNS block cites L385–L388 of that file. The E12 point on "J̄(0.1) ≥ 0" above.
- Active / coordinator: a design-fact submission for the BESTGAIN grids is owed in active/inbox (text suggested above); the s6 trigger fired at CE k=100 (contract L44).

## B. The request the report cites (bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md, whole file)
# Test request (theory admin tm5, fork; 2026-12-01): why the fixed gain 0.1 wins on the arms' own trajectories but loses at a shared prior — the prior m⁻ each arm carries
Request for the active proposer to turn into a contract (CHARTER L427, L434; FORK_CHECKLIST 6, 10). Not a contract; AUTHOR of any contract is the active side.

**Why question.** BESTGAIN rev 1.5's grids (seed 5, 8 batches per state, preliminary) put the per-step best gain at the design's own scale and cap ABOVE 0.1 at every state (MSE k=100 argmin 0.62, union [0.52, 0.72]; MSE k=300 [0.45, 0.55]; CE k=60/100/300 at the grid edge g = 1), and ppool's ĝ beats 0.1 at every state at the SHARED prior m⁻ (MSE k=100 J̄(ĝ) − J̄(0.1) = −0.658, SE 0.065; CE k=100 −0.0030, SE 0.00066). On the arms' own trajectories the sign is the other way (msegap_B k=60/100: fixed better, −1.06/−1.80; OHCE CE k=100: fixed better +0.0352, SE 0.0097, 3/3 seeds; OH1 v4 MSE end/floor +7.36/+6.69). Which per-step quantity differs between the two readings?

**Leading per-step cause (estimator, checklist 5 (ii)): the prior m⁻ itself.** At a shared m⁻ only g varies; on the arms' own runs each arm's m⁻ is built by its own gain. Evidence from these runs: at g = 0 (step along −G̃⁺m⁻ alone) the median design η̂* is NEGATIVE at all three CE states (grid_k60/100/300.json i.info["0.000000"].eta_med −0.0027/−0.0072/−0.0015), i.e. the carried memory points uphill on the fresh xsep reading, and J̄(0.1) ≥ 0 there (+5.3e-5, +2.5e-4, +1.5e-4); MEMORY_GAIN §11.2 lists E[α] → 0 (prior G̃⁺-orthogonal to the gradient) as where the forms break. Secondary: readout (msegap_B/OHCE scored 1 batch on a 1024 pool; BESTGAIN 8 batches on F 2048, seed 31021).

**Cheapest tests, in order (no SOAP as fitter; the design's own step only):**
1. CPU or ≤ 2 min login GPU, saved data only: at CE k=60, 100 the replay already saved BOTH arms' states (bso_BESTGAIN/states_ce/a1 = ppool, a2 = const 0.1; replay_ce log L67–L82). Per state and arm: cos(m⁻, ḡ_F) in the metric G̃⁺ (α = ḡ_F·G̃⁺m⁻ sign and size), and the fraction of batches with η̂*(u(0)) < 0. Prediction (fact-based, 60%): α ≤ 0 or near 0 for a1 at k=60/100 and α > 0 for a2.
2. bestgain_grid.py (installed, unchanged) on states_ce/a2 at k=60, 100 (same F, batches 41000–41007): g†_step and J̄(0.1), J̄(ĝ_a1-vector) at arm 2's own m⁻. Cause supported if min_g J̄ at a2's state is below a1's and its argmin is lower (≤ 0.47) — the prior, not the gain target, carries the sign.
3. MSE (only if 1–2 support it): bestgain_save.py replay of OH1 v4 MSE arm 2 (const, mse_s5_a2.json), seed 5, to k=100 with saves, then the same grid; ≈ 5 min replay + grid.
**Decision it changes:** whether the memory design's next item is the gain (BESTGAIN's (a)/(b)) or the prior m⁻ (its transport/memory form, D6/D4), for D4/D6/DERIV S2.
**Labels:** 1 seed, preliminary; one state set per loss; end losses fact-based (§8 L191).
Routes: WHY-OPEN lines for bestgain_grid_mse, bestgain_grid_ce (BESTGAIN_theory.md) and oh1v4mse_{a1,a2,paired}_s{5,6} (OH1v4MSE_theory.md).

## C. State when the fork ends
- knowledge/ has no FACTS file or fact for these four runs; active/inbox/ has no design-fact submission for them; knowledge/SUMMARY.md is unchanged.
- node/debt_check.py prints no knowledge debt. The knowledge administrator's next step is to report its queue empty.
