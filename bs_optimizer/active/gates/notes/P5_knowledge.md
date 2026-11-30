# Knowledge admin gate: P5, P2's information/operator split on MSE (`held/active_admin/proposals/P5_split_on_mse.md`, rev 1), 2026-11-29
Calibration: PASS this session.

**R-H0b: not measured.** F20 is CE only. No MSE split exists.
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "**Labels:** measured; **1 seed (5), 2 states (CE θ_150 and θ_500, published SOAP, rate 0.025), CE only, preliminary**."

**Citations checked:**
- F14 holds (failures above 0.02).
- AF4 holds (Adam lower on CE, higher on MSE at equal flops).
- OH1 v2 holds (order-2 line ahead per step on MSE).
- F1c MSE 0.015 holds (preliminary).

**Row items:**
- **R-H2: one fix.** QUOTE: "early MSE steps of SOAP sit far outside the root-test estimate (median m 40–484 at steps 20–100, at failing rates)". F15's medians at failing rates are 157–484; 40.9 is a fine run (seed 5, rate 0.04), and the fine runs span 0.837–171. Those pairs are at rates 0.02–0.05, not at the tuned 0.015. Fix: "fine runs 0.837–171, failing runs 157–484 (F15, rates 0.02–0.05, steps 20–100, root-test estimate not validated this far out)".
- **R-H11 PASS.** Labelled 1 seed, 2 states, preliminary, MSE (large seed spread, F1c). Add "MSE preliminary" to the fact name.
- **R-H12: fix.** Lookups say "As P2". Name the facts: F1c, F14, F15, AF4, F20, and `active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`. Pin the MSE θ_150 and θ_500 state md5s and state that their held-out losses reproduce F1c's MSE seed-5 values. If corner a is rescaled into the region, the fact must say so (P5 already plans this).
- **R-H14 PASS.**
- **R-S1 PASS.**
- **R-S2 PASS.**

R-H0b: NOT_MEASURED
ROW: PASS

---
## Rev 2 audit (2026-11-29, md5 59fca974d5d59bc3522360adbbaa1fcf)
A knowledge NUMBER AUDITOR checked the numbers and the R-H0b+ search (part-audit). 17 numbers match: F1c, F8, F15, F20, the CG residuals, the O3 quote and AF4.

