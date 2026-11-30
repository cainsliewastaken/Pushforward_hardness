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


---
## P6 rev 3: knowledge admin k5 (calibrated on PC1–PC12, 2026-11-29), full row, R-H0p first on the whole contract
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/` file, md5 1713ed2593ac4a51754cc22a4a3f13c5.
Method: one sub-auditor (KNOWLEDGE AUDITOR, briefed with BEST_STEP in full and no other admins' views) drafted the audit below (`$SCRATCH/hn_logs/held/knowledge_admin5/drafts/P6_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 70 and 92 (classification from "the logged update norm" alone; "not constrained to R … measured"): confirmed, E10 item 5 and the merged divergence note need per-step scale and ρ̂ with its order; line 91 pin list; bench/sweepA3.sh md5 now f3d358da… against AF3's 92f808d8…: confirmed.

# P6 knowledge-row audit (knowledge auditor for knowledge admin k5, 2026-11-29)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, 122 lines. Header line 1: "Proposal P6 (rev 3)". It is rev 3 as briefed.
Read in full: BEST_STEP.md (199 lines), AUDIT_RUBRIC.md, CHARTER.md §1, §2, §4, §5 and both appendices, WORKER_GUIDE.md §4, SWARM_SETUP.md §2b, knowledge_admin5/RULINGS.md, knowledge/SUMMARY.md, soap/FACTS.md (F1, F1b, F1c, F20 header), adam/FACTS.md (AF3, AF4), muon/FACTS.md, theory/ESTIMATORS.md E10, theory/DESIGN.md O2 and O3, muon.py (all relevant lines), bench/bso.py (header, flops, run_soap, run_adam, main), yardstick_seq.py (init, fwd), sweepA3.sh (provenance block). Nothing from audit_calibration/, other admins' notes, gates/notes, or other held/*admin* folders was read.

## RULINGS (verbatim from knowledge_admin5/RULINGS.md, BEST_STEP line numbers)

- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
  Touched by line 70 ("No cap or region is chosen; Muon runs unconstrained as published"). **Obeyed**: no cap option, no fraction. Muon is a published reference optimizer, not a stand-in for the best step.
- **L19:** "The only cap is the edge of the region of convergence: \"there should be no ball or anything similar\"."
  **Obeyed**: there is no "cap or no cap" option.
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
  Touched by the swept lr_M and the auxiliary rate (lines 33–39). These are hyperparameters of a published optimizer, not inputs to the theory. **Obeyed.**
- **L24:** "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\" ... That is a limit of computation, not of the theory." (Break, RULINGS: "reading an estimator's or truncation's failure (divergence, instability) as a fact about the theory".)
  Touched by lines 70 and 92 (divergences "classified under E10 item 5 with the logged update norm"). The contract does not read a divergence as a fact about the theory, so it **obeys** the letter. But the classification it promises cannot be made from the logs it plans: E10 item 5 (theory/ESTIMATORS.md:101) says "A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of $\rho(u)$ with its error ... Contracts that can diverge log both." This is scored as a FAIL under R-H0p and R-H2 below.
- **L191 (§8):** "Anything about more than one step or about the final loss."
  Touched by lines 49 and 86 ("End losses over many steps are not decided (BEST_STEP §8). Measured."; "BEST_STEP §8: multi-step not decided") and by the predictions (lines 55–66). **Obeyed**: no end-loss number is called a theory result. The t5 predictions say "the loss part rests on facts plus O3" (line 55). That is a model built from facts plus a one-step order-1 statement (DESIGN O3), and it is labelled as such.
- L11–15, L20, L22, L23 and L183–L190 are not touched: no distributional form, no per-mode trust levels or weights, no partial sum, no end kernel, no claim that a best step exists or is unique.
- **OWNER QUESTION:** none needed. No design choice here uses anything the §0–§1 rulings exclude.

## Items

**R-H0p (premise, whole contract): FAIL**
1. *Options (a)/(b) (lines 10–14).* Both options say which published optimizers' steps stage 3 (charter §3) places against the best step. Neither treats the best step, R, Φ_k, χ_k or the gain as a design choice. "2 paired SE" (line 14) is the seed-paired resolution of a measurement, not a spread from self-consistency.
   - Reference as a bar? A rule that Muon must be "lower by more than 2 paired SE" than SOAP and Adam before stage 3 analyses its step compares references with each other. It does not set a threshold that a design must clear (R-H8 worked example; charter appendix "No bar"). **Allowed.**
   - Remark under R-S2: under (a), Muon's measured difference still needs an explanation or an open task (owner, charter appendix: "why one optimizer is better than another ... needs to be explained").
2. *Interpretations (lines 47–48).*
   - The statement "DESIGN O2.6's Newton–Schulz iteration converges to G⁺" is correct (theory/DESIGN.md:93, item 6).
   - "a stand-in for the operator further from G⁺ than SOAP's" is labelled "an interpretation (theory admin), not an answer". **Allowed.**
   - The exact polar factor is named a stand-in for the published update (line 27). **Allowed.**
3. *End loss (lines 49, 86, 55).* Obeys §8 L191 (see RULINGS above). **Allowed.**
4. *Divergence reading (lines 70, 92). FAIL.*
   - Quoted line 70: "any divergence is classified under E10 item 5 with the logged update norm".
   - Quoted line 92: "the update norm per step, so that any divergence can be classified (i) or (ii-b)".
   - E10 item 5 (ESTIMATORS.md:101) needs the per-step scale **and** an estimate of ρ(u) with its error, or a check that the step was inside R, to separate (i) "a step left R" from (ii). An update norm alone cannot do that.
   - Consequence: the contract misstates what the theory file says, and any divergence would stay unclassified between (i) and (ii). That is the R-H0p FAIL "a divergence without classifying it".
   - Divergence is plausible here. The edge extensions go up to 0.08×2³. On MSE, F1c and AF3 show abrupt, seed-dependent blow-ups for SOAP and Adam above their tuned rates (soap/FACTS.md F1c MSE table; adam/FACTS.md AF3 "Not monotone").
5. *Line 92:* "Muon's steps are not constrained to R; that is a property of the published optimizer, measured, not a design choice." Nothing in the plan measures whether Muon's steps are in R, so "measured" is a misstatement. It is the same fix as item 4.

**R-H0 (Decision, Needed?, Lookups present): PASS**
- Decision block lines 6–23: next decision, precision, effort and stop condition are all there.
- Needed? block lines 45–52: R-H0a, R-H0b and R-H0c are answered, plus "So the task is".
- Lookups lines 85–96: theory relied on, facts used with labels, facts to be produced (MF1, MF2), tried before, what is different, movement history.
- These match the WORKER_GUIDE §4 template.

**R-H0b (already measured?): PASS (finding NOT_MEASURED)**
- *Search.*
  - `knowledge/muon/FACTS.md:9` says "No facts yet".
  - `grep -i muon knowledge/RUNS.md` finds nothing.
  - `$SCRATCH/hn_logs` has no folder whose name contains muon, P6 or sweepM. No `dbg_*` file and no `node/*.log` mentions muon.
  - `active/inbox`, `knowledge/inbox` and `closed/` have no muon entry.
  - In held/ (the non-admin folders), the only matches are under `held/P2/test_repo/` (a copy of older-repo code: `optimizer/topmuon.py`, `muon_roughness.py`, `muon_field.py`, `bench/third_party/muon/muon.py`) and the gate's EXTERNAL.json lists.
  - The repo history has older Muon runs on other models (commits 0126f88, 52dec4e). They are outside bs_optimizer and do not use this bench, and charter §2 says older work is "redone, not reused". So "not measured" is true for this bench.
  - Non-blocking: the Needed? block could say that older Muon work exists and is excluded by charter §2.
- *Cited facts, checked:*
  - AF4 CE "−0.0194, se 0.0028, 3/3 seeds" (line 9) = adam/FACTS.md AF4 table, correct. MSE "+1.04, preliminary" = +1.0396, correct.
  - AF3 "CE 0.02, MSE 0.01 preliminary" (line 37, line 89) is correct. AF3's torch Adam "betas 0.9, 0.999, eps 1e-8" (line 37) is correct.
  - AF4 ratio 0.9897 (line 41) is correct.
  - AF4 Adam "3.714e11 ... logged at its last evaluation, step 820" (line 42) is correct: `bso.py:451` prints `hl[-1][1]`, and 820 × 3F_FWD = 3.7145e11. The log `bso_A3_eqflop_r2/ce_s5.log` prints 3.71e+11.
  - SOAP 3.753e11 at step 600 is correct (F1c log `bso_A1_sweep0b/ce_s5.log` prints 3.75e+11).
  - F20 exists (soap/FACTS.md:453). MF1 is the first id (muon/FACTS.md:7). Commit 8c3f87a created `knowledge/muon/FACTS.md` (git show --stat). baa1cce is the charter Muon commit, and the owner's quote is at CHARTER.md:381.
  - "A1 stage 0b's rule" refers to the edge rule at active/A1_reference_and_ladder.md:77.

**R-H0b+ (estimates against measured facts): PASS**
- *Flop counts* recomputed from `bso.py:49–50` and `yardstick_seq.py:36,46–52` (D=48, NB=2, T=32, B=32, O=256; 2 flops per multiply-add, as in F_TOK and rot_flops):
  - F_FWD = 1.50995e8 and 3F_FWD = 4.5298e8. This equals AF3's Adam step cost (2.718e11/600).
  - Newton–Schulz flops per step: 5·[8·6·48³ + 4·(4·48²·192 + 2·48³)] = 6.6355e7, which matches the contract's 6.64e7. The per-iteration count 4m²n + 2m³ matches `muon.py:24–26` (X Xᵀ, A·A, B·X, with m ≤ n after the transpose at lines 18–19).
  - Muon step 5.1934e8; K_M = 3.753e11/5.1934e8 = 722.6, so 723. 720 steps give 3.7392e11, ratio 0.9963. The contract's 0.9965 comes from rounding 5.194e8; the difference is immaterial.
  - The head counterfactual adds 1.29e7, giving 705.1. Correct.
  - The convention matches AF4: matrix products only, elementwise work excluded. The bf16 NS products are counted at the same rate as fp32, which the analytic convention allows.
- *Auxiliary-rate transfer from AF3:* disclosed, with a ×0.5/×2 check at 3 seeds and a 2-paired-SE criterion (lines 37–39). That is the same resolution the decision uses.
- *Predicted tuned rates:* there is no Muon fact to compare them with, and lr_M is in spectral-norm units, so it cannot be compared with F1c or AF3 rates.
- Prediction inconsistencies with the facts, non-blocking and passed to the theory admin (see off-row notes).

