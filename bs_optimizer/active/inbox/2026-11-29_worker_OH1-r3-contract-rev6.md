# CONTRACT: OH1-r3, a reduced OH1 with the M3 gain, an order-1 scale and no cap, priced per flop (worker 2, 2026-11-29; rev 6.3 for audit by the four admins)

**Restatement.** The goal is the highest accuracy per flop the theory allows (charter §1). There is no bar.
- **References:** tuned published SOAP (F1c: CE 0.025, MSE 0.015) and tuned Adam ([AF3], [AF4], preliminary). Both are reference points, never bars; they are measured alongside and stated side by side.
- **Stage:** charter §3 stage 4 (design). It has a stage-5 cost part, justified because OH1 v2's per-step value exists on 3 seeds (ungated, below).

**Object, named as a reduced version (R-H1).** OH1-r3 is a reduced OH1, not the full derived design. It keeps:
- SOAP's eigenbasis;
- the Gauss–Newton-diagonal operator (λ from sampled outputs);
- gnd transport [truncation: order 1, Gauss–Newton, diagonal];
- **the M3 per-direction gain** (`gain=pi1`);
- an **order-1** scale η\* = −a₁/(uᵀGu) from one jvp read on **min(jsub, 32) separate sequences** (DESIGN O4; `xsep=1`, rev 4).
  - The sequences are drawn fresh each step from their own generator and never used for training. Neither θ_{t+1} nor the next reading depends on them, which restores DESIGN §2's setting for M3.
  - Rev 3's `xfit` read the scale on the next training batch, under which M3 "does not hold as derived" (DESIGN §4; theory admin 3).
  - Cost: 0F extra, since the jvp is counted as before. Data: + min(jsub, 32) sequences per step (+100% at jsub=32, +25% at jsub=8). The arms see more data per step than SOAP; this is stated, not equalised.
- **no cap**.

SOAP's fixed β₁ (`gain=const`) and the edge detector (`edge=ratio`) appear **only in stated control arms**.

**Labels on every result (owner rule 18ab70d).**
- Every OH1-r3 result is labelled **"conditional on SOAP's memory constants (b2=0.95, pf=10, zero-reading GG decay; underived; DESIGN §1 item 3 open)"**.
- Arm 4's results are also labelled conditional on etol=0.25 and nback=4.
- **No OH1-r3 result is a finalized statement about the design.** They are interim tests, and their decision is the next cost-cut step only.

