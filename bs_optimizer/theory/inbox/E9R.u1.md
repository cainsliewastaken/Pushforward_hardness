# E9R.u1: which exact factor makes SOAP's memory carry a larger null-space share than Muon's? (contract, revision 1, 2026-12-14: no further run, see "Revision 1"; opened by records/facts/e9r_rounds.json, difference 1)
**Why question:** the removed share |a − P_∞a|/|a| is 0.102 (SOAP's m) against 0.0587 (the Muon-arm right-hand side) at CE θ_150, and 0.0315 against 0.0172 at θ_500 (DF66; 1 seed, preliminary; the Muon g term a stand-in), each on its own weights and memory. Why?

## Decision (R-H00; first)
- **Next decision this changes:** what is recorded as the account of DF66's open difference, and so what the next why studies: a named factor (what sets that factor), several named factors, no single factor (the difference stays open as a several-factor one), no gap at either state once the real batch gradient is used (DF66's gap is then re-recorded as a product of its stand-in g), a gap that differs between the two states (at one state only, or of opposite sign; the why stays open and names the states), or a gap reversed at both states (recorded as reversed; the why stays open). The result does not license logging the removed share as a reading of weight displacement: two arms at two states do not show that the other factors stay constant. No rank of the two optimizers follows.
- **Precision:** at each state k the gap Δ_k = ln(s_SOAP/s_Muon) (0.55 at θ_150, 0.61 at θ_500 on DF66's rows, Muon g a stand-in) is split exactly into δ_f,k = ln f_SOAP − ln f_Muon for the five factors f ∈ {D̄, Γ, C_n, 1/C_g, λ} of the identity below, Σ_f δ_f,k = Δ_k. A factor **carries** at k if δ_f,k/Δ_k > 1/2 (the gap's sign and more than half of it); C is the set of factors that carry at both states. The factors are computed from the run's own gradients, not estimated.
- **Effort: small**, because the run is made (`e9ru1_mem`) and what is left is arithmetic on its saved factors; no further run (Revision 1).
- **Stop condition:** exactly one end state, tested in this order (revision 1: applied by arithmetic to the saved factors). Each state's gap is first classed: "present" if Δ_k ≥ 0.1, "reversed" if Δ_k ≤ −0.1, "none" if |Δ_k| < 0.1 (shares within about 10%; a chosen criterion). (d) "no gap" if both states are none; (e) "gap differs between states: θ_150 <class>, θ_500 <class>" if the two classes are not equal (a gap at one state only, or of opposite sign); the why stays open for the named states; (f) "gap reversed at both states" if both are reversed; the why stays open, and C is printed beside it (the ratio δ_f,k/Δ_k then reads against the reversed sign). Otherwise (both present): (a) "one factor: <name>" if C has one member; (b) "several factors: <names>" if C has two or more; (c) "no factor at both states" if C is empty. All δ_f,k and Δ_k are printed under every end state. One seed: preliminary, closes nothing (CHARTER §8). No end state if a Verification check fails; the why then stays open.

## Needed? (R-H0; answered by the proposer)
- **R-H0a theory: partly.** THEORY.md §2.8 (theory/THEORY.md:207) gives the mechanism: a memory built at earlier weights need not lie in range(G(θ)) because G's null directions move with θ. It gives no size and no split.
- **R-H0b knowledge: measured.** DF103 (knowledge/facts/DF103.md:9) has every factor at both states for both arms, from this contract's own run; it reads no end state (knowledge/facts/DF103.md:14). DF66 (knowledge/facts/DF66.md:24) had the shares only.
- **R-H0b products:** reused, the pool `bso.make_pool(600)` at TF32 on (md5 718b0b1ba5c9ac500396aa6699f3d693, `d1_scale.py` L41), D1's Muon states (`MUON_STATES`), F20's θ_k and SOAP m (`SOAP_FILES`), E9R's `Limit` solve. Made: per-call weights and block gradients of both arms, because no saved output has them (Muon states are every 10 calls and hold no gradient).
- **R-H0c closed: not_tried.** No closed task asks where a memory's null part comes from (OH2/OH3, on hold, ran a transport term, not this split; P7i2 and DF62 measure other quantities).

