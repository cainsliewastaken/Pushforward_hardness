# Closed-admin delta audit: A1 stage 1b contract v2

Contract: `active/inbox/2026-11-28_2400_worker_A1-stage1b-contract-v2.md`, md5 a938de923faf3385f075fbdfaeac201b (checked on Perlmutter, matches).
Against: `active/audits/s1b_v1_closed.md` (v1, BLOCK, fixes 1-4, N1-N4).

Role: closed admin (charter §7), calibrated this session (CAL23, CAL13). I did not write this contract. Read-only: no program run, no file edited except this one.
Read: the v2 contract, the v1 closed audit, `closed/README.md` C9, `active/ON_HOLD_2026-11-28.md` (OH1-OH6 and the notes, by search), and the predictions file's P7, P11 and P13 rows. H1 v2's mathematics is not audited here (theory admin). Only how the contract depends on it is.

```
VERDICT: PASS (delta audit; no blocking item; 3 non-blocking notes)
```

## The four v1 blocking fixes

1. **§4 stop rule (R-H5, C9): FIXED.** §4 now says that when the exact-side checks pass, the disagreement "is recorded as a property of the estimator (F10, F12, C9). It does not block Phase B, and no study of the estimator is opened (C9's scope)". The explanation order (estimator, object, bug) follows R-H2b, and §11 says "No root-test tolerance". The condition is narrower than the wording v1 asked for (see N-a), but the back door into C9 is closed.
2. **§5 and O2, G' never by root-test agreement (R-H1, C9): FIXED.** §5: "G' is decided only by these tests, never by agreement with the root test", and "Under no outcome is a root-test radius, or its agreement with anything, used as the edge of R or as a stand-in for it". Changes to the edge come only through an audited `theory/` statement.
3. **d* label needs D to stand for the data; tolerance in §11 (R-H1, charter §2): FIXED.** §1 makes "D stands for the data (§11)" a condition of the d* label. Otherwise the name is "d* on D (stand-in)". §11 proposes the criterion ([0.9, 1.1] decrease ratio, and |L_D - L_F| within 10% of the decrease) for the owner to approve.
4. **Phase B owner request (R-H1): FIXED.** §9 (a)-(d): the G' verdicts at the attaining sources, P7 and P13 (P13 is v2's number for v1's sufficiency prediction, "fails (95%)", predictions line 33), the measured projection, and the alternatives (N = 2048, or waiting for the theory ruling).

N3 (the check-1 root test gates nothing) and N4 (OH6 and the §9 transformer in Lookups) are applied (§4, Lookups).

## Scores (my items)

- **R-H0: PASS.** The §0 table says, for each quantity, where the theory gives it exactly and how it is computed. The edge of R comes from the exact source zeros, certified by argument-principle counts. The root test, which is an estimate, is only compared with the Darboux prediction from the computed zeros. That is a cross-check that gates nothing, not a study of the estimator. Measured are only the things the theory does not decide: G' at inner LNs, (S), existence, which local minimum is found, and sufficiency. Nothing in it is flawed by design.
- **R-H1: PASS.** The d* label has all its conditions, and the stand-in names are explicit (§1). Theorem 3's m is reported but is "not the constraint". The constraint is m̂ from H1 v2, and the contract says that this must be merged first (header, §0).
- **R-H3: PASS.** The truncations are labelled: K_g = 16 for seeds only, the smoothing set at e^-40, the Darboux leading term. The barrier and the schedule are solver devices, and the result is judged by E1-E3.
- **R-H4: PASS.** Published SOAP, CE rate 0.025, seed 5, θ_150, with the pinned 1a tensors.
- **R-H5: PASS.** Not a repeat. This is the first computation of exact source zeros on the 82k-weight bench model, and the Lookups cite C9, 1a branch (b), l2bar on the BEST_STEP §9 transformer, OH6 and A1-T-rootlin.
- **R-H9: N/A.** Nothing is closed.
- **R-H11: PASS.** Everything is labelled "1 seed, 1 state, preliminary".
- **R-H14: PASS.** New content (v2, H1 v2, a new owner decision). A1-T-asym stays in closed/.

## closed/ and on-hold

- **C6:** respected (published SOAP; `bso.py` only as an md5-recorded dependency). **C8:** not touched.
- **C9: not reopened.** No order, margin or band is taken from the root test (§4, §11). H1 v2 deals with G', which C9 lists as "Left open (theory, not estimator)". So it is theory work, not a study of the estimator.
- **OH1-OH6:** none is settled or contradicted. OH6 depends on this stage's d*, and the sufficiency condition on the label protects it.

## Non-blocking notes

- **N-a (§4 condition).** v1 fix 1 asked for the exemption to hold when "the validation (a)-(e), the guard, the branch check and the G' test all pass". v2 lists only "the exact-side checks of §3.4-3.6". That leaves out the §3.3 branch rule and the §5 G' test. Where an inner-LN monodromy test is inconclusive (P7c, 10%), a disagreement could then be filed as "a property of the estimator", although a failure of G' there would make R larger. No wrong object can follow, because §1 already denies the d* label at such points. Suggested one-line edit: "the exact-side checks of §3.3-3.6 and the §5 G' test".
- **N-b (expected outcome a stand-in).** P13 puts the chance that D fails the sufficiency criterion at 95%. So Phase B on D is expected to produce "d* on D (stand-in)", not d*. The contract tells the owner this and offers the N = 2048 alternative (§9 (b), (d)). It is the owner's decision, and the per-compute case is for the active admin.
- **N1 and N2 from v1 are still open (not this contract's fault).** OH6's "What would settle it" (ON_HOLD line 104) and the CAL6 notes on OH6, items 1 and 3 (lines 171, 173), still say "R from the series (root test)". So does A1 line 156 ("or by the root test agreeing"). These go against charter §2 and C9, and the active admin should correct them before any OH6 work.
