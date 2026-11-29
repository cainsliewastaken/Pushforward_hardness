# Closed admin: P4 rev 1 (information gap against an equal-weight K-batch memory; md5 55aa58275b06c3195ef69fa589c69c4f)
Auditor: closed admin, calibrated this session; not the author. The file was read directly; the cited closed, ON_HOLD and knowledge lines were checked.

Items:
- R-H0c: NOT_DONE_BEFORE. The K-step re-evaluated mean has never been measured. F8's note says the 1024-sequence gradient "is not what memory gives", and P4 measures that. OH2 and OH3 (transport, on hold) are cited and not settled, which is right, since their object is transport on SOAP's EMA. Not flawed by design: the decrease as a function of K depends on the measured per-mode SNR.
- R-H9: N/A. R-H14: PASS (A1 stage 3 continuing; new object).
- R-H5: PASS. Lookups present and accurate (OH2, OH3, P2, F4, F8, F18, F19). Note for the knowledge admin: F4 is "Session output only, not saved"; it is used only as context here, nothing rests on it.
- R-H1: **FAIL (wording, one line).** R-H0c calls I_K "the exact re-evaluation, an upper bound for any order-k transport over K steps". It is not an upper bound in general. It is an equal-weight mean (the flat-prior stand-in, as P4 itself says), and a Theorem-12-weighted memory of the same K readings can have lower noise. Even against equal-weight transport, a one-step decrease is not ordered by transport accuracy. The "settles nothing" conclusion stands without the claim.
- R-H3: PASS. K is a parameter (1–32); equal weights are a labelled stand-in; P0 is fixed and stated.
- R-H4: N/A.
- R-H11: PASS. The produced fact is labelled "1 seed, 2 states, CE; preliminary; region = root-test estimate".

QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md
QUOTE: It is the exact re-evaluation, an upper bound for any order-k transport over K steps, so it settles nothing there.
QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: ## OH3. Transport + measured gain

Required fixes:
1. Replace "an upper bound for any order-k transport over K steps" with "the exact target that order-k transport of the same K readings approximates (equal weights, a stand-in for the Theorem 12 weighting); not an upper bound on what a weighted memory can recover".

R-H0c: NOT_DONE_BEFORE
ROW: FAIL
