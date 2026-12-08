#!/usr/bin/env python3
"""debt_extra.py -- debt increment 2 (MACHINERY debt_extra r1, active_admin:am4 fork, 2026-12-01). Read-only except for
the per-role debt files it writes under $SCRATCH/hn_logs/node/debt/ (option --write).  CPU, seconds.

Owner, 2026-12-01: "Everything new is a knowledge fact."  "I want debt to be tracked via code, not just with agents. All
debt is to be removed the second it is detected".  "Not following up on a result is the same thing as improperly closing
it."  Line forms: node/FORMAT_DEBT.md.  Baseline: node/DEBT_BASELINE.

Prints one column-0 line per debt item, 'DEBT <role>: <id> | <what> | <where>', then 'DEBT_EXTRA NONE' or
'DEBT_EXTRA FOUND <role>=<n> ...'.  Items first seen before the baseline are BACKLOG: they print as one counted line per
role and kind ('DEBT <role>: BACKLOG <kind> <n> (was <m> at baseline) | list: <file>'), listed in full in
DEBT_<role>.backlog.txt (--write) or with --backlog on stdout.  A backlog count never hides an item; it only keeps a
list made before the rule from flooding each turn, and it can only shrink.

Checks (owner role in brackets; README maps each to the owner's words):
  B  [knowledge] everything new owes a knowledge fact or an explicit 'NOT-NEW: <id> | <reason>' / 'NOT-A-RESULT: ...'
     line (the gate's definition, bench/gate_check.py knowledge_cites): runs (done.txt, every exit but 77/SKIP; RUNS.md
     rows), gate-note finding lines (SCORED, WHY-OPEN, MISS-ROUTED, INVESTIGATE(D), CODE: FAIL, OWNER QUESTION, FINDING,
     theory diagnosis headings and blocks), review-only code notes, closed/ re-openings, active/inbox files.
  C1 [theory] follow-up phrases ('pending', 'owed', 'untested', 'if needed', 'unresolved', 'contradicted', ...) in
     theory/*.md and *_theory.md need 'FOLLOW-UP: <id> -> <target>' in a theory file.
  C2 [theory] a WHY-OPEN / MISS-ROUTED routing line that names an active/inbox file the INDEX marks superseded, or a
     request whose INDEX row names its contract (re-point the line to the contract).
  C3 [closed] 'MISS-ROUTED: ... no task' lines, 'not needed now' answers, revive/reopen triggers, and closed/ follow-up
     phrases need 'FOLLOW-UP: <id> -> <target>' in a closed file.
  C4 [closed, coordinator] a record saying an owner answer is pending while PROGRESS's last 'Open owner questions:' says
     none.
  C5 [active] a FOLLOW-UP line whose target contract / assignment does not exist (a dangling follow-up).
  C6 [coordinator] STATUS.json disagreeing with the task's notes: status proposed / contract_pending_audit while the
     active note's last CONSOLIDATED is ALL_FOUR_PASS.
  (debt_check r3 already checks: unanswered requests, WHY-OPEN TESTs without a contract or assignment, approved tasks
  without an assignment, missed labels not routed, cover not checked, STATUS older than its notes. Not repeated here.)

Run:  python3 bs_optimizer/node/debt_extra.py [--write] [--backlog] [--role R] [--baseline-counts]
Hooks for tests and clones only: DEBT_REPO, DEBT_NODE, DEBT_OUT, DEBT_GATE (the gate_check.py to import), DEBT_BASEFILE.
"""
import datetime, glob, hashlib, importlib.util, io, json, os, re, subprocess, sys, time

