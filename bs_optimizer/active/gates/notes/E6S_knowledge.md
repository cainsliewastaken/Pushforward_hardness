# E6S: knowledge role audit (job 20261214-014539_E6S_audit_571a, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_E6S.md, md5 21bc4a493a23891e2fa4fa5b3bc25ada.
HEAD: job text 073c4c1; the branch had moved to 9124f99 during the job. Read only, plus one login-CPU key read of six saved state files; nothing run on a GPU.

QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | per-sequence gradients of fresh batches, ḡ from a disjoint pool, G-quadratic forms: made, because no record holds them.

RULINGS (BEST_STEP §8 non-results this contract touches):
- L189 "The per-mode form of the expected residual for cross-entropy." Obeyed: contract "No per-kernel-mode statement is made (CE, BEST_STEP §8)"; CE is read in weight space only.
- L191 "Anything about more than one step or about the final loss." Obeyed: "order-1 and one-step only"; "It says nothing about more than one step".
- No §0–§1 ruling is contradicted: no step, cap, trust level or distributional form is introduced; P̃, the split-half forms and r are labelled readouts.

R-H0p (whole contract, knowledge view): PASS. No reference optimizer is a bar; no estimator of another quantity is named as a theory quantity; signals below 2 SE are not read.

## R-H0b (first item). PASS
INDEX.md and ASSETS.md (made and planned rows) judged by what was measured; also active/inbox, gate notes, RUNS.md, theory/ grep and node/done.txt.
- r = noise/signal in the metrics P̃GP̃, P̃, I with fresh batches and a split pool: not measured. s': not measured. No CE value of r.
- DF23: MSE R_W = 1 − g at k = 60/100/300, 0.341/0.431/0.775 (W = G̃⁺) and 0.173/0.144/0.611 (W = I). One-step plug-ins in SOAP's basis, noise against the innovation, not against the signal. Numbers match the contract.
- DF42: CE per-tensor noise share 1 − Ssig_bar/Snu_bar (k > 300, W = I by tensor block, noise against prior error) 0.05–0.26 (s5), 0.06–0.29 (s6), and late N̂_eff median 203. Not r; the contract cites DF42 for N̂_eff only.
- Saved states: all seven md5s equal the files on disk. MSEgap-B state files hold per-tensor sig2q, nu, mh, lam, mhc and no Q, so the contract's reason for not using them holds. BESTGAIN MSE θ_100 and θ_300 are equal to MSEgap-B's (relative difference 0.0, 82 144 weights): DF23's R_W is at the same weights.
- Planned rows: BGPRIOR (rev 5, not run; no $SCRATCH/hn_logs/bso_BGPRIOR) uses the same seven states and forms aᵀĜa, aᵀĜb, bᵀĜb on the training batches, α and cos_G. No r or s'; no shared product. BGKSTEP makes other states. D4's x_groups are group means at other states.
- Seeds 31048–31050 appear in no earlier contract or bench script.

## Row
- R-H0b+. PASS. The one measured counterpart is DF23's R_W at the same θ. The contract predicts R_W (P̃) 0.55–0.90 at k = 300 and 0.25–0.65 at k = 100 (DF23: 0.775, 0.431); it does not say the two are printed side by side. Non-blocking (finding 1).
- R-H2. PASS: R is not read; no definition is questioned.
- R-H11. PASS: "1 seed, one synthetic problem per loss: preliminary"; MSE's two states stated.
- R-H12. PASS: states pinned by md5, output folder named, PROVENANCE CHANGED is a stop marker. "MSE 41–65 (source note)" has no run or line: it is OH1v4MSE_theory.md L135–L136, L166 (bso_OH1_v4_mse a1, seeds 5 and 6, plug-in). Non-blocking (finding 3).
- R-H14. PASS: FU-T7 → E17 → FU-T7b (E30); first contract.
- R-H15. PASS: no optimizer difference. The SUMMARY bullet on the noise-to-signal ratio in the step's metric (REQUESTED: followup-requests (7)) is what this task answers; the knowledge role turns it to COVERED: E6S in its own job.
- R-S1. PASS. R-S2. PASS with finding 2.

## Findings (none blocks)
1. L42 / L57: add to the records that DF23's R_W (W = P̃ and I) is printed beside e6s_mse's R_W and R_I at k = 100 and 300, same θ; differences in estimator (fresh batches against the window's plug-in) named.
2. L17: DF23's readings are "one-step plug-ins", not "window plug-ins"; and CE's per-tensor noise share in DF42 (noise against prior error, not r) is a measured neighbour to name beside "any CE value of r".
3. L57: give the MSE N̂_eff source as active/gates/notes/OH1v4MSE_theory.md L135–L136.
4. L79 (Lookups): name BGPRIOR's planned align run at the same seven states, and that it forms no r or s'.

## Facts and assets on approval
Planned ASSETS row: $SCRATCH/hn_logs/bso_E6S/{ce,mse}/ (per state: r0, rm, R_W, s' per metric with SEs; per-batch and per-chunk terms; per-tensor r for W = P̃). One fact (1 seed, preliminary).

## VERDICT (knowledge): pass

## Round 2: rev 2 (job 20261214-015159_E6S_audit_a13b, HEAD a2d81e2, 2026-12-14)

contract_md5=ed29e98c258df0f1132a7683829880f4
Read only; nothing run on a GPU. Diff rev 1 → rev 2 read whole: the integrity check redraws the training batch (theory M1), the s' rule reads s' itself (theory M2), predictions restated. The quoted line of round 1 (products) is unchanged.

RULINGS (BEST_STEP §8): L189 (no per-mode form for cross-entropy) and L191 (nothing about more than one step or the final loss): both still obeyed; rev 2 adds no step, cap or distributional form.
R-H0p (whole contract): PASS. No reference optimizer is a bar; unresolved signals are not read.

R-H0b: PASS. The redrawn training batch is regenerated from bso.make_pool(600) and needs no stored product (states_mse/pools.pt is the 256-sequence cap pool, not this batch). No $SCRATCH/hn_logs/bso_E6S; no fact added since round 1 measures r or s' in the trace form at these states; new knowledge/SUMMARY.md and soap/SUMMARY.md lines (F23 null-space part) do not bear on it. The seven state md5s of the contract equal the files on disk (md5sum). DF23 numbers unchanged and correct.
R-H0b+: PASS. R-H2: PASS. R-H11: PASS (1 seed, preliminary). R-H12: PASS (states by md5, output folder, PROVENANCE CHANGED stop marker). R-H14: PASS (first contract, revised for two audit findings). R-H15: PASS (no optimizer difference). R-S1: PASS. R-S2: PASS with wording finding 2.

Wording findings (none blocks; round 1's 1, 3 and 4 are still open, round 1's 2 is extended):
1. L58-L59: say that DF23's R_W (W = P̃ and I, same θ) is printed beside e6s_mse's at k = 100 and 300, estimator differences named.
2. L17: DF23's readings are one-step plug-ins, not window plug-ins; "any CE value of r" should read "no CE value of r in the trace form at these states": DF43 has an inferred fresh-law r of about 12 at CE θ_500 (a fit, other state), and round 1 did not name it. DF42's per-tensor noise share (noise against prior error) is a neighbour too.
3. L57: cite the MSE N̂_eff source as active/gates/notes/OH1v4MSE_theory.md L135–L136.
4. L79: name BGPRIOR's planned align run at the same seven states; it forms no r or s'.

VERDICT: PASS
