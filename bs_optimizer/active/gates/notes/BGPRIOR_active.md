# BGPRIOR — active note (gate record for the task; opened by the proposer, active_admin:am4 expert fork, 2026-12-01)
Opened so the roles' notes and node/sign.py have the task's CONTRACT, DECISION and AUTHOR lines (the theory admin reported that sign.py refused to format its lines because this note did not exist). The proposer writes no signature here. The active row of rev 3 is audited and signed by a calibrated active signer who is not the AUTHOR (lint and gate: the AUTHOR may not sign).
RULES_AT: 66e622a HEAD: e9fcd82 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md md5 99d99ab2387df3cd878f52ee4ced36fe
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?
AUTHOR: active_admin:am4 (expert fork, proposer)
QUOTE: bs_optimizer/CHARTER.md | Per-step causes first; path effects last

## Status at opening
- Rev 2 (291720e447a355ccd58ac036f3597720) BLOCKED on the theory row (BGPRIOR_theory.md, 4f2eb73: M1–M6 STRUCTURAL). Rev 3 applies each must with the note's text fix; CHANGES 1–9 in the contract classify each change.
- No role has passed any version, so nothing carries (no CARRIED line); all four rows and the code audit audit rev 3 in full.
- Predictions owed by theory before the run: listed in the contract's "Prediction owed by theory" block (PREDICT lines for the changed and new quantities, including bgprior_align_mse's c_a, contrast and M4 lines).
- RUN lines are written at the code audit (commands are drafts in the contract's RUN PLAN).

## Rev 4 (proposer, active_admin:am4 expert fork, GATE: BGPRIOR, 2026-12-01; no signature)
RULES_AT: 66e622a HEAD: 14363e5 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1330_active-admin-am4_BGPRIOR-rev4.md md5 b32b97a8b25f41468cd0c75a858dbfa1
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?
AUTHOR: active_admin:am4 (expert fork, proposer)
- Supersedes rev 3 (99d99ab2), blocked on the theory row by M7 only (BGPRIOR_theory.md L88 ff., 378b6dc). Changes (contract CHANGES rev 3 → rev 4): M7 STRUCTURAL (per-loss reading of the path conditions and the owner table, L36–L38, L92–L100; part 3 also runs when (a) holds at every resolved MSE state, L86; cost lines L21, L127); W1 WORDING (PREDICT lines only in BGPRIOR_theory.md; pointer and readout labels L106–L107); W2 WORDING (code-audit trace item 9, L155).
- No role has passed any version, so nothing carries (no CARRIED line). Theory's delta check is on M7 and W1/W2, with R-H0p on the whole revision; the other rows audit rev 4.
- C-R5 and C-R6 (closed/FOLLOWUP_2026-12-01.md L78–L109) are not added: each is a new measured quantity, a structural addition that would reopen theory's full audit. Each goes to the follow-up list as its own test.

## Rev 5 (proposer, active_admin:am4 expert fork, GATE: BGPRIOR, 2026-12-01; no signature)
RULES_AT: 66e622a HEAD: 5cf907c FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 896046e1ec3ecc36336000035d96a369
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?
AUTHOR: active_admin:am4 (expert fork, proposer)
- Supersedes rev 4 (b32b97a8), whose delta theory confirmed (M7, W1, W2 met) and blocked on M8 and M9 (BGPRIOR_theory.md L155–L161, 4f9ec59). Changes (contract CHANGES rev 4 → rev 5): M8 STRUCTURAL (part 3 label bgprior_align_mse_a2, L87; RUN PLAN row, PLAN, PASSMARK; conditional cost ≈ 20 min, L21 and Total GPU); M9 STRUCTURAL, text only (condition (v), L41; owner-table row 2, L99); floor STRUCTURAL (δ_s = 0.1·|J̄(same-sign)|, no nat floor, with the floor-sensitive flag read as indeterminate: L91, L190, rev 2 → 3 CHANGES item 3; theory/inbox 2026-12-01_1315_theory-admin_T6clip-and-E12floor.md L137–L145); trace items 10–12 WORDING.
- No role has passed any version, so nothing carries (no CARRIED line). Theory's delta check is on M8, M9 and the floor line, with R-H0p on the whole revision; the PREDICT lines proposed for M8's label (BGPRIOR_theory.md L170–L173, indented) count once theory un-indents them against rev 5.
- Closed's question (closed/TRIGGERS_2026-12-01.md, A3 / R16): rev 5 logs no line optimum of the real loss on either loss. η̂*(u(g)) (L77, SCALE CHECK) is O4's order-1 design scale and the free-sign fit is the order-1 model's optimum in span{a, b_dir}; nothing searches the real loss along a direction. A labelled readout (a real-loss line search on F along u(ĝ or 0.1) and the fitted directions, A5-style s_line, entering no rule) could be added without changing any rule theory has passed, at extra cost; not added here, for the administrator to put to theory.
