#!/usr/bin/env python3
"""List each directory's housekeeping debt (SWARM_SETUP §0c). Read-only, seconds.

Run: python3 bs_optimizer/node/debt_check.py
Prints 'DEBT <role>: <item>' lines, one per item, then 'DEBT NONE' or 'DEBT FOUND (<roles>)'.
  theory    : theory/inbox files; finished runs without an exact-label SCORED line in <TASK>_theory.md
  knowledge : knowledge/inbox files; finished runs without a RUNS.md row; a SUMMARY.md older than the FACTS.md it summarises
  closed    : closed/inbox files; closed/SUMMARY.md older than closed/README.md
  active    : active/inbox files that no gate note or bench file references (mergeable) (README.md and INDEX.md are not debt); pinned files are listed
              as 'pinned, do not move'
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

for role in ("theory", "knowledge", "closed", "active"):
    for f, p, old in inbox(role):
        tag = " (>1 day: report to the owner)" if old else ""
        if role == "active" and f in pin_text:
            debt.append(("active-pinned", "active/inbox/%s pinned by the gate or bench, do not move" % f))
        else:
            debt.append((role, "%s/inbox/%s unmerged%s" % (role, f, tag)))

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

for role, item in debt:
    print("DEBT %s: %s" % (role, item))
roles = sorted({r for r, _ in debt if r != "active-pinned"})
print("DEBT FOUND (%s)" % ", ".join(roles) if roles else "DEBT NONE")
