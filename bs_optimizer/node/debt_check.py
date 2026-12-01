#!/usr/bin/env python3
"""List each directory's housekeeping debt (SWARM_SETUP §0c). Read-only, seconds.

Run: python3 bs_optimizer/node/debt_check.py
Prints 'DEBT <role>: <item>' lines, one per item, then 'DEBT NONE' or 'DEBT FOUND (<roles>)'.
  theory    : theory/inbox files; finished runs without an exact-label SCORED line in <TASK>_theory.md
  knowledge : knowledge/inbox files; finished runs without a RUNS.md row; a SUMMARY.md older than the FACTS.md it summarises
  closed    : closed/inbox files; closed/SUMMARY.md older than closed/README.md
  active    : work in progress is not debt (owner 2026-11-30). Debt is: an active/inbox file missing from INDEX.md or
              committed after it; an actionable item with no open entry in active/gates/ASSIGNMENTS.json (a task 'proposed'
              unless its STATUS next starts 'owner:', a task whose last CONSOLIDATED is BLOCKED, an unanswered request file).
              Waiting on audit, compute, the owner or settle conditions is not debt.
Inbox files older than one day are marked '(>1 day: report to the owner)'.
"""
import os, re, subprocess, sys, time, glob

REPO = os.path.expanduser("~/Pushforward_hardness")
BSO = os.path.join(REPO, "bs_optimizer")
NODE = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs/node")
debt = []


def git_time(path):
    out = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%ct", "--", path],
                         stdout=subprocess.PIPE, universal_newlines=True).stdout.strip()
    return int(out) if out else 0


def inbox(role):
    d = os.path.join(BSO, role, "inbox")
    files = []
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        p = os.path.join(d, f)
        if os.path.isfile(p) and f not in ("README.md", "INDEX.md"):
            files.append((f, p, time.time() - os.path.getmtime(p) > 86400))
    return files


# what pins an active/inbox file: any mention in the gate notes, gate files or bench code
pin_text = ""
for p in glob.glob(os.path.join(BSO, "active/gates/**/*"), recursive=True) + \
         glob.glob(os.path.join(BSO, "bench/*.py")) + glob.glob(os.path.join(BSO, "bench/*.sh")):
    if os.path.isfile(p):
        try:
            pin_text += open(p, errors="replace").read()
        except OSError:
            pass

for role in ("theory", "knowledge", "closed"):
    for f, p, old in inbox(role):
        tag = " (>1 day: report to the owner)" if old else ""
        debt.append((role, "%s/inbox/%s unmerged%s" % (role, f, tag)))

# active: the inbox is where contracts live while audited and run, so a file there is not debt by itself.
import json
index_p = os.path.join(BSO, "active/inbox/INDEX.md")
index_txt = open(index_p, errors="replace").read() if os.path.exists(index_p) else ""
asg = json.load(open(os.path.join(BSO, "active/gates/ASSIGNMENTS.json")))
assigned = {i for e in asg.get("open", []) for i in e.get("items", [])}
for f, p, old in inbox("active"):
    if f not in index_txt:
        debt.append(("active", "active/inbox/%s is not in INDEX.md" % f))
    elif git_time(p) > git_time(index_p):
        debt.append(("active", "INDEX.md is older than active/inbox/%s" % f))
    if re.search(r"request", f, re.I):
        line = next((l for l in index_txt.splitlines() if f in l), "")
        if "answered" not in line.lower() and f not in assigned:
            debt.append(("active", "request %s is unanswered and no fork is assigned" % f))
# proposals sitting unopened (owner 2026-11-30: settle inside the swarm; only compute goes to the owner)
for line in index_txt.splitlines():
    m_ = re.match(r"^(\S+\.md) \|", line)
    if m_ and re.search(r"proposal", line, re.I) and re.search(r"unopened", line, re.I) and m_.group(1) not in assigned:
        debt.append(("active", "proposals in %s are unopened and not sent to audit" % m_.group(1)))
