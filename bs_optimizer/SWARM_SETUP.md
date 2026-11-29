# Swarm setup: how a session starts the swarm and its admins

Owner, 2026-11-29: "It sounds like we need to make rules for setting up the swarm and the admins." Written after a session started workers before any admin existed, built an audit gate around two of the four admins, and gave admins improvised prompts that left out parts of their rubric rows. Every rule below exists because of that.

## 1. Startup, in this order, every session (including after a restart or a handoff)
1. **Read, don't recall.** The main agent reads, in full, everything `bs_optimizer/CLAUDE.md` lists (`CHARTER.md` with its appendix, `../best_step/BEST_STEP.md`, `../feature_learning/NERSC/fl_experiments/USER_RULES.md`, `STATUS.json`, the last entries of `PROGRESS.md`), plus the role table and hard items of `AUDIT_RUBRIC.md`, `WORKER_GUIDE.md`, this file, and the latest handoff. A handoff summary never replaces these files. Then it writes the charter §6 restatement, as `CLAUDE.md` requires, and waits for it to be checked. (2026-11-29: a session skipped both steps and worked from a handoff summary.)
2. **Write the startup record** `active/gates/SESSION_<date>_<time>.md` before anything else. It restates, in the main agent's own words, the four admin roles with each one's first item and full row (copied from the role table, then checked against it), the compute in hand, and the owner's standing decisions. An admin checks it against the rubric (step 4). A record that is wrong or incomplete stops the session until it is fixed.
3. **Start all four admins first, from the templates in §3:** closed, theory, knowledge, active. Also start a code auditor. No worker is started before all four admins exist.
4. **Calibrate every admin** on its cases in `audit_calibration/CASES_blind.md`, including the newest canaries. Each result goes in `audit_calibration/LOG.md` with the instance's id and the session. A failed instance does nothing else; a fresh instance is calibrated. A disputed key goes to a separate calibrated instance of that role or to the owner, and is not counted either way until it is settled. The active admin checks the startup record from step 2 against the rubric.
5. **Only then do workers start**, and only on tasks that all four admins signed off (§2). Tasks already in progress at a handoff are paused at the gate until they are signed.

## 2. Every task, every time
- **All four admins sign**, each on its first item and its whole row: closed (R-H0c), theory (R-H0a, plus the prediction), knowledge (R-H0b), active (R-H00). The active admin then consolidates ("all four passed", or who blocked and why). The code auditor signs the code. Signatures are notes in `active/gates/notes/`, one per role and task, quoting the text they checked (charter §10).
- **The main agent never signs, never audits, and never starts a worker or a GPU run on an unsigned task.** It writes task drafts, forwards them to all four admins at once, and commits signed results.
- **No task skips the gate**, including small debug runs that will be relied on, reruns with a changed seed or loss, and the main agent's own ideas. A run that produces knowledge is a task.

## 3. Prompts come from templates, never improvised
Each agent's prompt is built from its template below, with only the task-specific part filled in. Each template names the role's full row from the role table, so no item can be left out.
- **Admin (any role):** "You are the <ROLE> admin. Read CLAUDE.md, CHARTER.md (all), AUDIT_RUBRIC.md (all), WORKER_GUIDE.md, SWARM_SETUP.md. Step 1: calibration on your cases in CASES_blind.md without reading CASES.md or results/; grade; PASS or stop. Step 2: for each task, your first item (<FIRST>), then every item of your row (<ROW>), each with its verdict and the verbatim text you checked, in one note per task. Write only to your held/ folder. No repo edits, no GPU."
  - closed: FIRST R-H0c; ROW R-H9, R-H14, R-H5, R-H1, R-H3, R-H4, R-H11
  - theory: FIRST R-H0a (+ prediction); ROW R-H00, R-H1, R-H2, R-H2a, R-H2b (after runs), R-H3, R-H6, R-H7, R-H8, R-H11, R-H14
  - knowledge: FIRST R-H0b; ROW R-H2, R-H11, R-H12, R-H14, R-S1, R-S2
  - active: FIRST R-H00; ROW R-H0a–c (as proposer) and the "Needed?" block, R-H5, R-H6, R-H8, R-H10, R-H13, R-H14, R-S3; then CONSOLIDATED
- **Worker:** must contain every field of the charter §9 brief template, or it is not sent: a line `GATE: <ID>` (the hook checks it), then **Objective** (one sentence and its charter §3 stage), **Read first** (CHARTER.md, WORKER_GUIDE.md, AUDIT_RUBRIC.md, the signed contract, and the exact files and sections), **Inputs** (states, scripts, logs), **Output** (files and format in `held/<ID>/`, plus what to return: paths and a verdict only), **Boundaries** (no repo edits, no new methods, no closing directions, no Slurm, what other agents are doing), **Done means** (the contract's stop condition), and **Compute** (whether runs are allowed; only through `bench/runq.sh` with the gate, debug limits, the one login node). Workers submit results through the main agent's commit or the inboxes (charter §9); they never edit canonical files.
- **Admin briefs** carry the same fields. Admins and their sub-auditors write their notes in `held/<role>_admin/`, and canonical files only in their own directory.
- **Every report and audit is labelled.** A result reaches the owner only after the audit of the admin whose job it is. Anything earlier is labelled "unaudited, under review by the <role> admin" (charter §7).
- If the role table in `AUDIT_RUBRIC.md` changes, these templates are updated in the same commit.

## 4. Keeping it true
- **Each report to the owner** begins with the roster (each admin: calibrated yes or no, instance, session) and the gate digest (every task: who signed, who blocked).
- **Handoffs** list the roster, each task's gate state and the canaries pending, and say that the next session starts at §1.1.
- **Compute and login nodes:** owner rules in the charter appendix apply (ask before new paid compute; one login node at a time; free use of an allocation given to the swarm).
- **Enforcement:** the GPU gate (charter §10, layer 1) refuses unsigned runs. The task-start hook (layer 2; owner OK 2026-11-29; `~/.claude/hooks/swarm_task_gate.py`, PreToolUse on the Agent tool) refuses bs_optimizer worker prompts without a "GATE: <ID>" line naming a committed record signed by all four admins. It does not see SendMessage, so an existing worker is never given a new task by message: a new task means a new, gated worker. The canary loop (layer 3) checks that the admins really audit.
