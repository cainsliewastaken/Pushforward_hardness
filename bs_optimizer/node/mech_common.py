#!/usr/bin/env python3
"""Shared helpers for the mechanical-line scripts (CHARTER appendix "Mechanical lines by script", owner 2026-11-30:
scripts may write RUNS rows, SCORED missed + MISS-ROUTED only for runs that produced no result, and SCORED from PREDICT
ranges; every line's last cell starts with "auto:").  Python 3.6.  The scripts append only with --apply, under flock.
Code audit fixes (MECH_code.md): exit=\\d+ only (3); "no result" = no output at all (2); label/ID validation and
confined paths (8); missing inputs exit non-zero (9); flock + re-read on append (10); GPU in the host cell (should).
"""
import fcntl, io, os, re, subprocess, sys, time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # <repo>/bs_optimizer/node/
BSO = os.path.join(REPO, "bs_optimizer")
SCRATCH = os.environ.get("SCRATCH") or "/pscratch/sd/c/cainslie"
HNLOGS = os.path.join(SCRATCH, "hn_logs")
NODE = os.path.join(HNLOGS, "node")
DONE = os.path.join(NODE, "done.txt")
NOTES = os.path.join(BSO, "active", "gates", "notes")
RUNSMD = os.path.join(BSO, "knowledge", "RUNS.md")
# test overrides (copies only; MECH_HNLOGS widens the confinement root to the test fixture)
DONE = os.environ.get("MECH_DONE", DONE); NODE = os.environ.get("MECH_NODE", NODE)
NOTES = os.environ.get("MECH_NOTES", NOTES); RUNSMD = os.environ.get("MECH_RUNS", RUNSMD)
HNLOGS = os.environ.get("MECH_HNLOGS", HNLOGS)
LOCKS = os.environ.get("MECH_LOCKS") or os.path.join(NODE, "locks")

# the gate's own patterns (bench/gate_check.py RUNROW, SCOREDLINE; gate ids; labels as RUNROW reads them)
RUNROW = re.compile(r"\|[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|[ \t]*([A-Za-z0-9][A-Za-z0-9_-]*)[ \t]*\|[^|]*\|[^|]*\|[ \t]*\S[^|]*\|.*\Z")
SCOREDLINE = re.compile(r"SCORED[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[^|\n]*\|(.*)\Z")
# kind cell (owner, 2026-12-07, option (a)): a whole cell `check` marks a run that measured nothing (smoke, check,
# crash, no output); a line without it is a result. Only result runs owe a knowledge fact (gate rev8, debt_extra B1).
CHECKCELL = re.compile(r"\|[ \t]*check[ \t]*(?:\||\Z)")
LABEL_OK = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}\Z")
GID_OK = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z")
RESULT = re.compile(r"\bEND\b|\bALLDONE\b|\bDONE\b|end/floor|SWEEPM OK|SUMMARY|\bRESULT\b", re.I)
# wrapper / gate / provenance lines that are not output of the run itself (fix 2: anything else counts as output)
BOILER = re.compile(r"^\s*$|^\s*warn:|^GATE (?:OK|REFUSED)|^\s+- |^REPRO |^STOP|^ABORT|^runq:|^host |^gpu |^image |"
                    r"^check_repro|^node lane|^Traceback|^\s+File \"|^\s+\S.*Error|^\S*Error:|^Killed|^Terminated|"
                    r"^srun: |^slurmstepd: |^timeout: |^shifter: ")


def die(msg):
    sys.stderr.write("MECH ERROR: %s\n" % msg)
    sys.exit(2)


def read(p, must=False):
    try:
        with io.open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError as e:
        if must:
            die("cannot read %s (%s)" % (p, e))
        return ""


def confined(p):
    """realpath of p if it lies under $SCRATCH/hn_logs or the repo, else None (fix 8: no traversal)"""
    rp = os.path.realpath(p)
    for base in (HNLOGS, REPO):
        b = os.path.realpath(base)
        if rp == b or rp.startswith(b + os.sep):
            return rp
    return None


def iso_ts(s):
    try:
        import datetime
        return datetime.datetime.strptime(re.sub(r"([+-]\d\d):(\d\d)\Z", r"\1\2", s), "%Y-%m-%dT%H:%M:%S%z").timestamp()
    except (ValueError, TypeError):
        return None


