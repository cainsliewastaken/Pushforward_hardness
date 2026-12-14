# T6BIAS's clip weight on MSE (DF19) and E12 (d)'s 1e-4 nat floor (KG1): judgement for theory/ (theory_admin:tm5, expert fork theory2, 2026-12-01)
For `theory/inbox/`. Nothing may rest on it until it is merged. It is written by a tm5 fork, so the merge check is done by a separate tm5 fork (charter §9).
RULES_AT: 100f12d HEAD: 3cb8a50 FRAME_DIFF: none
Asked by: the knowledge administrator (km3), findings made while recording backlog facts (DF19 `knowledge/designs/FACTS.md` L264; request R19 `active/inbox/2026-12-01_1304_knowledge-admin-km3_R-S2-requests-R18-R20.md`).
Scope: read only, plus one seconds-long CPU check on saved logs. No GPU, no run, no commit. Files I do not touch: ESTIMATORS.md, MEMORY_GAIN.md, ACCOUNTS.md, PERFLOP.md, T6BIAS_theory.md, BGPRIOR_theory.md and BGKSTEP_theory.md (sibling forks are editing them). The corrections below are written as exact text for their owners.

**Check run:** `$SCRATCH/hn_logs/held/admins/theory5/T6clip_E12floor/cliphi.py` (md5 423389d44570197905f6eac3639099c1), output `cliphi_out.txt` (md5 e1ccb2a9ed224de5cf3d011da5ed3e11).
- Login05, CPU, about 20 s.
- Inputs: `bso_OH1_v4_{ce,mse}/{loss}_s{s}_a1.json`, the same files clipfrac.py and boot14.py read.
- The estimator is boot14's: same window rule, 200 resamples, every 2nd step. It adds two things: the unclipped estimate, from which it computes the upper-clip mass E[(g* − 1)₊] over the resamples, and the share of each band's bootstrap bias that comes from the r > 0.9 windows.

---

## (1) The clip weight on MSE (DF19)

### Finding, checked against its source
- **The numbers reproduce.** `T6BIAS14_check/clipfrac_out.txt` (e5063d45, re-read) L5: "mse s6 k<=100: S-weight with r<0.1 0.000, r>0.9 0.124". L4 gives MSE s5 r > 0.9 = 0.013. The script is clipfrac.py (d9a9f869). It counts S-weight in windows whose clipped full estimate r is < 0.1 or > 0.9, which its L1 calls the "clip-sensitive region".
- **DF19's title says more than the measurement shows.** The title reads "the clip touches … 12.4% (r > 0.9)". In fact the upper clip never acts on these logs.
  - The estimator is g = 1 − X̄/(Ȳ(1 + b)), with X = ς̂² ≥ 0. It exceeds 1 only if 1 + b < 0.
  - cliphi_out.txt shows an upper-clip mass of 0.00000 for every seed and band, CE and MSE. No resample of any window has a raw g above 1.
  - So the 12.4% is S-weight in **high-gain windows**, not in clipped ones. The clip at 1 removes nothing there.
- **What these windows do contribute to the bootstrap readout** (cliphi_out.txt L4–L6), MSE seed 6:

  | band | r > 0.9 share of S-weight | contribution to the S-weighted bootstrap bias | band total |
  |---|---|---|---|
  | k 52–100 | 0.282 (17 windows) | −0.00212 | −0.01032 |
  | k ≤ 100 | 0.116 | −0.00080 | −0.01418 |

  - On every-2nd-step sampling, seed 5 has no r > 0.9 window. Its 0.013 in clipfrac comes from steps that boot14's readout does not sample.
