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
# rev6 (MACHINERY gate_format, am4 fork, 2026-11-30): (a) the gate notes, the contract text and md5, knowledge/RUNS.md,
# AUDITORS.json, AUDIT_RUBRIC.md and quoted files are read from HEAD (git show HEAD:path); the working tree is still read for
# what runs: gate machinery and bench files (committed(), bench_state), the contract file's working copy (must equal HEAD;
# the wrapper pins it), EXTERNAL.json pins, done.txt / runq.log / run logs (outside the repo).  (c) only the latest binding
# line counts: last CONTRACT/DECISION/AUTHOR/verdict line (as before), last SIGN per rule (as before), the latest QUOTE per
# quoted file, and a malformed SIGN line is ignored when a later well-formed SIGN of its rule follows.
import datetime, hashlib, io, json, os, pwd, re, shlex, subprocess, sys, time, unicodedata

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
MACHINERY = [BENCH + "/gate_check.py", BENCH + "/runq.sh", BENCH + "/repro_ok.sh", BENCH + "/check_repro.sh",
             B + "/node/runner_v4.sh"]   # rev4 (G2 rev3 H2): repro_ok.sh, check_repro.sh added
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


def contract_versions(paths):
    """rev2 (G2 fix 7): {md5: text} of every committed version (git history up to HEAD) of the named contract files."""
    out = {}
    for rel in sorted(set(p.rstrip(",;") for p in paths)):
        if not re.match(r"bs_optimizer/active/(?:inbox/)?[^/]+\.md\Z", rel):
            continue
        rc, log = git("log", "--format=%H", "HEAD", "--", rel)
        for h in log.split():
            p = subprocess.Popen(["/usr/bin/git", "--no-replace-objects", "-C", REPO, "show", "%s:%s" % (h, rel)],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=GENV)
            raw, _ = p.communicate()
            if p.returncode == 0:
                out[hashlib.md5(raw).hexdigest()] = raw.decode("utf-8", "replace")
    return out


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


def head_read(rel):
    """rev6 (a): (text, None) of rel as committed at HEAD (git show HEAD:rel), or (None, reason).  The working tree is not
    read, so an uncommitted edit of a note, RUNS.md, AUDITORS.json, the rubric or a quoted file never refuses a run."""
    e = safe_rel(rel)
    if e:
        return None, e
    p = subprocess.Popen(["/usr/bin/git", "--no-replace-objects", "-C", REPO, "show", "HEAD:" + rel],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=GENV)
    raw, _ = p.communicate()
    if p.returncode:
        return None, "%s is not committed at HEAD" % rel
    try:
        return raw.decode("utf-8"), None
    except UnicodeDecodeError:
        return None, "%s at HEAD is not utf-8" % rel


def head_md5(rel):
    p = subprocess.Popen(["/usr/bin/git", "--no-replace-objects", "-C", REPO, "show", "HEAD:" + rel],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=GENV)
    raw, _ = p.communicate()
    return hashlib.md5(raw).hexdigest() if p.returncode == 0 else None


# rev8 (MACHINERY debt_extra r1, am4 fork, 2026-12-01; owner 2026-12-01, asked whether the gate should refuse a new run
# on a task unless each earlier run has an outcome fact in knowledge: "yes"; "Everything new is a knowledge fact").
# THE definition of "knowledge records <id>" (one place; node/debt_extra.py imports it, and debt_check r3's rule (iii)
# uses the same file set and token test, to be replaced by this function in its next revision):
#   knowledge FACT files = bs_optimizer/knowledge/**/*.md except knowledge/inbox/**, RUNS.md (the ledger) and the
#   SUMMARY.md files (summaries cite facts); knowledge LINE files = those plus the knowledge gate notes *_knowledge.md.
#   <id> is recorded when a fact file names it as a whole token (debt_check r3's token test, except that a trailing '.'
#   that ends a sentence does not hide the id), or when a knowledge line file has a column-0 explicit answer
#       NOT-A-RESULT: <id> | <reason>      or      NOT-NEW: <id> | <reason>
#   (reason non-empty).  Read at HEAD (rev6 (a)): an uncommitted fact does not count.
KANSWER = re.compile(r"^(?:NOT-A-RESULT|NOT-NEW)[ \t]*:[ \t]*([^\s|]+)[ \t]*\|[ \t]*\S", re.M)
KROOT = B + "/knowledge/"


def kfact_file(rel):
    if not (rel.startswith(KROOT) and rel.endswith(".md")):
        return False
    return not rel[len(KROOT):].startswith(("inbox/", "history/")) and rel.rsplit("/", 1)[-1] not in ("RUNS.md", "SUMMARY.md", "INDEX.md", "ASSETS.md", "CONVENTIONS.md")   # 2026-12-07: index and asset lists name runs (planned ones too) but are not facts


def kline_file(rel):
    return kfact_file(rel) or (rel.startswith(GATES + "/notes/") and rel.endswith("_knowledge.md") and rel.count("/") == 4)


def knowledge_record_from(texts):
    """texts: {repo-relative path: text}. Returns (fact text, set of explicitly answered ids)."""
    facts = "\n".join(texts[r] for r in sorted(texts) if kfact_file(r))
    answered = set()
    for r in sorted(texts):
        if kline_file(r):
            answered.update(m.group(1) for m in KANSWER.finditer(texts[r]))
    return facts, answered


