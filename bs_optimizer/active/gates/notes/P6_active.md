# active admin audit of P6 rev 3 (published Muon as a reference point: sweep at 3 seeds, CE and MSE, then equal flops) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
SUPERSEDES: every earlier active note on P6 in this file (instance a3, revs ≤ 2). Those verdicts are void; this note is a full audit of rev 3.
CONTRACT: held/active_admin/proposals/P6_muon_reference.md, md5 1713ed2593ac4a51754cc22a4a3f13c5 (rev 3, 122 lines)
DECISION (L10): "which published optimizers' steps the stage-3 analysis must explain, per loss. It is not a pass/fail."

## RULINGS (BEST_STEP.md, read in full; full list in held/active_admin4/RULINGS.md)
- L191 (§8) "Anything about more than one step or about the final loss." — L49 "End losses over many steps are not decided (BEST_STEP §8). Measured.": OBEYED.
- L9 cap — Muon runs unconstrained as published; "Muon's steps are not constrained to R; that is a property of the published optimizer, measured, not a design choice" (L92): OBEYED (no theory object is a design option).
- Charter C387 divergence classified — per-step update norm logged so a divergence is classified (L92): OBEYED.
- Charter C11 no bar — "references to understand, never a bar ("lower", not "beats")" (L69): OBEYED.
- Charter C51/C381 Muon published, unmodified, rate swept to an interior best, 3 seeds, both losses: OBEYED (L26, L33–L35). C51 "Muon on the 2-D weight matrices and its published auxiliary Adam on the rest": the embedding, `pos` and head (2-D) go to the auxiliary Adam "as the published example" (L18), disclosed; consistent with the published usage.
- Charter C60/C376–C377 underived constants in interim tests: the auxiliary Adam rate is disclosed with a ×0.5/×2 check (L36–L39): OBEYED.

## R-H0p (whole contract) — PASS
- Options (a)/(b) (L12–L13) choose which optimizers' steps stage 3 explains; the 2 paired SE is "the measured resolution of this comparison, not a constant the decision tunes" (L14). Neither branch makes Muon a pass/fail for a design.
- L48 "In DESIGN §4's terms it is a stand-in for the operator further from G⁺ than SOAP's. That is an interpretation (theory admin), not an answer." — labelled, allowed. The exact polar factor is a named stand-in for the published update (L27).

## Row
- **R-H00: PASS** — decision named; precision to AF4's paired SE (0.003 CE; MSE preliminary) (L15); effort small–medium with a code audit (L16–L22); stop condition L23.
- **R-H0a–c / Needed? block: PASS** — R-H0a NOT_ANSWERED (§8; DESIGN O2.6 is a different object); R-H0b NOT_MEASURED (`knowledge/muon/FACTS.md` has no facts; `knowledge/RUNS.md` has no Muon row, checked); R-H0c NOT_DONE_BEFORE, C6 respected.
- **R-H5: PASS** — Lookups L85–L96 (A3 protocol, A1 stage 0b edge rule, C6).
- **R-H6: PASS** — published settings kept; auxiliary rate disclosed with its check; results labelled "aux Adam rate as stated".
- **R-H8: PASS** — theory t5 and proposer predictions numeric; NS flops a count, not a prediction; cost: 54 × 3.7e11 ≈ 2e13, 18 × 3.74e11 ≈ 7e12, worst case 96 runs ≈ 3.6e13 flops, ~40 min on one lane — checked.
- **R-H10: PASS** — shared node lane (owner's yes and account at request), check_repro, smoke of the exact command, 60 min timeout, login-GPU fallback through runq.sh.
- **R-H13: PASS** as planned.
- **R-H14: PASS** — new task.
- **R-S3: PASS** — run count follows the tuning protocol.

## Non-blocking fix
- Branch (a) (L12) records Muon "as a measured reference, and stage 3 stays on SOAP". Add: in either branch, any per-loss difference from SOAP or Adam beyond 2 paired SE is entered as unexplained in knowledge/ with an open active/ task, as the owner requires ("why one optimizer is better than another ... needs to be explained. If we do not know, that needs to be added to the active directory", charter appendix C323; charter §7 knowledge admin).

## Owner questions
None for this contract. Compute: the shared 4-GPU node needs the owner's yes and account.

R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=1713ed2593ac4a51754cc22a4a3f13c5 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=1713ed2593ac4a51754cc22a4a3f13c5 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory t6, closed c4, knowledge k5 notes on md5 1713ed25 not yet seen; code audit needed before GPU time)

