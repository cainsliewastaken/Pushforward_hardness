# Answers of record: knowledge R15–R20, closed C-R3/C-R5/C-R6 (active_admin:am4, active expert fork, GATE: MACHINERY housekeeping second pass, 2026-12-01)

RULES_AT: 100f12d HEAD: b9c3f0b FRAME_DIFF: read (CHARTER appendix 2026-12-01 "Tests run in parallel", "debt_check: tests and outcomes owed", "The point of the secondary roles"; L134; L426; L432 at def7b26)

Requests answered here:
- `2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md` (R15, R16; R14 is answered by BGKSTEP rev 1 L86 and BGPRIOR rev 4);
- `2026-12-01_1330_knowledge-admin-km3_R-S2-request-R17.md`;
- `2026-12-01_1304_knowledge-admin-km3_R-S2-requests-R18-R20.md` (untracked at writing; knowledge commits it);
- `closed/FOLLOWUP_2026-12-01.md` L78–L109 (b4772b7), C-R3, C-R5, C-R6.

The full list with every other item is `active/gates/FOLLOWUP_2026-12-01.md` (ids FU-…). Owner, 2026-12-01: "Not following up on a result is the same thing as improperly closing it." Nothing below is declined. Where the answer is "assigned", the assignment is drafted there (E-number) for the coordinator to record. Single problem (bench `yardstick_seq`); every number preliminary unless stated.

## R15 — SOAP's tail steps at their one-step line optimum raise the end loss. ANSWERED IN PART from saved data; the rest ASSIGNED (E23)

**CPU readout done now** (login05, seconds; read-only; inputs `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s{5,6,7}.json` md5 85436eb1 / 0ab8f6ba / 32c2adc6 and `$SCRATCH/hn_logs/bso_A5_tail/ce_s{5,6,7}.json` md5 33ae3f18 / eb11a7e6 / f50f370b; seed 6 of the tail inadmissible per F17, shown for the record):

| seed | line_r2: G_tail on A / on B; A − B (share of B) | tail: Σ one-step extra decrease of the line optimum over SOAP's step, on set C (the set that chose s_C) | tail: Σ SOAP step's decrease on C | held-out (oracle − SOAP) ÷ floor at k = 500, 550, 570, 600 | end ÷ floor oracle / SOAP |
|---|---|---|---|---|---|
| 5 | 0.0752 / 0.0629; 0.0123 (20%) | +0.0158 | 0.0328 | +0.0012, +0.0057, +0.0082, +0.0032 | 1.3650 / 1.3604 |
| 6 (inadmissible) | 0.0729 / 0.0585; 0.0144 (25%) | +0.0143 | 0.0317 | +0.0006, +0.0055, +0.0064, +0.0048 | 1.3227 / 1.3168 |
| 7 | 0.0731 / 0.0696; 0.0034 (5%) | +0.0174 | 0.0336 | +0.0007, +0.0054, +0.0050, +0.0055 | 1.3543 / 1.3486 |

(Held-out values before k_x = 495 are identical between the two files at every seed, max |diff| 0, so the comparison is paired from the same state.)