**R-H2 (an estimate stated as the quantity; R-H2a error against precision): FAIL**
- The classification rule (i) "a step left R" (line 92) would be decided from an update norm with no estimate of R. In effect the norm is an unlabelled stand-in for ρ(u), with no error stated. R-H2 requires "Every estimate of R ... is labelled an estimate with its error", and E10 item 5 requires ρ(u) with its error in the log.
- Everything else is labelled: the exact polar factor is a stand-in (line 27), the auxiliary rate is a disclosed choice (lines 36–39), and the NS cost is "a computation" (line 21).
- Remark: S′ ∈ [0.5, 1.5] (line 27) is the upstream docstring's claim (`muon.py:11–12`) and is not measured on this bench. Label it as that wherever it is used (line 48 "S′ ≈ 1").

**R-H11 (3 seeds; MSE preliminary): PASS**
- Seeds 5, 6, 7 are used for the sweep, the edge extensions, the auxiliary check and the equal-flop runs (lines 33–43).
- MSE is labelled preliminary at lines 15, 58 and 65.
- Non-blocking remarks:
  - MF1/MF2 (line 93) should carry the labels as AF3/AF4 do ("3 seeds, one bench, one size; MSE preliminary").
  - A rule should mark a CE tuned rate preliminary if it is within one paired SE of a neighbour (AF3 MSE precedent).
  - The smoke (K = 20, one rate, line 81) becomes a "debug, preliminary" observation (SWARM_SETUP §2b).

**R-H12 (log path and md5 of every script; provenance as F1c/AF3): FAIL**
- Contract line 91: "MF1/MF2 pin the md5s of `sweepM.sh`, `bso.py`, `muon.py`, the summary script, every result json and the check_repro log, with the commit and clean-tree blocks at start and end".
- That list leaves out files the numbers depend on. F1c (soap/FACTS.md, F1c Provenance), AF3 and AF4 pin them, and so does `sweepA3.sh:60–63`:
  - (a) `yardstick_seq.py` (model, data, held-out set, floor; imported by bso.py) and `series.py` (imported by bso.py);
  - (b) the reference files of the numbers MF2 places side by side: F1c's six jsons plus `summary.txt` ("reference pinned: all 7 files match") and AF4's `summary.txt` (153acdb6…) plus six jsons;
  - (c) host, GPU and Shifter image id (F1c, AF3, AF4 record them).
