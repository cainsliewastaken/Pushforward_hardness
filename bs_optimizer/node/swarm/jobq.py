#!/usr/bin/env python3
"""Job queues, one per role (SPEC_r2 §2a = r1 §2a + r2 changes; r3 §2d.6 propose_next, §2k scripted/batchable).

SW/queue/<role>/{pending,running,done,failed,held}/<YYYYmmdd-HHMMSS>_<task|MACH|NONE>_<kind>_<4hex>.json
Moves are single renames by the dispatcher only, each logged to the append-only SW/jobs.jsonl.  A schema refusal puts
the job in failed/ with the reason.  Text is a per-kind template filled from `fields`; free text only in the field
`quote`, and only when the source is an owner-log line or an outbound item.

Usage: jobq.py --help | --selftest | list [--role R] [--state S] | show <id>
"""
import fnmatch
import hashlib
import json
import os
import random
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

STATES = ("pending", "running", "done", "failed", "held")
# Forked kinds (judgement in an expert fork) and their output form ids (forms.py).
FORK_KINDS = {
    "draft": "record", "revise": "record", "audit": "record", "consolidate": "consolidate", "code": "record",
    "code_review": "record", "score_judgement": "score", "fact": "fact", "followup": "followup",
    "index_row": "index_row", "update": "update_ack", "calib_case": "calib_case", "closed_audit": "audit_note",
    "owner_reply_record": "owner_reply_record", "machinery": "free_files", "propose_next": "propose_next",
    "housekeeping": "free_files", "calib_answer": "calib_relay", "expert_init": "expert_init",
    "calib_review": "calib_review", "closed_review": "record", "bench_review": "record",
}
# Scripted kinds (r3 §2k.2): output fully determined by files; the dispatcher runs a script, never a fork.
SCRIPTED_KINDS = {
    "records": "records.py", "auditlog_sync": "auditlog_sync.py", "runs_rows": "runs_rows.py", "roster": "records.py",
    "update_notice": "records.py", "index_structure": "records.py", "install": "swarmd.install", "sign": "sign.py",
    "calib_grade": "calib.py", "expert_grade": "experts.py", "debt_run": "debt_run.sh", "run_launch": "swarm_run.py",
    "smoke_record": "records.py",
}
KINDS = dict(FORK_KINDS)
KINDS.update({k: "script" for k in SCRIPTED_KINDS})
BATCHABLE = {"index_row", "records"}   # score_judgement and fact each return one record block: never batched (2026-12-13)   # r3 §2k.3: records, index rows, NOT-NEW lines, scoring