## The identity (new; exact)
All norms and projectors are on the Muon block group mu. N_θ = I − P_∞(θ), the orthogonal projector onto the known exact null directions at θ (mean directions; attention q/k and v/o symmetry tangents). Calls t = 1..k+1; call t's gradient g_t is taken at θ_{t−1}; the current call is t = k+1, at θ_k. The right-hand side is linear in the gradients, a = Σ_t c_t g_t, with
- SOAP's m: c_t = 0.1·0.9^{k+1−t} for 2 ≤ t ≤ k+1 (β1 = 0.9);
- Muon: c_t = 0.9025·0.05·0.95^{k−t} for t ≤ k, c_{k+1} = 0.0975 (β = 0.95, `muon.py` L35–36).

A batch gradient at θ is orthogonal to the null directions at the same θ, N_{θ_{t−1}} g_t = 0 (the outputs do not change along them, for any batch). So with p = a − c_{k+1}g_{k+1} (the past part):
$$N_{\theta_k}a=N_{\theta_k}p=\sum_{t\le k}c_t\,(N_{\theta_k}-N_{\theta_{t-1}})\,g_t .$$
The removed part is entirely the rotation of the null directions since each past gradient was taken. With n_t = N_{θ_k}g_t, T = Σ_{t≤k} c_t|g_t|, d_t = |θ_k − θ_{t−1}|/|θ_k| (q, k, v, o weights), and
- D̄ = Σ c_t|g_t| d_t / T (displacement over the memory window),
- Γ = (Σ c_t|n_t| / T) / D̄ (null response per unit displacement),
- C_n = |Σ c_t n_t| / Σ c_t|n_t| (coherence of the null parts), C_g = |p| / T (coherence of the gradients),
- λ = |p|/|a| (share of the right-hand side that is past),

$$s:=\frac{|N_{\theta_k}a|}{|a|}=\bar D\cdot\Gamma\cdot\frac{C_n}{C_g}\cdot\lambda .$$
*Proof.* Sum the definitions: D̄Γ = Σ c|n| / T; times C_n/C_g gives |Σ c n|/|p|; times λ gives |N_{θ_k}p|/|a|. ∎ No model and no truncation; it holds for any linear memory. It says nothing about the in-range part of the staleness, nor about what a transport term is worth.

## What the saved data already say (no run)
DF66's Muon rows with and without the g term remove the same absolute part, so λ_Muon = 0.0587/0.0932 = 0.630 (θ_150) and 0.0172/0.0235 = 0.732 (θ_500), with the stand-in g. That alone lowers Muon's share by 0.46 and 0.31 in ln, against gaps of 0.55 and 0.61. SOAP's λ is not saved (its m has the current gradient inside, weight 0.1), so the difference of the two λ, which is what counts, is not known.

## Method (new code: `bench/e9ru1_mem.py`)
- GPU, YLOSS=ce, YSEED=5. Pool `bso.make_pool_at(600, True, 718b…)`.
- **SOAP replay:** the loop of `bench/a1late.py` `replay()` (published `soap.py`, rate 0.025·(1 − (t−1)/600), betas (0.9, 0.95), precondition_frequency 10, TF32 at the torch default), calls 1..501, saving θ_{t−1} and g_t of the mu block.
- **Muon replay:** `d1_scale.py`'s `replay()` loop (`bso.muon_build`, `muon_set_lr`, ARM, K = 600) from `state_00000.pt` (its md5 pinned in the script; it holds no auxiliary Adam state), calls 1..501, TF32 on (the setting that wrote the states, `d1_scale.py` L23), the same saves; g_t is saved before `opt.step()`, which changes `p.grad` in place. Both replays also save each call's batch.
- **Analysis (CPU float64):** at k ∈ {150, 500} and each arm, N_{θ_k} by E9R's `Limit` solve (taken by `ast` from `e9r_rounds.py` md5 36cef7cb9dc64849226f6f9b4e9ee940), then p, |N_{θ_k}p|/|a| (the s that is split), |N_{θ_k}a|/|a| and the five factors. SOAP and Muon are compared by difference of logs; the five differences sum to the gap.
- Records, not decisions: each factor per arm and state; the q,k,v,o part alone of s; d_t and |n_t|/|g_t| against age k+1−t.