REPO = os.environ.get("DEBT_REPO") or os.path.expanduser("~/Pushforward_hardness")
B = "bs_optimizer"
BSO = os.path.join(REPO, B)
NODE = os.environ.get("DEBT_NODE") or os.path.join(os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie"), "hn_logs/node")
OUT = os.environ.get("DEBT_OUT") or os.path.join(NODE, "debt")
NOTES = B + "/active/gates/notes/"
ROLES = ("theory", "closed", "active", "knowledge", "coordinator")


def _gate():
    """the gate's definition of 'knowledge records <id>' (one place: bench/gate_check.py)"""
    p = os.environ.get("DEBT_GATE") or os.path.join(BSO, "bench/gate_check.py")
    spec = importlib.util.spec_from_file_location("gate_check_for_debt", p)
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    g.REPO = REPO
    return g


G = _gate()


def git(*a, inp=None):
    p = subprocess.run(["git", "--no-replace-objects", "-C", REPO] + list(a), input=inp, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode:
        raise SystemExit("debt_extra: git %s failed: %s" % (" ".join(a[:2]), p.stderr.decode("utf-8", "replace")[:200]))
    return p.stdout


def tree(rev):
    """{path: blob} of bs_optimizer at rev: one ls-tree pass"""
    out = {}
    for ent in git("ls-tree", "-r", "-z", rev, "--", B).decode("utf-8", "replace").split("\0"):
        if ent:
            meta, path = ent.split("\t", 1)
            if meta.split()[1] == "blob":
                out[path] = meta.split()[2]
    return out


def blobs(ids):
    """{blob: text}: one cat-file --batch pass"""
    ids = sorted(set(ids))
    raw = git("cat-file", "--batch", inp="".join(i + "\n" for i in ids).encode())
    out, pos = {}, 0
    for i in ids:
        nl = raw.index(b"\n", pos)
        hdr = raw[pos:nl].split()
        if len(hdr) < 3 or hdr[1] != b"blob":
            raise SystemExit("debt_extra: cat-file: %r" % raw[pos:nl][:80])
        n = int(hdr[2])
        out[i] = raw[nl + 1:nl + 1 + n].decode("utf-8", "replace")
        pos = nl + 1 + n + 1
    return out


def scanned(path):
    return path.endswith((".md", ".json")) and "/theory/history/" not in path and (
        path.startswith((NOTES, B + "/theory/", B + "/closed/", B + "/knowledge/", B + "/active/inbox/"))
        or path in (B + "/STATUS.json", B + "/PROGRESS.md", B + "/active/gates/ASSIGNMENTS.json")
        or re.match(re.escape(B) + r"/active/ON_HOLD[^/]*\.md\Z", path) is not None)


def _ts(s):
    """ISO time with offset (2026-12-01T05:07:17+00:00) -> epoch; python 3.6: no fromisoformat, %z without ':'"""
    try:
        s = re.sub(r"([+-]\d\d):(\d\d)\Z", r"\1\2", s.replace("Z", "+00:00"))
        return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z").timestamp()
    except ValueError:
        return 0.0


# ---- baseline (node/DEBT_BASELINE: 'BASELINE: <commit> | <ISO time> | <reason>'; 'BACKLOG_AT_BASELINE: <role> <kind> <n>')
BASEFILE = os.environ.get("DEBT_BASEFILE") or os.path.join(BSO, "node/DEBT_BASELINE")
_bt = open(BASEFILE).read() if os.path.exists(BASEFILE) else ""
_m = re.search(r"^BASELINE:[ \t]*([0-9a-f]{7,40})[ \t]*\|[ \t]*(\S+)", _bt, re.M)
if not _m:
    print("DEBT coordinator: DEBT_BASELINE missing or malformed (%s); every item counts as new" % BASEFILE)
BASE = _m.group(1) if _m else None
BASE_T = _ts(_m.group(2)) if _m else 0.0
AT_BASE = dict(((r, k), int(n)) for r, k, n in re.findall(r"^BACKLOG_AT_BASELINE:[ \t]*(\S+)[ \t]+(\S+)[ \t]+(\d+)", _bt, re.M))

T0 = time.time()
REV = os.environ.get("DEBT_REV") or "HEAD"   # tests only: evaluate the repo as committed at another commit
HT = tree(REV)
BT = tree(BASE) if BASE else {}
want = [b for p, b in HT.items() if scanned(p)] + [BT[p] for p in BT if scanned(p) and HT.get(p) != BT[p]]
TXT = blobs(want)
H = dict((p, TXT[b]) for p, b in HT.items() if scanned(p))          # HEAD text per path


def base_lines(p):
    """set of normalised lines of p at the baseline (same blob as HEAD: every line is old)"""
    if p not in BT:
        return set()
    return set(norm(l) for l in TXT.get(BT[p], H.get(p, "")).splitlines())


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def lid(kind, path, line):
    return "%s-%s" % (kind, hashlib.sha1(("%s\0%s" % (os.path.basename(path), norm(line))).encode()).hexdigest()[:10])


DEBT = []        # (role, kind, id, what, where, new?)


def owe(role, kind, ident, what, where, new=True):
    DEBT.append((role, kind, ident, what, where, new))


# ---- the knowledge record (the gate's definition, at HEAD)
KREC = G.knowledge_record_from(dict((p, t) for p, t in H.items() if G.kline_file(p)))


def recorded(ident):
    return G.knowledge_cites(KREC, ident)


# ---- FOLLOW-UP lines: 'FOLLOW-UP: <id> -> <contract <file> | assignment <item> | declined: <reason>>' (column 0), each
# counted only in a file of the role that owns the item
# M1 (debt_extra r2, SPEC_r3 §2h): two more kinds, as the r1 STATE asked: 'answered: <file or commit>' (the item was
# answered by a recorded answer) and 'trigger: <machine TRIGGER form>' (held with a machine-checkable revive trigger,
# SPEC_r2 §2d.3: label <L> exists | file <p> exists | task <ID> state <S> | date <YYYY-MM-DD> | fact <F#> exists).
TRIGFORM = r"(?:label[ \t]+\S+[ \t]+exists|file[ \t]+\S+[ \t]+exists|task[ \t]+\S+[ \t]+state[ \t]+\S+|date[ \t]+\d{4}-\d\d-\d\d|fact[ \t]+\S+[ \t]+exists)"
FUP = re.compile(r"^FOLLOW-UP:[ \t]*(\S+)[ \t]*->[ \t]*(contract[ \t]+\S+|assignment[ \t]+\S.*?|declined:[ \t]*\S.*?|"
                 r"answered:[ \t]*\S+|trigger:[ \t]*" + TRIGFORM + r")[ \t]*$", re.M)
OWNFILES = {"theory": lambda p: p.startswith(B + "/theory/") or (p.startswith(NOTES) and p.endswith("_theory.md")),
            "closed": lambda p: p.startswith(B + "/closed/") or (p.startswith(NOTES) and p.endswith("_closed.md")),
            "active": lambda p: p.startswith(B + "/active/") and not p.startswith(B + "/active/gates/notes/") or
                                (p.startswith(NOTES) and p.endswith("_active.md")),
            "knowledge": lambda p: p.startswith(B + "/knowledge/") or (p.startswith(NOTES) and p.endswith("_knowledge.md")),
            "coordinator": lambda p: p in (B + "/PROGRESS.md",)}
FOLLOW = {}      # (role, id) -> target
for p, t in H.items():
    for m in FUP.finditer(t):
        for r, own in OWNFILES.items():
            if own(p):
                FOLLOW[(r, m.group(1))] = (m.group(2), p)
_asg = json.loads(H.get(B + "/active/gates/ASSIGNMENTS.json", "{}") or "{}")
OPEN_ITEMS = [str(i) for e in _asg.get("open", []) for i in e.get("items", [])] + [str(e.get("id", "")) for e in _asg.get("open", [])]


def followed(role, ident):
    return (role, ident) in FOLLOW


# C5 [active]: a FOLLOW-UP whose target does not exist
for (r, ident), (tgt, p) in sorted(FOLLOW.items()):
    m = re.match(r"contract[ \t]+(\S+)", tgt)
    if m:
        f = m.group(1).strip("`")
        if not any(q.endswith("/" + os.path.basename(f)) for q in HT) or not os.path.basename(f).endswith(".md"):
            owe("active", "C5", ident, "FOLLOW-UP names contract %s, which is not committed" % f, p)
    m = re.match(r"assignment[ \t]+(.+)", tgt)
    if m and not any(m.group(1).strip() in i or i in m.group(1) for i in OPEN_ITEMS if len(i) > 2):
        owe("active", "C5", ident, "FOLLOW-UP names assignment %r, which is not an open item of ASSIGNMENTS.json" % m.group(1)[:60], p)
    m = re.match(r"answered:[ \t]*(\S+)", tgt)   # M1: the answer must exist (a committed path, or a commit)
    if m:
        a_ = m.group(1).strip("`")
        if not (any(q == a_ or q.endswith("/" + a_.lstrip("./")) for q in HT) or
                (re.match(r"[0-9a-f]{7,40}\Z", a_) and subprocess.run(["git", "-C", REPO, "cat-file", "-e", a_ + "^{commit}"],
                                                                   stderr=subprocess.DEVNULL).returncode == 0)):
            owe("active", "C5", ident, "FOLLOW-UP says answered: %s, which is neither a committed file nor a commit" % a_[:60], p)

# ---------------- B: everything new owes a knowledge fact ----------------
# B1 runs: done.txt (outside git: new = started at/after the baseline time) and RUNS.md rows (new = label not in the
# baseline's RUNS.md).  check_repro exit 0 is the reproduction pass marker, not an item.
DONE = os.path.join(NODE, "done.txt")
runs_new, runs_old = {}, {}


if os.path.exists(DONE):
    for i, l in enumerate(io.open(DONE, encoding="utf-8", errors="replace"), 1):
        w = l.split()
        if len(w) < 3 or not re.match(r"exit=\d+\Z", w[1]) or w[1] == "exit=77" or (w[0] == "check_repro" and w[1] == "exit=0"):
            continue
        (runs_new if _ts(w[2]) >= BASE_T else runs_old).setdefault(w[0], "done.txt L%d" % i)
RUNROW = re.compile(r"^\|[ \t]*([^|]*?)[ \t]*\|[ \t]*([^|]*?)[ \t]*\|", re.M)
_rb = base_lines(B + "/knowledge/RUNS.md")
for m in RUNROW.finditer(H.get(B + "/knowledge/RUNS.md", "")):
    lab = m.group(1)
    if lab in ("label", "") or set(lab) <= set("-: ") or lab.startswith("---"):
        continue
    line = H[B + "/knowledge/RUNS.md"][m.start():H[B + "/knowledge/RUNS.md"].find("\n", m.start())]
    tgt = runs_old if (norm(line) in _rb and lab not in runs_new) else runs_new
    tgt.setdefault(lab, "knowledge/RUNS.md row")
for lab in list(runs_old):
    if lab in runs_new:
        del runs_old[lab]
for d, new in ((runs_new, True), (runs_old, False)):
    for lab, where in sorted(d.items()):
        if not recorded(lab):
            owe("knowledge", "run", lab, "run %s owes a knowledge fact or NOT-A-RESULT/NOT-NEW" % lab, where, new)

# B2 finding lines in gate notes; B3 review-only code notes; B4 closed re-openings; B5 active/inbox files
LABELKEY = re.compile(r"^(SCORED|WHY-OPEN|MISS-ROUTED)[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)")
FINDKEY = re.compile(r"^(INVESTIGATE|INVESTIGATED|CODE:[ \t]*FAIL|OWNER QUESTION|FINDING|THEORY ALREADY DECIDES|THE THEORY DOES NOT DECIDE)\b")
DIAGHEAD = re.compile(r"^#+ .*(R-H2b|[Dd]iagnos|[Mm]iss triage|[Rr]eadout caution)")
for p in sorted(H):
    if not (p.startswith(NOTES) and p.endswith(".md")):
        continue
    old = base_lines(p)
    for l in H[p].splitlines():
        m = LABELKEY.match(l)
        if m:
            ident = m.group(2)
        elif FINDKEY.match(l) or (p.endswith("_theory.md") and DIAGHEAD.match(l)):
            ident = lid("NL", p, l)
        else:
            continue
        new = norm(l) not in old
        if not recorded(ident):
            owe("knowledge", "finding", ident, "%s line owes a knowledge fact or NOT-NEW: %s" % (l.split(":")[0][:20], norm(l)[:110]),
                p[len(B) + 1:], new)
for p in sorted(H):
    if p.startswith(NOTES) and p.endswith("_code.md") and not re.search(r"^CODE[ \t]*:", H[p], re.M):
        ident = os.path.basename(p)
        if not recorded(ident):
            owe("knowledge", "codenote", ident, "review-only code note (a finding, no CODE verdict) owes a fact or NOT-NEW",
                p[len(B) + 1:], p not in BT)
for p in sorted(H):
    if p.startswith(B + "/closed/") and p.endswith(".md"):
        old = base_lines(p)
        for l in H[p].splitlines():
            if re.search(r"(?i)\breopened\b[^\n]*\bsee active/|\*\*REOPEN\*\*", l):
                ident = lid("RO", p, l)
                if not recorded(ident):
                    owe("knowledge", "reopen", ident, "closed re-opening owes a fact or NOT-NEW: %s" % norm(l)[:100],
                        p[len(B) + 1:], norm(l) not in old)
_base_inbox = set(os.path.basename(p) for p in BT if p.startswith(B + "/active/inbox/"))
for p in sorted(HT):
    if p.startswith(B + "/active/inbox/") and os.path.basename(p) not in ("README.md", "INDEX.md"):
        ident = os.path.basename(p)
        if not recorded(ident):
            owe("knowledge", "inbox", ident, "active/inbox file owes a fact or NOT-NEW", p[len(B) + 1:], ident not in _base_inbox)

# ---------------- C: follow-up checks ----------------
# Every hit here has a stable id (a hash of the file name and the normalised line, so it survives line moves and changes
# when the text changes) and is cleared only by an explicit line in the owner role's own files:
#   FOLLOW-UP: <id> -> contract <active/inbox file> | assignment <ASSIGNMENTS item> | declined: <reason>
# (FORMAT_DEBT.md).  Silence never clears a hit.
FT = re.compile(r"(?i)\b(pending|owed|untested|if needed|not settled|not saved|would settle|unresolved|unproven|not proven|"
                r"not yet (?:run|tested|checked|measured)|contradict(?:s|ed)?|to be (?:checked|run|done|derived|tested|measured)|"
                r"will be (?:checked|tested|run|measured)|is checked when)\b")
SKIPL = re.compile(r"^(RULES_AT|QUOTE|SIGN|RULINGS|FOLLOW-UP|OWED|DONE|CONTRADICTS|TRIGGER|CONSOLIDATED|ROW|VERDICT|CONTRACT|AUTHOR|DECISION|PREDICT|SCORED)\b")
_status = {}
try:
    _status = json.loads(H.get(B + "/STATUS.json", "{}"))
except ValueError:
    owe("coordinator", "C6", "STATUS-json", "STATUS.json at HEAD is not valid JSON", "STATUS.json")
SDIR = dict((str(e.get("id")), e) for e in _status.get("directions", []))


def note_task(p):
    return re.sub(r"_[a-z]+\.md$", "", os.path.basename(p))


def task_status(tid):
    for k in (tid, {"OH1v4MSE": "OH1v4_MSE", "A1Trootlin": "A1-T-rootlin", "OH1r3": "OH1"}.get(tid, tid)):
        if k in SDIR:
            return SDIR[k].get("status")
    return None


def hit(role, kind, p, l, what, pfx="FU", clear=None):
    ident = lid(pfx, p, l)
    if followed(role, ident) or (clear and clear(ident)):
        return
    owe(role, kind, ident, "%s; clear with 'FOLLOW-UP: %s -> <contract|assignment|declined: reason>': %s" % (what, ident, norm(l)[:110]),
        p[len(B) + 1:], norm(l) not in base_lines(p))


# C1 [theory] follow-up phrases in theory/*.md and the theory notes (theory's criterion "pending, owed, untested, if
# needed"; "contradicted statement").  Machine lines (PREDICT, SCORED, SIGN, ...) are skipped.
for p in sorted(H):
    if p.endswith(".md") and ((p.startswith(B + "/theory/") and "/inbox/" not in p and "/history/" not in p) or (p.startswith(NOTES) and p.endswith("_theory.md"))):
        for l in H[p].splitlines():
            m = FT.search(l)
            if m and not SKIPL.match(l):
                hit("theory", "C1", p, l, "follow-up phrase %r" % m.group(0))

# routing lines, last one per (file, label) (closed's FOLLOWUP_PATTERNS (a): "last line wins, per label")
ROUTE = re.compile(r"^(MISS-ROUTED|WHY-OPEN)[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|(.*)$")
last = {}
for p in sorted(H):
    if p.startswith(NOTES) and p.endswith(".md"):
        for l in H[p].splitlines():
            m = ROUTE.match(l)
            if m:
                last[(p, m.group(2))] = (m.group(1), m.group(3), l)
IDX = {}
for l in H.get(B + "/active/inbox/INDEX.md", "").splitlines():
    c = [x.strip() for x in l.split("|")]
    if len(c) >= 4 and c[0].strip("`").endswith(".md"):
        IDX[os.path.basename(c[0].strip("`"))] = c[3]
TESTF = re.compile(r"TEST:[ \t]*(\S+)")
_tested = set(lab for (p, lab), (k, rest, l) in last.items() if k == "WHY-OPEN" and TESTF.search(rest)
              and not re.match(r"(?i)superseded", IDX.get(os.path.basename(TESTF.search(rest).group(1)), "")))
# C2 [theory] a routing line naming an active/inbox file that INDEX marks superseded (MSEgap_theory.md L872 -> BESTGAIN
# rev 1), or a WHY-OPEN with no TEST field while no other note routes the label to a live TEST (P7i2 L356 _side).
for (p, lab), (k, rest, l) in sorted(last.items()):
    if not p.endswith("_theory.md"):
        continue
    for f in re.findall(r"(\d{4}-\d{2}-\d{2}_[A-Za-z0-9_.-]+?\.md)", rest):
        st = IDX.get(f, "")
        if re.match(r"(?i)superseded", st):
            hit("theory", "C2", p, l, "%s %s names %s, which INDEX marks %r" % (k, lab, f, st[:50]), "RT",
                clear=lambda i, lab=lab: lab in _tested and k == "WHY-OPEN")
            break
    if k == "WHY-OPEN" and not TESTF.search(rest) and lab not in _tested:
        hit("theory", "C2", p, l, "WHY-OPEN %s has no TEST field and no note routes it to a live TEST" % lab, "RT")

# C2b [theory] a routing line whose named request / TEST led to a task that ended with 'no task' (T6BIAS_theory.md L280
# -> T6BIASMSE), or whose TEST names a request that a live contract now answers (re-point the line to that contract).
_inbox_live = [p for p in H if p.startswith(B + "/active/inbox/") and p.count("/") == 3 and p.endswith(".md")
               and not re.match(r"(?i)superseded", IDX.get(os.path.basename(p), ""))]


def _idx_task(f):
    for l in H.get(B + "/active/inbox/INDEX.md", "").splitlines():
        c = [x.strip() for x in l.split("|")]
        if len(c) >= 4 and os.path.basename(c[0].strip("`")) == f:
            return re.split(r"[ /(]", c[1])[0]
    return None


for (p, lab), (k, rest, l) in sorted(last.items()):
    if not p.endswith("_theory.md"):
        continue
    for f in re.findall(r"(\d{4}-\d{2}-\d{2}_[A-Za-z0-9_.-]+?\.md)", rest):
        tk = _idx_task(f)
        tn = "".join(H.get(NOTES + "%s_%s.md" % (tk, r), "") for r in ("active", "theory")) if tk else ""
        if tk and re.search(r"(?m)^MISS-ROUTED:[ \t]*%s[ \t]*\|\s*no task" % re.escape(lab), tn):
            hit("theory", "C2", p, l, "%s %s routes to %s, whose task %s ends the same label with 'no task': the gap is not followed"
                % (k, lab, f, tk), "RT")
        elif k == "WHY-OPEN" and "TEST" in rest and re.search(r"(?i)request|why|miss", f) and "rev" not in f:
            cit = sorted(q for q in _inbox_live if f in H[q] and os.path.basename(q) != f and re.search(r"rev\d", q))
            if cit:
                hit("theory", "C2", p, l, "WHY-OPEN %s's TEST names request %s; contract %s answers it: point the line at the contract"
                    % (lab, f, os.path.basename(cit[-1])), "RT")

# C5b [active] a review-only code note (a finding, no CODE verdict, e.g. TF32POOL_code.md) needs one FOLLOW-UP for the note;
# a column-0 WORDING finding in any note needs one (the proposer applies wording at the next revision; CHARTER L410).
for p in sorted(H):
    if p.startswith(NOTES) and p.endswith("_code.md") and not re.search(r"^CODE[ \t]*:", H[p], re.M):
        hit("active", "C5", p, "NOTE " + os.path.basename(p), "review-only code note (a finding for machinery or tasks)", "CN")
    if p.startswith(NOTES) and p.endswith(".md"):
        for l in H[p].splitlines():
            if re.match(r"^WORDING\b", l):
                hit("active", "C5", p, l, "WORDING finding to apply at the next revision")

# C3 [closed] closed items and finished work with a recorded gap and no follow-up (closed's criterion (a)):
#  (i) 'MISS-ROUTED: <label> | no task ...' (last per file and label) of class DEFER/other, on a task whose STATUS is
#      done / on hold / closed (J7: an open task's lines are the active role's); CLEAR / REF classes are cleared;
#  (ii) a TRIG-class line or any revive/reopen trigger: needs 'TRIGGER-CHECKED: <id> | not fired | <evidence>' or a
#      FOLLOW-UP (whether it fired is reading, J4);
#  (iii) a "not needed now" answer of record (answer / routing / review / stepback files in active/inbox, STATUS next).
CLEAR = re.compile(r"(?i)explained at|explained in|cause (found|established|confirmed|corrected)|\bfixed\b|\bFL\d+|superseded|"
                   r"launch error|coordinator stop|wrapper bug|code fix|see group line|same cause as|same fact|^\s*no task( here)?:\s*as [A-Za-z0-9_]+")
TRIG = re.compile(r"(?i)revive trigger|trigger to reopen|revive rule|revive if|revive:|reopen when|reopen if|what would (?:revive|settle) it")
TCHK = set(re.findall(r"^TRIGGER-CHECKED:[ \t]*(\S+)[ \t]*\|", "\n".join(H.values()), re.M))
for (p, lab), (k, rest, l) in sorted(last.items()):
    if k != "MISS-ROUTED" or not re.match(r"\s*no task", rest):
        continue
    if TRIG.search(rest):
        hit("closed", "C3", p, l, "MISS-ROUTED %s ends in a revive trigger; record whether it fired" % lab, "TG",
            clear=lambda i: i in TCHK)
    elif not CLEAR.search(rest) and task_status(note_task(p)) in ("done", "on_hold_inconclusive", "closed", None):
        hit("closed", "C3", p, l, "MISS-ROUTED %s ends a recorded gap with no task" % lab)
for p in sorted(H):
    b = os.path.basename(p).lower()
    if p.startswith(B + "/active/inbox/") and p.endswith(".md") and re.search(r"answer|routing|review|stepback", b):
        for l in H[p].splitlines():
            if re.search(r"(?i)\bnot needed now\b", l):
                hit("closed", "C3", p, l, "'not needed now' answer of record")
            elif TRIG.search(l):
                hit("closed", "C3", p, l, "revive trigger in an answer of record; record whether it fired", "TG", clear=lambda i: i in TCHK)
    elif (p.startswith(B + "/active/ON_HOLD") or p.startswith(B + "/closed/README")) and p.endswith(".md"):
        for l in H[p].splitlines():
            if TRIG.search(l):
                hit("closed", "C3", p, l, "revive/settle trigger; record whether it fired", "TG", clear=lambda i: i in TCHK)
_sj = B + "/STATUS.json"
for e in _status.get("directions", []):
    nx = str(e.get("next") or "")
    if e.get("status") in ("done", "on_hold_inconclusive", "closed") and re.search(r"(?i)not needed now|not scheduled|\bno task\b", nx) \
            and not TRIG.search(nx):
        hit("closed", "C3", _sj, "%s: %s" % (e.get("id"), nx), "STATUS %s %s says %r with no trigger" % (e.get("id"), e.get("status"), re.search(r"(?i)not needed now|not scheduled|no task", nx).group(0)))

# C4 [closed; coordinator] an owner question recorded as pending but never put to the owner (closed's criterion (b)):
# PENDING records whose question id is neither in PROGRESS's last 'Open owner questions:' list nor in a CHARTER appendix
# line; records without an id are matched by their own id (OQ-...) and cleared by FOLLOW-UP.
PENDING = re.compile(r"(?i)owner'?s? (?:open )?(?:question|confirmation|decision)[^.\n]{0,40}(?:pending|open)\b|^OWNER QUESTION:(?![ \t]*none)|"
                     r"\*\*OWNER QUESTION:\*\*(?![ \t]*none)")
_oq = re.findall(r"Open owner questions:[ \t]*(.*)$", H.get(B + "/PROGRESS.md", ""), re.M)
_asked = _oq[-1] if _oq else ""
_charter = blobs([HT[B + "/CHARTER.md"]])[HT[B + "/CHARTER.md"]] if B + "/CHARTER.md" in HT else ""
_appx = _charter[_charter.find("## Appendix"):] if "## Appendix" in _charter else ""
_n4 = 0
QID = re.compile(r"(?<![-\w])(C\d+|R\d+|PS\d+|FL\d+)\b")


def _oq_cleared(l):
    ids = QID.findall(l)
    return bool(ids) and any(re.search(r"\b%s\b" % i, _asked) or re.search(r"(?m)^- .*\b%s\b.*\"" % i, _appx) for i in ids)


_oqsrc = [p for p in sorted(H) if p.endswith(".md") and (p.startswith(B + "/closed/") and "/inbox/" not in p and "FOLLOWUP" not in p
          and "TRIGGERS" not in p or p.startswith(B + "/active/ON_HOLD") or p.startswith(NOTES) or
          (p.startswith(B + "/active/inbox/") and p.count("/") == 3))]
for p in _oqsrc:
    for l in H[p].splitlines():
        if PENDING.search(l) and not _oq_cleared(l):
            _n4 += 1
            hit("closed", "C4", p, l, "owner answer recorded as pending; not in PROGRESS's open list (%r) nor in a CHARTER answer" % _asked[:40], "OQ")
for e in _status.get("directions", []):
    m = re.match(r"owner:\s*question\s+(\S+)", str(e.get("next") or ""))
    if m and not re.search(r"\b%s\b" % re.escape(m.group(1).strip(",;")), _asked):
        _n4 += 1
        hit("closed", "C4", _sj, "%s next: %s" % (e.get("id"), e.get("next")), "STATUS %s waits on owner question %s, which PROGRESS does not list as asked" % (e.get("id"), m.group(1)), "OQ")
if _n4 and re.match(r"(?i)\s*none\b", _asked):
    owe("coordinator", "C4", "OQ-progress", "PROGRESS's last 'Open owner questions:' says none while %d record(s) wait on an owner answer (closed's C4 lines)" % _n4, "PROGRESS.md")

# C6 [coordinator] STATUS disagreeing with the task file: 'proposed' while the active note's last CONSOLIDATED is
# ALL_FOUR_PASS (allowed values: proposed | contract_pending_audit | approved_to_run | running | done | on_hold_inconclusive | closed)
# D32 (M1; r1 STATE: "missing STATUS field = coordinator debt, not knowledge debt"): every STATUS entry has a status
# field with an allowed value.
STATUS_OK = ("proposed", "contract_pending_audit", "approved_to_run", "running", "done", "on_hold_inconclusive", "closed")
for tid, e in sorted(SDIR.items()):
    if "status" not in e:
        owe("coordinator", "D32", "STATUS-nofield-%s" % tid, "STATUS.json entry %s has no status field" % tid, "STATUS.json")
    elif e.get("status") not in STATUS_OK:
        owe("coordinator", "D32", "STATUS-badvalue-%s" % tid, "STATUS.json entry %s has status %r, not one of %s"
            % (tid, e.get("status"), "/".join(STATUS_OK)), "STATUS.json")
for tid, e in sorted(SDIR.items()):
    a = H.get(NOTES + "%s_active.md" % tid.replace("_", "").replace("-", ""), H.get(NOTES + "%s_active.md" % tid, ""))
    cons = re.findall(r"^CONSOLIDATED:[ \t]*(\S+)", a, re.M)
    if e.get("status") == "proposed" and cons and cons[-1] == "ALL_FOUR_PASS":
        owe("coordinator", "C6", "STATUS-%s" % tid, "STATUS.json %s says 'proposed' but its active note's last CONSOLIDATED is ALL_FOUR_PASS" % tid, "STATUS.json")
# a 'next' (STATUS) or an open assignment that waits on a task STATUS calls done (theory's entry 13: Tb "runs after P6's MF3")
WAIT = re.compile(r"(?i)\b(?:waits?|waiting|runs?|run|after|until|pending)\b[^.;|]{0,30}?\b(%s)\b" % "|".join(
    re.escape(x) for x in sorted(SDIR, key=len, reverse=True) if len(x) > 1) if SDIR else r"(?!)")
for tid, e in sorted(SDIR.items()):
    if e.get("status") in ("done", "closed"):
        continue
    for m in WAIT.finditer(str(e.get("next") or "")):
        if m.group(1) != tid and SDIR[m.group(1)].get("status") == "done":
            owe("coordinator", "C6", "STATUS-%s-waits-%s" % (tid, m.group(1)), "STATUS.json %s next waits on %s, which STATUS calls done: %r"
                % (tid, m.group(1), str(e.get("next"))[:90]), "STATUS.json")
for a in _asg.get("open", []):
    for m in WAIT.finditer(str(a.get("what") or "")):
        if SDIR.get(m.group(1), {}).get("status") == "done" and not any(m.group(1) == i for i in a.get("items", [])):
            owe("active", "C6", "ASG-%s-waits-%s" % ("+".join(map(str, a.get("items", [])))[:30], m.group(1)),
                "open assignment %r waits on %s, which STATUS calls done" % (str(a.get("what"))[:80], m.group(1)), "active/gates/ASSIGNMENTS.json")

# ---------------- M1 rows (SPEC_r3 §2h): markers, D33-D36, D38 ----------------
# Marker lines (node/FORMAT.md "Marker lines CONTRADICTS, OWED, DONE"; owner "yes" 2026-12-01; theory's spec
# debt_criteria_1 L34-51), column 0, in gate notes and theory/ files (not theory/inbox).
MK_FILES = [p for p in sorted(H) if p.endswith(".md") and (p.startswith(NOTES) or (p.startswith(B + "/theory/") and "/inbox/" not in p and "/history/" not in p))]
CONTRA = re.compile(r"^CONTRADICTS[ \t]*:[ \t]*(bs_optimizer/theory/\S+\.md|best_step/BEST_STEP\.md)[ \t]+L(\d+)(?:[-–]L?(\d+))?"
                    r"[ \t]*\|[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|(.*)$")
OWEDL = re.compile(r"^OWED[ \t]*:[ \t]*([^|\n]+?)[ \t]*\|[ \t]*([^|\n]+?)[ \t]*\|[ \t]*(.*)$")
DONEL = re.compile(r"^DONE[ \t]*:[ \t]*([^|\n]+?)[ \t]*\|[ \t]*(\S.*)$")


def _follow_ok(target):
    """a FOLLOW target passes when it names a committed active/inbox contract that INDEX does not mark superseded or
    closed, or an open ASSIGNMENTS item (theory's spec §2, simplified: no INDEX chain walk)"""
    t = target.strip().strip("`")
    if t in OPEN_ITEMS or any(t == i for i in OPEN_ITEMS):
        return True
    f = os.path.basename(t)
    inbox = [q for q in HT if q.startswith(B + "/active/inbox/") and os.path.basename(q) == f]
    if not inbox or not re.search(r"(?i)contract|[-_]rev\d|[-_]v\d", f):
        return False
    return not re.match(r"(?i)(superseded|stopped|never ran|closed|done\b|ran, done|task closed)", IDX.get(f, ""))


_done_whats = set()
for p in MK_FILES:
    for l in H[p].splitlines():
        m = DONEL.match(l)
        if m:
            _done_whats.add(norm(m.group(1)))
_full_lines = {}


def _theory_lines(path):
    """line count of path at REV (-1 if absent); best_step/BEST_STEP.md lies outside bs_optimizer/"""
    if path not in _full_lines:
        b_ = HT.get(path)
        if b_:
            _full_lines[path] = len(blobs([b_])[b_].splitlines())
        else:
            p_ = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (REV, path)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            _full_lines[path] = len(p_.stdout.decode("utf-8", "replace").splitlines()) if p_.returncode == 0 else -1
    return _full_lines[path]


for p in MK_FILES:
    for l in H[p].splitlines():
        m = CONTRA.match(l)
        if m:
            f, a_, b_, lab, rest = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4), m.group(5)
            n_ = _theory_lines(f)
            fo = re.search(r"FOLLOW:[ \t]*(\S+)", rest)
            sn = re.search(r"SCOPE-NOTED:[ \t]*([0-9a-f]{7,40})", rest)
            ok_sn = bool(sn) and bool(git("log", "--format=%h", "-1", sn.group(1), "--", f).strip()) if sn else False
            if n_ < 0 or not (1 <= a_ <= b_ <= n_):
                owe("theory", "MK", lid("CT", p, l), "CONTRADICTS names %s L%d-L%d, which does not exist (%d lines)" % (f, a_, b_, max(n_, 0)),
                    p[len(B) + 1:])
            elif not ((fo and _follow_ok(fo.group(1))) or ok_sn):
                owe("theory", "MK", lid("CT", p, l), "CONTRADICTS %s (%s L%d) has neither a FOLLOW: to a live contract/open "
                    "assignment nor a SCOPE-NOTED: commit touching that file" % (lab, f, a_), p[len(B) + 1:])
        m = OWEDL.match(l)
        if m:
            what, who, fol = norm(m.group(1)), m.group(2).strip(), m.group(3)
            fo = re.search(r"FOLLOW:[ \t]*(\S+)", fol)
            if what in _done_whats or (fo and fo.group(1) != "none" and _follow_ok(fo.group(1))):
                continue
            role_ = who.lower() if who.lower() in ROLES else "active"   # a task id: the active role owns its follow-up
            owe(role_, "MK", lid("OW", p, l), "OWED %r (%s) has no follow-up: no 'DONE: <same what> | ...' line and no "
                "FOLLOW: to a live contract or open assignment" % (what[:80], who), p[len(B) + 1:])

# D33 (coordinator; the cause of FL38): the debt triggers exist and are wired, at HEAD.  A missing trigger is an ALARM.
_wired = {B + "/node/after_run.sh": "debt_run.sh", B + "/node/commit_own.sh": "debt_run.sh",
          B + "/node/runner_v4.sh": "after_run.sh", B + "/node/login_run.sh": "after_run.sh"}
_modes = {}
for ent in git("ls-tree", "-z", REV, "--", *(list(_wired) + [B + "/node/debt_run.sh", B + "/node/debt_check.py",
                                                            B + "/node/debt_extra.py"])).decode("utf-8", "replace").split("\0"):
    if ent:
        meta, path = ent.split("\t", 1)
        _modes[path] = (meta.split()[0], meta.split()[2])
_wtxt = blobs([v[1] for v in _modes.values()]) if _modes else {}
for f, needle in sorted(_wired.items()):
    if f not in _modes:
        owe("coordinator", "D33", "TRIG-missing-%s" % os.path.basename(f), "ALARM: debt trigger file %s is not committed" % f, f[len(B) + 1:])
    elif not re.search(r"^[^#\n]*\b%s\b" % re.escape(needle), _wtxt[_modes[f][1]], re.M):
        owe("coordinator", "D33", "TRIG-unwired-%s" % os.path.basename(f), "ALARM: %s no longer calls %s (debt trigger unwired)"
            % (f, needle), f[len(B) + 1:])
for f in (B + "/node/debt_run.sh",):
    if f not in _modes or _modes[f][0] != "100755":
        owe("coordinator", "D33", "TRIG-mode-%s" % os.path.basename(f), "ALARM: %s is missing or not executable at HEAD (mode %s)"
            % (f, _modes.get(f, ("none",))[0]), f[len(B) + 1:])
for f in (B + "/node/debt_check.py", B + "/node/debt_extra.py"):
    if f not in _modes:
        owe("coordinator", "D33", "TRIG-missing-%s" % os.path.basename(f), "ALARM: %s is not committed" % f, f[len(B) + 1:])

# D34 (knowledge; B8): a RUNS.md row written by runs_rows.py since D34_SINCE (node/DEBT_BASELINE, set at the install
# that taught runs_rows.py to record the log md5) without 'md5 <8 hex>' in its log cell.
_d34 = re.search(r"^D34_SINCE:[ \t]*(\S+)", _bt, re.M)
if not _d34:
    owe("coordinator", "D34", "D34-since-missing", "node/DEBT_BASELINE has no 'D34_SINCE: <ISO time>' line (set it at the M1 install)",
        "node/DEBT_BASELINE")
else:
    _d34t = _ts(_d34.group(1))
    _starts = {}
    if os.path.exists(DONE):
        for l in io.open(DONE, encoding="utf-8", errors="replace"):
            w = l.split()
            if len(w) >= 3 and re.match(r"exit=\d+\Z", w[1]):
                _starts[w[0]] = max(_starts.get(w[0], 0.0), _ts(w[2]))
    for l in H.get(B + "/knowledge/RUNS.md", "").splitlines():
        c = [x.strip() for x in l.split("|")]
        if len(c) > 5 and "auto: runs_rows.py" in l and _starts.get(c[1], 0.0) >= _d34t and not re.search(r"\bmd5 [0-9a-f]{8}\b", c[4]):
            owe("knowledge", "D34", "D34-%s" % c[1], "RUNS.md row %s has no log md5 ('md5 <8 hex>' in its log cell)" % c[1], "knowledge/RUNS.md")

# D35 (coordinator; owner 2026-11-30 CHARTER L433 and 2026-12-02 00:11): big GPU runs (over 5 min) on one GPU node at a
# time.  From done.txt (non-runq lines, since the baseline): two big GPU runs overlapping in time on different hosts; and,
# once the launcher keeps $SW/gpu_node, a big GPU run on another host.  GPU = mech_common.gpu_of(label) says so.
try:
    sys.path.insert(0, os.path.join(BSO, "node"))
    import mech_common as _MC
    _gpu_of = _MC.gpu_of
except Exception as e_:   # never silent
    _gpu_of = None
    owe("coordinator", "D35", "D35-nogpu", "D35 not checked: node/mech_common.gpu_of unavailable (%s)" % str(e_)[:80], "node/mech_common.py")
_big = []
if _gpu_of and os.path.exists(DONE):
    for l in io.open(DONE, encoding="utf-8", errors="replace"):
        w = l.split()
        if len(w) < 4 or "via=runq" in l or not re.match(r"exit=\d+\Z", w[1]):
            continue
        s_, e_ = _ts(w[2]), _ts(w[3])
        mh_ = re.search(r"\bhost=(\S+)", l)
        h_ = mh_.group(1) if mh_ else None
        if s_ >= BASE_T and e_ - s_ > 300 and h_:
            try:
                g_ = _gpu_of(w[0])
            except Exception:
                g_ = None
            _rr = os.path.join(os.environ.get("DEBT_SW") or os.path.join(os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie"), "hn_logs/swarm"), "runs", w[0] + ".json")
            try:
                _placed = json.load(io.open(_rr)).get("placed") if os.path.exists(_rr) else None
            except (OSError, ValueError):
                _placed = None
            if g_ and _placed != "short_elsewhere":     # QN8 (a): a short run placed off the full GPU node is allowed
                _big.append((s_, e_, h_, w[0]))
SWDIR = os.environ.get("DEBT_SW") or os.path.join(os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie"), "hn_logs/swarm")
_gn = os.path.join(SWDIR, "gpu_node")
_gnode = open(_gn).read().split()[0] if os.path.exists(_gn) and open(_gn).read().split() else None
for i, (s1, e1, h1, l1) in enumerate(_big):
    if _gnode and h1 != _gnode and s1 >= os.path.getmtime(_gn):
        owe("coordinator", "D35", "D35-off-%s" % l1, "big GPU run %s ran on %s, not the GPU node %s" % (l1, h1, _gnode), "done.txt")
    for s2, e2, h2, l2 in _big[i + 1:]:
        if h1 != h2 and s1 < e2 and s2 < e1:
            owe("coordinator", "D35", "D35-two-%s-%s" % (l1, l2), "big GPU runs %s (%s) and %s (%s) overlapped on two nodes"
                % (l1, h1, l2, h2), "done.txt")

# D36 (coordinator): an expert is frozen and only forked.  In each ROSTER expert's own session transcript, every owner-
# side prompt after the first (its start / calibration prompt) must be an 'UPDATE:' prompt.  Reads prompts only.
PROJ = os.environ.get("DEBT_CLAUDE_PROJECTS") or os.path.expanduser("~/.claude/projects")
try:
    _ro = json.load(open(os.path.join(BSO, "active/gates/ROSTER.json")))
except (OSError, ValueError) as e_:
    _ro = {}
    owe("coordinator", "D36", "D36-roster", "D36 not checked: active/gates/ROSTER.json unreadable (%s)" % str(e_)[:80], "active/gates/ROSTER.json")
_experts = dict((r, v.get("expert_session")) for r, v in _ro.get("roles", {}).items() if v.get("expert_session"))
_ce = _ro.get("coordinator_expert")
if isinstance(_ce, dict) and _ce.get("expert_session"):
    _experts["coordinator"] = _ce["expert_session"]
elif isinstance(_ce, str):
    _experts["coordinator"] = _ce
for r, sid in sorted(_experts.items()):
    tx = glob.glob(os.path.join(PROJ, "*", "%s.jsonl" % sid))
    if not tx:
        owe("coordinator", "D36", "D36-notx-%s" % r, "expert %s (%s): no session transcript found under %s" % (r, sid[:8], PROJ), "ROSTER.json")
        continue
    n_ = 0
    for l in io.open(tx[0], encoding="utf-8", errors="replace"):
        try:
            d_ = json.loads(l)
        except ValueError:
            continue
        if d_.get("type") != "user" or d_.get("isMeta"):
            continue
        c_ = d_.get("message", {}).get("content")
        t_ = c_ if isinstance(c_, str) else " ".join(x.get("text", "") for x in (c_ or []) if isinstance(x, dict) and x.get("type") == "text")
        if not t_.strip() or t_.lstrip().startswith("<task-notification>"):
            continue
        n_ += 1
        if n_ > 1 and not t_.lstrip().startswith("UPDATE:"):
            owe("coordinator", "D36", "D36-%s-%s" % (r, d_.get("uuid", str(n_))[:8]), "expert %s (%s) was worked in directly at %s: %r"
                % (r, sid[:8], d_.get("timestamp", "?")[:16], norm(t_)[:80]), "ROSTER.json")

# D38 (coordinator; the original skill's checks): a FAILURES entry without a calibration case; a calibration key nobody
# has checked (keys.tsv status UNCHECKED; grade_calib.py already refuses to auto-grade against it).  PROGRESS age is
# debt_check's own check.  Only the status column and the case id of a key are read, never its content.
_fl = io.open(os.path.join(BSO, "audit_calibration/FAILURES.md"), encoding="utf-8", errors="replace").read() \
    if os.path.exists(os.path.join(BSO, "audit_calibration/FAILURES.md")) else ""
for m in re.finditer(r"^- (FL\d+)\b[^\n]*?Case:[ \t]*none\b", _fl, re.M):
    owe("coordinator", "D38", "D38-%s" % m.group(1), "FAILURES %s has no calibration case (Case: none)" % m.group(1), "audit_calibration/FAILURES.md")
KEYS = os.environ.get("DEBT_KEYS") or os.path.join(os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie"), "hn_logs/held/calib_keys/script/keys.tsv")
if os.path.exists(KEYS):
    _hdr = None
    for l in io.open(KEYS, encoding="utf-8", errors="replace"):
        if l.startswith("#") or not l.strip():
            continue
        c = l.rstrip("\n").split("\t")
        if _hdr is None:
            _hdr = c
            continue
        if "status" in _hdr and "case" in _hdr and len(c) == len(_hdr) and c[_hdr.index("status")].strip() == "UNCHECKED":
            owe("coordinator", "D38", "D38-key-%s" % c[_hdr.index("case")], "calibration key %s is UNCHECKED: the owner's check is owed"
                % c[_hdr.index("case")], "held/calib_keys/script/keys.tsv")
else:
    owe("coordinator", "D38", "D38-nokeys", "D38 not checked: no keys file at %s" % KEYS, "held/calib_keys")

# ---------------- output ----------------
ELAPSED = time.time() - T0
args = sys.argv[1:]
only = args[args.index("--role") + 1] if "--role" in args else None
per = dict((r, []) for r in ROLES)
backlog = dict((r, {}) for r in ROLES)
seen = set()
for role, kind, ident, what, where, new in DEBT:
    if (role, ident) in seen:
        continue
    seen.add((role, ident))
    line = "DEBT %s: %s | %s | %s" % (role, ident, what, where)
    if new or not BASE:
        per[role].append(line)
    else:
        backlog[role].setdefault(kind, []).append(line)
for r in ROLES:
    for kind, ls in sorted(backlog[r].items()):
        was = AT_BASE.get((r, kind))
        per[r].append("DEBT %s: BACKLOG %s %d%s | items first seen before baseline %s, each still owed | list: %s"
                      % (r, kind, len(ls), (" (was %d at baseline)" % was) if was is not None else "", BASE[:7] if BASE else "-",
                         os.path.join(OUT, "DEBT_%s.backlog.txt" % r)))
        if was is not None and len(ls) > was:
            per[r].append("DEBT coordinator: BACKLOG %s %s grew from %d to %d: an item was misfiled as old (report it)" % (r, kind, was, len(ls)))
if "--baseline-counts" in args:   # install step: the lines for node/DEBT_BASELINE at the install HEAD
    for r in ROLES:
        for kind, ls in sorted(backlog[r].items()):
            print("BACKLOG_AT_BASELINE: %s %s %d" % (r, kind, len(ls)))
    sys.exit(0)
for r in ROLES:
    if only and r != only:
        continue
    for l in per[r]:
        print(l)
    if "--backlog" in args:
        for kind, ls in sorted(backlog[r].items()):
            for l in ls:
                print("BACKLOG " + l)
counts = " ".join("%s=%d" % (r, len(per[r])) for r in ROLES if per[r])
print(("DEBT_EXTRA FOUND %s" % counts) if counts else "DEBT_EXTRA NONE", "(%.1f s, HEAD %s, baseline %s)"
      % (ELAPSED, git("rev-parse", "--short", REV).decode().strip(), BASE[:7] if BASE else "-"))
if "--write" in args:
    os.makedirs(OUT, exist_ok=True)
    stamp = "# debt_extra %s HEAD %s; read at the start of every turn; each line is cleared only by its fix\n" % (
        time.strftime("%Y-%m-%dT%H:%M:%S"), git("rev-parse", "--short", "HEAD").decode().strip())
    for r in ROLES:
        for name, body in (("DEBT_%s.txt" % r, per[r]), ("DEBT_%s.backlog.txt" % r, [l for k in sorted(backlog[r]) for l in backlog[r][k]])):
            tmp = os.path.join(OUT, "." + name + ".tmp")
            with io.open(tmp, "w", encoding="utf-8") as f:
                f.write(stamp + "".join(l + "\n" for l in body) + ("DEBT NONE\n" if not body else ""))
            os.replace(tmp, os.path.join(OUT, name))