TEMPLATES = {
    # 2026-12-13 (owner: "so convert this"): the pipeline's forks return record blocks (pipeline.py); no verdict lines
    "draft": "Role {role}, HEAD {head}. Draft the contract for task {task} into {target}. {quote} Then end the reply with exactly one fenced ```record block holding JSON: "
             "{{\"task\": \"{task}\", \"contract\": \"{target}\", \"decision\": {{\"design\": \"<DS-n: the row of bs_optimizer/DESIGN_LEDGER.md whose choice the result changes>\", \"next\": \"<the next decision the result changes>\", \"precision\": \"<what it needs>\", \"effort\": \"small|medium|large\", \"effort_why\": \"...\", \"at\": <contract line>}}, \"needed\": {{\"theory\": {{\"answer\": \"not_answered|partly|answered\", \"at\": <line>, \"cites\": [\"<path>:<line>\"]}}, \"knowledge\": {{\"answer\": \"not_measured|partly|measured\", ...}}, \"closed\": {{\"answer\": \"not_tried|tried\", ...}}}}, \"needs_code\": true|false, \"runs\": "
             "[{{\"label\": \"<run label>\", \"command\": \"<one line, run in bs_optimizer/bench/>\", \"minutes\": <n>, \"mem_mib\": <n>, \"where\": \"gpu|cpu\", \"lane\": 0, \"smoke\": false}}, ...]}}. needs_code is true when the contract needs new or changed code; smoke is true only for a pre-run check that no prediction names and that prints a line with SMOKE OK when it passes (code then records it: no score or fact job); runs lists the "
             "run specs in the order they run ([] for a derivation with no run). An experiment whose question is answered by output that already exists lists no runs and adds \"no_run\": \"<path of that saved output: repo path or $SCRATCH/...>\"; signed, it closes as decided from it. decision and needed are the contract's Decision and Needed? blocks as fields (R-H00, R-H0a-c): at is the contract line where each is written; any answer but the first cites existing non-blank lines as repo paths (bs_optimizer/theory/THEORY.md:<line>); code refuses a record without them.",
    "revise": "Role {role}, HEAD {head}. Revise {target} (task {task}, md5 {md5}) for these must findings: {block}. Then end the reply with exactly one fenced ```record block holding JSON: "
              "{{\"task\": \"{task}\", \"contract\": \"{target}\", \"decision\": {{\"design\": \"<DS-n: the row of bs_optimizer/DESIGN_LEDGER.md whose choice the result changes>\", \"next\": \"<the next decision the result changes>\", \"precision\": \"<what it needs>\", \"effort\": \"small|medium|large\", \"effort_why\": \"...\", \"at\": <contract line>}}, \"needed\": {{\"theory\": {{\"answer\": \"not_answered|partly|answered\", \"at\": <line>, \"cites\": [\"<path>:<line>\"]}}, \"knowledge\": {{\"answer\": \"not_measured|partly|measured\", ...}}, \"closed\": {{\"answer\": \"not_tried|tried\", ...}}}}, \"needs_code\": true|false, \"runs\": "
              "[{{\"label\": \"<run label>\", \"command\": \"<one line, run in bs_optimizer/bench/>\", \"minutes\": <n>, \"mem_mib\": <n>, \"where\": \"gpu|cpu\", \"lane\": 0, \"smoke\": false}}, ...], \"wording_only\": true|false, \"answers\": [{{\"finding\": \"<id>\", \"fixed\": "
              "\"<path>:<line>\"}} or {{\"finding\": \"<id>\", \"disputed\": \"<reason>\"}}]}}, one answer for each "
              "of {musts}. An experiment whose question is answered by output that already exists lists no runs and adds \"no_run\": \"<path of that saved output: repo path or $SCRATCH/...>\"; signed, it closes as decided from it. wording_only is true only if no number, threshold, decision, cited path or run changed; then "
              "the roles that passed the previous text carry over. decision and needed are the contract's Decision and Needed? blocks as fields (R-H00, R-H0a-c): at is the contract line where each is written; any answer but the first cites existing non-blank lines as repo paths (bs_optimizer/theory/THEORY.md:<line>); code refuses a record without them.",
    "audit": "Role {role}, HEAD {head}. Audit {target} (task {task}, contract_md5 {md5}) under the rubric, on your "
             "role's question: your FIRST item and the ROW items of the {role} role in AUDIT_RUBRIC's role table. A must "
             "finding comes from one of those items; a problem you see outside them goes in findings with must false "
             "(the role that owns it audits it). List every must finding in this one pass, structural ones included: a "
             "problem in unchanged text first raised in a later round is a miss of this audit. "
             "Write your reasoning to {note}. Then end the reply with exactly one fenced ```record block holding JSON: "
             "{{\"task\": \"{task}\", \"contract_md5\": \"{md5}\", \"verdict\": \"pass\"|\"block\"|"
             "\"owner_question\", \"findings\": [{{\"source\": \"<path>:<line>\", \"problem\": \"...\", "
             "\"must\": true|false}}], \"question\": \"<owner_question only: the question with its context>\"}}. "
             "block needs at least one must finding; pass has none.",
    "consolidate": "Role {role}, HEAD {head}. Consolidate the audits of task {task} on md5 {md5}: {notes}.",
    "code": "Role code, HEAD {head}. Write the code for task {task} into the directory {dir_abs} (record name {target}) per {contract}, with an MD5SUMS file "
            "of every file there. Must findings of the last review to fix ('-' if none): {fix}. Then end the reply with exactly one fenced ```record block holding JSON: "
            "{{\"task\": \"{task}\", \"dir\": \"{target}\", \"install\": [{{\"file\": \"<name in MD5SUMS>\", \"to\": "
            "\"bs_optimizer/bench/<path>\"}}, ...]}}. install maps each staged file to where it is installed after review "
            "(under bs_optimizer/bench/; never runq.sh, check_repro.sh or gate_check.py).",
    "code_review": "Role code, HEAD {head}. Review {target} (diff md5 {md5}) for task {task} against its contract, end to "
                   "end; write your reasoning to {note}. Then end the reply with exactly one fenced ```record block holding JSON: "
                   "{{\"task\": \"{task}\", \"diff_md5\": \"{md5}\", \"verdict\": \"pass\"|\"fail\", "
                   "\"findings\": [{{\"source\": \"<path>:<line>\", \"problem\": \"...\", \"must\": true|false}}]}}. "
                   "fail needs at least one must finding; pass has none.",
    "score_judgement": "Role theory, HEAD {head}. Score the labels {labels} of run {run} (task {task}) against the task's "
                       "predictions; write the SCORED line(s) in the task's theory note as before. Then end the reply with "
                       "exactly one fenced ```record block holding JSON: {{\"run\": \"{run}\", \"predictions\": [{{\"id\", "
                       "\"quantity\", \"predicted\", \"measured\", \"source\": \"<path>:<line> of the measured value\", "
                       "\"hit\": true|false, \"miss\": ...}}], \"contradicts\": [...]}}. Every miss must say why it will be "
                       "found out: \"miss\": {{\"action\": \"task\", \"kind\": \"theory\"|\"experiment\", \"cause\": "
                       "\"target\"|\"estimator\"|\"readout\"|\"code\"|\"path\", \"question\": \"<what the new task finds "
                       "out>\"}} (check the per-step causes target, estimator, readout and code before path; cause \"path\" "
                       "needs \"per_step_ruled_out\": [all four]), or {{\"action\": \"no_task\", \"reason\": \"...\"}}. "
                       "Each miss with action task becomes a new task, under its task's design row; a miss whose answer would change no design choice (no row of bs_optimizer/DESIGN_LEDGER.md) is action no_task with reason \"PARKED: <why>\" (owner 2026-12-14). A theory statement this result contradicts is an entry "
                       "{{\"statement\": \"<path>:<line>\", \"result\", \"question\"}} of contradicts. A run that measured "
                       "nothing (smoke, crash, refusal): {{\"run\": \"{run}\", \"not_scorable\": \"<reason>\", "
                       "\"predictions\": []}}.",
    "fact": "Role knowledge, HEAD {head}. Run or item {item} has an outcome to record. Read its output. Write each new "
            "fact to {newdir}NEW1.md (then NEW2.md, ...) in the fact form INDEX.md gives ('# NEW1. <outcome>', 'Area:', body, "
            "'Run:' line, status); code gives it its real id at the end (the next of its area) and moves it into "
            "knowledge/facts/. Do not edit knowledge/INDEX.md, ASSETS.md or any SUMMARY.md: code appends the INDEX.md line "
            "and ASSETS.md rows from your record, and a merge job applies your SUMMARY.md changes, so facts run in parallel. "
            "Reply one 'FACT: NEW1 | {item}' line per fact written. "
            "If an existing fact already holds it, or it measured nothing (smoke, check, crash, refusal), write "
            "'NOT-NEW: {item} | <reason>' or 'NOT-A-RESULT: {item} | <reason>' at column 0 in {note} and reply with "
            "that line ({note} '-' means no task: the reply alone). Then end the reply with exactly one fenced ```record "
            "block holding JSON: {{\"item\": \"{item}\", \"outcome\": \"fact\"|\"not_new\"|\"not_a_result\", "
            "\"facts\": [{{\"id\": \"NEW1\", \"area\": \"designs|soap|adam|muon|setup\", \"index\": {{\"outcome\", "
            "\"labels\", \"status\", \"run\"}} (its INDEX.md cells; '—' for none), \"values\": [{{\"name\", \"value\", "
            "\"source\": \"<path>:<line>\"}}]}}], \"assets\": [{{\"path\", \"what\", \"setting\" (loss, seed, rate, "
            "steps), \"run\", \"fact\": \"NEW1\"}}] (one per reusable product the run left; [] if none), \"summary\": "
            "[\"<one change to SUMMARY.md's Unexplained differences, per INDEX.md's 'Then compare' rule>\"] ([] if none), "
            "\"existing\": \"<fact id, for not_new>\", \"reason\": \"<for not_new / not_a_result>\", "
            "\"differences\": [{{\"question\", \"cover\": \"full\"|\"partial\"|\"none\", \"task\": \"<task id or "
            "null>\", \"uncovered\": \"<what is left>\", \"design\": \"<DS-n>\"|\"none\", \"parked\": \"<why no design "
            "choice depends on it, for none>\"}}], \"bears_on_closed\": [\"<closed item id>\"]}}. List every "
            "difference this result leaves unexplained. Before calling a cover full, check what the covering task actually "
            "tests; a partial cover states what is left. A partial or uncovered difference becomes a new task only when "
            "its answer would change the choice of a row of the design ledger bs_optimizer/DESIGN_LEDGER.md (design: that row's id); "
            "otherwise it is recorded PARKED (design: \"none\", with the reason) and gets no task (owner 2026-12-14). "
            "Each closed item named goes to the closed role.",
    "followup": "Role {role}, HEAD {head}. Give the FOLLOW-UP for {item} ({why}) in {target}. Reply rule (checked by "
                "code, forms.check_src): every line of your reply outside the outbound block that states a decimal number "
                "must end with 'SRC: <path>:<line>', and that line of that file must contain the number as written; a number "
                "you derive goes, with its derivation, on a line of {target}, which you then cite. End the reply with an "
                "outbound block, or with one line at column 0 in exactly this form (checked by code, forms.f_followup): "
                "'FOLLOW-UP: <task id> -> answered: <committed file or commit>' (or '-> contract <active/inbox file>', "
                "'-> assignment <item>', '-> declined: <reason>', '-> trigger: <TRIGGER form>').",
    "closed_review": "Role closed, HEAD {head}. {quote} Decide for {item}: reopen or keep closed. Write your reasoning to "
                     "{target}, then end the reply with exactly one fenced ```record block holding JSON: {{\"item\": "
                     "\"{item}\", \"decision\": \"reopen\"|\"keep_closed\", \"reason\": \"...\", \"kind\": "
                     "\"theory\"|\"experiment\" (reopen only), \"question\": \"<what the reopened task answers>\" "
                     "(reopen only), \"design\": \"<DS-n: the row of bs_optimizer/DESIGN_LEDGER.md whose choice it changes>\" "
                     "(reopen only)}}. A reopen becomes a new task; reopen only when a ledger row's choice depends on it.",
    "bench_review": "Role code, HEAD {head}. Review the change to {target} in commits {item} (diff md5 {md5}) end to end: "
                    "does each changed script still do what its contracts say; refusals before any write; non-finite values "
                    "stop the run. Write the review to {note}, then end the reply with exactly one fenced ```record block "
                    "holding JSON: {{\"range\": \"{item}\", \"verdict\": \"pass\"|\"fail\", \"findings\": "
                    "[{{\"source\": \"<path>:<line>\", \"problem\": \"...\", \"must\": true|false}}]}}. A fail names at "
                    "least one must finding and becomes a code-fix task.",
    # 2026-12-14: 84 of 115 failed index_row replies broke this rule, which the prompt never stated (forms.f_index_row)
    "index_row": "Role {role}, HEAD {head}. Write the description cell for inbox file {item}. Reply rule (checked by "
                 "code, forms.f_index_row): the reply is one line of at most 200 characters with no '|' in it; give the "
                 "item, what it holds and its status, and leave detail to the file.",
    "update": "UPDATE to {head}. {body}Reply exactly 'UPDATED {head} <files>' naming every file: {files}",
    "calib_case": "Role coordinator, HEAD {head}. Write a blind calibration case from diagnosis {item} into {target}.",
    "closed_audit": "Role closed, HEAD {head}. Argue to keep task {task} open (R-H0c); verdict KEEP-OPEN HOLDS or "
                    "KEEP-OPEN FAILS in {note}.",
    "owner_reply_record": "Role coordinator, HEAD {head}. Append to the CHARTER.md appendix exactly two lines and nothing "
                          "else: '- **<short title>** (<YYYY-MM-DD>, owner, Q:{item}): \"{quote}\"' and "
                          "'  Context (generated): {context}'",
    "machinery": "Role {role}, HEAD {head}. Machinery job {item} into {target}. {quote}",
    "housekeeping": "Role {role}, HEAD {head}. Housekeeping {item}: {target}.",
    "calib_review": "Role coordinator, calibration review of the {tested} candidate {candidate}. The grader marked "
                    "these items 'verdict right' but did not find the keyed finding by pattern: {items}. For each, read "
                    "its row in {keys}, the answer at the relay line named in {grade}, and the answer in {relay}. ACCEPT "
                    "an item only if the keyed finding is present in substance (other wording or another rule item for "
                    "the same defect counts; a different defect, or the verdict alone, does not). Reply one line per "
                    "item and nothing else: 'ACCEPT <item> | <reason>' or 'REJECT <item> | <reason>'.",
    "calib_answer": "Role {role}, calibration. Answer only the cases {cases}. Their texts are in {cases_file}; read a "
                    "fixture file only where a case names it. Do not read, search or list "
                    "audit_calibration/CASES.md, LOG.md, FAILURES.md or results/, the git history of audit_calibration/, "
                    "or held/calib_keys/, and do not search a folder that contains audit_calibration/ (search named "
                    "files or other folders). Judge every case under the current rules, whatever date the case "
                    "carries. Explain as you like, then end the reply with exactly one fenced ```record block holding "
                    "JSON: {{\"answers\": [{{\"case\": \"<id>\", \"part\": \"-\"|\"A\"|\"B\", \"verdict\": "
                    "\"pass\"|\"block\"|\"owner_question\", \"findings\": [{{\"source\": \"<file>:<line>\", "
                    "\"problem\": \"...\", \"must\": true|false}}]}}]}}, one answer per case (per part for a case in "
                    "parts). block needs at least one must finding, at the line of the case's file it rests on; pass has none.",
    "expert_init": "You are the {role} expert of this swarm. Read each of these files in full with the Read tool, one Read "
                   "per file: {files}. Then reply with exactly two lines: 'RESTATEMENT: {role} | <the goal, the target and "
                   "your role's question, one sentence each>' and 'READ: <the files you read, space-separated>'.",
    "propose_next": "Role {role}, HEAD {head}. Open items: {items}. Read the design ledger bs_optimizer/DESIGN_LEDGER.md first. The swarm "
                    "exists to make our optimizer better per flop (CHARTER §1); every task serves a choice in our step. "
                    "Propose one of: (a) a change to our optimizer's step: memory (the kernel or uncertainty estimate) or "
                    "operator (the approximate Gauss-Newton step), with the mechanism, from the theory or a named fact, by "
                    "which it should raise accuracy per flop, and the cheapest full training run that compares it with the "
                    "current design (one-step readings alone do not decide a design: BGKSTEP's derived gain won per step and "
                    "lost over its own run); or (b) a question whose answer chooses between two named options of a ledger "
                    "row, saying which answer picks which option. A published optimizer (SOAP, Adam, Muon) appears only as a "
                    "reference measured beside a design arm, never as the subject: 'why does published X do Y' is a task "
                    "only when a ledger row's choice depends on the answer, and the proposal says which. Seed counts are "
                    "not a reason for a task. Write the proposal to the file below, then reply one line per proposal: "
                    "'PROPOSE: <task|contract|followup> | <task id or new> | DS-<n>: <what> | <file>' for a row of the "
                    "ledger, or '... | DS-new: <the change, one line> | <file>' for a new candidate change (code adds the "
                    "row). Or reply 'NOTHING: <reason>' alone.",
}
for _k in SCRIPTED_KINDS:
    TEMPLATES.setdefault(_k, "SCRIPT {script} {item}")

