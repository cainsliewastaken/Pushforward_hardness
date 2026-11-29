# Theory audit: A2 contract v1 (2026-11-29)

Item: `active/inbox/2026-11-29_worker_A2-contract-v1.md`, md5 aba548ce228c561596229610e15fa079 (verified). Auditor: theory admin (done myself; it is short). Read-only, nothing run. Audited proportionately (charter §6).

```
VERDICT: PASS (no blocking item; two notes). P1–P7 below.
```

## R-H0a (first): PASS
- Right: BEST_STEP does not decide the end loss after 600 steps (§8). No theorem says that a step outside R raises the loss; R only bounds where the best step is sought (Theorem 5). So whether the failure goes with leaving $S$ is a measurement.
- Right: whether a given step lies in $S$ is a computation. $m=\max_ur_u$ (Theorem 3), $m<1\Rightarrow d\in R$ (Theorem 3.2, no G′ needed), and $m\ge1$ is labelled "outside S (membership in R undecided)" because $S\subseteq\{\hat m<1\}\subseteq R$ (H1 E1). It is never called "outside R". No `edge_lin`, no root test, no certification (R-H2a, C9, C10).
- Right: R involves the inputs only, not the targets (§3), and sources are per sequence. So $m_{B\cup P}=\max(m_B,m_P)$ exactly, and MSE and CE share the same R at the same state and step.
- R-H1/R-H2/R-H3/R-H11: PASS. Each pair is one seed and labelled preliminary.

## Notes (non-blocking)
- **n1 (a free exact check).** Both runs of a pair share the seed, so they share $\theta_0$ and the batch at step 1. SOAP's first-step direction does not depend on the rate, and the schedule factor is the same. So $m(d_1^{\rm fail})/m(d_1^{\rm fine})=\eta_{\rm fail}/\eta_{\rm fine}$ **exactly** (Theorem 3.1). Add it as a code check; a mismatch is a bug. Over the first steps, while the states still nearly coincide, this is also the baseline that branch B's "within 1.5× the rate ratio" refers to.
- **n2 (reading branch A).** $S$ uses Theorem 3's $m$, which includes the removable tanh and softmax poles (H1 Corollary). Report the attaining kind (already listed). A pair that separates only through a pole-type attaining source separates on $S$, not on R. Record it as such, so that the stage-4 candidate is not misdescribed.

## Theory admin's predictions (written before any run; [T] theory, [F] facts)

| Id | Prediction | Basis |
|---|---|---|
| P1 | Fine runs: fraction of steps 1–150 with $m_B\ge1$ is 0.85–1.0 in every pair (80%) | [F] F2 `edge_lin` at MSE 0.01: 59.6 at step 25 and 6.9 at step 85 (an estimate; linearised and exact agreed within 0.99–1.19 at CE θ_150, M3). Extrapolated, that is about 0.7 at step 150 at rate 0.01. [T] By homogeneity, rates 0.02–0.04 multiply it by 2–4, so it stays above 1 through step 150 |
| P2 | Failing runs: 0.9–1.0 (85%) | [T] the same, times the rate ratio (1.2–1.25) |
| P3 | Steps 20–100: fine-run median $m_B$ 5–40 and maximum 50–300 (early steps); failing-run median 1.0–2.0 times the fine run's, i.e. within 1.5× the rate ratio in at least 3 of 4 pairs (70%) | [T] homogeneity while the states are close; [F] F2 magnitudes |
| P4 | $m_P/m_B$ median 1.15 (1.02–1.4), and at least 1 at 80% or more of the sampled steps | [T] a maximum over more sequences (256 against 32; it is exactly at least 1 only for nested sets); [F] D against F at CE θ_150 differed by about 0–2% for 2× the sequences (F10/F12, root-test estimates) |
| P5 | Failing plateau (steps 20–100): $\Delta L_P>0$ at 35–50% of steps; sign correlation with $m_B\ge1$ about 0 (absolute φ below 0.2), since almost every step has $m_B\ge1$ | [T] P2 leaves no variance in the indicator; [F] the §3 trajectories (slow plateau, no jumps) |
| P6 | Branch B 70%, C 20%, A 10% | [T] P1–P3: both runs far outside $S$ with comparable $m$; [F] F8 MSE 50 (capped directions got 0.05–0.80 of SOAP's decrease) |
| P7 | Held-out losses at steps 10–150 match F1c to 4 decimals in all 8 runs (90%) | [F] F1c reproduced F1 exactly on the same code path |

**What a branch-B outcome means for the decision:** a cap at $1/m$ would shorten the fine runs' steps about 5–40× early on, so it is not a candidate design. The failure is then a multi-step effect, outside BEST_STEP's scope (§8), and is recorded as a fact. A miss is diagnosed under R-H2b before any theory gap is named; per charter §6 the main agent first asks whether it changes the next decision.
