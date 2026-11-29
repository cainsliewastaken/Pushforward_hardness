# Knowledge admin gate: P6, Muon as a reference point (`held/active_admin/proposals/P6_muon_reference.md`, md5 2293e655aff3f49d6c48a4fbce6863cd), 2026-11-29
Calibration: PASS this session. A knowledge NUMBER AUDITOR did the number, lookup and implementation checks (part-audit). I recomputed the Newton–Schulz flops myself.

**Hard rules.** No bar: the restatement and the facts give Muon as a reference point. The implementation is published Muon (`third_party/muon/muon.py`, md5 94073fa1…, upstream commit f98f1cacc026), unmodified. Facts go to `knowledge/inbox/`, and `knowledge/muon/` now exists (FACTS.md header, ids from MF1; the SUMMARY is a placeholder).

**R-H0b: not measured.** No Muon or Newton–Schulz-optimiser measurement exists in knowledge/, active/ (including the inboxes), closed/, theory/, bench/ or `$SCRATCH/hn_logs`. Muon files outside the project (`~/Pushforward_hardness/optimizer/topmuon.py` and others) are not evidence (charter §2).
QUOTE FILE: held/active_admin/proposals/P6_muon_reference.md
QUOTE: "- **R-H0b, knowledge: NOT_MEASURED.** There is no Muon fact; `knowledge/muon/` does not exist yet."

**R-H0b+ (an estimate where a computation exists).** QUOTE: "**Newton–Schulz share of Muon's flops:** under 10% at this width (60%). So K_M is about 780–830."
- This is computable, not a prediction. With D = 48 and 2 blocks, there are 8 matrices of 48×48 and 4 of 192×48. 5 iterations at 4m²n + 2m³ give 6.64e7 flops per step, against 3F_FWD = 4.53e8. That is 14.7%, so K_M ≈ 3.753e11 / 5.19e8 ≈ 722.
- The 22 other cited numbers match: F1c, AF3, AF4, the muon.py settings, and the cost arithmetic.

**ROW: FAIL** (R-H12 fixes 1–4; fix 5 non-blocking)
1. **Compute the NS share and K_M.** Replace the prediction with the computed 14.7% and K_M ≈ 722, or with the exact count from the code, and drop the 60% claim.
2. **Drop "plus the momentum" from the flop count.** Momentum, the Nesterov lerp and the normalisation are elementwise. AF4's convention, and `run_adam`'s, leaves elementwise work out for every optimizer.
3. **Say which flop total K_M matches, and at which step.** AF4's Adam figure 3.714e11 is the logged value at step 820 (the last eval, EVAL = 10), not at 828. Match SOAP's 3.753e11 at a stated step, the same way for every arm.
4. **Name the class.** `MuonWithAuxAdam` calls `torch.distributed` in `step()`. Use `SingleDeviceMuonWithAuxAdam` (same file, unmodified), or state the dist init. Also state that ns_steps = 5 and Nesterov are fixed inside `muon_update`, not passed settings.
5. **State the parameter split (non-blocking).** Emb, pos and head go to aux Adam, as in the published example. Charter §51 says "Muon on the 2-D weight matrices", so state the split and the reason in the fact.
- **R-H11 PASS.** 3 seeds, both losses, MSE preliminary, F1c's edge rule.
- **R-H14 PASS.**
- **R-S1 PASS.**
- **R-S2 PASS.**

R-H0b: NOT_MEASURED
ROW: FAIL