_st = json.load(open(os.path.join(BSO, "STATUS.json")))
for x in _st["directions"]:
    tid, stt, nxt = x["id"], x.get("status"), x.get("next", "")
    note = os.path.join(BSO, "active/gates/notes/%s_active.md" % tid.replace("_", ""))
    cons = re.findall(r"^CONSOLIDATED: (\S+)", open(note, errors="replace").read(), re.M) if os.path.exists(note) else []
    blocked = bool(cons) and cons[-1].startswith("BLOCKED")
    passed = bool(cons) and cons[-1].startswith("ALL_FOUR_PASS")
    # owner 2026-11-30: "things need to be staged immediately if they are signed off on. The only excuse is
    # waiting for compute": a signed contract needs its code/RUN lines worked on; an approved task needs a node
    # request sent to the owner (recorded as an assignment).
    actionable = (stt == "proposed" and not nxt.lower().startswith("owner:")) or \
                 (stt == "contract_pending_audit" and (blocked or passed)) or stt == "approved_to_run"
    if actionable and tid not in assigned:
        why = ("blocked, needs a revision" if blocked else "signed by all four, needs its code/RUN lines"
               if stt == "contract_pending_audit" else "approved to run, no node request sent to the owner"
               if stt == "approved_to_run" else "proposed")
        debt.append(("active", "task %s (%s) has no fork or worker assigned (ASSIGNMENTS.json)" % (tid, why)))

# finished runs without SCORED or a RUNS row
done = os.path.join(NODE, "done.txt")
runs_md = open(os.path.join(BSO, "knowledge/RUNS.md"), errors="replace").read()
if os.path.exists(done):
    seen = set()
    for line in open(done, errors="replace"):
        m = re.match(r"^(\S+) exit=0 .*\bgate=(\S+)", line)
        if not m or "via=runq" in line:
            continue
        lab, task = m.group(1), m.group(2)
        if (lab, task) in seen:
            continue
        seen.add((lab, task))
        note = os.path.join(BSO, "active/gates/notes/%s_theory.md" % task)
        txt = open(note, errors="replace").read() if os.path.exists(note) else ""
        if not re.search(r"^SCORED: %s \|" % re.escape(lab), txt, re.M):
            debt.append(("theory", "run %s (task %s) has no SCORED line" % (lab, task)))
        if not re.search(r"^\| *%s *\|" % re.escape(lab), runs_md, re.M):
            debt.append(("knowledge", "run %s (task %s) has no RUNS.md row" % (lab, task)))

# a missed prediction must be routed (owner 2026-11-30, after the OH1v4 MSE gain miss sat with no task): every
# "SCORED: <label> | ... | missed |" line needs its label in an active/inbox contract, in ASSIGNMENTS.json, or a
# "MISS-ROUTED: <label> | <task id or 'no task: reason'>" line in a gate note (charter §6: "does this change what we do next?").
_routed_txt = ""
for p_ in glob.glob(os.path.join(BSO, "active/inbox/*.md")) + [os.path.join(BSO, "active/gates/ASSIGNMENTS.json")]:
    try:
        _routed_txt += open(p_, errors="replace").read()
    except OSError:
        pass
_notes_txt = ""
for p_ in glob.glob(os.path.join(BSO, "active/gates/notes/*.md")):
    _notes_txt += open(p_, errors="replace").read()
for m_ in re.finditer(r"^SCORED: (\S+) \|[^\n]*\|\s*missed\b", _notes_txt, re.M):
    lab = m_.group(1)
    if lab in _routed_txt or re.search(r"^MISS-ROUTED: %s \|" % re.escape(lab), _notes_txt, re.M):
        continue
    debt.append(("coordinator", "missed prediction %s has no active task and no MISS-ROUTED line" % lab))

# every open why gets a test at once (owner 2026-11-30, CHARTER "Every open why gets a test at once"): a
# "WHY-OPEN: <label> | <cause> | TEST: <active/inbox file>" line needs its TEST file to exist; a held/missed SCORED
# line whose text says suspect / not proven / open needs a WHY-OPEN line for its label (lines dated from 2026-11-30 18:05).
for m_ in re.finditer(r"^WHY-OPEN: (\S+) \|[^\n]*\|\s*TEST:\s*(\S+)", _notes_txt, re.M):
    tp = m_.group(2)
    if not os.path.exists(tp if os.path.isabs(tp) else os.path.join(os.path.dirname(BSO), tp)):
        debt.append(("active", "WHY-OPEN %s names TEST %s, which does not exist" % (m_.group(1), tp)))
