# Theory proposal: close out CAPEST (two follow-ups not filed, one stale row in THEORY.md)

Proposer: theory dispatcher fork (propose_next job 20261214-042020_NONE_propose_next_3a6b, HEAD 64e2650).
Nothing is derived here. No run, no GPU. Unaudited.

## Gap
- The CAPEST task is DONE. Its contract (`active/inbox/2026-12-14_0047_propose-next_active.md`) ends with two OWED lines:
  the closed role narrows `closed/SUMMARY.md` L36, and the knowledge role adds P1's CE per-direction rows to F21.
- `active/gates/notes/CAPEST_closed.md` W3 says those lines sit in an inbox file that the debt check does not read, and
  are to be filed as tracked items when CAPEST is signed.
- At HEAD 64e2650 `closed/SUMMARY.md` L36 is unchanged, `knowledge/facts/F21.md` has the pooled CE row only, and no
  pending or running closed or knowledge job names L36 or r_lin.
- `theory/THEORY.md` §5.14(e), row "certificate and its undecided fraction p", still says the cap-estimator choice is
  "active CAPEST".

## Work
1. File the two items as tracked work for the closed and knowledge roles (the contract's two OWED lines, verbatim).
2. Update the §5.14(e) row in place: CAPEST is decided from saved rows. On CE along SOAP's step the linearised estimate
   is within a factor 2 of the order-32 root-test estimate at 20 of 20 points (1 seed, preliminary) and may serve as a
   labelled stand-in cap once L36 is narrowed. It is not a certificate: all 20 ratios are above 1, so a step where that
   cap binds is "left R or unclassified" (§6.1, class (i)). The certificate and p stay open. No total in §5.11b changes
   until the closed role has acted.

## Decision value (R-H00)
- Next decision: the c_R that the next CE design contract along SOAP's step carries (3F or the root test's 72 to 106F).
  Without item 1 the decided change never takes effect.
- Precision: the contract's factor 2, already read. Nothing new is measured.
- Effort: small (two filings and one table row).

## Needed? (R-H0)
- R-H0a theory: yes for the classification (§6.1, Proposition 6.2); only the row is stale.
- R-H0b knowledge: the reading is P1's saved output; F21 lacks the per-direction rows (item 1).
- R-H0c closed: the L36 line forbids this use until the closed role narrows it (item 1).

## Limits
- One seed, one CE rate, published SOAP states. MSE and every other direction keep the root test.
