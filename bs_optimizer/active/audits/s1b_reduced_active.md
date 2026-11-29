# Active admin audit: A1 stage 1b reduced contract

Item: `active/inbox/2026-11-29_0100_main_A1-stage1b-reduced-contract.md`, md5 301658acd436ba1e3d1d4db626d341bc (checked), commit f0769a1. Written by the main agent.
Auditor: active-admin instance, calibrated this session (CAL20/23/27, `audits/backlog_fix_active2.md`). I did not write this contract. Read-only, 2026-11-29.
I re-read `AUDIT_RUBRIC.md` R-H00 and charter §6 "Against tangents" (decision value first, stop when it is enough). As instructed, I block only on what would make the result unusable for its stated decision. Everything else is a note.

```
VERDICT: PASS (with notes; none makes the result unusable for its decision)

R-H00 (decision value): PASS
  - Decision named: whether the gap between SOAP's step and the attainable step at θ_150 is large enough to justify stages 2–3, and whether the attainable step is limited by the edge.
  - Precision needed: 10% relative on the decrease, and edge yes/no. That is proportionate: the predicted SOAP fraction is small (F10's order), so even a coarser number would settle the "worth explaining" branch. It does not ask for edge precision (the lesson of C10).
  - Effort: medium, with a reason (the code exists, the starts are saved). 0.5–1 h, hard stop at 2 h. Proportionate.
  - Stop condition stated: no further tightening.
  - Plausible outcomes change the decision. A lowest point well above SOAP's decrease → stages 2–3 go ahead. An interior point with a vanishing gradient is a local minimum in R as well (S ⊆ R), which answers "not edge-limited".
R-H5 (not a repeat): PASS — what differs from F8 `lbmin` and the 1a pilot is stated: a guaranteed subset of R in place of a linearised or root-test estimate, and a converged solve. C9 and C10 are respected: no root test as the edge, no certification. There is no overlap with A2, A5 or A6 (different states and quantities).
R-H6 (theory backing): PASS — BEST_STEP Theorems 3.1 and 3.2 ({m<1} ⊆ R without G′), Theorem 5, and (S) are cited. The region is named as a subset of R, and the result is named as a stand-in, never d*.
R-H8 (predictions and cost before the run): PASS — the predictions are numbers and frozen at the commit (L_D about 2.78, decrease 0.26 on D and 0.11 on F; edge 90%; starts within 0.05 nats 60%). The cost is given in flops and wall time, with a hard stop. The flop figure is low; see note 3.
R-H10 (compute): PASS — one login node through runq.sh, no Slurm, a smoke test first (N=64, 5 iterations), the owner's yes before the run, and a hard stop at 2 h.
```

## Notes (non-blocking; the main agent should fix them in the contract before asking the owner)

1. **The second decision question is mostly not answerable as worded.** S = {max_u r_u < 1} includes the tanh and softmax poles, which are removable on this model (H1). So the edge of S is not the edge of R. The contract itself predicts the lowest point lies on S's edge, set by tanh1 or LNf, with 90% probability.
   - "Limited by the edge of R" can be answered only in two cases: the interior case, or an edge attained at an LNf source.
   - An edge at a tanh or softmax source answers only "limited by the edge of S".
   - Reword it as "limited by the edge of S, and by which source type". Read the decrease as a **lower bound** on the attainable decrease inside R. That keeps the first decision usable: a lower bound well above SOAP's decrease already settles "worth explaining".
2. **State the inconclusive branch, and that it does not trigger more work by itself.** If the lower bound comes out close to SOAP's decrease on a tanh- or softmax-set edge, the result is inconclusive for the first decision. That goes to the owner as a decision (for example, whether m̂ is worth its cost). It does not open a tighter solve automatically ("stop when it is enough"). Also say what is reported if the starts do not agree to 10%: the lowest point and the spread, then done.
3. **The flop figure is low by about 2–5×.** The stated 1e14–3e14 flops corresponds to about 110–330 m(d) evaluations at about 9e11 flops each (contract v3 §9). The stated 0.5–1 h at about 3 s per evaluation is about 600–1200 evaluations, so about 5e14–1.1e15 flops. That still leaves out ∇L_D (about 1.45e10 per pass) and ∇m per iteration, and the rejected or rescaled steps. 4 starts × 200 iterations × 2–3 evaluations would reach the 2 h stop. Restate it as about 5e14–1.5e15 flops, with the 2 h stop as the bound.
4. **Missed zeros could inflate the decrease.** The minimiser can be drawn toward steps where Newton missed a nearer zero, which would put it outside S and overstate the decrease. A cross-check that gates nothing is cheap and allowed (R-H2): `evaluate`'s `ok` flag at the end point, and an order-24/32 root test there (about 2 s). It is not a certification, so it stays within C10. This is for the theory admin to weigh (R-H1/R-H2a). It is listed here only because it bears on whether the decision can rely on the number.
5. **Code audit and caps.** The script is new. It reuses `srcR.evaluate(certify=False)` and the L-BFGS of `a1s1a.py`, and it needs its own code audit before the smoke test. Carry over the relevant fixes from `audits/s1b_code_active.md`: an in-loop deadline plus `timeout -k` at the hard stop; GPU memory logged and capped at 40 GB; disk measured and capped; flops logged per start. State the memory and disk caps in this contract.
6. **A1-T-rootlin dependency.** A1-T-rootlin (rescoped) depends on "A1 1b Phase A" (validated srcR code, certified m̂, the θ_150 fact). C10 stopped Phase A. The main agent should send A1-T-rootlin back for a decision-value re-check (R-H00) rather than leave it waiting on a stage that will not run.