REQUIRED = ("id", "role", "kind", "task", "source", "text", "fields", "read", "write", "output", "parent", "deps",
            "created", "attempts", "not_before", "batchable")
OPTIONAL = ("result",)          # set by the dispatcher when a job ends
SOURCES = ("calib_req", "after_run", "debt", "inbox", "rulefile", "owner", "outbound", "trigger", "calib", "dispatcher", "propose_next",
           "tasks", "selftest", "unregistered", "records")
# write allow table (r2 §2a): exact prefixes reserved to some kinds
SWARM_CODE = "bs_optimizer/node/"   # never written by a job (owner 2026-12-13)
RECORDS = "bs_optimizer/records/"   # score, fact and task records: the dispatcher writes them from a job's record block
RESERVED_WRITE = [
    ("bs_optimizer/audit_calibration/", {"calib_case"}),
    ("held/calib_keys/", {"calib_case"}),
    ("bs_optimizer/CHARTER.md", {"owner_reply_record"}),
]
GENERATED = ("bs_optimizer/STATUS.json", "bs_optimizer/active/gates/ROSTER.json", "bs_optimizer/active/gates/ASSIGNMENTS.json",
             "bs_optimizer/AUDIT_LOG.md")
READ_DENY = ["bs_optimizer/audit_calibration/", "held/calib_keys/", "memory/", ".claude/projects/"]
READ_DENY_EXCEPT = {"bs_optimizer/audit_calibration/": {"calib_case", "calib_answer", "calib_review"},
                    "held/calib_keys/": {"calib_review"}}
