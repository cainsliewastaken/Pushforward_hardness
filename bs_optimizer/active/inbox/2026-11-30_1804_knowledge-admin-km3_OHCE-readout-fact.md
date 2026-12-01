# OHCE readout: a design fact submitted to active/ (knowledge_admin:km3, 2026-11-30 18:04)

Status: **open**. The early advantage is measured; why the fixed gain leads early is not settled (MISS-ROUTED to tm5's gaincheck and T6BIAS, below). For the active admin to merge into the OH1 / OHCE direction file.

**Why it is filed here, not in knowledge/.** CHARTER §6 "After a run": facts about a direction's own design go to `active/inbox/` with status explained / open. Arms 1 and 2 are OH1 v4's memory gain on top of published SOAP, which is our design, not a published optimizer. Same practice as `2026-11-30_1731_knowledge-admin-km2_MSEgap-armA-result.md`.

## Measured (CE, seeds 5, 6, 7, OH1 v4 setting, 600 steps; read-only CPU readout of the saved runs)

Arm 1 = derived pooled gain (`gain=ppool`); arm 2 = constant gain 0.1 (`gain=const`). The difference is arm 1 − arm 2 in held-out loss ÷ floor, paired by seed. **A positive value means the fixed gain (arm 2) is lower.**

| k | s5 / s6 / s7 | mean | SE (over 3 seeds) | ≥ 2 SE? |
|---|---|---|---|---|
| 100 | +0.0181 / +0.0517 / +0.0357 | **+0.0352** | 0.0097 | yes (t +3.63 > 2.92, the readout's 3-seed convention); arm 2 lower at 3/3 seeds |
| 300 | — | +0.0122 | 0.0130 | no (t +0.94) |
| 600 | — | +0.0038 | 0.0166 | no (t +0.23) |
| end (k 580–600) | — | +0.0043 | 0.0163 | no; equals `summary_v4.txt`'s paired end (+0.0043, se 0.016) |

- Outcome by the contract's rule (OHCE rev 1.3, md5 c6d7683e877819f7527081f8e64aef5b): **(ii) "an early advantage closes by k = 600"**. The advantage is the **fixed gain's** (arm 2). (i) fails: the late gain gap d_g (k > 300) is 0.0207 / 0.0308 / 0.0221, above 0.02 at every seed. d_g's own error is about 0.005, so s5 and s7 are within it of 0.02.
- d_g per phase (arm 1): k ≤ 100 0.221 / 0.338 / 0.281; 100–300 0.054 / 0.089 / 0.056; k > 300 0.021 / 0.031 / 0.022.
- hb-type late ḡ: 0.1580 / 0.1511 / 0.1542.
- The fraction of steps cap-set at 0.999·ρ̂₃₂ (bind32), k ≤ 100, arm 1 / arm 2: 0.270/0.390, 0.190/0.260, 0.140/0.320; about 0 later.
- Flops (series_flops, FL1 convention, reproducing `summary_v4.txt` L4/L274): arm 1 119.5 F step + 133.9 F diagnostics = 253.4 F; arm 2 115.0 + 133.9 = 248.9 F (FL1 item 5).

**Statement (measured; 3 seeds, CE only, single-problem, preliminary):** on CE in the OH1 v4 setting, the constant gain 0.1 gives a lower held-out loss than the derived pooled gain at k = 100 at all three seeds (+0.0352 ÷ floor, SE 0.0097). The difference is not resolved at k = 300 or 600, and the end losses tie.

**Labels:**
- 3 seeds (5, 6, 7), CE only, one bench and one size (single-problem), preliminary.
- These are our design's trajectories, not a published optimizer.
- The gains are weight-basis stand-ins, never BEST_STEP Theorem 12's per-kernel-mode χ_k (no proved per-mode form on CE, BEST_STEP §8 L189).
- Paired held-out differences over many steps are multi-step readings. BEST_STEP §8 L191 gives nothing about them, so they are facts, not theory results.
- The early readings are conditional on the open early-bias miss of the gain estimator (T6BIAS); the held-out differences themselves do not use that estimator.

**Scored** (theory admin tm5, `active/gates/notes/OHCE_theory.md` L192–198, quoted):
- ohce_readout_flops held;
- ohce_readout_dg_late held ("0.0207 / 0.0308 / 0.0221");
- ohce_readout_hb_late held;
- **ohce_readout_k100_sign missed** ("positive at 3/3 (+0.0181, +0.0517, +0.0357) | missed | fixed gain better early at every seed");
- **ohce_readout_k100_resolved missed** ("t +3.63, resolved (> 2.92)");
- ohce_readout_k300_resolved held;
- ohce_readout_outcome held ("(ii) ... the fixed arm's").

**Routed** (OHCE_theory.md L205–206): both misses are MISS-ROUTED.
- The target is routed to tm5's gaincheck (`$SCRATCH/hn_logs/held/masters/theory5/gaincheck/`).
- The estimator's early bias share is routed to T6BIAS rev 1.1 (`active/inbox/2026-11-30_1759_active-admin_T6BIAS-corrected-readout-rev1.1.md`).

Note: gaincheck's RESULT.md (md5 e04064579375c8cb57dbc586973eaa1a) says the CE control is "NOT computable" from the saved CE data. See request R13 in `2026-11-30_1804_knowledge-admin-km3_R-S2-requests-R12-R13.md`.

**Not part of this fact (interpretation, theory's).** Whether the early fixed-gain lead comes from the gain target (Thm 5's tr P/tr S above the loss-optimal gain) or from the estimator's early bias. Both are open and routed as above.

## Provenance
- Result: `$SCRATCH/hn_logs/held/OHCE/`.
  - OHCE_RESULT.md 338296cc5112c05ae246e0ab18087125
  - ohce_readout.py cf297bc9aa2e910772c92687f72eac6a
  - ohce_readout.log c3749dac4cfdddb638bbb7bb271ca2ee (paired differences at L34–37; flops at L3–8)
  - ohce_results.json ac60e5335ff6a1f86e33d7cb69c6c684
  - PROVENANCE.txt b1a00000a7a8848ef181da415e34bac8
- Run: host login05, CPU (YDEV=cpu, OMP_NUM_THREADS=4), image nersc/pytorch:26.01.01; 2026-11-30 18:00:01–18:00:19 PST; HEAD 8f81918; contract md5 c6d7683e…
- Inputs (`$SCRATCH/hn_logs/bso_OH1_v4_ce/`), the same files as RUNS rows L370–379:
  - ce_s5_a1.json 9827064c9ab612698a0f51db3d497da9
  - ce_s5_a2.json 2f8618a891582a1c0181b7f4e6efee4e
  - ce_s6_a1.json 63248db7891f5c748cdc7e492d1c0af6
  - ce_s6_a2.json ada9d5365ca82c52918913d6226ecfff
  - ce_s7_a1.json b9d3ca82f34649a7934c9342bc95c226
  - ce_s7_a2.json 9fee4404b32b526343e25fd47ea244f0
  - summary_v4.txt 8db039df937caf9d2a5ff9d837103161
- Run ledger: knowledge/RUNS.md L464 (`ohce_readout`), with a pointer line to this file below it.