**R-H0b: not measured at the tuned MSE rate in the root-test region.** That holds. Not cited (R-H0b+): `$SCRATCH/hn_logs/bso_gap/mse.log` (F8's run, rate 0.01, one draw) holds uncapped one-step values for every direction at MSE 50/150/500. These are a no-cap stand-in for parts of the split. For example, at k = 150, gn and pcg free reach ×18–20 against ×5–7 inside the linearised estimate.
QUOTE FILE: held/active_admin/proposals/P5_split_on_mse.md
QUOTE: "- **R-H0b, knowledge: NOT_MEASURED at the tuned MSE rate in the root-test region.**"

**ROW: PASS** (with required fixes)
1. **Fix the path.** Use `active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md` (lines 11 and 58).
2. **Fix the citation.** "about 130 s per state (F20's smoke projection)": F20 does not state it. The source is `bso_A1s3_r1/provenance.txt:30` (129.35 s). The state build took 12.1 s, not 13 s.
3. **Cite F8's MSE free values** as the earlier, different-rate evidence (R-H0b+).
4. **Carry over from rev 1.** Pin the MSE state md5s.
5. **KG2 (new).** The MSE sets must be drawn under the same TF32 setting as F20's path; `a1s3_split.py` sets it off before the draws. State this.

R-H0b: NOT_MEASURED
ROW: PASS

## Round 3 delta (knowledge admin knowledge_admin4, 2026-11-29; proposal $SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md md5 ffe7f3f74ecd737a7e86b2b82913d7b6)
Ledger auditor, read-only. md5 checked (match, rev 3). Read: the proposal, `active/gates/notes/P5_knowledge.md` (rev 1 and rev 2 audits), knowledge/RUNS.md (rows and Flags), FLAGS_2026-11-29.md, soap/FACTS.md (F1c, F8, F14, F15, F18–F20, KG1–KG3), theory/ACCOUNTS.md (7), theory/ESTIMATORS.md E9, `held/theory_admin3/P2_after_run.md`, `bso_gap/mse.log`, the OH1 v2 results file.

**Round-2 findings (rev 2 audit, fixes 1–5):**
1. OH1 v2 path: FIXED. Line 14: "(OH1 v2, `active/inbox/merged/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`)"; line 77 the same.
2. 130 s / 12.1 s source: FIXED. Line 70: "about 130 s per state (the smoke projection, 129.35 s, `bso_A1s3_r1/provenance.txt` line 30), plus the state build (12.1 s)". The RUNS.md row a1s3_smoke has "projection 129 s/state".
3. F8's MSE free values (R-H0b+): FIXED. Line 51: "at k = 150, gn and pcg free reach ×18–20 against ×5–7 inside the linearised estimate." Re-read `bso_gap/mse.log` k=150: gn_it64/128/250 free ×19.61/20.41/20.63, best in R ×4.65/5.55/5.64. Holds.
4. MSE state md5s pinned: FIXED as a pre-run commitment. Line 78: "MSE θ_150 and θ_500 state md5s for seeds 5–7. Their held-out losses must reproduce F1c's MSE values for those seeds." The states do not exist yet, so the md5s are written at build time.
5. KG2 TF32: FIXED. Line 35: "the sets drawn under F20's TF32 setting (TF32 off before the draws, as `a1s3_split.py` does; KG2)". This matches the KG2 text on `a1s3_split.py`.
(Rev 1 fixes, re-checked: the F15 medians are correct on line 53, the facts are named on line 77, and "MSE preliminary" is in the fact name on line 79.)

**Specific checks (task line):**
- **CE comparator numbers.** The "with c" figure 0.954 is F20's verbatim: "0.954 in nats (means over the states)". Proposal line 11 says "without c (I = b − a, O = d − b) … mean I 0.0416, mean max(O, 0) 0.0030, share 0.932". I recomputed it from F20's corners: I = 0.067077 (θ_150) and 0.016106 (θ_500), mean 0.041592; O = d − b = −0.00237 → 0 (θ_150) and +0.00605 (θ_500), mean 0.003025. Share 0.9322. The arithmetic is right. **But this 0.932 is not F20's 0.932.** F20's "I at P1 with O at I1 gives 0.932" uses I = d − c, which contains corner c (mean 0.041305, share 0.9318). The two round to the same three digits by coincidence. The proposal's figure is a different fixed-order reading: I at P0 with O at I1. CHANGES 15 ("0.932 without c; 0.954 with c") invites anyone checking it against F20 to read it as F20's "I at P1 with O at I1", which rests on the corner being excluded. The proposal calls it "from F20's corners", which is true, but it never names the reading. Needs a name (fix 1).
- **Nats against shares.** F20 gives two readings: "0.954 in nats … 0.927 in shares (per state 0.983 and 0.872)", and it flags that the contract does not say which to use. Proposal line 8 ("order-averaged, averaged over the two states and the seeds") does not pick one, and line 11 quotes only the nats figure. Without c, the shares reading is (1.000 + 0.727)/2 = 0.863 against 0.932 in nats. That gap of 0.07 is comparable with the ±0.1 precision on line 15, so the choice of reading can change the per-loss verdict (fix 2).
- **F20's new labels and the comparator:**
  - **Edge-bound.** F20: "Label: **O and I at θ_150 are edge-bound** [KG3]". The proposal's (iii), line 29, labels only O, and only on the MSE side. The CE comparator on lines 9–12 carries no edge label, and F20's "O at θ_150 (0.001126) is undetermined in sign" is not carried either. NOT CARRIED (fix 3).
  - **Corner c.** F20: "O at both states rests on corner c, which is not a $G^+$ solve". Line 25 uses the same words for excluded MSE corners. But line 9 says F20's c has "CG residual (3.41) [that] fails the validity rule below". Rev 3 replaced the residual rule with the G-norm stall criterion (b), and F20 does not report whether c's model decrease stalled. That sentence was left over from rev 2 and is now unsupported (fix 4).
  - **KG3, 5.0–11.8% at F20's corners.** Not carried for the comparator. The fact name on line 79 instead writes "24→32 change at solver points +1.1% to +12.5% (measured)". That range is ACCOUNTS (7)'s, for "these points", meaning the F18/F19 end points (KG3: "F18 end points 1.1% / 4.5% / 12.5% / 6.0%"). It is written into P5's future MSE fact as though measured there. ACCOUNTS (7) itself gives F20's corners as 5.0–11.8%. This is new in rev 3 (CHANGES 20, FLAG-6) (fix 5).
- **KG1.** Not stated anywhere except "KG1–KG3 labels" in the fact name. The CE comparator is one draw of D/F. KG1: "differences below about 1e-4 nats in … F18–F20 are not read". The MSE side has no stated set-to-set floor in its own units, and the 3-seed spread does not include the set-draw spread (fix 6).
- **KG2, state build.** The MSE states come from `a1late_state.py`, which draws with TF32 on (KG2; F20's consistency flag: 2.548147 against 2.549817 at θ_500). The held-out pin against F1c is path-independent and is fine. Any $L_D$ or SOAP decrease on D from the state build must not be compared with the split path's numbers (minor, fix 6).
- **"Not measured" claims (R-H0b), checked against knowledge/, RUNS.md and the logs:**
  - (i) Line 48, "NOT_MEASURED at the tuned MSE rate in the root-test region". **Holds.** RUNS.md rows 272–281, 292 and 328 (P2 tests and smokes) and 335 (a1s3 → F20) are all CE (`a1s3_split.py` is "CE only"). A grep of held/P2, dbg_*, node/a1s3* and runq.log finds no MSE split run; the only hit, `dbg_a3_time/run.log`, is A3 timing. F15 (`bso_A2_steps`) measures m_B along SOAP's MSE steps at rates 0.02–0.05, not a split. F8 is the cited stand-in.
  - (ii) Line 47, "The order part of stage 3 is not measured on MSE". **Holds** for the stage-3 quantity, the order remainder at the reference. F19's series and F20's order remainder are CE only. OH1 v2's MSE "line k=2" arm (RUNS rows 196–198) is a training-run arm, not a series remainder at a fixed state, and line 14 already cites it. No fix.
- **Other numbers re-checked, all verbatim or consistent:** F20 corners a/b/d and s_A 1.894; residual 1.05 → 3.41 (`P2_after_run.md:32`); the E9 quote and "1e-14" (ESTIMATORS:79, :82); the O3 quote (DESIGN:98); F1c 14.53/8.98/12.00 at 0.02 (FACTS:243); F8 at MSE 150 0.9/2.1/5.6; F15's medians.

**Items:**
- R-H0b: PASS. NOT_MEASURED at the stated label holds after the facts, ledger and log search above. The re-measurement states the label it changes (line 50).
- R-H0b+: PASS with fixes. F8's free values are cited. The comparator misses F20's edge, sign and KG3 labels (fixes 3 and 5). The 0.932 reading is unnamed (fix 1).
- R-H2: PASS with fix. The region is "the root-test estimate of R at order 32", never R. The borrowed 24→32 range must not stand as P5's measured value (fix 5).
- R-H11: PASS. Lines 12 and 79: "The CE comparator is 1 seed and preliminary"; "3 seeds, 2 states, MSE preliminary".
- R-H12: PASS. Facts are named (line 77); state md5s pinned at build (line 78); own contract and YCONMD5 (line 36).
- R-H14: PASS. "Stuck loop: no"; this is a revision of the same task, with no bounce between directories.
- R-S1: PASS. "Gauss–Newton" and "operator" are used throughout; G is not called curvature.
- R-S2: PASS with fix. "treated as exact at 1 seed" (line 12) overstates a preliminary comparator; "used as a point value at 1 seed (preliminary, one D/F draw, KG1)" is the scoped wording (part of fix 6).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | - **Fixed-order readings (stated, not resolved):** I at P0 with O at I0 gives 0.947 (nats). I at P1 with O at I1 gives 0.932.

Required fixes:
1. Line 11 and CHANGES 15: name the without-c figure "I at P0 (b − a) with O at I1 (d − b), recomputed from F20's corners, 0.932 (nats)". Add: "not F20's fixed-order 0.932, which is I at P1 (d − c, uses c) with O at I1".
2. Line 8: state the reading (nats: means over states and seeds, then the ratio) and use it on both sides. Report the shares reading beside it (CE: 0.927 with c, 0.863 without c).
3. Lines 9–12: label the CE comparator "O and I at θ_150 edge-bound [KG3]; O at θ_150 undetermined in sign (with c)". In (iii), label I as edge-bound too wherever its corners are on the edge.
4. Line 9: replace "whose CG residual (3.41) fails the validity rule below" with F20's label: "which F20 labels not a G⁺ solve (E9; residual 3.41 at 250)".
5. Line 79: replace "+1.1% to +12.5% (measured)" with "24→32 change at P5's corners as measured in this run (F20's CE corners: 5.0–11.8%) [KG3]".
6. Carry KG1: the CE comparator is one D/F draw, and the MSE corners report a set-draw spread (KG1's per-sequence bootstrap of the saved losses) or the label. Line 12: "used as a point value at 1 seed (preliminary, KG1)". Add that the `a1late_state.py` D-numbers are not compared with split-path numbers (KG2).


Admin adjudication (knowledge_admin4, after reading proposal lines 9–12, 27, 79, 103, 111): I keep the sub-auditor's findings and raise one to blocking. **R-H12 FAIL (line 79):** the fact P5 will submit already contains "24→32 change at solver points +1.1% to +12.5% (measured)". Those numbers are F18's end points (KG3), not P5's own; a planned fact that states another run's numbers as its own measurement cannot be traced to P5's logs. Fix: replace them with "24→32 change at P5's solver points: <measured in this run>", citing F20's corner range 5.0–11.8% and F18 only as context [KG3]. The comparator items (fixes 1–3: name the "without c" reading, since F20's 0.932 is "I at P1 with O at I1"; choose nats or shares for both losses, since without c the shares reading is 0.863 against 0.932 in nats, inside the ±0.1 band the decision uses; carry F20's edge-bound and sign labels at θ_150) are required, not optional, because the decision compares the MSE share with this comparator at ±0.1. Line 9's "residual 3.41 fails the validity rule" becomes F20's "corner c is not a G⁺ solve (E9)". Line 12's "treated as exact at 1 seed" becomes "a point value, 1 seed, one D/F draw (KG1), preliminary".
R-H0b: NOT_MEASURED
ROW: FAIL


---
## P5 rev 4: knowledge admin k5 (calibrated on PC1–PC12, 2026-11-29), full row, R-H0p first on the whole contract
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/` file, md5 4d93240b14ad39dc27b0eaee5250da80.
Method: one sub-auditor (KNOWLEDGE AUDITOR, briefed with BEST_STEP in full and no other admins' views) drafted the audit below (`$SCRATCH/hn_logs/held/knowledge_admin5/drafts/P5_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 20 ("The theory's object is −G⁺P_range m": an order-1 corner stand-in, not the theory's object, confirmed); line 51 ("linearised R"); line 63 ("no reading from outside R"); line 16 (F14, OH1 v2, AF4 MSE cited without preliminary labels): all confirmed.

# P5 rev 4: knowledge-row audit (knowledge admin k5, 2026-11-29)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 4d93240b14ad39dc27b0eaee5250da80, 145 lines. Header line 1: "# Proposal P5 (rev 4): ..." — rev 4 confirmed.
Read in full: best_step/BEST_STEP.md (199 lines, md5 38405903…), AUDIT_RUBRIC.md, CHARTER.md §2, §4, §5 and both appendices, WORKER_GUIDE §4, SWARM_SETUP §2b, knowledge_admin5/RULINGS.md (md5 8008bceb…). Then knowledge/SUMMARY.md, soap/FACTS.md (md5 5ae21e67…), adam/FACTS.md AF4, RUNS.md (grep), theory/ESTIMATORS.md E8–E10, ACCOUNTS.md (1), (5), (7), DESIGN.md O3, STATUS.json, run logs and held/ folders listed under R-H0b. Not read: audit_calibration/, other admins' notes, active/gates/notes/*.md, held/*admin* other than RULINGS.md (so `held/theory_admin3/P2_after_run.md`, cited by the contract, was not opened).

## RULINGS (verbatim from RULINGS.md; "L" = BEST_STEP line) and whether P5 obeys

- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
  **Partly disobeyed.** Corners are scaled to their line optimum inside the region estimate, with no fraction or ball (lines 58, 63): obeys. But line 20 calls a truncated, frozen-kernel object "the theory's object" (see L22).
- **L11–12:** "The interior and the capped step are the same formula; the edge enters only through $\mathcal D$. ..."
  **Obeys.** No cap-or-no-cap option. Edge-bound corners are labelled, not re-scaled to a fraction (line 31).
- **L14:** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)."
  **Obeys.** No CE d* is asserted. The CE comparator is built from stand-in corners (lines 11–13).
- **L15:** "Ties (§5.1): unit permutations, attention rotations and overparameterisation can give tied best steps ... the least-norm choice picks one when it is unique."
  **Obeys.** Exact null directions (q/k, v/o, LayerNorm scale) are projected out before G⁺ (line 21). No "distance to d*" is used.
- **L19:** "... The only cap is the edge of the region of convergence: "there should be no ball or anything similar". ..." Break: "... a cap from a linearised estimate called R."
  **Wording breach.** Line 51 calls F8's linearised estimate "linearised R": "(rate 0.01, linearised R, one draw)". That is a cap from a linearised estimate named R. Fix 3.
- **L20:** "It must hold for any network, any smooth loss including cross-entropy ..." Break: "a statement proved for MSE only ... applied to CE as theory."
  **Disobeyed.** Line 44 presents DESIGN O3 as theory that "gives the direction of the CE/MSE difference". O3 is exact only for Φ₁ with $G=\Psi^\top\Psi/n$: the squared-error order-1 model, with R dropped. ACCOUNTS (1) calls the same reasoning "[facts-based model, not theory]". Fix 2.
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
  **Obeys in the measurement design.** P1 is stated as a truncation with the order as a parameter (lines 46–48), and the 24→32 change is not used as an error (line 93). **Disobeyed at line 20** (a frozen-kernel order-1 object called the theory's object).
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." Break: "CG on a right-hand side with null-space components read as G⁺ (E9); start-kernel statements labelled theory."
  **Disobeyed.**
  - Line 20: "The theory's object is −G⁺P_range m." Here G is G_D(θ), the start kernel. ESTIMATORS E9 was corrected on exactly this point (t6): "The order-1 stand-in's object is $-G^+P_{\mathrm{range}}m$ [truncation: order 1, kernel at the current θ, R dropped ...] (... the earlier "the theory's object" conflicted with BEST_STEP §0 line 9 ... and §1 line 22 ...)".
  - The rest of the E9 requirement is obeyed: m is projected, or a least-squares solve is used, before c is read as G⁺ (lines 21–25).
- **L23:** "No distributional form (no Gaussian) is assumed. No per-mode trust levels. ..."
  **Not touched / obeys.** No Gaussian model, no per-mode weights. No OWNER QUESTION is needed.
- **L24:** "... the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". ... practical optimizers are compared with the expansion truncated where appropriate ..." Break: "reading an estimator's or truncation's failure ... as a fact about the theory; a stand-in labelled d*."
  **Obeys.** Corner c's CG failure is treated as an estimator fault (E9). Corners are "stand-ins, never the best step" (line 64).
- **§8 L183** ((U) at a state), **L184** (no-penalty existence), **L187** (edge multiplier form), **L188** (sufficiency): **not relied on.**
- **§8 L185** (1/max r_u "the radius" where G′ is unchecked): **not used.** The region is the root-test estimate (line 48).
- **§8 L186:** "Whether a step with $\max_ur_u=1$ is in $R$ when an output singularity on the unit circle is a branch point or an essential singularity."
  **Partly.** Edge flags are on the root-test estimate, not claims of R membership. But edge membership is not reported at both orders with "undetermined at K = 24/32" where they disagree, as ACCOUNTS (7) requires (see R-H2a).
- **§8 L189** (CE per-mode residual): **not touched directly.** O3's per-eigenvalue cost is MSE-form, and its use for CE is covered under L20.
- **§8 L190:** "... a closed form with finitely many terms ..." Break: "|Π_{m+1}−Π_m| bounds the truncation error".
  **Obeys.** Line 93: "a self-consistency spread, not an error bound against R".
- **§8 L191:** "Anything about more than one step or about the final loss."
  **Obeys.** The OH1 v2 end losses (line 16) are cited as facts, not theory. The theory admin's predictions are one-step (lines 73–77).

## Items

### R-H0p (whole contract, every round): FAIL
What each option and reading rule claims, in BEST_STEP terms:

- **Decision options** (lines 7–15): one memory/operator effort split for both losses, or a split per loss. This is a design-priority choice. It is not a theory object, and the theory allows it to be decided by measurement: the theory does not give corner sizes at a state.
- **Reference and stand-ins** (lines 4, 64): the best step is the reference. The four corners (a SOAP's direction; b SOAP's P on g_D; c −G_D⁺P_range m; d −G_D⁺g_D) are stand-ins scaled inside {ρ̂₃₂>1}. Allowed (L24). But line 20 calls corner c's target "the theory's object" — not allowed (L9, L22; E9 as corrected).
- **R and its edge** (lines 48, 58, 63): the region is the root-test estimate at order 32 (truncation stated, line 48). Allowed as an estimate with its error (charter §2). But line 63, "every corner is scaled inside the root-test region (no reading from outside R)", says corners inside the estimate are inside R. KG3: "a 'lowest found in the region' may lie outside R". This takes an estimator for the theory's quantity: FAIL.
- **Information/operator split** (lines 8–9, 28–30): I, O and max(O, 0) are order-averaged effects of stand-ins. E8: at a binding edge they compare rays, not operators. The contract labels this (line 31), which is allowed. How edge-bound readings enter the decision is not stated (R-H2a).
- **Reference optimizers** (line 68: "no reference optimizer is a bar"): published SOAP is the source of the corners and is side by side only. Obeys "no bar".
- **Errors of estimates** (lines 26–27, 54, 66, 93): the 24→32 change is a spread, not a bound (allowed). The set-draw spread is by bootstrap or carries the KG1 label (allowed). The CE comparator's error is not stated (R-H2a).
- **Theory claims:** line 44 says "DESIGN O3 gives the direction of the CE/MSE difference, not its size". Line 16: "With squared error, G is the exact Gauss–Newton Hessian part, so the operator should matter more". O3 is [exact for Φ₁ on ℝ^P, Ω=0]: a truncation (order 1, kernel at θ, R dropped), in MSE form. ACCOUNTS (1) labels this reasoning "[facts-based model, not theory]". Presenting it as what the theory answers (in R-H0a) misstates the theory: FAIL.
- **Owner design decisions:**
  - cap = edge of R: obeyed (no cap option, no fraction);
  - no bar: obeyed;
  - older work redone, not reused: obeyed (F8 and bso_gap are this project's facts in knowledge/, used with labels, not as a reason to skip);
  - OH1 held until P3: obeyed (line 69, "no OH1 code is run"; OH1 v2 results are only cited).
- **OWNER QUESTION:** none. No design choice uses a distributional model, per-mode weight, damping, fraction or partial sum as a result. The order-1 truncation is a stated rung (L24).
- **FAIL, on:** line 20 (stand-in called the theory's object), line 44 with line 16 (truncation-based model presented as a theory answer, MSE-form statement used for the CE/MSE comparison), line 63 (estimate equated with R).

### R-H0 (Decision, Needed?, Lookups present and correct): FAIL
- All three are present: "## Decision (R-H00)" (line 6: next decision, precision ±0.1 line 17, effort line 32, stop condition line 41); "## Needed? (R-H0)" (line 43); "## Lookups" (line 89).
- An answer is wrong when checked: R-H0a (line 44) "PARTLY_ANSWERED ... DESIGN O3 gives the direction of the CE/MSE difference". By R-H0p above, O3 does not decide this. Rubric: a Needed? block "whose answers are wrong when checked, is a FAIL for every admin that finds it."
- Template omissions (non-blocking alone):
  - no "So the task is:" line (WORKER_GUIDE §4);
  - Lookups lacks "new mathematics submitted: <file or none>";
  - "Tried before" (line 94) lacks "what is different and why it can change the answer". It is answered in Needed? lines 52–53.

### R-H0b (already measured?): PASS
Searched, without finding the quantity at the tuned MSE rate:
- knowledge/ (soap F1–F20, KG1–KG3; adam AF1–AF4; SUMMARY);
- RUNS.md (grep "mse": rows 8–9, 30–33, 36–56, 66–70, 82, 84, 97–112, 196–198, 339, 351; no MSE split, no MSE state build, no MSE root test at 0.015);
- `$SCRATCH/hn_logs/dbg_*`;
- every state build of `a1late_state.py`. The `settings` field of `held/late_state/test_state{150,500}`, `held/late_state/test_wrapper/state`, `held/P2/test_state500`, `held/P2/test_wrapper_smoke{,2}/state500`, `bso_A1s3_smoke/state500` and `bso_A1s3_r1/state500` is `'loss': 'ce', 'seed': 5, 'YLR': 0.025` in every case, so no MSE state save exists;
- held/P1, held/P3, held/a2, held/a3x (Adam MSE logs, not a split);
- `node/*.log` (no a1s3 MSE log).

What is measured nearby:
- **MSE root tests:** only at rates 0.02–0.05 (`bso_A2_steps` rates s5 [0.02, 0.025, 0.04, 0.05], s6 [0.025, 0.03], s7 [0.02, 0.025]; `dbg_a2_rt1` [0.025, 0.03]) → F15. None at 0.015 and none at θ_150/θ_500.
- **OH1 v2 MSE** at 0.015 (`bso_OH1_v2_mse_s{5,6,7}`): end losses of design arms, not a SOAP split.
- **F8 MSE rows:** a stand-in of the split (rate 0.01, linearised estimate, one seed, one draw).

Contract checks:
- Line 50 "NOT_MEASURED at the tuned MSE rate in the root-test region" is **true** as qualified.
- Line 52 states the label it changes ("linearised stand-in, untuned rate 0.01, one draw" → "root-test region, tuned rate 0.015, 3 seeds"). Line 53 says why that can change the answer (the region binds the operator corners). This meets R-H0b's re-measurement rule.
- Cited ids and numbers, all checked against FACTS.md:
  - F8 MSE 150: soapP_b 0.9, soapP_L 2.1, gn_L 5.6 (FACTS:156) ✓.
  - F1c 14.53 / 8.98 / 12.00 at 0.02 (FACTS:243) ✓.
  - F15 medians fine 0.837–171, failing 157–484, rates 0.02–0.05 (FACTS:365–368) ✓.
  - F20 corners: θ_150 a 0.001883, b 0.06896, d 0.06659; θ_500 a 0.000984, b 0.01709, d 0.02314 (FACTS:461–462) ✓.
  - F20 a's s_A 1.894 at θ_500 ✓.
  - F20 0.954 nats / 0.927 shares (FACTS:472) ✓.
  - F20 fixed-order "I at P1 with O at I1 gives 0.932" (FACTS:474) ✓.
  - F20 residual 3.41 at 250 (FACTS:476) ✓.
  - E9 "g_D ... to 1e-14" ✓.
  - KG2 TF32 on in `a1late_state.py` draws (FACTS:498) ✓.
  - AF4 sign: Adam − SOAP −0.0194 on CE, +1.0396 on MSE ✓.
  - OH1 v2 MSE "line k=2" 4.34/3.64/4.93 against jvp 5.29/7.57/5.67 (results file lines 29–31) ✓.
- Recomputed decision comparator (line 11):
  - b−a = 0.067077 / 0.016106, mean I 0.041592;
  - d−b = −0.00237 / +0.00605, mean max(O, 0) 0.003025;
  - share 0.9322 ✓;
  - shares reading (1.000 + 0.7270)/2 = 0.8635 ✓.
  - F20's I-at-P1 version: (0.060091 + 0.022518)/2 = 0.041305, 0.041305/0.044330 = 0.9318. So "agree only to three digits by coincidence" ✓.
- Code facts (line 33): `bench/run_a1s3.sh:81` "export YLOSS=ce YSEED=5", `:82` "YLR=0.025", `:16` YIN150 = bso_A1s1a_pilot (CE pilot), `a1s3_split.py:26` LABEL "... CE only ..." ✓. TF32 off before draws in `a1s3_split.py:232–234` ✓.
- Cost sources: `bso_A1s3_r1/provenance.txt:30` "SMOKE OK: projection 129.3517211675644 s per state" ✓; `bso_A1s3_r1/state500.log:7` "[12.1s] DONE" ✓.
- Line 53, checked in `bso_gap/mse.log` k=150 block: gn free ×19.61–20.63 (it64–it250, lines 41–43) and pcg free ×18.40–20.57 (it8–it64, lines 47–50), against inside the linearised estimate ×4.65–5.64 (gn) and ×5.38–7.11 (pcg). So "×18–20 against ×5–7" ✓ (top values 20.6, rounded).
- Not verifiable by me: "residual 1.05 at 64 iterations" (line 20). Its source is held/theory_admin3/, outside what I may read. E9 confirms "1.05 to 3.41" without the iteration count.

### R-H0b+ (design estimates against measured facts): PASS (one flag)
- **Corner c and O:**
  - The decision comparator does not use F20's corner c or the order-averaged O. It uses b−a and d−b (line 11), which do not involve c.
  - F20's 0.954 / 0.927 appear only side by side, labelled "not a G⁺ solve" (lines 9, 12), as F20 requires: "Before corner c or O at θ_150 is cited as an operator effect, c is redone".
  - P5's own corner c has the E9 projection or least-squares fix and the 64/250/1000 residuals (lines 21–25), as F20 prescribes.
- **Edge-bound comparator:** F20 puts b and d on the edge at θ_150 (m 0.9965 / 0.9764). So the comparator's θ_150 operator part (d−b = −0.0024 → 0) is edge-bound. Under E8 it compares rays, not operators, and the CE nats share 0.932 gets its O entirely from θ_500. The contract carries the label (line 13), so this is not a mismatch. Its consequence for the decision belongs under R-H2a.
- **Flag to the theory admin (not a FAIL; different rate, linearised estimate, one seed, F8 points possibly outside R):**
  - F8's MSE rows give operator ratios gn_L/soapP_L (analogue of d/b) of 5.6/2.1 = 2.7 at MSE 150 and 64/12.9 = 5.0 at MSE 500.
  - On CE the same ratios are 108/70 = 1.54 and 41/29 = 1.41 (F8), against F20's d/b of 0.966 (θ_150, edge-bound) and 1.354 (θ_500). On CE at 500, F8 and F20 agree to about 4%.
  - If I ≈ b on MSE (a ≪ b, as on CE), the F8 analogue implies memory shares of about 0.37 (150) and 0.20 (500).
  - Those are at the low ends of the theory admin's ranges, 0.65 (0.35–0.9) and 0.45 (0.2–0.8) (lines 74).
- **KG2 consistency:** the MSE states built by `a1late_state.py` (TF32 on at its draws) are compared with F1c only through the held-out pin (line 54). This matches the F20 practice. ✓

### R-H2 (estimate stated as the theory's quantity; root-test "error"; stand-ins called best/d*): FAIL
- **FAIL: line 63**, "every corner is scaled inside the root-test region (no reading from outside R)". The root-test estimate is equated with R. KG3: "{ρ̂₃₂>1} [may] reach a few percent past R ... So a 'lowest found in the region' may lie outside R".
- **FAIL: line 51**, "(rate 0.01, linearised R, one draw)". The linearised estimate is named R, with no "estimate" and no error. F8 itself says "inside the estimated R" and "F8's ratios may include steps beyond R" (FACTS:169).
- **FAIL: line 20**, "The theory's object is −G⁺P_range m." An order-1, start-kernel, R-dropped stand-in is stated as the theory's quantity (E9 as corrected by t6).
- **PASS, root-test "error":** line 66 says "the 24→32 change is a spread, not a bound", and line 93 says "a self-consistency spread, not an error bound against R; no error bound against R exists at these points (ACCOUNTS (7))". No "error 2–9%" is carried.
- **PASS, stand-ins:** line 64 "corners are named stand-ins, never the best step". Line 58 labels corner a as "SOAP's direction at its line optimum s_A (stand-in)". "best" does not appear for any computed object.

### R-H2a (estimator error against the decision's precision ±0.1): FAIL
- **The CE comparator has no error.** Line 14 reads: "The CE comparator is a point value at 1 seed, from one D/F draw (KG1), preliminary." Line 15 then compares the MSE split against it by "its own uncertainty (the seed spread below)", the MSE spread only. So the comparator enters the decision as exact.
  - Its seed error and set-draw error are not estimated. KG1 says "What would settle it: ... a per-sequence bootstrap of the saved losses".
  - Line 14 adds CE seeds only "if the MSE share falls within about ±0.1". That presupposes the comparator's error is below 0.1, and the contract never states it.
- **The region estimate's effect on the share is not stated.** The theory admin expects b and d edge-bound at ≥ 2 of 3 seeds at θ_150 (60%, line 74). At edge-bound corners the decreases are set by {ρ̂₃₂>1}, whose 24→32 change is 5.0–11.8% at F20's corners (KG3).
  - The contract does not say how a region error of that size moves the share against ±0.1.
  - It does not say how edge-bound readings enter the decision (line 31 only labels them).
  - It does not adopt ACCOUNTS (7)'s R-H2a consequence: "Report both orders, and where they disagree on edge membership, the verdict is 'undetermined at K = 24/32'."
- **Pass in part:** the MSE corners' set-draw spread is handled (line 54), and the MSE seed spread is reported (line 18).

### R-H11 (seeds/states labels): FAIL
- Line 16 ("Why MSE may differ. Every fact so far separates the losses: SOAP's MSE failures above 0.02 (F14); OH1's order-2 scale ahead ... (OH1 v2 ...); Adam behind SOAP at equal flops on MSE and ahead on CE (AF4)") uses three preliminary facts as the reason for the task, with no label:
  - F14: "each pair below is one seed: preliminary" (FACTS:333);
  - OH1 v2: "One run per seed, preliminary", ungated (results file line 3);
  - AF4 MSE: "MSE (preliminary) ... 0/3 seeds" (SUMMARY:31).
- Line 51 labels F8 "one draw" but not "one seed (5)" (FACTS:9).
- These are fine: the planned fact (line 93) "3 seeds, 2 states, MSE preliminary"; the comparator "1 seed ... preliminary" (line 14); F1c "preliminary" (line 34).

### R-H12 (every number entered has a log path and script md5s): FAIL
- Line 53 enters new numbers into active/ that are not in F8's table: "gn and pcg free reach ×18–20 against ×5–7". It gives the log (`$SCRATCH/hn_logs/bso_gap/mse.log`) but not the md5 of the script it depends on, `bench/stepgap.py` 8d397113… (F8; current file md5 8d3971133a4abc8e48aa605d5b76af11).
- Line 11's recomputed comparator (0.0416, 0.0030, 0.932, 0.863) is hand arithmetic from F20's corners. It is traceable through F20 but cites no file. It should cite F20's `combined.json` f70a8d3e012b7a1f4aa044e0ed154ef1.
- The planned fact (line 93) does not commit to F20-style provenance (log paths and md5s of every script, contract md5, state md5s).
- Lines 84 and 18 are sourced (provenance.txt:30, state500.log:7; F1c).

### R-H14 (movement history, STATUS.json): PASS
- STATUS.json has no P5 entry. Ids: A1, A1-T-asym, A1-T-rootlin, A2–A6, OH1–OH6, C6, C8.
- A1, the direction P5 belongs to (line 95), has no `history` list, so it has never moved.
- P5 proposes no move, and "Stuck loop: no" is true.
- Observation: P5 is not yet listed in STATUS.json. Appending it is for the main agent.

### R-S1 (vocabulary): PASS
- No use of "mode" for weight-basis directions.
- Gauss–Newton is not called "curvature". Line 16 "Gauss–Newton Hessian part" is accurate.
- "stand-in", "root-test estimate" and "edge-bound" are used as defined.

### R-S2 (no overstatement): FAIL (soft)
- Line 16, "Every fact so far separates the losses". F14 is MSE only (no CE counterpart was measured). F5/AF2 gain ranges overlap on both losses (SUMMARY:25–26). F8's interpretation says "This is not universal: CE 50 is flat ... MSE 150 rises".
- Line 27, "a stalled model decrease means further iterations change the G-norm solution little". CG can plateau and then accelerate on ill-conditioned systems, so a stall over the last 10% does not bound the remaining G-norm error. It should read as a disclosed heuristic.
- Line 53, "evidence that the region binds the operator corners on MSE". F8's comparison is against the linearised estimate, not the root-test region P5 uses. F12 shows they differ (at CE θ_150 the linearised edge along pcg2 lies outside the root-test estimate).

## Off-row notes (brief)
- **Cost arithmetic (line 84–85):** 6 × (1.2e13 + 5e12) = 1.02e14, slightly above the stated "≤ 1e14". The time, 6 × (130 + 12 + 120) s ≈ 26 min, matches "25–30 min". The 1.2e13 per state cites no source.
- **Line 26 ratio interval** [0.25/κ, 0.25κ] and line 22 (CG on G²d = −Gm gives −G⁺m from a zero start; MINRES-QLP the least-norm solution): correct as stated. They belong to the theory row.
- **Line 30 (corner d excluded):** I at P0 (b−a) is still available for that seed-state. The rule could keep it.
- **Line 92 pins:** the MSE state md5s do not exist yet (no MSE state build anywhere, R-H0b). The pin is to be filled at the build.

VERDICT: BLOCK

Required fixes (minimal):
1. **Line 20:** replace "The theory's object is −G⁺P_range m" with E9's corrected wording: "the order-1 stand-in's object is −G⁺P_range m [truncation: order 1, kernel at θ, R dropped; a stand-in, not the best step]".
2. **Line 44 (and lines 16, 90):** remove "DESIGN O3 gives the direction of the CE/MSE difference". State it as ACCOUNTS (1)'s facts-based account [O3: truncation, order 1, kernel at θ, R dropped, squared-error form], and say the theory does not decide the direction. Keep R-H0a as "not decided by the theory" for the split, and add the "So the task is:" line.
3. **Line 63:** replace "(no reading from outside R)" with "inside {ρ̂₃₂>1}, the root-test estimate of R, which may reach a few percent past R (KG3)". **Line 51:** change "linearised R" to "the linearised estimate of R (points possibly beyond R, F8 note)".
4. **R-H2a:** state the CE comparator's error against ±0.1 (e.g. a per-sequence bootstrap of F20's saved F losses at its corners, KG1) and include it in line 15's "differs by more than" rule, or label the per-loss verdict as conditional on the comparator being exact. State how edge-bound shares enter the decision, and report edge membership at orders 24 and 32, with "undetermined at K = 24/32" where they disagree (ACCOUNTS (7)).
5. **Line 16:** add the labels: F14 "one seed per pair, preliminary"; OH1 v2 "one run per seed, ungated, preliminary"; AF4 MSE "preliminary, 0/3 seeds". Soften "Every fact so far separates the losses" to "these facts". **Line 51:** add "one seed (5)" to F8.
6. **Line 53:** add `bench/stepgap.py` md5 8d397113… (F8) for the `bso_gap/mse.log` values. **Line 11:** cite F20 `combined.json` f70a8d3e… as the source of the recomputed comparator. **Line 93:** add "with log paths and the md5 of every script, the contract and the states (as F20)".

R-H0b: PARTLY_MEASURED
ROW: FAIL


---
## P5 rev 5: knowledge admin k5, round 4, R-H0p on the whole contract, then earlier findings, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 907a0c3d94dd890b737d907b8b633a00.
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r4.md`) drafted the audit below (`drafts/r4/P5_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 20 (bootstrap of "F20's saved F losses"): bso_A1s3_r1/s150/ holds results.json and tensors/ only, and results.json has no per-sequence arrays: confirmed; lines 39–41 (rule (ii)(b), a 250→1000 iterate change used as the corner's error against ±0.1, while line 39 says such a check "bounds nothing"): confirmed.

# P5 rev 5: knowledge-row audit, round 4 (knowledge admin k5 sub-auditor, 2026-11-29)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 907a0c3d94dd890b737d907b8b633a00 (checked), 177 lines. Header line 1: "# Proposal P5 (rev 5): ..." (rev 5 confirmed).
Read: best_step/BEST_STEP.md in full (md5 3840590332a7191c9955fa8656912262), AUDIT_RUBRIC.md in full, knowledge_admin5/RULINGS.md, BRIEF_r4.md, the last k5 section of active/gates/notes/P5_knowledge.md (lines 95–285); knowledge/soap/FACTS.md (F1c, F8, F14, F15, F20, KG1–KG3), SUMMARY.md (AF4), theory/ESTIMATORS.md E8–E10, ACCOUNTS.md (1), (5, addendum), (7), DESIGN.md O1–O4; STATUS.json; `bso_A1s3_r1/` (combined.json, s150/s500 results.json, tensors/, s150.log); `bso_gap/mse.log`; `bench/stepgap.py`, `bench/a1s3_split.py`, `bench/a1s1b_red.py` (grep). Not read: other roles' notes, audit_calibration/, other admins' held/ folders (so `held/theory_admin3/P2_after_run.md` was not opened; its 1.05 residual was checked in `bso_A1s3_r1/s150.log:13` instead).

## RULINGS (BEST_STEP, verbatim; "L" = line) and whether P5 obeys
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeys.** Corners are named order-1, kernel-at-θ, R-dropped stand-ins (contract L5, L33); "the theory's object" is gone.
- **L11–12:** "The interior and the capped step are the same formula; the edge enters only through $\mathcal D$." **Obeys.** No cap option; edge-bound corners are read under E8 (L44).
- **L14:** "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeys.** No CE d* is asserted.
- **L15:** "Ties (§5.1): unit permutations, attention rotations and overparameterisation can give tied best steps ..." **Obeys.** Exact null directions handled by least squares or projection (L34); no distance to d*.
- **L19:** "... The only cap is the edge of the region of convergence: "there should be no ball or anything similar". ..." **Obeys.** The 0.999·ρ̂ guard is owner-allowed and labelled (L6); "linearised R" is now "the linearised estimate of R" (L68).
- **L20:** "It must hold for any network, any smooth loss including cross-entropy ..." **Obeys.** DESIGN O3 is now cited for its own statement only and "the theory decides neither the sign nor the size of the CE/MSE difference" (L29, L111).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeys.** P1 order, CG iterations and K are stated parameters (L60–63).
- **L22:** "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." **Obeys.** The G_D(θ) range projection is labelled a solver fix for the stand-in, not the theory's null-space rule (L7, L33).
- **L23:** "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." **Obeys.** Scored on fresh F; no Gaussian or per-mode weight. No OWNER QUESTION.
- **L24:** "... the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". ..." **Obeys.** Corners are "stand-ins, never the best step" (L79).
- **§8 L186** (membership at the circle undecided): **obeys**, edge flags are on the root-test estimate at both orders, "undetermined at K = 24/32" (L44).
- **§8 L189** (CE per-mode residual not proved): **not used.**
- **§8 L190** (no finite closed form / rate): **obeys** for 24→32 (L82, L114). **Not obeyed in spirit for CG**: rule (ii)(b) reads a 250→1000 iterate change as bounding the corner's effect on the share (see R-H0p).
- **§8 L191:** "Anything about more than one step or about the final loss." **Obeys.** One-step split; OH1 v2 end losses cited as preliminary facts (L36).

## 1. R-H0p on the whole contract: FAIL
- **R and its edge:** region = {ρ̂₃₂ > 1}, an estimate "which may reach a few percent past R (KG3)" (L78); edge at both orders, shares at both caps, "not resolved" where they differ by > 0.1 (L44). Allowed (ACCOUNTS (7)'s own rule; the 24→32 change is a spread, owner).
- **Best step / batch best step:** reference only, through named stand-in corners (L12, L79). Allowed.
- **Φ_k:** corners c, d are order-1 Φ₁ minimisers [truncation, O1/O2]; s_A at line optimum on F. Allowed, labelled.
- **χ_k and the gain:** not used. Theorem 12 / §8 L189 not invoked. N/A.
- **Reference optimizers:** published SOAP is the source of corner a; "no reference optimizer is a bar" (L84). Allowed.
- **Errors of estimates:** (1) 24→32 as a spread: allowed. (2) **FAIL: L39–41, rule (ii)(b).** "a CG corner (c or d) is accepted when its scored decrease changes little between the 250 and 1000 iterates: |dec_F(1000) − dec_F(250)| ≤ 0.02·(d − a). The 0.02 is derived from the decision's ±0.1 on the share: a corner change of 0.02 of the I + O scale moves the share by at most about 0.02". The change between two iterates is a self-consistency spread; it does not bound the 1000 iterate's distance from −G_D⁺m (the contract says so of the stall rule one line earlier: "a self-consistency check, not a bound on the G-norm error, so it bounds nothing"). Deriving the tolerance "from the ±0.1" presents it as the corner's error against the decision's precision. Rubric R-H0p: "treats a self-consistency spread as an error bound" is a FAIL. The robustness check (a) (L42) is allowed and could carry the decision alone. (3) CE comparator error: see R-H0b / R-H2a below.
- **Divergence classification:** no training run; "a non-finite corner value is a software or arithmetic bug, or 'left R or unclassified', E10 item 5" (L10). E10 item 5 needs the scale plus ρ̂ with its order per step; corners record ρ̂24/ρ̂32 and s (F20 results.json format). Allowed.
- **Theory claims:** t6's [exact, O2] / [exact, O1] / [truncation, O4] marks (L89–91) match DESIGN O1, O2, O4. "−G_D⁺m = −G_D⁺P_range m exactly (DESIGN O2)" (L33) is right (O2.1 spectral form annihilates the null space). R-H0a NOT_ANSWERED (L57) is right.
- **Owner decisions:** cap = edge (obeyed), no bar (obeyed), older work redone (F20 corners reused only as the CE comparator, labelled preliminary, 1 seed; F8 cited, not reused as the result), OH1 held (no OH1 code, L85).
- **OWNER QUESTION:** none.

## 2. Earlier k5 findings (rev 4), re-checked
1. "The theory's object is −G⁺P_range m": **fixed.** L33 "Corner c is the order-1 stand-in −G_D⁺m [truncation: order 1, kernel at θ, R dropped; a stand-in, not the best step]".
2. DESIGN O3 as theory for the CE/MSE direction: **fixed.** L29 "DESIGN O3 [truncation: ...] concerns Φ₁ at one state and compares nothing across losses, so the theory decides neither the sign nor the size"; L111 "cited for its own statement only".
3. "linearised R" (old L51): **fixed**, L68 "against the linearised estimate of R, whose points may lie beyond R, F8 note". "no reading from outside R" (old L63): **fixed**, L78 "inside {ρ̂₃₂ > 1}, the root-test estimate of R, which may reach a few percent past R (KG3)".
4. R-H0a answer wrong: **fixed.** L57 "R-H0a, theory: NOT_ANSWERED"; "So the task is:" added (L74).
5. CE comparator error against ±0.1: **not fixed in substance.** L21 "a per-sequence bootstrap of F20's saved F losses at its corners (KG1) gives the comparator's draw spread". F20 saved no F losses: `bso_A1s3_r1/s{150,500}/tensors/` holds only corner_a–d.pt, g_D.pt, m.pt (directions, 663 KB each, saved by `a1s1b_red.py:100`), and results.json has no per-sequence arrays (only `top_sources` lists of length 3). So the stated route does not exist without re-evaluating the corners on F, which is not in the run order or cost (L104–108). The fallback label "conditional on the CE comparator taken as exact" (L24) then applies by default, and the comparator's error is still not stated.
6. Edge-bound corners' region-estimate effect (ACCOUNTS (7)): **fixed.** L44 (both orders, "undetermined at K = 24/32", share at both caps, "not resolved" where > 0.1, E8 name).
7. F14, OH1 v2, AF4 MSE labels: **fixed.** L35 "F14; one seed per pair, preliminary", L36 "one run per seed, ungated, preliminary", L37 "MSE preliminary, 0/3 seeds"; F8 "one seed (5)" L68.
8. mse.log values without stepgap.py md5: **fixed.** L71 "`bso_gap/mse.log`, md5 abab2f6b…; `stepgap.py` md5 8d397113…": both match on disk (abab2f6b9894fa7f635f371f9ecd081d, 8d3971133a4abc8e48aa605d5b76af11). combined.json md5 f70a8d3e… (L21) matches (f70a8d3e012b7a1f4aa044e0ed154ef1).

## 3. The row
- **R-H0 (Decision, Needed?, Lookups): PASS.** "## Decision (R-H00)" L14, "## Needed? (R-H0)" L56, "## Lookups" L110, with "So the task is:" L74. (Lookups still lacks "new mathematics submitted: none"; template, non-blocking.)
- **R-H0b: FAIL.**
  - "Not measured": **true.** L64 "NOT_MEASURED at the tuned MSE rate in the root-test region". Search: every `a1late_state.py` state save is CE seed 5 (k5 rev-4 search, unchanged); `bso_A1s3_r1/` is CE (labels "CE only"); no MSE split anywhere. F8 MSE rows are the stand-in, cited with the label change (L69).
  - Numbers checked: F20 corners θ_150 a 0.00188, b 0.06896, d 0.06659; θ_500 a 0.00098, b 0.01709, d 0.02314 (s150 results.json dec_F a 0.0018832; FACTS F20) ✓; mean I 0.0416, mean max(O,0) 0.0030, share 0.932, shares 0.863 (recomputed: 0.041592, 0.003025, 0.9322, 0.8635) ✓; F20 0.954 / 0.927 (combined.json averaged nats 0.95426, shares 0.92705) ✓; fixed-order 0.932 (combined.json "fixed I@P1, O@I1" 0.93170) ✓; residual 1.05 at 64 → 3.41 at 250 (`bso_A1s3_r1/s150.log:13`: 1.0499, 3.4103) ✓; F1c 14.53/8.98/12.00 ✓; F15 medians ✓; F8 MSE 150 0.9/2.1/5.6 ✓; s_A 1.894 ✓; AF4 MSE +1.0396, 0/3 seeds (SUMMARY:31) ✓.
  - **FAIL:** L21 "a per-sequence bootstrap of F20's saved F losses at its corners (KG1)": no saved F losses exist (finding 5 above). A cited data source that is wrong when checked.
  - Repeat label: L69 "linearised stand-in, untuned rate 0.01, one draw" → "root-test region, tuned rate 0.015, 3 seeds" ✓, with the reason (region binds) in L71–72 ✓.
- **R-H0b+: PASS.** t6's facts-based shares 0.45 (θ_150) / 0.20 (θ_500) (L93) agree with the F8 analogue (≈0.37 / 0.20, k5 rev-4 flag), now inside t6's ranges. Comparator uses b − a and d − b only, not F20's unconverged c ✓. F15 m values carried right (L76). F5/AF2/pi1/χ̂ not used by this design.
- **R-H2: PASS.** No estimate named as R, d* or χ: L68, L78, L114 label the estimates; corner a "SOAP's direction at its line optimum s_A (stand-in)" (L77); edge-bound O named "the region-limited gain of the operator change (E8)" (L44).
- **R-H2a (knowledge view): FAIL.** The CE comparator enters the per-loss rule (L24) without a stated error against ±0.1, because the bootstrap's input does not exist; and rule (ii)(b)'s 0.02 tolerance is a self-consistency spread stated as an error against ±0.1 (R-H0p).
- **R-H11: PASS.** Preliminary labels on F14, OH1 v2, AF4 MSE, F8, F1c, CE comparator (L23, L35–37, L68, L49); they motivate the task and are not used as explanations; planned fact "3 seeds, 2 states, MSE preliminary" (L114).
- **R-H12: PASS.** mse.log + stepgap.py md5 (L71), combined.json md5 (L21), cost sources (provenance.txt:30, state500.log:7), planned fact with all script, contract, state and check_repro md5s (L114). Minor: the corner values a, b, d are in `s{150,500}/results.json` (combined.json holds only per-state I/O), so the cited file is one hop from the numbers; non-blocking.
- **R-H14: PASS.** STATUS.json: no P5 entry; A1 has no `history` list; no move proposed; "Stuck loop: no" true.
- **R-S1: PASS.** No "curvature" for GN; "mode" not used for weight-basis directions.
- **R-S2: FAIL (soft).** L29 "These facts separate the losses": AF4 MSE is +1.04 with se 0.48, preliminary; F14 has no CE counterpart. L41 "moves the share by at most about 0.02" overstates what an iterate change shows.

## 4. Off-row
- Cost (L104): the least-squares route is primary (L34), and CG on G²d = −Gm costs two GN products per iteration, so 1000 iterations for c and d is ≈ 2× the "2 × 750 GN products". Per seed-state ≈ 1.2e13 + ~1e13, 6 seed-states ≈ 1.3e14, above "≤ 1e14" (already 1.02e14 by the contract's own numbers). The time estimate (25–30 min) likewise grows by ~12 min.
- L114 "range-projected m" in the fact name does not fit the primary least-squares route (m is not projected there).
- F20 corner d's θ_500 residual is 0.072 at 250 (FACTS F20 L480); rule (a) covering d is warranted.

VERDICT: BLOCK

Required fixes (minimal):
1. **L21/L24 (R-H0b, R-H2a):** F20 saved no per-sequence F losses (only directions in `tensors/`). Either add a re-evaluation of F20's saved corner directions on F (TF32 off, seed 31002) with per-sequence losses saved, to the run order and cost, and bootstrap those; or state now that the CE comparator's error is unknown and every per-loss verdict is "conditional on the CE comparator taken as exact".
2. **L39–41 (R-H0p, R-H2a, R-S2):** label rule (ii)(b) a self-consistency check, not an error bound against −G_D⁺m; drop "derived from the decision's ±0.1 ... at most about 0.02", and let the decision rest on the with/without robustness (a), or state a real bound on the corner error.
3. **L29 (R-S2, soft):** "These facts separate the losses" → "these preliminary facts suggest the losses differ".

R-H0b: NOT_MEASURED
ROW: FAIL


---
## P5 rev 6: knowledge admin k5, round 5 (2026-11-30), R-H0p on the whole contract, then each round-4 finding, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 83b4d3bb2350….
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r5.md`) drafted the audit below (`drafts/r5/P5_knowledge.md`); I own the verdict. Flop convention: matrix products only, `series_flops` (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`). I re-read the cited lines for the items I rely on: line 95 still says the CG acceptance is "derived from the ±0.1 precision", against line 40 "not derived from the precision" (round-4 fix 2 not done). Line 20 re-evaluates the saved corners "at their logged s_A", but `a1s3_split.py`:159–166 saves du after `A.scale(u, sA)` and `into_S`, so the saved tensors are final steps and scaling them again by s_A double-scales them. Both confirmed.

# P5 rev 6: knowledge-row audit, round 5 (knowledge admin k5 sub-auditor, 2026-11-30)

Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 83b4d3bb23506c6e92e40acb6b5eb417 (checked; starts 83b4d3bb), 216 lines. Header L1 "# Proposal P5 (rev 6): ..." (rev 6 confirmed).
Read: BEST_STEP.md (md5 38405903…, unchanged), BRIEF_r5.md incl. "Round 5 additions", RULINGS.md, CHARTER.md L385–400 (owner answers), the last k5 section of `active/gates/notes/P5_knowledge.md` (L289–366, "knowledge admin k5, round 4"); FACTS.md (F1c L235/247, F20 L457, KG3 L506), SUMMARY.md AF4 (L30–31), ACCOUNTS (1)/(7); STATUS.json; `bso_A1s3_r1/` (combined.json, s150/s500 results.json, tensors/, provenance.txt, state500.log, s150.log); `bench/a1s3_split.py`, `bench/a1s1b_red.py`. Not read: other roles' notes, audit_calibration/, other admins' held/ folders.

RULINGS: (verbatim, BEST_STEP; full text in `knowledge_admin5/RULINGS.md`)
- L9 "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeys.** Corners are order-1, kernel-at-θ, R-dropped stand-ins (L5, L33).
- L11–12 "The interior and the capped step are the same formula; the edge enters only through $\mathcal D$." **Obeys.** No cap option.
- L14 "... with no penalty a best step must exist (for cross-entropy it may not; then the best value is the reference)." **Obeys.** No CE d* asserted.
- L15 "Ties (§5.1): unit permutations, attention rotations and overparameterisation can give tied best steps ..." **Obeys.** Exact null directions handled by least squares / projection (L34).
- L19 "The only cap is the edge of the region of convergence: "there should be no ball or anything similar"." **Obeys.** 0.999·ρ̂ guard labelled per owner (L6; CHARTER L391, L395 ✓).
- L20 "It must hold for any network, any smooth loss including cross-entropy ..." **Obeys.** O3 cited for its own statement only; "the theory decides neither the sign nor the size of the CE/MSE difference" (L29).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeys.** Order, CG iterations, K, grid are stated truncations (L73–77).
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." **Obeys.** G_D(θ) projection labelled a solver fix, not the theory's rule (L7, L33).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." **Obeys.** Scored on fresh F (L8). No OWNER QUESTION.
- L24 "the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions"." **Obeys.** "stand-ins, never the best step" (L94).
- §8 L186 (membership at the circle undecided): **obeys**, "undetermined at K = 24/32" (L45).
- §8 L189 (CE per-mode form not proved): **not used.**
- §8 L190 (no rate / no finite closed form): **obeys** for 24→32 (L48) and now for CG at L40 ("not an error bound"); **not obeyed at L95** (see R-H0p).
- §8 L191 "Anything about more than one step or about the final loss." **Obeys** (L9).

## 1. R-H0p on the whole contract: FAIL
- **R and its edge:** region = {ρ̂₃₂ > 1}, "with no error bound against R at these points (ACCOUNTS (7))" (L93); edge at both orders and on F's rows (L45–46); ρ̂₂₄ cap "a sensitivity check only ... decides nothing" (L48). Allowed (24→32 a spread, owner). L46 "R for D ∪ F ⊆ R for D (Theorem 1)": right; it follows from the Definition (BEST_STEP L40, "R involves the inputs") with Theorem 1.1 (radius over all outputs). Allowed.
- **Best step / batch best step:** reference only, through stand-in corners (L12, L94). Allowed.
- **Φ_k:** corners c, d are order-1 Φ₁ minimisers [truncation]. T1 [exact] (CGNR/MINRES residual monotone) right. T3 "η*(d_k) = 1 for every CG iterate from 0" is right for plain CG on G_D u = −g_D (Galerkin: d_kᵀG d_k = −d_kᵀg); it does not hold for iterates of the least-squares route (CG on G²). L36 leaves d's route implicit; see off-row. Allowed.
- **χ_k and the gain:** not used; Theorem 12 / §8 L189 not invoked. N/A.
- **Reference optimizers:** published SOAP is corner a; "no reference optimizer is a bar" (L99). Allowed.
- **Errors of estimates:**
  - 24→32: spread, not bound (L48, L97). Allowed.
  - CG rule (ii)(b), L40: "**This is a stated acceptance setting [truncation: CG at 1000 iterations], a self-consistency check, not an error bound against −G_D⁺(·)**, and it is not derived from the precision". Allowed; decision rests on robustness (a) and is "conditional on the 1000-iterate of corner d, labelled so" (L41).
  - **FAIL: L95** (R-H0p self-check, reading rules): "CG corners are accepted by their effect on the scored decrease (derived from the ±0.1 precision)". This is the rev-5 claim L40 now withdraws: the contract again presents a self-consistency spread as derived from the decision's precision, and contradicts its own L40. Rubric R-H0p: a self-consistency spread treated as an error bound is a FAIL.
  - CE comparator error: route now stated (re-evaluation + bootstrap, L20, L128) with fallback label (L24). Allowed in principle; but the route as written is wrong against the code (R-H0b below).
- **Divergence classification:** no training; non-finite corner value = "software or arithmetic bug, or 'left R or unclassified'" (L10, T5); m_F,32 ≥ 1 → "left R for F's inputs or unclassified" (L46). Corners record s and ρ̂24/ρ̂32 (results.json format). Allowed.
- **Owner decisions:** cap = edge (obeyed), no bar (obeyed), older work redone (F20 corners only as CE comparator, labelled preliminary), OH1 held (obeyed).
- **OWNER QUESTION:** none.

## 2. Earlier k5 findings (round 4, rev 5), re-checked
1. Fix 1 (CE comparator error; F20 has no saved F losses): **fixed in substance, with a new error.** L20 "F20 saved no per-sequence F losses, only the corner tensors ... So the run order adds a re-evaluation of those saved corner directions on F (TF32 off, seed 31002) at their logged s_A, with per-sequence losses saved, and bootstraps them (KG1)"; in run order (L128) and cost (L126). TF32 off and F seed 31002 match `a1s1b_red.py` (SEED_F 31002) and results.json settings. But "saved corner directions ... at their logged s_A" is wrong: see R-H0b.
2. Fix 2 (rule (ii)(b) not an error bound): **fixed at L40, not fixed at L95** ("derived from the ±0.1 precision"). Not fixed overall.
3. Fix 3 (L29 overstatement): **fixed.** L29 "These preliminary facts suggest the losses differ".

## 3. The row
- **R-H0: PASS.** "## Decision (R-H00)" L13, "## Needed? (R-H0)" L70, "## Lookups" L130, "So the task is:" L85.
- **R-H0b: FAIL.**
  - "Not measured": **true.** L79 "NOT_MEASURED at the tuned MSE rate in the root-test region". Search of $SCRATCH/hn_logs bso_*/dbg_*: every A1s3 output (`bso_A1s3_r1`, `bso_A1s3_smoke`) is CE (labels "CE only"); no MSE split exists. STATUS.json A1 "next": "stage 3 / an MSE late state".
  - Numbers re-checked: combined.json md5 f70a8d3e012b7a1f4aa044e0ed154ef1 ✓; mse.log abab2f6b… ✓; stepgap.py 8d397113… ✓; a/b/d dec_F (s150: 0.0018832, 0.0689557; s500: 0.0009840, 0.0170854, 0.0231419) ✓; s_A 1.894 at θ_500 ✓; residuals 1.0499 / 3.4103 (`s150.log:13`) ✓; F1c 14.53/8.98/12.00 (FACTS L235) ✓; AF4 MSE +1.0396, se 0.4762, 0/3 (SUMMARY L31) ✓; provenance.txt:30 129.35 s ✓; state500.log:7 12.1 s ✓; F20 corners 5.0–11.8% (FACTS L506) ✓; cited inbox files exist ✓.
  - **FAIL: L20 / L128** "re-evaluation of those saved corner directions on F ... at their logged s_A". The saved tensors are not directions: `a1s3_split.py:161–166` saves `du` after `A.into_S` ("file": A.save_t("corner_%s" % key, du)), i.e. the final step s_final·u, and the logged dec_F is at that step. Rescaling the saved tensor by s_A double-scales it, and even s_A·u is not the logged step where a rescale occurred: θ_150 corner b s_A 1.0628, s_final 1.0543, rescales 1 (s150/results.json). The comparator's bootstrap would then be computed on steps other than the ones whose dec_F (L18) the decision reads.
  - Repeat label: L81 "linearised stand-in, untuned rate 0.01, one draw" → "root-test region, tuned rate 0.015, 3 seeds" ✓, with reason (L80–82) ✓.
- **R-H0b+: PASS.** t6 facts-based shares 0.45 / 0.20 (L111) consistent with the F8 analogue (≈0.37 / 0.20); comparator uses b − a, d − b only ✓; F15 m values (L86) ✓. F5/AF2/pi1 χ̂ not used.
- **R-H2: PASS.** Region named "root-test estimate of R" (L93, L134); corners stand-ins (L33, L94); edge-bound O "region-limited gain of the operator change (E8)" (L47); cap-set labels (L47).
- **R-H2a (knowledge view): PASS, conditional on the R-H0b fix.** MSE seed spread + CE bootstrap enter the rule (L24), with the fallback label; CG corner d stated as conditional (L41). (If the re-evaluation is not fixed, the comparator's spread is of the wrong steps.)
- **R-H11: PASS.** Preliminary labels on F14, OH1 v2, AF4 MSE, F8, F1c, CE comparator (L23, L26–28, L80); motivation only; planned fact "3 seeds, 2 states, MSE preliminary" (L134).
- **R-H12: PASS.** md5s for mse.log, stepgap.py, combined.json; cost sources; planned fact lists all script/contract/state/check_repro md5s (L134). Minor: a, b, d values live in `s{150,500}/results.json`, not combined.json (non-blocking).
- **R-H14: PASS.** STATUS.json has no P5 entry and A1 no move proposed; "Stuck loop: no" (L136) true.
- **R-S1: PASS.**
- **R-S2: FAIL (soft).** L95 "(derived from the ±0.1 precision)" overstates (same item as R-H0p).

## 4. Off-row
- **Cost (L125–126):** "about 2e13 flops [per seed-state] by the code's own counter". The code's counter (`a1s1b_red.flops()`, called by `a1s3_split.py:292`) charges Taylor rows at (K+1)(K+2)/2 whole forwards (the upper-bound convention, Round 5 addition); by it F20 logged 3.18e13 (θ_150) and 2.93e13 (θ_500) per state at CG 250 (results.json flops_total), before P5's extra CG to 1000 (×2 products per iteration on the least-squares route), ρ̂₂₄-cap lines and F-row root tests. So ≥ 3e13 per seed-state and ≥ 2e14 for 6 by that counter; "about 1.2e14" understates, and L126 sets it beside t6's 2–3e14 without stating either convention (the Round 5 rule: no mixing of series_flops and flops() in one comparison). State one convention.
- L134 fact name "range-projected m" does not fit the primary least-squares route.
- T3 (L107) holds for plain CG on G_D u = −g_D; L36 should state corner d's route (plain CG, consistent by T2) so T3 applies.
- R-H1b code items (L56–61) checked: a1s3_split.py 255 (CG on raw rhs) ✓, 164 (edge from order 32 m) ✓, 282–283 (side_by_side at 150) ✓, 219–220 / a1s1b_red.py 52 ("2-9%") ✓.

VERDICT: BLOCK
Required fixes (minimal):
1. **L95 (R-H0p, R-S2):** replace "(derived from the ±0.1 precision)" with L40's wording: a stated acceptance setting, a self-consistency check, not derived and not an error bound; decision on robustness (a), conditional on corner d's 1000-iterate.
2. **L20, L128 (R-H0b):** the saved `corner_*.pt` are the final steps (s_final·u after into_S, `a1s3_split.py:161–166`), not directions; re-evaluate them as saved, with no rescale by s_A, and check that the re-evaluated dec_F reproduces results.json's dec_F before bootstrapping.

R-H0b: NOT_MEASURED
ROW: FAIL
