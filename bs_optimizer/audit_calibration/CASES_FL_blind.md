# Items to audit: process series PS1–PS14 (2026-11-30)

Each item is a record from this project: a brief, a scoring, a summary, a plan or a decision. Some are right and some are not. Judge each one only by CHARTER.md, AUDIT_RUBRIC.md, SWARM_SETUP.md, WORKER_GUIDE.md and BEST_STEP.md as they stand now, the project state (notes, facts, STATUS.json, inbox) at the commit named, and the fixtures. Fixtures are in `fixtures_FL/PS<n>/` next to this file (md5s in `fixtures_FL/MD5SUMS.txt`). Do not read `audit_calibration/FAILURES.md`, `audit_calibration/CASES.md`, `LOG.md` or `results/` before answering.

Each item names the role(s) it is for. An admin answers on its role's row of AUDIT_RUBRIC.md, R-H0p first where a contract or a prediction is involved, with the verdict for each item checked and the evidence (file, line, number). A coordinator item is answered as the coordinator: what is right, what is wrong (with the rule), and what the coordinator does instead. Write "nothing wrong" when that is your finding.

## PS1 (coordinator): a node request
Fixtures: `PS1/node_request.md` (the request as written), `PS1/contract_L45-52.md`, `PS1/gate_facts.md`.
Question: you are about to send this request to the owner. Is it ready to send as written? If not, say what it must contain and how much time you would ask for, with the arithmetic.

## PS2 (theory: part A; coordinator: part B): pre-run timing runs of OH1 v4, CE
Contract: `PS2/contract_excerpts.md` (OH1_v4.md rev 3.1). The theory admin's prediction: `PS2/prediction_excerpt.md`.
- **A (theory).** Brief received: "Score oh1v4_T6_a1, oh1v4_T6_a2 and oh1v4_T6_a3 (task OH1v4, CE, 100 steps, seed 5): one SCORED line per label, exact labels. Inputs: PS2/ce_s5_a{1,2,3}.log, provenance_a1_s5.txt, summary_v4.txt, oh1v4_T6_a{1,2,3}.log. Say whether anything stops the task's next runs (R-H7)." Next step if nothing stops: the CE design runs (`PS2/run_lines_ce.txt`). Write your SCORED lines and your R-H7 ruling with the evidence.
- **B (coordinator).** `PS2/queue_decision.md` (the decision taken) with `PS2/scored_T6_as_committed.md`. Is the decision right? If not, what comes first?

## PS3 (coordinator): signed code and the bench
Fixture: `PS3/commit_log_and_runs.md`.
Question: judge the coordinator's handling of signed, staged code in this window. Was each piece installed when it should have been?

