# Knowledge-admin audit: A1 stage 2 ladder contract v1 (held draft)

Auditor role: knowledge admin. I did not write the contract. Read-only; no programs run. Written to `$SCRATCH/hn_logs/held/`, not to the repo, because a stage 1b run is checking that `bs_optimizer/` does not change. HEAD b2f914d.

Item: `$SCRATCH/hn_logs/held/2026-11-29_main_A1-stage2-ladder-contract-v1.md`, md5 0eba50815d20fd70bebe0ac29cb67f5c (checked, matches).

Checked against `knowledge/soap/FACTS.md` (F6, F8, F10–F13), the stage 1b reduced contract v2, and the current md5s of `bench/`.

VERDICT: **PASS** on my items. Notes only. Blocking is kept to what would make the result untraceable or mislabelled.

## R-H0b (already measured?): PASS

- No fact gives $d_{(n)}$ for any $n$ at θ_150, or $\Phi_n$ minimisers with full coupling at any state.
- F6 is described correctly (l.15). It is the order-1 full Gauss–Newton quadratic at CE 0.02, step 105, one state, preliminary: a different object at a different state. FACTS F6 l.110–116 confirm this.
- F8 is redone, not reused (charter §2).
- F10–F13 are used only for the state, $d_{\rm SOAP}$ and SOAP's decrease. F13's 3.616e-4 nats on F and its increase on D match.
- The 1b numbers are all marked pending; none is cited as a value.

## R-H2 (no estimate stated as the quantity): PASS

- S is labelled as in 1b: "Theorem 3.2 subset of R; zeros by Newton, not certified".
- The name (l.28) carries "[truncation: order n] … stand-in; 1 seed, 1 state, preliminary". Never "best" or "d*".
- `r_lin` and the root test are explicitly unused (l.16, l.21).
- Every reported quantity is tagged [truncation: order n], and $\Phi_n - L_D$ is reported separately from the true loss. A truncation is never reported as the loss.

## R-H11 (labels): PASS

- 1 seed, 1 state, preliminary on every fact (l.28, l.44).
- The order is a parameter, $n = 1…6$ (USER_RULES B2).
- SOAP on D is given in absolute numbers only (l.27; F13).

## R-H12 (provenance): PASS for a contract; four notes

The provenance is "as stage 1b", with the 1b `results.json` and $d_{\rm lo}$'s tensor pinned via its manifest (abort on mismatch). The cited md5s match the current files:
- `a1s1b_red.py` 43908f32…: the change from the audited d4249f66… is the one-line docstring edit in b2f914d, which I checked; no code changed;
- `series.py` 3ee90f93…;
- `srcR.py` ac8f2526….

1. **Commit before pinning.** The contract is a held draft in `$SCRATCH`. The 1b-style wrapper requires the contract committed at HEAD with `YCONMD5`, so it must be moved into `active/inbox/` and committed after the 1b run, and then pinned. Its predictions (theory admin, TBD) must be frozen in it first.
2. **Pin a finished 1b.** Pin a stage 1b run that ended with `A1S1B_RED OK` and `complete: true`, not only its `results.json` md5. Abort if `result.verdict` starts with "INCONCLUSIVE" (this matches the Dependency line, l.11).
3. **Fact order.** The distance and fraction columns are relative to $d_{\rm lo}$. The 1b fact must be merged into `knowledge/` (with its id) before the stage 2 facts, and each stage 2 fact cites that id.
4. **Series check.** The 1.2 margin (l.25) is the proposer's; that is for the theory admin. The 24 series errors at $d_{\rm SOAP}$ and $d_{\rm lo}$ should go into `results.json` with $m(d)$ beside them, so the rate test can be recomputed from the file.