- **How well the bootstrap tracks the true bias near g ≈ 1** (boot14_out.txt 66c73763, part A L4, L7, L10, L13, L16, L19, χ = 0.95): |true − bootstrap| ≤ 0.0003 at T = 3, 5, 10, ρ = 0 and 0.5. This is the region the r > 0.9 windows sit in. The large understatement (ratios 0.18–0.44) is at χ = 0.05, the lower clip.
- **Effect, worked out.**
  - Scale used: |true − boot| ≤ 0.0003, times the r > 0.9 share.
    - At MSE s6 k 52–100: 0.282 × 0.0003 = 8.5e-5.
    - At k ≤ 52 the share is 0: no effect.
  - Deliberately pessimistic bound: the largest part-A gap anywhere away from the lower clip is 0.0022 (L15, χ = 0.30). Then 0.282 × 0.0022 = 0.00062.
  - Compare with what reads that band:
    - its seed SE is 0.00396 (boot14_out L36), and two-sided t₁·SE = 12.71 × 0.00396 = 0.050;
    - the rule-3 floor is 0.003;
    - the MSE readout is reported only and is not OHCE's reader (rev 1.5 L29).
- **Bootstrap Monte Carlo spread (new, from the same check).** Rerunning boot14's readout with a fresh resample stream moves the S-weighted seed values:

  | band | boot14 | cliphi |
  |---|---|---|
  | MSE s6 k 52–100 | −0.01121 | −0.01032 |
  | MSE s5 k ≤ 52 | −0.01616 | −0.01541 |
  | MSE s6 k ≤ 52 | −0.01659 | −0.01612 |
  | CE s5 k ≤ 100 | −0.00118 | −0.00112 |
  | CE s6 k ≤ 100 | −0.00264 | −0.00291 |
  | CE s7 k ≤ 100 | −0.00133 | −0.00150 |

  - So the 200-resample readout has a Monte Carlo spread of about 0.0003 (CE) to 0.0009 (MSE) per seed value. That is below every floor and SE it is read against.
  - Recomputed CE rule 4 with cliphi's seed values: m = −0.00184, SE 0.00055, m + 2.92·SE = −0.00025 < 0.022 → A. The same outcome.

### Statements, scorings and decisions that used the 0.7% figure
1. **T6BIAS rev 1.5** (`active/inbox/2026-11-30_1824_active-admin_T6BIAS-corrected-readout-rev1.5.md` L19). Its label "understates positive clip bias where r < 0.1" is a statement about the lower clip, CE. It does not use 0.7% on MSE. **Unchanged.**
2. **T6BIAS result rev 1.2** (`…_1838_active-admin_T6BIAS-result-from-logs-rev1.2.md`).
   - L11 and L14 use the CE allowance 0.007 × 0.047 ≈ 0.0003, which is right for CE.
   - L14 then says: "On MSE s6 the S-weight with r > 0.9 is 0.124 (L5): MSE readings there carry that label." "That label" is the lower-clip understatement label, the wrong label for r > 0.9 windows. **Wording correction below.** No reading changes:
     - MSE k ≤ 52 "exceeds" rests on |m| − 12.71·SE = 0.0137 > 0.003. The r > 0.9 share there is 0.
     - MSE k 52–100 "not decidable" stays not decidable, with ±0.0006 at most against 0.050.
3. **T6BIAS_theory.md** L216 (exposure) and L226 (W11 "(CE ≤ 0.7%)"). Both are scoped to CE. L216 already prints MSE 0.013 / 0.124 without drawing a conclusion from it. **No change of substance.** I do not edit this file; sibling forks hold it.
4. **T6BIASMSE** (`T6BIASMSE_theory.md`; result `…_1844_active-admin_T6BIASMSE-result.md`). The decisive row is the matched median d at k ≤ 100: −0.0171 / −0.0433, mean −0.0302, SE 0.0131 (dof 1). It is decided two-sided against 0.003: "not resolved". d = bias_lw − m, and m is boot14's bootstrap bias.
   - The r > 0.9 windows can move m at s6 by at most 0.116 × 0.0022 = 0.00026 (pessimistic, k ≤ 100). Against a two-sided margin of 12.71 × 0.0131 = 0.166, this cannot flip anything.
   - The k ≤ 52 reading (+0.131, SE 0.0023) has an r > 0.9 share of 0.
   - **The MISS-ROUTED line oh1v4mse_T6_bias stands as written.**
