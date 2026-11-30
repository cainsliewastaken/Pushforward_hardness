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
