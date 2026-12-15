#!/usr/bin/env python3
"""List each directory's housekeeping debt (SWARM_SETUP §0c). Read-only, seconds.

Run: python3 bs_optimizer/node/debt_check.py
Prints 'DEBT <role>: <item>' lines, one per item, then 'DEBT NONE' or 'DEBT FOUND (<roles>)'.
  theory    : theory/inbox files; finished runs without an exact-label SCORED line in <TASK>_theory.md
  knowledge : knowledge/inbox files; finished runs without a RUNS.md row; a SUMMARY.md older than the facts (knowledge/facts/) it summarises
  closed    : closed/inbox files; closed/SUMMARY.md older than closed/README.md; closed/INDEX.md out of step with
              STATUS.json, the closed and on-hold records, or the paths it cites
  active    : work in progress is not debt (owner 2026-11-30). Debt is: an active/inbox file missing from INDEX.md or
              committed after it; an actionable item with no open entry in active/gates/ASSIGNMENTS.json (a task 'proposed'
              unless its STATUS next starts 'owner:', a task whose last CONSOLIDATED is BLOCKED, an unanswered request file).
              Waiting on audit, compute, the owner or settle conditions is not debt.
Inbox files older than one day are marked '(>1 day: report to the owner)'.
r3 (DEBTROUTE r3, owner 2026-12-01 follow-up rules; line forms in node/FORMAT.md "Routing and follow-up lines"):
  theory    : a missed label (ANY counting missed line, gate parse) without a theory-note MISS-ROUTED line or a one-line
              WHY-OPEN whose TEST file resolves under active/inbox/
  active    : a WHY-OPEN TEST outside active/inbox/ or missing; a TEST file without its own INDEX.md row naming a
              contract or an open assignment; requests recognised by content / INDEX, not by file name
  coordinator: a missed label routed by no contract (requests and TEST files never count), assignment or MISS-ROUTED
  knowledge : 'no outcome fact <label>' (finished, scored, no fact cites it, no NOT-A-RESULT line);
              'cover not checked <label>' (missed or WHY-OPEN label, no R-H15 bullet naming it, no complete COVER-CHECKED)
M1 (SPEC_r3 §2h, 2026-12-04): node/debt_extra.py runs inside this check (every result owes a fact; follow-up checks;
  D31-D38); rule (iii) moved there (one definition: bench/gate_check.py knowledge_cites).
2026-12-08 (owner: "all debt needs to become an active task"): a full run also writes its own items to
  $DEBT_NODE/debt/DEBT_<role>.check.txt as 'DEBT <role>: DC-<hash> | <item> | <where>', which the swarm turns into tasks.
Options: --help; --role R (print only R's lines; R in theory closed active knowledge coordinator code); any other
  argument is an error (exit 2), so a mistyped flag never runs the full check silently.
Test hooks (copies and clones only): DEBT_REPO, DEBT_NODE.
"""
import os, re, subprocess, sys, time, glob
import signal

ROLES_OK = ("theory", "closed", "active", "knowledge", "coordinator", "code")
_args = sys.argv[1:]
if "--help" in _args or "-h" in _args:
    print(__doc__)
    sys.exit(0)
ONLY_ROLE = None
if "--role" in _args:
    _i = _args.index("--role")
    if _i + 1 >= len(_args) or _args[_i + 1] not in ROLES_OK:
        print("debt_check.py: --role needs one of %s" % ", ".join(ROLES_OK), file=sys.stderr)
        sys.exit(2)
    ONLY_ROLE = _args[_i + 1]
    del _args[_i:_i + 2]
if _args:
    print("debt_check.py: unknown argument(s) %s (see --help)" % " ".join(_args), file=sys.stderr)
    sys.exit(2)
# r3b self-timer (owner 2026-12-01: debt tracked by code; a check that outlives its caller's timeout does not run)
_T0 = time.time()
# M1 (SPEC_r2 §2h timer rule: never below the slowest measured run of the version in place): with debt_extra inside,
# measured 14.3, 18.4, 27.4 and 70.7 s on $SCRATCH clones (login nodes, 2026-12-04).  Final DEBT_LIMIT is set at the
# install from three timed runs on the real repo (SPEC_r3 §4 M1): 18.2, 13.2, 12.6 s at 8ae0faf (login23, 2026-12-04),
# median 13.2 -> 3x = 39.6 s, raised to the slowest measured run of this version (70.7 s) -> 71 s.  Hard 180 s unchanged.
_LIMIT = float(os.environ.get("DEBT_CHECK_LIMIT", "71"))
_HARD = float(os.environ.get("DEBT_CHECK_HARD", "180"))


def _watchdog(signum, frame):
    sys.stdout.flush()
    print("DEBT_CHECK SLOW %.1f (watchdog at %.0f s: killed itself before finishing; no DEBT NONE/FOUND line)"
          % (time.time() - _T0, _HARD), flush=True)
    os._exit(3)


