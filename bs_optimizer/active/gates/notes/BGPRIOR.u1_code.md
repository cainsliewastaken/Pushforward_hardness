## code review of held/BGPRIOR.u1/code_r01 (diff md5 a2bdd0b11d9d229699f8f097f931374b), contract f3d3cc961f3eb3ac05c683a1064cb351, job 20261214-070037_BGPRIOR.u1_code_review_02ed

### RULINGS (BEST_STEP, as quoted in the contract; obeyed by the code?)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." The code makes no step and no statement about R. G_F and Q are order 1 and labelled a truncation in summary.json and in the read script's header. Obeyed.
- "Anything about more than one step or about the final loss." One previous step is read at each saved state. Obeyed.

### Files
bgpu1_read.py f358ec6e, run_bgpu1.sh 44bab978 (MD5SUMS agree). bestgain_save.py 109dd186 and oh1.py d627076d unchanged. All input pins in the wrapper equal the files' md5 today (soap.py, ce_s5_a1.json, ce_s5_a2.json, five BESTGAIN states, align/summary.json); the five state md5s also equal DF82's state_md5. CONMD5 = the contract's md5 at HEAD. bash -n and a Python compile pass.

### Theory-to-code trace (R-H1, R-H1b)
- d = eta u_taken of state k-1, eta the applied scale from step_log: read_state; oh1.py apply (fac None branch) adds eta u to the weights. Also checked by step_rel. Agree.
- theta of state k is the weights before step k (the hook copies them before direction), so theta_k - theta_{k-1} = d_{k-1}. Agree.
- xe, ye of state k-1 are the draw that set eta (last ys.draw before direction); checked by the recomputed eta against the logged one. num and den are oh1.py's (den over all tokens; curv is the same expression in another multiplication order). Agree.
- S, H0 = eta grad L_F . u at theta_k, theta_{k-1}; Q = eta^2 u' G_F(theta_{k-1}) u; H0x, Qx on xe; N, C, R, K as Identity 1. Per-sequence mean over tokens equals the gradient of the mean CE. Agree.
- a = s1.back(s1.mm), alpha = bgprior_align.alpha_on_F (BGPRIOR's own); a' = state k-1's lambda^ and basis on m^- carried through weight space; c = Gau/(eta Guu); grad.a_perp = -alpha - cS; its two parts ga - gap and gap - cS. Agree with Identity 2.
- Reading rule: order (unresolved, direction moved, linked), 2 SE, |alpha|/2, X/S above 1/2 over N, C, R, "several" otherwise; SIGN_N is alpha cS below 0. Agree with the contract.
- Verification: state_rel 1e-6, alpha_rel 1e-3, step 1e-3, eta 1e-3, capped 0, K 1e-3; a failure stops before any table line; BGPU1_STATE_MAX and BGPU1_ALPHA_REPRO_MAX are printed first. Agree. All four PREDICT keys are printed as written.

### Wrapper
Refusals precede writes (wrap_common); every mode's output folders must be absent or empty; read refuses unless the replay's provenance ends BGPU1 OK with the current bestgain_save.py and oh1.py; REPLAY OK and SAVE OK are required of both arms; INVESTIGATE and NONFINITE give exit 8. Runs from bench under run_task.py's env (SCRATCH, GATE, REPRO_LOG passed). Stated 15 and 8 min give limits 22.5 and 12 min against a measured 412 s + 110 s replay. Install by copy2 keeps the executable bit.

### Checks seen
The author's CPU smoke is on this node only (login05, /tmp/bgpu1smoke.4VIDfL): replay14.out and read14.out end BGPU1 OK; its bgpu1_read.py is byte-identical to the staged one and its wrapper differs in header comments only. Cap and K checks fail there because steps 13 and 14 are capped (readout in a smoke). The non-smoke branch was run by gated_path.py on stand-in states with those two checks relaxed. No GPU run.

### Findings (none a must; 1 goes to theory)
1. The direction part of the contract is an identity at all five states, not a measurement. oh1.py L912: lambda^ is read only when (k-1) % gne == 0, and both arms have gne 2, so there is no reading at the even steps 60, 100, 300 and lambda^_k = lambda^_{k-1}. The published refresh (pf 10, after the direction, on the counter t = k-1) does not fall between any of the five pairs, so Q_k = Q_{k-1}. Then m^-_k = (1 - eta Pi) m_{k-1} and a = (1 - eta) u_{k-1} exactly, so a_perp = 0 and alpha = -((1 - eta)/eta) S up to float32 rounding. The author's smoke shows it: cos_G(a, d) = 1; c = 85.7577 and 59.4718 against (1-eta)/eta = 85.76 and 59.47; grad.a_perp = 1.6e-7 and 4.8e-7 against alpha = 3.47 and 2.90. Consequences: "direction moved" cannot occur; BGPU1_SIGN_N = 5 and BGPU1_LINKED_N = the number of states with S resolved, by construction, so neither prediction tests anything; lambda^'s average and the basis are not tested by this run and no fact may say they were ruled out. The sign of S at the five states already follows from DF82's alpha and the logged eta of step k-1 (S = -alpha eta/(1-eta)): +0.0053, +0.018, +0.0010 (arm 1, k = 60, 100, 300), -0.0022, +0.0017 (arm 2, k = 60, 100). What the run still measures is S's SE and its split into N, C, R, which is the scale branch of the decision. The code implements the signed rule correctly, so no code change follows; these five numbers are a further check the scorer can apply.
2. run_bgpu1.sh L70 asks 4096 MiB free; the latest contract record states mem_mib 4000. A launch with free memory between the two would be refused by the wrapper (exit 6, nothing written).
3. The smoke's logs are only in /tmp on login05 and will not persist.

OWED: the BGPRIOR.u1 contract and its fact must state that the direction link is by construction at k = 60, 100, 300 (gne 2, no lambda reading at even k; no basis refresh between k-1 and k), so lambda and basis are not tested | theory | none

Verdict on code_r01: PASS.
CODE: PASS

DECISION: which design item on the carried prior is studied next: the previous step's scale (slope estimate, curvature estimate, order or cap), or the direction G̃⁺m⁻ having moved away from the previous step
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | So if a_⊥'s term is small, the sign of α is read off the previous step

DECISION: what made the sign of α (DF82): the previous step's scale (slope estimate, curvature estimate, order) or the direction G̃⁺m⁻ having moved away from the previous step
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | So if a_⊥'s term is small, the sign of α is read off the previous step