def done_runs():
    """[(label, exit, start, end, gate, host, line_no)] for done.txt lines 'LABEL exit=<digits>' with exit != 77 and a
    valid gate= tag, as the gate reads runs (fix 3: SKIP/FAIL lines never ran).  Exits non-zero if done.txt is missing."""
    out = []
    for i, l in enumerate(read(DONE, must=True).splitlines(), 1):
        w = l.split()
        if len(w) < 2 or not re.match(r"exit=\d+\Z", w[1]) or w[1] == "exit=77":
            continue
        kv = dict(x.split("=", 1) for x in w[2:] if "=" in x)
        g = kv.get("gate", "")
        if not GID_OK.match(g) or not LABEL_OK.match(w[0]):
            continue
        st = w[2] if len(w) > 2 and "=" not in w[2] else ""
        en = w[3] if len(w) > 3 and "=" not in w[3] else ""
        host = kv.get("host") or ("lane %s" % kv["lane"] if "lane" in kv else "")
        if kv.get("gpu"):
            host += " gpu %s" % kv["gpu"]
        out.append((w[0], w[1][5:], st, en, g, host, i))
    return out


def last_run_per_label():
    d = {}
    for r in done_runs():
        d[(r[0], r[4])] = r
    return d


def runs_of(label, gid):
    """distinct runs of a label (re-audit fix 1): done.txt lines whose starts lie within 10 s are one run (runq.sh and
    the wrapper each write a line, with different time zones).  Returns [(start_epoch, record)] oldest first."""
    out = []
    for r in done_runs():
        if r[0] != label or r[4] != gid:
            continue
        t = iso_ts(r[2])
        if t is None:
            out.append((None, r)); continue
        if out and out[-1][0] is not None and abs(out[-1][0] - t) <= 10:
            out[-1] = (out[-1][0], r)
        else:
            out.append((t, r))
    return out


def earlier_unscored(label, gid):
    """True if the label has an earlier run (before its last) and no counting SCORED line: that earlier run may have
    produced results the gate would then count as scored by an auto line (re-audit fix 1).  Its old log may have been
    overwritten, so its output cannot be checked here: refuse and leave the label to the theory admin."""
    return len(runs_of(label, gid)) > 1 and label not in scored(gid)


def run_log(label):
    if not LABEL_OK.match(label):
        return ""
    p = confined(os.path.join(NODE, label + ".log"))
    return p if p and os.path.exists(p) else ""


def gpu_of(label):
    """the GPU a run used, from its node log ('gpu <name>, <uuid>' or 'node lane L gpu GPU-...'), else ''"""
    t = read(run_log(label))
    m = re.search(r"(GPU-[0-9a-f-]{8,})", t) or re.search(r"^gpu (\S[^,\n]*)", t, re.M)
    return m.group(1) if m else ""


def out_paths(gid, label):
    """(paths, unknown) the run's RUN line declares as outputs (delta fixes N1, N2).  Only VAR=value words whose value is
    path-like (contains '/' or starts with $SCRATCH) count; bare values (ARMSET=gap, YSEEDS=5) are not paths.  An
    absolute value (after $SCRATCH expansion) must lie under $SCRATCH/hn_logs or the repo, else it is 'unknown' (N1: the
    run cannot be checked, so it is never 'no output'); a relative value is resolved against bs_optimizer/bench, never the
    caller's cwd.  No parent folder is ever walked (N2): a declared path that does not exist simply holds no output."""
    paths, unknown = [], []
    if not GID_OK.match(gid or ""):
        return paths, ["bad gate id"]
    A = read(os.path.join(NOTES, gid + "_active.md"))
    for l in A.splitlines():
        m = re.match(r"RUN[ \t]*:[ \t]*(\S+)[ \t]*\|(.*)$", l)
        if not m or m.group(1) != label:
            continue
        for v in re.findall(r"\b[A-Z][A-Z0-9_]*=(\S+)", m.group(2)):
            if "/" not in v and not v.startswith("$"):
                continue
            v = v.replace("${SCRATCH}", SCRATCH).replace("$SCRATCH", SCRATCH)
            if "$" in v:
                unknown.append(v); continue
            if not os.path.isabs(v):
                v = os.path.join(BSO, "bench", v)
            c = confined(v)
            if c is None:
                unknown.append(v); continue
            if c in (os.path.realpath(HNLOGS), os.path.realpath(REPO), os.path.realpath(os.path.join(BSO, "bench"))):
                unknown.append(v + " (a root folder, too broad to read)"); continue
            paths.append(c)
    return sorted(set(paths)), unknown