**This task does not settle OH1.** ON_HOLD OH1's settlement asks for the corrected design (with its order-k scale and components tested singly, closed-admin notes 4–5), then accuracy per flop at 3 seeds **on both losses**. This task is CE only, at an order-1 scale, on one bench size. Its result is a fact about OH1-r3. It is not a settlement or closure of OH1, nor of cost cutting (R-H9). **What would settle OH1:**
- the same table on MSE (per step, the order-2 line scale ends at 4.34 / 3.64 / 4.93 against order 1's 5.29 / 7.57 / 5.67, ratios 1.22 / 2.08 / 1.15, i.e. 1.15–2.1×; so k is a parameter there);
- the components singly on published SOAP (M3 gain alone, transport alone, operator alone);
- the remaining defects in ON_HOLD OH1 note 4 derived or dropped.

## Decision (R-H00; first, owner 2026-11-28)
- **Next decision this changes:** which term limits OH1-r3's per-flop accuracy once its extra costs are cut. The **decision rests on (a) against (b1), read from arms 1 and 6** (M3 gain, no cap). Arm 2 gives (b2), which is reported as a number and is not a decision (R-H6 ruling, active admin, `active/gates/notes/OH1r3_active.md`).
  - The decision arms use no etol or nback. They do use SOAP's disclosed memory constants (b2=0.95, pf=10, zero-reading GG decay), held equal across arms, so their results are measured at SOAP's values of these constants.
  - The cuts are:
  - arm 1 → 6 cuts only the scale read (jsub 32 → 8);
  - arm 6 → 2 cuts the **sampled-output reading cadence** (gne 2 → 4). That backward feeds both λ and SOAP's GG basis under basis=samp (oh1.py: `do_s`, `gbas`; code audit F4), so this cut is **λ and the samp GG basis together**.
    - The cadence is not split by a separate basis parameter, for this reason: the 2F sampled backward is the cost being decided on, and it is shared by the two.
    - A λ-only cut at a fixed basis cadence would save only the λ rotations (about 0.12F per step), which is not a cost cut worth deciding.
    - This is a stated choice; the theory admin noted that the parameter route identifies more.
  - **(a) A cost term still binds:** cutting the scale read (arm 1 → 6) costs less than θ per step. Then the next design cuts the scale read further (a jvp shared across steps).
  - **(b1) The scale's information limits:** arm 6 − arm 1 > 0.01. Then cost-cutting of the scale stops, and work goes to the per-step curve (the memory direction: per-mode a₁ noise, Theorem 12).
  - **(b2), reported only, not a decision:** arm 2 − arm 6 (the reading cadence of λ and the samp GG basis together) is given as a number **conditional on SOAP's zero-reading GG decay**. The size of this cut depends on that underived rule (gne sets how often it acts).
    - If arm 2 − arm 6 > θ, it **opens the GG-averaging derivation task** (DESIGN §1 item 3: "Still open: the time-averaging of the second-moment estimates, and the averaging of the kernel estimate.").
    - It does not decide the cadence.
  - **Rule (means over n seeds of the end at step 600, seed-paired; threshold θ = max(0.01, 2·SE)):** (b1) if arm 6 − arm 1 > θ; (a) if arm 6 − arm 1 < θ − 2·SE; otherwise **"not resolved"**, reported with the paired SE. Arm 2 − arm 6 is reported beside it, with its SE, under the (b2) condition above.
  - **Step 1 sets n: measure the run noise σ_r first** (theory admin, `held/theory_admin3/oh1_v3_noise.md`). At 3 seeds the 0.01 threshold may sit inside run noise: σ_r ≈ 0.005 (range 0.003–0.011), so the paired SE of a 3-seed difference is ≈ 0.004, against predicted effects of 0.007–0.008.
    - Arms 1 and 2 are run with lean=1 and with lean=0 (arms 7 and 8, identical up to float rounding), at 3 seeds and 600 steps: 12 lines.
    - σ_r = sd(lean=1 − lean=0 end differences over the 6 pairs: arms 1 and 2 × 3 seeds) / √2, since each run carries noise σ_r. The seed effect is paired out.
    - If σ_r ≤ 0.006, keep 3 seeds and θ = 0.01. Otherwise run n = ⌈2(σ_r/0.005)²⌉ seeds per decision arm (seeds 8, 9, … added) and rule on θ = max(0.01, 2·SE).
    - The lean=1 lines of step 1 are arms 1 and 2 of the main run (same settings) and are not rerun.
- **The control arms answer side questions; the decision does not rest on them:**
  - arm 3, `gain=const`: what the M3 gain buys against SOAP's β₁ (the [OH2] pairing). Under the owner's corrected rule (18ab70d) a constant must be derived for any decision that depends on its value, so this pairing is used only as a control, and no decision rests on it;
  - arm 4, `edge=ratio` with etol=0.25 and nback=4: what a disclosed edge check buys over no cap;
  - arm 5, `ashr=2`: what the Theorem 12 shrink of a₁ does.
- **Precision that decision needs:**
  - **Rule (a) against (b):** about 0.01 on an n-seed mean at step 600 (n from step 1). The v2 3-seed paired OH1 − SOAP spread is 0.027–0.047, and the per-step differences between cuts are expected to be 0.005–0.02.
  - **Per-flop end:** about ±0.01 per seed. The cuts move it by 0.05–0.2.
- **Expected effort: small.**
  - Code: about 60 lines, already written in `held/oh1/v3/`. One runner change is still to be written (see Run).
  - GPU: step 1 has 12 lines; step 2 has 15 lines (arms 0, 3, 4, 5, 6 × 3 seeds), plus 3 × (n − 3) lines if σ_r > 0.006. Each line takes about 40–70 s, on up to 3 lanes of one shared 4-GPU node, so about 5 + 6 min wall at n = 3.
- **Stop condition:** the per-seed table of end/floor at step 600 and at SOAP's flops, with F/step, for the 7 arms on CE at n seeds (n from step 1), plus σ_r, with sequences per step beside F/step (the "at SOAP's flops" column is a stand-in, see Predictions). Nothing is tightened beyond that. MSE is a separate, later contract.

## Needed? (R-H0; answered by the proposer before the task is sent to audit, owner 2026-11-28)
- **R-H0a, theory.**
  - **Multi-step end loss and per-flop accuracy: not decided by the theory** (BEST_STEP §8; `held/theory_accounts_1.md` (1) and (2)).
  - **Cost per step: a computation**, done below and checked against logged flops (T4, within 0.2F).
  - **Scale:** DESIGN Theorem O4 [exact for Φ₁ on ℝᴾ, R dropped at order 1], given u.
  - **No cap on CE, taken from the theory:**
    - O5 [exact; squared error] gives the cap ρ(u), but its hypotheses fail on CE.
    - O1–O4 concern the unconstrained Φ₁, with R dropped.
    - Theory account (3) says "do not cap steps at R".
    - So the decision arms use `edge=none`. `edge=ratio` is a control: [truncation: edge located to a factor 2 from the model error at one point]; etol=0.25 and nback=4 are disclosed constants, used only in control arm 4 (charter §5.4). **No owner approval is requested**, since the decision does not rest on them.
  - **Gain:** DESIGN Theorem M3.
    - **Its setting holds only with `xsep=1`** (rev 4): each training batch B_t is a fresh uniform draw, independent of the targets and of the earlier batches, and θ_{t+1} depends on B_t and on the separate scale sequences S_t, not on B_{t+1}.
    - With rev 3's `xfit` (scale read on B_{t+1}), M3 "does not hold as derived" (DESIGN §4; theory admin 3): the jvp pre-fits the next reading along u_t.
    - With xsep, M3 is [exact under its hypotheses, one scalar per basis direction], with these truncations:
    - diagonal covariance in SOAP's basis;
    - the basis held between refreshes;
    - the M3a two-halves noise;
    - Eν² and ς² carried over time by `bso.pi1_update` (level-2 gain, pooled per tensor; no fixed weight).
    - **pi1's prior is the last estimate (persistence)** [truncation: no transport of these second moments between steps].
    - **Disclosed underived constants from published SOAP** (code audit F6; owner rule 18ab70d, which corrects 833f6be. An interim test whose decision does not depend on a constant may use it disclosed, with the result labelled "conditional on <constants>". Values are not changed):
      - SOAP's shampoo weight b2 = 0.95, which sets the GG averaging and so the basis;
      - the refresh interval pf = 10 (DESIGN §4: "rule [open]");
      - the zero-reading GG decay on steps without a sampled reading (gne > 1).
      - Name, value and source: as listed; the source is published SOAP (soap.py, d90c23e2…), shared with arm 0.
      - The open derivation is DESIGN §1 item 3: "Still open: the time-averaging of the second-moment estimates, and the averaging of the kernel estimate".
      - **They are held equal across all arms,** so the cost-cut comparisons (a) and (b1) are **measured at SOAP's values** of these constants.
      - **One exception, stated (b2):** the zero-reading GG decay is the same rule in every arm, but how often it acts depends on gne. So arm 2 − arm 6 (b2) is the cadence effect *under that decay rule*, and its size may depend on the rule. So (b2) decides nothing: it is reported only, as a number conditional on SOAP's zero-reading GG decay, and if it exceeds θ it opens the GG-averaging derivation task (DESIGN §1 item 3) (active admin ruling, rev 6.3.1).
      - etol and nback stay in control arm 4 only; the decision does not need them.
    - **Orders as parameters (code audit F5; USER_RULES B2, R-H3):** `ktr` (gnd transport order, DESIGN M2), `gdeg` (gain degree m, DESIGN M3) and `kedge` (edge=ratio model order) are parameters. They are fixed at 1 in every OH1-r3 arm and recorded in each result JSON. Any other value raises (only order 1 is implemented).
    - **λ is averaged by the same pi1 rule** (`lamavg=pi1`, the default in every arm). DESIGN §4 says this averaging rule is not derived. It is a stated choice, and the same in all OH1-r3 arms, so it does not enter any comparison between arms.
    - FIX 2 holds: the transported prior is added to the corrected mean.
  - **a₁ shrink (control arm 5):** BEST_STEP Theorem 12 per scalar, prior mean 0 [truncation: no transported prior]. Theorem 9 holds on CE (affine in the targets).
- **R-H0b, knowledge.**
  - **OH1 v2 per step** (`active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`; 3 seeds, ungated, no prior prediction):
    - CE: 1.332 / 1.290 / 1.302 against SOAP 1.360 / 1.317 / 1.349 (seeds 5/6/7).
    - MSE: 5.29 / 7.57 / 5.67 (jvp) and 4.34 / 3.64 / 4.93 (line k=2) against SOAP 12.33 / 9.27 / 11.03.
    - Flops to reach SOAP's end: 2.9–4.0× (CE), 1.3–2.5× (MSE).
    - Logs: `bso_OH1_v2_ce`, `bso_OH1_v2_ce_s6_r3`, `bso_OH1_v2_ce_s7_r3` and the MSE runs. (`_ce_s6` and `_ce_s7` are a broken first attempt and are not cited.)
    - All v2 arms used `gain=const`. The decision may rest on these facts only once the knowledge admin's review is done.
  - **Tuned SOAP:** [F1c] (3 seeds, measured).
  - **Tuned Adam at SOAP's flops (a reference point, not a bar):** CE seed 5 = 1.3396 at rate 0.02 [AF4]; the rate sweep is [AF3].
  - **Stage 2 [F19] (with stage 1b [F18]):** 1 seed, 1 state (CE θ_150), preliminary.
    - The order-1 model error is 0.0006 nats against a 0.14 decrease **at d_(1) only**, inside {ρ̂₃₂ > 1}, the root-test estimate of R (an estimate, error 2–9%), not R.
    - At SOAP's own step, Φ₁ − L_D = 3.21e-4 [F19], about SOAP's own decrease on F (3.2356e-4 [F18]).
    - Used here only to keep the scale at order 1 on CE. Whether this carries over to training is part of what the run shows.
  - **Not measured:**
    - xsep (a scale read on separate sequences);
    - the M3 gain with jvp + xfit (v2's 100-step debug had pool 1.7761 against const 1.7666; `held/oh1/2026-11-29_worker_OH1-revive-v2.md`);
    - edge=none, edge=ratio, jsub=8, gne=4 and ashr=2 at 600 steps;
    - anything on MSE.
  - **Re-measured:** nothing. SOAP runs only as each seed's in-run reference.
- **R-H0c, closed / on hold.**
  - OH1 is on hold (`active/ON_HOLD_2026-11-28.md` OH1), not closed.
  - `closed/SUMMARY.md` rules that apply:
    1. **"No arbitrary constant where the theory or a measured fact gives the value. Transport with SOAP's fixed β1 = 0.9 ended at 90.3 against 11.77 without it (MSE, rate 0.01); that instability was predictable from the measured ηpλ, which was available and not used [OH2, F9]. A constant the theory does not yet give is allowed when it is disclosed, with a task to derive it where that looks feasible (charter, owner's rule change) [OH2]."** (closed/SUMMARY, commit c05a3c8.)
       - Under the owner's corrected rule (18ab70d), constants must be derived for any finalized statement and for any decision that depends on their value. An interim test may use them disclosed, with its result labelled "conditional on <constants>".
       - Here, the decision arms use the M3 gain with transport. SOAP's β₁ appears only in control arm 3, where the [OH2] pairing is compared, not relied on.
       - etol and nback appear only in control arm 4, so no decision depends on them.
    2. No linearised, batch-only estimate of R as a cap. No arm uses R.
    3. No building before explaining. Charter §3 now runs design in parallel (owner, 2026-11-29).
  - [OH2] (transport + fixed β₁, on hold) is the pairing that control arm 3 contains. That arm is labelled a control, and nothing is concluded about OH2 from it.
  - **[OH3] (transport + measured gain) and [OH5] (measured gain in place of SOAP's β₁)** (`active/ON_HOLD_2026-11-28.md`):
    - With gain=pi1 the decision arms contain OH3's object, and arm 3 against arm 2 is OH5's comparison.
    - **This run settles neither.** Both components sit inside OH1-r3, with the GN-diagonal operator and the jvp scale, not alone on published SOAP. The run is CE only, with no MSE, at one bench size. The arm 3 against arm 2 difference is measured only at arm 2's cut-cost settings.
    - OH3 and OH5 each ask for the component singly on published SOAP, at 3 seeds, on both losses (ON_HOLD notes). Their results are facts about OH1-r3 only.
  - **Worker 1's v3 draft** (`held/oh1/2026-11-29_worker_OH1-v3-plan.md`) was never run, and it framed SOAP and Adam as bars. Its rsub arms are dropped (T2: carried R 3–7× the fresh R24, partly a jsub-scaling bug, now fixed).
  - **What is different from v2, and why it can change the answer:**
    - the M3 gain in place of β₁;
    - no root test (−7.2F; v2's cap bound on 29 of the first 30 steps, where v2 lags SOAP);
    - cheaper reads (−2.5 to −3F).
- **So the task is:** a measurement of what the theory does not decide (the multi-step curve of OH1-r3 at reduced cost). The cost side is a computation, already done.

## Lookups
- **Theory relied on:**
  - DESIGN O4 (Ψu ≠ 0; unconstrained Φ₁; on CE, G includes H_ℓ [truncation: loss to order 2 in the output change]).
  - DESIGN O1–O4 (R dropped at order 1). DESIGN O5, **not usable on CE**.
  - DESIGN M2 (gnd transport, order 1), M3 and M3a (gain, hypotheses above).
  - BEST_STEP Theorems 9 and 12; BEST_STEP §8.
  - `held/theory_accounts_1.md` (1)–(3).
  - New mathematics: none.
- **Facts used:**
  - [F1c], [AF3], [AF4] (Adam: a reference point, not a bar), [F18], [F19];
  - OH1 v2 (`active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md`, ungated; logs `bso_OH1_v2_ce`, `_ce_s6_r3`, `_ce_s7_r3`);
  - T2 and T4 (`dbg/`; debug, not facts).
- **Facts this task will produce** (each labelled "conditional on SOAP's memory constants (underived; DESIGN §1 item 3 open)"; interim, not finalized): "OH1-r3 CE, n seeds: end/floor at 600 and at SOAP's flops, and F/step, for 3 decision arms (1, 6, 2), 3 control arms (3, 4, 5) and the noise twins (7, 8; σ_r) (scale on separate sequences, xsep)". They are submitted to `active/inbox/` (our own design, charter §6), with provenance.
- **Tried before:**
  - ON_HOLD OH1, [OH2], [OH3] and [OH5] (OH3 and OH5 are not settled by this run: their components sit inside OH1-r3, not alone on published SOAP; CE only);
  - `closed/SUMMARY.md` (rules 1–3 above);
  - worker 1's v3 draft;
  - v1 and v2 in `held/oh1/`;
  - active A1 (the stage-2 source) and A5 (a one-step-optimal scale hurts the end loss, theory account (2)).
- **Movement history checked:** OH1 (on hold → revived in held/, owner 2026-11-29). Stuck loop: no.

## Plan (charter §3 stage 4: design; the cost part follows stage 5's rule)

### Where v2's 16.06F/step goes (F = 1.51e8 flops = one forward on the batch; SOAP = 4.14F/step, about 4.2F)
| item | F/step |
|---|---|
| SOAP's own work (fwd+bwd 3F, 4 rotations 0.96F, eigen refresh 0.17F) | 4.13 |
| root test, order 24, full batch, every 10 steps (72.0F / 10) | **7.20** |
| jvp on the fresh batch (a₁, uᵀGu) | **3.00** |
| sampled-output backward for λ, every 2 steps | 1.00 |
| extra rotations (λ halves, transport, filtered-mean back-rotation) | 0.72 |
| **total (logged 16.06)** | **16.05** |

### Arms (`ARMSET=v3`, CE). Common settings: samp / gn / gnd, eta=jvp, xfit=1, **xsep=1**, lean=1 (exact cuts E1 and E2)
The M3 gain needs the two gradient halves rotated every step: +2 rotations, +0.48F, and +2P memory. xsep adds 0F and + min(jsub, 32) data sequences per step.

| arm | role | settings | F/step (count; T4 const analogue) | ×SOAP | data: sequences/step (training + xsep) |
|---|---|---|---|---|---|
| 0 | reference | published SOAP (ce 0.025) | 4.14 | 1 | 32 (1×) |
| 1 | **decision** | gain=pi1, gne=2, edge=none, jsub=32 | 4.13 + 1.24 + 3.00 + 0.48 + 0.02 = **8.87** (8.43 + 0.48) | 2.14 | 64 (2×) |
| 6 | **decision** (rev 4) | gain=pi1, gne=2, edge=none, jsub=8 | 4.13 + 1.24 + 0.75 + 0.48 + 0.02 = **6.62** | 1.60 | 40 (1.25×) |
| 2 | **decision** | gain=pi1, gne=4, edge=none, jsub=8 | 4.13 + 0.62 + 0.75 + 0.48 + 0.02 = **6.00** | 1.45 | 40 (1.25×) |
| 3 | control [OH2 pairing] | arm 2 with gain=const | **5.52** | 1.33 | 40 (1.25×) |
| 4 | control (disclosed etol=0.25, nback=4) | arm 2 with edge=ratio | about **6.27** | 1.51 | 40 (1.25×) |
| 5 | control (Theorem 12 shrink) | arm 2 with ashr=2 | **6.00** | 1.45 | 40 (1.25×) |

Arm 6 is index 6 in `ARMSET=v3` (appended, so indices 0–5 keep their meaning). **Arms 7 and 8 (rev 6, the noise step)** are arms 1 and 2 with lean=0: 9.32F and 6.45F (lean=1 saves 0.45F), with the same data as arms 1 and 2.

**Data is listed next to flops (rev 5).** The OH1-r3 arms read 1.25–2× SOAP's sequences per step: 32 training sequences, plus min(jsub, 32) separate scale sequences under xsep. Every result table reports sequences per step beside F per step (test_oh1.py's summary prints a `seq/st` column). A per-flop comparison is therefore not a per-sample comparison. The data cost is stated, not equalised.

### Predictions (written before the run; end/floor; CE)
- **"At SOAP's flops" is a stand-in (R-H1 b).** It is the arm's 600-step curve read at step k = 600·4.14/X.
  - These arms have no K-dependent quantity (decay=0, no schedule; only the last pool chunk differs), so this equals a K=k run of the same arm.
  - It is not a run designed for that flop budget (for example one with a decay over k steps), so it can overstate the loss of the costlier arms at that budget.
  - SOAP's own value is its mean end over the last 3 evaluations (1.3604); interpolated at its own flops it is 1.3595.
- **Theory admin's prediction** (`held/theory_admin3/gate_oh1_v3.md` §3, written for rev 3, i.e. before xsep). Seed 5, 90% ranges:

| arm | step 600 | at SOAP's flops (stand-in) [step reached] |
|---|---|---|
| 0 SOAP | 1.3604 | 1.3604 |
| 1 | **1.337** (1.315–1.36) | **1.475** (1.44–1.51) [k≈280] |
| 2 | **1.352** (1.33–1.375) | **1.415** (1.385–1.445) [k≈414] |
| 3 const | 1.347 (1.33–1.37) | 1.400 (1.375–1.43) [k≈450] |
| 4 ratio | 1.347 (1.325–1.37) | 1.420 (1.39–1.45) [k≈396] |
| 5 ashr2 | 1.349 (1.325–1.375) | 1.412 (1.38–1.445) [k≈414] |

  - **arm 2 − arm 1:** +0.015 ± 0.01 (3-seed mean). P(within 0.01) = 30%.
  - Paired with SOAP, seeds 5/6/7: arm 1 −0.023 / −0.022 / −0.042; arm 2 −0.008 / −0.007 / −0.027; each ±0.015.
  - P(any non-finite held-out value in a decision arm over 3 seeds) = 5%.
  - All OH1-r3 arms are predicted above SOAP (1.3604) and above tuned Adam (1.3396 [AF4], a reference point, not a bar) at SOAP's flops.
- **Worker's additions for rev 4** (the theory admin did not predict these):
  - **Arm 6:** at step 600, 1.345 (1.325–1.37), i.e. the jsub effect of +0.008. At SOAP's flops (stand-in), 1.425 (1.395–1.455) [k≈375].
  - So arm 6 − arm 1 = +0.008 ± 0.01. Under the rev 6.3 rule (decision on arm 6 − arm 1 only): P(b1) = 40%, P(a) = 35%, P(not resolved) = 25%. The reported arm 2 − arm 6 = +0.007 ± 0.01, and P(> θ, which opens the GG-averaging task) = 35%.
  - **The theory admin's tied-gne prediction (rev 6, the restatement route for F4):** arm 2 − arm 6 = +0.010 ± 0.010.
  - **The theory admin's arm 6 prediction (seed 5)** is 1.345 at step 600 (1.325–1.37), and 1.425 at SOAP's flops (stand-in, about step 375). Its probabilities are P(b1) 40%, P(b2) 35%, P(a) 40%.
  - The theory admin confirmed that xsep restores DESIGN §2's setting.
  - **xsep against xfit:** 0 ± 0.01 at 600, and the same sign in every arm. It removes the pre-fit of the next reading along u (which may have helped the next step's descent), but adds independent data.
- **Controls, the theory admin's numbers as differences from arm 2:** arm 3 −0.005, arm 4 −0.005, arm 5 −0.003; each ±0.012–0.015.

### Cost and wall time
- **Compute:**
  - **Step 1:** 600 × (8.87 + 6.00 + 9.32 + 6.45) F × 1.51e8 = 2.8e12 per seed, so 8.3e12 for 3 seeds. The theory admin's note says about 2e12; the difference is not reconciled here, and 8.3e12 is the count from the F/step table.
  - **Step 2:** 600 × (4.14 + 6.62 + 5.52 + 6.27 + 6.00) F × 1.51e8 = 2.6e12 per seed, so 7.8e12 for 3 seeds.
  - **Total at n = 3:** about 1.6e13. If σ_r > 0.006, add 600 × (8.87 + 6.62 + 6.00 + 4.14) F × 1.51e8 = 2.3e12 per extra seed.
- **Data:** the OH1-r3 arms read + 32 (arm 1) or + 8 (others) separate sequences per step.
- **Wall:** each arm-seed takes about 30–45 s (T4: 3.3–4.5 s per 100 steps) plus about 30 s startup. Sequence drawing for xsep adds a small per-step cost on GPU. **27 lines (12 + 15) on up to 3 lanes run in about 9 rounds, about 12–15 min at n = 3.**

### Code (written at risk on the owner's request, 2026-11-29; matches rev 6)
1. **run_oh1.sh:**
   - `ARMSET=v3` has the 9 arms above (0–6, and the noise twins 7 and 8);
   - `ARMI=i` runs one arm, with files tagged `_a<i>_s<seeds>` so lines do not collide, and replaces `par()`;
   - per-seed completion checks;
   - `summary_s<S>.txt` is written once all arms of a seed are present;
   - `YLOSS` is kept.
2. **oh1.py:** new options `xsep`, and `ktr`, `gdeg` and `kedge` (fixed at 1; other values raise). The defaults leave v2 and earlier arms unchanged. JSON writes are atomic, and `B` is recorded.
4. **Rev 6 (code audit):**
   - run_oh1.sh is rebased on bench 1d697ef: `SCOPE` and `provcmp` are restored, and `$SOAPLR` is used in v2.
   - The contract is pinned: `CONTRACT=bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md`, YCONMD5 is required for ARMSET=v3, and the contract's md5 goes into `prov()`.
   - Stale arm files in OUT are refused.
   - The summary is written atomically (tmp + mv). Each row is labelled with its file name, and B is read from the JSON.
3. **check_t3c.sh and check_t6.sh** (rev 6.3) are the pre-run checks, with exact commands under Run.
4. **The `gain=pi1` with `eta=jvp` path has never been run on GPU.** CPU dry runs are in TESTED.md. T6 and the smoke must exercise it.

### Run (R-H10)
- **Allocation (owner's correction, rev 5):** a node always has 4 GPUs and costs the same whether 1 or 4 are used.
  - So the plan is **one shared 4-GPU interactive node**: OH1-r3's 27 lines (12 + 15 at n = 3) run on **up to 3 lanes** (GPUs), alongside P1/P2 on the others.
  - Each line is one (arm, seed) under its own lane lock (`RUNQ_LOCK` per lane) through the runner's queue. No line spans lanes, so at most 3 OH1-r3 lines run at once.
- **Order:**
  1. Commit oh1.py, run_oh1.sh, test_oh1.py, check_t3c.sh and check_t6.sh to `bench/`, and this contract to `bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md`. The md5s in provenance must match the commit, and each line passes `YCONMD5=<its md5>`.
  2. **T3c** (v3 defaults reproduce the v2 oh1.py of bench 1d697ef exactly, 20 steps, one lane, about 1 min). The exact command, from the repo root, with the lane's GPU in `CUDA_VISIBLE_DEVICES`:
     `RUNQ_LOCK=<lane lock> bs_optimizer/bench/runq.sh OH1_T3c bs_optimizer/bench/check_t3c.sh $SCRATCH/hn_logs/bso_OH1_v3_T3c`
     It passes on "T3C OK". The CPU dry test passed (TESTED.md T13).
  3. **T6** (arms 1, 6 and 2 from bench/run_oh1.sh's list, 100 steps, one lane, about 1 min). It checks that every held-out value is finite and that F/step over steps 20–100 is within 0.05 of 8.87 / 6.62 / 6.00. The command:
     `RUNQ_LOCK=<lane lock> bs_optimizer/bench/runq.sh OH1_T6 bs_optimizer/bench/check_t6.sh $SCRATCH/hn_logs/bso_OH1_v3_T6`
     It passes on "T6 OK". The CPU dry test passed: 8.883 / 6.633 / 6.013.
     The xsep draw cannot change the training batches: `ys.draw` uses only the generator passed to it (`gsep`, seed 7070+seed), and the pool is drawn before training from its own generator. This was checked by code reading.
  4. **A smoke of the exact command,** `SMOKE=20 YCONMD5=<md5> ARMSET=v3 ARMI=1 YSEEDS=5 YLOSS=ce bench/run_oh1.sh 600`, on one lane.
  5. **Step 1 (noise):** 12 lines `YCONMD5=<md5> ARMSET=v3 ARMI=$i YSEEDS=$S YLOSS=ce bench/run_oh1.sh 600` for i in 1, 2, 7, 8 and S in 5, 6, 7. Then compute σ_r and n.
  6. **Step 2:** 15 lines, the same command for i in 0, 3, 4, 5, 6 and S in 5, 6, 7. If n > 3, add lines for arms 0, 1, 2 and 6 at seeds 8 … (n + 4).
- MSE is a later contract.

## Appendix (rev 6.4, 2026-11-29 15:20): diagnostics for the step-1 miss (R-H2b; active admin delta, DIAG lines in OH1r3_active.md)
Step 1 missed the theory admin's prediction (arm 1, seed 5, step 600: 1.4971 against 1.337). The theory admin's R-H2b (held/theory_admin3/oh1r3_miss.md) names the per-direction clipped pi1 gain estimator as the likely cause and the separate-sequence read (xsep) as the open alternative. The main run (step 2) stays held until this is explained. Two diagnostic arms, run in parallel, seed 5, CE, 600 steps, each ~8e11 flops and ~70 s on one lane, each after a SMOKE=20 of the same command:
- **arm 9** = arm 1 with gain=pool (the pooled gain estimate). Theory prediction: 1.345 (1.33–1.37), P(≤ 1.37) = 75%.
- **arm 10** = arm 1 with xsep=0 (scale read on the next training batch, xfit, as v2). Theory prediction: 1.490 (1.45–1.52), P(≤ 1.37) = 10%: the pi1 estimator is still in it and xsep should be near neutral.
Reading: arm 9 recovering (≤ 1.37) and arm 10 not → the gain estimator; arm 10 recovering and arm 9 not → xsep; both → both matter (a 2×2 follows only then); neither → neither, R-H2b continues. These are diagnostics: they change nothing in the method and decide only what step 2 runs. Labels: 1 seed, preliminary, conditional on SOAP's memory constants.
