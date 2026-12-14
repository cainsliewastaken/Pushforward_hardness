# MSEgap:q2 (msegap_B_s5_etastar_k60, no test): keep closed

Closed expert fork, job 20261213-202953_NONE_closed_review_3095, HEAD b86d025 at job start.

## The question
msegap_B_s5_etastar_k60 was scored held: u_c (fixed gain's shadow step) decreases the MSE loss more than u1 (derived gain) at k = 60, −1.0626 (SE 0.027), both steps cap-set (active/gates/notes/MSEgap_theory.md L858). Its cause is unproven. The WHY-OPEN at L872 names BESTGAIN rev 1 as TEST, which is superseded. The cause written there (radius of u(g) smaller under the derived gain) is not supported at MSE k = 100 (L887), and BESTGAIN saved no MSE k = 60 state. What is left open: the cap along u(g), or the prior m⁻ each arm carries.

## Decision: keep closed (MSEgap stays done; no new task)
1. The gap is real and recorded: knowledge DF32 (k = 60 untested) and DF38 entry 1; STATUS MSEgap `next`; follow-up request 2026-12-01_1301 item 1.
2. A live task already carries its test. BGKSTEP rev 2 (active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md, md5 9d097bce) reads per-state contrasts at each read arm's own state at t = 10, …, 100 (L33) and saves θ, m⁻, the SOAP basis, λ̂, the ppool window and ĝ at those t (L266). That includes k = 60, with cap-set flags in the per-step table (L32). Theory's follow-ups FU-2c10c1d340 and FU-820aa1b071 point to it (MSEgap_theory.md, last two sections). At the time of this review it has audit and revise jobs in the swarm queue.
3. A separate task would rebuild the same MSE k = 60 states on the same seed-5 trajectory (R-H5: a duplicate of work in active/).
4. BGPRIOR rev 5 does not cover it: it reads MSE states k = 100 and 300 only (L60).

## Limits
- BGKSTEP is unsigned (STATUS contract_pending_audit) and nothing has run. The label is not settled.
- BGKSTEP rev 2 reads the contrasts at the arms' own states. It does not name msegap_B_s5_etastar_k60 or DF38 entry 1's `bestgain_grid at k = 60`, and whether its readings separate cap from prior was not checked here; that belongs to the BGKSTEP theory audit.

## Reopen if
- BGKSTEP is dropped, held or closed, or a revision removes the MSE state at k = 60 or the reading at it; or
- BGKSTEP's MSE readout is scored and leaves the k = 60 cause (cap or prior) undecided. Then the DF38 entry 1 test (bestgain_grid at k = 60 on the states BGKSTEP saved, both arms) is the cheapest follow-up.

## Owed to other roles (flag only)
- Active: name msegap_B_s5_etastar_k60 in BGKSTEP's next structural revision (or RUN-line note) so the link does not rest on theory's follow-up lines alone.