def knowledge_cites(rec, ident):
    facts, answered = rec
    if ident in answered:
        return True
    if ident not in facts:   # fast path: no substring, no token
        return False
    # M1: a log name after the id still cites it ('<id>.log|.txt|.json|.out|.csv|.md'), as node/FORMAT.md and debt_check
    # r3 define it; '<id>_try3' or '<id>.5' still does not (rev8 had dropped the log-name case)
    return re.search(r"(?<![A-Za-z0-9_.-])%s(?=\Z|[^A-Za-z0-9_.-]|[.-](?:\Z|[^A-Za-z0-9_])|\.(?:log|txt|json|out|csv|md)\b)"
                     % re.escape(ident), facts) is not None


def head_texts(pred, rev="HEAD"):
    """({rel: text} for the committed files at rev whose path satisfies pred, None) or (None, reason): one ls-tree and
    one cat-file --batch pass (no per-file subprocess)."""
    rc, ls = git("ls-tree", "-r", "-z", rev, "--", B + "/knowledge", GATES + "/notes")
    if rc:
        return None, "git ls-tree %s failed" % rev
    want = []
    for ent in ls.split("\0"):
        if ent:
            meta, path = ent.split("\t", 1)
            if meta.split()[1] == "blob" and pred(path):
                want.append((path, meta.split()[2]))
    p = subprocess.Popen(["/usr/bin/git", "--no-replace-objects", "-C", REPO, "cat-file", "--batch"], stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=GENV)
    raw, _ = p.communicate("".join(b + "\n" for _, b in want).encode())
    out, pos = {}, 0
    for path, blob in want:
        nl = raw.index(b"\n", pos)
        size = int(raw[pos:nl].split()[2])
        out[path] = raw[nl + 1:nl + 1 + size].decode("utf-8", "replace")
        pos = nl + 1 + size + 1
    return out, None


def knowledge_record(rev="HEAD"):
    texts, e = head_texts(kline_file, rev)
    return (None, e) if e else (knowledge_record_from(texts), None)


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
        # rev7 (G2 rev5/rev6 should S2): bench/__pycache__ may hold only regular *.pyc files directly in it, committed or
        # not; any other committed entry under a __pycache__ directory (e.g. a .py imported as a namespace package, or a
        # nested directory) refuses, so it can never sit outside the USES walk unbound.
        parts = path.split("/")
        if "__pycache__" in parts[:-1]:
            if not (parts[-2] == "__pycache__" and parts.index("__pycache__") == len(parts) - 2 and parts[-1].endswith(".pyc")):
                bad.append("bench entry %s: only *.pyc files may sit in __pycache__" % path)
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
            # rev5 (G2 rev4 S2): inside bench/__pycache__ only regular *.pyc files are exempt; anything else there refuses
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


MACH_BENCH = {"gate_check.py", "runq.sh", "check_repro.sh", "repro_ok.sh"}   # machinery in bench/: bound by HEAD checks


def bench_names():
    """rev3: bench-relative paths of the files in the working bench (no __pycache__), and their text"""
    bdir = os.path.join(REPO, BENCH)
    text = {}
    for root, dirs, fs in os.walk(bdir):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in fs:
            rel = os.path.relpath(os.path.join(root, f), bdir)
            try:
                text[rel] = io.open(os.path.join(root, f), encoding="utf-8").read()
            except (OSError, UnicodeDecodeError):
                text[rel] = ""
    return text


def used_files(entry, text=None):
    """rev3 (code audit G2 rev2, fix 1 by declaration): the LITERAL walk the gate checks against the code note's USES
    line.  From the entry: every bench file named literally in a used file's text (a bash/sh/source/./ call, a data
    file, anything; comments included), every module of every 'import a, b' / 'from a import' statement (';'-joined
    too) and every 'python -m a' mapped to bench/<a>.py when that file exists (stdlib names included, so a bench/json.py
    shadow is found).  Machinery files are neither returned nor scanned.  No dynamic-construct scan: loads the walk
    cannot see are the code auditor's declaration (USES), per R-H1."""
    text = bench_names() if text is None else text
    names = sorted(text)
    found, todo, seen = set(), [entry], set()
    while todo:
        f = todo.pop()
        if f in seen or f not in text or os.path.basename(f) in MACH_BENCH:
            continue
        seen.add(f); found.add(f)
        t = text[f]
        nxt = set(n for n in names if n != f and re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(n), t))
        mods = set()
        for st in re.split(r"[;\n]", t):
            m = re.match(r"\s*import\s+(.+)", st)
            if m:
                for part in m.group(1).split(","):
                    w = part.strip().split()
                    if w:
                        mods.add(w[0].split(".")[0])
            m = re.match(r"\s*from\s+([A-Za-z_][\w.]*)\s+import\b", st)
            if m:
                mods.add(m.group(1).split(".")[0])
        mods |= set(m.split(".")[0] for m in re.findall(r"\bpython[0-9.]*\s+(?:-\S+\s+)*-m\s+([A-Za-z_][\w.]*)", t))
        # rev4 (G2 rev3 should 5): literal 'python -c "...import a, b..."' and relative 'from .a import' / 'from . import a'
        for code_ in re.findall(r"\bpython[0-9.]*\s+(?:-\S+\s+)*-c\s+([\"'])(.*?)\1", t, re.S):
            for st in re.split(r"[;\n]", code_[1]):
                m = re.match(r"\s*import\s+(.+)", st)
                if m:
                    mods |= set(w.strip().split()[0].split(".")[0] for w in m.group(1).split(",") if w.strip())
                m = re.match(r"\s*from\s+([A-Za-z_][\w.]*)\s+import\b", st)
                if m:
                    mods.add(m.group(1).split(".")[0])
        for rel_mod, rel_names in re.findall(r"^\s*from\s+\.+([A-Za-z_][\w.]*)?\s+import\s+([\w ,]+)", t, re.M):
            if rel_mod:
                mods.add(rel_mod.split(".")[0])
            else:
                mods |= set(x.strip().split()[0] for x in rel_names.split(",") if x.strip())
        nxt |= set(m + ".py" for m in mods if m + ".py" in text)
        todo += sorted(nxt - seen)
    return found


