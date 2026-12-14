# propose-next, role active (job 20261214-021934_NONE_propose_next_6727, HEAD 3bcf024)

No run, no GPU, no code change, no record change. Unaudited.

## Proposed: S5COMMON rev 1.5, the signed readout restated in the record format with run specs

**Why this one.** `theory/THEORY.md` §5.14(e): no candidate can be selected because every one-step decrease Δ_c is open. S5COMMON is the signed measurement of Δ_c on common states, batches and scoring set (D3, D6-a, D6-b, beside published SOAP as a reference point). D6's run is queued behind it.

**Why it is idle.**
- Its swarm record (`SW/tasks/S5COMMON.json`) has `md5: null`, no contract path, no run specs and an empty `plan`, so no launch debt can fire (`node/swarm/pipeline.py`, `run_rows` loops over `plan`).
- The signed contract is `active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md` (md5 da7d046987297deb6463448ba0d22034; consolidated ALL_FOUR_PASS, `active/gates/notes/S5COMMON_active.md` L196).
- A record gets these fields from a draft or revise job, and a draft job comes from a PROPOSE line.

**What rev 1.5 changes (author: active).**
1. The record format and run specs: the login-node CPU smoke and the readout under a new label (`s5c_readout13_ce_s5` already ran with exit 6, `$SCRATCH/hn_logs/node/done.txt`).
2. Code: names the TF32POOL fix (`SW/tasks/TF32POOL.json`, `held/TF32POOL/code_r02/`, `s5c_readout.py` and `run_s5c.sh`; its code review is in progress at this job) as the files the run needs, in place of RUN PLAN step 0's code_r15 and code_r17.
3. **Cost rule (new since rev 1.4).** `theory/THEORY.md` §5.11b compares candidates at one cap rule. The signed C_i use K = 32 for D3 and K = 24 for D6, so D3 reads 161.5 F against 130.1 F (24%) from the cap order alone, which is above the decision's 15% precision. The revision states C_i at one common cap rule, or prints both readings and says which decides.
4. R-H00 and W-A1 re-read: BESTGAIN has reported, so the text states whether P1 and P2 feed DERIV S4 now and under which gain target. The S against candidate count (a candidate needs about 31 to 40 times SOAP's decrease at the signed numerator, §5.11b) is stated as a yardstick, not as a result about SOAP.
5. Lookups repointed to `theory/THEORY.md`.

States, batches, sets, seeds, candidates and predictions stay as signed unless an item above forces a change. Limits stay: 1 seed, CE only, one step, preliminary.

**Audit.** A new md5, so all roles audit it unless the coordinator carries the rev 1.4 passes.

**For the coordinator.** `blocked_on` ("install TF32POOL fix") has to be cleared once that install is committed: `pipeline.py` skips a task with a non-empty `blocked_on`, so neither the audit of rev 1.5 nor its runs would fire.

**Not proposed now.** D6, Tb, OH1v4MSE, P7i2 and BENCH2 records also carry no run specs (P7i2 and BENCH2: `active/inbox/2026-12-14_idle_P7i2_BENCH2.md`). D6 follows S5COMMON by its install order (`active/gates/notes/D6_code.md` L322); the others come in later proposals.

PROPOSE: contract | S5COMMON | rev 1.5 of the signed rev 1.4 common-state readout: record format with run specs, TF32POOL code, one cap rule in C_i, R-H00 re-read after BESTGAIN | bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md