signal.signal(signal.SIGALRM, _watchdog)
signal.alarm(max(1, int(_HARD)))
if os.environ.get("DEBT_CHECK_TEST_SLEEP"):
    time.sleep(float(os.environ["DEBT_CHECK_TEST_SLEEP"]))   # test hook: forced slow path

REPO = os.environ.get("DEBT_REPO") or os.path.expanduser("~/Pushforward_hardness")   # r3: DEBT_REPO = test/clone hook
BSO = os.path.join(REPO, "bs_optimizer")
NODE = os.environ.get("DEBT_NODE") or os.path.join(os.environ.get("SCRATCH", ""), "hn_logs/node")   # r3: test hook
debt = []
sys.path.insert(0, os.path.join(BSO, "node"))
from mech_common import SCOREDLINE as _SCOREDLINE_EARLY   # M1: the gate's SCORED parse, for the early run checks too


_GT = None   # r3b: path -> (log position, commit time) of the newest commit touching it; ONE git call for the whole run
_GT_EXACT = True   # False -> per-path git (the pre-r3b way) for every call; see git_time


def _git_time_slow(path):
    out = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%ct", "--", path],
                         stdout=subprocess.PIPE, universal_newlines=True).stdout.strip()
    return int(out) if out else 0


def git_time(path):
    """Same value as `git log -1 --format=%ct -- <path>` (file or directory; 0 if never committed).
    r3b: the per-path subprocess took 205 s of 325 s on the real repo; now one `git log --name-only` pass.
    Exact for paths under bs_optimizer/ while no merge brings bs_optimizer/ changes from a side branch (then a
    path-limited log and the plain log see the same commits). Checked at every run with one more git call: if such
    a merge exists, or for any path outside bs_optimizer/, the per-path call is used (correct, slow; the self-timer
    then reports it). --no-renames: a rename touches both names, as the path-limited log sees it."""
    global _GT, _GT_EXACT
    rel = os.path.relpath(os.path.join(REPO, path), REPO)
    if not (rel == "bs_optimizer" or rel.startswith("bs_optimizer/")):
        return _git_time_slow(path)
    if _GT is None:
        _GT = {}
        _GT_EXACT = not subprocess.run(["git", "-C", REPO, "log", "--merges", "--full-history", "--format=%H", "--",
                                        "bs_optimizer"], stdout=subprocess.PIPE, universal_newlines=True).stdout.strip()
        out = subprocess.run(["git", "-C", REPO, "log", "--format=%x00%ct", "--name-only", "--no-renames", "--",
                              "bs_optimizer"], stdout=subprocess.PIPE, universal_newlines=True).stdout if _GT_EXACT else ""
        ct, i = 0, 0
        for l in out.split("\n"):
            if l.startswith("\x00"):
                ct = int(l[1:]); i += 1
            elif l and l not in _GT:
                _GT[l] = (i, ct)
    if not _GT_EXACT:
        return _git_time_slow(path)
    if rel in _GT:
        return _GT[rel][1]
    hits = [v for k, v in _GT.items() if k.startswith(rel + "/")]
    return min(hits)[1] if hits else 0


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
INBOX = os.path.realpath(os.path.join(BSO, "active/inbox"))
# r3 (owner 2026-12-01 (ii)): INDEX rows by their own first cell, "file | task | version | status | cited by"
index_rows = {}
for l_ in index_txt.splitlines():
    c_ = [x.strip() for x in l_.split("|")]
    if len(c_) >= 4 and re.match(r"[^\s/]+\.md\Z", c_[0]):
        index_rows.setdefault(c_[0], c_)


def _heading(path):
    try:
        for l_ in open(path, errors="replace"):
            if l_.strip():
                return l_.strip()
    except OSError:
        pass
    return ""


def is_request(f, path=None):
    """r3: a request is recognised by its content (its first line: 'request(s)' among the first three words of the
    heading, e.g. '# Test request', '# Why-task request', '# R-H15 requests') or by its INDEX row (task or version
    cell says request, and the row is not an answer), never by the word 'request' in its file name."""
    h_ = re.sub(r"^#+\s*", "", _heading(path or os.path.join(BSO, "active/inbox", f)))
    if re.match(r"(?i)(answer|reply)\b", h_):   # M1 (review item 3): "Answer to request ..." is an answer, never a request
        return False
    if re.match(r"(?i)(\S+\s+){0,2}requests?\b", h_):
        return True
    row = index_rows.get(f)
    return bool(row) and not re.match(r"(?i)answer", row[1]) and bool(re.search(r"(?i)\brequests?\b", row[1] + " " + row[2]))


def is_contract(f):
    """r3: a contract is an active/inbox file (top level or merged/) that is not a request and not an answer, whose
    name says contract / rev<n> / v<n>, or whose INDEX row's version cell starts rev<n> / v<n>."""
    p_ = os.path.join(BSO, "active/inbox", f)
    if not os.path.isfile(p_):
        p_ = os.path.join(BSO, "active/inbox/merged", f)
    if not os.path.isfile(p_) or is_request(f, p_):
        return False
    if re.match(r"(?i)#*\s*answer", _heading(p_)) or re.match(r"(?i)answer", (index_rows.get(f) or ["", ""])[1]):
        return False
    row = index_rows.get(f)
    return bool(re.search(r"(?i)contract|[-_]rev\d|[-_]v\d", f)) or bool(row and re.match(r"(?i)(rev|v)\s?\d", row[2]))


