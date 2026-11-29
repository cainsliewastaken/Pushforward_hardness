# A1 stage 1b: blind predictions (worker, 2026-11-28; for contract v2)

**Pinning.** This file is pinned by md5. The main agent commits it at HEAD before any run, and `run_a1s1b.sh` aborts unless it is committed at HEAD, unchanged, with md5 equal to `YPREDMD5` (knowledge R-H12a). It is written before any run, and nothing in it was computed.

**Labels.** All predictions are 1 seed (5), 1 state (CE $\theta_{150}$, published SOAP, rate 0.025), preliminary.

**Symbols:**
- $m=\max_ur_u$: BEST_STEP Theorem 3's maximum, over all sources;
- $\hat m$: H1 v2's maximum over the LayerNorm sources of the pole-cleared variance (`theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v2.md`).

$R$ is computed as $\{\hat m<1\}$. Root-test values are estimates, and they are never called R.

The rows are the predicted quantities. The columns give the prediction, with its range or probability, and its basis.

| # | Quantity | Prediction | Basis |
|---|---|---|---|
| P1 | sources on $D$ | 12 812 288 (12 582 912 tanh, 65 536 softmax rows of which 2 048 have no zero, 163 840 LayerNorm) | the code [exact] |
| P2 | $1/\hat m$ at $d_{\rm SOAP}$ on $D$ / on $F$ | 2.40 (2.28–2.50) / 2.40 (2.28–2.50) | F10 order-32 estimate ÷ the $k^{1/(2k)}$ bias (H1 v2 §4) |
| P2b | $1/m$ (Theorem 3) at $d_{\rm SOAP}$ on $D$ | 2.32 (2.15–2.45) | H1 v2 §2: pole-type sources lie inside the LN zeros they create |
| P3a | the source attaining $\hat m$ at $d_{\rm SOAP}$ | LNf at a tanh1-pole position (80%); another LayerNorm (20%) | H1 v2: only LayerNorm sources bound R; tanh1 is in the last block, so LNf is the only LayerNorm after it |
| P3b | the source attaining $m$ at $d_{\rm SOAP}$ | tanh1, or the LN zero next to a tanh1 pole (80%) | F10 linearised top source tanh1 0.396 (an estimate) |
| P4 | $1/\hat m$ at the pcg2 start | 0.80 (0.77–0.84) | F12 estimate, stable, ÷ the bias |
| P5 | $1/\hat m$ at the `lbmin` start | 0.87 (0.83–0.91). $1/\hat m<1$ (95%): outside R if G′ holds at its attaining source | F12 estimates 1.0125/0.9184 |
| P6 | $1/\hat m$ at the three check-1 points | 0.190 (0.18–0.20) | run.log lines 31–42 (estimates) |
| P7a | residue test at an attaining tanh/softmax source | removable (98%) | H1 v2 Corollary (exact under (N_LN)) |
| P7b | G′ at an attaining LNf source | genuine (98%) | H1 v2 E2; the check is ${\rm head}\cdot\bar h\ne0$ |
| P7c | G′ at an attaining inner-LayerNorm source (LNa0, LNm0, LNa1, LNm1) | non-trivial monodromy, so genuine (90%) | H1 v2 conjecture |
| P8 | the exact-side checks (validation (a)–(e), certified counts, branch rule, $1/\hat m\ge1/m$) | all pass (85%) | l2bar checks to 1e-9 (BEST_STEP §9) |
| P9 | Darboux-predicted against saved root test (orders 24 and 32) | within 1% at $d_{\rm SOAP}$ and pcg2 (80%; within 3% at 95%); within 3% at `lbmin` and the check-1 points (70%) | H1 v2 §4 |
| P10 | the edge active (on $\hat m$) at all 4 end points | 90% | 1a branch (b); BEST_STEP §9 transformer (L2 case) |
| P11 | lowest $L_D$ found | 2.70 (2.55–2.85), a decrease of 0.34 nats | 1a starts: pcg2 2.879, which the root-test estimate put outside R, and `lbmin` 2.831, undetermined by it (F12) |
| P12 | $L_F$ at that point | 2.965 (2.90–3.05), a decrease of 0.08 (0.0–0.15) | F11/F12: decreases on $D$ exceed those on $F$ by 73–95% |
| P13 | D stands for the data (decrease-ratio criterion, contract v2 §11) | fails (95%) | F11/F12 |
| P14 | the edge multiplier check E3 passes | at 2 or more of 4 starts (55%) | BEST_STEP §9: no converged capped optimum in 196 weights |
| P15 | spread of end $L_D$ across starts | 0.02–0.15 nats | 1a run-off; ties (§5.1) |
| P16 | $\|\nabla_{\rm head,hb}L_D\|$ at E3-passing points | at most 1e-4 relative (80%) | E3 with head/hb not constrained by R |
| P17 | wall time | smoke under 5 min; Phase A 20 min (10–40); Phase B 2.2 h (1–5) | contract v2 §9 |

**Outcomes and what each changes next.**
- **O1:** G′ holds at the active sources, E2 or E3 passes at the lowest point, and D stands for the data. The name is $d^*$, and next is the stage-2 contract. If D does not stand for the data, the name is "$d^*$ on D (stand-in)", and the owner decides on $N=2048$.
- **O2:** an inner-LN active source has a trivial monodromy (inconclusive). The name is "lowest found in $\{\hat m<1\}$ (stand-in; a subset of R)". The case goes to the theory admin.
- **O3:** an exact-side check fails. Phase B does not run, and the bug is found first.
- **O4:** E3 fails at every start. The name is "lowest found (stand-in)". Next: change the solver (the radial map, l2fast.py lines 154–156).
- **O5:** an interior stationary point is found. It is compared with the edge points under the naming rule.
- **O6:** the root test disagrees with its Darboux prediction while the exact-side checks pass. This is recorded as a property of the estimator. It does not block, and no estimator study is opened (C9).