_why_open = set(re.findall(r"^WHY-OPEN: (\S+) \|", _notes_txt, re.M))
_since = "2026-11-30T18:05"
for p_ in glob.glob(os.path.join(BSO, "active/gates/notes/*_theory.md")):
    t_ = open(p_, errors="replace").read()
    for m_ in re.finditer(r"^SCORED: (\S+) \|[^\n]*\|\s*(held|missed)\b([^\n]*)$", t_, re.M):
        lab, rest = m_.group(1), m_.group(3)
        if re.search(r"\bsuspect|\bnot proven|\bopen\b|\bunexplained", rest, re.I) and lab not in _why_open:
            # only lines added after the rule (blame time), so history does not flood the list
            ln = t_[:m_.start()].count("\n") + 1
            rc = subprocess.run(["git", "-C", BSO, "blame", "-L", "%d,%d" % (ln, ln), "--porcelain", "--", p_],
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True).stdout
            mt = re.search(r"^author-time (\d+)", rc, re.M)
            if (not mt) or mt.group(1) >= "1764555900":   # 2026-11-30 18:05 PST; uncommitted lines count
                debt.append(("theory", "SCORED %s leaves its cause open but has no WHY-OPEN line with a TEST" % lab))

# pre-run checks that printed INVESTIGATE (owner-visible failure 2026-11-30: the OH1v4MSE T6 summary said
# "INVESTIGATE before the runs" and the arms ran anyway). Each such line in a run's output needs an
# "INVESTIGATED: <file path> | <outcome>" line in a gate note.
_scr = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs")
for f_ in glob.glob(os.path.join(_scr, "bso_*/summary*.txt")) + glob.glob(os.path.join(_scr, "bso_*/*.log")):
    try:
        if time.time() - os.path.getmtime(f_) > 3 * 86400:
            continue
        if "INVESTIGATE" not in open(f_, errors="replace").read():
            continue
    except OSError:
        continue
    if ("INVESTIGATED: " + f_) not in _notes_txt and ("INVESTIGATED: " + f_.replace(_scr, "$SCRATCH/hn_logs")) not in _notes_txt:
        debt.append(("coordinator", "run output %s printed INVESTIGATE; no INVESTIGATED line in a gate note" % f_.replace(_scr, "$SCRATCH/hn_logs")))

# failure ledger: every failure becomes a calibration case (charter §9; owner 2026-11-30)
_fl = os.path.join(BSO, "audit_calibration/FAILURES.md")
if os.path.exists(_fl):
    for line in open(_fl, errors="replace"):
        m_ = re.match(r"^\| (FL\d+) \|.*\| ([^|]*)\|\s*$", line)
        if m_ and not m_.group(2).strip().startswith("in set"):
            debt.append(("coordinator", "failure %s has no calibration case in the set yet (%s)" % (m_.group(1), m_.group(2).strip()[:40])))

# summaries older than what they summarise
for facts in glob.glob(os.path.join(BSO, "knowledge/*/FACTS.md")):
    summ = os.path.join(os.path.dirname(facts), "SUMMARY.md")
    rel = os.path.relpath(facts, BSO)
    if not os.path.exists(summ):
        debt.append(("knowledge", "%s has no SUMMARY.md" % rel))
    elif git_time(summ) < git_time(facts):
        debt.append(("knowledge", "%s older than %s" % (os.path.relpath(summ, BSO), rel)))
top = os.path.join(BSO, "knowledge/SUMMARY.md")
newest = max([git_time(f) for f in glob.glob(os.path.join(BSO, "knowledge/*/FACTS.md"))] or [0])
if git_time(top) < newest:
    debt.append(("knowledge", "knowledge/SUMMARY.md older than the newest FACTS.md"))
