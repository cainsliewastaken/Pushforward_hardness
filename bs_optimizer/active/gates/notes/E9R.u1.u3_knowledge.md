# E9R.u1.u3: knowledge audit (job 20261214-120833_E9R.u1.u3_audit_1e67, HEAD b131b43b)

Audited `bs_optimizer/theory/inbox/E9R.u1.u3.md`, contract_md5 1533150c7000faec1335cea30dbbb8b3. Verdict: BLOCK, one sentence (L44); the table and the result "neither" stand; no run is needed.

RULINGS (BEST_STEP, verbatim, the one the contract touches):
- "Anything about more than one step or about the final loss." (§8, not proved). Obeyed: block norms are attributed to the two runs' paths and nothing is claimed about them.

## First item: R-H0b PASS
INDEX.md and ASSETS.md judged by quantity (step length of SOAP against Muon at θ_150, θ_500). DF103 holds the two single-step ratios and lists their cause as open item (3); E9R.u1.m1 gives the ratios but no split. Tb.u5 and Tb.u7 compare line-optimal rate levels, a different quantity. No fact or planned product holds the split into rate, direction size and block norm. The two replay files are reused. DF103's Run line supplies the code commit, b0ae430e.

## Recompute (this audit; CPU float64, login node; script $SCRATCH/hn_logs/audit_E9Ru1u3_knowledge/rc.py)
From replay_soap.pt and replay_muon.pt (md5 as L63): ρ_S 0.22240, 0.24976; ρ_M 0.12755, 0.11980; block norms |θ^S| 19.282, 25.064, |θ^M| 24.085, 29.004; |Δθ| 0.56740, 0.14270 (S), 0.52064, 0.10952 (M), giving 1.090, 1.303; products 1.361, 1.508; pooled EMA ratio 0.215, 0.231. All agree. Two cells are off in the last digit (finding 3).
The same m/√v averages taken in the identity basis on SOAP's own gradients give ρ 0.216, 0.232 against 0.222, 0.250 in SOAP's basis (a reading on one trajectory).

## Row
- R-H0p PASS: the optimizers are reference points, not bars; no theory object is a choice.
- R-H0b+ N/A: no estimator is designed.
- R-H2 PASS: ρ, rate and norms are the defined quantities of published optimizers; no R estimate.
- R-H11 PASS: "1 seed (5), CE, states θ_150 and θ_500", preliminary.
- R-H12 PASS with finding 3: replay files and md5 named; commit is in DF103; the recompute script is not saved.
- R-H14 PASS: new task.
- R-H15 FAIL: the difference's account carries a false clause (finding 1). The part left open (ρ_S's level) is recorded as open in the contract; the knowledge/SUMMARY.md L82 bullet is knowledge's to rewrite at archiving (below).
- R-S1 PASS. R-S2 FAIL: finding 1.

## Findings
1. (must) L44 "no property of the preconditioner's eigenbasis enters the ratio" is false. ρ_S, one factor, is the RMS of an elementwise quotient m̂/(√v̂+ε) taken in SOAP's eigenbasis (L41). Rotating back keeps that quotient's norm, but the quotient's norm depends on the basis it was taken in. It must not enter DF103 as the account of the difference. Minimal fix: say the basis enters ρ_S and only its norm survives the rotation back.
2. (wording) L40: "Measured σ = 0.88, 0.83" is ρ_M·√48, so "implied". "The shape and the iteration set it" leaves out the input's singular spectrum, on which the Newton-Schulz output also depends.
3. (wording) L31: |θ^M| at 150 is 24.085 (prints 24.08); L35: ρ_S's lower end at 500 is 0.225, not 0.226. L63: add "script not saved; replays written at commit b0ae430e".

## Owed in the knowledge directory (not contract findings)
- When signed: add the split to DF103 item (3), with ρ_S's level still [open]; rewrite the step-length clause of the knowledge/SUMMARY.md L82 bullet with a cover for what stays open.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u3.md | So no property of the preconditioner's eigenbasis enters the ratio
QUOTE: bs_optimizer/knowledge/facts/DF103.md | (3) why SOAP's single step on these weights is 1.36–1.51 times Muon's