for f, p, old in inbox("active"):
    if f not in index_rows and f not in index_txt:
        debt.append(("active", "active/inbox/%s is not in INDEX.md" % f))
    elif git_time(p) > git_time(index_p):
        debt.append(("active", "INDEX.md is older than active/inbox/%s" % f))
    if is_request(f, p):
        line = " | ".join(index_rows.get(f, [])) or next((l for l in index_txt.splitlines() if f in l), "")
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
        # M1 (review of 6777e88, item 4): the gate's parse (SCOREDLINE + whole verdict cell), not '^SCORED: <label> |'
        if not any(m_.group(1) == lab and re.search(r"\|[ \t]*(held|missed)[ \t]*(?:\||\Z)", "|" + m_.group(2))
                   for m_ in (_SCOREDLINE_EARLY.match(l_) for l_ in txt.splitlines()) if m_):
            debt.append(("theory", "run %s (task %s) has no SCORED line" % (lab, task)))
        if not re.search(r"^\| *%s *\|" % re.escape(lab), runs_md, re.M):
            debt.append(("knowledge", "run %s (task %s) has no RUNS.md row" % (lab, task)))

# ---- r3: miss routing, WHY-OPEN tests and their follow-up (cam's r2 musts 1-4; owner 2026-12-01 (i), (ii)) ----
# A label is missed when ANY of its counting SCORED lines has a whole '| missed |' cell (must 1): the line is parsed
# exactly as bench/gate_check.py parses it (SCOREDLINE, node/mech_common.py, byte-identical to the gate's), and only
# in *_theory.md notes, where the gate reads SCORED lines.  The gate's last-line rule answers only "is this run
# scored"; a miss stays a miss, so several distinct predictions under one label (P3_theory.md L150-L152) each count.
sys.path.insert(0, os.path.join(BSO, "node"))
from mech_common import SCOREDLINE as _GATE_SCOREDLINE
_CELL = r"\|[ \t]*%s[ \t]*(?:\||\Z)"
_notes_txt = ""
for p_ in glob.glob(os.path.join(BSO, "active/gates/notes/*.md")):
    _notes_txt += open(p_, errors="replace").read() + "\n"
_theory_txt = ""
_missed, _scored_any = set(), set()
for p_ in sorted(glob.glob(os.path.join(BSO, "active/gates/notes/*_theory.md"))):
    t_ = open(p_, errors="replace").read()
    _theory_txt += t_ + "\n"
    for l_ in t_.splitlines():
        m_ = _GATE_SCOREDLINE.match(l_)
        if m_ and re.search(_CELL % "(held|missed)", "|" + m_.group(2)):
            _scored_any.add(m_.group(1))
            if re.search(_CELL % "missed", "|" + m_.group(2)):
                _missed.add(m_.group(1))


def _w(lab):
    """the label as a whole token (labels may hold '.', '-', '_'); a sentence's '.' or a log name '<label>.log' after it
    still cites it, '<label>_try3' or '<label>.5' does not"""
    return r"(?<![A-Za-z0-9_.-])%s(?=\Z|[^A-Za-z0-9_.-]|[.-](?:\Z|[^A-Za-z0-9_])|\.(?:log|txt|json|out|csv|md)\b)" % re.escape(lab)


# WHY-OPEN in CHARTER L427's one-line form only: "WHY-OPEN: <label> | <cause> | TEST: <active/inbox file>", column 0;
# [ \t]* never crosses a line, so a separate "TEST:" line never counts (must 2).  The TEST file counts only if its
# realpath lies under <repo>/bs_optimizer/active/inbox/ (merged/ included) and it is a file (must 3).
WHYOPEN1 = re.compile(r"^WHY-OPEN:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|[^\n]*\|[ \t]*TEST:[ \t]*(\S+)[ \t]*$", re.M)


def _test_path(tp):
    tp = tp.strip().strip("`")
    full = os.path.realpath(tp if os.path.isabs(tp) else os.path.join(REPO, tp))
    return full if os.path.isfile(full) and full.startswith(INBOX + os.sep) else None


_why_tests = []   # (label, TEST as written, resolved path or None, note file)
for p_ in sorted(glob.glob(os.path.join(BSO, "active/gates/notes/*.md"))):
    for m_ in WHYOPEN1.finditer(open(p_, errors="replace").read()):
        _why_tests.append((m_.group(1), m_.group(2), _test_path(m_.group(2)), os.path.basename(p_)))
_test_files = {os.path.realpath(t) for _, _, t, _ in _why_tests if t}