def string_literal_names(t, names):
    """rev3: bench basenames inside quoted string literals of a file's text (WARN when not declared)"""
    out = set()
    for lit in re.findall(r"\"([^\"\n]*)\"|'([^'\n]*)'", t):
        v = lit[0] or lit[1]
        for n in names:
            b_ = os.path.basename(n)
            stem = b_[:-3] if b_.endswith(".py") else None   # rev4 (should 5): module stems too ('helper6' for helper6.py)
            if b_ and re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(b_), v) or (stem and re.fullmatch(r"\s*%s\s*" % re.escape(stem), v)):
                out.add(n)
    return out


def tree_blobs(tree):
    """{bench-relative path: blob} of a bench tree object (recursive, rev3)."""
    rc, ls = git("ls-tree", "-r", tree)
    out = {}
    for ent in ls.splitlines():
        if "\t" in ent:
            meta, path = ent.split("\t", 1)
            out[path] = meta.split()[2]
    return out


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
        if os.path.basename(f) in MACH_BENCH:
            continue      # machinery: bound by HEAD checks; rev8's own import of the swarm code is not a bench import (rev9)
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
SIGN4 = re.compile(r"SIGN gate=(\S+) role=(\S+) rule=(\S+) verdict=(\S+) by=(\S+) contract_md5=(\S+)(?: bench_tree=(\S+))?(?: runs=(\S+))?(?: uses=(\S+))?(?: carried=(\S+))? items=(\S+)[ \t]*\Z")   # rev3: uses=
RUNLINE = re.compile(r"RUN[ \t]*:[ \t]*(\S+)[ \t]*\|[ \t]*(.+?)\s*\Z")
SCOREDLINE = re.compile(r"SCORED[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[^|\n]*\|(.*)\Z")   # v5.1: label = first word
CHECKCELL = re.compile(r"\|[ \t]*check[ \t]*(?:\||\Z)")   # owner 2026-12-07 (a): whole cell `check` = no result (as node/mech_common.py)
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


PLANKEY = re.compile(r"(PLAN|PASSMARK|PLANLOG)(?:[ \t]*\([^)\n]{0,40}\))?[ \t]*:")


def plan_lines(text):
    """rev2 (G2 fix 2): the column-0 PLAN / PASSMARK / PLANLOG lines, normalised, sorted, unique."""
    return sorted(set(norm(l) for l in text.splitlines() if PLANKEY.match(l)))


def runs_md5(runs, plan=()):
    s = "\n".join("%s | %s" % r for r in runs)
    if plan:
        s += "\nPLAN\n" + "\n".join(plan)
    return hashlib.md5(s.encode("utf-8")).hexdigest()


# rev6 (coordinator, after d3_states was refused on a gate WARN line echoed into d3_repro.log): the stop/pass scan of a
# planned run's log skips the lines the gate and runq themselves print into node/<label>.log (runq.sh L39/L67/L108 echo
# them on stdout): 'GATE OK ...', 'GATE EXEMPT ...', '  warn: ...' (gate warnings), 'GATE REFUSED ...:' and the '  - ...'
# reason lines directly under it, and 'runq: ...'.  runq.sh is unchanged.
# rev7 (G2 rev6 code audit, must 1): those prefixes are dropped ONLY in the log's leading header -- the lines before the
# first line that is neither a machine line nor the runner's 'node lane ' line.  After the header every line is the run's
# own output and is scanned, whatever it starts with (a run's own '  warn: loss nan', 'runq: INVESTIGATE' or 'GATE OK but
# nan' stops the plan).  A 'GATE REFUSED ...:' line and the '  - ...' lines directly under it are dropped wherever they
# occur (the block ends at the first line that does not start with '  - ').  All 369 real node/*.log files: every dropped
# stop-marker line sits in the leading header (cam, G2 rev6 audit), so the rev6 behaviour on real logs is unchanged.
MACHINE_PREFIX = ("GATE OK ", "GATE EXEMPT", "  warn: ", "runq: ")
RUNNER_PREFIX = ("node lane ",)


def run_output(text):
    """the lines of a run log that the run itself printed (the leading gate/runq/runner header and GATE REFUSED blocks removed)"""
    out, in_ref, in_head = [], False, True
    for l in text.splitlines():
        if l.startswith("GATE REFUSED"):
            in_ref = True; continue
        if in_ref and l.startswith("  - "):
            continue
        in_ref = False
        if in_head and l.startswith(MACHINE_PREFIX + RUNNER_PREFIX):
            continue
        in_head = False
        out.append(l)
    return "\n".join(out) + "\n"


STOPMARK = re.compile(r"INVESTIGATE|REPRO NOT OK")
STOPMARK_I = re.compile(r"\bFAIL(?:S|ED|URE|URES)?\b|(?<![\w.])[-+]?(?:nan|inf|infinity)(?!\w)|\bNONFINITE [1-9]", re.I)
PLAN_WINDOW = 4 * 3600   # rev2 (G2 fix 5): the interactive QOS ceiling; older planned runs need SCORED lines and RUNS rows