if git_time(os.path.join(BSO, "closed/SUMMARY.md")) < git_time(os.path.join(BSO, "closed/README.md")):
    debt.append(("closed", "closed/SUMMARY.md older than closed/README.md"))

# knowledge, R-S2 (charter §7: every optimizer difference explained, or an open active/ task for it; owner
# 2026-11-30: "thats the secondary job of the knowledge directory. its important"). Every bullet of the
# "Unexplained differences" section of knowledge/SUMMARY.md must carry `COVERED: <task id>` (an open task in
# STATUS.json) or `REQUESTED: active/inbox/<file>` (a request the knowledge admin filed, which exists).
import json
status = json.load(open(os.path.join(BSO, "STATUS.json")))
OPEN = {"proposed", "contract_pending_audit", "approved_to_run", "running", "on_hold_inconclusive"}
open_ids = {x["id"] for x in status["directions"] if x.get("status") in OPEN}
summ_txt = open(top, errors="replace").read() if os.path.exists(top) else ""
m = re.search(r"^## Unexplained differences.*?$(.*?)(?=^## |\Z)", summ_txt, re.M | re.S)
if not m:
    debt.append(("knowledge", "knowledge/SUMMARY.md has no 'Unexplained differences' section (R-S2)"))
else:
    for b in re.findall(r"^- (.+)$", m.group(1), re.M):
        cov = re.findall(r"COVERED: ([A-Za-z0-9_\-]+)", b)
        req = re.findall(r"REQUESTED: (active/inbox/\S+?\.md)", b)
        ok = any(c in open_ids for c in cov) or any(os.path.exists(os.path.join(BSO, r)) for r in req)
        if not ok:
            debt.append(("knowledge", "unexplained difference with no open task or filed request (R-S2): %s" % b[:90]))

# coordinator: signed code staged but not installed while nothing runs (owner 2026-11-30: install at once)
_running = subprocess.run(["squeue", "-u", os.environ.get("USER", ""), "-h", "-o", "%j %T"], stdout=subprocess.PIPE,
                          universal_newlines=True).stdout
_busy = any(l.startswith("bso") and "RUNNING" in l for l in _running.splitlines())
import hashlib
held = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs/held")
for code_dir in glob.glob(os.path.join(held, "*/code")):
    tid = os.path.basename(os.path.dirname(code_dir))
    _sid = {"OH1v4MSE": "OH1v4_MSE"}.get(tid, tid)
    _stt = next((x.get("status") for x in json.load(open(os.path.join(BSO, "STATUS.json")))["directions"] if x["id"] == _sid), None)
    if _stt in ("on_hold_inconclusive", "closed", "done"):
        continue   # staged code of a held or finished task is not owed an install
    note = os.path.join(BSO, "active/gates/notes/%s_code.md" % tid)
    note_txt = open(note, errors="replace").read() if os.path.exists(note) else ""
    for f in glob.glob(os.path.join(code_dir, "bs_optimizer/bench/*")) + glob.glob(os.path.join(code_dir, "bench/*")):
        inst = os.path.join(BSO, "bench", os.path.basename(f))
        if not os.path.isfile(f) or not os.path.isfile(inst):
            continue
        h = hashlib.md5(open(f, "rb").read()).hexdigest()
        if h == hashlib.md5(open(inst, "rb").read()).hexdigest() or h not in note_txt:
            continue
        _codes = re.findall(r"^CODE: (\S+)", note_txt, re.M)
        if not _codes or not _codes[-1].startswith("PASS"):
            continue   # staged but its code audit has not passed (yet): not installable
        if os.path.getmtime(f) > git_time(inst):
            debt.append(("coordinator", "signed staged code %s/%s (%s) not installed%s" % (tid, os.path.basename(f), h[:8],
                         " (a node session is running: install when it ends)" if _busy else ": install now")))