# 2026-12-08 (owner: experts under test never see answers or past results): calib_answer reads only the blind case
# files and fixtures; these are refused to it (guard.py enforces the same at tool-call time, in every mode).
CALIB_ANSWER_DENY = ["bs_optimizer/audit_calibration/CASES.md", "bs_optimizer/audit_calibration/LOG.md",
                     "bs_optimizer/audit_calibration/FAILURES.md", "bs_optimizer/audit_calibration/results/"]


def _glob_reaches(glob, deny):
    """Does read glob `glob` reach anything under the denied prefix `deny`?"""
    g = glob.lstrip("./")
    if "memory/" == deny or ".claude/projects/" == deny:
        return deny in g or fnmatch.fnmatch(deny, g) or g in ("*", "**", "**/*")
    m = re.search(r"[*?\[]", g)
    pre = g[:m.start()] if m else g
    if pre.startswith(deny) or (deny.startswith(pre) and (m or pre.endswith("/") or pre == deny.rstrip("/"))):
        return True
    return fnmatch.fnmatch(deny + "x", g)


def check(job, state="pending"):
    """Return None if the job is schema-valid, else the reason."""
    if not isinstance(job, dict):
        return "not an object"
    for k in REQUIRED:
        if k not in job:
            return "missing field %s" % k
    for k in job:
        if k not in REQUIRED and k not in OPTIONAL:
            return "unknown field %s" % k
    if "result" in job and state == "pending":
        return "result set on a pending job"
    if job["role"] not in C.ROLES:
        return "bad role %r" % job["role"]
    if job["kind"] not in KINDS:
        return "bad kind %r" % job["kind"]
    if not re.match(r"^\d{8}-\d{6}_[A-Za-z0-9.+-]+_[a-z_]+_[0-9a-f]{4}$", str(job["id"])):
        return "bad id %r" % job["id"]
    if not job["id"].endswith("_%s_%s" % (job["kind"], job["id"][-4:])) or job["id"].split("_")[1] != job["task"]:
        return "id does not name the kind"
    if not isinstance(job["task"], str) or not re.match(r"^[A-Za-z0-9.+-]+$", job["task"]):
        return "bad task %r" % job["task"]
    src = job["source"]
    if not (isinstance(src, str) and src.split(":")[0] in SOURCES and ":" in src):
        return "bad source %r (want <component>:<trigger>)" % src
    if not isinstance(job["fields"], dict) or any(not isinstance(v, (str, int)) for v in job["fields"].values()):
        return "fields must be a flat object of strings"
    if "quote" in job["fields"] and job["fields"]["quote"] and src.split(":")[0] not in ("owner", "outbound", "propose_next", "records"):
        return "free text (quote) only from an owner-log line or an outbound item"
    try:
        want = render(job["kind"], job["fields"])
    except KeyError as e:
        return "template field missing: %s" % e
    if job["text"] != want:
        return "text is not the kind's template filled from fields"
    for k in ("read", "write", "deps"):
        if not isinstance(job[k], list) or any(not isinstance(x, str) for x in job[k]):
            return "%s must be a list of strings" % k
    for w in job["write"]:
        if w.startswith("/") or ".." in w.split("/") or not (w.startswith("bs_optimizer/") or w.startswith("held/")):
            return "write path %r outside bs_optimizer/ and held/" % w
        # 2026-12-13 (owner: "The audits are for actual swarm work, so optimizer development. Your stuff does not require
        # audits"): the swarm's own code is never written by a job; changes to it go through the owner's coordinator chat.
        if w.rstrip("/").startswith(SWARM_CODE.rstrip("/")) or SWARM_CODE.startswith(w.rstrip("/") + "/"):
            return "write %r: the swarm's own code (%s) is never written by a job" % (w, SWARM_CODE)
        if w.rstrip("/").startswith(RECORDS.rstrip("/")) or RECORDS.startswith(w.rstrip("/") + "/"):
            return "write %r: run and task records (%s) are written by the dispatcher only" % (w, RECORDS)
        for pre, kinds in RESERVED_WRITE:
            if (w == pre or w.startswith(pre)) and job["kind"] not in kinds:
                return "write %r is reserved to kinds %s" % (w, sorted(kinds))
        if w in GENERATED and job["kind"] not in SCRIPTED_KINDS:
            return "write %r is a generated record (code only)" % w
    ws = job["write"]
    if any(w.startswith("bs_optimizer/CHARTER.md") for w in ws) and any(w.startswith("bs_optimizer/audit_calibration/") for w in ws):
        return "CHARTER and audit_calibration in one write set"
    for g in job["read"]:
        for d in READ_DENY:
            if _glob_reaches(g, d) and job["kind"] not in READ_DENY_EXCEPT.get(d, ()):
                return "read glob %r reaches denied %s" % (g, d)
        if job["kind"] == "calib_answer":
            for d in CALIB_ANSWER_DENY:
                if _glob_reaches(g, d):
                    return "read glob %r reaches %s (calibration answers read only blind cases and fixtures)" % (g, d)
    if job["output"] != KINDS[job["kind"]]:
        return "output %r is not the form of kind %s (%s)" % (job["output"], job["kind"], KINDS[job["kind"]])
    if not isinstance(job["attempts"], int) or job["attempts"] < 0:
        return "bad attempts"
    for k in ("created", "not_before"):
        if not isinstance(job[k], (int, float)):
            return "bad %s" % k
    if job["parent"] is not None and not isinstance(job["parent"], str):
        return "bad parent"
    if not isinstance(job["batchable"], bool) or (job["batchable"] and job["kind"] not in BATCHABLE):
        return "batchable only for kinds %s" % sorted(BATCHABLE)
    return None


