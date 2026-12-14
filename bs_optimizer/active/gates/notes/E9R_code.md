# E9R: code review (dispatcher fork of the code expert, job 20261214-021642_E9R_code_review_4688, HEAD 9b6b2b7)
Reviewed: held/E9R/code_r01/ (MD5SUMS md5 f85ab4d23df0b9c69c48c733a920ac14; e9r_rounds.py md5 36cef7cb9dc64849226f6f9b4e9ee940, `md5sum -c` OK). Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, md5 137c7da16cf97b1633e34942b2129e7a (checked; the script cites it).

## RULINGS (best_step/BEST_STEP.md) touched
L21 (no damping, radius or fraction as an input; no partial sum is a result) and L191 (nothing about more than one step). Obeyed: the script computes no step, series, R or loss change; the rounds are a truncation with their count as the swept parameter.

VERDICT: PASS (no must finding; two non-blocking notes)

QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | P_∞ is solved directly, not by rounds

## Theory-to-code trace (R-H1)
- Installed projector: `lin_proj`, `_sylv`, `make_project` taken by ast from d1_scale.py (ac3bb8cf, P_mu) and a1late.py (479e1284, P_full), md5-pinned (script L31, L116-L143). P_mu = make_project(th, scale_term=False, keep=Muon group), as d1_scale.py L714.
- P_inf (L164-L247): mean directions are rows of q, k, v and w1 and columns of o and w2, matching lin_proj's axes on block mu; tangents (M q, -M^T k) and (M v, -o M) for M = e_i e_j^T, matching nl_null's two Sylvester least-squares problems. The script's own records confirm the removed span is the installed one: |lin_proj d|/|d| <= 2e-16, |nl_null t - t|/|t| <= 6.3e-15 (smoke, theta_150, both arms).
- e_r = |P_r a - P_inf a|/|P_inf a| (L255) as contract L6; a is masked to mu (L252).
- Muon memory: muon_step's buf.lerp(g, 0.05) then g.lerp(buf, 0.95) (MUON_MOMENTUM = 0.95, bso.py L513) = 0.9025 buf + 0.0975 g (L361). SOAP rows use D1's SOAP_FILES. g_sub is the named stand-in (L296-L299, L339-L340), its null part checked (L358, L380).
- F23 check (L330-L337) applies a1late's projector twice to the same m.pt and theta_150 (md5 e7cdf71f, 9fd7c960) as held/admins/theory5/E9_spotcheck (value 0.002678508); it halts before any contract key if off by more than 1%.
- Verification and end states (L367-L394) follow contract L51-L55 and L8: reference checks and monotonicity, controls e_1 <= 1e-6, max e_6 over the four decision rows, e_12/e_6 at the argmax row. A failed control or g_sub check exits 9 with no end state.
- Keys (L377-L385) match the four PREDICT metric names; smoke keys carry SMOKE_ and are not matched.

## Run check
Ran here: `--smoke` of the staged file on the login node CPU (4 threads, YDEV=cpu, output in a /tmp folder, removed after): exit 0, `SMOKE_E9R OK`, 37 s. It loads and md5-checks every state-150 input and the state-500 files, and uses random vectors in place of the saved ones, so no number is usable. The real run is about twice the rows: well inside the stated 10 min and 8000 MiB. The RUN line resolves: bench/e9r_rounds.py after the install map, cwd bench, fresh output folder bso_E9R/rounds.

## Non-blocking notes
1. The Muon rows' stand-in for g is named in the docstring and by the seed in results.json settings, not in the JSON `labels` string. The fact written from this run should say it.
2. The script accepts an unset YDEV (default cpu) and exits on any other value or a non-CPU device; the signed RUN line sets no YDEV, so requiring it would break the run.