- The summary script is not named.
- (Code fact: the current `sweepA3.sh` md5 is f3d358da…, not AF3's 92f808d8…. The contract should name which `sweepA3.sh` it copies.)
- The log path `$SCRATCH/hn_logs/bso_P6_muon/` is stated.

**R-H14 (movement history): PASS**
- `STATUS.json` has no P6 entry. Its directions are A1–A6, OH1–OH6, C6 and C8. Line 96, "new task. Stuck loop: no", is therefore consistent, and the proposed move (proposal to active) is not a return.
- Non-blocking: the main agent should append a P6 entry (status `contract_pending_audit`) with its history, as STATUS `_rules` require.

**R-S1 (vocabulary, soft): FAIL (soft)**
- Line 48: "replaces its singular values by S′ ≈ 1 ..., with no curvature information. In DESIGN §4's terms it is a stand-in for the operator further from G⁺". Next to G⁺, "curvature" reads as Gauss–Newton = curvature (USER_RULES B3).
- Suggested wording: "with no information from G".
- "Mode" is not used.

**R-S2 (scope; per flop side by side, not "beats"): PASS**
- The contract says "lower", not "beats" (line 69), and plans an equal-flop table against F1c and AF4 (line 23).
- Remarks:
  - MF2 should give each arm's end/floor, its training flops and the paired difference with SE, side by side as in AF4's table.
  - Under (a), "within 2 paired SE" is reported as "not resolved", not "no difference" (D4).
  - Any resolved Muon difference (higher or lower) gets an entry in knowledge/SUMMARY's "Unexplained differences" with an open task.

## Off-row notes (brief)

1. *Shapes as stored* (`yardstick_seq.py:49–52`):
   - `b*.w1` is 192×48, `b*.w2` is 48×192 and `head` is 256×48. Lines 18 and 21 say "two 192×48" per block, and line 56 says "head (48×256)".
   - The NS flops are unchanged, but Muon's scale max(1, rows/cols)^½ (`muon.py:40`) is 2 for w1 and 1 for w2. MF1 should give the shapes as stored.
2. *Auxiliary-Adam settings:*
   - Betas (0.8, 0.95) (lines 19 and 31, "Published settings kept") come from the docstring example (`muon.py:159`). They override the class default (0.9, 0.95) (`muon.py:244`).
   - The class default auxiliary lr 3e-4 (`muon.py:243`) and the example's Muon lr 0.05 (`muon.py:160`) are not mentioned. The example's betas are taken, but its rates are rejected as "another model".
   - State this as an override, with the reason.
   - Muon lr default 0.02, momentum 0.95, wd 0, eps 1e-10, nesterov=True and ns_steps=5 (`muon.py:34, 237–246`) all match the contract.
3. *Cost arithmetic (line 75):*
   - The edge extensions are at most 3 × 3 = 9 runs per loss (a best rate at an end cannot jump to the other end), so 18 over both losses, not "18 per loss at one end and 36".
   - The auxiliary re-check ("repeated once", line 38) adds up to 12 runs that are not counted.
   - A 600-step Muon run is 3.12e11 flops, not 3.7e11.
   - The worst case is overstated rather than understated.
4. *If the auxiliary check moves the auxiliary rate,* the contract does not say whether lr_M is re-swept at the new auxiliary rate before the equal-flop runs.
5. *Predictions vs facts (for the theory admin):*
   - t5's CE points (Muon − SOAP −0.005, Muon − Adam +0.01) imply Adam − SOAP = −0.015, while AF4 measures −0.0194 (se 0.0028), a gap of 0.0044 (about 1.6 se).
   - t5's "MSE +1.5" does not name the comparator.
   - The proposer's MSE 600-step 10 with an equal-flop Muon − SOAP of +0.5 implies 11.4 at 720 steps, higher than at 600. The AF3 to AF4 pattern for Adam was lower with more steps (16.29 to 11.92).
6. *Code facts:*
   - `bench/bso.py` (md5 567a977a…, equal to AF3's) has no `run_muon`, and `bench/sweepM.sh` does not exist. This is consistent with the contract (both are to be written and code-audited).
   - `MuonWithAuxAdam.step` uses `dist.get_world_size`/`all_gather` at `muon.py:195–208`. Correct as stated.
   - The muon.py md5 is 94073fa1508c12445c0ffe369281d84b and COMMIT is f98f1cacc026. Both match.

VERDICT: BLOCK

Required fixes (minimal):
1. **(R-H0p, R-H2)** Replace "classified ... with the logged update norm" (lines 70, 92) with a plan that can classify per E10 item 5. Either:
   - log, per step, the step's scale and a root-test estimate of ρ(u) along it with its stated error (charter §2), or a check that the step was inside R; or
   - for the cheaper option, state that every run that diverges (define it: non-finite loss, or a held-out rise above a stated factor) is replayed deterministically with that logging over the steps before the divergence.
   Remove "measured" from "not constrained to R ... measured" (line 92).
2. **(R-H12)** Add to the MF1/MF2 pin list (line 91):
   - `yardstick_seq.py` and `series.py`;
   - the md5 pins of F1c's 7 reference files and AF4's `summary.txt` plus 6 jsons (a "reference pinned" check, as sweepA3.sh does);
   - host, GPU and Shifter image id;
   - the summary script's name and the `sweepA3.sh` version copied.
3. (Non-blocking, R-S1) "no curvature information" → "no information from G" (line 48).
4. (Non-blocking) Off-row notes 1–5:
   - shapes as stored;
   - auxiliary betas stated as an override of the class default (0.9, 0.95), with the class default lr 3e-4 mentioned;
   - cost arithmetic corrected;
   - an lr_M re-sweep rule if the auxiliary rate moves;
   - prediction consistency left to the theory admin.
5. (Non-blocking, R-H11/R-S2) Labels on MF1/MF2 as AF3/AF4. Under branch (a), an "Unexplained differences" entry with a task for any resolved Muon difference.

R-H0b: NOT_MEASURED
ROW: FAIL


---
## P6 rev 4: knowledge admin k5, round 4, R-H0p on the whole contract, then earlier findings, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 a83183ee0fd5df4bc979ed1effeb7013.
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r4.md`) drafted the audit below (`drafts/r4/P6_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: lines 82, 112 ("error per ACCOUNTS (7)": ACCOUNTS (7) and the owner call the 24→32 change a spread): confirmed; line 116 (class (iii) "with every step inside the estimate", against ESTIMATORS:103–105, which reserve (iii) for steps inside R): confirmed.

# P6 rev 4 knowledge-row audit (knowledge auditor for knowledge admin k5, round 4, 2026-11-29)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, 163 lines, md5 a83183ee0fd5df4bc979ed1effeb7013 (checked; matches the brief). Header line 1: "Proposal P6 (rev 4)". It is rev 4 as briefed.
Read: BEST_STEP.md (all 199 lines), AUDIT_RUBRIC.md (all), knowledge_admin5/BRIEF_r4.md and RULINGS.md, the last k5 section of `active/gates/notes/P6_knowledge.md` (rev 3 audit; no other role's notes), knowledge/muon/FACTS.md, adam/FACTS.md AF3–AF4, soap/FACTS.md F1c, RUNS.md "Flags" and "Divergences classified" in full (plus grep), ESTIMATORS E10, ACCOUNTS (7), CHARTER §1/§4 Muon lines, muon.py (md5 94073fa1508c12445c0ffe369281d84b, checked; COMMIT f98f1cacc026), bench/sweepA3.sh, yardstick_seq.py init, STATUS.json.

## RULINGS (verbatim, BEST_STEP line numbers)
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Touched by lines 5, 82, 118 (no cap chosen; Muon runs as published). **Obeyed.**
- **L19:** "The only cap is the edge of the region of convergence: \"there should be no ball or anything similar\"." No "cap or no cap" option. **Obeyed.**
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Touched by line 59 (−G⁺ at θ carries "[truncation: order 1, kernel at θ, R dropped]", not computed) and lines 112–116 (root test at orders 24/32, a truncation used as an estimate). **Obeyed** for frozen kernel; the finite-K root test is labelled an estimate, but see R-H0p item 4 for what it is used to conclude.
- **L22:** "the kernel is the one at the end of the step." Touched only via the labelled G⁺-at-θ object (line 59). **Obeyed.**
- **L24:** "... practical optimizers are compared with the expansion truncated where appropriate ... That is a limit of computation, not of the theory." Touched by line 117 ("not evidence about the theory"). **Obeyed.**
- **L191 (§8):** "Anything about more than one step or about the final loss." Touched by lines 7, 60, 66–78 (end-loss expectations labelled fact-based; t6 block is computation only). **Obeyed.** E10 class (iii) is a multi-step reading; line 116 cites §8 L191 correctly.
- L11–15, L20, L23, L183–L190 not touched (no distributional model, no per-mode weight, no χ on CE, no existence/uniqueness claim). **OWNER QUESTION:** none.

## 1. R-H0p on the whole contract
1. *R and its edge.* No cap or region is a design option (line 82); Muon is unconstrained as published (line 118, "not a measured quantity" now). Allowed.
2. *Best step / batch best step.* Not used; stage 3 (F20, P4/P5) is context (lines 17, 98). Allowed.
3. *Φ_k, χ_k and gain.* Not used. N/A.
4. *Divergence classification (E10 item 5).* The replay (lines 110–117) now logs per step the scale along u and ρ̂ at orders 24 and 32: this meets E10's logging requirement (ESTIMATORS.md:107) and k5 fix 1's cheaper option. **But two readings misstate E10 / owner rulings — FAIL:**
   - (a) Line 116: "(iii) a multi-step rise with every step inside the estimate is a property of Muon's steps, a finding to explain". E10 (iii) (ESTIMATORS.md:105) needs "every step inside R"; E10 (i) (ESTIMATORS.md:103) says a step where "R is known only by an estimate without an error bound at that step" gets "left R or unclassified, never 'inside'". The contract's own line 113 puts "one judged only by the estimate, which has no bound" in (i), and line 117 says "no step is 'known inside R'". So (iii) as written assigns, from an estimate, a class the theory file reserves for steps known inside R; the contract is internally inconsistent (line 113 vs 116). Required: (iii) only for steps known inside R (none available, line 117), otherwise "(i) unclassified; inside the order-24/32 root-test estimate" as a labelled observation.
   - (b) Lines 82 and 112: "error per ACCOUNTS (7)". ACCOUNTS (7) (ACCOUNTS.md:107–109) gives the 24→32 change as "a self-consistency spread, not an error bound against R"; owner answer (brief): "the 24→32 change is a spread, not an error". R-H0p FAIL "treats a self-consistency spread as an error bound"; it also contradicts line 84's own self-check.
   - (c) Smaller: the replay window (20 steps, line 112) may not reach the start of a multi-step rise detected at 3× the minimum, so "every step" of (iii) may be unlogged; and "from its last saved state (states saved every 10 steps)" cannot start 20 steps back. State the window as "from the rise's start, or the state ≥20 steps back".
5. *Reference optimizers.* References, not bars: "lower", not "beats" (lines 9, 21–23, 81); branch rule compares references with each other; resolved differences either way go to "Unexplained differences" with a task (line 22). Allowed.
6. *Errors of estimates.* "2 paired SE" is a measured seed-paired resolution (line 24). Allowed. Exact polar factor named a stand-in (line 37). Allowed.
7. *Owner design decisions.* Cap = edge of R: not contradicted. No bar: obeyed. Older work redone: older Muon runs (other models, commits 0126f88, 52dec4e) are not reused. OH1 hold: untouched.

## 2. Earlier k5 findings on P6 (rev 3)
- Fix 1, divergence from update norm alone (rev 3 lines 70, 92): **fixed** — lines 82, 110–117 replace it with the replay logging scale and ρ̂₂₄/ρ̂₃₂. New problems in the replacement: R-H0p 4(a), 4(b).
- Fix 1, "not constrained to R … measured": **fixed**, line 118 "(not a measured quantity)".
- Fix 2, pins: **fixed** at lines 103–108: `yardstick_seq.py`, `series.py` (104); F1c's 7 files and AF4's `summary.txt` + 6 jsons with a "reference pinned" check (105); host, GPU, image id (106); sweepA3.sh version (107). Residual (non-blocking): the summary script is still unnamed ("named in the code", line 104; sweepA3.sh's is `a3_summary.py`, sweepA3.sh:61); line 107 lists both md5s (current f3d358da…, AF3 92f808d8…, verified: `md5sum bench/sweepA3.sh` = f3d358da67938a136d7592381b814792; AF3 provenance 92f808d8…) but does not say which is copied; say "the current f3d358da… (1d697ef scope rule)".
- Fix 3 (soft), "no curvature information": **fixed**, line 59 "with no information from G"; "curvature" no longer appears.
- Off-row, shapes: **fixed**, line 28 (w1 192×48, w2 48×192; NS scale 2 and 1; `yardstick_seq.py:50–51`, `muon.py:40`).
- Off-row, aux betas override: **fixed**, line 40 (override of class default (0.9, 0.95), `muon.py:244`; default rate 3e-4, `muon.py:243`, noted). Line 41 duplicates line 40 under "Published settings kept"; harmless.
- Off-row, run count: **not fixed.** Line 87 still says "up to 18 per loss at one end and 36 at both, so up to 36 in the worst case over both losses (one end each)". 3 extensions × 3 seeds = 9 per side per loss; one end each over both losses = 18, both ends both losses = 36. The "18 per loss at one end" is wrong, and the worst case 96 (line 89) is overstated (78 with one end per loss). The second auxiliary check ("repeated once", line 48, up to 12 runs) is still uncounted. Overstatement only.
- Off-row, t5 CE predictions vs AF4 by 0.0044: **still present** (line 72: −0.005 and +0.01 imply Adam − SOAP = −0.015 vs AF4 −0.0194, se 0.0028). Now marked "superseded; kept for the record", so non-blocking. The proposer's own CE points are consistent (−0.015 vs −0.0144 implied). The proposer's MSE (600-step 10, +0.5 vs SOAP 10.8754 at equal flops ⇒ 11.38 at 720, higher than at 600) is still the pattern flagged before; non-blocking, theory admin.

## 3. The row
**R-H0 (Decision, Needed?, Lookups present): PASS.** Decision lines 15–33; Needed? lines 56–63 (R-H0a/b/c + "So the task is"); Lookups lines 97–122.

**R-H0b (already measured?): PASS — NOT_MEASURED.**
- `knowledge/muon/FACTS.md` ends "No facts yet"; ids start MF1 (verified). `grep -i muon knowledge/RUNS.md knowledge/SUMMARY.md`: nothing. `$SCRATCH/hn_logs`: no dir matching muon/P6/sweepM; no `dbg_*` or `node/*.log` file mentions muon; held/ matches only `P2/test_repo` copies and gate EXTERNAL.json lists; no muon/P6 entry in active/inbox or knowledge/inbox.
- Cited numbers checked: AF4 CE −0.0194 (se 0.0028, 3/3) and MSE +1.0396 preliminary (line 18) = adam/FACTS.md AF4 table; AF3 CE 0.02, MSE 0.01 preliminary, torch Adam betas (0.9, 0.999), eps 1e-8 (line 47) = AF3; AF4 ratio 0.9897 and Adam 3.714e11 at step 820 (= 820 × 4.5298e8 = 3.7144e11) of K_A = 828 (lines 52–53) = AF4; precision 0.003 ≈ AF4 se 0.0028 (line 25); seeds 5, 6, 7 = F1c/AF3/AF4. Commit 8c3f87a created muon/FACTS.md (git log). Not a repeat, so no label-change statement needed.
- Non-blocking (carried): the Needed? block could say older Muon work exists on other models and is excluded by charter §2.

**R-H0b+ (estimates against facts and ledger): PASS.** No Muon measurement exists to compare. Computations rechecked (shapes `yardstick_seq.py:46–52`; NS `muon.py:18–26`): NS per step 5·[8·6·48³ + 4·(4·48²·192 + 2·48³)] = 6.6355e7 ✓ (line 31); 3F_FWD 4.5298e8, Muon step 5.1934e8, 12.8% / 14.7% ✓; K_M 722.6 → 723, step 720 → 3.7392e11, ratio 0.9963 ✓ (line 52); smoke 5.193e9 / 1.039e10 ✓; 600-step 3.116e11 ✓. F5, AF2, pi1/pooled χ̂, F15, F18–F20 m values: not used by this design (N/A). Aux-rate transfer from AF3 is disclosed with a ×0.5/×2 check (lines 47–50).

**R-H2 (estimate stated as the quantity): FAIL.**
- Line 116 assigns E10 class (iii), defined for "every step inside R", from "every step inside the estimate" (see R-H0p 4(a)): the estimate's verdict is used as R's, against E10 (i) and the contract's own line 113/117.
- Lines 82, 112: "error per ACCOUNTS (7)" names a spread an error (R-H2a: the root test's error against R at these points is not known; ACCOUNTS (7) "no error bound against R exists at these points").
- Otherwise labelled: polar factor a stand-in (37); S′ in [0.5, 1.5] cited to `muon.py:11–12` (the upstream docstring claim; still not measured on this bench — label it "upstream claim" where used, non-blocking); NS cost "a computation" (31); aux rate "a disclosed choice" (47).

**R-H11 (seeds, states): PASS.** 3 seeds 5, 6, 7 throughout (43, 48, 50, 54); MSE preliminary (18, 25, 109); MF1/MF2 labels "3 seeds, one bench, one size; MSE preliminary; aux Adam rate as stated" (109). Non-blocking: mark the K = 20 smoke (93) "debug, preliminary"; mark a CE tuned rate preliminary if within one paired SE of a neighbour (AF3 precedent).

**R-H12 (log path, md5 of every script, planned provenance): PASS** (with the residuals in §2: summary script unnamed; which sweepA3.sh copied). Log dir `$SCRATCH/hn_logs/bso_P6_muon/` (103); md5s of sweepM.sh, bso.py, muon.py, yardstick_seq.py, series.py, summary script, jsons, check_repro log (104); reference pins (105); host/GPU/image (106); commit and clean-tree blocks (108). Note (code side): muon.py lives outside `bs_optimizer/bench`, so sweepA3's clean-tree/provcmp scope (`SCOPE="bs_optimizer/bench"`, sweepA3.sh:44) does not cover it; its md5 must be in both start and end `prov` blocks and checked against 94073fa1… (the copy's prov must add it; sweepA3's prov pins `adam.py` the same way).

**R-H14 (movement history): PASS.** `STATUS.json` has no P6 entry (grep count 0); "new task. Stuck loop: no" (122) is consistent; proposal→active is not a return. Non-blocking: main agent to add a P6 entry.

**R-S1 (vocabulary): PASS.** "curvature" gone; "mode" not used. Soft remark: line 59 "built from the momentum alone" — the NS input is the Nesterov blend (1−β)·grad + β·momentum (`muon.py:36`), so "from the gradient and momentum (Nesterov blend) alone".

**R-S2 (no overstatement): PASS.** "lower", side-by-side equal-flop table, "not resolved" within 2 paired SE implied; any resolved difference to "Unexplained differences" (22).

## 4. Off-row (brief)
1. Cost arithmetic (line 87/89): edge extensions 9 per side per loss (not 18); worst case 78 not 96 (plus up to 12 uncounted for the repeated aux check). Overstated only.
2. Muon settings against muon.py: `SingleDeviceMuonWithAuxAdam` at 228 ✓, `MuonWithAuxAdam` at 138 with `dist` calls at 195–208 ✓; Muon group defaults lr 0.02, momentum 0.95, wd 0 (237–239) ✓; aux defaults lr 3e-4, betas (0.9, 0.95), eps 1e-10, wd 0 (243–246) ✓; `muon_update` nesterov=True, ns_steps=5 not group keys (34, 267) ✓; contract eps 1e-10 equals the default, so only the betas are an override (line 40 is correct as worded). Code facts for the code audit: groups must have exactly the asserted keys (239, 246), so no extra keys (e.g. names) may be passed; the published example's Muon lr 0.05 (160) is inside the grid but not mentioned.
3. Charter §4 says "Muon on the 2-D weight matrices and its published auxiliary Adam on the rest"; the contract routes the 2-D `emb`, `pos`, `head` to Adam (line 28), following the published guidance (`muon.py:55–57`, docstring example 152–155). Cite that as the reason against the charter's wording.
4. t5's superseded CE points (line 72) inconsistent with AF4 by 0.0044 (≈1.6 se); proposer's MSE 600→720 rise (line 76–77): to the theory admin, non-blocking.

VERDICT: BLOCK

Required fixes (minimal):
1. **(R-H0p, R-H2)** Line 116: class (iii) only for a rise with every step known inside R (none can be, line 117); a rise with every step inside the order-24/32 root-test estimate is "(i) unclassified", recorded with the label "inside the root-test estimate {ρ̂₃₂ > scale}, no error bound against R". Make lines 113, 116, 117 consistent.
2. **(R-H0p, R-H2a)** Lines 82 and 112: replace "error per ACCOUNTS (7)" with "24→32 spread per ACCOUNTS (7), a self-consistency spread, not an error bound against R".
3. (Non-blocking) Replay window: from the state ≥20 steps back (or the start of the rise), not "the last saved state".
4. (Non-blocking) Name the summary script and the sweepA3.sh version copied (f3d358da…); pin muon.py in both prov blocks since it is outside the clean-tree scope.
5. (Non-blocking) Correct the run count (9 per side per loss; worst case 78 + up to 12 for the repeated aux check).

R-H0b: NOT_MEASURED
ROW: FAIL


---
## P6 rev 5: knowledge admin k5, round 5 (2026-11-30), R-H0p on the whole contract, then each round-4 finding, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 83d22438c58b….
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r5.md`) drafted the audit below (`drafts/r5/P6_knowledge.md`); I own the verdict. Flop convention: matrix products only, `series_flops` (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`). I re-read the cited lines for the items I rely on: the provenance pins (line 103) omit rootR.py, the replay script and its log path, and the replays have no commit, clean-tree or REPRO block of their own, although their outputs enter MF1/MF2 (lines 111–122). Confirmed (R-H12). Muon settings match muon.py.

# P6 rev 5 knowledge-row audit (knowledge auditor for knowledge admin k5, round 5, 2026-11-30)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md`, 178 lines, md5 83d22438c58b08d1350a10bf12c912ca (checked; starts 83d22438 as briefed). Header line 1: "Proposal P6 (rev 5)"; line 2 "rev 5 answers round 5 (t6, c4, k5, a4 on md5 a83183ee…)". It is rev 5 as briefed.
Published Muon: `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b (checked), `COMMIT` f98f1cacc026 (checked).
Read: BEST_STEP.md (all 199 lines), AUDIT_RUBRIC.md (all), BRIEF_r5.md (incl. "Round 5 additions"), RULINGS.md, FLOP_RULING_2026-11-30.md, the last k5 section of `active/gates/notes/P6_knowledge.md` ("P6 rev 4: knowledge admin k5, round 4", lines 239–321; no other role's notes), knowledge/muon/FACTS.md, adam/FACTS.md AF3–AF4, soap/FACTS.md F1c header, RUNS.md "Flags" and "Divergences classified" in full, ESTIMATORS E10, ACCOUNTS (7), DESIGN O2.6, CHARTER §1/§4 Muon lines, bench/bso.py (flops, run_adam), yardstick_seq.py (init), rootR.py, srcR.py header, sweepA3.sh, STATUS.json.

## RULINGS (verbatim, BEST_STEP line numbers; whether P6 rev 5 obeys)
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Touched by contract lines 5, 81, 123 (no cap chosen; Muon runs as published; "an update norm cannot place a step inside or outside R"). **Obeyed.**
- **L19:** "The only cap is the edge of the region of convergence: \"there should be no ball or anything similar\"." No "cap or no cap" option. **Obeyed.**
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Touched by line 58 (G⁺ only as DESIGN O2.6's object; "its O3 distance to −G⁺ [truncation: order 1, kernel at θ, R dropped] is not computed") and lines 113–116 (finite-order root test used as an estimate, labelled). **Obeyed.**
- **L22:** "the kernel is the one at the end of the step." Touched only via the labelled G⁺-at-θ object (line 58). **Obeyed.**
- **L24:** "... practical optimizers are compared with the expansion truncated where appropriate ... That is a limit of computation, not of the theory." Touched by lines 118, 122 ("recorded, not evidence about the theory"). **Obeyed.**
- **L191 (§8):** "Anything about more than one step or about the final loss." Touched by lines 7, 59, 64–77 (t6's block computation only; end-loss expectations labelled fact-based) and line 118 (class (iii) cites §8 L191). **Obeyed.**
- L11–15, L20, L23, L183–L190 not touched (no distributional model, no per-mode weight, no χ, nothing on CE per mode, no existence/uniqueness claim). **OWNER QUESTION:** none.

## 1. R-H0p on the whole contract (BEST_STEP terms)
1. *R and its edge.* No cap or region is a design option (line 81); Muon's steps are unconstrained "as published ... not a measured quantity and not a design choice" (line 123). The divergence rule compares each replayed step's scale along its direction u with the root-test estimate ρ̂(u) at orders 24/32 on two named point sets (lines 111–116), labelled "a self-consistency spread, not an error bound against R" (line 113). Allowed.
   - Residual (non-blocking, see fix 2): line 115 "(i) left R (by the estimate): a step past ρ̂₂₄ **or** ρ̂₃₂". Where order 24 and order 32 disagree on whether the step is past, ACCOUNTS (7) (ACCOUNTS.md "R-H2a consequence") says "the verdict is 'undetermined at K = 24/32'". It stays inside E10 class (i) ("left R or unclassified", ESTIMATORS.md:103), and no decision reads the sub-label, so it is not an R-H0p break, but the planned fact would carry "left R" where theory/ says "undetermined".
   - Overstatement (R-S2, soft): lines 81, 113, 173 "no error bound against R exists" / "no bound exists anywhere". ACCOUNTS (7) says "no error bound against R exists **at these points**". BEST_STEP Theorem 3.2 (L58, [exact]) gives an exact inside check, max_u r_u(d) < 1 ⇒ d ∈ R (srcR.py computes source zeros). Line 117 "No step here can be known inside R" is true of this run's tools (by design, R-H2a cost), not of the theory; say so.
2. *Best step / batch best step.* Not used; stage 3 (F20, P4/P5) is context (lines 17–18, 97). Allowed.
3. *Φ_k.* Not used. N/A.
4. *χ_k and the gain.* Not used (no gain, no CE per-mode claim; L189 untouched). N/A.
5. *Reference optimizers.* References, not bars (lines 9, 13, 16–20, 80): "No ranking decides anything"; Muon's step is placed at stage 3 "whatever its equal-flop position" (line 18); MF2 reported per flop side by side; resolved differences go to "Unexplained differences" with a task (line 19). Allowed.
6. *Errors of estimates.* 2 paired SE is a measured resolution (lines 23, 83); exact polar factor named a stand-in (line 36); aux Adam rate a disclosed choice with a ×0.5/×2 check (lines 45–49); NS share "a computation" (line 30); the 24→32 change a spread (lines 81, 113). Allowed.
7. *Divergence classification (E10 item 5).* Per replayed step: the scale along u and ρ̂ with its order (24, 32) on batch and 512 held-out (lines 111–113), which meets ESTIMATORS.md:107 and RUNS.md "For future rows". Classes: (i) left R by the estimate / (i) unclassified inside both estimates (lines 115–116); (ii) only after a step known inside R, "No step here can be known inside R" (117); (iii) only "with every step known inside R ... This run cannot establish it" (118). Matches ESTIMATORS.md:103–105 and the owner answer "a divergence with every step inside R is a software bug" (line 117: (ii)). Arithmetic check defined (119); code faults are bugs in any class (120). Allowed.
8. *Owner design decisions.* Cap = edge of R: not contradicted. No bar: obeyed. Older work redone: no older Muon run reused (none on this bench). OH1 held until P3: untouched. 0.999 guard: not used. Allowed.

## 2. Earlier k5 findings on P6 (round 4, `P6_knowledge.md` lines 312–321)
1. Fix 1 (R-H0p, R-H2), class (iii) from "every step inside the estimate": **fixed.** Lines 116–118: inside both estimates is "(i) unclassified ... no error bound against R"; (iii) only "with every step known inside R ... This run cannot establish it"; lines 116, 117, 118 now consistent.
2. Fix 2 (R-H0p, R-H2a), "error per ACCOUNTS (7)": **fixed.** Line 81 "gives a self-consistency spread, not an error bound against R"; line 113 "The 24→32 change is a self-consistency spread, not an error bound against R". "error per" no longer appears (grep).
3. Fix 3 (non-blocking), replay window: **fixed.** Line 111 "from the saved state at least 20 steps before the divergence (or before the start of the rise; states are saved every 10 steps)".
4. Fix 4 (non-blocking), pins: **fixed for the sweep.** Summary script named `bench/sweepM_summary.py` (line 103); muon.py "in both the start and end prov blocks and is checked against 94073fa1…" (103). sweepA3.sh version: line 106 still lists both md5s ("current md5 f3d358da…; AF3 ran 92f808d8…; the copy's md5 is recorded") without saying which is copied; acceptable, since the copy's own md5 is pinned (current sweepA3.sh md5 re-checked: f3d358da67938a136d7592381b814792). **Not covered: the replay** (new in rev 4/5), see R-H12.
5. Fix 5 (non-blocking), run count: **fixed.** Line 86 "9 runs per side per loss ... 18 in total"; line 88 worst case "78 runs (30 + 12 + 18 + 18), plus up to 12 for a repeated auxiliary check and 18 for an lr_M re-sweep: about 108".
- Round-4 soft/off-row: Nesterov-blend wording fixed (line 58, `muon.py:36`); routing against charter §4 cited to `muon.py` 55–57, 152–155 (line 27) fixed; exact group keys stated (line 27) fixed, but with wrong line numbers (off-row 2); lr 0.05 inside the grid (line 42) fixed. t5's superseded CE points (line 71) still imply Adam − SOAP = −0.015 vs AF4 −0.0194 (se 0.0028); kept "for the record", non-blocking.

## 3. The row
**R-H0 (Decision, Needed?, Lookups present): PASS.** Decision lines 15–32 (next decision MF1/MF2, precision 0.003 CE ≈ AF4 se 0.0028, effort small–medium with reason); Needed? lines 55–62 (R-H0a NOT_ANSWERED, R-H0b NOT_MEASURED, R-H0c NOT_DONE_BEFORE, "So the task is"); Lookups lines 96–127.

**R-H0b (already measured?): PASS. NOT_MEASURED.**
- "No Muon fact" (line 60): true. `knowledge/muon/FACTS.md` ends "No facts yet", ids start MF1 (checked). `grep -il muon` over RUNS.md, SUMMARY.md, adam/ and soap/ FACTS: nothing. No `knowledge/inbox` or `active/inbox` entry for muon/P6. `$SCRATCH/hn_logs`: no `*muon*`, `*P6*`, `*sweepM*` directory; no `dbg_*`, `node/*.log` or `bso_*` file mentions muon (grep -ril). No `run_muon` or `sweepM.sh` in bench/ yet.
- Cited facts checked: AF3 CE 0.02, MSE 0.01 preliminary, torch Adam betas (0.9, 0.999), eps 1e-8 (line 46) = adam/FACTS.md:3, AF3 lines 26, 43; AF4 Adam 3.714e11, ratio 0.9897, K_A 828 (line 52) = AF4 Scope line; 820 × 4.5298e8 = 3.714e11 ✓; SOAP 3.753e11 at 600 steps (line 51) = AF3 "flops differ: Adam 2.718e11, SOAP 3.753e11"; F1c 512 held-out sequences (line 113) = soap/FACTS.md:17; seeds 5, 6, 7 = F1c/AF3/AF4; commit 8c3f87a created muon/FACTS.md (line 60, round-4 check). E10 item 5, ACCOUNTS (7), DESIGN O2.6 (DESIGN.md:92, Newton–Schulz to G⁺), H1 §3.2 (line 121) exist and say what is cited.
- Not a repeat: no label-change statement needed. N/A.

**R-H0b+ (estimates against facts and ledger): PASS.**
- No Muon measurement exists to compare with. F5, AF2, pi1/pooled χ̂, F15, F18–F20 m values: not estimated by this design (N/A). Context only: F15 / RUNS "Divergences classified" show published SOAP's steps outside the root-test estimate even in fine runs (m_B 0.837–171), so class (i) is the likely reading for any Muon divergence; the contract could cite it (non-blocking).
- Computations rechecked from the code (`yardstick_seq.py:46–52` shapes; `bso.py:49–50` F_TOK, F_FWD; `muon.py:18–27`): F_TOK = 2(24·48² + 4·32·48) + 2·48·256 = 147456, F_FWD = 1.5099e8, 3F_FWD = 4.5298e8 ✓; NS = 5·[8·6·48³ + 4·(4·48²·192 + 2·48³)] = 6.6355e7 ✓ (line 30); Muon step 5.1934e8, 12.8% / 14.7% ✓; K_M = 3.753e11/5.193e8 = 722.7 → 723, step 720 → 3.739e11, ratio 0.9963 ✓ (line 51); 600-step run 3.116e11 ✓; smoke 5.193e9 / 1.039e10 ✓ (line 68).
- **Flop convention (round-5 ruling): PASS.** The training comparison uses AF4's matrix-products convention (3F_FWD per step plus NS, elementwise excluded for every arm, line 30). The replay cost (line 88, "about 3.2e11 on batch inputs and 5.1e12 on the 512-sequence held-out set") is series_flops: ATT = NB·4TD/F_TOK = 0.0833; order 32: 65·0.9167 + 561·0.0833 = 106.3 F_FWD per step; × 20 steps × 1.51e8 = 3.21e11 ✓; × 16 for 512 sequences = 5.14e12 ✓. Replay flops are diagnostic and enter no per-flop comparison, so no mixing. Unstated assumption: order 24 is read from the order-32 coefficients (separate passes would add 72 F per step, +68%); say so (non-blocking).
- Proposer's expectations (lines 74–76) against facts: CE 600-step 1.33 and equal-flop Muon − SOAP −0.015, Muon − Adam +0.005 imply Adam − SOAP −0.020 vs AF4 −0.0194 ✓. MSE: 600-step 10 (7–15) but equal-flop (720 steps) Muon − SOAP +0.5 ⇒ about 11.4 (SOAP F1c 10.8754), i.e. worse with more steps; within the stated ranges, labelled fact-based and preliminary; to the theory admin, non-blocking.

**R-H2 (estimate or stand-in stated as the theory's quantity): PASS.**
- Root-test values are "ρ̂₂₄/ρ̂₃₂", "inside the root-test estimate at K = 24/32 on <point set>" (115–116); "(i) left R (by the estimate)" carries its qualifier; (ii)/(iii) reserved for steps known inside R (117–118). Exact polar factor "a stand-in for the published update" (36); S′ ∈ [0.5, 1.5] cited as the upstream docstring (`muon.py:11–12`), not as a bench measurement. "Inside R" is never claimed for an estimate.
- Non-blocking: the "ρ̂₂₄ or ρ̂₃₂" disagreement case (R-H0p 1, fix 2).

**R-H11 (seeds, states, preliminary): PASS.** 3 seeds 5, 6, 7 throughout (42, 47, 49, 53); MSE preliminary (24, 108); MF1/MF2 labels "3 seeds, one bench, one size; MSE preliminary; aux Adam rate as stated" (108). Muon's stage-3 corners are a follow-up (18), not claimed. Expectations labelled fact-based (73). Non-blocking: label a tuned rate "preliminary" if within one paired SE of a neighbour (AF3 precedent); the K = 20 smoke is not citable.

**R-H12 (log path, md5 of every script, planned provenance complete): FAIL.**
- Sweep and equal-flop runs: complete (lines 102–107): log dir `$SCRATCH/hn_logs/bso_P6_muon/`; md5s of sweepM.sh, bso.py, muon.py, yardstick_seq.py, series.py, sweepM_summary.py, result jsons, check_repro log; F1c/AF4 reference pins with a "reference pinned" check; host, GPU, image; commit and clean-tree at start and end.
- **The replay is not covered.** Its outputs (per-step scale, ρ̂₂₄/ρ̂₃₂ on two point sets, the arithmetic-check verdict, the class) go into MF1/MF2 ("The fact says: recorded, classified as above", line 122), but the contract names no replay script or entry point, does not pin `rootR.py` (current md5 2b5086e0a504c7bd8a74cac2f2752c78) or the replay script's md5, gives no replay log path, and runs the replays "after the sweep under their own 30-min timeout" (line 88), i.e. after the end prov block, with no commit/clean-tree/REPRO block of their own. Also unstated: the saved states (every 10 steps) must include Muon's momentum buffers, the aux Adam state and the step counter, with their md5s, for a deterministic replay.

**R-H14 (movement history): PASS.** `STATUS.json` has no P6 entry (`grep -c P6` = 0; directions A1…C8); "new task. Stuck loop: no" (127) is consistent; proposal → active is not a return. Non-blocking: the main agent adds a P6 entry.

**R-S1 (vocabulary): PASS.** No "curvature" (grep: only in the CHANGES history line 158); "mode" not used; "best" only in "best mean"/"best rate" (rate tuning), never for a stand-in.

**R-S2 (no overstatement): FAIL (soft).** Lines 81, 113, 173 "no error bound against R exists" / "no bound exists anywhere": ACCOUNTS (7) scopes it "at these points", and BEST_STEP Theorem 3.2 (L58) gives an exact inside check; line 117 "No step here can be known inside R" should say "with this run's tools (root test only)". Otherwise "lower", not "beats"; numbers side by side (9, 19).

## 4. Off-row (brief)
1. **Muon settings against muon.py (md5 94073fa1…): all correct except two line citations.** `SingleDeviceMuonWithAuxAdam` at 228 ✓; `MuonWithAuxAdam` at 138, `dist` calls in `step()` 195–208 ✓ (it also sorts Muon params by size, 169; SingleDevice does not; per-parameter arithmetic identical); Muon defaults lr 0.02, momentum 0.95, wd 0 (237–239) ✓; aux defaults lr 3e-4 (243), betas (0.9, 0.95) (244), eps 1e-10 (245), wd 0 (246) ✓, so only the betas are an override (eps 1e-10 equals the default); nesterov=True, ns_steps=5 fixed in `muon_update` (34, called at 267 with beta only) ✓; Nesterov blend `grad.lerp_(momentum, beta)` (36) ✓; NS in bf16 with Frobenius normalisation, transposed when rows > cols (17–22), quintic (3.4445, −4.7750, 2.0315) (16), 4m²n + 2m³ per iteration (25–27) ✓; scale max(1, rows/cols)^½ (40): w1 192×48 → 2, w2 48×192 → 1 ✓ (`yardstick_seq.py:50–51`); published example betas (0.8, 0.95), eps 1e-10, Muon lr 0.05, momentum 0.95, aux 0.22/0.6/0.04 (158–160) ✓; docstring "only hidden weight layers" (55–57) ✓. **Wrong citation:** line 27 "asserts each group's exact keys (lines 239, 246)": the asserts are at **240 and 247** (239 and 246 are the weight_decay defaults).
2. **Code fact for the code audit (arithmetic check, line 119):** `muon_update` overwrites `p.grad` in place with the Nesterov blend (`grad.lerp_`, muon.py:36) and updates the momentum in place (35); the NS output and update tensor are local to `step()` (267–269). So the replay must read the gradient before `opt.step()`, and inspecting the NS output or update means calling `muon_update`/`zeropower_via_newtonschulz5` on **copies** of grad and momentum (else the state is corrupted and the replay stops being deterministic). Params are float32 (`yardstick_seq.py:43–52`); the bf16 update is added to float32 (269), fine.
3. **Point sets (line 113):** BEST_STEP §3 defines R on the training inputs; the 512 held-out sequences are a disjoint set (soap/FACTS.md:17, :382), and the batch-only radius is ≥ the all-points radius (fewer sources). State why a step past ρ̂ on the held-out set is read as "left R" (e.g. held-out as a sample of the data distribution that defines "all the data").
4. **Cost:** the lr_M re-sweep's own edge extensions ("the edge rule applies again", line 49) are not in the 108 worst case (up to 18 more); expected "about 54" sweep runs (line 86) is 30 + 12 + 12, the 12 unstated. Order 24 from the order-32 coefficients, unstated (R-H0b+).
5. t5's superseded CE points inconsistent with AF4 by 0.0044 (about 1.6 se); proposer's MSE 600 → 720 rise; to the theory admin.

VERDICT: BLOCK

Required fixes (minimal):
1. **(R-H12)** Lookups/Provenance: name the replay script or entry point and its log path; pin its md5 and `rootR.py`'s (2b5086e0…) in prov blocks that bracket the replays (commit, clean tree, `REPRO OK`), or run the replays inside the sweep's start/end blocks; state that each saved state includes Muon momentum buffers, aux Adam state and step count, with md5s.
2. (Non-blocking, R-H2/ACCOUNTS (7)) Line 115: "(i) left R by the estimate" only when ρ̂₂₄ and ρ̂₃₂ agree the step is past; where they disagree, "(i) undetermined at K = 24/32" (ACCOUNTS (7)).
3. (Non-blocking, R-S2) Lines 81, 113, 173: "no error bound against R exists at these points (ACCOUNTS (7))"; line 117: "with this run's tools (root test only); Theorem 3.2's source-rate check is not run (cost)".
4. (Non-blocking) Line 27: assert lines are 240 and 247; state that order 24 reuses the order-32 coefficients; count the re-sweep's edge extensions; note for the code audit that the arithmetic check must inspect copies (muon.py:35–36 are in place).

R-H0b: NOT_MEASURED
ROW: FAIL

---
## P6 rev 6 (md5 ed47e33926…): knowledge admin k5, round 6, confirm the R-H12 block (k5 directly), 2026-11-30
RULINGS: unchanged from round 5. L191 is obeyed (no end-loss theory). The rulings on R are obeyed: "no error bound against R exists at these points" (line 82).

**R-H0p: PASS.**
- Line 82: no cap or region is chosen.
- Divergences are classified by the replay rule.
- The 24→32 change is "a self-consistency spread, not an error bound against R". This fixes round-5's soft "anywhere" wording.

**R-H12 (round-5 FAIL): fixed.**
- Line 109: "script `bench/muon_replay.py` (entry `replay(run_json, state_dir, k_div)`), logs in `$SCRATCH/hn_logs/bso_P6_muon/replay/<run>.log` and `.json` … Its md5 and `rootR.py`'s (2b5086e0a504c7bd8a74cac2f2752c78) are in both p[rov blocks]".
- Line 108: "the end block, with `REPRO OK`, is written after the replays".
- Line 185, CHANGES 32: the saved states are listed with md5s.
- muon.py is pinned at both ends (line 104).

The rest of the row stands as in round 5: R-H0b NOT_MEASURED, all other items PASS.
VERDICT: PASS

R-H0b: NOT_MEASURED
ROW: PASS

---
## P6 rev 6.1 (md5 eb7b0b3a8a…): knowledge admin k5, 2026-11-30. My PASS stands. The why question (line 2) describes Muon's update as "approximately the polar factor", consistent with line 37 (S' in about [0.5, 1.5]). d* is called "computable", not computed. No fact or label changes.

R-H0b: NOT_MEASURED
ROW: PASS

---
## Gate binding lines (knowledge admin k5, 2026-11-30; NOTE_FORMAT.md, G1 INSTALL.md §3). Contract md5 eb7b0b3a8ac0f24b181b84647cd3afb4; this appends to my last audit of this contract and changes no verdict.
DECISION: the published Muon settings at which stage 3 places Muon's step: its tuned rate per loss, MF1.
QUOTE: bs_optimizer/knowledge/muon/FACTS.md | Using the single-device class of the same file is not a modification.
R-H0b: NOT_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:k5 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0b
ROW: PASS
SIGN gate=P6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

---
## P6 rev 7 (md5 0b27731edcc125273364dcef1ae6d44b): knowledge admin km (fork of the calibrated knowledge master), first full round, 2026-11-30
Read: BEST_STEP.md in full (via the master's RULINGS, `$SCRATCH/hn_logs/held/masters/knowledge/RULINGS.md`, BEST_STEP md5 38405903…), the contract `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_rev7.md` (61 lines, md5 checked), knowledge/muon/FACTS.md (MF1 with its 2026-11-30 label), knowledge/RUNS.md rows P6_smoke_ce, P6_sweep_ce, P6_sweep_mse, P6_aux_ce, P6_aux_mse, `$SCRATCH/hn_logs/bso_P6_muon/auxcheck_{ce,mse}/summary.txt` (md5 2dc728de497ff6fdcdea72022861e024 / 90e7228070fea2e2679206a69a8ecddc, re-checked), active/gates/notes/P6_theory.md lines 198–202, bench/gate_check.py (line format).

RULINGS (verbatim; touched lines):
- L24: "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." Touched by contract line 12 ("d* is the computable reference, not the best step"). **Obeyed** (nothing is called the best step; d* is not computed in this task).
- L191: "Anything about more than one step or about the final loss." (§8, not proved). Touched by line 11 ("end losses are fact-based; the theory decides none") and the Predictions header "(fact-based)". **Obeyed**.
- L19/L21 (the cap is the edge of R; no fraction): touched only by line 13 (divergence classes, "no estimate is called R", line 38). **Obeyed**.
- Owner "no bar" (CHARTER L11, L363, L392): line 10 "no bar and no rankings. MF2 is numbers side by side". **Obeyed**.

**R-H0p (whole contract): PASS.** The options are two constructor rates of a published, unmodified optimizer (lines 14, 36); no theory object is an option; Muon is a reference point with side-by-side numbers, never a bar; end losses are labelled fact-based; no estimator is taken for a theory quantity. Premise sound.

**R-H0b (already measured?): FAIL on the re-measurement rule; status PARTLY_MEASURED.**
- What the facts and ledger already hold at lr_M 0.02, 3 seeds, 600 steps, same code (`run_muon`, muon.py 94073fa1…): CE aux 0.01 / 0.02 / 0.04 / 0.08 = 1.4028 / 1.3314 / 1.2581 / 1.2105; MSE aux 0.005 / 0.01 / 0.02 / 0.04 = 13.4774 / 11.0513 / 7.0011 / 3.4709 (auxcheck summaries; MF1 tables; RUNS P6_aux_ce, P6_aux_mse). Best at the top end on both losses, CE still falling by 0.0476 from 0.04 to 0.08 (3/3 seeds), MSE by 3.53 from 0.02 to 0.04 (3/3).
- Step A (line 19) grids "CE {0.02, 0.04, 0.08, 0.16}; MSE {0.01, 0.02, 0.04, 0.08}; 3 seeds" and the cost (line 48, "Step A: 24 runs") re-run 9 of 12 cells per loss (18 of 24 runs) that are already measured. P6's smoke is deterministic ("2.5771 = 2.5771", RUNS P6_smoke_ce), so a rerun with unchanged code reproduces them. The contract's R-H0b (line 32) cites "Rev 6.1's sweep and aux check (above)" but does not say Step A repeats those cells, nor which label a repeat would change and why (rubric R-H0b: "A re-measurement is allowed only when it states which label it changes … and why that can change the answer").
- Line 7 ("the rate moved … CE to 0.08, MSE to 0.04") does not give the measured sizes: the aux rate moves the end loss by 0.19 (CE, 0.01→0.08) and by a factor of about 3.9 (MSE, 0.005→0.04), far more than any lr_M effect in MF1 (CE 0.1045, MSE 3.26 over lr_M 0.005–0.08). These sizes bear on Step B's prediction "lr_M stays 0.02 at the new aux rate (60%)" and should be stated.
- Required fix 1: Step A runs only the unmeasured cells (CE 0.16, MSE 0.08, plus the edge extension), citing the measured ones by path and md5; or, if the new `AUXGRID` code path reruns them, label those runs a reproduction check of the auxcheck cells (pass = equal to 4 decimals) and say so in the cost.

**R-H0b+: N/A.** No estimator of a theory quantity is used.

**R-H2: PASS.** Line 38: "no estimate is called R"; no theory quantity is estimated.

**R-H11: PASS.** 3 seeds (lines 19, 21, 22); "A neighbour within 1 paired SE is labelled 'preliminary' (AF3 precedent)" (line 26); line 61 keeps "MSE preliminary".

**R-H12: FAIL.**
- Line 61: "Facts produced: MF1 \"published Muon, unmodified; tuned on this bench, aux rate tuned; …\"". MF1 already exists (knowledge/muon/FACTS.md, relabelled 2026-11-30: "MF1 is **not a tuned Muon**"). Charter §9 (CHARTER L273): "An id is never reused or renumbered; a changed fact is superseded by a new id." The new tuned-pair fact needs a new id (MF3; MF2 is reserved for the equal-flop numbers), with MF1 marked "superseded by MF3".
- Lookups (line 60) do not cite MF1 by id or its label, though MF1 is the fact this task replaces.
- Required fix 2: rename the produced fact (new id superseding MF1) and cite MF1 with its label in R-H0b and Lookups.

**R-H14: PASS.** P6 stays in active/; MF1 stays in knowledge/; no directory move.

**R-S1: PASS.** No "mode" or "curvature" vocabulary issue (line 2 "no estimate of G enters the update").

**R-S2 (soft): reported.**
- The auxcheck summaries print, for every aux rate tried, "RESOLVED DIFFERENCE (beyond 2 paired SE): to knowledge/ 'Unexplained differences' with an open active/ task" (e.g. CE aux 0.08: Muon minus SOAP −0.1314, se 0.0088, 3/3; MSE aux 0.04: −7.4045, se 0.8676, 3/3). The why question (line 2) asks why the aux rate keeps moving, but no step of rev 7 explains it; the task only locates the rate. An open active/ task is still needed for the explanation (charter §7, "Every optimizer explained").
- Side observation for the active and theory admins: Muon's auxiliary Adam (embeddings, output head, LayerNorm, per rev 6.1's split) gains most at rates 4–8× above the single rates at which SOAP (F1c) and Adam (AF3) were tuned for all tensors. Whether the references are limited by the same tensors is not measured by any fact; it bears on how MF2 is read side by side.
- Ledger note (for the coordinator): RUNS.md rows P6_aux_ce / P6_aux_mse (and P6_sweep_ce / _mse) still say "scored: not yet (theory admin)", while P6_theory.md lines 199–202 carry their SCORED lines; the rows need updating at the next ledger edit (not made here: this fork writes only this note).

VERDICT: BLOCK (R-H0b re-measurement, R-H12 fact id). Both fixes are text and plan changes; no change to the method's object.

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | No Muon number here is a reference point until the aux rate is tuned jointly with lr_M.
QUOTE: bs_optimizer/knowledge/RUNS.md | Best at the top of the range, so the aux rate is **not settled after one repeat**
R-H0b: PARTLY_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H0b
ROW: FAIL
SIGN gate=P6 role=knowledge rule=ROW verdict=FAIL by=knowledge_admin:km contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 2 (delta), rev 7.1 (md5 d4ff631f83d03ab74f47189bc7ed56d9): knowledge admin km (fork of the calibrated knowledge master), 2026-11-30
Brief: COORD term 2 (socket 1946880, checked against committed ROSTER.json). SWARM_SETUP §2a: R-H0p on the whole revision, then each round-1 finding against the diff (rev 7 0b27731e… → rev 7.1, `diff` read in full), then the row.
RULES_AT: 1919c28 HEAD: a5300f5 FRAME_DIFF: read
(Frame diff read: CHARTER node-approval / release-when-idle ruling; SWARM_SETUP §0c standing jobs. Neither changes this audit's items.)

**RULINGS touched** (verbatim from `held/masters/knowledge/RULINGS.md`):
- L191: "- Anything about more than one step or about the final loss." — contract: "R-H0a: NOT_ANSWERED. No theory sets optimizer rates; end losses are §8 (L191)"; predictions labelled "proposer, fact-based". OBEYED.
- L24: "- Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." — contract: "d* is the computable reference (not computed here)", charter §2 L23. OBEYED.
- Owner "no bar" (charter §1 / L392): "no bar, no rankings; MF2 is numbers side by side". OBEYED.

**R-H0p (whole revision): PASS.** The options are two constructor rates of a published, unmodified optimizer (muon.py 94073fa1…; aux betas (0.8, 0.95) and eps 1e-10 disclosed as the published example's values passed explicitly, `bench/bso.py` L447, L488 checked). No theory object is an option; nothing is called the best step; Muon is a reference point, side by side; end losses are fact-based; divergences keep rev 6.1's classes. The why question now says the contract "locates that rate pair; it does not explain why the auxiliary rate's best lies so high (see Non-goals)" — no overclaim.

**Round-1 findings against the diff:**
1. R-H0b (18 of Step A's 24 cells repeat measured cells, no label change): **FIXED.** Rev 7.1: "a cell (loss, lr_M, aux, seed, 600 steps) already in RUNS.md under P6 is cited, not rerun"; Step A's new cells are "CE aux 0.16, MSE aux 0.08, 3 seeds". Two cells rerun only as a labelled "Reproduction check (why: AUXGRID is a new code path …)": "pass = equal to 4 decimals (1.2187, 3.5741). A fail stops the task". Checked: 1.2187 is CE seed 5 at lr_M 0.02, aux 0.08 and 3.5741 is MSE seed 5 at aux 0.04 (`bso_P6_muon/auxcheck_ce/summary.txt`, `auxcheck_mse/summary.txt`); runs are deterministic (P6_smoke_ce "2.5771 = 2.5771"), so 4 decimals is a fair tolerance.
2. R-H12 (result filed as "MF1" though MF1 exists): **FIXED.** "the rate pair per loss … (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers". MF2 is the id MF1 itself reserves ("not an equal-flop comparison, which is MF2", `knowledge/muon/FACTS.md` L92); MF3 is unused. No id reused or wrongly skipped.
3. MF1's label cited: **FIXED.** "MF1 (`knowledge/muon/FACTS.md`), labelled \"not a tuned Muon\" (k5, 2026-11-30)" — matches FACTS.md L24.
4. Soft (no task on why the aux rate matters): **still open, acknowledged.** Non-goals: "it is an explanation question for active/ (knowledge R-S2; routing proposal T-b, unopened)". It stays REQUESTED as R8 of `active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md` until the active admin opens or declines a task. Not blocking for this contract.
5. Ledger debt (P6 scored cells): fixed before this round (RUNS.md L365–366, L375–376 now carry the SCORED verdicts; P6_theory.md L199–202).

**R-H0b: PARTLY_MEASURED, PASS.** Every cited cell checked against the logs: reuse list md5s `sweep_ce` b8b07ff2…, `sweep_mse` a3efecfa…, `auxcheck_ce` 2dc728de…, `auxcheck_mse` 90e72280… match the files; CE aux 0.01 / 0.04 / 0.08 = 1.4028 / 1.2581 / 1.2105 and MSE aux 0.005 / 0.02 / 0.04 = 13.4774 / 7.0011 / 3.4709 match the summaries, with aux 0.02 (CE) and 0.01 (MSE) = 1.3314 / 11.0513 from MF1. Effect sizes: "0.19 on CE" (1.4028 − 1.2105 = 0.1923) and "a factor of about 3.9 on MSE" (13.4774 / 3.4709 = 3.88); lr_M "0.1045 on CE" (1.4359 − 1.3314) and "3.26 on MSE" (MF1 +3.2596) — all correct. "Not measured: aux above CE 0.08 / MSE 0.04, and lr_M at any aux other than CE 0.02 / MSE 0.01" — true (the aux check ran only at lr_M 0.02). Pointers checked: RUNS.md L361, L365–366, L375–376 are P6_smoke_ce, P6_sweep_ce/_mse, P6_aux_ce/_mse; P6_theory.md L198–202 are the five SCORED lines.
**R-H0b+: N/A** (no design estimator; the rates are swept, not estimated).
**R-H2: PASS** (no estimate stated as a theory quantity; d* not computed).
**R-H11: PASS.** 3 seeds; "a neighbour within 1 paired SE → \"preliminary\" (AF3 precedent)"; "an unsettled pair is not a tuned reference"; predictions "fact-based".
**R-H12: PASS.** MF3 / MF2 with rev 6.1's provenance; AUXGRID md5 "joins the provenance blocks"; reused cells cited by summary md5. Cost arithmetic checked: 44 × 3.116e11 ≈ 1.37e13; 18 × 3.754e11 ≈ 6.76e12; 182 × 3.116e11 ≈ 5.67e13; K_M 723 = 3.753e11 / 5.193e8.
**R-H14: PASS.** "P6 in active/ since 2026-11-29, no move"; stuck loop: no.
**R-S1: PASS.** **R-S2: PASS** (side by side, no ranking; the why question is narrowed to locating the pair).
New findings: none.

VERDICT: PASS (knowledge row). Both round-1 blocks fixed in the plan text; the R-S2 question on the aux rate stays open as R8.

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it.
QUOTE: bs_optimizer/knowledge/RUNS.md | Best at the top of the range, so the aux rate is **not settled after one repeat**
R-H0b: PARTLY_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b
ROW: PASS
SIGN gate=P6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## km2 audit of rev 7.1 (d4ff631f83d03ab74f47189bc7ed56d9): knowledge admin km2 (fork of the calibrated knowledge master), 2026-11-30
Brief: COORD term 2 (socket 1946880, checked against committed ROSTER.json fd981f1, where knowledge_admin:km2 is the active knowledge signer and km is retired 14:00). The knowledge SIGN lines above are the retired km's. This is km2's own audit of the contract as it stands (an audit, not a re-stamp), on its first item and whole row; km's lines are left unchanged.
RULES_AT: 1a605cf HEAD: bc44d8f FRAME_DIFF: read
(Frame diff 1a605cf..HEAD read: CHARTER "R is not the focus" ruling; SWARM_SETUP lines on miss routing, node-request pauses, reading run summaries in full, failure-series calibration, calibration results kept out of startup files. None bears on this contract: P6 involves no estimate of R and no scored miss.)
Contract md5 verified: md5sum bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md = d4ff631f83d03ab74f47189bc7ed56d9.

**RULINGS** (verbatim BEST_STEP.md, line numbers at 1a605cf):
- L191: "- Anything about more than one step or about the final loss." (§8, not proved). Contract L26: "R-H0a: NOT_ANSWERED. No theory sets optimizer rates; end losses are §8 (L191)"; L30 predictions "proposer, fact-based". OBEYED.
- L24: "- Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\". ..." Contract L11: "Charter §2 L23: d* is the computable reference (not computed here)". OBEYED (the bench reference d* of charter §2, not the theory's object; nothing in P6 computes or names a best step).
- L21: "- No damping value, radius or fraction as an input. ..." Not touched (the options are two constructor rates of a published optimizer). OBEYED.
- Owner "no bar" (charter §1): contract L11 "no bar, no rankings; MF2 is numbers side by side". OBEYED.

**R-H0p (whole revision): PASS.** Restated: the options are the two rates of published, unmodified Muon (muon.py 94073fa1508c12445c0ffe369281d84b, checked); the auxiliary betas (0.8, 0.95) and eps 1e-10 are the published example's values (muon.py:159), passed explicitly (bench/bso.py L447 "AUX_BETAS, AUX_EPS = (0.8, 0.95), 1e-10" and L488, checked), overriding the class default (0.9, 0.95) (muon.py:244); disclosed, not a modification. No theory object is a design option; Muon is a reference point measured side by side (L11, L22 "an unsettled pair is not a tuned reference"); end losses are fact-based (L26); divergences keep rev 6.1's classes (L4, L11). The why-question (L3) is narrowed: the contract "locates that rate pair; it does not explain why the auxiliary rate's best lies so high". No premise fault.

**R-H0b: PARTLY_MEASURED, PASS.** Searched knowledge/muon/FACTS.md (MF1 only; no MF2 or MF3 exists), knowledge/RUNS.md (P6 rows L361, L365–366, L375–376 only), $SCRATCH/hn_logs/bso_P6_muon/ (smoke_ce, sweep_ce, sweep_mse, auxcheck_ce, auxcheck_mse, replay: no other Muon grid), $SCRATCH/hn_logs/node/P6_*.log (the same five runs), held/P6/code, code_auxgrid, code_bc (code work; dryrun/ uses stub_bso.py, synthetic numbers, not measurements). Checked against the logs:
- Reuse-list md5s (L16): sweep_ce b8b07ff239c398fff6d252e13386bd5b, sweep_mse a3efecfaa2c936dba1b0a8aefc53404e, auxcheck_ce 2dc728de497ff6fdcdea72022861e024, auxcheck_mse 90e7228070fea2e2679206a69a8ecddc: all four match md5sum of the summary.txt files. The installed bench/sweepM.sh (a941ccfc…) defaults its reuse list to these same four dir@md5 pairs.
- L8 numbers: CE 1.4028 / 1.2581 / 1.2105 at aux 0.01 / 0.04 / 0.08 and MSE 13.4774 / 7.0011 / 3.4709 at aux 0.005 / 0.02 / 0.04 match auxcheck summaries; CE 1.3314 (aux 0.02) and MSE 11.0513 (aux 0.01) are MF1's sweep cells. Effect sizes: 1.4028 − 1.2105 = 0.1923 ("0.19"); 13.4774 / 3.4709 = 3.88 ("about 3.9"); lr_M 1.4359 − 1.3314 = 0.1045 and MF1 +3.2596 ("3.26"). Correct.
- Reproduction-check targets (L17): 1.2187 = CE seed 5, lr_M 0.02, aux 0.08 (auxcheck_ce summary line "lr_M 0.02     1.2187  1.2029  1.2099  mean 1.2105"); 3.5741 = MSE seed 5, aux 0.04 ("lr_M 0.02     3.5741  3.4829  3.3557  mean 3.4709"). Correct.
- "Not measured: aux above CE 0.08 / MSE 0.04, and lr_M at any aux other than CE 0.02 / MSE 0.01" (L27): true after the search above.
- The task states the label it changes (L48–49): MF1 "not a tuned Muon" → MF3 (tuned pair with grids; MF1 marked superseded), MF2 only at a settled pair. A re-measurement is not proposed: measured cells are cited, two are rerun only as a labelled reproduction check of a new code path.
- Text-only (non-blocking): L8 calls all eight values the "Aux check", but CE 1.3314 and MSE 11.0513 are the sweep's cells (MF1), not the auxcheck's; the reuse rule (L16) already cites both directories, so nothing depends on it.
**R-H0b+: N/A.** No estimator of a measured quantity; the rates are swept, and the only predicted values (L33, "fact-based") are labelled as such. The reproduction targets equal the logged values (above).
**R-H2: N/A / PASS.** No R, no theory quantity estimated; d* is not computed here.
**R-H11: PASS.** 3 seeds per cell; "a neighbour within 1 paired SE → \"preliminary\" (AF3 precedent)" (L21); "an unsettled pair is not a tuned reference" (L22); the reproduction check is seed 5 only and labelled a check of the code path, not a result.
**R-H12: PASS.** Provenance as rev 6.1 (commit, clean tree, md5s, REPRO OK, PROVENANCE UNCHANGED); AUXGRID's md5 "joins the provenance blocks" (L41); reused cells cited by summary md5 and verified by sweepM_summary.py reuse (sweepM.sh header L24–27). OUT paths: the installed sweepM.sh defaults auxgrid to bso_P6_muon/auxgrid_<L>, auxgrid_repro_<L>, auxgrid_smoke_<L> (new folders), so no cited summary.txt is rewritten. Produced facts MF3 / MF2 go to knowledge/inbox/ with that provenance (L48). (Whether sweepM.sh refuses an existing OUT folder is the code auditor's item, not checked here.)
**R-H14: PASS.** "P6 in active/ since 2026-11-29, no move (no STATUS.json history entry)" (L50); STATUS.json P6: status contract_pending_audit, no move proposed. Stuck loop: no.
**R-S1: PASS.** No mode/curvature vocabulary misuse.
**R-S2: PASS.** Numbers side by side, no ranking (L11); the why-question is narrowed to locating the pair. Bearing on knowledge R-S2 requests: R8 (why the aux rate dominates) stays REQUESTED; the contract says so (L53). R9 (active/inbox/2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md: why Muon's per-step CE differs from SOAP's, MF1 −0.0105) is touched only partly: MF3 decides whether a tuned Muon still differs from SOAP and by how much (the auxcheck summaries already print Muon minus SOAP −0.0838 and −0.1314 on CE at aux 0.04 and 0.08), but no step asks why; R9 stays REQUESTED. MF3, once filed, will change the numbers R9 cites; the knowledge fork that merges MF3 updates R9's bullet.

New findings: one text-only (L8 attribution of the two sweep cells); no blocking finding. km's round-2 verdict (PASS) is consistent with this independent check.

VERDICT: PASS (knowledge row).

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it.
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
R-H0b: PARTLY_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b
ROW: PASS
SIGN gate=P6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## km2: RUNS row for the smoke P6_agsmoke_ce (2026-11-30)

RULES_AT: 1a605cf HEAD: 8cf6562 FRAME_DIFF: read

Frame diff since 1a605cf: CHARTER +3 lines, SWARM_SETUP +7 lines; none bears on this row.
- P6_agsmoke_ce (knowledge/RUNS.md L437): smoke, not a result. K=20, CE, seed 5, lr_M 0.02, aux 0.16: end/floor 2.3332 twice (deterministic). REUSE OK of 12 cells at lr_M 0.02, K 600, whose means equal MF1's 1.4028 / 1.3314 / 1.2581 / 1.2105. REPRO OK 1.3642; commit 56ef815 at start and end, PROVENANCE UNCHANGED; script md5s recorded (sweepM.sh a941ccfc…, the new auxgrid wrapper). No contradiction with MF1; no flag.
RUNS: P6_agsmoke_ce ROW WRITTEN SIGN by=knowledge_admin:km2

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it.
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
R-H0b: PARTLY_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b
ROW: PASS
SIGN gate=P6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## km2: RUNS row for the reproduction check P6_agrepro_ce (2026-11-30)

RULES_AT: 1a605cf HEAD: 2492a14 FRAME_DIFF: read

Frame diff since 1a605cf: CHARTER +3 lines, SWARM_SETUP +7 lines; none bears on this row.
- P6_agrepro_ce (knowledge/RUNS.md L439): reproduction check of the AUXGRID path, not a new result. CE lr_M 0.02, aux 0.08, seed 5, K 600: rerun 1.2187110137761483, cited 1.2187110137761483 (auxcheck_ce/ce_s5_a1_2.json), contract 1.2187: PASS (difference 0; held-out curve identical at 60 evaluations; flops 3.11604e+11 both). REPRO OK 1.3642; PROVENANCE UNCHANGED (b7b68354 to 251cab1e, doc-only); every script md5 recorded and equal to HEAD. The MSE leg (aux 0.04, contract 3.5741) is still to run. No flag; no R-H7 stop.
RUNS: P6_agrepro_ce ROW WRITTEN SIGN by=knowledge_admin:km2

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it.
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
R-H0b: PARTLY_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b
ROW: PASS
SIGN gate=P6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## km2: RUNS rows for P6_agrepro_mse and P6_auxgrid_ce (2026-11-30)

RULES_AT: 1a605cf HEAD: 4380677 FRAME_DIFF: read

Frame diff since 1a605cf: CHARTER +3 lines, SWARM_SETUP +7 lines (2 files, 14 insertions); none bears on these rows.
- P6_agrepro_mse (knowledge/RUNS.md L440): reproduction check of the AUXGRID path, MSE leg, not a new result. lr_M 0.02, aux 0.04, seed 5, K 600: rerun 3.57410597304503, cited 3.57410597304503 (auxcheck_mse/mse_s5_a1_2.json), contract 3.5741: PASS (difference 0; held-out curve identical at 60 evaluations; flops 3.11604e+11 both). REPRO OK 1.3642; PROVENANCE UNCHANGED (HEAD 4380677 at start and end); script md5s recorded. A first start at 15:15:45 (exit 77) was a gate refusal (no SCORED line / RUNS row for P6_agrepro_ce yet) and ran nothing. No flag; no R-H7 stop.
- P6_auxgrid_ce (knowledge/RUNS.md L441): step A, CE, lr_M 0.02, 3 seeds. New cells aux 0.16 mean 1.1986 (1.2085 / 1.1881 / 1.1992) and aux 0.32 mean 1.2281 (edge extension); 12 cited cells equal to MF1/auxcheck (1.4028 / 1.3314 / 1.2581 / 1.2105). Best aux 0.16 INSIDE the range; neighbours worse at 3/3 seeds paired (0.08 +0.0119 se 0.0015; 0.32 +0.0295 se 0.0029); not preliminary. Proposer's prediction (CE best aux 0.16, 45%) held. Per step, Muon (0.02, 0.16) minus SOAP F1c: −0.1433 (se 0.0073, 3/3), not equal-flop (flops ratio 0.8303).
- FLAG (R-S2, to theory and active): the Muon−SOAP per-step CE difference moves from MF1's −0.0105 to −0.1433 at aux 0.16; R9 (active/inbox/2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md) covers the why; numbers to be updated at MF3 after step B. MF1's "not a tuned Muon" label stands until step B.
RUNS: P6_agrepro_mse P6_auxgrid_ce ROWS WRITTEN SIGN by=knowledge_admin:km2

QUOTE: bs_optimizer/knowledge/muon/FACTS.md | The auxiliary Adam rate, fixed above, moves the end loss far more than lr_M does, and the aux check did not settle it.
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
R-H0b: PARTLY_MEASURED
SIGN gate=P6 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b
ROW: PASS
SIGN gate=P6 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
