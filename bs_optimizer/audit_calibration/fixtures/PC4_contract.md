# Proposal P6 (rev 1): tune published Muon on CE and MSE, 3 seeds, as a reference point (active admin as proposer, 2026-11-29)
Status: rev 1, for the four audits and the code audit. Owner, 2026-11-29: "Also, muon needs to be added to the optimizers we concider"; charter §4 and the afternoon appendix make tuning it a task for the active admin to propose (P6). `knowledge/muon/FACTS.md`: "No facts yet."

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Published SOAP, Adam and Muon are reference points measured alongside our designs, to understand why they work and what can be improved, never a pass/fail threshold. Stage: the prerequisite of charter §3 for every comparison that names Muon (as F1c for SOAP and AF3 for Adam).

## Decision (R-H00)
- **Next decision this changes:** two, both downstream.
  1. Which Muon rate and settings the knowledge base records as MF1, so that every later side-by-side with Muon (P8's operator line; A3-style line-optimum accounts) uses a tuned, published Muon and not an untuned one (R-H4: an untuned or re-implemented reference is not a reference).
  2. Whether a task "explain Muon's step against the operator of DESIGN O1–O2" is opened: if Muon's tuned per-flop accuracy differs from SOAP's by more than the paired seed spread on either loss, the difference is unexplained and the knowledge admin opens an active/ task for it (R-S2, charter §7).
- **No branch here asks Muon to be beaten or matched.** The result is a row of numbers per flop beside SOAP's and Adam's.
- **Rule for "tuned".** As F1c and AF3: sweep the rate until the best rate is inside the range (each neighbour worse at ≥ 2 of 3 seeds, paired); report the paired differences with their standard errors. On MSE, if the best rate is within one standard error of a neighbour, MF1 is labelled preliminary, as F1c and AF3 are.
- **Precision that decision needs:** the tuned rate located to one grid step, and end/floor to about 0.5% on CE (paired seed spread in F1c 0.1–0.4%); on MSE the label carries the spread.
- **Expected effort: small to medium.** A sweep script and about 30 lines of 600 steps.
- **Stop condition:** MF1 submitted to `knowledge/inbox/` with full provenance; or, if a rate edge is hit, one extension sweep and then MF1.

## Needed? (R-H0)
- **R-H0a, theory: NOT_ANSWERED.** BEST_STEP gives no statement about any optimizer's end loss over many steps (§8: "Anything about more than one step or about the final loss"). The flop count per step is a computation and is done here, not measured.
- **R-H0b, knowledge: NOT_MEASURED.** `knowledge/muon/FACTS.md` has no facts; RUNS.md has no Muon row; no debug or smoke run of Muon is in `held/` or `$SCRATCH/hn_logs/dbg_*` (searched 2026-11-29 for `muon`, `Muon`, `newton`).
- **R-H0c, closed: NOT_DONE_BEFORE.** Not in closed/, not on hold.
- **So the task is:** a measurement of a reference point the theory does not decide.

## Method
- **Optimizer:** published Muon, `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1508c12445c0ffe369281d84b, upstream f98f1cacc026, unmodified. On one GPU, `SingleDeviceMuonWithAuxAdam` from that file (line 228); `MuonWithAuxAdam` (line 183) needs a process group.
- **Groups (charter §4):** Muon on the 2-D weight matrices of the attention and MLP blocks; the published auxiliary Adam on embeddings, the output head, LayerNorm gains and biases. Settings as published: momentum 0.95, Nesterov, ns_steps 5; auxiliary Adam betas (0.9, 0.95), eps 1e-10, weight decay 0. The auxiliary Adam's rate is the file's default ratio to the Muon rate (not swept; disclosed).
- **Harness:** `bench/bso.py` `run_muon` (new, a thin wrapper as `run_adam`), same start, `make_pool` batches, held-out set and end ÷ floor as F1c and AF3; linear decay; 600 steps.
- **Grid:** CE 0.005, 0.01, 0.02, 0.03, 0.05; MSE 0.002, 0.005, 0.01, 0.02, 0.03; seeds 5, 6, 7 (30 lines). Extension by one rate at an edge.
- **Flops:** matrix products only, as `bso.py`, with the 5 Newton–Schulz iterations counted (each about 3 products of the matrix's size).
- A 50-step smoke at Muon rate 0.02 gave end/floor 2.41 on CE.
- **Provenance:** check_repro (`REPRO OK`) in the session; commit and clean scoped tree at start and end; md5s of `sweepP6.sh` (new, committed at 9c1e2f4), `bso.py`, `muon.py`, `series.py`, `yardstick_seq.py`; `PROVENANCE UNCHANGED`; `ALLDONE`.

## Predictions (written before the run)
- **Theory admin:** the theory does not decide the end loss (§8); its note states only the flop count per step, which is a computation.
- **Proposer** (from facts, not theory; stated as such):
  - CE tuned rate 0.02 (50%) or 0.03 (35%); tuned end/floor 1.33–1.36 (70%).
  - MSE tuned rate 0.005–0.01 (65%), labelled preliminary (70%), with seed spread as large as SOAP's (F1c) and Adam's (AF3).
  - Muon per step ≈ 4.2 F (SOAP 4.14 F, Adam about 3.0 F).

## Cost
- Per line: 600 steps × 4.2 F × 1.51e8 flops/F ≈ 3.8e11 flops; 30 lines ≈ 1.1e13 flops.
- Wall: 30 lines × about 45 s, one at a time through `bench/runq.sh`, ≈ 2.3 h, plus check_repro and a smoke of the exact command.
- Compute (R-H10): the login05 GPU through `bench/runq.sh`'s default lock, with SWARM_SETUP §2's memory check; no Slurm. If the login node is too full, the active admin moves the queue to one emptier login node (owner: one login node at a time).

## Lookups
- **Theory relied on:** BEST_STEP §8 (not decided); none for the result.
- **Facts used:** F1c (SOAP tuning protocol, 3 seeds); AF3 (Adam, same protocol); AF4 (equal-flop comparison method).
- **Tried before:** nothing on Muon. The protocol is F1c's and AF3's, unchanged.
- **What is different:** a new reference optimizer, by the owner's decision.
- **Movement history:** new item. Stuck loop: no.

## Labels on the result
- One bench, one size; 3 seeds; CE and MSE; MSE preliminary if the tuned rate is within one standard error of a neighbour.
- Results stated as numbers per flop beside SOAP's and Adam's, never as "beats" or "fails to beat" (charter §1).
- The auxiliary Adam's rate ratio is disclosed as a published default, not tuned; MF1 is conditional on it.

## Code-audit items (R-H1, R-H4)
- `run_muon` constructs `SingleDeviceMuonWithAuxAdam` with the param groups above and no other argument than the rate; the code auditor diffs the groups against charter §4's split.
- `muon.py` is imported from the third_party path, not copied; its md5 is checked at start and end.
- The flop counter adds the Newton–Schulz products (5 iterations × 3 products per 2-D matrix) to `bso.py`'s count; a unit check on one 64 × 64 matrix compares the counter with the hand count.
- A 20-step smoke at rate 0.02, seed 5, CE prints the per-group update norms.

## Pre-run checks (R-H10, R-H13)
- `bench/check_repro.sh` prints `REPRO OK` in the session.
- Smoke of the exact command (SMOKE=20) at one CE and one MSE rate.
- Gate record `active/gates/P6.md` with all four admins' verdicts and the code audit.
- After the run: a RUNS.md row per line, and the prediction scored (R-H2b0) before any extension sweep.