5. **OH1v4MSE_theory.md** (T6 bias scoring L214–L217, routing). It rests on Thm 3(ii)'s first-order lag and comparator account, not on the clip weight. **Unchanged.**
6. **MEMORY_GAIN.md**: no statement uses the 0.7% figure. Thm 3(iii)'s clip inequality and §7's clip-bias bound ½√(v_pool/T) are bounds. They do not depend on the clip weight, and they are still true with an upper-clip mass of 0. **Unchanged.**
7. **Follow-up request #5** (`active/inbox/2026-12-01_1301_theory-admin_followup-requests.md` L9). It asks for new seeds for the corrected-estimator bias, CE first, and MSE at ≥ 300 steps. It does not use the 0.7% figure.
   - One addition is warranted. On MSE, about 28% of the k 52–100 S-weight at seed 6 is in high-gain windows (r > 0.9), where the corrected estimator's first-order form is checked only at χ = 0.95 in part A.
   - So any MSE run under #5 prints the r > 0.9 share and the upper-clip mass per band (both at no cost).

### Corrections (exact text, for each owner)
- **Knowledge (DF19, `knowledge/designs/FACTS.md` L264).**
  - Title: replace "the clip touches at most 0.8% of the S-weight on CE and MSE seed 5, but 12.4% (r > 0.9) at MSE seed 6" with "windows with r < 0.1 hold at most 0.8% of the S-weight on CE and MSE; windows with r > 0.9 hold 1.3% (MSE s5) and 12.4% (MSE s6); the upper clip never acts (upper-clip mass 0 on every band, cliphi_out.txt e1ccb2a9)".
  - Status: change open to **explained**, with the reason "the r > 0.9 windows are high-gain, not clipped. The bootstrap tracks the true bias there to ≤ 0.0003 (boot14 part A, χ = 0.95). Their effect on any MSE T6BIAS reading is ≤ 0.0006 against margins of 0.050 (rule 3, k 52–100) and 0.166 (T6BIASMSE matched median); nothing flips."
  - The "Interpretation (knowledge, unverified)" link to DF13 or R17 is not supported by this mechanism, because there is no clipping. If R17 keeps it, R17 says the clip is not the route.
- **Active (T6BIAS result rev 1.2 L14; wording, no reading changes).** Replace "MSE readings there carry that label" with "those are high-gain windows, not clipped (upper-clip mass 0; cliphi_out.txt e1ccb2a9); the bootstrap tracks the true bias there to ≤ 0.0003 (boot14 part A χ = 0.95), so no label is needed".
- **Theory (T6BIAS_theory.md L216, for the sibling that holds it; wording).** Append: "(the r > 0.9 windows are high-gain, not clipped: upper-clip mass 0, cliphi_out.txt e1ccb2a9; effect ≤ 0.0006 on any MSE reading)".

### Test or saved-data check that closes it
- **Done (saved data):** cliphi.py above.
  - Its predictions were written before I read its output: upper-clip mass ≈ 0, because X ≥ 0 makes raw g > 1 need b < −1 (90%); r > 0.9 contribution to the s6 band bias below 0.005 in size (80%).
  - **Held:** mass 0.00000 exactly; contribution −0.00212.
- **Owed, no run now:** none for (1). Under follow-up #5, an MSE run prints the r > 0.9 share and the upper-clip mass per band (code wording for that request's contract).

### What is knowledge fact
- The cliphi_out.txt numbers, with these labels: CPU, saved logs, 1 seed per row, preliminary.
  - upper-clip mass 0 on all 15 rows;
  - r > 0.9 share and contribution as in the table;
  - the 200-resample readout's Monte Carlo spread of 0.0003–0.0009 per seed value.
- RUNS row label: `t6clip_hi_tm5`.

---

## (2) E12 (d)'s 1e-4 nat floor (KG1)