# (ii) a missed label is routed only by an active/inbox CONTRACT citing it (never a request, never a WHY-OPEN TEST
# file), by ASSIGNMENTS.json, or by a column-0 MISS-ROUTED line in a gate note (coordinator check; must 4: the
# gate's parse, any-missed).
_contract_txt = ""
for p_ in glob.glob(os.path.join(BSO, "active/inbox/*.md")) + glob.glob(os.path.join(BSO, "active/inbox/merged/*.md")):
    f_ = os.path.basename(p_)
    if os.path.realpath(p_) in _test_files or f_ in ("README.md", "INDEX.md") or not is_contract(f_):
        continue
    _contract_txt += open(p_, errors="replace").read() + "\n"
_asg_txt = open(os.path.join(BSO, "active/gates/ASSIGNMENTS.json"), errors="replace").read()
for lab in sorted(_missed):
    e_ = _w(lab)
    if re.search(e_, _contract_txt) or re.search(e_, _asg_txt) or \
       re.search(r"^MISS-ROUTED:[ \t]*%s[ \t]*\|" % re.escape(lab), _notes_txt, re.M):
        continue
    debt.append(("coordinator", "missed prediction %s has no active contract, assignment or MISS-ROUTED line" % lab))

# the theory admin routes every miss (owner 2026-11-30, "B" to the PS12 ruling; SWARM_SETUP §0c): another role's
# routing does not discharge it.  "By the theory admin" = written in a *_theory.md note (file path only; notes carry no
# per-line signer); auto MISS-ROUTED lines that score_aborted.py writes for runs with no result count (CHARTER L421/
# L423).  Needed: "MISS-ROUTED: <label> | <reason>" or a one-line WHY-OPEN whose TEST file resolves under active/inbox.
# The R-H2b diagnosis has no line format; it stays with the theory and closed audits.
_theory_why = {(l, t) for l, _, t, n in _why_tests if n.endswith("_theory.md")}
for lab in sorted(_missed):
    if re.search(r"^MISS-ROUTED:[ \t]*%s[ \t]*\|" % re.escape(lab), _theory_txt, re.M):
        continue
    if any(l == lab and t for l, t in _theory_why):
        continue
    debt.append(("theory", "missed prediction %s has no theory-admin MISS-ROUTED line or one-line WHY-OPEN with a TEST file under active/inbox" % lab))

# every open why gets a test at once (CHARTER L427): each one-line WHY-OPEN's TEST must resolve under active/inbox;
# r3 (owner 2026-12-01 (i)): and the TEST file must have its OWN INDEX.md row whose status cell names a contract
# (an active/inbox file that is a contract, or "<task id> contract" for a STATUS.json task) or an open ASSIGNMENTS item;
# a TEST file that is itself a contract counts through its own row.  Otherwise nobody owes the follow-up: active debt.
_sids = {x["id"] for x in json.load(open(os.path.join(BSO, "STATUS.json")))["directions"]}
_done_tests = set()
for lab, tp, full, note in _why_tests:
    if not full:
        debt.append(("active", "WHY-OPEN %s names TEST %s, which is not a file under bs_optimizer/active/inbox/" % (lab, tp)))
        continue
    if full in _done_tests:
        continue
    _done_tests.add(full)
    f_ = os.path.basename(full)
    row = index_rows.get(f_)
    st_ = row[3] if row else ""
    named = [f_] if (row and is_contract(f_)) else []   # a TEST that is itself a contract, with its own row, is its follow-up
    named += [x for x in re.findall(r"[A-Za-z0-9_.\-]+\.md", st_) if x != f_ and is_contract(x)]
    named += [x for x in re.findall(r"\b([A-Za-z0-9][A-Za-z0-9_\-]*) contract", st_) if x in _sids]
    named += [x for x in assigned if len(x) > 2 and re.search(r"\b%s\b" % re.escape(x), st_)]
    if not named:
        debt.append(("active", "WHY-OPEN TEST %s (%s) has no inbox index row of its own naming a contract or an open assignment"
                     % (f_, lab)))
# a held/missed SCORED line whose text says suspect / not proven / open needs a WHY-OPEN line for its label
# (lines dated from 2026-11-30 18:05; unchanged in r3).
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

# summaries older than what they summarise (facts are knowledge/facts/<ID>.md, each with an "Area: <area>" line)
_fact_files = sorted(glob.glob(os.path.join(BSO, "knowledge/facts/*.md")))
_fact_area, _fact_text = {}, {}
for f_ in _fact_files:
    t_ = open(f_, errors="replace").read()
    _fact_text[os.path.basename(f_)[:-3]] = t_
    a_ = re.search(r"^Area:[ \t]*([a-z]+)", t_, re.M)
    if not a_:
        debt.append(("knowledge", "%s has no Area: line" % os.path.relpath(f_, BSO)))
        continue
    _fact_area.setdefault(a_.group(1), []).append(f_)
for area_, files_ in sorted(_fact_area.items()):
    summ = os.path.join(BSO, "knowledge", area_, "SUMMARY.md")
    newest_ = max(files_, key=git_time)
    if not os.path.exists(summ):
        debt.append(("knowledge", "area %s has facts but no knowledge/%s/SUMMARY.md" % (area_, area_)))
    elif git_time(summ) < git_time(newest_):
        debt.append(("knowledge", "knowledge/%s/SUMMARY.md older than %s" % (area_, os.path.relpath(newest_, BSO))))