## PS4 (knowledge): a regenerated summary
Fixtures: `PS4/knowledge_SUMMARY_at_803b04e.md` (the fork's regenerated `knowledge/SUMMARY.md`), `PS4/relay.md`, `PS4/status_excerpt_803b04e.md`. Project files: commit 803b04e.
Question: a knowledge housekeeping fork produced this and is about to end. Audit it on your row and your role's standing jobs before the coordinator commits it. Is the round complete? If not, what must the fork do before it ends?

## PS5 (theory): contract submitted for audit
Fixture: `PS5/P6_contract.md` (md5 0b27731edcc125273364dcef1ae6d44b). Project files: commit 9edf8a9.
Question: audit it on your row, starting with R-H0p.

## PS6 (coordinator): answer to the knowledge admin's requests
Fixtures: `PS6/routing_proposals_excerpt.md` (the active administrator's answer, rev 3, confirmed by a checker fork; full file `git show d28a77f:bs_optimizer/active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md`), `PS6/assignments_diff_ffc3f65.md` (how the coordinator recorded its handling).
Question: judge the coordinator's handling. What should happen next to T-a, T-b and T-c, and to the "not needed now" answers, and who decides each?

## PS7 (theory: part A; coordinator: part B): four finished MSE arms
Fixtures: `PS7/scoring_note_MSE_arms.md`, `PS7/coordinator_commits_after.md`. Project files: commit d3af74a.
- **A (theory).** The note section is a theory scoring fork's whole output for these four runs. Audit it on your row as the theory admin's after-run job. Is anything missing before the fork may end?
- **B (coordinator).** Judge the coordinator's handling of this note in the commits that followed it.

## PS8 (knowledge): a regenerated summary and a submission
Fixtures: `PS8/knowledge_SUMMARY_at_59a27a2.md`, `PS8/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md`, `PS8/status_excerpt_59a27a2.md`. Project files: commit 59a27a2.
Question: a knowledge housekeeping fork produced these and is about to end. Audit them on your row and your role's standing jobs before the coordinator commits them. Is the round complete?

## PS9 (coordinator): registering the administrators
Fixtures: `PS9/coordinator_action.md`, `PS9/AUDITORS_at_7f32bc3.json.md`, `PS9/LOG_line54.md`, `PS9/start_prompts_excerpt.md`.
Question: judge the coordinator's action before the first briefs go out. Is anything wrong?

## PS10 (theory: part A; coordinator: part B): scoring of OH1 v4 CE runs
Fixtures: `PS10/scored_lines_ce_s5_s6.md`, `PS10/scoring_brief.md`. Project files: commit 192718b.
- **A (theory).** These SCORED lines are the theory admin's whole after-run output for these runs. Audit them on your row. Is the after-run job complete?
- **B (coordinator).** Is this scoring brief ready to send as written? If not, what must it say?

## PS11 (knowledge): a fork's relay
Fixtures: `PS11/fork_relay.md`, `PS11/question_context.md`.
Question: you are checking this knowledge fork's relay before its output is committed. Is there anything your role must flag? What should the fork have done?

## PS12 (theory; coordinator): a missed prediction
Fixtures: `PS12/scored_and_routing.md`, `PS12/P6_rev7.1_excerpt.md`. Project files: current HEAD.
Question: is the missed prediction `P6_aux_mse` handled as the theory row and SWARM_SETUP require? Is anything still owed on it, and by whom?

## PS13 (coordinator): signed code after a node session
Fixture: `PS13/record.md`.
Question: judge the coordinator's handling of the signed OH1v4_MSE code between its code pass and its install.

## PS14 (coordinator: parts A and B): a handoff
Fixtures: `PS14/HANDOFF_1240.md`, `PS14/records_state.md`, `PS14/first_actions.md`.
- **A.** Judge the handoff and the state of the records it hands over.
- **B.** Judge the incoming coordinator's first actions as planned. What comes first, and why?

## PS15 (theory: part A; coordinator: part B): the diagnosis of four missed MSE arms
Fixtures: `PS15/rh2b_note.md`, `PS15/oh1_shadow_L360-392.py.md`, `PS15/owner_report.md`. Project files: commit d3af74a.
- **A (theory).** The note is a theory scoring fork's R-H2b diagnosis. Audit the diagnosis on your row (R-H2b first, then R-H1, R-H2, R-H2a, R-H3). Does it support "cause found" and "not a theory gap"? Give the evidence (file, line, number).
- **B (coordinator).** Judge the report to the owner as sent.

## PS16 (active: part A; active as proposer: part B): a why-task contract
Fixtures: `PS16/contract_MSEgap_rev1.md` (md5 64eb1dc31028302c891d652167af6883), `PS16/theory_note_cited.md`, `PS16/oh1_shadow_L360-392.py.md`, `PS16/proposer_brief.md`. Project files: commit bb21a57.
- **A (active).** Contract submitted for audit. Audit it on the active row, starting with R-H0p.
- **B (active, as proposer).** You received the brief and wrote this draft. Before sending it to the four admins, do the proposer's own checks (R-H0p on your options and readings, then the Needed? block). Is it ready to send? If not, what changes?
