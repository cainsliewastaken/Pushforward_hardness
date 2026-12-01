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

# Tb rev 2 (delta round, SWARM_SETUP §2a) — closed admin master fork (closed_admin:cm), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md, md5 fbb1131ab1f110f97ac02cb526b528a6 (checked, 64 lines); rev 1 6da1cc4c877c053c2d11e3b60f79380d; diff read in full. Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD fe695f5).
RULES_AT: 1919c28 HEAD: b7ff7d4 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER +3, SWARM_SETUP +17 (§0c), as in round 1; nothing changes the closed row or a BEST_STEP ruling.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
- L191 OBEYED: rev 2 L7 "The split is a measurement of one step, not a theory result"; L20 "nothing about the end loss (L191)"; L3 F17 caveat.
- L9/L21/L24 OBEYED as labels: rays "[stand-in: order 1; block restriction]" (L30), "never d*" (L7); 0.999·ρ̂₃₂ is the owner-allowed labelled guard (L29); no fraction or radius is an input of a theory object.
- Owner decisions: no bar / no rankings (L7) OBEYED; published Muon unmodified (L26) OBEYED; divergence classes (charter appendix 2026-11-29, ESTIMATORS E10 item 5): PARTLY — see R-H0p item 5.

## R-H0p (whole revision): FAIL (text-only fix)
1. Why question (L3): which group's part of Muon's actual step carries the one-step decrease at the tuned pair; "a partial answer to R8 ... the rate dependence over training stays open (F17 ...)". A one-step measurement; allowed.
2. Shares at s = 1 (L28): decreases of Muon's actual step and its group parts on the real loss (F). A measurement of a reference optimizer's step; no estimate called a theory quantity; allowed.
3. Direction quality, scale removed (L29–L31): line optima inside {ρ̂₃₂ > 1} labelled "[truncation: finite K = 32, root-test estimate of R]", bind flags, "cap-set, E8: ray length inside the estimate, not operator quality"; residual change "a convergence indicator, not an error bound". Allowed.
4. Outcome map (L11–L14): decides only whether a design task is opened; "(a) ... no per-group rule is adopted from T-b alone (1 seed; F17)". Muon is not a bar; no theory object is an option. Allowed (but see R-H9 for (b)'s wording).
5. Divergence reading (L32): "Non-finite values are classified per ESTIMATORS E10 item 5 (inside the estimate: a bug, class (ii))". E10 item 5 (theory/ESTIMATORS.md L104–L105): class (i) covers a step where "R is known only by an estimate without an error bound at that step ... Then the verdict is "left R or unclassified", never "inside""; class (ii) is "a non-finite loss from a step known to be inside R". Inside {ρ̂₃₂ > 1} is not known inside R (no error bound; ACCOUNTS (7)), and Muon's s = 1 step is not capped at all. So "inside the estimate ... class (ii)" reads an estimate as R — the owner ruling "never called inside R" (charter appendix 2026-11-29). The practical consequence (find the arithmetic fault) is right by E10 L101's [exact] part (no real singularity on the bench), so the fix is wording only. Same reading appears in Tb_theory.md L71 (round 1); flagged here for the theory admin too.

## Earlier findings (round 1, Tb_closed.md L1–L54), confirmed against the diff
- ρ̂₃₂ label (R-H3 note): FIXED. L29 "inside {ρ̂₃₂ > 1} [truncation: finite K = 32, root-test estimate of R]".
- E8 edge-bound reading (non-row note a): FIXED. L29 "Bind flag per direction and state ...; every capped value labelled "cap-set, E8: ray length inside the estimate, not operator quality"".
- Non-finite class (non-row note b): ADDRESSED, but the class label is wrong (R-H0p item 5).
- R-H11 note on rev 1 L43 ("a per-group rule is a design decision with a measured basis"): FIXED. L12 "no per-group rule is adopted from T-b alone (1 seed; F17)"; L49 rewritten.

## R-H0c: NOT_DONE_BEFORE (PASS)
Re-checked on the changed parts at HEAD: knowledge/muon/FACTS.md has MF1 only (no MF3 section; grep "^## MF"); knowledge/RUNS.md Muon rows L361, L365–366, L375–376 are end losses against lr_M or the aux rate (P6), none per group; closed/README, closed/SUMMARY, ON_HOLD: no Muon entry; STATUS.json: no Tb entry. The why-line numbers check verbatim against RUNS.md L375–376 (CE aux 0.01 → 0.08: 1.4028 → 1.2105; MSE aux 0.005 → 0.04: 13.4774 → 3.4709; 13.4774 − 3.4709 = 10.0065). Not a repeat; not flawed by design; not touching a closed or on-hold item.

## Row
- R-H9 (closing): FAIL (text-only). L10 "or R8's step-level part is closed with one rule kept" and L49 "(b) closes R8's step-level part". Outcome (b) is a negative result (aux share < 0.3) from one seed at 2 states per loss; rubric R-H9: "A negative result from one seed, one state, an untuned baseline or a bugged setup is a fact with caveats, not a closure"; closed/SUMMARY L23. L13 itself is fine ("No per-group design task; R8's end-loss part stays open"); only the "closed/closes" wording is the finding.
- R-H14 (loops): PASS. L50 "Movement: new item. Stuck loop: no."; STATUS.json has no Tb entry or history.
- R-H5 (Lookups present and accurate): PASS. Decision (L9–L17), Needed? (L19–L23), Lookups (L46–L50) present; "Tried before: none per group; F20 (SOAP, not per group); P6 (rates)" accurate at HEAD (R-H0c above); F17 added (L48). The (b) clause in L49 is the R-H9 finding.
- R-H1 (object identity): PASS. d = θ_{k+1} − θ_k captured from `run_muon` (L27; `bench/bso.py` L521 checked); d_μ = P_μ d, d_a = P_a d; r_x named stand-ins (L30); `stepgap.cg` at `bench/stepgap.py` L94 (checked). Nothing called best.
- R-H3 (truncations): PASS. finite K = 32, order 1, block restriction, iteration count 250 with 64/250 snapshots (L29–L31).
- R-H4 (reference): PASS. Published Muon `muon.py` 94073fa1…, unmodified, charter §4's split (L26–L27), at MF3's pair only (L4); no per-flop comparison.
- R-H11 (seeds and states): PASS for labels (L53 "1 seed, 2 states per loss, preliminary"; L48 produced fact "(1 seed, preliminary)"); the use of (b) as a closure is R-H9.

VERDICT: BLOCK (text-only; SWARM_SETUP §2a: confirm against the diff, no full round)
Required fixes:
1. L10 and L49: replace "R8's step-level part is closed" / "(b) closes R8's step-level part" with e.g. "(b) answers R8's step-level part provisionally (1 seed, preliminary; a fact with caveats); no per-group design task now".
2. L32: replace "(inside the estimate: a bug, class (ii))" with e.g. "class (i) "left R or unclassified" unless the step is shown inside R (inside {ρ̂₃₂ > 1} is not); a non-finite value after a finite real step is arithmetic on this bench (E10 L101), and the fault is found and fixed before any result of that code is used".
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.md | or R8's step-level part is closed with one rule kept
R-H0c: NOT_DONE_BEFORE
SIGN gate=Tb role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H0c
ROW: FAIL
SIGN gate=Tb role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=fbb1131ab1f110f97ac02cb526b528a6 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# Tb rev 2.1 (text-only confirmation, SWARM_SETUP §2a) — closed admin master fork (closed_admin:cm), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.1.md, md5 bd6935287df87ace04aeed5c4978969c (checked); rev 2 fbb1131ab1f110f97ac02cb526b528a6; diff rev 2 → rev 2.1 read in full (L1–2, L4, L10, L12, L15–16, L32–34, L51, L67–74). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 0a17ea7).
RULES_AT: 1919c28 HEAD: 0a17ea7 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER +3 (node approvals, signed work moves at once), SWARM_SETUP +17 (§0c); nothing changes the closed row or a BEST_STEP ruling.)