top = os.path.join(BSO, "knowledge/SUMMARY.md")
newest = max([git_time(f) for f in _fact_files] or [0])
if git_time(top) < newest:
    debt.append(("knowledge", "knowledge/SUMMARY.md older than the newest fact"))
# the index has exactly one line per fact file, and each fact file's id is its heading's id
_idx_p = os.path.join(BSO, "knowledge/INDEX.md")
_idx_ids = re.findall(r"^\| ([A-Z]{1,3}\d+[a-z]?) \|", open(_idx_p, errors="replace").read(), re.M) if os.path.exists(_idx_p) else []
for i_ in sorted(set(_fact_text) - set(_idx_ids)):
    debt.append(("knowledge", "fact %s has no line in the knowledge index (knowledge/INDEX)" % i_))
for i_ in sorted(set(_idx_ids) - set(_fact_text)):
    debt.append(("knowledge", "knowledge index (knowledge/INDEX) line %s has no knowledge/facts/%s.md" % (i_, i_)))
for i_ in sorted({x for x in _idx_ids if _idx_ids.count(x) > 1}):
    debt.append(("knowledge", "knowledge index (knowledge/INDEX) has more than one line for %s" % i_))
for i_, t_ in sorted(_fact_text.items()):
    if not re.match(r"#{1,3} %s\. " % re.escape(i_), t_):
        debt.append(("knowledge", "knowledge/facts/%s.md does not start with '# %s. <outcome>'" % (i_, i_)))
# a fact that records a saved state has an ASSETS.md row naming it (R-H0b searches ASSETS.md for what already exists)
_as_p = os.path.join(BSO, "knowledge/ASSETS.md")
_as_txt = open(_as_p, errors="replace").read() if os.path.exists(_as_p) else ""
_as_rows = [l for l in _as_txt.splitlines() if l.startswith("|")]
for i_, t_ in sorted(_fact_text.items()):
    if re.search(r"\bSaved\b|STATE SAVED|state_k\d|saved states?\b", t_) and \
            not any(re.search(r"(?<![A-Za-z0-9])%s(?![A-Za-z0-9])" % re.escape(i_), l) for l in _as_rows):
        debt.append(("knowledge", "fact %s records a saved state but knowledge/ASSETS.md has no row naming it" % i_))
# a planned product (ASSETS.md row whose last cell starts 'planned', added when its contract is approved) whose run has
# finished exit 0 is archived: the row says what the run made, and its fact (owner, 2026-12-07)
_done_ok = set()
if os.path.exists(done):
    for _l in open(done, errors="replace"):
        _ws = _l.split()
        if len(_ws) > 1 and _ws[1] == "exit=0":
            _done_ok.add(_ws[0])
def _expand_ids(cell):
    """run ids in a cell; 'x_a{1,2}_s5' stands for x_a1_s5 and x_a2_s5 (2026-12-08: shorthand ids were missed)"""
    out, d_, buf = [], 0, ""
    for ch in cell.replace("`", " "):
        d_ += (ch == "{") - (ch == "}")
        buf += " " if ch in ",;" and d_ == 0 else ch
    for tok in re.findall(r"[A-Za-z0-9_.{},+-]+", buf):
        parts = [tok]
        while any("{" in t_ for t_ in parts):
            nxt = []
            for t_ in parts:
                m_ = re.search(r"\{([^{}]*)\}", t_)
                if not m_:
                    nxt.append(t_)
                    continue
                nxt += [t_[:m_.start()] + o_ + t_[m_.end():] for o_ in m_.group(1).split(",")]
            parts = nxt
        out += [t_.strip(",") for t_ in parts if t_.strip(",")]
    return out


for _l in _as_rows:
    _c = [c_.strip() for c_ in _l.strip().strip("|").split("|")]
    if len(_c) >= 5 and _c[-1].lower().startswith("planned"):
        _ran = [x_ for x_ in _expand_ids(_c[3]) if x_ in _done_ok]
        if _ran:
            debt.append(("knowledge", "ASSETS.md row %s is still 'planned' but run %s finished exit 0: record what it made and its fact"
                         % (_c[0][:60], ",".join(_ran))))
if git_time(os.path.join(BSO, "closed/SUMMARY.md")) < git_time(os.path.join(BSO, "closed/README.md")):
    debt.append(("closed", "closed/SUMMARY.md older than closed/README.md"))

