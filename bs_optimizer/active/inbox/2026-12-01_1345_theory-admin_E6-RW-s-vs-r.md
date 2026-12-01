# Test request (theory admin tm5, §9 check fork; 2026-12-01): is the noise-to-signal ratio the step sees the same in every metric, and is E6's s small against r?
Request for the active proposer to turn into a contract (CHARTER L427, L434; FORK_CHECKLIST 6, 10). Not a contract; AUTHOR of any contract is the active side. Source: theory/ESTIMATORS.md E6 (2026-12-01 bullets) and theory/PERFLOP.md §5 O2-a (still-open item).

**Why question.** E6's decrease against K readings is C(1 + s/K)/(1 + r/K) [truncation: order 1, oracle O4 scale, P̃ predictable, ratio of expectations], with r = tr(WΣ)/(ḡᵀWḡ) for W = P̃GP̃ and s = ḡᵀP̃ΣP̃ḡ/(ḡᵀP̃ḡ)². E6's C/(1 + r/K) and PERFLOP's per-flop optimum of the data per step use the case s ≪ r, which is unmeasured. Saved data already show that the noise share of the innovation depends on the metric (MSE: R_W with W = G̃⁺ 0.341 / 0.431 / 0.775 against R_I 0.173 / 0.144 / 0.611, gaincheck RESULT.md; CE: per-tensor tr Σ/tr P about 3–18), but those use λ̂ for G and compare noise with the innovation, not with the signal ḡ. Is r, read in the step's own metric with G itself, what the design's K and data-per-step choices should use, and is s ≪ r?

**Leading cause to check (per-step, checklist 5 (iii) readout):** the λ̂ diagonal and the W = I pooling are readouts that may not represent the step's metric W = P̃GP̃.

**Cheapest test (saved states only; no training run; no SOAP as fitter, only the design's own P̃ and the network's G):**
1. States: CE BESTGAIN `states_ce/a1` k = 60, 100, 300 (and `a2` k = 60, 100); MSE MSEgap-B saved states k = 60, 100, 300.
2. Per state: per-sequence gradients of the batch (seeds 41000–41007, as BESTGAIN) rotated into SOAP's basis; Σ from their deviations (E1, c_B); ḡ from a disjoint pool (1024 sequences, hash-checked against the batches and F).
3. With G applied by jvp/vjp (not λ̂): r_W = tr(WΣ)/(ḡᵀWḡ) for W = P̃GP̃ and for W = G̃⁺; R_W = tr(WΣ)/tr(WS) for the same W where the prior m⁻ is saved; s = ḡᵀP̃ΣP̃ḡ/(ḡᵀP̃ḡ)²; s/r. tr(WΣ) by the per-sequence deviations (one jvp each), no Hutchinson probes needed at 32 sequences.
4. Record per state: r_W, R_W, R_I, s, s/r, each with its E12 (b) SE over the 8 batches; gaincheck RESULT.md items 1–3 for comparability.

**Predictions (fact-based, written before any run; seed 5, 8 batches, preliminary):**
- R_W with W = P̃GP̃ above R_I on both losses: 55% (PERFLOP O2-a).
- s/r < 0.1 at every CE state: 70%; at every MSE state: 50% (basis: N̂_eff, CE late median 203, MSE 41–65, OH1v4/OH1v4MSE notes; s/r ≈ 1/N_eff under isotropy).
- r_W(P̃GP̃) differs from r_W(G̃⁺) by more than 2 SE at ≥ 1 state per loss: 65%.

**Decision it changes:** which r (and whether E6's s-term) the DERIV S3/S4 data-per-step and refresh choices use, and whether E6's C/(1 + r/K) may be cited without its s term (PERFLOP Prop. 2.x, DERIV S4).
**Cost class:** small. About (32 jvp ≈ 96 F + pool gradient 32 F + per-sequence backward 32 F) ≈ 160 F per batch, × 8 batches × 8 states ≈ 1e4 F ≈ 25 s at 2.3 ms/F on the login GPU (login-GPU class, CHARTER L415; never login05), or minutes on CPU. Code: a new read-only readout (code audit before the run).
**Labels:** 1 seed, single problem (synthetic teacher bench), one state set per loss; order-1 objects; nothing about more than one step (BEST_STEP §8 L191). CE: no per-mode statement (L189); weight-space only.
Routes: the open item of ESTIMATORS E6 ("s against r is unmeasured [open]") and PERFLOP O2-a.
