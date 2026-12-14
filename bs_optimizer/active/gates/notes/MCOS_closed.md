# MCOS rev 1: closed audit (closed role, dispatcher fork, job 20261213-235657_MCOS_audit_e55b)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 78f2379f771493a24b1d2fd4dc3eb61a
HEAD: 491832e
DECISION: for the memory rule that replaces a fixed β1, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Not touched: no step is taken and no cap is read.
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: nothing is a theory result; the σ²(θ_k) truncation is named as one.
L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: S, σ² and c need independent groups only.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: the reading is of the memory at a state.

## First item, R-H0c: NOT_DONE_BEFORE
Searched: closed/INDEX.md and closed/SUMMARY.md (whole); knowledge/INDEX.md, knowledge/ASSETS.md (D4, D6, D3 rows), F4, F20, F22, DF6 to DF9, DF21; D4 and D6 results and logs under $SCRATCH/hn_logs; D4 rev 2.7, D6 rev 4.8, S5COMMON readout rev 1.4; the R20 request and its answer.
No record holds ρ, or an unbiased |ḡ|² and one-batch noise energy along published SOAP. The split the task asks for has not been made. closed/ C6, C8, C9, C10 and C11 are not touched. Parts of the question and of its products are held or planned (R-H5).

## R-H5: FAIL (two findings)
M1 (must). Contract L19 gives as measured only the cosine (F22, F20) and repeats F22's "|m|, |g_D|, |ĝ| are not measured". DF21 (d4_onestep_ce) holds, at θ_150 of published SOAP, rate 0.025, on the same D (1024, seed 31001, TF32 off): |g_D| 0.1572, |m⁻| 0.07717 (the memory before call k+1's gradient), cos(m⁻, g_D) −0.1229, and the half-split error of g_D, 0.3338 of |g_D − m⁻| = 0.1835. So |g_D| and the memory's norm and angle to it at one of the six states, and a noise reading of g_D there, exist. The R-H0b answer is wrong and DF21 is in no Lookups line.
Fix: list DF21 with these numbers, say that m there is pre-reading (m = 0.9 m⁻ + 0.1 ĝ) and what MCOS adds, and use |g_D| = 0.1572 as a second check at k = 150.