# coordinator (owner 2026-11-30: "this is a job for the coordinator or its forks"): STATUS.json, PROGRESS.md,
# AUDIT_LOG.md kept current.
notes_dir = os.path.join(BSO, "active/gates/notes")
tasks = {}
for p in glob.glob(os.path.join(notes_dir, "*.md")):
    tid = re.sub(r"_[a-z]+\.md$", "", os.path.basename(p))
    if tid != "HOUSEKEEPING":
        tasks[tid] = max(tasks.get(tid, 0), git_time(p))
sids = {x["id"]: x for x in status["directions"]}
alias = {"OH1r3": "OH1", "OH1v4MSE": "OH1v4_MSE", "A1Trootlin": "A1-T-rootlin", "P2": "A1", "P4": "P7", "P5": "P5"}
for tid, t in sorted(tasks.items()):
    sid = tid if tid in sids else alias.get(tid)
    if sid not in sids:
        debt.append(("coordinator", "task %s has gate notes but no STATUS.json entry" % tid))
    elif t and sids[sid].get("updated", "") < time.strftime("%Y-%m-%d", time.localtime(t)):
        debt.append(("coordinator", "STATUS.json %s updated %s, its notes changed %s"
                     % (sid, sids[sid].get("updated"), time.strftime("%Y-%m-%d %H:%M", time.localtime(t)))))
work = max([git_time(os.path.join(BSO, "knowledge/RUNS.md")), git_time(os.path.join(BSO, "STATUS.json"))]
           + list(tasks.values()) or [0])
if git_time(os.path.join(BSO, "PROGRESS.md")) < work - 3 * 3600:
    debt.append(("coordinator", "PROGRESS.md has no entry for work committed in the last %d h"
                 % ((work - git_time(os.path.join(BSO, "PROGRESS.md"))) // 3600)))
# mechanical lines (CHARTER appendix "Mechanical lines by script"): node/after_run.sh applies runs_rows.py and
# score_aborted.py at the end of every run; a pending line listed here means that step did not run or failed for the
# label (see $SCRATCH/hn_logs/node/after_run.log).  The knowledge admin still reads every run's output (SWARM_SETUP §2b).
_here = os.path.dirname(os.path.abspath(__file__))
for _script, _role, _pat, _fix in (("runs_rows.py", "knowledge", r"^\| (\S+) \| (\S+) \|", "node/runs_rows.py --label <label> --apply"),
                                   ("score_aborted.py", "theory", r"^(\S+)_theory\.md: SCORED: (\S+) ", "node/score_aborted.py --label <label> --apply")):
    _sp = os.path.join(_here, _script)
    if not os.path.exists(_sp):
        continue
    _o = subprocess.run([sys.executable, "-I", _sp], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout
    for _l in _o.splitlines():
        _m = re.match(_pat, _l)
        if _m:
            debt.append((_role, "%s: %s has no %s (after_run.sh did not apply it; run %s)" % (_m.group(1) if _script == "score_aborted.py" else _m.group(2),
                         _m.group(2) if _script == "score_aborted.py" else _m.group(1),
                         "counting SCORED line" if _script == "score_aborted.py" else "RUNS.md row", _fix)))
al = subprocess.run([sys.executable, "-I", os.path.join(BSO, "node/auditlog_sync.py")], stdout=subprocess.PIPE,
                    universal_newlines=True)
if al.returncode:
    debt.append(("coordinator", al.stdout.strip() + " (run auditlog_sync.py --apply)"))

_asg = json.load(open(os.path.join(BSO, "active/gates/ASSIGNMENTS.json")))
_open_items = [i for e in _asg.get("open", []) for i in e.get("items", [])]
def _assigned(item):
    return any(re.search(r"\b%s\b" % re.escape(i), item) for i in _open_items if len(i) > 2)
_shown = [(r, i) for r, i in debt if not _assigned(i)]
_hidden = len(debt) - len(_shown)
debt = _shown
for role, item in debt:
    print("DEBT %s: %s" % (role, item))
if _hidden:
    print("DEBT INFO: %d item(s) covered by an open assignment (ASSIGNMENTS.json)" % _hidden)
roles = sorted({r for r, _ in debt})
print("DEBT FOUND (%s)" % ", ".join(roles) if roles else "DEBT NONE")