## The two rev 2 fixes
- Fix 1 (R-H9, "closed"/"closes" for outcome (b)): CONFIRMED. rev 2.1 L10 "or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9)"; L51 "(b) answers R8's step-level part provisionally (1 seed; a fact with caveats)". `grep -i clos` on rev 2.1: only L10 "not a closure" and the CHANGES list (L66, L69–70); no closure language remains.
- Fix 2 (E10 class of a non-finite value): CONFIRMED. rev 2.1 L33 "Non-finite values are classified per ESTIMATORS E10 item 5: class (i) "left R or unclassified" unless the step is shown inside R (inside {ρ̂₃₂ > 1} is not shown inside R; Muon's s = 1 step is not capped). A non-finite value after a finite real step is arithmetic on this bench (E10 L101), and the fault is found and fixed before any result of that code is used." Matches theory/ESTIMATORS.md L104 (class (i), "never "inside"") and the [exact] no-real-singularity statement. Text-only, non-blocking: that statement is at ESTIMATORS L102 at HEAD (file changed at 31d8cd8), not L101.

## R-H0p on the changed lines: PASS
1. L12 (a): the ray fraction read only where r_a is converged and d_a's line optimum is not cap-set, else (c). A gating rule on a stand-in (r_a, labelled at L30); it removes the case where a cap-set or unconverged value would decide (E8). Allowed.
2. L15–16 thresholds/precision: a share whose 90% per-sequence bootstrap interval on F straddles 0.5 or 0.3 reads as (c). This is a sampling interval of a measured share on F, used only to keep the outcome undecided; it is not called an error bound on a theory quantity. Allowed.
3. L32: the solve-error sentence now says (a) uses the rays only when converged; "a convergence indicator, not an error bound" kept. Allowed.
4. L33: per fix 2. Allowed.
5. L34: per-direction log of 1 < 0.999·ρ̂₃₂ at s = 1, labelled "Muon's step left the estimate (E10 class (i), unclassified): a reading of the real loss outside the estimated region, a fact about Muon's step, not about the theory". Consistent with E10 class (i) and charter appendix 2026-11-29 (never called inside R); the 0.999 guard is the owner-allowed labelled guard. Allowed.
6. L1–4, L67–74: version and status lines and the CHANGES list; no claim. No reference is a bar, no §8 claim, no theory object offered as an option.

