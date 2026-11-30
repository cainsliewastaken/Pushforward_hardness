#!/usr/bin/env python3
"""gate_check.py v5 -- may this exact run use GPU time?  Also the task-start hook's checker:
  gate_check.py --task-start ID   (four admin notes; exit 0 = a worker may start, 77 = refused)
v5.1 (G1, 2026-11-30; code auditor 3's install audit, GATE_V5_INSTALL_AUDIT.md, and contract G1 rev 1.1):
  - RUNS.md rows: the five fixed cells, then any extra cells (the real ledger has 11 or 13 cells).
  - done.txt lines carry gate=<ID> (runq.sh and runner_v4.sh write them); the SCORED and RUNS-row checks cover every
    done.txt run tagged with this task's gate, not only the labels in the current RUN lines.  Untagged (older) lines keep
    the v5 rule (labels in the current RUN lines).
  - "A row / SCORED line without a run" is refused only for a label that appears in runq.log and never ran (done.txt or
    a runq START); rows whose host cell says CPU or login, and labels unknown to runq.log (CPU, login, wrapper tests),
    are accepted (SWARM_SETUP 2b: a row for every run of any kind).
  - Notes as the admins write them today: only column-0 key lines count and the LAST one counts; bulleted, bold, heading
    or indented key lines are prose and are ignored (not refused).  A column-0 'VERDICT:' line that is not PASS and comes
    after the last ROW line refuses.  'CONTRACT: <path>, md5 ...' and 'DECISION (L23): "..."' are read; the contract may
    sit in bs_optimizer/active/ or bs_optimizer/active/inbox/.  'AUTHOR:' is its first word.  QUOTE lines that point
    outside the repo or outside the role's set are ignored (warning); each note still needs one counted quote, and a quote
    of an in-set repo file must be found there.  SIGN items may be R-S ids and ranges such as R-H0a-c.
  - SCORED lines: column 0, first word of the first cell is the label, any '| held |' or '| missed |' cell; a SCORED line
    without such a cell does not count (no refusal).
v5 (re-audit of v4): only column-0 KEY:/RUN:/QUOTE:/SIGN lines count (no blockquote, no indent); a verdict value must be
an upper-case word; the active R-H00 SIGN and the code CODE SIGN carry runs=<md5 of the sorted RUN lines>, and the code
note repeats the RUN lines. Deliberate forgery by an agent with write access (edit and re-commit a note, AUDITORS.json,
hand-run srun) is out of the gate's scope and goes to DIGEST and the canary loop.
v4 (owner, 2026-11-29: no agent writes an approval record): GATE_ID is the task id, and the ONLY sources are the five
committed notes bs_optimizer/active/gates/notes/<ID>_<role>.md (closed, theory, knowledge, active: as the task-start hook
reads them; plus code). In each note the LAST line counts:
  closed R-H0c: NOT_DONE_BEFORE, ROW: PASS | theory R-H0a: NOT_ANSWERED|PARTLY_ANSWERED, ROW: PASS |
  knowledge R-H0b: NOT_MEASURED|PARTLY_MEASURED, ROW: PASS | active R-H00: PASS, ROW: PASS, CONSOLIDATED: ALL_FOUR_PASS |
  code CODE: PASS, BENCH_TREE: <git tree of bs_optimizer/bench>.
  Active note also: CONTRACT: bs_optimizer/active/<f>.md, DECISION: <text from the contract>, AUTHOR: <id>, and one
  'RUN: <label> | <command>' line per allowed run.  Every note: per item a line
  'SIGN gate=<ID> role=<role> rule=<item> verdict=<V> by=<signer> contract_md5=<md5> [bench_tree=<tree> (code)] items=<ids>'
  (last per item counts), >= 1 'QUOTE: <repo file> | <text>' line from the role's own sources, the DECISION text.
(The v3 text below describes the remaining checks; "record" now means these notes.)  (owner, 2026-11-29: audits must be enforced, not remembered)

  gate_check.py GATE_ID LABEL -- ARGV...        (runq.sh: the argv it is about to run)
  gate_check.py GATE_ID LABEL --cmdstr 'CMD'    (runner_v4.sh: the queue line's COMMAND string, checked before srun)
  gate_check.py --repro                         (runq.sh, check_repro exemption: whole bench, machinery and pins clean)
v3 (re-audit of v2, AUDIT.md 2026-11-29): SCRATCH is a constant; out-of-repo code (published SOAP, soaph, ...) is pinned
by md5 in the committed active/gates/EXTERNAL.json and every sys.path line in bench must resolve to the bench, a pinned
directory or a committed repo directory; the contract is a quote source only for the active role; every note names the
record's "decision" text (found in the contract) and each SIGN line carries items=<rubric ids> that exist in
AUDIT_RUBRIC.md and are discussed in the note; there is no owner override ("owner" verdicts are records for DIGEST only).
Exit 0 = gate open for exactly this LABEL and command; 77 = refused (reasons on stdout).  Any error refuses (fail closed).

The record bs_optimizer/active/gates/<GATE_ID>.md (committed, unchanged) holds one ```gate JSON block:
  {"task": GATE_ID, "label": LABEL, "cmd": "VAR=x ./script args", "bench_tree": <git tree of bs_optimizer/bench at HEAD>,
   "author": "<role:name>", "contract": "bs_optimizer/active/<file>.md", "contract_md5": md5,
   "verdicts": [{"role", "rule", "verdict", "by", "note", "quote": {"file", "text"}}, ...]}
Checks (holes of AUDIT.md in brackets):
  - LABEL and command equal the record's label and cmd (env and $SCRATCH expanded); the cmd is one simple command whose
    entry is a committed bench script [R4].  The label check_repro is reserved for runq's exact repro exemption [R1].
  - HEAD:bs_optimizer/bench == bench_tree and every bench file equals its HEAD blob (content hash, so assume-unchanged
    and skip-worktree do not hide edits), with no extra files except __pycache__/*.pyc [A5, A6b, A6c].
    The gate machinery (bench/gate_check.py, bench/runq.sh, node/runner_v4.sh) must equal HEAD too [R5].
  - Required verdicts: all four admins on their first item and row, active consolidation, code PASS; or an owner override
    quoting bs_optimizer/CHARTER.md (exact path) with the gate id inside the quote [A4, A4b].
  - Notes: committed files under bs_optimizer/active/gates/notes/; a different note per role (path, md5, and not a
    near-copy of another role's note); each holds one SIGN line per verdict it backs,
      SIGN gate=<id> role=<role> rule=<rule> verdict=<V> by=<signer> bench_tree=<tree> contract_md5=<md5>
    no SIGN line for anything else, the quoted text, and >= 800 characters besides quotes and SIGN lines [A1].
  - quote.file: a committed repo file in the role's allowed set (below), the text found in it and in the note [A2, A9].
  - Signers: normalised, must be listed for that role in the committed bs_optimizer/active/gates/AUDITORS.json; never the
    author, never a name containing main/orchestrator/owner, one name per role [A3, A3b, A3c].
  - All reads utf-8; any exception is a refusal with its reason [A10, A11].
What code cannot close (authorship, relevance, srun outside runq) is listed in DIGEST.sh's output for the owner.
"""
import hashlib, io, json, os, pwd, re, shlex, subprocess, sys, unicodedata