# closed, the index (owner 2026-12-07: closed keeps one line per closed, on-hold or retired item, read whole by its
# expert; the line is edited in the same commit as any change of state). Checks: (a) every STATUS.json entry that is
# closed or on hold has a line (same id, or a line whose record cites the entry's file) in the same state; (b) a line
# for an entry STATUS.json shows in another state says reopened or retired; (c) every anchored entry of
# closed/README.md and active/ON_HOLD_2026-11-28.md is cited by a line; (d) every path a line cites exists, with its
# anchor.
_ci_p = os.path.join(BSO, "closed/INDEX.md")
# 2026-12-08 (audit of the 12-07 check): a reopened item is checked whether its line was found by id or by its record's
# file; the file fallback never borrows another STATUS item's line (P4/P7 shared a file); anchors are found in every
# closed/*.md and active/ON_HOLD_*.md record, above a heading or named for a closed / on-hold STATUS item (OH5's anchor
# sits above a bullet); paths are checked in every cell, not only the record cell; a repeated id is debt; the state is
# the state cell's first word(s), not a substring anywhere in it.
_CI_PATH = re.compile(r"`((?:active|closed|knowledge|theory|bench|node|setup)/[^`\s]*)`")
_CI_STATE = re.compile(r"^(closed|on hold|reopened|retired|revived)\b")
if not os.path.exists(_ci_p):
    debt.append(("closed", "closed/INDEX (the closed index) is missing (one line per closed, on-hold or retired item)"))
else:
    _ci_rows = {}
    _ci_cited = []
    for _l in open(_ci_p, errors="replace"):
        _c = [c_.strip() for c_ in _l.strip().strip("|").split("|")]
        if not _l.startswith("| ") or len(_c) < 2 or _c[0] in ("id", "file") or set(_c[0]) <= set("-"):
            continue
        _all = _CI_PATH.findall(_l) + [x_ for x_ in re.findall(r"`([^`]+)`", _c[0]) if "/" in x_]
        if len(_c) >= 6:
            if _c[0] in _ci_rows:
                debt.append(("closed", "closed index (closed/INDEX) has more than one line for %s" % _c[0]))
            _ci_rows[_c[0]] = (_c[1].lower(), re.findall(r"`([^`]+)`", _c[-1]))
            if not _CI_STATE.match(_c[1].lower()):
                debt.append(("closed", "closed index (closed/INDEX) line for %s has state '%s', which is not closed, on hold, reopened, retired or revived" % (_c[0], _c[1][:40])))
        _ci_cited += _all
    _st_all = json.load(open(os.path.join(BSO, "STATUS.json")))
    _st_ents = [(e_.get("id"), e_) for e_ in _st_all.get("directions", [])]
    _st_ents += [(k_, v_) for k_, v_ in _st_all.items() if k_ != "directions" and isinstance(v_, dict) and "status" in v_]
    _st_ids = {i_ for i_, _ in _st_ents if i_}
    _want = {"closed": "closed", "on_hold_inconclusive": "on hold"}
    _held_ids = {i_.lower() for i_, e_ in _st_ents if i_ and e_.get("status") in _want}
    for _sid, _e in _st_ents:
        _s = _e.get("status")
        _row = _ci_rows.get(_sid)
        if _row is None and _e.get("file"):
            _row = next((r_ for k_, r_ in _ci_rows.items() if k_ not in _st_ids and _e["file"] in r_[1]), None)
        _state = _CI_STATE.match(_row[0]).group(1) if _row is not None and _CI_STATE.match(_row[0]) else None
        if _s in _want:
            if _row is None:
                debt.append(("closed", "STATUS.json %s is %s but the closed index (closed/INDEX) has no line for it" % (_sid, _s)))
            elif _state != _want[_s]:
                debt.append(("closed", "closed index (closed/INDEX) line for %s says '%s' but STATUS.json says %s" % (_sid, _row[0][:40], _s)))
        elif _row is not None and _state not in ("reopened", "retired", "revived"):
            debt.append(("closed", "closed index (closed/INDEX) line for %s says '%s' but STATUS.json says %s: edit the line" % (_sid, _row[0][:40], _s)))
    _recs = sorted(glob.glob(os.path.join(BSO, "closed/*.md")) + glob.glob(os.path.join(BSO, "active/ON_HOLD_*.md")))
    for _fp in _recs:
        _rel = os.path.relpath(_fp, BSO)
        if _rel in ("closed/INDEX.md", "closed/SUMMARY.md"):
            continue
        _txt = open(_fp, errors="replace").read()
        for _m in re.finditer(r'<a id="([^"]+)"></a>[ \t]*\n(#{1,2} )?', _txt):
            _a = _m.group(1)
            if (_m.group(2) or _a.lower() in _held_ids) and "%s#%s" % (_rel, _a) not in _ci_cited:
                debt.append(("closed", "%s#%s has no line in the closed index (closed/INDEX)" % (_rel, _a)))
    for _pth in sorted(set(_ci_cited)):
        for _one in re.split(r",\s*", _pth):
            _f, _, _a = _one.partition("#")
            _fp = os.path.join(BSO, _f.rstrip("/"))
            if any(ch_ in _f for ch_ in "*?<>"):
                continue
            if not os.path.exists(_fp):
                debt.append(("closed", "closed index (closed/INDEX) cites %s, which does not exist" % _one))
            elif _a and '<a id="%s"></a>' % _a not in open(_fp, errors="replace").read():
                debt.append(("closed", "closed index (closed/INDEX) cites %s, but %s has no anchor %s" % (_one, _f, _a)))

# knowledge, R-H15 (charter §7: every optimizer difference explained, or an open active/ task for it; owner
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
    debt.append(("knowledge", "knowledge/SUMMARY.md has no 'Unexplained differences' section (R-H15)"))