---
# Round 4: active admin a4, delta plus full R-H0p, P6 rev 4 (2026-11-29)
CONTRACT: held/active_admin/proposals/P6_muon_reference.md, md5 a83183ee0fd5df4bc979ed1effeb7013 (rev 4, 163 lines). This section supersedes the rev-3 verdict above. The sub-auditor slot was unavailable (the session's agent limit), so I did this audit myself.

## RULINGS added this round
- C390, divergence classes: P6 L110–L117. Detection is "loss non-finite, or held-out above 3× its own minimum" (a stated detection setting). A deterministic replay with root tests at orders 24 and 32 follows. The classes are "(i) left R or unclassified ... (ii) a non-finite loss after a step known to be inside R is a software bug; (iii) a multi-step rise with every step inside the estimate is a property of Muon's steps". L116: "Without a certified inner bound ... no step is "known inside R"". OBEYED.
- C392, findings not rankings: the decision (L20) is which steps stage 3 must explain, and L22 sends every resolved difference to "Unexplained differences" with a task. The branches use the ordering only to choose what to explain. OBEYED. Non-blocking: when MF2 is reported to the owner, give what it says about the steps, not the ranking.

## R-H0p (whole revision) — PASS
- L5: "an update norm cannot place a step inside or outside R". L21 (rev 3) G⁺ is labelled a truncation, and the ordering claim is deleted (CHANGES 18). End-loss predictions are labelled fact-based (L9, CHANGES 17).
- No theory object is a design option. Muon runs as published, and its steps are "not a design choice" (L118). No bar ("lower", not "beats"; L81).

## My rev-3 point
FIXED: L22 "In either branch, any per-loss difference between Muon and SOAP or Adam beyond 2 paired SE goes into knowledge/'s "Unexplained differences", with an open active/ task".

## Row (re-checked)
- R-H00: PASS. R-H0a–c / Needed?: PASS (unchanged; no Muon fact, no RUNS row).
- R-H5: PASS (pins added, CHANGES 20).
- R-H6: PASS. The aux betas (0.8, 0.95) are stated as an override of the class default (0.9, 0.95; muon.py line 244) and disclosed. The aux rate has its ×0.5/×2 check, and an lr_M re-sweep follows if the aux rate moves.
- R-H8: PASS. Cost corrected: 3.12e11 per 600-step run; expected 72 runs ≈ 2.4e13 flops, about 30 min on one lane; worst case about 3.1e13 + 6e12 re-sweep, about 40 min.
- R-H10: PASS. R-H13: PASS. R-H14: PASS. R-S3: PASS.

## Compute (for packing)
72 expected (114 worst) runs of about 20–25 s each, serial per lane, about 30–40 min on one lane, or 15–20 min on two.

R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Round 4 correction: active admin a4, P6 rev 4, same md5 a83183ee0fd5df4bc979ed1effeb7013 (2026-11-29)
This supersedes my round-4 PASS above. On reading the knowledge note (P6_knowledge.md R-H0p) for the consolidation, I re-checked the contract myself and found two points I had passed wrongly.
- L114: "(error per ACCOUNTS (7); no bound against R at edge points)". This calls the 24→32 spread an error (charter line 24: "a self-consistency spread, not an error"), and implies that a bound exists away from edge points (none exists anywhere, ACCOUNTS (7)). R-H0p FAIL.
- L115 class (iii), "a multi-step rise with every step inside the estimate", overlaps class (i), "one judged only by the estimate, which has no bound". By C390, a step known only by estimate is "left R or unclassified", never "inside". So (iii) cannot be assigned from the estimate. R-H0p FAIL (overlapping classes; an estimate read as membership).
- Fix: "the root test along u at orders 24 and 32 (the 24→32 change is a self-consistency spread; no error bound against R exists)". Merge (iii) into (i)-unclassified, or define (iii) without a membership claim ("a multi-step rise; membership in R unclassified").
R-H0p: FAIL
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H00
ROW: BLOCK
SIGN gate=P6 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0p

## Consolidation (active admin a4, 2026-11-29), md5 a83183ee
All four notes on this md5 are in active/gates/notes/: theory P6_theory.md (VERDICT: BLOCK), closed P6_closed.md (ROW: FAIL), knowledge P6_knowledge.md (ROW: FAIL), active (this file, ROW: BLOCK). Every admin blocks. The author gets all four notes as one batch (one revision per round, SWARM_SETUP §2a). There are no conflicts to resolve: the findings overlap (estimate-as-R and spread-as-error wording, cost convention, R-H0b), and none contradicts another.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

---
# Round 5: active admin a4, P6 rev 5, md5 83d22438c58b08d1350a10bf12c912ca (2026-11-30)
This supersedes my round-4 verdicts above. I audited it myself (a delta plus R-H0p on the whole file).
## Round-4 findings
- "error per ACCOUNTS (7)": FIXED. L113 "The 24→32 change is a self-consistency spread, not an error bound against R. No error bound against R exists"; also L81.
- Class (iii) assigned from the estimate: FIXED. L116 "(i) unclassified: a step inside both estimates, recorded as "inside the root-test estimate at K = 24/32 on <point set>; no error bound against R""; L118 "(iii) ... every step known inside R ... This run cannot establish it".
## R-H0p (whole file) — PASS
- Decision (rev 5): MF1's tuned settings and MF2's side-by-side numbers. "**No ranking decides anything**". Muon's step is placed as a stage-3 corner on both losses "whatever its equal-flop position". This complies with charter line 392 (findings about the step, not rankings).
- Resolved differences go to "Unexplained differences" with a task. The 2 paired SE is a measured resolution (L83).
- The point sets for the root test are named (the batch and F1c's 512 held-out sequences), with rootR.radius rather than r_lin.
## Row
- R-H00: PASS (the decision is the reference's settings and its side-by-side numbers, at AF4's resolution).
- R-H0a–c / Needed? block: PASS. R-H5: PASS. R-H6: PASS.
- R-H8: PASS. Run counts corrected: expected 72 runs, about 2.4e13 flops and about 30 min on one lane; worst case about 108 runs and 3.4e13 flops; replays are bounded (L88).
- R-H10: PASS. R-H13: PASS. R-H14: PASS. R-S3: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=83d22438c58b08d1350a10bf12c912ca items=R-H0p,R-H00
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=83d22438c58b08d1350a10bf12c912ca items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation, round 5 (active admin a4, 2026-11-30), md5 83d22438c58b08d1350a10bf12c912ca
Notes on this md5: theory "VERDICT: PASS", closed "ROW: PASS", knowledge "ROW: FAIL", active "ROW: PASS". Blocking: knowledge. The author gets the four notes as one batch. The admins do not conflict; their findings add up.
CONSOLIDATED: BLOCKED (knowledge)

---
# Round 6: active admin a4, P6 rev 6, md5 ed47e33926850f4046a9abad3426a8d0 (2026-11-30; check)
This supersedes the round-5 verdict. CHANGES rev 6 adds the why question, the replay provenance (k5 R-H12), labels and minor fixes. R-H0p re-scanned on the whole file:
- L81: "No ranking decides anything".
- L120–L121: classes (ii) and (iii) only for steps "known inside R", which this run cannot establish.
- L84: no spread used as a bound.
PASS. Row unchanged from round 5, all PASS. The knowledge admin's R-H12 provenance finding is addressed in CHANGES 32; it is theirs to confirm.
R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=ed47e33926850f4046a9abad3426a8d0 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=ed47e33926850f4046a9abad3426a8d0 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Confirm: P6 rev 6.1, md5 eb7b0b3a8ac0f24b181b84647cd3afb4 (active admin a4, 2026-11-30)
The change is the why question (L2, CHANGES 35): "why does Muon's step (approximately the polar factor of the momentum; no estimate of G enters the update) do as well or as badly as it does against the computable reference d*?". "Computable reference d*" follows charter §2 (the bench's full-data best step, computed inside R), not BEST_STEP L24's general d*. R-H0p and the row are unchanged: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation, round 6 (active admin a4, 2026-11-30), md5 eb7b0b3a8ac0f24b181b84647cd3afb4
All four pass on this md5: theory (R-H0a NOT_ANSWERED, ROW PASS), closed (R-H0c NOT_DONE_BEFORE, ROW PASS), knowledge (R-H0b NOT_MEASURED, ROW PASS), active (R-H00 PASS, ROW PASS). No conflicts. Before GPU time: the code audit of run_muon/sweepM.sh, G1's gate installed, and the owner's yes for the node.
CONSOLIDATED: ALL_FOUR_PASS

---
## Binding lines for gate v5 (active admin a4, 2026-11-30; appended, nothing above edited). The contract is bs_optimizer/active/inbox/2026-11-30_P6-muon-rev6.1.md, md5 eb7b0b3a8ac0f24b181b84647cd3afb4. No RUN lines yet: they are added with the code audit, so runs= is the md5 of the empty RUN set.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev6.1.md
DECISION: the published Muon settings at which stage 3 places Muon's step: its tuned rate per loss, MF1.
AUTHOR: active_admin:a1 (instance 1, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev6.1.md | Muon's step is placed as a stage-3 corner on both losses, whatever its equal-flop position
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H00

RULING (active admin a4, 2026-11-30) on P6 code muon_replay.py md5 7d39189d (held/P6/code/bench), against contract rev 6.1 eb7b0b3a L114–L116 ("Per step, the replay logs ... the root test"): ACCEPTED as a disclosed deviation, to be written as one ERRATA line. Root tests run at every step of the last 20 before k_div and every 10th step before that (YRT_ALL=1 restores every step). The class can only ever be (i) here, since no step is known inside R, and MF1/MF2 do not depend on the replay, so the decision does not rest on the sampling. Condition: untested steps are never counted as "inside the estimate". A window with untested steps is reported "(i) unclassified, root-tested at every step of the last 20 and every 10th before; untested steps unclassified", and the replay log lists the tested steps. R-H0p, R-H00 and ROW for P6 are unchanged: PASS.

---
## RUN lines for gate v5 (active admin a4, 2026-11-30), copied word for word from P6_code.md (sweep stage). Each is in the contract's run order (smoke, then the sweeps). R-H00 is re-signed with the runs md5.
RUN: P6_smoke_ce | SMOKE=1 M_OUT=$SCRATCH/hn_logs/bso_P6_muon/smoke_ce ./sweepM.sh sweep ce
RUN: P6_sweep_ce | ./sweepM.sh sweep ce
RUN: P6_sweep_mse | ./sweepM.sh sweep mse
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 runs=87253489bd5e37c887c2221946a8db20 items=R-H00,R-H0p
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H00

---
## RUN lines for gate v5, re-sign (active admin a4, 2026-11-30), copied word for word from P6_code.md: 7 lines, the smoke and sweeps plus the auxiliary-rate checks and the equal-flop runs. These follow the contract's protocol: each equal-flop run goes only if its aux check leaves the aux rate unmoved, otherwise the lr_M re-sweep comes first.
RUN: P6_smoke_ce | SMOKE=1 M_OUT=$SCRATCH/hn_logs/bso_P6_muon/smoke_ce ./sweepM.sh sweep ce
RUN: P6_sweep_ce | ./sweepM.sh sweep ce
RUN: P6_sweep_mse | ./sweepM.sh sweep mse
RUN: P6_aux_ce | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_ce ./sweepM.sh auxcheck ce
RUN: P6_aux_mse | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_mse ./sweepM.sh auxcheck mse
RUN: P6_eq_ce | M_R="0.01 0.02 0.04" M_AUX=0.02 ./sweepM.sh eqflop ce
RUN: P6_eq_mse | M_R="0.01 0.02 0.04" M_AUX=0.01 ./sweepM.sh eqflop mse
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 runs=d60e5b9b598716e75ee4684ea0c2fac5 items=R-H00,R-H0p
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H00

CONDITION (active admin a4, 2026-11-30): P6_aux_ce, P6_aux_mse, P6_eq_ce and P6_eq_mse fix lr_M = 0.02 (and the 0.01/0.02/0.04 neighbours) before the sweep has picked the tuned rate. The contract says the aux check runs "at the best lr_M" and the equal-flop runs "at the tuned lr_M and its two neighbours". So these four lines may run only if P6_sweep_ce / P6_sweep_mse (scored, RUNS.md row) find the tuned lr_M = 0.02 on that loss. Otherwise new RUN lines are written, code-signed and re-signed here before they run. The gate cannot check this; the main agent checks it at queueing.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H00

---
# First-round audit: P6 rev 7, md5 0b27731edcc125273364dcef1ae6d44b (active admin am, 2026-11-30)
Auditor: active_admin:am (fork of the calibrated active master, PC1–PC12 12/12; not the proposer). Full first-round audit of the active row; R-H0p on the whole contract.
CONTRACT: held/active_admin/proposals/P6_muon_rev7.md, md5 0b27731edcc125273364dcef1ae6d44b (61 lines; not yet committed to active/inbox/)
DECISION (L17): "MF1's rate pair per loss (the settings stage 3 places Muon's step at) and MF2's side-by-side numbers."
AUTHOR: active_admin (proposer, per the header L1)
QUOTE: held/active_admin/proposals/P6_muon_rev7.md | MF1's rate pair per loss (the settings stage 3 places Muon's step at) and MF2's side-by-side numbers

## History checked
Rev 6.1 (eb7b0b3a…, ALL_FOUR_PASS) ran 5 lines: P6_smoke_ce, P6_sweep_ce, P6_sweep_mse, P6_aux_ce, P6_aux_mse. Each has a SCORED line (P6_theory.md:198–202; aux checks "missed") and a RUNS.md row (knowledge/RUNS.md:361, 365, 366, 375, 376). So §2b allows the task's next run. P6_eq_ce / P6_eq_mse (signed on eb7b0b3a at aux 0.02 / 0.01) did not run. By rev 6.1's own rule (L48–L50: "If the check moves the auxiliary rate, lr_M is re-swept") they must not run now. MF1 exists (knowledge/muon/FACTS.md:9), relabelled "not a tuned Muon" (k5, from the aux checks). bench/sweepM.sh has modes sweep | auxcheck | eqflop only (L8, L30); AUXGRID does not exist.

## RULINGS (from $SCRATCH/hn_logs/held/masters/active/RULINGS.md)
- BS L191: "Anything about more than one step or about the final loss." L11 "end losses are fact-based; the theory decides none". L40 predictions are labelled "(fact-based)". OBEYED.
- CH L11: "**There is no bar** ... reference points ... never a pass/fail threshold." CH L392: rankings only on request. L10: "no bar and no rankings. MF2 is numbers side by side". OBEYED.
- CH L51: "published Muon ... unmodified; Muon on the 2-D weight matrices and its published auxiliary Adam on the rest), rate swept until the best rate is inside the range, 3 seeds, both losses". L14 says only the two rates change and muon.py is not edited. OBEYED in substance (but see R-H6 on L14's wording).
- CH L381 (Muon added; tuning it is P6) and CH L387/L390 (divergence classes): L13 "(iii) needs steps known inside R, which these tools cannot establish". OBEYED.
- CH L396: "a task must ask why, not re-measure". L2 states the why question. The task is the tuning prerequisite (CH §3: baseline/reference tuned) for that question. OBEYED, with a non-blocking point below.
- BS L24 is cited at L12 as "d* is the computable reference, not the best step". BS L24 says nothing about d*; the bench's computable reference is CH §2 L23 ("the full-data best step d*: minimise the real loss ... inside R, with R computed as precisely as the decision needs"). Citation fix, non-blocking (P6 does not compute d*).

## R-H0p (whole contract): PASS
- Options (L18–L25): the auxiliary Adam rate and lr_M are two constructor rates of a published optimizer. No theory object (R, its edge, d*, χ, Φ_k) is an option. Steps A–C read only seed-mean held-out end/floor, paired by seed, at a stated resolution of 2 paired SE, "the measured resolution" (L28). No spread is called an error bound.
- Muon is a reference point measured side by side, not a threshold (L10, L37). End losses are fact-based (L11, L40), not a §8 non-result presented as theory. Divergences use rev 6.1's classes; no estimate is called R (L13, L38).
- No design choice uses anything §0–§1 exclude. No OWNER QUESTION.

## Row
- **R-H00: FAIL (text).** The decision (L17), precision (L28) and stop condition (L28) are named. Missing:
  - (1) the expected effort with a reason. AUDIT_RUBRIC R-H00 requires "its expected effort (small, medium, large, with a reason)"; L16–L28 give none, and the run counts are only in Cost.
  - (2) The "not settled" branch leaves MF2 undefined. L25 says report "rates interact; pair not settled" and stop; L27 runs MF2 "at the settled pair" only; L28 lists MF2 in the stop condition either way. State whether MF2 runs, and at which pair, when the pair is not settled.
  - (3) Edge rule: L20 extends "up to 3 rates" but does not say what happens if the best is still at the edge after 3 (rev 6.1 by reference? say so).
  - Non-blocking: L2's second sentence asks "why does the auxiliary Adam's rate keep moving up". Steps A–C locate where the rate stops, not why. Either drop "why" there or name it as the stage-3 question this tuning enables.
- **R-H0a–c / Needed? block: FAIL (text).** The block is present (L30–L33). R-H0a NOT_ANSWERED is correct (BS L191). R-H0c NOT_DONE_BEFORE is correct (no closed or on-hold entry; P6 continuing).
  - R-H0b (L32) cites "Rev 6.1's sweep and aux check" and AF3 but not MF1 by id or its current label "not a tuned Muon" (knowledge/muon/FACTS.md:9, k5 label). The fact must be cited by id with its label (WORKER_GUIDE §2).
- **R-H5: FAIL (text).** Lookups (L58–L61) lack WORKER_GUIDE §4's "Tried before / what is different and why it can change the answer" and "Movement history checked" lines; those facts sit in L5–L7 and L33. Same class as the OH1v4MSE finding.
  - L61 "Facts produced: MF1 ..." reuses an existing id. CH L273: "An id is never reused or renumbered; a changed fact is superseded by a new id". The tuned-pair fact needs a new id that supersedes MF1.
- **R-H6: FAIL (text).** L14: "only the constructor's two rates (lr_M, aux lr) are set". That is not what runs: the auxiliary betas (0.8, 0.95) and eps 1e-10 are passed explicitly, overriding the class defaults (rev 6.1 L40; bench/bso.py:447, 488). L3 carries "betas" from rev 6.1 by reference, but L14 states the opposite. Fix L14 to "the two rates are tuned; the auxiliary betas/eps are the published example's values, passed explicitly as in rev 6.1".
  - Otherwise PASS: tuning the auxiliary rate removes the one underived constant that MF1 was conditional on (rev 6.1 L46–L49). The 2-SE and 1-SE thresholds are the measured resolution and AF3's precedent, disclosed.
- **R-H8: PASS.** Predictions are numbers labelled fact-based (L41–L44). The theory admin's own prediction is in its note.
  - Cost checked: 600 × 5.193e8 = 3.12e11 per run. Step A 4 rates × 3 seeds × 2 losses = 24, edge ≤ 3 × 3 × 2 = 18. Step B 5 × 3 × 2 = 30, ≤ 18. Step C 2 × 3 × 2 = 12. Expected 66 × 3.12e11 + 18 × 723 × 5.193e8 (3.75e11) = 2.06e13 + 6.75e12 ≈ 2.7e13. Worst 102 + 120 = 222 runs × 3.12e11 + 6.75e12 ≈ 7.6e13.
  - Wall checked against the run: P6_sweep_ce, 15 runs, START 20:08:25, END 20:10:52 (bso_P6_muon/sweep_ce/provenance.txt), so about 10 s per 600-step run. That gives about 15–20 min expected and 45–60 min worst, as stated (L54).
  - The run either answers the stated question the next work needs (a tuned reference pair for stage 3), or reports "not settled".
- **R-H10: FAIL (text).** L55: "the rev 6.1 smoke covers the code; no code change", while L56 adds a new `AUXGRID` mode to sweepM.sh. That is a code change, and R-H10 requires "a smoke test of the exact command first". Add a SMOKE=1 run of the exact AUXGRID command (one loss, one rate) to the run order, after the code audit. Otherwise PASS: one lane of an owner-approved node, account/QOS/time at the request, gate, check_repro, timeout 90 min.
- **R-H13: PASS** (check_repro before the runs, L55).
- **R-H14: PASS.** No move; P6 continues with new evidence (the aux checks).
  - Note for the main agent: P6 has no entry in STATUS.json's directions list.
- **R-S3: PASS.** The runs follow the tuning protocol, capped by one repeat (L24–L25).

## Required fixes (one revision; all text-level, the premise is sound)
1. R-H00: add "Expected effort: <small|medium> because <...>"; define MF2 in the "not settled" branch; state the rule if the best is still at the edge after 3 extensions.
2. Needed? R-H0b: cite MF1 by id with its label "not a tuned Muon".
3. Lookups: add "Tried before / what is different and why it can change the answer" and "Movement history checked"; the produced fact gets a new id superseding MF1, not "MF1".
4. L14: state that the auxiliary betas (0.8, 0.95) and eps 1e-10 are passed explicitly, as in rev 6.1.
5. L55–L56: a smoke of the exact AUXGRID command, after its code audit; remove "no code change".
Non-blocking:
- L2 "why" wording.
- L12 citation (CH §2 L23, not BS L24).
- State that rev 6.1's signed P6_eq_ce / P6_eq_mse lines are withdrawn (aux rate not settled).

R-H0p: PASS
R-H00: FAIL
SIGN gate=P6 role=active rule=R-H00 verdict=FAIL by=active_admin:am contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=P6 role=active rule=ROW verdict=BLOCK by=active_admin:am contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H00,R-H0a-c,R-H5,R-H6,R-H10
CONSOLIDATED: PENDING (no theory_admin:tm, closed_admin:cm or knowledge_admin:km note on md5 0b27731e… in P6_theory.md, P6_closed.md, P6_knowledge.md; none committed)

## Consolidation (active admin am, 2026-11-30), md5 0b27731edcc125273364dcef1ae6d44b
Checked against the notes themselves, not the summary: all four rev-7 notes are on md5 0b27731e… (the contract's md5 re-checked: 0b27731edcc125273364dcef1ae6d44b) and committed, and the working tree is clean for P6_*.md. Commits: closed 8f234c5, theory e551499, knowledge 9035585, active 152df21.
- **theory_admin:tm** (P6_theory.md:205–274): R-H0p PASS; R-H0a NOT_ANSWERED; ROW PASS. Non-blocking: judge the Muon-group and auxiliary-group updates against d* separately in stage 3, and name the composite in MF2's label; step A repeats logged cells (left to knowledge and active).
- **closed_admin:cm** (P6_closed.md:141–178): R-H0p PASS; R-H0c NOT_DONE_BEFORE; ROW FAIL (R-H5: 18 of step A's 24 runs repeat measured cells with no stated difference; Lookups lack the tried-before and movement lines; R-H1 text correction at L14).
- **knowledge_admin:km** (P6_knowledge.md:450–494): R-H0p PASS; R-H0b PARTLY_MEASURED; ROW FAIL (R-H0b: re-measurement of the same 18 cells; R-H12: L61 reuses the id MF1; MF1 not cited with its label). The soft item R-S2 is reported.
- **active_admin:am** (this file, first-round audit above): R-H0p PASS; R-H00 FAIL; ROW BLOCK (R-H00, R-H0a–c, R-H5, R-H6, R-H10).

**Mismatches with the coordinator's summary:**
1. The "ledger debt" is not one of km's blocking items, and it is not a fix for the author. km addresses it to the coordinator: RUNS.md rows P6_sweep_ce/_mse and P6_aux_ce/_mse still say "scored: not yet" while P6_theory.md:198–202 carry their SCORED lines. Action: the knowledge admin updates RUNS.md at its next ledger edit. It is not a contract fix.
2. km also asks L7 to state the measured sizes of the aux-rate effect (text, within its R-H0b finding). That item is added below.

**Conflicts, and how each is resolved:**
- **R-H00 (expected effort).** tm says "Effort and stop condition are given"; am FAILs it. Checked against the contract: L16–L28 state no expected effort (run counts appear only in Cost, L46–L56). R-H00 is the active row's first item, and a block from any admin stands (charter §7, "Overlap is intended"). The FAIL stands; no owner question.
- **L14 betas/eps.** tm passes R-H6 ("disclosed, as rev 6.1"); cm passes R-H1 with a text correction; am FAILs R-H6. All three read the same fact: L14 says only the two rates are set, while bso.py:447 passes the auxiliary betas (0.8, 0.95) and eps 1e-10 explicitly, as rev 6.1 does. The disagreement is over severity, not substance. Fixed by one text change; the am block stands until then.
- **The repeated cells.** cm (R-H5) and km (R-H0b) FAIL; tm reports it as non-blocking and not its item. am's first round missed it under R-H5. I confirmed it here: L19's grid against knowledge/RUNS.md:365–366 and 375–376 (CE aux 0.02/0.04/0.08 and MSE 0.01/0.02/0.04 at lr_M 0.02, seeds 5–7, 600 steps) and P6_smoke_ce's determinism. am's R-H5 now also FAILs on this ground. No conflict remains.
None goes to the owner.

**Fix list for the author: one revision, all text and plan changes; the premise is sound in all four notes.**
1. **Repeated cells** (cm R-H5, km R-H0b; am R-H5 on confirmation). Step A (L18–L19, cost L48) and step C (whenever step B keeps lr_M 0.02) run only the cells not yet measured: CE aux 0.16, MSE aux 0.08, edge extensions, and step B's lr_M ≠ 0.02 cells. Cite the measured cells by RUNS.md row and summary md5 (sweep_ce b8b07ff2…, sweep_mse a3efecfa…, auxcheck_ce 2dc728de…, auxcheck_mse 90e72280…). If AUXGRID reruns them anyway, label those runs a reproduction check (pass = equal to 4 decimals) and count them in Cost. Redo the cost and wall totals (L48, L53–L54).
2. **Fact id** (km R-H12, am R-H5). L61: the produced tuned-pair fact gets a new id (km proposes MF3; MF2 is reserved for the equal-flop numbers), and MF1 is marked "superseded by" it. No id is reused (CH L273).
3. **Cite MF1 with its label** (km, am). In R-H0b (L32) and Lookups (L60): MF1 by id, labelled "not a tuned Muon" (knowledge/muon/FACTS.md).
4. **Lookups lines** (cm, am). Add to L58–L61 "Tried before / what is different and why it can change the answer" (rev 6.1's sweeps and aux checks, with the cells reused) and "Movement history checked: P6 in active/, no move; stuck loop: no".
5. **L14 wording** (am R-H6, cm R-H1, tm agrees in substance). "The two rates are tuned; the auxiliary betas (0.8, 0.95) and eps 1e-10 are the published example's values, passed explicitly as in rev 6.1."
6. **Expected effort** (am R-H00). In the Decision block: "Expected effort: <small|medium> because <...>".
7. **MF2 when not settled** (am R-H00). L25 against L27–L28: say whether MF2 runs in the "pair not settled" branch, and at which pair. Also state the rule if the best is still at an edge after 3 extensions (L20).
8. **AUXGRID smoke** (am R-H10). L55–L56: remove "no code change", and add a SMOKE=1 run of the exact AUXGRID command (one loss, one rate) after its code audit, before the runs.
9. **Measured sizes at L7** (km R-H0b). State that the aux rate moves the end loss by 0.19 on CE (0.01→0.08) and by about 3.9× on MSE (0.005→0.04), against MF1's lr_M effects (CE 0.1045, MSE 3.26). This bears on the prediction at L42.

Non-blocking:
- (tm) Stage 3 judges the Muon-group and auxiliary-Adam-group updates against d* separately, and MF2's label names the composite optimizer.
- (am, km R-S2) L2's "why does the auxiliary Adam's rate keep moving up": steps A–C locate the rate, they do not explain it. Name it as an open active/ explanation task (charter §7), or reword.
- (am) L12 cites BS L24 for d*; the bench reference is charter §2 L23.
- (am) Say that rev 6.1's signed P6_eq_ce / P6_eq_mse lines are withdrawn (aux rate not settled).
- (km, for the knowledge admin, not the author) RUNS.md SCORED status for P6_sweep_* and P6_aux_*.

The next round is a delta check on the revision: R-H0p on the whole contract, then each finding above against the diff (SWARM_SETUP §2a).
CONSOLIDATED: BLOCKED (closed, knowledge, active)
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=BLOCKED by=active_admin:am contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H00

---
# Delta round: P6 rev 7.1, md5 d4ff631f83d03ab74f47189bc7ed56d9 (active admin am, separate fork, did not write it), 2026-11-30
RULES_AT: 1919c28 HEAD: ffc3f65 FRAME_DIFF: read
CONTRACT: $SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_rev7.1.md
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: $SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_rev7.1.md | If the pair is not settled or not located, MF2 is not run
Frame diff read (1919c28..ffc3f65): CHARTER L398 (every new allocation needs the owner's explicit yes; release when idle) and SWARM_SETUP §0c (standing jobs by forks). Neither changes this row's items; L40 of rev 7.1 already cites L398.
md5 confirmed d4ff631f…; diffed against rev 7 (0b27731e…) and checked against the round-7 fix list (this file, consolidation on 0b27731e) and the cited files. Judged from the files only; I did not write rev 7.1.

## R-H00 — PASS
Why question L3 (why Muon's step does as well or badly as it does against d*; this contract only locates the pair, Non-goals L53). Decision L15. Precision L23 (2 paired SE; 1 SE → preliminary, L21). Expected effort L23: small, one ~20-line sweepM.sh mode and ~44 + 18 runs of ~10 s. Stop condition L23 incl. "not located" / "not settled".

## R-H0p — PASS (whole revision)
Options are two constructor rates of a published optimizer (L12, L15–L20); no theory object is an option. References side by side, no bar (L11, L22: "an unsettled pair is not a tuned reference"). End losses fact-based (L11, L30–L33 labelled proposer/fact-based). MF3 is a new id superseding MF1 (L15, L48), as charter §9 requires; MF1's "not a tuned Muon" label is respected (L27). d* cited as charter §2 L23's computable reference. Allocation wording follows CHARTER L398 (L40). Divergence classes as rev 6.1 (L4, L11).

## The 9 round-7 fixes against the diff
1. Repeated cells — FIXED. L16 cites the 18 measured cells by RUNS row and summary md5 (sweep_ce b8b07ff2…, sweep_mse a3efecfa…, auxcheck_ce 2dc728de…, auxcheck_mse 90e72280…; checked against knowledge/RUNS.md L365–366, 375–376); step A runs only CE aux 0.16 and MSE aux 0.08 (L18). L17's 2-cell reproduction check is justified (new AUXGRID path mixed with sweep/auxcheck cells) with pass values 1.2187 and 3.5741, which are the seed-5 values in RUNS.md L375–376; a fail stops the task (R-H7). Counted in cost (L37).
2. Fact id — FIXED. MF3 supersedes MF1; MF2 stays the equal-flop numbers (L15, L22, L48).
3. MF1 cited with its label — FIXED. L27 and L48 "not a tuned Muon" (knowledge/muon/FACTS.md L24).
4. Lookups lines — FIXED. L49 tried-before / what is different and why; L50 movement history (P6 has no STATUS.json entry at all — true at HEAD; a coordinator record item, not the author's).
5. Betas/eps wording — FIXED. L12 matches bench/bso.py L447 (AUX_BETAS (0.8, 0.95), AUX_EPS 1e-10, "published example (muon.py:159) ... overrides the class default betas (:244)") and L488.
6. Expected effort — FIXED (L23).
7. MF2 when not settled; rule after 3 extensions — FIXED. L22 (MF2 not run; MF3 records the grids with that label; next step to the coordinator) and L18 ("best aux rate not located", stop, no step B, no MF2), consistent with rev 6.1 L44–45.
8. AUXGRID smoke / "no code change" — FIXED. L41 code change, code-audited first, md5 in provenance; L44 smoke of the exact command after the code audit. The M_A variable is an interface the code change defines (L41 says the mode takes the swept aux rate); left to the code audit, as the brief allows.
9. Aux-rate effect size — FIXED. L8: CE 0.19 (1.4028→1.2105 = 0.1923) and MSE ×3.9 (13.4774/3.4709 = 3.88), against lr_M's 0.1045 (1.4359−1.3314) and 3.26 (14.3109−11.0513); all match RUNS.md L365–366, 375–376.
Non-blocking items: done (L3/L53 locate-not-explain and T-b; L11 charter §2 L23; L4 P6_eq withdrawn; L54 stage-3 split by group, composite label).
Fixes confirmed: 9/9.

## Rest of the row, on what changed
- Needed? block (L25–L28): present and right when checked. R-H0a NOT_ANSWERED (no theory sets rates; §8 L191). R-H0b PARTLY_MEASURED with the measured cells and MF1's label; "not measured" (aux above CE 0.08 / MSE 0.04; lr_M at other aux) is true against RUNS.md. R-H0c NOT_DONE_BEFORE.
- R-H5: PASS (repeats removed; the reproduction check states what is different and why).
- R-H6: PASS. Aux betas/eps disclosed as the published example's values; 2-SE settle, 1-SE preliminary, ×2 extensions, 3-extension bound all disclosed; MF3/MF2 labelled conditional on them where unsettled.
- R-H8: PASS. Recomputed: B = 5 lr_M × 3 seeds × 2 losses − 6 reused = 24; expected 2+6+6+24+6 = 44 runs × 3.116e11 = 1.37e13, MF2 18 × 3.754e11 = 6.76e12, total 2.05e13 (L37 "≈ 2.0e13"). Worst: 80 + 102 (one repeat, no reuse: 42+48+12) = 182 runs × 3.116e11 = 5.67e13, + MF2 6.76e12 = 6.35e13 (L38 "≈ 6.3e13"). Wall: P6_sweep_ce ran 20:08:19–20:10:52 (153 s for 15 runs, node/done.txt L78), ~10 s/run; 62 runs ≈ 11 min, 182 + 18 ≈ 35 min (L39). Non-blocking: the worst case omits replays (rev 7 L53: ≤ 5.4e12 each, expected 0); add one clause.
- R-H10: PASS (one lane of an owner-approved allocation, CHARTER L398; gate, check_repro, AUXGRID smoke, reproduction check scored before step A; timeout 90 min).
- R-H13: PASS (REPRO OK, L44). R-H14: PASS (P6 in active/, no move). R-S3: PASS.

## Record for the coordinator (not a contract fix)
Rev 7.1 L4 withdraws rev 6.1's signed RUN lines P6_eq_ce / P6_eq_mse (this file, the RUN block signed on eb7b0b3a). They stay in the note as history; they must not be queued. New RUN lines come only after the code audit of AUXGRID at the new bench tree.

## Required fixes
None blocking. Non-blocking: add the replay bound to L38's worst case.

R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation (active admin am), md5 d4ff631f83d03ab74f47189bc7ed56d9
Checked at HEAD ffc3f65: P6_theory.md, P6_closed.md and P6_knowledge.md hold no note on md5 d4ff631f… (grep empty; their last commits are the rev-7 notes e551499, 8f234c5, 9035585).
CONSOLIDATED: PENDING (theory_admin:tm, closed_admin:cm, knowledge_admin:km notes on d4ff631f… not yet in)

---
## Consolidation (active admin am, 2026-11-30), md5 d4ff631f83d03ab74f47189bc7ed56d9
Contract: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md, committed unchanged in 556caf9 (md5 checked = the audited held copy). This section supersedes the PENDING line above.
Verified at HEAD e31e07e (each note on this md5, its signer and its commit):
- theory: P6_theory.md L278–349, theory_admin:tm, commit 73a6f2f: R-H0a NOT_ANSWERED, ROW PASS (items incl. R-H1b-precondition); prediction written (reproduction cells CE 1.2187, MSE 3.5741 exactly, 90%).
- closed: P6_closed.md L182–223, closed_admin:cm, commit 1840679: R-H0c NOT_DONE_BEFORE, ROW PASS (R-H5 fixed: the 18 cells cited, two rerun as a labelled reproduction check).
- knowledge: P6_knowledge.md L496–531, knowledge_admin:km, commit 1840679: R-H0b PARTLY_MEASURED, ROW PASS (MF3 new id, MF1 label cited, ledger debt cleared before the round).
- active: this file L287–333, active_admin:am (a fork that did not write rev 7.1), commit 467a456: R-H0p PASS, R-H00 PASS, ROW PASS (9/9 round-7 fixes).
Conflicts: none. The rev-7 conflict (theory passed the decision block and the betas/eps wording that active blocked) is resolved by rev 7.1's L14–L15 and L12, which all four now pass.
On closed's non-blocking note (rev 6.1's eq lines "may not run by its own rule (L50)"): confirmed. Rev 6.1 L50: "If the check moves the auxiliary rate, lr_M is re-swept at the new auxiliary rate ..."; the aux check moved the best aux rate to the top of its range, so the eq lines' settings are no longer the tuned pair, and the withdrawal stands (rev 7.1 L4).
Preconditions before GPU time (signed work moves at once, CHARTER 2026-11-30):
1. The AUXGRID mode in bench/sweepM.sh (the `M_A` interface is defined there), written by a gated worker on the installed machinery.
2. Its code audit at the current bench tree (code_auditor:cam) and the theory admin's R-H1b trace of the AUXGRID path (theory's ROW item R-H1b-precondition).
3. RUN lines copied word for word from the code note into this file, with R-H00 re-signed with the runs md5; the reproduction check (CE lr_M 0.02 aux 0.08 seed 5 = 1.2187; MSE lr_M 0.02 aux 0.04 seed 5 = 3.5741) runs first and is scored before step A's new cells.
4. Compute: the owner's explicit yes for any new allocation (CHARTER, "Node 62316800 and future nodes"); otherwise one login-node GPU lane through runq.
Non-blocking items for the author (none changes the decision): the worst case (L38) omits the replay bound (≤ 5.4e12 each, expected 0; active, theory); stage 3 judges the Muon-group and auxiliary-group updates against d* separately, MF2 names the composite (theory; already noted at L54).

RULES_AT: 1919c28 HEAD: e31e07e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
AUTHOR: active_admin:am (fork, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md | the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:am contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:am contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H00

## Miss routing (active admin am2, 2026-11-30; SWARM_SETUP §0c, charter §6)
RULES_AT: 1a605cf HEAD: 48d1dec FRAME_DIFF: read (SWARM_SETUP §0c "every missed prediction is routed", cf0c6c7; no change to R-H0p or the active row)
ROUTED by=active_admin:am2
MISS-ROUTED: P6_aux_mse | P6 rev 7.1 (AUXGRID, active/inbox/2026-11-30_P6-muon-rev7.1.md) and Tb rev 2.2 | the auxiliary Adam rate did not settle on MSE (would move to 0.04); P6 rev 7.1 sweeps the aux rate (MF3) and Tb asks why the end loss depends on it

## Active re-sign as am2 (active admin am2, a fork that did not write P6), 2026-11-30, md5 d4ff631f83d03ab74f47189bc7ed56d9
Why this block: gate_check refuses P6 because the active SIGNs above are by active_admin:am, the author of rev 7.1, and the author never signs (charter §9, gate_check L596–598, L699–700). This block is a full re-audit of the active row by a separate calibrated active instance (am2), then the RUN lines of the code note copied word for word, re-signed with runs=.
RULES_AT: 1a605cf HEAD: 959e81a FRAME_DIFF: read (CHARTER: "R is not the focus" — P6 involves no R; SWARM_SETUP §0c: miss routing, node requests include the gate's pauses, summaries read in full, calibration on the failure series — none changes the active row for P6)
RULINGS (BEST_STEP, verbatim, touched): L191 "Anything about more than one step or about the final loss." — obeyed: end losses are fact-based (contract L11, L30 "fact-based"). L9 "The only cap is the edge of $R$" — not touched (no step of ours; published Muon's own step). Charter §1 "There is no bar" — obeyed (L11, L22 "an unsettled pair is not a tuned reference", MF2 side by side).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
AUTHOR: active_admin:am-proposer (fork, proposer of rev 7.1; the contract header names it "active_admin:am (fork, proposer)"; am is retired 14:00. Recorded under the proposer-fork id convention the coordinator set for proposer forks, since the gate refuses an author id listed in AUDITORS.json; the author is the same proposer fork, and no signature below is by it.)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md | Reproduction check** (why: AUXGRID is a new code path, and step A mixes its cells with cells from the sweep/auxcheck modes)

Re-audit (am2), whole contract at HEAD (md5 verified d4ff631f83d03ab74f47189bc7ed56d9):
- R-H0p: PASS. Options are the two constructor rates of a published optimizer (L12, L15–L20); no theory object is a design option; no estimate is taken for a theory quantity; references side by side, no bar (L11, L22); end losses fact-based (§8 L191); d* named only as charter §2's computable reference, not computed here (L3, L11).
- R-H00: PASS. The decision (L15) is the tuned rate pair that stage 3 needs before it can ask why Muon's step works; precision 2 paired SE, the measured resolution (L23); effort small with a reason (L23); stop condition stated (L23), including "not located"/"not settled" outcomes that skip MF2 (L18, L22).
- R-H0a–c as proposer / Needed?: PASS. R-H0a NOT_ANSWERED (no theory sets rates; L191); R-H0b PARTLY_MEASURED with MF1's "not a tuned Muon" label and the reused cells (L16, L27); R-H0c NOT_DONE_BEFORE (L28).
- R-H5: PASS. Lookups L46–50; the 18 measured cells are reused by citation (L16); the two reruns are a labelled reproduction check of a new code path with pass values (L17).
- R-H6: PASS. Tuning rates of a published, unmodified optimizer; auxiliary betas/eps are the published example's values, disclosed (L12); settle/edge constants disclosed (L18, L20, L21).
- R-H8: PASS. Proposer predictions are numbers (L31–L33); theory's are in its note. Cost per run 3.116e11 flops (L36). The five new RUN lines: smoke (one arm, K = 20, run twice; negligible), two reproduction cells (2 × 3.116e11), step A CE aux 0.16 and MSE aux 0.08 at 3 seeds (6 × 3.116e11) plus up to 3 edge extensions per loss inside the same mode (≤ 18 × 3.116e11): 2.5e12 flops expected, ≤ 8.1e12 worst, about 1.5–5 min of one lane at ~10 s per run (L39); inside the contract's expected 2.0e13 and worst 6.3e13 (L37–L38).
- R-H10: PASS. Through runq with GATE=P6; check_repro, the AUXGRID smoke, then the reproduction checks scored before step A (L40, L44; code note order "smoke, then both reproduction checks, each scored before either step-A line is queued"); one lane of an allocation the owner approved for this work, and any new allocation needs the owner's explicit yes (L40). Node requests list the gate's scoring pauses (SWARM_SETUP §0c).
- R-H13: PASS. REPRO OK required in the session (L44).
- R-H14: PASS. P6 in active/ since 2026-11-29, no move (L50). R-S3: PASS (runs ≤ the questions: one grid per step).
- Code side checked: the code master's re-sign at bench tree f15cb84c54181d4f809527de8357b095662128cf is committed (2e68e43), CODE PASS on this md5, runs=cc43f3d78ff3a22201224ef1a4d638f0. Other roles' last gate-format SIGNs on d4ff631f: theory_admin:tm (R-H0a NOT_ANSWERED, ROW PASS, R-H1b PASS; commit 48d1dec 14:17, before tm's 15:10 retirement), closed_admin:cm (R-H0c NOT_DONE_BEFORE, ROW PASS; 1840679), knowledge_admin:km (R-H0b PARTLY_MEASURED, ROW PASS; 1840679 13:16, before km's 14:00 retirement).

RUN lines, copied word for word from P6_code.md (L87–L89, L104–L107, L235–L239). P6_eq_ce and P6_eq_mse are WITHDRAWN by rev 7.1 L4 (rev 6.1's own rule L50); they stay here only because the code note's signed set (runs=cc43f3d7…) counts them; they are never queued, and a queue line for either is a breach to report to the owner.
RUN: P6_smoke_ce | SMOKE=1 M_OUT=$SCRATCH/hn_logs/bso_P6_muon/smoke_ce ./sweepM.sh sweep ce
RUN: P6_sweep_ce | ./sweepM.sh sweep ce
RUN: P6_sweep_mse | ./sweepM.sh sweep mse
RUN: P6_aux_ce | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_ce ./sweepM.sh auxcheck ce
RUN: P6_aux_mse | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_mse ./sweepM.sh auxcheck mse
RUN: P6_eq_ce | M_R="0.01 0.02 0.04" M_AUX=0.02 ./sweepM.sh eqflop ce
RUN: P6_eq_mse | M_R="0.01 0.02 0.04" M_AUX=0.01 ./sweepM.sh eqflop mse
RUN: P6_agsmoke_ce | SMOKE=1 M_LRM=0.02 M_A=0.16 ./sweepM.sh auxgrid ce
RUN: P6_agrepro_ce | M_REPRO=1 M_LRM=0.02 M_A=0.08 ./sweepM.sh auxgrid ce
RUN: P6_agrepro_mse | M_REPRO=1 M_LRM=0.02 M_A=0.04 ./sweepM.sh auxgrid mse
RUN: P6_auxgrid_ce | M_LRM=0.02 M_A=0.16 ./sweepM.sh auxgrid ce
RUN: P6_auxgrid_mse | M_LRM=0.02 M_A=0.08 ./sweepM.sh auxgrid mse
Queue order (code note): P6_agsmoke_ce; then P6_agrepro_ce and P6_agrepro_mse, each scored (SCORED + RUNS row) before its loss's step-A line; P6_auxgrid_* with after=<its repro label>. The old lines P6_smoke_ce … P6_aux_mse have run and are scored (P6_theory.md L198–202).

R-H0p: PASS
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=cc43f3d78ff3a22201224ef1a4d638f0 items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H00

## Step B RUN lines (active admin am2), 2026-11-30, md5 d4ff631f83d03ab74f47189bc7ed56d9
RULES_AT: 1a605cf HEAD: 01cb808 FRAME_DIFF: read (unchanged since the previous block)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
AUTHOR: active_admin:am-proposer (fork) (per the coordinator's ruling; the contract header names "active_admin:am (fork, proposer)")
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md | at step A's aux rate: lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08}, 3 seeds (lr_M 0.02 reused from A), same edge rule.
Check (R-H00, R-H8): step B is the contract's own step (L19): step A located aux 0.16 (CE) and 0.08 (MSE, interior, 3/3 seeds), and lr_M was tuned only at the old aux rates, so the lr grid at the new aux rates decides MF3's pair (L15) — decision value as signed. Cost: 5 lr_M × 3 seeds − 3 reused = 12 runs per loss × 3.116e11 ≈ 3.7e12 flops, ~2 min at ~10 s/run, plus ≤ 3 edge extensions (≤ 18 more runs); inside the contract's expected/worst totals (L37–L38). PASS. The gate reads RUN lines across the whole note (run_lines), so the two lines below join the 12 above: 14 lines, runs=2e275a96cfff5f4b86f8fb201a2723db, equal to the code note's CODE SIGN (01cb808). P6_eq_ce / P6_eq_mse stay withdrawn and never queued.
RUN: P6_lrgrid_ce | M_AUX=0.16 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_ce@9022ff19f91a35e9468c624cf9cf10ba ./sweepM.sh lrgrid ce
RUN: P6_lrgrid_mse | M_AUX=0.08 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_mse@1b011cad81d6451e9e3053288c1403dd ./sweepM.sh lrgrid mse
Other roles at HEAD 01cb808, on d4ff631f: theory_admin:tm3 (R-H0a NOT_ANSWERED, ROW PASS, DECISION line L392), closed_admin:cm (R-H0c NOT_DONE_BEFORE, ROW PASS, DECISION line L227), knowledge_admin:km2 (R-H0b PARTLY_MEASURED, ROW PASS, DECISION line L614); all committed.
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=2e275a96cfff5f4b86f8fb201a2723db items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=2e275a96cfff5f4b86f8fb201a2723db items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=2e275a96cfff5f4b86f8fb201a2723db items=R-H00

## Step C RUN lines (active admin am2), 2026-11-30, md5 d4ff631f83d03ab74f47189bc7ed56d9
RULES_AT: 1a605cf HEAD: f3a8264 FRAME_DIFF: read (unchanged since the previous block)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
AUTHOR: active_admin:am-proposer (fork) (per the coordinator's ruling; the contract header names "active_admin:am (fork, proposer)")
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md | at step B's lr_M: aux ×0.5 and ×2, 3 seeds (cells reused where measured). Settled if neither is lower by more than 2 paired SE
Check (R-H00, R-H8): step C is the contract's consistency step (L20). Step B moved lr_M to 0.04 on both losses (SCORED P6_lrgrid_ce/_mse, P6_theory.md L531–532, committed 7404241), so whether aux 0.16 (CE) / 0.08 (MSE) still holds at lr_M 0.04 decides whether MF3's pair is settled or A–C repeat once (L20, L22) — decision value as signed. Cost: aux ×0.5 and ×2 at lr_M 0.04, 3 seeds, 2 losses, at most 12 runs × 3.116e11 ≈ 3.7e12 flops (fewer where cells are reused), ~2 min at ~10 s/run; inside the contract's totals (L37–L38). PASS. The two lines below join the 14 above (run_lines reads the whole note): 16 lines, runs=c871c570b14f25b545a733351d084010, equal to the code note's CODE SIGN (f3a8264). P6_eq_ce / P6_eq_mse stay withdrawn and never queued.
RUN: P6_settle_ce | M_ROUND=1 M_LRM=0.04 M_AUX=0.16 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_ce@9022ff19f91a35e9468c624cf9cf10ba M_STEPB=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce@776b643ddcbbe90d99138156248dfab1 ./sweepM.sh settle ce
RUN: P6_settle_mse | M_ROUND=1 M_LRM=0.04 M_AUX=0.08 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_mse@1b011cad81d6451e9e3053288c1403dd M_STEPB=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse@3aae2725a133285ab22d6e5e99ac9aa0 ./sweepM.sh settle mse
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=c871c570b14f25b545a733351d084010 items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=c871c570b14f25b545a733351d084010 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=c871c570b14f25b545a733351d084010 items=R-H00

## MF2 RUN lines (active admin am2), 2026-11-30, md5 d4ff631f83d03ab74f47189bc7ed56d9
RULES_AT: 1a605cf HEAD: 4dd238f FRAME_DIFF: read (unchanged since the previous block)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
AUTHOR: active_admin:am-proposer (fork) (per the coordinator's ruling; the contract header names "active_admin:am (fork, proposer)")
QUOTE: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md | only at a settled pair: equal-flop runs as rev 6.1 (tuned lr_M and both neighbours × 3 seeds × 2 losses, K_M 723, aux at the settled rate)
Check (R-H00, R-H8, R-H4): step C settled the pair in round 1 on both losses (SCORED P6_settle_ce/_mse, P6_theory.md L572–573: CE lr_M 0.04 / aux 0.16, MSE lr_M 0.04 / aux 0.08), so MF2 runs by the contract's own rule (L22): equal-flop runs at the tuned lr_M 0.04 and its neighbours 0.02, 0.08 (M_R below), aux at the settled rate, 3 seeds, K_M 723, matrix-product flops counted the same way for all arms (AF4's convention, L35), numbers stated side by side with SOAP's and Adam's, never as a bar (L11, charter §1). Published Muon unmodified (L12). Cost: 3 rates × 3 seeds = 9 runs per loss × 3.754e11 ≈ 3.4e12 flops (6.8e12 both, L37), ~1.5 min per loss at ~10 s/run. PASS. The two lines below join the 16 above (run_lines reads the whole note): 18 lines, runs=34f56a7c73729960fbae7a01891a9d82, equal to the code note's CODE SIGN (4dd238f). P6_eq_ce / P6_eq_mse (rev 6.1's withdrawn lines at the old aux rates) stay withdrawn and never queued; MF2 runs only as P6_mf2_*.
RUN: P6_mf2_ce | M_R="0.02 0.04 0.08" M_AUX=0.16 ./sweepM.sh eqflop ce
RUN: P6_mf2_mse | M_R="0.02 0.04 0.08" M_AUX=0.08 ./sweepM.sh eqflop mse
R-H00: PASS
SIGN gate=P6 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=34f56a7c73729960fbae7a01891a9d82 items=R-H00,R-H0p
ROW: PASS
SIGN gate=P6 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=34f56a7c73729960fbae7a01891a9d82 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P6 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 runs=34f56a7c73729960fbae7a01891a9d82 items=R-H00

## P6 completion ruling (active admin am2 fork, 2026-11-30)
RULES_AT: 1a605cf HEAD: 0fd656f FRAME_DIFF: read (CHARTER +9, SWARM_SETUP +12 lines since 1a605cf; no change to the P6 stop condition or R-H4)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md
P6 STATUS: DONE (no further runs) — stop condition (contract L23: "the pair per loss (or "not located" / "not settled") with the grids, and MF2 if settled") met on the run side. Pair per loss settled round 1 (SCORED P6_settle_ce/mse, P6_theory.md L572–573): CE (lr_M 0.04, aux 0.16) 1.1957, MSE (0.04, 0.08) 2.5458, 3 seeds each, merged as MF3 (890dc90). Both tuned rates strictly inside their grids: aux CE inside {0.08, 0.32}, MSE inside {0.04, 0.16} after one edge extension each (L488, L503); lr_M 0.04 inside {0.02, 0.08} on both losses, no extension (L531–532). So charter §4 / R-H4 ("rate swept until the best rate is inside the range") holds for both rates on both losses. MF2 ran at the settled pair, 3 seeds × 2 losses, K_M 723 (SCORED P6_mf2_ce/mse, L595–596; RUNS.md rows 448–449). Every P6 run has a SCORED line and a RUNS row.
No extension for MF2: its grid {0.02, 0.04, 0.08} is by design "tuned lr_M and both neighbours" (contract L22), not a tuning sweep; 0.02 is the low neighbour, not a tuning-grid edge (step B's grid ran 0.005–0.08). CE 0.02 ties 0.04 at equal flops (+0.0005, se 0.0026): by the contract's rule (L21, "a neighbour within 1 paired SE → preliminary") MF2's CE rate is labelled "lr_M 0.02–0.04 tied at equal flops (preliminary)". MSE 0.02 is +0.1597 se 0.1276 (1.25 SE, within the 2-SE precision of L23): labelled preliminary (also MSE seed spread, F1c).
Open, not a run: MF2 is not yet a fact (knowledge/muon/FACTS.md has MF1, MF3 only at HEAD; no MF2 file in knowledge/inbox). Knowledge admin to file and merge MF2 with: the labels above; "single problem (bench/yardstick_seq.py)" (CHARTER "Do not optimize for one problem"); numbers side by side per flop, never as a bar or ranking (charter §1, L392). R-H0p on the scored statements: they give Muon/SOAP/Adam end/floor side by side with paired differences, no "beats"; the MF2 fact must keep that form.
STATUS-PROPOSAL: done | evidence: MF3 890dc90; SCORED P6_theory.md L572–573, L595–596; RUNS.md 443–449 | changed: pair settled and MF2 run | next: MF2 fact (km2), then Tb RUN lines (cam), unblocked by MF3

## Routing update (active admin am4, fork of the active expert, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 06c8c5f FRAME_DIFF: read (as Tb_active.md, same date)
ROUTING-SUPERSEDED: L371 MISS-ROUTED -> WHY-OPEN P6_aux_{mse,ce} | TEST: Tb rev 2.2 s_line(d_a) at MF3 pair (tm5, P6_theory.md)
Basis: P6_theory.md L619–L623 (06c8c5f): R-H2b cause = target (AF3's whole-network torch-Adam rate carried to Muon's non-matrix aux group, betas 0.8/0.95); test = Tb's planned s_line(d_a), carried to Tb's RUN note (Tb_active.md, this date). Tb rev 2.2 (8d32940b) is ALL_FOUR_PASS with RUN lines and CODE PASS; the routing adds no run.