REPO = os.path.join(pwd.getpwuid(os.getuid()).pw_dir, "Pushforward_hardness")  # GATE-REPO-LINE (tests patch this line only)
SCRATCH = "/pscratch/sd/c/cainslie"  # GATE-SCRATCH-LINE (fixed; the caller's $SCRATCH is never used)
B = "bs_optimizer"
GATES = B + "/active/gates"
NOTES = GATES + "/notes/"
AUDITORS = GATES + "/AUDITORS.json"
EXTERNAL = GATES + "/EXTERNAL.json"
RUBRIC = B + "/AUDIT_RUBRIC.md"
CHARTER = B + "/CHARTER.md"
BENCH = B + "/bench"
MACHINERY = [BENCH + "/gate_check.py", BENCH + "/runq.sh", B + "/node/runner_v4.sh"]
REFUSE = 77
MIN_NOTE = 800
MIN_QUOTE = 40
REQ = {("closed", "R-H0c"): {"NOT_DONE_BEFORE"}, ("closed", "row"): {"PASS"},
       ("theory", "R-H0a"): {"NOT_ANSWERED", "PARTLY_ANSWERED"}, ("theory", "row"): {"PASS"},
       ("knowledge", "R-H0b"): {"NOT_MEASURED", "PARTLY_MEASURED"}, ("knowledge", "row"): {"PASS"},
       ("active", "R-H00"): {"PASS"}, ("active", "row"): {"PASS"}, ("active", "consolidated"): {"ALL_FOUR_PASS"},
       ("code", "code"): {"PASS"}}
ROLES = ("closed", "theory", "knowledge", "active", "code")
# quote.file allowed per role (regexes on the repo-relative path); the task's contract only for the active role.
ALLOWED_Q = {"theory": [r"bs_optimizer/theory/.+", r"best_step/BEST_STEP\.md"],
             "knowledge": [r"bs_optimizer/knowledge/.+"],
             "closed": [r"bs_optimizer/closed/.+", r"bs_optimizer/active/ON_HOLD[^/]*"],
             "active": [r"bs_optimizer/bench/[^/]+"],
             "code": [r"bs_optimizer/bench/[^/]+"]}
MIN_DECISION = 40
BAD_NAME = ("main", "orchestrator", "owner")
BAD_VAR = re.compile(r"^(LD_|PYTHON|GIT_|RUNQ_|CUDA_|BASH_ENV$|ENV$|PATH$|HOME$|SHELL$|GATE$|SCRATCH$|IFS$)")
SIGN = re.compile(r"^SIGN gate=(\S+) role=(\S+) rule=(\S+) verdict=(\S+) by=(\S+) bench_tree=(\S+) contract_md5=(\S+) items=(\S+)[ \t]*$", re.M)
IMAGE = "--image=nersc/pytorch:26.01.01"

GENV = dict((k, v) for k, v in os.environ.items() if not k.startswith("GIT_"))
GENV["GIT_NO_REPLACE_OBJECTS"] = "1"


def git(*a):
    p = subprocess.Popen(["/usr/bin/git", "--no-replace-objects", "-C", REPO] + list(a), stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, env=GENV)
    out, err = p.communicate()
    return p.returncode, out.decode("utf-8", "replace")


def read(rel):
    with io.open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()


def md5(rel):
    with open(os.path.join(REPO, rel), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s)).strip()


def safe_rel(path):
    """None if path is a plain repo-relative path with no '..', no symlink anywhere on it; else the reason."""
    if not isinstance(path, str) or not path:
        return "path %r is not a string" % (path,)
    if os.path.isabs(path) or "\\" in path or "$" in path or "~" in path:
        return "path %r must be repo-relative" % path
    if os.path.normpath(path) != path or ".." in path.split("/"):
        return "path %r is not normalised" % path
    real = os.path.realpath(os.path.join(REPO, path))
    if real != os.path.join(os.path.realpath(REPO), path):
        return "path %r goes through a symlink" % path
    return None


def committed(rel):
    """None if rel is a committed file whose working content equals HEAD (content hash, ignores index flags)."""
    e = safe_rel(rel)
    if e:
        return e
    rc, hb = git("rev-parse", "--verify", "-q", "HEAD:" + rel)
    if rc:
        return "%s is not committed at HEAD" % rel
    full = os.path.join(REPO, rel)
    if not os.path.isfile(full) or os.path.islink(full):
        return "%s is missing or not a regular file" % rel
    rc, wb = git("hash-object", "--no-filters", "--", rel)
    if rc or wb.strip() != hb.strip():
        return "%s differs from HEAD" % rel
    return None