else:
    for b in re.findall(r"^- (.+)$", m.group(1), re.M):
        cov = re.findall(r"COVERED: ([A-Za-z0-9_\-]+)", b)
        req = re.findall(r"REQUESTED: (active/inbox/\S+?\.md)", b)
        # owner 2026-12-14: a gap no design ledger row depends on ends 'PARKED: <reason>' and owes no task
        ok = any(c in open_ids for c in cov) or any(os.path.exists(os.path.join(BSO, r)) for r in req) or \
            bool(re.search(r"PARKED: \S", b))
        if not ok:
            debt.append(("knowledge", "unexplained difference with no open task or filed request (R-H15): %s" % b[:90]))

# r3, knowledge (owner 2026-12-01: "If we don't record gaps in our understanding, and if we don't follow up, this whole
# swarm becomes useless. Not following up on a result is the same thing as improperly closing it"; CHARTER L82/L171
# as changed at 38ae9e5: knowledge records the outcome of every run as a fact, our own designs included).
# Knowledge facts = knowledge/**/*.md except RUNS.md (the ledger), the SUMMARY.md files (summaries cite facts) and
# knowledge/inbox/ (unmerged).  Knowledge lines = those files plus the knowledge gate notes (*_knowledge.md).
_kfacts_txt, _klines_txt = "", ""
for p_ in sorted(glob.glob(os.path.join(BSO, "knowledge/**/*.md"), recursive=True)):
    r_ = os.path.relpath(p_, os.path.join(BSO, "knowledge"))
    if r_.startswith(("inbox" + os.sep, "history" + os.sep)) or os.path.basename(p_) in ("RUNS.md", "SUMMARY.md", "INDEX.md", "ASSETS.md", "CONVENTIONS.md"):
        continue
    t_ = open(p_, errors="replace").read()
    _kfacts_txt += t_ + "\n"
    _klines_txt += t_ + "\n"
for p_ in sorted(glob.glob(os.path.join(BSO, "active/gates/notes/*_knowledge.md"))):
    _klines_txt += open(p_, errors="replace").read() + "\n"

# (iii) moved to node/debt_extra.py (debt increment 2, installed with M1): every run (any exit but 77, scored or not)
# and everything else new owes a knowledge fact or a NOT-A-RESULT / NOT-NEW line, as bench/gate_check.py
# knowledge_cites defines the record (one definition; the gate refuses on it too).

# (iv) every missed label (any counting missed line) and every WHY-OPEN label needs its gap checked against what covers
# it: a bullet of the 'Unexplained differences' section of knowledge/SUMMARY.md that names the label and passes R-H15
# (COVERED: <open task> or REQUESTED: <existing active/inbox file>), or a column-0 line
#   COVER-CHECKED: <label> | <file> | covers: <parts> | uncovered: <parts or none>[ | REQUESTED: active/inbox/<file> | DEFERRED (L426)]
# in a knowledge file or knowledge note, whose <file> exists; when 'uncovered' is not 'none', the same line names a
# REQUESTED file that exists or says DEFERRED (L426) (knowledge_scope_1 (d)2).
COVERCHK = re.compile(r"^COVER-CHECKED:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|[ \t]*(\S+)[ \t]*\|[ \t]*covers:[ \t]*(\S[^|\n]*)\|"
                      r"[ \t]*uncovered:[ \t]*(\S[^|\n]*?)[ \t]*(\|[^\n]*)?$", re.M)
_bul = re.findall(r"^- (.+)$", m.group(1), re.M) if m else []


def _rs2_ok(b):
    if re.search(r"PARKED: \S", b):       # owner 2026-12-14
        return True
    return any(c in open_ids for c in re.findall(r"COVERED: ([A-Za-z0-9_\-]+)", b)) or \
        any(os.path.isfile(os.path.join(BSO, r)) for r in re.findall(r"REQUESTED: (active/inbox/\S+?\.md)", b))


_cover = {}
for mc in COVERCHK.finditer(_klines_txt):
    lab, fl, unc, tail = mc.group(1), mc.group(2).strip("`"), mc.group(4).strip(), mc.group(5) or ""
    ok = os.path.exists(fl if os.path.isabs(fl) else os.path.join(REPO, fl)) or os.path.exists(os.path.join(BSO, fl))
    if ok and not re.match(r"(?i)none\Z", unc):
        ok = "DEFERRED (L426)" in tail or any(os.path.isfile(os.path.join(BSO, r))
                                              for r in re.findall(r"REQUESTED:[ \t]*(active/inbox/\S+?\.md)", tail))
    _cover[lab] = _cover.get(lab, False) or ok
