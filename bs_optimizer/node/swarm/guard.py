#!/usr/bin/env python3
"""Swarm guard, PreToolUse matcher '*' (SPEC_r3 §2f: LOG-ONLY first; SPEC_r2 §2f recognition).

settings.json command: `[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0; exec python3 -S <repo>/bs_optimizer/node/swarm/guard.py`
Outside swarm sessions no Python starts and no file is opened.  Inside:
  recognition  SWARM_JOB set -> SW/queue/*/running/$SWARM_JOB.json must exist (a fork of the dispatcher);
               SWARM_ROLE=owner -> the session must be registered (SW/sessions.json).  Neither -> the env leaked into
               a non-swarm session: allow, one alarm line.
  first deny list (r3): writes to the repo or held/ from a lean session (owner chat); fork writes outside its job's
               write set; reads of audit_calibration/** (except calib kinds), held/calib_keys/**,
               ~/.claude/projects/*/memory/**; launching `claude` outside the dispatcher.
  QN2 tier (r2 owner-chat lockdown; only on the owner's answer to QN2): SendMessage, ~/.claude/** writes (skills,
               memory, settings), running debt_check.py directly, node surveys over ssh.
  calibration secrecy (2026-12-08, 'deny-secret'): reads of keys or of audit_calibration/** by other kinds, and for
               calib_answer anything but the blind case files and fixtures/ (no CASES.md, LOG.md, FAILURES.md,
               results/), no search over a folder containing audit_calibration/, no git history reads.
MODE: SW/guard_mode = 'log' (default) or 'enforce'.  In log mode every decision that would deny is appended to
SW/guard.log.jsonl and becomes an owner-queue debt line (swdebt GUARD-<n>); the call is allowed (exit 0), except
'deny-secret', which exits 2 in every mode (a leak after the fact would spoil the calibration, not just be noted).
In enforce mode a first-tier deny exits 2 with the reason (QN2-tier stays log-only until QN2 is answered).
Usage: guard.py (hook, JSON on stdin) | guard.py --help
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

HOME = os.path.expanduser("~")
WRITE_TOOLS = ("Write", "Edit", "NotebookEdit", "MultiEdit")
READ_TOOLS = ("Read", "Grep", "Glob", "NotebookRead")
BASH_WRITE = re.compile(r"(>>?|\btee\b|\bsed\s+-i|\bmv\b|\bcp\b|\brm\b|\bgit\s+(commit|add|rm|mv|checkout|reset|stash)\b|\btouch\b|\bmkdir\b)")
NULL_REDIR = re.compile(r"(\d*|&)>>?\s*(/dev/null\b|&\d+|&-)")
CLAUDE_LAUNCH = re.compile(r"(^|[;&|(\s])(\S*/)?claude\s+(-|--|remote-control|resume)")


def _scr():
    return os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie")


def denied_read(path, kind):
    p = path or ""
    if ("/held/calib_keys/" in p or p.startswith("held/calib_keys/") or re.search(r"(^|/)calib_keys(/|$)", p)) \
            and kind != "calib_review":
        return "read of held/calib_keys/** (keys)"
    if re.search(r"audit_calibration(/|$|\s)", p) and kind not in ("calib_case", "calib_answer", "calib_review"):
        return "read of audit_calibration/**"
    if kind == "calib_answer":
        m = re.search(r"audit_calibration(/.*)?$", p)
        if m:
            rest = (m.group(1) or "").strip("/")
            if not rest or not (re.match(r"fixtures[^/]*/", rest) or ("/" not in rest and "blind" in rest.lower())):
                return "calibration answer reads only the blind case files and fixtures, not %s" % (rest or "the folder")
    if re.search(r"/\.claude/projects/[^/]+/memory(/|$)", p):
        return "read of ~/.claude/projects/*/memory/**"
    return None


SECRET = ("calib_keys", "audit_calibration", "calibration answer")   # reasons that are calibration secrecy
CALIB_DIR = "bs_optimizer/audit_calibration"
GIT_HISTORY = re.compile(r"\bgit\b.*\b(log|show|diff|blame|reflog|rev-list|cat-file|grep|whatchanged|archive|checkout|restore|stash|format-patch)\b")
SEARCH_CMD = re.compile(r"(^|[;&|(\s])(grep|egrep|rg|ag|ack|find|tree|du)\b|(^|[;&|(\s])ls\s+(-\w*R)")


def _contains_calib(p):
    """Is path p the repo, bs_optimizer/ or another folder that contains audit_calibration/ ('' and '.' = the cwd)?"""
    q = os.path.expanduser((p or "").strip("'\"")).rstrip("/")
    if q in ("", ".", "./", "*", "**"):
        return True
    repo = os.environ.get("SWARM_REPO") or os.path.join(HOME, "Pushforward_hardness")
    full = os.path.join(repo, CALIB_DIR)
    return full.startswith(q + "/") or CALIB_DIR.startswith(q.lstrip("./") + "/") or q.lstrip("./") in ("Pushforward_hardness",)


GIT_SHOW_FILES = re.compile(r"^git\s+(?:-C\s+\S+\s+)?(?:--no-pager\s+)?show\s+((?:[\w./~^@{}-]+:[^\s:]+\s*)+)$")


def file_at_commit_only(cmd):
    """`git show <rev>:<path> ...` of files outside audit_calibration/ and the keys, and nothing else from git: a
    file's contents at the commit a case names, no commit message, log or diff (2026-12-13: the cases cite contracts
    and facts at old commits; refusing every git read left those cases unanswerable, 17 answers across 5 roles)."""
    for seg in re.split(r"&&|\|\||;|\|", cmd):
        seg = seg.strip()
        if not GIT_HISTORY.search(seg):
            continue
        m = GIT_SHOW_FILES.match(seg)
        if not m:
            return False
        for spec in m.group(1).split():
            path = spec.split(":", 1)[1]
            if "audit_calibration" in path or "calib_keys" in path or path.startswith("held/"):
                return False
    return True


def calib_answer_denied(tool, inp, cmd):
    """Searches and git history that would reach calibration answers or past results from a calib_answer fork."""
    if tool in ("Grep", "Glob") and _contains_calib(str(inp.get("path", ""))):
        return "calibration answer: search over a folder that contains audit_calibration/"
    if cmd and GIT_HISTORY.search(cmd) and not file_at_commit_only(cmd):
        return "calibration answer: git history read (%s)" % cmd[:60]
    if cmd and SEARCH_CMD.search(cmd):
        toks = [t for t in re.split(r"[\s;&|()]+", cmd) if t and not t.startswith("-")]
        paths = [t for t in toks[1:] if "/" in t or t in (".", "..", "*")]
        if not paths or any(_contains_calib(t) for t in paths):
            return "calibration answer: recursive search over a folder that contains audit_calibration/"
    return None


def in_repo_or_held(p):
    p = os.path.expanduser(p or "")
    repo = os.environ.get("SWARM_REPO") or os.path.join(HOME, "Pushforward_hardness")
    held = os.environ.get("SWARM_HELD") or os.path.join(_scr(), "hn_logs/held")
    return p.startswith(repo + "/") or p.startswith(held + "/") or "/Pushforward_hardness/" in p or "/hn_logs/held/" in p


def decide(d, env):
    """Return (decision, reason, tier): decision in allow | deny | deny-secret | deny-qn2 | leak."""
    import common as C
    tool = d.get("tool_name", "")
    inp = d.get("tool_input") or {}
    job_id, role = env.get("SWARM_JOB") or "", env.get("SWARM_ROLE") or ""
    job = None
    if job_id:
        for r in C.ROLES:
            jp = C.p("queue", r, "running", job_id + ".json")
            if os.path.exists(jp):
                job = C.read_json(jp, {})
        if job is None:
            return "leak", "SWARM_JOB=%s has no running job" % job_id, None
    elif role == "owner":
        sp = C.p("sessions.json")
        with open(sp) as f:                 # an unreadable registry raises: fail closed (enforce) / alarm (log)
            reg = json.load(f)
        if d.get("session_id") not in set(x for t in (reg.get("tokens") or {}).values() for x in t.get("sessions", [])):
            return "leak", "SWARM_ROLE=owner in an unregistered session", None
    else:
        return "leak", "SWARM_ROLE=%s without a job" % role, None
    kind = (job or {}).get("kind", "")
    paths = [str(inp.get(k, "")) for k in ("file_path", "path", "notebook_path", "pattern") if inp.get(k)]
    cmd = str(inp.get("command", "")) if tool == "Bash" else ""
    # first tier: key / calibration / memory reads (all swarm sessions)
    for p in paths + ([cmd] if cmd else []):
        for tok in re.split(r"\s+", p) if p is cmd else [p]:
            why = denied_read(tok, kind)
            if why:
                return ("deny-secret" if any(s in why for s in SECRET) else "deny"), why, 1
    if kind == "calib_answer":
        why = calib_answer_denied(tool, inp, cmd)
        if why:
            return "deny-secret", why, 1
    if cmd and CLAUDE_LAUNCH.search(cmd):
        return "deny", "launching claude outside the dispatcher", 1
    wcmd = NULL_REDIR.sub(" ", cmd) if cmd else ""   # 2>/dev/null, 2>&1, &>/dev/null write nothing
    if tool in WRITE_TOOLS or (wcmd and BASH_WRITE.search(wcmd)):
        targets = paths if tool in WRITE_TOOLS else [t for t in re.split(r"[\s'\"=<>|;&]+", wcmd) if "/" in t]
        if role == "owner" and not job_id:
            for t in targets:
                if in_repo_or_held(t):
                    return "deny", "repo/held write from the owner (lean) chat: fork a job instead", 1
                if os.path.expanduser(t).startswith(HOME + "/.claude/"):
                    return "deny-qn2", "~/.claude/** write from the owner chat (skills, memory, settings)", 2
        if job:
            repo = os.environ.get("SWARM_REPO") or os.path.join(HOME, "Pushforward_hardness")
            allowed = [os.path.join(repo, w) if w.startswith("bs_optimizer/") else
                       os.path.join(os.environ.get("SWARM_HELD") or os.path.join(_scr(), "hn_logs/held"), w[5:]) for w in job.get("write", [])]
            for t in targets:
                te = os.path.expanduser(t)
                if (in_repo_or_held(te) or C.sw() in te) and not any(te == a or (a.endswith("/") and te.startswith(a)) for a in allowed):
                    return "deny", "fork write outside its job's write set: %s" % t, 1
    if tool == "SendMessage":
        return "deny-qn2", "SendMessage (requests travel as jobs)", 2
    if cmd and re.search(r"\bdebt_check\.py\b", cmd) and "debt_run.sh" not in cmd:
        return "deny-qn2", "debt_check.py run directly (only debt_run.sh via the dispatcher)", 2
    if cmd and re.search(r"\bssh\s+login\d+\b.*nvidia-smi|nvidia-smi.*\bssh\b", cmd):
        return "deny-qn2", "node survey over ssh (the launcher chooses the node)", 2
    return "allow", "", None


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    env = dict(os.environ)
    if not (env.get("SWARM_JOB") or env.get("SWARM_ROLE")):
        return 0
    try:
        import common as C
        raw = sys.stdin.read()
        d = json.loads(raw or "{}")
        dec, why, tier = decide(d, env)
        mode = "log"
        try:
            mode = open(C.p("guard_mode")).read().strip() or "log"
        except OSError:
            pass
        if dec != "leak":
            C.hook_seen("job", env.get("SWARM_JOB")) if env.get("SWARM_JOB") else C.hook_seen("owner", d.get("session_id"))
        if dec == "leak":
            with open(C.p("alarms.log"), "a") as f:
                f.write("%s %s guard env leak: %s (session %s)\n" % (C.iso(), C.host(), why, d.get("session_id")))
            return 0
        if dec.startswith("deny"):
            C.append_jsonl(C.p("guard.log.jsonl"), {"time": C.now(), "session": d.get("session_id"), "role": env.get("SWARM_ROLE"),
                                                    "job": env.get("SWARM_JOB"), "tool": d.get("tool_name"), "decision": dec,
                                                    "tier": tier, "reason": why, "mode": mode,
                                                    "input": json.dumps(d.get("tool_input"))[:300]})
            if dec == "deny-secret" or (mode == "enforce" and dec == "deny"):
                print("swarm guard: %s" % why, file=sys.stderr)
                return 2
        return 0
    except Exception as e:  # noqa: BLE001 - inside swarm: fail closed in enforce mode, logged in log mode
        try:
            import common as C
            C.alarm("guard", "guard error %r" % e)
            if open(C.p("guard_mode")).read().strip() == "enforce":
                print("swarm guard error (fail closed): %r" % e, file=sys.stderr)
                return 2
        except Exception:  # noqa: BLE001
            pass
        return 0


if __name__ == "__main__":
    sys.exit(main())