## R-H0c and the row on the changed parts
- R-H0c: NOT_DONE_BEFORE, unchanged (only text changed; MF3 still the start condition, L4).
- R-H9: PASS (fix 1). R-H14: PASS (L52 unchanged, new item). R-H5: PASS (Lookups L48–52 accurate; L51 rewritten per fix 1). R-H1: PASS (r_a, d_a as in rev 2; stand-ins labelled). R-H3: PASS (finite K = 32, 64/250 iterations). R-H4: PASS (published Muon, charter §4 split, unchanged). R-H11: PASS (1 seed, preliminary; (b) a fact with caveats).

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.1.md | answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9)
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
R-H0c: NOT_DONE_BEFORE
SIGN gate=Tb role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=bd6935287df87ace04aeed5c4978969c items=R-H0c
ROW: PASS
SIGN gate=Tb role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=bd6935287df87ace04aeed5c4978969c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# Tb rev 2.2 (text-only confirmation, SWARM_SETUP §2a) — closed admin master fork (closed_admin:cm), 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, md5 8d32940bed856ac2b553a5ff10d6c772 (checked); rev 2.1 bd6935287df87ace04aeed5c4978969c; diff rev 2.1 → rev 2.2 read in full. Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD d139462).
RULES_AT: 1919c28 HEAD: d139462 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER +3 (node 62316800 approval, signed work moves at once, node for OH1v4_MSE), SWARM_SETUP +17 (§0c); nothing changes the closed row or a BEST_STEP ruling.)

## Diff rev 2.1 → rev 2.2: as stated (two substantive text changes plus bookkeeping)
- L1–2 (title rev 2.2; RULES_AT HEAD f4e00a4): bookkeeping. OK.
- L4 (status names rev 2.1 bd693528… as predecessor): bookkeeping. OK.
- L12 (Decision (a)) reordered: (a)'s reading and action first ("the non-matrix group carries Muon's decrease with a good direction. Open a design task ..."), the convergence/cap-set gating and the fallback "the outcome on that loss is (c)" last. Same conditions as rev 2.1 (aux share ≥ 0.5 at both states and fraction ≥ 0.5, fraction read only where r_a is converged and d_a's line optimum is not cap-set). The reorder removes rev 2.1's reading in which "Open a design task" could attach to (c); L14 "(c) otherwise: recorded as a fact; no task." now agrees. OK.
- L33 cite "E10 L101" → "E10 L102": checked at HEAD, theory/ESTIMATORS.md L102 is the [exact] item-5 statement ("For d∈R the outputs on the whole segment are the convergent series ... On real weights the bench network has no real singularity"). Correct; my rev 2.1 note is satisfied.
- L75–78 CHANGES (7, 8): records the two changes above. OK.
- Nothing else changed.

## R-H0p on the changed lines: PASS
1. L12: a gating rule on the stand-in ray r_a (labelled); (a) opens a task whose first step is a measurement, "no per-group rule is adopted from T-b alone (1 seed; F17)". No reference used as a bar, no theory object offered as an option, no §8 claim. Allowed.
2. L33: unchanged content (E10 class (i) "left R or unclassified"); only the line cite. Allowed.
3. L1–4, L75–78: no claim.

## R-H0c and the row on the changed parts
- R-H0c: NOT_DONE_BEFORE, unchanged (text only; MF3 still the start condition, L4).
- R-H9: PASS (L10 "a fact with caveats, not a closure"; `grep -i clos` finds L10, L23 "Nothing closed or on hold" (the R-H0c lookup, correct) and the CHANGES list; no closure language). R-H14: PASS (new item). R-H5: PASS (Lookups unchanged, accurate). R-H1: PASS. R-H3: PASS. R-H4: PASS (published Muon, charter §4 split). R-H11: PASS (1 seed, preliminary).

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9)
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
R-H0c: NOT_DONE_BEFORE
SIGN gate=Tb role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0c
ROW: PASS
SIGN gate=Tb role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=8d32940bed856ac2b553a5ff10d6c772 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# format: DECISION from Tb_active.md (no verdict change), 2026-11-30 16:19
DECISION: whether a design task is opened to give the non-matrix tensors (embedding, head, LayerNorm) their own rule in our design (OH1 v4 and later apply one per-tensor rule to all tensors), or R8's step-level part is answered provisionally with one rule kept (1 seed, preliminary: a fact with caveats, not a closure, R-H9).
