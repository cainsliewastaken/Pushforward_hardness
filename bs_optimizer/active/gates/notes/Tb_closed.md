# Tb (T-b rev 1, Muon group split) — closed admin master fork (closed_admin:cm), 2026-11-30, first full round
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split.md, md5 6da1cc4c877c053c2d11e3b60f79380d (checked, 47 lines). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD ce54a22).
RULES_AT: 1919c28 HEAD: b60f3cd FRAME_DIFF: read
(Frame diff 1919c28..b60f3cd: CHARTER +3 lines (node 62316800 approval; "signed work moves at once"; node for OH1v4_MSE), SWARM_SETUP +17 (§0c standing jobs). None changes the closed row's items or a BEST_STEP ruling.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
- L191 OBEYED: contract L16 "Nothing about the end loss is claimed (BEST_STEP L191)"; predictions L28 "Proposer, fact-based"; L47 "one-step readings only".
- L24 / L9 OBEYED: the reference is "the full-data best step's order-1 decrease, via the order-1 ray −G_D⁺g_D (F20's corner-d object, a stand-in, never d*)" (L7); restricted rays "[stand-in: order 1; restriction to one group's block of G_D; CGLS 250 iterations, E9 projection, residual logged]" (L24). No stand-in is called the best step.
- L21 / L22 OBEYED as labels: −G_D⁺g_D and its group-restricted blocks use the kernel at the current θ (order 1, frozen); they are named stand-ins (L7, L24, L47), not theory statements.
- L9 / L21 (no ball, damping, radius, fraction as input): the 0.999·ρ̂₃₂ guard is the owner-allowed numerical guard, "labelled cap-set" (L25; charter appendix 2026-11-29); no fraction or radius is an input of a theory object.
- Owner decisions: no bar / no rankings (L7 "Muon is a reference point measured to understand why it works (L11, L392: no rankings)") OBEYED; published Muon unmodified (L22 "`muon.py` 94073fa1…, unmodified, `run_muon`"; L23 "charter §4's split, as P6") OBEYED; new allocations need the owner's yes (L35) OBEYED.

## R-H0p (whole contract): PASS
Options and reading rules restated in BEST_STEP terms:
1. Why question (L3): which parameter group's part of Muon's step carries its one-step decrease at fixed states, and how far each part is from the order-1 ray restricted to that group. A one-step computation at a state against a labelled order-1 stand-in; the theory does not decide it (BEST_STEP gives no per-group statement); allowed.
2. Decision (L10): whether designs treat non-matrix tensors with their own operator/memory rule. Fed by a measured split, not by a theory claim; allowed. No option treats a theory object (R, its edge, d*, χ) as a design choice.
3. Reading rule (L13, L26): shares dec(d_μ)/dec(d), dec(d_a)/dec(d), the interaction term, and fractions against restricted rays, each ±20%, with per-sequence bootstrap errors. Readings of one-step decreases on fresh F at line optima capped by the labelled guard; no estimate is called the quantity, no self-consistency spread is called an error bound (the errors are bootstrap errors on F); allowed.
4. Muon is not a bar: nothing is compared against Muon to pass or fail; Muon's own step is decomposed. The group split is charter §4's (Muon group = 2-D matrices; auxiliary Adam = the rest), not a modified Muon; d_μ and d_a are diagnostic parts of the published step, not a new reference. Allowed.
5. Start condition (L4): runs only after MF3 settles the rate pair; if P6 reports "not located" or "not settled", T-b does not run. This avoids reading an untuned Muon (MF1 L24 "MF1 is **not a tuned Muon**") as a reference. Allowed.
Non-row notes (for the theory admin, not blocking here): (a) if the cap binds for a direction, E8 says the shares compare how far each ray reaches inside the region, not the groups' operators; the cap-set label (L25) is present, but the reading rule could say so. (b) No divergence class is stated for a non-finite one-step value (prediction L31 only); rev 6.1's classes cover training runs, so a line "classified per ESTIMATORS E10 item 5" would close the gap.

## R-H0c: NOT_DONE_BEFORE (PASS)
Checked:
- closed/README.md and closed/SUMMARY.md: no Muon entry; C6 (re-implementations not baselines) is not touched, since published Muon is used.
- active/ON_HOLD_2026-11-28.md: OH1–OH6 and P5 are not about Muon.
- STATUS.json: P6 is the only Muon task (contract_pending_audit, no history); no Tb entry.
- knowledge/muon/FACTS.md: MF1 only (end losses by rate; L24 label "not a tuned Muon"); no per-group measurement.
- knowledge/RUNS.md, knowledge/*/FACTS.md, theory/*.md, $SCRATCH/hn_logs/held: grep for per-group / group-split measurements: none (the held/ hits are code with optimizer param groups, no measurement).
- P6 revs 1–7.1: rates only. P6 rev 7.1 Non-goals: "it does not explain why the auxiliary rate's best lies so high" (P6 rev 7.1 L3).
- F20: SOAP's information/operator split, not per group.
- knowledge R-S2 request R8 (active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md L44–48): "Partial: no task asks which parameters the auxiliary group holds that make its rate dominate, or why." T-b is the task that answers it.
So T-b neither repeats nor settles anything closed or on hold, and it is not flawed by design: it measures what the theory leaves open.

## Row
- R-H9 (closing): N/A, no closure. L4's "T-b does not run and returns to the coordinator" is a start condition, not a closure. PASS.
- R-H14 (loops): new item (L44 "Movement: new item. Stuck loop: no."); STATUS.json has no Tb history. PASS.
- R-H5 (not a repeat; Lookups present and accurate): Lookups L40–44 present: "Tried before: none per group; F20 (SOAP, not per group); P6 (rates). Different: ... Why it can change the answer: if one group carries the decrease, a per-group rule is a design decision with a measured basis." Checked against the search above: accurate. The why-line numbers check verbatim against P6 rev 7.1 L7–L8 ("at most 0.1045 on CE (0.02→0.08) and 3.26 on MSE"; "by 0.19 on CE (0.01→0.08) and by a factor of about 3.9 on MSE (0.005→0.04)") and MF1 L24 (1.4028 − 1.2105 = 0.1923; 13.4774 / 3.4709 = 3.88). PASS.
- R-H1 (object identity): the compared objects are named: Muon's full step d, its group parts d_μ, d_a, and the restricted rays r_μ = −(G_D)_{μμ}⁺g_{D,μ} "[stand-in: order 1; restriction to one group's block of G_D ...]" (L24). The reference is "a stand-in, never d*" (L7). Nothing is called best. PASS.
- R-H3 (truncations): order 1, group restriction, CGLS 250 iterations with residual logged (L24), A/F set sizes (L25), "+1 state, and nothing more" stop (L13). Text-only note: write ρ̂₃₂ as "[truncation: finite K = 32] root-test estimate of R" where it is first used (L25); the order is in the symbol and "as F20", so this is wording, not a missing truncation. PASS.
- R-H4 (baseline/reference): published Muon, `muon.py` 94073fa1…, unmodified, at MF3's tuned pair (L4, L22); the group split is charter §4's (L23); no per-flop comparison is made, so the one-flop-count rule is not engaged; the replay is checked bit-exact against MF3's logged values (L22). The task does not start on the untuned MF1. PASS.
- R-H11 (seeds and states): "1 seed, 2 states per loss, preliminary" (L47); produced fact labelled "(1 seed, preliminary)" (L42). PASS. Note: L43's "a per-group rule is a design decision with a measured basis" may motivate a design, but adopting one needs more seeds (charter §3, seeds).

VERDICT: PASS
QUOTE: bs_optimizer/closed/SUMMARY.md | nothing about any optimizer direction is closed [C6].
QUOTE: bs_optimizer/closed/SUMMARY.md | No stand-in called "best": `s_line`, the diagonal model's optimum and `lbmin` are stand-ins [F3, F6, F8].
R-H0c: NOT_DONE_BEFORE
SIGN gate=Tb role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H0c
ROW: PASS
SIGN gate=Tb role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=6da1cc4c877c053c2d11e3b60f79380d items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
