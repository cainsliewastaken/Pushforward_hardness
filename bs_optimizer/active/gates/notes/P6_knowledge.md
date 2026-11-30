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

## Round 3 delta (knowledge admin knowledge_admin4, 2026-11-29; proposal held/active_admin/proposals/P6_muon_reference.md md5 c9964543a8e71b1b5af8efe6a2e4420d)
Checked: proposal md5 matches the task line; `third_party/muon/muon.py` md5 94073fa1508c12445c0ffe369281d84b (re-run `md5sum`, matches charter §4 and knowledge/muon/FACTS.md). `SingleDeviceMuonWithAuxAdam` is at line 228 and `MuonWithAuxAdam` at line 138; the distributed class's `step()` calls `dist.get_world_size()`/`dist.all_gather` (lines 195–208), so the round-2 class problem was real and the single-device class is the right one. I recomputed the NS count from `zeropower_via_newtonschulz5` (per iteration A = X Xᵀ 2m²n, A@A 2m³, B@X 2m²n): 8 × 5 × 663,552 + 4 × 5 × 1,990,656 = 6.635e7 per step; 3F_FWD from bso.py/yardstick_seq.py defaults (T 32, V 256, D 48, NB 2, B 32) = 4.530e8; Muon step 5.194e8; 3.753e11 / 5.194e8 = 722.6. The cited AF3/AF4 numbers (CE 0.02, MSE 0.01 preliminary; −0.0194 se 0.0028, 3/3; MSE +1.0396; 3.714e11 at step 820) match knowledge/adam/FACTS.md.

Round-2 findings:
1. NS share and K_M computed: FIXED. Line 21: "Newton–Schulz is included: per m×n matrix (m ≤ n), 5 iterations of 4m²n + 2m³. On this model that is **6.64e7 flops per step** (8 matrices 48×48, 4 matrices 192×48): 14.7% of forward and backward (3F_FWD = 4.53e8), 12.8% of a Muon step (5.19e8). This is a computation, not a prediction". The 60% prediction is gone (line 61: "the NS share is removed, since it is a computation"). Matches my count.
2. "plus the momentum" dropped: FIXED. Line 21: "elementwise work, including Muon's momentum and Nesterov blend, is excluded for every arm, R-H4".
3. Which flop total K_M matches, at which step: FIXED (with a non-blocking residual). Line 40: "K_M ≈ 3.753e11 / 5.19e8 ≈ **723**, chosen so its training flops at its last evaluation step match SOAP's 3.753e11 at step 600." Line 41: "AF4's Adam figure 3.714e11 is the value logged at its last evaluation, step 820, not 828." Residual: bso.py evaluates at `k % EVAL == 0` (EVAL 10), so at K_M = 723 the last evaluation is step 720, with 720 × 5.194e8 = 3.740e11 (ratio 0.9965 to SOAP), not 3.753e11. The division gives K, not the logged step; the match (0.35%) is closer than AF4's (1.03%), so this is wording, not a blocking error.
4. Class named; ns_steps and Nesterov fixed: FIXED. Line 17: "calling the published **`SingleDeviceMuonWithAuxAdam`** (muon.py line 228), unmodified." Line 29: "Nesterov and ns_steps 5 are fixed inside `muon_update`, not passed settings." Correct: `step()` calls `muon_update(p.grad, state["momentum_buffer"], beta=group["momentum"])`, so ns_steps=5 and nesterov=True are defaults, and the `__init__` asserts restrict the Muon group's keys to params/lr/momentum/weight_decay/use_muon.
5. Parameter split stated (non-blocking): FIXED. Line 18: "Muon on the hidden 2-D block matrices (per block four 48×48 and two 192×48; NB = 2). The auxiliary Adam takes the embedding `emb`, `pos` (2-D, routed by name), the output head and every non-2-D parameter". This matches the published docstring example (hidden matrices to Muon; embed, head and scalars to Adam with betas (0.8, 0.95), eps 1e-10). It is consistent with F_TOK's 24D² per block (12D² weights).