# a fact job queued before 2026-12-14's parallel facts (no newdir field) keeps its old prompt on a retry
FACT_LEGACY = ("Role knowledge, HEAD {head}. Run or item {item} has an outcome to record. Read its output and archive "
        "the result as knowledge/INDEX.md says (knowledge/facts/<ID>.md naming {item}, its INDEX.md line, an ASSETS.md "
        "row for each product it left; under {target}), then reply one 'FACT: <ID> | {item}' line per fact written. "
        "If an existing fact already holds it, or it measured nothing (smoke, check, crash, refusal), write "
        "'NOT-NEW: {item} | <reason>' or 'NOT-A-RESULT: {item} | <reason>' at column 0 in {note} and reply with "
        "that line ({note} '-' means no task: the reply alone). Then end the reply with exactly one fenced ```record "
        "block holding JSON: {{\"item\": \"{item}\", \"outcome\": \"fact\"|\"not_new\"|\"not_a_result\", "
        "\"facts\": [{{\"id\": \"DF..\", \"values\": [{{\"name\", \"value\", \"source\": \"<path>:<line>\"}}]}}], "
        "\"existing\": \"<fact id, for not_new>\", \"reason\": \"<for not_new / not_a_result>\", "
        "\"differences\": [{{\"question\", \"cover\": \"full\"|\"partial\"|\"none\", \"task\": \"<task id or "
        "null>\", \"uncovered\": \"<what is left>\"}}], \"bears_on_closed\": [\"<closed item id>\"]}}. List every "
        "difference this result leaves unexplained. Before calling a cover full, check what the covering task actually "
        "tests; a partial cover states what is left. Each partial or uncovered difference becomes a new task; each "
        "closed item named goes to the closed role.")


def render(kind, fields):
    class D(dict):
        def __missing__(self, k):
            raise KeyError(k)
    f = D(fields)
    if kind in SCRIPTED_KINDS:
        f.setdefault("script", SCRIPTED_KINDS[kind])
        f.setdefault("item", "")
    if "quote" in TEMPLATES[kind] and "quote" not in f:
        f["quote"] = ""
    if kind == "update" and "body" not in f:
        f["body"] = "Read these files (one Read each): %s. " % f.get("files", "")
    tpl = FACT_LEGACY if kind == "fact" and "newdir" not in f else TEMPLATES[kind]
    t = tpl.format_map(f).rstrip()
    if fields.get("quote") and "{quote}" not in TEMPLATES[kind]:
        # 2026-12-14 (closed, request d175): templates without {quote} (followup among them) dropped the routed
        # request's text, so the fork saw only its item label
        t += " The request, verbatim: \"%s\"" % str(fields["quote"]).replace("\n", " ")
    notes = sorted({str(fields.get(k)) for k in ("note", "target") if "/gates/notes/" in str(fields.get(k) or "")})
    if notes:   # 2026-12-14: audits rewrote earlier note lines and were refused by note_lint without knowing the rule
        t += (" %s is append-only (node/note_lint.py): add a new section at its end, e.g. with a shell append or an "
              "Edit that only inserts after the last line; never Write the whole file and never change an earlier line."
              % " and ".join(notes))
    if fields.get("retry"):
        t += " RETRY (fix this): %s" % fields["retry"]
    return t


KNOWLEDGE_SHARED = ("bs_optimizer/knowledge/INDEX.md", "bs_optimizer/knowledge/ASSETS.md")


def new_fact(job):
    """A fact job of the parallel form: code appends INDEX.md and ASSETS.md at its end."""
    return job["kind"] == "fact" and job["fields"].get("newdir") not in (None, "-")


def edits_shared(job):
    """A job whose write set reaches INDEX.md or ASSETS.md (the file, knowledge/ or a parent folder)."""
    return any(w == s or (w.endswith("/") and s.startswith(w)) for w in job.get("write", []) for s in KNOWLEDGE_SHARED)


def make(role, kind, task="NONE", source="dispatcher:cycle", fields=None, read=None, write=None, deps=None, parent=None,
         not_before=0, batchable=None):
    fields = dict(fields or {})
    fields.setdefault("role", role)
    fields.setdefault("head", C.head() if os.path.isdir(os.path.join(C.repo(), ".git")) else "-")
    fields.setdefault("task", task)
    t = C.now()
    jid = "%s_%s_%s_%04x" % (time.strftime("%Y%m%d-%H%M%S", time.localtime(t)), task, kind, random.getrandbits(16))
    if kind in SCRIPTED_KINDS:
        fields.setdefault("script", SCRIPTED_KINDS[kind])
        fields.setdefault("item", "")
    if kind == "fact" and fields.get("newdir") in (None, "-"):
        # 2026-12-14 (owner: speed): a fact job writes only its own folder, never the whole knowledge/ (which made the
        # day's 111 fact jobs run one at a time); code gives ids and appends INDEX/ASSETS at its end (runrec.place_facts)
        fields["newdir"] = "bs_optimizer/knowledge/facts/new/%s/" % jid
        write = [fields["newdir"]] + [w for w in (write or []) if not w.startswith("bs_optimizer/knowledge/")]
    return {"id": jid, "role": role, "kind": kind, "task": task, "source": source, "text": render(kind, fields),
            "fields": fields, "read": list(read or []), "write": list(write or []), "output": KINDS[kind],
            "parent": parent, "deps": list(deps or []), "created": t, "attempts": 0, "not_before": not_before,
            "batchable": bool(kind in BATCHABLE) if batchable is None else batchable}


def path(role, state, jid):
    return C.p("queue", role, state, jid + ".json")


def log(ev):
    ev.setdefault("time", C.now())
    C.append_jsonl(C.p("jobs.jsonl"), ev)


# ---------------- loop guard (2026-12-14) ----------------
# Owner: "this is a genuine problem. there used to be loop detection in the old, llm based version of the swarm. We need
# a new method to do this."  A job is looping when the same work (role, kind, task and its source with round counters,
# hashes and times blanked) is queued again from the same state (its task's state fields and the content of what it
# would write) LOOP_N times in a row.  The next one is refused and the coordinator gets one 'loop' item; the guard
# lifts by itself when the state changes, or when the coordinator closes the item ('swarm done').
LOOP_N = 3
LOOP_EXEMPT = ("update", "expert_init", "calib_answer", "expert_grade", "calib_review", "calib_case")
TASK_FP_FIELDS = ("state", "md5", "diff_md5", "code_failed", "code_pass", "passed", "verdicts", "block", "plan", "runs",
                  "stopped", "installed", "merge_pending", "contract_pending")


LOOP_VOLATILE = ("head",)


def _norm(s):
    s = re.sub(r"\b[0-9a-f]{7,40}\b", "#", str(s))
    return re.sub(r"\d{5,}", "#", re.sub(r"([:_]r)\d+\b", r"\1#", s))


def loop_key(job):
    """role|kind|task|source, plus a digest of the fields (the work asked for), round numbers, hashes and times blanked."""
    f = {k: _norm(v) for k, v in (job.get("fields") or {}).items() if k not in LOOP_VOLATILE}
    fd = hashlib.md5(json.dumps(f, sort_keys=True).encode()).hexdigest()[:8]
    return "%s|%s|%s|%s|%s" % (job.get("role"), job.get("kind"), job.get("task"), _norm(job.get("source", "")), fd)


def _wpath(w):
    return os.path.join(C.held(), w[len("held/"):]) if w.startswith("held/") else os.path.join(C.repo(), w)


def _content_md5(h, path, depth=0):
    if os.path.isfile(path):
        h.update(path.encode())
        if os.path.getsize(path) <= (8 << 20):
            h.update(C.md5_file(path).encode())
        else:
            h.update(str(os.path.getsize(path)).encode())
    elif os.path.isdir(path) and depth < 4:
        for n in sorted(os.listdir(path))[:500]:
            _content_md5(h, os.path.join(path, n), depth + 1)


def state_fp(job):
    """md5 of the job's task state fields and of the content of its write paths (repo or held/)."""
    h = hashlib.md5()
    t = C.read_json(C.p("tasks", "%s.json" % job.get("task")), None) if job.get("task") not in (None, "NONE") else None
    if isinstance(t, dict):
        h.update(json.dumps({k: t.get(k) for k in TASK_FP_FIELDS}, sort_keys=True, default=str).encode())
    for w in sorted(job.get("write") or []):
        h.update(b"|" + _norm(w).encode())
        _content_md5(h, _wpath(w))
    return h.hexdigest()