def iso_ts(s):
    """'2026-11-30T15:16:20-08:00' -> epoch seconds, or None (python 3.6: no fromisoformat, %z without a colon)"""
    try:
        return datetime.datetime.strptime(re.sub(r"([+-]\d\d):(\d\d)\Z", r"\1\2", s), "%Y-%m-%dT%H:%M:%S%z").timestamp()
    except (ValueError, TypeError):
        return None


def last_done(label, gid):
    """rev2 (G2 fix 4): the LAST done.txt line of <label> tagged gate=<gid> (refusals exit=77 excluded) ->
    (exit word, start epoch, end epoch) or None"""
    last = None
    try:
        with io.open(DONE, encoding="utf-8", errors="replace") as f:
            for l in f:
                w = l.split()
                if len(w) >= 4 and w[0] == label and re.match(r"exit=\S+\Z", w[1]) and w[1] != "exit=77" and \
                        ("gate=" + gid) in w[4:]:
                    last = (w[1], iso_ts(w[2]), iso_ts(w[3]))
    except OSError:
        pass
    return last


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
        t_, e = head_read(rel)   # rev6 (a): the note as committed at HEAD; working-tree edits are not read
        if e:
            bad.append("%s note: %s" % (role, e)); continue
        texts[role] = t_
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
    e = committed(contract)   # kept in rev6: the run's wrapper pins the working contract file (YCONMD5)
    if e:
        return bad + ["contract: " + e]
    ctext, e = head_read(contract)
    if e:
        return bad + ["contract: " + e]
    cmd5 = head_md5(contract)
    # rev3 (owner 2026-11-30, "Structural changes after a pass"; code audit G2 rev2 O4): an earlier-version SIGN of role R
    # counts for the current contract md5 only if (a) its md5 is a committed version of a contract file named in a
    # column-0 CONTRACT line of the active note, (b) a column-0 active-role SIGN of THIS gate (any line, not just the
    # last) by an allowed active signer who is not the AUTHOR carries that md5 (checked with the signer list below), and
    # (c) a column-0 'CARRIED: <current md5> roles=<r1,r2,..> | <reason>' line in the committed active note lists R.
    # A SIGN on the current md5 always counts.  CARRY lines (rev2) are no longer read.
    accepted = {cmd5}
    versions = contract_versions(re.findall(r"^CONTRACT(?:[ \t]*\([^)\n]{0,40}\))?[ \t]*:[ \t]*(\S+)", A, re.M))
    # rev4 (code audit G2 rev3 H1): a CARRIED line is itself bound: it counts only if a column-0 active SIGN of this gate
    # on the CURRENT md5 (allowed active signer, not the AUTHOR; checked in carried_ok) comes AFTER it in the active note,
    # and it may never list the active role (the active admin always signs the current version).
    carried_lines = []   # (line index, roles) of CARRIED lines for the current md5
    active_bound = []    # (line index, md5, signer) of every column-0 active SIGN of this gate in the active note
    for i_, l_ in enumerate(A.splitlines()):
        m_ = re.match(r"CARRIED:[ \t]*([0-9a-f]{32})[ \t]+roles=([a-z,]+)[ \t]*\|[ \t]*\S", l_)
        if m_ and m_.group(1) == cmd5:
            rl = set(x for x in m_.group(2).split(",") if x)
            if "active" in rl:
                bad.append("active note: a CARRIED line may not list the active role (the active admin signs the current version): %r" % l_[:100])
                continue
            carried_lines.append((i_, rl & set(ROLES)))
        s4 = SIGN4.match(l_)
        if s4 and s4.group(1) == gid and s4.group(2) == "active":
            # rev5 (G2 rev4 S1): the active SIGN's carried=<roles> field names the roles it carries; a CARRIED line counts
            # only through a later active SIGN on the current md5 whose carried= set equals the line's roles.
            active_bound.append((i_, s4.group(6), signer(s4.group(5)), frozenset(x for x in (s4.group(10) or "").split(",") if x)))
    if re.search(r"^CARRY:", A, re.M):
        WARN.append("active note: CARRY lines are not read since rev3 (use 'CARRIED: <md5> roles=<roles> | <reason>')")
    tree = None
    uses_md5 = None   # rev3: md5 of the code note's USES set, when it has one
    decision = norm(unquote(last_line(A, "DECISION")))
    if len(decision) < MIN_DECISION or decision not in norm(ctext):
        bad.append("active note: last 'DECISION:' line must be >= %d characters of the contract's own decision text" % MIN_DECISION)
        decision = None
    author = signer(first_word(last_line(A, "AUTHOR")) or "")
    if not author:
        bad.append("active note: last 'AUTHOR: <id>' line missing (the contract's author never signs)")
    runs = run_lines(A)
    # rev2 (code audit G2 fix 2): when the active note has a RUN PLAN, its PLAN / PASSMARK / PLANLOG lines join the
    # digest the active R-H00 and CODE SIGNs carry (runs=), so an unsigned plan line opens nothing; without a plan the
    # digest is the v5.1 one and existing signatures stay valid.
    rmd5 = runs_md5(runs, plan_lines(A))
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
        kinds = {}   # label -> {"check", "result"} over its counting SCORED lines (owner 2026-12-07 (a))
        for l in texts["theory"].splitlines():
            m = SCOREDLINE.match(l)
            if m and re.search(r"\|[ \t]*(held|missed)[ \t]*(?:\||\Z)", "|" + m.group(2)):
                scored[m.group(1)] = l
                kinds.setdefault(m.group(1), set()).add("check" if CHECKCELL.search("|" + m.group(2)) else "result")
            elif l.startswith("SCORED"):
                WARN.append("theory note: SCORED line without a '| held |' or '| missed |' cell does not count: %r" % l[:100])
        # v6 (owner 2026-11-30, "approval before the node"): a signed RUN PLAN in the active note
        #   PLAN: <label1> > <label2> > ...        and per label   PASSMARK: <label> | <literal text the run prints>
        # lets a planned label start when every earlier planned label has exit=0 in done.txt, printed its pass marker in
        # $SCRATCH/hn_logs/node/<label>.log and printed no stop marker; those earlier planned runs are scored after the plan.
        plan = [x.strip() for x in (last_line(A, "PLAN") or "").split(">") if x.strip()]
        marks = dict((m_.group(1), m_.group(2).strip()) for m_ in re.finditer(r"^PASSMARK:[ \t]*(\S+)[ \t]*\|[ \t]*(.+)$", A, re.M))
        # rev2 (G2 fixes 3-6): 'PLANLOG: <label> | <path> [<path> ...]' names further logs the run writes (under
        # $SCRATCH/hn_logs); every named log and node/<label>.log must exist and be newer than the start of the LAST
        # done.txt run of that label (which must be exit=0); the PASSMARK must equal a whole log line (stripped); stop
        # markers: INVESTIGATE, REPRO NOT OK, any case of FAIL/FAILS/FAILED/FAILURE, nan, inf, -inf, Infinity as words,
        # NONFINITE n>0.  The scoring exemption holds only for planned runs that ended within PLAN_WINDOW of now.
        plogs = {}
        for m_ in re.finditer(r"^PLANLOG:[ \t]*(\S+)[ \t]*\|[ \t]*(.+)$", A, re.M):
            plogs.setdefault(m_.group(1), []).extend(
                re.sub(r"\$\{SCRATCH\}|\$SCRATCH(?![A-Za-z0-9_])", SCRATCH, p) for p in m_.group(2).split())
        plan_ok = set()
        if label in plan:
            now = time.time()
            for prev in plan[:plan.index(label)]:
                why, logt = None, ""
                ld = last_done(prev, gid)
                if not ld:
                    why = "not finished"
                elif ld[0] != "exit=0" or ld[1] is None:
                    why = "last run %s" % ld[0]
                paths = [os.path.join(SCRATCH, "hn_logs/node", prev + ".log")] + plogs.get(prev, [])
                for p_ in paths if not why else []:
                    rp = os.path.realpath(p_)
                    if not rp.startswith(os.path.realpath(os.path.join(SCRATCH, "hn_logs")) + os.sep):
                        why = "log %s is not under $SCRATCH/hn_logs" % p_; break
                    try:
                        if os.path.getmtime(rp) < ld[1]:
                            why = "log %s is older than the last run's start" % p_; break
                        logt += io.open(rp, encoding="utf-8", errors="replace").read() + "\n"
                    except OSError:
                        why = "log %s missing" % p_; break
                mark = marks.get(prev)
                logt = run_output(logt)   # rev6: gate/runq echo lines are not the run's output
                if not why:
                    stop = STOPMARK.search(logt) or STOPMARK_I.search(logt)
                    if stop:
                        why = "stop marker: %r" % stop.group(0)
                    elif not mark or not any(l.strip() == mark.strip() for l in logt.splitlines()):
                        why = "pass marker missing (whole line)"
                if why:
                    bad.append("plan: %s may start only after %s's last run ended exit=0, printed its PASSMARK %r as a whole "
                               "line and no stop marker (%s)" % (label, prev, mark, why))
                elif ld[2] is not None and now - ld[2] <= PLAN_WINDOW:
                    plan_ok.add(prev)
        for l_ in mine_ran:
            if l_ not in scored and l_ not in plan_ok:
                bad.append("run %s of task %s is in done.txt but the theory note has no 'SCORED: %s | ...' line (R-H2b0)" % (l_, gid, l_))
        for l_ in sorted(scored):
            if l_ not in ran_any and l_ in rq_seen:   # item 6: only labels runq.log knows (CPU/login runs have none)
                bad.append("theory note scores %s, which runq.log knows but which never ran (a score without a run)" % l_)
        # owner rule (SWARM_SETUP §2b): every earlier run of this task has a row in knowledge/RUNS.md, written by the
        # knowledge admin as a column-0 table row  | <label> | <task ID> | <date> | <result path> | <one-line result> | ...
        rows = {}
        rtext, e = head_read(RUNSMD)   # rev6 (a): RUNS.md as committed at HEAD
        if mine_ran or rtext is not None:
            if e:
                if mine_ran:
                    bad.append("runs %s are in done.txt but %s: %s" % (",".join(mine_ran), RUNSMD, e))
            else:
                for l in rtext.splitlines():
                    m = RUNROW.match(l)
                    if m and m.group(2) == gid:
                        rows[m.group(1)] = l
        for l_ in mine_ran:
            if l_ in plan_ok:
                continue
            if l_ not in rows and not any(b_.startswith("runs ") for b_ in bad):
                bad.append("run %s of task %s is in done.txt but has no column-0 row '| %s | %s | ... |' in %s" % (l_, gid, l_, gid, RUNSMD))
        for l_ in sorted(rows):
            # contract G1 item 6: only a label runq.log knows and that never ran is "a log without a run"; CPU/login rows
            # (host cell, the 7th cell) and labels runq.log never saw (CPU, login, wrapper tests) are accepted.
            cells = rows[l_].split("|")
            host = cells[7] if len(cells) > 7 else ""
            if l_ not in ran_any and l_ in rq_seen and not CPUHOST.search(host):
                bad.append("%s has a row for %s (task %s), which runq.log knows but which never ran (a log without a run)" % (RUNSMD, l_, gid))
        # rev8 (owner 2026-12-01: the gate refuses a new run on a task unless each earlier run has an outcome fact in
        # knowledge, "yes"; "Everything new is a knowledge fact"): every earlier run of this task in done.txt (any exit but
        # 77; the same set as the SCORED and RUNS-row checks, planned runs inside their PLAN window excepted) is recorded
        # by knowledge as defined at knowledge_cites (a fact naming its label, or NOT-A-RESULT / NOT-NEW for it), at HEAD.
        # owner 2026-12-07, option (a): a run whose counting SCORED lines all carry the cell `check` measured nothing
        # and owes no fact; a run with any result line (a line without the cell) owes one.
        owe_k = [l_ for l_ in mine_ran if l_ not in plan_ok and kinds.get(l_) != {"check"}]
        if owe_k:
            krec, ke = knowledge_record()
            if ke:
                bad.append("runs %s are in done.txt but the knowledge record could not be read: %s" % (",".join(owe_k), ke))
            else:
                for l_ in owe_k:
                    if not knowledge_cites(krec, l_):
                        bad.append("run %s of task %s is in done.txt but no knowledge fact names it and no column-0 "
                                   "'NOT-A-RESULT: %s | <reason>' or 'NOT-NEW: %s | <reason>' line answers it (owner "
                                   "2026-12-01, 2026-12-07: every result is a knowledge fact)" % (l_, gid, l_, l_))
        if run_lines(texts["code"]) != runs:
            bad.append("the code note's RUN lines differ from the active note's (the code auditor approves every command)")
        # ---- bench tree, bound by the code auditor
        tree = (last_line(texts["code"], "BENCH_TREE") or "").strip()
        if not re.match(r"[0-9a-f]{40}\Z", tree):
            return bad + ["code note: last 'BENCH_TREE: <40-hex tree>' line missing or bad"]
        bb, bench_files = bench_state(tree)
        # rev3 (code audit G2 rev2, fix 1 by declaration): the code note's last column-0 'USES: <bench files>' line is the
        # set the CODE SIGN binds (uses=<md5 of the sorted set>).  With USES: the declared files must equal the signed
        # tree's blobs at HEAD, every bench file the literal walk finds (entry, literal names, imports, -m, RUN-line
        # VAR=benchfile and argument words) must be declared, and other bench files may move.  Without USES the whole
        # bench tree is bound (v5.1).  Uncommitted or extra bench files refuse either way (bench_state).
        tb = [x for x in bb if x.startswith("bench tree at HEAD is ")]
        bb = [x for x in bb if x not in tb]
        uses_v = last_line(texts["code"], "USES")
        # rev4 (G2 rev3 H3-H5): a bench subdirectory (other than __pycache__) makes the walk unreliable (modules reached
        # by basename through sys.path or cd), so it binds the whole tree; a file in a subdirectory named like a
        # machinery file refuses outright.
        subdirs, mach_like = [], []
        for root_, dirs_, fs_ in os.walk(os.path.join(REPO, BENCH)):
            dirs_[:] = [d for d in dirs_ if d != "__pycache__"]
            rel_ = os.path.relpath(root_, os.path.join(REPO, BENCH))
            if rel_ != ".":
                subdirs.append(rel_)
                mach_like += [rel_ + "/" + f for f in fs_ if f in MACH_BENCH]
        if mach_like:
            bb.append("bench subdirectory files named like machinery files: %s" % ",".join(sorted(mach_like))[:200])
        if uses_v is not None and subdirs:
            WARN.append("bench has subdirectories (%s): USES is ignored and the whole bench tree is bound" % ",".join(sorted(subdirs))[:120])
            uses_v = None
        if uses_v is None:
            bb += tb
        else:
            rc_, head_tree = git("rev-parse", "--verify", "-q", "HEAD:" + BENCH)
            signed_b, head_b = tree_blobs(tree), tree_blobs(head_tree.strip())
            declared = set(w.strip(",;") for w in uses_v.split() if w.strip(",;"))
            uses_md5 = hashlib.md5("\n".join(sorted(declared)).encode("utf-8")).hexdigest()
            badp = sorted(f for f in declared if not re.match(r"[A-Za-z0-9_][\w.-]*(?:/[A-Za-z0-9_][\w.-]*)*\Z", f)
                          or os.path.islink(os.path.join(REPO, BENCH, f)) or os.path.basename(f) in MACH_BENCH
                          or f not in head_b)
            if badp:
                bb.append("code note USES: %s are not plain, committed, non-machinery bench files" % ",".join(badp)[:200])
            if not signed_b:
                bb.append("code note BENCH_TREE %s is unknown to git" % tree[:12])
            txt = bench_names()
            for l_, c_ in runs:
                try:
                    argv_ = strip_env(parse_cmd(c_))
                except ValueError as e_:
                    bb.append("RUN %s: %s" % (l_, e_)); continue
                ent = entry_of(argv_)
                if not ent or ent not in declared:
                    bb.append("RUN %s: entry %r is not in the code note's USES line" % (l_, ent))
                found = used_files(ent, txt) if ent else set()
                for w in argv_:
                    found |= set(n for n in txt if re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(n), w))
                und = sorted(f for f in found - declared if os.path.basename(f) not in MACH_BENCH)
                if und:
                    bb.append("RUN %s: used file not declared in USES: %s" % (l_, ",".join(und)[:200]))
            # rev4 (G2 rev3 H2): repro_ok.sh and check_repro.sh are bound to the signed tree as well as to HEAD
            changed = sorted(f for f in declared | {"repro_ok.sh", "check_repro.sh"} if signed_b and signed_b.get(f) != head_b.get(f))
            if changed:
                bb.append("USES files changed since the code audit (signed tree %s): %s" % (tree[:12], ",".join(changed)[:200]))
            elif tb:
                WARN.append("bench tree moved since the code audit; none of the %d USES files changed" % len(declared))
            for f in sorted(declared):
                lit = sorted(x for x in string_literal_names(txt.get(f, ""), txt) - declared if os.path.basename(x) not in MACH_BENCH)
                if lit:
                    WARN.append("USES file %s names bench files in string literals that USES does not list: %s" % (f, ",".join(lit)[:150]))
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
    atext, e = head_read(AUDITORS)   # rev6 (a)
    if e:
        return bad + ["auditor list: " + e]
    aud = json.loads(atext)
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
    def act_ok(by_):
        return by_ in allowed.get("active", set()) and not (author and name_of(by_) == name_of(author))
    # rev4: the roles carried = those of CARRIED lines (current md5) followed by an active SIGN on the current md5
    carried_roles = set()
    for i_, rl in carried_lines:
        if any(j_ > i_ and m5 == cmd5 and act_ok(by_) and cr == frozenset(rl) for j_, m5, by_, cr in active_bound):
            carried_roles |= rl
        else:
            WARN.append("active note: CARRIED line %d has no later active SIGN on the current md5 with carried=%s; it carries "
                        "nothing" % (i_ + 1, ",".join(sorted(rl))))
    def carried_ok(md5_, role_):
        """rev3/rev4: an earlier-version signature of role_ on md5_ carries (see the contract block above)"""
        return (role_ != "active" and md5_ in versions and role_ in carried_roles and
                any(m5 == md5_ and act_ok(by_) for _, m5, by_, _cr in active_bound))
    if author and name_of(author) in seen_ids:
        bad.append("author %r is listed in AUDITORS.json (the author never signs)" % author)
    rtext_, e = head_read(RUBRIC)   # rev6 (a)
    if e:
        return bad + ["rubric: " + e]
    rubric_ids = set(re.findall(r"\bR-[HS][0-9][0-9A-Za-z]*\+?", rtext_))   # G1 code audit F1: 'R-H0b+' is an item
    # ---- per note: SIGN lines, quotes, decision, items, length
    role_names, bodies = {}, {}
    for role in roles:
        t = texts[role]; tag = role + " note"
        lines = t.splitlines()
        # rev6 (c): a malformed or indented SIGN line is superseded (ignored, warning) when a LATER well-formed column-0
        # SIGN of this gate and role has the same rule= (read loosely from the malformed line); otherwise it could be the
        # latest binding line for its rule and refuses.
        odd = []
        for i_, l in enumerate(lines):
            if l.lstrip().startswith("SIGN") and not SIGN4.match(l):
                rm = re.search(r"\brule=(\S+)", l)
                later = rm and any(SIGN4.match(x) and SIGN4.match(x).group(1) == gid and SIGN4.match(x).group(2) == role
                                   and SIGN4.match(x).group(3) == rm.group(1) for x in lines[i_ + 1:])
                if later:
                    WARN.append("%s: malformed SIGN line %d superseded by a later SIGN for rule=%s (ignored)" % (tag, i_ + 1, rm.group(1)))
                else:
                    odd.append(l)
        if odd:
            bad.append("%s: malformed or indented SIGN line %r (column 0 only; not superseded by a later SIGN of its rule)" % (tag, odd[0][:120])); continue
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
            if s_[5] not in accepted and not carried_ok(s_[5], role):
                bad.append("%s: SIGN for %s has contract_md5 %s, contract is %s now and no CARRIED line carries the %s role's "
                           "signature from that committed, active-bound version (re-audit needed)" % (tag, item, s_[5], cmd5, role))
            if role == "code" and s_[6] != tree:
                bad.append("%s: SIGN for CODE must carry bench_tree=%s (the BENCH_TREE line)" % (tag, tree))
            if role == "code" and uses_md5 and s_[8] != uses_md5:
                bad.append("%s: SIGN for CODE must carry uses=%s (md5 of the code note's sorted USES set; re-sign after any USES change)" % (tag, uses_md5))
            # runs= binds the RUN lines; at task start (v5.1) a note with no RUN lines needs no runs= field
            if (role, item) in (("active", "R-H00"), ("code", "CODE")) and s_[7] != rmd5 and not (task and not runs and s_[7] is None):
                bad.append("%s: SIGN for %s must carry runs=%s (md5 of the active note's RUN lines; re-sign after any RUN change)"
                           % (tag, item, rmd5))
            if not by or any(b in by for b in BAD_NAME) or (author and name_of(by) == name_of(author)) or by not in allowed.get(role, set()):
                bad.append("%s: signer %r is not an allowed %s auditor (AUDITORS.json; never the author or main agent)" % (tag, s_[4], role)); continue
            names.add(name_of(by))
            ids = [x for x in s_[10].split(",") if x]
            rest = norm(" ".join(l for l in lines if not SIGN4.match(l)))
            miss = [x for x in ids if not item_ok(x, rubric_ids, rest)]
            if not ids or miss:
                bad.append("%s: SIGN %s items=%s must list >= 1 rubric id of AUDIT_RUBRIC.md, each discussed in the note (bad: %s)"
                           % (tag, item, s_[10], ",".join(miss) or "none"))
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
        # (or the file is not committed) the note is refused, except rev7: a file once committed and since removed, when a
        # later quote of the note counts.  At least one counted quote per note.
        # rev6 (c): only the LATEST column-0 QUOTE line per quoted file binds; an earlier QUOTE of the same file is superseded
        # (checked for a warning only, never refuses).
        keep = []
        for qi_, (qf, qt) in enumerate(quotes):
            if any(qf2 == qf for qf2, _ in quotes[qi_ + 1:]):
                WARN.append("%s: earlier QUOTE of %s superseded by a later QUOTE of the same file (not checked)" % (tag, qf[:80]))
            else:
                keep.append((qf, qt))
        quotes = keep
        counted, last_counted = 0, -1
        gone = []      # rev7 (2026-12-14): (quote index, file) of quotes whose file is no longer committed at HEAD
        for qi_, (qf, qt) in enumerate(quotes):
            inset = (qf == contract and role == "active") or any(re.match("(?:%s)\\Z" % a, qf) for a in ALLOWED_Q[role])
            if not inset:
                WARN.append("%s: quote of %s ignored (outside the repo or the %s role's set)" % (tag, qf[:80], role)); continue
            qtext, e = head_read(qf)   # rev6 (a): the quoted file as committed at HEAD
            if e:
                if "not committed at HEAD" in e and git("--literal-pathspecs", "rev-list", "-1", "HEAD", "--", qf)[1].strip():   # removed, not never committed (review K11)
                    gone.append((qi_, qf, e)); continue
                bad.append("%s: quote file %r: %s" % (tag, qf, e)); continue
            if len(qt) < MIN_QUOTE or qt not in norm(qtext):
                bad.append("%s: quoted text (>= %d chars) not found in %s" % (tag, MIN_QUOTE, qf)); continue
            counted += 1
            last_counted = qi_
        # rev7: a quote of a file since moved or merged (no longer committed) is superseded when a LATER quote of the same
        # note counts (the signer re-checked against the current files; append-only notes cannot relabel the old line)
        for qi_, qf, e in gone:
            if counted and last_counted > qi_:
                WARN.append("%s: quote of %s (no longer committed) superseded by a later counted quote" % (tag, qf[:80]))
            else:
                bad.append("%s: quote file %r: %s" % (tag, qf, e))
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
    pt = pipeline_task(gid, label)
    if pt is not None:
        return pipeline_check(pt, label, argv)
    return check(gid, label, argv)