M2 (must). The two options of the DECISION (L12) each have a record that the contract does not name. L21 searched closed/ for the labels R20 and E25 only, and L64 names D3, BGPRIOR and BGKSTEP.
- On hold: OH2 and OH3 (transport added to SOAP's averaged gradient) and OH5 (a measured gain, that is averaging, in place of fixed β1).
- Measured: DF6 reads transport's one-step value on SOAP's carried memory at θ_150 and θ_500 at an independent scale (b − a positive, about 3% and 15% of dec_a at θ_150, about 1% at θ_500; 4 batches, no SE). DF9 holds the gains g_a, g_b at the same states.
- Planned: D6 rev 4.8 (approved, queued) measures the same transport contrast on 64 batches with crossed SE, to decide "whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term"; S5COMMON's readout rev 1.4 reads D6-a and D6-b at k = 150, 300, 500, 550.
None of these gives the noise/old-gradient split, so none settles MCOS. But a reader cannot tell what MCOS's "the next item is transport / averaging" does to D6, which already tests transport on the real loss at two of MCOS's states.
Fix: name OH2, OH3, OH5 (all stay on hold), DF6, DF9, D6 rev 4.8 and S5COMMON; say that MCOS reads an energy share and not a loss; and say what each outcome changes beside D6 (for example, the reading orders the design's next new contract and neither cancels nor replaces D6). No arm or threshold has to change.

## Row
R-H9 PASS: nothing is closed or shelved; L15 says the reading closes neither option.
R-H14 PASS: a first contract for R20; STATUS history is DRAFTED only. R20 was assigned (E25) and never opened.
R-H1 PASS: published SOAP by replay with the F1c held-out check and the F22 cosine check; D is used as a stand-in. See W1.
R-H3 PASS: σ² at θ_k for all past states, and the dropped dependence of later θ on earlier noise, are stated (L42).
R-H4 N/A: published SOAP is read, not compared or ranked.
R-H11 PASS: one seed, one loss, one trajectory, labelled preliminary (L50).
R-H0p on this row: PASS. No option treats the cap or R as a choice, and no reading is called a theory result.

## Wording and flags (non-blocking)
W1. L26 calls its m formula soap_parts. soap_parts (bench/d3_scale.py L327 to L350) returns m without the bias factor; d3_scale.py L578 applies 1/(1 − 0.9^t). The code must take that line too (at k ≥ 105 the factor is within 2e-5 of 1, so the printed norms barely move).
W2. L45 to L48: the rule has no line for Q ≤ 0 (c²/S above |m|²); such a ρ is negative and would read "old gradients" under L47. With cosines of 0.009 to 0.160 it is unlikely; count such a state as unresolved.
W3. R-H0b products do not name D4's planned x_groups_k150 and k500 (ASSETS row for rev 2.6; rev 2.7 is the current contract): 8 group means of the same D. Say whether MCOS's 32 D groups serve both.
W4. active/inbox/2026-12-13_2345_active_R20-contract.md is byte-identical to the audited file (same md5), and the FOLLOW-UP line (L3) points to that copy. Active to keep one of record.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | F22 and F20 have the cosine only.
QUOTE: bs_optimizer/knowledge/facts/DF21.md | |x| 0.1572, |m⁻| 0.07717
QUOTE: bs_optimizer/closed/INDEX.md | Transport added to SOAP's averaged gradient
R-H0c: NOT_DONE_BEFORE
ROW: BLOCK
VERDICT: BLOCK (M1, M2)

# MCOS rev 2: closed audit (closed role, dispatcher fork, job 20261214-000604_MCOS_audit_5124)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 c93864b76ea171639b2dd23ba42f8197
HEAD: 6d363c5
DECISION: for the memory rule that replaces a fixed β1 in the design, is the next item averaging (a gain that lowers the noise in the memory) or transport (moving old gradients to the current state)?

Read: the committed text of rev 2 (commit d5ff032). RULINGS: as quoted in the rev 1 section above; rev 2 touches the same ones and obeys them.

## First item, R-H0c: NOT_DONE_BEFORE
The rev 1 search stands. No fact holds the noise and old-gradient shares of m along published SOAP, and no closed/ entry covers them. The R20 request's cheapest test (|m|, |g_D|, |ĝ| and the split of m along and off g_D) is printed by item 6 of the computation.

## Rev 1 findings
M1 closed. L26 gives DF21's |g_D| 0.1572, |m⁻| 0.07717, cos −0.1229, the half-split 0.3338 and |g_D − m⁻| 0.1835, as in the fact; it says m⁻ is the memory before call k+1 and what MCOS adds; L40 uses both norms as checks at k = 150; L77 lists DF21.
M2 closed. L31 to L33 name OH2, OH3, OH5, DF6, DF9, D6 rev 4.8 and S5COMMON readout rev 1.4; DF6's shares match the fact (~3% and ~15% at θ_150, ~0.6% and ~1.3% at θ_500). L17 to L20 say what each outcome does beside D6, and that the three holds stay on hold. done.txt has no run of D6 rev 4.8 (d6_onestep48) and only stopped, earlier attempts of the S5COMMON readout (exit=6).
W1 and W4 of rev 1 are addressed (L38, L5); W2 no longer applies (ρ_M uses E, and L59 covers E ≤ 0); W3 is addressed (L29: the 8 group means D4 plans).

## Row
R-H9 PASS: nothing is closed or shelved; L16 says the reading closes neither option.
R-H14 PASS: rev 2 answers audit findings with new content; no move back.
R-H5 PASS: not a repeat; the held, measured and planned records on both options are named with the difference.
R-H1 PASS: published SOAP by replay with the F1c and F22 checks; D stands in for the data and is named (KG1).
R-H3 PASS: σ² at θ_k for past states, the order-2 G on 256 sequences and P's ĝ term are stated as truncations or stand-ins.
R-H4 N/A: published SOAP is read, not compared or ranked.
R-H11 PASS: one seed, one loss, one trajectory, labelled preliminary.
R-H0p on this row: PASS. No cap or bar is treated as a choice; no reading is called a theory result.

## Flag (non-blocking, wording)
W5. The working file and HEAD differ from the audited md5 by one seed at L46 (H: 31097 to 31061, md5 9f7031adf211498b96804ea5e02364c2), committed by 212e7a9, an OH1 follow-up job. H is in no group and no item here depends on the seed. Active to record the version of record (CARRIED line or re-queued md5) so the signatures bind to the file that runs.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | It neither cancels nor replaces either, and D6 still decides whether the D4 line carries
QUOTE: bs_optimizer/knowledge/facts/DF6.md | Transport pairs at η_D (b − a, same batch and F), positive at 4/4 batches in every pair
QUOTE: bs_optimizer/closed/INDEX.md | Transport added to SOAP's averaged gradient
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS
