"""Shared paths and helpers for the swarm code (SPEC_r2 §2, SPEC_r3).  No model anywhere in this package.

State lives in SW = $SWARM_SW or $SCRATCH/hn_logs/swarm.  The repo is $SWARM_REPO or ~/Pushforward_hardness.
Test hooks (clones only): SWARM_SW, SWARM_REPO, SWARM_CLAUDE (claude binary), SWARM_PROJECTS (~/.claude/projects),
SWARM_NOW (fixed epoch seconds), SWARM_HOST (hostname).
Loud failure (r1 §2): non-zero exit, a line in SW/alarms.log, 'DEBT coordinator: MACH-<component>' in SW/debt_mach.txt,
and an owner-queue item (SW/owner/QUEUE.jsonl).
"""
import fcntl
import hashlib
import io
import json
import os
import socket
import subprocess
import sys
import time

ROLES = ("coordinator", "theory", "knowledge", "closed", "active", "code")
SCRATCH = os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie")


def sw():
    return os.environ.get("SWARM_SW") or os.path.join(SCRATCH, "hn_logs/swarm")


def repo():
    return os.environ.get("SWARM_REPO") or os.path.expanduser("~/Pushforward_hardness")


def bso():
    return os.path.join(repo(), "bs_optimizer")


def held():
    return os.environ.get("SWARM_HELD") or os.path.join(SCRATCH, "hn_logs/held")


def projects():
    return os.environ.get("SWARM_PROJECTS") or os.path.expanduser("~/.claude/projects")


def claude_bin():
    return os.environ.get("SWARM_CLAUDE") or "claude"


def host():
    return os.environ.get("SWARM_HOST") or socket.gethostname().split(".")[0]


def now():
    v = os.environ.get("SWARM_NOW")
    return float(v) if v else time.time()


def iso(t=None):
    return time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(now() if t is None else t))


DESIGN_FILE = "bs_optimizer/DESIGN_LEDGER.md"      # the design ledger (owner 2026-12-14): rows '| DS-<n> | ...'
DESIGN_ID = __import__("re").compile(r"\bDS-\d+\b")
DEPTH_MAX = 2                               # a why-task more than 2 levels below its design task is parked


def design_ids():
    """The ids of the design ledger's rows ('| DS-<n> |' at a line start)."""
    import re as _re
    try:
        txt = open(os.path.join(repo(), DESIGN_FILE), encoding="utf-8").read()
    except OSError:
        return set()
    return set(_re.findall(r"^\|\s*(DS-\d+)\s*\|", txt, _re.M))


def p(*parts):
    return os.path.join(sw(), *parts)


def banned_experts():
    """Expert sessions the owner banned (SW/experts_banned.json).  Owner 2026-12-13: "We need fresh experts. NEVER use
    the old ones".  A banned session is never forked, resumed or updated."""
    b = read_json(p("experts_banned.json"), {}) or {}
    return set(b.get("sessions") or [])


def ensure_dirs():
    for r in ROLES:
        for s in ("pending", "running", "done", "failed", "held"):
            os.makedirs(p("queue", r, s), exist_ok=True)
    for d in ("out", "locks", "tasks", "owner", "quarantine", "batches"):
        os.makedirs(p(d), exist_ok=True)


def read_json(path, default=None):
    try:
        with io.open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(path, obj):
    """Atomic write (tmp + rename).  Refuses non-finite numbers (never rewritten silently)."""
    d = os.path.dirname(path)
    os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, ".%s.%d.tmp" % (os.path.basename(path), os.getpid()))
    with io.open(tmp, "w", encoding="utf-8") as f:
        f.write(json.dumps(obj, indent=1, sort_keys=True, allow_nan=False) + "\n")
    os.replace(tmp, path)


def append_jsonl(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    line = json.dumps(obj, sort_keys=True, allow_nan=False) + "\n"
    with io.open(path, "a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(line)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)


def read_jsonl(path):
    out = []
    try:
        with io.open(path, encoding="utf-8") as f:
            for l in f:
                l = l.strip()
                if l:
                    try:
                        out.append(json.loads(l))
                    except ValueError:
                        out.append({"_bad": l})
    except OSError:
        pass
    return out


# 2026-12-14 (owner: the swarm is semi-autonomous; the owner answers only what costs compute or sets the project's
# direction, and is often asleep): the queue had 6126 open items and 1 closed, so real requests were lost.
# OWNER kinds are shown to the owner in full; INFO kinds are counted only and close after INFO_TTL; everything else is
# the coordinator's list (the coordinator chat and its sweeps), shown newest first and capped.
OWNER_KINDS = ("yes_needed", "usage_limit", "experts", "gpu_node_unset", "owner_decision")
INFO_KINDS = ("d28", "d28b", "noticed", "expert_made", "gpu_moved", "short_elsewhere", "gpu_full", "calib", "calib_pass",
              "recalib", "hooks_blind", "expert_rebuild")
INFO_TTL = 12 * 3600


class _QLock(object):
    """The queue file is appended by owner_item and rewritten by close_items, from several processes."""
    def __enter__(self):
        os.makedirs(p("owner"), exist_ok=True)
        self.f = open(p("owner", "QUEUE.lock"), "a")
        fcntl.flock(self.f, fcntl.LOCK_EX)
        return self

    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def close_items(pred, why, prompt=None, by="code"):
    """Close every open queue item for which pred(item) is true; returns how many.  One rewrite of the file."""
    with _QLock():
        return _close_items(pred, why, prompt, by)


def _close_items(pred, why, prompt=None, by="code"):
    q = p("owner", "QUEUE.jsonl")
    L = read_jsonl(q)
    n = 0
    for it in L:
        if not it.get("closed") and pred(it):
            it["closed"] = {"time": now(), "answer": why, "prompt": prompt, "by": by}
            n += 1
    if n:
        tmp = q + ".tmp"
        with io.open(tmp, "w", encoding="utf-8") as f:
            for it in L:
                f.write(json.dumps(it, sort_keys=True) + "\n")
        os.replace(tmp, q)
    return n


def owner_item(kind, text, ref=None):
    """Append an open owner-queue item (G5).  The queue is code-written; the owner-turn hook prints open items."""
    q = p("owner", "QUEUE.jsonl")
    with _QLock():
        items = read_jsonl(q)
        key = "%s|%s" % (kind, ref or text)
        for it in items:
            if it.get("key") == key and not it.get("closed"):
                return it
        it = {"n": len(items) + 1, "key": key, "kind": kind, "text": text, "time": now(), "closed": None}
        append_jsonl(q, it)
    return it


def alarm(component, msg, log=""):
    """Loud failure: alarms.log, a MACH debt line, an owner-queue item.  Caller exits non-zero."""
    line = "%s %s %s %s" % (iso(), host(), component, msg)
    os.makedirs(sw(), exist_ok=True)
    with io.open(p("alarms.log"), "a", encoding="utf-8") as f:
        f.write(line + "\n")
    with io.open(p("debt_mach.txt"), "a", encoding="utf-8") as f:
        f.write("DEBT coordinator: MACH-%s | %s | %s\n" % (component, msg.replace("\n", " ")[:300], log or p("alarms.log")))
    owner_item("alarm", "ALARM %s: %s" % (component, msg[:200]))
    print("ALARM " + line, file=sys.stderr)


def git(*args, cwd=None, check=True):
    r = subprocess.run(["git"] + list(args), cwd=cwd or repo(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and r.returncode:
        raise RuntimeError("git %s: %s" % (" ".join(args), r.stderr.decode(errors="replace").strip()))
    return r.stdout.decode(errors="replace")


def head():
    return git("rev-parse", "--short", "HEAD").strip()


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 16), b""):
            h.update(b)
    return h.hexdigest()


def proc_start(pid):
    """Start time of a pid (field 22 of /proc/<pid>/stat), or None if gone."""
    try:
        with open("/proc/%d/stat" % int(pid)) as f:
            s = f.read()
        return int(s[s.rindex(")") + 2:].split()[19])
    except (OSError, ValueError):
        return None


def alive(rec):
    """A {host,pid,start_time} record is alive iff same host, the pid exists, and its start time matches."""
    if not rec:
        return False
    if rec.get("host") != host():
        return True  # cannot check another host: treated as alive (never steal)
    st = proc_start(rec.get("pid", -1))
    return st is not None and st == rec.get("start_time")


def me():
    return {"host": host(), "pid": os.getpid(), "start_time": proc_start(os.getpid())}


LIMITS_DEFAULT = {
    "CYCLE_S": 30,
    "DEBT_LIMIT": 71,
    "BATCH_MAX": 10,
    "BATCH_WAIT_CYCLES": 2,
    "RETRIES_ERROR": 2,          # QN4 default
    "RETRIES_BAD_FORM": 1,
    "OWNER_QUESTION_AGE_H": 24,  # QN4 default
    "USAGE_LIMIT_PATTERNS": ["usage limit", "rate limit", "out of usage credits", "credit", "overage"],
    "USAGE_LIMIT_EXITS": [],
    "TIMEOUT_S": {"default": 7200, "update": 1800, "index_row": 900, "propose_next": 1800},
    "BIG_RUN_MIN": 5,
    "GPU_FULL_WAIT_MIN": 30,
}


def limits():
    d = dict(LIMITS_DEFAULT)
    d.update(read_json(p("limits.json"), {}) or {})
    return d


def notify(text):
    """QN3 default (owner-queue line + a notification): the notification hook point.  No push channel exists that code
    can call without the owner (Claude's push notifications are a tool of a chat session, not a command), so this is
    off by default.  SW/notify.json {"enabled": true, "command": ["<prog>", "<arg>", ...]} runs the command with the
    text appended as the last argument (20 s timeout); a failure is alarmed and never blocks the run.
    Returns "off", "sent" or "failed"."""
    cfg = read_json(p("notify.json"), {}) or {}
    if not cfg.get("enabled") or not cfg.get("command"):
        return "off"
    try:
        r = subprocess.run(list(cfg["command"]) + [text], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
        if r.returncode == 0:
            append_jsonl(p("notify.log.jsonl"), {"time": now(), "text": text, "state": "sent"})
            return "sent"
        why = "exit %d: %s" % (r.returncode, r.stderr.decode(errors="replace")[-160:])
    except (OSError, subprocess.TimeoutExpired, TypeError) as e:
        why = repr(e)
    append_jsonl(p("notify.log.jsonl"), {"time": now(), "text": text, "state": "failed", "why": why})
    alarm("notify", "notification failed (%s): %s" % (why, text[:120]))
    return "failed"


def hook_seen(kind, ident):
    """Record that a swarm hook ran with the swarm environment (kind 'job' + SWARM_JOB, or 'owner' + session id).
    The cutover requires these records (owner 2026-12-07, item 16(h) verified at cutover: "Yes, skip the test")."""
    if not ident:
        return
    d = p("guard_seen")
    f = os.path.join(d, "%s_%s" % (kind, "".join(ch for ch in str(ident) if ch.isalnum() or ch in "-_.")))
    if not os.path.exists(f):
        os.makedirs(d, exist_ok=True)
        with open(f, "w") as fh:
            fh.write("%s %s\n" % (iso(), host()))


def hook_was_seen(kind, ident):
    return bool(ident) and os.path.exists(os.path.join(p("guard_seen"), "%s_%s" % (kind, "".join(ch for ch in str(ident) if ch.isalnum() or ch in "-_."))))