def pipeline_task(gid, label):
    """A swarm pipeline task (record with md5 and a signed run spec for LABEL) is gated by its record, not by legacy
    notes (2026-12-14: e6s_ce, whose signed command calls runq.sh, was refused for a missing legacy active note).
    None for every legacy gate, which keeps the checks below unchanged."""
    if not re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", gid or ""):
        return None
    sw = os.environ.get("SWARM_SW") or os.path.join(SCRATCH, "hn_logs/swarm")
    try:
        t = json.load(open(os.path.join(sw, "tasks", gid + ".json")))
    except (OSError, ValueError):
        return None
    if not t.get("md5") or label not in (t.get("run_specs") or {}) or label not in (t.get("plan") or []):
        return None
    return t


def pipeline_check(t, label, argv):
    """Open only if the pipeline's run gate passes, the label has no real exit yet, and LABEL ARGV is exactly what the
    signed command hands to runq.sh ($SCRATCH read as the fixed SCRATCH)."""
    os.environ.setdefault("SWARM_REPO", REPO)
    sys.path.insert(0, os.path.join(REPO, "bs_optimizer/node/swarm"))
    import pipeline as P
    probs = list(P.run_gate(t, label))
    try:
        done = open(os.path.join(SCRATCH, "hn_logs/node/done.txt")).read()
    except OSError:
        done = ""
    if re.search(r"^%s exit=(?!77 )" % re.escape(label), done, re.M):
        probs.append("run %s already has an exit line in done.txt" % label)
    toks = [x.replace("${SCRATCH}", SCRATCH).replace("$SCRATCH", SCRATCH) for x in shlex.split(t["run_specs"][label]["command"])]
    i = [k for k, x in enumerate(toks) if x == "runq.sh" or x.endswith("/runq.sh")]
    if len(i) != 1:
        probs.append("signed command of %s does not call runq.sh exactly once" % label)
    elif [x for x in toks[:i[0]] if not re.match(r"^(GATE|RUNQ_LOCK)=[A-Za-z0-9._/-]*$", x)]:
        # rev9 (BENCH.f3 a): runq.sh starts its child under env -i, so any other word before it is lost to the run
        probs.append("signed command of %s puts %r before runq.sh; only GATE=... or RUNQ_LOCK=... may come first (runq.sh "
                     "clears the environment)" % (label, [x for x in toks[:i[0]] if not re.match(r"^(GATE|RUNQ_LOCK)=", x)]))
    elif toks[i[0] + 1:] != [label] + list(argv):
        probs.append("command differs from the signed run spec: signed %r, got %r" % (toks[i[0] + 1:], [label] + list(argv)))
    return probs or "pipeline task %s md5 %s run %s" % (t["id"], t["md5"][:8], label)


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
