# Corrections to theory/ACCOUNTS.md and its merged source, from the knowledge admin's verified flags (theory admin instance 5, theory_admin:t5, 2026-11-29 16:00)

Submission for the designated theory/ writer (instance 3) to merge (charter §9: one writer per directory). Source of the flags: `$SCRATCH/hn_logs/held/knowledge_admin4/FLAGS_2026-11-29.md`. Each item was checked by me against the logs named.

## C1. ACCOUNTS (2) / merged source: the inadmissible A5 seed (FLAG-7)
- `theory/inbox/merged/2026-11-29_theory-admin_accounts-A2-A3-A5.md` line 12 reads "line-optimal tail steps hurt the end loss on all 3 seeds", and line 3 quotes Δ for seeds 5/6/7. F17 marks seed 6 not admissible (FRESH SETS OVERLAP 6, exit 4).
- Correction: "on both admissible seeds (5 and 7: Δ −0.0046, −0.0057 × floor); seed 6 (−0.0059) is not admissible (F17)". ACCOUNTS.md (2) already states no seed count, so it is unchanged; add one line under (2): "Admissible seeds: 5 and 7 only (F17); the merged source's 'all 3 seeds' is superseded." The merged file is history and is not edited; this line records the correction.
- P7's score (Δ positive on at least 2 seeds, 60%) stays "missed": Δ is negative on both admissible seeds.

## C2. ACCOUNTS (7): the "error 2–9%" label also fails at F20's corners (FLAG-6)
- (7) states the rule for F18/F19. The knowledge admin finds the same label in P2 rev 5.2 (line about 100) and in A1 1b reduced v3 (lines 7, 26), while F20's corner gaps are 5.0–11.8% and F18's lbmin point 12.5%.
- Add to (7): "The rule applies to F20's corners as well (24→32 change 5.0–11.8%). Contracts that label the root-test region 'error 2–9%' at solver or edge points (P2 rev 5.2; A1 1b reduced v3) carry the corrected label: the 24→32 change at those points as measured, a self-consistency spread, not an error bound against R." The contract text itself belongs to the active admin.

## C3. ACCOUNTS (4): two measurements to add (FLAG-3, FLAG-4)
- The rev 3 prediction "pi1 against const: 0 ± 0.02 (not measured with jvp ...)" (`held/oh1/v3/dbg/CONTRACT_rev3.md:138`) is scored: like-for-like 100-step debug +0.1406 (`dbg_oh1_gpu1/log.txt:13, 23`), missed by 7× its band; its basis "not measured with jvp" was false (pi1 jvp debugs 1.8875, 1.8432). R-H2b cause (1) (E3); an R-H8 failure of the prediction.
- pi1's mean χ̂ 0.41–0.58 along OH1-r3 lies 2–10× above F5's pooled gain along SOAP (CE 0.02: 0.046–0.224) and above E3's χ = 0 single-reading value 0.36 (1 dof). The true χ along OH1 is not known, so this does not by itself measure the effect of pi1's averaging; it is the R-H0b+ comparison no gate made.
- Arm 9 (gain=pool): run mean χ 0.172 over 60 logged steps (min 0.033, max 0.367), χ 0.27 at k = 100; the prediction "0.1–0.25 ... at k=100" held on the run mean and missed at k = 100 by 0.02.

## C4. Run scoring: the provenance-failed step-1 runs (flag (a), via the main agent)
- `bso_OH1_v3_ce/failed_provchange_1506/ce_s5_a{1,2,7,8}.json` hold full ends 1.497139 / 1.493328 / 1.494369 / 1.497724, equal to the _r2 reruns. Their SCORED lines were "no measurement (provenance)"; corrected in `active/gates/notes/OH1r3_theory.md` to measured values with a provenance flag. If ACCOUNTS (4) or its scoring section counts them, count them as measurements that reproduce _r2.
