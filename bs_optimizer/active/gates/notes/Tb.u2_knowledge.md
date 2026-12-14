# Tb.u2: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-022915_Tb.u2_audit_7911, HEAD 1143e8b)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.md, contract_md5 da88848f71bd5410a1805e4b5f2c1e7a (md5sum checked, 77 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: block-restricted order-1 rays at one state per loss, labelled stand-ins; nothing about the best step, R or training.

DECISION: how Tb's full-size ray fractions on CE are read: raise the CG iteration count in a revision of Tb, or remove the restricted-ray fraction from Tb's outcome (a)

## First item, R-H0b: not measured; one planned product handled (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds; rows added since (DF55-DF65 and their assets) read at HEAD. Opened: DF28, DF65, DF5, records/facts/tb_smoke_mse.json (both commits), the two smoke s150 folders and s150.log RAY lines; grep for Ritz / Lanczos in facts, active/inbox and held/.
- Measured: residuals, decreases at 64 and 250 and iterate norms at smoke size, state 150, 1 seed (DF28, DF65, s150.log). No Ritz values or CG coefficients saved anywhere (DF41's Lanczos is for drift; DF5 is the lagged operator).
- Reused: the smoke replay theta_150 of each loss (results.json md5 8e64ebbc and 9e87595f recomputed, match), D seed 31001.
- Planned: Tb rev 2.2 (not run; ASSETS planned row bso_Tb/ce/, mse/) solves the same rays at N = 1024 and saves no coefficients. The contract names it and what it lacks.
- Numbers checked: dec1 6.4476 / 6.7192 (CE), 7.1050 / 4.7176 (MSE), theta.L.D 2.8303 / 10.976, true residual = recursive, 16-45 s per 250 iterations.

## Finding (must)
- K1, L52 (C3, second trigger): "a fraction against a ray whose decrease exceeds the loss compares with an object the loss cannot realise" is contradicted by the facts it rests on. Tb's fraction is dec_F(part at its s_line) / dec_F(ray at its s_line), real-loss decreases on F (DF28, DF65; DF28: r_mu s_line 0.02204, dec_F 1.2004e-02 although its order-1 decrease at s = 1 is 6.45). The order-1 Delta at s = 1 does not enter the fraction, so Delta_250 > loss cannot decide (ii); the smoke already meets it at N = 64. Fix: drop the second trigger and its reason; keep Delta_250 > loss as a printed label. (Same point as closed M1 and active M1.)

## Row
- R-H0p FAIL on K1 only; otherwise no option or reading claims anything about R, the best step or training.
- R-H0b+ PASS: P3 agrees with DF28's changes 0.53 and 0.452; no measured fact bears on q or h.
- R-H2 PASS apart from K1: Delta_k, B and rho50 are named as quantities of a labelled order-1 stand-in.
- R-H11 PASS: "Labels: 1 seed, one state per loss (150), preliminary; block-restricted order-1 stand-ins."
- R-H12 PASS: facts, asset paths, md5s and run folders named. See W1.
- R-H14 PASS: new item from a fact difference; no STATUS history.
- R-H15 PASS: the task takes the CE / MSE ray-convergence difference of DF28 / DF65 as its question; it is a difference between losses of one optimizer.
- R-S1 PASS. R-S2 PASS: C1's confound (loss and trajectory together) is stated.

## Not blocking
- W1, L3: "records/facts/tb_smoke_mse.json, difference 2" is in that file at commit 1f3e9ed only; job 9e3b rewrote it at 854ef5e with "differences": []. Cite the commit or DF28 / DF65.
- W2, L24 and L71: name the files the run leaves in bso_Tbu2/ (coefficients per loss, group, arm, N) and save the N = 1024 rays at state 150, so that Tb's run of the same solves can be checked against them.
- W3, L45: the smoke folders already hold g_D.pt, r_mu.pt, r_a.pt (bso_Tb/smoke_{ce,mse}/s150/tensors); check (ii) can compare the rays themselves. The CE row of ASSETS.md does not list them (knowledge's own follow-up).

QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | since a fraction against a ray whose decrease exceeds the loss compares with an object the loss cannot realise
QUOTE: bs_optimizer/knowledge/facts/DF65.md | Fractions dec_F(part)/dec_F(ray): μ 0.4634 ([0.4345, 0.4914]), a 0.3636

DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)

## Round 2: delta audit of the revision (job 20261214-023809_Tb.u2_audit_3f93, HEAD 7206177)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.md, contract_md5 5167eedba1f5c472b1bfee54f79e819d (md5sum checked, 77 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8)
- Obeyed: unchanged by the revision.

DECISION: how Tb's full-size ray fractions on CE are read: raise the CG iteration count in a revision of Tb, or remove the restricted-ray fraction from Tb's outcome (a)

## First item, R-H0b: not measured; unchanged (PASS)
The revision (diff d268284..cf5ca73: C3, P3, Done means) adds no run and no product; over_loss is a label from quantities already listed. DF66 (archived since round 1) measures the E9 projection, not a CG spectrum.

## Earlier finding
- K1 met: the second trigger and its reason are gone; Delta_250 > loss is a printed label that enters no rule. The stated reason matches bench/tb_split.py L31 and L472-L515 (read at HEAD): dec_F ratios, each direction at its s_line.

## Row
- R-H0p PASS (whole contract re-read): no option or reading claims anything about R, the best step or training.
- R-H0b+ PASS: P3 (now both groups) agrees with DF28's changes 0.53 and 0.452.
- R-H2 PASS, R-H11 PASS, R-H12 PASS (W1), R-H14 PASS, R-H15 PASS, R-S1 PASS, R-S2 PASS (W4).

## Not blocking
- W1, W2, W3 of round 1 stand (L3, L24 / L71, L45 are unchanged).
- W4, L52: "each ray at its own line optimum" is over (0, 0.999 rho_hat_32]; CE r_mu was cap-set at smoke size (DF28), so there it is the cap-set scale, not a line optimum. Say "s_line, cap-set where flagged". The reason for dropping the trigger is unaffected.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | is printed as a label (`over_loss_<x>_<N>`) and enters no rule
QUOTE: bs_optimizer/knowledge/facts/DF28.md | r_μ 0.02204, 1.2004e-02, cap-set (bind True, m 0.9876

DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)
