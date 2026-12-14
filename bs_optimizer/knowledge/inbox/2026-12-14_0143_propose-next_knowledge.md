# Proposal: put F23 into the summaries and update the gap it answers (null-space part of SOAP's m)

Proposer: knowledge (propose_next job 20261214-014349_NONE_propose_next_dee3; HEAD 72c2d24). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: whether a task is still needed for the null-space finding, which the "project m onto range(G)" rule before a CG solve rests on (D3, D6, P7; P5's redo). Precision: exact (file text, cited numbers verbatim). Effort: small (two summary bullets, one check of bench/check_summaries.py).

## What is wrong
- `knowledge/SUMMARY.md` L89 still asks whether m's component along G's exact null directions reproduces, `REQUESTED: active/inbox/2026-12-01_1301_theory-admin_followup-requests.md (6)` [F20, DF38].
- `knowledge/facts/F23.md` answers that entry (DF38 entry 6): the projector removes 0.082 of ‖m‖ at CE θ_150, g_D and corner d lie in range(G) to rounding, and the sub-auditor's "2e-2" is not reproduced to 2 digits. 1 seed, one state, preliminary.
- F23 is the one fact cited by none of `knowledge/SUMMARY.md` or any `knowledge/*/SUMMARY.md` (grep over all fact ids, HEAD 72c2d24). It has its INDEX.md line and ASSETS.md row.

## Work
1. `knowledge/soap/SUMMARY.md`: cite F23 beside the corner-c bullet (L95), numbers verbatim from the fact, labelled 1 seed, one state, preliminary.
2. `knowledge/SUMMARY.md` L89: remove the bullet, or rewrite it to cite F23 (R-H15: a bullet a new fact explains does not stay as it was). What stays open per F23: the attribution of corner c's CG residual growth to the null-space part was not re-checked.
3. Run `bench/check_summaries.py`.

## Lookups
INDEX.md and the facts F23, DF56 read; the earlier knowledge proposals in `inbox/merged/` of 2026-12-13 and 2026-12-14 read at their heads: none names F23 (0104 covers DF55–DF62, 0058 the covers by closed tasks). No new measurement, so no R-H0b product.

## F23: what to do
Checked at HEAD 7032954 against knowledge/facts/F23.md. This job's write set is this file only, so the edits go to a follow-up job.

1. `knowledge/soap/SUMMARY.md`, new bullet directly after the corner-c bullet (L95):

   - At CE θ_150 (1 seed, one state, preliminary; CPU spot-check), SOAP's first moment m has a null-space part of about 8% of its norm (the installed projector removes 0.082 of ‖m‖), while g_D and corner d lie in range(G) to rounding; the sub-auditor's 2e-2 is not reproduced to 2 digits [F23].

2. `knowledge/SUMMARY.md`: delete the bullet at L89 ("Whether m's component along G's exact null directions ... reproduces"; F23 answers it, DF38 entry 6).
3. `knowledge/SUMMARY.md`, the corner-c bullet ending `COVERED: P5` (L105 before step 2): insert before `COVERED: P5` the sentence below. It carries the one part F23 leaves open.

   F23 measured the null-space part of m at θ_150 (the projector removes 0.082 of ‖m‖) and did not re-check that the growth of corner c's CG residual comes from it [F23].

4. Run `python bench/check_summaries.py` (must exit 0).
5. Move this file to `knowledge/inbox/merged/`.
