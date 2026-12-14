# BGPRIOR.u1 — active note (audit job 20261214-060614_BGPRIOR.u1_audit_0027, HEAD 0cc62334)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u1.md md5 3809eb710b3dd2a091c0731ed4967e17
DECISION: which design item on the carried prior is studied next: the previous step's scale (slope estimate, curvature estimate, order or cap), or the direction G̃⁺m⁻ having moved away from the previous step
QUOTE: bs_optimizer/CHARTER.md | Per-step causes first; path effects last

VERDICT: BLOCK (2 musts, 3 shoulds).

## Checked
- Decision value passes (R-H00). The decision is named (scale of the previous step against a moved direction), the effort is small (one replay of about 10 min and one read, login-node GPU).
- Identities 1 and 2: re-derived, they hold. H0x + Qx = -eta num + eta^2 den, zero when uncapped, negative when capped for either sign of eta*. bench/oh1.py L470-481 transports st["lam"] P(dprev) with dprev = eta u (L596), so m- = m_{k-1} - eta Pi m_{k-1} on an unchanged basis.
- a from state k's lam: matches bench/bgprior_align.py L200-204. Saved keys lam_prior, m_minus, u_taken, xe, ye: present in bench/bestgain_save.py's state dict.
- R-H0b: FAIL (M1). R-H5: FAIL (M2). R-H6: PASS (the Identity 1 and 2 decomposition, Proposition 5.12a item 1, DF82). R-H8: PASS with S2. R-H10: PASS (no allocation; CPU smoke and check_repro first). R-H13: check_repro named. R-H14: no loop found (BGPRIOR.u1 is a new task, opened by records/facts/bgprior_align.json difference 1), but the contract does not record the check (M2).

## M1 (must): the contract says the previous step's record is not saved; it is
- L19: "the run's step records are every 10 steps". L67: whether step 59 of arm 2 was capped is "not known".
- res[0].info.steps_log of $SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s5_a1.json and ce_s5_a2.json has one record per step (600), with eta_star, eta, top, capped, rho24, rho32, cls. The held-out points are the every-10 series.
- Read on the login node: capped = 0 at arm 1 steps 59, 99, 299 and arm 2 steps 59, 99. eta = eta_star = 0.0095, 0.0147, 0.0133 (arm 1), 0.0180, 0.0128 (arm 2). The one cap in arm 2's steps 51-60 is step 51.
- So K = 0 at all five states by Identity 1 before any run: the "its cap" option of the decision is already excluded, and the L67 prediction "K < 0 if step 59 was capped" is moot. eta > 0 at all five also gives c > 0, so sign(cS) = sign(S) there.
- Fix: cite these records in Needed? R-H0b (what exists, what lacks: S, H0, Q, H0x, Qx), drop K/cap as an open outcome (keep it as the code check), and correct L19 and L67.

## M2 (must): Lookups does not have the WORKER_GUIDE section 4 form (R-H5)
- L87-L88: no fact labels (DF82 and DF1 are 1 seed, preliminary); no knowledge/ASSETS.md rows for the BESTGAIN states (L216-L220), their replays or the OH1 v4 reference logs (L98); no produced assets with path and contents (the states at k = 59, 60, 99, 100, 299, 300 and the read's output); no "movement history checked, stuck loop no". Needed? L17-L20 has no products line (reused / made because).
- Fix: add those lines; say the k = 59, 99, 299 states are made because BESTGAIN holds step k only.

## Shoulds
- S1: L48 rule 1 comes before rule 2, so an unresolved S hides "direction moved" even when |grad_F . a_perp| > |alpha|/2 is resolved, which needs no S. Run rule 2 first, with SE on grad_F . a_perp.
- S2: L50 names a term by X/S > 1/2 from point values; only S and H0 carry SEs (L42). N, C, R can be large and cancel, and F's noise in H0 can exceed S/2. Print paired per-sequence SEs for H0, Q, N, C, R and read "several" where X/S - 1/2 is within 2 SE.
- S3: L82 gives no flop count for the replay and read.

## Re-audit of the revision (job 20261214-062413_BGPRIOR.u1_audit_344b, HEAD c46e8854)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u1.md md5 cce31e4340f71723efc4390de8672ee5
DECISION: what made the sign of α (DF82): the previous step's scale (slope estimate, curvature estimate, order) or the direction G̃⁺m⁻ having moved away from the previous step
QUOTE: bs_optimizer/CHARTER.md | Per-step causes first; path effects last

VERDICT: PASS (no musts).

## Earlier musts
- M1 (R-H0b): closed. L19 cites res[0].info.steps_log; capped = 0 and eta = eta_star > 0 at the five previous steps, as read in the two JSONs. The cap is out of the decision (L12) and of the outcomes (L56); K stays as a code check (L32-L33, L67). The cap prediction is gone.
- M2 (R-H5): closed. Needed? has a products line (L20-L24). Lookups (L93-L99) has fact labels, ASSETS rows, produced paths and contents, tried-before and movement history. The ASSETS line numbers match the committed file; the working tree's uncommitted extra row shifts them by one.
- closed 1-3 and knowledge 1-2: answered. CR56.r1 is named; active/inbox/2026-12-14_CR56.r1.md L38 reuses bso_BGPRIOR_u1/states_ce when SAVE OK holds, as L25 says.

## Checked again
- Identities 1 and 2 hold. "linked" (|grad_F . a_perp| <= |alpha|/2) gives -cS the sign of alpha and a size within a factor 2 of it.
- bench/bestgain_save.py unchanged can save k = 59, 99, 299: a step that is not a multiple of xchi prints a NOTE only (L125-L126). bench/oh1.py md5 is d627076d, as the saver expects.
- eta over the replayed steps: -0.0039 to 0.023 (arm 1), 0 to 0.038 (arm 2), as L39 says.
- R-H00 pass, R-H0a-c pass, R-H5 pass, R-H6 pass, R-H10 pass (no allocation), R-H13 pass (check_repro, L82), R-H14 pass (no loop).

## Left as shoulds (not blocking; for the code stage and the closure)
- Rule 2 needs no S: print grad_F . a_perp with its SE at every state, including those read "end slope unresolved" by rule 1.
- Print paired per-sequence SEs for H0, Q, N, C, R beside the point values used to name a term.
- The fact should also name the code commit (R-H12). Identity 1's term name R collides with the region R (R-S1).
