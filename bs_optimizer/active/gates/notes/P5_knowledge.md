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