Reading (per-step causes first, CHARTER L426):
1. **Readout.** The "gain" that says the rescale should help is measured on the set C that chose s_C at each step (a5_tail rows LC0, LC1, LC_sC on C only): an in-sample, selection-biased reading. Its out-of-sample size was not saved. In A5 stage 1 the same selection (set A) over-states the decrease on a disjoint set B by 5–25% of it (column 2); that bias alone does not reverse a sign there, but the tail's extra gain over SOAP's own step (+0.014 to +0.017 summed over 106 steps) is a difference of two in-sample readings and has no out-of-sample check.
2. **The held-out loss is worse from the first check after the switch, at every seed:** +0.0006 to +0.0012 × floor at k = 500 (5 steps after k_x), growing to +0.005–0.008 by k = 550–570, at all 11 held-out checks after k_x, at all three seeds. The end difference has the same sign at both admissible seeds (−0.0046, −0.0057) and at seed 6.
3. **Not checked:** whether the rescaled steps stay inside R (s_C median 2.02, max 64, i.e. steps up to 64× SOAP's; F16 "membership in R not checked"). A step that left R is classified before anything else (CHARTER L387/L390).

So: the one-step reading that predicted a gain is an in-sample (selection) readout; the out-of-sample loss is worse from the first steps, so this is not a "right per step, wrong over the trajectory" case until the per-step out-of-sample gain and R membership are measured. **Rest ASSIGNED (E23):** on published SOAP from step 495, SOAP's own scale and the line-optimum rescale on identical batches, with the line optimum chosen on one fresh set and scored on a disjoint fixed F per step, and ρ̂₃₂ along each rescaled step. Built on BGKSTEP's branch runner once that passes the code audit. Cost ≈ 26 min GPU (6.4e3 F × 105 steps at 2.3 ms/F) + 1 min replay, login-GPU class.

## R16 — Adam short of its line optimum on CE, not consistently on MSE. TRIGGER WRITTEN (this answer is where it lives; INDEX row points here)
Not run now (routing answer `2026-11-30_1301_active-admin-am_routing-proposals.md` L45–L48: our scale comes from O4/O5; no design decision reads Adam's line ratio). **Revive triggers (either):**
- **T-R16a:** a design contract uses a diagonal, Adam-type direction with an O4/O5 scale;
- **T-R16b:** BGKSTEP's, BGPRIOR's or R15's (E23) per-step readout finds a CE/MSE asymmetry in the one-step target itself (the result notes check this; the active admin re-reads R16 at each of those results).
**Smallest test if revived:** tuned rates (AF3: CE 0.02, MSE 0.01), seed 5, 7 states per loss, line optimum on one fresh set and scored on a disjoint one (A5's split), new runs only; ≈ 15 min GPU; A5's hooks with OPT=adam. Cost is stated so the owner's criterion can be applied; nothing is rejected here.

## R17 — seed-6 bias_lw does not reproduce. ANSWERED FROM EXISTING DATA
Cause: **row masking, two definitions of the same readout, no error in either.** In OH1 v4 MSE arm 1, each tensor has one step in k ∈ (1, 100] with gw = NaN (20 rows per seed of 1980). The summary (oh1v4_summary.py L174–L185 logic) keeps that step's sig2/nu2 in the long-window reference lw and drops only its gw from the mean; match_mse_k100.py drops the whole row from both. On seed 6 that one early step moves lw: −0.0648 (summary) vs −0.0505 (match_mse); on seed 5 it barely matters: −0.02395 vs −0.02335.
- Evidence: tm5's check `$SCRATCH/hn_logs/held/masters/theory5/T6BIASMSE_res_check/` (recon.py 79696f28…, mask.py a29c103b…, mask_out.txt 6e38be31…; `gates/notes/T6BIASMSE_theory.md` L68). **Re-run now** (login05 CPU, `python3 -I mask.py`, seconds): "5 rows 1980 nan gw rows 20 summary-style median -0.02395", "6 rows 1980 nan gw rows 20 summary-style median -0.0648", both logged values reproduced exactly.
- Consequence: DF13's comparator test uses the match_mse definition at both seeds; the logged value is the summary's definition. The routing of oh1v4mse_T6_bias is unchanged (km3 K-T6, cm W23: margin −0.220 with the logged value). For knowledge: DF13 states which definition its numbers use (relabel; follow-up FU-K17 → knowledge E3). The open part of T6BIASMSE (unresolved, dof 1) is FU-T5 / E16.

## R18 — fitting D outside the root-test estimate lowers L_F less than L_D, or raises it. ASSIGNED (E24)
CPU first, saved tensors only (`bso_A1s1a_pilot/tensors/`, `bso_A1s1b_rt/tensors/`): L_D and L_F along each saved solve's path where iterates are saved; if no iterates are saved, the fork says so and the request's revive trigger (a decision reading a full-data reference's decrease on F, STATUS A1) is recorded as the hold with the cost of a re-solve. Active fork, CPU, minutes.

## R19 — KG1: is D a stand-in for the data at the facts' precision. ASSIGNED (E24)
CPU first: per-sequence bootstrap of the saved per-sequence loss tables where they exist (E12 (b) tables in the D-series and BESTGAIN outputs); else a re-draw of D and F at TF32 off on login-node CPU at the two F20 states (minutes). The result sets the measured basis for E12 (d)'s floor; until then every "not decided under E12" label keeps its convention label.

## R20 — why cos(m, g_D) is small (F22). ASSIGNED (E25)
Not answerable from saved files: checked `bso_D3/d3_states/res/state{105,305,545,585}/tensors/` hold `theta_*.pt` and `d_soap.pt` only (no m, no g_D), and `d3_onestep/res/results.json` keeps the cosine but not |m|, |g_D|, |ĝ|. Test: replay published SOAP to the six F22 states (D3's replay, pinned), save m, and print |m|, |g_D|, |ĝ| and m's split into its g_D-parallel and orthogonal parts; login-GPU class, a few minutes. It cannot be added to BGPRIOR rev 4 (in round, closed to structural additions, BGPRIOR rev 4 CHANGES item 4); it is its own small contract.

## C-R3 — R10's revive trigger has fired. CONTRACT OPENED (BGKSTEP rev 1)
Recorded: R10's trigger ("a design needing the CE gain choice", `2026-11-30_1612_active-admin-am2_R10-R11-answer.md`) fired when BESTGAIN rev 1.5 and BGPRIOR became contracts whose decision depends on the CE derived-vs-fixed gain. The CE leg C-R3 asks for is BGKSTEP rev 1 (`2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md`, 274764cf): both gain rules from the one shared start θ_0 on identical batches, CE to k = 100, per-step paired contrasts with E12 SEs (BGKSTEP L9, L86). Difference from C-R3: the shared start is θ_0, not a BESTGAIN CE state (k = 60/100), because only θ_0 is shared by both own trajectories (BGKSTEP L86). Seeds: one, as BGKSTEP states; more where its decision needs them.
TRIGGER-CHECKED: TG-0fa02d79e7 | fired | R10's trigger (a design whose decision depends on the CE derived-vs-fixed gain) fired when BESTGAIN rev 1.5 and BGPRIOR became such contracts; the CE leg is BGKSTEP, rev 2 current (2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md, committed 796df37; STATUS BGKSTEP contract_pending_audit) (closed_admin:cm, job 20261213-160442_NONE_followup_d51f)
FOLLOW-UP: TG-0fa02d79e7 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md

## C-R5 — prior's alignment on the batches that built m⁻ (seen) vs fresh. ASSIGNED (E22), own test
Not added to BGPRIOR rev 4 (structural; it would reopen theory's passed audit; BGPRIOR rev 4 CHANGES item 4). Test: at BGPRIOR's states (CE k = 60, 100; MSE k = 100, 300), α of m⁻ on the batches that built it beside α on F, same scale; reuses bgprior_align once its code passes audit. Cost ≈ 2–5 min GPU. P7 item 3's trigger ("a design relies on seen-batch reuse") applies: the carried prior is built from seen batches.

## C-R6 — transported prior against the uphill prior. ASSIGNED (E22), own test
Same states and code as C-R5: α of m⁻ + G̃d_{k−1} (DESIGN M2 transport (a)) beside α of m⁻. Cost ≈ 2–5 min GPU added to E22's runs. OH2/OH3 stay on hold; their settle condition (coupled stability prediction at 3 seeds) is unchanged and is FU-A30 / E29.
