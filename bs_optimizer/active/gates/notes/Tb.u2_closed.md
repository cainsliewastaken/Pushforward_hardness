# Tb.u2: closed audit (dispatcher fork of the closed expert, job 20261214-022915_Tb.u2_audit_0a6d)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.md, contract_md5 da88848f71bd5410a1805e4b5f2c1e7a (md5sum checked, 77 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: block-restricted order-1 rays at one state per loss, labelled stand-ins; nothing about the best step, R or training.

DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md and closed/SUMMARY.md read whole: no closed, held or retired item asks for the spectrum of a CG solve or why it converges on one loss and not the other. C9 (root test at finite order) and OH4 (diagonal order-1 model) are other questions. grep of closed/ for Ritz, Lanczos, CG: one hit, old bench code.
- Active and planned work, none the same question: P7i2 (DF5, DF27: why a lagged full-G solve does not converge, another operator and right-hand side); F20 corner c (right-hand side m outside range(G); here g_D is in range, and tb_split.py L630-L631 passes mask(g_D) to stepgap.cg with the masked product); D1 rev 2.7 (planned 1000-iteration solves on block mu with memory right-hand sides, not run: only bso_D1/d1_repro exists).
- Already in hand: residuals and decreases at 64 and 250, smoke size, state 150 (DF28, DF65, s150.log RAY lines). No Ritz values or CG coefficients saved. So the run is not a repeat.
- Not flawed by design: the theory gives the quadrature, not where g's energy lies at a state.

## Finding (must)
- M1, L52 (C3, second trigger): the reason "a fraction against a ray whose decrease exceeds the loss compares with an object the loss cannot realise" compares the wrong object (R-H1, R-H0p). Tb's fraction is dec_F(d_x at its s_line) / dec_F(r_x at its s_line), real-loss decreases on F (bench/tb_split.py L31; line_dir L472-L515; DF28: r_mu s_line 0.02204, dec_F 1.2004e-02). The order-1 Delta_250 at s = 1 does not enter it. The smoke already has Delta_250 = 6.45 and 6.72 against a loss of 2.830, so this trigger can send the decision to (ii) on data in hand, whatever the k = 1000 solves show. Minimal fix: drop the second trigger and its reason; keep Delta_250 > loss as a printed label.

## Row
- R-H9 PASS: nothing is moved to closed/. See N1 on the scope of (ii).
- R-H14 PASS: new item from a fact difference; no STATUS history, no AUDIT_LOG entry before this round.
- R-H5 PASS: Lookups present; "Tried before: none" holds against the search above. See N2.
- R-H1 FAIL on M1 only. Arm H is stepgap.cg with tb_split.py's mask (L395-L425, L630-L631), check (ii) ties it to the smoke logs; arm Hc is named a diagnostic operator, never a step.
- R-H3 PASS: order 1, block restriction, Krylov degree k stated as truncations; no stand-in is called best.
- R-H4 N/A: no comparison between optimizers, no baseline; the states are replays of published Muon.
- R-H11 PASS: "Labels: 1 seed, one state per loss (150), preliminary".

## Not blocking
- N1, L16 and L52: (ii) "remove the restricted-ray fraction ... because more iterations cannot deliver it" would rest on 1 seed, state 150, N = 64, plain CG to k = 1000, while Tb reads states 150 and 500 at N = 1024. State the scope in the decision: what is dropped is the plain-CG reading; a projected-tail or preconditioned solve (Tb gap G2, excluded here by the stop condition) stays open, and Tb's revision records it as a gap, not a closed avenue.
- N2, L75-L76: Lookups cite DF27 but not P7i2 / DF5 or D1's planned block-mu solves; add one line each saying what differs.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | since a fraction against a ray whose decrease exceeds the loss compares with an object the loss cannot realise
QUOTE: bs_optimizer/closed/SUMMARY.md | No stand-in called "best": `s_line`, the diagonal model's optimum and `lbmin` are stand-ins [F3, F6, F8].
