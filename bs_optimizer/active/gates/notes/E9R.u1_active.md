# E9R.u1 active audit (dispatcher fork, job 20261214-024302_E9R.u1_audit_18e8, HEAD 13edff0)
Contract theory/inbox/E9R.u1.md, md5 602b6a6fc298360da4038cc6582ca912.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | whether a contract with a carried memory may log the memory's removed share as a no-product reading of how far the weights have moved under it

## Checked against files
- Identity: Gamma, C_n, C_g, lambda multiply out to |N p|/|a| = s. N_{theta_k} g_{k+1} = 0 gives N a = N p. Exact as stated.
- Gap: ln(0.102/0.0587) = 0.553, ln(0.0315/0.0172) = 0.605. lambda_Muon from DF66's rows 0.630 and 0.731; absolute removed parts agree with and without g (0.003014/0.003013, 0.001021/0.001022).
- c_t: muon.py L35-36 (momentum.lerp_(grad, 0.05); update = 0.05 g + 0.95 buf) gives 0.9025 buf + 0.0975 g. soap.py skips the first step, so t starts at 2; a1s3_split.py L144 forms the raw (not bias-corrected) m used by call k+1.
- muon_update changes p.grad in place (grad.lerp_): the replay must save g_t before opt.step(). Note for the code.
- Predictions numeric with PREDICT lines and labelled judgement. Labels 1 seed, preliminary. Login GPU, no allocation.

## Findings
1. MUST (R-H00, L6-L8 against L31-L34). The named decision is whether the removed share may be read as weight displacement. The deciding rule reads only which factor carries the SOAP-minus-Muon log gap. s = Dbar * Gamma * C_n/C_g * lambda exactly, so s reads Dbar only where the other three factors' product stays about constant over the states where it would be read. "ln Dbar carries" (more than half a between-arm gap) does not show that: the other factors may still differ by up to as much. Minimal fix, no new run (the factors per arm and state are already records, L49): state the logging consequence on a within-arm test (theta_150 against theta_500, each arm: ln Dbar difference against ln s difference), or drop the logging consequence and name as the decision only what the end state fixes (which factor accounts for the difference E9R left open).
2. MUST (R-H00 stop condition, L8, L50). The end states are not exhaustive or exclusive. Two non-Dbar factors can each have the gap's sign and more than half of it at both states (others negative): that is neither (b) "another single factor" nor (c) "no factor". Dbar together with a second carrier reads as both (a) and a case where the share also follows something else. lambda alone already gives 0.46 of 0.55 on Muon's side, so this is not a remote case. Fix: one rule that assigns every pattern of the five factors at two states to exactly one printed state.

## Not blocking
- "A factor carries": say that the fourth factor is 1/C_g.
- Verification 4's 1e-4 has no source; if gradients are TF32 (container default) rounding may put more than that in the null space. Name its source or print the value and set the bound from a float64 recompute.
- The Muon replay starts at state_00000.pt, whose md5 is not in d1_scale.MUON_STATES and which holds no aux Adam state: the script pins it and handles the empty state.
- The gap the run reads uses the real batch g, not DF66's stand-in; a gap near 0 makes "more than half" empty. Say what is printed then.

## Row
- R-H00 FAIL (findings 1, 2). R-H0a-c PASS (Needed? block present and matches THEORY 2.8, DF66; not tried). R-H5 PASS. R-H6 N/A. R-H8 PASS. R-H10 PASS. R-H11 PASS. R-H13 N/A to the text. R-H14 PASS. R-S1 PASS. R-S2 PASS. R-S3 PASS (one script, two replays).
ROW: BLOCK

Correction to the line references above: finding 1 reads contract L5 and L8 against the identity (L29-L33 section); the per-arm factor records are at L40, not L49. Finding 2 reads L6 and L8.

## Re-audit of the revised contract (dispatcher fork, job 20261214-025047_E9R.u1_audit_9d90, HEAD e53940b)
Contract md5 b769b2bc8c5b06dbe02628ce8fc04f1e (md5sum checked). Whole contract read, not only the changed lines.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.md | The result does not license logging the removed share as a reading of weight displacement: two arms at two states do not show that the other factors stay constant.

Earlier must findings
- Finding 1 (logging licence): answered. L5 drops the licence; the decision is what is recorded for DF66's difference and what the next why studies.
- Finding 2 (end states): answered. L8 tests (d), then |C| = 1, >= 2, 0: exactly one state for every pattern.

Checked: identity multiplies out to |N p|/|a|; N a = N p; 1/C_g named; verification 4 now a float64 bound; Muon start state pinned and g_t saved before opt.step(); e9r_rounds.py md5 matches; bench/e9ru1_mem.py does not exist yet (needs code review).

Non-blocking
1. (d) is tested "at either state" and also catches a negative gap. L5 and L8 then call it "no gap once the real batch gradient is used". With one state below 0.1 and the other not, or a reversed sign, that sentence is false. The code prints the signed gap at both states; the fact must say "stand-in product" only for the state(s) with |gap| < 0.1, and keep a remaining or reversed gap as an unexplained difference (R-S2, R-H15).
2. L33 still says SOAP's lambda is not known; L54 cites the knowledge audit's debug values (0.899, 0.908). DF20's states (gB, SOAP state) are not listed as reused.
3. Lookups lists no products (per-call weights and block gradients of both arms, planned ASSETS rows).

Rows: R-H00 PASS. R-H0a-c PASS (Needed? present; not tried). R-H5 PASS (DF66, F23, pool, states, Limit cited; notes 2, 3). R-H6 N/A (no design; identity exact; 1/2 and 0.1 disclosed as chosen criteria). R-H8 PASS (numeric, labelled judgement; cost stated). R-H10 PASS (login GPU, unbilled). R-H13 N/A to the text (run time). R-H14 PASS (revision with changed content). R-S3 PASS.
ROW: PASS