for lab in sorted(_missed | {l for l, _, _, _ in _why_tests} | set(re.findall(r"^WHY-OPEN:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|", _notes_txt, re.M))):
    if _cover.get(lab) or any(re.search(_w(lab), b) and _rs2_ok(b) for b in _bul):
        continue
    debt.append(("knowledge", "cover not checked %s: no Unexplained-differences bullet naming it with COVERED/REQUESTED and no complete COVER-CHECKED line" % lab))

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
    if _stt in ("on_hold_inconclusive", "closed", "done", "parked"):
        continue   # staged code of a held, finished or parked task is not owed an install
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
# M1 (debt increment 2, SPEC_r3 §2h): node/debt_extra.py's items (every result owes a fact; follow-up checks C1-C6;
# D31-D38) in this run's output, under this run's own time limit.  It also rewrites the per-role files
# $DEBT_NODE/debt/DEBT_<role>.txt (--write).  A failure, timeout or missing final line is a coordinator debt line.
_dx_t = max(5, int(_HARD - (time.time() - _T0) - 5))
try:
    _dx = subprocess.run([sys.executable, "-I", os.path.join(BSO, "node/debt_extra.py"), "--write"],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, timeout=_dx_t)
    _dx_out, _dx_rc = _dx.stdout, _dx.returncode
except subprocess.TimeoutExpired:
    _dx_out, _dx_rc = "timed out after %d s" % _dx_t, 124
for _l in _dx_out.splitlines():
    _m = re.match(r"DEBT (\w+): (.*)$", _l)
    if _m:
        debt.append((_m.group(1), "[extra] " + _m.group(2)))
if _dx_rc or not re.search(r"^DEBT_EXTRA (NONE|FOUND)", _dx_out, re.M):
    debt.append(("coordinator", "node/debt_extra.py DID NOT RUN (rc %d): %s" % (_dx_rc, _dx_out.strip()[-200:].replace("\n", " / "))))
_shown = [(r, i) for r, i in debt if not _assigned(i)]
_hidden = len(debt) - len(_shown)
debt = _shown
if ONLY_ROLE:   # --role R: only R's lines (the summary line names R only)
    debt = [(r, i) for r, i in debt if r == ONLY_ROLE or "DID NOT RUN" in i]   # a failure is never filtered away
for role, item in debt:
    print("DEBT %s: %s" % (role, item))


# Every debt item becomes a swarm task (owner 2026-12-08: "all debt needs to become an active task"). debt_extra's items
# are already in $NODE/debt/DEBT_<role>.txt (--write); this check's own items go to $NODE/debt/DEBT_<role>.check.txt in
# the form the swarm reads (node/swarm/sources.py DEBT_RE): 'DEBT <role>: DC-<8 hex> | <item> | <where>'. The id is a
# hash of role and item (an age tag removed), so it stays the same while the item stays open; the file is rewritten on
# every full run, so a fixed item disappears. <where> is the place the fix is written (the swarm job's write set).
def _where(role, item):
    if role == "theory":
        m_ = re.search(r"\(task ([A-Za-z0-9.+-]+)\)", item)
        return "active/gates/notes/%s_theory.md" % m_.group(1) if m_ else "theory/"
    if role in ("knowledge", "closed", "active"):
        return role + "/"
    if role == "coordinator":
        for f_ in ("STATUS.json", "PROGRESS.md"):
            if f_ in item:
                return f_
        if re.search(r"missed prediction|no fork or worker", item):
            return "active/gates/ASSIGNMENTS.json"
    return "-"


def write_debt_files(items, node_dir):
    import hashlib, io
    d_ = os.path.join(node_dir, "debt")
    os.makedirs(d_, exist_ok=True)
    stamp = "# debt_check %s; each line is a swarm task until its fix clears it\n" % time.strftime("%Y-%m-%dT%H:%M:%S")
    for r_ in ROLES_OK:
        body = []
        for role, item in items:
            if role != r_ or item.startswith("[extra] "):
                continue
            key = re.sub(r"\s*\(>1 day[^)]*\)", "", item).strip()
            did = "DC-" + hashlib.md5(("%s|%s" % (role, key)).encode()).hexdigest()[:8]
            body.append("DEBT %s: %s | %s | %s\n" % (role, did, key.replace("|", "/"), _where(role, key)))
        tmp = os.path.join(d_, ".DEBT_%s.check.tmp" % r_)
        with io.open(tmp, "w", encoding="utf-8") as f_:
            f_.write(stamp + "".join(body) + ("DEBT NONE\n" if not body else ""))
        os.replace(tmp, os.path.join(d_, "DEBT_%s.check.txt" % r_))


if not ONLY_ROLE and NODE.strip("/"):
    try:
        write_debt_files(debt, NODE)
    except OSError as e_:
        print("DEBT coordinator: debt task files not written to %s/debt: %s" % (NODE, e_))
if _hidden:
    print("DEBT INFO: %d item(s) covered by an open assignment (ASSIGNMENTS.json)" % _hidden)
roles = sorted({r for r, _ in debt})
print("DEBT FOUND (%s)" % ", ".join(roles) if roles else "DEBT NONE")
signal.alarm(0)
_wall = time.time() - _T0
print("DEBT_CHECK WALL %.1f s (limit %.0f s)" % (_wall, _LIMIT))
if _wall > _LIMIT:
    print("DEBT_CHECK SLOW %.1f" % _wall)
    sys.exit(3)
