# Theory proposal: state DERIV stage S4 (the CE per-flop objective) on the merged S1 counts

Proposer: theory expert fork (propose_next job 20261214-010609_NONE_propose_next_b265, HEAD a3627a3), 2026-12-14.
Unaudited. No run, no GPU. Nothing is derived in this file yet.

## Gap
- DERIV is the main line (CHARTER L405). Its contract's last theory stage is S4, and it stops when S4's CE update is
  stated with its marks and every input is labelled measured, derived or open
  (`active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md` L16, L74–91).
- What theory/ holds in its place is §10.2, "the per-flop template", under "Not yet theory", with
  `OWED: turn §10.2 (the per-flop template) into a theory statement or drop it | theory | none` (`theory/THEORY.md`
  L801). The debt check lists it with no follow-up (OW-025130aaab). It was written before S1 and has no costs.
- S1 and S4's cost totals are now merged (§5.11b). Assignment E12 (`active/gates/ASSIGNMENTS.json` L149) gives S4 on S1
  to a theory fork, checked by a separate one. No theory job is queued for it. (The swarm's DERIV record still reads
  "next: stage S1 cost model"; that is stale and is not theory's to edit.)

## Decision value (R-H00)
- Next decision: which design piece is built next, by E[Δ_c]/(S1 cost), and what S5COMMON's readout has to supply to
  decide it. The statement should be fixed before that readout runs (it is blocked on the TF32POOL install).
- Precision: exact statements and counts; candidates within about 15% are ties (DERIV L12).
- Effort: small (one derivation from merged statements, one separate check; no GPU, no run).

## Needed? (R-H0)
- R-H0a: partly in theory/. The pieces are exact (Definition 5.1, Propositions 5.10, 5.11, 6.2, Theorem 5.7); the S4
  statement that joins them for CE with costs is not there.
- R-H0b: costs are counted (§5.11b). Decreases at common states are not measured (S5COMMON, not yet run).
- R-H0c: tm4's stage 5 note (merged as §10.2) is the earlier form, on provisional costs. What is new: the S1 counts and
  Δ*, the noisy operator value, in place of D₁δcos²_G.
- CAPEST (`active/inbox/2026-12-14_0047_propose-next_active.md`) decides which cap estimator CE designs carry. S4 keeps
  c_R as a parameter and does not decide it.

## What the statement has to contain
1. The CE objective and the pair rule U_ij = C_jΔ̄₁(d_i) − C_iΔ̄₁(d_j), with Δ₁ labelled [truncation: order 1, kernel
   at θ] and the measured real-loss decrease as what decides.
2. The necessary condition per pair that cost alone gives: candidate c is above SOAP per flop only if
   Δ_c/Δ_S > C_c/C_S, with C from §5.11b and c_R a parameter. With a whole-batch root test the ratio is about 31–40
   (§5.11b), so that candidate class needs a stated reason for such a decrease ratio or a cheaper cap.
3. Theorem 5.7 with a cap read on the training batch. Such a cap scales with b, so it belongs in κ, not in c₀
   (§5.11b: c₀ = C₀/(3Fκ)). With C₀ = S − 3 and a K = 24 root test (κ = 25) c₀ falls 25-fold from SOAP's and b*
   5-fold, if r is unchanged. To be checked, including which part of each candidate's cost scales with b.
4. The input table: each input of the CE update marked measured (with its fact), derived (with its statement) or open
   (with what settles it). MSE stays [open].
5. §10.2 replaced by the statement, with its DONE line.

PROPOSE: followup | DERIV | state DERIV S4: the CE per-flop objective and input table on the merged S1 counts, replacing THEORY.md §10.2; separate theory check before merge | bs_optimizer/theory/inbox/2026-12-14_0106_propose-next_theory.md