## Verification (done means)
1. Each replay's θ_150, θ_500 match the saved states to relative 1e-5 (key `E9RU1_REPRO_MAX`); otherwise no number is read.
2. Weights c_t (revision 1; the first form, one limit of 1e-3 on the GPU run for both arms, failed on SOAP's rows): Muon, Σ_{t≤k} c_t g_t reproduces 0.9025·(saved momentum_buffer) to relative 1e-3 on the run. SOAP, Σ c_t g_t reproduces the optimizer's memory to 1e-3 where its rotations are not rounded by TF32 (the CPU smoke); on the GPU run its residual is recorded, and Verification 3 holds (the split share equals the share of the saved m).
3. s reproduces DF66 for SOAP (0.102, 0.0315) and |N p|/|p| reproduces DF66's bufonly rows (0.0932, 0.0235), each within 1%.
4. At t = k+1, k−9, k−49 the gradient recomputed in float64 (CPU, same θ_{t−1} and batch) has |N_{θ_{t−1}} g_t|/|g_t| ≤ 1e-8, each with its own θ's solve (DF66 has 1e-13 on such a gradient); the replay's own gradient's fraction is printed beside it, with no bound.
5. The product D̄Γ(C_n/C_g)λ equals |N_{θ_k}p|/|a| to 1e-10, and |N_{θ_k}a|/|a| agrees with it within 1% (the two differ only by the float32 rounding of g_{k+1}).
6. One end state (a), (b), (c), (d), (e) or (f) read from the saved factors by the Stop condition's rule (revision 1: the code halted before printing it); fact updated.

## Predictions (numeric; written before the run; judgement, not theory)
- `E9RU1_REPRO_MAX` in [0, 1e-5] (85%).
- λ_Muon with the real batch: `E9RU1_LAMBDA_MU_150` in [0.5, 0.85], `E9RU1_LAMBDA_MU_500` in [0.6, 0.9] (70%); basis: DF66's stand-in rows.
- ln D̄_SOAP − ln D̄_Muon: `E9RU1_DLND_150` and `E9RU1_DLND_500` in [0.2, 1.5] (55%); basis: a step-size judgement (SOAP's elementwise-scaled step moves the block weights further per call than Muon's orthogonalised one, over a window about half as long). Not derived.
- Which end state: (c) 45%, (a) 40%, (b) 10%, (d), (e) or (f) together 5%. Written after the knowledge audit's debug reading of λ_SOAP (`active/gates/notes/E9R.u1_knowledge.md`: 0.899, 0.908; with the stand-in g, λ carries at θ_150 and not at θ_500), so λ is not expected in C.

PREDICT: e9ru1_mem | E9RU1_REPRO_MAX | 0 1e-5 | E9R.u1 contract, Predictions
PREDICT: e9ru1_mem | E9RU1_LAMBDA_MU_150 | 0.5 0.85 | E9R.u1 contract, Predictions
PREDICT: e9ru1_mem | E9RU1_LAMBDA_MU_500 | 0.6 0.9 | E9R.u1 contract, Predictions
PREDICT: e9ru1_mem | E9RU1_DLND_150 | 0.2 1.5 | E9R.u1 contract, Predictions
PREDICT: e9ru1_mem | E9RU1_DLND_500 | 0.2 1.5 | E9R.u1 contract, Predictions

## Run
No run is owed (revision 1). The run made was `e9ru1_mem` (`bench/e9ru1_mem.py`, login-node GPU, no allocation); its saved output is `$SCRATCH/hn_logs/bso_E9Ru1/mem/results.json` (md5 6c7acfd83152a963d9eddbad10efc323).

## Revision 1 (after the run exited 9; written with its numbers seen)
**Cause of the exit.** Every replay check, V3, V4 and V5 passed. V2 failed on SOAP's rows only: |Σ c_t g_t − m|/|m| = 0.00198 and 0.00204 against 1e-3 (`$SCRATCH/hn_logs/node/e9ru1_mem.log`; DF103). The 1e-3 limit assumed the optimizer's memory is the linear sum to better than that. Published `soap.py` keeps the first moment rotated in its eigenbases and at every step rotates it out and back in (`update_preconditioner`: `project_back`, then `project`; float32 matrix products), and the replay ran with TF32 on.
- On saved output: the CPU smoke of the same code (no TF32 arithmetic on CPU) gives 3.0e-6 for SOAP (`$SCRATCH/hn_logs/held/E9R.u1/smoke_r02.log`, L28, L62); Muon's buffer, which is never rotated, gives 1e-7 on the GPU run.
- Read on a login-node CPU from `replay_soap.pt` (md5 e7be0973c85e082c74ea6b91b8b6b2ec; arithmetic, no run; the few-line script is not saved), θ_150 / θ_500: Σ c_t g_t against the replay's own memory 0.00203 / 0.00209; that memory against the saved m 0.00022 / 0.00021. So the residual is between the sum and the optimizer's own memory, not between two trajectories. With wrong weights the residual is 0.080–0.087 (β1 = 0.89 or 0.91) and 0.45–0.50 (shifted by one call): the failed check's purpose, to catch a wrong c_t, is met.
- The attribution to TF32 in the rotations is read from the code and the CPU/GPU contrast; no run isolates it.
**What changes, and what does not.** V2 for SOAP and V6 change as written above; this is a change of a check after the run, and is labelled so wherever the end state is cited. The identity, the factors, the thresholds 0.1 and 1/2, the order of end states and the predictions are unchanged. The split is of s = |N_{θ_k} p|/|a| for the exact-arithmetic sum a = Σ c_t g_t with SOAP's weights along SOAP's replayed trajectory. That s agrees with the share E9R read from the saved m: 0.10203 against 0.102026, 0.0315278 against 0.031550 (the unrounded values, `active/gates/notes/E9R.u1_code.md`, L21), under 0.001 in the logarithm. A rerun would repeat the same numbers (the replays equal the saved states exactly) and is not made.
**Reading of the saved factors** (the Stop condition's rule; arithmetic on results.json; 1 seed, preliminary). ln SOAP − ln Muon:

| state | gap Δ | D̄ | Γ | C_n | 1/C_g | λ |
|---|---|---|---|---|---|---|
| θ_150 | 0.597 | −0.209 | 0.457 | 1.163 | −1.214 | 0.399 |
| θ_500 | 0.602 | −0.130 | 0.425 | 0.992 | −0.894 | 0.209 |
| δ/Δ at θ_150, θ_500 | | −0.35, −0.22 | 0.77, 0.71 | 1.95, 1.65 | −2.03, −1.49 | 0.67, 0.35 |

Both gaps are present. Γ and C_n carry at both states; λ carries at θ_150 only. **End state (b): several factors, Γ and C_n.** The nearest carry line is more than 0.09 in the logarithm away (λ at θ_500, Γ at θ_500 0.12), against the 0.002 by which the sum and the memory differ. Record, not a decision: C_n and 1/C_g nearly cancel (ln of C_n/C_g: −0.050 at θ_150, 0.098 at θ_500), so C_n's large excess does not by itself raise SOAP's share; the rule names factors one by one.


## Lookups
- Theory relied on: THEORY.md §2.8 (L206–L209); E9R's limit = orthogonal projection (von Neumann) [exact]; outputs invariant along the symmetry tangents, so gradients are orthogonal to them at the same θ [exact]. New mathematics: the identity above (exact).
- Facts used: DF66, F23 (1 seed, preliminary).
- Labels: 1 seed (5), CE, two states, one synthetic bench, preliminary. SOAP and Muon are reference memories here; nothing is ranked.