def bench_state(tree):
    bad = []
    rc, t = git("rev-parse", "--verify", "-q", "HEAD:" + BENCH)
    t = t.strip()
    if rc or not re.match(r"[0-9a-f]{40}\Z", t):
        return ["no %s at HEAD" % BENCH], set()
    if tree is not None and t != tree:
        bad.append("bench tree at HEAD is %s, gate says %r (code changed since the audit)" % (t, tree))
    rc, ls = git("ls-tree", "-r", "-z", "HEAD", BENCH + "/")
    files = {}
    for ent in ls.split("\0"):
        if not ent:
            continue
        meta, path = ent.split("\t", 1)
        mode, typ, blob = meta.split()
        if typ != "blob" or mode == "120000":
            bad.append("bench entry %s is not a regular file" % path)
        files[path] = blob
    paths = sorted(files)
    if paths:
        rc, hs = git("hash-object", "--no-filters", "--", *paths)
        hs = hs.split()
        if rc or len(hs) != len(paths):
            bad.append("could not hash bench files (missing file?)")
        else:
            for pth, h in zip(paths, hs):
                if os.path.islink(os.path.join(REPO, pth)) or h != files[pth]:
                    bad.append("%s differs from HEAD" % pth)
    for root, dirs, fs in os.walk(os.path.join(REPO, BENCH)):
        relroot = os.path.relpath(root, REPO)
        for d in list(dirs):
            if os.path.islink(os.path.join(root, d)):
                bad.append("extra symlink %s/%s in bench" % (relroot, d)); dirs.remove(d)
        for f in fs:
            rel = relroot + "/" + f
            inpyc = os.path.basename(root) == "__pycache__" and f.endswith(".pyc") and not os.path.islink(os.path.join(root, f))
            if rel not in files and not inpyc:
                bad.append("extra file %s in bench (not committed)" % rel)
    return bad, set(p.split("/")[-1] for p in paths)


WARN = []


def external_state():
    """Reasons the pinned out-of-repo code (EXTERNAL.json: {"dirs": {rel-to-SCRATCH: {"files": {name: md5}, "subdirs": [..]}}})
    differs from its pins; plus the pinned dir set."""
    e = committed(EXTERNAL)
    if e:
        return ["external pins: " + e], {}
    ext = json.loads(read(EXTERNAL))
    dirs = ext.get("dirs") if isinstance(ext, dict) else None
    if not isinstance(dirs, dict) or not dirs:
        return ["EXTERNAL.json has no 'dirs' object"], {}
    bad = []
    for rel, spec in sorted(dirs.items()):
        if not re.match(r"[A-Za-z0-9_][A-Za-z0-9_./-]*\Z", rel) or ".." in rel.split("/") or not isinstance(spec, dict):
            bad.append("EXTERNAL.json: bad entry %r" % rel); continue
        d = os.path.join(SCRATCH, rel)
        if os.path.realpath(d) != os.path.normpath(d):
            bad.append("pinned dir %s goes through a symlink" % d); continue
        files, subdirs = spec.get("files", {}), set(spec.get("subdirs", []))
        try:
            names = set(os.listdir(d)) - {"__pycache__"}
        except OSError as x:
            bad.append("pinned dir %s: %s" % (d, x)); continue
        extra, missing = names - set(files) - subdirs, (set(files) | subdirs) - names
        if extra or missing:
            bad.append("pinned dir %s: extra %s, missing %s (a new module there can shadow imports)" % (d, sorted(extra)[:5], sorted(missing)[:5]))
        for n, h in sorted(files.items()):
            p = os.path.join(d, n)
            if os.path.islink(p) or not os.path.isfile(p):
                bad.append("pinned file %s missing or not a regular file" % p); continue
            with open(p, "rb") as f:
                if hashlib.md5(f.read()).hexdigest() != h:
                    bad.append("pinned file %s md5 differs from EXTERNAL.json (%s)" % (p, h))
        for n in sorted(subdirs):
            if os.path.islink(os.path.join(d, n)) or not os.path.isdir(os.path.join(d, n)):
                bad.append("pinned subdir %s/%s is not a plain directory" % (d, n))
    return bad, dirs


SYSPATH = re.compile(r"sys\.path\.(?:insert|append)\(\s*(?:0\s*,\s*)?(.+?)\)\s*(?:#.*)?$")


def path_target(expr, src, depth=0):
    """sys.path argument -> (kind, value, env vars read): kind bench | scratch | repo | unknown"""
    e = expr.strip()
    envs = set(re.findall(r'os\.environ\.get\(\s*"([A-Za-z_][A-Za-z0-9_]*)"', e))
    if re.match(r"[A-Za-z_][A-Za-z0-9_]*\Z", e) and depth < 4:
        m = re.findall(r"^%s\s*=\s*(.+?)\s*(?:#.*)?$" % re.escape(e), src, re.M)
        if m:
            k, v, en = path_target(m[0], src, depth + 1)
            return k, v, en | envs
        return "unknown", e, envs
    m = re.search(r'os\.environ\.get\(\s*"[A-Za-z_]\w*"\s*,\s*([A-Za-z_]\w*)\s*\)', e)
    if m and depth < 4:
        k, v, en = path_target(m.group(1), src, depth + 1)
        return k, v, en | envs
    if "__file__" in e and "dirname" in e:
        return "bench", None, envs
    m = re.search(r'os\.environ\["SCRATCH"\]\s*,\s*"([^"]+)"', e)
    if m:
        return "scratch", m.group(1).strip("/"), envs
    m = re.search(r'"~/Pushforward_hardness/([^"]+)"', e)
    if m:
        rel = m.group(1).strip("/")
        return ("bench", None, envs) if rel == BENCH else ("repo", rel, envs)
    return "unknown", e, envs