def outcome(label, exitc, gid=None, start=None):
    """(has_output: bool, one-line text).  Fix 2: any RESULT line, or any non-boilerplate line in node/<label>.log, or
    any file other than provenance*.txt newer than the run's start in the outputs its RUN line declares (out_paths), counts as output,
    whatever the exit code.  Only a run with none of these produced 'no output at all'."""
    p = run_log(label)
    lines = read(p).splitlines()
    res = [l.strip() for l in lines if RESULT.search(l) and not BOILER.match(l)]
    other = [l.strip() for l in lines if not BOILER.match(l)]
    t0 = iso_ts(start) if start else None
    files = []
    paths, unknown = out_paths(gid, label) if gid else ([], [])
    for d in paths:
        walk = [(os.path.dirname(d), [], [os.path.basename(d)])] if os.path.isfile(d) else (os.walk(d) if os.path.isdir(d) else [])
        for root, _, fs in walk:
            for f in fs:
                fp = os.path.join(root, f)
                if f.startswith("provenance"):
                    continue
                try:
                    if t0 is None or os.path.getmtime(fp) >= t0:
                        files.append(fp)
                except OSError:
                    pass
    if unknown:   # N1: a declared output that cannot be checked blocks "no output"
        return True, "output unknown: declared path(s) outside $SCRATCH/hn_logs and the repo: %s" % ", ".join(unknown)[:160]
    if res:
        return True, res[-1][:200]
    if other:
        return True, "output (no result marker): %s" % other[-1][:160]
    if files:
        return True, "output files in %s" % os.path.dirname(files[0])
    if exitc == "143":
        return False, "stopped (exit 143) before any output"
    first = next((l.strip() for l in lines if re.match(r"STOP|ABORT|REPRO NOT OK|REPRO FAIL|GATE REFUSED|Traceback|\S*Error:", l)), "")
    if first:
        return False, "no output: %s" % first[:160]
    return False, "exit=%s with no output%s" % (exitc, "" if p else " (no node log)")


def runs_rows():
    s = set()
    for l in read(RUNSMD, must=True).splitlines():
        m = RUNROW.match(l)
        if m:
            s.add((m.group(1), m.group(2)))
    return s


def scored(gid):
    s = set()
    for l in read(os.path.join(NOTES, gid + "_theory.md"), must=True).splitlines():
        m = SCOREDLINE.match(l)
        if m and re.search(r"\|[ \t]*(held|missed)[ \t]*(?:\||\Z)", "|" + m.group(2)):
            s.add(m.group(1))
    return s


def locked_append(path, compute, tries=6, blank=True):
    """Append compute(current_text) lines under a per-file flock (fix 10).  Masters' forks do not take the lock, so the
    text is re-read under the lock and the append retried if it changed since compute() saw it."""
    os.makedirs(LOCKS, exist_ok=True)
    rel = os.path.relpath(os.path.realpath(path), os.path.realpath(REPO))
    lk = os.path.join(LOCKS, re.sub(r"[^A-Za-z0-9_.-]", "_", rel) + ".lock")
    for _ in range(tries):
        before = read(path, must=True)
        lines = compute(before)
        if not lines:
            return 0
        with open(lk, "a") as fl:
            fcntl.flock(fl, fcntl.LOCK_EX)
            now = read(path, must=True)
            if now == before:
                with open(path, "a") as f:
                    f.write(("\n" if now and not now.endswith("\n") else "") + ("\n" if blank else "") + "".join(l + "\n" for l in lines))
                    f.flush(); os.fsync(f.fileno())
                return len(lines)
        time.sleep(0.5)
    raise RuntimeError("%s kept changing during %d tries; nothing appended" % (path, tries))


def committed_time(rel_note, line):
    """epoch of the first commit that added this exact line to the note, or None (fix 6)"""
    try:
        out = subprocess.run(["git", "-C", REPO, "log", "--reverse", "--format=%ct", "-S", line, "--", rel_note],
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True).stdout.split()
        return float(out[0]) if out else None
    except (OSError, ValueError):
        return None
