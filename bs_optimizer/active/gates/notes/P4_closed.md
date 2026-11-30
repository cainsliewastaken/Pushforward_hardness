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

---
# Closed admin instance c3 (closed_admin:c3), 2026-11-29: re-audit. **This supersedes every earlier closed-instance verdict in this note** (that instance is retired after the CAL12 key dispute was upheld). Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P4.md` (HISTORY AUDITOR, parallel). The cited lines were re-read by me.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md` (md5 47856bfc0aeb69f86d2d5456bb2c3b89).
Decision (from the contract): the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
Audited: P4 rev 2 (md5 47856bfc…). The rev-1 R-H1 FAIL ("an upper bound for any order-k transport") is fixed at P4:26.
- R-H0c: NOT_DONE_BEFORE. The equal-weight K-batch re-evaluated mean has never been measured, and F8 says the 1024-sequence gradient "is not what memory gives". OH2/OH3 (transport on SOAP's EMA) are cited and not settled. It is not flawed by design: the decrease's dependence on K rests on measured per-mode SNR. It does not touch OH1's hold, since no gain estimator is run.
- R-H9: N/A. R-H14: PASS (new object inside A1 stage 3).
- R-H5: FAIL. The known gaps of the P2 code path are not looked up:
  - KG1: sampling floor about 1e-4 nats.
  - KG2: TF32-off a1s3 path, comparable with F20 only; the label must go on the produced fact.
  - KG3: region error 5–12% at edge points.
  Also "counted as in F1c" should say AF4's convention (matrix products only). Theorems 11–12 are squared-error statements used at CE by analogy, which should be said.
- R-H1: FAIL (new rev-2 text).
  1. P4:8 calls corner a "SOAP's own step". F20's corner a is SOAP's direction at its line optimum s_A (0.527 / 1.894). SOAP's actual step (s = 1) is reported separately, so Δ(K) is the gain over about 6× SOAP's actual decrease at θ_150.
  2. P4:13: K ≈ r is where the remaining noise equals the signal (dec = C/2), not where half the noise is removed.
  3. The 4096-sequence check compares fresh data with seen batches that P4 itself says are biased. Report dec(32) seen against corner b fresh first.
- R-H3: PASS (K a parameter; equal weights a named stand-in; P0 fixed). Note: the cost model should carry cost(K, k) with k a parameter.
- R-H4: N/A. R-H11: PASS (1 seed, 2 states, CE, preliminary).
- Outside my row, for the theory admin: the region's error is not stated (2–9% at SOAP-sized steps, 5–12% at edge points).
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **Why it is not settled:** one seed, on the variant, with the OH2 bug.
SIGN gate=P4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H0c
SIGN gate=P4 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Closed admin c3 (closed_admin:c3): delta re-check of P4 rev 3 (md5 1480161e10711b60a3e6703a9d7376b2), 2026-11-29. Supersedes my rev-2 verdict above. Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P4_r3.md`. I re-read lines 18, 25 and 84.
- **Round-2 items fixed:**
  - R-H1: corner a is named as SOAP's direction at s_A (P4:8); K ≈ r is correctly described (P4:21); the seen/fresh reading comes first (P4:25–26).
  - R-H5: AF4's flop convention replaces F1c (P4:9); Theorems 11–12 are marked as squared-error statements used at CE (P4:42); KG1–KG3 are looked up (P4:46).
- Note: CHANGES item 9 (P4:120) says my row items are "unchanged". That is wrong, since round 2 failed R-H5 and R-H1.
- **R-H0c: NOT_DONE_BEFORE.** The new transport text is a conditional cost reading with no measurement, so it settles nothing in OH2 or OH3. **R-H14: PASS. R-H3: PASS** (cost(K, k) at P4:9). **R-H4: N/A. R-H11: PASS.**
- **R-H5: FAIL (one line).** P4:46 says the KG1 and KG2 labels "go on the produced fact", but the fact label at P4:84 carries neither. Fix: append "; D/F drawn under TF32 off (F18–F20 path), not comparable with TF32-on paths (KG2); differences below about 1e-4 nats, including Δ(K) at small K, not read (KG1)". F8 at P4:47 should be marked context only (other rate, cap and code path).
- **R-H1: FAIL (new rev-3 text).**
  1. P4:25 reads "Their difference is E5's bias at K = 32". This is a single-draw difference, so it includes scatter. At θ_150 corner b is edge-bound, so a capped comparison measures how far each ray reaches inside the region (E8), not information. And I_32 is 31 seen batches plus the unseen current one. Fix: call it "an estimate of E5's bias plus scatter", compare on the O4 readout as well as capped (computing b's readout too), and read it under E8 at θ_150.
  2. P4:18's O4 readout uses ḡ and G without naming which stand-ins (the gradient and set used), yet E6 is fitted to it. Fix: name them.
- For the theory admin (not my row): P4:84 drops ACCOUNTS (7)'s clause "no error bound against R exists at these points".
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **Why it is not settled:** one seed, on the variant, with the OH2 bug.
SIGN gate=P4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=1480161e10711b60a3e6703a9d7376b2 items=R-H0c
SIGN gate=P4 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=1480161e10711b60a3e6703a9d7376b2 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
