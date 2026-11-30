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
