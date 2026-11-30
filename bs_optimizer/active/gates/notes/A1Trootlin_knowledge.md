# A1Trootlin — knowledge admin note

## Round 1 (full), A1-T-rootlin rev 2 (= T-a) (md5 3ef698c1e29e90edf3df205b571d850c): knowledge admin km (fork of the calibrated knowledge master), 2026-11-30
Brief: COORD term 2 (socket 1946880, checked against committed ROSTER.json at ce54a22). Contract `active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md`, md5 re-verified 3ef698c1e29e90edf3df205b571d850c.
RULES_AT: 1919c28 HEAD: b60f3cd FRAME_DIFF: read
(Frame diff read, 1919c28..b60f3cd: CHARTER node-approval / "signed work moves at once" / OH1v4_MSE node rulings; SWARM_SETUP §0c standing jobs. None changes this audit's items.)

**RULINGS touched** (verbatim from `held/masters/knowledge/RULINGS.md`):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — contract: "the cap is the edge of R (BEST_STEP L9, L19; E10)". OBEYED.
- L21: "No damping value, radius or fraction as an input." — the owner's factor 2 is a precision of the estimate (CHARTER L397), not a step input. OBEYED.
- L185: "(O) beyond the cases listed in §5; … that G′ and (S) hold at the states of interest for architectures other than one hidden layer of tanh" (not proved) — contract labels 1/m̂ "lower bound on ρ(u)" where G′ is not shown. OBEYED for ρ̂; NOT fully obeyed for the step verdicts (finding 1).
- L191: "Anything about more than one step or about the final loss." — "No end-loss or multi-step claim." OBEYED.

**R-H0p (whole contract): PASS.** In BEST_STEP terms: the decision is which *estimate* of ρ(u) the MSE design's cap uses; the cap itself is the edge of R (not an option); 1/m̂ is the LayerNorm-source radius of `theory/H1_removable_sources.md` with {m̂ < 1} ⊆ R, so 1/m̂ ≤ ρ; every ρ̂ is a finite-K root-test estimate ("spreads, not errors"); the exact (certified) method is dropped because the owner's factor 2 does not need it (R-H2a). The reading rules for ρ̂ (L12) use the G′ label correctly. No reference optimizer is a bar; no estimator is taken for a theory quantity in the ρ̂ readings. The step verdicts are a labelling defect, scored under R-H2 below.

**R-H0b: PARTLY_MEASURED, PASS (answers right when checked; text fixes below).** Searched: knowledge/*/FACTS.md at HEAD (F2, F8, F10, F12, F15, F21, KG3, AF1), RUNS.md, `active/inbox`, `$SCRATCH/hn_logs/bso_diag/`, `bso_gap/`, `bso_A2_steps/`, `bso_P1_rough/`, `dbg_*`, `held/`.
- "No 1/m̂ value exists at any MSE state or at F2's or F8's points": true. The only source-radius values at MSE states are `dbg_a2_stub1` / `dbg_a2_real1` (A2 debug, seed 6, steps ≤ 3): Theorem 3's m = max_u r_u over all sources by `srcR` Newton ("m = Theorem 3 max_u r_u, zeros by srcR Newton"), a different object (tanh/softmax poles are removable on this model, so it is only a lower bound) and unresolved (`dbg_a2_real1`: "m_B unresolved after 90 s"). Stage 1b's source zeros were CE θ_150 only (C10).
- "no MSE `.pt` states are saved: `bso_A2_steps/` holds only logs and jsons": true for SOAP (checked: provenance.txt, results_s{5,6,7}.json, run_s{5,6,7}.log). The only MSE `.pt` files under `$SCRATCH/hn_logs` are published-Muon CPU smoke states (`dbg_p6_cpu_smoke1/states/mse_s5_g0/`), irrelevant here (and without a RUNS.md row: ledger debt, routed to the coordinator).
- Numbers checked: F2 (rate 0.01) `edge_lin` 59.6 / 17.1 / 6.9 / 2.12 at steps 25 / 45 / 85 / 105 — the contract's "2–60× beyond the linearised one (F2)" and points (i) match; F15 m_P/m_B 0.458–1.720 matches; F21 starts at FACTS L496 as cited; F8 "capped at the linearised estimate, 'not root-tested'" matches F8's note ("F8's points were not root-tested"). The `stepgap.py` wall "469 s logged" matches `bso_gap/` (DONE 469 s and 514 s; 8.4e13 each is the contract's estimate).
- **Text fixes (to the author; confirm against the diff, no new round):**
  (a) L3 and L18 "40–480×" / "median 40.9–484": F15's medians are 0.837 / 484, 148 / 312, 40.9 / 157, 171 / 239 (fine / failing). The seed-6 fine run (0.837) is near or inside the estimate; quote 0.837–484 and F15's own label that values in the hundreds "are orders of magnitude, not numbers" (the 24→32 spread is not validated at those radii, KG3).
  (b) L18 "F21 (… up to 76× early on MSE …)": F21's 75.84× is along the Gauss–Newton direction only; along SOAP's step the MSE batch-only k32 ratio is median 1.00, max 4.53. Say which direction.
  (c) L24 "checked against `bso_diag/mse-soap-0.01.log`'s fresh losses": the `.log` prints no losses (edge_lin, edge_rt, s_best, frac, chi, |d| only). The fresh losses are in `bso_diag/mse-soap-0.01.json` (`rows[].L0`, `L1`, `Lbest`, 30 checkpoints). They are on fresh sets drawn inside the pre-fix `diag.py`, so a replay reproduces them only if it redraws the same sets with the same TF32 state (KG2); state which fields are matched and at what precision (the batch-only fields `edge_lin`, `|d|` are printed to 3–4 digits), and that a mismatch in L0 alone may be a set-draw difference, not a different state.
  (d) L40 "the replay check against F21's and F8's logged values (1e-6 relative)": `bso_gap/{ce,mse}.log` print 4 significant figures (e.g. "own 1.409e-01 (x 9.41)"); a 1e-6 relative check is possible only against a full-precision record. Give the precision per source.

**R-H0b+: N/A.** The task is itself the measurement of the cap estimator OH1v4_MSE uses; no design estimate here has a measured counterpart besides F21, which the contract cites (estimate-relative, "ρ̂_ref … is never R").

**R-H2: FAIL.** The stop condition and the fact it will produce turn estimate facts into statements about R without the G′ condition:
- L14: "F2 and F8 each marked \"stands\", \"falls\" or \"not decided\" as statements about R". F2 and F8 are not statements about R: F2 says "**Open:** these are estimates of R (linearised, batch only)"; F8 says its points "may include steps beyond R".
- L30 (prediction): "F2's steps at k ≤ 85 lie outside {m̂ < 1} (55%): F2 \"stands\" as a statement about R there." Outside {m̂ < 1} means beyond the lower bound 1/m̂ ≤ ρ; it puts a step beyond R only where G′ is shown at the attaining LayerNorm (then 1/m̂ = ρ). L49 guards "inside R" ("no point called \"inside R\" unless inside {m̂ < 1}") but nothing guards "beyond R". As written, the run could enter into knowledge/ "SOAP's early MSE steps are beyond R" from a lower bound: an estimate stated as the quantity.
- Required fix (minimal): a step or capped point is "beyond R" only where it is outside {m̂ < 1} **and** G′ is shown at the attaining LayerNorm; outside {m̂ < 1} without G′ is "beyond 1/m̂, R not decided"; F2 and F8 receive a cross-reference note with these labels, not a stands/falls verdict as statements about R.

**R-H11: PASS.** "1 seed, preliminary; every ρ̂ an estimate (finite K)" (Labels); the produced fact is labelled "(1 seed, preliminary)".

**R-H12: PASS (planning).** The fact goes to `knowledge/inbox/` with provenance; `stepgap.py` 8d397113… is pinned. Note for the run: `srcR.py` (ac8f2526… at the A2 debug runs), `rootR.py`, `p1_rough.py`'s pool routine and the new script need their md5s in the provenance block.

**R-H14: PASS.** STATUS.json A1-T-rootlin: status "proposed", no history entries; rescoped in place, no move.

**R-S1: PASS.** No "mode" misuse; "estimate", "lower bound", "R" kept apart.

**R-S2: FAIL (soft).** The coordinator's brief says this contract answers the knowledge R-S2 requests R2 and R7 (`active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md`). It does not: R2 asks why SOAP's early MSE steps go further past the estimated edge **than Adam's**, R7 asks whether the linearised estimate is reliable **for Adam**, and rev 2 drops Adam: "AF1 dropped (no Adam states saved)". SOAP's states are not saved either and are rebuilt by replay; Adam's are equally replayable (published `torch.optim.Adam` in `bso.py` `run_adam`, deterministic: RUNS `dbg_a3_bso` "Adam 0.003 2.5518 twice (identical)"), so the stated reason does not hold. If this task opens as written, it covers the SOAP half of `knowledge/SUMMARY.md`'s bullet "Whether the linearised estimate of R is reliable enough to compare optimizers by" only; that bullet and the bullet "Why SOAP's early MSE steps go far further past the estimated edge than Adam's" stay REQUESTED (R2, R7), not COVERED. Either add Adam's early MSE points (AF1's rate 0.003, steps 25 and 65, by replay) or state that R2/R7 stay open.

VERDICT: BLOCK (knowledge row), on R-H2 (step verdicts about R from a lower bound). R-H0b passes with four text fixes; R-S2 is soft.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | so values in the hundreds are orders of magnitude, not numbers
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | **Open:** these are estimates of R (linearised, batch only)
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | F2 and F8 each marked "stands", "falls" or "not decided" as statements about R
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | F2 states are replayed with published SOAP and checked against `bso_diag/mse-soap-0.01.log`
R-H0b: PARTLY_MEASURED
SIGN gate=A1Trootlin role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0b
ROW: FAIL
SIGN gate=A1Trootlin role=knowledge rule=ROW verdict=FAIL by=knowledge_admin:km contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