def import_state(entry, pinned):
    """(refusals, env vars a gated cmd may not set): every sys.path line in a bench .py must resolve to the bench, a pinned
    SCRATCH dir or a committed repo dir. Problems in files the run uses (entry, files it names, modules it imports) refuse;
    problems elsewhere are warnings (WARN)."""
    bdir = os.path.join(REPO, BENCH)
    names = sorted(f for f in os.listdir(bdir) if os.path.isfile(os.path.join(bdir, f)))
    text = {}
    for f in names:
        try:
            text[f] = io.open(os.path.join(bdir, f), encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            text[f] = ""
    used, todo = set(), [entry] if entry in text else []
    while todo:
        f = todo.pop(); used.add(f)
        if f.endswith(".py"):
            nxt = set(m + ".py" for m in re.findall(r"^\s*(?:from|import)\s+([A-Za-z_]\w*)", text[f], re.M))
        else:
            code = "\n".join(re.sub(r"(^|\s)#.*$", "", l) for l in text[f].splitlines())   # shell comments do not run
            nxt = set(n for n in names if n != f and re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(n), code))
        todo += [n for n in nxt if n in text and n not in used]
    bad, envs = [], set()
    for f in names:
        if not f.endswith(".py"):
            continue
        for ln, line in enumerate(text[f].splitlines(), 1):
            m = SYSPATH.search(line)
            if not m:
                continue
            kind, val, en = path_target(m.group(1), text[f])
            envs |= en
            prob = None
            if kind == "scratch" and val not in pinned:
                prob = "imports from $SCRATCH/%s, which is not pinned in EXTERNAL.json" % val
            elif kind == "repo":
                rc, ls = git("ls-files", "-z", "--", val + "/")
                tracked = [x for x in ls.split("\0") if x]
                if not tracked:
                    prob = "imports from %s, which is not committed in the repo" % val
                else:
                    errs = [committed(x) for x in tracked]
                    errs = [x for x in errs if x]
                    extra = []
                    for root, dirs, fs in os.walk(os.path.join(REPO, val)):
                        dirs[:] = [d for d in dirs if d != "__pycache__"]
                        extra += [os.path.relpath(os.path.join(root, x), REPO) for x in fs
                                  if x.endswith(".py") and os.path.relpath(os.path.join(root, x), REPO) not in tracked]
                    if errs or extra:
                        prob = "imports from %s: %s" % (val, (errs + ["untracked " + x for x in extra])[0])
            elif kind == "unknown":
                prob = "sys.path line not recognised (%s)" % m.group(1).strip()[:80]
            if prob:
                msg = "%s:%d %s" % (f, ln, prob)
                (bad if f in used else WARN).append(msg if f in used else "not used by this run: " + msg)
    return bad, envs


def parse_cmd(s):
    """COMMAND string -> argv the shell will build (env and $SCRATCH expanded), or raise ValueError."""
    if not isinstance(s, str) or not s.strip():
        raise ValueError("empty command")
    if re.search(r"[;&|`<>\\\n\r*?]|\$\(", s):
        raise ValueError("command %r has shell metacharacters (one simple command only)" % s)
    if "$" in re.sub(r"\$\{SCRATCH\}|\$SCRATCH(?![A-Za-z0-9_])", "", s) or ("'" in s and "$" in s):
        raise ValueError("command %r: only $SCRATCH may be expanded, outside single quotes" % s)
    sc = SCRATCH
    w = shlex.split(s)
    return [re.sub(r"\$\{SCRATCH\}|\$SCRATCH(?![A-Za-z0-9_])", lambda m: sc, x) for x in w]


def cmd_shape(argv, bench_files):
    """argv (leading 'env' removed) -> list of reasons it is not 'VAR=x ... ./script args' or the shifter python form."""
    bad, i = [], 0
    for x in argv:
        if ".." in x.split("/") or "\n" in x:
            bad.append("command word %r contains '..' or a newline" % x)
    while i < len(argv) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", argv[i]):
        var = argv[i].split("=", 1)[0]
        if BAD_VAR.match(var):
            bad.append("command sets %s (not allowed in a gated command)" % var)
        i += 1
    rest = argv[i:]
    if rest and rest[0].startswith("./") and rest[0][2:] in bench_files:
        return bad
    if len(rest) >= 5 and rest[:4] == ["shifter", IMAGE, "python", "-u"] and rest[4] in bench_files and rest[4].endswith(".py"):
        return bad
    return bad + ["entry of %r is not ./<committed bench script> or 'shifter %s python -u <committed bench .py>'"
                  % (" ".join(rest), IMAGE)]


def entry_of(argv):
    i = 0
    while i < len(argv) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", argv[i]):
        i += 1
    rest = argv[i:]
    if rest and rest[0].startswith("./"):
        return rest[0][2:]
    return rest[4] if len(rest) >= 5 and rest[0] == "shifter" else None


def strip_env(argv):
    return argv[1:] if argv[:1] == ["env"] else list(argv)


def signer(s):
    n = unicodedata.normalize("NFKC", s if isinstance(s, str) else "")
    n = re.sub(r"\s*:\s*", ":", re.sub(r"\s+", " ", n.strip().lower()))
    return n if re.match(r"[a-z0-9_.-]+(:[a-z0-9_.-]+)?\Z", n) else None


def name_of(n):
    return n.split(":")[-1]


def shingles(text, k=5):
    w = re.findall(r"[a-z0-9]+", text.lower())
    return set(tuple(w[i:i + k]) for i in range(max(0, len(w) - k + 1)))


NOTE_REQ = {   # the task-start hook's items (swarm_task_gate.py notes_mode) plus the code audit; the LAST line counts
    "closed": [("R-H0c", {"NOT_DONE_BEFORE"}), ("ROW", {"PASS"})],
    "theory": [("R-H0a", {"NOT_ANSWERED", "PARTLY_ANSWERED"}), ("ROW", {"PASS"})],
    "knowledge": [("R-H0b", {"NOT_MEASURED", "PARTLY_MEASURED"}), ("ROW", {"PASS"})],
    "active": [("R-H00", {"PASS"}), ("ROW", {"PASS"}), ("CONSOLIDATED", {"ALL_FOUR_PASS"})],
    "code": [("CODE", {"PASS"})]}
SIGN4 = re.compile(r"SIGN gate=(\S+) role=(\S+) rule=(\S+) verdict=(\S+) by=(\S+) contract_md5=(\S+)(?: bench_tree=(\S+))?(?: runs=(\S+))? items=(\S+)[ \t]*\Z")
RUNLINE = re.compile(r"RUN[ \t]*:[ \t]*(\S+)[ \t]*\|[ \t]*(.+?)\s*\Z")
SCOREDLINE = re.compile(r"SCORED[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[^|\n]*\|(.*)\Z")   # v5.1: label = first word
DONE = os.path.join(SCRATCH, "hn_logs", "node", "done.txt")
RUNQLOG = os.path.join(SCRATCH, "hn_logs", "runq.log")
RUNSMD = B + "/knowledge/RUNS.md"
# v5.1: the five fixed cells, then any extra cells (knowledge/RUNS.md has 11-cell rows; a '|' inside a cell is allowed)
RUNROW = re.compile(r"\|[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|[ \t]*([A-Za-z0-9][A-Za-z0-9_-]*)[ \t]*\|[^|]*\|[^|]*\|[ \t]*\S[^|]*\|.*\Z")
CPUHOST = re.compile(r"(?<![A-Za-z0-9])(?:cpu|login[0-9]*)(?![A-Za-z])", re.I)