New findings in the revision (none blocking):
- N1 (count, line 55, theory admin's prediction): "If the head (48×256) were under Muon, K_M ≈ 680." From the same formula, the 48×256 head adds 5 × (4·48²·256 + 2·48³) = 1.290e7 per step, giving 3.753e11 / 5.323e8 ≈ 705, not 680. Even with emb (256×48) and pos (32×48) also moved, the count is ≈ 687. This is a computed number stated wrongly (R-H0b+ spirit). It is counterfactual and does not enter the plan or the decision. Route to theory.
- N2 (line 29 vs FACTS.md's settings list): the weight decay of the auxiliary Adam group is not stated. FACTS.md asks for "weight decay"; only the Muon group's ("weight decay 0") is given. The class default is 0. MF1 must state it.
- N3 (line 18): the output head is 2-D, but only `pos` is said to be "routed by name". The head must be routed by name too, or a generic "2-D goes to Muon" rule would put it under Muon (the N1 case). State it in the code audit and in MF1.
- N4 (R-H12 planning, lines 22, 84): provenance is implied by "a copy of `sweepA3.sh`'s pattern (repro gate, timeout, partial-run guard) with its own pinned contract", and that pattern produced AF4's full provenance. But the proposal does not name the log directory or say that MF1/MF2 will carry md5s of `sweepM.sh`, `bso.py`, `muon.py`, the summary script, the jsons and the check_repro log. Line 84 promises only "the parameter split and the flop convention". Not a FAIL, since no number is entered yet, but the contract must pin these.

FACTS.md requirements for MF1 (knowledge/muon/FACTS.md line 3), checked one by one: class, PASS (lines 17, 26). Settings: momentum 0.95, PASS; ns_steps 5, PASS (fixed inside muon_update); aux betas/eps, PASS (line 30, passed explicitly, line 19); weight decay, Muon PASS, aux missing (N2). Group assignment of tensors, PASS (line 18; N3 wording). Tuning protocol, PASS: lr_M grid {0.005…0.08} at seeds 5, 6, 7, both losses, edge rule extending until the best is inside, at most 3 per side, else "best rate not located" (lines 32–34), as F1c/AF3. Aux-rate disclosure and ×0.5/×2 check, lines 35–38. Schedule, PASS: linear decay to 0 over K, decayed rate on both groups (lines 19, 31, 39). Flop convention, PASS: matrix products only, NS counted (line 21).

R-H0b search: no Muon or Newton–Schulz-optimiser row in knowledge/RUNS.md (the one "newton" hit, dbg_s1bred_1, is the A1 1b root-finder timeout, not Muon), and no Muon flag in RUNS.md Flags or FLAGS_2026-11-29.md. No "muon" in active/inbox, knowledge/inbox, closed/ or bench/. No `run_muon` or `sweepM.sh` exists yet. In `$SCRATCH/hn_logs`, the only Muon hits are this proposal and code copies under held/P2/test_repo/optimizer/ (topmuon.py, muon_roughness.py, muon_field.py, third_party/muon/muon.py): source files, not run logs, and outside the project (charter §2). No dbg_*, node/*.log or check log runs Muon. Not measured.

Items:
- R-H0b: PASS. NOT_MEASURED is correct after searching knowledge/, RUNS.md, the inboxes and the logs (above). Line 49: "There is no Muon fact. `knowledge/muon/FACTS.md` exists (created with baa1cce; "No facts yet"); its ids start at **MF1**."
- R-H0b+: PASS for the plan (the NS share and K_M are now computed and correct). The non-plan count in line 55 is wrong (N1, non-blocking).
- R-H2: N/A. No R or theory quantity is estimated; the only stand-in (exact polar factor for the published NS update) is labelled (line 27).
- R-H11: PASS. 3 seeds (5, 6, 7); MSE preliminary at lines 15, 36, 57, 64 and in the AF3/AF4 citations at lines 9, 81–83; the aux-rate results are labelled "aux Adam rate as stated" (line 38).
- R-H12: PASS (planned). The muon.py path, md5 and upstream commit are stated, and the sweepA3 pattern plus a pinned contract are planned. N4 asks to spell out the log directory and md5 set.
- R-H14: PASS. New task, "Stuck loop: no" (line 87); one revision answers all four audits.
- R-S1: PASS. No "mode" misuse. "Curvature information" (line 47) is not a Gauss–Newton label.
- R-S2: PASS. Claims are scoped: "a stand-in", "an interpretation (theory admin), not an answer", the 2 paired SE is "the measured resolution", and MSE is preliminary.

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The first fact must give the class used, its settings (momentum, Newton–Schulz steps `ns_steps`, auxiliary Adam betas and eps, weight decay, which tensors go to which group)

Required fixes (if any): none blocking. Non-blocking:
1. Line 40: name the logged step and value: last evaluation at step 720, 3.740e11 (ratio 0.9965 to SOAP's 3.753e11), the way AF4 reports 0.9897.
2. Line 55 (theory admin): the head-under-Muon count is ≈ 705, not 680. Correct it or drop it.
3. Lines 18 and 29: state that the output head is routed to the auxiliary Adam by name, and that the auxiliary Adam's weight decay is 0. MF1 must carry both.
4. Contract (R-H12): name the log directory and pin md5s of sweepM.sh, bso.py, muon.py, the summary script, the result jsons and the check_repro log. MF1/MF2 cite them.
R-H0b: NOT_MEASURED
ROW: PASS