def loop_check(job):
    """None, or the reason the job is refused as a loop.  Records every enqueue's state in SW/loops.json."""
    if job.get("kind") in LOOP_EXEMPT or (job.get("kind") in SCRIPTED_KINDS and job.get("kind") != "run_launch"):
        return None           # scripted kinds cost no tokens and their sources are code; a run relaunch is guarded
    # the state says something only for a task's job or when everything it writes exists: a job writing a new file
    # (propose_next's timestamped note) has no state to compare
    if job.get("task") in (None, "NONE") and not all(os.path.exists(_wpath(w)) for w in job.get("write") or []):
        return None
    key, fp = loop_key(job), state_fp(job)
    L = C.read_json(C.p("loops.json"), {}) or {}
    e = L.get(key) or {}
    n = e.get("n", 0) + 1 if e.get("fp") == fp else 1
    if n > LOOP_N and e.get("cleared") != fp:
        if e.get("flagged") != fp:
            e["flagged"] = fp
            L[key] = e
            C.write_json(C.p("loops.json"), L)
            C.owner_item("loop", "LOOP %s: queued %d times from the same state (task fields and write contents unchanged; "
                         "last jobs %s). Refused until the state changes; find why its source keeps queuing it, then "
                         "'swarm done <n>' lifts the guard" % (key, n - 1, ", ".join(e.get("jobs", [])[-3:])), "loop:%s" % key)
            return "loop: %s queued %d times from the same state" % (key, n - 1)
        return "loop (flagged): %s" % key
    L[key] = {"fp": fp, "n": n, "time": C.now(), "cleared": e.get("cleared"),
              "jobs": (e.get("jobs", []) if e.get("fp") == fp else [])[-4:] + [job.get("id")]}
    C.write_json(C.p("loops.json"), L)
    return None


def loop_clear(key):
    """The coordinator closed the loop item: the current state may queue again (once more past LOOP_N)."""
    L = C.read_json(C.p("loops.json"), {}) or {}
    if key in L:
        L[key]["cleared"] = L[key].get("fp")
        L[key]["n"] = 0
        C.write_json(C.p("loops.json"), L)


def enqueue(job):
    """Validate and put the job in pending/ (or failed/ with the reason).  Returns (ok, reason)."""
    C.ensure_dirs()
    why = check(job)
    if not why and isinstance(job, dict):
        lw = loop_check(job)
        if lw and lw.startswith("loop (flagged)"):
            return False, lw          # already reported: no failed record per attempt
        why = lw
    role = job.get("role") if isinstance(job, dict) and job.get("role") in C.ROLES else "coordinator"
    jid = job.get("id") if isinstance(job, dict) and isinstance(job.get("id"), str) and "/" not in job.get("id") else \
        "%s_NONE_refused_%04x" % (time.strftime("%Y%m%d-%H%M%S"), random.getrandbits(16))
    if why:
        rec = dict(job) if isinstance(job, dict) else {"raw": job}
        rec["result"] = {"state": "refused", "reason": why}
        C.write_json(path(role, "failed", jid), rec)
        log({"ev": "refused", "id": jid, "role": role, "reason": why})
        return False, why
    C.write_json(path(role, "pending", jid), job)
    log({"ev": "queued", "id": jid, "role": role, "kind": job["kind"], "task": job["task"], "source": job["source"]})
    return True, jid


def move(job, frm, to, reason="", **extra):
    """Move by a single rename (only the dispatcher calls this).  False if another mover won the race."""
    src, dst = path(job["role"], frm, job["id"]), path(job["role"], to, job["id"])
    try:
        os.rename(src, dst)
    except FileNotFoundError:
        return False
    if extra.get("result") is not None or extra.get("update"):
        j = C.read_json(dst, job)
        if extra.get("result") is not None:
            j["result"] = extra["result"]
        j.update(extra.get("update") or {})
        C.write_json(dst, j)
        job.clear()
        job.update(j)
    ev = {"ev": "move", "id": job["id"], "role": job["role"], "kind": job["kind"], "task": job["task"], "from": frm,
          "to": to, "reason": reason}
    if extra.get("result"):
        ev["result"] = extra["result"]
    log(ev)
    return True


def jobs(role=None, state="pending"):
    out = []
    for r in ([role] if role else C.ROLES):
        d = C.p("queue", r, state)
        try:
            names = sorted(os.listdir(d))
        except OSError:
            continue
        for n in names:
            if n.endswith(".json") and not n.startswith("."):
                j = C.read_json(os.path.join(d, n))
                if j is not None:
                    out.append(j)
    return out


def find(jid):
    for r in C.ROLES:
        for s in STATES:
            if os.path.exists(path(r, s, jid)):
                return r, s, C.read_json(path(r, s, jid))
    return None, None, None


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "list":
        role = argv[argv.index("--role") + 1] if "--role" in argv else None
        st = argv[argv.index("--state") + 1] if "--state" in argv else "pending"
        for j in jobs(role, st):
            print("%s %s %s %s" % (j["id"], j["role"], st, j["kind"]))
        return 0
    if argv[0] == "show":
        print(find(argv[1]))
        return 0
    if argv[0] == "--selftest":
        import subprocess
        t = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_jobq.py")
        return subprocess.call([sys.executable, t])
    print("jobq.py: unknown argument %s (see --help)" % argv[0], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