def done_runs():
    """[(label, gate or None)] of runs that really ran (done.txt 'LABEL exit=<n> ...' with n != 77; refusals and SKIPs
    are not runs).  gate=<ID> is written by runq.sh and runner_v4.sh (v5.1); older lines have none."""
    out = []
    try:
        with io.open(DONE, encoding="utf-8", errors="replace") as f:
            for l in f:
                w = l.split()
                if len(w) >= 2 and re.match(r"exit=\d+\Z", w[1]) and w[1] != "exit=77":
                    g = [x[5:] for x in w[2:] if x.startswith("gate=")]
                    out.append((w[0], (g[-1] or None) if g else None))
    except OSError:
        pass
    return out


def done_labels():
    return set(l_ for l_, g_ in done_runs())


def runq_labels():
    """(labels runq.sh started, labels runq.log mentions at all: START/END, GATE REFUSED, GATE OK label=)"""
    started, seen = set(), set()
    try:
        with io.open(RUNQLOG, encoding="utf-8", errors="replace") as f:
            for l in f:
                m = re.match(r"\S+ (START|END) +(\S+)", l)
                if m:
                    seen.add(m.group(2))
                    if m.group(1) == "START":
                        started.add(m.group(2))
                    continue
                m = re.match(r"\S+ GATE REFUSED (\S+) ", l) or re.search(r" GATE OK \S+ label=(\S+)", l)
                if m:
                    seen.add(m.group(1))
    except OSError:
        pass
    return started, seen


QUOTELINE = re.compile(r"QUOTE[ \t]*:[ \t]*(\S+)[ \t]*\|[ \t]*(.+?)\s*\Z")


def run_lines(text):
    """column-0 'RUN: <label> | <command>' lines -> sorted unique (label, command)"""
    out = set()
    for line in text.splitlines():
        m = RUNLINE.match(line)
        if m:
            out.add((m.group(1), norm(m.group(2))))
    return sorted(out)


def runs_md5(runs):
    return hashlib.md5("\n".join("%s | %s" % r for r in runs).encode("utf-8")).hexdigest()


def last_line(text, key):
    """Value of the LAST 'KEY: value' line (same tolerant pattern as the task-start hook), or None."""
    found = None
    for line in text.splitlines():
        m = re.match(r"%s(?:[ \t]*\([^)\n]{0,40}\))?[ \t]*:[ \t]*(.*?)\s*$" % re.escape(key), line)   # column 0 only;
        if m:                                                    # v5.1: 'DECISION (L23): ...' as the admins write it
            found = m.group(1)
    return found


def last_index(text, key):
    """line index of the LAST column-0 'KEY:' line, or -1"""
    idx = -1
    for i, line in enumerate(text.splitlines()):
        if re.match(r"%s[ \t]*:" % re.escape(key), line):
            idx = i
    return idx


def first_word(v):
    """'bs_optimizer/active/x.md, md5 ...' -> 'bs_optimizer/active/x.md'; '"text"' unquoted by the caller"""
    w = (v or "").split()
    return w[0].rstrip(",;") if w else None


def unquote(v):
    v = (v or "").strip()
    for a, b in (('"', '"'), ("“", "”"), ("'", "'")):
        if len(v) >= 2 and v.startswith(a) and v.endswith(b):
            return v[1:-1].strip()
    return v


def last_verdict(text, item):
    v = last_line(text, item)
    m = re.match(r"([A-Z][A-Z_]*)(?![a-z0-9_])", v or "")   # a lowercase or free-text value is no verdict (fails closed)
    return m.group(1) if m else None


NEGWORDS = {"FAIL", "FAILED", "BLOCK", "BLOCKED", "ANSWERED", "DONE_BEFORE", "MEASURED", "REFUSED"}


def item_ok(x, rubric_ids, rest):
    """a SIGN items= entry: a rubric id (R-H.. or R-S..) discussed in the note; v5.1 also a range 'R-H0a-c' (= R-H0a,
    R-H0b, R-H0c, as the rubric writes 'R-H0a–c'), each id in the rubric, discussed as the range or one by one."""
    disc = lambda y: re.search(r"(?<![A-Za-z0-9-])%s(?![A-Za-z0-9])" % re.escape(y), rest)
    m = re.match(r"(R-H[0-9]+)([a-z])-([a-z])\Z", x)
    if m and m.group(2) < m.group(3):
        ex = ["%s%s" % (m.group(1), chr(c)) for c in range(ord(m.group(2)), ord(m.group(3)) + 1)]
        return all(y in rubric_ids for y in ex) and (disc(x) or all(disc(y) for y in ex))
    return x in rubric_ids and bool(disc(x))


