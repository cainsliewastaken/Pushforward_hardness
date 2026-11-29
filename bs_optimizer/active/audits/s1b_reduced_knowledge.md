# Knowledge-admin audit: A1 stage 1b, reduced contract

Auditor role: knowledge admin. I did not write the contract. Read-only; no programs run. HEAD f0769a1.

Item: `active/inbox/2026-11-29_0100_main_A1-stage1b-reduced-contract.md`, md5 301658acd436ba1e3d1d4db626d341bc (checked, matches).

Read against:
- CHARTER §6 "Against tangents";
- AUDIT_RUBRIC;
- `knowledge/soap/FACTS.md` (06f4741c…);
- `active/audits/s1b_v2_theory.md` (P11);
- BEST_STEP Theorem 3 (l.56) and its proof use at l.140.

Proportionate rule applied: I block only on what would make the result untraceable or mislabelled. Everything else is a note.

VERDICT: **BLOCK on one label (K-B1); one line fixes it.** Everything else passes or is a note.

## R-H0b (already measured?): PASS

- No fact gives the minimiser of $L_D$ on $\{m<1\}$ at θ_150.
- F8's `lbmin` is capped at the linearised estimate, unconverged, at rate 0.02. F11 and F12 are stand-ins and root-test estimates.
- F10–F13 give only the state, the starts and SOAP's own decrease. The contract cites them for exactly that (l.13).
- The owner's "redo, not reuse" (charter §2) is cited correctly.
- The decision block (R-H00) names a decision, a precision (10% on the decrease, edge yes/no) and a stop condition. These are proportionate.

## R-H2 / labels: K-B1 (blocking: mislabel)

1. **"Guaranteed" overstates the computed object.** The name (l.22) is "lowest found inside a guaranteed subset of R". Theorem 3.2 guarantees $\{m<1\}\subseteq R$ only for the true nearest zeros. Here $\tau_u$ comes from Newton with series seeds, with "no argument-principle count" (l.19). A missed nearer zero underestimates $m$, so the reported point could lie outside the true $\{m<1\}$. l.19 labels this correctly, but the name that goes into the result and into `knowledge/` drops the qualifier.
2. **No seed/state label anywhere** (R-H11). This is one seed (5) and one state (CE θ_150). The result serves a decision (stage 2/3 worth it?), so it must carry "1 seed, 1 state, preliminary".

**Fix (one line, in "Reported"):** name = "lowest found in $\{m<1\}$ (Theorem 3.2 subset of R; zeros by Newton, not certified; stand-in for the best step; 1 seed, 1 state, preliminary)".

## R-H12 (provenance): PASS for a contract; notes for the code

l.34 ("as in `run_a1s1a.sh`: clean tree, check_repro 1.3642 from the current session, md5s of every script, input and this contract at start and end, import subset check") is enough to make the result traceable. The code audit should apply the lessons of `active/audits/s1b_code_knowledge.md`. These notes are for the wrapper, not this contract:
- **N1.** Pin the 1a `results.json` (b4d0304246309797baa13dc571fe59bc) and load θ_150 and the starts through its manifest (l.18 implies this). Write an outputs manifest in `results.json`, and name the log directory (`$SCRATCH/hn_logs/…`).
- **N2.** Pin this contract by md5 with an abort, resolving `inbox/` or `inbox/merged/` (code B1). Enforce "current session" for check_repro: the log must be newer than HEAD (code B3).
- **N3.** The predictions are frozen at commit (l.24). The wrapper should pin this file's md5, since the predictions live in it.

## Notes (not blocking)

- **N4.** l.22 asks for "SOAP's decrease on D … as a fraction of the lowest found". SOAP's one-step change on D at this state is an **increase** of 1.3e-5 (F13), so that fraction is negative and uninformative. Report the absolute decreases on D and F as the headline (F13's own rule). Give the fraction on F only.
- **N5.** l.25: the predictions trace to `s1b_v2_theory.md` P11 (2.78, decrease 0.26). Cite the file, and the line for "decrease on F about 0.11". "SOAP far inside the region (F10's order of magnitude)" rests on a root-test estimate, so say "(F10, a root-test estimate)".
- **N6.** "attains $m$: which source type" (l.22): with no G′ test, a tanh or softmax attaining source may be removable here (H1 Corollary). Then $\{m<1\}$ is strictly smaller than R along that direction. The edge yes/no answer is then "on the edge of $S$", not "of R". l.6 already distinguishes the two, so this is only a wording reminder for the report.
- **R-H14:** PASS. This is a new contract after the owner's stop (C10), with new content.
- **R-S1:** PASS.

## Delta check: v2 (`active/inbox/2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md`, md5 ec5da57a1851184b592102040dde4463, checked; HEAD 9d7dfdd)

VERDICT: **PASS** (K-B1 is fixed; the notes are applied or carried below).

- **K-B1, name and labels: fixed.**
  - The name is now "lowest found in {m<1} (Theorem 3.2 subset of R; zeros by Newton, not certified; stand-in for the best step; 1 seed, 1 state, preliminary)".
  - "Every fact it produces carries '1 seed, 1 state, preliminary'".
  - "Guaranteed" is gone. The decision line calls the result a **lower bound**, since S ⊆ R.
  - The edge label "on the edge of S only; R is larger there" covers N6.
  - The added end-point count is described as "a check of the one reported point, not a certification of the region". The label is correct.
- **N4, SOAP's decrease: fixed.** It is reported "on D and on F as absolute numbers (on D it was an increase, F13)", with the fraction given on F only.
- **N5, predictions: fixed.** They are cited to `active/audits/s1b_reduced_theory.md`, restated for S. The unlabelled F10 phrase is removed.
- **Pins (N1–N3): applied.**
  - The 1a `results.json` b4d0304246309797baa13dc571fe59bc and this contract's md5 are pinned, with an abort.
  - The check_repro log must be newer than the HEAD commit.
  - The predictions live in this file, so they are covered by the contract pin.
- **Carried to the short code audit** (not blocking):
  - load θ_150 and the starts through the 1a manifest;
  - write an outputs manifest in `results.json` and name the log directory;
  - resolve the contract path in `inbox/` or `inbox/merged/` before checking its md5.