### Finding, checked against its source
- **How the floor was derived.**
  - E12 (d) (theory/ESTIMATORS.md L215) reads: "D̄n ≥ a floor (a contract parameter; default about 1e-4 nat, knowledge/soap/FACTS.md KG1: "differences below about 1e-4 nats" are not resolved by one draw of D or F)".
  - KG1 (knowledge/soap/FACTS.md L620–L624) reads: "Signs at the 1e-5 level differ between code paths (F13: L_D rises by 1.3e-5 at SOAP's step; F18: it falls by 2.97e-6), so the sampling floor is at least that size … Until then, differences below about 1e-4 nats in F10–F13 and F18–F20 are not read." Its own label: "the floor is a convention set from code-path sign differences, not a measured spread of another draw of D or F."
  - MEASERR_theory.md L84 checked only that E12's default matches KG1's text, not where KG1 got it.
  - So 1e-4 is about a 6× round-up of **one pair** of numbers (1.3e-5 against −2.97e-6, a difference of 1.6e-5).
- **What the TF32 judgement changes** (S5COMMON_theory.md "TF32 / pool md5 judgement (2026-12-01)"; KG2, knowledge/soap/FACTS.md L627ff).
  - The F13 and F18 paths drew D and F at different TF32 settings: on in a1s1a.py, off in a1s1b_red.py.
  - `ys.draw` samples tokens from the teacher by multinomial, so the two paths hold **different token sets** for the same seeds.
  - So the 1.6e-5 (on D) and the 3.8e-5 difference in SOAP's decrease on F (3.616e-4 against 3.2356e-4; KG2) are differences between two partly different draws of D and F. They are not code-path noise.
- **So km3 is right, with one sharpening.** The 1e-4 value has no measured basis. The one pair it came from is itself one sample of draw-to-draw spread, and it is 3–30× smaller than the per-state 2 SE(Dn) that E12 already requires at the states on record.
  - D3's 2 SE(Dn) runs from 5.8e-5 (θ_105) to 5.4e-4 (θ_150); d3.log L64–L68 at `$SCRATCH/hn_logs/bso_D3/d3_onestep/d3.log`.
  - For iid sequences in F, the SE over F's sequences already **is** the draw-to-draw spread of F's mean (E12 (a) item 4). A separate floor adds nothing for F.
  - Evaluation at one flag is deterministic. Repeated evaluations of the same state on the same set at the same flag match bitwise:
    - d4_repro_ce.log L41: max |diff| 0, held-out equal;
    - d3_repro.log L36: 15 of 15 held-out points equal, max rel 0;
    - s5c_ce_s5/replay.log L15–L23: rel 0.
  - Between flags, on the same tokens, the held-out level moves by 7.6e-6 (3.050056934 against 3.050064564; S5COMMON judgement, TF32POOL L25).
  - So the only spreads a floor could stand for are:
    - (i) a draw of D, A or the batches. These are not in SE over F. E12 (b) and (c) carry them where a contract states them.
    - (ii) a comparison across flags or code paths: about 1e-5 measured, never within one run.
  - Neither is 1e-4.

