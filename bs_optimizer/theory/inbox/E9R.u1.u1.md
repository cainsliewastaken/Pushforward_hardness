# E9R.u1.u1: E9R.u1's end state, read from its saved rows despite the failed Verification 2

Drafted by the theory expert's dispatcher fork (job 20261214-114728_E9R.u1.u1_draft_f3cc, HEAD 84b9b44d, later 72e90dba). Opened by `bs_optimizer/records/facts/e9ru1_mem.json`, difference 1. Decided from saved output: no run, no code change. Unaudited.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

**Why question:** which exact factor makes SOAP's memory carry a larger null-space share than Muon's (CE θ_150, θ_500)?

Labels: 1 seed (5), CE, states θ_150 and θ_500, each arm on its own trajectory (published SOAP, published Muon), single problem (synthetic teacher-sequence bench), preliminary. The two optimizers are where the states come from; neither is a bar and nothing is ranked.

## Decision (R-H00; first)
- **Next decision this changes:** what is recorded as the account of DF66's open difference, and so what the next why studies: the factors named below, not a re-run of E9R.u1.
- **Precision:** δ_f,k/Δ_k on the right side of 1/2 for each of E9R.u1's five factors at both states.
- **Effort: small** (arithmetic on one saved file; no run).
- **Stop condition:** once the end state is read and the failed check is shown to move no carry test.
- **Result:** end state **(b) several factors: Γ, C_n**, under E9R.u1's rule. C_n cancels against 1/C_g (below), so the usable statement is about Γ.

## Needed? (R-H0a–c)
- **R-H0a theory: partly.** THEORY.md §2.8 gives the mechanism (bs_optimizer/theory/THEORY.md:207): a memory built at earlier weights need not lie in range(G(θ)). The exact five-factor identity is E9R.u1's (bs_optimizer/theory/inbox/E9R.u1.md:29). Neither gives a factor's size.
- **R-H0b knowledge: partly.** DF103 has every factor at both states (bs_optimizer/knowledge/facts/DF103.md:9) and records that no end state is read (bs_optimizer/knowledge/facts/DF103.md:14).
- **R-H0c closed: not tried.**

## Why the failed check does not reach the decision [exact, given the measured V2]
Verification 2 compares a = Σ c_t g_t with SOAP's saved first moment m: |a − m|/|m| = v, with v = 0.00198 (θ_150) and 0.00204 (θ_500). Every factor is computed from the replay's θ and g and the coefficients c_t, not from m. So they are exact factors of the share s(a) of a. The question is about s(m). Write e = m − a and ε = |e|/|a| ≤ v/(1−v). N_θ is an orthogonal projector, so
$$|s(m)-s(a)|=\Big|\frac{|Nm|}{|m|}-\frac{|Na|}{|a|}\Big|\le\frac{\varepsilon\,(1+s(a))}{1-\varepsilon}.$$
*Proof.* |Nm| is within |e| of |Na| and |m| within |e| of |a|. ∎
So ln s(m) = ln s(a) + η with η a sixth, arithmetic term, |η| ≤ 0.022 (θ_150) and 0.070 (θ_500). The gap of SOAP's saved m is Δ_k + η, and Δ_k + η = Σ_f δ_f,k + η. No cause of e is needed for this bound. (DF66's share of the saved m, 0.102 and 0.0315, agrees with s(a) to the printed digits.)

## The numbers (from `results.json`, md5 6c7acfd83152a963d9eddbad10efc323)
Δ_k = ln(s_SOAP/s_Muon): 0.597 (θ_150), 0.602 (θ_500). Both states are "present" (Δ_k ≥ 0.1, also with η).

| factor | δ θ_150 | δ/Δ, range over η | δ θ_500 | δ/Δ, range over η | carries at both |
|---|---|---|---|---|---|
| D̄ | −0.209 | −0.34 to −0.36 | −0.130 | −0.19 to −0.24 | no |
| Γ | +0.457 | 0.74 to 0.79 | +0.425 | 0.64 to 0.80 | **yes** |
| C_n | +1.163 | 1.88 to 2.02 | +0.992 | 1.49 to 1.86 | **yes** |
| 1/C_g | −1.213 | −1.96 to −2.11 | −0.894 | −1.34 to −1.68 | no |
| λ | +0.399 | 0.65 to 0.69 | +0.209 | 0.31 to 0.39 | no (θ_150 only) |

C = {Γ, C_n}: end state (b), at every η in the bound.

## Reading
1. **Γ** (null response of the past gradients per unit displacement) is 1.58 and 1.53 times Muon's (e^δ). It is the factor that carries at both states and is not offset by a partner in the identity.
2. **C_n and 1/C_g are not two separate findings.** The identity holds them as the ratio C_n/C_g = |Σc n|/|p|, whose log difference is −0.050 (θ_150) and +0.098 (θ_500). C_n carries only because the rule counts it alone. SOAP's null parts and its gradients are both more coherent across its window than Muon's, and the two nearly cancel.
3. **λ** (past share of the right-hand side) carries at θ_150 only.
4. **D̄** opposes the gap; E9R.u1.m1 splits it into window and movement.
5. With the pair joined as one factor C_n/C_g (a grouping chosen after the numbers were seen; not E9R.u1's rule), Γ alone would carry at both states, with λ at θ_150. This is recorded beside (b), not in place of it.

## Truncations and limits
- **Post hoc.** E9R.u1 said no end state if a Verification check fails. Reading one anyway, under the bound above, is decided here after the rows were seen. The five factors and the carry rule are E9R.u1's, unchanged. The end state is not blind and scores no prediction.
- An accounting split of one quantity, not an intervention: it does not say what s would be if Γ alone were changed.
- Γ is measured, not explained. It mixes the direction of each optimizer's path with the dependence of N_θ on θ at that arm's weights.
- The identity says nothing about the in-range part of the staleness, nor about what a transport term is worth.
- 1 seed, two states, one block group, one problem.

## What stays open
- **[open]** Why Γ is about 1.5 times larger on SOAP's trajectory. No task is opened here: no design contract sets anything from Γ. Revive: (T1) a signed design contract uses the null share, or a transport or projection term, and needs Γ at its states; (T2) a second seed or problem gives a different end state.
- Why e is 0.002 is E9R.u1.u2's question. A candidate, read from code and not measured: published `soap.py` sends the first moment back and forth through its basis on every call (`update_preconditioner`, L274 and L307), with TF32 matrix products on in the replay; Muon's buffer is elementwise. In exact arithmetic with orthogonal bases m = a.
- Why SOAP's single step is longer is E9R.u1.u3's.

## Merge text for THEORY.md
None. An identity evaluated on measured series; no statement about training.

## Done means
This note is signed; the task closes as decided from saved output; DF103's open item (1) is updated to end state (b) with the labels and the post-hoc mark above. No run and no prediction is owed.

## Lookups
`bs_optimizer/theory/inbox/E9R.u1.md` (identity, rule); `bs_optimizer/bench/e9ru1_mem.py` (`end_state`); `bs_optimizer/knowledge/facts/DF103.md`; `bs_optimizer/theory/inbox/E9R.u1.m1.md`; `$SCRATCH/hn_logs/bso_E9Ru1/mem/results.json` and `log.txt` (ROW lines 27, 45, 63, 81; V2 lines). The numbers in the table were computed on a login-node CPU from `results.json`.
