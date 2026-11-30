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
