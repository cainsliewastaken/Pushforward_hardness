# E9R.u1.u2: is the 0.2% between Σc_t g_t and SOAP's stored first moment the TF32 rounding of SOAP's basis rotations? (contract draft, 2026-12-14; opened by records/facts/e9ru1_mem.json, difference 2)
**Why question:** on the same replayed gradients, |Σ_t c_t g_t − m|/|m| is 0.00198 (θ_150) and 0.00204 (θ_500) for SOAP's saved first moment m, and about 1e-07 for Muon's saved buffer (`$SCRATCH/hn_logs/bso_E9Ru1/mem/log.txt` L28, L46, L64, L82; 1 seed, CE, preliminary). Why?

RULINGS (BEST_STEP): none touched; this is a measurement of one published code's arithmetic, not a statement about a step or about training.

## Decision (R-H00; first)
- **Next decision this changes:** how task E9R.u1.u1 treats the Verification 2 that halted E9R.u1. If the gap is rounding: Σc_t g_t is SOAP's first moment in exact arithmetic, the split is read on it as E9R.u1 defines it, and the weights c_t are checked with the rounding removed (not against the stored m at 1e-3). If it is not rounding: the identity's premise about SOAP's memory is not confirmed, V2 stays failed, and no SOAP row of E9R.u1 is read until the cause is named.
- **Precision:** the gap with TF32 matmul off must be told apart from the gap with it on by a factor of 10.
- **Effort: small** (one new script, no training: published `soap.py` fed the saved gradients twice; under 3 GPU minutes, login node, unbilled).
- **Stop condition:** exactly one end state, printed by code. With r_k = e_off,k / e_on,k (defined below): (a) "TF32 rounding" if r_150 ≤ 0.1 and r_500 ≤ 0.1; (b) "not TF32" if r_150 ≥ 0.5 and r_500 ≥ 0.5; (c) "partly or state-dependent" otherwise, with the four numbers. The 0.1 and 0.5 are chosen criteria. No end state if a Verification check fails.

## Needed? (R-H0; answered by the proposer)
- **R-H0a theory: partly.** THEORY.md §5.11b row 7b (theory/THEORY.md:620) counts the four rotations per step that published SOAP applies to its gradient and momentum; §2.8 (theory/THEORY.md:207) treats m as a sum of gradients at earlier weights. Neither says what arithmetic does to that sum.
- **R-H0b knowledge: partly.** DF58 (knowledge/SUMMARY.md:66) shows a rebuild of SOAP's *step* depends on the TF32 flag (debug, 1 state). The first moment's gap is recorded with its cause not measured (records/facts/e9ru1_mem.json, differences). No record has e with TF32 off.
- **R-H0c closed: not_tried.**

## What code reading and saved output already give (no run)
1. **Exact arithmetic: the memory is the linear sum.** In `soap.py` (md5 d90c23e2042f506e7f6919e286a5982f) `step` does exp_avg ← β1·exp_avg + (1−β1)·project(g) (L150–159); `update_preconditioner` maps exp_avg back with the old Q, updates GG, sometimes replaces Q, and projects it with the new Q; `project` and `project_back` are `tensordot` with Q_L, Q_R. The only other change at a Q update permutes exp_avg_sq, not exp_avg. So with orthogonal Q and exact products the weight-space memory is Σ c_t g_t with E9R.u1's c_t (the first call skipped). **[exact, by inspection]** The difference is therefore arithmetic, or the code reading is wrong.
2. **Muon's buffer sees no matrix product** (`muon_update`, `momentum.lerp_(grad, 1 − beta)`), and it matches to 1e-07. SOAP's passes through matrix products at every call, run with TF32 matmul on (log L4; TF32 keeps a 10-bit mantissa, relative 5e-4 per product).
3. **The gap is spread like rounding** (CPU read of `replay_soap.pt`, md5 e7be0973c85e082c74ea6b91b8b6b2ec, and the saved m): against the replay's own live memory, |Σc g − live|/|live| = 0.00203 and 0.00209; per tensor 0.0016–0.0023 on all 12 (slightly larger on w1, w2), norm ratio within 2.4e-4 of 1, 1 − cos about half the square of the relative gap. |live − saved m|/|saved m| = 2.2e-4 and 2.1e-4 although the replayed θ equals the saved θ exactly; `a1s3_split.py`, which wrote m, rebuilds the last call with TF32 off (KG2), so this is consistent with one call's arithmetic, and the saved m still carries the earlier calls'. All 12 tensors are 2-D, so there is no unrotated control. None of this separates TF32 from another cause.