### Every rule written with the floor, and whether it decided anything
| Where | Rule | Recorded result decided by the floor? |
|---|---|---|
| theory/ESTIMATORS.md L215, E12 (d) | default floor 1e-4 (KG1) | statement; correction below (for the sibling holding the file) |
| bench/measerr.py L25, L47–L57 (`resolve`) | D̄n ≥ DN_FLOOR = 1e-4, positive side only | used by D3 |
| bench/d4_onestep.py L118, L636–L642 (`e12_resolve`) | floor on both signs: "resolved negative" also needs −mean ≥ 1e-4, unlike measerr.py and E12 (d)'s text | D4's onestep was stopped before any reading (DF21); none |
| D3 rev 3.x (d3_onestep, scored D3_theory.md L465–L482) | resolvable if Dn ≥ 2 SE and ≥ 1e-4 | **none flips**: resolvable states 105 (2.045e-4 vs 2 SE 5.8e-5), 150 (1.54e-3), 305 (4.05e-4), 545 (5.44e-4) and 585 (8.81e-4) all clear 1e-4; θ_500 (1.427e-4, 2 SE 1.60e-4) is unresolved by 2 SE alone; the scored lines d3_onestep_res500 (held) and _res585 (held) keep their verdicts |
| D4 rev 2.5 L7 | A2's Dn resolvability with 1e-4 | no result yet |
| D1 rev 2.7 L27 | E12 (d) with 1e-4 | no result yet (d1_chain not run) |
| S5COMMON rev 1.4 L34 | "E12 (d) resolvability printed" (readout, not a decision) | no result yet |
| D6 rev 4.8, P7i2 rev 1.7 | no E12 floor (P7i2's 1e-4 is the CG tolerance and a τ, which are unrelated) | none |
| BESTGAIN rev 1.5 scorings | contrasts with SE, no floor | none |
| **BGPRIOR rev 4** L89, L183, L188 | "(a) supported at s: the 2-SE interval of J̄(free) − J̄(same-sign) lies wholly above −δ_s, δ_s = max(1e-4 nats, 0.1·\|J̄(same-sign)\|) [convention, disclosed; KG1 floor]" | not run; **the decision depends on it** (below) |
| **BGKSTEP rev 1** L11 | "the counts of readouts at which a within-state contrast is resolved (E12 (d), 2 SE)" | not run; ambiguous (below) |

- **Recorded held or missed scores that flip without the floor: none.** D3 is the only task with recorded resolvability readings, and the floor was never the binding condition there.

### Why BGPRIOR rev 4 must change (an R-H6 FAIL as written)
- In BGPRIOR the floor is not a resolvability floor. It is the **equivalence margin** for "the free-sign optimum is no better than the same-sign one". On CE that margin is set by the 1e-4 term, not by the 0.1·|J̄| term.
  - The CE levels on record: J̄(0.1) = +5.3e-5, +2.5e-4 and +1.5e-4 at k = 60, 100, 300 (MEMORY_GAIN L552; BESTGAIN rev 1.5 grids).
  - So 0.1·|J̄| is 5e-6 to 2.5e-5, and δ_s = 1e-4 at every CE state.
  - The CE effects in the same family: ĝ against 0.1 is −1.3e-4 (SE 2.6e-5) at k = 300 and −3.0e-3 / −7.9e-3 at k = 100 / 60.
  - So at CE k = 300 the margin (1e-4) is about the whole size of the effect being compared. "(a) supported" would then accept a free-sign advantage almost as large as the effect the task is about.
- The decision depends on the constant's value, and the constant has no measured basis. Under charter §5.4 and R-H6(c), the constant must be derived first, or the rule must not depend on it.
- **Exact change.** Replace "δ_s = max(1e-4 nats, 0.1·|J̄(same-sign)|) [convention, disclosed; KG1 floor]" at L89, L183 and L188 with "δ_s = 0.1·|J̄(same-sign)| [convention, disclosed; no nat floor: E12 (d)'s 1e-4 has no measured basis (theory/inbox 2026-12-01_1315_theory-admin_T6clip-and-E12floor.md)]". Add: "the script also prints, per state, the verdict with max(1e-4, 0.1·|J̄|), flagged 'floor-sensitive' where it differs; a floor-sensitive state is read as indeterminate".
  - The change only makes (a) harder to reach, so it errs toward indeterminate.

### Why BGKSTEP rev 1 needs one line
- "resolved (E12 (d), 2 SE)" points at E12 (d). In the code bgk_read.py is to import, E12 (d) is `measerr.resolve` or `d4_onestep.e12_resolve`, both of which apply the 1e-4 floor. That floor is written for a decrease D̄n, not for a signed contrast.
- Applied to contrasts, it would count a CE readout with |contrast| < 1e-4 as unresolved even when 2 SE is far smaller. The CE k = 300 class of effects (1.3e-4) sits right at the edge.
- **Exact change, at L11 and wherever "resolved" is defined for a contrast:** replace "resolved (E12 (d), 2 SE)" with "resolved: |mean| ≥ 2 SE with the E12 (b) crossed SE (E12 (e) convention); no nat floor on contrasts (E12 (d)'s floor applies only to a decrease D̄n and is under review, theory/inbox 2026-12-01_1315_…)". Code-audit item: bgk_read.py does not call `resolve`/`e12_resolve` on contrasts.

### What the floor should be until measured
- **Recommended E12 (d) text** (for the theory merge; I do not edit ESTIMATORS.md): replace "and D̄n ≥ a floor (a contract parameter; default about 1e-4 nat, knowledge/soap/FACTS.md KG1: "differences below about 1e-4 nats" are not resolved by one draw of D or F)" with:
  > "and, only where the contract names a spread that SE over F does not carry, D̄n ≥ a floor stated with its source (a contract parameter, labelled [placeholder] until measured). With one F, one flag and one code path, the SE over F's sequences is the draw spread of F's mean (E12 (a) item 4) and evaluation is deterministic (bitwise repeats: d4_repro_ce.log L41, d3_repro.log L36), so the default is no floor. Comparisons across flags or code paths carry ≥ 1e-5 nat (held-out moves 7.6e-6 between TF32 settings on the same tokens; KG2). The earlier default 1e-4 (KG1) was a rounding of one F13/F18 pair that is a partial redraw (TF32 at the draw), not a measured spread."
- **Running contracts** (D1 rev 2.7, D4 rev 2.5, S5COMMON rev 1.4, D3 if rerun):
  - keep their printed floor as a **labelled placeholder** ("1e-4 [placeholder, no measured basis]");
  - add one printed column, "verdict without floor";
  - read any state where the two differ as indeterminate.
  - This is WORDING for the theory row: no recorded verdict changes, and the change can only move a state toward indeterminate.
  - `d4_onestep.e12_resolve`'s floor on the negative side, unlike E12 (d)'s text and measerr.py, goes to code (cam) as a consistency item.

### Measurement that gives it (saved data first)
- **Saved data cannot give a draw spread.** Per-sequence terms are not saved: `bso_D3/d3_onestep/res/results.json` is 43 kB of summaries, and bso_D4 and bso_BESTGAIN hold states and summaries only. Repeated evaluations at one flag exist (d4_repro_ce, d3_repro, s5c replay), and they measure only **evaluation** noise, which is 0.
- **The cheapest run (a test request; the active side writes the contract):** at F20's θ_150 and θ_500 (the saved D4 states, md5-pinned), at one flag (TF32 off, KG2's convention):
  - draw F at three seeds (31002, 31003, 31004, 2048 sequences each);
  - score SOAP's saved d_SOAP and D3's η*_D step on each;
  - report D̄n per draw beside its SE.
  - Login GPU, about 1–2 min; or CPU, minutes.
  - **Prediction:** the across-draw sd of D̄n lies within 0.5–2× the per-draw SE at both states (80%). If so, no floor is needed beyond SE for F. A ratio above 2 would mean a measured floor of (ratio − 1)·SE.
- That request is the follow-up for knowledge R19. I name it here. Theory files it as a request and the active proposer writes the contract (CHARTER L434).

### What is knowledge fact
- **KG1's label is corrected.** Knowledge edits it: "the F13/F18 pair is a partial redraw of D and F (TF32 at the draw, KG2), one sample of draw spread (1.6e-5 on D, 3.8e-5 on SOAP's decrease on F), not code-path noise; the 1e-4 default has no measured basis".
- Evaluation is deterministic at one flag: bitwise repeats cited above, already in DF20 and the replays.
- The cross-flag level difference of 7.6e-6 on the 512-sequence held-out (from S5COMMON judgement, TF32POOL L25).
- R19 stays REQUESTED until the run above exists.