def check(gid, label, argv, mode="gpu"):
    """Gate = task id. Sources: the committed notes active/gates/notes/<ID>_<role>.md, nothing else.
    mode "gpu": all five notes, run binding, bench tree, pins.  mode "task" (task-start hook): the four admin notes,
    same note checks, no RUN/BENCH_TREE/code requirements (code does not exist yet)."""
    bad = []
    if not re.match(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z", gid or ""):
        return ["bad gate id %r" % gid]
    task = mode == "task"
    roles = ROLES[:4] if task else ROLES
    if not task and not re.match(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}\Z", label or ""):
        return ["bad label %r" % label]
    if label == "check_repro":
        return ["label check_repro is reserved for runq's exact reproduction command"]
    me = os.path.realpath(os.path.abspath(__file__))
    if me != os.path.join(os.path.realpath(REPO), BENCH, "gate_check.py"):
        bad.append("gate_check.py runs from %s, not the repo's bench" % me)
    for f in ([] if task else MACHINERY):
        e = committed(f)
        if e:
            bad.append("gate machinery: " + e)
    texts = {}
    for role in roles:
        rel = "%s%s_%s.md" % (NOTES, gid, role)
        e = committed(rel)
        if e:
            bad.append("%s note: %s" % (role, e)); continue
        texts[role] = read(rel)
    if len(texts) != len(roles):
        return bad
    A = texts["active"]
    # v5.1: only column-0 key lines count (last one counts).  Bulleted, bold, heading, quoted or indented key lines are the
    # admins' prose (today's notes have many, e.g. '- R-H00: PASS. The decision ...') and are ignored -- except that a
    # decorated verdict line AFTER the last column-0 line of its item, with a value that is not a pass, is ambiguous (a
    # later round written in the old style) and refuses.
    for role in roles:
        lines_ = texts[role].splitlines()
        for k, ok in NOTE_REQ[role] + [("BENCH_TREE", None), ("CONTRACT", None), ("DECISION", None), ("AUTHOR", None), ("SCORED", None)]:
            col0 = last_index(texts[role], k)
            for i, l in enumerate(lines_):
                # G1 code audit F2: the key is matched in any case ('- Row: FAIL', '**Row: FAIL**', column-0 'Row: FAIL');
                # only the exact column-0 key line itself is skipped here (it is the counted line)
                if re.match(r"%s(?:[ \t]*\([^)\n]{0,40}\))?[ \t]*:" % re.escape(k), l):
                    continue
                m = re.match(r"[ \t>*#-]*\**(?i:%s)\**[ \t]*(?:\([^)\n]{0,40}\))?[ \t]*:\**[ \t]*\**([A-Za-z][A-Za-z_]*(?![A-Za-z0-9_/-]))?" % re.escape(k), l)
                if not m:
                    continue
                w = m.group(1) or ""
                v = w if (w and w == w.upper()) else (w.upper() if w.upper() in NEGWORDS else None)   # upper-case verdict word,
                if ok is not None and i > col0 and v and v not in ok:                               # or a lower-case negative one
                    bad.append("%s note: decorated %s line after the last column-0 one says %s (%r); a later verdict must be a "
                               "column-0 '%s: VALUE' line" % (role, k, v, l.strip()[:80], k))
                else:
                    WARN.append("%s note: decorated or indented '%s:' line ignored (prose): %r" % (role, k, l.strip()[:60]))
    # ---- verdicts (hook semantics: last line counts)
    verd = {}
    for role, items in NOTE_REQ.items():
        if role not in roles:
            continue
        for item, ok in items:
            v = last_verdict(texts[role], item)
            verd[(role, item)] = v
            if v not in ok:
                bad.append("%s note: last %s verdict is %r, needs %s" % (role, item, v, sorted(ok)))
        # a closing 'VERDICT: BLOCK' after the last ROW line overrides an earlier PASS (theory notes since 2026-11-29)
        vi, ri = last_index(texts[role], "VERDICT"), last_index(texts[role], "ROW")
        vv = last_verdict(texts[role], "VERDICT")
        if vi > ri and vv not in ("PASS", "ALL_FOUR_PASS"):
            bad.append("%s note: last 'VERDICT:' line (after the last ROW line) is %r" % (role, vv))
    # ---- what the active admin bound: contract, decision, author, runs
    contract = first_word(last_line(A, "CONTRACT"))
    if not contract or not re.match(r"bs_optimizer/active/(?:inbox/)?[^/]+\.md\Z", contract):
        return bad + ["active note: last 'CONTRACT: bs_optimizer/active/[inbox/]<file>.md' line missing or bad (%r)" % contract]
    e = committed(contract)
    if e:
        return bad + ["contract: " + e]
    cmd5 = md5(contract)
    tree = None
    decision = norm(unquote(last_line(A, "DECISION")))
    if len(decision) < MIN_DECISION or decision not in norm(read(contract)):
        bad.append("active note: last 'DECISION:' line must be >= %d characters of the contract's own decision text" % MIN_DECISION)
        decision = None
    author = signer(first_word(last_line(A, "AUTHOR")) or "")
    if not author:
        bad.append("active note: last 'AUTHOR: <id>' line missing (the contract's author never signs)")
    runs = run_lines(A)
    rmd5 = runs_md5(runs)
    if not task:
        mine = [c for l_, c in runs if l_ == label]
        if not runs:
            bad.append("active note has no column-0 'RUN: <label> | <command>' line")
        elif not mine:
            bad.append("no 'RUN: %s | ...' line in the active note (labels there: %s)" % (label, ",".join(sorted(set(l_ for l_, c in runs)))[:200]))
        # owner rule (SWARM_SETUP §2b, rubric R-H2b0): every earlier run of this task is scored by the theory admin
        # v5.1: the runs this task owes a score and a row for = every done.txt run tagged gate=<this ID> (whatever its
        # label, even if it is no longer in the RUN lines, e.g. a runq.sh-direct run) plus untagged older runs whose label
        # is in the current RUN lines (the v5 rule).
        dr = done_runs()
        ran = set(l_ for l_, g_ in dr)
        rq_started, rq_seen = runq_labels()
        ran_any = ran | rq_started
        mine_ran = sorted(set(l_ for l_, g_ in dr if g_ == gid) | (set(l_ for l_, g_ in dr if g_ is None) & set(x for x, _ in runs)))
        scored = {}
        for l in texts["theory"].splitlines():
            m = SCOREDLINE.match(l)
            if m and re.search(r"\|[ \t]*(held|missed)[ \t]*(?:\||\Z)", "|" + m.group(2)):
                scored[m.group(1)] = l
            elif l.startswith("SCORED"):
                WARN.append("theory note: SCORED line without a '| held |' or '| missed |' cell does not count: %r" % l[:100])
        for l_ in mine_ran:
            if l_ not in scored:
                bad.append("run %s of task %s is in done.txt but the theory note has no 'SCORED: %s | ...' line (R-H2b0)" % (l_, gid, l_))
        for l_ in sorted(scored):
            if l_ not in ran_any and l_ in rq_seen:   # item 6: only labels runq.log knows (CPU/login runs have none)
                bad.append("theory note scores %s, which runq.log knows but which never ran (a score without a run)" % l_)
        # owner rule (SWARM_SETUP §2b): every earlier run of this task has a row in knowledge/RUNS.md, written by the
        # knowledge admin as a column-0 table row  | <label> | <task ID> | <date> | <result path> | <one-line result> | ...
        rows = {}
        if mine_ran or os.path.exists(os.path.join(REPO, RUNSMD)):
            e = committed(RUNSMD)
            if e:
                if mine_ran:
                    bad.append("runs %s are in done.txt but %s: %s" % (",".join(mine_ran), RUNSMD, e))
            else:
                for l in read(RUNSMD).splitlines():
                    m = RUNROW.match(l)
                    if m and m.group(2) == gid:
                        rows[m.group(1)] = l
        for l_ in mine_ran:
            if l_ not in rows and not any(b_.startswith("runs ") for b_ in bad):
                bad.append("run %s of task %s is in done.txt but has no column-0 row '| %s | %s | ... |' in %s" % (l_, gid, l_, gid, RUNSMD))
        for l_ in sorted(rows):
            # contract G1 item 6: only a label runq.log knows and that never ran is "a log without a run"; CPU/login rows
            # (host cell, the 7th cell) and labels runq.log never saw (CPU, login, wrapper tests) are accepted.
            cells = rows[l_].split("|")
            host = cells[7] if len(cells) > 7 else ""
            if l_ not in ran_any and l_ in rq_seen and not CPUHOST.search(host):
                bad.append("%s has a row for %s (task %s), which runq.log knows but which never ran (a log without a run)" % (RUNSMD, l_, gid))
        if run_lines(texts["code"]) != runs:
            bad.append("the code note's RUN lines differ from the active note's (the code auditor approves every command)")
        # ---- bench tree, bound by the code auditor
        tree = (last_line(texts["code"], "BENCH_TREE") or "").strip()
        if not re.match(r"[0-9a-f]{40}\Z", tree):
            return bad + ["code note: last 'BENCH_TREE: <40-hex tree>' line missing or bad"]
        bb, bench_files = bench_state(tree)
        bad += bb
        xb, pinned = external_state()
        bad += xb
        # ---- the command: must equal one RUN line of this label exactly (after env/$SCRATCH expansion)
        ok_cmd = False
        for c in mine:
            try:
                gcmd = strip_env(parse_cmd(c))
            except ValueError as e:
                bad.append("RUN %s: %s" % (label, e)); continue
            sb = cmd_shape(gcmd, bench_files)
            if strip_env(argv) == gcmd:
                ok_cmd = True
                bad += sb
                ib, envs = import_state(entry_of(gcmd), pinned)
                bad += ib
                for w in gcmd:
                    if re.match(r"[A-Za-z_]\w*=", w) and w.split("=", 1)[0] in envs:
                        bad.append("command sets %s, which a bench sys.path line reads" % w.split("=", 1)[0])
        if mine and not ok_cmd:
            bad.append("command %r is not one of the active note's RUN lines for %s" % (" ".join(strip_env(argv))[:200], label))
    # ---- signers
    e = committed(AUDITORS)
    if e:
        return bad + ["auditor list: " + e]
    aud = json.loads(read(AUDITORS))
    if not isinstance(aud, dict):
        return bad + ["AUDITORS.json is not an object"]
    allowed, seen_ids = {}, {}
    for role, ids in aud.items():
        if role not in ROLES or not isinstance(ids, list):
            return bad + ["AUDITORS.json: bad role entry %r" % role]
        for x in ids:
            n = signer(x)
            if not n or any(b in n for b in BAD_NAME):
                return bad + ["AUDITORS.json: signer id %r not allowed" % (x,)]
            if name_of(n) in seen_ids and seen_ids[name_of(n)] != role:
                return bad + ["AUDITORS.json: name %r listed for two roles" % name_of(n)]
            seen_ids[name_of(n)] = role
            allowed.setdefault(role, set()).add(n)
    if author and name_of(author) in seen_ids:
        bad.append("author %r is listed in AUDITORS.json (the author never signs)" % author)
    e = committed(RUBRIC)
    if e:
        return bad + ["rubric: " + e]
    rubric_ids = set(re.findall(r"\bR-[HS][0-9][0-9A-Za-z]*\+?", read(RUBRIC)))   # G1 code audit F1: 'R-H0b+' is an item
    # ---- per note: SIGN lines, quotes, decision, items, length
    role_names, bodies = {}, {}
    for role in roles:
        t = texts[role]; tag = role + " note"
        lines = t.splitlines()
        odd = [l for l in lines if l.lstrip().startswith("SIGN") and not SIGN4.match(l)]
        if odd:
            bad.append("%s: malformed or indented SIGN line %r (column 0 only)" % (tag, odd[0][:120])); continue
        signs = [SIGN4.match(l).groups() for l in lines if SIGN4.match(l)]
        foreign = [s_ for s_ in signs if s_[0] != gid or s_[1] != role]
        if foreign:
            bad.append("%s: SIGN line for another gate or role (%s %s); one note per role and task" % (tag, foreign[0][0], foreign[0][1])); continue
        lastsign = {}
        for s_ in signs:
            lastsign[s_[2]] = s_
        names = set()
        for item, ok in NOTE_REQ[role]:
            s_ = lastsign.get(item)
            if not s_:
                bad.append("%s: no 'SIGN gate=%s role=%s rule=%s ...' line" % (tag, gid, role, item)); continue
            by = signer(s_[4])
            if s_[3] != verd[(role, item)]:
                bad.append("%s: last SIGN for %s says %s, last verdict line says %s" % (tag, item, s_[3], verd[(role, item)]))
            if s_[5] != cmd5:
                bad.append("%s: SIGN for %s has contract_md5 %s, contract is %s now (re-audit needed)" % (tag, item, s_[5], cmd5))
            if role == "code" and s_[6] != tree:
                bad.append("%s: SIGN for CODE must carry bench_tree=%s (the BENCH_TREE line)" % (tag, tree))
            # runs= binds the RUN lines; at task start (v5.1) a note with no RUN lines needs no runs= field
            if (role, item) in (("active", "R-H00"), ("code", "CODE")) and s_[7] != rmd5 and not (task and not runs and s_[7] is None):
                bad.append("%s: SIGN for %s must carry runs=%s (md5 of the active note's RUN lines; re-sign after any RUN change)"
                           % (tag, item, rmd5))
            if not by or any(b in by for b in BAD_NAME) or (author and name_of(by) == name_of(author)) or by not in allowed.get(role, set()):
                bad.append("%s: signer %r is not an allowed %s auditor (AUDITORS.json; never the author or main agent)" % (tag, s_[4], role)); continue
            names.add(name_of(by))
            ids = [x for x in s_[8].split(",") if x]
            rest = norm(" ".join(l for l in lines if not SIGN4.match(l)))
            miss = [x for x in ids if not item_ok(x, rubric_ids, rest)]
            if not ids or miss:
                bad.append("%s: SIGN %s items=%s must list >= 1 rubric id of AUDIT_RUBRIC.md, each discussed in the note (bad: %s)"
                           % (tag, item, s_[8], ",".join(miss) or "none"))
        if len(names) > 1:
            bad.append("%s: signed by more than one name %s" % (tag, sorted(names)))
        if names:
            role_names[role] = names.pop()
        quotes = []
        for l in lines:
            m = QUOTELINE.match(l)
            if m:
                quotes.append((m.group(1), norm(m.group(2))))
        # v5.1: today's notes also quote held/ proposals ($SCRATCH paths) and files outside the role's set; those lines
        # are ignored (warning).  A quote of an in-set repo file counts only if committed and found; if it is not found
        # (or the file is not committed) the note is refused.  At least one counted quote per note.
        counted = 0
        for qf, qt in quotes:
            inset = (qf == contract and role == "active") or any(re.match("(?:%s)\\Z" % a, qf) for a in ALLOWED_Q[role])
            if not inset:
                WARN.append("%s: quote of %s ignored (outside the repo or the %s role's set)" % (tag, qf[:80], role)); continue
            e = committed(qf)
            if e:
                bad.append("%s: quote file %r: %s" % (tag, qf, e)); continue
            if len(qt) < MIN_QUOTE or qt not in norm(read(qf)):
                bad.append("%s: quoted text (>= %d chars) not found in %s" % (tag, MIN_QUOTE, qf)); continue
            counted += 1
        if not counted:
            bad.append("%s: no counted 'QUOTE: <repo file in the %s role's set> | <40+ characters found there>' line "
                       "(verdicts show the text they checked; quotes of held/ or $SCRATCH files do not count)" % (tag, role))
        if decision and decision not in norm(t):
            bad.append("%s: does not name the task's decision text (active note's DECISION line)" % tag)
        body = norm(" ".join(l for l in lines if not SIGN4.match(l) and not QUOTELINE.match(l)))
        if decision:
            body = norm(body.replace(decision, " "))
        if len(body) < MIN_NOTE:
            bad.append("%s: %d characters besides SIGN/QUOTE lines and the decision (minimum %d)" % (tag, len(body), MIN_NOTE))
        bodies[role] = shingles(body)
    for i, a in enumerate(roles):
        for b in roles[i + 1:]:
            if a in role_names and b in role_names and role_names[a] == role_names[b]:
                bad.append("roles %s and %s signed by the same name %s" % (a, b, role_names[a]))
            x, y = bodies.get(a), bodies.get(b)
            if x and y and len(x & y) / float(len(x | y)) > 0.5:
                bad.append("notes of %s and %s are near-copies (%.0f%% shared 5-word runs)" % (a, b, 100.0 * len(x & y) / len(x | y)))
    if not bad:
        owners = len(re.findall(r"^OWNER[ \t]*:", A, re.M))
        if task:
            return "task-start %s: four admin notes OK (contract=%s signers=%s)" % (
                gid, contract, ",".join("%s=%s" % (r, role_names.get(r, "?")) for r in roles))
        return "label=%s tree=%s contract=%s owner_lines=%d(listed by DIGEST, not counted) signers=%s notes=%s%s_<role>.md" % (
            label, tree[:12], contract, owners, ",".join("%s=%s" % (r, role_names.get(r, "?")) for r in ROLES), NOTES, gid)
    return bad


def repro():
    bad = []
    me = os.path.realpath(os.path.abspath(__file__))
    if me != os.path.join(os.path.realpath(REPO), BENCH, "gate_check.py"):
        bad.append("gate_check.py runs from %s, not the repo's bench" % me)
    for f in MACHINERY + [B + "/bench/check_repro.sh", B + "/bench/bso.py"]:
        e = committed(f)
        if e:
            bad.append(e)
    bb, _ = bench_state(None)
    xb, pinned = external_state()
    ib, _ = import_state("bso.py", pinned)
    bad += bb + xb + ib
    return bad or "check_repro bench_tree=%s (whole bench, machinery and external pins equal to HEAD/EXTERNAL.json)" % git("rev-parse", "HEAD:" + BENCH)[1].strip()[:12]


def main(args):
    if args == ["--repro"]:
        return repro()
    if len(args) == 2 and args[0] == "--task-start":
        return check(args[1], None, None, mode="task")
    if len(args) < 4 or args[2] not in ("--", "--cmdstr") or (args[2] == "--cmdstr" and len(args) != 4):
        return ["usage: gate_check.py GATE_ID LABEL -- ARGV... | GATE_ID LABEL --cmdstr 'CMD'"]
    gid, label = args[0], args[1]
    argv = parse_cmd(args[3]) if args[2] == "--cmdstr" else list(args[3:])
    return check(gid, label, argv)


if __name__ == "__main__":
    gid = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        r = main(sys.argv[1:])
    except Exception as e:  # fail closed, with the reason
        r = ["checker error: %s: %s" % (type(e).__name__, e)]
    if isinstance(r, str):
        print("GATE OK %s %s%s" % ({"--repro": "REPRO", "--task-start": "TASK"}.get(gid, gid), r, (" warnings=%d" % len(WARN)) if WARN else ""))
        for w in WARN:
            print("  warn: " + w)
        sys.exit(0)
    print("GATE REFUSED %s:" % gid)
    for x in r:
        print("  - " + x)
    sys.exit(REFUSE)