## Method (new code: `bench/e9ru1_soapmem.py`)
- Input: `replay_soap.pt` (md5 pinned as above): `g_mu` (g_t, calls 1..501), `names`, `shapes`, `live_memory[150]`, `live_memory[500]`. `soap.py` pinned by md5.
- Two arms, differing in one flag: published `SOAP` built as in `e9ru1_mem.py` `replay_soap` (betas (0.9, 0.95), weight_decay 0, precondition_frequency 10, all else default), on zero-valued float32 GPU parameters of the 12 shapes. At call t set p.grad = g_t and call `step()`. The memory depends only on the gradients, not on p or on the rate. Arm `on`: TF32 matmul on (the replay's setting); arm `off`: `bso.tf32_set(False)` for the whole arm. Each logs `bso.tf32_flags()`.
- At k ∈ {150, 500}, before call k+1: m_arm = project_back(0.9·exp_avg + 0.1·project(g_{k+1})), as the replay's live record. Then e_arm,k = |m_arm − a_k|/|a_k|, a_k = Σ_t c_t g_t in float64 (E9R.u1's weights). One pass to 501 per arm serves both k.
- Records: e per tensor; max|QᵀQ − I| over all Q at the two k; |m_on − m_off|/|m_off|.

## Verification (done means)
1. Arm `on` reproduces the replay's live memory: |m_on − live|/|live| ≤ 1e-4 at both k (a chosen limit, 20 times under the gap studied; the same ops on the same GPU type should agree far closer). Otherwise the feed is not the replay and no end state is read.
2. e_on,k agrees with |a_k − live_k|/|live_k| (0.0020, 0.0021) within 10%.
3. The two arms' logged flags differ in `cuda.matmul.allow_tf32` as stated, `NVIDIA_TF32_OVERRIDE` unset.
4. One end state printed by code; fact and run row written.

## Predictions (numeric; written before the run; judgement, not theory)
- e_on in [1.5e-3, 2.5e-3] at both states (90%).
- e_off in [0, 5e-5] at both states (80%); basis: float32 products (2^-24) with Q orthogonal to about 1e-6, a few products per call, about 10 calls of memory. Not derived.
- End state (a) 85%.

PREDICT: e9ru1_soapmem | E9RU1SM_E_ON_150 | 1.5e-3 2.5e-3 | E9R.u1.u2 contract, Predictions
PREDICT: e9ru1_soapmem | E9RU1SM_E_ON_500 | 1.5e-3 2.5e-3 | E9R.u1.u2 contract, Predictions
PREDICT: e9ru1_soapmem | E9RU1SM_E_OFF_150 | 0 5e-5 | E9R.u1.u2 contract, Predictions
PREDICT: e9ru1_soapmem | E9RU1SM_E_OFF_500 | 0 5e-5 | E9R.u1.u2 contract, Predictions

## What the result does not say
Nothing about SOAP's accuracy, about which arithmetic is better, or about how a TF32-off run would train. It does not repair or rerun E9R.u1 (E9R.u1.u1's work). The null share s computed from Σc g already agrees with DF66's s from the stored m within 1% (E9R.u1 V3).

## Run
The script prints `E9RU1SM_E_ON_150 = …` and the other three keys at column 0, `E9RU1SM END STATE: …`, then `E9RU1SM OK`; it refuses an existing output folder.

RUN: e9ru1_soapmem | env YDEV=cuda shifter --image=nersc/pytorch:26.01.01 --module=gpu python -u e9ru1_soapmem.py --out /pscratch/sd/c/cainslie/hn_logs/bso_E9Ru1/soapmem

## Lookups
- Theory relied on: none beyond THEORY.md §2.8 and §5.11b row 7b; the linearity in item 1 is by code inspection.
- Facts used: DF58, DF66, DF103, KG2 (1 seed, preliminary).
- Labels: 1 seed (5), CE, two states, one synthetic bench, preliminary. SOAP and Muon are reference memories; nothing is ranked.
