# Closed review: Tb.u7 against its own fact submission (DF77): keep closed

Closed role, job 20261214-050650_NONE_closed_review_fcd5, HEAD b16449a. Result reviewed: `bs_optimizer/knowledge/inbox/2026-12-14_0414_theory_Tb.u7.md` (archived as `knowledge/facts/DF77.md`; record `records/facts/bs_optimizer/knowledge/inbox/2026-12-14_0414_theory_Tb.u7.md.json`).

RULINGS (BEST_STEP, as quoted in the signed note): "The infinite series is the result; no partial sum is a result." (§1): obeyed, line optima at one state only. "Anything about more than one step or about the final loss." (§8, not proved): obeyed.

## Decision: keep closed
1. **No new premise.** The submission is Tb.u7's own output (`theory/inbox/Tb.u7.md`, md5 c24b9e8b; no run). Its numbers are the ones the audits signed. The one difference, 1.08 against the note's 1.09 (SOAP level / 1.5 at step 165), is rounding of 1.084 and changes no sign or reading.
2. **Revive triggers not met.** T1 (a design contract multiplies its per-step scale by a schedule factor): a search of `active/`, `theory/`, `records/` and `bench/` for `decay=1` and `eta='sched'` returns only the Tb.u5 and Tb.u7 trigger texts and a Tb.u5 audit note's own context. T2 (an MSE Tb run with an s_line the identity cannot state): `tb_mse` (the source of DF71) is the only Tb MSE run in `node/done.txt`, and it predates the contract.
3. **The two open items already have owners.** Why the SOAP and Muon MSE levels differ and fall over the run: the fact record marks it partial and opened task Tb.u1.u1.u1 (PROPOSED, theory draft job running). Why the tuned rates sit where they do: covered by RUN.u3 (DF77 notes it was decided on CE output). Reopening Tb.u7 would duplicate Tb.u1.u1.u1.
4. **F3's capped grid values** stay with q1.r1.m1 (run q1m1_line_s5 has no line in `node/done.txt`); Tb.u7 adds nothing to it.

## Upkeep owed: closed/INDEX.md has no Tb.u7 line
The submission's "For the merge" and both closed audits ask for one. Proposed row for the closed merge:

| Tb.u7 | closed (decided, no run) | Why, on MSE, published SOAP's steps at 145–165 (rate 0.01, not its tuned 0.015) are short of their line optimum while tuned Muon's whole step at states 150 and 500 is longer than its own (scope: this difference only; 1 seed each, preliminary) | The line-optimal rates sit at different levels against the same linear decay (identity, arithmetic on saved output); no measurement or design change. The level and its fall are not explained (Tb.u1.u1.u1); the tuned rate's place is RUN.u3 | A design contract multiplies its per-step scale by a schedule factor, or an MSE Tb run gives an s_line the identity cannot state | `theory/inbox/Tb.u7.md`, `knowledge/facts/DF77.md` |
